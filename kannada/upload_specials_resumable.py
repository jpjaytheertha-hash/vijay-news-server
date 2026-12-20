#!/usr/bin/env python3
"""Resumable YouTube upload that survives a 180s shell cap.
Keeps the resumable session URL in <mp4>.session so each run continues where the last stopped.
Usage: resumable_upload.py <base_dir> <slot> [budget_seconds]"""
import json, os, sys, time, urllib.request, urllib.parse, urllib.error, re
B = sys.argv[1]; SLOT = sys.argv[2]; BUDGET = float(sys.argv[3]) if len(sys.argv) > 3 else 150.0
T0 = time.time()
CLIENT, TOKEN, DONE = B+"/.vijaynews_yt_client.json", B+"/.vijaynews_yt_token.json", B+"/.vnn_specials_uploaded.json"
CHANNEL_ID = "UCU6Jmy4g_BcI4o7QvPehLdg"
RAW = "https://raw.githubusercontent.com/jpjaytheertha-hash/vijay-news-server/main/kannada/features/"
REL = "https://github.com/jpjaytheertha-hash/vijay-news-server/releases/download/kannada-live/"
MAIN_PL = "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ"
def get(url, hdr=None, data=None, method=None):
    with urllib.request.urlopen(urllib.request.Request(url, data, hdr or {}, method=method), timeout=120) as r: return r.read()
def jget(u, at): return json.loads(get(u, {"Authorization": "Bearer "+at}))
def jpost(u, at, b): return json.loads(get(u, {"Authorization":"Bearer "+at,"Content-Type":"application/json"}, json.dumps(b).encode(), "POST"))
def access_token():
    c = json.load(open(CLIENT)); c = c.get("installed") or c.get("web") or c
    d = urllib.parse.urlencode({"client_id":c["client_id"],"client_secret":c.get("client_secret",""),
        "refresh_token":json.load(open(TOKEN))["refresh_token"],"grant_type":"refresh_token"}).encode()
    return json.loads(get("https://oauth2.googleapis.com/token", {"Content-Type":"application/x-www-form-urlencoded"}, d))["access_token"]
def norm(s): return s.replace("\u200c","").replace("\u200d","").strip().lower()
def playlist_id(at, title, cache={}):
    if not cache:
        tok=""
        while True:
            r=jget("https://www.googleapis.com/youtube/v3/playlists?part=snippet&mine=true&maxResults=50"+(f"&pageToken={tok}" if tok else ""),at)
            for it in r.get("items",[]): cache[norm(it["snippet"]["title"])]=it["id"]
            tok=r.get("nextPageToken","")
            if not tok: break
    k=norm(title)
    if k not in cache:
        r=jpost("https://www.googleapis.com/youtube/v3/playlists?part=snippet,status",at,{"snippet":{"title":title,
            "description":"ವಿಎನ್‌ಎನ್ ಕನ್ನಡ – ವಿಎನ್‌ಎನ್ ವಿಶೇಷ. 24x7 ಲೈವ್: https://www.youtube.com/@VNNKannada/live","defaultLanguage":"kn"},
            "status":{"privacyStatus":"public"}})
        cache[k]=r["id"]; print("  created playlist:", title)
    return cache[k]

mp4 = f"{B}/specials/feature{SLOT}.mp4"; sess_f = mp4 + ".session"
size = os.path.getsize(mp4)
done = json.load(open(DONE)) if os.path.exists(DONE) else {}
at = access_token()
ch = jget("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", at).get("items", [])
if not ch or ch[0]["id"] != CHANNEL_ID: sys.exit("WRONG CHANNEL - nothing uploaded")

idx = json.loads(get("https://api.github.com/repos/jpjaytheertha-hash/vijay-news-server/contents/kannada/features"))
name = next(i["name"] for i in idx if re.match(rf"^{SLOT}_.*\.json$", i["name"]))
feat = json.loads(get(RAW + urllib.parse.quote(name)))["feature"]; y = feat["youtube"]
stamp = get(REL + f"feature{SLOT}_stamp.txt").decode().strip()

# stamp-aware dedup: a recycled slot with NEW content must still upload
rec = done.get(SLOT)
if isinstance(rec, dict) and rec.get("stamp") == stamp:
    print(f"ALREADY UPLOADED (same stamp {stamp}) -> https://youtu.be/{rec['id']}"); sys.exit(0)

if os.path.exists(sess_f):
    loc = open(sess_f).read().strip()
else:
    chapters = get(REL + f"feature{SLOT}_chapters.txt").decode("utf-8").strip()
    credits = "ಅಧಿಕೃತ ಸರ್ಕಾರಿ ಮತ್ತು ಸಂಸ್ಥೆಗಳ ಖಾತೆಗಳು (ಪ್ರತಿ ಚಿತ್ರದ ಮೇಲೆ ಕೃಪೆ ತೋರಿಸಲಾಗಿದೆ)"
    desc = y["description"].replace("{CHAPTERS}", chapters).replace("{CREDITS}", credits)
    if "VNNKannada" not in desc: desc += "\n\n24x7 ಕನ್ನಡ ಸುದ್ದಿ ಲೈವ್: https://www.youtube.com/@VNNKannada/live\n#VNNKannada #KannadaNews"
    tags, total = [], 0
    for t in y.get("tags", []):
        if total + len(t) + 2 > 480: break
        tags.append(t); total += len(t) + 2
    body = {"snippet":{"title":y["title"][:100],"description":desc[:4900],"tags":tags,"categoryId":"25",
            "defaultLanguage":"kn","defaultAudioLanguage":"kn"},
            "status":{"privacyStatus":"public","selfDeclaredMadeForKids":False,"containsSyntheticMedia":True,"embeddable":True}}
    req = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        json.dumps(body).encode(), method="POST",
        headers={"Authorization":"Bearer "+at,"Content-Type":"application/json; charset=UTF-8",
                 "X-Upload-Content-Type":"video/mp4","X-Upload-Content-Length":str(size)})
    loc = urllib.request.urlopen(req, timeout=120).headers["Location"]
    open(sess_f,"w").write(loc)
    print(f"new session for slot {SLOT}: {y['title'][:60]}")

def where():
    try:
        urllib.request.urlopen(urllib.request.Request(loc, b"", method="PUT",
            headers={"Content-Length":"0","Content-Range":f"bytes */{size}"}), timeout=60)
    except urllib.error.HTTPError as e:
        if e.code == 308: return int(e.headers["Range"].split("-")[1])+1 if e.headers.get("Range") else 0
        if e.code in (200,201): return -1
        raise
    return -1
pos = where()
if pos == -1: print("session already complete; re-query below"); pos = size
print(f"resuming at {pos*100//size}% ({pos}/{size})", flush=True)

CH = 16*1024*1024; vid = None
with open(mp4,"rb") as f:
    while pos < size:
        if time.time()-T0 > BUDGET:
            print(f"PARTIAL {pos*100//size}% - run again to continue", flush=True); sys.exit(10)
        f.seek(pos); data = f.read(CH); end = pos+len(data)-1
        try:
            r = urllib.request.urlopen(urllib.request.Request(loc, data, method="PUT",
                headers={"Content-Length":str(len(data)),"Content-Range":f"bytes {pos}-{end}/{size}"}), timeout=600)
            vid = json.load(r)["id"]; pos = size; break
        except urllib.error.HTTPError as e:
            if e.code == 308:
                pos = int(e.headers["Range"].split("-")[1])+1 if e.headers.get("Range") else pos+len(data)
                print(f"  {pos*100//size}%", flush=True); continue
            if e.code in (500,502,503,504): time.sleep(5); pos = where(); continue
            raise
if vid is None: sys.exit("upload ended without a video id")
print("UPLOADED https://youtu.be/"+vid)
done[SLOT] = {"id": vid, "stamp": stamp, "name": feat.get("name",""), "at": time.strftime("%Y-%m-%d %H:%M")}
json.dump(done, open(DONE,"w"), ensure_ascii=False, indent=1)
try: os.remove(sess_f)
except OSError: pass
pls = y.get("playlist", []); pls = [pls] if isinstance(pls,str) else list(pls)
if MAIN_PL not in pls: pls.append(MAIN_PL)
for p in pls:
    try:
        jpost("https://www.googleapis.com/youtube/v3/playlistItems?part=snippet", at,
              {"snippet":{"playlistId":playlist_id(at,p),"resourceId":{"kind":"youtube#video","videoId":vid}}})
        print("  added to playlist:", p)
    except Exception as e: print("  playlist failed:", p, str(e)[:120])
