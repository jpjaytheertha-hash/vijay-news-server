"""VNN Special motion graphics (Vijay, 6 Dec 2026: "visuals, videos, images, graphics … should be world class level …
text, banners, facts … should become USPs of our special programme").

Every VNN Special line that is about NUMBERS gets an animated VNN data graphic instead of a static card: a short
1920x1080 MP4 (30 fps) rendered at render time and used as that line's shot. Same look on every Special so viewers
recognise it: deep-navy cinematic background with slow light sweep, fine grid and film grain, gold (#F5B70A) data,
red accent bar, Bebas Neue numbers, Inter text, eased motion (count-ups, growing bars, rings, reveals).

shot spec (english/features/*.json):  {"line": "...", "fx": {"type": "number", ...}, "credit": "VNN Graphics"}
types:
  number   {"value": 815, "from": 543, "label": "LOK SABHA SEATS", "sub": "up from 543 today", "prefix": "", "suffix": ""}
  versus   {"title": "...", "left": ["543", "TODAY"], "right": ["815", "AFTER DELIMITATION"]}
  bars     {"title": "...", "unit": "seats", "rows": [["Uttar Pradesh", 80, 120], ...], "note": "..."}   (before -> after)
  ring     {"value": 33, "suffix": "%", "label": "OF ALL SEATS FOR WOMEN", "sub": "about 272 of 815"}
  quote    {"text": "...", "name": "Amit Shah", "role": "Union Home Minister", "photo": "<url or path>"}
  timeline {"title": "...", "items": [["1 DEC", "Lok Sabha: 363–166"], ...], "active": 3}
  title    {"kicker": "ACT TWO", "text": "The fear in the South"}
Safe area (the Special's own chip top-left at y 220–270, captions below y 860, credit bottom-right): content y 300–850.

  python3 special_fx.py demo <outdir>    → renders one clip of every type + a contact sheet (for checking the look)
"""
import math, os, subprocess, sys, json, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1920, 1080, 30
NAVY, DEEP = np.array((12, 26, 64), np.float32), np.array((3, 7, 20), np.float32)
GOLD, GOLD2, RED, WHITE, GREY, DIM = (245, 183, 10), (255, 214, 102), (225, 29, 46), (255, 255, 255), (178, 190, 214), (92, 108, 142)


def F(kind, size):
    n = {"bebas": "bebas-neue-latin-400-normal.ttf", "800": "inter-latin-800-normal.ttf", "600": "inter-latin-600-normal.ttf",
         "400": "inter-latin-400-normal.ttf"}[kind]
    return ImageFont.truetype(os.path.join(HERE, "fonts", n), size)


def ease(x):   # ease-out cubic
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3


def ease_io(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def back_out(x, s=1.6):
    x = min(max(x, 0.0), 1.0) - 1; return 1 + x * x * ((s + 1) * x + s)


# ---------- background: built once, animated cheaply ----------
_BG = {}


def _bg_base():
    if "base" in _BG: return _BG["base"]
    y = np.linspace(-1, 1, H)[:, None]; x = np.linspace(-1, 1, W)[None, :]
    r = np.sqrt((x * 0.9 + 0.25) ** 2 + (y * 1.25 + 0.15) ** 2)
    m = np.clip(r / 1.35, 0, 1)[..., None]
    arr = NAVY * (1 - m) + DEEP * m
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for gx in range(0, W, 80): d.line((gx, 0, gx, H), fill=(120, 150, 220, 14))
    for gy in range(0, H, 80): d.line((0, gy, W, gy), fill=(120, 150, 220, 14))
    im.alpha_composite(g)
    sweep = Image.new("L", (W * 2, H), 0); sd = ImageDraw.Draw(sweep)
    for k in range(60):
        sd.polygon([(W - 420 + k * 4, 0), (W - 200 + k * 4, 0), (W - 700 + k * 4, H), (W - 920 + k * 4, H)], fill=2)
    sweep = sweep.filter(ImageFilter.GaussianBlur(60))
    rng = np.random.default_rng(7)
    grains = [Image.fromarray(rng.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)).resize((W, H)) for _ in range(4)]
    _BG.update(base=im, sweep=sweep, grains=grains)
    return im


def background(t):
    base = _bg_base().copy()
    sx = int((t * 90) % (W * 1.0))
    light = _BG["sweep"].crop((sx, 0, sx + W, H)) if sx + W <= W * 2 else _BG["sweep"].crop((0, 0, W, H))
    glow = Image.new("RGBA", (W, H), (120, 160, 255, 0)); glow.putalpha(light)
    base.alpha_composite(glow)
    gr = _BG["grains"][int(t * FPS) % 4]
    noise = Image.new("RGBA", (W, H), (255, 255, 255, 0)); noise.putalpha(gr.point(lambda v: int(v * 0.035)))
    base.alpha_composite(noise)
    # red accent bar + gold hairline, bottom-left, VNN Special signature
    d = ImageDraw.Draw(base)
    d.rectangle((0, 300, 10, 850), fill=RED + (255,))
    return base


def text(d, xy, s, font, fill=WHITE, anchor="la", alpha=1.0):
    if alpha <= 0: return
    c = fill[:3] + (int(255 * alpha),)
    d.text(xy, s, font=font, fill=c, anchor=anchor)


def wrap(d, s, font, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out


def fmt(v, dec=0):
    if dec: return f"{v:,.{dec}f}"
    return f"{int(round(v)):,}"


def fit(d, s, kind, size, maxw, minsize=20):
    """the largest font (≤ size) in which s is at most maxw px wide"""
    while size > minsize and d.textlength(s, font=F(kind, size)) > maxw: size -= 2
    return F(kind, size)


def kicker(d, s, t, x=150, y=318):
    a = ease((t - 0.1) / 0.5)
    if a <= 0: return
    f = F("800", 30); w = d.textlength(s.upper(), font=f)
    d.rectangle((x, y, x + int((w + 40) * a), y + 46), fill=RED + (255,))
    if a > 0.97: text(d, (x + 20, y + 23), s.upper(), f, WHITE, "lm", 1.0)   # text only once its red box is fully open (7 Dec)


# ---------- graphic types ----------
def fr_number(sp, t):
    im = background(t); d = ImageDraw.Draw(im)
    if sp.get("kicker"): kicker(d, sp["kicker"], t)
    v0, v1 = float(sp.get("from", 0)), float(sp["value"]); dec = int(sp.get("dec", 0))
    u = ease((t - 0.3) / 2.2); v = v0 + (v1 - v0) * u
    s = f"{sp.get('prefix', '')}{fmt(v, dec)}{sp.get('suffix', '')}"
    sc = back_out((t - 0.2) / 0.7)
    _fin = f"{sp.get('prefix', '')}{fmt(v1, dec)}{sp.get('suffix', '')}"
    _fs = fit(d, _fin, "bebas", 330, W - 260).size   # measured: the finished number fits the frame
    f = F("bebas", int(_fs * max(0.2, sc)))
    text(d, (W // 2, 590), s, f, GOLD, "mm", min(1, t / 0.3))
    if u >= 0.999:   # settle flash
        k = max(0, 1 - (t - 2.5) / 0.6)
        if k > 0: text(d, (W // 2, 590), s, f, (255, 255, 255), "mm", 0.35 * k)
    a = ease((t - 0.9) / 0.6)
    text(d, (W // 2, 790), sp.get("label", "").upper(), fit(d, sp.get("label", "").upper(), "800", 54, W - 300), WHITE, "mm", a)
    if sp.get("sub"): text(d, (W // 2, 850), sp["sub"], fit(d, sp["sub"], "400", 38, W - 300), GREY, "mm", ease((t - 1.3) / 0.6))
    lw = int(560 * ease((t - 0.7) / 0.8)); d.rectangle((W // 2 - lw, 744, W // 2 + lw, 748), fill=GOLD + (255,))
    return im


def fr_versus(sp, t):
    # Measured layout (7 Dec 2026, Vijay: "texts are overlapping … measure the output"): the two values are sized so that
    # [left value] gap [arrow 244 px] gap [right value] fits in 1640 px, centred – the arrow never touches either value.
    im = background(t); d = ImageDraw.Draw(im)
    if sp.get("title"): text(d, (W // 2, 360), sp["title"].upper(), fit(d, sp["title"].upper(), "800", 50, W - 300), WHITE, "mm", ease(t / 0.5))
    AW, GAP = 244, 56
    vl, vr = str(sp["left"][0]), str(sp["right"][0])
    fs = 300
    while fs > 120:
        f = F("bebas", fs); wl, wr = d.textlength(vl, font=f), d.textlength(vr, font=f)
        if wl + wr + AW + 2 * GAP <= 1640 and max(wl, wr) <= 760: break
        fs -= 10
    f = F("bebas", fs); wl, wr = d.textlength(vl, font=f), d.textlength(vr, font=f)
    ax0 = W // 2 - AW // 2; ax1 = ax0 + AW
    cxl, cxr = int(ax0 - GAP - wl / 2), int(ax1 + GAP + wr / 2)
    # labels under the values: each fits its own half
    for k, (side, cx, col, half) in enumerate(((sp["left"], cxl, GREY, ax0 - 80), (sp["right"], cxr, GOLD, W - 80 - ax1))):
        tt = t - 0.4 - k * 0.9
        a = ease(tt / 0.6); dy = int(60 * (1 - a))
        try:
            num = float(str(side[0]).replace(",", "")); val = fmt(num * ease(tt / 1.4)) if k == 1 else side[0]
            if k == 1 and "," not in str(side[0]) and ease(tt / 1.4) >= 0.999: val = side[0]
        except ValueError: val = side[0]
        text(d, (cx, 600 + dy), str(val), f, col, "mm", a)
        lab = side[1].upper(); lf = fit(d, lab, "800", 40, min(2 * min(cx - 70, W - 70 - cx), half + 40))
        text(d, (cx, 790 + dy), lab, lf, WHITE if k else GREY, "mm", a)
    aa = ease((t - 1.0) / 0.5)
    if aa > 0:   # arrow
        x0, x1 = ax0, ax0 + int((AW - 44) * aa)
        d.rectangle((x0, 590, x1, 602), fill=RED + (255,))
        if aa > 0.95: d.polygon([(x1, 566), (x1 + 44, 596), (x1, 626)], fill=RED + (255,))
    if sp.get("note"): text(d, (W // 2, 870), sp["note"], fit(d, sp["note"], "400", 34, W - 300), GREY, "mm", ease((t - 2.2) / 0.6))
    return im


def fr_bars(sp, t):
    im = background(t); d = ImageDraw.Draw(im)
    rows = sp["rows"][:8]; n = len(rows)
    text(d, (150, 340), sp.get("title", "").upper(), fit(d, sp.get("title", "").upper(), "800", 46, 1000 if sp.get("legend", True) else W - 300), WHITE, "lm", ease(t / 0.5))
    if sp.get("legend", True):
        lx = 1180; a = ease((t - 0.3) / 0.5)
        d.rectangle((lx, 328, lx + 26, 354), fill=DIM + (int(255 * a),)); text(d, (lx + 38, 341), sp.get("before_label", "TODAY"), F("600", 28), GREY, "lm", a)
        d.rectangle((lx + 220, 328, lx + 246, 354), fill=GOLD + (int(255 * a),)); text(d, (lx + 258, 341), sp.get("after_label", "AFTER"), F("600", 28), GREY, "lm", a)
    top, bot = 400, 830; rh = (bot - top) / n; bh = min(40, rh * 0.62)
    mx = max(r[2] for r in rows); x0, xmax = 560, 1640; sc = (xmax - x0) / mx
    for i, (name, b, a_) in enumerate(rows):
        y = top + i * rh + rh / 2; tt = t - 0.35 - i * 0.12
        al = ease(tt / 0.4)
        text(d, (x0 - 24, y), name, fit(d, name, "600", int(min(36, rh * 0.5)), x0 - 24 - 90), WHITE, "rm", al)
        wb = b * sc * ease(tt / 0.7); wa = (b + (a_ - b) * ease((tt - 0.8) / 1.1)) * sc
        if wa > 0: d.rounded_rectangle((x0, y - bh / 2, x0 + max(wa, 2), y + bh / 2), 6, fill=GOLD + (int(255 * al),))
        if wb > 0: d.rounded_rectangle((x0, y - bh / 2, x0 + max(wb, 2), y + bh / 2), 6, fill=DIM + (int(255 * al),))
        cur = b + (a_ - b) * ease((tt - 0.8) / 1.1)
        if tt > 0.3:
            lab = f"{fmt(b)}  ›  {fmt(cur)}" if tt > 0.8 else fmt(b * ease(tt / 0.7))
            text(d, (x0 + max(wa, wb) + 18, y), lab, F("800", int(min(34, rh * 0.48))), GOLD2 if tt > 0.8 else GREY, "lm", al)
    if sp.get("note"): text(d, (150, 868), sp["note"], fit(d, sp["note"], "400", 30, W - 300), GREY, "lm", ease((t - 2.4) / 0.6))
    return im


def fr_ring(sp, t):
    im = background(t); d = ImageDraw.Draw(im)
    if sp.get("kicker"): kicker(d, sp["kicker"], t)
    cx, cy, R = 640, 585, 230
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(50, 70, 120, 255), width=44)
    u = ease((t - 0.3) / 2.0); v = float(sp["value"]) * u
    if v > 0: d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * v / 100, fill=GOLD + (255,), width=44)
    text(d, (cx, cy), f"{fmt(v)}{sp.get('suffix', '%')}", F("bebas", 170), GOLD, "mm", min(1, t / 0.3))
    a = ease((t - 0.8) / 0.6)
    lines = wrap(d, sp.get("label", "").upper(), F("800", 62), 820)
    for j, l in enumerate(lines): text(d, (1000, 480 + j * 76 + int(30 * (1 - a))), l, F("800", 62), WHITE, "lm", a)
    if sp.get("sub"):
        for j, l in enumerate(wrap(d, sp["sub"], F("400", 38), 800)):
            text(d, (1000, 500 + len(lines) * 76 + 20 + j * 50), l, F("400", 38), GREY, "lm", ease((t - 1.3) / 0.6))
    return im


_PH = {}


def _photo(src, size):
    if not src: return None
    if (src, size) in _PH: return _PH[(src, size)]
    p = src
    if src.startswith("http"):
        p = os.path.join("/tmp", "fxph_" + hashlib.md5(src.encode()).hexdigest()[:10] + ".jpg")
        if not os.path.exists(p): subprocess.run(["curl", "-sSfL", "-m", "60", "-A", "Mozilla/5.0", "-o", p, src])
    try:
        im = Image.open(p).convert("RGB")
    except Exception:
        _PH[(src, size)] = None; return None
    s = max(size / im.width, size / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    fx, fy = sp_focus = (0.5, 0.35)
    x0 = int((im.width - size) * fx); y0 = int((im.height - size) * fy)
    im = im.crop((x0, y0, x0 + size, y0 + size))
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse((0, 0, size - 1, size - 1), fill=255)
    out = Image.new("RGBA", (size, size)); out.paste(im, (0, 0), m)
    _PH[(src, size)] = out; return out


def fr_quote(sp, t):
    im = background(t); d = ImageDraw.Draw(im)
    ph = _photo(sp.get("photo"), 300)
    tx = 640 if ph else 220
    if ph:
        a = ease((t - 0.1) / 0.6); r = 160
        d.ellipse((330 - r - 6, 560 - r - 6, 330 + r + 6, 560 + r + 6), outline=GOLD + (int(255 * a),), width=6)
        p2 = ph.copy(); p2.putalpha(p2.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(p2, (330 - 150, 560 - 150))
    text(d, (tx - 20, 300), "“", F("bebas", 260), RED, "la", ease(t / 0.4))
    f = F("600", 54); lines = wrap(d, sp["text"], f, W - tx - 180)
    nw = sum(len(l.split()) for l in lines); shown = int(nw * ease((t - 0.3) / max(1.2, nw * 0.12)) + 0.999)
    y = 430 if len(lines) < 4 else 400; c = 0
    for l in lines:
        ws = l.split(); k = max(0, min(len(ws), shown - c)); c += len(ws)
        text(d, (tx, y), " ".join(ws[:k]), f, WHITE, "la"); y += 72
    a = ease((t - 0.6 - nw * 0.1) / 0.5)
    d.rectangle((tx, y + 26, tx + int(90 * a), y + 32), fill=GOLD + (255,))
    text(d, (tx, y + 52), sp.get("name", "").upper(), F("800", 44), GOLD, "la", a)
    if sp.get("role"): text(d, (tx, y + 108), sp["role"], F("400", 36), GREY, "la", a)
    return im


def fr_timeline(sp, t):
    im = background(t); d = ImageDraw.Draw(im)
    text(d, (150, 318), sp.get("title", "").upper(), F("800", 46), WHITE, "lm", ease(t / 0.5))
    items = sp["items"][:6]; n = len(items); act = int(sp.get("active", n)) - 1
    x0, x1, y = 230, 1690, 640; step = (x1 - x0) / max(1, n - 1)
    lw = (x1 - x0) * ease((t - 0.3) / (0.4 + 0.35 * n))
    d.rectangle((x0, y - 4, x1, y + 4), fill=(50, 70, 120, 255)); d.rectangle((x0, y - 4, x0 + lw, y + 4), fill=GOLD + (255,))
    for i, (when, what) in enumerate(items):
        x = x0 + i * step; tt = t - 0.4 - i * 0.35; a = ease(tt / 0.4)
        if a <= 0: continue
        r = 22 if i == act else 15; col = RED if i == act else GOLD
        if i == act and tt > 0.4: rr = r + 10 + 6 * math.sin(t * 5); d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=RED + (160,), width=3)
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(255 * a),))
        up = i % 2 == 0; yy = y - 70 if up else y + 70
        text(d, (x, yy), when.upper(), F("bebas", 58), GOLD2 if i != act else RED, "mb" if up else "mt", a)
        f = F("600", 30); ls = wrap(d, what, f, step * 0.95 if n > 3 else 420)
        # measured (7 Dec 2026): a label centred on the first/last dot may not leave the frame – shift it inwards
        lw_ = max([d.textlength(l, font=f) for l in ls[:3]] + [0]); xl = min(max(x, 80 + lw_ / 2), W - 80 - lw_ / 2)
        for j, l in enumerate(ls[:3]):
            text(d, (xl, (yy - 66 - (len(ls[:3]) - 1 - j) * 38) if up else (yy + 70 + j * 38)), l, f, WHITE, "mb" if up else "mt", a)
    return im


def fr_title(sp, t):
    im = background(t); d = ImageDraw.Draw(im)
    a = ease((t - 0.1) / 0.5)
    text(d, (W // 2, 440), sp.get("kicker", "").upper(), F("800", 40), RED, "mm", a)
    f = F("bebas", 150); lines = wrap(d, sp["text"].upper(), f, 1500)
    for j, l in enumerate(lines):
        aa = ease((t - 0.35 - j * 0.15) / 0.6)
        text(d, (W // 2, 560 + j * 140 + int(40 * (1 - aa))), l, f, WHITE, "mm", aa)
    lw = int(300 * ease((t - 0.8) / 0.6)); d.rectangle((W // 2 - lw, 520 + len(lines) * 140, W // 2 + lw, 526 + len(lines) * 140), fill=GOLD + (255,))
    return im


TYPES = {"number": fr_number, "versus": fr_versus, "bars": fr_bars, "ring": fr_ring, "quote": fr_quote, "timeline": fr_timeline, "title": fr_title}


# Vijay, 7 Dec 2026 ("the text lines … banner or the slides inside the story are also overlapping. Why didn't you do a QC?"):
# in a Special the spoken-line caption sits above the programme band (bottom of caption at H-128), and the graphics' own
# bottom lines (sub-labels at y 850, notes at y 868–885) ran under it. Every graphic is now drawn LIFT px higher, so its
# lowest text ends at ~y 785 – clear of a two-line caption (top ≥ ~800) – and its top (kicker ~y 218) stays clear of the
# bug / act label (y 50–96). The rows freed at the bottom get the plain background (under the chrome's dark gradient).
LIFT = 100


def frame(spec, t):
    im = TYPES[spec["type"]](spec, t)
    if not LIFT: return im
    out = background(t)
    out.paste(im.crop((0, LIFT, W, H)), (0, 0))
    return out


def render(spec, out_mp4, seconds=None, fps=FPS, scale=1.0):
    """Render one graphic to MP4. The animation runs ~2–4 s, then the finished graphic holds with live background
    motion, so the clip covers a long line without looping."""
    seconds = float(seconds or spec.get("seconds", 14))
    ow, oh = int(W * scale) // 2 * 2, int(H * scale) // 2 * 2
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ow}x{oh}", "-r", str(fps),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out_mp4 + ".part.mp4"],
                         stdin=subprocess.PIPE)
    for i in range(int(seconds * fps)):
        fr = frame(spec, i / fps).convert("RGB")
        if scale != 1.0: fr = fr.resize((ow, oh), Image.BILINEAR)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    os.replace(out_mp4 + ".part.mp4", out_mp4)
    return out_mp4


def still(spec, t, out_png):
    frame(spec, t).convert("RGB").save(out_png); return out_png


if __name__ == "__main__" and sys.argv[1] == "demo":
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    demos = [
        {"type": "number", "kicker": "Lok Sabha", "value": 815, "from": 543, "label": "seats after delimitation", "sub": "every state +50%, ceiling 850"},
        {"type": "versus", "title": "Women in the Lok Sabha", "left": ["74", "WOMEN MPs TODAY"], "right": ["272", "SEATS RESERVED"], "note": "one-third of about 815 seats"},
        {"type": "bars", "title": "Your state's Lok Sabha seats", "rows": [["Uttar Pradesh", 80, 120], ["Maharashtra", 48, 72], ["West Bengal", 42, 63], ["Bihar", 40, 60], ["Tamil Nadu", 39, 59], ["Karnataka", 28, 42], ["Kerala", 20, 30]], "note": "Government projection; final numbers set by the Delimitation Commission"},
        {"type": "ring", "kicker": "Women's reservation", "value": 33, "label": "of all seats for women", "sub": "about 272 of 815 Lok Sabha seats"},
        {"type": "quote", "text": "No state needs to have any apprehension that its number of seats would be reduced in any way.", "name": "Amit Shah", "role": "Union Home Minister, Lok Sabha, 1 December"},
        {"type": "timeline", "title": "The road to 2029", "items": [["17 Apr", "First bill fails, 298–230"], ["1 Dec", "Lok Sabha passes, 363–166"], ["3 Dec", "Rajya Sabha passes, 177–65"], ["7 Dec", "States begin to ratify"], ["Next", "14 of 28 states, then the President"], ["2029", "Target: first election with women's quota"]], "active": 4},
        {"type": "title", "kicker": "Act two", "text": "The fear in the South"},
    ]
    sheet = Image.new("RGB", (W // 2 * 2, H // 2 * 4), (0, 0, 0))
    for k, sp in enumerate(demos):
        im = frame(sp, 6.0).convert("RGB"); im.save(os.path.join(out, f"{k}_{sp['type']}.png"))
        sheet.paste(im.resize((W // 2, H // 2)), ((k % 2) * W // 2, (k // 2) * H // 2))
    sheet.save(os.path.join(out, "sheet.jpg"), quality=85)
    if len(sys.argv) > 3: render(demos[int(sys.argv[3])], os.path.join(out, "clip.mp4"), seconds=5)
    print("ok", out)


# ---------- programme package (used by make_bulletin.py when VN_SPECIAL_LOOK is on) ----------
_BUGS = {}


def _bug(h=70):
    if h not in _BUGS:
        try:
            import brand; _BUGS[h] = brand.bug(h)
        except Exception:
            im = Image.new("RGBA", (int(h * 2.2), h), RED + (255,)); ImageDraw.Draw(im).text((h * 1.1, h / 2), "VNN", font=F("bebas", int(h * 0.8)), fill=WHITE, anchor="mm"); _BUGS[h] = im
    return _BUGS[h]


def _cover(im, w=W, h=H, z=1.0):
    s = max(w / im.width, h / im.height) * z
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    return im


def launch_stills(paths, n=6):
    """Up to n official pictures of the Special, cover-fitted at 112 % (room for a slow push-in), darkened a little."""
    out = []
    for p in paths:
        if len(out) >= n: break
        try:
            im = Image.open(p).convert("RGB")
            if im.width < 400: continue
            im = _cover(im, W, H, 1.12)
            out.append(im)
        except Exception:
            continue
    return out


def prog_open(lt, title, hit=8.06, length=10.2, stills=None):
    """Programme open – a LAUNCH (Vijay, 9 Dec 2026: "the special segments starts abruptly without a launch kind of openning
    of the story and then start"). With the Special's own official pictures (stills) the full 10.2 s of the intro music
    plays: dark open + light sweep, VNN bug flash on the first hit (1.2 s), a fast cinematic montage of the Special's
    pictures (slow push-in, letterbox bars, flash cuts) with three kinetic lines, then the gold 'VNN SPECIAL' slam on the
    final hit (8.06 s) and the title reveal over the footage. Without stills: the old short open."""
    if not stills:
        return _prog_open_plain(lt, title, hit, length)
    im = Image.new("RGBA", (W, H), (4, 8, 20, 255)); d = ImageDraw.Draw(im)
    HIT1 = 1.2
    n = len(stills); m0, m1 = HIT1, length            # montage runs from the first hit to the end (behind the slam)
    if lt >= m0:
        seg = (m1 - m0) / n
        k = min(n - 1, int((lt - m0) / seg)); u = (lt - m0 - k * seg) / seg
        st = stills[k]; z = 1.0 + 0.08 * u               # slow push-in: crop shrinks from the 112 % still
        cw, ch = int(st.width / (1.12 * z) * 1.0), int(st.height / (1.12 * z) * 1.0)
        cw, ch = max(W, min(st.width, int(W * 1.12 / z))), max(H, min(st.height, int(H * 1.12 / z)))
        x0 = (st.width - cw) // 2 + int((st.width - cw) * 0.15 * (1 if k % 2 else -1) * (u - 0.5))
        y0 = (st.height - ch) // 2
        fr = st.crop((max(0, x0), y0, max(0, x0) + cw, y0 + ch)).resize((W, H), Image.BILINEAR).convert("RGBA")
        dim = 120 if lt < hit else 165
        fr.alpha_composite(Image.new("RGBA", (W, H), (4, 8, 20, dim)))
        im = fr; d = ImageDraw.Draw(im)
        if u < 0.12:   # flash cut
            im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(110 * (1 - u / 0.12)))))
    # light sweep over the dark open, and streaks throughout
    a0 = ease(lt / 0.6)
    for kk in range(8):
        y = 200 + kk * 90; x = (lt * (1500 + kk * 110) + kk * 300) % (W + 900) - 600
        d.rectangle((x, y, x + 260 + 24 * kk, y + 2), fill=(255, 255, 255, int(45 * a0)))
    # letterbox bars (cinema)
    bh = int(96 * ease(lt / 0.8))
    d.rectangle((0, 0, W, bh), fill=(0, 0, 0, 255)); d.rectangle((0, H - bh, W, H), fill=(0, 0, 0, 255))
    # VNN bug on the first hit
    if lt >= HIT1 - 0.05:
        s_ = lt - HIT1; a = ease(s_ / 0.3) * (1 - ease((s_ - 1.6) / 0.4))
        if a > 0:
            b = _bug(96); bb = b.copy(); bb.putalpha(bb.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(bb, (W // 2 - b.width // 2, 470))
            if s_ < 0.25: im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(160 * (1 - s_ / 0.25)))))
    # kinetic lines during the montage (lower left, one at a time)
    lines = ["ONE STORY", "ALL THE FACTS", "THE PEOPLE WHO MATTER"]
    if HIT1 + 1.8 <= lt < hit - 0.15:
        span = (hit - 0.15 - HIT1 - 1.8) / len(lines); q = int((lt - HIT1 - 1.8) / span); q = min(q, len(lines) - 1)
        v = (lt - HIT1 - 1.8 - q * span) / span
        al = ease(v / 0.2) * (1 - ease((v - 0.85) / 0.15))
        f = F("bebas", 120); x = 150 + int(60 * (1 - ease(v / 0.25)))
        text(d, (x + 4, H - 250 + 4), lines[q], f, (0, 0, 0), "lm", al * 0.6)
        text(d, (x, H - 250), lines[q], f, GOLD if q == 1 else WHITE, "lm", al)
        d.rectangle((150, H - 180, 150 + int(220 * ease(v / 0.3)), H - 174), fill=RED + (int(255 * al),))
    # the slam on the final hit + title reveal
    s_ = lt - hit
    if s_ >= 0:
        sc = 1.0 if s_ >= 0.25 else 1.6 - 0.6 * ease(s_ / 0.25)
        f = F("bebas", int(230 * sc)); text(d, (W // 2, 470), "VNN SPECIAL", f, GOLD, "mm", min(1, s_ / 0.12))
        if s_ < 0.3: im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(170 * (1 - s_ / 0.3)))))
        if s_ > 0.35:
            c = ease((s_ - 0.35) / 0.6); lw = int(520 * c); d.rectangle((W // 2 - lw, 600, W // 2 + lw, 605), fill=RED + (255,))
            for j, l in enumerate(wrap(d, title.upper(), F("800", 54), 1500)[:2]):
                text(d, (W // 2, 670 + j * 68), l, F("800", 54), WHITE, "mm", c)
    if lt > length - 0.3: im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * min(1, (lt - length + 0.3) / 0.3)))))
    return im


def _prog_open_plain(lt, title, hit=8.06, length=10.2):
    """Programme open. The first ~6 s are cut by the cold open (VN_OPEN_CUT), so the build starts at 5.6 s and the
    'VNN SPECIAL' slam lands on the intro music's final hit."""
    im = background(lt); d = ImageDraw.Draw(im)
    u = lt - 5.6
    if u > 0:
        a = ease(u / 0.5)
        for k in range(10):   # light streaks
            y = 180 + k * 74; x = (u * (1400 + k * 90) + k * 260) % (W + 900) - 600
            d.rectangle((x, y, x + 300 + 20 * k, y + 2), fill=(255, 255, 255, int(40 * a)))
        b = _bug(110); bb = b.copy(); bb.putalpha(bb.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(bb, (W // 2 - b.width // 2, 250))
        s_ = lt - hit
        sc = 1.0 if s_ >= 0.25 else (1.6 - 0.6 * ease(max(0, s_) / 0.25) if s_ >= 0 else 0)
        if s_ >= 0:
            f = F("bebas", int(230 * sc)); text(d, (W // 2, 560), "VNN SPECIAL", f, GOLD, "mm", min(1, s_ / 0.12))
            if s_ < 0.3: im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - s_ / 0.3)))))
        else:
            text(d, (W // 2, 560), "ONE STORY. ALL THE FACTS.", F("800", 46), WHITE, "mm", ease(u / 0.6) * (1 - ease((u - 1.9) / 0.3)))
        if s_ > 0.35:
            c = ease((s_ - 0.35) / 0.6); lw = int(520 * c); d.rectangle((W // 2 - lw, 690, W // 2 + lw, 695), fill=RED + (255,))
            for j, l in enumerate(wrap(d, title.upper(), F("800", 50), 1500)[:2]):
                text(d, (W // 2, 760 + j * 64), l, F("800", 50), WHITE, "mm", c)
    if lt > length - 0.35: im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * min(1, (lt - length + 0.35) / 0.35)))))
    return im


def list_backdrop(still):
    """Blurred, darkened copy of one of the Special's pictures for the promise card (9 Dec 2026)."""
    from PIL import ImageFilter
    if still is None: return None
    b = still.filter(ImageFilter.GaussianBlur(18)).convert("RGBA")
    b.alpha_composite(Image.new("RGBA", b.size, (4, 10, 28, 135)))
    g = Image.linear_gradient("L").rotate(90).resize(b.size)          # darker on the left where the text sits
    b.alpha_composite(Image.merge("RGBA", [Image.new("L", b.size, 4), Image.new("L", b.size, 10), Image.new("L", b.size, 28), g.point(lambda v: int(v * 0.55))]))
    return b


def prog_list(lt, items, title="", backdrop=None):
    """'In this VNN Special' – the three promises, under the spoken hook (over a moving blurred picture when given)."""
    if backdrop is not None:
        z = 1.0 + 0.04 * min(1, lt / 12); cw, ch = int(backdrop.width / (1.12 * z) * 1.12 / 1.12), 0
        cw, ch = min(backdrop.width, int(W * 1.12 / z)), min(backdrop.height, int(H * 1.12 / z))
        x0 = (backdrop.width - cw) // 2; y0 = (backdrop.height - ch) // 2
        im = backdrop.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
        if lt < 0.4: im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * (1 - lt / 0.4)))))
    else:
        im = background(lt + 20)
    d = ImageDraw.Draw(im)
    kicker(d, "In this VNN Special", lt, 150, 250)
    items = list(items[:7]); many = len(items) > 3     # Vijay, 30 Dec 2026: 6-7 pointers, not 3
    if title:
        tf = F("bebas", 64 if many else 96)
        for j, l in enumerate(wrap(d, title, tf, 1600)[:1 if many else 2]):
            text(d, (150, (330 if many else 380) + j * 96), l, tf, WHITE, "lm", ease((lt - 0.3) / 0.6))
    y0 = (430 if many else 600) if title else 420
    step, fs, nf = (86, 40, 62) if many else (110, 46, 84)
    dly = 0.55 if many else 0.9
    for j, it in enumerate(items):
        a = ease((lt - 1.2 - j * dly) / 0.5); y = y0 + j * step
        if a <= 0: continue
        text(d, (150 + int(40 * (1 - a)), y), f"{j + 1:02d}", F("bebas", nf), GOLD, "lm", a)
        text(d, (270 + int(40 * (1 - a)), y), it, F("600", fs), WHITE, "lm", a)
        d.rectangle((270, y + (32 if many else 38), 270 + int(80 * a), y + (34 if many else 41)), fill=RED + (255,))
    return im


def prog_card(lt, ln, kicker_txt, headline, sub=""):
    """Chapter card between acts: cinematic title with a gold wipe in and out."""
    im = background(lt + 40); d = ImageDraw.Draw(im)
    a = ease((lt - 0.15) / 0.45)
    f = F("bebas", 140); lines = wrap(d, headline.upper(), f, 1600)[:3]
    y0 = 540 - (len(lines) - 1) * 66
    text(d, (W // 2, y0 - 125), kicker_txt.upper(), F("800", 42), RED, "mm", a)   # above the first title line (2-line titles overlapped, 6 Dec)
    for j, l in enumerate(lines):
        aa = ease((lt - 0.3 - j * 0.12) / 0.55)
        text(d, (W // 2, y0 + j * 132 + int(36 * (1 - aa))), l, f, WHITE, "mm", aa)
    yl = y0 + len(lines) * 132 - 40
    lw = int(320 * ease((lt - 0.7) / 0.5)); d.rectangle((W // 2 - lw, yl, W // 2 + lw, yl + 6), fill=GOLD + (255,))
    if sub: text(d, (W // 2, yl + 60), sub, F("400", 34), GREY, "mm", ease((lt - 1.0) / 0.5))
    if lt < 0.35:   # gold wipe in
        x = int(W * ease(lt / 0.35))
        if x < W: d.rectangle((x, 0, W, H), fill=(3, 7, 20, 255))
        d.rectangle((max(0, x - 40), 0, x, H), fill=GOLD + (255,))
    if lt > ln - 0.3:
        k = ease((lt - ln + 0.3) / 0.3); im.alpha_composite(Image.new("RGBA", (W, H), (3, 7, 20, int(255 * k))))
    return im


_STRAP = {}


def speaker_strap(name, role, a):
    """Name strap for a person speaking in an official clip (bottom-left, above the programme band)."""
    key = (name, role)
    if key not in _STRAP:
        fn, fr_ = F("800", 46), F("400", 30)
        w = int(max(fn.getlength(name.upper()), fr_.getlength(role)) + 90); h = 128
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w, h), fill=(6, 12, 32, 215)); d.rectangle((0, 0, 10, h), fill=GOLD + (255,)); d.rectangle((10, h - 4, w, h), fill=RED + (255,))
        d.text((40, 44), name.upper(), font=fn, fill=WHITE, anchor="lm"); d.text((40, 94), role, font=fr_, fill=GREY, anchor="lm")
        _STRAP[key] = im
    im = _STRAP[key]
    if a >= 1: return im
    w = max(1, int(im.width * ease(a))); out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.paste(im.crop((0, 0, w, im.height)), (0, 0))
    return out


def band_act(kick, title, maxw):
    """Vijay, 8 Dec 2026: "the label on the top left says 'VNN special…' should be removed … arrange or summarise both labels
    in one, that the bottom left label" – the act now rides in the bottom-left programme band after the Special's title:
    gold divider, gold KICKER, white act title (cut with … to fit maxw). Transparent, 38 px high, drawn at the band's row."""
    f1, f2 = F("800", 24), F("600", 24)
    k = kick.upper(); wk = int(f1.getlength(k)); t = title
    while t and 30 + wk + 14 + f2.getlength(t) > maxw:
        t = t[:-2].rstrip() + "…" if len(t) > 2 else ""
    w = int(30 + wk + 14 + (f2.getlength(t) if t else 0)) + 2
    im = Image.new("RGBA", (max(w, 1), 38), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 4, 38), fill=GOLD + (255,))
    d.text((24, 19), k, font=f1, fill=GOLD + (255,), anchor="lm")
    if t: d.text((24 + wk + 14, 19), t, font=f2, fill=(235, 238, 246, 255), anchor="lm")
    return im


def act_label(kick, title):
    """Small persistent act label top-left (next to the bug), replaces the news section chip in a Special."""
    f1, f2 = F("800", 24), F("600", 26)
    w1 = int(f1.getlength(kick.upper())) + 28; w2 = int(f2.getlength(title)) + 32
    im = Image.new("RGBA", (w1 + w2, 46), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w1, 46), fill=RED + (255,)); d.text((w1 // 2, 23), kick.upper(), font=f1, fill=WHITE, anchor="mm")
    d.rectangle((w1, 0, w1 + w2, 46), fill=(6, 12, 32, 200)); d.text((w1 + 16, 23), title, font=f2, fill=WHITE, anchor="lm")
    return im
