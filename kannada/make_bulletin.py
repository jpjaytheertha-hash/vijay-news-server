"""Vijay News bulletin renderer.
python3 make_bulletin.py bulletin.json out.mp4
Needs: ffmpeg, Pillow (with raqm), numpy, scipy; music in ./audio (python3 music.py audio)
"""
import json, os, sys, subprocess, math, re, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
# 2 Jan 2027: a newer Pillow rejects numpy ints in crop boxes (render crashed in punch()); coerce every crop box to int.
_pil_crop = Image.Image.crop
def _crop_int(self, box=None):
    return _pil_crop(self, None if box is None else tuple(int(v) for v in box))
Image.Image.crop = _crop_int
from scipy.io import wavfile
from tts import synth, synth_batch, GEMINI_KEYFILE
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

# Vijay, 29 Nov: numbers like "1100 ಕೋಟಿ", "12 ಲಕ್ಷ", "₹5,000" showed boxes – Bebas has no Kannada or ₹.
# Latin digits/signs stay in Bebas; Kannada letters and ₹ use Noto Sans Kannada Bold (smaller, same baseline).
_BEB_OK = set(" 0123456789.,:;%+-–/xX&ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'\"()#*")
def stat_runs(text, size):
    out = []
    for ch in text:
        k = "beb" if ch in _BEB_OK else "kn"
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return [(font(k, size if k == "beb" else int(size * (0.8 if t.strip() == "₹" else 0.6))), t) for k, t in out]
def stat_w(text, size): return sum(f.getlength(t) for f, t in stat_runs(text, size))
def stat_draw(d, x, y, text, size, fill, anchor="ls"):
    w = stat_w(text, size)
    if anchor == "ms": x -= w / 2
    for f, t in stat_runs(text, size):
        d.text((x, y), t, font=f, fill=fill, anchor="ls"); x += f.getlength(t)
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

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def rrect(d, box, r, fill): d.rounded_rectangle(box, r, fill=fill)

# ---------------------------------------------------------------- never credit a competing news outlet (Vijay, 18 Dec 2026
# 18:27 IST, recurring mistake: "on reels you posting on facebook and instagram, do not mention TV9, vishwavani etc, they
# are also a news media we cannot quote their names"). A shot's/clip's "credit" field is written by research and is meant
# to name the OWNER of the picture/video (a ministry, department, team, company...), never a rival news channel or paper -
# channel-rules.md 2b already bans using another outlet's photos/footage at all, so a credit naming one means the asset
# itself should never have been picked, not just that its on-screen label needs rewording. This is a safety net: if a
# blacklisted outlet name still slips into a credit string from research, strip the whole credit (never partially rewrite
# it to look like a real citation) rather than let it reach the screen / a Reel / Facebook / Instagram post.
OUTLET_BLACKLIST = (
    "tv9", "tv 9", "ಟಿವಿ9", "ಟಿವಿ 9", "vishwavani", "ವಿಶ್ವವಾಣಿ", "ani", "pti", "ndtv", "news18", "ನ್ಯೂಸ್18",
    "ಸುವರ್ಣ ನ್ಯೂಸ್", "suvarna news", "public tv", "ಪಬ್ಲಿಕ್ ಟಿವಿ", "kasturi news", "ಕಸ್ತೂರಿ news", "prajavani",
    "ಪ್ರಜಾವಾಣಿ", "udayavani", "ಉದಯವಾಣಿ", "vijaya karnataka", "ವಿಜಯ ಕರ್ನಾಟಕ", "deccan herald", "the hindu",
    "times of india", "indian express", "hindustan times", "india today", "zee news", "ಜೀ ನ್ಯೂಸ್", "aaj tak",
    "republic tv", "cnn", "bbc", "al jazeera", "ians", "news arena india", "dd news",
)
def sanitize_credit(txt):
    if not txt: return txt
    low = txt.lower()
    if any(o in low for o in OUTLET_BLACKLIST):
        print("CREDIT BLOCKED (outlet name found, dropping credit):", txt[:80], flush=True)
        return None
    return txt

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

# ---------------------------------------------------------------- faces stay on screen (Vijay, 10 Dec 2026 12:42: "some videos and
# images playing behind the news narration goes out of screen, the faces go out of screen, see and fix them")
# A picture is never cropped through a face: face_box() finds the faces (OpenCV Haar, all of them → one box); a video that is not
# close to 16:9 (portrait phone clips, 4:3, square) is shown WHOLE over a blurred fill of itself; a near-16:9 clip is cropped only
# in a window that keeps the faces inside; a still's zoom/pan window is clamped so the faces stay in view.
_FB = {}; _CASC = []
def face_box(im):
    """(x0, y0, x1, y1) 0..1 box around all faces in a PIL image, or None."""
    try:
        import cv2
        if not _CASC:
            for n in ("haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt2.xml", "haarcascade_profileface.xml"):
                c = cv2.CascadeClassifier(os.path.join(HERE, "haar", n))   # bundled (some OpenCV installs ship without cv2/data)
                if not c.empty(): _CASC.append(c)
        g = np.array(im.convert("L")); sc = 1.0
        if g.shape[1] > 1280: sc = 1280 / g.shape[1]; g = cv2.resize(g, (1280, int(g.shape[0] * sc)))
        g = cv2.equalizeHist(g); ms = max(22, g.shape[1] // 32); boxes = []
        for c in _CASC:
            for (x, y, w, h) in c.detectMultiScale(g, 1.1, 5, minSize=(ms, ms)): boxes.append((x, y, x + w, y + h))
        if not boxes: return None
        H_, W_ = g.shape
        return (min(b[0] for b in boxes) / W_, min(b[1] for b in boxes) / H_, max(b[2] for b in boxes) / W_, max(b[3] for b in boxes) / H_)
    except Exception:
        return None
def _union(bs):
    bs = [b for b in bs if b]
    return (min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)) if bs else None
def video_face_box(path, w, h, dur):
    """faces over a clip: sampled frames at 8 / 30 / 55 / 80 % of its length, union of the boxes."""
    if path in _FB: return _FB[path]
    bs = []
    for k, f in enumerate((0.08, 0.30, 0.55, 0.80)):
        o = os.path.join(tempfile.gettempdir(), f"fb_{abs(hash(path))}_{k}.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0.0, dur * f):.2f}", "-i", path, "-frames:v", "1", "-q:v", "3", o])
        if os.path.exists(o):
            try: bs.append(face_box(Image.open(o)))
            except Exception: pass
            os.remove(o)
    _FB[path] = _union(bs); return _FB[path]
def video_plan(path, BW, BH):
    """ffmpeg -filter_complex that fits a clip into BW x BH without cutting faces (or most of the picture) off."""
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration",
                            "-of", "csv=p=0:s=,", path], capture_output=True, text=True).stdout.split()
        w, h = [int(x) for x in r[0].split(",")[:2]]
        try: dur = float(r[1])
        except Exception: dur = 4.0
    except Exception:
        w = h = 0; dur = 4.0
    base = f"fps={FPS}"
    contain = (f"[0:v]{base},split[a][b];[a]scale={BW // 8}:{BH // 8}:force_original_aspect_ratio=increase,crop={BW // 8}:{BH // 8},gblur=sigma=3,"
               f"scale={BW}:{BH},eq=brightness=-0.12[bg];[b]scale={BW}:{BH}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[out]")
    if w <= 0 or h <= 0: return f"[0:v]{base},scale={BW}:{BH}:force_original_aspect_ratio=increase,crop={BW}:{BH}[out]"
    ar, tar = w / h, BW / BH
    fb = video_face_box(path, w, h, dur)
    if ar < tar * 0.9 or ar > tar * 1.15:     # portrait / square / 4:3 / ultra-wide: show the whole picture
        return contain
    sc = max(BW / w, BH / h); sw = int(math.ceil(w * sc / 2) * 2); sh = int(math.ceil(h * sc / 2) * 2)
    if sw < BW: sw = BW
    if sh < BH: sh = BH
    # crop window along the axis that overflows; keep the faces inside it (else the whole picture)
    if sw > BW:
        lo, hi = (fb[0], fb[2]) if fb else (0.5, 0.5); span = (hi - lo) * sw; ctr = (lo + hi) / 2 * sw if fb else sw / 2
        if span > BW * 0.92: return contain
        x0 = int(min(max(ctr - BW / 2, 0), sw - BW)); y0 = 0
        if fb and not (x0 <= lo * sw and hi * sw <= x0 + BW): return contain
    else:
        lo, hi = (fb[1], fb[3]) if fb else (0.3, 0.3); span = (hi - lo) * sh; ctr = (lo + hi) / 2 * sh if fb else sh * 0.42
        if span > BH * 0.92: return contain
        y0 = int(min(max(ctr - BH / 2, 0), sh - BH)); x0 = 0
        if fb and not (y0 <= lo * sh and hi * sh <= y0 + BH): return contain
    return f"[0:v]{base},scale={sw}:{sh},crop={BW}:{BH}:{x0}:{y0}[out]"

class BRoll:
    """Short AI visual for one story, shown in the left panel: video (looped) or still image (slow zoom)."""
    BW, BH = 630, 354
    def __init__(self, path, length, size=None):
        self.path, self.len = path, max(1.0, length)
        if size: self.BW, self.BH = size
        self.video = path.lower().endswith((".mp4", ".mov", ".webm", ".m4v"))
        self.mask = Image.new("L", (self.BW, self.BH), 0); ImageDraw.Draw(self.mask).rounded_rectangle((0, 0, self.BW - 1, self.BH - 1), 28, fill=255)
        if self.video:
            fg_ = video_plan(path, self.BW, self.BH)     # faces stay on screen (10 Dec): whole picture or a face-safe window
            self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-stream_loop", "-1", "-i", path, "-an", "-filter_complex", fg_, "-map", "[out]",
                                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            self.n, self.last = 0, None; self._read()
        else:
            # Vijay, 28 Nov: "Modi's image goes out of screen" – a still is never cropped any more: the WHOLE photo is
            # shown (contain) over a blurred, darkened fill of itself, with only a gentle 5% centred zoom.
            im = Image.open(path).convert("RGB")
            sc = max(self.BW / im.width, self.BH / im.height)
            bg = im.resize((int(im.width * sc) + 2, int(im.height * sc) + 2), Image.BILINEAR)
            bg = bg.crop(((bg.width - self.BW) // 2, (bg.height - self.BH) // 2, (bg.width - self.BW) // 2 + self.BW, (bg.height - self.BH) // 2 + self.BH))
            bg = Image.blend(bg.filter(ImageFilter.GaussianBlur(28)), Image.new("RGB", bg.size, (8, 12, 24)), 0.35)
            fc = min(self.BW * 0.97 / im.width, self.BH * 0.97 / im.height)
            fg = im.resize((max(1, int(im.width * fc)), max(1, int(im.height * fc))), Image.LANCZOS)
            bg.paste(fg, ((self.BW - fg.width) // 2, (self.BH - fg.height) // 2)); self.img = bg
            fb_ = face_box(im); ox_, oy_ = (self.BW - fg.width) // 2, (self.BH - fg.height) // 2   # faces in canvas coordinates (0..1)
            self.fb = ((ox_ + fb_[0] * fg.width) / self.BW, (oy_ + fb_[1] * fg.height) / self.BH,
                       (ox_ + fb_[2] * fg.width) / self.BW, (oy_ + fb_[3] * fg.height) / self.BH) if fb_ else None
            self.wide = im.width / im.height >= 1.3 and abs(im.width / im.height - self.BW / self.BH) < 0.45   # near-16:9 photo: safe to crop closer
    def _read(self):
        b = self.p.stdout.read(self.BW * self.BH * 3)
        if len(b) < self.BW * self.BH * 3: return False
        self.last = Image.frombytes("RGB", (self.BW, self.BH), b); self.n += 1; return True
    def at(self, lt):
        if self.video:
            want = int(max(0, lt) * FPS) + 1
            while self.n < want and self._read(): pass
            return self.last
        iw, ih = self.img.size
        # Vijay, 8 Dec 10:00: "the background image can be multiple when reading the news in detail … so that it looks good".
        # A landscape photo that has to carry a long reading alone now changes its view every ~5 s (wide → close on the left →
        # close on the right → centre …) instead of one slow 5 % zoom. Portrait posters / pictures with their own text stay whole.
        if False and getattr(self, "wide", False) and self.len > 9:   # Vijay, 10 Dec 12:46: no zoom/pan crops – nothing may go out of the frame
            nseg = max(2, int(self.len / 5.0)); seg = min(nseg - 1, int(max(0, lt) / (self.len / nseg)))
            su = min(1, max(0, (lt - seg * self.len / nseg) / (self.len / nseg))); su = su * su * (3 - 2 * su)
            zs = (1.0, 1.35, 1.35, 1.22)[seg % 4]; fx = (0.5, 0.3, 0.7, 0.5)[seg % 4]; fy = (0.5, 0.45, 0.45, 0.4)[seg % 4]
            z = zs + 0.06 * su
            x0, y0, cw, ch = self._win(z, fx, fy)
            return self.img.crop((x0, y0, x0 + cw, y0 + ch)).resize((self.BW, self.BH), Image.BILINEAR)
        u = min(1, max(0, lt / self.len)); u = u * u * (3 - 2 * u)
        x0, y0, cw, ch = self._win(1.0 + 0.012 * u, 0.5, 0.5)   # 1.2 % drift only (was 5 %): the whole picture stays on screen
        return self.img.crop((x0, y0, x0 + cw, y0 + ch)).resize((self.BW, self.BH), Image.BILINEAR)
    def _win(self, z, fx, fy):
        """crop window (x0, y0, cw, ch) of the still for zoom z around (fx, fy); a zoom that would cut a face is eased back (faces stay on screen)."""
        iw, ih = self.img.size; fb = getattr(self, "fb", None)
        while True:
            cw = int(iw / z); ch = int(cw * self.BH / self.BW)
            x0 = int((iw - cw) * fx); y0 = int((ih - ch) * fy)
            if not fb or z <= 1.001: return x0, y0, cw, ch
            bx0, by0, bx1, by1 = fb[0] * iw, fb[1] * ih, fb[2] * iw, fb[3] * ih
            if bx1 - bx0 <= cw * 0.96 and by1 - by0 <= ch * 0.96:
                lo, hi = max(0, bx1 - cw), min(iw - cw, bx0); lo2, hi2 = max(0, by1 - ch), min(ih - ch, by0)
                if lo <= hi and lo2 <= hi2: return int(min(max(x0, lo), hi)), int(min(max(y0, lo2), hi2)), cw, ch
            z = max(1.0, z - 0.06)
    def close(self):
        if self.video and self.p.poll() is None: self.p.kill()

# --- one-line captions (Vijay, 29 Nov 06:32) ---
HEAD_HOLD = float(os.environ.get("VN_HEAD_HOLD", "3.0"))
CAP_SIZE, CAP_W = 46, 1560
_capc, _capl, _chipc = {}, {}, {}
def caption_plan(s, ln):
    """[(start, end, line)] – the story body split into single screen lines, timed by length over the reading."""
    key = (s["headline"], round(ln, 2))
    if key in _capc: return _capc[key]
    import re as _re
    sents, cur = [], []
    for wd in s.get("body", "").replace("\n", " ").split():   # sentence ends at . ! ? – but not after an initial like "ಎಸ್."
        cur.append(wd)
        core = wd.rstrip(".!?।")
        initial = len(core) <= 3 and (len(core) <= 1 or core[-1] in "್ಂ")   # ಎಸ್. ಎಂ. ಡಿ.ಕೆ – not a sentence end
        if wd[-1:] in ".!?।" and not initial: sents.append(" ".join(cur)); cur = []
    if cur: sents.append(" ".join(cur))
    chunks = []
    for sn in sents:
        lines = wrap(sn, CAP_SIZE, CAP_W); n = len(lines); mw = CAP_W
        while n > 1 and mw > 600:   # balanced lines, no one-word orphan line
            l2 = wrap(sn, CAP_SIZE, mw - 40)
            if len(l2) > n: break
            lines, mw = l2, mw - 40
        for k, l in enumerate(lines): chunks.append((l, len(l) + (12 if k == len(lines) - 1 else 2)))
    t0, t1 = 0.35, max(0.9, ln - 0.6); tot = sum(w for _, w in chunks) or 1; t = t0; plan = []
    for l, w in chunks:
        d_ = (t1 - t0) * w / tot; plan.append((t, t + d_, l)); t += d_
    _capc[key] = plan; return plan
def caption_layer(line, a):
    if line not in _capl:
        bw = int(text_w(line, CAP_SIZE)) + 84; bh = int(CAP_SIZE * 1.32) + 30
        im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, bw - 1, bh - 1), 16, fill=(4, 10, 28, 196)); d.rectangle((0, 0, 7, bh), fill=GOLD)
        draw_text(d, 46, 15 + int(CAP_SIZE * 1.02), line, CAP_SIZE)
        _capl[line] = im
    im = _capl[line]
    if a < 1:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    return im
# --- highlight lines (Vijay, 30 Nov 19:58: "instead [of the running script] have a summarised highlighted line
# stable, per news topic 1-2 such sub header text … place it where the current script appearing") ---
HL_SIZE, HL_W = 50, 1500
_hll = {}
def is_data_story(s):
    """Vijay, 7 Dec 20:56: the boxed number and the fact/highlight lines belong ONLY to stories where numbers or analytical
    facts are the point (votes, prices, scores, budgets, rates, polls …). Everything else shows just the picture/video
    (+ headline and tag chip). Set by the editor in bulletin.json: "data_story": true. VN_STATS_ALL=1 brings back the
    old behaviour (every story)."""
    if os.environ.get("VN_STATS_ALL") == "1": return True
    return bool(s.get("data_story")) or bool(s.get("breaking_votes"))
def highlight_plan(s, ln):
    """[(start, end, line)]: 1–2 stable summary lines per story (s["highlights"], else the first 2 facts),
    the story time after the headline split evenly between them."""
    if not is_data_story(s): return []
    hls = [h.strip() for h in (s.get("highlights") or s.get("facts") or [])[:2] if h and h.strip()]
    if not hls: return []
    t0, t1 = HEAD_HOLD, max(HEAD_HOLD + 1.0, ln - 0.3); d_ = (t1 - t0) / len(hls)
    return [(t0 + k * d_, t0 + (k + 1) * d_, h) for k, h in enumerate(hls)]
def highlight_layer(line, a):
    if line not in _hll:
        lines = wrap(line, HL_SIZE, HL_W)[:2]; lh = int(HL_SIZE * 1.32)
        bw = int(max(text_w(l, HL_SIZE) for l in lines)) + 96; bh = lh * len(lines) + 34
        im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, bw - 1, bh - 1), 16, fill=(4, 10, 28, 214)); d.rectangle((0, 0, 9, bh), fill=GOLD)
        for j, l in enumerate(lines): draw_text(d, 52, 17 + int(HL_SIZE * 1.02) + j * lh, l, HL_SIZE)
        _hll[line] = im
    im = _hll[line]
    if a < 1:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    return im
# --- DATA STRIP (Vijay, 8 Dec 2026 07:02, screenshot of a full-screen navy card "ಕಂಪನಿ ಏನು ತಯಾರಿಸುತ್ತದೆ?" with 3 boxes:
# "this boxed text appears for each and every news point, the same format. Avoid this immediately. You can show any numbers or
# analytical views but not occupy the entire screen. Let the background image or the video of the news play at the background and
# at the bottom of the screen put these numbers in blocks.") ---
# story["strips"] = [{"line": "<first words of the sentence it belongs to>", "title": "<short heading>",
#                     "items": [["226", "ಬರಪೀಡಿತ ತಾಲ್ಲೂಕುಗಳು", "gold|white|red"], ...]}]   (1–5 blocks; ONLY real numbers / analysis)
# The strip is shown while that sentence is read, over the story's real picture/video, bottom of the screen. Never a full-screen card.
STRIP_COL = {"gold": GOLD, "white": WHITE, "red": (255, 92, 104)}
STRIP_BOTTOM, STRIP_MIN = 900, 2.6      # blocks end at y 900: the credit label (y 912-956) and the ticker (y 970+) stay clear
def _has_kn(t): return any(is_kn(c) for c in t)
def _big_w(t, size): return text_w(t, size) if _has_kn(t) else stat_w(t, size)   # Kannada in the number: Inter digits + Kannada on ONE baseline, same size
def _big_draw(d, x, y, t, size, fill):
    if _has_kn(t): draw_text(d, x, y, t, size, fill=fill, anchor="m")
    else: stat_draw(d, x, y, t, size, fill, anchor="ms")
def compile_strips(s):
    """[(start_frac, end_frac, title, items)] – the sentence that starts with item["line"] (sentence end = next '.', '!' or '?' after a word of 3+ letters)"""
    body = s.get("body", "").replace("\n", " "); n = max(1, len(body)); out = []
    for k, x in enumerate([x for x in (s.get("strips") or []) if x and x.get("items")]):
        pos = body.find((x.get("line") or "").strip()[:25]) if x.get("line") else -1
        t0 = pos / n if pos >= 0 else min(0.9, 0.2 + 0.25 * k)
        m = re.search(r"\S{3,}[.!?](\s|$)", body[pos:]) if pos >= 0 else None
        t1 = (pos + m.end()) / n if m else min(1.0, t0 + 0.18)
        out.append((t0, t1, x.get("title", ""), [list(i) for i in x["items"][:5]]))
    for k in range(len(out) - 1):   # never overlap the next strip
        if out[k][1] > out[k + 1][0]: out[k] = (out[k][0], out[k + 1][0]) + out[k][2:]
    return out
def active_strip(s, lt, ln):
    """(title, items, alpha, rise_px) of the strip to show at story time lt, else None"""
    for t0, t1, title, items in s.get("_strips", []):
        a0 = max(t0 * ln, HEAD_HOLD + 0.5); a1 = min(max(t1 * ln, a0 + STRIP_MIN), ln - 0.4)
        if a0 <= lt < a1:
            a = ease(min(1, (lt - a0) / 0.4)) * min(1, (a1 - lt) / 0.3)
            return title, items, a, int((1 - ease(min(1, (lt - a0) / 0.4))) * 36)
    return None
_stc = {}
# Vijay, 19 Dec 2026: the big number (or, less often, the label) sometimes spilled past its own box on air.
# Cause: ws[] (per-item box width) is capped at 560px for visual balance, but the shared group font size `bs`/`ls`
# was only ever reduced to keep the SUM of (already-capped) box widths under MAXW - a single wide item that hit
# the 560 cap never got its own font shrunk, so its text was drawn wider than the box it was capped into. Fix:
# shrink THIS item's font independently until it actually fits inside its own box (inner width w_ - 2*PAD / w_ - PAD),
# with a safety floor so it never goes unreadably small. strip_qc.py calls these same two helpers so the QC checks
# the real drawing path, not a re-derived guess.
def fit_big_size(big, w_, bs0=78):
    ibs = bs0
    while ibs > 40 and _big_w(big, ibs) > w_ - 2 * 36: ibs -= 4
    return ibs
def fit_lab_size(lab, w_, ls0=30):
    ils = ls0
    if lab:
        while ils > 18 and max((text_w(wd, ils) for wd in lab.split(" ")), default=0) > w_ - 36: ils -= 2
    return ils
def _strap_layer(title, item):
    """Vijay, 30 Dec 2026 16:18 (screenshot of VNN English "14 states, 3 UTs" over the story picture): the English-channel look for ONE key figure -
    red label chip, wide navy strap with a gold edge bar, big white headline figure and a gold one-line sub text. item = [big, sub, colour]."""
    GAPY, PADX, Wd = 30, 40, 1560
    big = item[0]; sub = item[1] if len(item) > 1 else ""
    bs = 76
    while bs > 44 and _big_w(big, bs) > Wd - 2 * PADX - 14: bs -= 4
    ss = 38
    while ss > 24 and sub and text_w(sub, ss) > Wd - 2 * PADX - 14: ss -= 2
    TH = 46 if title else 0; Hp = 24 + bs + (14 + ss if sub else 0) + 26
    im = Image.new("RGBA", (Wd, TH + Hp - (14 if title else 0) + 6), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = TH - (14 if title else 0)
    d.rounded_rectangle((0, y0, Wd, y0 + Hp), 14, fill=(8, 18, 48, 238), outline=(255, 255, 255, 40), width=2)
    d.rounded_rectangle((0, y0, 10, y0 + Hp), 4, fill=GOLD)
    if title:
        cw = int(text_w(title, 28) + 44)
        d.rounded_rectangle((26, 0, 26 + cw, TH), 9, fill=(226, 40, 58, 255))
        draw_text(d, 26 + 22, TH - 11, title, 28, fill=WHITE)
    draw_text(d, PADX + 4, y0 + 24 + bs - 12, big, bs, fill=WHITE)
    if sub: draw_text(d, PADX + 4, y0 + 24 + bs + 14 + ss - 8, sub, ss, fill=GOLD)
    return im
def strip_layer(title, items):
    """small RGBA: heading tab on top, number blocks below (opaque enough to read over any picture)"""
    key = json.dumps([title, items], ensure_ascii=False)
    if key in _stc: return _stc[key]
    if len(items) == 1 and os.environ.get("VN_STRAP", "1") == "1":     # ONE key figure -> the English-channel strap look
        _stc[key] = _strap_layer(title, items[0]); return _stc[key]
    GAP, PAD, BH, MAXW = 22, 36, 172, W - 180
    bs, ls = 78, 30
    while True:
        ws = [int(min(max(_big_w(i[0], bs), text_w(i[1], ls) if len(i) > 1 else 0) + 2 * PAD, 560)) for i in items]
        ws = [max(w_, 230) for w_ in ws]
        if sum(ws) + GAP * (len(ws) - 1) <= MAXW or bs <= 46: break
        bs -= 6; ls = max(24, ls - 1)
    TH = 54 if title else 0; Wd = sum(ws) + GAP * (len(ws) - 1)
    if title: Wd = max(Wd, int(text_w(title, 34)) + 70)   # QC 8 Dec: a heading wider than the blocks was cut off
    Hd = TH + (12 if title else 0) + BH + 8
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if title:
        tw_ = int(min(Wd, text_w(title, 34) + 70))
        d.rounded_rectangle((0, 0, tw_, TH), 14, fill=(4, 10, 28, 232)); d.rectangle((0, 0, 9, TH), fill=GOLD)
        draw_text(d, 34, 40, title, 34)
    x = 0; y0 = TH + (12 if title else 0)
    for i, w_ in zip(items, ws):
        big, lab = i[0], (i[1] if len(i) > 1 else ""); col = STRIP_COL.get((i[2] if len(i) > 2 else "white"), WHITE)
        d.rounded_rectangle((x, y0, x + w_, y0 + BH), 22, fill=(6, 14, 40, 232)); d.rounded_rectangle((x, y0, x + w_, y0 + BH), 22, outline=col, width=4)
        ibs = fit_big_size(big, w_, bs)
        _big_draw(d, x + w_ / 2, y0 + 92, big, ibs, col)
        ils = fit_lab_size(lab, w_, ls)
        lines = wrap(lab, ils, w_ - PAD)[:2]; yb = y0 + (146 if len(lines) == 1 else 134)
        for j, l in enumerate(lines): draw_text(d, x + w_ / 2, yb + j * 34, l, ils, fill=(235, 238, 245), anchor="m")
        x += w_ + GAP
    if len(_stc) > 60: _stc.clear()
    _stc[key] = im; return im
def strip_frame(fr, title, items, a, rise, x0=90):
    im = strip_layer(title, items)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * max(0, a))))
    fr.alpha_composite(im, (x0, STRIP_BOTTOM - im.height + rise))

# ==================================================================================================================
# SCORECARD (Vijay, 24 Dec 2026: "Only show match score card for India playing test, one day and T20 international
# matches. And IPL. Also the score card look is not good, make it as Google search results page format. Team logo
# and score clearly") – a dedicated, two-team "Google sports knowledge-panel" style card, bottom-left, replacing the
# generic number-strip (compile_strips/strip_layer above) for ELIGIBLE cricket stories only. Everything else (other
# sports, a non-India/non-IPL cricket match) never gets this box at all – story["strips"] (if any) still renders the
# old generic numeric strip for those, same as before this change.
#
# Eligibility is checked in CODE (not just left to whoever writes bulletin.json) as a safety net: even if a story
# mistakenly carries a "scorecard" block, it is only drawn when scorecard_eligible(s) is True.
#   - IPL: any match in the Indian Premier League (a league, not just the Indian team) – always eligible.
#   - International cricket: ONLY when India are one of the two sides, AND the format is a men's/women's Test,
#     ODI or T20I (a bilateral or tournament/World Cup match) – never a domestic (Ranji etc.), age-group, or
#     exhibition match. Matches channel-rules.md's 24 Dec 2026 "score-check scope" rule for WHICH matches get the
#     repeated live check; this is the matching rule for which of those get the on-screen scorecard box.
# bulletin.json authoring: story["scorecard"] = {
#   "status": "ಲೈವ್" | "ಅಂತಿಮ" | "ಇಂದು" | "<free text>",      # small pill, top-left of the card
#   "note": "<optional one short line, e.g. target/need>",       # optional, under the two team rows
#   "team1": {"code": "IND", "name": "ಭಾರತ", "score": "191/8", "overs": "20 ಓವರ್"},
#   "team2": {"code": "SL",  "name": "ಶ್ರೀಲಂಕಾ", "score": "64/4", "overs": "8 ಓವರ್"},
#   "batters": [{"name": "ಟಿಲಕ್ ವರ್ಮಾ", "runs": "16", "balls": "10"}, {"name": "ಈಶಾನ್ ಕಿಶನ್", "runs": "8", "balls": "6"}],
#   "bowler": {"name": "ಚಮೀರ", "wickets": "2", "runs": "26", "overs": "4"}
# }   (score/overs optional for a side yet to bat; "overs" may be blank for a completed Test day etc. "batters"/
#     "bowler" are optional – Vijay, 25 Dec 2026: "once in 10 seconds this card to flip and show who is batting and
#     their scores and below bowler n wickets" – when present, the card flips every 10 s between the team-scores
#     face and this batting/bowling face; when absent, only the team-scores face ever shows, same as before.)
CRICKET_TAG = "ಕ್ರಿಕೆಟ್"
_INTL_FORMAT_HINTS = ("t20i", "odi", "test")
def scorecard_eligible(s):
    """True only for: any IPL match, or an India Test/ODI/T20I (international) match. Everything else -> False,
    so no scorecard box is ever drawn for it, whatever bulletin.json happens to carry."""
    if (s.get("tag") or "").strip() != CRICKET_TAG: return False
    tid = (s.get("topic_id") or "").lower()
    if "ipl" in tid: return True
    if "ind" in tid and any(h in tid for h in _INTL_FORMAT_HINTS): return True
    return bool(s.get("scorecard_eligible"))   # explicit manual override escape hatch, logged by whoever sets it
# Team badge – Vijay, 25 Dec 2026: "real team logos" (explicit decision, overriding the earlier flag/colour-only
# default; this is a narrower, deliberate carve-out of ipl-series.md's general "team/league logos are never used
# as our own design element" rule, for this one factual match-identification use only – NOT a licence to use team
# logos decoratively elsewhere, e.g. the IPL auction/trade cards still follow ipl-series.md as written).
# Real crests, one PNG per team code, downloaded from each team's/board's own official website (branding/team_logos/
# <CODE>.png; see claude/scorecard-real-logos-25dec.md for the exact source URL and date for every file) and
# auto-trimmed/backdropped once offline – NOT fetched live during a render. flag_badge() loads the real crest when
# a file exists for that code; TEAM_COLOURS below becomes the fallback only (a team with no logo file yet, or a
# code not in this list at all) – same plain-colour-roundel design as before, so an unknown team never breaks.
TEAM_LOGO_DIR = os.path.join(HERE, "..", "branding", "team_logos")
_team_logo_cache = {}
def _team_logo(code):
    if code not in _team_logo_cache:
        path = os.path.join(TEAM_LOGO_DIR, f"{code}.png")
        _team_logo_cache[code] = Image.open(path).convert("RGBA") if os.path.isfile(path) else None
    return _team_logo_cache[code]
def _logo_needs_dark_backdrop(im):
    """Some official crests are published white-on-transparent (meant for a dark site background) – composited
    straight onto our usual white chip they'd vanish, so detect that case and use a dark chip instead."""
    arr = np.array(im); alpha = arr[..., 3]; opaque = alpha > 200
    if opaque.sum() == 0: return False
    return arr[..., :3][opaque].mean() > 225
TEAM_COLOURS = {   # fallback only, for a team code with no file in branding/team_logos/
    "IND": ([(255, 153, 51), (255, 255, 255), (19, 136, 8)], (16, 24, 56)),
    "SL": ([(0, 71, 39), (255, 191, 0), (139, 0, 29)], WHITE),
    "AUS": ([(0, 43, 127), (255, 205, 0)], WHITE),
    "ENG": ([(207, 20, 43), (255, 255, 255)], (16, 24, 56)),
    "PAK": ([(1, 65, 35), (255, 255, 255)], WHITE),
    "NZ": ([(0, 20, 137), (255, 255, 255)], WHITE),
    "SA": ([(0, 122, 77), (255, 185, 0), (0, 0, 0)], WHITE),
    "WI": ([(127, 0, 0), (255, 215, 0), (0, 0, 0)], WHITE),
    "BAN": ([(0, 106, 78), (240, 54, 42)], WHITE),
    "AFG": ([(0, 0, 0), (211, 19, 24), (0, 151, 71)], WHITE),
    "ZIM": ([(209, 24, 39), (255, 255, 255), (0, 123, 61)], WHITE),
    "IRE": ([(22, 155, 98), (255, 255, 255), (255, 130, 0)], (16, 24, 56)),
    "NEP": ([(0, 48, 135), (220, 20, 60)], WHITE),
    "UAE": ([(0, 115, 47), (255, 255, 255), (0, 0, 0)], WHITE),
    "MI": ([(4, 30, 66)], GOLD),      "CSK": ([(255, 205, 0)], (16, 24, 56)),
    "RCB": ([(43, 0, 0)], (255, 184, 28)), "KKR": ([(45, 15, 90)], GOLD),
    "SRH": ([(255, 106, 0)], (16, 24, 56)), "DC": ([(0, 40, 91)], (227, 24, 55)),
    "PBKS": ([(205, 21, 45)], (192, 192, 192)), "RR": ([(234, 26, 133)], (0, 0, 0)),
    "GT": ([(10, 42, 77)], (184, 150, 90)), "LSG": ([(0, 136, 206)], GOLD),
}
def _default_team_colours(code): return ([(40, 50, 80)], WHITE)
def flag_badge(code, d=108):
    """Circular team badge. Real official crest (branding/team_logos/<code>.png) when we have one, contain-fit
    on a white chip (or a dark chip if the crest itself is a white-on-transparent mark that would vanish on
    white) – else the old flag/team-colour roundel as a fallback."""
    key = (code, d)
    if key not in _fbc:
        im = Image.new("RGBA", (d, d), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        logo = _team_logo(code)
        if logo is not None and np.array(logo.getchannel("A")).min() > 250:
            # a fully-opaque "photo-style" mark (its own background baked in, e.g. a wordmark tile) – cover-fill
            # the whole circle with it rather than contain-fit on a white chip, so it isn't left looking tiny
            lg = logo.resize((d, d), Image.LANCZOS)
            mask = Image.new("L", (d, d), 0); ImageDraw.Draw(mask).ellipse((0, 0, d - 1, d - 1), fill=255)
            im.paste(lg, (0, 0), mask)
        elif logo is not None:
            dark = _logo_needs_dark_backdrop(logo)
            dr.ellipse((0, 0, d - 1, d - 1), fill=((16, 24, 56, 255) if dark else (255, 255, 255, 255)))
            inner = int(d * 0.80)
            lg = logo.copy(); lg.thumbnail((inner, inner), Image.LANCZOS)
            im.alpha_composite(lg, ((d - lg.width) // 2, (d - lg.height) // 2))
        else:
            bands, tcol = TEAM_COLOURS.get(code, _default_team_colours(code))
            mask = Image.new("L", (d, d), 0); ImageDraw.Draw(mask).ellipse((0, 0, d, d), fill=255)
            bg = Image.new("RGBA", (d, d), (0, 0, 0, 255))
            n = len(bands)
            for i, c in enumerate(bands):
                y0, y1 = int(d * i / n), int(d * (i + 1) / n)
                ImageDraw.Draw(bg).rectangle((0, y0, d, y1 + 1), fill=c + (255,))
            im.paste(bg, (0, 0), mask)
            fs = 30 if len(code) <= 2 else 24
            nf = font("beb", fs)
            tw_ = dr.textlength(code, font=nf)   # a soft dark plate behind the code so it reads over any band colour
            dr.rounded_rectangle((d / 2 - tw_ / 2 - 10, d * 0.60, d / 2 + tw_ / 2 + 10, d * 0.60 + fs + 12), 10, fill=(0, 0, 0, 165))
            dr.text((d / 2, d * 0.60 + fs / 2 + 6), code, font=nf, fill=WHITE, anchor="mm")
        dr.ellipse((0, 0, d - 1, d - 1), outline=(255, 255, 255, 230), width=3)
        _fbc[key] = im
    return _fbc[key]
_fbc = {}
SC_STATUS_COL = {"ಲೈವ್": RED, "ಅಂತಿಮ": GREY, "ಇಂದು": GOLD}
_scc = {}
SC_PAD, SC_ROWH, SC_BADGE = 34, 118, 92
def _sc_card_width(sc):
    """Shared width for BOTH faces (team-scores and batting/bowling), so a flip between them never jumps size."""
    teams = [sc.get("team1") or {}, sc.get("team2") or {}]
    code_w = max((text_w((tm.get("code") or "?"), 48) for tm in teams), default=0)
    score_w = max((_big_w((tm.get("score") or ""), 56) + (text_w(tm.get("overs") or "", 24) + 18 if tm.get("overs") else 0) for tm in teams), default=0)
    w1 = SC_PAD + SC_BADGE + 26 + code_w + 60 + score_w + SC_PAD
    batters = sc.get("batters") or []; bowler = sc.get("bowler") or {}
    name_w = max([text_w(b.get("name") or "", 34) for b in batters] + [text_w(bowler.get("name") or "", 34)], default=0)
    w2 = SC_PAD * 2 + name_w + 260   # name + runs*(balls) / wkts-runs(overs) figure on the right
    return int(min(760, max(560, w1, w2)))
def _sc_status_pill(d, status, y):
    """Draws the LIVE/FINAL/TODAY pill at (24, y); returns the y just below it (or y itself if no status)."""
    if not status: return y
    scol = SC_STATUS_COL.get(status, GOLD)
    sw_ = text_w(status, 30) + 46
    rrect(d, (24, y, 24 + sw_, y + 44), 12, scol + (235,))
    if status == "ಲೈವ್": d.ellipse((36, y + 16, 48, y + 28), fill=WHITE)
    draw_text(d, 24 + sw_ / 2 + (10 if status == "ಲೈವ್" else 0), y + 22, status, 30, fill=(WHITE if status != "ಇಂದು" else (16, 24, 56)), anchor="m")
    return y + 54
def scorecard_layer(sc):
    """Face A – Google-knowledge-panel style card: status pill, then one row per team – flag badge, code, big
    score right-aligned – and an optional one-line note (target/need) under the rows."""
    key = ("A", json.dumps(sc, ensure_ascii=False))
    if key in _scc: return _scc[key]
    PAD, ROWH, BADGE = SC_PAD, SC_ROWH, SC_BADGE
    status = (sc.get("status") or "").strip(); note = (sc.get("note") or "").strip()
    teams = [sc.get("team1") or {}, sc.get("team2") or {}]
    Wd = _sc_card_width(sc)
    TH = 58 if status else 0
    NH = 50 if note else 0
    Hd = TH + ROWH * 2 + NH + PAD
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rrect(d, (0, 0, Wd, Hd), 26, (8, 14, 36, 238))
    d.rounded_rectangle((0, 0, Wd, Hd), 26, outline=(255, 255, 255, 60), width=2)
    y = _sc_status_pill(d, status, 14)
    for tm in teams:
        code = (tm.get("code") or "").strip() or "?"
        # Vijay, 24 Dec 2026 ~22:05 IST: "the team names should be 2 or 3 letter country short cut" - the panel
        # shows only the code next to the badge, never the team's spelled-out name ("name" stays in the JSON for
        # narration/our own record elsewhere, just not drawn here).
        score = (tm.get("score") or "").strip()
        overs = (tm.get("overs") or "").strip()
        cy = y + ROWH / 2
        im.alpha_composite(flag_badge(code, BADGE), (PAD, int(y + (ROWH - BADGE) / 2)))
        draw_text(d, PAD + BADGE + 26, cy + 16, code, 48, fill=WHITE, anchor="l")
        if score:
            right_edge = Wd - PAD - 10; sw2 = _big_w(score, 56)
            _big_draw(d, right_edge - sw2 / 2, cy + 18, score, 56, GOLD)   # _big_draw always centres on x
            if overs:
                draw_text(d, right_edge - sw2 - 18, cy + 16, overs, 24, fill=GREY, anchor="r")
        else:
            draw_text(d, Wd - PAD - 10, cy + 16, "ಬ್ಯಾಟ್ ಬಾಕಿ", 26, fill=GREY, anchor="r")
        y += ROWH
    if note:
        d.line((PAD, y + 2, Wd - PAD, y + 2), fill=(255, 255, 255, 40), width=2)
        draw_text(d, Wd / 2, y + NH / 2 + 6, note, 26, fill=(235, 238, 245), anchor="m")
    if len(_scc) > 40: _scc.clear()
    _scc[key] = im; return im
def scorecard_layer_batting(sc):
    """Face B (Vijay, 25 Dec 2026: "once in 10 seconds this card to flip and show who is batting and their scores
    and below bowler n wickets") – same card, same width/status pill, but: up to 2 not-out batters (name, runs*
    (balls)) then a divider then the current bowler (name, wkts/runs (overs)). Only built/shown when the story's
    scorecard actually carries "batters" or "bowler" (active_scorecard below never flips to this face otherwise)."""
    key = ("B", json.dumps(sc, ensure_ascii=False))
    if key in _scc: return _scc[key]
    PAD = SC_PAD
    status = (sc.get("status") or "").strip()
    batters = (sc.get("batters") or [])[:2]
    bowler = sc.get("bowler") or {}
    Wd = _sc_card_width(sc)
    BROWH, DIV = 70, 24
    TH = 58 if status else 0
    LBLH = 34   # small "ಬ್ಯಾಟಿಂಗ್" / "ಬೌಲಿಂಗ್" section labels
    Hd = TH + LBLH + BROWH * max(1, len(batters)) + DIV + LBLH + BROWH + PAD
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rrect(d, (0, 0, Wd, Hd), 26, (8, 14, 36, 238))
    d.rounded_rectangle((0, 0, Wd, Hd), 26, outline=(255, 255, 255, 60), width=2)
    y = _sc_status_pill(d, status, 14)
    draw_text(d, PAD, y + 24, "ಬ್ಯಾಟಿಂಗ್", 26, fill=GOLD, anchor="l"); y += LBLH
    if batters:
        for b in batters:
            name = (b.get("name") or "").strip(); runs = (b.get("runs") or "").strip(); balls = (b.get("balls") or "").strip()
            cy = y + BROWH / 2
            draw_text(d, PAD, cy + 10, name, 34, fill=WHITE, anchor="l")
            fig = f"{runs}*" + (f" ({balls})" if balls else "") if runs else ""
            if fig:
                fw_ = _big_w(fig, 38)
                _big_draw(d, Wd - PAD - fw_ / 2, cy + 12, fig, 38, GOLD)
            y += BROWH
    else:
        draw_text(d, PAD, y + BROWH / 2 + 10, "—", 30, fill=GREY, anchor="l"); y += BROWH
    d.line((PAD, y + DIV / 2, Wd - PAD, y + DIV / 2), fill=(255, 255, 255, 40), width=2); y += DIV
    draw_text(d, PAD, y + 24, "ಬೌಲಿಂಗ್", 26, fill=GOLD, anchor="l"); y += LBLH
    bname = (bowler.get("name") or "").strip()
    cy = y + BROWH / 2
    draw_text(d, PAD, cy + 10, bname or "—", 34, fill=WHITE, anchor="l")
    if bname:
        w_ = (bowler.get("wickets") or "").strip(); r_ = (bowler.get("runs") or "").strip(); o_ = (bowler.get("overs") or "").strip()
        fig = f"{w_}/{r_}" + (f" ({o_} ov)" if o_ else "") if (w_ or r_) else ""
        if fig:
            fw_ = _big_w(fig, 38)
            _big_draw(d, Wd - PAD - fw_ / 2, cy + 12, fig, 38, GOLD)
    if len(_scc) > 40: _scc.clear()
    _scc[key] = im; return im
def scorecard_frame(fr, sc, a, rise, face=0, flip=1.0, x0=90):
    """face 0 = team scores, 1 = batting/bowling; flip in (0,1] horizontally squashes the card around its own
    centre (1 = full width, ->0 right at the swap instant) for the flip animation between faces."""
    im = (scorecard_layer_batting(sc) if face else scorecard_layer(sc))
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * max(0, a))))
    y0 = STRIP_BOTTOM - im.height + rise
    if flip < 0.999:
        nw = max(1, int(im.width * max(0.02, flip)))
        im = im.resize((nw, im.height), Image.BILINEAR)
        fr.alpha_composite(im, (x0 + (scorecard_layer(sc).width - nw) // 2, y0))
    else:
        fr.alpha_composite(im, (x0, y0))
_scc = {}
SC_FLIP_CYCLE, SC_FLIP_DUR = 10.0, 0.36   # flip to the other face every 10 s (Vijay, 25 Dec 2026)
def active_scorecard(s, lt, ln):
    """(scorecard_dict, alpha, rise_px, face, flip) shown for most of the story (after the headline hold), same
    fade timing language as active_strip – only called at all when scorecard_eligible(s) is True (see render
    loop). face/flip drive scorecard_frame's flip animation; face never flips to 1 when there's no batters/bowler
    data to show on that face."""
    sc = s.get("scorecard")
    if not sc: return None
    a0 = HEAD_HOLD + 0.5; a1 = max(a0 + STRIP_MIN, ln - 0.4)
    if not (a0 <= lt < a1): return None
    a = ease(min(1, (lt - a0) / 0.4)) * min(1, (a1 - lt) / 0.3)
    rise = int((1 - ease(min(1, (lt - a0) / 0.4))) * 36)
    has_b = bool(sc.get("batters") or sc.get("bowler"))
    if not has_b:
        return sc, a, rise, 0, 1.0
    t_rel = lt - a0
    boundary = round(t_rel / SC_FLIP_CYCLE) * SC_FLIP_CYCLE
    local = t_rel - boundary   # -cycle/2 .. +cycle/2, 0 = exactly at a flip instant
    face_before = int(max(0, boundary - SC_FLIP_CYCLE / 2) // SC_FLIP_CYCLE) % 2
    if abs(local) < SC_FLIP_DUR / 2:
        flip = max(0.02, abs(local) / (SC_FLIP_DUR / 2))
        face = face_before if local < 0 else (face_before + 1) % 2
    else:
        flip = 1.0
        face = int(t_rel // SC_FLIP_CYCLE) % 2
    return sc, a, rise, face, flip
# ==================================================================================================================

# --- BREAKING vote story (Vijay, 1 Dec 18:46: "use any recent video of the Sansad and play, display the current voting
# numbers on screen in big texts, also a floating 3D 'breaking news'") – bulletin.json story "breaking_votes":
# {"for": 316, "against": 148, "need": 310, "status": "<one short Kannada line>"} ---
_vpc = {}
def vote_panel(bv):
    k = json.dumps(bv, ensure_ascii=False, sort_keys=True)
    if k not in _vpc:
        im = Image.new("RGBA", (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        items = [(str(bv["for"]), "ಪರ", GOLD), (str(bv["against"]), "ವಿರುದ್ಧ", WHITE), (str(bv["need"]), "ಅಗತ್ಯ (2/3)", WHITE)]
        bw, gap = 470, 40; x0 = (W - 3 * bw - 2 * gap) // 2
        for j, (num, lab, col) in enumerate(items):
            x = x0 + j * (bw + gap)
            rrect(d, (x, 20, x + bw, 250), 26, (6, 14, 40, 225))
            d.rounded_rectangle((x, 20, x + bw, 250), 26, outline=col, width=6)
            nf = font("beb", 168); d.text((x + bw / 2, 186), num, font=nf, fill=col, anchor="ms")
            draw_text(d, x + bw / 2, 236, lab, 40, fill=(235, 238, 245), anchor="m")
        if bv.get("status"):
            w_ = text_w(bv["status"], 38) + 60; rrect(d, ((W - w_) // 2, 266, (W + w_) // 2, 322), 14, RED + (240,))
            draw_text(d, W // 2, 307, bv["status"], 38, anchor="m")
        _vpc[k] = im
    return _vpc[k]
_bdg = {}
def breaking_badge(t):
    """floating 3D 'BREAKING NEWS' slab: gentle yaw sway, bob, light sweep, gold edge and shadow"""
    q = round(math.sin(t * 1.6) * 0.42, 2); sw = round((t * 0.45) % 1.6 - 0.3, 2)
    key = (q, sw)
    if key not in _bdg:
        if len(_bdg) > 400: _bdg.clear()
        bw, bh = 760, 150
        face = Image.new("RGBA", (bw, bh), RED + (255,)); d = ImageDraw.Draw(face)
        d.rectangle((0, 0, bw, 10), fill=GOLD); d.rectangle((0, bh - 10, bw, bh), fill=GOLD)
        d.text((bw / 2, 88), "BREAKING NEWS", font=font("beb", 92), fill=WHITE, anchor="ms")
        draw_text(d, bw / 2, 132, "ಬ್ರೇಕಿಂಗ್ ನ್ಯೂಸ್", 34, fill=(255, 235, 160), anchor="m")
        if 0 <= sw <= 1:   # light sweep
            g = Image.new("L", (bw, bh), 0); gd = ImageDraw.Draw(g); cx = int(sw * bw)
            gd.polygon([(cx - 60, 0), (cx + 20, 0), (cx - 40, bh), (cx - 120, bh)], fill=110)
            face.paste(Image.new("RGBA", (bw, bh), (255, 255, 255, 255)), (0, 0), g)
        # perspective (yaw): one side shrinks vertically and the width foreshortens
        c = math.cos(q); sh = 1 - 0.18 * abs(math.sin(q)); nw = max(40, int(bw * c))
        L, R = (bh * sh, bh) if q > 0 else (bh, bh * sh)
        out = Image.new("RGBA", (bw + 40, bh + 60), (0, 0, 0, 0))
        quad = [((bh - L) / 2, 0), ((bh - L) / 2 + L, 0), ((bh - R) / 2 + R, 0), ((bh - R) / 2, 0)]
        src = face.resize((nw, bh))
        dst = Image.new("RGBA", (nw, bh), (0, 0, 0, 0))
        coeffs = None
        # simple vertical squash per column (cheap 3D look)
        for xx in range(0, nw, 4):
            f_ = xx / max(1, nw - 1); hh = int(bh * ((1 - f_) * (L / bh) + f_ * (R / bh)))
            col = src.crop((xx, 0, min(nw, xx + 4), bh)).resize((min(4, nw - xx), max(1, hh)))
            dst.paste(col, (xx, (bh - hh) // 2))
        ox = (bw + 40 - nw) // 2
        shadow = Image.new("RGBA", dst.size, (0, 0, 0, 0)); shadow.putalpha(dst.getchannel("A").point(lambda v: int(v * 0.55)))
        out.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(10)), (ox + 10, 28))
        edge = Image.new("RGBA", dst.size, GOLD + (255,)); edge.putalpha(dst.getchannel("A"))
        out.alpha_composite(edge, (ox + 6, 22)); out.alpha_composite(dst, (ox, 16))
        _bdg[key] = out
    return _bdg[key]

def tag_chip(s):
    # Vijay, 18 Dec 2026 17:46 IST: "the label below the logo... In the special program when there is no
    # categories a dot appears in the box. Remove it when no text." This chip used to always draw "• " + place
    # even when the category (tag) and/or place is empty (no section set, e.g. some Specials) - leaving a lone
    # "•" bullet sitting alone in the box with nothing before or after it. Now: the place segment ("• <place>")
    # is only drawn when place is non-empty; the tag/category box is only drawn when tag is non-empty; and if
    # BOTH are empty, no chip is drawn at all (an empty 1x1 transparent image) rather than an empty box.
    if s["headline"] not in _chipc:
        tag_ = (s.get("tag") or "").strip(); place_ = (s.get("place") or "").strip()
        if not tag_ and not place_:
            _chipc[s["headline"]] = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
        else:
            tw_ = text_w(tag_, 28) if tag_ else 0
            place_txt = ("• " + place_) if place_ else ""
            pw_ = text_w(place_txt, 28) if place_txt else 0
            pad_tag = 40 if tag_ else 0
            im = Image.new("RGBA", (int(tw_ + pw_ + (120 if tag_ and place_txt else 70)), 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, im.width - 1, 55), 12, fill=(4, 10, 28, 170))
            if tag_:
                d.rounded_rectangle((0, 0, int(tw_ + pad_tag), 55), 12, fill=RED); draw_text(d, 20, 40, tag_, 28)
            if place_txt:
                draw_text(d, (tw_ + 62 if tag_ else 20), 40, place_txt, 28, fill=GOLD)
            _chipc[s["headline"]] = im
    return _chipc[s["headline"]]
TEXTIMG = set()   # Vijay, 28 Nov 13:08: shots that carry their own text (our graphics, posters) – no front text over them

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
        for j in range(1, n): st[j] = min(max(st[j], st[j - 1] + 0.12), 1.0)   # every clip shows ≥12 % of the story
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

def paste_clip(fr, im, cx, bottom):
    x0, y0 = int(cx - im.width / 2), int(bottom - im.height)
    sx0, sy0 = max(0, -x0), max(0, -y0); x1, y1 = min(W, x0 + im.width), min(H, y0 + im.height)
    if x1 > max(0, x0) and y1 > max(0, y0):
        fr.alpha_composite(im.crop((sx0, sy0, sx0 + x1 - max(0, x0), sy0 + y1 - max(0, y0))), (max(0, x0), max(0, y0)))

def build_credit():
    """returns credit_frame(lt, ln) -> RGBA frame of the gold 'A VIJAY MELPAL PRODUCTION' end card"""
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
    _ip = os.path.join(HERE, "branding", "vijay_ai_icon.png")
    CR_ICON = Image.open(_ip).convert("RGBA").resize((240, 240), Image.LANCZOS) if os.path.exists(_ip) else None
    # Vijay, 10 Dec 2026 21:19: "At the end just add the VNN logo and a small line saying Vijay Melpal production" -
    # the big gold name card is gone; the end shows only the VNN logo and one small line (signature music unchanged).
    import brand as _brand
    _LOGO = _brand.full(330, dark=True)
    _LINE = font("latr", 38); _TXT = "A Vijay Melpal Production"
    _LW = int(_LINE.getlength(_TXT)) + 40
    _lm = Image.new("RGBA", (_LW, 70), (0, 0, 0, 0)); ImageDraw.Draw(_lm).text((20, 8), _TXT, font=_LINE, fill=(225, 225, 225, 255))
    CR_BG2 = Image.new("RGBA", (W, H), (8, 12, 26, 255))
    def credit_frame(lt, ln):
        fr = CR_BG2.copy()
        a = ease((lt - 0.2) / 0.7)
        if a > 0:
            q = _LOGO.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v * a)))
            fr.alpha_composite(q, (W // 2 - q.width // 2, 400 - q.height // 2 + 90))
        b = ease((lt - 1.0) / 0.7)
        if b > 0:
            q = _lm.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v * b)))
            fr.alpha_composite(q, (W // 2 - q.width // 2, 700))
        fade = (lt - (ln - 1.1)) / 1.1
        if fade > 0: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * min(1, fade)))))
        return fr
    return credit_frame

def spoken_intro(t):
    """Vijay, 27 Nov: the presenter in the opener already says "ನಮಸ್ಕಾರ, ವಿಜಯ್ ನ್ಯೂಸ್‌ಗೆ ಸ್ವಾಗತ" – the voice must not
    repeat it in a different pronunciation, so the spoken intro starts after the greeting (when the opener is used)."""
    import re as _re
    # Vijay, 28 Nov 07:13: a recorded date goes wrong when the loop runs past midnight (it cannot change at 00:01),
    # so the spoken intro never says the date or weekday; the live strip shows the Mac's date and changes by itself.
    _M = "ಜನವರಿ|ಫೆಬ್ರವರಿ|ಮಾರ್ಚ್|ಏಪ್ರಿಲ್|ಜೂನ್|ಜುಲೈ|ಆಗಸ್ಟ್|ಸೆಪ್ಟೆಂಬರ್|ಅಕ್ಟೋಬರ್|ನವೆಂಬರ್|ಡಿಸೆಂಬರ್"
    _D = "ಭಾನುವಾರ|ಸೋಮವಾರ|ಮಂಗಳವಾರ|ಬುಧವಾರ|ಗುರುವಾರ|ಶುಕ್ರವಾರ|ಶನಿವಾರ"
    _K = "\u0C80-\u0CFF"
    _W = r"(?<![" + _K + r"])((" + _M + r"|" + _D + r")[" + _K + r"]*|ಮೇ(?![" + _K + r"]))"
    t = _re.sub(r"[^.!?]*" + _W + r"[^.!?]*[.!?]\s*", "", t).strip() or t
    if not os.path.exists(os.path.join(HERE, "opener", "opener.mp4")): return t
    return _re.sub(r"^\s*(ನಮಸ್ಕಾರ|ಶುಭೋದಯ|ಶುಭ ಸಂಜೆ)\s*[,.]?\s*(ವಿಜಯ್ ನ್ಯೂಸ್‌ಗೆ|ವಿಎನ್‌ಎನ್ ಕನ್ನಡಕ್ಕೆ)\s*ಸ್ವಾಗತ\s*[.!]?\s*", "", t) or t

def spoken_headline(h):
    """Vijay, 27 Nov: headlines must sound like a human anchor, not a bot – speak them as a sentence:
    ';' and ':' become natural pauses (commas) and the line ends with a full stop."""
    import re as _re
    h = _re.sub(r"\s*[;:|]\s*", ", ", h.strip()).rstrip(" ,")
    return h if h.endswith((".", "!", "?")) else h + "."

def main(cfg_path, out_mp4):
    cfg = json.load(open(cfg_path))
    # Vijay, 27 Nov: special video stories (real footage with its own sound, e.g. an officer singing at Rajyotsava).
    # specials/live.json = [{..story fields.., "special_clip": "specials/x.mp4", "credit": "...", "until": "YYYY-MM-DD"}]
    # Each active special is added after the news stories of EVERY bulletin until its date: the anchor introduces it
    # (its "body", with the clip silent behind), then the clip plays full screen with its original sound and the credit.
    try:
        import datetime as _dt
        _sp = json.load(open(os.path.join(HERE, "specials", "live.json")))
        for _x in _sp:
            if _x.get("until", "9999") >= _dt.date.today().isoformat() and os.path.exists(os.path.join(HERE, _x["special_clip"])) \
               and not any(s_.get("special_clip") == _x["special_clip"] for s_ in cfg["stories"]):
                _y = dict(_x); _y["special_clip"] = os.path.join(HERE, _x["special_clip"]); _y["broll"] = _y["special_clip"]
                cfg["stories"].append(_y); print("special story added:", _x.get("id"), flush=True)
    except FileNotFoundError: pass
    except Exception as e: print("specials skipped:", e, flush=True)
    # Vijay, 10 Dec 2026 12:57 (ISRO Special: "narration says here is ISRO president speaking … but the video is not played"):
    # a VNN Special chapter with "film" {"image": official mp4, "start", "dur", "credit"} was read by the voice only (~11 s) and the
    # official video never played. Now it uses the special-clip path: the anchor introduces it (its short body, clip silent behind), then the
    # official video plays FULL SCREEN with its OWN SOUND for "dur" seconds from "start" (the studio-logo intro is skipped), credited.
    # If the video cannot be fetched the chapter is read as before and the render does not fail.
    for _i, _s in enumerate(cfg["stories"]):
        _f = _s.get("film")
        if not _f or _s.get("special_clip"): continue
        try:
            import hashlib as _hf
            _cd = os.path.dirname(os.path.abspath(cfg_path)); _bd = os.path.join(_cd, "broll"); os.makedirs(_bd, exist_ok=True)
            _img = _f["image"]
            if _img.startswith("https://"):
                _src = os.path.join(_bd, "shot_" + _hf.md5(_img.split("?")[0].encode()).hexdigest()[:12] + ".mp4")
                if not os.path.exists(_src):
                    subprocess.run(["curl", "-sSfL", "-m", "300", "-A", "Mozilla/5.0", "-o", _src + ".part", _img], check=True)
                    os.replace(_src + ".part", _src)
            else:
                _src = _img if os.path.isabs(_img) else os.path.join(_cd, _img)
                if not os.path.exists(_src): _src = os.path.join(HERE, _img)
            _ss = float(_f.get("start") or 0); _du = float(_f.get("dur") or 0)
            _cut = os.path.join(_bd, "film_" + _hf.md5(f"{_src}|{_ss}|{_du}".encode()).hexdigest()[:12] + ".mp4")
            if not os.path.exists(_cut):
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{_ss:.2f}", "-i", _src] + (["-t", f"{_du:.2f}"] if _du else []) +
                               ["-vf", f"fps={FPS}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                                "-af", "loudnorm=I=-20:TP=-2:LRA=11", "-c:a", "aac", "-ar", "44100", "-ac", "2", _cut + ".part.mp4"], check=True)
                os.replace(_cut + ".part.mp4", _cut)
            if subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_type", "-of", "csv=p=0", _cut],
                              capture_output=True, text=True).stdout.strip() != "audio": raise RuntimeError("film has no audio track")
            _s["special_clip"] = _cut; _s["broll"] = _cut
            _s["credit"] = sanitize_credit("ವಿಡಿಯೋ ಕೃಪೆ: " + re.sub(r"\s*•.*$", "", _f.get("credit", "")).strip())
            print(f"film for chapter {_i + 1}: {os.path.basename(_src)} {_ss:g}s +{_du:g}s with its own sound", flush=True)
        except Exception as e:
            print(f"film for chapter {_i + 1} failed - narration only:", str(e)[:150], flush=True)
    # Vijay, 30 Dec 2026: "whenever in the news, if the video has audio let it play for 3-5 seconds and then continue the narration"
    # (e.g. traffic police video on wheeling). For each story whose official video shot has a real audio track, the loudest 3-5 s window
    # plays FULL SCREEN with its OWN SOUND (credited) right before the narration. No audio / silent / fetch failure = nothing changes.
    # Per story: "sot": false switches it off; "sot": {"start": s, "dur": 5-10} picks the moment. VN_SOT=0 switches it off for a render.
    # Vijay, 30 Dec 2026 08:35: "videos from government handles or the police play the video with audio for a good 5-10 seconds, then the narration.
    # Do not play audio for a channel like sports or entertainment ones" -> 5-10 s (default 7 s), official owners only.
    _SOT_NO = ("ಕ್ರೀಡ", "ಕ್ರಿಕೆಟ್", "ಬಿಸಿಸಿಐ", "ಐಸಿಸಿ", "ಐಪಿಎಲ್", "ಫುಟ್‌ಬಾಲ್", "ಫುಟ್ಬಾಲ್", "ಹಾಕಿ", "ಒಲಿಂಪಿಕ್", "ಫಿಡೆ", "ಆರ್‌ಸಿಬಿ", "ಲೀಗ್", "ಫೆಡರೇಶನ್", "ಕ್ಲಬ್",
               "ಫಿಲ್ಮ್", "ಸಿನಿಮಾ", "ಚಿತ್ರರಂಗ", "ಸ್ಟುಡಿಯೋ", "ಪ್ರೊಡಕ್ಷನ್", "ಹೊಂಬಾಳೆ", "ಕಲರ್ಸ್", "ಬಿಗ್ ಬಾಸ್", "ಹಾಟ್‌ಸ್ಟಾರ್", "ನೆಟ್‌ಫ್ಲಿಕ್ಸ್", "ಮ್ಯೂಸಿಕ್", "ಸಂಗೀತ", "ಟಿವಿ", "ವಾಹಿನಿ",
               "bcci", "icc", "ipl", "fifa", "fide", "films", "studio", "production", "music", "sports", "cricket")
    _SOT_YES = ("ಪೊಲೀಸ್", "ಪೋಲೀಸ್", "ಸಂಚಾರ", "ಮುಖ್ಯಮಂತ್ರಿ", "ಉಪಮುಖ್ಯಮಂತ್ರಿ", "ಸರ್ಕಾರ", "ಪ್ರಾಧಿಕಾರ", "ಪಾಲಿಕೆ", "ಬಿಬಿಎಂಪಿ", "ಜಿಲ್ಲಾ", "ಇಲಾಖೆ", "ಸಚಿವ", "ಪಿಐಬಿ",
                "ಪ್ರಧಾನ", "ರಾಷ್ಟ್ರಪತಿ", "ಇಸ್ರೊ", "ಇಸ್ರೋ", "ಡಿಆರ್‌ಡಿಒ", "ಸೇನೆ", "ನೌಕಾ", "ವಾಯುಪಡೆ", "ಅಗ್ನಿಶಾಮಕ", "ರೈಲ್ವೆ", "ಮೆಟ್ರೋ", "ಬಿಎಂಆರ್‌ಸಿಎಲ್", "ಬೆಸ್ಕಾಂ", "ಜಲಮಂಡಳಿ",
                "ವಿಮಾನ ನಿಲ್ದಾಣ", "ಆರ್‌ಬಿಐ", "ಆಯೋಗ", "ನ್ಯಾಯಾಲಯ", "ಲೋಕಾಯುಕ್ತ", "ಆಯುಕ್ತ", "ಅಧಿಕಾರಿ", "ಗ್ರೇಟರ್ ಬೆಂಗಳೂರು", "ಸಿಆರ್‌ಪಿಎಫ್", "ಬಿಎಸ್‌ಎಫ್", "ಜಿಬಿಎ", "ಕಾರ್ಪೊರೇಷನ್",
                "ವಿಶ್ವವಿದ್ಯಾಲಯ", "ಆರೋಗ್ಯ", "ಶಿಕ್ಷಣ", "police", "government", "ministry", "corporation", "authority", "nasa", "isro", "drdo")
    def _sot_owner_ok(credit):
        o = re.sub(r"\s*•.*$", "", credit or "").lower()
        return any(k in o for k in _SOT_YES) and not any(k in o for k in _SOT_NO)
    if os.environ.get("VN_SOT", "1") == "1":
        import hashlib as _hs
        _cd = os.path.dirname(os.path.abspath(cfg_path)); _bd = os.path.join(_cd, "broll"); os.makedirs(_bd, exist_ok=True)
        for _i, _s in enumerate(cfg["stories"]):
            if _s.get("special_clip") or _s.get("sot") is False: continue
            _pk = _s.get("sot") if isinstance(_s.get("sot"), dict) else {}
            for _sh in (_s.get("shots") or [])[:6]:
                _img = (_sh or {}).get("image") or ""
                if not (_img.split("?")[0].endswith(".mp4") and _sh.get("credit")): continue
                if not _sot_owner_ok(_sh.get("credit", "")): continue   # Vijay 30 Dec 08:35: own sound ONLY for government/police/official videos, never sports/entertainment
                try:
                    if _img.startswith("https://"):
                        _src = os.path.join(_bd, "shot_" + _hs.md5(_img.split("?")[0].encode()).hexdigest()[:12] + ".mp4")
                        if not os.path.exists(_src):
                            subprocess.run(["curl", "-sSfL", "-m", "120", "-A", "Mozilla/5.0", "-o", _src + ".part", _img], check=True)
                            os.replace(_src + ".part", _src)
                    else:
                        _src = _img if os.path.isabs(_img) else os.path.join(_cd, _img)
                        if not os.path.exists(_src): _src = os.path.join(HERE, _img)
                    if subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=codec_type", "-of", "csv=p=0", _src],
                                      capture_output=True, text=True).stdout.strip() != "audio": continue
                    _raw = subprocess.run(["ffmpeg", "-v", "error", "-t", "90", "-i", _src, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                                          capture_output=True).stdout
                    _a = np.frombuffer(_raw, np.int16).astype(np.float32) / 32768.0
                    _du = min(10.0, max(5.0, float(_pk.get("dur") or 7.0)))
                    if "start" in _pk: _ss = float(_pk["start"])
                    else:
                        _w = int(_du * 16000); _h = 8000
                        if len(_a) < _w: continue
                        _rm = [float(np.sqrt(np.mean(_a[k:k + _h] ** 2))) for k in range(0, len(_a) - _h + 1, _h)]
                        _n = int(_du * 2); _best = max(range(0, max(1, len(_rm) - _n + 1)), key=lambda k: sum(_rm[k:k + _n]))
                        if sum(_rm[_best:_best + _n]) / _n < 0.012: continue    # about -38 dBFS: silent/near-silent track, not worth airing
                        _ss = _best / 2.0
                    _cut = os.path.join(_bd, "sot_" + _hs.md5(f"{_src}|{_ss}|{_du}".encode()).hexdigest()[:12] + ".mp4")
                    if not os.path.exists(_cut):
                        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{_ss:.2f}", "-i", _src, "-t", f"{_du:.2f}", "-vf", f"fps={FPS}",
                                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                                        "-af", "loudnorm=I=-18:TP=-2:LRA=11", "-c:a", "aac", "-ar", "44100", "-ac", "2", _cut + ".part.mp4"], check=True)
                        os.replace(_cut + ".part.mp4", _cut)
                    _s["sot_cut"] = _cut
                    _s["sot_credit"] = sanitize_credit("ವಿಡಿಯೋ ಕೃಪೆ: " + re.sub(r"\s*•.*$", "", _sh.get("credit", "")).strip())
                    print(f"own-sound opener for story {_i + 1}: {os.path.basename(_src)} {_ss:g}s +{_du:g}s", flush=True)
                    break
                except Exception as e:
                    print(f"own-sound opener for story {_i + 1} skipped:", str(e)[:120], flush=True)
    # Vijay, 25 Nov 2026: "never ask for subscribe" – drop any subscribe / bell request from the spoken outro
    o = re.sub(r",?\s*(ಚಾನೆಲ್\s*)?ಸಬ್‌?ಸ್ಕ್ರೈಬ್ ಮಾಡಿ", "", cfg.get("outro", ""))          # "…ನೋಡುತ್ತಿರಿ, ಚಾನೆಲ್ ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ." -> "…ನೋಡುತ್ತಿರಿ."
    o = re.sub(r"[^.]*(ಸಬ್‌?ಸ್ಕ್ರೈಬ್|ಬೆಲ್ ಐಕಾನ್)[^.]*\.", " ", o)                            # any other subscribe/bell sentence
    cfg["outro"] = re.sub(r"\s+", " ", o).strip()
    # Vijay, 26 Nov 2026: the bulletin runs in a loop – never "ಸಂಜೆ/ನಾಳೆ ಮತ್ತೆ ಸಿಗೋಣ"; always the same closing line
    # (one fixed sentence, so its Puck recording is reused every time).
    # VNN rebrand (Vijay, 30 Nov 2026): "ನೀವು ವೀಕ್ಷಿಸುತ್ತಿರುವುದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡ." replaces "ವಿಜಯ್ ನ್ಯೂಸ್ ನೋಡುತ್ತಿರಿ."
    cfg["outro"] = os.environ.get("VN_OUTRO", "ಇವು ಈಗಿನ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು. ಇತ್ತೀಚಿನ ಸುದ್ದಿಗಳೊಂದಿಗೆ ಶೀಘ್ರದಲ್ಲೇ ಮತ್ತೆ ಬರುತ್ತೇವೆ. ನೀವು ವೀಕ್ಷಿಸುತ್ತಿರುವುದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡ. ನಮಸ್ಕಾರ.")
    # the channel name on screen and in the greeting always comes from brand.py, whatever an older bulletin.json says
    cfg["channel"], cfg["channel_en"] = brand.NAME, "VNN"
    cfg["intro"] = re.sub(r"ವಿಜಯ್\s*ನ್ಯೂಸ್\u200c?ಗೆ\s*ಸ್ವಾಗತ", "ವಿಎನ್‌ಎನ್ ಕನ್ನಡಕ್ಕೆ ಸ್ವಾಗತ", cfg.get("intro", ""))
    cfg["intro"] = re.sub(r"ವಿಜಯ್\s*ನ್ಯೂಸ್(\s*ಕನ್ನಡ)?", "ವಿಎನ್‌ಎನ್ ಕನ್ನಡ", cfg["intro"])
    work = os.path.join(HERE, "build"); os.makedirs(work, exist_ok=True)
    A = lambda n: load(os.path.join(HERE, os.environ.get("VN_MUSIC", "audio2"), n))
    intro_m, sting_m, bed_m, outro_m = A("intro.wav"), A("sting.wav"), A("bed.wav"), A("outro.wav")
    # VNN sound family (30 Nov 2026): BREAKING stories get the urgent breaking.wav on their story card (same length/hit)
    breaking_m = A("breaking.wav") if os.path.exists(os.path.join(HERE, os.environ.get("VN_MUSIC", "audio2"), "breaking.wav")) else sting_m
    _isbrk = lambda s_: "BREAKING" in (str(s_.get("tag", "")) + str(s_.get("section", ""))).upper() or "ಬ್ರೇಕಿಂಗ್" in (str(s_.get("tag", "")) + str(s_.get("section", "")))
    texts = [("intro", spoken_intro(cfg["intro"]))] + [(f"h{i}", s.get("headline_spoken") or spoken_headline(s["headline"])) for i, s in enumerate(cfg["stories"])] + [(f"s{i}", s["body"]) for i, s in enumerate(cfg["stories"])] + [("outro", cfg["outro"])]
    # VNN (Vijay, 30 Nov 2026 11:39 "the kannada pronounciation is wrong"): the Canva presenter clip is SILENT (a namaste);
    # the channel's own voice says the greeting over it – same time-of-day word as the intro.
    if os.path.exists(os.path.join(HERE, "opener", "SILENT")) and os.path.exists(os.path.join(HERE, "opener", "opener.mp4")):
        _g = re.match(r"^\s*(ನಮಸ್ಕಾರ|ಶುಭೋದಯ|ಶುಭ ಸಂಜೆ)", cfg.get("intro", ""))
        texts.append(("greet", f"{_g.group(1) if _g else 'ನಮಸ್ಕಾರ'}, ವಿಎನ್‌ಎನ್ ಕನ್ನಡಕ್ಕೆ ಸ್ವಾಗತ."))
    if os.environ.get("VN_DUMP_TEXTS"):   # Vijay 2 Dec 13:18: the Puck-clone (IndicF5) voice is made in parallel first
        json.dump(texts, open(os.environ["VN_DUMP_TEXTS"], "w"), ensure_ascii=False, indent=0); print("texts dumped:", len(texts)); sys.exit(0)
    voices, engine = {}, None
    adir = os.environ.get("VN_ANCHOR", os.path.join(os.path.dirname(os.path.abspath(cfg_path)), "anchor"))
    clips = {}
    batched = False; _PUCK_OUTRO = None
    has_clip = any(os.path.exists(os.path.join(adir, k + e)) for k, _ in texts for e in (".mp4", ".mov", ".webm"))
    # Vijay, 29 Nov 11:11 ("do whatever you think is good"): Sarvam "Chaitra" is the Kannada voice – no daily cap
    # (Gemini TTS is capped at 100 requests/day even on the paid tier, shared with the English channel).
    # Order: Sarvam → Puck → Microsoft (last resort). VN_KN_VOICE=puck puts Puck first again.
    if not has_clip and os.environ.get("VN_KN_VOICE", "puck") == "sarvam" and os.environ.get("VN_SARVAM", "1") == "1":
        import tts as _t0
        if os.path.exists(_t0.SARVAM_KEYFILE):
            try:
                print("Voice: Sarvam Bulbul 'Chaitra' (kn-IN)…", flush=True)
                engine = _t0.sarvam_all(texts, work); batched = True
            except Exception as e:
                print("-> Sarvam voice failed, trying Puck:", str(e)[:200], flush=True)
    if not batched and not has_clip and os.environ.get("VN_TTS", "auto") in ("auto", "gemini") and os.path.exists(GEMINI_KEYFILE):
        for attempt in range(3):   # Google "Puck" is the channel voice: try hard before falling back
            try:
                print("Voice: Google Gemini 'Puck' (3 requests)…", flush=True)
                engine = synth_batch(texts, work); batched = True; break
            except Exception as e:
                daily = "per day" in str(e).lower() or "PerDay" in str(e)
                print(f"Google voice attempt {attempt+1} failed:", str(e)[:200], flush=True)
                if daily or attempt == 2:
                    break
                import time; time.sleep(300)
        if not batched and os.environ.get("VN_SARVAM", "1") == "1" and os.environ.get("VN_KN_VOICE", "puck") != "sarvam":
            # Vijay, 29 Nov 10:12: Puck out of free quota → Sarvam "Chaitra" (human voice) for the WHOLE bulletin
            # instead of dropping stories or using the robotic Microsoft voice.
            import tts as _t
            if os.path.exists(_t.SARVAM_KEYFILE):
                try:
                    print("Voice: Sarvam Bulbul 'Chaitra' (kn-IN)…", flush=True)
                    engine = _t.sarvam_all(texts, work); batched = True
                except Exception as e:
                    print("-> Sarvam voice failed:", str(e)[:200], flush=True)
            else:
                print("-> no Sarvam key (SARVAM_KEY secret)", flush=True)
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
                # Vijay, 27 Nov: "'vijay news noduttiri' is pronounced like bot, make it human" – the sign-off is the same
                # every day, so the human Puck recording of it is reused even when the rest uses the backup voice.
                if "outro" in have: _PUCK_OUTRO = have["outro"]; print("-> sign-off: Puck recording reused", flush=True)
    for k, txt in texts:
        p = os.path.join(work, k + ".wav")
        if k == "outro" and not batched and _PUCK_OUTRO is not None:
            import tts as _t; _t.write_clip(_PUCK_OUTRO, work, "outro"); voices[k] = load(p); continue
        clip = next((os.path.join(adir, k + e) for e in (".mp4", ".mov", ".webm") if os.path.exists(os.path.join(adir, k + e))), None)
        if clip:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", clip, "-vn", "-ar", str(SR), "-ac", "1", p], check=True)
            clips[k] = clip; engine = "presenter clips"
        elif not batched:
            engine = synth(txt, p, os.environ.get("VN_TTS_FALLBACK", "edge") if os.environ.get("VN_TTS", "auto") == "gemini" else os.environ.get("VN_TTS", "auto"))   # 10 Dec: gemini -> F5 fallback
        voices[k] = load(p)
    try:   # Vijay, 27 Nov: never let the voice add an unrequested "Vijay News noduttiri" to a story/headline clip
        import tts as _tt
        _fx = _tt.trim_signoff(voices, SR)
        if _fx: print("extra sign-off trimmed from:", ", ".join(_fx), flush=True)
    except Exception as e: print("sign-off check skipped:", e, flush=True)
    HAS_A = len(clips) > 0
    AH = 860  # presenter height on screen
    readers = {}
    def anchor_frame(k, lt):
        if k not in clips: return None
        if k not in readers: readers[k] = Anchor(clips[k], AH)
        return readers[k].at(lt)
    dur = lambda x: len(x) / SR

    # timeline: (kind, start, length, data)
    tl, t = [], 0.0; SPAUD = {}; SOTAUD = {}
    # Vijay, 30 Dec 2026: BENGALURU NEWS has its own video intro; the VNN network/promo-style slide (10 s "open") that followed it is removed
    # (the VNN lockup still closes the programme). Its music hits (HIT1/HIT2) go with it. Headline pointers: 7 (feature.roll_max, default 7).
    # Vijay, 30 Dec 2026 08:33: "wherever this VNN Vijay News Network slide comes before any news should be removed; fine at the end" - so NO render
    # (regular bulletin, Specials, science, Bengaluru) opens with the 10 s VNN network slide any more; the VNN lockup still closes the programme.
    SKIP_OPEN = True
    if not SKIP_OPEN: tl.append(("open", t, OPEN_LEN, None)); t += OPEN_LEN
    tl.append(("list", t, dur(voices["intro"]) + 1.2, None)); t_voice = {"intro": t + 0.4}; t += tl[-1][2]
    _f_ = cfg.get("feature") or {}
    ROLL_MAX = int(_f_.get("roll_max") or (7 if _f_.get("intro_video") else 0) or os.environ.get("VN_ROLL_MAX", "99")) or len(cfg["stories"])   # Specials: only the top few chapter titles
    for i, s in enumerate(cfg["stories"][:ROLL_MAX]):
        tl.append(("roll", t, dur(voices[f"h{i}"]) + float(os.environ.get("VN_ROLL_HOLD", "2.0")), i)); t_voice[f"h{i}"] = t + 0.18; t += tl[-1][2]
    for i, s in enumerate(cfg["stories"]):
        STING = float(os.environ.get("VN_STING", "3.7")); tl.append(("sting", t, STING, i)); t += STING
        if s.get("sot_cut"):   # 3-5 s of the video's own sound, then the narration
            _wav = os.path.join(work, f"sot{i}.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", s["sot_cut"], "-vn", "-ar", str(SR), "-ac", "2", _wav], check=True)
            SOTAUD[i] = load(_wav); tl.append(("sotclip", t, len(SOTAUD[i]) / SR, i)); t += tl[-1][2]
        tl.append(("story", t, dur(voices[f"s{i}"]) + 1.0, i)); t_voice[f"s{i}"] = t + 0.35; t += tl[-1][2]
        if s.get("special_clip"):
            _wav = os.path.join(work, f"spclip{i}.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", s["special_clip"], "-vn", "-ar", str(SR), "-ac", "2", _wav], check=True)
            SPAUD[i] = load(_wav); tl.append(("spclip", t, len(SPAUD[i]) / SR, i)); t += tl[-1][2]
    tl.append(("close", t, dur(voices["outro"]) + 6.5, None)); t_voice["outro"] = t + 0.4; t += tl[-1][2]
    CLOSE = tl[-1]
    sig_p = os.path.join(HERE, os.environ.get("VN_MUSIC", "audio2"), "signature.wav")
    sig_m = load(sig_p) if os.path.exists(sig_p) else None
    if sig_m is not None:   # end card: "A VIJAY MELPAL PRODUCTION" in big gold letters with signature music
        tl.append(("credit", t, len(sig_m) / SR, None)); t += tl[-1][2]
    global CREDIT_T, BIGCLOSE_T; CREDIT_T = tl[-1][1] if tl[-1][0] == "credit" else t   # studio outro goes in here (add_opener)
    # Vijay, 1 Dec 09:24: with the studio outro, the dark "VNN KANNADA" big-text slide at the end of the close is dropped
    # (the studio outro shows the VNN logo instead – one logo, not two in a row)
    BIGCLOSE_T = CLOSE[1] + CLOSE[2] - 7.5 + 8 * 60 / 140
    total = t
    CLOSE_HIT = CLOSE[2] - 7.5 + 0.6 + 8 * 60 / 140  # outro music final impact (music2; +0.6 = CLOSE_SHIFT below)
    HITS = ([] if SKIP_OPEN else [HIT1, HIT2]) + [st + 0.05 for k, st, ln, d in tl if k in ('sting', 'roll')] + [CLOSE[1] + CLOSE_HIT] + \
           [st + 1.0 for k, st, ln, d in tl if k == "credit"]

    mix = np.zeros((int(total * SR) + SR, 2), np.float32)
    def put(sig, at, g):
        i = int(at * SR); j = min(len(mix), i + len(sig)); mix[i:j] += sig[:j - i] * g
    if not SKIP_OPEN: put(intro_m, 0, 0.95)
    for kind, st, ln, d in tl:
        if kind == "sting": put(breaking_m if _isbrk(cfg["stories"][d]) else sting_m, st - 0.6, 0.75)
        if kind == "roll": put(sting_m, st - 0.62, 0.55)
        if kind in ("list", "story", "roll", "sting"):
            n = int(ln * SR); reps = np.tile(bed_m, (n // len(bed_m) + 1, 1))[:n]
            fade = np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (0.4 * SR))[:, None]
            put(reps * fade, st, float(os.environ.get("VN_BED", "0.24")) * (0.7 if kind == "roll" else 1.0))
    # Vijay, 27 Nov: "at the end, the audio gets off for a second and comes back" – the close music faded to silence
    # ~0.4 s before the production-card music began. Close music now starts 0.6 s later so its fade overlaps the card music.
    CLOSE_SHIFT = 0.6
    put(outro_m, CLOSE[1] + CLOSE[2] - 7.0 + CLOSE_SHIFT, 0.9)
    for kind, st, ln, d in tl:
        if kind == "credit": put(sig_m, st, 1.0)
        if kind == "sotclip":   # 3-5 s of the story video's own sound, short fades
            a_ = SOTAUD[d].copy(); n_ = len(a_); f_ = np.minimum(1, np.minimum(np.arange(n_), n_ - np.arange(n_)) / (0.2 * SR))[:, None]
            put(a_ * f_, st, 1.0)
        if kind == "spclip":   # the clip's own sound (singing), gently faded in/out
            a_ = SPAUD[d].copy(); n_ = len(a_); f_ = np.minimum(1, np.minimum(np.arange(n_), n_ - np.arange(n_)) / (0.3 * SR))[:, None]
            put(a_ * f_, st, 1.0)
    # Vijay, 27 Nov: "keep announcements slightly high" – the headline voice is a little louder than the stories
    for k, st in t_voice.items(): put(voices[k], st, 0.0 if os.environ.get("VN_NOVOICE") else (float(os.environ.get("VN_HEAD_GAIN", "1.2")) if k.startswith("h") else 1.0))
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    wavfile.write(os.path.join(work, "mix.wav"), SR, (mix * 32767).astype(np.int16))

    # ------------------------------------------------ graphics
    bg = make_bg()
    # VNN rebrand (Vijay, 30 Nov 2026): "VNN" on small elements (corner bug), "VNN – Vijay News Network" on the intro
    # and end slates. LOGO = the full slate lockup (VNN KANNADA over VIJAY NEWS NETWORK), BUG = the corner bug.
    LOGO = brand.full(300); BUG = brand.bug(62); WM_BIG = brand.full(300); LOGO_CLOSE = brand.full(250)
    def _txtimg(s_, size_, fill_=WHITE):
        w_ = int(text_w(s_, size_)) + 24; im_ = Image.new("RGBA", (w_, int(size_ * 1.7)), (0, 0, 0, 0))
        draw_text(ImageDraw.Draw(im_), w_ // 2, int(size_ * 0.85), s_, size_, fill=fill_, anchor="m"); return im_
    WM_OPEN = _txtimg(brand.FULL, 64)
    stories = cfg["stories"]
    tick_txt = "   •   ".join(s["headline"] for s in stories) + "   •   "
    tw = int(text_w(tick_txt, 36)) + 10
    TICK_PX = 3   # Vijay, 30 Dec 18:03 "stuck for a fraction of a second … smooth, easy for eyes": 3 px per frame (75 px/s, smaller steps = less judder, easier to read). Rendered file measured 30 Dec: constant motion every frame, so any remaining hitch is live-encode side. Vijay, 27 Dec: "scroll smooth, no cut cut n move, and a bit slow" - exactly 4 px every frame (100 px/s; was 140 px/s from float time = 5/6 px judder)
    tick = Image.new("RGB", (tw * 2 + 10, 64), (255, 255, 255)); td = ImageDraw.Draw(tick)
    for k in range(2): draw_text(td, k * tw, 46, tick_txt, 36, fill=NAVY)

    chrome = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(chrome)
    # VNN corner bug (same corner and footprint as the old logo). Since 1 Dec 2026 (Vijay) it is animated and drawn per
    # frame by BUG_AT(t): KANNADA -> 3D roll -> ಕನ್ನಡ -> waving Kannada flag (brand_roll.py). VN_STATIC_BUG=1 = old still bug.
    # It floats as a 3D slab (like the studio-intro logo), so BUG_AT images carry a margin: BUG_XY places them.
    if os.environ.get("VN_STATIC_BUG") == "1": BUG_AT = lambda t_: BUG; BUG_XY = (60, 50)
    else:
        try:   # a logo problem must never stop a bulletin: fall back to the still bug
            import brand_roll; brand_roll.bug_at(62, 0.0); brand_roll.bug_at(62, 11.5)
            def BUG_AT(t_):
                try: return brand_roll.bug_at(62, t_)
                except Exception: return BUG_STILL
            BUG_XY = (60 - brand_roll.pad(62), 50 - brand_roll.pad(62))
            BUG_STILL = Image.new("RGBA", BUG_AT(0.0).size); BUG_STILL.alpha_composite(BUG, (brand_roll.pad(62), brand_roll.pad(62)))
        except Exception as e:
            print("animated bug unavailable, using the still bug:", repr(e))
            BUG_AT = lambda t_: BUG; BUG_XY = (60, 50)
    # Vijay, 28 Nov 00:57: a fixed date went stale after midnight (screen said Friday 27 on Saturday 28).
    # The live date + time is drawn by the stream (GO_LIVE clock box); this corner shows a badge instead.
    # (28 Nov 01:14, Vijay) the corner stays clear: "24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್" is in the stream's bottom strip (branding/strip_label.png)
    cd.rectangle((0, H - 110, W, H - 46), fill=WHITE); cd.rectangle((0, H - 46, W, H), fill=NAVY)
    cd.rectangle((0, H - 110, 290, H - 46), fill=RED); draw_text(cd, 145, H - 64, "ಮುಖ್ಯಾಂಶಗಳು", 34, anchor="m")
    cd.rectangle((0, H - 112, W, H - 108), fill=GOLD)
    draw_text(cd, W - 60, H - 14, ("ಸಂಪೂರ್ಣ AI ಸುದ್ದಿ ವಾಹಿನಿ • AI ನಿರೂಪಕಿ ಮತ್ತು ಧ್ವನಿ" if HAS_A else "ಸಂಪೂರ್ಣ AI ಸುದ್ದಿ ವಾಹಿನಿ • AI ಧ್ವನಿ • ಸಾಂಕೇತಿಕ ಗ್ರಾಫಿಕ್ಸ್"), 22, fill=GREY, bold=False, anchor="r")

    def base(t, with_chrome=True, ticker=True):
        off = int((t * 18) % 600); fr = bg.crop((off, 0, off + W, H)).convert("RGBA")
        if with_chrome:
            fr.alpha_composite(chrome); fr.alpha_composite(BUG_AT(t), BUG_XY)
            if ticker:
                o = (int(round(t * FPS)) * TICK_PX) % tw; fr.paste(tick.crop((o, 0, o + W - 300, 64)), (300, H - 110))
        return fr

    IG_H = {"draw_text": draw_text, "text_w": text_w, "stat_draw": stat_draw, "stat_w": stat_w}
    for _s in stories: _s["_infos"] = infographic.compile(_s) if infographic else []   # infographics (10 Dec)
    for _s in stories: _s["_strips"] = compile_strips(_s)   # data strip (8 Dec): numbers as bottom blocks over the playing picture
    # per-story AI visuals: "broll" in bulletin.json = path to a short .mp4 or an image (relative to bulletin.json)
    brolls = {}; OFFN = {}
    FULLB = os.environ.get("VN_BROLL_FULL", "1") == "1"   # Vijay, 26 Nov: show the story video full screen
    if not HAS_A:
        cdir = os.path.dirname(os.path.abspath(cfg_path))
        import pixabay_vis as _px
        _used = set(); BSRC = {}
        for i, s in enumerate(stories):
            # Vijay, 27 Nov: "use actual images and video from the official government x.com channels … police departments
            # … mention the source". story["official_media"] = [{"url", "type": "image"|"video", "credit"}] (written by the
            # bulletin task from official government/police posts only) – shown FIRST, with "ಚಿತ್ರ ಕೃಪೆ: …" on screen.
            if s.get("shots") and not s.get("broll") and FULLB:
                import hashlib as _h; sp_, st_, kd_ = [], [], []
                body_ = s.get("body", ""); n_ = max(1, len(body_))
                os.makedirs(os.path.join(cdir, "broll"), exist_ok=True)
                for sh in s["shots"][:int(os.environ.get("VN_MAX_SHOTS", "6"))]:
                    p_ = None; kind_ = "pixabay"
                    img = (sh or {}).get("image")
                    if img:
                        if img.startswith("https://"):
                            ext = ".mp4" if ".mp4" in img.split("?")[0] else ".jpg"
                            dest = os.path.join(cdir, "broll", "shot_" + _h.md5(img.split("?")[0].encode()).hexdigest()[:12] + ext)
                            if not os.path.exists(dest):
                                r = subprocess.run(["curl", "-sSfL", "-m", "90", "-A", "Mozilla/5.0", "-o", dest + ".part", img])
                                if r.returncode == 0 and os.path.exists(dest + ".part") and os.path.getsize(dest + ".part") > 5000: os.replace(dest + ".part", dest)
                            if os.path.exists(dest): p_ = dest
                            # "start": skip the studio logo / intro swirl at the head of an official video; "dur": keep only that many seconds
                            # (Vijay, 10 Dec: the ISRO clips opened on the ISRO "Presents" logo). Ported from the English renderer.
                            if p_ and p_.endswith(".mp4") and (float(sh.get("start") or 0) > 0 or sh.get("dur") or sh.get("slow")):
                                ss_ = float(sh.get("start") or 0); du_ = float(sh.get("dur") or 0); sl_ = float(sh.get("slow") or 1)
                                cut_ = p_[:-4] + f"_ss{ss_:g}_d{du_:g}_x{sl_:g}.mp4"
                                if not os.path.exists(cut_):
                                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ss_:.2f}", "-i", p_, "-an"]
                                                   + (["-t", f"{du_:.2f}"] if du_ else []) + (["-vf", f"setpts={sl_:g}*PTS"] if sl_ != 1 else []) + [
                                                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", cut_])
                                if os.path.exists(cut_) and os.path.getsize(cut_) > 5000: p_ = cut_
                        else:
                            q_ = img if os.path.isabs(img) else os.path.join(cdir, img)
                            if not os.path.exists(q_) and not os.path.isabs(img):
                                q_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), img)   # "pictures/..." lives in kannada/
                            if os.path.exists(q_): p_ = q_
                        kind_ = "official" if sh.get("credit") else "ai"
                    elif sh.get("query") and (sh.get("place") or any(w_ in sh["query"].lower() for w_ in ("skyline", "palace", "vidhana", "india gate", "landmark", "tower", "big ben", "marine drive", "charminar", "temple", "fort", "beach", "city"))):
                        # place / landmark shot: the place's own name must be in the clip's tags (same search as place clips)
                        try:
                            _tmp = dict(s); _tmp["place_query"] = sh["query"]; _tmp["place_query_active"] = True
                            p_ = _px.place_clip(_tmp, _used, os.path.join(cdir, "broll"))
                        except Exception as e: print("place shot skipped:", e, flush=True)
                    elif sh.get("query"):
                        # geography: a line that names a foreign place may show that place even inside an Indian story
                        s["place_query_active"] = any(f_ in sh["query"].lower() for f_ in _px.FOREIGN_TAGS)
                        try: p_, _k = _px.fetch(s, _used, os.path.join(cdir, "broll"), want_video=True, photos=True, qlist=[sh["query"]], need=sh.get("need"))
                        except Exception as e: print("shot skipped:", e, flush=True)
                    if not p_: print("SHOT MISSING story", i + 1, ":", (sh.get("line") or "")[:30], "|", sh.get("query") or (sh.get("image") or "")[-40:], flush=True)
                    if p_:
                        pos = body_.find((sh.get("line") or "").strip()[:25]) if sh.get("line") else -1
                        sp_.append(p_); st_.append(pos / n_ if pos >= 0 else None); kd_.append(kind_)
                        if sh.get("textimg") or os.path.basename(p_).startswith("vn_"): TEXTIMG.add(os.path.basename(p_))
                        s.setdefault("_shot_credits", []).append(sanitize_credit("ಚಿತ್ರ ಕೃಪೆ: " + sh["credit"]) if sh.get("credit") else None)
                        if kind_ == "official" and not s.get("credit"): s["credit"] = sanitize_credit("ಚಿತ್ರ ಕೃಪೆ: " + sh["credit"])
                s.pop("place_query_active", None)
                if sp_:
                    for j in range(len(st_)):   # shots without a found line: spread evenly between neighbours
                        if st_[j] is None: st_[j] = j / len(st_)
                    s["broll"] = sp_[0]; s["_shots"] = (sp_, st_, kd_); BSRC[i] = "pixabay" if kd_[0] == "pixabay" else "ai"
                    if sp_[0].lower().endswith(".mp4"):
                        _st = _px.still_from_video(sp_[0])
                        if _st: s["broll_still"] = _st
                    print("shots for story", i + 1, ":", ", ".join(f"{os.path.basename(a)}@{b:.2f}({c})" for a, b, c in zip(sp_, st_, kd_)), flush=True)
            if s.get("official_media") and not s.get("broll"):
                import hashlib as _h; offs = []
                os.makedirs(os.path.join(cdir, "broll"), exist_ok=True)
                for m_ in s["official_media"][:3]:
                    u = (m_ or {}).get("url")
                    if not u or not u.startswith("https://"): continue
                    ext = ".mp4" if m_.get("type") == "video" or ".mp4" in u.split("?")[0] else ".jpg"
                    dest = os.path.join(cdir, "broll", "off_" + _h.md5(u.encode()).hexdigest()[:12] + ext)
                    if not os.path.exists(dest):
                        r = subprocess.run(["curl", "-sSfL", "-m", "90", "-A", "Mozilla/5.0", "-o", dest + ".part", u])
                        if r.returncode == 0 and os.path.exists(dest + ".part") and os.path.getsize(dest + ".part") > 5000: os.replace(dest + ".part", dest)
                    if os.path.exists(dest): offs.append(dest)
                if offs:
                    s["broll"] = offs[0]; s["_official"] = offs; BSRC[i] = "official"
                    s["credit"] = s.get("credit") or sanitize_credit("ಚಿತ್ರ ಕೃಪೆ: " + (s["official_media"][0].get("credit") or "ಅಧಿಕೃತ ಖಾತೆ (ಎಕ್ಸ್)"))
                    print("official media for story", i + 1, ":", ", ".join(os.path.basename(x) for x in offs), flush=True)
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
                        brolls[i] = MultiBRoll(sp_, ln, (W, H), st_, kd_) if len(sp_) > 1 else BRoll(sp_[0], ln, (W, H))
                    elif s.get("_official") and FULLB:   # official pictures/video first, then one real stock clip for long stories
                        offs = s["_official"][:3]; extra = []
                        if ln >= 14 and len(offs) < 3:
                            try:
                                p2, k2 = _px.fetch(s, _used, os.path.join(cdir, "broll"), photos=False)
                                if p2: extra = [p2]
                            except Exception as e: print("stock clip skipped:", e, flush=True)
                        OFFN[i] = len(offs); more = offs[1:] + extra; bp = offs[0]
                        brolls[i] = MultiBRoll(offs + extra, ln, (W, H)) if len(offs + extra) > 1 else BRoll(bp, ln, (W, H))
                    elif more and ln >= 12:
                        brolls[i] = MultiBRoll([bp] + more[:2], ln, (W, H))
                    else:
                        brolls[i] = BRoll(bp, ln, (W, H) if FULLB else None)
                    print("visual for story", i + 1, ":", ", ".join(os.path.basename(x) for x in ([bp] + more[:3] if s.get("_shots") else [bp] + (more[:2] if more and ln >= 12 else []))), flush=True)
                except Exception as e: print("visual skipped for story", i + 1, ":", e, flush=True)
    LBL_Y = H - 178   # picture/video credit + "AI ಸಾಂಕೇತಿಕ ದೃಶ್ಯ" labels: bottom-right, just above the ticker (Vijay, 5 Dec 2026 17:19; was top-right).
    # Vijay, 18 Dec 2026 21:08: "the video or image credit placement at the right bottom side sometime block the text
    # appearing on the screen, so place it slightly above and reduce font and remove background black box in it." Moved
    # up further from the caption band (was H-124), font shrunk and the solid box replaced by a soft text shadow below.
    SPR = {}; _SPL = {}; RB = {}
    ROLL_DIM = Image.new("RGBA", (W, H), (6, 12, 30, 105))   # darken the headline background video a little
    def _shadow_label(w_, h_, txt, size):
        # Vijay, 18 Dec 2026 21:08: no solid background box any more - a soft dark drop-shadow under the text keeps it
        # readable over any picture/video without blocking what's behind it, and takes far less vertical room.
        im = Image.new("RGBA", (w_, h_), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        cy = h_ - 10
        for dx, dy, a in ((0, 2, 110), (1, 1, 90), (-1, 1, 90), (0, 1, 90)):
            draw_text(dd, w_ // 2 + dx, cy + dy, txt, size, fill=(0, 0, 0, a), anchor="m", bold=False)
        draw_text(dd, w_ // 2, cy, txt, size, fill=(235, 235, 235, 255), anchor="m", bold=False)
        return im
    def sp_label(i, txt=None):   # "ವಿಡಿಯೋ ಕೃಪೆ: …" label for real footage (never the "AI ಸಾಂಕೇತಿಕ ದೃಶ್ಯ" label); txt = per-shot credit
        if txt: i = ("t", txt)
        if i not in _SPL:
            txt = txt or stories[i].get("credit") or "ವಿಡಿಯೋ ಕೃಪೆ: ಸಾಮಾಜಿಕ ಜಾಲತಾಣ"; w_ = int(text_w(txt, 19)) + 24
            _SPL[i] = _shadow_label(w_, 34, txt, 19)
        return _SPL[i]
    BLABEL = _shadow_label(210, 30, "AI ಸಾಂಕೇತಿಕ ದೃಶ್ಯ", 18)
    PLABEL = _shadow_label(250, 30, "ಸಾಂಕೇತಿಕ ದೃಶ್ಯ • Pixabay", 18)
    if not HAS_A: pass
    else: BSRC = {}
    if brolls:
        cd.rectangle((W - 1000, H - 40, W, H), fill=NAVY)
        draw_text(cd, W - 60, H - 14, "ಸಂಪೂರ್ಣ AI ಸುದ್ದಿ ವಾಹಿನಿ • AI ಧ್ವನಿ • ಸಾಂಕೇತಿಕ ದೃಶ್ಯಗಳು", 22, fill=GREY, bold=False, anchor="r")

    # full-screen video stories: darken left side / top / bottom so the text stays readable
    GRAD = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if brolls and FULLB:
        xs = np.linspace(0, 1, W); ys = np.linspace(0, 1, H)
        # Vijay, 1 Dec 11:26 "slight dark shadow at the left hand side of the screen": the left-side darkening (for the old
        # fact lines on the left) is gone; only light top/bottom bands remain (logo, tag chip, highlight and ticker have their own boxes)
        ax = np.zeros_like(xs)
        ay = np.maximum(np.clip(1 - ys / 0.14, 0, 1) * 90, np.clip((ys - 0.80) / 0.20, 0, 1) * 110)
        a = np.clip(np.maximum(ax[None, :], ay[:, None]), 0, 225).astype(np.uint8)
        GRAD = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [Image.fromarray(a, "L")])
    FXS = {}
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
            p.alpha_composite(icon(s["icon"], 96), (x, ys - 96))
            sw = stat_w(s["stat"], 130)
            stat_draw(d, x + 120, ys, s["stat"], 130, GOLD)
            for j, ln in enumerate(wrap(s["stat_label"], 34, 1000 - sw - 150)[:2]): draw_text(d, x + 150 + sw, ys - 50 + j * 44, ln, 34)
            draw_text(d, x, 948, f"ಸುದ್ದಿ {i+1} / {len(stories)}", 24, fill=GREY, bold=False)   # Vijay, 28 Nov 15:26: no news sources on screen
            panels.append((p, ys - 4)); continue
        if i in brolls and FULLB:
            # Vijay, 28 Nov 08:43: on the story slide the number is small, top left; the news text is big and fills the screen.
            x = 90; tagw = text_w(s["tag"], 32); FXS[i] = (90, 1560)
            rrect(d, (x, 222, x + tagw + 44, 282), 12, RED); draw_text(d, x + 22, 266, s["tag"], 32)
            draw_text(d, x + tagw + 70, 266, "• " + s["place"], 32, fill=GOLD)
            # small stat chip, top left (above the tag)
            if is_data_story(s):
                sw_ = stat_w(s["stat"], 50); lab = wrap(s["stat_label"], 26, 560)[:1]
                cw = int(sw_ + 40 + (text_w(lab[0], 26) + 30 if lab else 0))
                rrect(d, (x, 146, x + cw, 206), 12, (8, 14, 34, 215)); d.rectangle((x, 146, x + 6, 206), fill=GOLD)
                stat_draw(d, x + 22, 196, s["stat"], 50, GOLD)
                if lab: draw_text(d, x + 22 + sw_ + 18, 188, lab[0], 26)
            # Vijay, 10 Dec 2026 20:34: the headline strip that opens each story sat over the middle of the picture and covered faces;
            # it now sits at the BOTTOM (above the highlight line / ticker), and shows for the same fixed time on every story.
            hl = wrap(s["headline"], 62, 1250); hl = hl[:2]
            for j, ln in enumerate(hl):
                yb = 936 - (len(hl) - 1 - j) * 86
                rrect(d, (x - 20, yb - 70, x + text_w(ln, 62) + 30, yb + 18), 14, (6, 12, 30, 215))
                d.rectangle((x - 20, yb - 70, x - 14, yb + 18), fill=GOLD)
                draw_text(d, x, yb - 8, ln, 62)
            draw_text(d, x, 196 if not is_data_story(s) else 134, f"ಸುದ್ದಿ {i+1} / {len(stories)}", 24, fill=(225, 225, 225), bold=False)   # story counter now at the top (bottom is the headline)
            panels.append((p, 382 + len(hl[:2]) * 104 - 50)); continue
        rrect(d, (90, 200, 720, 900), 36, (255, 255, 255, 18)); rrect(d, (90, 200, 720, 212), 6, RED)
        if i in brolls:
            sz = 150 if len(s["stat"]) <= 5 else 110
            stat_draw(d, 405, 720, s["stat"], sz, GOLD, anchor="ms")
            for j, ln in enumerate(wrap(s["stat_label"], 34, 580)[:2]): draw_text(d, 405, 776 + j * 44, ln, 34, anchor="m")
        else:
          p.alpha_composite(icon(s["icon"], 150), (330, 250))
          sz = 260 if len(s["stat"]) <= 3 else (200 if len(s["stat"]) <= 5 else 150)
          stat_draw(d, 405, 590, s["stat"], sz, GOLD, anchor="ms")
          for j, ln in enumerate(wrap(s["stat_label"], 40, 560)): draw_text(d, 405, 660 + j * 54, ln, 40, anchor="m")
        draw_text(d, 405, 860, f"ಸುದ್ದಿ {i+1} / {len(stories)}", 28, fill=GREY, anchor="m", bold=False)
        x = 800; tagw = text_w(s["tag"], 32)
        rrect(d, (x, 222, x + tagw + 44, 282), 12, RED); draw_text(d, x + 22, 266, s["tag"], 32)
        draw_text(d, x + tagw + 70, 266, "• " + s["place"], 32, fill=GOLD)
        hl = wrap(s["headline"], 70, 1040)
        for j, ln in enumerate(hl[:2]): draw_text(d, x, 380 + j * 96, ln, 70)
        pass   # Vijay, 28 Nov 15:26: news sources are never shown; only picture/video credits
        panels.append((p, 380 + len(hl[:2]) * 96))

    FMAXW = W - FX - 140   # text width available for a fact line
    MW_BIG = lambda mw: mw >= 1500   # full-screen story slide (big text)
    def fact_plan(s, y0, FX=FX, FMAXW=FMAXW):
        # Vijay, 26 Nov: facts must be shown complete – wrap to 2 lines and shrink the font until all fit (never cut).
        for size in ((58, 54, 50, 46, 42, 38, 34, 30, 28) if MW_BIG(FMAXW) else (40, 36, 33, 30, 28)):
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

    strap = Image.new("RGBA", (760, 84), (0, 0, 0, 0)); sd_ = ImageDraw.Draw(strap)
    an = cfg.get("anchor_name", "AI ನಿರೂಪಕಿ"); aw = text_w(an, 34) + 50
    sd_.rectangle((0, 0, aw, 84), fill=RED); draw_text(sd_, 25, 56, an, 34)
    sd_.rectangle((aw, 0, 760, 84), fill=(255, 255, 255, 235)); draw_text(sd_, aw + 25, 56, cfg["channel"], 34, fill=NAVY)
    ACX = 1490  # presenter centre x

    def add_anchor(fr, k, t, show_strap=False, cx=ACX):
        im = anchor_frame(k, t - t_voice[k]) if k in t_voice else None
        if im is None: return
        paste_clip(fr, im, cx, H - 112)
        if show_strap:
            a = ease((t - t_voice[k]) / 0.4)
            if a > 0: fr.alpha_composite(strap, (int(cx - 380 + (1 - a) * 100), H - 230))

    credit_frame = build_credit()

    # ------------------------------------------------ frame generator
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", os.path.join(work, "mix.wav"),
                           "-c:v", "libx264", "-preset", "veryfast", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0", "-b:v", "4500k", "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.2:LRA=9", "-ar", "44100", "-ac", "2", "-shortest", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    nframes = int(total * FPS)
    seg_i = 0; _held = None
    for fi in range(nframes):
        t = fi / FPS
        while seg_i < len(tl) - 1 and t >= tl[seg_i][1] + tl[seg_i][2]: seg_i += 1
        kind, st, ln, data = tl[seg_i]; lt = t - st

        if kind == "open":
            fr = base(t, with_chrome=False); d = ImageDraw.Draw(fr)
            # streaks
            for k in range(14):
                y = (k * 83 + 40) % H; x = (lt * (900 + k * 70) + k * 300) % (W + 800) - 400
                if 560 <= y <= 700 or 820 <= y <= 900: continue   # no streak across the network name / tagline (looked struck through)
                d.rectangle((x, y, x + 260 + k * 10, y + 3), fill=(255, 255, 255, 60))
            if lt < HIT1:
                words = ["ಸತ್ಯ", "ನಿಖರ", "ವೇಗ"]; wi = min(2, int(lt / (HIT1 / 3))); ll = lt - wi * HIT1 / 3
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
                draw_text(td2, W // 2, 860, "ನಿಖರ ಸುದ್ದಿ • ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ", 40, fill=(255, 255, 255, int(220 * c)), anchor="m")
                fr.alpha_composite(txt)
            if lt > OPEN_LEN - .4: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (lt - OPEN_LEN + .4) / 0.4))))

        elif kind == "list":
            fr = base(t); d = ImageDraw.Draw(fr)
            a = ease(lt / 0.5)
            draw_text(d, 120 - (1 - a) * 80, 270, "ಈ ವಿಶೇಷದಲ್ಲಿ ಮುಂದೆ" if os.environ.get("VN_FEATURE") == "1" else "ಈ ಹೊತ್ತಿನ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು", 64, fill=GOLD)
            d.rectangle((120, 300, 120 + 300 * a, 306), fill=RED)
            NL_ = min(10, ROLL_MAX, len(stories)); per = max(0.5, (ln - 1.5) / NL_)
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
                    sec_ = {"ರಾಜ್ಯ": GOLD, "ರಾಷ್ಟ್ರೀಯ": (120, 190, 255), "ಅಂತರರಾಷ್ಟ್ರೀಯ": (140, 230, 170), "ಟೆಕ್": (215, 150, 255)}.get(s.get("tag"), GREY)
                    d.rectangle((x - 18, y - bx_ + 14, x - 12, y + 14), fill=sec_)
            add_anchor(fr, "intro", t, show_strap=True)

        elif kind == "roll":
            s = stories[data]
            # Vijay, 27 Nov: "when showing bulletin headlines also show their relevant videos in the background"
            if data in brolls and FULLB and os.environ.get("VN_ROLL_VIDEO", "1") == "1":
                if data not in RB:
                    b_ = brolls[data]
                    # Vijay, 28 Nov 14:35 "headline and background video mismatched": the rundown shows the story's first REAL
                    # picture/clip – never one of our number graphics or a poster/magazine cover with its own text.
                    _cand = [x for x in (b_.paths if hasattr(b_, "paths") else [b_.path]) if os.path.basename(x) not in TEXTIMG]
                    RB[data] = BRoll((_cand or (b_.paths if hasattr(b_, "paths") else [b_.path]))[0], ln, (W, H))
                    for k_ in [k_ for k_ in RB if k_ != data and RB[k_]]: RB[k_].close(); RB[k_] = None
                fr = base(t, with_chrome=False); v_ = RB[data].at(lt)
                if v_ is not None:
                    fr = v_.convert("RGBA")   # Vijay, 1 Dec 08:33 "small glitch … another slide comes and disappears": straight cut, no fade from empty navy
                fr.alpha_composite(ROLL_DIM); fr.alpha_composite(chrome); fr.alpha_composite(BUG_AT(t), BUG_XY)
                o_ = (int(round(t * FPS)) * TICK_PX) % tw; fr.paste(tick.crop((o_, 0, o_ + W - 300, 64)), (300, H - 110))
            else: fr = base(t)
            p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            a = back(lt / 0.3)
            if seg_i > 0 and tl[seg_i - 1][0] == "roll": a = 1   # only the FIRST headline slides in; after that the bar stays and the text changes (no half-drawn bar frame)
            draw_text(d, 120, 250, "ಮುಖ್ಯಾಂಶಗಳು", 52, fill=GOLD)
            x0 = int(-W + (W + 0) * min(1, a))
            d.rectangle((x0, 430, x0 + W, 690), fill=RED)
            d.rectangle((x0, 690, x0 + W, 700), fill=GOLD)
            d.rectangle((x0, 430, x0 + 250, 690), fill=(150, 6, 18))
            d.text((x0 + 125, 615), f"{data+1:02d}", font=font("beb", 190), fill=WHITE, anchor="ms")
            hz_ = 78; hl = wrap(s["headline"], hz_, 1560)   # Vijay, 28 Nov 12:47: big headline letters
            if len(hl) > 2: hz_ = 66; hl = wrap(s["headline"], hz_, 1560)
            for j, l in enumerate(hl[:2]): draw_text(d, x0 + 300, 560 + j * (hz_ + 16) - ((hz_ + 16) // 2 if len(hl) > 1 else 0), l, hz_)
            draw_text(d, x0 + 300, 760, s["tag"] + " • " + s["place"], 34, fill=GREY)
            fr.alpha_composite(p)

        elif kind == "sting":
            fr = base(t); s = stories[data]
            # Vijay, 1 Dec 17:28 "the slide comes at the left side of screen and disappears in no time … just before a
            # descriptive news": the red card swept in over an EMPTY navy background (first frame = navy only). It now
            # sweeps in over the last frame of whatever was on screen before (story picture / rundown), so no navy flashes.
            if lt < 0.45 and _held is not None: fr = _held.copy()
            if lt >= ln - 0.5 and data in brolls and FULLB:   # Vijay, 1 Dec 08:33: no empty navy "slide" between the red card and the story
                _b0 = brolls[data].at(0)
                if _b0 is not None:
                    fr = _b0.convert("RGBA"); fr.alpha_composite(GRAD); fr.alpha_composite(chrome); fr.alpha_composite(BUG_AT(t), BUG_XY)
                    o_ = (int(round(t * FPS)) * TICK_PX) % tw; fr.paste(tick.crop((o_, 0, o_ + W - 300, 64)), (300, H - 110))
            p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            if lt < 0.45: x = -W - 600 + (W + 600) * ease(lt / 0.45)
            elif lt < ln - 0.45: x = 0
            else: x = (W + 600) * ease((lt - (ln - 0.45)) / 0.45)
            d.polygon([(x - 300, 0), (x + W + 300, 0), (x + W, H), (x - 600, H)], fill=RED)
            d.polygon([(x + W + 300, 0), (x + W + 380, 0), (x + W + 80, H), (x + W, H)], fill=GOLD)
            if 0.3 < lt < ln - 0.3:
                # Vijay, 28 Nov 12:47: story number at the TOP LEFT, headline in BIG letters filling the screen
                num = f"{data+1:02d}"; nf_ = font("beb", 170)
                d.text((x + 110, 250), num, font=nf_, fill=WHITE, anchor="ls")
                sec = s.get("section")
                if sec: draw_text(d, x + 110 + nf_.getlength(num) + 40, 225, sec, 60, fill=(255, 225, 120))
                hs_ = 132
                while hs_ > 84 and len(wrap(s["headline"], hs_, 1700)) > 3: hs_ -= 6
                hl_ = wrap(s["headline"], hs_, 1700)[:3]; lh_ = int(hs_ * 1.32)
                y_ = 600 - (len(hl_) - 1) * lh_ // 2 + hs_ // 3
                for j, l in enumerate(hl_):
                    draw_text(d, x + W // 2, y_ + j * lh_, l, hs_, anchor="m")
                draw_text(d, x + W // 2, 950, s["tag"] + " • " + s["place"], 44, fill=(255, 235, 180), anchor="m")
            fr.alpha_composite(p)

        elif kind == "story":
            s = stories[data]; p, y0 = panels[data]
            _txt = False   # current shot is a picture with its own text -> show it clean (Vijay, 28 Nov 13:08)
            if data in brolls and FULLB:
                _bb = brolls[data]
                _pp = _bb.paths[_bb.index(max(0, lt))] if hasattr(_bb, "paths") else getattr(_bb, "path", "")
                _txt = os.path.basename(_pp or "") in TEXTIMG and lt >= 0.45
            if data in brolls and FULLB:
                fr = base(t, with_chrome=False); bim = brolls[data].at(lt)
                if bim is not None:
                    fr = bim.convert("RGBA")   # full picture from frame 1 (the red card's wipe already revealed it)
                if not _txt: fr.alpha_composite(GRAD)
                fr.alpha_composite(chrome); fr.alpha_composite(BUG_AT(t), BUG_XY)
                o = (int(round(t * FPS)) * TICK_PX) % tw; fr.paste(tick.crop((o, 0, o + W - 300, 64)), (300, H - 110))
            else: fr = base(t)
            a = back(lt / 0.45)
            CAPS = data in brolls and FULLB and os.environ.get("VN_CAPTIONS", "1") == "1"
            # Vijay, 24 Dec 2026: the scorecard box is only for India Test/ODI/T20I + IPL (scorecard_eligible) –
            # everything else, including a cricket story with no eligible format, never gets it; falls back to
            # the old generic numeric strip (or nothing) exactly as before this change.
            _scard = active_scorecard(s, lt, ln) if (CAPS and not _txt and scorecard_eligible(s)) else None
            _stp = active_strip(s, lt, ln) if (CAPS and not _txt and not _scard) else None
            _inf = infographic.active(s, lt, ln, HEAD_HOLD) if (infographic and CAPS and not _txt and not _scard) else None
            if _inf: _stp = None   # the infographic carries the numbers
            if CAPS:
                # Vijay, 29 Nov 06:32: one text line at a time so the picture/video behind is seen in full –
                # headline for the first seconds, then a small tag chip + ONE caption line (the words being read).
                if lt < HEAD_HOLD + 0.5:   # 10 Dec: same fixed 3.0 s + 0.5 s fade on EVERY story (a picture with its own text used to cut it after 0.45 s)
                    al = min(1, lt / 0.2) * (1 - max(0, lt - HEAD_HOLD) / 0.5)
                    q = p.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v * al)))
                    fr.alpha_composite(q, (int((1 - a) * 260), 0))
                if lt > HEAD_HOLD and not _txt:
                    if lt > HEAD_HOLD + 0.5: fr.alpha_composite(tag_chip(s), (90, 160))   # after the headline has faded out
                    if s.get("breaking_votes"): pass   # the vote panel takes the caption's place
                    elif _scard: pass   # the scorecard is showing: it carries the score, no highlight line over it
                    elif _stp: pass   # a data strip is showing: it carries the numbers, no highlight line over it
                    elif os.environ.get("VN_CAP_MODE", "highlights") == "highlights":
                        # Vijay, 30 Nov 19:58: 1–2 stable highlight lines per story, not the running script
                        for c0, c1, line in highlight_plan(s, ln):
                            if c0 <= lt < c1:
                                ca = min(1, (lt - max(c0, HEAD_HOLD + 0.5)) / 0.3, (c1 - lt) / 0.25)
                                cl = highlight_layer(line, max(0, ca)); fr.alpha_composite(cl, ((W - cl.width) // 2, 952 - cl.height))
                                break
                    else:
                      for c0, c1, line in caption_plan(s, ln):
                        if c0 <= lt < c1:
                            ca = min(1, (lt - max(c0, HEAD_HOLD + 0.5)) / 0.15, (c1 - lt) / 0.1)
                            cl = caption_layer(line, max(0, ca)); fr.alpha_composite(cl, ((W - cl.width) // 2, 952 - cl.height))
                            break
            elif lt < 0.45:
                q = p.copy(); al = min(1, lt / 0.2); q.putalpha(q.getchannel("A").point(lambda v: int(v * al)))
                fr.alpha_composite(q, (int((1 - a) * 260), 0))
            elif not _txt: fr.alpha_composite(p)
            nf = len(s["facts"]); gap = max(1.2, (ln - 2.0) / nf)
            t_in = [(lt - (0.9 + j * gap)) / 0.5 for j in range(nf)]
            shown = 0 if (CAPS or not is_data_story(s)) else sum(1 for v in t_in if v > 0)
            if data in brolls and FULLB:
                _b = brolls[data]; _seg = _b.index(max(0, lt)) if hasattr(_b, "index") else 0
                _kd = _b.kinds[_seg] if getattr(_b, "kinds", None) else (stories[data]["_shots"][2][0] if stories[data].get("_shots") else None)   # QC 8 Dec: a one-shot story (plain BRoll) lost its kind and a real/official picture got the "AI ಸಾಂಕೇತಿಕ ದೃಶ್ಯ" label
                if _kd and _txt and os.path.basename(_bb.paths[_seg] if hasattr(_bb, "paths") else "").startswith("vn_"): pass   # our graphic carries its own credit
                elif _kd:   # shot plan: label each clip by its own source
                    if _kd == "official":
                        _sc = stories[data].get("_shot_credits") or []; _lb = sp_label(data, _sc[_seg] if _seg < len(_sc) else None)
                        fr.alpha_composite(_lb, (W - 60 - _lb.width, LBL_Y - _lb.height))
                    else:
                        _lbl = PLABEL if _kd == "pixabay" else BLABEL
                        fr.alpha_composite(_lbl, (W - 60 - _lbl.width, LBL_Y - _lbl.height))
                elif stories[data].get("special_clip") or (stories[data].get("_official") and _seg < OFFN.get(data, 1)):
                    fr.alpha_composite(sp_label(data), (W - 60 - sp_label(data).width, LBL_Y - sp_label(data).height))
                else:
                    _lbl = PLABEL if BSRC.get(data) == "pixabay" else BLABEL
                    fr.alpha_composite(_lbl, (W - 60 - _lbl.width, LBL_Y - _lbl.height))
            elif data in brolls:
                bim = brolls[data].at(lt)
                if bim is not None:
                    al = min(1, lt / 0.4); m = brolls[data].mask if al >= 1 else brolls[data].mask.point(lambda v: int(v * al))
                    fr.paste(bim, (90 + int((1 - a) * 260), 222), m)
                    if al >= 1: fr.alpha_composite(PLABEL if BSRC.get(data) == "pixabay" else BLABEL, (110, 222 + BRoll.BH - 54))
            if _scard: scorecard_frame(fr, _scard[0], _scard[1], _scard[2], _scard[3], _scard[4])
            elif _stp: strip_frame(fr, _stp[0], _stp[1], _stp[2], _stp[3])
            if _inf: infographic.frame(fr, _inf[0], _inf[1], _inf[2], IG_H, os.getcwd())
            if shown and not _txt: fr.alpha_composite(fact_layer(s, y0, shown, t_in, FXS.get(data)))
            if s.get("breaking_votes") and lt > HEAD_HOLD:
                va = min(1, (lt - HEAD_HOLD) / 0.4); vp = vote_panel(s["breaking_votes"])
                if va < 1: vp = vp.copy(); vp.putalpha(vp.getchannel("A").point(lambda v: int(v * va)))
                fr.alpha_composite(vp, (0, H - 120 - 330 - 10))
            if s.get("breaking_votes"):
                bb = breaking_badge(t); fr.alpha_composite(bb, ((W - bb.width) // 2, int(150 + 10 * math.sin(t * 2.2))))
            if HAS_A and f"s{data}" in clips: add_anchor(fr, f"s{data}", t)
            else:
                d = ImageDraw.Draw(fr)
                if data in FXS: d.rectangle((0, H - 116, int(W * min(1, lt / ln)), H - 112), fill=GOLD)
                else: d.rectangle((90, 912, 90 + 630 * min(1, lt / ln), 918), fill=GOLD)

        elif kind == "sotclip":   # the story video's own sound for 3-5 s, full screen, credit label, then the narration
            if ("sot", data) not in SPR: SPR[("sot", data)] = BRoll(stories[data]["sot_cut"], ln, (W, H))
            fr = SPR[("sot", data)].at(lt).convert("RGBA")
            fr.alpha_composite(BUG_AT(t), BUG_XY)
            _lb = sp_label(None, stories[data].get("sot_credit")); fr.alpha_composite(_lb, (W - 60 - _lb.width, H - 150 - _lb.height))

        elif kind == "spclip":   # special: the real clip full screen with its own sound, headline strip + credit
            if data not in SPR: SPR[data] = BRoll(stories[data]["special_clip"], ln, (W, H))
            fr = SPR[data].at(lt).convert("RGBA")
            fr.alpha_composite(BUG_AT(t), BUG_XY)
            fr.alpha_composite(sp_label(data), (W - 60 - sp_label(data).width, H - 218 - sp_label(data).height))   # above the headline strip
            a = ease(min(1, lt / 0.5)) * (1 if lt < ln - 0.6 else max(0, (ln - lt) / 0.6))
            if a > 0:
                lt3 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lt3); s_ = stories[data]
                tagw = text_w(s_.get("tag", "ವಿಶೇಷ"), 34) + 44; y0 = H - 210
                ld.rectangle((0, y0, W, H - 70), fill=NAVY + (215,)); ld.rectangle((0, y0, W, y0 + 6), fill=GOLD)
                rrect(ld, (60, y0 + 26, 60 + tagw, y0 + 86), 12, RED); draw_text(ld, 82, y0 + 70, s_.get("tag", "ವಿಶೇಷ"), 34)
                draw_text(ld, 90 + tagw, y0 + 72, s_["headline"], 46)
                lt3.putalpha(lt3.getchannel("A").point(lambda v: int(v * a))); fr.alpha_composite(lt3)

        elif kind == "credit":
            fr = credit_frame(lt, ln)

        elif lt >= CLOSE[2] - 7.5 + 8 * 60 / 140:  # BIG TEXT closing slide
            h0 = lt - (ln - 7.5 + 8 * 60 / 140)
            fr = Image.new("RGBA", (W, H), (12, 6, 10, 255)); d = ImageDraw.Draw(fr)
            for k in range(7):  # red speed bars
                y = 90 + k * 150; xx = int((h0 * (1600 + k * 300) + k * 500) % (W + 900)) - 900
                d.rectangle((xx, y, xx + 700, y + 14), fill=(RED if k % 2 else (120, 14, 26)))
            sc = 1.35 - 0.35 * back(h0 / 0.35)
            big = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
            big.alpha_composite(WM_BIG, (W // 2 - WM_BIG.width // 2, 300))
            if h0 > 0.35: draw_text(bd, W // 2, 740, brand.FULL, 96, fill=GOLD, anchor="m")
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
                draw_text(d2, W // 2, 560, brand.REBRAND_NOTE, 44, fill=(255, 255, 255, int(235 * a)), anchor="m")
            draw_text(d2, W // 2, 720, "ನೋಡಿದ್ದಕ್ಕೆ ಧನ್ಯವಾದಗಳು", 52, fill=GOLD + (int(255 * a),), anchor="m")
            b = ease((lt - 1.0) / 0.5); bw = text_w("24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್", 44) + 120
            pulse = 1 + 0.03 * math.sin(lt * 5)
            bx0, by0 = W // 2 - bw * pulse / 2, 770
            rrect(d2, (bx0, by0, bx0 + bw * pulse, by0 + 92 * pulse), 46, RED + (int(255 * b),))
            draw_text(d2, W // 2, by0 + 62 * pulse, "24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್", 44, fill=(255, 255, 255, int(255 * b)), anchor="m")
            fr.alpha_composite(fr2)

        if kind != "sting": _held = fr   # last frame before a red card (no punch shake), for its entrance
        k = max([math.exp(-(t - h) * 9) for h in HITS if 0 <= t - h < 0.5] + [0])
        if k > 0.02: fr = punch(fr, k, fi)
        ff.stdin.write(fr.convert("RGB").tobytes())
        if fi % 250 == 0: print(f"frame {fi}/{nframes}", flush=True)
    ff.stdin.close(); ff.wait()
    if os.environ.get("VN_COLD_OPEN") != "1": add_opener(out_mp4, work)   # Specials open cold: no presenter greeting
    elif os.environ.get("VN_FEATURE") == "1" and os.environ.get("VN_SPECIAL_OPEN", "1") == "1":
        if (cfg.get("feature") or {}).get("intro_video") and os.path.exists(os.path.join(HERE, cfg["feature"]["intro_video"])):
            add_video_open(out_mp4, work, os.path.join(HERE, cfg["feature"]["intro_video"]))   # BENGALURU NEWS (Vijay, 26 Dec 2026): own trailer-style intro
        else:
            add_special_open(out_mp4, work, cfg)   # Vijay, 9 Dec 2026: "the special segments start abruptly – a launch/opening for the story first"
    if os.environ.get("VN_FEATURE") == "1":
        try: sh_ = float(open(os.path.join(work, "opener_shift.txt")).read())
        except Exception: sh_ = 0.0
        fm = lambda x: f"{int(x) // 3600}:{int(x) % 3600 // 60:02d}:{int(x) % 60:02d}" if x >= 3600 else f"{int(x) // 60}:{int(x) % 60:02d}"
        ch_ = [(st_, cfg["stories"][d_].get("headline", "")) for k_, st_, ln_, d_ in tl if k_ == "sting"]
        lines = ["0:00 ಈ ವಿಶೇಷದಲ್ಲಿ"] + [f"{fm(st_ + sh_)} {h_}" for st_, h_ in ch_]
        open(os.path.splitext(out_mp4)[0] + "_chapters.txt", "w", encoding="utf-8").write("\n".join(lines) + "\n")
        print("YouTube chapters:", len(lines), flush=True)
    try:   # story start/end times in the final video (Reel cutting needs them; Vijay 23 Dec 2026)
        try: sh2_ = float(open(os.path.join(work, "opener_shift.txt")).read())
        except Exception: sh2_ = 0.0
        _st = [(k_, st_, ln_, d_) for k_, st_, ln_, d_ in tl if k_ == "story"]
        open(os.path.splitext(out_mp4)[0] + "_story_times.txt", "w", encoding="utf-8").write("\n".join(
            f"{d_ + 1}\t{st_ + sh2_:.2f}\t{st_ + ln_ + sh2_:.2f}\t{cfg['stories'][d_].get('headline', '')}" for k_, st_, ln_, d_ in _st) + "\n")
    except Exception as e_: print("story_times skipped:", e_)
    if os.environ.get("VN_SHORTS", "1") == "0":
        print("done", out_mp4, f"{total:.1f}s"); return
    try:   # vertical YouTube Short of the top stories (uploaded by the scheduled task)
        # Vijay, 26 Nov: each Short = ONE news story (its full spoken report), then the usual end card + production card.
        import shorts, time as _tm
        ts = _tm.strftime("%Y%m%d_%H%M")
        for n, i in enumerate(shorts.pick(cfg["stories"])):
            st = dict(cfg["stories"][i]); vk = f"s{i}" if f"s{i}" in voices else f"h{i}"
            o = shorts.make_short({"stories": [st]}, {"h0": voices[vk]}, HERE, work, header=st.get("section", "ಸುದ್ದಿ"),
                                  out_name=f"short_{ts}_{n + 1}.mp4")
            print("short:", o, flush=True)
    except Exception as e: print("short skipped:", e, flush=True)
    try:   # special one-story Shorts requested by Vijay: specials/<id>.json (made once, marked <id>.done)
        import glob, shorts, tts as _t
        for sp in sorted(glob.glob(os.path.join(HERE, "specials", "*.json"))):
            done = sp[:-5] + ".done"
            if os.path.exists(done) or sp.endswith("live.json"): continue   # live.json = special video stories (not Shorts)
            spec = json.load(open(sp)); st = spec["story"]; sw = os.path.join(work, "special"); os.makedirs(sw, exist_ok=True)
            if st.get("broll_auto"):   # use the picture chosen for the same story in THIS bulletin (Vijay, 27 Nov: ASHA)
                m_ = next((x for x in cfg["stories"] if x.get("headline", "").strip() == st.get("headline", "").strip()), None)
                if m_ and (m_.get("broll_still") or m_.get("broll")): st["broll"] = m_.get("broll_still") or m_["broll"]
            if st.get("broll_url"):
                dest = os.path.join(sw, spec["id"] + ".jpg")
                if subprocess.run(["curl", "-sSfL", "-m", "90", "-o", dest, st["broll_url"]]).returncode == 0: st["broll"] = dest
            try: _t.synth_batch([("h0", spec["script"])], sw, groups=[["h0"]])
            except Exception as e: print("special voice: Google failed, Microsoft used:", str(e)[:80], flush=True); _t.synth(spec["script"], os.path.join(sw, "h0.wav"), "edge")
            out = shorts.make_short({"stories": [st]}, {"h0": load(os.path.join(sw, "h0.wav"))}, HERE, sw,
                                    header=spec.get("header", "ವಿಶೇಷ ಸುದ್ದಿ"), out_name="special_" + spec["id"] + ".mp4")
            (open(done, "w").write(out + "\n") if os.path.exists(out) else print("special short failed picture QC - not marked done", flush=True)); print("special short:", out, flush=True)
    except Exception as e: print("special short skipped:", e, flush=True)
    print("done", out_mp4, f"{total:.1f}s", "voice:", engine)

CREDIT_T = BIGCLOSE_T = None
OPEN_SECS = 8.0
def add_video_open(out_mp4, work, src):
    """Programme intro from a finished 1920x1080 film (BENGALURU NEWS intro, kannada/bengaluru/intro.mp4): re-encoded to the Special's
    exact format and joined in front without re-encoding the Special. The chapter list is shifted by its length (opener_shift.txt)."""
    try:
        enc = os.path.join(work, "video_open.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", f"fps={FPS},scale={W}:{H},setsar=1,format=yuv420p",
                        "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                        "-b:v", "4500k", "-maxrate", "4500k", "-bufsize", "9000k", "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart", enc], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", enc], capture_output=True, text=True).stdout.strip())
        lst = os.path.join(work, "video_open_concat.txt"); joined = out_mp4 + ".join.mp4"
        open(lst, "w").write(f"file '{os.path.abspath(enc)}'\nfile '{os.path.abspath(out_mp4)}'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", joined], check=True)
        os.replace(joined, out_mp4)
        open(os.path.join(work, "opener_shift.txt"), "w").write(str(round(dur, 3)))
        print("video opening added:", round(dur, 2), "s", flush=True)
    except Exception as e:
        print("video opening skipped:", e, flush=True)


def add_special_open(out_mp4, work, cfg):
    """Programme opening for a Kannada Special (Vijay, 9 Dec 2026: "special segments start abruptly, add a launch / opening of the
    story and then start"): 8 s title card with the channel sting – VNN lockup, red 'ವಿಎನ್‌ಎನ್ ವಿಶೇಷ' band slamming in, the story's title,
    its theme line and the production credit – joined in front of the finished Special without re-encoding it.
    The chapter list is shifted by OPEN_SECS (opener_shift.txt)."""
    try:
        f = cfg.get("feature", {}); title = f.get("title_kn") or cfg["stories"][0].get("headline", ""); theme = f.get("theme", "")
        bg = make_bg().crop((0, 0, W, H)).convert("RGBA")
        lock = brand.lockup(150); mk = None
        n = int(OPEN_SECS * FPS)
        enc = os.path.join(work, "special_open.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-i", os.path.join(HERE, "audio2", "signature.wav"), "-t", str(OPEN_SECS),
                               "-af", f"afade=t=out:st={OPEN_SECS - 0.8}:d=0.8,aresample=44100,aformat=channel_layouts=stereo",
                               "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                               "-b:v", "4500k", "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p", "-r", str(FPS),
                               "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart", enc], stdin=subprocess.PIPE)
        ease = lambda x: 1 - (1 - max(0.0, min(1.0, x))) ** 3
        # title wrapped to two lines of at most ~1500 px
        words, lines, cur = title.split(), [], ""
        for w_ in words:
            t_ = (cur + " " + w_).strip()
            if text_w(t_, 78) > 1500 and cur: lines.append(cur); cur = w_
            else: cur = t_
        if cur: lines.append(cur)
        for fi in range(n):
            t = fi / FPS
            fr = bg.copy()
            a1 = ease(t / 0.9)                                           # lockup fades/slides in
            lk = lock.copy(); lk.putalpha(lk.getchannel("A").point(lambda v: int(v * a1)))
            fr.alpha_composite(lk, ((W - lk.width) // 2, int(150 - (1 - a1) * 30)))
            d = ImageDraw.Draw(fr)
            k2 = ease((t - 1.1) / 0.45)                                  # red band slams in from the left
            if k2 > 0:
                bw = int(1240 * k2); d.rectangle((0, 470, bw, 590), fill=RED)
                if k2 > 0.55: draw_text(d, 130, 556, "ವಿಎನ್\u200cಎನ್ ವಿಶೇಷ", 84, fill=WHITE)
                d.rectangle((0, 596, int(1240 * k2), 604), fill=GOLD)
            k3 = ease((t - 2.4) / 0.7)                                   # the story's title rises in
            if k3 > 0:
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                for i, ln in enumerate(lines[:2]):
                    draw_text(od, 130, 720 + i * 100, ln, 78, fill=GOLD if i == 0 else WHITE)
                ov.putalpha(ov.getchannel("A").point(lambda v: int(v * k3)))
                fr.alpha_composite(ov, (0, int((1 - k3) * 40)))
            k4 = ease((t - 4.2) / 0.7)
            if k4 > 0:
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                draw_text(od, 130, 950, "ಒಂದು ಕಥೆ  •  ಎಲ್ಲಾ ಸತ್ಯಗಳು", 38, fill=GREY, bold=False)
                draw_text(od, W - 130, 1010, cfg.get("byline", "A Vijaymelpal Production"), 30, fill=GREY, bold=False, anchor="r")
                ov.putalpha(ov.getchannel("A").point(lambda v: int(v * k4)))
                fr.alpha_composite(ov, (0, 0))
            fade = min(1.0, max(0.0, (OPEN_SECS - t) / 0.7)) if t > OPEN_SECS - 0.7 else 1.0
            if fade < 1.0: fr = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), fr, fade)
            ff.stdin.write(fr.convert("RGB").tobytes())
        ff.stdin.close(); ff.wait()
        lst = os.path.join(work, "special_open_concat.txt"); joined = out_mp4 + ".join.mp4"
        open(lst, "w").write(f"file '{os.path.abspath(enc)}'\nfile '{os.path.abspath(out_mp4)}'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", joined], check=True)
        os.replace(joined, out_mp4)
        open(os.path.join(work, "opener_shift.txt"), "w").write(str(OPEN_SECS))
        print("special opening added:", OPEN_SECS, "s", flush=True)
    except Exception as e:
        print("special opening skipped:", e, flush=True)


def add_opener(out_mp4, work):
    """If opener/opener.mp4 exists (AI presenter: "ನಮಸ್ಕಾರ, ವಿಜಯ್ ನ್ಯೂಸ್‌ಗೆ ಸ್ವಾಗತ…"), put it in front of the bulletin.
    The clip is re-encoded to the bulletin's exact format, with an "AI ನಿರೂಪಕ" label, then joined without re-encoding the bulletin."""
    op = next((os.path.join(HERE, "opener", n) for n in ("opener.mp4", "opener.mov") if os.path.exists(os.path.join(HERE, "opener", n))), None)
    if not op: return
    try:
        lab = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lab)
        if not os.path.exists(os.path.join(HERE, "opener", "BRANDED")):   # VNN Canva clip carries its own bug + lower third
            tw = text_w("AI ನಿರೂಪಕ", 30) + 40
            d.rounded_rectangle((60, 50, 60 + tw, 100), 10, fill=(0, 0, 0, 150)); draw_text(d, 80, 88, "AI ನಿರೂಪಕ", 30, bold=False)
            lab.alpha_composite(brand.wordmark(46, kn=False), (W - brand.wordmark(46, kn=False).width - 60, 50))
        lp = os.path.join(work, "opener_label.png"); lab.save(lp)
        oe = os.path.join(work, "opener_enc.mp4")
        has_a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", op],
                               capture_output=True, text=True).stdout.strip() != ""
        ain = ["-i", op] if has_a else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        gw = os.path.join(work, "greet.wav"); afx = ""; amap = "2:a"
        if os.path.exists(os.path.join(HERE, "opener", "SILENT")) and os.path.exists(gw):   # VNN: Puck greeting over the silent namaste
            ain = ["-i", gw]; amap = "[ga]"
            afx = ";[2:a]aresample=44100,aformat=channel_layouts=stereo,adelay=900:all=1,apad,loudnorm=I=-14:TP=-1.2:LRA=9[ga]"
            print("opener: silent presenter + voice greeting", flush=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", op, "-i", lp, *ain, "-filter_complex",
                        f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p[vo]" + afx,
                        "-map", "[vo]", "-map", amap, "-t", "12",
                        "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                        "-b:v", "4500k", "-maxrate", "4500k", "-bufsize", "9000k", "-r", str(FPS),
                        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", *([] if afx else ["-af", "loudnorm=I=-14:TP=-1.2:LRA=9"]),
                        "-shortest", "-movflags", "+faststart", oe], check=True)
        lst = os.path.join(work, "opener_concat.txt"); joined = out_mp4 + ".join.mp4"
        # Vijay, 26 Nov: after the presenter's greeting, skip the first 6 s of the 10 s title animation (no long gap)
        cut = float(os.environ.get("VN_OPEN_CUT", "6.0")); body = out_mp4
        if cut > 0:
            body = out_mp4 + ".cut.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(cut), "-i", out_mp4, "-c", "copy", "-movflags", "+faststart", body], check=True)
        sg = os.path.join(HERE, "studio", "studio_greet.mp4")   # greeting matched to the studio intro (studio_brand.py make_greet)
        if os.path.exists(sg) and os.path.exists(os.path.join(HERE, "studio", "studio_intro.mp4")) and os.path.getmtime(sg) >= os.path.getmtime(op):
            oe = sg; print("opener: studio-matched greeting", flush=True)
        parts = [oe, body]
        # Vijay, 1 Dec 2026: Canva studio films with the same anchor – studio intro before the greeting,
        # studio outro after the last story, before the "A VIJAY MELPAL PRODUCTION" card (studio_brand.py)
        si, so = (os.path.join(HERE, "studio", n) for n in ("studio_intro.mp4", "studio_outro.mp4"))
        if os.path.exists(si): parts.insert(0, si)
        if os.path.exists(so) and CREDIT_T:
            try:
                ct = CREDIT_T - cut; c1 = (BIGCLOSE_T or CREDIT_T) - cut          # studio outro replaces [c1, ct)
                k = math.floor((c1 - 0.5) / 2.0) * 2.0      # keyframes every 2 s (g50 @ 25 fps); mid gets >= 0.5 s for the fade
                enc = ["-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                       "-b:v", "4500k", "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p", "-r", str(FPS),
                       "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart"]
                head, mid, tail = (out_mp4 + x for x in (".h.mp4", ".m.mp4", ".t.mp4"))
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", body, "-t", f"{k:.3f}", "-c", "copy", "-movflags", "+faststart", head], check=True)
                if c1 - k > 0.04:
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{k:.3f}", "-i", body, "-t", f"{c1 - k:.3f}",
                                    "-af", f"afade=t=out:st={max(0.0, c1 - k - 0.45):.3f}:d=0.45", *enc, mid], check=True)
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{ct:.3f}", "-i", body, *enc, tail], check=True)
                parts = parts[:-1] + [head] + ([mid] if os.path.exists(mid) else []) + [so, tail]
                print("studio outro inserted at", round(c1, 2), "credit at", round(ct, 2), flush=True)
            except Exception as e: print("studio outro skipped:", e, flush=True)
        open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in parts))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", joined], check=True)
        for x in (out_mp4 + ".h.mp4", out_mp4 + ".m.mp4", out_mp4 + ".t.mp4"):
            if os.path.exists(x): os.remove(x)
        os.replace(joined, out_mp4)
        if body != out_mp4 and os.path.exists(body): os.remove(body)
        print("opener added:", os.path.basename(op), flush=True)
    except Exception as e:
        print("opener skipped:", e, flush=True)

if __name__ == "__main__":
    try:   # Vijay (25 Nov 2026): upload the previous day's editions as normal videos, then free the Mac
        if os.path.exists(os.path.expanduser("~/.vijaynews_yt_token.json")):
            subprocess.Popen([sys.executable, os.path.join(HERE, "yt_upload.py"), "daily"], cwd=HERE,
                             stdout=subprocess.DEVNULL, stderr=open(os.path.join(HERE, "upload.err"), "a"),
                             start_new_session=True)
    except Exception as e:
        print("daily upload not started:", e, flush=True)
    main(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json", sys.argv[2] if len(sys.argv) > 2 else "vijay_news_bulletin.mp4")
