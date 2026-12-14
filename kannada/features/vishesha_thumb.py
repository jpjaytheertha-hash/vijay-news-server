"""ವಿಎನ್‌ಎನ್ ವಿಶೇಷ thumbnails: python3 vishesha_thumb.py PHOTO.jpg OUT.jpg "HOOK LINE 1" "HOOK LINE 2 (gold)" "CHIP" [--face-x 0.5]
1280x720: real official photo on the right, huge Kannada hook left, number chip, VNN logo, series tag. Text never over the face."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw
import gfx_cards as g, thumbs as t
photo, out, l1, l2, chip = sys.argv[1:6]
fx = float(sys.argv[sys.argv.index('--face-x') + 1]) if '--face-x' in sys.argv else 0.5
W, H = 1280, 720
im = Image.new('RGB', (W, H), g.NAVY); d = ImageDraw.Draw(im)
ph = Image.open(photo).convert('RGB')
from PIL import ImageOps
im.paste(ImageOps.fit(ph, (600, 720), Image.LANCZOS, centering=(fx, 0.35)), (680, 0))
d.rectangle((676, 0, 680, H), fill=g.GOLD); d.rectangle((0, 0, 676, 10), fill=g.GOLD)
lg = t.logo(70)
if lg: im.paste(lg, (36, 28), lg)
g.text(d, 640, 52, 'ವಿಎನ್‌ಎನ್ ವಿಶೇಷ', 34, g.GOLD, 'r')
def fit(txt, size, w):
    while g.tw(d, txt, size) > w and size > 40: size -= 4
    return size
s1 = fit(l1, 118, 610); s2 = fit(l2, 118, 610)
g.text(d, 36, 250, l1, s1, g.WHITE); g.text(d, 36, 250 + int(max(s1, s2) * 1.25), l2, s2, g.GOLD)
cw = int(g.tw(d, chip, 64)) + 70
d.rounded_rectangle((36, 560, 36 + cw, 650), 20, fill=g.RED); g.text(d, 36 + cw / 2, 566, chip, 64, g.WHITE, 'm')
d.rectangle((0, H - 44, 676, H), fill=g.NAVY2)
g.text(d, 36, H - 40, '24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್ • @VNNKannada', 26, g.MUTE)
im.save(out, quality=92); print('saved', out)
