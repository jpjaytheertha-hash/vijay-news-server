"""Vijay News ENGLISH bulletin renderer (copy of the Kannada renderer, English text; separate folder).
python3 make_bulletin.py bulletin.json out.mp4
Needs: ffmpeg, Pillow (with raqm), numpy, scipy; music in ./audio (python3 music.py audio)
"""
import json, os, sys, subprocess, math, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
# 2 Jan 2027: a newer Pillow rejects numpy ints in crop boxes (render crashed in punch()); coerce every crop box to int.
_pil_crop = Image.Image.crop
def _crop_int(self, box=None):
    return _pil_crop(self, None if box is None else tuple(int(v) for v in box))
Image.Image.crop = _crop_int
from scipy.io import wavfile
from tts import synth, synth_batch, GEMINI_KEYFILE, SARVAM_KEYFILE, sarvam_all
import brand
import sys as _sys
_sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "common"))
try: import infographic   # shared infographic layer (10 Dec 2026): logo + line/bars/ring over the playing picture
except Exception as _e: infographic = None; print("infographic layer unavailable:", _e)

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, SR = 1920, 1080, 25, 44100
HIT1, HIT2, OPEN_LEN = 1.2, 8.06, 10.2  # logo slam / final hit / opening length (match music2.py)
F = lambda n: os.path.join(HERE, "fonts", n)
NAVY, NAVY2 = (8, 18, 44), (16, 36, 82)
RED, GOLD, WHITE, GREY = (225, 29, 46), (245, 183, 10), (255, 255, 255), (170, 182, 205)

_fc = {}
def font(kind, size):
    path = {"kn": F("NotoSansKannada-700.ttf"), "knr": F("NotoSansKannada-400.ttf"),
            "lat": F("inter-latin-800-normal.ttf"), "latr": F("inter-latin-600-normal.ttf"),
            "beb": F("bebas-neue-latin-400-normal.ttf")}[kind]
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]

def is_kn(ch): return 0x0C80 <= ord(ch) <= 0x0CFF or ch in "‌‍"

def runs(text):
    out = []
    for ch in text:
        k = is_kn(ch) if ch != " " else (out[-1][0] if out else False)
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out

def text_w(text, size, bold=True):
    return sum(font(("kn" if bold else "knr") if k else ("lat" if bold else "latr"), size if k else int(size * .92)).getlength(s)
               for k, s in runs(text))

def draw_text(d, x, y, text, size, fill=WHITE, bold=True, anchor="l"):
    """y is baseline. anchor l/m/r horizontally."""
    w = text_w(text, size, bold)
    if anchor == "m": x -= w / 2
    elif anchor == "r": x -= w
    for k, s in runs(text):
        f = font(("kn" if bold else "knr") if k else ("lat" if bold else "latr"), size if k else int(size * .92))
        d.text((x, y), s, font=f, fill=fill, anchor="ls"); x += f.getlength(s)
    return w

def wrap(text, size, maxw, bold=True):
    lines, cur = [], ""
    for wd in text.split(" "):
        t = (cur + " " + wd).strip()
        if text_w(t, size, bold) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def back(x):
    x = min(max(x, 0), 1); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def punch(fr, k, seed):
    """camera shake + zoom punch + RGB split, k in 0..1"""
    if k <= 0.02: return fr
    r = np.random.default_rng(seed)
    z = 1 + 0.06 * k; w2, h2 = int(W * z), int(H * z)
    big = fr.resize((w2, h2), Image.BILINEAR)
    dx, dy = (r.uniform(-1, 1, 2) * 22 * k).astype(int)
    x0, y0 = int((w2 - W) // 2 + int(dx)), int((h2 - H) // 2 + int(dy))
    out = big.crop((int(x0), int(y0), int(x0) + int(W), int(y0) + int(H)))
    sp = int(12 * k)
    if sp:
        R, G, Bc = out.split()[:3]
        R = R.transform(out.size, Image.AFFINE, (1, 0, sp, 0, 1, 0)); Bc = Bc.transform(out.size, Image.AFFINE, (1, 0, -sp, 0, 1, 0))
        out = Image.merge("RGB", (R, G, Bc)).convert("RGBA")
    return out

def vrate():
    """Video bitrate settings. Vijay, 27 Nov: the free Oracle stream server must never look 'idle' (Oracle stops Always Free
    VMs whose CPU AND network stay under 20% for 7 days). The cloud render therefore makes the video at a higher, CONSTANT
    bitrate (VN_VBITRATE, kbps; the workflow uses 12000 = ~24% of the server's 50 Mbps line) – sharper 1080p for viewers and
    real network work for the server. Default 4500 (the old setting)."""
    k = int(os.environ.get("VN_VBITRATE", "4500"))
    out = ["-b:v", f"{k}k", "-maxrate", f"{k}k", "-bufsize", f"{2 * k}k"]
    if k > 4500: out += ["-minrate", f"{k}k", "-x264-params", "nal-hrd=cbr:force-cfr=1"]
    return out

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def rrect(d, box, r, fill): d.rounded_rectangle(box, r, fill=fill)

# ---------------------------------------------------------------- static art
def make_bg():
    g = np.linspace(0, 1, H)[:, None, None]
    col = np.array(NAVY, np.float32) * (1 - g) + np.array(NAVY2, np.float32) * g  # H,1,3
    img = Image.fromarray(np.repeat(col, W + 600, 1).astype(np.uint8))
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for i in range(-4, 30):
        x = i * 120
        d.polygon([(x, H), (x + 60, H), (x + 60 + 700, 0), (x + 700, 0)], fill=(255, 255, 255, 7 if i % 3 else 13))
    for yy in range(40, H, 60):
        for xx in range(30, W + 600, 60): d.ellipse((xx, yy, xx + 3, yy + 3), fill=(255, 255, 255, 18))
    img = Image.alpha_composite(img.convert("RGBA"), ov)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    gd.ellipse((W - 500, -400, W + 700, 700), fill=(225, 29, 46, 50)); gd.ellipse((-500, 600, 700, 1600), fill=(60, 110, 255, 40))
    return Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(160))).convert("RGB")

def logo(size):
    s = size; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s - 1, s - 1), fill=GOLD); m = int(s * .06)
    d.ellipse((m, m, s - m, s - m), fill=RED)
    f = font("beb", int(s * .78)); d.text((s / 2, s * .54), "V", font=f, fill=WHITE, anchor="mm")
    d.arc((m * 2, m * 2, s - m * 2, s - m * 2), 200, 340, fill=(255, 255, 255, 120), width=max(2, s // 60))
    return im

def icon(kind, s=150):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); w = max(4, s // 18)
    if kind == "calendar":
        rrect(d, (s*.1, s*.18, s*.9, s*.9), s*.08, (255, 255, 255, 235)); d.rectangle((s*.1, s*.18, s*.9, s*.38), fill=RED)
        for x in (.3, .7): rrect(d, (s*x - w, s*.08, s*x + w, s*.28), w, GOLD)
        for r in range(2):
            for c in range(4): d.rectangle((s*(.18 + c*.17), s*(.48 + r*.18), s*(.28 + c*.17), s*(.58 + r*.18)), fill=NAVY2)
    elif kind == "pin":
        d.ellipse((s*.2, s*.05, s*.8, s*.65), fill=RED); d.polygon([(s*.24, s*.45), (s*.76, s*.45), (s*.5, s*.95)], fill=RED)
        d.ellipse((s*.38, s*.2, s*.62, s*.44), fill=WHITE)
    elif kind == "thermo":
        rrect(d, (s*.4, s*.05, s*.6, s*.7), s*.1, (255, 255, 255, 235)); d.ellipse((s*.28, s*.58, s*.72, s*.98), fill=(80, 170, 255))
        d.rectangle((s*.46, s*.45, s*.54, s*.7), fill=(80, 170, 255))
        for y in (.18, .3, .42): d.line((s*.62, s*y, s*.72, s*y), fill=WHITE, width=w // 2)
    elif kind == "globe":
        d.ellipse((s*.06, s*.06, s*.94, s*.94), outline=WHITE, width=w)
        d.ellipse((s*.3, s*.06, s*.7, s*.94), outline=WHITE, width=w // 1)
        d.line((s*.5, s*.06, s*.5, s*.94), fill=WHITE, width=w); d.line((s*.06, s*.5, s*.94, s*.5), fill=WHITE, width=w)
        for y in (.28, .72): d.line((s*.15, s*y, s*.85, s*y), fill=WHITE, width=w // 2)
    return im

# ---------------------------------------------------------------- audio
def load(path):
    sr, x = wavfile.read(path); x = x.astype(np.float32) / 32768
    if x.ndim == 1: x = np.stack([x, x], 1)
    return x

class Anchor:
    """Streams a presenter clip (green-screen mp4/mov, or transparent .webm/.mov) as RGBA frames."""
    def __init__(self, path, height):
        self.path, self.h = path, height
        info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,codec_name",
                               "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split(",")
        codec, w0, h0 = info[0], int(info[1]), int(info[2])
        self.w = int(round(w0 * height / h0 / 2) * 2)
        key = os.environ.get("VN_KEY", "0x00FF00")
        pre, vf = [], f"fps={FPS},scale={self.w}:{height}"
        if path.lower().endswith(".webm"): pre = ["-c:v", "libvpx-vp9"] if codec == "vp9" else ["-c:v", "libvpx"]
        elif os.environ.get("VN_ALPHA") != "1": vf = f"fps={FPS},chromakey={key}:0.16:0.05,despill=type=green,scale={self.w}:{height}"
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", *pre, "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
                                  stdout=subprocess.PIPE)
        self.n, self.last, self.first = 0, None, None
        self._read()
        self.first = self.last
    def _read(self):
        b = self.p.stdout.read(self.w * self.h * 4)
        if len(b) < self.w * self.h * 4: return False
        self.last = Image.frombytes("RGBA", (self.w, self.h), b); self.n += 1; return True
    def at(self, lt):
        """frame for local time lt (seconds since voice start)"""
        if lt < 0: return self.first
        want = int(lt * FPS) + 1
        while self.n < want and self._read(): pass
        return self.last

class BRoll:
    """Short AI visual for one story, shown in the left panel: video (looped) or still image (slow zoom)."""
    BW, BH = 630, 354
    def __init__(self, path, length, size=None):
        self.path, self.len = path, max(1.0, length)
        if size: self.BW, self.BH = size
        self.video = path.lower().endswith((".mp4", ".mov", ".webm", ".m4v"))
        self.mask = Image.new("L", (self.BW, self.BH), 0); ImageDraw.Draw(self.mask).rounded_rectangle((0, 0, self.BW - 1, self.BH - 1), 28, fill=255)
        if self.video:
            vf = f"fps={FPS},scale={self.BW}:{self.BH}:force_original_aspect_ratio=increase,crop={self.BW}:{self.BH}"
            try:   # Vijay, 29 Nov: real official videos (often vertical) are shown whole over a blurred fill, never cut
                wh = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                     "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().split(",")
                ar = int(wh[0]) / int(wh[1])
                if abs(ar - self.BW / self.BH) > 0.12:
                    vf = (f"fps={FPS},split[a][b];[a]scale={self.BW}:{self.BH}:force_original_aspect_ratio=increase,crop={self.BW}:{self.BH},"
                          f"boxblur=30:2,eq=brightness=-0.18[bg];[b]scale={self.BW}:{self.BH}:force_original_aspect_ratio=decrease[fg];"
                          f"[bg][fg]overlay=(W-w)/2:(H-h)/2")
            except Exception: pass
            self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-stream_loop", "-1", "-i", path, "-an", "-vf", vf,
                                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            self.n, self.last = 0, None; self._read()
        else:
            im = Image.open(path).convert("RGB"); z = 1.18
            if abs(im.width / im.height - self.BW / self.BH) > 0.12:
                # rule 2 photo framing: the whole photo/poster, faces never cut – contain-fit over a blurred, darker fill
                from PIL import ImageFilter, ImageEnhance
                cs = max(self.BW / im.width, self.BH / im.height); bg = im.resize((int(im.width * cs) + 1, int(im.height * cs) + 1))
                bg = bg.crop(((bg.width - self.BW) // 2, (bg.height - self.BH) // 2, (bg.width - self.BW) // 2 + self.BW, (bg.height - self.BH) // 2 + self.BH))
                bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.65)
                fs = min(self.BW * 0.94 / im.width, self.BH * 0.94 / im.height); fg = im.resize((int(im.width * fs), int(im.height * fs)), Image.LANCZOS)
                bg.paste(fg, ((self.BW - fg.width) // 2, (self.BH - fg.height) // 2)); im = bg; z = 1.04
            sc = max(self.BW * z / im.width, self.BH * z / im.height)
            self.img = im.resize((int(im.width * sc) + 2, int(im.height * sc) + 2), Image.LANCZOS)
    def _read(self):
        b = self.p.stdout.read(self.BW * self.BH * 3)
        if len(b) < self.BW * self.BH * 3: return False
        self.last = Image.frombytes("RGB", (self.BW, self.BH), b); self.n += 1; return True
    def at(self, lt):
        if self.video:
            want = int(max(0, lt) * FPS) + 1
            while self.n < want and self._read(): pass
            return self.last
        u = min(1, max(0, lt / self.len)); u = u * u * (3 - 2 * u)
        # Vijay, 10 Dec 2026: "image going out of frames … when images get zoom in during news narration" – the whole picture stays on
        # screen: it starts at the full picture and drifts in by 1.2 % only (was a 13 % zoom-in + pan that cut people off).
        iw, ih = self.img.size; cw = int(iw * (1 - 0.012 * u)); ch = int(cw * self.BH / self.BW)
        x0 = int((iw - cw) * 0.5); y0 = int((ih - ch) * 0.5)
        return self.img.crop((x0, y0, x0 + cw, y0 + ch)).resize((self.BW, self.BH), Image.BILINEAR)
    def close(self):
        if self.video and self.p.poll() is None: self.p.kill()

class MultiBRoll:
    """Vijay, 27 Nov: 2–3 short clips for one story (topic, place landmark, second topic) – the story time is
    split evenly between them; each clip loops if it is shorter than its share. Clips start lazily.
    Vijay, 27 Nov (later): "each line of the story should be analysed and prepare the video clips" – with `starts`
    (fractions 0..1 of the story time, one per clip) each clip begins when its sentence is read; `kinds` says which
    on-screen label each clip gets ("pixabay", "ai" or "official")."""
    def __init__(self, paths, length, size=None, starts=None, kinds=None):
        self.paths, self.len, self.size = paths, max(1.0, length), size
        n = len(paths); self.seg = self.len / n; self.subs = [None] * n; self.mask = None
        st = list(starts) if starts and len(starts) == n else [j / n for j in range(n)]
        st[0] = 0.0
        # every clip shows ≥12 % of a news story (≤ 6 shots). A VNN Special act has up to 14 shots: a 12 % floor pushed each
        # picture later and later and the last 4-5 never appeared (8 Dec 2026, Special 12 sheet: the PM line over a graphic
        # from five lines earlier) – there the floor is 1.5 s, so every picture starts on its own line.
        gap = 0.12 if n <= 6 else min(0.12, 1.5 / self.len)
        for j in range(1, n): st[j] = min(max(st[j], st[j - 1] + gap), 1.0)
        self.t0 = [x * self.len for x in st] + [self.len]
        self.kinds = list(kinds) if kinds and len(kinds) == n else None
    def index(self, lt):
        j = 0
        while j + 1 < len(self.paths) and lt >= self.t0[j + 1]: j += 1
        return j
    def _sub(self, j):
        if self.subs[j] is None:
            self.subs[j] = BRoll(self.paths[j], max(1.0, self.t0[j + 1] - self.t0[j]), self.size)
            for k in range(len(self.subs)):
                if k != j and self.subs[k]: self.subs[k].close(); self.subs[k] = False
        return self.subs[j]
    def at(self, lt):
        j = self.index(max(0, lt))
        if self.subs[j] is False: self.subs[j] = None
        return self._sub(j).at(lt - self.t0[j])
    def close(self):
        for b in self.subs:
            if b: b.close()

_CL = {}
_INST = None
_INST_USE = {}
def institution_shot(body, sh):
    """Vijay, 30 Nov 15:44: when a line names the Supreme Court, Parliament, Rashtrapati Bhavan, ISRO … show that
    institution's own official video/photo (institutions.json), not stock. Only replaces a STOCK shot – a story's own
    planned official picture always wins. Different media are rotated so a repeated name doesn't repeat the clip."""
    global _INST
    if not sh or sh.get("image") or not sh.get("query"): return sh
    if _INST is None:
        try: _INST = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "institutions.json")))["institutions"]
        except Exception: _INST = []
    import re as _re
    sent = _line_sentence(body, sh.get("line", "")).lower()
    for inst in _INST:
        if any(_re.search(m, sent) for m in inst["match"]):
            k = _INST_USE.get(inst["name"], 0); _INST_USE[inst["name"]] = k + 1
            m = dict(inst["media"][k % len(inst["media"])]); m["line"] = sh.get("line", "")
            print(f"institution shot: {inst['name']} for line '{sh.get('line','')[:40]}'", flush=True)
            return m
    return sh


def _line_sentence(body, line):
    """The full spoken sentence a shot covers (Vijay, 30 Nov: search by the whole context, not one word)."""
    i = body.find(line or "")
    if i < 0: return line or ""
    j = min([k for k in (body.find(". ", i), body.find("? ", i), body.find("! ", i)) if k >= 0] or [len(body)])
    return body[i:j + 1]


_TAGC = {}
# --- BREAKING vote story (Vijay, 1 Dec 2026 18:45: "use any recent video of the sansad and play, display the current
# voting numbers on screen in big texts, also a floating 3d 'breaking news'"; same as the Kannada bulletin, commit c445327).
# bulletin.json story: "breaking_votes": {"for": 316, "against": 148, "abstain": 1, "need": 310, "status": "<short line>"}
# → the story's (Sansad TV) video full screen, a big vote panel for the whole story (in place of the caption line) and a
# floating 3D extruded "BREAKING NEWS" title (sway, bob, light sweep). Our own design in VNN colours. ---
_vpc = {}
def vote_panel(bv):
    k = json.dumps(bv, sort_keys=True)
    if k not in _vpc:
        im = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        items = [(str(bv["for"]), "AYES", (34, 197, 94)), (str(bv["against"]), "NOES", RED), (str(bv["need"]), "NEEDED (2/3)", GOLD)]
        bw, gap = 470, 40; x0 = (W - 3 * bw - 2 * gap) // 2
        for j, (num, lab, col) in enumerate(items):
            x = x0 + j * (bw + gap)
            rrect(d, (x, 20, x + bw, 250), 26, (6, 14, 40, 225))
            d.rounded_rectangle((x, 20, x + bw, 250), 26, outline=col, width=6)
            d.text((x + bw / 2, 186), num, font=font("beb", 168), fill=WHITE, anchor="ms")
            draw_text(d, x + bw / 2, 236, lab, 36, fill=col, anchor="m")
        st = bv.get("status") or ""
        if bv.get("abstain") is not None: st = (st + "  •  " if st else "") + f"ABSTAIN {bv['abstain']}"
        if st:
            w_ = text_w(st, 36) + 60; rrect(d, ((W - w_) // 2, 266, (W + w_) // 2, 322), 14, RED + (240,))
            draw_text(d, W // 2, 306, st, 36, anchor="m")
        _vpc[k] = im
    return _vpc[k]
_b3d = {}
def _b3d_base(depth=18, size=118):
    if "base" not in _b3d:
        f = font("beb", size); text = "BREAKING NEWS"; l, t_, r, b = f.getbbox(text); pad = depth + 24
        im = Image.new("RGBA", (r - l + 2 * pad, b - t_ + 2 * pad), (0, 0, 0, 0))
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).text((pad - l, pad - t_), text, font=f, fill=255)
        for k in range(depth, 0, -1):   # extrusion, dark red stepping down-right
            c = tuple(int(v * (0.3 + 0.35 * (1 - k / depth))) for v in RED)
            im.paste(Image.new("RGBA", im.size, c + (255,)), (k, k), m)
        g = np.zeros((im.size[1], im.size[0], 4), np.uint8); ys = np.linspace(0, 1, im.size[1])[:, None]
        for i, (lo, hi) in enumerate(zip((255, 70, 80), (200, 20, 34))): g[..., i] = (lo * (1 - ys) + hi * ys).astype(np.uint8)
        g[..., 3] = 255; im.paste(Image.fromarray(g), (0, 0), m)
        e = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3)).point(lambda v: 150 if v else 0)
        im.paste(Image.new("RGBA", im.size, (255, 235, 235, 255)), (0, 0), e)
        _b3d["base"] = (im, m)
    return _b3d["base"]
def breaking_badge(t):
    q = round(math.sin(t * 1.3) * 0.9, 1); sw = round((t * 0.5) % 1.6 - 0.3, 2); key = (q, sw)
    if key not in _b3d:
        if len(_b3d) > 300: base_ = _b3d["base"]; _b3d.clear(); _b3d["base"] = base_
        im, m = _b3d_base(); w, h = im.size; dd = q * 0.06 * h
        dst = [(0, -dd), (w, dd), (w, h - dd), (0, h + dd)]; src = [(0, 0), (w, 0), (w, h), (0, h)]; A = []; B = []
        for (x, y), (u, v) in zip(dst, src):
            A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
        co = tuple(np.linalg.solve(np.array(A, float), np.array(B, float)))
        out = im.transform((w, h), Image.PERSPECTIVE, co, Image.BICUBIC)
        if 0 <= sw <= 1:
            mm = m.transform((w, h), Image.PERSPECTIVE, co, Image.BICUBIC); cx = int(sw * w)
            g = Image.new("L", (w, h), 0); ImageDraw.Draw(g).polygon([(cx, 0), (cx + 60, 0), (cx - 40, h), (cx - 100, h)], fill=120)
            g = Image.composite(g.filter(ImageFilter.GaussianBlur(5)), Image.new("L", (w, h), 0), mm)
            out.paste(Image.new("RGBA", (w, h), (255, 255, 255, 255)), (0, 0), g)
        sh = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh.paste(Image.new("RGBA", (w, h), (0, 0, 0, 150)), (30, 34), out.getchannel("A"))
        sh = sh.filter(ImageFilter.GaussianBlur(12)); sh.alpha_composite(out, (0, 0))
        _b3d[key] = sh
    return _b3d[key]

CHIP_X, CHIP_Y, CHIP_SZ = 60, 168, 22   # Vijay, 8 Dec 17:43: label under the logo a little higher, left edge level with the logo (x 60), text a bit smaller

def tag_chip_img(s):
    """Section + place label under the logo (22 px): one image for the headline panel and the chip after it."""
    k = (s["tag"], s["place"], CHIP_SZ)
    if k not in _TAGC:
        z = CHIP_SZ; hh = int(z * 1.77); tw_ = text_w(s["tag"], z); pw_ = text_w("• " + s["place"], z)
        im = Image.new("RGBA", (int(tw_ + pw_ + 72), hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, im.width - 1, hh - 1), 9, fill=(4, 10, 28, 170))
        d.rounded_rectangle((0, 0, tw_ + 30, hh - 1), 9, fill=RED); draw_text(d, 15, int(hh * 0.72), s["tag"], z)
        draw_text(d, tw_ + 46, int(hh * 0.72), "• " + s["place"], z, fill=GOLD)
        _TAGC[k] = im
    return _TAGC[k]

# ---------------------------------------------------------------- never credit a competing news outlet (Vijay, 18 Dec 2026
# 18:27 IST, recurring mistake: "on reels you posting on facebook and instagram, do not mention TV9, vishwavani etc, they
# are also a news media we cannot quote their names" - ported from kannada/make_bulletin.py, same rule applies to English.
# A shot's/clip's "credit" field is written by research and is meant to name the OWNER of the picture/video (a ministry,
# department, team, company...), never a rival news channel or paper - channel-rules.md already bans using another
# outlet's photos/footage at all, so a credit naming one means the asset itself should never have been picked, not just
# that its on-screen label needs rewording. This is a safety net: if a blacklisted outlet name still slips into a credit
# string from research, strip the whole credit (never partially rewrite it to look like a real citation) rather than
# let it reach the screen / a Reel / Facebook / Instagram post.
OUTLET_BLACKLIST = (
    "tv9", "tv 9", "vishwavani", "ani", "pti", "ndtv", "news18", "suvarna news", "public tv", "kasturi news",
    "prajavani", "udayavani", "vijaya karnataka", "deccan herald", "the hindu", "times of india", "indian express",
    "hindustan times", "india today", "zee news", "aaj tak", "republic tv", "cnn", "bbc", "al jazeera", "ians",
    "news arena india", "dd news",
)
def sanitize_credit(txt):
    if not txt: return txt
    low = txt.lower()
    if any(o in low for o in OUTLET_BLACKLIST):
        print("CREDIT BLOCKED (outlet name found, dropping credit):", txt[:80], flush=True)
        return None
    return txt

def credit_label(txt):
    """Bottom-right label for an official photo/video: its own credit (e.g. "Photo: PIB (X)").
    Vijay, 18 Dec 2026 21:08: smaller font, no black box, sits a little higher so it never covers the on-screen text.
    Legibility without a box: a soft dark halo behind the text."""
    if txt in _CL: return _CL[txt]
    SZ = 16
    if "VNN" in txt:   # our own graphics: VNN as the logo, never plain text (Vijay 30 Nov 13:06)
        t_ = brand.logo_text(txt, SZ, weight=600)
        w_, h_ = t_.width + 24, t_.height + 16; im = Image.new("RGBA", (w_, h_), (0, 0, 0, 0))
        im.alpha_composite(t_, (12, 8))
    else:
        w_ = int(round(text_w(txt, SZ, False))) + 24; h_ = 34
        mask = Image.new("L", (w_, h_), 0); draw_text(ImageDraw.Draw(mask), w_ // 2, 23, txt, SZ, fill=255, anchor="m", bold=False)
        halo = Image.new("RGBA", (w_, h_), (0, 0, 0, 0)); halo.putalpha(mask.filter(ImageFilter.GaussianBlur(3)).point(lambda v: min(255, int(v * 2.2))))
        im = halo; ImageDraw.Draw(im)
        txtim = Image.new("RGBA", (w_, h_), (0, 0, 0, 0)); draw_text(ImageDraw.Draw(txtim), w_ // 2, 23, txt, SZ, fill=(255, 255, 255, 235), anchor="m", bold=False)
        im.alpha_composite(txtim)
    _CL[txt] = im
    return im

def paste_clip(fr, im, cx, bottom):
    x0, y0 = int(cx - im.width / 2), int(bottom - im.height)
    sx0, sy0 = max(0, -x0), max(0, -y0); x1, y1 = min(W, x0 + im.width), min(H, y0 + im.height)
    if x1 > max(0, x0) and y1 > max(0, y0):
        fr.alpha_composite(im.crop((sx0, sy0, sx0 + x1 - max(0, x0), sy0 + y1 - max(0, y0))), (max(0, x0), max(0, y0)))

# Vijay, 29 Nov 07:59: "for 'A vijay melpal production' add the brand BGM with slightly high volume"
def _end_fade(mix, total, sr, fin=0.03, fout=0.35):
    """Vijay, 29 Nov: no audio cut or click where one file ends and the next starts in the stream loop – the sound
    stops with the picture: tiny fade-in, short fade-out ending exactly at the last frame, silence after it."""
    e = min(len(mix), int(total * sr)); a = int(fin * sr); b = min(e, int(fout * sr))
    if a: mix[:a] *= np.linspace(0, 1, a)[:, None]
    if b: mix[e - b:e] *= np.linspace(1, 0, b)[:, None]
    mix[e:] = 0

CREDIT_SIG_GAIN =float(os.environ.get("VN_CREDIT_SIG", "1.35"))   # audio2/signature.wav (was 1.0)
CREDIT_BED_GAIN = float(os.environ.get("VN_CREDIT_BED", "0.0"))   # audio2/bed.wav under the card (0.30 until 1 Dec 2026: the new card music stands alone, the bed is in another key)

def build_credit():
    """returns credit_frame(lt, ln) -> RGBA frame of the gold 'A VIJAY MELPAL PRODUCTION' end card.
    Vijay, 1 Dec 2026 09:17: new CREST card (credit_crest.py – gold 3D VM medallion, brand-red velvet, Cinzel 3D gold)
    with its own new music (audio2/signature.wav). VN_CREDIT_OLD=1 = the previous flat gold card below."""
    if not os.environ.get("VN_CREDIT_OLD"):
        try:
            import credit_crest
            return credit_crest.build_credit_crest()
        except Exception as e:   # never let the end card stop a render: fall back to the previous card
            print(f"::warning::CREST end card unavailable ({e}) – using the previous gold card")
    def gold_text(txt, fnt, spacing=0):
        """text filled with a vertical gold gradient, soft glow behind"""
        f = font(fnt[0], fnt[1]); w = int(sum(f.getlength(c) for c in txt) + spacing * (len(txt) - 1)) + 40
        h = int(fnt[1] * 1.3) + 40
        m = Image.new("L", (w, h), 0); md = ImageDraw.Draw(m); x = 20
        for c in txt: md.text((x, 20), c, font=f, fill=255); x += f.getlength(c) + spacing
        g = np.linspace(0, 1, h)[:, None]
        top, mid, bot = np.array([255, 236, 160]), np.array([232, 178, 48]), np.array([150, 98, 18])
        col = np.where(g < .5, top + (mid - top) * (g / .5)[..., None], mid + (bot - mid) * ((g - .5) / .5)[..., None])[:, 0, :]
        grad = Image.fromarray(np.repeat(col[:, None, :], w, 1).astype(np.uint8), "RGB").convert("RGBA")
        grad.putalpha(m)
        glow = Image.new("RGBA", (w, h), (255, 190, 60, 0)); glow.putalpha(m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .55)))
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); out.alpha_composite(glow); out.alpha_composite(grad)
        return out, m
    CR_A, _ = gold_text("A", ("latr", 64))
    CR_NAME, CR_MASK = gold_text("VIJAY MELPAL", ("beb", 250), spacing=14)
    CR_PROD, _ = gold_text("PRODUCTION", ("beb", 118), spacing=34)
    CR_BG = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    yy, xx = np.mgrid[0:H, 0:W]; rad = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    v = np.clip(1 - rad * 1.6, 0, 1)
    CR_BG = Image.fromarray(np.stack([18 + 30 * v, 10 + 18 * v, 4 + 6 * v, np.full_like(v, 255)], -1).astype(np.uint8), "RGBA")
    rs = np.random.default_rng(7); SPARK = rs.random((90, 4))
    def credit_frame(lt, ln):
        fr = CR_BG.copy(); d = ImageDraw.Draw(fr)
        for (sx, sy, ss, sp) in SPARK:   # drifting gold dust
            x = int(sx * W); y = int((sy * H - lt * (20 + 60 * sp)) % H); r = 1 + int(ss * 3)
            a = int(120 + 120 * math.sin(lt * (2 + 4 * sp) + sx * 9))
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 210, 110, max(0, a)))
        hit = 1.0
        a = ease((lt - 0.2) / 0.6)
        if a > 0:
            q = CR_A.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v * a))); fr.alpha_composite(q, (W // 2 - q.width // 2, 250))
        if lt >= hit - 0.25:
            sc = 1.0 + 0.25 * max(0, 1 - back((lt - hit + 0.25) / 0.45)); al = min(1, (lt - hit + 0.25) / 0.25)
            nm = CR_NAME if sc == 1 else CR_NAME.resize((int(CR_NAME.width * sc), int(CR_NAME.height * sc)), Image.BILINEAR)
            if al < 1: nm = nm.copy(); nm.putalpha(nm.getchannel("A").point(lambda v: int(v * al)))
            fr.alpha_composite(nm, (W // 2 - nm.width // 2, 520 - nm.height // 2))
            sh = (lt - hit - 0.6) / 1.4   # shine sweep across the name
            if 0 < sh < 1:
                band = Image.new("L", CR_NAME.size, 0); bdd = ImageDraw.Draw(band); bx = int(-200 + (CR_NAME.width + 400) * sh)
                bdd.polygon([(bx, 0), (bx + 90, 0), (bx - 60, CR_NAME.height), (bx - 150, CR_NAME.height)], fill=200)
                band = band.filter(ImageFilter.GaussianBlur(18))
                shine = Image.new("RGBA", CR_NAME.size, (255, 250, 225, 0)); shine.putalpha(Image.fromarray(np.minimum(np.array(band), np.array(CR_MASK)).astype(np.uint8)))
                fr.alpha_composite(shine, (W // 2 - CR_NAME.width // 2, 520 - CR_NAME.height // 2))
        b = ease((lt - hit - 0.5) / 0.6)
        if b > 0:
            lw = int(700 * b); d.rectangle((W // 2 - lw, 690, W // 2 + lw, 694), fill=(232, 178, 48, 255))
            q = CR_PROD.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v * b))); fr.alpha_composite(q, (W // 2 - q.width // 2, 715))
        fade = (lt - (ln - 1.1)) / 1.1
        if fade > 0: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * min(1, fade)))))
        return fr
    return credit_frame

def spoken_intro(t):
    """Vijay, 27 Nov: the presenter in the opener (if any) already says the greeting – the voice must not
    repeat it in a different pronunciation, so the spoken intro starts after the greeting (when the opener is used)."""
    import re as _re
    # Rule (Kannada rulebook 3a, 28 Nov): NO spoken date or weekday – the loop runs past midnight and a recording
    # cannot change at 00:01. Every intro sentence naming a month, weekday or "today's date" is dropped.
    DATEW = r"\b(january|february|march|april|may|june|july|august|september|october|november|december|monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b"
    sents = _re.split(r"(?<=[.!?])\s+", t.strip())
    t = " ".join(x for x in sents if not _re.search(DATEW, x, _re.I)) or t
    if not os.path.exists(os.path.join(HERE, "opener", "opener.mp4")): return t
    return _re.sub(r"^\s*(Hello|Good morning|Good evening|Namaskara)\s*[,.]?\s*(and\s+)?welcome to (Vijay News|VNN)( English)?\s*[.!]?\s*", "", t, flags=_re.I) or t

def spoken_headline(h):
    """Vijay, 27 Nov: headlines must sound like a human anchor, not a bot – speak them as a sentence:
    ';' and ':' become natural pauses (commas) and the line ends with a full stop."""
    import re as _re
    h = _re.sub(r"\s*[;:|]\s*", ", ", h.strip()).rstrip(" ,")
    return h if h.endswith((".", "!", "?")) else h + "."

def f5_lead_cut(x, sr):
    """Vijay, 6 Dec 2026 14:08 ("'kul' word is again coming … embarrassing"): the F5 Kore clone was given a reference
    cut mid-word ("… The biggest pol-") and leaks a short stray syllable ("kul"/"good") at the start of many clips,
    then ~0.3 s of silence, then the real sentence. Returns the seconds to cut: a burst ≤ ~0.42 s at the very start,
    followed by ≥ ~0.2 s of silence and then speech (a real first word runs straight into the next one).
    Checked on 14 clips of Special 9 with speech recognition: all 7 stray syllables found, no real word cut."""
    if x.ndim > 1: x = x.mean(1)
    x = x.astype(np.float32); w = int(sr * 0.01); n = len(x) // w
    if n < 80: return 0.0
    e = np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)); m = float(np.percentile(e, 99)) or 1.0
    on = e > 0.08 * m; idx = np.where(on)[0]
    if not len(idx) or idx[0] > 45: return 0.0
    s0 = idx[0]; j = s0
    while j < n and on[j:j + 6].any(): j += 1
    if j - s0 > 42: return 0.0
    k = j
    while k < n and not on[k]: k += 1
    if k - j < 18 or k >= n - 30: return 0.0
    return max(0.0, (k - 6) * 0.01)

def f5_clean(path, announce=False):
    """remove the stray leading syllable (see f5_lead_cut); announcer clips get a punchier, slightly louder sound."""
    try:
        import specials_voice as _svc
        # paced Puck narration (7 Dec 2026) starts on purpose with short lines ("Act one.") + a fixed pause – the Kore
        # stray-syllable cut would remove them, so it runs only for the Kore clone
        sr_, x_ = wavfile.read(path); c_ = f5_lead_cut(x_, sr_) if _svc.NARRATOR == "kore" else 0.0
        if c_ > 0: print(f"F5 lead artefact cut: {os.path.basename(path)} {c_:.2f}s", flush=True)
        af = ["acompressor=threshold=-22dB:ratio=4:attack=3:release=80:makeup=2", "equalizer=f=3000:t=q:w=1.2:g=3",
              "equalizer=f=140:t=q:w=1:g=2", "alimiter=limit=0.95"] if announce else []
        if c_ > 0 or af:
            tmp = path + ".tmp.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{c_:.3f}", "-i", path] + (["-af", ",".join(af)] if af else [])
                           + [tmp], check=True)
            os.replace(tmp, path)
    except Exception as e_:
        print("F5 clean skipped:", os.path.basename(path), str(e_)[:120], flush=True)

def main(cfg_path, out_mp4):
    cfg = json.load(open(cfg_path))
    # Vijay, 25 Nov 2026: "never ask for subscribe" – drop any subscribe / bell request from the spoken outro
    o = re.sub(r"[^.]*(subscribe|bell icon|hit the bell)[^.]*\.", " ", cfg.get("outro", ""), flags=re.I)   # any subscribe/bell sentence
    cfg["outro"] = re.sub(r"\s+", " ", o).strip()
    # Vijay, 26 Nov 2026: the bulletin runs in a loop – never "see you tomorrow"; always the same closing line
    # (one fixed sentence, so its Puck recording is reused every time).
    # VNN rebrand (Vijay, 30 Nov 2026): "You're watching VNN, Vijay News Network." replaces "Keep watching Vijay News."
    cfg["outro"] = os.environ.get("VN_OUTRO", "Those were the top stories right now. We will be back shortly with the latest updates. You're watching VNN, Vijay News Network.")
    # the channel name on screen and in the greeting always comes from brand.py, whatever an older bulletin.json says
    cfg["channel"], cfg["channel_en"] = brand.NAME, "VNN"
    cfg["intro"] = re.sub(r"welcome to Vijay News( English)?", "welcome to VNN English", cfg.get("intro", ""), flags=re.I)
    cfg["intro"] = re.sub(r"Vijay News( English)?", "VNN English", cfg["intro"], flags=re.I)
    work = os.path.join(HERE, "build"); os.makedirs(work, exist_ok=True)
    A = lambda n: load(os.path.join(HERE, os.environ.get("VN_MUSIC", "audio2"), n))
    intro_m, sting_m, bed_m, outro_m = A("intro.wav"), A("sting.wav"), A("bed.wav"), A("outro.wav")
    # VNN sound family (30 Nov 2026): BREAKING stories get the urgent breaking.wav on their story card (same length/hit)
    _wn = int(0.3 * SR); roll_m = sting_m[:_wn] * np.linspace(1, 0, _wn)[:, None] ** 2 if sting_m.ndim == 2 else sting_m[:_wn] * np.linspace(1, 0, _wn) ** 2
    breaking_m = A("breaking.wav") if os.path.exists(os.path.join(HERE, os.environ.get("VN_MUSIC", "audio2"), "breaking.wav")) else sting_m
    _isbrk = lambda s_: "BREAKING" in (str(s_.get("tag", "")) + str(s_.get("section", ""))).upper() or "ಬ್ರೇಕಿಂಗ್" in (str(s_.get("tag", "")) + str(s_.get("section", "")))
    texts = [("intro", spoken_intro(cfg["intro"]))] + [(f"h{i}", s.get("headline_spoken") or spoken_headline(s["headline"])) for i, s in enumerate(cfg["stories"])] + [(f"s{i}", s["body"]) for i, s in enumerate(cfg["stories"])] + [("outro", cfg["outro"])]
    voices, engine = {}, None
    adir = os.environ.get("VN_ANCHOR", os.path.join(os.path.dirname(os.path.abspath(cfg_path)), "anchor"))
    clips = {}
    batched = False
    has_clip = any(os.path.exists(os.path.join(adir, k + e)) for k, _ in texts for e in (".mp4", ".mov", ".webm"))
    # VNN Specials (Vijay, 2 Dec 2026 20:06: "F – Kore clone", free): every clip already voiced by features/f5_voice.py
    # (F5-TTS clone of Kore) as <md5(text)[:12]>.wav in VN_PREVOICED – used only if ALL clips are there (one voice per film).
    pv = os.environ.get("VN_PREVOICED")
    if pv and not has_clip:
        import hashlib as _hp, tts as _tp, specials_voice as _sv
        # narrator (Vijay, 7 Dec 2026: Indian-English male – the Kannada channel's Puck voice): specials_voice.NARRATOR
        _pvsrc = {k: os.path.join(pv, _sv.nkey(t) + ".wav") for k, t in texts if t and t.strip()}
        # Vijay, 6 Dec 2026: "the sub pointers in the special news segments should be read as announcements, a bit louder …
        # like some channels do it" + "the audio can be male also, like the one we have on kannada channel" (chose: male
        # announcer for the act titles / Coming-up lines, narration stays in the Kore voice): chapter headings use the
        # male announcer clip (features/f5_voice.py, Puck clone, key md5("anncr1|"+text)) when it exists.
        _ANN = set()
        if os.environ.get("VN_FEATURE") == "1" and os.environ.get("VN_ANNOUNCER", "1") == "1":
            for k, t in texts:
                if k.startswith("h") and t and t.strip():
                    a_ = os.path.join(pv, _hp.md5((_sv.ANN_PREFIX + t.strip()).encode()).hexdigest()[:12] + ".wav")
                    if os.path.exists(a_): _pvsrc[k] = a_; _ANN.add(k)
        miss = [k for k, p_ in _pvsrc.items() if not os.path.exists(p_)]
        if not miss:
            for k, t in texts:
                if k in _pvsrc:
                    _tp._post(_pvsrc[k], os.path.join(work, k + ".wav")); f5_clean(os.path.join(work, k + ".wav"), k in _ANN)
                    # Vijay, 8 Dec 2026 20:36: "the new audio is good but a bit fast – normal reading pace": the clips are slowed here
                    # (pitch kept) so already-voiced clips need no new voicing. VN_PACE 0.92 = 8 % slower; 1 = off.
                    _pc = float(os.environ.get("VN_PACE", "0.92"))
                    if _pc < 0.999:
                        _w = os.path.join(work, k + ".wav"); _w2 = _w + ".slow.wav"
                        if subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", _w, "-filter:a", f"atempo={_pc}", _w2]).returncode == 0 and os.path.getsize(_w2) > 1000: os.replace(_w2, _w)
                else: _tp.write_clip(np.zeros(int(24000 * 0.6), dtype=np.int16), work, k)
            batched = True; engine = "f5-kore-clone" if _sv.NARRATOR == "kore" else "f5-" + _sv.NARRATOR
            print(f"Voice: free {_sv.LABEL} (F5-TTS), {len(_pvsrc)} pre-voiced clips; male announcer for {len(_ANN)} headings", flush=True)
        else:
            print(f"-> {_sv.LABEL} voice incomplete ({len(miss)} of {len(_pvsrc)} clips missing: {miss[:5]}) – usual voices", flush=True)
            if os.environ.get("VN_FEATURE") == "1":   # one free Microsoft voice for the whole Special, male if the narrator is male
                os.environ["VN_VOICE"] = _sv.EDGE_FALLBACK; print("-> fallback voice:", _sv.EDGE_FALLBACK, flush=True)
    if not has_clip and os.environ.get("VN_TTS", "auto") == "sarvam":
        # Vijay, 29 Nov 09:50: Sarvam Bulbul for a human voice. All-or-nothing: if any clip fails (no key, no credit,
        # service down) the WHOLE bulletin is read by the backup voice – never two voices in one bulletin.
        if os.path.exists(SARVAM_KEYFILE):
            try:
                print("Voice: Sarvam Bulbul", flush=True)
                engine = sarvam_all(texts, work); batched = True
            except Exception as e:
                print("-> Sarvam voice failed, using the Microsoft backup voice for the whole bulletin:", str(e)[:200], flush=True)
        else:
            print("-> no Sarvam key (SARVAM_KEY secret)", flush=True)
        if not batched:
            # Vijay, 29 Nov 10:20: Google AI Studio is now paid – the backup is the human Google voice (Kore) for the
            # WHOLE bulletin; Neerja only if Google fails too.
            os.environ["VN_TTS"] = "gemini" if os.path.exists(GEMINI_KEYFILE) else "edge"
            print(f"-> backup voice: {'Google Kore' if os.environ['VN_TTS'] == 'gemini' else 'Microsoft Neerja'}", flush=True)
    tts_mode = os.environ.get("VN_TTS", "auto")   # Vijay, 29 Nov 10:30: "try puck first" -> puck: Puck, then Sarvam Ritu, then Neerja
    if tts_mode == "puck": os.environ["VN_TTS"] = "gemini"
    if not batched and not has_clip and os.environ.get("VN_TTS", "auto") in ("auto", "gemini") and os.path.exists(GEMINI_KEYFILE):
        for attempt in range(3):   # Google "Puck" is the channel voice: try hard before falling back
            try:
                print(f"Voice: Google Gemini '{__import__('tts').GEMINI_VOICE}' (batched)…", flush=True)
                engine = synth_batch(texts, work); batched = True; break
            except Exception as e:
                daily = "per day" in str(e).lower() or "PerDay" in str(e)
                print(f"Google voice attempt {attempt+1} failed:", str(e)[:200], flush=True)
                if daily or attempt == 2:
                    break
                import time; time.sleep(300)
        if not batched:
            # Vijay (25 Nov 2026): keep the good Puck reader – never switch the whole bulletin to the
            # Microsoft voice just because a few clips are missing. Stories without a Puck recording are
            # left out; a missing intro/outro is skipped (the presenter opener and the close slide remain).
            import tts as _t
            have = _t.puck_cached(texts, work)
            keep = [i for i, _ in enumerate(cfg["stories"]) if f"h{i}" in have and f"s{i}" in have]
            if len(keep) >= int(os.environ.get("VN_MIN_PUCK_STORIES", "7")):
                dropped = len(cfg["stories"]) - len(keep)
                old_st = cfg["stories"]; cfg["stories"] = [old_st[i] for i in keep]
                sil = np.zeros(int(24000 * 0.6), dtype=np.int16)
                for k in ("intro", "outro"):
                    _t.write_clip(have.get(k, sil), work, k)
                for n, i in enumerate(keep):
                    _t.write_clip(have[f"h{i}"], work, f"h{n}"); _t.write_clip(have[f"s{i}"], work, f"s{n}")
                texts = [("intro", spoken_intro(cfg["intro"]))] + [(f"h{i}", s.get("headline_spoken") or spoken_headline(s["headline"])) for i, s in enumerate(cfg["stories"])] + [(f"s{i}", s["body"]) for i, s in enumerate(cfg["stories"])] + [("outro", cfg["outro"])]
                batched = True; engine = "gemini"
                print(f"-> Puck voice kept: {len(keep)} stories (left out {dropped} without a Puck recording; "
                      f"intro {'ok' if 'intro' in have else 'skipped'}, outro {'ok' if 'outro' in have else 'skipped'})", flush=True)
            else:
                print(f"-> only {len(keep)} stories in Puck – using the Microsoft backup voice for the whole bulletin", flush=True)
    if tts_mode == "puck" and not batched and not has_clip:
        if os.path.exists(SARVAM_KEYFILE):
            try:
                print("-> Puck not available – whole bulletin in Sarvam Ritu", flush=True)
                engine = sarvam_all(texts, work); batched = True
            except Exception as e:
                print("-> Sarvam failed too – Microsoft backup voice:", str(e)[:200], flush=True)
        if not batched: os.environ["VN_TTS"] = "edge"
    for k, txt in texts:
        p = os.path.join(work, k + ".wav")
        clip = next((os.path.join(adir, k + e) for e in (".mp4", ".mov", ".webm") if os.path.exists(os.path.join(adir, k + e))), None)
        if clip:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", clip, "-vn", "-ar", str(SR), "-ac", "1", p], check=True)
            clips[k] = clip; engine = "presenter clips"
        elif not batched:
            engine = synth(txt, p, "edge" if os.environ.get("VN_TTS", "auto") == "gemini" else os.environ.get("VN_TTS", "auto"))
        voices[k] = load(p)
    # VNN Specials (Vijay, 2 Dec 2026: "use high quality videos from official sources"): a chapter with "film"
    # {"image": <official mp4 URL>, "start", "dur", "credit"} plays that official video full screen WITH ITS OWN SOUND
    # (no voice-over, no music bed, no captions). If the film cannot be downloaded, the chapter's short body is read
    # by the bulletin voice over the same shot plan instead – the render never fails because of a film.
    for i, s in enumerate(cfg["stories"]):
        f_ = s.get("film")
        if not f_: continue
        try:
            import hashlib as _hf
            bdir = os.path.join(os.path.dirname(os.path.abspath(cfg_path)), "broll"); os.makedirs(bdir, exist_ok=True)
            src_ = os.path.join(bdir, "shot_" + _hf.md5(f_["image"].split("?")[0].encode()).hexdigest()[:12] + ".mp4")
            if not os.path.exists(src_):
                subprocess.run(["curl", "-sSfL", "-m", "300", "-A", "Mozilla/5.0", "-o", src_ + ".part", f_["image"]], check=True)
                os.replace(src_ + ".part", src_)
            fw = os.path.join(work, f"film{i}.wav")
            if f_.get("audio") == "replace":
                # 8 Dec 2026: a copyright claim ("Unshakable March") hit an official film's own soundtrack. Vijay: keep the film's sound
                # only while someone SPEAKS, replace the rest with our own music. "audio": "replace" -> film_audio.swap (original audio
                # inside the speech ranges, the original VNN march bed elsewhere). "speech": [[a, b], ...] in the film json overrides the
                # detector (seconds from the start of the cut). If speech cannot be detected, the film's own sound is kept (nothing cut).
                import film_audio as _fa
                bed_ = os.path.join(HERE, "audio2", "march_bed.wav")
                if not os.path.exists(bed_): subprocess.run([sys.executable, os.path.join(HERE, "music_march.py"), os.path.join(HERE, "audio2")], check=True)
                raw_ = os.path.join(work, f"film{i}_raw.wav")
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{float(f_.get('start') or 0):.2f}", "-i", src_, "-vn"]
                               + (["-t", f"{float(f_['dur']):.2f}"] if f_.get("dur") else [])
                               + ["-ar", str(SR), "-ac", "1", raw_], check=True)
                _rg = _fa.swap(raw_, bed_, os.path.join(work, f"film{i}_swap.wav"), [tuple(x) for x in f_["speech"]] if f_.get("speech") else None, SR)
                if _rg is not None:
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(work, f"film{i}_swap.wav"), "-af", "loudnorm=I=-20:TP=-2:LRA=11",
                                    "-ar", str(SR), "-ac", "1", fw], check=True)
                    voices[f"s{i}"] = load(fw); s["_film_ok"] = True
                    print(f"film for chapter {i + 1}: own sound kept for speech {[(round(a, 1), round(b, 1)) for a, b in _rg]}, rest replaced by the VNN march bed", flush=True)
                    continue
                print(f"film for chapter {i + 1}: speech not detected - own sound kept as it is", flush=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{float(f_.get('start') or 0):.2f}", "-i", src_, "-vn"]
                           + (["-t", f"{float(f_['dur']):.2f}"] if f_.get("dur") else [])
                           + ["-af", "loudnorm=I=-20:TP=-2:LRA=11", "-ar", str(SR), "-ac", "1", fw], check=True)
            voices[f"s{i}"] = load(fw); s["_film_ok"] = True
            print(f"film for chapter {i + 1}: {os.path.basename(src_)} {len(voices[f's{i}']) / SR:.1f}s with its own sound", flush=True)
        except Exception as e:
            print(f"film for chapter {i + 1} failed – voice-over used instead:", str(e)[:150], flush=True)
    HAS_A = len(clips) > 0
    # Vijay, 29 Nov: "before a new news segment starts add a slide saying 'wishing Vijay News all the best by Lake Botanica
    # Villa Plots by Earthenhues estates' – add audio also to this card" (a friend's good wishes, not a paid ad).
    WISH = os.environ.get("VN_WISH", "1") == "1" and os.path.exists(os.path.join(HERE, "sponsor", "lake_botanica_wish_bg.jpg"))
    wish_v = None
    if WISH:
        wp = os.path.join(work, "wish_earthenhues_vnn.wav")   # VNN rebrand: new file names so no old "Vijay News" recording is reused
        try:
            rec = os.path.join(HERE, "sponsor", "earthenhues_wish_voice_vnn.wav")   # pre-recorded line (Puck), if present
            if os.path.exists(rec): wp = rec
            elif not os.path.exists(wp):
                synth("Wishing VNN all the very best, from Lake Botanica Villa Plots, by Earthen Hues Estates.", wp, os.environ.get("VN_TTS", "auto"))
            wish_v = load(wp)
        except Exception as e:
            print("wish card voice failed (card shown with music only):", str(e)[:120], flush=True)
    AH = 860  # presenter height on screen
    readers = {}
    def anchor_frame(k, lt):
        if k not in clips: return None
        if k not in readers: readers[k] = Anchor(clips[k], AH)
        return readers[k].at(lt)
    dur = lambda x: len(x) / SR

    # VNN Specials (Vijay, 6 Dec 2026: "sub pointers … should be read as announcements, a bit louder"): every act card
    # SPEAKS its heading ("Act two. The fear in the South.") in the male announcer voice, louder than the narration.
    SPEC_AUD = os.environ.get("VN_FEATURE") == "1" and os.environ.get("VN_SPECIAL_LOOK", "1") == "1" and os.environ.get("VN_ANNOUNCE_CARDS", "1") == "1"
    ANN_AT, ANN_GAIN = 0.75, float(os.environ.get("VN_ANN_GAIN", "1.35"))
    # Vijay, 7 Dec 2026 13:09: "whenever you are using original video from the source, let the video also play for 3-5 seconds
    # with its own original audio and then the narration continue. make it a rule." – RULE 2m (CHANNEL_RULES.md): when a story's
    # first picture is an official video (credited, with sound), it plays 3–5 s (VN_LEAD_SECS, default 4) WITH ITS OWN SOUND first
    # (no voice-over, no music bed, no captions), then the narration starts and the pictures carry on. s["_lead"] = seconds,
    # s["_lead_audio"] = the clip's own audio. A clip with no audible sound, a slowed clip, or one shorter than 3 s gets no lead.
    # Nothing here can fail the render.
    # Vijay, 30 Dec 2026 08:35 (+08:38 "same for English too"): government / police / official-body videos play with their own sound for a good
    # 5-10 s (default 7, VN_LEAD_SECS), then the narration; NEVER for sports or entertainment owners (BCCI, ICC, IPL, clubs, films, studios, channels ...).
    _LEAD_NO = re.compile(r"(?i)\b(bcci|icc|ipl|fifa|fide|cricket|football|hockey|kabaddi|olympic\w*|club|league|federation|sports?|films?|movies?|cinema|studios?|"
                          r"productions?|music|records|colou?rs|hotstar|netflix|prime video|bigg boss|tv|channel|entertainment|rcb|csk|mi)\b")
    _LEAD_YES = re.compile(r"(?i)(police|government|govt|ministry|minister|chief minister|\bcm\b|prime minister|\bpmo\b|\bpib\b|authority|corporation|municipal|\bbbmp\b|\bgba\b|"
                           r"greater bengaluru|district|department|commissioner|army|navy|air force|coast guard|\bdrdo\b|\bisro\b|\bnasa\b|\besa\b|\bwho\b|\bun\b|\brbi\b|\bsebi\b|"
                           r"election commission|court|metro|railway|airport|\bbmrcl\b|fire|health|council|secretariat|president|governor|embassy|\bmea\b|\bnhai\b|\bdgca\b|\bcbi\b|\bed\b|\bniti\b|\biisc\b|\biit\b|\bcsir\b|\bicmr\b)")
    def _lead_owner_ok(credit):
        o = re.sub(r"\s*[•|].*$", "", credit or "")
        return bool(_LEAD_YES.search(o)) and not _LEAD_NO.search(o)
    if os.environ.get("VN_LEAD", "1") == "1" and not HAS_A and os.environ.get("VN_WISH_ONLY") != "1":
        import hashlib as _hl
        for i, s in enumerate(cfg["stories"]):
            try:
                if s.get("film") or s.get("broll") or not s.get("shots"): continue
                sh = institution_shot(s.get("body", ""), s["shots"][0]); img = (sh or {}).get("image") or ""
                cr = (sh or {}).get("credit") or ""
                if not img.startswith("https://") or ".mp4" not in img.split("?")[0] or not cr or cr.startswith("VNN"): continue
                if not _lead_owner_ok(cr): print(f"lead for story {i + 1}: owner '{cr[:50]}' is not government/police/official - no own-sound lead", flush=True); continue
                if float(sh.get("slow") or 1) != 1: continue
                cdir_ = os.path.dirname(os.path.abspath(cfg_path)); os.makedirs(os.path.join(cdir_, "broll"), exist_ok=True)
                dest = os.path.join(cdir_, "broll", "shot_" + _hl.md5((img if "?image=" in img else img.split("?")[0]).encode()).hexdigest()[:12] + ".mp4")
                if not os.path.exists(dest):
                    r = subprocess.run(["curl", "-sSfL", "-m", "90", "-A", "Mozilla/5.0", "-o", dest + ".part", img])
                    if r.returncode == 0 and os.path.exists(dest + ".part") and os.path.getsize(dest + ".part") > 5000: os.replace(dest + ".part", dest)
                if not os.path.exists(dest): continue
                pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_type", "-of", "csv=p=0", dest], capture_output=True, text=True)
                if "audio" not in pr.stdout: continue
                ss_ = float(sh.get("start") or 0)
                pd = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dest], capture_output=True, text=True)
                avail = float(pd.stdout.strip() or 0) - ss_
                if sh.get("dur"): avail = min(avail, float(sh["dur"]))
                lead = min(10.0, max(5.0, float(os.environ.get("VN_LEAD_SECS", "7"))), avail - 0.2)
                if lead < 3.0: continue
                lw = os.path.join(work, f"lead{i}.wav")
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ss_:.2f}", "-i", dest, "-vn", "-t", f"{lead:.2f}",
                                "-af", f"afade=t=in:d=0.12,afade=t=out:st={lead - 0.35:.2f}:d=0.35", "-ar", str(SR), "-ac", "1", lw], check=True)
                vd = subprocess.run(["ffmpeg", "-i", lw, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
                mv = re.search(r"mean_volume:\s*(-?[\d.]+) dB", vd)
                if not mv or float(mv.group(1)) < -45: print(f"lead for story {i + 1}: clip is silent – no lead", flush=True); continue
                s["_lead"] = round(lead, 2); s["_lead_audio"] = load(lw)
                print(f"lead for story {i + 1}: {lead:.1f}s of the official video with its own sound, then the narration", flush=True)
            except Exception as e:
                print(f"lead for story {i + 1} skipped:", str(e)[:150], flush=True)
    # timeline: (kind, start, length, data)
    tl, t = [], 0.0
    # Vijay, 30 Dec 2026 08:33: the VNN network slide is not shown before the news (it stays at the end). A Specials programme title card (SPEC) is kept.
    SKIP_OPEN = not (os.environ.get("VN_FEATURE") == "1" and os.environ.get("VN_SPECIAL_LOOK", "1") == "1")
    if not SKIP_OPEN: tl.append(("open", t, OPEN_LEN, None)); t += OPEN_LEN
    tl.append(("list", t, dur(voices["intro"]) + 1.2, None)); t_voice = {"intro": t + 0.4}; t += tl[-1][2]
    # Vijay, 3 Dec 2026: "so many pointers, approx 20 pointers one by one makes user bored … only few top points …
    # waiting for the detailed news is so long people lose interest" – the headline roll reads only the TOP few stories
    # (BREAKING first, as ordered in bulletin.json), then the detailed news starts. VN_ROLL_MAX=0 → all (old behaviour).
    # Vijay, 4 Dec 2026 14:47: "headline shows only 4 points, it should show minimum 6-8 important trending stories … the short
    # points I mentioned were for special stories, not the regular news bulletin" → regular bulletin default 8; Specials keep 3 (english-features.yml).
    ROLL_MAX = int(os.environ.get("VN_ROLL_MAX", "8")) or len(cfg["stories"])
    for i, s in enumerate(cfg["stories"][:ROLL_MAX]):
        tl.append(("roll", t, dur(voices[f"h{i}"]) + float(os.environ.get("VN_ROLL_HOLD", "1.4")), i)); t_voice[f"h{i}"] = t + 0.18; t += tl[-1][2]
    segkey = lambda x: re.sub(r"\s*news$", "", (x or "").strip().lower())   # "National" == "National News"
    for i, s in enumerate(cfg["stories"]):
        if WISH and os.environ.get("VN_WISH_IN_BULLETIN") == "1" and (i == 0 or segkey(cfg["stories"][i - 1].get("section")) != segkey(s.get("section"))):
            WL = (dur(wish_v) if wish_v is not None else 3.5) + 1.6
            tl.append(("wish", t, WL, i)); t_voice[f"wish{i}"] = t + 0.6; t += WL
        STING = float(os.environ.get("VN_STING", "3.7"))
        if SPEC_AUD: STING = max(STING, ANN_AT + dur(voices[f"h{i}"]) + 0.9)   # the act card waits for its spoken announcement
        tl.append(("sting", t, STING, i)); t += STING
        _ld = cfg["stories"][i].get("_lead", 0.0)   # RULE 2m: the official video's own sound plays first
        tl.append(("story", t, dur(voices[f"s{i}"]) + 1.0 + _ld, i)); t_voice[f"s{i}"] = t + 0.35 + _ld; t += tl[-1][2]
    tl.append(("close", t, dur(voices["outro"]) + 6.5, None)); t_voice["outro"] = t + 0.4; t += tl[-1][2]
    # VNN Specials: YouTube chapters (Vijay, 2 Dec 20:09: "optimise each video for organic searches") – one chapter per
    # story card, times shifted later by the presenter opener (add_opener writes opener_shift.txt)
    _chapters = [(st_, cfg["stories"][d_]["headline"]) for k_, st_, ln_, d_ in tl if k_ == "sting"]
    CLOSE = tl[-1]
    sig_p = os.path.join(HERE, os.environ.get("VN_MUSIC", "audio2"), "signature.wav")
    sig_m = load(sig_p) if os.path.exists(sig_p) else None
    if sig_m is not None:   # end card: "A VIJAY MELPAL PRODUCTION" in big gold letters with signature music
        tl.append(("credit", t, len(sig_m) / SR, None)); t += tl[-1][2]
    # Vijay, 29 Nov 07:15: "the earthenhues card is appearing repeatedly, it should appear once in 30 min" – the card
    # is no longer inside the bulletin; VN_WISH_ONLY=1 renders it alone (wish.mp4) and the stream plays it once per
    # ~30-minute cycle (server/stream.sh).
    WISH_ONLY = os.environ.get("VN_WISH_ONLY") == "1"
    if WISH_ONLY:
        WL = (dur(wish_v) if wish_v is not None else 3.5) + 1.6
        tl = [("wish", 0.0, WL, 0)]; t_voice = {"wish0": 0.6}; t = WL; CLOSE = ("close", -999.0, 0.0, None)
    total = t
    CLOSE_HIT = CLOSE[2] - 7.5 + 8 * 60 / 140  # outro music final impact (music2)
    HITS = ([] if SKIP_OPEN else [HIT1, HIT2]) + [st + 0.05 for k, st, ln, d in tl if k in ('sting', 'roll')] + [CLOSE[1] + CLOSE_HIT] + \
           [st + 1.0 for k, st, ln, d in tl if k == "credit"]

    mix = np.zeros((int(total * SR) + SR, 2), np.float32)
    def put(sig, at, g):
        if at < 0: sig = sig[int(-at * SR):]; at = 0
        i = int(at * SR); j = min(len(mix), i + len(sig)); mix[i:j] += sig[:j - i] * g
    if not WISH_ONLY and not SKIP_OPEN: put(intro_m, 0, 0.95)
    for kind, st, ln, d in tl:
        if kind == "sting": put(breaking_m if _isbrk(cfg["stories"][d]) else sting_m, st - 0.6, 0.75)
        if kind == "sting" and SPEC_AUD and not os.environ.get("VN_NOVOICE"):
            put(voices[f"h{d}"], st + ANN_AT, float(os.environ.get("VN_VOICE_GAIN", "1.3")) * ANN_GAIN)
        # Vijay, 3 Dec 2026: "audio glitch, in the beginning of the pointer there is something sounding like 'cool'" – the
        # full sting's tom + brass stab landed 0.15 s before each headline voice and read as a spoken "cool". The headline
        # roll now gets only the start of the sting's whoosh (first 0.3 s, before the toms, faded out), ending as the card
        # slides in – nothing musical sits under the first word.
        # Vijay, 23 Dec 2026 13:50: "each news point there is a background music n a beat comes. Use the same what Kannada channel does"
        # -> the FULL sting under every headline pointer, exactly like kannada/make_bulletin.py (st - 0.62, gain 0.55). This replaces the
        # 3 Dec short-whoosh-only rule (roll_m); if the "cool" sound before the first word returns, tell Vijay before changing it back.
        if kind == "roll": put(sting_m, st - 0.62, 0.55)
        if kind == "wish":
            put(sting_m, st - 0.6, 0.55)
            n = int(ln * SR); reps = np.tile(bed_m, (n // len(bed_m) + 1, 1))[:n]
            fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.4 * SR))[:, None]
            put(reps * fade, st, float(os.environ.get("VN_BED", "0.18")))
        if kind in ("story", "sting") and not (kind == "story" and cfg["stories"][d].get("_film_ok")):
            _ld = cfg["stories"][d].get("_lead", 0.0) if kind == "story" else 0.0   # no bed under the official video's own sound
            n = int((ln - _ld) * SR); reps = np.tile(bed_m, (n // len(bed_m) + 1, 1))[:n]
            fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.4 * SR))[:, None]
            put(reps * fade, st + _ld, float(os.environ.get("VN_BED", "0.18")))
        if kind == "story" and cfg["stories"][d].get("_lead_audio") is not None:
            put(cfg["stories"][d]["_lead_audio"], st + 0.1, float(os.environ.get("VN_LEAD_GAIN", "1.0")))
    # Vijay, 23 Dec 2026 10:17: "background music during bulletin highlights error - check how kannada channel does this and do
    # the same way". The 19 Dec "one continuous bed at 0.85" experiment is gone. Headline block = EXACTLY the Kannada channel's
    # way (kannada/make_bulletin.py): every list card and every headline pointer carries its OWN looped bed, 0.4 s fades at both
    # ends, gain VN_BED_HL (default 0.24, same as Kannada's VN_BED) and x0.7 under a headline pointer ("roll").
    for kind, st, ln, d in tl:
        if kind in ("list", "roll"):
            n = int(ln * SR); reps = np.tile(bed_m, (n // len(bed_m) + 1, 1))[:n]
            fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.4 * SR))[:, None]
            put(reps * fade, st, float(os.environ.get("VN_BED_HL", "0.24")) * (0.7 if kind == "roll" else 1.0))
    # the outro (7.5 s) ends exactly where the end card's signature starts – it used to run 0.5 s into it (overlap)
    put(outro_m, CLOSE[1] + CLOSE[2] - len(outro_m) / SR, 0.9)
    for kind, st, ln, d in tl:
        if kind == "credit":   # Vijay, 29 Nov 07:59: brand BGM under "A VIJAY MELPAL PRODUCTION", slightly higher
            put(sig_m, st, CREDIT_SIG_GAIN)
            n = len(sig_m); put(np.tile(bed_m, (n // len(bed_m) + 1, 1))[:n] * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.5 * SR))[:, None], st, CREDIT_BED_GAIN)
    for k, st in list(t_voice.items()):
        if k.startswith("wish"):
            if wish_v is not None: put(wish_v, st, float(os.environ.get("VN_VOICE_GAIN", "1.3")))
            del t_voice[k]
    for k, st in t_voice.items(): put(voices[k], st, 0.0 if os.environ.get("VN_NOVOICE") else float(os.environ.get("VN_VOICE_GAIN", "1.3")) * (ANN_GAIN if SPEC_AUD and k.startswith("h") else 1.0))   # Vijay, 27 Nov: "keep announcements slightly high"
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    _end_fade(mix, total, SR)
    wavfile.write(os.path.join(work, "mix.wav"), SR, (mix * 32767).astype(np.int16))

    # ------------------------------------------------ graphics
    bg = make_bg()
    # VNN rebrand (Vijay, 30 Nov 2026): "VNN" on small elements (corner bug), "VNN – Vijay News Network" on the intro
    # and end slates. LOGO = the full slate lockup (VNN ENGLISH over VIJAY NEWS NETWORK), BUG = the corner bug.
    LOGO = brand.full(300); BUG = brand.bug(62); WM_BIG = brand.full(300); LOGO_CLOSE = brand.full(250)
    def _txtimg(s_, size_, fill_=WHITE):
        w_ = int(text_w(s_, size_)) + 24; im_ = Image.new("RGBA", (w_, int(size_ * 1.7)), (0, 0, 0, 0))
        draw_text(ImageDraw.Draw(im_), w_ // 2, int(size_ * 0.85), s_, size_, fill=fill_, anchor="m"); return im_
    WM_OPEN = _txtimg("LIVE 24x7", 64)
    stories = cfg["stories"]
    IG_H = {"draw_text": draw_text, "text_w": text_w}
    for _s in stories: _s["_infos"] = infographic.compile(_s) if infographic else []   # infographics (10 Dec 2026)
    tick_txt = "   •   ".join(s["headline"] for s in stories) + "   •   "
    tw = int(text_w(tick_txt, 36)) + 10
    TICK_PX = 5   # Vijay, 28 Nov: "the news strip … breaking n cuts" – exactly 5 px every frame (125 px/s), no 5/6 px judder
    tick = Image.new("RGB", (tw * 2 + 10, 64), (255, 255, 255)); td = ImageDraw.Draw(tick)
    for k in range(2): draw_text(td, k * tw, 46, tick_txt, 36, fill=NAVY)

    chrome = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(chrome)
    chrome.alpha_composite(BUG, (60, 50))   # VNN corner bug (same corner and footprint as the old logo)
    # Vijay, 6 Dec 2026: "these specials should be played as a separate programme, not with the regular bulletin" +
    # "visuals … world class … text, banners … should become USPs" – a VNN Special has its OWN programme look:
    # no HEADLINES ticker, no LIVE news strip, a gold SPECIAL tag on the bug and a slim cinematic programme band
    # with the Special's title. (VN_SPECIAL_LOOK=0 → the old bulletin look.)
    SPEC = os.environ.get("VN_FEATURE") == "1" and os.environ.get("VN_SPECIAL_LOOK", "1") == "1"
    SPEC_TITLE = (cfg.get("feature") or {}).get("title", "")
    if SPEC:
        import special_fx as _sfx
        chrome = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(chrome)
        # Vijay, 8 Dec 2026: "the label on the top left says 'VNN special…' should be removed and the bottom left label is fine,
        # arrange or summarise both labels in one, that the bottom left label" – no bug / SPECIAL tag / act label top-left in a
        # Special any more; the bottom-left programme band carries VNN SPECIAL | title | act (special_fx.band_act).
        # Vijay, 7 Dec 2026: "the special segment news text appearing at the bottom of the screen is overlapping the other
        # scroll bar text. Fix it properly" – the live stream (server/stream.sh) draws its LIVE | date | time IST | www.vnn.media
        # strip over the bottom 47 px (x 16–750) of EVERY video. Like the news bulletin, a Special now keeps that row for it:
        # a navy base row (H-50..H) with the AI label on the right (rule 4g) and a baked "VNN SPECIAL | site" strip on the left
        # (seen off-stream, e.g. YouTube; covered exactly by the live strip on air); the programme band sits ABOVE it.
        SB = 50   # height of the reserved bottom row
        _g = np.zeros((H, W), np.uint8); _g[H - 210:, :] = (np.linspace(0, 1, 210) ** 1.6 * 205).astype(np.uint8)[:, None]
        chrome.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(_g, "L")]))
        cd.rectangle((0, H - SB, W, H), fill=NAVY); cd.rectangle((0, H - SB - 2, W, H - SB), fill=GOLD)
        chrome.alpha_composite(BUG, (60, 50))   # Vijay, 18 Dec 2026 17:57: "VNN logo disappears in the special program" – the VNN corner logo stays on screen in every Special (logo only: no SPECIAL tag / act label, 8 Dec)
        _site = brand.WEBSITE.replace("https://", "").replace("http://", "").rstrip("/")
        _lw = text_w("LIVE", 22) + 30; _st = "VNN SPECIAL  |  " + _site; _sw2 = text_w(_st, 22) + 28
        cd.rectangle((24, H - 40, 24 + _lw, H - 10), fill=(225, 29, 46)); draw_text(cd, 24 + _lw // 2, H - 17, "LIVE", 22, anchor="m")
        cd.rectangle((24 + _lw, H - 40, 24 + _lw + _sw2, H - 10), fill=(11, 26, 58)); draw_text(cd, 24 + _lw + 14, H - 17, _st, 22, bold=True)
        cd.text((W - 60, H - SB // 2), "Fully AI-produced • AI voice • official visuals credited", font=_sfx.F("600", 22), fill=(205, 212, 230), anchor="rm")   # rule 4g: AI label always visible
        _by = H - SB - 42   # programme band centre, above the reserved row
        _pw = int(_sfx.F("800", 24).getlength("VNN SPECIAL")) + 36
        cd.rectangle((60, _by - 19, 60 + _pw, _by + 19), fill=RED); cd.text((60 + _pw // 2, _by), "VNN SPECIAL", font=_sfx.F("800", 24), fill=WHITE, anchor="mm")
        cd.rectangle((60 + _pw, _by - 19, 60 + _pw + 4, _by + 19), fill=GOLD)
        _ttl = SPEC_TITLE.upper()[:90]
        cd.text((60 + _pw + 24, _by), _ttl, font=_sfx.F("600", 24), fill=(235, 238, 246), anchor="lm")
        SPEC_ACT_X = int(60 + _pw + 24 + _sfx.F("600", 24).getlength(_ttl) + 22); SPEC_ACT_Y = _by - 19   # act segment after the title
        open("strip_stamp.txt", "w").write("VNN SPECIAL  |  " + brand.WEBSITE.replace("https://", "").replace("http://", "").rstrip("/"))
    # Kannada rulebook 2d: never bake a fixed date into the top-right corner (it stays clear); the "UPDATED" stamp shows the time
    if not SPEC:
        cd.rectangle((0, H - 110, W, H - 46), fill=WHITE); cd.rectangle((0, H - 46, W, H), fill=NAVY)
        cd.rectangle((0, H - 110, 290, H - 46), fill=RED); draw_text(cd, 145, H - 64, "HEADLINES", 34, anchor="m")
        cd.rectangle((0, H - 112, W, H - 108), fill=GOLD)
    if not SPEC: draw_text(cd, W - 60, H - 14, ("Fully AI-produced news channel • AI presenter & voice" if HAS_A else "Fully AI-produced news channel • AI voice • Illustrative graphics"), 22, fill=GREY, bold=False, anchor="r")
    # Vijay, 28 Nov 18:49: "change it to LIVE as we did in kannada channel" – red LIVE | date | channel line, like the
    # Kannada strip. The cloud stream copies the video without re-drawing it, so a clock time would freeze at the
    # render time; the strip shows the date (IST) instead of a frozen time.
    if os.environ.get("VN_STAMP", "1") == "1" and not SPEC:
        import datetime as _d2
        now_ = _d2.datetime.now(_d2.timezone(_d2.timedelta(hours=5, minutes=30)))
        _ds = os.environ.get("VN_STAMP_DATE") or now_.strftime("%d-%m-%Y")   # midnight edition passes tomorrow's date
        try: _day = _d2.datetime.strptime(_ds, "%d-%m-%Y").strftime("%A").upper()
        except Exception: _day = now_.strftime("%A").upper()
        # Vijay, 5 Dec 18:01: date, DAY and website on the strip (the live clock on the Oracle A1 server adds the ticking time)
        stamp_ = _ds + "  |  " + _day + "  |  " + brand.WEBSITE.replace("https://", "").replace("http://", "").rstrip("/")
        if os.environ.get("VN_FEATURE") == "1":   # Vijay, 5 Dec 15:43 "date still 3 December": a Special replays for days, so it carries NO date or day
            stamp_ = "VNN SPECIAL  |  " + brand.WEBSITE.replace("https://", "").replace("http://", "").rstrip("/")
        try: open("strip_stamp.txt", "w").write(stamp_)   # read by qc.py section 5 (date QC)
        except Exception: pass
        lw = text_w("LIVE", 22) + 30; sw_ = text_w(stamp_, 22) + 28
        cd.rectangle((24, H - 40, 24 + lw, H - 10), fill=(225, 29, 46)); draw_text(cd, 24 + lw // 2, H - 17, "LIVE", 22, anchor="m")
        cd.rectangle((24 + lw, H - 40, 24 + lw + sw_, H - 10), fill=(11, 26, 58)); draw_text(cd, 24 + lw + 14, H - 17, stamp_, 22, bold=True)

    def base(t, with_chrome=True, ticker=True):
        off = int((t * 18) % 600); fr = bg.crop((off, 0, off + W, H)).convert("RGBA")
        if with_chrome:
            fr.alpha_composite(chrome)
            if ticker and not SPEC:
                o = (int(round(t * FPS)) * TICK_PX) % tw; fr.paste(tick.crop((o, 0, o + W - 300, 64)), (300, H - 110))
        return fr

    # per-story AI visuals: "broll" in bulletin.json = path to a short .mp4 or an image (relative to bulletin.json)
    brolls = {}
    FULLB = os.environ.get("VN_BROLL_FULL", "1") == "1"   # Vijay, 26 Nov: show the story video full screen
    if not HAS_A:
        cdir = os.path.dirname(os.path.abspath(cfg_path))
        import pixabay_vis as _px
        _used = set(); BSRC = {}
        for i, s in enumerate(stories):
            # Vijay, 28 Nov: "the script and video images at the backend must match" – per-line shot plan (Kannada rulebook 2)
            if s.get("shots") and not s.get("broll") and FULLB:
                import hashlib as _h; sp_, st_, kd_, cr_ = [], [], [], []
                body_ = s.get("body", ""); n_ = max(1, len(body_))
                os.makedirs(os.path.join(cdir, "broll"), exist_ok=True)
                cardpos_ = []   # (index in sp_, card spec): redrawn below as a lower-third OVER a picture (Vijay, 8 Dec 2026)
                for sh in s["shots"][:int(os.environ.get("VN_MAX_SHOTS", "6"))]:   # VNN Specials: longer chapters, more shots
                    sh = institution_shot(s.get("body", ""), sh)   # named institution -> its official visual (30 Nov)
                    p_ = None; kind_ = "pixabay"; card_spec_ = None
                    img = (sh or {}).get("image")
                    if img:
                        if img.startswith("https://"):
                            ext = ".mp4" if ".mp4" in img.split("?")[0] else ".jpg"
                            dest = os.path.join(cdir, "broll", "shot_" + _h.md5((img if "?image=" in img else img.split("?")[0]).encode()).hexdigest()[:12] + ext)
                            if not os.path.exists(dest):
                                r = subprocess.run(["curl", "-sSfL", "-m", "90", "-A", "Mozilla/5.0", "-o", dest + ".part", img])
                                if r.returncode == 0 and os.path.exists(dest + ".part") and os.path.getsize(dest + ".part") > 5000: os.replace(dest + ".part", dest)
                            # 9 Dec 2026: a site can answer a photo URL with a web page (rajnathsingh.in did) – a ".jpg" that is
                            # not an image crashed the whole Special render. Every downloaded photo is opened once here; a file
                            # that is not a picture is dropped and the line keeps the previous picture.
                            if ext == ".jpg" and os.path.exists(dest):
                                try:
                                    with Image.open(dest) as _im: _im.verify()
                                except Exception:
                                    print("not an image, shot skipped:", img[:90], flush=True); os.remove(dest)
                            if os.path.exists(dest): p_ = dest
                        else:
                            q_ = img if os.path.isabs(img) else os.path.join(cdir, img)
                            if os.path.exists(q_): p_ = q_
                        kind_ = "official" if sh.get("credit") else "ai"
                        if p_ and p_.lower().endswith((".jpg", ".jpeg", ".png")) and os.environ.get("VN_BLUR_SENSITIVE", "1") == "1":
                            try:   # Vijay, 8 Dec 2026: death / crime stories show the original photo with the face blurred
                                import cards as _cb
                                if _cb.should_blur(s, sh): p_ = _cb.blur_faces(p_)
                            except Exception as e: print("blur skipped:", e, flush=True)
                        # "start": seconds to skip at the head of an official video (studio logo / intro swirl), so the
                        # line opens on the real footage (Vijay, 29 Nov: Ramayana clips opened on DNEG's logo intro)
                        # "dur": keep only that many seconds (the part showing the place itself); "slow": play it slower
                        # so a short official aerial covers the line without a visible loop (30 Nov institution library)
                        if p_ and p_.endswith(".mp4") and (float(sh.get("start") or 0) > 0 or sh.get("dur") or sh.get("slow")):
                            ss_ = float(sh.get("start") or 0); du_ = float(sh.get("dur") or 0); sl_ = float(sh.get("slow") or 1)
                            cut_ = p_[:-4] + f"_ss{ss_:g}_d{du_:g}_x{sl_:g}.mp4"
                            if not os.path.exists(cut_):
                                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ss_:.2f}", "-i", p_, "-an"]
                                               + (["-t", f"{du_:.2f}"] if du_ else []) + (["-vf", f"setpts={sl_:g}*PTS"] if sl_ != 1 else []) + [
                                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", cut_])
                            if os.path.exists(cut_) and os.path.getsize(cut_) > 5000: p_ = cut_
                    elif sh.get("fx"):
                        # Vijay, 6 Dec 2026 ("graphics … world class"): animated VNN data graphic (special_fx.py) for this line
                        try:
                            import special_fx as _sfx2
                            dest = os.path.join(cdir, "broll", "fx" + _h.md5(open(_sfx2.__file__, "rb").read()).hexdigest()[:6] + "_" + _h.md5(json.dumps(sh["fx"], sort_keys=True).encode()).hexdigest()[:12] + ".mp4")
                            if not os.path.exists(dest): _sfx2.render(sh["fx"], dest)
                            p_ = dest; kind_ = "official"; sh = dict(sh); sh["credit"] = sh.get("credit") or "VNN Graphics"
                        except Exception as e: print("fx skipped:", e, flush=True)
                    elif sh.get("card"):
                        # 5 Dec 2026 (QC upgrade): no real picture for this line -> our own information card (cards.py),
                        # credited "VNN Graphics" – never place scenery or a stock clip that only shares a word
                        try:
                            import cards as _cards
                            dest = os.path.join(cdir, "broll", "card_" + _h.md5(json.dumps(sh["card"], sort_keys=True).encode()).hexdigest()[:12] + ".png")
                            if not os.path.exists(dest): _cards.make_card(sh["card"], dest)
                            p_ = dest; kind_ = "official"; sh = dict(sh); sh["credit"] = sh.get("credit") or "VNN Graphics"; card_spec_ = sh["card"]
                        except Exception as e: print("card skipped:", e, flush=True)
                    elif sh.get("query"):
                        # geography: a line that names a foreign place may show that place even inside an Indian story
                        s["place_query_active"] = any(f_ in sh["query"].lower() for f_ in _px.FOREIGN_TAGS)
                        try: p_, _k = _px.fetch(s, _used, os.path.join(cdir, "broll"), want_video=True, photos=True, qlist=[sh["query"]], need=sh.get("need"), context=_line_sentence(s.get("body", ""), sh.get("line", "")))
                        except Exception as e: print("shot skipped:", e, flush=True)
                    if p_:
                        pos = body_.find((sh.get("line") or "").strip()[:25]) if sh.get("line") else -1
                        if card_spec_: cardpos_.append((len(sp_), card_spec_))
                        sp_.append(p_); st_.append(pos / n_ if pos >= 0 else None); kd_.append(kind_); cr_.append((sh["credit"] if sh["credit"].startswith("VNN") else ("Video: " if ".mp4" in (sh.get("image") or "").split("?")[0] else "Photo: ") + sh["credit"]) if kind_ == "official" and sh.get("credit") else None)
                        if kind_ == "official" and not s.get("credit"): s["credit"] = "Photo: " + sh["credit"]
                s.pop("place_query_active", None)
                if cardpos_ and sp_ and os.environ.get("VN_CARD_OVER_PICTURE", "1") == "1":
                    # Vijay, 8 Dec 2026 08:09: "a lot of text slides … annoying … show these pointers at the bottom of the visuals".
                    # Background = (1) a picture of the SAME story (official photo / still of its own clip); (2) for a story that is not
                    # death/crime/disaster, a topic clip of the usual relevance-checked stock fetch; (3) our own backdrop with a big
                    # faint topic icon. The words become a lower-third strap (cards.py).
                    try:
                        import cards as _cards2
                        _ci = {c_[0] for c_ in cardpos_}; bg_ = None
                        for k_, pth_ in enumerate(sp_):
                            if k_ in _ci: continue
                            if pth_.lower().endswith((".jpg", ".jpeg", ".png")): bg_ = pth_; break
                            if pth_.lower().endswith(".mp4"):
                                st2_ = _px.still_from_video(pth_)
                                if st2_: bg_ = st2_; break
                        if bg_ and _cards2.SENSITIVE.search(" ".join([s.get("headline", "")] + re.split(r"(?<=[.!?])\s+", s.get("body", ""))[:2])): bg_ = _cards2.blur_faces(bg_)   # faces of death / crime stories are blurred
                        if bg_ is None and not _cards2.SENSITIVE.search(" ".join([s.get("headline", "")] + re.split(r"(?<=[.!?])\s+", s.get("body", ""))[:2])):
                            try:
                                pth2_, kd2_ = _px.fetch(s, _used, os.path.join(cdir, "broll"), want_video=True)
                                if pth2_: bg_ = _px.still_from_video(pth2_) if pth2_.lower().endswith(".mp4") else pth2_
                            except Exception as e: print("card backdrop stock skipped:", e, flush=True)
                        # Vijay, 8 Dec 2026 12:54: still plain slides on the live stream -> no real picture found = an AI
                        # illustrative picture (ai_vis.py, up to 3 per story, cycled over its cards), labelled as such;
                        # the navy icon backdrop is only the last resort if the AI service is unreachable.
                        ai_ = {}; pxk_ = set()
                        if bg_ is None and not _cards2.SENSITIVE.search(" ".join([s.get("headline", "")] + re.split(r"(?<=[.!?])\s+", s.get("body", ""))[:2])):
                            # Vijay, 8 Dec 12:56 "we have Pixabay and others": relaxed Pixabay pass for each distinct line (topic words of the
                            # line, then of the headline) BEFORE any AI picture; still relevance-scored, stills of clips accepted
                            try:
                                _stop = {"the", "and", "for", "with", "from", "that", "this", "new", "after", "over", "into", "its", "are", "has", "will", "says", "say", "plan", "plans"}
                                def _kw(txt, n): return " ".join([w for w in re.findall(r"[A-Za-z]{4,}", txt) if w.lower() not in _stop][:n])
                                got_ = {}
                                for ix_, spec_ in cardpos_:
                                    key_ = spec_.get("title", "")
                                    if key_ in got_: ai_[ix_] = got_[key_]; pxk_.add(ix_); continue
                                    if len(got_) >= 3: break
                                    ql_ = [q for q in (_kw(spec_.get("title", ""), 3), _kw(spec_.get("title", "") + " " + spec_.get("label", ""), 2), _kw(s.get("headline", ""), 3), _kw(s.get("headline", ""), 2)) if q]
                                    pp_, kk_ = _px.fetch(s, _used, os.path.join(cdir, "broll"), want_video=True, photos=True, qlist=ql_, context=s.get("headline", "") + " " + spec_.get("title", ""))
                                    if pp_:
                                        pp_ = _px.still_from_video(pp_) if pp_.lower().endswith(".mp4") else pp_
                                        if pp_: got_[key_] = pp_; ai_[ix_] = pp_; pxk_.add(ix_)
                            except Exception as e: print("relaxed pixabay skipped:", e, flush=True)
                        wcr_ = {}
                        if bg_ is None and os.environ.get("VN_COMMONS", "1") == "1" and not _cards2.SENSITIVE.search(" ".join([s.get("headline", "")] + re.split(r"(?<=[.!?])\s+", s.get("body", ""))[:2])):
                            # real, freely licensed photos (Wikimedia Commons) for lines Pixabay could not cover; credited on screen
                            try:
                                import ai_vis as _aic
                                _g = {"india", "indian", "news", "says", "with", "from", "that", "this", "after", "over", "plan", "plans", "deal", "talks"}
                                ents_ = [w for w in re.findall(r"[A-Z][A-Za-z]{3,}", s.get("headline", "")) if w.lower() not in _g][:4] or [w for w in re.findall(r"[A-Za-z]{5,}", s.get("headline", "")) if w.lower() not in _g][:3]
                                gotc_ = {}
                                for ix_, spec_ in cardpos_:
                                    if ix_ in pxk_ or not ents_: continue
                                    if "c" in gotc_ and len(gotc_) >= 4: pass
                                    key_ = spec_.get("title", "")
                                    if key_ in gotc_: pth_, cr0_ = gotc_[key_]
                                    elif len(gotc_) >= 2: continue
                                    else:
                                        pth_, cr0_ = _aic.commons(" ".join(ents_[:3]) + " " + " ".join(re.findall(r"[A-Za-z]{5,}", key_)[:2]), os.path.join(cdir, "broll"), must=ents_)
                                        gotc_[key_] = (pth_, cr0_)
                                    if pth_: ai_[ix_] = pth_; wcr_[ix_] = cr0_
                            except Exception as e: print("commons pass skipped:", e, flush=True)
                        if bg_ is None and os.environ.get("VN_AI_VIS", "1") == "1":
                            try:
                                import ai_vis as _ai
                                sens_ = bool(_cards2.SENSITIVE.search(" ".join([s.get("headline", "")] + re.split(r"(?<=[.!?])\s+", s.get("body", ""))[:2])))
                                uniq_ = []
                                for ix_, spec_ in cardpos_:
                                    if len(uniq_) < 3 and ix_ not in pxk_ and ix_ not in wcr_: uniq_.append(spec_)
                                prs_ = [_ai.prompt(s.get("headline", "") if not sens_ else (s.get("place") or s.get("tag") or "news") + " wide establishing shot, calm, no people",
                                                    "" if sens_ else (u_.get("title", "") + ". " + u_.get("sub", "")), s.get("place", "")) for u_ in uniq_]
                                outs_ = _ai.many(prs_, os.path.join(cdir, "broll"))
                                good_ = [o_ for o_ in outs_ if o_]
                                for n_, (ix_, spec_) in enumerate([c_ for c_ in cardpos_ if c_[0] not in pxk_ and c_[0] not in wcr_]):
                                    if good_: ai_[ix_] = good_[n_ % len(good_)]
                            except Exception as e: print("ai picture skipped:", e, flush=True)
                        art_ = icon(s.get("icon", "pin"), 520) if (bg_ is None and not ai_) else None
                        for ix_, spec_ in cardpos_:
                            bgi_ = ai_.get(ix_, bg_)
                            # Vijay, 17 Dec 2026: "VNN graphics … add a bit of animation and text labels so viewers understand without audio" -> animated card clip
                            # (strap slides in, label chip pops, numbers count up, slow push-in); a label chip is always shown (cards.make_card_video)
                            dest = os.path.join(cdir, "broll", "cardv4_" + _h.md5((json.dumps(spec_, sort_keys=True) + str(bgi_)).encode()).hexdigest()[:12] + ".mp4")
                            if os.environ.get("VN_CARD_ANIM", "1") == "1":
                                try:
                                    if not os.path.exists(dest): _cards2.make_card_video(spec_, dest, bg=bgi_, art=art_, default_label=(s.get("tag") or s.get("section") or "NEWS UPDATE"))
                                except Exception as e_anim:
                                    print("animated card failed, still card used:", e_anim, flush=True)
                                    dest = os.path.join(cdir, "broll", "cardv5_" + _h.md5((json.dumps(spec_, sort_keys=True) + str(bgi_)).encode()).hexdigest()[:12] + ".png")
                                    if not os.path.exists(dest): _cards2.make_card(spec_, dest, bg=bgi_, art=art_)
                            else:
                                dest = os.path.join(cdir, "broll", "cardv5_" + _h.md5((json.dumps(spec_, sort_keys=True) + str(bgi_)).encode()).hexdigest()[:12] + ".png")
                                if not os.path.exists(dest): _cards2.make_card(spec_, dest, bg=bgi_, art=art_)
                            sp_[ix_] = dest
                            print("LINEVIS", i + 1, ix_ + 1, ("pixabay" if ix_ in pxk_ else "commons" if ix_ in wcr_ else "ai" if ix_ in ai_ else "story-picture" if bg_ else "navy"), flush=True)
                            if ix_ in ai_:
                                if ix_ in wcr_: kd_[ix_] = "official"; cr_[ix_] = "Photo: " + wcr_[ix_]
                                else: kd_[ix_] = "pixabay" if ix_ in pxk_ else "ai"
                    except Exception as e: print("card over picture skipped:", e, flush=True)
                if sp_:
                    for j in range(len(st_)):   # shots without a found line: spread evenly between neighbours
                        if st_[j] is None: st_[j] = j / len(st_)
                    s["broll"] = sp_[0]; s["_shots"] = (sp_, st_, kd_); s["_credits"] = cr_; BSRC[i] = "pixabay" if kd_[0] == "pixabay" else "ai"
                    if sp_[0].lower().endswith(".mp4"):
                        _st = _px.still_from_video(sp_[0])
                        if _st: s["broll_still"] = _st
                    for k_, (a_, c_) in enumerate(zip(sp_, kd_)):
                        if not os.path.basename(a_).startswith(("cardv2_", "cardv3_", "cardv4_", "cardv5_")): print("LINEVIS", i + 1, k_ + 1, {"official": "official", "pixabay": "pixabay", "ai": "ai"}.get(c_, c_), flush=True)
                    print("shots for story", i + 1, ":", ", ".join(f"{os.path.basename(a)}@{b:.2f}({c})" for a, b, c in zip(sp_, st_, kd_)), flush=True)
            # Vijay, 26 Nov: a short video clip per story (looped while it is read) – free Pixabay clip first
            if not s.get("broll") and os.environ.get("VN_PIXABAY", "1") == "1":
                try:
                    pth, kind = _px.fetch(s, _used, os.path.join(cdir, "broll"), want_video=True) if not s.get("broll_url") else _px.fetch(s, _used, os.path.join(cdir, "broll"), want_video=True)
                    if pth and (kind == "video" or not s.get("broll_url")):
                        s["broll"] = pth; BSRC[i] = "pixabay"
                        if kind == "video":
                            st_ = _px.still_from_video(pth)
                            if st_: s["broll_still"] = st_
                except Exception as e: print("pixabay skipped for story", i + 1, ":", e, flush=True)
            if s.get("broll_url") and not s.get("broll"):   # picture made in Canva by the scheduled task: fetch it on this Mac
                os.makedirs(os.path.join(cdir, "broll"), exist_ok=True)
                ext = ".mp4" if ".mp4" in s["broll_url"].split("?")[0] else ".jpg"
                import hashlib; dest = os.path.join(cdir, "broll", "v_" + hashlib.md5(s["broll_url"].split("?")[0].encode()).hexdigest()[:12] + ext)  # unique per picture
                if not os.path.exists(dest):
                    r = subprocess.run(["curl", "-sSfL", "-m", "90", "-o", dest + ".part", s["broll_url"]])
                    if r.returncode == 0 and os.path.getsize(dest + ".part") > 5000: os.replace(dest + ".part", dest)
                    else: print("visual download failed for story", i + 1, flush=True)
                if os.path.exists(dest): s["broll"] = dest
            bp = s.get("broll")
            if bp and not os.path.isabs(bp): bp = os.path.join(cdir, bp)
            if bp and os.path.exists(bp):
                try:
                    ln = next(l for k, st_, l, dd in tl if k == "story" and dd == i)
                    more = []
                    if FULLB and BSRC.get(i) == "pixabay" and bp.lower().endswith(".mp4") and os.environ.get("VN_MULTICLIP", "1") == "1":
                        try: more = [c for c in _px.extra_clips(s, _used, os.path.join(cdir, "broll"), bp)[1:] if c and c.lower().endswith(".mp4")]
                        except Exception as e: print("extra clips skipped for story", i + 1, ":", e, flush=True)
                    if s.get("_shots") and FULLB:
                        sp_, st_, kd_ = s["_shots"]; more = sp_[1:]
                        brolls[i] = MultiBRoll(sp_, ln, (W, H), st_, kd_)   # also for one shot, so an official photo keeps its own credit
                        brolls[i].credits = s.get("_credits")
                    elif more and ln >= 12:
                        brolls[i] = MultiBRoll([bp] + more[:2], ln, (W, H))
                    else:
                        brolls[i] = BRoll(bp, ln, (W, H) if FULLB else None)
                    print("visual for story", i + 1, ":", ", ".join(os.path.basename(x) for x in ([bp] + more[:3] if s.get("_shots") else [bp] + (more[:2] if more and ln >= 12 else []))), flush=True)
                except Exception as e: print("visual skipped for story", i + 1, ":", e, flush=True)
    # Vijay, 30 Nov 15:10: the "Representative visual" label light and small, in the bottom-right corner just above
    # the ticker (no dark box). Official photo/video credits stay top right.
    def _light_label(txt):
        w_ = int(round(text_w(txt, 19, False))) + 8; im = Image.new("RGBA", (w_, 30), (0, 0, 0, 0)); d_ = ImageDraw.Draw(im)
        draw_text(d_, 5, 23, txt, 19, fill=(0, 0, 0, 120), bold=False); draw_text(d_, 4, 22, txt, 19, fill=(255, 255, 255, 175), bold=False)
        return im
    BLABEL = _light_label("AI illustrative visual"); PLABEL = _light_label("Representative visual • Pixabay")
    def _lab_pos(im): return (W - 34 - im.width, H - 110 - 6 - im.height)
    if not HAS_A: pass
    else: BSRC = {}
    if brolls and not SPEC:
        cd.rectangle((W - 1000, H - 40, W, H), fill=NAVY)
        if not SPEC: draw_text(cd, W - 60, H - 14, "Fully AI-produced news channel • AI voice • Representative visuals", 22, fill=GREY, bold=False, anchor="r")

    # full-screen video stories: darken left side / top / bottom so the text stays readable
    GRAD = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if brolls and FULLB:
        xs = np.linspace(0, 1, W); ys = np.linspace(0, 1, H)
        ax = np.clip(1.0 - xs / 0.50, 0, 1) ** 1.6 * 150   # 18 Dec: narrower + lighter side shade (was 62 % wide, 205)
        ay = np.maximum(np.clip(1 - ys / 0.20, 0, 1) * 150, np.clip((ys - 0.72) / 0.28, 0, 1) * 170)
        a = np.clip(np.maximum(ax[None, :], ay[:, None]), 0, 225).astype(np.uint8)
        GRAD = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(a, "L")])
        # Vijay, 1 Dec 11:26: "slight dark shadow at the left hand side of the screen sometime" – the left darkening is
        # only needed behind the big headline panel; after it (captions mode) only top/bottom shading stays.
        a_tb = np.clip(np.repeat(ay[:, None], W, 1), 0, 225).astype(np.uint8)
        GRAD_TB = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(a_tb, "L")])
        GRAD_FADE = [Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(
            np.maximum(a_tb, (a.astype(np.float32) * k / 10)).astype(np.uint8), "L")]) for k in range(11)]
    FXS = {}
    # Vijay, 7 Dec 21:42: the boxed number + fact lines only for stories that are really about numbers / analysis ("data_card": true).
    _card = lambda s: bool(s.get("data_card")) and bool(str(s.get("stat", "")).strip())
    # story static panels
    panels = []
    FX = 90 if HAS_A else 800
    for i, s in enumerate(stories):
        p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        if HAS_A and f"s{i}" in clips:
            x = 90; tagw = text_w(s["tag"], 32)
            rrect(d, (x, 200, x + tagw + 44, 260), 12, RED); draw_text(d, x + 22, 244, s["tag"], 32)
            draw_text(d, x + tagw + 70, 244, "• " + s["place"], 32, fill=GOLD)
            hl = wrap(s["headline"], 60, 1020)
            for j, ln in enumerate(hl[:2]): draw_text(d, x, 340 + j * 82, ln, 60)
            ys = 340 + (len(hl[:2]) - 1) * 82 + 150
            p.alpha_composite(icon(s.get("icon", "pin"), 96), (x, ys - 96))
            if _card(s):
                sw = font("beb", 130).getlength(s["stat"])
                d.text((x + 120, ys), s["stat"], font=font("beb", 130), fill=GOLD, anchor="ls")
                for j, ln in enumerate(wrap(s["stat_label"], 34, 1000 - sw - 150)[:2]): draw_text(d, x + 150 + sw, ys - 50 + j * 44, ln, 34)
            draw_text(d, x, 948, f"Story {i+1} / {len(stories)}", 24, fill=GREY, bold=False)
            panels.append((p, ys - 4)); continue
        if i in brolls and FULLB:
            # Vijay, 30 Nov 18:44: section/place label smaller (26 px, box 222–268) and identical to the chip below.
            x = 90; tagw = text_w(s["tag"], 26); FXS[i] = (90, 1060)
            p.alpha_composite(tag_chip_img(s), (CHIP_X, CHIP_Y))
            hl = wrap(s["headline"], 64, 1150)
            for j, ln in enumerate(hl[:2]): draw_text(d, x, 372 + j * 88, ln, 64)
            # stat in a small box, bottom right – only for data stories (Vijay, 7 Dec: not on every story)
            if _card(s):
                sf = 96 if len(s["stat"]) <= 6 else 72; sw_ = font("beb", sf).getlength(s["stat"])
                lab = wrap(s["stat_label"], 28, 380)[:2]; bw_ = int(max(sw_, max([text_w(l, 28) for l in lab] or [0])) + 70)
                bx0 = W - 90 - bw_; rrect(d, (bx0, 680, W - 90, 900), 22, (8, 14, 34, 190)); d.rectangle((bx0, 680, W - 90, 688), fill=GOLD)
                d.text((bx0 + bw_ / 2, 800), s["stat"], font=font("beb", sf), fill=GOLD, anchor="ms")
                for j, l in enumerate(lab): draw_text(d, bx0 + bw_ / 2, 845 + j * 36, l, 28, anchor="m")
            draw_text(d, x, 940, f"Story {i+1} / {len(stories)}", 24, fill=(225, 225, 225), bold=False)
            panels.append((p, 372 + len(hl[:2]) * 88 - 40)); continue
        rrect(d, (90, 200, 720, 900), 36, (255, 255, 255, 18)); rrect(d, (90, 200, 720, 212), 6, RED)
        if i in brolls:
            if _card(s):
                sz = 150 if len(s["stat"]) <= 5 else 110
                d.text((405, 720), s["stat"], font=font("beb", sz), fill=GOLD, anchor="ms")
                for j, ln in enumerate(wrap(s["stat_label"], 34, 580)[:2]): draw_text(d, 405, 776 + j * 44, ln, 34, anchor="m")
        elif not _card(s):
          p.alpha_composite(icon(s.get("icon", "pin"), 220), (185, 330))
        else:
          p.alpha_composite(icon(s.get("icon", "pin"), 150), (330, 250))
          sz = 260 if len(s["stat"]) <= 3 else (200 if len(s["stat"]) <= 5 else 150)
          d.text((405, 590), s["stat"], font=font("beb", sz), fill=GOLD, anchor="ms")
          for j, ln in enumerate(wrap(s["stat_label"], 40, 560)): draw_text(d, 405, 660 + j * 54, ln, 40, anchor="m")
        draw_text(d, 405, 860, f"Story {i+1} / {len(stories)}", 28, fill=GREY, anchor="m", bold=False)
        x = 800; tagw = text_w(s["tag"], 32)
        rrect(d, (x, 222, x + tagw + 44, 282), 12, RED); draw_text(d, x + 22, 266, s["tag"], 32)
        draw_text(d, x + tagw + 70, 266, "• " + s["place"], 32, fill=GOLD)
        hl = wrap(s["headline"], 70, 1040)
        for j, ln in enumerate(hl[:2]): draw_text(d, x, 380 + j * 96, ln, 70)
        # Vijay, 28 Nov: news sources are never named on screen (checked internally, story rewritten in our words)
        panels.append((p, 380 + len(hl[:2]) * 96))

    FMAXW = W - FX - 140   # text width available for a fact line
    def fact_plan(s, y0, FX=FX, FMAXW=FMAXW):
        # Vijay, 26 Nov: facts must be shown complete – wrap to 2 lines and shrink the font until all fit (never cut).
        for size in (40, 36, 33, 30, 28):
            lh = int(size * 1.3); rows = [wrap(f, size, FMAXW)[:3] for f in s["facts"]]
            hts = [len(r) * lh + 30 for r in rows]
            if y0 + 20 + sum(hts) + 12 * (len(hts) - 1) <= (915 if FX < 400 else 925) and all(len(wrap(f, size, FMAXW)) <= 2 for f in s["facts"]):
                return size, lh, rows, hts
        return size, lh, rows, hts
    def fact_layer(s, y0, n_show, t_in, fx=None):
        p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        FX_, MW_ = fx or (FX, FMAXW); onv = fx is not None
        size, lh, rows, hts = fact_plan(s, y0, FX_, MW_); y = y0 + 20
        for j in range(min(n_show, len(rows))):
            a = ease(t_in[j]); xo = int(FX_ + (1 - a) * 60); h = hts[j]
            bw = max(text_w(ln, size) for ln in rows[j]) + 90
            rrect(d, (xo, y, xo + bw, y + h), 18, (6, 12, 30, int(165 * a)) if onv else (255, 255, 255, int(28 * a)))
            d.rectangle((xo, y, xo + 8, y + h), fill=GOLD + (int(255 * a),))
            for k, ln in enumerate(rows[j]):
                draw_text(d, xo + 40, y + 15 + int(size * 1.0) + k * lh, ln, size, fill=(255, 255, 255, int(255 * a)))
            y += h + 12
        return p

    # Vijay, 29 Nov: "the text lines are blocking the image and videos behind. So show one line at a time … Show the
    # text what the audio reads. Make it a rule." – on full-screen pictures the story is captioned: ONE caption
    # (max 2 short lines) at a time, the words being read right now, on a slim band at the bottom; the headline
    # shows for the first seconds and then shrinks to a small tag chip, so the picture stays clear.
    CAP_SIZE, CAP_W = 44, 1560
    _capc, _chipc = {}, {}
    def caption_plan(s, ln):
        key = (s["headline"], round(ln, 2))
        if key in _capc: return _capc[key]
        import re as _re
        sents = [x for x in _re.split(r"(?<=[.!?])\s+", s.get("body", "").strip()) if x]
        chunks = []   # (text lines, weight)
        for sn in sents:
            # Vijay, 29 Nov 06:33: "make one text line at a time" – every caption is ONE line; a long sentence is
            # split into evenly balanced single lines (no orphan words), each shown while it is being read.
            sz = CAP_SIZE; words = sn.split(); n = max(1, len(wrap(sn, sz, CAP_W)))
            while True:
                tgt = sum(len(w) + 1 for w in words) / n; groups, cur = [], []
                for w in words:
                    if cur and len(" ".join(cur + [w])) > tgt * 1.08 and len(groups) < n - 1:
                        groups.append(" ".join(cur)); cur = []
                    cur.append(w)
                groups.append(" ".join(cur))
                if all(text_w(g, sz) <= CAP_W for g in groups) or n > 12: break
                n += 1
            for gi, g in enumerate(groups):
                chunks.append(((sz, g), len(g) + (14 if gi == len(groups) - 1 else 3)))
        t0, t1 = 0.35, max(0.9, ln - 0.75); tot = sum(w for _, w in chunks) or 1; t = t0; plan = []
        for g, w in chunks:
            d_ = (t1 - t0) * w / tot; plan.append((t, t + d_, g)); t += d_
        _capc[key] = plan; return plan
    def caption_layer(g, a):
        key = tuple(g); sz, lines = g[0], list(g[1:])
        if key not in _capc:
            lh = int(sz * 1.32); bw = int(max(text_w(x, sz) for x in lines)) + 80; bh = lh * len(lines) + 34
            im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, bw - 1, bh - 1), 16, fill=(4, 10, 28, 196)); d.rectangle((0, 0, 7, bh), fill=GOLD)
            for k, x in enumerate(lines): draw_text(d, 44, 17 + int(sz * 1.02) + k * lh, x, sz)
            _capc[key] = im
        im = _capc[key]
        if a < 1:
            im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        return im
    def tag_chip(s):
        # Vijay, 30 Nov 15:02 + 18:44: the label must not jump or change when the headline panel hands over to this
        # chip – the panel uses this very image at the same spot (90, 222).
        return tag_chip_img(s)
    HEAD_HOLD = float(os.environ.get("VN_HEAD_HOLD", "3.8"))
    def _sk(s_):   # Special: (kicker, title) of a chapter – "Act two. The fear in the South." -> ("Act two", "The fear in the South")
        hs_ = (s_.get("headline_spoken") or "").strip()
        m_ = re.match(r"^(Act [a-z]+)\.\s*(.+?)\.?$", hs_, re.I)
        if m_: return m_.group(1), s_["headline"] if s_.get("headline") else m_.group(2)
        if s_.get("film"): return ("In their own words" if s_.get("speaker") else "Official film"), re.sub(r"^Official film:\s*", "", s_["headline"])
        return (s_.get("tag") or "VNN Special").title(), s_["headline"]
    _ALC = {}
    def _act_lab(s_):
        k_ = id(s_)
        if k_ not in _ALC:
            kk, hh = _sk(s_); _ALC[k_] = _sfx.band_act(kk, hh, W - 60 - SPEC_ACT_X)
        return _ALC[k_]
    _sfx_tagw = (int(_sfx.F("800", 26).getlength("SPECIAL")) + 34) if SPEC else 0

    strap = Image.new("RGBA", (760, 84), (0, 0, 0, 0)); sd_ = ImageDraw.Draw(strap)
    an = cfg.get("anchor_name", "AI Anchor"); aw = int(text_w(an, 34)) + 50
    sd_.rectangle((0, 0, aw, 84), fill=RED); draw_text(sd_, 25, 56, an, 34)
    sd_.rectangle((aw, 0, 760, 84), fill=(255, 255, 255, 235)); _cb = brand.bug(52); strap.alpha_composite(_cb, (aw + 25, 16))   # VNN: the logo, never plain text
    ACX = 1490  # presenter centre x

    def add_anchor(fr, k, t, show_strap=False, cx=ACX):
        im = anchor_frame(k, t - t_voice[k]) if k in t_voice else None
        if im is None: return
        paste_clip(fr, im, cx, H - 112)
        if show_strap:
            a = ease((t - t_voice[k]) / 0.4)
            if a > 0: fr.alpha_composite(strap, (int(cx - 380 + (1 - a) * 100), H - 230))

    credit_frame = build_credit()
    if WISH:   # wish card: real Lake Botanica drone photo, slow push-in, dark veil, centred wish
        WBG = Image.open(os.path.join(HERE, "sponsor", "lake_botanica_wish_bg.jpg")).convert("RGB").resize((int(W * 1.08), int(H * 1.08)))
        veil = Image.new("RGBA", (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(veil)
        for y in range(H): vd.line((0, y, W, y), fill=(6, 16, 10, int(120 + 70 * abs(y - H / 2) / (H / 2))))
        WTXT = Image.new("RGBA", (W, H), (0, 0, 0, 0)); wd = ImageDraw.Draw(WTXT)
        _lp = os.path.join(HERE, "sponsor", "earthenhues_logo.png")   # Earthen Hues' own logo (light version, from Vijay)
        if os.path.exists(_lp):
            _lg = Image.open(_lp).convert("RGBA"); _lg = _lg.resize((int(_lg.width * 150 / _lg.height), 150), Image.LANCZOS)
            WTXT.alpha_composite(_lg, (W // 2 - _lg.width // 2, 70))
        draw_text(wd, W // 2, 290, "B E S T   W I S H E S", 34, fill=GOLD, anchor="m")
        _wl = brand.logo_text("Wishing VNN", 104); WTXT.alpha_composite(_wl, (W // 2 - _wl.width // 2, 450 - int(104 * 0.62)))   # VNN as the logo
        draw_text(wd, W // 2, 570, "all the very best", 104, fill=GOLD, anchor="m")
        wd.rectangle((W // 2 - 260, 625, W // 2 + 260, 630), fill=GOLD)
        draw_text(wd, W // 2, 725, "Lake Botanica Villa Plots", 72, anchor="m")
        draw_text(wd, W // 2, 800, "by Earthen Hues Estates", 48, fill=(235, 225, 200), bold=False, anchor="m")
        draw_text(wd, W - 50, H - 34, "Lake Botanica, North Bengaluru • actual site photo", 22, fill=(220, 220, 220), bold=False, anchor="r")
        WSH = WTXT.split()[3].filter(ImageFilter.GaussianBlur(6))
        WSHADOW = Image.merge("RGBA", (*Image.new("RGB", (W, H)).split(), WSH.point(lambda v: int(v * 0.8))))
    def wish_frame(lt, ln):
        z = 1.08 - 0.08 * (1 - min(1, lt / ln))   # 1.00 → 1.08 push-in
        cw, ch = int(W / z * 1.08 / 1.08), int(H / z * 1.08 / 1.08)
        bw, bh = WBG.size; cx_, cy_ = bw // 2, bh // 2
        sc = 1.0 / (1.08 / z)
        crop = WBG.crop((int(cx_ - bw * sc / 2), int(cy_ - bh * sc / 2), int(cx_ + bw * sc / 2), int(cy_ + bh * sc / 2))).resize((W, H))
        fr = crop.convert("RGBA"); fr.alpha_composite(veil)
        a = ease((lt - 0.25) / 0.6)
        if a > 0:
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); layer.alpha_composite(WSHADOW); layer.alpha_composite(WTXT)
            if a < 1: layer.putalpha(layer.split()[3].point(lambda v: int(v * a)))
            fr.alpha_composite(layer, (0, int((1 - a) * 30)))
        if lt < 0.3: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (1 - lt / 0.3)))))
        if lt > ln - 0.3: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * min(1, (lt - ln + 0.3) / 0.3)))))
        return fr
    # headline roll: a fresh reader of each story's first clip (the story's own reader keeps its position)
    ROLL_DIM = Image.new("RGBA", (W, H), (6, 10, 28, 105))
    _roll = {"i": None, "r": None}
    def roll_video(i, lt):
        if i not in brolls or not stories[i].get("broll"): return None
        if _roll["i"] != i:
            if _roll["r"] is not None: _roll["r"].close()
            bp = stories[i]["broll"]; bp = bp if os.path.isabs(bp) else os.path.join(os.path.dirname(os.path.abspath(cfg_path)), bp)
            try: _roll["r"] = BRoll(bp, 8.0, (W, H))
            except Exception: _roll["r"] = None
            _roll["i"] = i
        return _roll["r"].at(lt + 1.0) if _roll["r"] is not None else None

    # ------------------------------------------------ frame generator
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", os.path.join(work, "mix.wav"),
                           "-c:v", "libx264", "-preset", "veryfast", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0", *vrate(), "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.2:LRA=9", "-ar", "44100", "-ac", "2", "-shortest", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    # Vijay, 9 Dec 2026: "the special segments starts abruptly without a launch kind of openning of the story" – the Special's
    # own official pictures (one per chapter, films first frame / photos) feed the launch montage and the promise-card backdrop.
    LAUNCH, LIST_BG = [], None
    if SPEC:
        try:
            import pixabay_vis as _pxl
            _lp = []
            for _i in range(len(stories)):
                _b = brolls.get(_i)
                if not _b or not getattr(_b, "paths", None): continue
                _ks = getattr(_b, "kinds", None) or ["official"] * len(_b.paths)
                for _pp, _kk in zip(_b.paths, _ks):
                    if _kk != "official" or os.path.basename(_pp).startswith("fx"): continue   # real pictures only, never our own graphics
                    _lp.append(_pp)
            _lp = list(dict.fromkeys(_lp))   # every real picture once, in story order
            # spread over the whole Special: every chapter's picture, then take 6 evenly
            if len(_lp) > 6: _lp = [_lp[int(k * len(_lp) / 6)] for k in range(6)]
            _lp = [p_ if p_.lower().endswith((".jpg", ".jpeg", ".png")) else _pxl.still_from_video(p_) for p_ in _lp]
            LAUNCH = _sfx.launch_stills([p_ for p_ in _lp if p_], 6)
            LIST_BG = _sfx.list_backdrop(LAUNCH[0]) if LAUNCH else None
            print(f"launch open: {len(LAUNCH)} official pictures", flush=True)
        except Exception as _e:
            print("launch open skipped:", str(_e)[:150], flush=True)
    nframes = int(total * FPS)
    seg_i = 0
    for fi in range(nframes):
        t = fi / FPS
        while seg_i < len(tl) - 1 and t >= tl[seg_i][1] + tl[seg_i][2]: seg_i += 1
        kind, st, ln, data = tl[seg_i]; lt = t - st

        if kind == "open" and SPEC:
            fr = _sfx.prog_open(lt, SPEC_TITLE, HIT2, OPEN_LEN, LAUNCH)

        elif kind == "open":
            fr = base(t, with_chrome=False); d = ImageDraw.Draw(fr)
            # streaks
            for k in range(14):
                y = (k * 83 + 40) % H; x = (lt * (900 + k * 70) + k * 300) % (W + 800) - 400
                d.rectangle((x, y, x + 260 + k * 10, y + 3), fill=(255, 255, 255, 60))
            if lt < HIT1:
                words = ["TRUTH", "ACCURACY", "SPEED"]; wi = min(2, int(lt / (HIT1 / 3))); ll = lt - wi * HIT1 / 3
                sc = 1.25 - 0.25 * ease(ll / 0.15)
                tw_ = Image.new("RGBA", (W, H), (0, 0, 0, 0)); tdw = ImageDraw.Draw(tw_)
                draw_text(tdw, W // 2, 620, words[wi], int(230 * sc), fill=(WHITE if wi != 1 else GOLD), anchor="m")
                fr.alpha_composite(tw_)
                fr = punch(fr, max(0, 1 - ll / 0.25) * 0.6, fi)
            if lt >= HIT1:
                a = ease((lt - HIT1) / 0.35); sc = 1.35 - 0.35 * a
                L = LOGO.resize((int(LOGO.width * sc), int(LOGO.height * sc)), Image.LANCZOS)
                L.putalpha(L.getchannel("A").point(lambda v: int(v * a)))
                _pl = Image.new("RGBA", (L.width + 80, L.height + 50), (8, 10, 16, int(200 * a)))   # dark plate: no streak runs through the lockup
                fr.alpha_composite(_pl, (W // 2 - _pl.width // 2, 300 - _pl.height // 2 + 40))
                fr.alpha_composite(L, (W // 2 - L.width // 2, 300 - L.height // 2 + 40))
                if lt < HIT1 + .25: fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(180 * (1 - (lt - HIT1) / .25)))))
                if HIT2 <= lt < HIT2 + .2: fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(140 * (1 - (lt - HIT2) / .2)))))
                txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td2 = ImageDraw.Draw(txt)
                b = ease((lt - 2.0) / 0.6)
                rv = ease((lt - HIT1 - 0.35) / 0.55)
                if rv > 0:
                    wm = WM_OPEN.copy(); cut = int(wm.width * rv)
                    m = Image.new("L", wm.size, 0); ImageDraw.Draw(m).rectangle((0, 0, cut, wm.height), fill=255)
                    wm.putalpha(Image.composite(wm.getchannel("A"), m, m))
                    txt.alpha_composite(wm, (W // 2 - wm.width // 2, 590 + int((1 - rv) * 30)))
                    if rv < 1: td2.rectangle((W // 2 - wm.width // 2 + cut, 590, W // 2 - wm.width // 2 + cut + 10, 590 + wm.height), fill=GOLD)
                c = ease((lt - 4.5) / 0.6)
                draw_text(td2, W // 2, 860, "India & the World • Accurate. Verified. Fast.", 40, fill=(255, 255, 255, int(220 * c)), anchor="m")
                fr.alpha_composite(txt)
            if lt > OPEN_LEN - .4: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (lt - OPEN_LEN + .4) / 0.4))))

        elif kind == "list" and SPEC:
            fr = _sfx.prog_list(lt, [x["headline"] for x in stories if not x.get("film")][:int(os.environ.get("VN_ROLL_MAX", "7")) or 7], SPEC_TITLE, LIST_BG)
            fr.alpha_composite(chrome)

        elif kind == "list":
            fr = base(t); d = ImageDraw.Draw(fr)
            a = ease(lt / 0.5)
            draw_text(d, 120 - (1 - a) * 80, 270, "Coming Up in This Special" if os.environ.get("VN_FEATURE") == "1" else "Top Stories Right Now", 64, fill=GOLD)
            d.rectangle((120, 300, 120 + 300 * a, 306), fill=RED)
            NL_ = min(int(os.environ.get("VN_ROLL_MAX", "8")) or 10, 10, len(stories)); per = max(0.5, (ln - 1.5) / NL_)
            for j, s in enumerate(stories[:NL_]):
                b = ease((lt - 0.6 - j * per * 0.6) / 0.4)
                if b <= 0: continue
                big_ = len(stories) <= 5; tight_ = NL_ > 8; sp_ = 108 if big_ else (58 if tight_ else 68); bx_ = 76 if big_ else (48 if tight_ else 54)
                y = (400 if big_ else 380) + j * sp_; x = 120 + (1 - b) * 120
                if not big_ and (j == 0 or stories[j - 1].get("section") != s.get("section")):
                    pass
                rrect(d, (x, y - bx_ + 14, x + bx_, y + 14), 12, RED); d.text((x + bx_ / 2, y - bx_ / 2 + 14), str(j + 1), font=font("lat", 42 if big_ else (27 if tight_ else 30)), fill=WHITE, anchor="mm")
                fs_ = (44 if HAS_A else 50) if big_ else (34 if tight_ else 38)
                hl_ = s["headline"]
                while text_w(hl_, fs_) > (1080 if HAS_A else 1600) and " " in hl_: hl_ = hl_.rsplit(" ", 1)[0] + "…"
                draw_text(d, x + bx_ + 30, y, hl_, fs_, fill=(255, 255, 255))
                if not big_:
                    sec_ = {"BREAKING": (255, 90, 90), "NATIONAL": GOLD, "INTERNATIONAL": (140, 230, 170), "BUSINESS": (120, 190, 255), "TECH": (215, 150, 255), "SCIENCE": (110, 220, 230), "EDUCATION": (110, 220, 230), "SPORTS": (255, 140, 90), "CINEMA": (255, 120, 180)}.get(s.get("tag"), GREY)
                    d.rectangle((x - 18, y - bx_ + 14, x - 12, y + 14), fill=sec_)
            add_anchor(fr, "intro", t, show_strap=True)

        elif kind == "roll":
            s = stories[data]
            # Vijay, 27 Nov: "when showing bulletin headlines also we can show their relevant videos in the background"
            rv = roll_video(data, lt) if FULLB and os.environ.get("VN_ROLL_VIDEO", "1") == "1" else None
            if rv is not None:
                fr = rv.convert("RGBA"); fr.alpha_composite(ROLL_DIM)
                if not SPEC:
                    fr.alpha_composite(chrome); o = (int(round(t * FPS)) * TICK_PX) % tw; fr.paste(tick.crop((o, 0, o + W - 300, 64)), (300, H - 110))
            else: fr = base(t)
            p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            a = back(lt / 0.3)
            if SPEC:   # "Coming up": a cinematic lower third over the chapter's own picture
                if rv is None: fr = _sfx.background(t)
                fr.alpha_composite(chrome)
                _a = _sfx.ease(lt / 0.4); _sd = ImageDraw.Draw(p)
                fr.alpha_composite(Image.new("RGBA", (W, H), (3, 7, 20, 120)))
                _sd.rectangle((0, 560, int(1500 * _a), 860), fill=(4, 9, 26, 238)); _sd.rectangle((0, 560, int(1500 * _a), 566), fill=GOLD)
                _sfx.kicker(_sd, f"Coming up  {data + 1:02d}", lt, 120, 600)
                for j, l in enumerate(_sfx.wrap(_sd, _sk(s)[1].upper(), _sfx.F("bebas", 104), 1300)[:2]):
                    _sfx.text(_sd, (120 + int(60 * (1 - _a)), 720 + j * 100), l, _sfx.F("bebas", 104), WHITE, "lm", _a)
                fr.alpha_composite(p)
                k = max([math.exp(-(t - h) * 9) for h in HITS if 0 <= t - h < 0.5] + [0])
                if k > 0.02: fr = punch(fr, k, fi)
                ff.stdin.write(fr.convert("RGB").tobytes()); continue
            draw_text(d, 120, 250, "HEADLINES", 52, fill=GOLD)
            x0 = int(-W + (W + 0) * min(1, a))
            d.rectangle((x0, 430, x0 + W, 690), fill=RED)
            d.rectangle((x0, 690, x0 + W, 700), fill=GOLD)
            d.rectangle((x0, 430, x0 + 250, 690), fill=(150, 6, 18))
            d.text((x0 + 125, 615), f"{data+1:02d}", font=font("beb", 190), fill=WHITE, anchor="ms")
            hl = wrap(s["headline"], 66, 1500)
            for j, l in enumerate(hl[:2]): draw_text(d, x0 + 300, 545 + j * 84 - (40 if len(hl) > 1 else 0), l, 66)
            draw_text(d, x0 + 300, 760, s["tag"] + " • " + s["place"], 34, fill=GREY)
            fr.alpha_composite(p)

        elif kind == "sting" and SPEC:
            _k, _h = _sk(stories[data]); fr = _sfx.prog_card(lt, ln, _k, _h, stories[data].get("place", ""))

        elif kind == "sting":
            fr = base(t); s = stories[data]
            p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            if lt < 0.45: x = -W - 600 + (W + 600) * ease(lt / 0.45)
            elif lt < ln - 0.45: x = 0
            else: x = (W + 600) * ease((lt - (ln - 0.45)) / 0.45)
            d.polygon([(x - 300, 0), (x + W + 300, 0), (x + W, H), (x - 600, H)], fill=RED)
            d.polygon([(x + W + 300, 0), (x + W + 380, 0), (x + W + 80, H), (x + W, H)], fill=GOLD)
            if 0.3 < lt < ln - 0.3:
                # Vijay, 29 Nov (as on the Kannada channel, 28 Nov 12:47): story number small at the TOP LEFT with the
                # section beside it; the headline in the BIGGEST letters that fit (up to 3 lines across 1700 px).
                num = f"{data+1:02d}"; nf_ = font("beb", 170)
                d.text((x + 110, 250), num, font=nf_, fill=WHITE, anchor="ls")
                sec = s.get("section") or s.get("tag", "").title()
                if sec: draw_text(d, x + 110 + nf_.getlength(num) + 40, 225, sec, 60, fill=(255, 225, 120))
                hs_ = 132
                while hs_ > 84 and len(wrap(s["headline"], hs_, 1700)) > 3: hs_ -= 6
                hl_ = wrap(s["headline"], hs_, 1700)[:3]; lh_ = int(hs_ * 1.25)
                y_ = 600 - (len(hl_) - 1) * lh_ // 2 + hs_ // 3
                for j, l in enumerate(hl_):
                    draw_text(d, x + W // 2, y_ + j * lh_, l, hs_, anchor="m")
                draw_text(d, x + W // 2, 950, s["tag"] + " • " + s["place"], 44, fill=(255, 235, 180), anchor="m")
            fr.alpha_composite(p)

        elif kind == "story":
            s = stories[data]; p, y0 = panels[data]
            if data in brolls and FULLB:
                fr = base(t, with_chrome=False); bim = brolls[data].at(lt)
                if bim is not None:
                    v = bim.convert("RGBA"); al = min(1, lt / 0.5)
                    fr = v if al >= 1 else Image.blend(fr, v, al)
                if os.environ.get("VN_CAPTIONS", "1") == "1":
                    _gl = min(1, lt / 0.2) * (1 - min(1, max(0, lt - HEAD_HOLD) / 0.5))   # fades in/out together with the headline text
                    # Vijay, 18 Dec 17:43: the dark side shadow came and went and blocked the picture. It exists only to
                    # back the headline text, so no headline panel (SPEC layout) -> no side shadow; only top/bottom shading.
                    fr.alpha_composite(GRAD_TB if SPEC else GRAD_FADE[int(round(_gl * 10))])
                else: fr.alpha_composite(GRAD)
                fr.alpha_composite(chrome)
                if not SPEC: o = (int(round(t * FPS)) * TICK_PX) % tw; fr.paste(tick.crop((o, 0, o + W - 300, 64)), (300, H - 110))
            else: fr = base(t)
            a = back(lt / 0.45)
            CAPS = data in brolls and FULLB and os.environ.get("VN_CAPTIONS", "1") == "1"
            if CAPS and SPEC:
                _al = _act_lab(s); fr.alpha_composite(_al, (SPEC_ACT_X, SPEC_ACT_Y))   # in the bottom-left band (8 Dec 2026)
                _ld = s.get("_lead", 0.0); ltc = lt - _ld
                for c0, c1, g in ([] if s.get("_film_ok") else caption_plan(s, ln - _ld)):
                    if c0 <= ltc < c1:
                        ca = min(1, (ltc - c0) / 0.18, (c1 - ltc) / 0.12)
                        cl = caption_layer(g, max(0, ca)); fr.alpha_composite(cl, ((W - cl.width) // 2, H - 128 - cl.height))   # above the band (7 Dec)
                        break
                _spk = s.get("speaker")
                if s.get("_film_ok") and _spk:
                    for _t0 in (0.8, max(9.0, ln - 9.0)):   # at the start, and again near the end of a long clip
                        if _t0 <= lt < _t0 + 7.0:
                            _sa = min((lt - _t0) / 0.45, (_t0 + 7.0 - lt) / 0.45)
                            fr.alpha_composite(_sfx.speaker_strap(_spk.get("name", ""), _spk.get("role", ""), min(1, _sa)), (60, H - 276)); break   # above the band and the reserved live-strip row (7 Dec)
            elif CAPS:
                if lt < HEAD_HOLD + 0.5:   # headline panel at the start, fading out
                    al = min(1, lt / 0.2) * (1 - max(0, lt - HEAD_HOLD) / 0.5)
                    q = p.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v * al)))
                    fr.alpha_composite(q, (int((1 - a) * 260), 0))
                if lt > HEAD_HOLD:
                    ch_ = tag_chip(s); fr.alpha_composite(ch_, (CHIP_X, CHIP_Y))
                _ld = s.get("_lead", 0.0); ltc = lt - _ld
                for c0, c1, g in ([] if s.get("breaking_votes") or s.get("_film_ok") else caption_plan(s, ln - _ld)):   # vote panel takes the caption's place
                    if c0 <= ltc < c1 and lt >= HEAD_HOLD - 0.2 and ltc >= 0:
                        ca = min(1, (lt - max(c0 + _ld, HEAD_HOLD - 0.2)) / 0.18, (c1 - ltc) / 0.12)
                        cl = caption_layer(g, max(0, ca)); fr.alpha_composite(cl, ((W - cl.width) // 2, 958 - cl.height))
                        break
            elif lt < 0.45:
                q = p.copy(); al = min(1, lt / 0.2); q.putalpha(q.getchannel("A").point(lambda v: int(v * al)))
                fr.alpha_composite(q, (int((1 - a) * 260), 0))
            else: fr.alpha_composite(p)
            nf = max(1, len(s["facts"])); gap = max(1.2, (ln - 2.0) / nf)
            t_in = [(lt - (0.9 + j * gap)) / 0.5 for j in range(nf)]
            shown = 0 if (CAPS or not _card(s)) else sum(1 for v in t_in if v > 0)
            if data in brolls and FULLB:
                _b = brolls[data]; _seg = _b.index(max(0, lt)) if hasattr(_b, "index") else 0
                _kd = _b.kinds[_seg] if getattr(_b, "kinds", None) else None
                _ct = sanitize_credit((getattr(_b, "credits", None) or [None] * (_seg + 1))[_seg] or stories[data].get("credit"))
                if _kd == "official" and _ct:
                    _cl_ = credit_label(_ct); _cy_ = H - 110 - _cl_.height   # bottom-right, sitting on the ticker's top line (H-110) so it never covers the caption (Vijay 25 Dec 14:38: lowered from H-156)
                    if SPEC: _cy_ = 50   # top-right; the top-left is empty in a Special since 8 Dec 2026
                    fr.alpha_composite(_cl_, (W - 60 - _cl_.width, _cy_))
                elif _kd: _lb = PLABEL if _kd == "pixabay" else BLABEL; fr.alpha_composite(_lb, _lab_pos(_lb))
                else: _lb = PLABEL if BSRC.get(data) == "pixabay" else BLABEL; fr.alpha_composite(_lb, _lab_pos(_lb))
            elif data in brolls:
                bim = brolls[data].at(lt)
                if bim is not None:
                    al = min(1, lt / 0.4); m = brolls[data].mask if al >= 1 else brolls[data].mask.point(lambda v: int(v * al))
                    fr.paste(bim, (90 + int((1 - a) * 260), 222), m)
                    if al >= 1: fr.alpha_composite(PLABEL if BSRC.get(data) == "pixabay" else BLABEL, (110, 222 + BRoll.BH - 54))
            _inf = infographic.active(s, lt, ln, HEAD_HOLD) if (infographic and CAPS) else None
            if _inf: infographic.frame(fr, _inf[0], _inf[1], _inf[2], IG_H, os.getcwd())
            if shown: fr.alpha_composite(fact_layer(s, y0, shown, t_in, FXS.get(data)))
            if s.get("breaking_votes") and lt > HEAD_HOLD:   # big vote numbers for the rest of the story
                va = min(1, (lt - HEAD_HOLD) / 0.4); vp = vote_panel(s["breaking_votes"])
                if va < 1: vp = vp.copy(); vp.putalpha(vp.getchannel("A").point(lambda v: int(v * va)))
                fr.alpha_composite(vp, (0, H - 120 - 330 - 10))
            if s.get("breaking_votes") and lt > HEAD_HOLD:   # floating 3D BREAKING NEWS (after the headline panel)
                bb = breaking_badge(lt); fr.alpha_composite(bb, ((W - bb.width) // 2, int(140 + 10 * math.sin(lt * 2.2))))
            if HAS_A and f"s{data}" in clips: add_anchor(fr, f"s{data}", t)
            else:
                d = ImageDraw.Draw(fr)
                if data in FXS and SPEC: d.rectangle((0, H - 52, int(W * min(1, lt / ln)), H - 50), fill=WHITE)   # act progress on the band's divider (7 Dec: it crossed the caption)
                elif data in FXS: d.rectangle((0, H - 116, int(W * min(1, lt / ln)), H - 112), fill=GOLD)
                else: d.rectangle((90, 912, 90 + 630 * min(1, lt / ln), 918), fill=GOLD)

        elif kind == "credit":
            fr = credit_frame(lt, ln)

        elif kind == "wish":
            fr = wish_frame(lt, ln)

        elif lt >= CLOSE[2] - 7.5 + 8 * 60 / 140:  # BIG TEXT closing slide
            h0 = lt - (ln - 7.5 + 8 * 60 / 140)
            fr = Image.new("RGBA", (W, H), (12, 6, 10, 255)); d = ImageDraw.Draw(fr)
            for k in range(7):  # red speed bars
                y = 90 + k * 150; xx = int((h0 * (1600 + k * 300) + k * 500) % (W + 900)) - 900
                d.rectangle((xx, y, xx + 700, y + 14), fill=(RED if k % 2 else (120, 14, 26)))
            sc = 1.35 - 0.35 * back(h0 / 0.35)
            big = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
            big.alpha_composite(WM_BIG, (W // 2 - WM_BIG.width // 2, 300))
            if h0 > 0.35: draw_text(bd, W // 2, 740, "VNN SPECIAL" if SPEC else "LIVE 24x7", 96, fill=GOLD, anchor="m")
            if h0 > 0.7:
                bd.rectangle((W // 2 - 520, 790, W // 2 + 520, 796), fill=RED)
            if sc != 1:
                bz = big.resize((int(W * sc), int(H * sc)), Image.BILINEAR); fr.alpha_composite(bz, ((W - bz.width) // 2, (H - bz.height) // 2))
            else: fr.alpha_composite(big)
            fade = (lt - (ln - 1.0)) / 1.0
            if fade > 0: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * min(1, fade)))))

        elif "outro" in clips and lt < dur(voices["outro"]) + 0.6:
            fr = base(t); add_anchor(fr, "outro", t, show_strap=True, cx=W // 2)

        else:  # close
            fr = base(t); d = ImageDraw.Draw(fr)
            a = ease(lt / 0.6)
            L = LOGO_CLOSE; fr.alpha_composite(L, (W // 2 - L.width // 2, 190))
            fr2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(fr2)
            if brand.rebrand_note_active(os.environ.get("VN_STAMP_DATE_ISO")):   # first 4 weeks after the rebrand (Vijay, 30 Nov 2026)
                _rn = brand.logo_text(brand.REBRAND_NOTE, 44); _rn.putalpha(_rn.getchannel("A").point(lambda v: int(v * a))); fr2.alpha_composite(_rn, (W // 2 - _rn.width // 2, 560 - 28))   # VNN as the logo
            draw_text(d2, W // 2, 735, "Thank you for watching", 52, fill=GOLD + (int(255 * a),), anchor="m")
            _lv = "VNN SPECIAL" if SPEC else "LIVE 24x7"
            b = ease((lt - 1.0) / 0.5); bw = text_w(_lv, 44) + 160
            pulse = 1 + 0.03 * math.sin(lt * 5)
            bx0, by0 = W // 2 - bw * pulse / 2, 785
            rrect(d2, (bx0, by0, bx0 + bw * pulse, by0 + 92 * pulse), 46, RED + (int(255 * b),))
            draw_text(d2, W // 2 + 20, by0 + 62 * pulse, _lv, 44, fill=(255, 255, 255, int(255 * b)), anchor="m")
            dx = W // 2 + 20 - text_w(_lv, 44) // 2 - 34; dy = by0 + 46 * pulse
            d2.ellipse((dx - 10, dy - 10, dx + 10, dy + 10), fill=(255, 255, 255, int(255 * b)))
            fr.alpha_composite(fr2)

        k = max([math.exp(-(t - h) * 9) for h in HITS if 0 <= t - h < 0.5] + [0])
        if k > 0.02: fr = punch(fr, k, fi)
        ff.stdin.write(fr.convert("RGB").tobytes())
        if fi % 250 == 0: print(f"frame {fi}/{nframes}", flush=True)
    ff.stdin.close(); ff.wait()
    if WISH_ONLY: print("done", out_mp4, f"{total:.1f}s wish card", flush=True); return
    add_opener(out_mp4, work)
    if os.environ.get("VN_FEATURE") == "1" and _chapters:
        try: sh_ = float(open(os.path.join(work, "opener_shift.txt")).read())
        except Exception: sh_ = 0.0
        fm = lambda x: f"{int(x) // 3600}:{int(x) % 3600 // 60:02d}:{int(x) % 60:02d}" if x >= 3600 else f"{int(x) // 60}:{int(x) % 60:02d}"
        lines = ["0:00 " + ("What this Special reveals" if os.environ.get("VN_COLD_OPEN") == "1" else "Introduction and headlines")] + [f"{fm(st_ + sh_)} {h_}" for st_, h_ in _chapters]
        open(os.path.splitext(out_mp4)[0] + "_chapters.txt", "w").write("\n".join(lines) + "\n")
        print("YouTube chapters:", len(lines), flush=True)
    if os.environ.get("VN_SHORTS", "1") == "0":   # VNN Specials: no Shorts from the feature render
        print("done", out_mp4, f"{total:.1f}s", "voice:", engine); return
    try:   # vertical YouTube Short of the top stories (uploaded by the scheduled task)
        # Vijay, 26 Nov: each Short = ONE news story (its full spoken report), then the usual end card + production card.
        import shorts, time as _tm
        ts = _tm.strftime("%Y%m%d_%H%M")
        for n, i in enumerate(shorts.pick(cfg["stories"])):
            st = dict(cfg["stories"][i]); vk = f"s{i}" if f"s{i}" in voices else f"h{i}"
            o = shorts.make_short({"stories": [st]}, {"h0": voices[vk]}, HERE, work, header=st.get("section", "News"),
                                  out_name=f"short_{ts}_{n + 1}.mp4")
            print("short:", o, flush=True)
    except Exception as e: print("short skipped:", e, flush=True)
    try:   # special one-story Shorts requested by Vijay: specials/<id>.json (made once, marked <id>.done)
        import glob, shorts, tts as _t
        for sp in sorted(glob.glob(os.path.join(HERE, "specials", "*.json"))):
            done = sp[:-5] + ".done"
            if os.path.exists(done): continue
            spec = json.load(open(sp)); st = spec["story"]; sw = os.path.join(work, "special"); os.makedirs(sw, exist_ok=True)
            if st.get("broll_url"):
                dest = os.path.join(sw, spec["id"] + ".jpg")
                if subprocess.run(["curl", "-sSfL", "-m", "90", "-o", dest, st["broll_url"]]).returncode == 0: st["broll"] = dest
            try: _t.synth_batch([("h0", spec["script"])], sw, groups=[["h0"]])
            except Exception as e: print("special voice: Google failed, Microsoft used:", str(e)[:80], flush=True); _t.synth(spec["script"], os.path.join(sw, "h0.wav"), "edge")
            out = shorts.make_short({"stories": [st]}, {"h0": load(os.path.join(sw, "h0.wav"))}, HERE, sw,
                                    header=spec.get("header", "Special Report"), out_name="special_" + spec["id"] + ".mp4")
            (open(done, "w").write(out + "\n") if os.path.exists(out) else print("special short failed picture QC - not marked done", flush=True)); print("special short:", out, flush=True)
    except Exception as e: print("special short skipped:", e, flush=True)
    print("done", out_mp4, f"{total:.1f}s", "voice:", engine)

def add_opener(out_mp4, work):
    """AI presenter clips around the bulletin (Vijay, 29 Nov 06:28 / 07:34):
      opener/opener.mp4  – greeting, put in front of the bulletin;
      opener/closer.mp4  – sign-off, put just before the "A VIJAY MELPAL PRODUCTION" end card.
    Clips are re-encoded to the bulletin's exact format, then joined without re-encoding the bulletin.
    A clip with its own branding (in-set logo, corner logo, AI PRESENTER lower third and the channel BGM, marker file
    opener/BRANDED) is used as it is; an unbranded clip gets the small "AI Presenter" label."""
    od = os.path.join(HERE, "opener")
    op = next((os.path.join(od, n) for n in ("opener.mp4", "opener.mov") if os.path.exists(os.path.join(od, n))), None)
    # Vijay, 3 Dec 2026 14:16 (Specials "lengthy and boring"): a VNN Special opens cold – no presenter greeting; the
    # title animation is cut to its last seconds (VN_OPEN_CUT) and the spoken hook starts at once.
    cold = os.environ.get("VN_COLD_OPEN") == "1"
    if cold: op = None
    cl = next((os.path.join(od, n) for n in ("closer.mp4", "closer.mov") if os.path.exists(os.path.join(od, n))), None)
    if os.environ.get("VN_FEATURE") == "1" and os.environ.get("VN_SPECIAL_LOOK", "1") == "1": cl = None   # a Special is its own programme: no news presenter sign-off
    if not op and not cl and not cold: return
    branded = os.path.exists(os.path.join(od, "BRANDED"))

    def enc(src, dst, limit=None):
        has_a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout.strip() != ""
        ain = ["-i", src] if has_a else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        if branded:
            fc = f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,format=yuv420p[vo]"
            extra = []
        else:
            lab = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lab)
            tw = text_w("AI Presenter", 30) + 40
            d.rounded_rectangle((60, 50, 60 + tw, 100), 10, fill=(0, 0, 0, 150)); draw_text(d, 80, 88, "AI Presenter", 30, bold=False)
            lp = os.path.join(work, "opener_label.png"); lab.save(lp)
            fc = f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p[vo]"
            extra = ["-i", lp]
        amap = "2:a" if not branded else "1:a"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, *extra, *ain, "-filter_complex", fc,
                        "-map", "[vo]", "-map", amap, *(["-t", str(limit)] if limit else []),
                        "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                        *vrate(), "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-af", "loudnorm=I=-14:TP=-1.2:LRA=9",
                        "-shortest", "-movflags", "+faststart", dst], check=True)

    try:
        parts = []
        if op:
            oe = os.path.join(work, "opener_enc.mp4"); enc(op, oe, None if branded else 12); parts.append(oe)
        # Vijay, 26 Nov: after the presenter's greeting, skip the first 6 s of the 10 s title animation (no long gap)
        cut = float(os.environ.get("VN_OPEN_CUT", "6.0")) if (op or cold) else 0.0
        # Vijay, 9 Dec 2026 ("starts abruptly without a launch"): a Special keeps its whole 10.2 s launch open
        if cold and os.environ.get("VN_FEATURE") == "1" and os.environ.get("VN_SPECIAL_LOOK", "1") == "1": cut = float(os.environ.get("VN_SPECIAL_OPEN_CUT", "0"))
        total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out_mp4],
                                     capture_output=True, text=True).stdout.strip())
        sig = os.path.join(HERE, os.environ.get("VN_MUSIC", "audio2"), "signature.wav")
        credit_len = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", sig],
                                          capture_output=True, text=True).stdout.strip() or 0) if os.path.exists(sig) else 0.0
        if cl and credit_len > 0:
            # body (copied) up to the end card, then the closer, then the end card (re-encoded, same format)
            # Vijay, 29 Nov 09:17: "the promo audio gets cut in some places at the end. And overlaps some places".
            # The end card used to start on the keyframe BEFORE it (rounded down to 2 s): up to 2 s of the outro was cut
            # before the closer and then played again after it, over the end card. Now: body copied up to that keyframe,
            # the few frames up to the EXACT end-card start re-encoded (outro fades out cleanly), then closer, then card.
            t_card = total - credit_len
            t_cr = math.floor(t_card / 2.0) * 2.0   # keyframe (GOP = 50 frames = 2 s) → clean copy join
            body = out_mp4 + ".body.mp4"; mid = out_mp4 + ".mid.mp4"; tail = out_mp4 + ".credit.mp4"; ce = os.path.join(work, "closer_enc.mp4")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(cut), "-i", out_mp4, "-t", str(t_cr - cut),
                            "-c", "copy", "-movflags", "+faststart", body], check=True)
            def reenc(a, b, dst, af):
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-i", out_mp4, *(["-t", f"{b - a:.3f}"] if b else []),
                                "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                                *vrate(), "-r", str(FPS), "-pix_fmt", "yuv420p", "-af", af,
                                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart", dst], check=True)
            if t_card - t_cr > 0.04:
                reenc(t_cr, t_card, mid, "afade=t=out:st=%.3f:d=%.3f" % (max(0.0, t_card - t_cr - 0.35), min(0.35, t_card - t_cr)))
            reenc(t_card, None, tail, "afade=t=in:d=0.05")
            enc(cl, ce)
            parts += [body] + ([mid] if os.path.exists(mid) and t_card - t_cr > 0.04 else []) + [ce, tail]
            tmp = [body, mid, tail]
        else:
            body = out_mp4
            if cut > 0:
                body = out_mp4 + ".cut.mp4"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(cut), "-i", out_mp4, "-c", "copy", "-movflags", "+faststart", body], check=True)
            parts.append(body); tmp = [body] if body != out_mp4 else []
        lst = os.path.join(work, "opener_concat.txt"); joined = out_mp4 + ".join.mp4"
        open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", joined], check=True)
        os.replace(joined, out_mp4)
        for p in tmp:
            if os.path.exists(p): os.remove(p)
        print("presenter clips added:", ", ".join(os.path.basename(p) for p in (op, cl) if p), flush=True)
        if op:   # how far the body moved: opener in front, minus the cut at the start of the body
            od_ = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", oe],
                                       capture_output=True, text=True).stdout.strip() or 0)
            open(os.path.join(work, "opener_shift.txt"), "w").write(f"{od_ - cut:.2f}")
        elif cut > 0:
            open(os.path.join(work, "opener_shift.txt"), "w").write(f"{-cut:.2f}")
    except Exception as e:
        print("presenter clips skipped:", e, flush=True)

if __name__ == "__main__":
    try:   # Vijay (25 Nov 2026): upload the previous day's editions as normal videos, then free the Mac
        if os.path.exists(os.path.expanduser("~/.vijaynews_en_yt_token.json")):
            subprocess.Popen([sys.executable, os.path.join(HERE, "yt_upload.py"), "daily"], cwd=HERE,
                             stdout=subprocess.DEVNULL, stderr=open(os.path.join(HERE, "upload.err"), "a"),
                             start_new_session=True)
    except Exception as e:
        print("daily upload not started:", e, flush=True)
    main(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json", sys.argv[2] if len(sys.argv) > 2 else "vijay_news_bulletin.mp4")
