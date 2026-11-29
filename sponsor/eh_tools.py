"""Earthen Hues promo helpers (run by .github/workflows/earthenhues-voice.yml)."""
import os, sys, json, urllib.request, urllib.parse
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "english"))
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) VijayNews/1.0"}

def voice(out):
    import tts
    lines = [l.strip() for l in open("sponsor/earthenhues_vo.txt") if l.strip()]
    items = [(f"L{i+1:02d}", l) for i, l in enumerate(lines)]
    try:
        tts.synth_batch(items, out, groups=[[k for k, _ in items]])
        print("puck lines ok", len(items))
    except Exception as e:
        print("puck batch FAILED", type(e).__name__, str(e)[:300])

def clips(out):
    key = os.environ.get("PIXABAY", "")
    for row in open("sponsor/earthenhues_clips.txt"):
        row = row.strip()
        if not row or not key: continue
        name, q, need = row.split("|"); need = need.split(",")
        try:
            u = "https://pixabay.com/api/videos/?" + urllib.parse.urlencode({"key": key, "q": q, "per_page": 40, "safesearch": "true", "video_type": "film"})
            hits = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60)).get("hits", [])
            ok = [h for h in hits if any(n in h.get("tags", "").lower() for n in need) and (h["videos"].get("large") or {}).get("width", 0) >= 1920 and h.get("duration", 0) >= 5]
            ok = ok or [h for h in hits if any(n in h.get("tags", "").lower() for n in need)]
            if not ok: print(name, "NO CLIP"); continue
            h = ok[0]; v = h["videos"]["large"] if (h["videos"].get("large") or {}).get("url") else h["videos"]["medium"]
            data = urllib.request.urlopen(urllib.request.Request(v["url"], headers=UA), timeout=120).read()
            open(os.path.join(out, f"clip_{name}.mp4"), "wb").write(data)
            open(os.path.join(out, "clips.txt"), "a").write(f"{name}|{h['id']}|{h['tags']}|{h['pageURL']}\n")
            print(name, h["id"], v.get("width"), h["tags"])
        except Exception as e:
            print(name, "FAILED", type(e).__name__, str(e)[:200])

if __name__ == "__main__":
    os.makedirs(sys.argv[2], exist_ok=True)
    {"voice": voice, "clips": clips}[sys.argv[1]](sys.argv[2])
