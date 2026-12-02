"""Pronunciation check of the civic promo that is ON AIR (kannada/civic_promo.mp4), scene by scene.
Prints the scenes with issues (comma list) on the last line for the re-record step."""
import json, os, subprocess, civic_tts
STARTS = [0, 13.63, 19.53, 27.13, 33.0, 43.53, 49.87, 59.73, 70.63, 79.5, 88.0, 104.7, 116.87, 131.73, 143.8, 156.97]
key = open(os.path.expanduser("~/.vijaynews_gemini_key")).read().strip()
items = json.load(open("voice/civic_promo.json")); bad = []; rep = {}
for i, (k, text) in enumerate(items):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(STARTS[i]), "-to", str(STARTS[i + 1]), "-i", "civic_promo.mp4",
                    "-vn", "-ac", "1", f"/tmp/on_{k}.wav"], check=True)
    issues, model = civic_tts.check(f"/tmp/on_{k}.wav", text, key)
    rep[k] = issues; print(k, issues, model, flush=True)
    if issues: bad.append(k)
json.dump(rep, open("civic_baseline.json", "w"), ensure_ascii=False, indent=1)
print(",".join(bad))
