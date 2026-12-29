#!/usr/bin/env python3
"""VNN Kannada - digital marketing agent (rules first, AI only on flagged items).

Runs on the Mac or a GitHub Actions runner (needs internet). No AI by default.

  python3 vnn_marketing_agent.py                 # report only (report.md + actions.json)
  python3 vnn_marketing_agent.py --ai            # + one batched Gemini call for flagged titles
  python3 vnn_marketing_agent.py --apply-safe    # + apply SAFE metadata fixes (needs OAuth token)

Auth = the channel's existing upload login (yt_upload.py), no extra API key:
  Mac: ~/.vijaynews_yt_client.json + ~/.vijaynews_yt_token.json (read automatically)
  CI : secrets YT_CLIENT_JSON (client file content) + YT_REFRESH_TOKEN
--ai: GEMINI_API_KEY = a TEXT-model key (gemini-2.5-flash quota is separate from the Puck TTS quota).
Auto-retitles (--ai --apply-safe) are capped at 5/run, once per video, logged in state.json for revert.
"""
import argparse, datetime as dt, json, os, re, statistics, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

HANDLE = "@VNNKannada"
OLD_HANDLES = ["@VijayNewsKannada", "Vijay News Kannada"]
LIVE_URL = "youtube.com/@VNNKannada/live"
BASE_HASHTAGS = ["#VNNKannada", "#KannadaNews", "#KarnatakaNews"]
BASE_TAGS = ["VNN Kannada", "Kannada news", "Karnataka news", "Kannada live news",
             "Bengaluru news", "ಕನ್ನಡ ಸುದ್ದಿ", "ಕರ್ನಾಟಕ ಸುದ್ದಿ"]
NEWS_CATEGORY = "25"
KN = re.compile(r"[ಀ-೿]")
LAT = re.compile(r"[A-Za-z]{3,}")
STOP = set("the a an of to in on for and with is are was at by from as after over new news live video".split())

# ---------- thresholds (edit here, not in AI prompts) ----------
T = dict(
    title_min=35, title_max=70, short_title_max=60,
    desc_min=200, hashtags_min=3, hashtags_max=5, tags_min=8,
    under_ratio=0.5,      # views/hour below 50% of same-type median -> underperformer
    over_ratio=2.0,       # above 2x -> winner: repurpose
    min_age_h=6,          # judge performance only after 6 h
    eng_min=0.02,         # (likes+comments)/views below 2% -> weak engagement
    gap_h=3,              # no upload for 3 h in daytime -> cadence alert
)


def _open(req, timeout=30, tries=5):
    """urlopen with backoff on 429/5xx/timeouts (permanent fix for 'HTTP Error 429' failures)."""
    import time, urllib.error
    for i in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == tries - 1:
                raise
            time.sleep(min(90, 8 * 2 ** i))
        except (urllib.error.URLError, TimeoutError):
            if i == tries - 1:
                raise
            time.sleep(8 * 2 ** i)


def get(url, params=None):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "vnn-mkt/1.0"})
    with _open(req) as r:
        return r.read()


_AT = None
def token():
    global _AT
    if _AT:
        return _AT
    home = os.path.expanduser("~")
    c = json.loads(os.environ.get("YT_CLIENT_JSON") or open(f"{home}/.vijaynews_yt_client.json").read())
    c = c.get("installed") or c.get("web") or c
    rt = os.environ.get("YT_REFRESH_TOKEN") or json.load(open(f"{home}/.vijaynews_yt_token.json"))["refresh_token"]
    body = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c.get("client_secret", ""),
                                   "refresh_token": rt, "grant_type": "refresh_token"}).encode()
    _AT = json.loads(urllib.request.urlopen("https://oauth2.googleapis.com/token", body, timeout=30).read())["access_token"]
    return _AT


def yt(path, method="GET", body=None, **p):
    url = f"https://www.googleapis.com/youtube/v3/{path}?" + urllib.parse.urlencode(p)
    req = urllib.request.Request(url, json.dumps(body).encode() if body else None, method=method,
                                 headers={"Authorization": "Bearer " + token(), "Content-Type": "application/json"})
    with _open(req) as r:
        return json.loads(r.read())


def iso_dur(s):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    d, h, mi, se = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + se


# ---------- collect ----------
def fetch_videos(n=50):
    ch = yt("channels", part="contentDetails,statistics", forHandle=HANDLE)["items"][0]
    uploads = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = [i["contentDetails"]["videoId"] for i in
           yt("playlistItems", part="contentDetails", playlistId=uploads, maxResults=n)["items"]]
    vids = yt("videos", part="snippet,statistics,contentDetails,status,liveStreamingDetails",
              id=",".join(ids))["items"]
    return ch["statistics"], vids


def fetch_trends():
    """Free trend signals: Google Trends daily RSS (IN) + YouTube most-popular News (IN)."""
    kw = []
    try:
        root = ET.fromstring(get("https://trends.google.com/trending/rss", {"geo": "IN"}))
        kw += [i.findtext("title") for i in root.iter("item")]
    except Exception as e:
        print("trends rss:", e, file=sys.stderr)
    try:
        pop = yt("videos", part="snippet", chart="mostPopular", regionCode="IN",
                 videoCategoryId=NEWS_CATEGORY, maxResults=25)["items"]
        kw += [v["snippet"]["title"] for v in pop]
    except Exception as e:
        print("yt popular:", e, file=sys.stderr)
    return [k for k in kw if k]


# ---------- rules ----------
def kind(v):
    if v["snippet"].get("liveBroadcastContent") in ("live", "upcoming") or "liveStreamingDetails" in v:
        return "live"
    return "short" if iso_dur(v["contentDetails"]["duration"]) <= 180 else "long"


def lint(v):
    s, k, issues, safe = v["snippet"], kind(v), [], {}
    title, desc, tags = s["title"], s.get("description", ""), s.get("tags", [])
    tmax = T["short_title_max"] if k == "short" else T["title_max"]
    if not (T["title_min"] <= len(title) <= tmax):
        issues.append(f"title length {len(title)} (want {T['title_min']}-{tmax})")
    if not KN.search(title):
        issues.append("title has no Kannada")
    if not LAT.search(title):
        issues.append("title has no English keyword (bilingual search + AI answers)")
    if k == "short" and "#shorts" not in (title + desc).lower():
        issues.append("short without #shorts")
    if len(desc) < T["desc_min"]:
        issues.append(f"description {len(desc)} chars (want {T['desc_min']}+)")
    words = [w for w in re.findall(r"\w+", title.lower()) if w not in STOP and len(w) > 2]
    if words and not any(w in desc[:160].lower() for w in words):
        issues.append("first 160 chars of description miss the title keywords")
    tagsfound = re.findall(r"#\w+", desc, flags=re.U)
    if not (T["hashtags_min"] <= len(tagsfound) <= T["hashtags_max"]):
        issues.append(f"{len(tagsfound)} hashtags (want {T['hashtags_min']}-{T['hashtags_max']})")
    if len(tags) < T["tags_min"]:
        issues.append(f"{len(tags)} tags (want {T['tags_min']}+)")
    if any(o.lower() in (title + desc).lower() for o in OLD_HANDLES):
        issues.append("old handle/name in metadata")
    if HANDLE.lower() not in desc.lower():
        issues.append("handle missing in description")
    if s.get("categoryId") != NEWS_CATEGORY:
        issues.append("category is not News & Politics")
    if not (s.get("defaultLanguage") or "").startswith("kn"):
        issues.append("defaultLanguage not kn")

    # SAFE fixes = additive/hygiene only; never touches the title or story text.
    new_desc = desc
    for o in OLD_HANDLES:
        new_desc = re.sub(re.escape(o), HANDLE if o.startswith("@") else "VNN Kannada", new_desc, flags=re.I)
    if HANDLE.lower() not in new_desc.lower():
        new_desc += f"\n\n24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್: {LIVE_URL}\n{HANDLE}"
    have = {h.lower() for h in re.findall(r"#\w+", new_desc, flags=re.U)}
    add = [h for h in BASE_HASHTAGS if h.lower() not in have][: max(0, T["hashtags_max"] - len(have))]
    if k == "short" and "#shorts" not in have and len(have) + len(add) < T["hashtags_max"]:
        add.append("#Shorts")
    if add:
        new_desc += "\n" + " ".join(add)
    if new_desc != desc:
        safe["description"] = new_desc
    if len(tags) < T["tags_min"]:
        safe["tags"] = list(dict.fromkeys(tags + BASE_TAGS))[:30]
    if s.get("categoryId") != NEWS_CATEGORY:
        safe["categoryId"] = NEWS_CATEGORY
    if not (s.get("defaultLanguage") or "").startswith("kn"):
        safe["defaultLanguage"] = "kn"
        safe["defaultAudioLanguage"] = "kn"
    return k, issues, safe


def score(vids):
    now = dt.datetime.now(dt.timezone.utc)
    rows = []
    for v in vids:
        pub = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
        age = max((now - pub).total_seconds() / 3600, 0.1)
        st = v["statistics"]
        views = int(st.get("viewCount", 0))
        eng = (int(st.get("likeCount", 0)) + int(st.get("commentCount", 0))) / views if views else 0
        k, issues, safe = lint(v)
        rows.append(dict(id=v["id"], title=v["snippet"]["title"], kind=k, age_h=round(age, 1),
                         views=views, vph=views / age, eng=round(eng, 4), pub=pub,
                         issues=issues, safe=safe, snippet=v["snippet"]))
    for k in ("short", "long", "live"):
        grp = [r for r in rows if r["kind"] == k and r["age_h"] >= T["min_age_h"]]
        med = statistics.median([r["vph"] for r in grp]) if len(grp) >= 3 else None
        for r in rows:
            if r["kind"] != k:
                continue
            r["med_vph"] = med
            r["flag"] = None
            if med and r["age_h"] >= T["min_age_h"]:
                if r["vph"] < T["under_ratio"] * med:
                    r["flag"] = "UNDER"
                elif r["vph"] > T["over_ratio"] * med:
                    r["flag"] = "WINNER"
            if r["views"] >= 100 and r["eng"] < T["eng_min"]:
                r["issues"].append(f"engagement {r['eng']:.1%} (<{T['eng_min']:.0%}): end the description with one question")
    return rows


def cadence(rows):
    ist = dt.timezone(dt.timedelta(hours=5, minutes=30))
    times = sorted(r["pub"].astimezone(ist) for r in rows if r["kind"] != "live")
    gaps = []
    for a, b in zip(times, times[1:]):
        h = (b - a).total_seconds() / 3600
        if h > T["gap_h"] and 7 <= a.hour <= 22:
            gaps.append(f"{a:%d %b %H:%M} -> {b:%H:%M} IST ({h:.1f} h)")
    last7 = [t for t in times if t > times[-1] - dt.timedelta(days=7)] if times else []
    return gaps[-5:], round(len(last7) / 7, 1)


def trend_gaps(trends, rows):
    ours = " ".join(r["title"].lower() for r in rows if r["age_h"] <= 24)
    gaps = []
    for t in trends:
        words = [w for w in re.findall(r"\w+", t.lower()) if w not in STOP and len(w) > 3]
        if words and not any(w in ours for w in words):
            gaps.append(t)
    return list(dict.fromkeys(gaps))[:15]


# ---------- optional AI (one batched call, flagged items only) ----------
def ai_titles(flagged):
    if not flagged:
        return {}
    items = [{"id": r["id"], "title": r["title"], "kind": r["kind"]} for r in flagged[:10]]
    prompt = ("You are a YouTube news SEO editor for a Kannada channel. For each item, write ONE better "
              "title: Kannada first, then ' | ' and 2-4 English search keywords (names, place). Max 70 chars "
              "(60 for short). Factual, no clickbait, no ALL CAPS, no emojis, no news-source names. "
              "Return JSON {id: title} only.\n" + json.dumps(items, ensure_ascii=False))
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"responseMimeType": "application/json"}}).encode()
    url = ("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key="
           + os.environ["GEMINI_API_KEY"])
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    try:
        out = json.loads(_open(req, timeout=60, tries=3).read())
        txt = out["candidates"][0]["content"]["parts"][0]["text"].strip()
        if txt.startswith("```"):
            txt = txt.strip("`").split("\n", 1)[-1].rsplit("```", 1)[0]
        return json.JSONDecoder().raw_decode(txt[txt.index("{"):])[0]
    except Exception as e:  # AI retitle is optional: never fail the whole run for it
        print("::warning::ai_titles skipped:", repr(e)[:200])
        return {}


# ---------- optional apply (safe fixes + capped AI retitles) ----------
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json")


def apply_safe(rows, ai):
    st = json.load(open(STATE)) if os.path.exists(STATE) else {"retitled": {}}
    done, n_ret = [], 0
    for r in rows:
        if r["kind"] == "live":
            continue
        if r["id"] in ai and r["id"] not in st["retitled"] and n_ret < 5 and 8 <= len(ai[r["id"]]) <= 100:
            st["retitled"][r["id"]] = {"old": r["title"], "new": ai[r["id"]], "at": dt.datetime.now().isoformat()}
            r["safe"]["title"] = ai[r["id"]]
            n_ret += 1
        if not r["safe"]:
            continue
        sn = {k: r["snippet"][k] for k in ("title", "description", "categoryId", "tags",
                                          "defaultLanguage", "defaultAudioLanguage") if k in r["snippet"]}
        sn.update(r["safe"])
        sn.setdefault("categoryId", NEWS_CATEGORY)
        try:
            yt("videos", "PUT", {"id": r["id"], "snippet": sn}, part="snippet")
            done.append(r["id"])
        except Exception as e:
            print("update failed", r["id"], e, file=sys.stderr)
    json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=1)
    return done


# ---------- playlist filing (8 Dec: most category playlists were empty) ----------
# title keyword -> substring of the playlist title; a video can go to several playlists
PL_RULES = [("ಅಂತರರಾಷ್ಟ್ರೀಯ", "World News"), ("ವಿಶ್ವ", "World News"), ("ಸಿನಿಮಾ", "Cinema"),
            ("ಕ್ರೀಡೆ", "Sports"), ("ತಂತ್ರಜ್ಞಾನ", "Tech"), ("ವಾಣಿಜ್ಯ", "Business"),
            ("ಬಿಗ್ ಬಾಸ್", "Bigg Boss"), ("BBK", "Bigg Boss"), ("ಬೆಂಗಳೂರು", "ಬೆಂಗಳೂರು ಸುದ್ದಿ"),
            ("ರಾಜ್ಯ ಸುದ್ದಿ", "ಕರ್ನಾಟಕ ಸುದ್ದಿ"), ("ವಿಶೇಷ", "ವಿಎನ್‌ಎನ್ ವಿಶೇಷ"), ("ದಿನದ 10", "ದಿನದ 10")]
PL_MAX_INSERTS = 25  # 50 quota units each


def file_playlists(rows):
    pls = yt("playlists", part="snippet", mine="true", maxResults=50).get("items", [])
    have, added = {}, []
    for r in rows:
        if r["kind"] == "live":
            continue
        targets = {p["id"] for kw, sub in PL_RULES if kw in r["title"]
                   for p in pls if sub in p["snippet"]["title"]}
        if r["kind"] == "short":
            targets |= {p["id"] for p in pls if p["snippet"]["title"].strip().lower() == "shorts"}
        for pid in targets:
            if len(added) >= PL_MAX_INSERTS:
                return added
            if pid not in have:
                have[pid] = {i["contentDetails"]["videoId"] for i in
                             yt("playlistItems", part="contentDetails", playlistId=pid, maxResults=50).get("items", [])}
            if r["id"] in have[pid]:
                continue
            try:
                yt("playlistItems", "POST", {"snippet": {"playlistId": pid, "resourceId":
                                             {"kind": "youtube#video", "videoId": r["id"]}}}, part="snippet")
                have[pid].add(r["id"])
                added.append(f"{r['id']}->{pid}")
            except Exception as e:
                print("playlist add failed", r["id"], pid, e, file=sys.stderr)
    return added


# ---------- report ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ai", action="store_true")
    ap.add_argument("--apply-safe", action="store_true")
    ap.add_argument("--out", default="mkt_out")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    chstats, vids = fetch_videos()
    rows = score(vids)
    gaps, per_day = cadence(rows)
    try:
        tgaps = trend_gaps(fetch_trends(), rows)
    except Exception as e:
        print("::warning::trends skipped:", repr(e)[:200]); tgaps = []
    under = [r for r in rows if r["flag"] == "UNDER"]
    winners = [r for r in rows if r["flag"] == "WINNER"]
    fixable = [r for r in rows if r["safe"]]
    ai = ai_titles(under) if a.ai and os.environ.get("GEMINI_API_KEY") else {}
    applied = apply_safe(rows, ai) if a.apply_safe else []
    filed = file_playlists(rows) if a.apply_safe else []

    L = [f"# VNN Kannada - marketing check {dt.datetime.now():%d %b %Y %H:%M}",
         f"Subscribers {chstats.get('subscriberCount')} | views {chstats.get('viewCount')} | "
         f"videos {chstats.get('videoCount')} | uploads/day (7d) {per_day}", ""]
    L.append(f"## 1. Winners - repurpose now ({len(winners)})")
    L += [f"- {r['title']} ({r['kind']}, {r['vph']:.0f} views/h vs median {r['med_vph']:.0f}) "
          f"-> cut a Short / FB+IG reel, pin on community tab, add to playlist" for r in winners] or ["- none"]
    L.append(f"\n## 2. Underperformers - retitle/thumbnail ({len(under)})")
    for r in under:
        L.append(f"- {r['title']} ({r['vph']:.1f}/h vs {r['med_vph']:.1f}) https://youtu.be/{r['id']}")
        if r["id"] in ai:
            L.append(f"  - suggested: {ai[r['id']]}")
    if not under:
        L.append("- none")
    L.append(f"\n## 3. Trending, not covered in last 24 h ({len(tgaps)}) - feed to the next bulletin/Shorts")
    L += [f"- {t}" for t in tgaps] or ["- none"]
    L.append(f"\n## 4. Upload gaps > {T['gap_h']} h (daytime)")
    L += [f"- {g}" for g in gaps] or ["- none"]
    L.append(f"\n## 5. Metadata issues ({sum(1 for r in rows if r['issues'])} videos; "
             f"{len(fixable)} auto-fixable, {len(applied)} applied)")
    for r in rows:
        if r["issues"]:
            L.append(f"- {r['title'][:60]} - " + "; ".join(r["issues"]))
    L.append(f"\n## 6. Playlist filing: {len(filed)} added")
    open(f"{a.out}/report.md", "w").write("\n".join(L) + "\n")
    json.dump(dict(winners=[r["id"] for r in winners], under=[r["id"] for r in under], ai_titles=ai,
                   trend_gaps=tgaps, safe_fixes={r["id"]: r["safe"] for r in fixable}, applied=applied),
              open(f"{a.out}/actions.json", "w"), ensure_ascii=False, indent=1)
    print("\n".join(L))


if __name__ == "__main__":
    main()
