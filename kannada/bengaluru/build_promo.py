"""Build bnpromo.mp4 from promo_manifest.json: clips (scaled/trimmed, silent) -> concat -> BGM + voice mix.
Usage (from kannada/): python3 bengaluru/build_promo.py <voice.wav|mp3> <out.mp4>"""
import json, os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__))
voice, out = sys.argv[1], sys.argv[2]
m = json.load(open(os.path.join(D, "promo_manifest.json")))
W, H, FPS = m.get("width", 1920), m.get("height", 1080), m.get("fps", 25)
tmp = tempfile.mkdtemp(); parts = []; total = 0.0
def run(*a): subprocess.run(a, check=True)
for i, c in enumerate(m["clips"]):
    src = os.path.join(D, c["file"]); p = os.path.join(tmp, f"c{i}.mp4")
    run("ffmpeg", "-y", "-loglevel", "error", "-ss", str(c.get("start", 0)), "-t", str(c["dur"]), "-i", src, "-an",
        "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,fps={FPS},format=yuv420p",
        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", p)
    parts.append(p); total += float(c["dur"])
lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
vid = os.path.join(tmp, "v.mp4")
run("ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid)
fo = m.get("bgm_fade_out", 1.5); st = max(0, total - fo)
fc = (f"[1:a]atrim=0:{total},afade=t=in:d={m.get('bgm_fade_in',0.4)},afade=t=out:st={st}:d={fo},volume={m.get('bgm_volume',0.35)},"
      f"aformat=sample_rates=44100:channel_layouts=stereo[m];"
      f"[2:a]adelay={int(m.get('voice_delay',1.2)*1000)}|{int(m.get('voice_delay',1.2)*1000)},volume={m.get('voice_volume',1.6)},"
      f"aformat=sample_rates=44100:channel_layouts=stereo[v];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
run("ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", os.path.join(D, m["bgm"]), "-i", voice, "-filter_complex", fc,
    "-map", "0:v", "-map", "[a]", "-t", str(total), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2",
    "-movflags", "+faststart", out)
print("promo built:", out, round(total, 1), "s,", len(parts), "clip(s)")
