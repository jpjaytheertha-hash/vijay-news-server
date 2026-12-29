#!/usr/bin/env python3
"""One-off: upload kannada/bengaluru/intro.mp4 (the Bengaluru News INTRO only) to VNN Kannada YouTube as PRIVATE (Vijay 29 Dec 2026 21:30)."""
import json, os, sys, urllib.request, urllib.parse, urllib.error, time
HERE = os.path.dirname(os.path.abspath(__file__)); mp4 = f"{HERE}/intro.mp4"; size = os.path.getsize(mp4); CID = "UCU6Jmy4g_BcI4o7QvPehLdg"
def get(url, hdr=None, data=None, method=None, timeout=120): return urllib.request.urlopen(urllib.request.Request(url, data, hdr or {}, method=method), timeout=timeout).read()
c = json.loads(os.environ["YT_CLIENT_JSON"]); c = c.get("installed") or c.get("web") or c
q = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c.get("client_secret", ""), "grant_type": "refresh_token", "refresh_token": os.environ["YT_REFRESH_TOKEN"].strip()}).encode()
at = json.loads(get("https://oauth2.googleapis.com/token", {"Content-Type": "application/x-www-form-urlencoded"}, q))["access_token"]
ch = json.loads(get("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", {"Authorization": "Bearer " + at})).get("items", [])
if not ch or ch[0]["id"] != CID: sys.exit("WRONG CHANNEL - nothing uploaded")
title = "Bengaluru News Intro: ಬೆಂಗಳೂರು ನ್ಯೂಸ್ – ವಿಎನ್‌ಎನ್ ಕನ್ನಡದಲ್ಲಿ ಬೆಂಗಳೂರು ಮತ್ತು ಕರ್ನಾಟಕದ ಸುದ್ದಿ"
desc = ("ಬೆಂಗಳೂರು ನ್ಯೂಸ್ – ವಿಎನ್‌ಎನ್ ಕನ್ನಡದ ವಿಶೇಷ ಕಾರ್ಯಕ್ರಮದ ಪರಿಚಯ.\nಬೆಂಗಳೂರು ಮತ್ತು ಕರ್ನಾಟಕದ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು, ದಿನವಿಡೀ 24x7 ಲೈವ್‌ನಲ್ಲಿ: https://www.youtube.com/@VNNKannada/live\n"
        "ಈ ವಿಡಿಯೋ ಎಐ ಸಹಾಯದಿಂದ ರಚಿತ.\n#VNNKannada #BengaluruNews #KannadaNews")
body = {"snippet": {"title": title, "description": desc, "tags": ["VNN Kannada", "Bengaluru News", "ಬೆಂಗಳೂರು ನ್ಯೂಸ್", "Karnataka News"], "categoryId": "25", "defaultLanguage": "kn", "defaultAudioLanguage": "kn"},
        "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True, "embeddable": True}}
req = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", json.dumps(body).encode(), method="POST",
    headers={"Authorization": "Bearer " + at, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
loc = urllib.request.urlopen(req, timeout=120).headers["Location"]
r = urllib.request.urlopen(urllib.request.Request(loc, open(mp4, "rb").read(), method="PUT", headers={"Content-Length": str(size)}), timeout=900)
print("UPLOADED PRIVATE https://youtu.be/" + json.load(r)["id"])
