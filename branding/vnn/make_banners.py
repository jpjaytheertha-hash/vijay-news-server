"""VNN YouTube banners (2560x1440, everything important inside the 1546x423 safe area) and profile pictures (800x800)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); EX = os.path.join(HERE, "export")
OUT = sys.argv[1] if len(sys.argv) > 1 else EX
CRIMSON, CHAR, CHAR2, WHITE = (200, 16, 46), (24, 26, 30), (40, 43, 50), (255, 255, 255)
def font(n, s): return ImageFont.truetype(os.path.join(ROOT, "english", "fonts", n), s, layout_engine=ImageFont.Layout.RAQM)
def fit(p, h): im = Image.open(p).convert("RGBA"); return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

def banner(lang, tagline, tfont):
    W, H = 2560, 1440; im = Image.new("RGBA", (W, H), CHAR + (255,)); g = ImageDraw.Draw(im)
    for y in range(H): g.line((0, y, W, y), fill=tuple(int(CHAR[i] + (CHAR2[i] - CHAR[i]) * y / H) for i in range(3)) + (255,))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for k in range(-6, 26):   # faint diagonal broadcast lines
        x = k * 130; d.polygon([(x, H), (x + 34, H), (x + 34 + 820, 0), (x + 820, 0)], fill=(255, 255, 255, 7))
    d.polygon([(1960, 0), (2560, 0), (2560, 1440), (2360, 1440)], fill=CRIMSON + (235,))   # crimson band, right
    d.polygon([(1900, 0), (1935, 0), (2335, 1440), (2300, 1440)], fill=WHITE + (230,))
    d.polygon([(0, 1440), (0, 1150), (420, 1440)], fill=CRIMSON + (200,))
    im.alpha_composite(ov); d = ImageDraw.Draw(im)
    sx, sy, sw, sh = (W - 1546) // 2, (H - 423) // 2, 1546, 423          # safe area
    lk = fit(os.path.join(EX, f"vnn_{lang}_network_dark.png"), 250)
    if lk.width > sw - 40: lk = lk.resize((sw - 40, int(lk.height * (sw - 40) / lk.width)), Image.LANCZOS)
    im.alpha_composite(lk, ((W - lk.width) // 2, sy + 30))
    # tagline = list of (text, font) segments, centred on one baseline
    segs = tagline if isinstance(tagline, list) else [(tagline, tfont)]
    tw = sum(f.getlength(t_) for t_, f in segs); x = (W - tw) / 2; yb = sy + 30 + lk.height + 95
    for t_, f in segs: d.text((x, yb), t_, font=f, fill=(225, 228, 235), anchor="ls"); x += f.getlength(t_)
    return im.convert("RGB")

def profile(lang):
    return Image.open(os.path.join(EX, f"vnn_icon_1x1_{lang}.png")).convert("RGB").resize((800, 800), Image.LANCZOS)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    banner("english", "India & the World  •  Live 24x7  •  Accurate. Verified. Fast.", font("inter-latin-600-normal.ttf", 48)).save(os.path.join(OUT, "vnn_english_youtube_banner_2560x1440.jpg"), quality=92)
    K, I = font("NotoSansKannada-700.ttf", 50), font("inter-latin-600-normal.ttf", 48)
    banner("kannada", [("ರಾಜ್ಯ", K), ("  •  ", I), ("ದೇಶ", K), ("  •  ", I), ("ವಿದೇಶ", K), ("  •  ", I), ("24x7 ", I), ("ಲೈವ್ ಕನ್ನಡ ಸುದ್ದಿ", K)], None).save(os.path.join(OUT, "vnn_kannada_youtube_banner_2560x1440.jpg"), quality=92)
    for L in ("english", "kannada"): profile(L).save(os.path.join(OUT, f"vnn_{L}_youtube_profile_800.png"))
    print("ok")
