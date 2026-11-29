"""Vijay News English — 'Fully AI News Channel' promo renderer.
Usage: python3 render.py <clip_id> <landscape|portrait> [--frames t1,t2,...]
"""
import sys, os, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 25
BG = (6, 10, 26)
CYAN = (34, 211, 238)
SAFFRON = (245, 158, 11)
WHITE = (245, 247, 250)
MUTED = (148, 163, 184)
RED = (220, 38, 38)
GOLD = (212, 175, 55)
TEXT_BG = (10, 18, 38)

F_DISPLAY = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
F_BODY = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
F_MED = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

_fc = {}
def font(path, size):
    k = (path, int(size))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, int(size))
    return _fc[k]

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3

def ramp(t, start, dur):
    return ease((t - start) / dur)

# ---------------------------------------------------------------- layout ctx
class Ctx:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.s = min(W, H) / 1080
        self.portrait = H > W
        self.bg = self.make_bg()

    def make_bg(self):
        W, H = self.W, self.H
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        cx, cy = W * 0.5, H * 0.42
        d = np.sqrt(((x - cx) / W) ** 2 + ((y - cy) / H) ** 2)
        glow = np.clip(1 - d * 1.6, 0, 1) ** 2
        img = np.zeros((H, W, 3), np.float32)
        base = np.array(BG, np.float32)
        tint = np.array([16, 40, 72], np.float32)
        img[:] = base
        img += glow[..., None] * tint
        # vignette
        v = np.clip(1 - d * 0.9, 0.55, 1)
        img *= v[..., None]
        return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

def rgba(c, a):
    return (c[0], c[1], c[2], int(255 * clamp(a)))

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def text_c(d, ctx, text, f, cy, color, a, dy=0, tracking=0):
    """centered single line; tracking in px"""
    if tracking:
        w = sum(f.getlength(ch) for ch in text) + tracking * (len(text) - 1)
        x = (ctx.W - w) / 2
        for ch in text:
            d.text((x, cy + dy), ch, font=f, fill=rgba(color, a), anchor="lm")
            x += f.getlength(ch) + tracking
        return w
    d.text((ctx.W / 2, cy + dy), text, font=f, fill=rgba(color, a), anchor="mm")
    return f.getlength(text)

def headline(d, ctx, text, cy, t, start, size=112, color=WHITE, a=1.0, maxw=None,
             highlight=(), hl_color=CYAN, line_gap=1.12, stagger=0.07):
    """word-by-word rise reveal, centered block around cy. returns block height"""
    s = ctx.s
    f = font(F_DISPLAY, size * s)
    maxw = maxw or ctx.W * (0.86 if ctx.portrait else 0.78)
    lines = wrap(text, f, maxw)
    lh = size * s * line_gap
    top = cy - lh * (len(lines) - 1) / 2
    wi = 0
    space = f.getlength(" ")
    for li, line in enumerate(lines):
        words = line.split()
        total = f.getlength(line)
        x = (ctx.W - total) / 2
        y = top + li * lh
        for w in words:
            p = ramp(t, start + wi * stagger, 0.45)
            col = hl_color if w.strip(".,—").lower() in highlight else color
            d.text((x, y + (1 - p) * 36 * s), w, font=f, fill=rgba(col, a * p), anchor="lm")
            x += f.getlength(w) + space
            wi += 1
    return lh * len(lines)

def kicker(d, ctx, text, cy, t, start, a=1.0, color=CYAN):
    s = ctx.s
    p = ramp(t, start, 0.5)
    f = font(F_MONO, 30 * s)
    w = text_c(d, ctx, text, f, cy, color, a * p, tracking=6 * s)
    # little bars either side
    bw = 46 * s * p
    y = cy
    x0 = (ctx.W - w) / 2 - 24 * s
    x1 = (ctx.W + w) / 2 + 24 * s
    d.line([(x0 - bw, y), (x0, y)], fill=rgba(color, a * p * 0.8), width=max(2, int(3 * s)))
    d.line([(x1, y), (x1 + bw, y)], fill=rgba(color, a * p * 0.8), width=max(2, int(3 * s)))

# ---------------------------------------------------------------- chrome
TICKER = ("INDIA & THE WORLD   •   NO TRP RACE   •   NO AGENDA   •   CHECKED IN 2+ SOURCES   •   "
          "WRITTEN IN OUR OWN WORDS   •   FULLY AI-PRODUCED   •   LIVE 24x7   •   ")

def chrome(d, ctx, T, a):
    """persistent grid, bug and ticker. T = global time"""
    s, W, H = ctx.s, ctx.W, ctx.H
    # moving grid
    step = 90 * s
    off = (T * 18 * s) % step
    ga = 0.045
    x = -step + off
    while x < W:
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, int(255 * ga)), width=1)
        x += step
    y = -step + off * 0.5
    while y < H:
        d.line([(0, y), (W, y)], fill=(255, 255, 255, int(255 * ga)), width=1)
        y += step
    # scan line
    sy = (T * 0.12 % 1.0) * H
    for i in range(6):
        d.line([(0, sy - i * 3 * s), (W, sy - i * 3 * s)], fill=rgba(CYAN, 0.05 * (1 - i / 6)), width=max(1, int(2 * s)))
    if a <= 0:
        return
    # top-left corner logo (top-right stays clear): VIJAY NEWS, gold ENGLISH tag, LIVE 24x7 pill
    m = 52 * s
    d.text((m, m), "VIJAY NEWS", font=font(F_DISPLAY, 34 * s), fill=rgba(WHITE, a), anchor="lt")
    wv = font(F_DISPLAY, 34 * s).getlength("VIJAY NEWS")
    fe = font(F_BODY, 16 * s)
    ey = m + 50 * s
    tr = 5 * s
    ew = sum(fe.getlength(c) for c in "ENGLISH") + tr * 6
    ex = m + (wv - ew) / 2
    d.line([(m, ey), (ex - 8 * s, ey)], fill=rgba(GOLD, a * 0.8), width=1)
    d.line([(ex + ew + 8 * s, ey), (m + wv, ey)], fill=rgba(GOLD, a * 0.8), width=1)
    for c in "ENGLISH":
        d.text((ex, ey), c, font=fe, fill=rgba(GOLD, a), anchor="lm"); ex += fe.getlength(c) + tr
    pulse = 0.6 + 0.4 * math.sin(T * 5)
    py = ey + 34 * s
    pw, ph = 126 * s, 30 * s
    d.rounded_rectangle([m, py - ph / 2, m + pw, py + ph / 2], radius=int(6 * s), fill=rgba(RED, a))
    d.ellipse([m + 10 * s, py - 5 * s, m + 20 * s, py + 5 * s], fill=rgba(WHITE, a * pulse))
    d.text((m + 28 * s, py), "LIVE 24x7", font=font(F_BODY, 18 * s), fill=rgba(WHITE, a), anchor="lm")
    # ticker
    th = 64 * s
    ty = H - th - (40 * s if ctx.portrait else 0)
    d.rectangle([0, ty, W, ty + th], fill=(4, 7, 18, int(235 * a)))
    d.line([(0, ty), (W, ty)], fill=rgba(CYAN, a * 0.6), width=max(1, int(2 * s)))
    ft = font(F_MONO, 26 * s)
    tw = ft.getlength(TICKER)
    lab_w = 250 * s
    xo = lab_w + 30 * s - (T * 140 * s) % tw
    while xo < W:
        d.text((xo, ty + th / 2), TICKER, font=ft, fill=rgba(WHITE, a * 0.85), anchor="lm")
        xo += tw
    d.rectangle([0, ty, lab_w, ty + th], fill=rgba(SAFFRON, a))
    d.text((lab_w / 2, ty + th / 2), "FACTS FIRST", font=font(F_BODY, 26 * s), fill=rgba(BG, a), anchor="mm")

# ---------------------------------------------------------------- scenes
def sc_strike(d, ctx, t, dur, a, p):
    s = ctx.s
    words = p["words"]
    size = 150 if not ctx.portrait else 140
    f = font(F_DISPLAY, size * s)
    lh = size * s * 1.15
    cy0 = ctx.H * 0.44 - lh * (len(words) - 1) / 2
    for i, w in enumerate(words):
        ap = ramp(t, 0.15 + i * 0.55, 0.4)
        sp = ramp(t, p["strike_at"] + i * 0.25, 0.35)
        y = cy0 + i * lh
        dim = 1 - 0.6 * sp
        d.text((ctx.W / 2, y + (1 - ap) * 40 * s), w, font=f, fill=rgba(WHITE, a * ap * dim), anchor="mm")
        if sp > 0:
            tw = f.getlength(w)
            x0 = (ctx.W - tw) / 2 - 20 * s
            d.line([(x0, y + 14 * s), (x0 + (tw + 40 * s) * sp, y + 14 * s)], fill=rgba(SAFFRON, a), width=int(14 * s))
    if "kicker" in p:
        kicker(d, ctx, p["kicker"], ctx.H * (0.2 if ctx.portrait else 0.16), t, 0.0, a, color=MUTED)

def sc_head(d, ctx, t, dur, a, p):
    cy = ctx.H * p.get("y", 0.46)
    size = p.get("size", 112)
    if ctx.portrait:
        size = p.get("psize", size * 0.95)
    hh = headline(d, ctx, p["text"], cy, t, p.get("start", 0.35), size=size, a=a,
                  highlight=p.get("hl", ()), hl_color=p.get("hl_color", CYAN))
    if "kicker" in p:
        kicker(d, ctx, p["kicker"], cy - hh / 2 - 80 * ctx.s, t, 0.05, a)
    if "sub" in p:
        f = font(F_MED, 44 * ctx.s)
        sp = ramp(t, p.get("sub_at", 1.4), 0.6)
        lines = wrap(p["sub"], f, ctx.W * 0.8)
        for i, ln in enumerate(lines):
            text_c(d, ctx, ln, f, cy + hh / 2 + 60 * ctx.s + i * 58 * ctx.s, MUTED, a * sp, dy=(1 - sp) * 20 * ctx.s)

def sc_pillars(d, ctx, t, dur, a, p):
    s = ctx.s
    items = p["items"]
    kicker(d, ctx, p["kicker"], ctx.H * (0.22 if ctx.portrait else 0.24), t, 0.0, a)
    n = len(items)
    if ctx.portrait:
        cw, ch = ctx.W * 0.8, 210 * s
        gap = 40 * s
        y0 = ctx.H * 0.47 - (n * ch + (n - 1) * gap) / 2 + ch / 2
        boxes = [(ctx.W / 2, y0 + i * (ch + gap)) for i in range(n)]
    else:
        cw, ch = 470 * s, 300 * s
        gap = 50 * s
        x0 = ctx.W / 2 - (n * cw + (n - 1) * gap) / 2 + cw / 2
        boxes = [(x0 + i * (cw + gap), ctx.H * 0.52) for i in range(n)]
    for i, ((cx, cy), (title, sub)) in enumerate(zip(boxes, items)):
        pp = ramp(t, 0.4 + i * 0.35, 0.5)
        yo = (1 - pp) * 50 * s
        box = [cx - cw / 2, cy - ch / 2 + yo, cx + cw / 2, cy + ch / 2 + yo]
        d.rounded_rectangle(box, radius=int(22 * s), fill=(14, 24, 48, int(200 * a * pp)),
                            outline=rgba(CYAN, a * pp * 0.55), width=max(2, int(2 * s)))
        d.rectangle([box[0], box[1] + 30 * s, box[0] + 6 * s, box[3] - 30 * s], fill=rgba(SAFFRON, a * pp))
        d.text((cx, cy - 28 * s + yo), title, font=font(F_DISPLAY, 62 * s), fill=rgba(WHITE, a * pp), anchor="mm")
        d.text((cx, cy + 46 * s + yo), sub, font=font(F_MED, 32 * s), fill=rgba(MUTED, a * pp), anchor="mm")

def check(d, x, y, sz, col, p, w):
    pts = [(x - sz * 0.5, y), (x - sz * 0.15, y + sz * 0.35), (x + sz * 0.55, y - sz * 0.4)]
    if p <= 0:
        return
    if p < 0.4:
        q = p / 0.4
        d.line([pts[0], (pts[0][0] + (pts[1][0] - pts[0][0]) * q, pts[0][1] + (pts[1][1] - pts[0][1]) * q)], fill=col, width=w)
    else:
        q = (p - 0.4) / 0.6
        d.line([pts[0], pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * q, pts[1][1] + (pts[2][1] - pts[1][1]) * q)], fill=col, width=w, joint="curve")

def sc_steps(d, ctx, t, dur, a, p):
    s = ctx.s
    steps = p["steps"]
    n = len(steps)
    kicker(d, ctx, p["kicker"], ctx.H * (0.2 if ctx.portrait else 0.17), t, 0.0, a)
    rw = ctx.W * (0.84 if ctx.portrait else 0.6)
    rh = 150 * s if ctx.portrait else 140 * s
    y0 = ctx.H * 0.5 - (n - 1) * rh / 2
    x0 = (ctx.W - rw) / 2
    per = p["per"]
    for i, txt in enumerate(steps):
        st = 0.4 + i * per
        ap = ramp(t, st, 0.4)
        bp = ramp(t, st + 0.25, per * 0.7)
        cp = ramp(t, st + 0.25 + per * 0.7, 0.35)
        y = y0 + i * rh
        xo = (1 - ap) * 40 * s
        d.text((x0 + xo, y), f"0{i+1}", font=font(F_MONO, 40 * s), fill=rgba(CYAN, a * ap), anchor="lm")
        d.text((x0 + 100 * s + xo, y - 10 * s), txt, font=font(F_DISPLAY, (48 if ctx.portrait else 60) * s), fill=rgba(WHITE, a * ap * (0.6 + 0.4 * cp)), anchor="lm")
        # progress track
        by = y + 44 * s
        bx0, bx1 = x0 + 100 * s, x0 + rw - 90 * s
        d.line([(bx0, by), (bx1, by)], fill=(255, 255, 255, int(30 * a * ap)), width=max(2, int(4 * s)))
        if bp > 0:
            d.line([(bx0, by), (bx0 + (bx1 - bx0) * bp, by)], fill=rgba(CYAN if cp < 1 else SAFFRON, a), width=max(2, int(4 * s)))
        # check
        cx = x0 + rw - 30 * s
        r = 30 * s
        if cp > 0:
            d.ellipse([cx - r, y - r, cx + r, y + r], outline=rgba(SAFFRON, a * cp), width=max(2, int(4 * s)))
            check(d, cx, y, 26 * s, rgba(SAFFRON, a), cp, max(2, int(6 * s)))
        elif ap > 0:
            # spinning "processing" arc
            ang = (t * 400) % 360
            d.arc([cx - r, y - r, cx + r, y + r], ang, ang + 90, fill=rgba(CYAN, a * ap), width=max(2, int(4 * s)))

def sc_clock(d, ctx, t, dur, a, p):
    s = ctx.s
    cx, cy = ctx.W / 2, ctx.H * 0.45
    R = 300 * s
    pr = ramp(t, 0.2, 1.6)
    # tick ring
    for i in range(60):
        ang = math.radians(i * 6 - 90 + t * 12)
        long = i % 5 == 0
        r0 = R - (34 if long else 18) * s
        c = SAFFRON if long else CYAN
        al = a * (0.9 if long else 0.35) * clamp(pr * 60 - i)
        d.line([(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * R, cy + math.sin(ang) * R)],
               fill=rgba(c, al), width=max(2, int((5 if long else 3) * s)))
    R2 = R + 30 * s
    d.arc([cx - R2, cy - R2, cx + R2, cy + R2], -90, -90 + 360 * pr, fill=rgba(CYAN, a * 0.8), width=max(2, int(6 * s)))
    # sweeping hand dot
    ang = math.radians(-90 + t * 140)
    hx, hy = cx + math.cos(ang) * R2, cy + math.sin(ang) * R2
    d.ellipse([hx - 12 * s, hy - 12 * s, hx + 12 * s, hy + 12 * s], fill=rgba(WHITE, a * pr))
    tp = ramp(t, 0.5, 0.6)
    d.text((cx, cy - 10 * s + (1 - tp) * 30 * s), "24×7", font=font(F_DISPLAY, 190 * s), fill=rgba(WHITE, a * tp), anchor="mm")
    kp = ramp(t, 1.0, 0.5)
    text_c(d, ctx, "ALWAYS ON", font(F_MONO, 34 * s), cy + 110 * s, CYAN, a * kp, tracking=8 * s)
    sp = ramp(t, 1.8, 0.6)
    text_c(d, ctx, p["sub"], font(F_MED, 50 * s), cy + R + 130 * s, WHITE, a * sp, dy=(1 - sp) * 20 * s)

def emblem(d, ctx, cx, cy, R, t, a):
    s = ctx.s
    pr = ramp(t, 0.1, 1.0)
    w = max(3, int(10 * s))
    d.arc([cx - R, cy - R, cx + R, cy + R], -90, -90 + 330 * pr, fill=rgba(CYAN, a), width=w)
    # saffron segment fills the gap
    sp = ramp(t, 0.9, 0.4)
    if sp > 0:
        d.arc([cx - R, cy - R, cx + R, cy + R], 250, 250 + 16 * sp, fill=rgba(SAFFRON, a), width=w)
    vp = ramp(t, 0.5, 0.6)
    d.text((cx, cy + 4 * s), "V", font=font(F_DISPLAY, R * 1.25), fill=rgba(WHITE, a * vp), anchor="mm")
    # orbiting node
    ang = math.radians(-90 + 330 * pr)
    nx, ny = cx + math.cos(ang) * R, cy + math.sin(ang) * R
    d.ellipse([nx - 9 * s, ny - 9 * s, nx + 9 * s, ny + 9 * s], fill=rgba(WHITE, a * (1 - sp * 0.0)))

def sc_logo(d, ctx, t, dur, a, p):
    s = ctx.s
    cy = ctx.H * (0.38 if ctx.portrait else 0.30)
    R = 110 * s
    emblem(d, ctx, ctx.W / 2, cy, R, t, a)
    wp = ramp(t, 0.9, 0.6)
    fy = cy + R + 105 * s
    fw = font(F_DISPLAY, 128 * s)
    text_c(d, ctx, "VIJAY NEWS", fw, fy, WHITE, a * wp, dy=(1 - wp) * 30 * s)
    # gold ENGLISH edition tag centred under VIJAY NEWS between hairline rules (shown once)
    ep = ramp(t, 1.2, 0.6)
    ey = fy + 98 * s
    f_e = font(F_BODY, 38 * s)
    tr = 18 * s
    tw = sum(f_e.getlength(ch) for ch in "ENGLISH") + tr * 6
    x = (ctx.W - tw) / 2
    half = fw.getlength("VIJAY NEWS") / 2 * ep
    d.line([(ctx.W / 2 - half, ey), (x - 26 * s, ey)], fill=rgba(GOLD, a * ep * 0.8), width=max(1, int(2 * s)))
    d.line([(x + tw + 26 * s, ey), (ctx.W / 2 + half, ey)], fill=rgba(GOLD, a * ep * 0.8), width=max(1, int(2 * s)))
    for ch in "ENGLISH":
        d.text((x, ey), ch, font=f_e, fill=rgba(GOLD, a * ep), anchor="lm")
        x += f_e.getlength(ch) + tr
    # ● LIVE 24x7
    lp = ramp(t, 1.6, 0.5)
    ly = ey + 80 * s
    pw, ph = 210 * s, 50 * s
    d.rounded_rectangle([ctx.W / 2 - pw / 2, ly - ph / 2, ctx.W / 2 + pw / 2, ly + ph / 2], radius=int(10 * s), fill=rgba(RED, a * lp))
    pulse = 0.6 + 0.4 * math.sin(t * 5)
    d.ellipse([ctx.W / 2 - pw / 2 + 18 * s, ly - 8 * s, ctx.W / 2 - pw / 2 + 34 * s, ly + 8 * s], fill=rgba(WHITE, a * lp * pulse))
    d.text((ctx.W / 2 + 14 * s, ly + 1 * s), "LIVE 24x7", font=font(F_BODY, 30 * s), fill=rgba(WHITE, a * lp), anchor="mm")
    # tagline
    tp = ramp(t, 2.0, 0.6)
    tf = font(F_MED, (40 if ctx.portrait else 46) * s)
    tag = "India & the World • Accurate. Verified. Fast."
    lines = wrap(tag, tf, ctx.W * 0.86) if ctx.portrait else [tag]
    if ctx.portrait and len(lines) > 1:
        lines = ["India & the World", "Accurate. Verified. Fast."]
    for i, ln in enumerate(lines):
        text_c(d, ctx, ln, tf, ly + 95 * s + i * 58 * s, WHITE, a * tp, dy=(1 - tp) * 20 * s)
    up = ramp(t, 2.6, 0.6)
    text_c(d, ctx, "FULLY AI-PRODUCED NEWS", font(F_MONO, 28 * s), ly + (95 + 58 * len(lines) + 30) * s, MUTED, a * up, tracking=6 * s)

def sc_endcard(d, ctx, t, dur, a, p):
    s = ctx.s
    ap = ramp(t, 0.2, 0.8)
    text_c(d, ctx, "A VIJAY MELPAL PRODUCTION", font(F_BODY, (44 if ctx.portrait else 52) * s), ctx.H * 0.47, WHITE, a * ap, tracking=8 * s)
    hp = ramp(t, 0.8, 0.6)
    text_c(d, ctx, "@VijayNewsEnglish", font(F_MED, 28 * s), ctx.H * 0.47 + 80 * s, MUTED, a * hp)

# ---------------------------------------------------------------- clips
CLIPS = {
    "01_no_noise": [
        (sc_strike, 4.6, dict(words=["Shouting.", "Drama.", "TRP race."], strike_at=2.3, kicker="TIRED OF THIS?")),
        (sc_head, 3.2, dict(text="We switched it off.", size=130, hl=("off",), hl_color=SAFFRON)),
        (sc_head, 4.4, dict(kicker="INTRODUCING", text="News, fully AI-produced.", size=124, hl=("ai-produced.",))),
        (sc_head, 3.6, dict(kicker="NATIONAL • INTERNATIONAL", text="India. The World. Business.", size=124, hl=("india.",), hl_color=SAFFRON)),
        (sc_pillars, 4.4, dict(kicker="BUILT ON THREE RULES", items=[("Facts first", "Checked in 2+ sources"),
                                                                       ("No agenda", "No side to sell"),
                                                                       ("No TRP chase", "Ratings don't decide stories")])),
        (sc_logo, 5.4, dict(chrome=False)),
        (sc_endcard, 7.5, dict(chrome=False)),
    ],
    "02_how_we_report": [
        (sc_head, 3.6, dict(kicker="HOW WE REPORT", text="Every story. Same process. No exceptions.", size=108, hl=("same",))),
        (sc_steps, 9.0, dict(kicker="THE AI DESK", per=2.05, steps=["Checked in 2+ sources", "Written in our own words",
                                                                    "Loaded words removed", "Every side presented"])),
        (sc_head, 3.4, dict(text="No editor's agenda. No ratings pressure.", size=108, hl=("agenda.", "pressure."), hl_color=SAFFRON)),
        (sc_head, 3.0, dict(text="You decide what to think.", size=124, hl=("you",))),
        (sc_logo, 5.4, dict(chrome=False)),
        (sc_endcard, 7.5, dict(chrome=False)),
    ],
    "03_always_on": [
        (sc_clock, 4.6, dict(sub="The newsroom never sleeps.")),
        (sc_head, 3.6, dict(text="Neither does the fact-check.", size=124, hl=("fact-check.",))),
        (sc_head, 3.8, dict(kicker="BREAKING NEWS", text="Without breaking trust.", size=130, hl=("trust.",), hl_color=SAFFRON)),
        (sc_logo, 5.4, dict(chrome=False)),
        (sc_endcard, 7.5, dict(chrome=False)),
    ],
}

FADE = 0.35

def timeline(clip):
    out, t0 = [], 0.0
    for fn, dur, p in CLIPS[clip]:
        out.append((t0, fn, dur, p)); t0 += dur
    return out, t0

def draw_frame(ctx, clip, T, tl):
    img = ctx.bg.copy()
    d = ImageDraw.Draw(img, "RGBA")
    _text = d.text
    def text_blend(xy, txt, fill=None, **kw):
        # PIL ignores alpha on text; blend toward the dark backdrop instead
        if fill is not None and len(fill) == 4:
            al = fill[3] / 255
            if al <= 0.003:
                return
            fill = tuple(int(fill[i] * al + TEXT_BG[i] * (1 - al)) for i in range(3))
        _text(xy, txt, fill=fill, **kw)
    d.text = text_blend
    # find scene
    for (t0, fn, dur, p) in tl:
        if t0 <= T < t0 + dur or (fn is tl[-1][1] and T >= t0):
            break
    t = T - t0
    a = clamp(t / FADE) * clamp((dur - t) / FADE)
    if fn is sc_endcard:  # official "A VIJAY MELPAL PRODUCTION" card from the channel's make_bulletin.py
        import credit
        fr = credit.credit_frame(t, dur).convert("RGB")
        if (ctx.W, ctx.H) == fr.size:
            return fr
        sc = ctx.W / fr.width
        fr = fr.resize((ctx.W, int(fr.height * sc)), Image.LANCZOS)
        out = Image.new("RGB", (ctx.W, ctx.H), (14, 8, 3))
        m = np.ones((fr.height, 1), np.float32)
        e = int(90 * ctx.s); r = np.linspace(0, 1, e)
        m[:e, 0] = r; m[-e:, 0] = r[::-1]
        mask = Image.fromarray((np.repeat(m, fr.width, 1) * 255).astype(np.uint8), "L")
        out.paste(fr, (0, (ctx.H - fr.height) // 2), mask)
        return out
    ch_a = 1.0
    if fn is sc_endcard:
        ch_a = 0.0
    elif not p.get("chrome", True):
        ch_a = 1 - clamp(t / 0.5)
    chrome(d, ctx, T, ch_a)
    fn(d, ctx, t, dur, a, p)
    # final fade to black on last 0.6s
    total = tl[-1][0] + tl[-1][2]
    if False:
        k = clamp((total - T) / 0.6)
        img = Image.blend(Image.new("RGB", img.size, (0, 0, 0)), img, k)
    return img

# ---------------------------------------------------------------- audio
SR = 48000

CHAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chan")  # copies of vijay-news/audio2

def _load(n):
    with wave.open(os.path.join(CHAN, n)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).astype(np.float32) / 32768
    return x

def make_audio(tl, total, path):
    """Kannada/English channel music (audio2), same recipe as promo.py: looped bed 0.22, intro 0.55,
    sting before each scene 0.5, outro 7 s before the end card 0.8, signature under the end card 1.0."""
    SRc = 44100
    intro, bed, sting, outro, sig = (_load(n) for n in ("intro.wav", "bed.wav", "sting.wav", "outro.wav", "signature.wav"))
    card_t0 = [x[0] for x in tl if x[1] is sc_endcard][0]
    mix = np.zeros((int((total + 1) * SRc), 2), np.float32)
    def put(sig_, at, g):
        i = max(0, int(at * SRc)); j = min(len(mix), i + len(sig_)); mix[i:j] += sig_[:j - i] * g
    nb = int(total * SRc)   # bed under the whole piece, end card included (like promo.py)
    b = np.tile(bed, (nb // len(bed) + 1, 1))[:nb]
    fade = np.minimum(1, (nb - np.arange(nb)) / (0.8 * SRc))[:, None]
    put(b * fade, 0, 0.22)
    put(intro, 0, 0.55)
    for (t0, fn, dur, p) in tl[1:]:
        if fn is not sc_endcard:
            put(sting, t0 - 0.65, 0.5)
    put(outro, card_t0 - len(outro) / SRc, 0.8)  # outro ends exactly where the end card starts (rule 2c)
    # end card "slightly high volume" (Vijay 29 Nov 07:59): signature up + bed raised to 0.30 (CREDIT_BED_GAIN)
    put(sig, card_t0, 0.55)  # tuned so the card sits ~+3 dB over the piece, as measured in the channel promo (−14.9 vs −18.2 dB); these promos have no voice, so 1.35 came out +6 dB
    nc = int((total - card_t0) * SRc)
    put(np.tile(bed, (nc // len(bed) + 1, 1))[:nc] * np.minimum(1, (nc - np.arange(nc)) / (0.8 * SRc))[:, None], card_t0, 0.30 - 0.22)
    mix = mix[:int(total * SRc)]
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    tmp = path + ".44k.wav"
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SRc)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.2:LRA=9",
                    "-ar", "48000", "-ac", "2", path], check=True)
    os.remove(tmp)

# ---------------------------------------------------------------- main
def main():
    clip, fmt = sys.argv[1], sys.argv[2]
    W, H = (1920, 1080) if fmt == "landscape" else (1080, 1920)
    ctx = Ctx(W, H)
    tl, total = timeline(clip)
    os.makedirs("out", exist_ok=True)
    if "--frames" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
        for T in ts:
            draw_frame(ctx, clip, T, tl).save(f"out/preview_{clip}_{fmt}_{T:05.1f}.png")
        return
    name = f"VijayNewsEnglish_{clip}_{fmt}"
    vtmp = f"out/{name}.video.tmp.mp4"
    wav = f"out/{name}.wav"
    make_audio(tl, total, wav)
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18",
                             "-preset", "veryfast", "-pix_fmt", "yuv420p", vtmp], stdin=subprocess.PIPE)
    nf = int(round(total * FPS))
    for i in range(nf):
        proc.stdin.write(draw_frame(ctx, clip, i / FPS, tl).tobytes())
    proc.stdin.close()
    assert proc.wait() == 0
    final_tmp = f"out/{name}.tmp.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vtmp, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final_tmp])
    assert r.returncode == 0
    os.replace(final_tmp, f"out/{name}.mp4")
    os.remove(vtmp); os.remove(wav)
    print("done", name, total)

if __name__ == "__main__":
    main()
