"""VNN KANNADA (was Vijay News) - 'ಸಂಪೂರ್ಣ AI ಸುದ್ದಿ ವಾಹಿನಿ' channel promos (Kannada versions of the three English
"fully AI news channel" promos, english/promo_clips/ai_channel; Vijay, 29 Nov 10:07: "there are channel promos on
the english channel, bring it here and make it customised for kannada channel").

Same motion design and timing as the English ones; Kannada text written fresh (not word-for-word), the channel's own
audio2/ music, the Kannada brand mark + wordmark, @VijayNewsKannada, and the official Kannada
"A VIJAY MELPAL PRODUCTION" end card with Vijay's photo (credit.py). Music only, no voice (so no voice quota is used).
Ticker sits above the stream's bottom-left LIVE strip; top-right stays clear (rule 2d).

Usage: python3 render_kn.py <1|2|3|all> [--frames t1,t2,...]   -> ../aipromo<N>.mp4
Output: 1920x1080 25 fps, H.264 High 4.0, GOP 50, AAC 44.1 kHz stereo (joins the stream with -c copy).
"""
import sys, os, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
KN = os.path.abspath(os.path.join(HERE, "..", "..", ".."))          # kannada/
OUT = os.path.abspath(os.path.join(HERE, ".."))                      # kannada/promo_clips/ai_channel/
sys.path.insert(0, KN)
import brand                                                         # kannada/brand.py (official mark + wordmark)

W, H, FPS = 1920, 1080, 25
BG = (6, 10, 26)
CYAN = (34, 211, 238)
SAFFRON = (245, 158, 11)
WHITE = (245, 247, 250)
MUTED = (148, 163, 184)
RED = (220, 38, 38)
GOLD = (245, 183, 10)          # channel gold (make_bulletin.GOLD)
TEXT_BG = (10, 18, 38)

FD = os.path.join(KN, "fonts")
FONTS = {"kn": "NotoSansKannada-700.ttf", "knr": "NotoSansKannada-400.ttf",
         "lat": "inter-latin-800-normal.ttf", "latm": "inter-latin-600-normal.ttf"}
_fc = {}
def font(kind, size):
    k = (kind, int(size))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(os.path.join(FD, FONTS[kind]), int(size), layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(t): t = clamp(t); return 1 - (1 - t) ** 3
def ramp(t, start, dur): return ease((t - start) / dur)
def rgba(c, a): return (c[0], c[1], c[2], int(255 * clamp(a)))

# ---------------------------------------------------------------- mixed Kannada / Latin text
def is_kn(ch): return 0x0C80 <= ord(ch) <= 0x0CFF or ch in "‌‍"
def runs(text):
    out = []
    for ch in text:
        k = is_kn(ch) if ch != " " else (out[-1][0] if out else False)
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out
def _f(k, size, bold):
    return font(("kn" if bold else "knr") if k else ("lat" if bold else "latm"), size if k else size * 0.92)
def tw(text, size, bold=True):
    return sum(_f(k, size, bold).getlength(s) for k, s in runs(text))
def mtext(d, x, cy, text, size, fill, bold=True, anchor="m"):
    """one line, vertically centred on cy; anchor l/m/r horizontally. Kannada is never letter-spaced (shaping)."""
    w = tw(text, size, bold)
    if anchor == "m": x -= w / 2
    elif anchor == "r": x -= w
    base = cy + size * 0.36
    for k, s in runs(text):
        f = _f(k, size, bold); d.text((x, base), s, font=f, fill=fill, anchor="ls"); x += f.getlength(s)
    return w

def wrap(text, size, maxw):
    """word wrap; "|" forces a line break (keeps a sentence together on its own line)"""
    lines = []
    for part in text.split("|"):
        cur = ""
        for w_ in part.split():
            t = (cur + " " + w_).strip()
            if tw(t, size) <= maxw or not cur: cur = t
            else: lines.append(cur); cur = w_
        if cur: lines.append(cur)
    return lines

def headline(d, text, cy, t, start, size=100, color=WHITE, a=1.0, maxw=None, highlight=(), hl_color=CYAN,
             line_gap=1.32, stagger=0.08):
    """word-by-word rise reveal, centred block around cy. returns block height"""
    maxw = maxw or W * 0.80
    lines = wrap(text, size, maxw)
    lh = size * line_gap
    top = cy - lh * (len(lines) - 1) / 2
    wi = 0; space = tw(" ", size)
    for li, line in enumerate(lines):
        x = (W - tw(line, size)) / 2; y = top + li * lh
        for w_ in line.split():
            p = ramp(t, start + wi * stagger, 0.45)
            col = hl_color if w_.strip(".,!?–—") in highlight else color
            mtext(d, x, y + (1 - p) * 36, w_, size, rgba(col, a * p), anchor="l")
            x += tw(w_, size) + space; wi += 1
    return lh * len(lines)

def kicker(d, text, cy, t, start, a=1.0, color=CYAN):
    p = ramp(t, start, 0.5)
    w = mtext(d, W / 2, cy, text, 34, rgba(color, a * p))
    bw = 46 * p; x0 = (W - w) / 2 - 24; x1 = (W + w) / 2 + 24
    d.line([(x0 - bw, cy), (x0, cy)], fill=rgba(color, a * p * 0.8), width=3)
    d.line([(x1, cy), (x1 + bw, cy)], fill=rgba(color, a * p * 0.8), width=3)

# ---------------------------------------------------------------- background + chrome
def make_bg():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W * 0.5) / W) ** 2 + ((y - H * 0.42) / H) ** 2)
    glow = np.clip(1 - d * 1.6, 0, 1) ** 2
    img = np.zeros((H, W, 3), np.float32) + np.array(BG, np.float32)
    img += glow[..., None] * np.array([16, 40, 72], np.float32)
    img *= np.clip(1 - d * 0.9, 0.55, 1)[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

TICKER = ("ರಾಜ್ಯ • ದೇಶ • ವಿದೇಶ     •     TRP ಓಟ ಇಲ್ಲ     •     ಅಜೆಂಡಾ ಇಲ್ಲ     •     2+ ಮೂಲಗಳಲ್ಲಿ ಪರಿಶೀಲನೆ     •     "
          "ಸಂಪೂರ್ಣ AI ನಿರ್ಮಿತ     •     24x7 ಲೈವ್     •     ")
TICK_Y = H - 64 - 52            # above the stream's LIVE | date | time strip (bottom 45 px)
BUG = brand.wordmark(34)        # VNN lockup (VNN rebrand, 30 Nov)
MARK = brand.mark(220)
def _word():   # under the square VNN mark: KANNADA + network name (not a second VNN – Vijay 30 Nov: "VNN appearing twice")
    im = Image.new("RGBA", (1100, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(os.path.join(FD, FONTS["lat"]), 92); x = 550 - f1.getlength("KANNADA") / 2
    d.text((x, 92), "KANNADA", font=f1, fill=GOLD + (255,), anchor="ls")
    f2 = ImageFont.truetype(os.path.join(FD, FONTS["kn"]), 48, layout_engine=ImageFont.Layout.RAQM)
    d.text((550, 170), "ವಿಜಯ್ ನ್ಯೂಸ್ ನೆಟ್‌ವರ್ಕ್", font=f2, fill=WHITE + (255,), anchor="ms")
    return im.crop(im.getbbox())
WORD = _word()

def chrome(img, d, T, a):
    step = 90; off = (T * 18) % step
    x = -step + off
    while x < W: d.line([(x, 0), (x, H)], fill=(255, 255, 255, 11), width=1); x += step
    y = -step + off * 0.5
    while y < H: d.line([(0, y), (W, y)], fill=(255, 255, 255, 11), width=1); y += step
    sy = (T * 0.12 % 1.0) * H
    for i in range(6): d.line([(0, sy - i * 3), (W, sy - i * 3)], fill=rgba(CYAN, 0.05 * (1 - i / 6)), width=2)
    if a <= 0: return
    # top-left logo (top-right stays clear): official wordmark + LIVE 24x7 pill
    m = 52
    b = BUG.copy(); b.putalpha(b.getchannel("A").point(lambda v: int(v * a))); img.paste(b, (m, m), b)
    pulse = 0.6 + 0.4 * math.sin(T * 5)
    py = m + BUG.height + 26; pw, ph = 150, 32
    d.rounded_rectangle([m, py - ph / 2, m + pw, py + ph / 2], radius=6, fill=rgba(RED, a))
    d.ellipse([m + 11, py - 5, m + 21, py + 5], fill=rgba(WHITE, a * pulse))
    mtext(d, m + 30, py, "24x7 ಲೈವ್", 19, rgba(WHITE, a), anchor="l")
    # ticker
    th = 64; ty = TICK_Y
    d.rectangle([0, ty, W, ty + th], fill=(4, 7, 18, int(235 * a)))
    d.line([(0, ty), (W, ty)], fill=rgba(CYAN, a * 0.6), width=2)
    tws = tw(TICKER, 27, bold=False); lab_w = 250
    xo = lab_w + 30 - (T * 140) % tws
    while xo < W: mtext(d, xo, ty + th / 2, TICKER, 27, rgba(WHITE, a * 0.88), bold=False, anchor="l"); xo += tws
    d.rectangle([0, ty, lab_w, ty + th], fill=rgba(SAFFRON, a))
    mtext(d, lab_w / 2, ty + th / 2, "ಸತ್ಯ ಮೊದಲು", 28, rgba(BG, a))

# ---------------------------------------------------------------- scenes
def sc_strike(img, d, t, dur, a, p):
    words = p["words"]; size = 130; lh = size * 1.3
    cy0 = H * 0.44 - lh * (len(words) - 1) / 2
    for i, w_ in enumerate(words):
        ap = ramp(t, 0.15 + i * 0.55, 0.4); sp = ramp(t, p["strike_at"] + i * 0.25, 0.35)
        y = cy0 + i * lh; dim = 1 - 0.6 * sp
        mtext(d, W / 2, y + (1 - ap) * 40, w_, size, rgba(WHITE, a * ap * dim))
        if sp > 0:
            ww = tw(w_, size); x0 = (W - ww) / 2 - 20
            d.line([(x0, y + 6), (x0 + (ww + 40) * sp, y + 6)], fill=rgba(SAFFRON, a), width=14)
    if "kicker" in p: kicker(d, p["kicker"], H * 0.15, t, 0.0, a, color=MUTED)

def sc_head(img, d, t, dur, a, p):
    cy = H * p.get("y", 0.45)
    hh = headline(d, p["text"], cy, t, p.get("start", 0.35), size=p.get("size", 100), a=a,
                  highlight=p.get("hl", ()), hl_color=p.get("hl_color", CYAN))
    if "kicker" in p: kicker(d, p["kicker"], cy - hh / 2 - 70, t, 0.05, a)

def sc_pillars(img, d, t, dur, a, p):
    items = p["items"]; n = len(items)
    kicker(d, p["kicker"], H * 0.22, t, 0.0, a)
    cw, ch, gap = 500, 300, 40
    x0 = W / 2 - (n * cw + (n - 1) * gap) / 2 + cw / 2
    for i, (title, sub) in enumerate(items):
        cx, cy = x0 + i * (cw + gap), H * 0.50
        pp = ramp(t, 0.4 + i * 0.35, 0.5); yo = (1 - pp) * 50
        box = [cx - cw / 2, cy - ch / 2 + yo, cx + cw / 2, cy + ch / 2 + yo]
        d.rounded_rectangle(box, radius=22, fill=(14, 24, 48, int(200 * a * pp)), outline=rgba(CYAN, a * pp * 0.55), width=2)
        d.rectangle([box[0], box[1] + 30, box[0] + 6, box[3] - 30], fill=rgba(SAFFRON, a * pp))
        mtext(d, cx, cy - 36 + yo, title, 58, rgba(WHITE, a * pp))
        mtext(d, cx, cy + 52 + yo, sub, 30, rgba(MUTED, a * pp), bold=False)

def check(d, x, y, sz, col, p, w):
    pts = [(x - sz * 0.5, y), (x - sz * 0.15, y + sz * 0.35), (x + sz * 0.55, y - sz * 0.4)]
    if p <= 0: return
    if p < 0.4:
        q = p / 0.4; d.line([pts[0], (pts[0][0] + (pts[1][0] - pts[0][0]) * q, pts[0][1] + (pts[1][1] - pts[0][1]) * q)], fill=col, width=w)
    else:
        q = (p - 0.4) / 0.6
        d.line([pts[0], pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * q, pts[1][1] + (pts[2][1] - pts[1][1]) * q)], fill=col, width=w, joint="curve")

def sc_steps(img, d, t, dur, a, p):
    steps = p["steps"]; n = len(steps)
    kicker(d, p["kicker"], H * 0.16, t, 0.0, a)
    rw, rh = W * 0.62, 140
    y0 = H * 0.48 - (n - 1) * rh / 2; x0 = (W - rw) / 2; per = p["per"]
    for i, txt in enumerate(steps):
        st = 0.4 + i * per
        ap = ramp(t, st, 0.4); bp = ramp(t, st + 0.25, per * 0.7); cp = ramp(t, st + 0.25 + per * 0.7, 0.35)
        y = y0 + i * rh; xo = (1 - ap) * 40
        mtext(d, x0 + xo, y - 10, f"0{i+1}", 40, rgba(CYAN, a * ap), anchor="l")
        mtext(d, x0 + 100 + xo, y - 10, txt, 52, rgba(WHITE, a * ap * (0.6 + 0.4 * cp)), anchor="l")
        by = y + 44; bx0, bx1 = x0 + 100, x0 + rw - 90
        d.line([(bx0, by), (bx1, by)], fill=(255, 255, 255, int(30 * a * ap)), width=4)
        if bp > 0: d.line([(bx0, by), (bx0 + (bx1 - bx0) * bp, by)], fill=rgba(CYAN if cp < 1 else SAFFRON, a), width=4)
        cx, r = x0 + rw - 30, 30
        if cp > 0:
            d.ellipse([cx - r, y - 10 - r, cx + r, y - 10 + r], outline=rgba(SAFFRON, a * cp), width=4)
            check(d, cx, y - 10, 26, rgba(SAFFRON, a), cp, 6)
        elif ap > 0:
            ang = (t * 400) % 360
            d.arc([cx - r, y - 10 - r, cx + r, y - 10 + r], ang, ang + 90, fill=rgba(CYAN, a * ap), width=4)

def sc_clock(img, d, t, dur, a, p):
    cx, cy, R = W / 2, H * 0.43, 280
    pr = ramp(t, 0.2, 1.6)
    for i in range(60):
        ang = math.radians(i * 6 - 90 + t * 12); long = i % 5 == 0
        r0 = R - (34 if long else 18); c = SAFFRON if long else CYAN
        al = a * (0.9 if long else 0.35) * clamp(pr * 60 - i)
        d.line([(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * R, cy + math.sin(ang) * R)],
               fill=rgba(c, al), width=5 if long else 3)
    R2 = R + 30
    d.arc([cx - R2, cy - R2, cx + R2, cy + R2], -90, -90 + 360 * pr, fill=rgba(CYAN, a * 0.8), width=6)
    ang = math.radians(-90 + t * 140); hx, hy = cx + math.cos(ang) * R2, cy + math.sin(ang) * R2
    d.ellipse([hx - 12, hy - 12, hx + 12, hy + 12], fill=rgba(WHITE, a * pr))
    tp = ramp(t, 0.5, 0.6)
    mtext(d, cx, cy - 20 + (1 - tp) * 30, "24×7", 180, rgba(WHITE, a * tp))
    kp = ramp(t, 1.0, 0.5)
    mtext(d, cx, cy + 105, "ಸದಾ ಚಾಲನೆಯಲ್ಲಿ", 40, rgba(CYAN, a * kp))
    sp = ramp(t, 1.8, 0.6)
    mtext(d, W / 2, cy + R + 105 + (1 - sp) * 20, p["sub"], 54, rgba(WHITE, a * sp))

def _fade_paste(img, im, x, y, al, scale=1.0):
    if al <= 0: return
    if scale != 1.0: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    q = im.copy(); q.putalpha(q.getchannel("A").point(lambda v: int(v * al)))
    img.paste(q, (int(x - q.width / 2), int(y - q.height / 2)), q)

def sc_logo(img, d, t, dur, a, p):
    cy = H * 0.27; R = 150
    pr = ramp(t, 0.1, 1.0)
    d.arc([W / 2 - R, cy - R, W / 2 + R, cy + R], -90, -90 + 330 * pr, fill=rgba(CYAN, a), width=8)
    sp = ramp(t, 0.9, 0.4)
    if sp > 0: d.arc([W / 2 - R, cy - R, W / 2 + R, cy + R], 250, 250 + 16 * sp, fill=rgba(SAFFRON, a), width=8)
    ang = math.radians(-90 + 330 * pr); nx, ny = W / 2 + math.cos(ang) * R, cy + math.sin(ang) * R
    d.ellipse([nx - 9, ny - 9, nx + 9, ny + 9], fill=rgba(WHITE, a))
    vp = ramp(t, 0.5, 0.6)
    _fade_paste(img, MARK, W / 2, cy, a * vp, 0.85 + 0.15 * vp)       # official brand mark, as it is
    wp = ramp(t, 0.9, 0.6)
    _fade_paste(img, WORD, W / 2, cy + R + 120 + (1 - wp) * 30, a * wp)  # KANNADA + ವಿಜಯ್ ನ್ಯೂಸ್ ನೆಟ್‌ವರ್ಕ್
    lp = ramp(t, 1.6, 0.5); ly = cy + R + 260
    pw, ph = 250, 54
    d.rounded_rectangle([W / 2 - pw / 2, ly - ph / 2, W / 2 + pw / 2, ly + ph / 2], radius=10, fill=rgba(RED, a * lp))
    pulse = 0.6 + 0.4 * math.sin(t * 5)
    d.ellipse([W / 2 - pw / 2 + 18, ly - 8, W / 2 - pw / 2 + 34, ly + 8], fill=rgba(WHITE, a * lp * pulse))
    mtext(d, W / 2 + 16, ly, "24x7 ಲೈವ್", 32, rgba(WHITE, a * lp))
    tp = ramp(t, 2.0, 0.6)
    mtext(d, W / 2, ly + 92 + (1 - tp) * 20, "ರಾಜ್ಯ • ದೇಶ • ವಿದೇಶ  |  ನಿಖರ. ಪರಿಶೀಲಿತ. ತ್ವರಿತ.", 46, rgba(WHITE, a * tp))
    up = ramp(t, 2.6, 0.6)
    mtext(d, W / 2, ly + 165, "ಸಂಪೂರ್ಣ AI ನಿರ್ಮಿತ ಕನ್ನಡ ಸುದ್ದಿ  •  @VijayNewsKannada", 32, rgba(MUTED, a * up), bold=False)

def sc_endcard(img, d, t, dur, a, p): pass   # drawn by credit.py

# ---------------------------------------------------------------- the three promos (same structure as English)
CLIPS = {
    1: [   # "No noise"
        (sc_strike, 4.6, dict(words=["ಕಿರುಚಾಟ.", "ನಾಟಕ.", "TRP ಓಟ."], strike_at=2.3, kicker="ಇದರಿಂದ ಬೇಸತ್ತಿದ್ದೀರಾ?")),
        (sc_head, 3.2, dict(text="ಇದಕ್ಕೆಲ್ಲಾ ಇಲ್ಲಿ ಜಾಗವಿಲ್ಲ.", size=116, hl=("ಜಾಗವಿಲ್ಲ",), hl_color=SAFFRON)),
        (sc_head, 4.4, dict(kicker="ಇದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡ", text="ಸಂಪೂರ್ಣ AI ನಿರ್ಮಿತ ಸುದ್ದಿ.", size=110, hl=("AI", "ನಿರ್ಮಿತ"))),
        (sc_head, 3.6, dict(kicker="ರಾಜ್ಯ • ದೇಶ • ವಿದೇಶ", text="ಕರ್ನಾಟಕ. ಭಾರತ. ಜಗತ್ತು.", size=116, hl=("ಕರ್ನಾಟಕ",), hl_color=SAFFRON)),
        (sc_pillars, 4.4, dict(kicker="ಮೂರು ನಿಯಮಗಳು", items=[("ಸತ್ಯ ಮೊದಲು", "2+ ಮೂಲಗಳಲ್ಲಿ ಪರಿಶೀಲನೆ"),
                                                         ("ಅಜೆಂಡಾ ಇಲ್ಲ", "ಯಾರ ಪರವೂ ಅಲ್ಲ"),
                                                         ("TRP ಓಟ ಇಲ್ಲ", "ರೇಟಿಂಗ್ ಸುದ್ದಿ ನಿರ್ಧರಿಸದು")])),
        (sc_logo, 5.4, dict(chrome=False)),
        (sc_endcard, 7.5, dict(chrome=False)),
    ],
    2: [   # "How we report"
        (sc_head, 3.6, dict(kicker="ನಮ್ಮ ಸುದ್ದಿ ಕ್ರಮ", text="ಪ್ರತಿ ಸುದ್ದಿಗೂ ಒಂದೇ ನಿಯಮ.|ಯಾವುದಕ್ಕೂ ವಿನಾಯಿತಿ ಇಲ್ಲ.", size=96, hl=("ಒಂದೇ",))),
        (sc_steps, 9.0, dict(kicker="AI ಸುದ್ದಿ ಮೇಜು", per=2.05, steps=["2+ ಮೂಲಗಳಲ್ಲಿ ಪರಿಶೀಲನೆ", "ಸರಳ, ಸ್ಪಷ್ಟ ಕನ್ನಡದಲ್ಲಿ ಬರಹ",
                                                                      "ಪ್ರಚೋದಕ ಪದಗಳಿಗೆ ಕತ್ತರಿ", "ಎಲ್ಲರ ಮಾತಿಗೂ ಜಾಗ"])),
        (sc_head, 3.4, dict(text="ಯಾರದೇ ಅಜೆಂಡಾ ಇಲ್ಲ.|ರೇಟಿಂಗ್ ಒತ್ತಡವಿಲ್ಲ.", size=100, hl=("ಅಜೆಂಡಾ", "ಒತ್ತಡವಿಲ್ಲ"), hl_color=SAFFRON)),
        (sc_head, 3.0, dict(text="ಏನು ಯೋಚಿಸಬೇಕು ಎಂಬುದು|ನಿಮ್ಮ ನಿರ್ಧಾರ.", size=104, hl=("ನಿಮ್ಮ", "ನಿರ್ಧಾರ"))),
        (sc_logo, 5.4, dict(chrome=False)),
        (sc_endcard, 7.5, dict(chrome=False)),
    ],
    3: [   # "Always on"
        (sc_clock, 4.6, dict(sub="ನಮ್ಮ ಸುದ್ದಿಮನೆ ಎಂದೂ ನಿದ್ರಿಸುವುದಿಲ್ಲ.")),
        (sc_head, 3.6, dict(text="ಸತ್ಯ ಪರಿಶೀಲನೆಯೂ ಅಷ್ಟೇ.", size=116, hl=("ಸತ್ಯ", "ಪರಿಶೀಲನೆಯೂ"))),
        (sc_head, 3.8, dict(kicker="ಬ್ರೇಕಿಂಗ್ ನ್ಯೂಸ್", text="ಸುದ್ದಿ ಬ್ರೇಕ್ ಆಗುತ್ತದೆ. ನಂಬಿಕೆ ಅಲ್ಲ.", size=104, hl=("ನಂಬಿಕೆ",), hl_color=SAFFRON)),
        (sc_logo, 5.4, dict(chrome=False)),
        (sc_endcard, 7.5, dict(chrome=False)),
    ],
}
FADE = 0.35

def timeline(n):
    out, t0 = [], 0.0
    for fn, dur, p in CLIPS[n]: out.append((t0, fn, dur, p)); t0 += dur
    return out, t0

BGIMG = None
def draw_frame(n, T, tl):
    global BGIMG
    for (t0, fn, dur, p) in tl:
        if t0 <= T < t0 + dur or (fn is tl[-1][1] and T >= t0): break
    t = T - t0
    if fn is sc_endcard:
        import credit
        return credit.credit_frame(t, dur).convert("RGB")
    if BGIMG is None: BGIMG = make_bg()
    img = BGIMG.copy(); d = ImageDraw.Draw(img, "RGBA")
    _text = d.text
    def text_blend(xy, txt, fill=None, **kw):     # PIL ignores alpha on text over RGB: blend toward the backdrop
        if fill is not None and len(fill) == 4:
            al = fill[3] / 255
            if al <= 0.003: return
            fill = tuple(int(fill[i] * al + TEXT_BG[i] * (1 - al)) for i in range(3))
        _text(xy, txt, fill=fill, **kw)
    d.text = text_blend
    a = clamp(t / FADE) * clamp((dur - t) / FADE)
    ch_a = 1.0 if p.get("chrome", True) else 1 - clamp(t / 0.5)
    chrome(img, d, T, ch_a)
    fn(img, d, t, dur, a, p)
    return img

# ---------------------------------------------------------------- audio: channel audio2, same recipe as promo.py
def _load(name):
    with wave.open(os.path.join(KN, "audio2", name)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).astype(np.float32) / 32768
        sr = w.getframerate()
    assert sr == 44100, (name, sr)
    return np.stack([x[:, 0], x[:, 0]], 1) if x.shape[1] == 1 else x

def make_audio(tl, total, path):
    """bed 0.22 (fades out into the card), intro 0.55, sting before each scene 0.5, outro 0.8 ending exactly where
    the end card starts, signature under the card 1.0 – loudness -14 LUFS like the other promos."""
    SRc = 44100
    intro, bed, sting, outro, sig = (_load(n) for n in ("intro.wav", "bed.wav", "sting.wav", "outro.wav", "signature.wav"))
    card_t0 = [x[0] for x in tl if x[1] is sc_endcard][0]
    mix = np.zeros((int((total + 1) * SRc), 2), np.float32)
    def put(s_, at, g):
        i = max(0, int(at * SRc)); j = min(len(mix), i + len(s_)); s0 = max(0, -int(at * SRc))
        mix[i:j] += s_[s0:s0 + j - i] * g
    nb = int(card_t0 * SRc)
    b = np.tile(bed, (nb // len(bed) + 1, 1))[:nb]
    put(b * np.minimum(1, (nb - np.arange(nb)) / (0.8 * SRc))[:, None], 0, 0.22)
    put(intro, 0, 0.55)
    for (t0, fn, dur, p) in tl[1:]:
        if fn is not sc_endcard: put(sting, t0 - 0.65, 0.5)
    put(outro, card_t0 - len(outro) / SRc, 0.8)
    put(sig, card_t0, 1.0)
    mix = mix[:int(total * SRc)]
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    tmp = path + ".raw.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SRc); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.2:LRA=9",
                    "-ar", "44100", "-ac", "2", path], check=True)
    os.remove(tmp)

def render(n):
    tl, total = timeline(n)
    out = os.path.join(OUT, f"aipromo{n}.mp4"); wav = out + ".wav"
    make_audio(tl, total, wav)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a",
                           "-c:v", "libx264", "-preset", "veryfast", "-profile:v", "high", "-level", "4.0",
                           "-b:v", "6M", "-maxrate", "8M", "-bufsize", "12M", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
                           "-shortest", "-movflags", "+faststart", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(int(round(total * FPS))):
        ff.stdin.write(draw_frame(n, i / FPS, tl).tobytes())
    ff.stdin.close(); assert ff.wait() == 0
    os.replace(out + ".tmp.mp4", out); os.remove(wav)
    print("done", out, f"{total:.1f}s", flush=True)

def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    ns = [1, 2, 3] if which == "all" else [int(which)]
    if "--frames" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
        os.makedirs("/tmp/kn_preview", exist_ok=True)
        for n in ns:
            tl, _ = timeline(n)
            for T in ts: draw_frame(n, T, tl).save(f"/tmp/kn_preview/p{n}_{T:05.1f}.png")
        return
    for n in ns: render(n)

if __name__ == "__main__":
    main()
