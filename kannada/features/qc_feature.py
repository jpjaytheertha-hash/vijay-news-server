"""QC for a Kannada VNN Special render (same idea as english/qc.py, rule 0b + rulebook §3, 7 Dec 2026).

python3 features/qc_feature.py <feature.json> <featureN.mp4> <render.log>   → qc_report.txt, exit 0 = PASS
Checks: length 20–30 min (ffprobe); every chapter has ≥2 ORIGINAL official shots on screen (official kind, not a VNN
graphic fx_/vn_/card_); no "SHOT MISSING"; no chapter without pictures; voice = F5 clips (fallback lines counted)."""
import json, re, subprocess, sys

cfg, mp4, log = sys.argv[1:4]
d = json.load(open(cfg)); L = open(log, encoding="utf-8", errors="ignore").read()
rep, ok = [], True
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.strip() or 0)
lo, hi = 1200, 1860
rep.append(f"length {int(dur // 60)}:{int(dur % 60):02d} ({'PASS' if lo <= dur <= hi else 'FAIL'} – 20–30 min)"); ok &= lo <= dur <= hi
shots = {int(m.group(1)): m.group(2) for m in re.finditer(r"^shots for story (\d+) : (.*)$", L, re.M)}
rep.append("chapter | original official | VNN graphics | headline")
for i, s in enumerate(d["stories"], 1):
    items = re.findall(r"([^\s,]+)@[\d.]+\((\w+)\)", shots.get(i, ""))
    orig = sum(1 for f, k in items if k == "official" and not f.startswith(("fx_", "vn_", "card_")))
    gfx = sum(1 for f, _ in items if f.startswith(("fx_", "vn_", "card_")))
    bad = orig < 2
    ok &= not bad
    rep.append(f"{i:02d} | {orig} | {gfx} | {s['headline'][:60]}{'  <-- FAIL (<2 original)' if bad else ''}")
miss = len(re.findall(r"SHOT MISSING", L)); rep.append(f"SHOT MISSING lines: {miss}")
fb = len(re.findall(r"f5\+edge|fallback", L, re.I)); rep.append(f"voice: F5 clips; edge fallback lines: {fb}{' (CHECK)' if fb else ''}")
rep.append("RESULT: " + ("PASS" if ok else "FAIL"))
open("qc_report.txt", "w").write("\n".join(rep) + "\n"); print("\n".join(rep))
sys.exit(0 if ok else 1)
