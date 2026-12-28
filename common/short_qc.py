#!/usr/bin/env python3
"""STRICT Reel/Short picture gate (Vijay, 28 Dec 2026 20:14 + 20:20: a Hasina Reel showed only zoomed flags/flowers; "make this rule very strict").
usage: python3 common/short_qc.py SHORT.mp4 [...]   -> exit 1 if any file FAILS.  Also importable: check(path) -> (ok, report).
Samples 6 frames across the Short and measures the picture zone (the middle of the 9:16 frame, above the headline scrim).
A frame with almost no detail (empty wall, sky, blur, a flat zoomed patch) FAILS - the news subject is not on screen.
This catches the worst cases only. It cannot know WHO is in the picture, so the human rule still applies before posting:
look at 3 frames (start, middle, end); the person/event of the headline must be visible in each."""
import subprocess, sys
import numpy as np
from PIL import Image

MIN_DETAIL = 6.0   # mean absolute pixel step in the picture zone; calibrated 28 Dec on live Shorts (empty wall 2.8-5.5, real pictures 7-19)

def _frames(path, n=6):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
    out = []
    for k in range(1, n + 1):
        t = d * k / (n + 2)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.1f}", "-i", path, "-frames:v", "1", "-vf", "scale=270:480", "/tmp/_shortqc.png"], check=True)
        out.append((t, np.array(Image.open("/tmp/_shortqc.png").convert("L"), dtype=float)))
    return out

def check(path):
    bad, rep = [], []
    for t, a in _frames(path):
        z = a[70:330, :]
        det = (np.abs(np.diff(z, axis=1)).mean() + np.abs(np.diff(z, axis=0)).mean()) / 2
        rep.append(f"{t:.0f}s={det:.1f}")
        if det < MIN_DETAIL: bad.append(f"{t:.0f}s")
    ok = not bad
    return ok, ("PASS" if ok else f"FAIL (no visible subject / too little detail at {', '.join(bad)})") + "  [" + " ".join(rep) + "]"

if __name__ == "__main__":
    rc = 0
    for f in sys.argv[1:]:
        ok, r = check(f); print(f"{f}: {r}"); rc |= (not ok)
    sys.exit(rc)
