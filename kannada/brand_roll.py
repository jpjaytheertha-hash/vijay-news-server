"""Animated corner bug (Vijay, 1 Dec 2026): [VNN][KANNADA] -> roll -> [VNN][ಕನ್ನಡ] -> waving Kannada flag -> again.
The VNN block stays fixed and flat; only the language panel floats as a 3D slab (studio-intro look), with light sweeps.
Cycle = 13.15 s: KANNADA 5 s, 0.7 s roll, ಕನ್ನಡ, text clears at 10 s, flag 2.8 s, KANNADA fades back in.
Used by make_bulletin.py (BUG_AT / BUG_XY). VN_STATIC_BUG=1 brings back the old still bug.

The VNN block is the committed master, untouched (English only). The navy panel next to it holds a 3D drum
with two faces - "KANNADA" (Inter ExtraBold, as before) and "ಕನ್ನಡ" (Noto Sans Kannada Bold) - both set as
extruded 3D gold type. Every 5 s the drum rolls up once (0.7 s) to the other face.

    bug_at(h, t)  -> RGBA image for time t (seconds); it carries a margin pad(h) on every side,
                     so place it at (x - pad(h), y - pad(h)) to keep brand.bug(h)'s footprint
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import brand

HOLD, ROLL, FPS = 5.0, 0.7, 25          # a roll starts every HOLD seconds and lasts ROLL seconds
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
NAVY = (16, 36, 82, 255)
GOLD_TOP, GOLD_MID, GOLD_BOT = (255, 222, 110), (245, 183, 10), (205, 140, 0)
SIDE_A, SIDE_B = (150, 98, 0), (92, 58, 0)      # extrusion: light end -> dark end

_SPLIT = 1578 / 3590                    # VNN block share of the master bug width


def _font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size, layout_engine=ImageFont.Layout.RAQM)


def _text3d(txt, font, track, pw, ph, cap_h):
    """Gold 3D text centred on a navy panel pw x ph. The face is fitted to cap_h (glyph ink height)."""
    S = 4                                                   # supersample
    f = _font(font, int(cap_h * S * 1.0))
    # measure ink and rescale so the ink height == cap_h
    def ink(fnt):
        im = Image.new("L", (pw * S * 2, ph * S * 3)); d = ImageDraw.Draw(im); x = 0
        for ch in ([txt] if track == 0 else list(txt)):
            d.text((x, ph * S), ch, font=fnt, fill=255); x += fnt.getlength(ch) + track * fnt.size
        return im.crop(im.getbbox())
    m = ink(f)
    f = _font(font, max(8, int(f.size * cap_h * S / m.height))); m = ink(f)
    if m.width > pw * S * 0.86:                             # keep inside the panel
        m = m.resize((int(pw * S * 0.86), int(m.height * pw * S * 0.86 / m.width)), Image.LANCZOS)
    W, H = pw * S, ph * S
    depth = max(2, int(cap_h * S * 0.12))                   # extrusion depth
    ox = (W - m.width) // 2 - depth // 3; oy = (H - m.height) // 2 - depth // 3
    out = _panel_bg(W, H)
    # soft shadow + faint warm glow around the letters
    sh = Image.new("L", (W, H)); sh.paste(m, (ox + depth + S * 2, oy + depth + S * 2))
    sh = sh.filter(ImageFilter.GaussianBlur(S * 3)).point(lambda v: int(v * 0.6))
    out.paste((4, 10, 26, 255), (0, 0), sh)
    gl = Image.new("L", (W, H)); gl.paste(m, (ox, oy))
    gl = gl.filter(ImageFilter.GaussianBlur(S * 7)).point(lambda v: int(v * 0.22))
    out.paste((255, 190, 60, 255), (0, 0), gl)
    # extrusion: stepped copies, bright bronze at the face -> deep brown at the back
    for i in range(depth, 0, -1):
        k = i / depth
        c = tuple(int(SIDE_A[j] * (1 - k) + SIDE_B[j] * k) for j in range(3)) + (255,)
        out.paste(c, (ox + i, oy + i), m)
    # face: polished metal - multi-stop gold (bright top, darker waist, bright reflection, deep base)
    stops = [(0, (255, 244, 190)), (.28, (255, 210, 60)), (.52, (214, 146, 0)), (.62, (238, 176, 20)),
             (.80, (255, 214, 90)), (1, (196, 128, 0))]
    yv = np.linspace(0, 1, m.height); col = np.zeros((m.height, 3))
    for j in range(3): col[:, j] = np.interp(yv, [q for q, _ in stops], [c[j] for _, c in stops])
    g = np.repeat(col[:, None, :], m.width, 1)
    # bevel: light from the top-left on the blurred letter edges
    mf = np.asarray(m.filter(ImageFilter.GaussianBlur(S * 0.9)), float) / 255
    gy, gx = np.gradient(mf); lit = -(gx * 0.6 + gy * 0.8) * S * 2.2
    g = g + np.clip(lit, 0, 1)[..., None] * 120 - np.clip(-lit, 0, 1)[..., None] * 110
    face = np.dstack([np.clip(g, 0, 255), np.full(mf.shape, 255)]).astype(np.uint8)
    # thin dark rim between face and extrusion so the letters read crisply
    rim = m.filter(ImageFilter.MaxFilter(3))
    out.paste((70, 40, 0, 255), (ox, oy), rim)
    out.paste(Image.fromarray(face), (ox, oy), m)
    mask = Image.new("L", (W, H)); mask.paste(m, (ox, oy))
    return out.resize((pw, ph), Image.LANCZOS), mask.resize((pw, ph), Image.LANCZOS)


def _panel_bg(W, H):
    """The navy panel with a barely-there top light, so it reads as a lit surface (same navy on average)."""
    y = np.linspace(0, 1, H)[:, None, None]
    top, bot = np.array([22, 46, 102]), np.array([12, 28, 68])
    a = np.repeat(top + (bot - top) * y, W, 1)
    return Image.fromarray(np.dstack([a, np.full((H, W, 1), 255)]).astype(np.uint8))


def _shine(face, mask, p):
    """A diagonal light sweep across the gold letters, p = 0..1 across the panel."""
    pw, ph = face.size; im = face.copy()
    yy, xx = np.mgrid[0:ph, 0:pw].astype(float)
    pos = -0.3 * pw + p * 1.6 * pw; band = np.exp(-(((xx + yy * 0.45) - pos) / (pw * 0.045)) ** 2)
    a = (band * np.asarray(mask, float) * 0.95).astype(np.uint8)
    im.paste((255, 252, 230, 255), (0, 0), Image.fromarray(a))
    return im


_cache = {}
def _parts(h):
    if h not in _cache:
        full = brand.bug(h); bw = int(round(full.width * _SPLIT))
        vnn = full.crop((0, 0, bw, h)); pw, ph = full.width - bw, h
        A = _text3d("KANNADA", "inter-latin-800-normal.ttf", 0.14, pw, ph, h * 0.235)   # same size as before
        B = _text3d("ಕನ್ನಡ", "NotoSansKannada-700.ttf", 0, pw, ph, h * 0.50)
        (A, MA), (B, MB) = A, B
        _cache[h] = (full.size, vnn, A, B, MA, MB, {})
    return _cache[h]


def _quad(face, y0, y1, z0, z1, pw, D):
    """Place face (pw x ph) between projected rows y0 (top edge, depth z0) and y1 (bottom edge, depth z1)."""
    if y1 - y0 < 1: return None, 0
    s0, s1 = D / (D + z0), D / (D + z1)                     # perspective scale of each edge
    cx = pw / 2
    top, bot = int(math.floor(y0)), int(math.ceil(y1))
    hh = bot - top
    # QUAD maps output corners (UL, LL, LR, UR) to input coords; we invert by building output quad on the face
    # simpler: draw via perspective coefficients from output -> input
    dst = [(cx - cx * s0, y0 - top), (cx - cx * s1, y1 - top), (cx + cx * s1, y1 - top), (cx + cx * s0, y0 - top)]
    src = [(0, 0), (0, face.height), (face.width, face.height), (face.width, 0)]
    A = []; b = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    co = np.linalg.solve(np.array(A, float), np.array(b, float))
    im = face.transform((pw, max(1, hh)), Image.PERSPECTIVE, tuple(co), Image.BICUBIC)
    mask = Image.new("L", im.size); ImageDraw.Draw(mask).polygon(dst, fill=255)
    im.putalpha(mask)
    return im, top


def _drum(cur, nxt, p, pw, ph):
    """Drum rolling up by angle p*90deg: cur leaves at the top, nxt comes in from below."""
    th = (1 - math.cos(math.pi * p)) / 2 * math.pi / 2       # eased angle
    r = ph / 2; D = ph * 3.2
    c, s = math.cos(th), math.sin(th)
    panel = Image.blend(_panel_bg(pw, ph), Image.new("RGBA", (pw, ph), (0, 0, 0, 255)), 0.18)   # the drum seen in shadow
    # current face: points (y=-r..r, z=-r) -> y' = y c + r s ... (front face at z=-r, toward the viewer)
    def proj(y, z): return y * c + z * s, -y * s + z * c
    ya0, za0 = proj(-r, -r); ya1, za1 = proj(r, -r)      # current face edges
    yb0, zb0 = proj(r, -r); yb1, zb1 = proj(r, r)        # next face (the bottom face) edges
    for face, (y0, z0, y1, z1), lit in ((cur, (ya0, za0, ya1, za1), c), (nxt, (yb0, zb0, yb1, zb1), s)):
        if y1 - y0 < 1: continue
        im, top = _quad(face, y0 + r, y1 + r, z0 + r, z1 + r, pw, D)
        if im is None: continue
        dark = Image.new("RGBA", im.size, (0, 0, 0, int(200 * (1 - lit) ** 1.3)))
        im = Image.alpha_composite(im.convert("RGBA"), Image.composite(dark, Image.new("RGBA", im.size, (0, 0, 0, 0)), im.getchannel("A")))
        panel.alpha_composite(im, (0, top)) if top >= 0 else panel.alpha_composite(im.crop((0, -top, pw, im.height)), (0, 0))
    return panel


# ---------------------------------------------------------------- Kannada flag (yellow over red), waving in 3D
FLAG_Y, FLAG_R = (255, 206, 0), (218, 30, 40)


def _flag(pw, ph, t, unfurl=1.0):
    """Waving Kannada flag on a gold pole, centred in a navy panel pw x ph. unfurl 0..1 = how much is out."""
    S = 3; W, H = pw * S, ph * S
    out = _panel_bg(W, H)
    fh = int(H * 0.60); fw = int(fh * 1.5)                  # 3:2 flag
    pole_w = max(3, int(H * 0.035)); px = (W - fw) // 2 - pole_w; top = int(H * 0.13)
    # pole (cylinder shading) + finial
    pole = np.zeros((int(H * 0.80), pole_w, 4), np.uint8)
    xs = np.linspace(-1, 1, pole_w); sh = (0.55 + 0.45 * np.sqrt(np.clip(1 - xs ** 2, 0, 1)))
    for j, c in enumerate((235, 190, 90)): pole[..., j] = (c * sh)[None, :]
    pole[..., 3] = 255
    out.alpha_composite(Image.fromarray(pole), (px, top - int(H * 0.04)))
    d = ImageDraw.Draw(out); rr = pole_w * 0.95; cx = px + pole_w / 2; cy = top - int(H * 0.05)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(250, 214, 110, 255))
    d.ellipse((cx - rr * .45, cy - rr * .6, cx - rr * .0, cy - rr * .15), fill=(255, 245, 210, 255))
    cw = max(1, int(fw * unfurl))
    if cw < 2: return out.resize((pw, ph), Image.LANCZOS)
    # cloth: displacement + lighting from the wave slope; pinned at the pole
    yy, xx = np.mgrid[0:fh + 2 * int(fh * .12), 0:cw].astype(float)
    pad = int(fh * .12); u = xx / fw                         # 0 at the pole
    k, w = 2 * math.pi * 1.6, 2 * math.pi * 1.25
    ph1 = k * u - w * t; amp = fh * 0.075 * np.minimum(1, u * 3)
    dy = amp * np.sin(ph1) + fh * 0.03 * u * np.sin(k * 0.6 * u - w * 0.7 * t + 1.3)
    v = (yy - pad - dy) / fh                                 # source row in the flag 0..1
    inside = (v >= 0) & (v < 1)
    slope = np.cos(ph1) * np.minimum(1, u * 3)
    light = 0.90 + 0.20 * slope - 0.06 * u                   # folds catch the light, the free end is a bit darker
    img = np.zeros(yy.shape + (4,), float)
    top_half = v < 0.5
    for j in range(3):
        img[..., j] = np.where(top_half, FLAG_Y[j], FLAG_R[j]) * light
    img[..., :3] += np.clip(slope - 0.6, 0, 1)[..., None] * 90  # specular sheen on the crests
    sweep = np.exp(-((u - (t * 0.55 - 0.2)) / 0.07) ** 2)    # one soft light sweep along the cloth
    img[..., :3] += sweep[..., None] * 70
    img[..., :3] *= (0.97 + 0.03 * np.sin(yy * 2.1))[..., None]   # fine silk weave
    edge = np.clip(np.minimum(v, 1 - v) * fh / 1.2, 0, 1)    # soft anti-aliased top/bottom edges
    img[..., 3] = np.where(inside, 255 * edge, 0)
    cloth = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    ca = Image.new("L", (W, H)); ca.paste(cloth.getchannel("A"), (px + pole_w, top - pad))   # cloth alpha, full canvas
    halo = ca.filter(ImageFilter.GaussianBlur(S * 8)).point(lambda a: int(a * .40 * unfurl))
    out.paste((255, 196, 70, 255), (0, 0), halo)
    shadow = ca.transform(ca.size, Image.AFFINE, (1, 0, -S * 3, 0, 1, -S * 4)).filter(ImageFilter.GaussianBlur(S * 2.5))
    out.paste((3, 8, 24, 255), (0, 0), shadow.point(lambda a: int(a * .5)))
    out.alpha_composite(cloth, (px + pole_w, top - pad))
    return out.resize((pw, ph), Image.LANCZOS)


# timeline of one cycle (seconds): KANNADA 5 s -> roll -> ಕನ್ನಡ 5 s -> text leaves -> flag flies -> text comes back
T_OUT, T_FLAG = 0.35, 2.8              # text clears in T_OUT, flag shown for T_FLAG (unfurl/furl inside it)
CYCLE = 2 * HOLD + T_OUT + T_FLAG      # 13.15 s


def _fade(face, a, pw, ph):
    """Text leaving/arriving: a soft dissolve to the empty lit panel."""
    return Image.blend(_panel_bg(pw, ph), face, max(0.0, min(1.0, a)))


def _flat(h, t):
    (W, H), vnn, A, B, MA, MB, frames = _parts(h)
    pw = W - vnn.width
    c = t % CYCLE; first = t < CYCLE
    fi = int(round(c * FPS))
    def key_panel():
        if c < HOLD:                                         # KANNADA (fades back in after the flag)
            if not first and c < T_OUT: return ("in", fi), lambda: _fade(A, (1 - math.cos(math.pi * c / T_OUT)) / 2, pw, H)
            if 1.6 <= c < 2.4: return ("sa", fi), lambda: _shine(A, MA, (c - 1.6) / 0.8)
            return ("A",), lambda: A
        if c < HOLD + ROLL:                                  # roll to ಕನ್ನಡ
            return ("r", fi), lambda: _drum(A, B, min(1, (c - HOLD) / ROLL), pw, H)
        if HOLD + 1.6 <= c < HOLD + 2.4: return ("sb", fi), lambda: _shine(B, MB, (c - HOLD - 1.6) / 0.8)
        if c < 2 * HOLD: return ("B",), lambda: B
        if c < 2 * HOLD + T_OUT:                             # ಕನ್ನಡ clears away
            return ("out", fi), lambda: _fade(B, (1 + math.cos(math.pi * (c - 2 * HOLD) / T_OUT)) / 2, pw, H)
        ft = c - 2 * HOLD - T_OUT                            # flag: unfurl 0.5 s, wave, furl 0.5 s
        un = min(1, ft / 0.5, (T_FLAG - ft) / 0.5); un = (1 - math.cos(math.pi * max(0, un))) / 2
        return ("f", fi), lambda: _flag(pw, H, ft, un)
    k, make = key_panel()
    if k not in frames:
        im = Image.new("RGBA", (W, H)); im.paste(vnn, (0, 0)); im.paste(make(), (vnn.width, 0)); frames[k] = im
    return frames[k]


# ---------------------------------------------------------------- floating 3D slab (same look as the studio-intro 3D block)
GOLD_RIM = (245, 183, 10)
def _warp(img, quad, size):
    """Map img (its corners UL, UR, LR, LL) onto quad in a transparent canvas of size (PIL only, no OpenCV)."""
    w, h = img.size; src = [(0, 0), (w, 0), (w, h), (0, h)]
    A, b = [], []
    for (x, y), (u, v) in zip(quad, src):                    # solve output (x, y) -> input (u, v)
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    co = np.linalg.solve(np.array(A, float), np.array(b, float))
    rgba = img.convert("RGBA")
    out = rgba.transform(size, Image.PERSPECTIVE, tuple(co), Image.BILINEAR, fillcolor=(0, 0, 0, 0))
    mask = Image.new("L", size); ImageDraw.Draw(mask).polygon([tuple(p) for p in quad], fill=255)
    out.putalpha(Image.fromarray(np.minimum(np.asarray(out.getchannel("A")), np.asarray(mask))))
    return out


def pad(h):
    """Margin around the floating bug: bug_at(h, t) is (W + 2*pad) x (H + 2*pad); place it at (x - pad, y - pad)."""
    return int(round(h * 0.45))


def bug_at(h, t):
    """VNN block fixed and flat (Vijay 1 Dec 13:25); only the language panel floats as a 3D slab."""
    full = _flat(h, t); P = pad(h); vw = _parts(h)[1].width
    flat = full.crop((vw, 0, full.width, full.height)); W, H = flat.size
    S = 2                                                    # supersample for clean edges
    cw, ch = (W + 2 * P) * S, (H + 2 * P) * S              # canvas for the panel alone
    # gentle float: slow sway (yaw), nod (pitch) and bob - never still, never busy
    yaw = 0.24 * math.sin(2 * math.pi * t / 7.0)
    pitch = 0.14 * math.sin(2 * math.pi * t / 5.3 + 1.0)
    bob = H * 0.035 * math.sin(2 * math.pi * t / 4.1)
    hx, hy, dz = W * S / 2, H * S / 2, H * S * 0.55
    f = W * S * 2.2; cx, cy = cw / 2, ch / 2 + bob * S
    def proj(x, y, z):
        x1 = x * math.cos(yaw) + z * math.sin(yaw); z1 = -x * math.sin(yaw) + z * math.cos(yaw)
        y1 = y * math.cos(pitch) - z1 * math.sin(pitch); z2 = y * math.sin(pitch) + z1 * math.cos(pitch)
        k = f / (f + z2); return (cx + x1 * k, cy + y1 * k)
    split = -hx                                              # the panel is all navy
    fz, bz = -dz / 2, dz / 2
    out = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    # side walls: each wall split into its crimson part and its navy part, darker than the face, thin gold rim
    walls = []
    for x0, x1, col in ((split, hx, (10, 22, 54)),):
        walls.append(([(x0, -hy), (x1, -hy)], tuple(min(255, int(c * 1.25)) for c in col)))   # top (lit)
        walls.append(([(x1, hy), (x0, hy)], tuple(int(c * 0.65) for c in col)))                # bottom
    walls.append(([(-hx, hy), (-hx, -hy)], (14, 30, 70)))                                       # left
    walls.append(([(hx, -hy), (hx, hy)], (8, 18, 44)))                                          # right
    rim_w = max(1, S)
    polys = []
    for (a, b), col in walls:
        poly = [proj(a[0], a[1], fz), proj(b[0], b[1], fz), proj(b[0], b[1], bz), proj(a[0], a[1], bz)]
        area = sum(poly[i][0] * poly[(i + 1) % 4][1] - poly[(i + 1) % 4][0] * poly[i][1] for i in range(4))
        if area < 0: polys.append((poly, col))
    # floating shadow + gold glow, both from the slab's silhouette
    sil = Image.new("L", (cw, ch)); sd = ImageDraw.Draw(sil)
    front = [proj(-hx, -hy, fz), proj(hx, -hy, fz), proj(hx, hy, fz), proj(-hx, hy, fz)]
    for poly, _ in polys: sd.polygon(poly, fill=255)
    sd.polygon(front, fill=255)
    lift = (H * 0.10 - bob) * S                              # higher float -> softer, further shadow
    shadow = sil.transform(sil.size, Image.AFFINE, (1, 0, -S * 2, 0, 1, -lift)).filter(ImageFilter.GaussianBlur(S * H * 0.09))
    out.paste((0, 4, 14, 255), (0, 0), shadow.point(lambda v: int(v * 0.55)))
    glow = sil.filter(ImageFilter.GaussianBlur(S * H * 0.12)).point(lambda v: int(v * 0.30))
    out.paste(GOLD_RIM + (255,), (0, 0), glow)
    for poly, col in polys:
        d.polygon(poly, fill=col + (255,)); d.line(poly + [poly[0]], fill=GOLD_RIM + (170,), width=rim_w)
    # the face (the rolling bug) mapped onto the front of the slab
    src = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
    face = np.asarray(_warp(flat, front, (cw, ch))).astype(np.float32)
    # face lighting follows the sway a little, plus the studio-style light sweep once per cycle
    face[..., :3] *= 1.0 + 0.04 * math.sin(yaw * 3)
    c = t % CYCLE
    if 3.0 <= c < 4.0:
        yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32); u = (xx + yy * 2.5) / (cw + ch * 2.5)
        band = np.exp(-((u - ((c - 3.0) * 1.4 - 0.2)) / 0.04) ** 2)[..., None] * 0.5
        face[..., :3] += (255 - face[..., :3]) * band * (face[..., 3:4] / 255)
    out.alpha_composite(Image.fromarray(np.clip(face, 0, 255).astype(np.uint8), "RGBA"))
    d.line(front + [front[0]], fill=GOLD_RIM + (110,), width=rim_w)   # hairline gold edge on the face
    panel = out.resize((cw // S, ch // S), Image.LANCZOS)
    # final: [fixed VNN][floating panel] on one canvas, VNN on top so the swaying panel tucks in behind it
    res = Image.new("RGBA", (vw + W + 2 * P, H + 2 * P), (0, 0, 0, 0))
    res.alpha_composite(panel, (vw, 0))
    res.alpha_composite(_parts(h)[1].convert("RGBA"), (P, P))
    return res
