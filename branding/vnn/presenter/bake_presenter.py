"""Bake VNN overlay (rebrand-vnn bug + red/navy/gold lower third) onto a Canva presenter clip -> 1920x1080 25 fps,
original BGM bed.wav (0.22) under the voice; optional replacement voice (Kannada: channel Puck take) at a start time.
    python3 bake2.py LANG in.mp4 out.mp4 [voice.wav start_s]"""
import sys, subprocess, os
sys.path.insert(0, "/home/claude/vijay-news-server/kannada")
import brand as kb   # mixed Kannada/Latin text helper (fonts from kannada/fonts)
from PIL import Image, ImageDraw
H0 = os.path.dirname(os.path.abspath(__file__))
lang, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
voice = sys.argv[4] if len(sys.argv) > 4 else None; vstart = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
RED, NAVY, GOLD, WHITE = (226, 30, 46), (18, 36, 82), (245, 183, 10), (255, 255, 255)
W, H = 1920, 1080; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
b = Image.open(os.path.join(H0, f"bug_{lang}.png")).convert("RGBA"); b = b.resize((int(b.width * 62 / b.height), 62), Image.LANCZOS)
im.alpha_composite(b, (60, 40))
if lang == "english": tag, l1, l2 = "AI PRESENTER", "VNN – VIJAY NEWS NETWORK", "  •  ENGLISH"
else: tag, l1, l2 = "AI ನಿರೂಪಕ", "VNN – ವಿಜಯ್ ನ್ಯೂಸ್ ನೆಟ್‌ವರ್ಕ್", "  •  ಕನ್ನಡ"
sc = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
tw = int(kb.mixed_text(sc, 0, 50, tag, 26, WHITE)) + 44
w1 = kb.mixed_text(sc, 0, 50, l1, 36, WHITE); w2 = kb.mixed_text(sc, 0, 50, l2, 36, GOLD); lw = int(w1 + w2) + 80
x0, y0 = 120, H - 235
d.rectangle((x0, y0, x0 + tw, y0 + 46), fill=RED); kb.mixed_text(d, x0 + 22, y0 + 34, tag, 26, WHITE)
d.rectangle((x0, y0 + 46, x0 + lw, y0 + 120), fill=NAVY + (240,)); d.rectangle((x0, y0 + 46, x0 + 10, y0 + 120), fill=RED)
kb.mixed_text(d, x0 + 38, y0 + 97, l1, 36, WHITE); kb.mixed_text(d, x0 + 38 + w1, y0 + 97, l2, 36, GOLD)
ov = os.path.join(H0, f"overlay_{lang}.png"); im.save(ov)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
ins = ["-i", src, "-loop", "1", "-i", ov, "-stream_loop", "-1", "-i", os.path.join(H0, "bed.wav")]
if voice:
    ins += ["-i", voice]
    va = f"[3:a]aresample=44100,aformat=channel_layouts=stereo,adelay={int(vstart*1000)}|{int(vstart*1000)},apad,volume=1.25[va];"
else:
    va = "[0:a]aresample=44100,aformat=channel_layouts=stereo[va];"
fc = (f"[0:v]fps=25,scale={W}:{H}:flags=lanczos,setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p[vo];" + va +
      f"[2:a]aresample=44100,volume=0.22,afade=t=in:d=0.4,afade=t=out:st={dur-0.5:.2f}:d=0.5[bg];"
      f"[va][bg]amix=inputs=2:duration=longest:normalize=0,afade=t=out:st={dur-0.15:.2f}:d=0.15,alimiter=limit=0.95[ao]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", dst], check=True)
print("ok", dst, dur)
