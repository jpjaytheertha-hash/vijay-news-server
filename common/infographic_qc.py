#!/usr/bin/env python3
"""infographic QC: renders every infographic of a bulletin json over a real picture/clip frame (or gradient) with the channel's real fonts
usage (from repo root): python3 common/infographic_qc.py <english|kannada>/<file>.json  -> /tmp/ig_qc/*.jpg (LOOK at them) ; exit 1 if a spec is invalid"""
import sys, os, json, importlib
f = os.path.abspath(sys.argv[1]); ch = os.path.basename(os.path.dirname(f)); root = os.path.dirname(f)
sys.path.insert(0, os.path.join(root, "..", "common")); os.chdir(root); sys.path.insert(0, root)
import infographic; mb = importlib.import_module("make_bulletin")
from PIL import Image
H = {"draw_text": mb.draw_text, "text_w": mb.text_w}
if hasattr(mb, "stat_draw"): H.update(stat_draw=mb.stat_draw, stat_w=mb.stat_w)
d = json.load(open(f)); os.makedirs("/tmp/ig_qc", exist_ok=True); bad = 0; n = 0
for i, s in enumerate(d["stories"], 1):
    for k, sp in enumerate(s.get("infographics") or []):
        r = infographic.valid(sp)
        if r: print(f"FAIL S{i}.{k} {r}"); bad += 1; continue
        bg = Image.new("RGBA", (1920, 1080), (60, 70, 90, 255))
        for sh in s.get("shots") or []:
            im = sh.get("image", "")
            if im and not im.startswith("http") and not im.endswith(".mp4") and os.path.exists(im):
                bg = Image.open(im).convert("RGBA").resize((1920, 1080)); break
        for pr in (0.4, 1.0):
            fr = bg.copy(); infographic.frame(fr, sp, 1.0, pr, H, root); fr.convert("RGB").save(f"/tmp/ig_qc/S{i}_{k}_{int(pr*100)}.jpg", quality=88); n += 1
print(f"{n} frames in /tmp/ig_qc, {bad} invalid"); sys.exit(1 if bad else 0)
