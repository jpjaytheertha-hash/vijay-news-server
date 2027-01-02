#!/usr/bin/env python3
"""auto_social.py – publish every on-air English story as a reel on Facebook (VNN English Page) and Instagram (@vnnenglish)
from GitHub Actions, through the Graph API – no Mac, no Chrome, no folders.

Builds each story's full-bleed 9:16 reel exactly like auto_yt.py (cut from the live bulletin -> vertical.py story), stores it
as an asset of the public release `english-social` (so Meta can fetch it by URL), then:
  Instagram: media(REELS, video_url, caption, share_to_feed) -> wait FINISHED -> media_publish
  Facebook : video_reels start -> hosted file_url upload -> finish PUBLISHED
State: english/social/cloud_posted.json  { "<headline key>": {"ig": id, "fb": id, "time": ...} }  (committed by the workflow).
Dry run (default) builds + checks, posts nothing.   python3 auto_social.py [--post] [--max 6] [--only N]
Env: FB_PAGE_TOKEN (system-user token), FB_PAGE_ID, IG_USER_ID, GH_TOKEN.
"""
import argparse, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import auto_yt as Y

GRAPH = "https://graph.facebook.com/v21.0"
STATE = os.path.join(HERE, "social", "cloud_posted.json")
REPO = Y.REPO
REL_TAG = "english-social"
LIVE = Y.LIVE


def key(s): return re.sub(r"\W+", " ", s["headline"].lower()).strip()[:60]


def call(method, url, data=None, headers=None, timeout=120):
    body = urllib.parse.urlencode(data).encode() if isinstance(data, dict) else data
    req = urllib.request.Request(url, body, headers or {}, method=method)
    try:
        return json.load(urllib.request.urlopen(req, timeout=timeout))
    except urllib.error.HTTPError as e:
        raise RuntimeError("HTTP %s %s" % (e.code, e.read().decode()[:300]))


def caption(s, ig):
    head = s["headline"].strip(); body = re.sub(r"\s+", " ", s.get("body", "")).strip()
    summ = " ".join(re.split(r"(?<=[.!?]) ", body)[:2]); place = s.get("place") or ""
    live = "🔴 Live link in bio 👆" if ig else "🔴 24x7 LIVE: " + LIVE
    tags = Y.hashtags(s)
    return "\n".join([head, "", summ] + (["Place: " + place] if place else []) +
                     ["", live, "VNN English (Vijay News Network) is fully AI-produced: AI voice; pictures from official sources as credited, "
                      "plus labelled representative visuals. Facts checked with 2+ reliable sources.", "A Vijay Melpal Production.", "", tags])


def ensure_release():
    r = subprocess.run(["gh", "api", f"repos/{REPO}/releases/tags/{REL_TAG}"], capture_output=True, text=True)
    if r.returncode != 0:
        subprocess.run(["gh", "api", f"repos/{REPO}/releases", "-f", f"tag_name={REL_TAG}", "-f", "name=English social reels (auto)",
                        "-F", "prerelease=true", "-f", "body=Reels handed to Meta by URL."], check=True, capture_output=True)


def publish_asset(path, name):
    ensure_release()
    import shutil; dst = os.path.join(os.path.dirname(os.path.abspath(path)), name); shutil.copyfile(path, dst)   # asset name = file name
    subprocess.run(["gh", "release", "upload", REL_TAG, dst, "--clobber", "-R", REPO], check=True)
    return f"https://github.com/{REPO}/releases/download/{REL_TAG}/{name}"


def post_ig(ig, tok, url, cap, cover_url=None):
    p = {"media_type": "REELS", "video_url": url, "caption": cap, "share_to_feed": "true", "access_token": tok}
    if cover_url: p["cover_url"] = cover_url                      # designed cover with headline block (rule 4u)
    c = call("POST", f"{GRAPH}/{ig}/media", p)
    cid = c["id"]
    for _ in range(60):
        st = call("GET", f"{GRAPH}/{cid}?fields=status_code,status&access_token={tok}")
        if st.get("status_code") == "FINISHED": break
        if st.get("status_code") in ("ERROR", "EXPIRED"): raise RuntimeError("IG container " + json.dumps(st))
        time.sleep(10)
    else: raise RuntimeError("IG container timeout")
    return call("POST", f"{GRAPH}/{ig}/media_publish", {"creation_id": cid, "access_token": tok})["id"]


def post_fb(page, tok, url, cap):
    s = call("POST", f"{GRAPH}/{page}/video_reels", {"upload_phase": "start", "access_token": tok})
    vid = s["video_id"]
    up = call("POST", f"https://rupload.facebook.com/video-upload/v21.0/{vid}", b"", {"Authorization": "OAuth " + tok, "file_url": url})
    if not up.get("success", True): raise RuntimeError("FB upload " + json.dumps(up))
    for _ in range(40):
        st = call("GET", f"{GRAPH}/{vid}?fields=status&access_token={tok}").get("status", {})
        if st.get("uploading_phase", {}).get("status") == "complete" or st.get("video_status") in ("ready", "upload_complete"): break
        time.sleep(8)
    call("POST", f"{GRAPH}/{page}/video_reels", {"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
                                                  "description": cap, "access_token": tok})
    return vid


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--post", action="store_true"); ap.add_argument("--max", type=int, default=6)
    ap.add_argument("--only", type=int); a = ap.parse_args()
    tok = os.environ.get("FB_PAGE_TOKEN", "").strip(); page = os.environ.get("FB_PAGE_ID", "").strip(); ig = os.environ.get("IG_USER_ID", "").strip()
    if a.post and not tok: sys.exit("FB_PAGE_TOKEN missing")
    if tok:   # resolve the Page + Instagram from the token itself (secrets FB_PAGE_ID / IG_USER_ID are not trusted); never print the token
        acc = call("GET", f"{GRAPH}/me/accounts?fields=id,name,access_token,instagram_business_account&access_token={tok}").get("data", [])
        pg = [x for x in acc if x.get("id") == "1366649706543039" and x.get("name") == "VNN English"]
        if not pg or not pg[0].get("instagram_business_account"): sys.exit("VNN English Page / its Instagram not reachable with this token – stopping")
        page = pg[0]["id"]; ig = pg[0]["instagram_business_account"]["id"]; tok = pg[0].get("access_token") or tok
        mi = call("GET", f"{GRAPH}/{ig}?fields=id,username&access_token={tok}"); print("Facebook Page: VNN English", page, "| Instagram:", mi.get("username"))
        if mi.get("username") != "vnnenglish": sys.exit("wrong Instagram account – stopping")
    done = json.load(open(STATE)) if os.path.exists(STATE) else {}
    os.makedirs(Y.WORK, exist_ok=True); os.chdir(Y.WORK)
    status = Y.fetch(Y.REL + "/status.txt"); qc = Y.fetch(Y.REL + "/qc_report.txt")
    if "FAIL" in qc.splitlines()[0]: sys.exit("QC FAIL on the live render")
    sha = re.search(r"commit:\s*(\w+)", status).group(1)
    bj = json.loads(subprocess.check_output(["git", "-C", os.path.join(HERE, ".."), "show", f"{sha}:english/bulletin.json"]))
    stories = bj["stories"]; json.dump(bj, open("bulletin_render.json", "w"))
    # ORIGINAL-VISUALS GATE (Vijay, 14 Dec + 27 Dec 2026): post only stories with the story's OWN official visuals. status.txt lists each story's
    # visuals: shot_*.mp4 = official clip, shot_*.jpg = official photo (both ok), pxv_/pxp_ = stock (not original), cardv* = VNN cards only (never).
    vis = {}
    for m in re.finditer(r"visual for story (\d+)\s*:\s*(.+)", status):
        fl = [x.strip() for x in m.group(2).split(",")]
        vid = any(f.startswith("shot_") and f.endswith(".mp4") for f in fl); pho = any(f.startswith("shot_") and f.endswith(".jpg") for f in fl)
        vis[int(m.group(1))] = 2 if vid else (1 if pho else 0)
    print("original-video stories:", [k for k, v in vis.items() if v == 2], "| photo only:", [k for k, v in vis.items() if v == 1], "| HELD (no original):", [k for k, v in vis.items() if v == 0])
    todo = [i for i, s in enumerate(stories[:-1]) if key(s) not in done and (a.only is None or i + 1 == a.only) and vis.get(i + 1, 1) > 0]
    todo.sort(key=lambda i: -vis.get(i + 1, 1))   # official video first, then official photo
    print("render", sha, "stories", len(stories), "to post:", [i + 1 for i in todo])
    if not todo: return
    src = Y.fetch(Y.REL + "/bulletin.mp4", "bulletin.mp4"); cards = Y.find_cards(src, len(stories))
    if len(cards) < len(stories): sys.exit("card detection mismatch")
    cards = cards[-len(stories):]; ec = Y.end_card("endcard.mp4"); n = 0
    for i in todo:
        if n >= a.max: break
        s = stories[i]; t0, t1 = cards[i], cards[i + 1] - 0.15; tag = f"r{i + 1:02d}"
        if t1 - t0 - 3.75 > 58: print(f"[{tag}] longer than 58 s, skipped"); continue
        print(f"[{tag}] {s['headline']}", flush=True)
        Y.cut("bulletin.mp4", t0, t1, f"{tag}_body.mp4")
        w = Y.words_json(f"{tag}_body.mp4", f"{tag}_words.json")
        cmd = [sys.executable, os.path.join(HERE, "vertical.py"), "story", f"{tag}_body.mp4", f"{tag}_reel.mp4", "--index", str(i),
               "--bulletin", os.path.join(Y.WORK, "bulletin_render.json"), "--start", "3.75", "--endcard", ec]
        if w: cmd += ["--words", w]
        os.environ["VNN_CLEAN_FRAME"] = os.path.abspath(f"{tag}_clean.png")
        try: Y.sh(cmd)
        except Exception as e: print("  reel build failed:", e); continue
        cover_url = None                                    # rule 4u/4w: every upload gets a designed cover, STRICTLY validated (safe area, real picture, readable, not a repeat)
        try:
            import cover as CV
            recent = [int(v["cover_hash"]) for v in list(done.values())[-30:] if isinstance(v, dict) and v.get("cover_hash")]
            chip = s.get("tag") or s.get("section", ""); hook = s.get("cover") or s["headline"]; clean = os.path.abspath(f"{tag}_clean.png")
            tries = []
            if os.path.exists(clean): tries.append(("clean picture", lambda: CV.make_cover(clean, hook, f"{tag}_cover.jpg", shape="9x16", chip=chip), False))
            tries.append(("reel first frame", lambda: CV.make_cover(f"{tag}_reel.mp4", "", f"{tag}_cover.jpg", shape="9x16", t=1.0, bug=False), True))
            for label, fn, plain in tries:
                cr = fn(); bad = CV.validate(cr, hook, recent, plain, src=(clean if not plain else None))
                if not bad: cover_url = publish_asset(f"{tag}_cover.jpg", f"{sha[:7]}_{tag}_cover.jpg"); cover_hash = cr["hash"]; print(f"  cover ok ({label})"); break
                print(f"  COVER REJECTED ({label}): " + "; ".join(bad))
        except Exception as e: print("  COVER FAILED:", e)
        if not cover_url: print("  NO COVER – posting held (rule 4u/4v)"); continue
        if not a.post: print("  QC cover (dry run):", cover_url); n += 1; continue    # dry run now builds + validates the cover too, so it can be looked at before anything is posted
        name = f"{sha[:7]}_{tag}.mp4"; url = publish_asset(f"{tag}_reel.mp4", name); rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "headline": s["headline"]}
        try: rec["cover_hash"] = str(cover_hash); rec["ig"] = post_ig(ig, tok, url, caption(s, True), cover_url); print("  IG ok", rec["ig"])
        except Exception as e: print("  IG failed:", e); rec["ig_error"] = str(e)[:200]
        try: rec["fb"] = post_fb(page, tok, url, caption(s, False)); print("  FB ok", rec["fb"])
        except Exception as e: print("  FB failed:", e); rec["fb_error"] = str(e)[:200]
        if rec.get("ig") or rec.get("fb"):
            if rec.get("ig") and rec.get("fb"): done[key(s)] = rec
            else: done[key(s)] = rec   # one platform failed: do not double-post the other; error kept in the record
            os.makedirs(os.path.dirname(STATE), exist_ok=True); json.dump(done, open(STATE, "w"), indent=1, ensure_ascii=False)
        n += 1
        time.sleep(120)   # pace Facebook (action-block guard)
    print("posted/built:", n)


if __name__ == "__main__":
    main()
