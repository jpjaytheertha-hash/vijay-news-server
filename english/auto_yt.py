#!/usr/bin/env python3
"""auto_yt.py – fully automatic one-story-per-video YouTube publishing for VNN English (runs in GitHub Actions, no Mac).

For every story of the live English bulletin (release english-live) that is not yet on the channel:
  * cuts that ONE story out of bulletin.mp4 (number card -> next number card) and appends the 7.5 s
    "A VIJAY MELPAL PRODUCTION" end card  -> horizontal 1920x1080 video + 1280x720 thumbnail
  * (cut <= 58 s) a full-bleed 9:16 Short with english/vertical.py (same recipe the Mac task used)
  * uploads both through the YouTube Data API with the VNN English refresh token (secrets YT_EN_CLIENT_JSON,
    YT_EN_REFRESH_TOKEN); the token is verified to belong to channel UCxjASXuE7XMOMKaCPmML0Cw first.
Dry-run (default) builds + checks everything and uploads nothing. Live only with --upload.
Dedupe: a story whose headline already starts a title on the channel (last ~200 uploads) is skipped, so this can
run next to the Mac uploader without double posting.

  python3 auto_yt.py [--upload] [--max 6] [--only N]
Env: YT_EN_CLIENT_JSON, YT_EN_REFRESH_TOKEN (not needed for a dry run), GH_TOKEN (release upload, optional).
"""
import argparse, json, os, re, subprocess, sys, time, urllib.parse, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
CHANNEL_ID = "UCxjASXuE7XMOMKaCPmML0Cw"
REPO = "jpjaytheertha-hash/vijay-news-server"
REL = f"https://github.com/{REPO}/releases/download/english-live"
WORK = os.environ.get("AUTO_WORK", "/tmp/autoyt")
LIVE = "https://www.youtube.com/@VNNenglish/live"
FULL_AI = ("VNN English (Vijay News Network) is fully AI-produced: AI voice; pictures from official sources as credited on screen, "
           "plus labelled representative visuals. Facts checked with 2+ reliable sources and written in our own words.")


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def fetch(url, out=None):
    if out:
        sh(["curl", "-sSL", "--retry", "4", "-o", out, url]); return out
    return urllib.request.urlopen(url, timeout=60).read().decode()


# ---------------------------------------------------------------- YouTube API
def api_token():
    c = json.loads(os.environ["YT_EN_CLIENT_JSON"]); c = c.get("installed") or c.get("web") or c
    d = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c.get("client_secret", ""),
                                "refresh_token": os.environ["YT_EN_REFRESH_TOKEN"].strip(), "grant_type": "refresh_token"}).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", d), timeout=30))["access_token"]


def yt(at, path, params=None, body=None, method=None):
    url = "https://www.googleapis.com/youtube/v3/" + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, json.dumps(body).encode() if body is not None else None,
                                 {"Authorization": "Bearer " + at, "Content-Type": "application/json"}, method=method)
    return json.load(urllib.request.urlopen(req, timeout=60))


def channel_titles(at):
    ch = yt(at, "channels", {"part": "id,contentDetails", "mine": "true"})["items"][0]
    if ch["id"] != CHANNEL_ID:
        sys.exit("token is for channel %s, not VNN English - stopping" % ch["id"])
    pl = ch["contentDetails"]["relatedPlaylists"]["uploads"]; titles = []; tok = None
    for _ in range(4):
        r = yt(at, "playlistItems", {"part": "snippet", "playlistId": pl, "maxResults": 50, **({"pageToken": tok} if tok else {})})
        titles += [i["snippet"]["title"] for i in r["items"]]; tok = r.get("nextPageToken")
        if not tok: break
    return titles


def upload(at, mp4, meta, thumb=None):
    body = {"snippet": {"title": meta["title"], "description": meta["description"], "tags": meta["tags"],
                        "categoryId": "25", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
    data = json.dumps(body).encode()
    req = urllib.request.Request("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                                 data, {"Authorization": "Bearer " + at, "Content-Type": "application/json; charset=UTF-8",
                                        "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(os.path.getsize(mp4))})
    loc = urllib.request.urlopen(req, timeout=60).headers["Location"]
    with open(mp4, "rb") as f:
        put = urllib.request.Request(loc, f.read(), {"Content-Type": "video/mp4"}, method="PUT")
    vid = json.load(urllib.request.urlopen(put, timeout=1800))["id"]
    if thumb:
        t = urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                                   open(thumb, "rb").read(), {"Authorization": "Bearer " + at, "Content-Type": "image/jpeg"})
        try: urllib.request.urlopen(t, timeout=120)
        except Exception as e: print("  thumbnail failed:", e)
    return vid


# ---------------------------------------------------------------- cutting
def find_cards(mp4, n_expected):
    """times (s) at which each story's red number card starts (card ~3.7 s, red-dominant)."""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-vf", "fps=10,scale=32:18", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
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
    print("number cards found:", len(runs), "stories:", n_expected, flush=True)
    return runs


def probe_dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip())


def end_card(out):
    """7.5 s 'A VIJAY MELPAL PRODUCTION' card (credit_crest + audio2/signature.wav) as 1920x1080 25fps mp4."""
    if os.path.exists(out): return out
    import credit_crest
    fr = credit_crest.build_credit_crest(); FPS = 25; N = int(7.5 * FPS)
    sig = os.path.join(HERE, "..", "audio2", "signature.wav")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS), "-i", "-",
                          "-i", sig, "-filter_complex", "[1:a]volume=1.35,apad,atrim=0:7.5,aresample=44100[a]", "-map", "0:v", "-map", "[a]",
                          "-t", "7.5", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", out],
                         stdin=subprocess.PIPE)
    for k in range(N):
        im = fr(k / FPS, 7.5)
        p.stdin.write(np.asarray(im.convert("RGB"), np.uint8).tobytes())
    p.stdin.close(); p.wait(); return out


def cut(src, t0, t1, out):
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.2f}", "-i", src, "-t", f"{t1 - t0:.2f}", "-vf", "scale=1920:1080,fps=25", "-c:v", "libx264",
        "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2",
        "-af", f"afade=t=in:d=0.05,afade=t=out:st={t1 - t0 - 0.3:.2f}:d=0.3", out])


def concat(a, b, out):
    lst = out + ".txt"; open(lst, "w").write(f"file '{a}'\nfile '{b}'\n")
    sh(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out])


# ---------------------------------------------------------------- packaging
def thumbnail(src, t, story, out):
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", out + ".png"])
    im = Image.open(out + ".png").convert("RGB").crop((0, 0, 1920, 860))
    w = int(860 * 16 / 9); x0 = (1920 - w) // 2
    im = im.crop((x0, 0, x0 + w, 860)).resize((1280, 720), Image.LANCZOS).convert("RGBA")
    d = Image.new("RGBA", im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(d)
    for y in range(330, 720):
        dd.line((0, y, 1280, y), fill=(0, 0, 0, int(190 * (y - 330) / 390)))
    im.alpha_composite(d)
    words = re.sub(r"[^A-Za-z0-9₹%$ ,.'-]", "", story["headline"]).upper().split()
    txt = " ".join(words[:9]); f = ImageFont.truetype(os.path.join(HERE, "fonts", "bebas-neue-latin-400-normal.ttf"), 92)
    lines = []; cur = ""
    for wd in txt.split():
        if f.getlength(cur + " " + wd) > 1160 and cur: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines.append(cur); lines = lines[:2]; dr = ImageDraw.Draw(im); y = 720 - 40 - 100 * len(lines)
    for ln in lines:
        dr.text((50, y), ln, font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(10, 10, 20)); y += 100
    chip = story.get("tag") or story.get("section", "")
    cf = ImageFont.truetype(os.path.join(HERE, "fonts", "bebas-neue-latin-400-normal.ttf"), 38)
    cw = int(cf.getlength(chip.upper())) + 36; dr.rectangle((50, y - 100 * len(lines) - 62, 50 + cw, y - 100 * len(lines) - 12), fill=(225, 29, 46))
    dr.text((68, y - 100 * len(lines) - 58), chip.upper(), font=cf, fill=(255, 255, 255))
    try:
        import brand; b = brand.bug(56); im.alpha_composite(b.convert("RGBA"), (30, 24))
    except Exception as e: print("  (no VNN bug on thumbnail:", e, ")")
    im.convert("RGB").save(out, quality=90); return out


def hashtags(s):
    tags = []
    for w in re.findall(r"[A-Z][a-z]+(?: [A-Z][a-z]+)*", s["headline"])[:3]: tags.append("#" + w.replace(" ", ""))
    return " ".join(tags[:3] + ["#VNN", "#VNNEnglish", "#IndiaNews", "#EnglishNews"])


def texts(s, short):
    head = s["headline"].strip()
    sec = s.get("section", "News")
    body = re.sub(r"\s+", " ", s.get("body", "")).strip()
    summ = " ".join(re.split(r"(?<=[.!?]) ", body)[:2])
    place = s.get("place") or ""
    desc = "\n".join([head, "", summ] + (["Place: " + place] if place else []) +
                     ["", "Watch VNN English live 24x7: " + LIVE, FULL_AI, "A Vijay Melpal Production.", "",
                      hashtags(s) + (" #Shorts" if short else "")])
    title = (head + " #Shorts") if short else f"{head} | {sec} | VNN English"
    if len(title) > 95: title = title[:92].rstrip() + "..."
    tags = ["VNN English", "VNN", "India news", sec] + [w for w in re.findall(r"[A-Z][a-z]+", head)][:5]
    return {"title": title, "description": desc, "tags": tags}


def words_json(mp4, out):
    try:
        import numpy as _np
        from faster_whisper import WhisperModel
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"])
        a = _np.frombuffer(raw, _np.float32)
        segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(a, word_timestamps=True)
        w = [[x.start, x.end, x.word.strip()] for sg in segs for x in (sg.words or [])]
        json.dump(w, open(out, "w")); return out
    except Exception as e:
        print("  words failed:", e); return None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--upload", action="store_true"); ap.add_argument("--max", type=int, default=6)
    ap.add_argument("--only", type=int); a = ap.parse_args()
    os.makedirs(WORK, exist_ok=True); os.chdir(WORK)
    status = fetch(REL + "/status.txt"); qc = fetch(REL + "/qc_report.txt")
    if "FAIL" in qc.splitlines()[0]: sys.exit("QC FAIL on the live render - not publishing")
    sha = re.search(r"commit:\s*(\w+)", status).group(1)
    bj = json.loads(subprocess.check_output(["git", "-C", os.path.join(HERE, ".."), "show", f"{sha}:english/bulletin.json"]))
    stories = bj["stories"]; print("render", sha, "stories", len(stories))
    at = None; have = []
    if os.environ.get("YT_EN_REFRESH_TOKEN"):
        at = api_token(); have = [t.lower() for t in channel_titles(at)]
    elif a.upload: sys.exit("no YouTube secrets")
    def done(s):
        k = re.sub(r"\W+", " ", s["headline"].lower()).strip()[:40]
        return any(k and k in re.sub(r"\W+", " ", t).strip() for t in have)
    todo = [i for i, s in enumerate(stories) if not done(s) and (a.only is None or i + 1 == a.only)]
    print("missing on channel:", [i + 1 for i in todo])
    if not todo: return
    src = fetch(REL + "/bulletin.mp4", "bulletin.mp4"); dur = probe_dur(src)
    cards = find_cards(src, len(stories))
    if len(cards) < len(stories):
        sys.exit("card detection mismatch (%d vs %d stories) - not cutting" % (len(cards), len(stories)))
    cards = cards[-len(stories):] if len(cards) > len(stories) else cards
    ec = end_card("endcard.mp4"); n = 0; log = []
    for i in todo:
        if n >= a.max: break
        if i + 1 >= len(stories): print("skip last story (no outro boundary)"); continue
        s = stories[i]; t0, t1 = cards[i], cards[i + 1] - 0.15; tag = f"s{i + 1:02d}"
        print(f"[{tag}] {s['headline']}  {t0:.1f}-{t1:.1f}s", flush=True)
        cut("bulletin.mp4", t0, t1, f"{tag}_body.mp4"); concat(os.path.abspath(f"{tag}_body.mp4"), os.path.abspath(ec), f"{tag}_full.mp4")
        th = thumbnail("bulletin.mp4", t0 + 5.0, s, f"{tag}_thumb.jpg"); short = None
        if t1 - t0 - 3.75 <= 58:
            w = words_json(f"{tag}_body.mp4", f"{tag}_words.json")
            cmd = [sys.executable, os.path.join(HERE, "vertical.py"), "story", f"{tag}_body.mp4", f"{tag}_short.mp4", "--index", str(i + 1),
                   "--bulletin", os.path.join(WORK, "bulletin_render.json"), "--start", "3.75", "--endcard", ec]
            json.dump(bj, open("bulletin_render.json", "w"))
            if w: cmd += ["--words", w]
            try: sh(cmd); short = f"{tag}_short.mp4"
            except Exception as e: print("  short build failed:", e)
        log.append({"i": i + 1, "headline": s["headline"], "video": f"{tag}_full.mp4", "thumb": th, "short": short})
        if a.upload:
            vid = upload(at, f"{tag}_full.mp4", texts(s, False), th); print("  video https://youtu.be/" + vid)
            sv = upload(at, short, texts(s, True)) if short else None
            if sv: print("  short https://youtu.be/" + sv)
            log[-1].update({"video_id": vid, "short_id": sv})
        n += 1
    json.dump(log, open("auto_yt_log.json", "w"), indent=1); print(json.dumps(log, indent=1))


if __name__ == "__main__":
    main()
