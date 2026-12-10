"""BIGG BOSS PEOPLE GRAPHICS (Kannada BBK13 + Hindi BB20) - Vijay, 10 Dec 2026 18:41:
"for the Bigg Boss info graphics you post on Instagram/social, put small photos inside the human icon you build, so it connects people.
Now it is plain graphs in place of participants. Do this for both Kannada and Hindi Bigg Boss posts."
Every participant becomes a HUMAN ICON (shoulders + head) whose head holds the person's small face photo (official still, face-cropped).
Used for: poll results (bars carried by the icons), top-5 / nomination / captain / eviction cards, versus cards.
Rules (series docs): photos only from official stills (Colors / JioHotstar / the contestant's own verified account), credited on the card;
NEVER an AI face; no photo -> initials badge in the same icon (never a stranger's face); equal size for everyone unless a number sizes the BAR (fair).
Text is language-neutral here: the caller passes every string (Kannada/Hindi/English) and the fonts. Pillow + OpenCV only.
API
  face_circle(path, d)                      -> RGBA circle d x d with the face (Haar face crop; fallback = upper-centre square)
  human_icon(person, w, color)              -> RGBA icon (head with photo, shoulders in colour)
  poll_card(people, title, sub, footer, credit, fonts, size=(1080,1350), p=1.0) -> RGB (p<1 = bars still growing, for video frames)
  grid_card(people, title, sub, footer, credit, fonts, tag_key="tag", size=(1080,1350)) -> RGB (equal icons, optional red/gold tag chip each)
person = {"name": "...", "photo": "/path/face.jpg" or None, "value": 34.5, "label": "34%" , "color": "gold|red|green|white|(r,g,b)", "tag": "ನಾಮಿನೇಟ್"}
fonts = {"title": ttf, "body": ttf}   (Kannada: Baloo Tamma 2 / Noto Sans Kannada; Hindi: a Devanagari font e.g. Noto Sans Devanagari, Mukta, Baloo Bhai; Latin ok in either)
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
try:
    import cv2
except Exception:
    cv2 = None
COL = {"gold": (245, 183, 10), "red": (225, 29, 46), "green": (46, 204, 113), "white": (240, 244, 252), "blue": (60, 140, 255)}
NAVY, NAVY2 = (8, 18, 44), (16, 36, 82)
_fc = {}
def _font(path, size):
    k = (path, size)
    if k not in _fc:
        try: _fc[k] = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
        except Exception: _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]
def _c(c): return COL.get(c, c) if not isinstance(c, tuple) else c
def _tw(txt, f): return f.getlength(txt)
def _fit(txt, path, size, maxw, lo=18):
    while size > lo and _tw(txt, _font(path, size)) > maxw: size -= 2
    return _font(path, size)

def face_circle(path, d, precropped=False):
    """circle with the face; Haar frontal detector (OpenCV) with margin, fallback upper-centre square. None if no file.
    precropped=True: the file is already a square face crop (shorts/bigg_boss/faces/<slug>.jpg) - used whole."""
    if not path or not os.path.exists(path): return None
    im = Image.open(path).convert("RGB"); W, H = im.size; box = None
    if precropped:
        s = min(W, H); box = ((W - s) / 2, (H - s) / 2, (W + s) / 2, (H + s) / 2)
    elif cv2 is not None:
        try:
            g = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
            xml = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
            if not os.path.exists(xml): raise FileNotFoundError(xml)
            cas = cv2.CascadeClassifier(xml)
            fs = cas.detectMultiScale(g, 1.1, 5, minSize=(max(30, W // 20), max(30, H // 20)))
            if len(fs):
                x, y, w, h = max(fs, key=lambda r: r[2] * r[3]); cx, cy = x + w / 2, y + h / 2 + h * 0.05; s = max(w, h) * 1.65
                box = (cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2)
        except Exception: box = None
    if box is None:   # no face found: square from the upper-middle of the picture (heads sit there in stills)
        s = min(W, H * 0.78); cx = W / 2; box = (cx - s / 2, 0, cx + s / 2, s)
    x0, y0, x1, y1 = box; s = int(x1 - x0); canvas = Image.new("RGB", (s, s), (30, 40, 70)); canvas.paste(im.crop((int(x0), int(y0), int(x1), int(y1))), (0, 0)) if x0 >= 0 and y0 >= 0 and x1 <= W and y1 <= H else canvas.paste(im.crop((max(0, int(x0)), max(0, int(y0)), min(W, int(x1)), min(H, int(y1)))), (max(0, -int(x0)), max(0, -int(y0))))
    out = canvas.resize((d, d), Image.LANCZOS).convert("RGBA"); m = Image.new("L", (d * 3, d * 3), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 3 - 1, d * 3 - 1), fill=255)
    out.putalpha(m.resize((d, d), Image.LANCZOS)); return out

def human_icon(person, w, color=None, fonts=None):
    """human figure: shoulders/torso in colour, round head = the face photo with a white ring; w = icon width"""
    col = _c(color or person.get("color", "gold")); S = 3
    h = int(w * 1.12); head = int(w * 0.56); im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # torso: rounded shoulders (half-ellipse + body), darker edge for depth
    ty = int(head * 0.78 * S)
    d.rounded_rectangle((int(w * 0.04 * S), ty + int(head * 0.18 * S), int(w * 0.96 * S), h * S), int(w * 0.34 * S), fill=col + (255,))
    d.ellipse((int(w * 0.04 * S), ty, int(w * 0.96 * S), ty + int(w * 0.62 * S)), fill=col + (255,))
    d.rectangle((0, int(h * S * 0.93), w * S, h * S), fill=(0, 0, 0, 0))   # cut the base flat
    # neck shadow + collar highlight
    d.ellipse((int(w * 0.30 * S), ty - int(head * 0.04 * S), int(w * 0.70 * S), ty + int(head * 0.40 * S)), fill=tuple(int(c * 0.72) for c in col) + (255,))
    im = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
    hx, hy = (w - head) // 2, 0; ring = max(4, w // 22)
    big = Image.new("RGBA", ((head + 2 * ring) * 3, (head + 2 * ring) * 3), (0, 0, 0, 0)); ImageDraw.Draw(big).ellipse((0, 0, big.width - 1, big.height - 1), fill=(255, 255, 255, 255))
    ringim = big.resize((head + 2 * ring, head + 2 * ring), Image.LANCZOS); im.alpha_composite(ringim, (hx - ring, hy))
    face = face_circle(person.get("photo"), head)
    if face is None:   # no official photo: initials badge, clearly not a face
        face = Image.new("RGBA", (head, head), (0, 0, 0, 0)); fd = ImageDraw.Draw(face); fd.ellipse((0, 0, head - 1, head - 1), fill=(20, 34, 72, 255))
        ini = "".join(x[0] for x in str(person.get("name", "?")).split()[:2]); _t(fd, head / 2, head * 0.62, ini, fonts or {"title": _default_font()}, "title", int(head * 0.42), (255, 255, 255))
    im.alpha_composite(face, (hx, hy + ring)); return im

def _default_font():
    for p in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", os.path.join(os.path.dirname(__file__), "..", "kannada", "fonts", "NotoSansKannada-700.ttf")):
        if os.path.exists(p): return p
    return None


def _native(ch): o = ord(ch); return 0x0900 <= o <= 0x097F or 0x0C80 <= o <= 0x0CFF or ch in "\u200c\u200d"
def _runs(txt):
    out = []
    for ch in txt:
        k = _native(ch) if ch != " " else (out[-1][0] if out else False)
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out
def _fp(fonts, kind, native):
    if native: return fonts[kind]
    return fonts.get("latin_" + kind) or fonts.get("latin") or fonts[kind]
def _w(txt, fonts, kind, size):
    return sum(_font(_fp(fonts, kind, k), size if k else int(size * .94)).getlength(s) for k, s in _runs(txt))
def _fitsz(txt, fonts, kind, size, maxw, lo=18):
    while size > lo and _w(txt, fonts, kind, size) > maxw: size -= 2
    return size
def _t(d, x, y, txt, fonts, kind, size, fill, anchor="ms"):
    """one baseline for native + Latin runs (Kannada/Devanagari font for the script, Latin font for digits/Latin/punctuation)"""
    w = _w(txt, fonts, kind, size)
    if anchor == "ms": x -= w / 2
    for k, s in _runs(txt):
        f = _font(_fp(fonts, kind, k), size if k else int(size * .94)); d.text((x, y), s, font=f, fill=fill, anchor="ls"); x += f.getlength(s)

def _bg(size):
    W, H = size; a = np.linspace(0, 1, H)[:, None, None]
    g = (np.array(NAVY) * (1 - a) + np.array(NAVY2) * a) * np.ones((H, W, 3)); im = Image.fromarray(g.astype("uint8")).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    for x in range(0, W, 60): d.line((x, 0, x, H), fill=(255, 255, 255, 10))
    for y in range(0, H, 60): d.line((0, y, W, y), fill=(255, 255, 255, 10))
    d.rectangle((0, 0, W, 10), fill=COL["red"] + (255,)); return im

def _ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def _header(im, title, sub, fonts, W):
    d = ImageDraw.Draw(im)
    _t(d, W / 2, 150, title, fonts, "title", _fitsz(title, fonts, "title", 74, W - 120, 40), (255, 255, 255))
    if sub: _t(d, W / 2, 210, sub, fonts, "body", _fitsz(sub, fonts, "body", 38, W - 160, 24), COL["gold"])

def _footer(im, footer, credit, fonts, W, H):
    d = ImageDraw.Draw(im)
    if credit: _t(d, W / 2, H - 92, credit, fonts, "body", _fitsz(credit, fonts, "body", 26, W - 100, 16), (190, 200, 220))
    if footer: _t(d, W / 2, H - 40, footer, fonts, "body", _fitsz(footer, fonts, "body", 30, W - 100, 18), (255, 255, 255))

def poll_card(people, title, sub, footer, credit, fonts, size=(1080, 1350), p=1.0):
    """result bars carried by human icons: bar height = value, the person's icon sits on top of their bar"""
    W, H = size; im = _bg(size); _header(im, title, sub, fonts, W); d = ImageDraw.Draw(im)
    n = len(people); top, base = 330, H - 250; pad = 60; gap = 26; cw = (W - 2 * pad - gap * (n - 1)) // n; iw = min(cw, 210)
    mx = max(float(x.get("value", 0)) for x in people) or 1
    d.line((pad, base, W - pad, base), fill=(255, 255, 255, 90), width=3)
    for i, x in enumerate(people):
        pj = _ease(p * 1.3 - i * 0.1); col = _c(x.get("color", "gold")); cx = pad + i * (cw + gap) + cw // 2
        bh = int((base - top - iw * 1.12 - 70) * float(x.get("value", 0)) / mx * pj) + 10; by = base - bh
        d.rounded_rectangle((cx - cw // 2 + 8, by, cx + cw // 2 - 8, base), 16, fill=col + (235,))
        ic = human_icon(x, iw, col, fonts); im.alpha_composite(ic, (cx - iw // 2, by - ic.height + int(ic.height * 0.34)))
        lab = x.get("label") or f"{x.get('value', 0):g}"
        _t(d, cx, by + 52, lab, fonts, "title", _fitsz(lab, fonts, "title", 44, cw, 26), (10, 18, 40) if col in (COL["gold"], COL["green"], COL["white"]) else (255, 255, 255))
        nm = x.get("name", ""); _t(d, cx, base + 44, nm, fonts, "body", _fitsz(nm, fonts, "body", 32, cw + gap - 4, 18), (255, 255, 255))
    _footer(im, footer, credit, fonts, W, H); return im.convert("RGB")

def grid_card(people, title, sub, footer, credit, fonts, size=(1080, 1350), tag_key="tag"):
    """equal human icons in a grid (top-5 question, nominations, captain, who is in the house); optional tag chip under each name"""
    W, H = size; im = _bg(size); _header(im, title, sub, fonts, W); d = ImageDraw.Draw(im)
    n = len(people); cols = 3 if n > 4 else 2 if n > 2 else n; rows = math.ceil(n / cols); top, bot = 270, H - 190
    cw = (W - 100) // cols; chh = (bot - top) // rows; iw = min(int(cw * 0.62), int(chh * 0.66))
    for i, x in enumerate(people):
        r, c = divmod(i, cols); k = cols if r < rows - 1 else n - (rows - 1) * cols
        x0 = (W - k * cw) // 2 + c * cw + cw // 2 if r == rows - 1 else 50 + c * cw + cw // 2; y0 = top + r * chh
        col = _c(x.get("color", "gold")); ic = human_icon(x, iw, col, fonts); im.alpha_composite(ic, (x0 - iw // 2, y0 + 6))
        nm = x.get("name", ""); _t(d, x0, y0 + 6 + ic.height + 40, nm, fonts, "title", _fitsz(nm, fonts, "title", 40, cw - 14, 22), (255, 255, 255))
        tg = x.get(tag_key)
        if tg:
            sz = _fitsz(tg, fonts, "body", 26, cw - 30, 16); tw = _w(tg, fonts, "body", sz) + 34; yy = y0 + 6 + ic.height + 58
            d.rounded_rectangle((x0 - tw / 2, yy, x0 + tw / 2, yy + 40), 20, fill=col + (255,)); _t(d, x0, yy + 28, tg, fonts, "body", sz, (10, 18, 40) if col in (COL["gold"], COL["green"], COL["white"]) else (255, 255, 255))
    _footer(im, footer, credit, fonts, W, H); return im.convert("RGB")


def draw_person_face(d, cx, base, s=1.0, col=(30, 44, 80), rim=(245, 183, 10), helmet=False, ang=0.0, photo=None, precropped=True, bonus=1.2):
    """DROP-IN for the Bigg Boss video scripts' person(): same human silhouette (head + shoulders, coloured rim) but the head
    holds the person's face photo (circle) instead of an empty head. d = ImageDraw on an RGB/RGBA PIL image. ang rotates the whole figure.
    A person without a photo is an ERROR (Vijay 10 Dec: 'there will never be a case where no photo') - the caller must fetch/crop it."""
    if not photo or not os.path.exists(photo): raise FileNotFoundError(f"no face photo for this person: {photo} (fetch the official still, crop to shorts/bigg_boss/faces/<slug>.jpg)")
    ca, sa = math.cos(ang), math.sin(ang)
    rot = lambda x, y: (cx + x * ca - y * sa, base + x * sa + y * ca)
    body = [rot(x * s, y * s) for x, y in [(-70, 0), (-62, -150), (-40, -190), (40, -190), (62, -150), (70, 0)]]
    d.polygon(body, fill=col, outline=rim)
    hx, hy = rot(0, -235 * s); r = 44 * s * bonus
    ring = max(3, int(5 * s)); R = int(r + ring)
    im = d._image
    fc = face_circle(photo, int(2 * r), precropped=precropped)
    if ang: fc = fc.rotate(-math.degrees(ang), resample=Image.BICUBIC, expand=False)
    # rim ring (supersampled) then the face
    big = Image.new("RGBA", (2 * R * 3, 2 * R * 3), (0, 0, 0, 0)); ImageDraw.Draw(big).ellipse((0, 0, big.width - 1, big.height - 1), fill=tuple(rim) + (255,))
    rg = big.resize((2 * R, 2 * R), Image.LANCZOS)
    if im.mode == "RGBA": im.alpha_composite(rg, (int(hx - R), int(hy - R))); im.alpha_composite(fc, (int(hx - r), int(hy - r)))
    else: im.paste(rg.convert("RGB"), (int(hx - R), int(hy - R)), rg); im.paste(fc.convert("RGB"), (int(hx - r), int(hy - r)), fc)
    if helmet:
        d.chord((hx - r - 6 * s, hy - r - 8 * s, hx + r + 6 * s, hy + r * 0.9), 180, 360, fill=(225, 29, 46), outline=(255, 255, 255), width=max(2, int(3 * s)))
