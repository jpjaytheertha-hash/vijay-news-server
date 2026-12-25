#!/usr/bin/env python3
"""One-time YouTube login for the VNN ENGLISH channel (Vijay runs this once on his own computer).

What it does
  1. Google "device login": prints a short code + google.com/device. Vijay opens the page, enters the code, signs in
     with the Google account that owns VNN English and CHOOSES THE VNN ENGLISH CHANNEL, then clicks Allow.
  2. Checks the token really belongs to channel UCxjASXuE7XMOMKaCPmML0Cw (VNN English). Any other channel -> stops.
  3. Saves the refresh token to a private file next to this script (yt_en_refresh_token.txt, never printed) and, if the
     GitHub CLI is logged in, stores it as the repo secret YT_EN_REFRESH_TOKEN. Otherwise it tells Vijay to paste the
     file's content into GitHub -> Settings -> Secrets and variables -> Actions -> New secret (name
     YT_EN_REFRESH_TOKEN). The token is NEVER shown in chat and never committed.

Usage:  python3 english/yt_en_auth.py /path/to/client_secret.json
        (client_secret.json = the OAuth client downloaded from Google Cloud -> APIs & Services -> Credentials;
         the same app the Kannada uploader uses is fine. Type 'TV and limited-input devices' or 'Desktop' clients
         both work for the device login.)
"""
import json, os, subprocess, sys, time, urllib.parse, urllib.request

CHANNEL_ID = "UCxjASXuE7XMOMKaCPmML0Cw"   # VNN English - never any other channel
REPO = "jpjaytheertha-hash/vijay-news-server"
SECRET = "YT_EN_REFRESH_TOKEN"
SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube"


def post(url, data):
    req = urllib.request.Request(url, urllib.parse.urlencode(data).encode())
    try:
        return json.load(urllib.request.urlopen(req, timeout=30))
    except urllib.error.HTTPError as e:
        return json.load(e)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    c = json.load(open(sys.argv[1]))
    c = c.get("installed") or c.get("web") or c
    mode = sys.argv[2] if len(sys.argv) > 2 else "all"   # start | finish | all (start+finish in one run)
    here0 = os.path.dirname(os.path.abspath(sys.argv[1])); st = os.path.join(here0, ".yt_en_device.json")
    if mode == "finish":
        dev = json.load(open(st))
    else:
        dev = post("https://oauth2.googleapis.com/device/code", {"client_id": c["client_id"], "scope": SCOPES})
        if mode == "start":
            with open(st, "w") as f: json.dump(dev, f)
    if "device_code" not in dev:
        sys.exit("Google refused the device login: %s\n(Use a client of type 'TV and limited-input devices'.)" % dev)
    if mode == "finish": print("Checking for approval...", flush=True)
    else: print("\n1) Open  %s\n2) Enter the code  %s\n3) Sign in, CHOOSE THE 'VNN English' CHANNEL, click Allow.\nWaiting..."
          % (dev["verification_url"], dev["user_code"]), flush=True)
    if mode == "start": return
    end = time.time() + int(dev.get("expires_in", 900)); wait = int(dev.get("interval", 5)); tok = {}
    while time.time() < end:
        time.sleep(wait)
        tok = post("https://oauth2.googleapis.com/token", {
            "client_id": c["client_id"], "client_secret": c.get("client_secret", ""), "device_code": dev["device_code"],
            "grant_type": "urn:ietf:params:oauth:grant-type:device_code"})
        if "refresh_token" in tok: break
        if tok.get("error") not in ("authorization_pending", "slow_down"):
            sys.exit("Login failed: %s" % tok.get("error"))
        if tok.get("error") == "slow_down": wait += 5
    else:
        sys.exit("Timed out - run again.")
    req = urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true",
                                 headers={"Authorization": "Bearer " + tok["access_token"]})
    items = json.load(urllib.request.urlopen(req, timeout=30)).get("items", [])
    cid = items[0]["id"] if items else ""
    if cid != CHANNEL_ID:
        sys.exit("That login is for channel %r, NOT VNN English. Nothing saved. Run again and choose VNN English." % (items[0]["snippet"]["title"] if items else cid))
    here = os.path.dirname(os.path.abspath(__file__)); path = os.path.join(here, "yt_en_refresh_token.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f: f.write(tok["refresh_token"])
    print("Logged in as VNN English. Token saved privately to", path)
    try:
        subprocess.run(["gh", "secret", "set", SECRET, "--repo", REPO], stdin=open(path), check=True)
        print("Stored as GitHub secret", SECRET, "- you can delete", path)
    except Exception:
        print("GitHub CLI not available/logged in. Paste the file's content as a new secret named %s at\n"
              "https://github.com/%s/settings/secrets/actions/new  then delete the file." % (SECRET, REPO))


if __name__ == "__main__":
    main()
