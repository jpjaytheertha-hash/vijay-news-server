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
import urllib.parse, urllib.request
def pixabay(q, i=0):
    key = os.environ.get("PIXABAY", "")
    if not key: return None
    try:
        u = "https://pixabay.com/api/?" + urllib.parse.urlencode({"key": key, "q": q, "orientation": "vertical", "image_type": "photo", "per_page": 8, "safesearch": "true", "min_height": 1400})
        UA = {"User-Agent": "Mozilla/5.0 (VNN reels)"}
        hits = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30)).get("hits", [])
        if len(hits) <= i: return None
        dest = f"reels_work/px_{hits[i]['id']}.jpg"; os.makedirs("reels_work", exist_ok=True)
        open(dest, "wb").write(urllib.request.urlopen(urllib.request.Request(hits[i]["largeImageURL"], headers=UA), timeout=60).read()); print("pixabay", q, hits[i]["id"], flush=True); return dest
    except Exception as e: print("pixabay failed", q, str(e)[:80], flush=True); return None
PXQ = {"thukral": ["office building lobby", "boardroom meeting table"], "muse": ["smartphone artificial intelligence", "brussels belgium"],
       "auto": ["auto rickshaw india", "gold jewellery necklace"], "techm": ["software engineers office", "data network technology"]}
os.makedirs("reels_out", exist_ok=True); fails = 0
for name, scenes in SCENES.items():
    pics = [pixabay(q) for q in PXQ[name]]; pics = [p for p in pics if p]; credit = "Representative visual • Pixabay"
    if len(pics) < 2:      # Gemini image (key in the repo secret) as a second try, labelled AI
        pics += [p for p in (ai_vis.make(ai_vis.prompt("", s), "reels_work", seed=3 + i * 11) for i, s in enumerate(scenes[:2 - len(pics)])) if p]; credit = "Representative / AI illustrative visual"
    print(name, "pictures:", len(pics), flush=True)
    if not pics: fails += 1; continue
    out = f"reels_out/{name}.mp4"
    subprocess.run([sys.executable, "reel_pics.py", f"reels_fix/{name}.json", out] + sum([["--pic", p] for p in pics], []) + ["--credit", credit], check=True)
    r = subprocess.run([sys.executable, "reelcut.py", "audit", out]); print(name, "audit rc", r.returncode, flush=True)
sys.exit(1 if fails else 0)
