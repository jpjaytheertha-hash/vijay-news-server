#!/usr/bin/env python3
"""kannada/auto_social.py – every on-air Kannada story -> full-bleed 9:16 reel on Instagram @vnnkannada + the VNN Kannada Facebook Page
through the Graph API (GitHub Actions; no Mac). Same pattern as english/auto_social.py.
Cut = story time range from release kannada-live (bulletin.mp4 + bulletin_story_times.txt) -> reelcut.py cut (true 9:16, --ai-tag)
-> reelcut.py audit must PASS -> asset of public release `kannada-social` -> IG REELS + FB reel. State: kannada/social/cloud_posted.json.
Dry run by default.  python3 kannada/auto_social.py [--post] [--max 3] [--only N]
Env: KN_FB_PAGE_TOKEN (system-user token that reaches the VNN Kannada Page), GH_TOKEN. Page/IG ids are resolved from the token and the
account name must be @vnnkannada, otherwise it stops. Window 08:00-21:00 IST; 90 min between posts (caps in claude/posting-variety-rule).
"""
import argparse, json, os, re, subprocess, sys, time, urllib.parse, urllib.request, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "jpjaytheertha-hash/vijay-news-server"; REL = f"https://github.com/{REPO}/releases/download/kannada-live"
GRAPH = "https://graph.facebook.com/v21.0"; STATE = os.path.join(HERE, "social", "cloud_posted.json"); TAG = "kannada-social"
WORK = "/tmp/knsocial"; LIVE = "https://www.youtube.com/@VijayNewsKannada/live"


def key(h): return re.sub(r"\W+", " ", h.lower()).strip()[:60]
def sh(c, **k): return subprocess.run(c, check=True, **k)


def fetch(url, out=None):
    d = urllib.request.urlopen(urllib.request.Request(url), timeout=600).read()
    if out: open(out, "wb").write(d); return out
    return d.decode("utf-8", "replace")


def call(method, url, data=None, headers=None, timeout=120):
    body = urllib.parse.urlencode(data).encode() if isinstance(data, dict) else data
    try: return json.load(urllib.request.urlopen(urllib.request.Request(url, body, headers or {}, method=method), timeout=timeout))
    except urllib.error.HTTPError as e: raise RuntimeError("HTTP %s %s" % (e.code, e.read().decode()[:300]))


TOPIC_TAGS = [  # reach (1 Jan 2027): story-specific hashtags + bilingual search words instead of the same 4 tags on every post
    (("ಬೆಂಗಳೂರು", "ಬೆಂಗಳೂರಿ", "ಬಿಬಿಎಂಪಿ", "ನಮ್ಮ ಮೆಟ್ರೋ", "ಮೆಟ್ರೋ"), "#Bengaluru #ಬೆಂಗಳೂರು #BengaluruNews #BengaluruUpdates"),
    (("ಕರ್ನಾಟಕ", "ಸಿದ್ದರಾಮಯ್ಯ", "ಡಿ.ಕೆ. ಶಿವಕುಮಾರ್", "ವಿಧಾನಸೌಧ", "ಮೈಸೂರು", "ಹುಬ್ಬಳ್ಳಿ", "ಮಂಗಳೂರು"), "#Karnataka #KarnatakaNews #ಕರ್ನಾಟಕಸುದ್ದಿ"),
    (("ಕ್ರಿಕೆಟ್", "ಐಪಿಎಲ್", "ಪಂದ್ಯ", "ಒಲಿಂಪಿಕ್", "ಕ್ರೀಡೆ", "ಚೆಸ್"), "#Cricket #Sports #ಕ್ರೀಡೆ"),
    (("ಬಿಗ್ ಬಾಸ್", "ಚಿತ್ರ", "ಸಿನಿಮಾ", "ನಟ", "ನಟಿ"), "#Sandalwood #KannadaCinema #ಸಿನಿಮಾ"),
    (("ಮೋದಿ", "ಕೇಂದ್ರ", "ಭಾರತ", "ಸಂಸತ್", "ಸೇನೆ", "ಸೇನಾ"), "#India #IndiaNews #ಭಾರತ"),
    (("ಚಿನ್ನ", "ಬೆಳ್ಳಿ", "ಷೇರು", "ಸೆನ್ಸೆಕ್ಸ್", "ರೂಪಾಯಿ", "ಬ್ಯಾಂಕ್", "ತೆರಿಗೆ", "ವ್ಯಾಪಾರ"), "#Business #Economy #ವ್ಯಾಪಾರ"),
    (("ಹವಾಮಾನ", "ಮಳೆ", "ಹಿಮ", "ಚಳಿ"), "#Weather #ಹವಾಮಾನ"),
]


def hashtags(s):
    txt = " ".join(str(s.get(k, "")) for k in ("headline", "section", "tag", "place")) + " " + str(s.get("body", ""))[:400]
    tags = []
    for keys, t in TOPIC_TAGS:
        if any(k in txt for k in keys): tags += t.split()[:3]
        if len(tags) >= 6: break
    return " ".join(dict.fromkeys(["#VNNKannada", "#ಕನ್ನಡಸುದ್ದಿ"] + tags + ["#KannadaNews", "#ಇಂದಿನಸುದ್ದಿ"]).keys()).split(" ")[:9]


def caption(s, ig):
    body = re.sub(r"\s+", " ", s.get("body", "")).strip(); fact = re.split(r"(?<=[.!?।]) ", body)[0] if body else ""
    live = "🔴 ಲೈವ್ ಲಿಂಕ್ ಬಯೋದಲ್ಲಿ 👆" if ig else "🔴 24x7 ಲೈವ್: " + LIVE
    return "\n".join([s["headline"].strip(), "", fact, "", "ನಿಮ್ಮ ಅಭಿಪ್ರಾಯ ಕಾಮೆಂಟ್‌ನಲ್ಲಿ ತಿಳಿಸಿ 👇", "", live,
        "VNN ಕನ್ನಡ ಸಂಪೂರ್ಣ AI ನಿರ್ಮಿತ: AI ಧ್ವನಿ; ಚಿತ್ರಗಳು ಅಧಿಕೃತ ಮೂಲಗಳಿಂದ ಉಲ್ಲೇಖಿಸಿದಂತೆ.", "A Vijay Melpal Production.", "Kannada news today • ಕನ್ನಡ ಸುದ್ದಿ • VNN Kannada", "",
        " ".join(hashtags(s))])


def publish_asset(path, name):
    if subprocess.run(["gh", "api", f"repos/{REPO}/releases/tags/{TAG}"], capture_output=True).returncode != 0:
        sh(["gh", "api", f"repos/{REPO}/releases", "-f", f"tag_name={TAG}", "-f", "name=Kannada social reels (auto)", "-F", "prerelease=false", "-f", "body=Reels handed to Meta by URL."], capture_output=True)
    import shutil; dst = os.path.join(os.path.dirname(path), name); shutil.copyfile(path, dst)
    sh(["gh", "release", "upload", TAG, dst, "--clobber", "-R", REPO]); return f"https://github.com/{REPO}/releases/download/{TAG}/{name}"


def post_ig(ig, tok, url, cap, cover_url=None):
    p = {"media_type": "REELS", "video_url": url, "caption": cap, "share_to_feed": "true", "access_token": tok}
    if cover_url: p["cover_url"] = cover_url                      # rule 4u: designed cover (photo + headline block), never an auto-picked frame
    cid = call("POST", f"{GRAPH}/{ig}/media", p)["id"]
    for _ in range(60):
        st = call("GET", f"{GRAPH}/{cid}?fields=status_code,status&access_token={tok}")
        if st.get("status_code") == "FINISHED": break
        if st.get("status_code") in ("ERROR", "EXPIRED"): raise RuntimeError("IG container " + json.dumps(st))
        time.sleep(10)
    else: raise RuntimeError("IG container timeout")
    return call("POST", f"{GRAPH}/{ig}/media_publish", {"creation_id": cid, "access_token": tok})["id"]


def post_fb(page, tok, url, cap):
    vid = call("POST", f"{GRAPH}/{page}/video_reels", {"upload_phase": "start", "access_token": tok})["video_id"]
    up = call("POST", f"https://rupload.facebook.com/video-upload/v21.0/{vid}", b"", {"Authorization": "OAuth " + tok, "file_url": url})
    if not up.get("success", True): raise RuntimeError("FB upload " + json.dumps(up))
    for _ in range(40):
        st = call("GET", f"{GRAPH}/{vid}?fields=status&access_token={tok}").get("status", {})
        if st.get("uploading_phase", {}).get("status") == "complete" or st.get("video_status") in ("ready", "upload_complete"): break
        time.sleep(8)
    call("POST", f"{GRAPH}/{page}/video_reels", {"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED", "description": cap, "access_token": tok})
    return vid


def find_cards(mp4):
    """start times (s) of each story's red number card (flat red, ~3–4.6 s) found in the video itself."""
    import numpy as np
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-vf", "fps=10,scale=32:18", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    fl = []; sz = 32 * 18 * 3
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: break
        a = np.frombuffer(b, np.uint8).reshape(-1, 3).astype(int)
        fl.append(float(((a[:, 0] > 150) & (a[:, 1] < 90) & (a[:, 2] < 100)).mean()) > 0.6)
    runs = []; i = 0
    while i < len(fl):
        if fl[i]:
            j = i
            while j < len(fl) and fl[j]: j += 1
            if 28 <= j - i <= 46: runs.append(i / 10.0)
            i = j
        else: i += 1
    print("number cards found:", len(runs), flush=True)
    return runs


def trim_end(src, t0, t1, cap=57.0):
    """Story longer than a Reel: end the cut at the last narration pause (silence >= 0.3 s) between 35 s and 57 s after the story start,
    so it finishes on a full sentence (Vijay, 2 Jan 12:58: the Iran war story was skipped for being > 58 s). None if no clean pause."""
    r = subprocess.run(["ffmpeg", "-nostats", "-ss", str(t0 + 30), "-t", str(cap - 30 + 1), "-i", src, "-af", "silencedetect=n=-32dB:d=0.3", "-vn", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", r.stderr)]
    ends = [t0 + 30 + x for x in starts if 35 <= 30 + x <= cap]
    return max(ends) + 0.25 if ends else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--post", action="store_true"); ap.add_argument("--max", type=int, default=3); ap.add_argument("--only", type=int); a = ap.parse_args()
    tok = os.environ.get("KN_FB_PAGE_TOKEN", "").strip(); page = ig = None
    if a.post:
        if not tok: sys.exit("KN_FB_PAGE_TOKEN missing – add it as a GitHub secret (Vijay)")
        now = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)
        if not (8 <= now.hour < 21): sys.exit("outside 08:00-21:00 IST – not posting")
    if tok:
        acc = call("GET", f"{GRAPH}/me/accounts?fields=id,name,access_token,instagram_business_account&access_token={tok}").get("data", [])
        pg = [x for x in acc if x.get("instagram_business_account")]
        hit = None
        for x in pg:
            t = x.get("access_token") or tok
            if call("GET", f"{GRAPH}/{x['instagram_business_account']['id']}?fields=username&access_token={t}").get("username") == "vnnkannada": hit = (x, t)
        if not hit: sys.exit("@vnnkannada not reachable with this token – stopping")
        page, ig, tok = hit[0]["id"], hit[0]["instagram_business_account"]["id"], hit[1]; print("Page", hit[0]["name"], page, "| IG @vnnkannada")
    done = json.load(open(STATE)) if os.path.exists(STATE) else {}
    os.makedirs(WORK, exist_ok=True); os.chdir(WORK)
    status = fetch(REL + "/status.txt"); sha = re.search(r"commit:\s*(\w+)", status).group(1)
    try: qc = fetch(REL + "/qc_report.txt")
    except Exception: qc = ""
    if qc.strip() and "FAIL" in qc.splitlines()[0]: sys.exit("QC FAIL on the live render")
    bj = json.loads(subprocess.check_output(["git", "-C", os.path.join(HERE, ".."), "show", f"{sha}:kannada/bulletin.json"])); stories = bj["stories"]
    times = {}
    for ln in fetch(REL + "/bulletin_story_times.txt").splitlines():
        p = ln.split("\t")
        if len(p) >= 3: times[int(p[0])] = (float(p[1]), float(p[2]))
    vis = {}
    for m in re.finditer(r"visual for story (\d+)\s*:\s*(.+)", status):
        fl = [x.strip() for x in m.group(2).split(",")]
        vis[int(m.group(1))] = 2 if any(f.startswith(("shot_", "mysuru", "bn_")) and f.endswith(".mp4") for f in fl) else (1 if any(f.endswith(".jpg") for f in fl) else 0)
    todo = [i for i in range(len(stories)) if (i + 1) in times and key(stories[i]["headline"]) not in done and (a.only is None or i + 1 == a.only) and vis.get(i + 1, 1) > 0]
    todo.sort(key=lambda i: -vis.get(i + 1, 1)); print("render", sha[:7], "stories", len(stories), "to post:", [i + 1 for i in todo])
    if not todo: return
    src = fetch(REL + "/bulletin.mp4", "bulletin.mp4"); n = 0
    # 1 Jan 2027: bulletin_story_times.txt lags the mp4 by ~4 s on later stories (reels started in the previous story and lost their last seconds) -> locate each story from its own red number card, like english/auto_yt.py
    cards = find_cards(src)
    if len(cards) < len(stories): sys.exit(f"card detection mismatch: {len(cards)} cards for {len(stories)} stories – stopping (never cut by the times file)")
    cards = cards[-len(stories):]
    for k in list(times):
        a_, b_ = times[k]; c0 = cards[k - 1]
        times[k] = (c0, (cards[k] - 0.15) if k < len(cards) else c0 + (b_ - a_))
    for i in todo:
        if n >= a.max: break
        s = stories[i]; t0, t1 = times[i + 1]; tag = f"k{i + 1:02d}"
        if t1 - t0 > 58:
            te = trim_end(src, t0, t1)
            if te is None: print(f"[{tag}] longer than 58 s and no clean pause to end on, skipped"); continue
            print(f"[{tag}] {t1 - t0:.0f} s story: cut at the last sentence pause, {te - t0:.1f} s"); t1 = te
        print(f"[{tag}] {s['headline']}", flush=True)
        try:
            sh([sys.executable, os.path.join(HERE, "reelcut.py"), "cut", src, f"{tag}.mp4", "--start", str(t0), "--end", str(t1), "--ai-tag"])
            sh([sys.executable, os.path.join(HERE, "reelcut.py"), "audit", f"{tag}.mp4"])
        except Exception as e: print("  reel build/audit failed:", e); continue
        if not a.post: n += 1; continue
        cover_url = None
        try:                                                  # designed 1080x1920 cover from the story's own picture (reel frame) + headline block; a blank/plain cover is refused
            import thumbs as TH
            from PIL import Image as _I
            import reelcut as _R, numpy as _np
            _d = _R.duration(f"{tag}.mp4"); fr = _R.grab(f"{tag}.mp4", min(6.0, _d * 0.4))
            cj = f"{tag}_cover.jpg"; _img = _I.fromarray(fr) if fr is not None else None
            try:
                import vivid_cover as VC; VC.t916(s, _img, None, cj)          # colourful per-section cover (+ Gemini art when the key is there), Vijay 2 Jan
            except Exception as _e: print("  vivid cover failed, classic cover:", _e); TH.t916(s, _img, None, cj)
            if _R.plain_frame(_np.array(_I.open(cj).convert("RGB"))) and fr is None: raise RuntimeError("plain cover")
            cover_url = publish_asset(os.path.abspath(cj), f"{sha[:7]}_{tag}_cover.jpg"); print("  cover ok", cover_url)
        except Exception as e: print("  COVER FAILED – posting held:", e); continue      # no cover, no post (rule 4u)
        url = publish_asset(os.path.abspath(f"{tag}.mp4"), f"{sha[:7]}_{tag}.mp4"); rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "headline": s["headline"]}
        try: rec["ig"] = post_ig(ig, tok, url, caption(s, True), cover_url); print("  IG ok", rec["ig"])
        except Exception as e: print("  IG failed:", e); rec["ig_error"] = str(e)[:200]
        try: rec["fb"] = post_fb(page, tok, url, caption(s, False)); print("  FB ok", rec["fb"])
        except Exception as e: print("  FB failed:", e); rec["fb_error"] = str(e)[:200]
        if rec.get("ig") or rec.get("fb"):
            done[key(s["headline"])] = rec; os.makedirs(os.path.dirname(STATE), exist_ok=True); json.dump(done, open(STATE, "w"), indent=1, ensure_ascii=False)
        n += 1; time.sleep(120)
    print("posted/built:", n)


if __name__ == "__main__":
    main()
