#!/usr/bin/env python3
"""(GitHub Actions version, no Mac) Upload the BENGALURU NEWS edition that is ON AIR (feature20.mp4 in release kannada-live) to the VNN Kannada YouTube channel.
Usage: bengaluru_upload.py [--dry] [--force] [--budget=N]   (run again after exit code 10 = partial)
Only an edition that is on air (present in kannada-live, promoted >= 15 min ago, <= 20 h old, not uploaded yet) is uploaded."""
import json, os, re, sys, time, datetime as dt, subprocess, urllib.request, urllib.parse, urllib.error
T0 = time.time(); BUDGET = float(next((a.split("=")[1] for a in sys.argv if a.startswith("--budget=")), 3000))
DRY = "--dry" in sys.argv; FORCE = "--force" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
WORK = "/tmp/bn_upload"; os.makedirs(WORK, exist_ok=True)
REPO = "jpjaytheertha-hash/vijay-news-server"; IST = dt.timezone(dt.timedelta(hours=5, minutes=30)); CID = "UCU6Jmy4g_BcI4o7QvPehLdg"
LIVE = "https://www.youtube.com/@VNNKannada/live"; PL_TITLE = "ಬೆಂಗಳೂರು ನ್ಯೂಸ್ | Bengaluru News"
def get(url, hdr=None, data=None, method=None, timeout=120):
    return urllib.request.urlopen(urllib.request.Request(url, data, hdr or {}, method=method), timeout=timeout).read()
def log(m): print(time.strftime("%H:%M:%S"), m, flush=True)
DONE = f"{HERE}/uploaded.json"; done = json.load(open(DONE)) if os.path.exists(DONE) else {}
rel = json.loads(get(f"https://api.github.com/repos/{REPO}/releases/tags/kannada-live")); assets = {a["name"]: a for a in rel["assets"]}
if "feature20.mp4" not in assets: print("NOT ON AIR: feature20.mp4 is not in kannada-live (edition still in test or not promoted) - nothing uploaded"); sys.exit(0)
a = assets["feature20.mp4"]; size = a["size"]
stamp = dt.datetime.fromisoformat(a["updated_at"].replace("Z", "+00:00")).astimezone(IST)
sc = get(assets["feature20_stamp.txt"]["browser_download_url"]).decode().strip()[:12] if "feature20_stamp.txt" in assets else "x"
key = f"{sc}@{stamp:%Y-%m-%d %H:%M}"; now = dt.datetime.now(IST)
if key in done.get("bn", {}) and not FORCE: print("ALREADY UPLOADED", done["bn"][key]); sys.exit(0)
age = (now - stamp).total_seconds()
if age < 15 * 60 and not FORCE: print(f"NOT YET AIRED long enough (promoted {stamp:%H:%M}; wait 15 min)"); sys.exit(0)
if age > 36 * 3600 and not FORCE: print(f"STALE edition {stamp:%d %b %H:%M} (>36 h) - not uploaded"); sys.exit(0)
ed = "ಬೆಳಗಿನ" if stamp.hour < 11 else ("ಮಧ್ಯಾಹ್ನದ" if stamp.hour < 16 else "ಸಂಜೆಯ"); ed_en = "MORNING" if stamp.hour < 11 else ("NOON" if stamp.hour < 16 else "EVENING")
KN_M = ["ಜನವರಿ","ಫೆಬ್ರವರಿ","ಮಾರ್ಚ್","ಏಪ್ರಿಲ್","ಮೇ","ಜೂನ್","ಜುಲೈ","ಆಗಸ್ಟ್","ಸೆಪ್ಟೆಂಬರ್","ಅಕ್ಟೋಬರ್","ನವೆಂಬರ್","ಡಿಸೆಂಬರ್"]
d = stamp
# Vijay 27 Dec: upload at end of day / next day. Each edition is uploaded after it has aired, kept PRIVATE and scheduled to go public
# together at 00:17 IST (the day's streaming is finished); if that time has passed it is published at once.
_pub = (stamp + dt.timedelta(days=1)).replace(hour=0, minute=17, second=0, microsecond=0)
PRIV = {"privacyStatus": "private", "publishAt": _pub.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")} if _pub > now + dt.timedelta(minutes=10) else {"privacyStatus": "public"}
print("visibility:", PRIV)
title = f"ಬೆಂಗಳೂರು ನ್ಯೂಸ್ | {d.day} {KN_M[d.month-1]} {d.year} – {ed} ಆವೃತ್ತಿ | ಕರ್ನಾಟಕ ಸುದ್ದಿ | VNN Kannada"[:100]
chap = []
if "feature20_chapters.txt" in assets:
    chap = [ln.strip() for ln in get(assets["feature20_chapters.txt"]["browser_download_url"]).decode("utf-8").splitlines() if re.match(r"^\d+:\d\d", ln.strip())]
head = (f"ವಿಎನ್‌ಎನ್ ಕನ್ನಡ – ಬೆಂಗಳೂರು ನ್ಯೂಸ್, {d.day} {KN_M[d.month-1]} {d.year}, {ed} ಆವೃತ್ತಿ. ಬೆಂಗಳೂರು ಮತ್ತು ಕರ್ನಾಟಕದ ಇಂದಿನ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು – ಜಿಬಿಎ, ಪೊಲೀಸ್, ಜಿಲ್ಲೆಗಳು, ಸರ್ಕಾರ, ಖಾಸಗಿ ವಲಯ ಮತ್ತು ಟ್ರೆಂಡಿಂಗ್ ಸುದ್ದಿ.\n"
        "ವಿಎನ್‌ಎನ್ ಕನ್ನಡ ಸಂಪೂರ್ಣ AI-ನಿರ್ಮಿತ ಸುದ್ದಿ ವಾಹಿನಿ (AI ನಿರೂಪಕ, AI ಧ್ವನಿ).")
desc = head + ("\n\nಅಧ್ಯಾಯಗಳು:\n" + "\n".join(chap) if chap else "") + f"\n\n24x7 ಕನ್ನಡ ಸುದ್ದಿ ಲೈವ್: {LIVE}\n#BengaluruNews #KarnatakaNews #VNNKannada #KannadaNews #ಬೆಂಗಳೂರುನ್ಯೂಸ್"
desc = desc[:4900]; open(f"{WORK}/bn_desc.txt", "w", encoding="utf-8").write(desc)
try:   # outlet-credit guard
    r = subprocess.run([sys.executable, f"{ROOT}/common/caption_guard.py", "-f", f"{WORK}/bn_desc.txt"], capture_output=True, text=True); log("guard: " + (r.stdout + r.stderr).strip()[:200])
    if "OK" not in r.stdout: sys.exit("CAPTION GUARD FAILED - not uploaded")
except urllib.error.URLError as e: log("guard fetch failed, continuing: " + str(e)[:60])
print("TITLE:", title); print(desc[:500])
if DRY: print("DRY RUN - nothing downloaded/uploaded"); sys.exit(0)
mp4 = f"{WORK}/bn_{sc}.mp4"; have = os.path.getsize(mp4) if os.path.exists(mp4) else 0
while have < size:
    try:
        req = urllib.request.Request(a["browser_download_url"], headers={"Range": f"bytes={have}-"})
        with urllib.request.urlopen(req, timeout=120) as r, open(mp4, "ab") as f:
            while True:
                if time.time() - T0 > BUDGET: print(f"PARTIAL download {have*100//size}% - run again to continue", flush=True); sys.exit(10)
                b = r.read(8 << 20)
                if not b: break
                f.write(b); have += len(b)
    except Exception as e: log("download retry: " + str(e)[:80]); time.sleep(5); have = os.path.getsize(mp4)
if os.path.getsize(mp4) != size: sys.exit("download size mismatch")
log(f"downloaded {size/1e6:.0f} MB")
c = json.loads(os.environ["YT_CLIENT_JSON"]); c = c.get("installed") or c.get("web") or c
def token():
    q = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c.get("client_secret", ""), "grant_type": "refresh_token", "refresh_token": os.environ["YT_REFRESH_TOKEN"].strip()}).encode()
    return json.loads(get("https://oauth2.googleapis.com/token", {"Content-Type": "application/x-www-form-urlencoded"}, q))["access_token"]
at = token(); H = lambda: {"Authorization": "Bearer " + token()}
ch = json.loads(get("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", H())).get("items", [])
if not ch or ch[0]["id"] != CID: sys.exit("WRONG CHANNEL - nothing uploaded")
sess_f = mp4 + ".session"
if os.path.exists(sess_f): loc = open(sess_f).read().strip()
else:
    body = {"snippet": {"title": title, "description": desc, "tags": ["VNN Kannada", "Bengaluru News", "ಬೆಂಗಳೂರು ನ್ಯೂಸ್", "Karnataka News", "ಕರ್ನಾಟಕ ಸುದ್ದಿ", d.strftime("%d %B %Y")], "categoryId": "25", "defaultLanguage": "kn", "defaultAudioLanguage": "kn"},
            "status": {**PRIV, "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True}}
    req = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json.dumps(body).encode(), method="POST",
        headers={"Authorization": "Bearer " + at, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = urllib.request.urlopen(req, timeout=120).headers["Location"]; open(sess_f, "w").write(loc)
def where():
    try: urllib.request.urlopen(urllib.request.Request(loc, b"", method="PUT", headers={"Content-Length": "0", "Content-Range": f"bytes */{size}"}), timeout=60)
    except urllib.error.HTTPError as e:
        if e.code == 308: return int(e.headers["Range"].split("-")[1]) + 1 if e.headers.get("Range") else 0
        if e.code in (200, 201): return -1
        raise
    return -1
pos = where(); vid = None
if pos == -1: sys.exit("session already complete but id unknown - check Studio, then run with --force only if missing")
with open(mp4, "rb") as f:
    while pos < size:
        if time.time() - T0 > BUDGET: print(f"PARTIAL upload {pos*100//size}% - run again to continue", flush=True); sys.exit(10)
        f.seek(pos); data = f.read(16 << 20); end = pos + len(data) - 1
        try:
            r = urllib.request.urlopen(urllib.request.Request(loc, data, method="PUT", headers={"Content-Length": str(len(data)), "Content-Range": f"bytes {pos}-{end}/{size}"}), timeout=900); vid = json.load(r)["id"]; break
        except urllib.error.HTTPError as e:
            if e.code == 308: pos = int(e.headers["Range"].split("-")[1]) + 1 if e.headers.get("Range") else pos + len(data); log(f"{pos*100//size}%"); continue
            if e.code in (500, 502, 503, 504): time.sleep(5); pos = where(); continue
            raise
        except Exception as e: log("upload retry: " + str(e)[:80]); time.sleep(5); pos = where()
if not vid: sys.exit("upload ended without a video id")
log("UPLOADED https://youtu.be/" + vid)
done.setdefault("bn", {})[key] = {"id": vid, "title": title, "at": now.strftime("%Y-%m-%d %H:%M")}; json.dump(done, open(DONE, "w"), ensure_ascii=False, indent=1)
# ---- thumbnail: a story frame (not recently used) + big gold date band
try:
    from PIL import Image, ImageDraw, ImageFont
    HF = f"{HERE}/thumb_history.json"; hist = json.load(open(HF)) if os.path.exists(HF) else {}; used = set(hist.get("bn", [])[-8:])
    def secs(l): m = re.match(r"^(\d+):(\d\d)", l); return int(m.group(1)) * 60 + int(m.group(2))
    cand = [(secs(l), l.split(" ", 1)[1] if " " in l else l) for l in chap[1:]] or [(60, "bn")]
    pick = next((x for x in cand if x[1] not in used), cand[len(hist.get("bn", [])) % len(cand)])
    src = f"{WORK}/bn_thumb_src.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(pick[0] + 4), "-i", mp4, "-frames:v", "1", "-q:v", "2", src], check=True, timeout=180)
    hist.setdefault("bn", []).append(pick[1]); json.dump(hist, open(HF, "w"), ensure_ascii=False)
    im = Image.open(src).convert("RGB").resize((1280, 720)); dr = ImageDraw.Draw(im); P = f"{ROOT}/kannada/fonts/inter-latin-800-normal.ttf"
    f1 = ImageFont.truetype(P, 128); f2 = ImageFont.truetype(P, 40); top = 520
    l1 = f"{d.day} {d:%b} {d.year}".upper(); l2 = f"BENGALURU NEWS  |  {ed_en} EDITION"
    dr.rectangle((0, top, 1280, 720), fill=(244, 183, 40)); dr.rectangle((0, top - 8, 1280, top), fill=(200, 30, 45))
    tw = dr.textlength(l1, font=f1); dr.text(((1280 - tw) / 2, top + 6), l1, font=f1, fill=(10, 24, 60))
    tw2 = dr.textlength(l2, font=f2); dr.text(((1280 - tw2) / 2, top + 148), l2, font=f2, fill=(160, 20, 35)); tp = f"{WORK}/bn_thumb.jpg"; im.save(tp, quality=92)
    urllib.request.urlopen(urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}", open(tp, "rb").read(), {"Authorization": "Bearer " + token(), "Content-Type": "image/jpeg"}), timeout=120); log("thumbnail set: " + pick[1][:60])
except Exception as e: log("thumbnail NOT set: " + str(e)[:120])
# ---- playlist (find or create) and add
try:
    pls = json.loads(get("https://www.googleapis.com/youtube/v3/playlists?part=snippet&mine=true&maxResults=50", H()))["items"]
    pid = next((p["id"] for p in pls if p["snippet"]["title"] == PL_TITLE), None)
    if not pid:
        pid = json.loads(get("https://www.googleapis.com/youtube/v3/playlists?part=snippet,status", {**H(), "Content-Type": "application/json"}, json.dumps({"snippet": {"title": PL_TITLE, "description": "ಬೆಂಗಳೂರು ಮತ್ತು ಕರ್ನಾಟಕದ ಸುದ್ದಿ – ವಿಎನ್‌ಎನ್ ಕನ್ನಡ. Bengaluru and Karnataka news, every edition."}, "status": {"privacyStatus": "public"}}).encode(), "POST"))["id"]; log("playlist created " + pid)
    get("https://www.googleapis.com/youtube/v3/playlistItems?part=snippet", {**H(), "Content-Type": "application/json"}, json.dumps({"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).encode(), "POST"); log("added to playlist")
except Exception as e: log("playlist step failed: " + str(e)[:140])
st = json.loads(get(f"https://www.googleapis.com/youtube/v3/videos?part=status&id={vid}", H()))["items"][0]["status"]; log("YouTube status: " + st.get("uploadStatus", "?"))
if st.get("uploadStatus") in ("uploaded", "processed"):
    for p in (mp4, sess_f):
        try: os.remove(p)
        except OSError: pass
    log("local copy deleted (storage rule)")
print("DONE bn https://youtu.be/" + vid)
