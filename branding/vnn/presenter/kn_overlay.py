"""VNN Kannada presenter overlay, same design as the approved English clip (bug top-left; red tab + navy lower third).
  python3 branding/vnn/presenter/kn_overlay.py out.png"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(R, "..", "..", "..", "kannada")
sys.path.insert(0, K); import brand
F = lambda n, s: ImageFont.truetype(os.path.join(K, "fonts", n), s, layout_engine=ImageFont.Layout.RAQM)
RED, NAVY, GOLD, WHITE = (226, 30, 46), (18, 36, 82), (245, 183, 10), (255, 255, 255)
def mixed(d, x, y, text, size, fill, bold=True, draw=True):
    """Kannada runs in Noto Sans Kannada, the rest in Inter, one baseline. Returns the width."""
    fk = F("NotoSansKannada-700.ttf" if bold else "NotoSansKannada-400.ttf", size); fl = F("inter-latin-800-normal.ttf", size)
    runs = []
    for ch in text:
        k = ("ಀ" <= ch <= "೿" or ch in "‌‍") if ch != " " else (runs[-1][0] if runs else False)
        if runs and runs[-1][0] == k: runs[-1][1] += ch
        else: runs.append([k, ch])
    x0 = x
    for k, t in runs:
        f = fk if k else fl
        if draw: d.text((x, y), t, font=f, fill=fill, anchor="ls")
        x += f.getlength(t)
    return x - x0
W, H = 1920, 1080; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
b = brand.bug(62); im.alpha_composite(b, (60, 40))
tag, l1, l2 = "AI ನಿರೂಪಕ", "VNN – ವಿಜಯ್ ನ್ಯೂಸ್ ನೆಟ್‌ವರ್ಕ್", "  •  ಕನ್ನಡ"
tw = int(mixed(d, 0, 0, tag, 28, WHITE, draw=False)) + 44
w1 = mixed(d, 0, 0, l1, 38, WHITE, draw=False); w2 = mixed(d, 0, 0, l2, 38, GOLD, draw=False); lw = int(w1 + w2) + 80
x0, y0 = 120, H - 235
d.rectangle((x0, y0, x0 + tw, y0 + 46), fill=RED); mixed(d, x0 + 22, y0 + 34, tag, 28, WHITE)
d.rectangle((x0, y0 + 46, x0 + lw, y0 + 120), fill=NAVY + (240,)); d.rectangle((x0, y0 + 46, x0 + 10, y0 + 120), fill=RED)
mixed(d, x0 + 38, y0 + 97, l1, 38, WHITE); mixed(d, x0 + 38 + w1, y0 + 97, l2, 38, GOLD)
im.save(sys.argv[1]); print("overlay", sys.argv[1])
