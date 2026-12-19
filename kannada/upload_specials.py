#!/usr/bin/env python3
"""Upload the on-air VNN Kannada Specials (feature<N>.mp4) to YouTube @VNNKannada, into the playlist
"ವಿಎನ್‌ಎನ್ ವಿಶೇಷ" + the Special's theme playlist.  Vijay 10 Dec 2026: "upload all special once after their first telecast".
Run on the Mac (uses the sign-in made by yt_upload.py auth):
    python3 upload_specials.py [folder_with_the_mp4s] [slots, e.g. 2 3 4 6]
Standard library only. Metadata comes from kannada/features/<slot>_*.json (GitHub) + feature<slot>_chapters.txt (release kannada-live).
Done slots are remembered in ~/.vnn_specials_uploaded.json (never uploaded twice)."""
import json, os, sys, time, urllib.request, urllib.parse, urllib.error, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CLIENT = os.path.expanduser("~/.vijaynews_yt_client.json"); TOKEN = os.path.expanduser("~/.vijaynews_yt_token.json")
DONE = os.path.expanduser("~/.vnn_specials_uploaded.json")
CHANNEL_ID = "UCU6Jmy4g_BcI4o7QvPehLdg"
RAW = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/kannada/features/"
REL = "https://github.com/jpjaytheertha-hash/vijay-news-server/releases/download/kannada-live/"
MAIN_PL = "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ"

def get(url, hdr=None, data=None, method=None):
    req = urllib.request.Request(url, data, hdr or {}, method=method)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()
def jget(url, at): return json.loads(get(url, {"Authorization": "Bearer " + at}))
def jpost(url, at, body):
    return json.loads(get(url, {"Authorization": "Bearer " + at, "Content-Type": "application/json"}, json.dumps(body).encode(), "POST"))
def access_token():
    c = json.load(open(CLIENT)); c = c.get("installed") or c.get("web") or c
    rt = json.load(open(TOKEN))["refresh_token"]
    d = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c.get("client_secret", ""), "refresh_token": rt, "grant_type": "refresh_token"}).encode()
    return json.loads(get("https://oauth2.googleapis.com/token", {"Content-Type": "application/x-www-form-urlencoded"}, d))["access_token"]

def norm(s): return s.replace("‌", "").replace("‍", "").strip().lower()
def playlist_id(at, title, cache={}):
    if not cache:
        tok = ""
        while True:
            r = jget("https://www.googleapis.com/youtube/v3/playlists?part=snippet&mine=true&maxResults=50" + (f"&pageToken={tok}" if tok else ""), at)
            for it in r.get("items", []): cache[norm(it["snippet"]["title"])] = it["id"]
            tok = r.get("nextPageToken", "")
            if not tok: break
    k = norm(title)
    if k not in cache:
        r = jpost("https://www.googleapis.com/youtube/v3/playlists?part=snippet,status", at, {"snippet": {"title": title, "description": "ವಿಎನ್‌ಎನ್ ಕನ್ನಡ – ವಿಎನ್‌ಎನ್ ವಿಶೇಷ: ಒಂದೇ ವಿಷಯ, ಸಂಪೂರ್ಣ ವಿವರ. 24x7 ಲೈವ್: https://www.youtube.com/@VNNKannada/live", "defaultLanguage": "kn"}, "status": {"privacyStatus": "public"}})
        cache[k] = r["id"]; print("  created playlist:", title)
    return cache[k]

def set_thumbnail(vid, jpg_path, at):
    if not jpg_path or not os.path.exists(jpg_path):
        print("  thumbnail: no file, skipped"); return
    data = open(jpg_path, "rb").read()
    req = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
        data, method="POST", headers={"Authorization": "Bearer " + at, "Content-Type": "image/jpeg"})
    try:
        urllib.request.urlopen(req, timeout=120)
        print("  thumbnail: set ->", os.path.basename(jpg_path))
    except urllib.error.HTTPError as e:
        print("  thumbnail: FAILED", e.code, e.read().decode(errors="replace")[:300])


def upload(path, body, at):
    size = os.path.getsize(path)
    req = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json.dumps(body).encode(), method="POST",
        headers={"Authorization": "Bearer " + at, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = urllib.request.urlopen(req, timeout=120).headers["Location"]
    pos = tries = 0; chunk = 32 * 1024 * 1024
    with open(path, "rb") as f:
        while True:
            f.seek(pos); data = f.read(chunk); end = pos + len(data) - 1
            put = urllib.request.Request(loc, data, method="PUT", headers={"Content-Length": str(len(data)), "Content-Range": f"bytes {pos}-{end}/{size}"})
            try:
                return json.load(urllib.request.urlopen(put, timeout=900))
            except urllib.error.HTTPError as e:
                if e.code == 308:
                    rng = e.headers.get("Range"); pos = int(rng.split("-")[1]) + 1 if rng else 0; tries = 0
                    print(f"  {pos*100//size}%", end="\r", flush=True); continue
                if e.code in (500, 502, 503, 504) and tries < 6: tries += 1; time.sleep(10 * tries); pos = resume(loc, size); continue
                raise
            except (urllib.error.URLError, TimeoutError, ConnectionError):
                if tries >= 6: raise
                tries += 1; time.sleep(15 * tries); pos = resume(loc, size)
def resume(loc, size):
    try: urllib.request.urlopen(urllib.request.Request(loc, b"", method="PUT", headers={"Content-Length": "0", "Content-Range": f"bytes */{size}"}), timeout=60)
    except urllib.error.HTTPError as e:
        if e.code == 308 and e.headers.get("Range"): return int(e.headers["Range"].split("-")[1]) + 1
    return 0

def auth():
    """One-time Google sign-in (opens the browser). Uses ~/.vijaynews_yt_client.json, or the client_secret_*.json found in ~/Downloads."""
    import glob, shutil, socket, http.server, threading, secrets, hashlib, base64, webbrowser
    if not os.path.exists(CLIENT):
        found = sorted(glob.glob(os.path.expanduser("~/Downloads/client_secret_*.json")))
        if not found: sys.exit("No Google client file: put client_secret_*.json in ~/Downloads")
        shutil.copy(found[0], CLIENT); os.chmod(CLIENT, 0o600); print("Using", found[0])
    c = json.load(open(CLIENT)); c = c.get("installed") or c.get("web") or c
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    redirect = f"http://127.0.0.1:{port}"; got = {}
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query); got.update({k: v[0] for k, v in q.items()})
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
            self.wfile.write("<h2>Done - you can close this tab and go back to Terminal.</h2>".encode())
        def log_message(self, *a): pass
    srv = http.server.HTTPServer(("127.0.0.1", port), H)
    verifier = secrets.token_urlsafe(64); challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({"client_id": c["client_id"], "redirect_uri": redirect, "response_type": "code",
        "scope": "https://www.googleapis.com/auth/youtube", "access_type": "offline", "prompt": "consent", "code_challenge": challenge, "code_challenge_method": "S256"})
    print("\nA browser window opens. Sign in, CHOOSE THE 'Vijay News' CHANNEL, and allow access.\n")
    threading.Thread(target=srv.handle_request, daemon=True).start(); webbrowser.open(url)
    for _ in range(600):
        if "code" in got or "error" in got: break
        time.sleep(1)
    if "code" not in got: sys.exit("No answer from Google: " + str(got))
    d = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c.get("client_secret", ""), "code": got["code"], "redirect_uri": redirect,
        "grant_type": "authorization_code", "code_verifier": verifier}).encode()
    tok = json.loads(get("https://oauth2.googleapis.com/token", {"Content-Type": "application/x-www-form-urlencoded"}, d))
    fd = os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f: json.dump({"refresh_token": tok["refresh_token"]}, f)
    ch = jget("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", access_token()).get("items", [])
    print("Signed in to channel:", ch[0]["snippet"]["title"] if ch else "(none)", ch[0]["id"] if ch else "")
    if not ch or ch[0]["id"] != CHANNEL_ID:
        os.remove(TOKEN); sys.exit("That is NOT the VNN Kannada channel. Run 'python3 upload_specials.py auth' again and choose 'Vijay News'.")
    print("OK - now run: python3 upload_specials.py")

def main():
    args = sys.argv[1:]
    if args and args[0] == "auth": return auth()
    if not os.path.exists(TOKEN): sys.exit("Not signed in yet - first run:  python3 upload_specials.py auth")
    folder = args[0] if args and os.path.isdir(args[0]) else os.path.expanduser("~/Downloads/VNN_specials")
    slots = [a for a in args if a.isdigit()] or ["2", "3", "4", "6"]
    done = json.load(open(DONE)) if os.path.exists(DONE) else {}
    at = access_token()
    ch = jget("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", at).get("items", [])
    if not ch or ch[0]["id"] != CHANNEL_ID:
        sys.exit("The sign-in is not for the VNN Kannada channel (" + (ch[0]["snippet"]["title"] if ch else "no channel") + ") - stop, nothing uploaded.")
    print("Channel:", ch[0]["snippet"]["title"])
    idx = json.loads(get("https://api.github.com/repos/jpjaytheertha-hash/vijay-news-server/contents/kannada/features"))
    for slot in slots:
        if slot in done: print(f"Special {slot}: already uploaded -> https://youtu.be/{done[slot]}"); continue
        name = next(i["name"] for i in idx if re.match(rf"^{slot}_.*\.json$", i["name"]))
        y = json.loads(get(RAW + urllib.parse.quote(name)))["feature"]["youtube"]
        mp4 = os.path.join(folder, f"feature{slot}.mp4")
        if not os.path.exists(mp4): print(f"Special {slot}: {mp4} missing - skipped"); continue
        chapters = get(REL + f"feature{slot}_chapters.txt").decode("utf-8").strip()
        credits = "ಅಧಿಕೃತ ಸರ್ಕಾರಿ ಮತ್ತು ಸಂಸ್ಥೆಗಳ ಖಾತೆಗಳು (ಪ್ರತಿ ಚಿತ್ರದ ಮೇಲೆ ಕೃಪೆ ತೋರಿಸಲಾಗಿದೆ)"
        desc = y["description"].replace("{CHAPTERS}", chapters).replace("{CREDITS}", credits)
        if "VNNKannada" not in desc: desc += "\n\n24x7 ಕನ್ನಡ ಸುದ್ದಿ ಲೈವ್: https://www.youtube.com/@VNNKannada/live\n#VNNKannada #KannadaNews"
        tags, total = [], 0
        for t in y.get("tags", []):
            if total + len(t) + 2 > 480: break
            tags.append(t); total += len(t) + 2
        body = {"snippet": {"title": y["title"][:100], "description": desc[:4900], "tags": tags, "categoryId": "25", "defaultLanguage": "kn", "defaultAudioLanguage": "kn"},
                "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True}}
        print(f"Special {slot}: uploading {os.path.getsize(mp4)//1048576} MB - {y['title'][:60]}")
        vid = upload(mp4, body, at)["id"]; print(f"  uploaded https://youtu.be/{vid}   ")
        try:
            import special_thumbs
            out169, _ = special_thumbs.build(slot)
            set_thumbnail(vid, out169, at)
        except Exception as e:
            print("  thumbnail: FAILED (generation)", e)
        pls = y.get("playlist", []); pls = [pls] if isinstance(pls, str) else list(pls)
        if MAIN_PL not in pls: pls.append(MAIN_PL)
        for p in pls:
            try:
                pid = playlist_id(at, p)
                jpost("https://www.googleapis.com/youtube/v3/playlistItems?part=snippet", at, {"snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": vid}}})
                print("  added to playlist:", p)
            except Exception as e: print("  playlist problem:", p, e)
        done[slot] = vid; json.dump(done, open(DONE, "w"))
    print("Done.")
if __name__ == "__main__": main()
