import os
"""Vijay News English – QC gate before publishing (CHANNEL_RULES.md section 1).
python3 qc.py bulletin.json bulletin.mp4 render.log  ->  qc_report.txt + qc_sheet.jpg ; exit 1 = HOLD (not published).

FAIL (the render is held; the last good bulletin stays on air):
  video missing/short, wrong format, no audible voice, Kannada/Hindi script in English text, banned phrases
  (subscribe, morning-and-evening, bulletin times, "first AI channel"), a story without 2 named sources,
  a spoken date/weekday, a foreign place clip on an Indian (NATIONAL) story.
WARN (published, listed for review): length outside 25-30 min, story mix, stories without a clip, bitrate."""
import json, re, subprocess, sys, os

cfg_p, mp4, log_p = (sys.argv[1:4] + ["bulletin.json", "bulletin.mp4", "render.log"][len(sys.argv) - 1:])[:3]
fails, warns, oks = [], [], []
def F(m): fails.append(m)
def Wn(m): warns.append(m)
def OK(m): oks.append(m)

cfg = json.load(open(cfg_p)); stories = cfg.get("stories", [])
# VNN Specials (Vijay, 2 Dec 2026: 30-minute one-theme explainers, english/features/): one theme, chapters instead of a
# news mix – the mix rules (NATIONAL/INTERNATIONAL, ~26 stories, education story) do not apply; every other rule does.
FEATURE = bool(cfg.get("feature")) or os.environ.get("VN_FEATURE") == "1"
MAXSH = int(os.environ.get("VN_MAX_SHOTS", "6"))
log = open(log_p, encoding="utf-8", errors="ignore").read() if os.path.exists(log_p) else ""

# ---------- 1. the video file
def probe(args):
    return subprocess.run(["ffprobe", "-v", "error", *args, mp4], capture_output=True, text=True).stdout.strip()
if not os.path.exists(mp4) or os.path.getsize(mp4) < 1_000_000:
    F("bulletin.mp4 missing or tiny")
else:
    dur = float(probe(["-show_entries", "format=duration", "-of", "csv=p=0"]) or 0)
    vs = probe(["-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "csv=p=0"])
    br = float(probe(["-show_entries", "format=bit_rate", "-of", "csv=p=0"]) or 0) / 1000
    if dur < 60: F(f"duration {dur:.0f} s – too short")
    # 29 Nov: a crashed render left a 3-min file (headlines only) that was published – every story needs ~30 s
    elif dur < 25 * len(stories): F(f"duration {dur:.0f} s for {len(stories)} stories – render incomplete (crash?)")
    elif not ((14 if FEATURE else 25) * 60 <= dur <= (20 if FEATURE else 30) * 60): Wn(f"length {dur / 60:.1f} min – rule is " + ("14-20 min (Specials v2)" if FEATURE else "25-30 min (about 26 stories)"))
    else: OK(f"length {dur / 60:.1f} min")
    if not vs.startswith("1920,1080,25/1"): F(f"video format {vs} – must be 1920x1080 25 fps (the stream joins files without re-encoding)")
    else: OK("1920x1080 25 fps")
    if br < 7000: Wn(f"bitrate {br:.0f} kbps – keep ~8 Mbps (2 GB release limit) so the free Oracle server never looks idle")
    if os.path.getsize(mp4) > 2_000_000_000: F(f"bulletin.mp4 is {os.path.getsize(mp4) / 1e9:.2f} GB – over the 2 GB release limit, lower VN_VBITRATE")
    else: OK(f"bitrate {br:.0f} kbps")
    vol = subprocess.run(["ffmpeg", "-v", "info", "-t", "180", "-i", mp4, "-af", "volumedetect", "-vn", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (-?[0-9.]+) dB", vol)
    if not m or float(m.group(1)) < -35: F(f"no audible voice (mean volume {m.group(1) if m else '?'} dB)")
    else: OK(f"audio level {m.group(1)} dB")
    # contact sheet for a human look: one frame every 20 s
    n = max(1, int(dur // 20))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"fps=1/20,scale=384:-1,tile=6x{(n + 5) // 6}",
                    "-frames:v", "1", "-q:v", "4", "qc_sheet.jpg"])

# ---------- 2. text rules (everything said or shown)
def texts():
    yield "intro", cfg.get("intro", ""); yield "outro", cfg.get("outro", "")
    for i, s in enumerate(stories, 1):
        for k in ("headline", "headline_spoken", "body", "section", "place", "stat_label"):
            if s.get(k): yield f"story {i} {k}", str(s[k])
        for x in s.get("facts", []): yield f"story {i} fact", x
NONLATIN = re.compile(r"[ऀ-෿]")          # Devanagari … Kannada … Malayalam
BANNED = [(r"\bsubscrib", "asks viewers to subscribe"), (r"\b(hit|press) the bell", "bell request"),
          (r"\blike,? (and )?share", "like/share request"), (r"morning and evening", "'morning and evening'"),
          (r"\b(twice|two times) a day\b", "'twice a day'"), (r"\bevery (morning|evening)\b", "'every morning/evening'"),
          (r"\b(first|only) (ai|artificial intelligence)\b.*\bchannel", "'first AI channel' claim"),
          (r"\b(india's|indias) first\b.*\bai\b", "'India's first AI' claim"), (r"\bsee you (again|tomorrow)\b", "'see you again'"),
          # Vijay, 28 Nov 15:26: never name a news source – check many, rewrite in our own words (credits only for pictures)
          (r"\b(reuters|bloomberg|techcrunch|afp|associated press|\bap\b|pti|ani|ians|uni|euronews|bbc|cnn|al jazeera|ndtv|times of india|hindustan times|the hindu|indian express|economic times|mint|moneycontrol|business standard|the sentinel|daijiworld|espn|dainik jagran|taipei times|semafor|devdiscourse)\b", "names a news source"),
          (r"\b(reported|according to (a |the )?(report|media|news))\b", "'reported' attribution to a news outlet"), (r"^\s*sources?\s*:", "'Source:' line")]
bad = 0
for where, t in texts():
    if NONLATIN.search(t): F(f"{where}: non-English script in an English text"); bad += 1
    for pat, what in BANNED:
        if re.search(pat, t, re.I): F(f"{where}: {what}"); bad += 1
if not bad: OK("text: English only, no banned phrases")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import make_bulletin as mb
    si = mb.spoken_intro(cfg.get("intro", ""))
    if re.search(r"\b(january|february|march|april|may|june|july|august|september|october|november|december|monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b", si, re.I):
        F("spoken intro still says a date/weekday")
    else: OK("no spoken date")
except Exception as e:
    Wn(f"spoken-intro check skipped: {e}")

# ---------- 3. stories: sources, mix, visuals
srcbad = []
for i, s in enumerate(stories, 1):
    src = re.sub(r"^\s*source[s]?\s*:\s*", "", s.get("sources_checked", s.get("source", "")), flags=re.I)
    names = [x for x in re.split(r",|/|&|\band\b", src) if x.strip()]
    if len(names) < 2: srcbad.append(i)
    if not s.get("place"): F(f"story {i}: no place")
if srcbad: F(f"stories not checked in 2 sources (sources_checked): {srcbad}")
else: OK(f"{len(stories)} stories, each with 2+ sources")
mix = {}
for s in stories: mix[s.get("tag", "?")] = mix.get(s.get("tag", "?"), 0) + 1
OK("mix: " + ", ".join(f"{k} {v}" for k, v in mix.items()))
if FEATURE: OK(f"VNN Special: {len(stories)} chapters on one theme – news-mix rules not applied")
elif len(stories) < 26: Wn(f"{len(stories)} stories – rule is about 26 (6 national, 6 international, 3 business, 3 sport, 2 cinema, 5 tech, 1 viral)")
if not FEATURE and not any(k in mix for k in ("EDUCATION", "SCIENCE")):
    Wn("no EDUCATION / SCIENCE story – rule is 1-2 per bulletin (students)")
for k in (() if FEATURE else ("NATIONAL", "INTERNATIONAL")):
    if mix.get(k, 0) == 0: F(f"no {k} story")
noclip = [i for i in range(1, len(stories) + 1) if not re.search(rf"^visual for story {i} :", log, re.M)]
if noclip: Wn(f"stories with no clip/photo found (graphic used): {noclip}")
elif log: OK("every story has a clip or photo")

# one shot per line (rulebook 2): every sentence needs a planned shot, and every planned shot must be found
for i, s in enumerate(stories, 1):
    nsent = len([x for x in re.split(r"(?<=[.!?])\s+", s.get("body", "").strip()) if x])
    plan = len(s.get("shots", []))
    if plan < min(nsent, MAXSH): F(f"story {i}: {plan} planned shots for {nsent} sentences (one shot per line)")
    m = re.search(rf"^shots for story {i} : (.*)$", log, re.M)
    if log and plan:
        got = len(m.group(1).split(", ")) if m else 0
        if got == 0 and plan: F(f"story {i}: NO picture at all – 0 of {plan} planned shots found (stock fetch failed?)")
        elif got < min(plan, MAXSH): Wn(f"story {i}: SHOT MISSING – {got} of {min(plan, MAXSH)} planned shots found")
        if m and "(official)" not in m.group(1) and any("image" in (sh or {}) for sh in s.get("shots", [])):
            F(f"story {i}: the official picture/video could not be downloaded – real visual missing")
if stories and all(len(s.get("shots", [])) >= 1 for s in stories): OK("shot plan present for every story")

# Vijay, 1 Dec 09:00: "Make sure for each news you stick to the rule of using real actual videos and images. For videos n
# images Check official portals, X handles, etc." The 07:30 cloud update could not reach X and wrote "Chrome/X not
# reachable" as no_official on 19 stories – that is an excuse, not a check. A no_official note must name the official
# accounts/portals actually checked; an access excuse FAILS the edition (the last good bulletin stays on air).
import re as _re_ex
for i, s in enumerate(stories, 1):
    n_ = str(s.get("no_official") or "")
    if n_ and _re_ex.search(r"(?i)not reachable|cloud run|no device|blocked|could not (open|reach|access)|unavailable|no access", n_):
        F(f"story {i}: no_official is an access excuse, not a check of official sources – open X/official portals and use real pictures: {n_[:90]}")

# Vijay, 1 Dec 08:03: "the images for cricket news were all generic and didn't sync, please use relevant images from
# the official handles from X or official websites. Example Bcci, Ranji trophy portals etc. Use real images. Add this as
# a rule strictly." -> every line of a SPORTS story carries an official photo/video of THAT match/player (BCCI, BCCI
# Domestic, ICC, IPL/franchises, state associations, federations, organisers); no stock at all, unless the story's
# no_official says which official accounts were checked for that match.
for i, s in enumerate(stories, 1):
    if (s.get("tag") or "").upper() in ("SPORTS", "SPORT", "CRICKET"):
        stock = [sh for sh in s.get("shots", []) if (sh or {}).get("query") and not sh.get("image")]
        if stock and not s.get("no_official"):
            F(f"story {i}: SPORTS story with {len(stock)} stock shot(s) – use the match's own official photos/videos (BCCI, BCCI Domestic, ICC, federation, organiser) on every line: " + "; ".join(sh.get("line", "")[:30] for sh in stock))
        elif stock:
            Wn(f"story {i}: LIMIT sports stock shots – {s['no_official'][:120]}")

# Vijay, 30 Nov 15:07: "the video search should be whole context not just one word from the news pointer":
# every stock shot's search describes the whole line – subject + action/scene + place (3+ words) – and names 2+ need words.
for i, s in enumerate(stories, 1):
    for sh in s.get("shots", []):
        if (sh or {}).get("query") and not sh.get("image"):
            nq = len([w for w in sh["query"].split() if len(w) > 2])
            if nq < 3 or len(sh.get("need") or []) < 2:
                Wn(f"story {i}: thin stock search '{sh['query']}' (need {sh.get('need')}) for line '{sh.get('line','')[:40]}' – describe the whole line: subject, action, place; 2+ need words")

# Vijay, 29 Nov 07:29: "for all the news use actual image and video … prime minister news not showing PM Modi's photo or
# video … follow strictly": every story needs at least one REAL picture/video from the official account of the person,
# team, organiser or body in it ("image" + "credit" shot). Only when no official account has posted anything may a story
# go without – and then "no_official" must say what was checked; that is reported as a LIMIT, never silently.
for i, s in enumerate(stories, 1):
    off = [sh for sh in s.get("shots", []) if (sh or {}).get("image") and (sh or {}).get("credit")]
    # a stock shot whose sentence names an institution gets its official visual at render time (institutions.json, 30 Nov)
    try:
        import re as _re
        _inst = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "institutions.json")))["institutions"]
        for sh in s.get("shots", []):
            if (sh or {}).get("query") and not sh.get("image"):
                b_ = s.get("body", ""); i_ = b_.find(sh.get("line", "")); sent_ = b_[i_:i_ + 220].split(". ")[0].lower() if i_ >= 0 else ""
                for it in _inst:
                    if any(_re.search(m, sent_) for m in it["match"]): off.append({"credit": it["media"][0]["credit"], "image": it["media"][0]["image"]}); break
    except Exception: pass
    if not off and not s.get("no_official"): F(f"story {i}: no real official picture/video (add an image+credit shot, or no_official with what was checked)")
    elif not off: Wn(f"story {i}: LIMIT no official picture/video – {s['no_official'][:120]}")
    # a named VIP must be SHOWN: PM, President, ministers named in the body need their own official picture
    for who, keys in (("PM Modi", ("Narendra Modi", "Prime Minister Modi")), ("President Murmu", ("Droupadi Murmu", "President Murmu"))):
        if any(k in s.get("body", "") for k in keys) and not any(any(h in (sh.get("credit") or "") for h in ("PMO", "narendramodi", "Narendra Modi", "PIB", "MEA", "President", "rashtrapatibhvn", "Jaishankar")) for sh in off):
            F(f"story {i}: {who} is named but no official photo/video of {who} is planned")
if stories and all(any((sh or {}).get("image") for sh in s.get("shots", [])) for s in stories): OK("every story has a real official picture/video")

# foreign place clip on an Indian story (rulebook 2a.3)
FOREIGN = ("shanghai", "beijing", "china", "dubai", "london", "new york", "washington", "paris", "tokyo", "moscow", "sydney", "toronto", "berlin", "singapore")
# render.log order: the "pixabay ... for 'query'" lines of a story come right BEFORE its "visual for story N" line
qs, cur = {}, []
for line in log.splitlines():
    m = re.match(r"pixabay (?:video|photo) for '([^']+)'", line)
    if m: cur.append(m.group(1).lower())
    m2 = re.match(r"visual for story (\d+) :", line)
    if m2: qs[int(m2.group(1))] = cur; cur = []
for i, s in enumerate(stories, 1):
    if s.get("tag") == "NATIONAL" or (s.get("place", "").lower() in ("new delhi", "mumbai", "bhopal", "kerala", "goa")):
        hit = [q for q in qs.get(i, []) if any(f in q for f in FOREIGN)]
        if hit: F(f"story {i} (Indian) used a foreign place clip: {hit}")

# ---------- freshness (Vijay, 2 Dec 2026 20:05: "2-3 days running same news is not good, important ones 2 days is fine
# but there should be new news"). A story's age = the first archived edition (english/archive/) that had the same story
# (headline word overlap >= 0.5). Older than 2 days -> FAIL. Fewer than 40% of stories first aired today -> WARN.
import glob, datetime as _dt
_STOP = set("the a an of in on at to for and with from as by is are was be its after over into new says said says say".split())
def _tok(h): return {w for w in re.findall(r"[a-z0-9]+", h.lower()) if len(w) > 2 and w not in _STOP}
if not FEATURE and stories:
    _arch = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(cfg_p)), "archive", "bulletin_2*.json")))
    _seen = []   # (yyyymmdd, tokens)
    for _f in _arch:
        _m = re.search(r"_(\d{8})", os.path.basename(_f))
        if not _m: continue
        try: _st = json.load(open(_f)).get("stories", [])
        except Exception: continue
        _seen += [(_m.group(1), _tok(x.get("headline", ""))) for x in _st]
    _today = (_dt.datetime.utcnow() + _dt.timedelta(hours=5, minutes=30)).date()
    _new_today, _old = 0, []
    for i, s in enumerate(stories, 1):
        t = _tok(s.get("headline", "")); first = same = None
        for d, at in _seen:
            if not (t and at): continue
            ov = len(t & at) / min(len(t), len(at))
            if ov >= 0.5: first = d if first is None or d < first else first
            if ov >= 0.8: same = d if same is None or d < same else same
        age = (_today - _dt.datetime.strptime(first, "%Y%m%d").date()).days if first else 0
        sage = (_today - _dt.datetime.strptime(same, "%Y%m%d").date()).days if same else 0
        if age == 0: _new_today += 1
        if sage > 2: _old.append(f"story {i} same headline since {same} ({sage} days): {s.get('headline','')[:60]}")
        elif age > 2: Wn(f"story {i} topic running since {first} ({age} days) – keep only if today's development is real and new: {s.get('headline','')[:60]}")
    for o in _old: F("stale story (older than 2 days – drop it or rewrite it around a real new development): " + o)
    _share = _new_today / len(stories)
    if _share < 0.4: Wn(f"only {_new_today}/{len(stories)} stories are new today ({_share:.0%}) – add fresh news")
    else: OK(f"freshness: {_new_today}/{len(stories)} stories new today, none older than 2 days" if not _old else f"freshness: {_new_today}/{len(stories)} new today")

# ---------- report
rep = ["VNN English – QC " + ("HOLD (not published)" if fails else "PASS"), ""]
rep += ["FAIL  " + x for x in fails] + ["WARN  " + x for x in warns] + ["ok    " + x for x in oks]
open("qc_report.txt", "w").write("\n".join(rep) + "\n"); print("\n".join(rep))
sys.exit(1 if fails else 0)
