"""VNN – Vijay News Network brand identity (rebrand from "Vijay News", Vijay 30 Nov 2026).

The logo is designed once as vectors (branding/vnn/build_logo.py -> SVG + PNG) and the PNG masters are committed in
branding/vnn/ of this channel folder. This module only scales those masters, so every render, Short, promo and card
shows exactly the same logo. Function names are unchanged so existing callers keep working:

  mark(s)                      square VNN icon (crimson, white VNN, charcoal band), s x s
  wordmark(h, kn=True, ...)    kn=True: corner-bug lockup  [VNN][ENGLISH]; kn=False: the VNN block alone
  bug(h)                       corner bug of height h  ("VNN" on small elements – Vijay 30 Nov)
  full(h, dark=True)           slate lockup: VNN ENGLISH over VIJAY NEWS NETWORK (intro and end slates)
  lockup(mark_size)            = full(mark_size)
Colours: red #E11D2E, navy #102452, gold #F5B70A, white (the current on-screen colours).
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
EDITION = "english"                      # this channel's edition (kannada/brand.py says "kannada")
NAME_EN = "VNN English"                 # on-screen / text name
NAME = "VNN English"
FULL_EN = "VNN – Vijay News Network"
FULL = "Vijay News Network"
WEBSITE = "https://www.vnn.media/"        # Vijay, 4 Dec 2026 18:09: website goes on every platform
EMAIL = "editor@vnn.media"                # Vijay, 4 Dec 2026 18:17: contact email on channel profiles
REBRAND_NOTE = "Vijay News is now VNN"           # shown for the first 4 weeks (end slate, descriptions)
REBRAND_NOTE_EN = "Vijay News is now VNN"
REBRAND_NOTE_UNTIL = "2026-12-28"        # 4 weeks from the 30 Nov 2026 rebrand; after this date the note disappears

# legacy colour names kept for callers that import them
RED_A, RED_B, GOLD, WHITE = (200, 16, 46), (165, 13, 38), (255, 190, 20), (255, 255, 255)
CRIMSON, CHARCOAL = (200, 16, 46), (35, 38, 43)

_cache = {}
def _master(name):
    if name not in _cache:
        _cache[name] = Image.open(os.path.join(HERE, "branding", "vnn", name + ".png")).convert("RGBA")
    return _cache[name]

def _h(im, h):
    h = max(1, int(round(h)))
    return im.resize((max(1, int(round(im.width * h / im.height))), h), Image.LANCZOS)

def rebrand_note_active(today=None):
    import datetime as _d
    today = today or _d.date.today().isoformat()
    return today <= REBRAND_NOTE_UNTIL

def mark(s):
    """Square VNN icon, s x s px."""
    return _master("icon").resize((int(s), int(s)), Image.LANCZOS)

def bug(h):
    """Corner bug  [VNN][ENGLISH], height h px."""
    return _h(_master(f"bug_{EDITION}"), h)

def full(h, dark=True, edition=True):
    """Slate lockup with VIJAY NEWS NETWORK underneath, height h px (dark=True: white text for dark backgrounds)."""
    n = f"full_{EDITION}_{'dark' if dark else 'light'}" if edition else f"full_{'dark' if dark else 'light'}"
    return _h(_master(n), h)

def wordmark(h, kn=True, kn_text=None):
    """Old API. h = the old cap height; the old wordmark was ~1.42*h tall – the new one keeps that height so
    layouts do not move. kn=True -> bug with edition, kn=False -> VNN block only."""
    return _h(_master(f"bug_{EDITION}" if kn else "primary"), h * 1.42)

def lockup(mark_size):
    return full(mark_size)

if __name__ == "__main__":
    os.makedirs("chk", exist_ok=True)
    sheet = Image.new("RGBA", (1600, 900), (14, 15, 18, 255))
    sheet.alpha_composite(mark(300), (60, 60)); sheet.alpha_composite(full(260), (420, 80))
    sheet.alpha_composite(bug(64), (60, 420)); sheet.alpha_composite(wordmark(30), (60, 520)); sheet.alpha_composite(wordmark(46, kn=False), (60, 600))
    light = Image.new("RGBA", (1600, 230), (244, 244, 242, 255)); light.alpha_composite(full(180, dark=False), (60, 25))
    sheet.alpha_composite(light, (0, 670))
    sheet.convert("RGB").save("chk/logo_sheet.png")


# Vijay, 30 Nov 13:06: "wherever we use VNN, we must use same font logo, colour etc." – on screen the word VNN is
# never typed in a plain font: it is always the VNN logo block itself. logo_text() draws a line of text in which
# every "VNN" is the red VNN block (same artwork as the bug), the rest in the channel font.
def logo_text(text, size, fill=(255, 255, 255, 255), weight=800):
    from PIL import ImageDraw, ImageFont
    import re as _re
    f = ImageFont.truetype(os.path.join(HERE, "fonts", f"inter-latin-{weight}-normal.ttf"), int(size))
    parts = [p for p in _re.split(r"(VNN)", text) if p]
    blk_h = int(size * 0.98); blk = _h(_master("primary"), blk_h)
    gap = int(size * 0.18); asc = int(size * 0.95); H = int(size * 1.3)
    widths = [blk.width if p == "VNN" else int(f.getlength(p)) for p in parts]
    W = sum(widths) + gap * 2 * sum(1 for p in parts if p == "VNN") + 4
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 0
    for p, w in zip(parts, widths):
        if p == "VNN":
            x += gap if x else 0
            im.alpha_composite(blk, (int(x), int(asc - blk_h * 0.86))); x += w + gap
        else:
            d.text((x, asc), p, font=f, fill=fill, anchor="ls"); x += w
    return im.crop((0, 0, max(1, int(x)), H))
