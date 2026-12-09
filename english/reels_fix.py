"""One-off (Vijay, 9 Dec 2026): rebuild plain-blue reels from AI scene pictures (stories with no official picture).
python3 reels_fix.py → reels_out/<name>.mp4 (each audited with reelcut.py audit)."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ai_vis; ai_vis.SIZE = (1080, 1920)
SCENES = {
 "thukral": ["glass lobby of a modern corporate office tower in New Delhi at dusk, policy and technology theme", "empty modern boardroom table with laptop and documents, Delhi skyline through the window at dusk"],
 "muse": ["hands holding a smartphone showing an abstract glowing AI assistant screen, blurred Brussels street at dusk", "glass European government quarter in Brussels at dusk, modern buildings, wide shot"],
 "auto": ["green and yellow auto-rickshaw parked outside a small-town bank branch in coastal Karnataka, warm evening light", "small red cloth purse with gold necklaces on a wooden counter, shallow depth of field"],
 "techm": ["rows of engineers working with laptops in a bright modern Indian IT office in Pune, wide shot, seen from behind", "glowing abstract network of data lines over a modern office floor, blue and orange light"],
}
os.makedirs("reels_out", exist_ok=True); fails = 0
for name, scenes in SCENES.items():
    pics = [ai_vis.make(ai_vis.prompt("", s), "reels_work", seed=3 + i * 11) for i, s in enumerate(scenes)]
    pics = [p for p in pics if p]
    print(name, "pictures:", len(pics), flush=True)
    if not pics: fails += 1; continue
    out = f"reels_out/{name}.mp4"
    subprocess.run([sys.executable, "reel_pics.py", f"reels_fix/{name}.json", out] + sum([["--pic", p] for p in pics], []) + ["--credit", "AI illustrative visual"], check=True)
    r = subprocess.run([sys.executable, "reelcut.py", "audit", out]); print(name, "audit rc", r.returncode, flush=True)
sys.exit(1 if fails else 0)
