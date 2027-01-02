"""VNN English – vertical (9:16) layout for Shorts, Reels and every vertical post. (copy of project doc claude/vertical.py)

v5.4 (31 Dec 2026, Vijay: "Some reels are not cropped well. Texts and footage going out of frame", IG reel of the 30 Dec
Tamil Nadu drought story): the bulletin's VNN graphic cards put a 1520 px lower-third strap over the picture and the 9:16 slice cut its words
in half. Card scenes are now detected (gold edge bar, card_strap) and re-laid: background = 9:16 slice ABOVE the strap, the whole
strap (words + number panels + chip, still animating) laid over it inside the phone-safe width 120-960, never cropped.
v5 (7 Dec 2026 13:09, Vijay: "on instagram reels and youtube shorts the video should be cropped vertical, currently it is showing
horizontal … a full vertical length video occupying the entire vertical space"): the news picture now FILLS THE WHOLE
1080x1920 FRAME (full bleed). Bug, section chip + place and the headline sit on a top scrim over the picture; the
credit and the caption sit on a bottom scrim; the bottom 270 px stay clear of anything important. Every scene is
cropped to a 9:16 slice around its subject (faces / detail; tightest 484 px of the 860 px picture height); a subject too
wide for that is cropped at most MAXCW=640 px wide and shown at full width over its own blurred copy (blur only fills
the top/bottom bands the text sits on) – never a wide landscape picture floating mid-screen. `fit` is unchanged.
v4 (5 Dec 2026, Vijay: "the horizontal video is cropped as vertical so it is still horizontal only but made to look like
vertical – make this change across tasks and platforms"): the news picture is now a TALL PORTRAIT window (1080x1180, taller
than wide) instead of the old landscape 1080x810 strip. Every scene is cropped around its subject (faces / detail) to a
portrait slice of the 16:9 frame (tightest 787 px wide of 1920, widest MAXCW=900 px) and fills the window – no more wide
picture floating over blur. Caption + credit sit ON the bottom of the picture; the bottom 270 px stay clear for app buttons.
`fit` (promos/graphics whose text spans the whole frame) keeps the old 1080x810 layout – cropping would cut their text.
v3 (2 Dec 2026, Vijay: "the vertical cropping on reels is making some images go out of screen, check that and make
necessary changes going forward"): ADAPTIVE crop per scene. The picture window no longer always cuts a fixed 4:3
slice (~60 % of the bulletin frame). For every scene the important part is measured (faces, or – without faces – the
picture's own detail: a photo shown over the bulletin's blurred fill, a poster, a wide shot) and the crop is just wide
enough that this part sits inside the centre 840 px of the 1080 px window (Instagram on tall phones trims ~10 % off
EACH side). Tight subject → tight 4:3 crop that fills the window; wide subject → wider crop, up to the whole frame,
shown at full width over a blurred copy of itself. Nothing important is ever cut off.
v2 (1 Dec 21:xx): all text inside x 120–960, centred. v1 (1 Dec 14:14): the VNN vertical layout.

  python3 vertical.py story IN.mp4 OUT.mp4 --index N [--start S --end E] [--words words.json] [--endcard E.mp4] [--cover C.jpg]
  python3 vertical.py fit   IN.mp4 OUT.mp4 --title "…" [--chip PROMO]
  python3 vertical.py probe IN.mp4 [--start S --end E]      (prints the per-scene crop plan only)
"""
import argparse, ast, json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import brand

W, H = 1080, 1920
WIN_Y, WIN_W, WIN_H = 470, 1080, 1180          # v4 story layout: tall portrait picture window (y 470–1650)
CRED_Y, CAP_Y, CAP_H = 1446, 1500, 110         # credit + caption sit on the bottom of the picture
FOOT_Y = 1712
LAYOUTS = {"story": (0, 1920, 1446, 1500, 1712),     # v5 FULL BLEED: WIN_Y, WIN_H, CRED_Y, CAP_Y, FOOT_Y (v4 was 470, 1180)
           "fit":   (480, 810, 1298, 1345, 1494)}    # promos / graphics: whole 16:9 frame, nothing cut
MAXCW = int(os.environ.get("VNN_MAXCW", "484"))   # v5.1 (Vijay 7 Dec 22:20): 484 = the 9:16 slice itself – NEVER a wider crop shown over blurred bands   # widest crop of the 1920 px frame (keeps the picture portrait)
NAVY, NAVY2, RED, GOLD, WHITE, GREY = (16, 36, 82), (10, 22, 52), (225, 29, 46), (245, 183, 10), (255, 255, 255), (200, 208, 224)
SRC_Y0, SRC_H = 0, 860                       # picture area of the 1920x1080 bulletin frame (caption band + ticker below)
SRC_W = int(SRC_H * WIN_W / WIN_H)           # 1147 = tightest crop (fills the 4:3 window)
SRC_XMIN, SRC_XMAX = 0, 1920
LEFT_CLEAR = 505                             # bulletin's VNN logo + place chip live at x < 505 (top-left)
# Vijay 1 Dec 21:xx: Instagram on tall (20:9) phones fills the screen height and cuts ~10% off EACH side.
# Everything that must be read stays inside x SAFE..W-SAFE; the picture's IMPORTANT part too (v3).
SAFE = 120
KEEP = (W - 2 * SAFE) / W
# the bulletin's own tags on top of the picture (source px): VNN logo, section/place chip, picture credit.
# v3: when a crop brings them into view they are painted out (ffmpeg delogo) – ONLY if no face is near them.
TAG_BOXES = [(44, 36, 332, 92), (86, 218, 760, 50), (1290, 136, 584, 68)]   # v4: chip box widened – long place names ("Gulf of Oman, near the Strait of Hormuz") ran past 452 px                    # 0.78 – share of the window width that every phone shows
DELOGO = os.environ.get("VNN_DELOGO", "null")
HEADLINE_SECS = float(os.environ.get("VNN_HEADLINE_SECS", "4.3"))
SECTION = {"BREAKING": "BREAKING", "NATIONAL": "INDIA", "INTERNATIONAL": "WORLD", "BUSINESS": "BUSINESS",
           "SPORTS": "SPORTS", "CINEMA": "CINEMA", "TECH": "TECH", "EDUCATION": "EDUCATION", "SCIENCE": "SCIENCE",
           "VIRAL": "PEOPLE", "PEOPLE": "PEOPLE"}


def F(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-3000:])
    return r.stdout


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())


def as_list(v):
    if isinstance(v, list): return v
    try: return ast.literal_eval(v)
    except Exception: return []


def wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out


def background():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    m = (y * .75 + x * .25)[..., None]
    arr = np.array(NAVY, np.float32) * (1 - m) + np.array(NAVY2, np.float32) * m
    im = Image.fromarray(np.repeat(arr, W, 1) if arr.shape[1] == 1 else arr.astype(np.uint8)).convert("RGBA")
    st = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    for k in range(-H, W, 90):
        d.polygon([(k, H), (k + 40, H), (k + 40 + H, 0), (k + H, 0)], fill=(255, 255, 255, 8))
    im.alpha_composite(st)
    return im


def _scrims(low=False):
    """v5: transparent overlay with a dark top scrim (bug / chip / headline) and bottom scrim (credit / caption / footer)."""
    y = np.arange(H, dtype=np.float32)
    ext = 330 if low else 700          # headline moved down (low): the top scrim only has to carry the bug + chip, so faces up there stay clear
    a = np.clip((ext - y) / ext, 0, 1) ** 1.25 * 222 + np.clip((y - (1020 if low else 1300)) / (900 if low else 620), 0, 1) ** 1.2 * 232
    arr = np.zeros((H, W, 4), np.uint8); arr[..., 3] = np.repeat(a[:, None], W, 1).astype(np.uint8)
    arr[..., :3] = (4, 10, 28)
    return Image.fromarray(arr, "RGBA")


def template(headline, chip, place, out_png, low=False):
    full = WIN_H >= 1800
    im = _scrims(low) if full else background(); d = ImageDraw.Draw(im)
    bug = brand.bug(64); im.alpha_composite(bug, ((W - bug.width) // 2, 96))
    y = 206
    if chip:
        fc = F("inter-latin-800-normal.ttf", 30); cw = d.textlength(chip, font=fc)
        fp = F("inter-latin-600-normal.ttf", 28); pl = place.upper() if place else ""
        while pl and cw + 58 + d.textlength(pl, font=fp) > W - 2 * SAFE: pl = pl.rsplit(",", 1)[0] if "," in pl else ""
        tot = cw + 36 + (22 + d.textlength(pl, font=fp) if pl else 0); x0 = int((W - tot) // 2)
        d.rounded_rectangle((x0, y, x0 + cw + 36, y + 50), 10, fill=RED); d.text((x0 + 18, y + 25), chip, font=fc, fill=WHITE, anchor="lm")
        if pl:
            d.text((x0 + cw + 58, y + 25), pl, font=fp, fill=GOLD, anchor="lm")
    top, bottom = ((1090, 1420) if low else (272, 640)) if full else (272, WIN_Y - 22)
    for size in range(68, 35, -2):
        fh = F("inter-latin-800-normal.ttf", size); ls = wrap(d, headline, fh, W - 2 * SAFE)
        lh = int(size * 1.14)
        if len(ls) <= 3 and len(ls) * lh <= bottom - top: break
    ls = ls[:3]
    ty = top + (bottom - top - len(ls) * lh) // 2
    for l in ls:
        d.text((W // 2, ty), l, font=fh, fill=WHITE, anchor="ma"); ty += lh
    if not full:
        d.rectangle((0, WIN_Y - 8, W, WIN_Y - 3), fill=GOLD)
        d.rectangle((0, WIN_Y + WIN_H + 2, W, WIN_Y + WIN_H + 6), fill=RED)
    fl = F("inter-latin-600-normal.ttf", 26)
    lt = "LIVE 24x7  •  youtube.com/@VNNenglish"; lw = d.textlength(lt, font=fl); lx = int((W - lw - 28) // 2)
    d.ellipse((lx, FOOT_Y - 8, lx + 16, FOOT_Y + 8), fill=RED)
    d.text((lx + 28, FOOT_Y), lt, font=fl, fill=GREY, anchor="lm")
    if full:
        if not NO_AI: im.alpha_composite(ai_tag(), (SAFE, 24))
    else:
        hole = Image.new("L", (W, H), 255); ImageDraw.Draw(hole).rectangle((0, WIN_Y, W - 1, WIN_Y + WIN_H - 1), fill=0)
        im.putalpha(hole)
        if not NO_AI: im.alpha_composite(ai_tag(), (SAFE, WIN_Y + 18))
    im.save(out_png)


NO_AI = False   # reel_pics --no-ai: source video with its own real audio (no AI voice) carries no 'AI-GENERATED VOICE' tag


def ai_tag():
    """Permanent on-picture AI label (Vijay, 4 Dec 2026 – IT Rules 2026 on synthetically generated information:
    AI audio/video must carry a PROMINENT label in the visual itself; the bulletin's own 'AI voice' footer is cut
    away with the ticker, so every vertical carries this tag on the picture for its whole length)."""
    fb = F("inter-latin-800-normal.ttf", 26); ft = F("inter-latin-800-normal.ttf", 24)
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    txt = "AI-GENERATED VOICE"
    aw = int(tmp.textlength("AI", font=fb)) + 24; tw = int(tmp.textlength(txt, font=ft))
    w, h = aw + tw + 30, 46
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 10, fill=(8, 16, 40, 225))
    d.rounded_rectangle((0, 0, aw, h - 1), 10, fill=RED); d.rectangle((aw - 10, 0, aw, h - 1), fill=RED)
    d.text((aw // 2, h // 2), "AI", font=fb, fill=WHITE, anchor="mm")
    d.text((aw + 15, h // 2), txt, font=ft, fill=WHITE, anchor="lm")
    return t


def text_png(text, out_png, kind):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if kind == "cap":
        for size in range(54, 29, -2):
            f = F("inter-latin-800-normal.ttf", size)
            if d.textlength(text, font=f) <= W - 2 * SAFE - 88: break
        tw = d.textlength(text, font=f); x0 = int((W - tw - 48) // 2)
        d.rounded_rectangle((x0, CAP_Y, x0 + tw + 48, CAP_Y + CAP_H - 20), 14, fill=(8, 16, 40, 235))
        d.rectangle((x0, CAP_Y, x0 + 8, CAP_Y + CAP_H - 20), fill=RED)
        d.text((x0 + 28, CAP_Y + (CAP_H - 20) // 2), text, font=f, fill=WHITE, anchor="lm")
    else:
        f = F("inter-latin-600-normal.ttf", 24)
        while d.textlength(text, font=f) > W - 2 * SAFE and f.size > 18: f = F("inter-latin-600-normal.ttf", f.size - 1)
        d.text((W - SAFE, CRED_Y + 14), text, font=f, fill=GREY, anchor="rm")
    im.save(out_png)


def caption_lines(body, words, t0, t1):
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", body) if s.strip()]
    lines = []
    for s in sents:
        toks, cur = s.split(), []
        for t in toks:
            if len(" ".join(cur + [t])) > 30 and cur:
                lines.append(" ".join(cur)); cur = [t]
            else: cur.append(t)
        if cur:
            tail = " ".join(cur)
            if lines and len(tail) < 14 and len(lines[-1]) + 1 + len(tail) <= 36 and not re.search(r"[.!?]$", lines[-1]):
                lines[-1] += " " + tail
            else: lines.append(tail)
    if words:
        ws = [(a, b, re.sub(r"[^a-z0-9]", "", w.lower())) for a, b, w in words if a >= t0 - 0.2 and b <= t1 + 0.2]
        out, i = [], 0
        for ln in lines:
            n = len(ln.split())
            if i >= len(ws): break
            a = ws[i][0]; j = min(len(ws) - 1, i + n - 1); b = ws[j][1]
            out.append((a, b, ln)); i = j + 1
        return out
    total = sum(len(l) for l in lines) or 1; span = t1 - t0; t = t0; out = []
    for l in lines:
        dt = span * len(l) / total; out.append((t, t + dt, l)); t += dt
    return [x for x in out if x[0] < t1]


def scene_cuts(src, t0, t1):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(t0), "-to", str(t1), "-i", src, "-vf",
                        "scale=480:-1,select='gt(scene,0.28)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True)
    ts = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    cuts = [0.0] + [t for t in ts if t > 0.4] + [t1 - t0]
    return sorted(set(round(c, 2) for c in cuts))


_CAS = {}


def _cascade(cv2, name="haarcascade_frontalface_default.xml"):
    """OpenCV Haar cascade: OpenCV's own copy, else a cached download from OpenCV's GitHub, else None."""
    if name in _CAS: return _CAS[name]
    cands = [os.path.join(getattr(getattr(cv2, "data", None), "haarcascades", "") or "", name),
             os.path.expanduser(f"~/.cache/vnn/{name}")]
    if not any(os.path.exists(c) for c in cands):
        try:
            os.makedirs(os.path.dirname(cands[1]), exist_ok=True)
            subprocess.run(["curl", "-sSfL", "-o", cands[1],
                            f"https://raw.githubusercontent.com/opencv/opencv/4.x/data/haarcascades/{name}"], timeout=60)
        except Exception: pass
    for c in cands:
        if os.path.exists(c):
            cc = cv2.CascadeClassifier(c)
            if not cc.empty(): _CAS[name] = cc; return cc
    _CAS[name] = None; return None


def detect_faces(g):
    """Frontal + profile (both directions) faces in a grey image."""
    import cv2
    out = []
    fr = _cascade(cv2)
    if fr is not None: out += [tuple(f) for f in fr.detectMultiScale(g, 1.1, 5, minSize=(30, 30))]
    pr = _cascade(cv2, "haarcascade_profileface.xml")
    if pr is not None:
        out += [tuple(f) for f in pr.detectMultiScale(g, 1.1, 6, minSize=(36, 36))]
        gw = g.shape[1]
        out += [(gw - x - w, y, w, h) for (x, y, w, h) in pr.detectMultiScale(cv2.flip(g, 1), 1.1, 6, minSize=(36, 36))]
    return [tuple(int(v) for v in f) for f in out]


def _frame(src, t):
    import cv2
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", tmp])
    img = cv2.imread(tmp)
    try: os.remove(tmp)
    except OSError: pass
    return img


_LAST_FACES = []


def _near(box, faces, pad=60):
    bx, by, bw, bh = box
    return any(x < bx + bw + pad and x + w > bx - pad and y < by + bh + pad and y + h > by - pad for (x, y, w, h) in faces)


def subject_span(imgs):
    """(left, right, kind) of the part of the bulletin frame that must stay visible, over several frames of a scene.
    Faces (frontal + profile, + half a face width each side) if any; else the picture's own detail (edge columns) – a
    photo shown over the bulletin's blurred fill, a poster or a wide shot. A photo shown on its own over the blurred
    fill is always kept WHOLE. The bulletin's overlays (logo/chip top-left, credit top-right) are ignored."""
    import cv2
    if not isinstance(imgs, (list, tuple)): imgs = [imgs]
    allf, dls, drs, esum = [], [], [], np.zeros(1920)
    for img in imgs:
        g = cv2.cvtColor(img[SRC_Y0:SRC_Y0 + SRC_H], cv2.COLOR_BGR2GRAY)
        allf += detect_faces(g)
        e = cv2.Canny(cv2.GaussianBlur(g[280:], (3, 3), 0), 60, 140).astype(float).sum(0)
        e = np.convolve(e, np.ones(41) / 41, "same")
        on = np.where(e > 0.18 * np.percentile(e, 95))[0] if e.max() > 0 else np.array([], int)
        if len(on): dls.append(int(on[0])); drs.append(int(on[-1]))
        if len(e) == 1920: esum += e
    _LAST_FACES[:] = allf
    faces = [f for f in allf if not (f[0] < LEFT_CLEAR and f[1] < 280)]           # never the logo area
    dl, dr = (min(dls), max(drs)) if dls else (0, 1920)
    if faces:
        l = min(x - 0.5 * w for (x, y, w, h) in faces); r = max(x + 1.5 * w for (x, y, w, h) in faces)
        l, r = max(0, int(l)), min(1920, int(r))
        if dr - dl <= 1500:              # a photo shown on its own over the bulletin's blurred fill: keep it WHOLE
            return min(l, dl), max(r, dr), "photo+faces"
        return l, r, "faces"             # full-frame video: follow the faces
    if not dls: return 0, 1920, "flat"
    if dr - dl > MAXCW * KEEP - 40 and esum.sum() > 0:
        # v4: the detail is spread over the whole frame but the portrait crop is narrower than it – follow the
        # picture's centre of detail (the person / object that carries the shot) instead of the middle of the frame
        cs = np.cumsum(esum); cx = int(np.searchsorted(cs, cs[-1] / 2))
        return max(dl, cx - 250), min(dr, cx + 250), "detail"
    return dl, dr, "detail"


def top_band(img):
    """v5.2: a photo shown over the bulletin's dark fill leaves a flat dark band above it (source rows 0..y0) – cropping it into
    a full-bleed frame would put a bar across the top. Returns y0 (0 if the picture starts at the top). Measured on the centre
    columns only (the bulletin's logo/chip sit at x<505, the credit at x>1290)."""
    frames = img if isinstance(img, (list, tuple)) else [img]
    ys = []
    for fr in frames:
        g = np.array(Image.fromarray(fr[SRC_Y0:SRC_Y0 + SRC_H, 560:1280, ::-1]).convert("L")).astype(np.float32)
        dx = np.abs(np.diff(g, axis=1)).mean(1)               # the blurred fill has almost no horizontal detail (≈0.2), a photo has >1.5
        sharp = np.convolve(dx, np.ones(5) / 5, "same") > 1.0
        y0 = 0
        while y0 < len(sharp) - 5 and not sharp[y0 + 2]: y0 += 1
        ys.append(y0 if 30 <= y0 <= 320 else 0)
    return int(np.median(ys)) + (6 if np.median(ys) else 0)


def plan(img):
    """Crop (cw, x) for one scene: the narrowest crop ≥ SRC_W whose centre 78 % holds the subject span.
    img = one frame or a list of frames of the scene."""
    l, r, kind = subject_span(img)
    y0 = top_band(img) if WIN_H >= 1800 else 0
    src_w = int((SRC_H - y0) * WIN_W / WIN_H)
    need = (r - l) / KEEP + 40
    cw = int(min(max(MAXCW, src_w), max(src_w, need)))
    cx = (l + r) / 2
    if need > MAXCW:      # v4: subject wider than the portrait cap -> centre on the faces (else the middle of the subject)
        fl = [f for f in _LAST_FACES if not (f[0] < LEFT_CLEAR and f[1] < 280)]
        if fl:
            cx = (min(x - 0.5 * w for (x, y, w, h) in fl) + max(x + 1.5 * w for (x, y, w, h) in fl)) / 2
    x = int(round(min(max(cx - cw / 2, 0), 1920 - cw)))
    if cw == src_w and kind.endswith("faces") and x < LEFT_CLEAR and l >= LEFT_CLEAR + 20 and r <= LEFT_CLEAR + SRC_W - 20:
        x = LEFT_CLEAR                                                             # keep the bulletin's tags out
    elif cw < 1920 and not kind.endswith("faces"):
        x = max(x, min(LEFT_CLEAR, 1920 - cw)) if l >= LEFT_CLEAR else x
    masks = [b for b in TAG_BOXES if b[0] < x + cw and b[0] + b[2] > x and not _near(b, _LAST_FACES)]
    return cw, x, kind, (l, r), masks, y0


ZONE_PLAN = []                                 # per scene: "top" (headline under the logo, the default) or "low" (headline above the caption)
TEXT_ZONES = {"top": (120, 250, 960, 640), "low": (120, 1090, 960, 1420)}      # x0, y0, x1, y1 of the headline block in the 1080x1920 frame


def choose_zone(p, imgs):
    """v5.3 (Vijay, 7 Dec 22:29: 'the text should not block the face or the important part of the video object'): where the
    headline goes in THIS scene. Faces (padded) and, for pictures without faces, the picture's own detail are measured in the
    final 9:16 frame; the headline sits in whichever zone (under the logo / above the caption) covers less of them."""
    cw, x, kind, span, masks, y0 = p
    s = H / float(SRC_H - y0)
    costs = {}
    gray = None
    if imgs:
        import cv2
        gimg = cv2.cvtColor(imgs[len(imgs) // 2][SRC_Y0 + y0:SRC_Y0 + SRC_H], cv2.COLOR_BGR2GRAY).astype(np.float32)
        gimg = gimg[:, x:x + cw]
        e = np.abs(np.diff(gimg, axis=0, prepend=gimg[:1])) + np.abs(np.diff(gimg, axis=1, prepend=gimg[:, :1]))
        rows = np.repeat(e.mean(1), 1)                              # detail energy per source row
        gray = rows / max(1e-6, rows.sum())
    for name, (zx0, zy0, zx1, zy1) in TEXT_ZONES.items():
        area = float((zx1 - zx0) * (zy1 - zy0)); cost = 0.0
        for (fx, fy, fw, fh) in _LAST_FACES:
            if fx + fw < x or fx > x + cw: continue
            if fx < LEFT_CLEAR and fy < 280: continue                 # the bulletin's own logo corner, not a person
            ox0, ox1 = (fx - x) * W / cw - 30, (fx + fw - x) * W / cw + 30
            oy0, oy1 = (fy - y0) * s - 30, (fy + fh - y0) * s + 30
            ix = max(0.0, min(ox1, zx1) - max(ox0, zx0)); iy = max(0.0, min(oy1, zy1) - max(oy0, zy0))
            cost += 100.0 * ix * iy / area
        if gray is not None:
            r0, r1 = int(zy0 / s), int(min(zy1 / s, len(gray)))
            cost += 20.0 * float(gray[max(0, r0):max(0, r1)].sum())
        costs[name] = cost
    return "low" if costs["low"] + 2.0 < costs["top"] else "top"


def window_filter(cw, x, masks=(), y0=0):
    """16:9 bulletin → 1080x810 picture window: soften the bulletin's tags in `masks` (no face near them), crop cw x 860
    at x; if wider than 4:3, show it at full window width centred over a blurred, darkened copy of itself (never cut)."""
    pre = DELOGO
    if masks:   # rebuild the tag area from the surrounding picture (ffmpeg delogo) – only where no face is near (plan())
        pre = ",".join([DELOGO] + [f"delogo=x={bx}:y={by}:w={bw}:h={bh}" for (bx, by, bw, bh) in masks])
    sh = SRC_H - y0
    sw = int(sh * WIN_W / WIN_H)
    if cw <= sw + 2:
        return f"{pre},crop={sw}:{sh}:{x}:{SRC_Y0 + y0},scale={WIN_W}:{WIN_H},setsar=1"
    return (f"{pre},crop={cw}:{sh}:{x}:{SRC_Y0 + y0},split[a][b];"
            f"[a]scale={WIN_W}:{WIN_H}:force_original_aspect_ratio=increase,crop={WIN_W}:{WIN_H},boxblur=22:2,eq=brightness=-0.22[bg];"
            f"[b]scale={WIN_W}:-2[fg];[bg][fg]overlay=0:(H-h)/2,setsar=1")


CARD_PLAN = []                                 # per scene: None, or (y_top, y_bot) of a VNN card strap (cards.make_card_video) in the source frame


def card_strap(imgs):
    """v5.4 (Vijay, 31 Dec 2026: "Some reels are not cropped well. Texts and footage going out of frame"): the bulletin's VNN
    graphic cards (cards.make_card_video, Vijay 8/17 Dec) put a 1520 px wide lower-third strap (gold edge bar at x 200-210,
    red label chip, optional number panels above it) over the picture. A 9:16 slice cut the strap's words in half
    ("Loans" -> "Loans s", "Rs 6,000" -> "Rs 6,00"). Detect it on the settled (last) frame of the scene: the gold bar
    column. Returns (y_top, y_bot) of the whole strap group (number panels + chip + strap) or None."""
    for img in reversed(list(imgs or [])):
        if img is None: continue
        col = img[300:900, 200:211].astype(np.int16)              # BGR
        b, g, r = col[..., 0].mean(1), col[..., 1].mean(1), col[..., 2].mean(1)
        gold = (r > 185) & (g > 115) & (b < 120) & (r - b > 110)
        ys = np.flatnonzero(gold)
        if len(ys) < 70: continue
        top, bot = 300 + int(ys.min()), 300 + int(ys.max())
        if bot - top < 70 or bot - top > 340 or len(ys) < 0.8 * (bot - top): continue
        nav = img[max(0, top - 100):max(1, top - 60), 205:240].astype(np.int16)   # navy number panels above the chip?
        facts = nav.size and (nav[..., 0].mean() - nav[..., 2].mean() > 25) and nav.mean() < 140
        y0_ = max(120, top - (140 if facts else 56)); y1_ = min(1000, bot + 14)
        reg = img[y0_:y1_, 200:1760].astype(np.int16)
        ink = (reg.min(2) > 228) | ((reg[..., 2] > 200) & (reg[..., 1] > 140) & (reg[..., 0] < 90))   # white words / gold sub line
        xs = np.flatnonzero(ink.sum(0) >= 3)
        xr = 200 + int(xs.max()) if len(xs) else 1720
        return (y0_, y1_, min(1730, xr + 36))
    return None


def card_filter(cw, x, strap, masks=()):
    """A card scene -> full-bleed 9:16 WITHOUT cutting a word: the background is the 9:16 slice of the picture ABOVE the strap
    (softened, it is upscaled), and the whole strap group (x 160-1760, still animating) is laid over it at full phone width
    inside the safe area, just above the caption band."""
    pre = DELOGO
    if masks:
        pre = ",".join([DELOGO] + [f"delogo=x={bx}:y={by}:w={bw}:h={bh}" for (bx, by, bw, bh) in masks])
    ytop, ybot, xr = strap
    bh = max(200, ytop - 6); bw = int(bh * WIN_W / WIN_H)
    bx = int(min(max(x + cw / 2 - bw / 2, 0), 1920 - bw))
    # the words (x 190 .. xr) fill the phone-safe width 120..960 (never enlarged past 1:1); the strap panel itself runs on to the
    # right edge of the screen like a normal lower third, so no cut-off box edge shows
    k = min(1.0, (W - 2 * SAFE) / float(xr - 190))
    cwid = int(min(1760 - 190, (W - SAFE) / k)) // 2 * 2
    sw, sh_ = int(cwid * k) // 2 * 2, int((ybot - ytop) * k) // 2 * 2
    sy = min(CRED_Y - 24, 1420) - sh_
    return (f"{pre},split[a][b];[a]crop={bw}:{bh}:{bx}:0,scale={WIN_W}:{WIN_H},boxblur=4:1,setsar=1[bg];"
            f"[b]crop={cwid}:{ybot - ytop}:190:{ytop},scale={sw}:{sh_},setsar=1[st];[bg][st]overlay={SAFE}:{sy}")


def picture_track(src, t0, cuts, plans, out):
    """Render the 1080x810 window video scene by scene (each scene its own crop) and join them."""
    tdir = os.path.dirname(out); parts = []
    for i, ((a, b), (cw, x, _, _, masks, y0)) in enumerate(zip(zip(cuts[:-1], cuts[1:]), plans)):
        n = max(1, int(round((b - a) * 25)))
        p = os.path.join(tdir, f"win{i:02d}.mp4")
        strap = CARD_PLAN[i] if i < len(CARD_PLAN) and WIN_H >= 1800 else None
        vf = card_filter(cw, x, strap, masks) if strap else window_filter(cw, x, masks, y0)
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0 + a:.3f}", "-i", src, "-frames:v", str(n), "-an",
             "-filter_complex", f"[0:v]fps=25,{vf}[o]", "-map", "[o]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", p])
        if not os.path.exists(p) or os.path.getsize(p) < 1000:
            raise SystemExit(f"picture window scene {i} failed")
        parts.append(p)
    lst = os.path.join(tdir, "win.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])


def build(src, out, tmpl, caps, creds, t0, t1, mode, endcard=None, cover=None, pic=None, still=None, tmpl_low=None, zones=None):
    tdir = os.path.dirname(tmpl)
    cf = os.environ.get("VNN_CLEAN_FRAME")        # rule 4u: a text-free frame of the story's own picture, for the designed cover
    if cf and pic and mode == "story":
        try: run(["ffmpeg", "-v", "error", "-y", "-ss", "1.0", "-i", pic, "-frames:v", "1", cf])
        except Exception as e: print("  (clean frame failed:", e, ")")
    if mode == "story":
        inputs = ["-i", pic, "-ss", str(t0), "-to", str(t1), "-i", src, "-loop", "1", "-i", tmpl]
        full = WIN_H >= 1800
        if full:       # v5.1/5.3: clean opening frame UNDER the text; the headline template per scene: top, or low where a face / the subject is
            n = 3
            inputs += ["-loop", "1", "-i", tmpl_low or tmpl]; low_in = n; n += 1
            fc = [f"color=c=0x0a1634:s={W}x{H}:r=25[base];[base][0:v]overlay=0:{WIN_Y}:shortest=1[v0]"]
            last = "v0"
            if still:
                inputs += (["-i", still] if still.endswith(".mp4") else ["-loop", "1", "-i", still])
                fc.append(f"[{last}][{n}:v]overlay=0:{WIN_Y}:enable='lt(t,{HEADLINE_SECS})'[vs]"); last = "vs"; n += 1; still = None
            zs = zones or []
            low_expr = "+".join(f"between(t,{a:.2f},{b:.2f})" for (a, b), z in zs if z == "low") or "0"
            top_expr = "+".join(f"between(t,{a:.2f},{b:.2f})" for (a, b), z in zs if z != "low") or ("1" if not zs else "0")
            fc.append(f"[{last}][2:v]overlay=0:0:enable='{top_expr}':shortest=1[vt]")
            fc.append(f"[vt][{low_in}:v]overlay=0:0:enable='{low_expr}':shortest=1[v1]")
            amap, last = "1:a?", "v1"
        else:
            fc = [f"color=c=0x0a1634:s={W}x{H}:r=25[base];[base][0:v]overlay=0:{WIN_Y}:shortest=1[v0]",
                  "[v0][2:v]overlay=0:0:shortest=1[v1]"]
            amap, last, n = "1:a?", "v1", 3
    else:
        inputs = ["-ss", str(t0), "-to", str(t1), "-i", src, "-loop", "1", "-i", tmpl]
        fc = [f"[0:v]split[a][b];[a]scale={WIN_W}:{WIN_H}:force_original_aspect_ratio=increase,crop={WIN_W}:{WIN_H},boxblur=20:2,eq=brightness=-0.18[bg];"
              f"[b]scale={WIN_W}:-2[fg];[bg][fg]overlay=0:(H-h)/2[pic]",
              f"color=c=0x0a1634:s={W}x{H}:r=25[base];[base][pic]overlay=0:{WIN_Y}:shortest=1[v0]",
              "[v0][1:v]overlay=0:0:shortest=1[v1]"]
        amap, last, n = "0:a?", "v1", 2
    if still:
        inputs += (["-i", still] if still.endswith(".mp4") else ["-loop", "1", "-i", still])
        fc.append(f"[{last}][{n}:v]overlay=0:{WIN_Y}:enable='lt(t,{HEADLINE_SECS})'[v{n}]"); last = f"v{n}"; n += 1
    for (a, b, png) in caps + creds:
        inputs += ["-i", png]
        fc.append(f"[{last}][{n}:v]overlay=0:0:enable='between(t,{a:.2f},{b - 0.04:.2f})'[v{n}]"); last = f"v{n}"; n += 1
    body = os.path.join(tdir, "body.mp4")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", amap,
         "-r", "25", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{t1 - t0:.3f}", body])
    parts = []
    if cover:
        cv = os.path.join(tdir, "cover.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "1.0", "-i", cover, "-f", "lavfi", "-t", "1.0", "-i", "anullsrc=r=44100:cl=stereo",
             "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x0a1634,setsar=1,fps=25",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-shortest", cv]); parts.append(cv)
    parts.append(body)
    if endcard:
        ec = os.path.join(tdir, "end.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-i", endcard, "-vf",
             f"scale={W}:-2,pad={W}:{H}:0:(oh-ih)/2:color=0x0a1634,setsar=1,fps=25", "-c:v", "libx264", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-ar", "44100", "-ac", "2", ec]); parts.append(ec)
    if len(parts) == 1:
        os.replace(body, out); return
    lst = os.path.join(tdir, "parts.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-preset", "medium",
         "-crf", "21", "-maxrate", "2600k", "-bufsize", "5200k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
         "-ar", "44100", "-movflags", "+faststart", out])


def scene_plans(src, t0, t1):
    cuts = scene_cuts(src, t0, t1)
    plans = []; ZONE_PLAN[:] = []; CARD_PLAN[:] = []
    for c0, c1 in zip(cuts[:-1], cuts[1:]):
        d = c1 - c0
        ts = [c0 + d / 2] if d < 0.8 else [c0 + 0.15 * d, c0 + 0.5 * d, c0 + 0.85 * d]
        imgs = [i for i in (_frame(src, t0 + t) for t in ts) if i is not None]
        pl = plan(imgs) if imgs else (1920, 0, "none", (0, 1920), [], 0)
        plans.append(pl)
        st_ = card_strap(imgs) if imgs else None
        CARD_PLAN.append(st_)
        ZONE_PLAN.append("top" if st_ else (choose_zone(pl, imgs) if (imgs and WIN_H >= 1800) else "top"))
    return cuts, plans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["story", "fit", "probe"]); ap.add_argument("src"); ap.add_argument("out", nargs="?")
    ap.add_argument("--index", type=int); ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float)
    ap.add_argument("--words"); ap.add_argument("--endcard"); ap.add_argument("--cover")
    ap.add_argument("--title", default=""); ap.add_argument("--chip", default="PROMO"); ap.add_argument("--place", default="")
    ap.add_argument("--bulletin", default=os.path.join(HERE, "bulletin.json"))
    a = ap.parse_args()
    global WIN_Y, WIN_H, CRED_Y, CAP_Y, FOOT_Y, SRC_W
    WIN_Y, WIN_H, CRED_Y, CAP_Y, FOOT_Y = LAYOUTS["fit" if a.mode == "fit" else "story"]
    SRC_W = int(SRC_H * WIN_W / WIN_H)
    t0 = a.start; t1 = a.end or duration(a.src)
    if a.mode == "probe":
        cuts, plans = scene_plans(a.src, t0, t1)
        for (c0, c1), p, k in zip(zip(cuts[:-1], cuts[1:]), plans, CARD_PLAN):
            print(f"{c0:6.2f}-{c1:6.2f}s  crop {p[0]:4d} px @ x {p[1]:4d}  ({p[2]}, subject {p[3][0]}-{p[3][1]}, soften {len(p[4])} tag(s))" + (f"  CARD strap y {k[0]}-{k[1]}" if k else ""))
        return
    tdir = tempfile.mkdtemp(prefix="vert_")
    tmpl = os.path.join(tdir, "tmpl.png")
    caps, creds, pic, still = [], [], None, None
    tmpl_low, zones = None, None
    if a.mode == "story":
        s = json.load(open(a.bulletin))["stories"][a.index]
        chip = SECTION.get(str(s.get("tag", "")).upper(), str(s.get("tag", "")).upper())
        # v4: the bulletin's own chip (section + place) is exactly 46 px tall at y 222–268; its width follows the text –
        # box it tightly so the delogo never smears the picture (a pilot's helmet sits right under it)
        cw_ = 40 + 14 * len(str(s.get("tag", ""))) + (13 * len(str(s.get("place", ""))) + 30 if s.get("place") else 0)
        TAG_BOXES[1] = (86, 218, min(1500, cw_ + 14), 50)
        template(s["headline"], chip, s.get("place", ""), tmpl)
        words = [(x[0] - t0, x[1] - t0, x[2]) for x in json.load(open(a.words))] if a.words else None
        lines = caption_lines(s.get("body", ""), words, 0, t1 - t0)
        for i, (st, en, txt) in enumerate(lines):
            p = os.path.join(tdir, f"cap{i}.png"); text_png(txt, p, "cap"); caps.append((st, min(en, t1 - t0), p))
        shots = [x for x in as_list(s.get("shots")) if isinstance(x, dict)]
        # find each shot's line in the JOINED caption text; stock shots get "Representative visual".
        marks, joined, starts = [], "", []
        for st, en, txt in lines:
            starts.append((len(joined), st)); joined += txt.lower() + " "
        norm = lambda s: re.sub(r"\s+", " ", s.lower()).strip()
        pos0 = 0
        for sh in shots:
            key = norm(" ".join((sh.get("line") or "").split()[:4]))
            p = joined.find(key, pos0) if key else -1
            if p < 0 and key: p = joined.find(key)
            if p < 0: continue
            pos0 = p
            st = [t for c, t in starts if c <= p][-1]
            cr = sh.get("credit") or ("" if sh.get("image") else "Representative visual")
            marks.append((st, cr))
        marks.sort(key=lambda m: m[0])
        for i, (st, cr) in enumerate(marks):
            en = marks[i + 1][0] if i + 1 < len(marks) else t1 - t0
            if cr:
                lab = cr if cr.startswith("Representative") else ("Video: " if "video" in cr.lower() else "Photo: ") + cr.replace("Photo: ", "").replace("Video: ", "")
                p = os.path.join(tdir, f"cred{i}.png"); text_png(lab, p, "cred"); creds.append((st, en, p))
        if os.environ.get("VNN_CREDITS"):
            creds = []
            for i, (st, en, lab) in enumerate(json.load(open(os.environ["VNN_CREDITS"]))):
                p = os.path.join(tdir, f"credx{i}.png"); text_png(lab, p, "cred"); creds.append((st, min(en, t1 - t0), p))
        cuts, plans = scene_plans(a.src, t0, t1)
        for (c0, c1), p, z, k in zip(zip(cuts[:-1], cuts[1:]), plans, ZONE_PLAN, CARD_PLAN):
            print(f"scene {c0:6.2f}-{c1:6.2f}s crop {p[0]} @ {p[1]} ({p[2]} {p[3]})  headline: {z}" + (f"  CARD strap y {k[0]}-{k[1]}, words to x {k[2]} (re-laid, not cropped)" if k else ""))
        zones = list(zip(zip(cuts[:-1], cuts[1:]), ZONE_PLAN))
        if any(z == "low" for _, z in zones):
            tmpl_low = os.path.join(tdir, "tmpl_low.png"); template(s["headline"], chip, s.get("place", ""), tmpl_low, low=True)
        pic = os.path.join(tdir, "pic.mp4"); picture_track(a.src, t0, cuts, plans, pic)
        if t1 - t0 > HEADLINE_SECS + 1:          # clean frame instead of the bulletin's own headline overlay
            ts = t0 + HEADLINE_SECS + 0.2; img = _frame(a.src, ts)
            cw, x, _, _, masks, y0 = plan(img) if img is not None else (1920, 0, "", (0, 0), [], 0)
            # Vijay, 23 Dec 2026 14:46: "in the instagram and facebook reels no video shown ... in the first few seconds it should start with
            # video playing" - the opening used to be ONE FROZEN FRAME (the headline-free frame at ts) for HEADLINE_SECS, so every reel began
            # as a still photo. Now the opening is the same story's footage PLAYING: the clean (overlay-free) stretch that starts at ts,
            # cropped like the still was, shown under the headline template for the first HEADLINE_SECS. (VNN_OPEN_VIDEO=0 = old frozen frame.)
            if os.environ.get("VNN_OPEN_VIDEO", "1") == "1":
                still = os.path.join(tdir, "still.mp4")
                run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ts:.3f}", "-t", f"{HEADLINE_SECS:.2f}", "-i", a.src,
                     "-filter_complex", f"[0:v]{window_filter(cw, x, masks, y0)}[o]", "-map", "[o]", "-an", "-r", "25",
                     "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", still])
            else:
                still = os.path.join(tdir, "still.png")
                run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ts:.3f}", "-i", a.src, "-frames:v", "1",
                     "-filter_complex", f"[0:v]{window_filter(cw, x, masks, y0)}[o]", "-map", "[o]", still])
    else:
        template(a.title, a.chip, a.place, tmpl)
    build(a.src, a.out, tmpl, caps, creds, t0, t1, a.mode, a.endcard, a.cover, pic, still, tmpl_low, zones)
    print("OK", a.out, round(duration(a.out), 2), "s")


if __name__ == "__main__":
    main()
