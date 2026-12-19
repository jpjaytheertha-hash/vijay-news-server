"""Thumbnails for VNN Kannada Specials (feature<N>.mp4) - same design as thumbs.py (bulletin stories),
reused for Specials since upload_specials.py has never generated/set them (bug found 19 Dec 2026).

Usage: python3 special_thumbs.py <slot> [<slot> ...]
Writes special_thumbs/t169_<slot>.jpg (1280x720, YouTube video thumbnail) for each slot,
using kannada/features/<slot>_*.json: feature.title_kn as headline, series tag, first story's photo.
"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import thumbs as T

OUT = os.path.join(HERE, "special_thumbs")


def best_still_shot(stories):
    """Prefer a real still JPG (never a video frame, which can land on an on-screen text graphic)
    across all of the feature's stories, in order; only fall back to a video frame if no still exists."""
    stills, vids = [], []
    for s in stories:
        for sh in s.get("shots") or []:
            img = sh.get("image") or ""
            if not img or not sh.get("credit") or sh.get("textimg") or os.path.basename(img).startswith("vn_"):
                continue
            (vids if ".mp4" in img.split("?")[0] else stills).append(sh)
    return stills[0] if stills else (vids[0] if vids else None)


def build(slot):
    path = glob.glob(os.path.join(HERE, "features", f"{slot}_*.json"))[0]
    d = json.load(open(path))
    feat = d["feature"]
    s0 = dict(d["stories"][0])  # section/tag/place chrome from the first story
    s0["headline"] = feat["title_kn"]
    s0["section"] = feat.get("series") or "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ"
    s0["tag"] = feat.get("series") or "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ"
    best = best_still_shot(d["stories"])
    s0["shots"] = [best] if best else []
    cdir = HERE
    photo, credit = T.pick_photo(s0, cdir)
    os.makedirs(OUT, exist_ok=True)
    out169 = os.path.join(OUT, f"t169_{slot}.jpg")
    out916 = os.path.join(OUT, f"t916_{slot}.jpg")
    T.t169(s0, photo, credit, out169)
    T.t916(s0, photo, credit, out916)
    print(slot, "photo" if photo else "NO PHOTO", "->", out169, out916, flush=True)
    return out169, out916


if __name__ == "__main__":
    slots = sys.argv[1:] or ["1", "2", "3", "4", "5", "6", "7"]
    for slot in slots:
        try:
            build(slot)
        except Exception as e:
            print(slot, "FAILED:", e, flush=True)
