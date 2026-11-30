"""VNN – Vijay News Network brand (Vijay, 30 Nov 2026: rebrand from "Vijay News" to "VNN").
Every on-air logo is a resize of the master PNGs in branding/vnn/ (made by branding/vnn/make_logo.py at the repo
root), so the bug, slates, Shorts and promos match the published logo files exactly. Colours: crimson, charcoal, white.
API kept from the old brand.py: mark(s), wordmark(h, kn=True), lockup(s); new: bug(h), slate(h), primary(h)."""
from PIL import Image, ImageDraw
import os

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(HERE, "branding", "vnn")
LANG = "ENGLISH"                      # this channel's language tab
CHANNEL = "VNN English"                # on-screen channel name
CRIMSON, CRIMSON_D, CHARCOAL, WHITE = (200, 16, 46), (158, 11, 34), (30, 32, 36), (255, 255, 255)
RED_A, RED_B, GOLD = CRIMSON, CRIMSON_D, WHITE     # old names still imported by some scripts
_cache = {}

def _load(name):
    if name not in _cache: _cache[name] = Image.open(os.path.join(V, name)).convert("RGBA")
    return _cache[name]

def _h(name, h):
    im = _load(name); return im.resize((max(1, int(im.width * h / im.height)), int(h)), Image.LANCZOS)

def mark(s):
    """Square VNN icon (crimson tile, white VNN), s x s, softly rounded corners."""
    im = _load("vnn_icon_1x1.png").resize((s, s), Image.LANCZOS)
    m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, s - 1, s - 1), int(s * .08), fill=255)
    im.putalpha(Image.composite(im.getchannel("A"), m, m)); return im

def primary(h):
    """The crimson VNN block, h px high."""
    return _h("vnn_primary_dark.png", h)

def bug(h=64):
    """Corner bug: VNN + language tab (dark-background colours), h px high."""
    return _h(f"vnn_{LANG.lower()}_dark.png", h)

def slate(h):
    """Intro / end-slate lockup: VNN + language tab with 'VIJAY NEWS NETWORK' underneath; h = total height."""
    return _h(f"vnn_{LANG.lower()}_network_dark.png", h)

def wordmark(h, kn=True, kn_text=None):
    """Old call sites: with kn → the language lockup (same height as the old wordmark+tag, ~2.25 h);
    kn=False → the plain VNN block (~1.42 h)."""
    return bug(int(h * 2.0)) if kn else primary(int(h * 1.42))

def lockup(mark_size):
    return slate(mark_size)

# ---------------------------------------------------------------- text helpers
import re as _re, datetime as _dt
from PIL import ImageFont
NETWORK = "VIJAY NEWS NETWORK"
# Vijay, 30 Nov 2026: for the first 4 weeks the end slate and descriptions carry this line
TRANSITION = "Vijay News is now VNN"
TRANSITION_UNTIL = "2026-12-28"

def transition_on(today=None):
    today = today or (_dt.datetime.utcnow() + _dt.timedelta(hours=5, minutes=30)).date()
    return today.isoformat() <= TRANSITION_UNTIL

def network_text(h, color=WHITE, extra=""):
    """'VIJAY NEWS NETWORK' (+ optional ' • ENGLISH'), tracked caps, h px cap height-ish."""
    f = ImageFont.truetype(os.path.join(HERE, "fonts", "inter-latin-600-normal.ttf"), int(h * 1.35))
    s = NETWORK + (("  •  " + extra) if extra else ""); sp = int(h * .32)
    W = int(sum(f.getlength(c) for c in s) + sp * (len(s) - 1)) + 4
    im = Image.new("RGBA", (W, int(h * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 0
    for c in s:
        d.text((x, int(h * 1.25)), c, font=f, fill=color, anchor="ls"); x += f.getlength(c) + sp
    return im

OLD_NAMES = [(r"(?i)welcome to vijay news( english)?", "welcome to VNN English"),
             (r"(?i)vijay news english", "VNN English"),
             (r"(?i)\bvijay news\b(?! network)", "VNN"),
             (r"#VijayNews(English)?\b", "#VNNEnglish")]

def rebrand(t):
    """Safety net: any old channel name in a bulletin text (intro, headline, body) becomes the VNN wording, so an
    edition written from an old template still says VNN on air."""
    if not isinstance(t, str): return t
    for a, b in OLD_NAMES: t = _re.sub(a, b, t)
    return t

if __name__ == "__main__":
    sheet = Image.new("RGBA", (1600, 900), CHARCOAL + (255,))
    sheet.alpha_composite(mark(300), (80, 80)); sheet.alpha_composite(slate(300), (450, 80))
    sheet.alpha_composite(bug(64), (80, 500)); sheet.alpha_composite(primary(140), (80, 620))
    os.makedirs("chk", exist_ok=True); sheet.convert("RGB").save("chk/logo_sheet.png")
