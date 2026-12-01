""""A VIJAY MELPAL PRODUCTION" end card – CREST design (Vijay, 1 Dec 2026 09:17: "Use the 2nd one").
Gold 3D "VM" medallion flips in like a coin and lands on the music hit (1.0 s); "A" + VIJAY MELPAL in 3D gold Cinzel
tips up below it; "PRODUCTION" between gold rules; deep brand-red velvet background (#E11D2E family) with a thin
navy (#102452) + gold (#F5B70A) strip at the bottom; gold dust; two shine sweeps; fade to black over the last 1.1 s.
Music: english/audio2/signature.wav (new original piece for this card only, music_endcard.py "gold").
make_bulletin.build_credit() uses this; VN_CREDIT_OLD=1 brings back the previous flat gold card."""
import math, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts") + os.sep
CINZEL9, CINZEL7, CINZEL5 = FD + "cinzel-latin-900.ttf", FD + "cinzel-latin-700.ttf", FD + "cinzel-latin-500.ttf"
NAVY = np.array([16, 36, 82.]); RED = np.array([225, 29, 46.]); GOLD = np.array([245, 183, 10.])

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def smooth(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def backe(x):
    x = min(max(x, 0), 1); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def text_mask(text, fpath, size, spacing=0, pad=40):
    f = ImageFont.truetype(fpath, size)
    w = int(sum(f.getlength(c) for c in text) + spacing * (len(text) - 1)) + 2 * pad
    asc, desc = f.getmetrics(); h = asc + desc + 2 * pad
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m); x = pad
    for c in text: d.text((x, pad), c, font=f, fill=255); x += f.getlength(c) + spacing
    a = np.array(m); ys, xs = np.where(a > 0)
    return a[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad].astype(np.float32) / 255


def crest_mask(r, ss):
    """double ring + VM monogram + small stars, drawn at r*ss"""
    R = r * ss; pad = 40 * ss; S = 2 * (R + pad)
    m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m); c = S // 2
    d.ellipse((c - R, c - R, c + R, c + R), fill=255); d.ellipse((c - R + 14 * ss, c - R + 14 * ss, c + R - 14 * ss, c + R - 14 * ss), fill=0)
    R2 = R - 26 * ss; d.ellipse((c - R2, c - R2, c + R2, c + R2), fill=255); d.ellipse((c - R2 + 5 * ss, c - R2 + 5 * ss, c + R2 - 5 * ss, c + R2 - 5 * ss), fill=0)
    f = ImageFont.truetype(CINZEL9, int(R * 0.78)); bb = d.textbbox((0, 0), "VM", font=f)
    d.text((c - (bb[0] + bb[2]) / 2, c - (bb[1] + bb[3]) / 2 + 4 * ss), "VM", font=f, fill=255)
    for k in (-1, 1):                                    # two small stars on the ring line
        sx, sy, s = c + k * (R - 13 * ss) * 0, c + (R - 13 * ss) * k, 9 * ss
        pts = [(sx + s * math.cos(math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else .42),
                sy - s * math.sin(math.pi / 2 + i * math.pi / 5) * (1 if i % 2 == 0 else .42)) for i in range(10)]
        d.polygon(pts, fill=0); d.polygon([(x, y) for x, y in pts], fill=255)
    return np.array(m).astype(np.float32) / 255


_RAMP = np.array([[255, 246, 205], [255, 222, 120], [245, 183, 10], [176, 110, 8], [92, 52, 6],
                  [196, 128, 18], [250, 200, 70], [255, 236, 170]], np.float32)
def ramp(t, R=_RAMP):
    t = np.clip(t, 0, 1) * (len(R) - 1); i = np.minimum(t.astype(int), len(R) - 2); f = (t - i)[..., None]
    return R[i] * (1 - f) + R[i + 1] * f


class Gold:
    """gold object from a supersampled mask: bevelled metal face, optional extrusion, brushed option"""
    def __init__(self, m2, ss=2, depth=16, bevel=8, brushed=0.0, ext_dir=(0.35, 1.0), seed=1):
        m2 = m2[:m2.shape[0] // ss * ss, :m2.shape[1] // ss * ss]
        d2 = cv2.distanceTransform((m2 > 0.5).astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
        m = cv2.resize(m2, (m2.shape[1] // ss, m2.shape[0] // ss), interpolation=cv2.INTER_AREA)
        dist = cv2.resize(d2, (m.shape[1], m.shape[0]), interpolation=cv2.INTER_AREA) / ss
        P = depth + 6; m = np.pad(m, P); dist = np.pad(dist, P)
        self.m = m; h, w = m.shape
        hg = np.clip(dist / bevel, 0, 1); hg = 1 - (1 - hg) ** 2; hg = cv2.GaussianBlur(hg, (0, 0), 1.3)
        gx = cv2.Sobel(hg, cv2.CV_32F, 1, 0, ksize=3) * 2.2; gy = cv2.Sobel(hg, cv2.CV_32F, 0, 1, ksize=3) * 2.2
        n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True); self.n = n
        yy = np.linspace(0, 1, h)[:, None] * np.ones((1, w))
        t = 0.10 + 0.62 * yy - 0.55 * n[..., 1] + 0.12 * n[..., 0]
        if brushed:
            rs = np.random.default_rng(seed); nz = rs.standard_normal((h, w)).astype(np.float32)
            nz = cv2.GaussianBlur(nz, (0, 0), sigmaX=40, sigmaY=0.7); nz /= nz.std() + 1e-6
            t = t + brushed * 0.05 * nz
        face = ramp(t)
        lam = np.clip(n @ np.array([-0.35, -0.55, 0.76]), 0, 1)[..., None]
        self.face = np.clip(face * (0.55 + 0.6 * lam), 0, 255)
        ext = np.zeros((h, w, 4), np.float32)
        for i in range(depth, 0, -1):
            k = i / depth; dx, dy = int(round(i * ext_dir[0])), int(round(i * ext_dir[1]))
            sh = np.zeros_like(m); sh[dy:, dx:] = m[:h - dy, :w - dx]
            col = np.array([168, 104, 14.]) * (1 - k) + np.array([52, 28, 4.]) * k
            if i == 1: col = np.array([210, 140, 30.])
            a = sh[..., None]; ext[..., :3] = ext[..., :3] * (1 - a) + col * a; ext[..., 3:] = np.maximum(ext[..., 3:], a)
        self.ext = ext
        self.rim = cv2.GaussianBlur(np.clip(-gy * 3, 0, 1) * (m > 0.3), (0, 0), 0.8)

    def render(self, light_x, shine=1.0, spec_pow=60):
        h, w = self.m.shape; xs = np.linspace(0, 1, w)[None, :]
        L = np.dstack([np.broadcast_to((light_x - xs) * 1.6, (h, w)), np.full((h, w), -0.45), np.ones((h, w))])
        L /= np.linalg.norm(L, axis=2, keepdims=True)
        Hv = L + np.array([0, 0, 1.]); Hv /= np.linalg.norm(Hv, axis=2, keepdims=True)
        spec = np.clip((self.n * Hv).sum(2), 0, 1) ** spec_pow
        band = np.exp(-((xs - light_x) / 0.10) ** 2)
        face = self.face + (spec * 280 * shine + band * 95 * shine * (0.4 + 0.6 * self.n[..., 2]))[..., None] * np.array([1, 0.96, 0.82])
        face = np.clip(face + self.rim[..., None] * np.array([255, 240, 190.]) * 0.55, 0, 255)
        a = self.m[..., None]; out = self.ext.copy()
        out[..., :3] = out[..., :3] * (1 - a) + face * a; out[..., 3:] = np.maximum(out[..., 3:], a)
        return out


def comp(dst, src, cx, cy, alpha=1.0, add=False):
    """composite float RGBA src centred at (cx, cy)"""
    h, w = src.shape[:2]; x, y = int(cx - w / 2), int(cy - h / 2)
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; a = s[..., 3:] * alpha
    if add: dst[y0:y1, x0:x1] += s[..., :3] * a
    else: dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - a) + s[..., :3] * a


def xform(img, ang_y=0.0, scale=1.0, ang_x=0.0):
    """perspective rotate an RGBA layer about its centre (Y then X axis), same canvas size (grown to fit)"""
    h, w = img.shape[:2]; P = int(max(w, h) * max(0, scale - 1) / 2) + 2
    img = np.pad(img, ((P, P), (P, P), (0, 0))); h, w = img.shape[:2]
    f = max(w, h) * 1.6; cx, cy = w / 2, h / 2; ay, ax = math.radians(ang_y), math.radians(ang_x); pts = []
    for (x, y) in [(P, P), (w - P, P), (w - P, h - P), (P, h - P)]:
        X, Y, Z = x - cx, y - cy, 0.0
        X, Z = X * math.cos(ay), X * math.sin(ay)
        Y, Z = Y * math.cos(ax) - Z * math.sin(ax), Y * math.sin(ax) + Z * math.cos(ax)
        s = f / (f + Z) * scale; pts.append([cx + X * s, cy + Y * s])
    M = cv2.getPerspectiveTransform(np.float32([(P, P), (w - P, P), (w - P, h - P), (P, h - P)]), np.float32(pts))
    return cv2.warpPerspective(img, M, (w, h), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))


def solid(text, fpath, size, spacing, col):
    m = text_mask(text, fpath, size, spacing, 10); o = np.zeros(m.shape + (4,), np.float32); o[..., :3] = col; o[..., 3] = m; return o


YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
def dust(fr, lt, seed, n, fi, col=(255, 200, 90.), up=1):
    rs = np.random.default_rng(seed); D = rs.random((n, 5))
    for (sx, sy, ss, sp, sz) in D:
        x = int(sx * W); y = int((sy * H - up * lt * (18 + 50 * sp)) % H); rad = 2 + int(sz * sz * 8)
        a = (0.35 + 0.35 * math.sin(lt * (1.5 + 3 * sp) + sx * 9)) * fi * (0.5 if rad > 6 else 1)
        g = np.mgrid[-rad * 2:rad * 2 + 1, -rad * 2:rad * 2 + 1]; k = np.clip(1.2 - np.sqrt(g[0] ** 2 + g[1] ** 2) / rad, 0, 1) ** 1.5
        y0, x0 = y - k.shape[0] // 2, x - k.shape[1] // 2
        if 0 <= y0 and y0 + k.shape[0] < H and 0 <= x0 and x0 + k.shape[1] < W:
            fr[y0:y0 + k.shape[0], x0:x0 + k.shape[1]] += (k * a)[..., None] * np.array(col)


def end_fade(fr, lt, ln):
    f = (lt - (ln - 1.1)) / 1.1
    if f > 0: fr *= 1 - min(1, f)
    return np.clip(fr, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ CREST
def crest():
    EMB = Gold(crest_mask(165, 2), depth=14, bevel=7)
    NAME = Gold(text_mask("VIJAY MELPAL", CINZEL7, 230, 22, 50), depth=10, bevel=6)
    SMALL_A = solid("A", CINZEL5, 46, 0, (245, 205, 110))
    PROD = solid("PRODUCTION", CINZEL5, 60, 34, (245, 205, 110))
    r = np.sqrt(((XX - W / 2) / W) ** 2 + ((YY - H * 0.45) / H) ** 2)
    v = np.clip(1 - r * 1.45, 0, 1) ** 1.2
    BG = np.array([22, 3, 8.]) * (1 - v[..., None]) + np.array([150, 16, 32.]) * v[..., None]   # brand-red velvet
    rs = np.random.default_rng(3); nz = cv2.GaussianBlur(rs.standard_normal((H, W)).astype(np.float32), (0, 0), 1.2)
    BG = BG * (1 + 0.05 * nz[..., None])                                                        # velvet grain
    # thin navy band at the bottom edge = VNN colours
    def frame(lt, ln):
        fi = ease(lt / 0.5); fr = BG * fi
        fr[H - 14:H] = fr[H - 14:H] * 0.2 + NAVY * fi
        fr[H - 16:H - 14] = GOLD * fi
        fr += np.exp(-(((XX - W / 2) / 260) ** 2 + ((YY - 330) / 260) ** 2))[..., None] * np.array([255, 170, 60.]) * 0.25 * ease((lt - 0.8) / 0.6)
        dust(fr, lt, 11, 70, fi, (255, 215, 130.))
        k = backe((lt - 0.15) / 0.85)      # coin flip in: 2 turns, lands at 1.0 s
        if lt > 0.15:
            ang = 720 * (1 - ease((lt - 0.15) / 0.85)); cosv = abs(math.cos(math.radians(ang)))
            img = EMB.render(-0.4 + 1.8 * smooth((lt - 1.1) / 1.4) if lt < 3 else -0.4 + 1.8 * smooth((lt - 4.2) / 1.4))
            if cosv < 0.999:
                sc_x = max(0.03, cosv); h, w = img.shape[:2]
                sq = cv2.resize(img, (max(2, int(w * sc_x)), h)); pad = (w - sq.shape[1]) // 2
                img = np.pad(sq, ((0, 0), (pad, w - sq.shape[1] - pad), (0, 0)))
                img[..., :3] *= 0.65 + 0.35 * cosv
            sc = 0.6 + 0.4 * min(1.0, k); img = cv2.resize(img, None, fx=sc, fy=sc)
            comp(fr, img, W / 2, 330 - 80 * (1 - min(1, ease((lt - 0.15) / 0.85))), min(1, (lt - 0.15) / 0.3))
        a = ease((lt - 1.2) / 0.5)
        if a > 0: comp(fr, SMALL_A, W / 2, 565, a)
        b = ease((lt - 1.35) / 0.8)
        if b > 0:
            img = NAME.render(-0.4 + 1.8 * smooth((lt - 1.8) / 1.6) if lt < 3.6 else -0.4 + 1.8 * smooth((lt - 4.6) / 1.4))
            img = xform(img, 0, 1.0, 50 * (1 - b))          # tips up from the floor
            comp(fr, img, W / 2, 680, b)
        c = ease((lt - 1.9) / 0.7)
        if c > 0:
            lw = int(150 * c); hw = PROD.shape[1] // 2 + 30
            for s in (-1, 1):
                x0 = W // 2 + s * hw; fr[839:841, min(x0, x0 + s * lw):max(x0, x0 + s * lw)] = GOLD * c
            comp(fr, PROD, W / 2, 840, c)
        return end_fade(fr, lt, ln)
    return frame



def build_credit_crest():
    """credit_frame(lt, ln) -> RGBA PIL image, same contract as make_bulletin.build_credit()"""
    f = crest()
    return lambda lt, ln: Image.fromarray(f(lt, ln), "RGB").convert("RGBA")
