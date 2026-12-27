#!/usr/bin/env python3
"""Cloud X-media helper (27 Dec 2026, Vijay: "all tasks run on its own, no dependencies on me or Mac or any folders").
X profiles/search/trending cannot be read from a cloud run and cdn.syndication.twimg.com answers 403, but a single post
can be read by its link. Find the official post with WebSearch (site:x.com <handle> <topic>) or a tweet link embedded in
an article/official page, then:
    python3 common/xpost.py <x.com/twitter.com status URL or id> [--dl DIR]
prints @handle | name | IST time | URL, the text, and each media item (photo -> pbs.twimg.com ...?format=jpg&name=large,
video -> best video.twimg.com mp4 with WxH and seconds). --dl downloads them into DIR and writes DIR/<id>_<n>.mp4.jpg
(middle frame) for every video - LOOK at every picture/frame before using it. Use the printed URLs directly as shot
"image" with credit "<account name> (X)". Proven on the 27 Dec 2026 English 6 AM edition (16/26 stories with official video)."""
import sys, json, subprocess, re, os, datetime


def fetch(arg):
    m = re.search(r"(\d{12,})", arg)
    if not m:
        raise SystemExit("no post id in " + arg)
    pid = m.group(1)
    h = re.search(r"(?:x|twitter)\.com/([^/]+)/status", arg)
    h = h.group(1) if h else "i"
    out = subprocess.run(["curl", "-s", "-m", "25", "-A", "Mozilla/5.0", f"https://api.fxtwitter.com/{h}/status/{pid}"],
                         capture_output=True, text=True).stdout or "{}"
    t = json.loads(out).get("tweet")
    if not t:
        raise SystemExit("NOT FOUND " + out[:200])
    media = []
    for x in (t.get("media") or {}).get("all", []):
        if x["type"] == "photo":
            u = re.sub(r"\.(jpg|png|jpeg)(\?.*)?$", "", x["url"]) + "?format=jpg&name=large"
        else:
            vs = [v for v in (x.get("variants") or x.get("formats") or [])
                  if "mp4" in (v.get("container") or v.get("content_type") or v.get("url", ""))]
            vs.sort(key=lambda v: v.get("bitrate", 0))
            u = vs[-1]["url"] if vs else x["url"]
        media.append({"type": x["type"], "w": x.get("width"), "h": x.get("height"), "sec": x.get("duration"), "url": u})
    return pid, t, media


def main():
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    pid, t, media = fetch(a[0])
    dt = datetime.datetime.fromtimestamp(t["created_timestamp"], datetime.timezone(datetime.timedelta(hours=5.5)))
    au = t["author"]
    print(f"@{au['screen_name']} | {au['name']} | {dt:%d %b %Y %H:%M} IST | https://x.com/{au['screen_name']}/status/{pid}")
    print((t.get("text") or "")[:800])
    for m in media:
        print("  MEDIA", m["type"], f"{m['w']}x{m['h']}", m["sec"] or "", m["url"])
    if "--dl" in a:
        i = a.index("--dl")
        d = a[i + 1] if len(a) > i + 1 else "xmedia"
        os.makedirs(d, exist_ok=True)
        for n, m in enumerate(media):
            p = os.path.join(d, f"{pid}_{n}." + ("jpg" if m["type"] == "photo" else "mp4"))
            subprocess.run(["curl", "-sL", "-m", "180", "-o", p, m["url"]])
            if p.endswith(".mp4"):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str((m["sec"] or 4) / 2), "-i", p,
                                "-frames:v", "1", "-vf", "scale=640:-2", p + ".jpg"])
                print("  saved", p, "frame", p + ".jpg")
            else:
                print("  saved", p)


if __name__ == "__main__":
    main()
