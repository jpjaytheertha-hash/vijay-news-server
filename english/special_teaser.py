"""VNN Special teaser (Vijay, 6 Dec 2026 12:26: "have the special segment ad come every 30 mins once").
8 s, 1920x1080, 25 fps, 44.1 kHz stereo AAC (the live-stream format). Original music = music_endcard.py gold.
The time and title of the next Special are NOT baked in: the live scroller (server/stream.sh) carries them.
usage: python3 special_teaser.py out.mp4"""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, FPS, DUR = 1920, 1080, 25, 8.0
NAVY, RED, GOLD, WHITE = (11, 26, 58), (200, 16, 46), (255, 190, 20), (255, 255, 255)
F = lambda n, s: ImageFont.truetype(os.path.join(HERE, "fonts", n), s)
bebas, inter8, inter6 = F("bebas-neue-latin-400-normal.ttf", 250), F("inter-latin-800-normal.ttf", 50), F("inter-latin-600-normal.ttf", 38)
logo = Image.open(os.path.join(HERE, "branding", "vnn", "full_english_dark.png")).convert("RGBA")
logo = logo.resize((int(logo.width * 130 / logo.height), 130))
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def text_c(d, y, s, font, fill, a=1.0, spacing=0):
    w = d.textlength(s, font=font); d.text(((W - w) / 2, y), s, font=font, fill=fill + (int(255 * a),))
def frame(t):
    yy = np.linspace(0, 1, H)[:, None, None]
    bg = (np.array(NAVY)[None, None, :] * (1 - 0.55 * yy) + np.array((4, 9, 24))[None, None, :] * 0.55 * yy) * np.ones((H, W, 3))
    im = Image.fromarray(bg.astype("uint8")).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sweep = int((t / 3.0) * (W + 900) - 600)                    # light sweep on the hit
    if 1.0 <= t <= 4.0: d.polygon([(sweep, 0), (sweep + 220, 0), (sweep - 120, H), (sweep - 340, H)], fill=(255, 255, 255, 26))
    a = ease((t - 0.2) / 0.7); im.alpha_composite(logo, (int((W - logo.width) / 2), int(150 - 40 * (1 - a))))
    # red bar slides in, then the word SPECIAL (the hit at 1.0 s)
    bw = int(ease((t - 0.5) / 0.6) * 1100); d.rectangle([(W - bw) // 2, 360, (W + bw) // 2, 372], fill=RED + (255,))
    a = ease((t - 1.0) / 0.5); y = 390 + int(30 * (1 - a)); text_c(d, y, "VNN SPECIAL", bebas, WHITE, a)
    a = ease((t - 1.9) / 0.6); text_c(d, 690 + int(20 * (1 - a)), "ONE STORY  |  DEEP ANALYSIS  |  YOUR VIEWS", inter8, GOLD, a)
    a = ease((t - 3.0) / 0.6); text_c(d, 790, "Coming up on VNN English  -  watch the scroller for the time", inter6, WHITE, a * 0.92)
    a = ease((t - 4.0) / 0.6); text_c(d, 950, "www.vnn.media", inter8, WHITE, a * 0.9)
    f = ease((7.2 - t) / 0.8) if t > 7.2 else 1.0            # fade out
    im.alpha_composite(ov); out = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), im, f)
    return out.convert("RGB")
def main(out):
    tmp = tempfile.mkdtemp(); wav = os.path.join(tmp, "m.wav")
    subprocess.run([sys.executable, os.path.join(HERE, "music_endcard.py"), "gold", wav], check=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-t", str(DUR), "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", "50",
                           "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-af", "apad", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
if __name__ == "__main__": main(sys.argv[1])
