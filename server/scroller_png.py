"""Top scroller strip for the Kannada stream as a PNG (Vijay, 6 Dec 2026: "the scroller on the top ... is in English").
ffmpeg's drawtext cannot shape Kannada (vowel signs/conjuncts come out wrong – checked 6 Dec), so the strip is drawn here with
Pillow + raqm, which shapes it correctly, and server/stream.sh overlays it (smooth 6 px/frame scroll, time-of-day window).
Kannada letters use Noto Sans Kannada Bold, everything else (digits, | , ? % www) Inter ExtraBold.
Usage: python3 server/scroller_png.py out.png "text"   (exit 1 on any problem: stream.sh then shows no scroller)"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, features
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KN = ImageFont.truetype(f"{R}/fonts/NotoSansKannada-700.ttf", 30)
LA = ImageFont.truetype(f"{R}/english/fonts/inter-latin-800-normal.ttf", 28)
def is_kn(c): return "ಀ" <= c <= "೿" or c in "‌‍"
def runs(t):
    out = []
    for c in t:
        k = is_kn(c) or (c == " " and out and out[-1][0])
        if out and out[-1][0] == k: out[-1][1].append(c)
        else: out.append((k, [c]))
    return [(k, "".join(cs)) for k, cs in out]
def main(out, text):
    if not features.check("raqm"): raise SystemExit("no raqm: Kannada would be mis-shaped")
    rs = runs(text); PAD = 16; H = 58
    ws = [ (KN if k else LA).getlength(t) for k, t in rs ]
    W = int(sum(ws)) + 2 * PAD
    im = Image.new("RGBA", (W, H), (0xE1, 0x1D, 0x2E, 242)); d = ImageDraw.Draw(im); x = PAD
    for (k, t), w in zip(rs, ws):
        f = KN if k else LA
        d.text((x, H // 2), t, font=f, fill=(255, 255, 255, 255), anchor="lm"); x += w
    im.save(out)
if __name__ == "__main__":
    try: main(sys.argv[1], sys.argv[2])
    except SystemExit: raise
    except Exception as e: print("scroller_png failed:", e); sys.exit(1)
