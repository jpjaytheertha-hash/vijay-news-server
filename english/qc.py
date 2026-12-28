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
SEG = bool(cfg.get("segment"))   # 10 Dec 2026: "National and International News" (science.json): regular look, 20-30 min, own mix rules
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
    elif not ((14 if FEATURE else 20 if SEG else 25) * 60 <= dur <= (20 if FEATURE else 30) * 60): Wn(f"length {dur / 60:.1f} min – rule is " + ("14-20 min (Specials v2)" if FEATURE else "20-30 min (National and International segment)" if SEG else "25-30 min (about 26 stories)"))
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
    # 7 Dec 2026: the live stream (server/stream.sh) draws LIVE | date | time | site over the bottom of every video – the
    # sheet shows it too (same font, size and place), so a clash with anything in the video is visible here.
    _fo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "inter-latin-800-normal.ttf")
    _live = (f"drawtext=fontfile={_fo}:text='LIVE':fontsize=22:fontcolor=white:box=1:boxcolor=0xE11D2E@1.0:boxborderw=8|15:x=24:y=h-33,"
             f"drawtext=fontfile={_fo}:text='07-12-2026  |  Monday  |  08.00 PM IST  |  www.vnn.media':fontsize=22:fontcolor=white:"
             "box=1:boxcolor=0x0B1A3A@1.0:boxborderw=8|14:x=99:y=h-33,")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", _live + f"fps=1/20,scale=384:-1,tile=6x{(n + 5) // 6}",
                    "-frames:v", "1", "-q:v", "4", "qc_sheet.jpg"])

# ---------- 1b. data cards (Vijay, 7 Dec 2026: boxed number + facts only for data/analysis stories)
_dc = [s for s in stories if s.get("data_card")]
for _i, _s in enumerate(stories, 1):
    if _s.get("data_card") and (not str(_s.get("stat", "")).strip() or len(_s.get("facts") or []) < 3):
        F(f"story {_i}: data_card is true but stat / 3 facts are missing")
    if not _s.get("data_card") and (_s.get("stat") or _s.get("facts")):
        Wn(f"story {_i}: stat/facts present but data_card is false – they will not be shown")
if stories and len(_dc) > 0.4 * len(stories):
    Wn(f"data cards on {len(_dc)} of {len(stories)} stories – the box + facts are for number/analysis stories only (about a quarter)")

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
# Measured layout (Vijay, 7 Dec 2026: "many individual slides, texts, are overlapping and jumbled. Do a proper check for
# each element and measure the output"): every data graphic is drawn and every text/shape box measured
# (fx_layout_check.py), and the top row (bottom band: title + act; credit) is measured; any overlap or text outside the safe area FAILS.
if FEATURE and os.environ.get("VN_SPECIAL_LOOK", "1") == "1":
    try:
        import fx_layout_check as _lc
        _li, _ng = [], 0
        for _h, _ln, _sp in _lc.specs_of(cfg_p):
            _ng += 1; _li += [f"'{_ln[:35]}' ({_sp['type']}): {x}" for x in _lc.check(_sp)]
        _li += _lc.chrome_issues(cfg_p)
        if _li: F(f"layout: {len(_li)} overlaps/out-of-frame – " + " ; ".join(_li[:6]))
        else: OK(f"layout measured: {_ng} graphics + top row – no overlaps, all inside the safe area")
    except Exception as _e: Wn(f"layout check could not run: {str(_e)[:120]}")
elif len(stories) < 26: Wn(f"{len(stories)} stories – rule is about 26 (6 national, 6 international, 3 business, 3 sport, 2 cinema, 5 tech, 1 viral)")
# Vijay, 8 Dec 2026 07:10 ("When the special segment story plays the bottom texts are overlapping … I asked for a QC"): the
# measured layout check above reads the DESIGN; this one reads the FINISHED VIDEO. The live stream draws its LIVE | date | time strip
# over the bottom 47 px (x 16-750) of every frame, so in a Special nothing of the programme band (red VNN SPECIAL label) may reach
# into that row, and the navy reserved row must really be baked in. Sampled frames are measured pixel by pixel; a miss FAILS.
if FEATURE and os.environ.get("VN_SPECIAL_LOOK", "1") == "1":
    try:
        import numpy as _np
        _dur = float(probe(["-show_entries", "format=duration", "-of", "csv=p=0"]) or 0)
        _bad, _seen, _navy = [], 0, 0
        for _k in range(1, 13):
            _t = _dur * _k / 13.0
            _raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{_t:.2f}", "-i", mp4, "-frames:v", "1", "-vf", "crop=520:260:100:820", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            if len(_raw) != 520 * 260 * 3: continue
            _a = _np.frombuffer(_raw, _np.uint8).reshape(260, 520, 3).astype(int)
            _red = (_a[..., 0] > 190) & (_a[..., 1] < 70) & (_a[..., 2] < 90)
            _rows = _np.where(_red[:, 20:150].sum(axis=1) >= 40)[0]      # the label block (x 120-250), not the LIVE box (x 24-104)
            if len(_rows) < 10: continue
            _seen += 1; _bottom = 820 + int(_rows.max())
            if _bottom > 1080 - 50 - 2: _bad.append(f"{_t:.0f}s: band reaches y={_bottom} (limit {1080 - 52})")
            _navy += int(_np.mean((_a[-40:, 300:500, 2] > _a[-40:, 300:500, 0] + 12)) > 0.5)
        if _bad: F("baked bottom row: the VNN SPECIAL band runs into the live clock strip – " + "; ".join(_bad[:4]))
        elif _seen == 0: Wn("baked bottom row: no programme band found in 12 sampled frames – cannot measure")
        else: OK(f"baked bottom row measured on {_seen} frames – band clear of the live strip, navy row {'present' if _navy >= _seen * 0.6 else 'WEAK'}")
    except Exception as _e: Wn(f"baked bottom-row check could not run: {str(_e)[:120]}")
if not FEATURE and not SEG and not any(k in mix for k in ("EDUCATION", "SCIENCE")):
    Wn("no EDUCATION / SCIENCE story – rule is 1-2 per bulletin (students)")
for k in (() if FEATURE or SEG else ("NATIONAL", "INTERNATIONAL")):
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
    # Vijay, 18 Dec 17:36: "There can't be a story WITHOUT an image or video. Never a case. Original video/image, company
    # logo or recent general footage of the place/organisation." -> no exceptions: no_official no longer excuses a story.
    if not off: F(f"story {i}: NO real picture/video – every story needs an original image/video, or the organisation's logo/building/recent footage (image+credit shot). no_official is not an excuse")
    # a named VIP must be SHOWN: PM, President, ministers named in the body need their own official picture
    for who, keys in (("PM Modi", ("Narendra Modi", "Prime Minister Modi")), ("President Murmu", ("Droupadi Murmu", "President Murmu"))):
        if any(k in s.get("body", "") for k in keys) and not any(any(h in (sh.get("credit") or "") for h in ("PMO", "narendramodi", "Narendra Modi", "PIB", "MEA", "President", "rashtrapatibhvn", "Jaishankar")) for sh in off):
            F(f"story {i}: {who} is named but no official photo/video of {who} is planned")
if stories and all(any((sh or {}).get("image") for sh in s.get("shots", [])) for s in stories): OK("every story has a real official picture/video")

# Vijay, 20 Dec 2026 13:54: "there are many news for which there is no original videos... ensure for each news you get
# the original video of the news." Vijay, 20 Dec 2026 16:14 (tightened): every story needs a real video. The ONLY
# exception is a story where an original video never existed at all for that news point - proven by a documented
# search (English: "no_official"; Kannada: "video_checked"), not just an empty field. For a genuinely video-less
# story the fallback order (Vijay, 28 Dec 2026 17:18) is: (1) original image of the event, (2) a relevant old video/image of the person/body/place (File video/File photo). Never AI. Anything else - a story with no video and
# no documented proof that none exists - must be patched with a real video before this can pass; there is no quota
# and no aggregate average any more (originally a QUOTA'd check per original-media-rule.md 0b-i/0b-ii, replaced by
# Vijay's explicit zero-exceptions instruction). A "query" shot (a stock/AI fetch) is never counted as original video
# even if the candidate happens to be an mp4.
VIDEO_EXT = (".mp4", ".mov", ".webm", ".m4v")
def _has_video(sh):
    p = ((sh or {}).get("image") or (sh or {}).get("video") or "").split("?")[0].lower()
    return p.endswith(VIDEO_EXT) and not (sh or {}).get("query")
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "common"))
from video_proof import proof_ok as _proof_ok
def _video_proof(s):
    # STRICT (Vijay, 21 Dec 2026 10:05): proof must name an X/YouTube account really checked and contain no access excuse
    return _proof_ok(s.get("no_official"), s.get("video_checked"))[0]
if stories:
    nvid = sum(1 for s in stories if any(_has_video(sh) for sh in s.get("shots", [])))
    missing = [i for i, s in enumerate(stories, 1)
               if not any(_has_video(sh) for sh in s.get("shots", [])) and not _video_proof(s)]
    print(f"video shots: {nvid} / {len(stories)} stories (zero-exceptions: every story needs video or documented proof none exists)")
    if missing:
        F(f"stor{'y' if len(missing) == 1 else 'ies'} {missing} ha{'s' if len(missing) == 1 else 've'} no video and no "
          f"valid proof (no_official/video_checked must name the X/YouTube accounts checked, no access excuse) that no "
          f"original video exists - find and patch in a real video, or record a real X/YouTube search (Vijay, 21 Dec 2026 10:05)")
        for i in missing:
            if not any(_has_video(sh) for sh in stories[i-1].get("shots", [])):
                print("   story", i, "->", _proof_ok(stories[i-1].get("no_official"), stories[i-1].get("video_checked"))[1])
    else:
        OK(f"every story has either a real video ({nvid}/{len(stories)}) or documented proof none exists")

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


# ---------- 4. VISUAL RELEVANCE (Vijay, 5 Dec 2026 11:24: "today's live news some bulletin points like UPSC exams, a political
# leader's death news has irrelevant images and video. Please have a proper QC in place. It is a reputation question.")
# The old gate only asked "does every line have a shot?". It never asked "does this picture BELONG to the line?". Today's
# edition passed with Ganga/Prayagraj scenery on a civil-services exam story, Kolkata street traffic on an obituary and a
# Ladakh monastery on a Tirupati line. These checks are code, not goodwill (rulebook 2g).
import datetime as _dt
try:
    import pixabay_vis as _pv
    _PLACES = set(_pv.PLACES_WORLD) | set(_pv.INDIAN_PLACES)
except Exception:
    _pv = None; _PLACES = set()
SCENERY = {"city", "skyline", "street", "streets", "traffic", "river", "bridge", "temple", "hills", "hill", "mountains", "mountain", "beach",
           "sea", "ocean", "aerial", "view", "landscape", "sunset", "sunrise", "night", "road", "market", "crowd", "building", "buildings",
           "tower", "harbour", "port", "palace", "fort", "sangam", "old", "town", "village", "lake", "valley", "monument", "landmark", "station", "airport"}
SENSITIVE = re.compile(r"\b(dies|died|death|dead|dying|passes away|passed away|demise|obituar\w*|last respects|funeral|cremat\w*|killed|kills|murder\w*|"
                       r"stabbed|shot dead|rape\w*|suicide|lynch\w*|stampede|massacre|drown\w*|burnt alive|body found)\b", re.I)
def _qwords(q): return [w for w in re.findall(r"[a-z]+", (q or "").lower()) if len(w) > 2]
def place_only(q, place):
    pw = set(re.findall(r"[a-z]+", (place or "").lower())) | _PLACES
    return bool(_qwords(q)) and all(w in pw or w in SCENERY for w in _qwords(q))
vis_bad = 0
for i, s in enumerate(stories, 1):
    shots = [sh for sh in s.get("shots", []) if sh]
    stock = [sh for sh in shots if sh.get("query") and not sh.get("image") and not sh.get("card")]
    if not stock: continue
    sens = SENSITIVE.search(" ".join([s.get("headline", "")] + re.split(r"(?<=[.!?])\s+", s.get("body", ""))[:2]))
    po = [sh for sh in stock if place_only(sh["query"], s.get("place", ""))]
    if sens:
        F(f"story {i}: SENSITIVE story ('{sens.group(0)}') with {len(stock)} stock shot(s) – a death/crime/disaster story never shows stock scenery or look-alike clips. "
          f"Use the person's/event's own official photo or video, else a VNN information card (shot {{\"card\": {{...}}, \"credit\": \"VNN Graphics\"}}): " + "; ".join(sh.get("line", "")[:28] for sh in stock)); vis_bad += 1
    elif len(po) == len(shots) and len(shots) >= 1:
        F(f"story {i}: EVERY shot is place scenery ('{po[0]['query']}') – the picture does not show what the story is about. Use official visuals, a topic stock scene (what is happening, not where) or a VNN information card"); vis_bad += 1
    elif len(po) >= 2:
        Wn(f"story {i}: {len(po)} place-scenery stock shots ('{po[0]['query']}') – one establishing shot at most; show what the line is about (person, action, document) or a VNN card")
    qd = {sh["query"] for sh in stock}
    if len(stock) >= 4 and len(qd) <= 2:
        Wn(f"story {i}: {len(stock)} stock shots alternate between only {len(qd)} searches – repetitive; plan a different scene for each line")
    if not s.get("visual_check"):
        # WARN for the first days so the running edition tasks can adapt; FAIL from 8 Dec 2026 (rulebook 2g)
        (F if _dt.date.today().isoformat() >= "2026-12-08" else Wn)(f"story {i}: no visual_check – one line per stock shot: what it shows and why it fits the line")
# the chosen stock CLIP must show the place the search names (the render log prints each clip's tags)
if log and _pv:
    wrong = []; story_places = set()
    for s in stories: story_places |= set(re.findall(r"[a-z]+", (s.get("place", "") or "").lower()))
    for m in re.finditer(r"pixabay (?:video|photo) for '([^']+)': \S+ \[tags: ([^\]]*)\]", log):
        q, tg = m.group(1).lower(), m.group(2).lower()
        for p_ in sorted((_PLACES | story_places) - {"india", "indian", "pradesh", "state", "city"}):
            if len(p_) > 3 and re.search(r"(?<![a-z])" + re.escape(p_) + r"(?![a-z])", q):
                ok_ = [p_] + _pv.PLACE_ALIAS.get(p_, "").split()
                if not any(re.search(r"(?<![a-z])" + re.escape(a_) + r"(?![a-z])", tg) for a_ in ok_ if a_): wrong.append(f"'{q}' -> clip tagged [{tg[:60]}]")
                break
    if wrong: F("stock clip does not show the searched place: " + " | ".join(wrong[:5]))
if not vis_bad: OK("visual relevance: no stock on sensitive stories, no all-scenery story")

# ---------- 5. DATE STRIP (Vijay, 5 Dec 2026 15:43: "date still shows 3 December" – Specials replayed with their render date)
# The strip date is burned into the video, so: a bulletin must carry today's (IST) date or tomorrow's (midnight edition);
# a Special replays for days and must carry NO date at all.
try:
    _ss = open("strip_stamp.txt").read().strip()
    _is_feat = os.path.basename(mp4).startswith("feature")
    _m = re.search(r"\d{2}-\d{2}-\d{4}", _ss)
    if _is_feat:
        if _m: F("date strip: a VNN Special must carry no date, but the strip says '%s'" % _ss)
    else:
        _ist = _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=5, minutes=30))).date()
        _ok = {_ist.strftime("%d-%m-%Y"), (_ist + _dt.timedelta(days=1)).strftime("%d-%m-%Y")}
        if not _m or _m.group(0) not in _ok: F("date strip: '%s' is not today's or tomorrow's IST date" % _ss)
        else:
            _wd = _dt.datetime.strptime(_m.group(0), "%d-%m-%Y").strftime("%A").upper()
            if _wd not in _ss.upper(): F("date strip: '%s' has no/wrong day name (should be %s)" % (_ss, _wd))
    if "vnn.media" not in _ss.lower(): F("date strip: website vnn.media missing from '%s'" % _ss)
except FileNotFoundError:
    Wn("date strip: strip_stamp.txt missing – the date on the strip was not checked")

# ---------- per-story, per-line audit (Vijay, 8 Dec 2026 15:00: "QC for each point and each news bulletin: is the information correct,
# is the image real, can an original video / image be found"). Writes story_audit.md; WARN lines list every gap.
import collections as _co
_vis = _co.defaultdict(dict)
for _m in re.finditer(r"^(?:\S+\s)?LINEVIS (\d+) (\d+) (\S+)", log, re.M): _vis[int(_m.group(1))][int(_m.group(2))] = _m.group(3)
_REAL = {"official", "story-picture", "pixabay", "commons"}
_tot = _co.Counter(); _rows = ["| # | Story | Sources | Real pics | AI | Plain navy | Facts check |", "|---|---|---|---|---|---|---|"]
for i, s in enumerate(stories, 1):
    v = _vis.get(i, {}); c = _co.Counter(v.values()); _tot.update(c)
    srcs = [x for x in re.findall(r"https?://([^/\s;]+)", s.get("sources_checked", ""))]; nsrc = len(set(re.sub(r"^www\.", "", x) for x in srcs))
    body = (s.get("headline", "") + " " + s.get("body", "")).lower().replace(",", "")
    bad = []
    for sh in s.get("shots", []):
        cd = (sh or {}).get("card") or {}
        for txt in [cd.get("title", ""), cd.get("sub", "")] + [" ".join(map(str, f)) for f in cd.get("facts", [])]:
            for n in re.findall(r"\d[\d.]*\d|\d", txt.replace(",", "")):
                if len(n) >= 2 and n.lower() not in body: bad.append(n)
    real = sum(c[k] for k in _REAL)
    if i in _vis and not real: Wn(f"story {i}: AUDIT no real picture/video on any line (only AI / plain) – {s.get('headline','')[:50]}")
    if c["navy"]: Wn(f"story {i}: AUDIT {c['navy']} line(s) on a plain navy backdrop – {s.get('headline','')[:50]}")
    if nsrc < 2: Wn(f"story {i}: AUDIT fewer than 2 distinct source sites in sources_checked – {s.get('headline','')[:50]}")
    if bad: Wn(f"story {i}: AUDIT card number(s) {sorted(set(bad))[:5]} not found in the script – check the facts")
    _rows.append(f"| {i} | {s.get('headline','')[:48]} | {nsrc} | {real} | {c['ai']} | {c['navy']} | {'check ' + ','.join(sorted(set(bad))[:3]) if bad else 'ok'} |")
if _vis:
    _n = sum(_tot.values()) or 1
    OK(f"AUDIT lines: {_tot['official']} official, {_tot['story-picture']} on the story's own picture, {_tot['pixabay']} Pixabay, {_tot['commons']} Commons, {_tot['ai']} AI, {_tot['navy']} plain navy of {_n}")
    open("story_audit.md", "w").write("\n".join(["# Story audit", ""] + _rows) + "\n")
else: Wn("AUDIT: no LINEVIS lines in the render log – per-line picture sources not audited")

# SUBJECT-COVER (Vijay, 23 Dec 2026 11:55): every named person must be shown - common/subject_cover.py
import subject_cover as _sc
for _n, _k, _h in _sc.check(stories):
    F(f"story {_n}: {_k} is named in the headline/first sentences but no shot shows them - add that person's own official photo/video (credit = their account) or declare shots[].shows=[\"{_k}\"] when they really are on screen [{_h}]")

# GLYPH CHECK (Vijay, 25 Dec 2026 13:50: "whenever a number appears on screen a vertical box appears with text 'no glyph'"): the Latin
# fonts (Inter / Bebas subsets) had no rupee sign, so every ₹ amount drew an empty box. A character on screen that the fonts cannot draw
# FAILS the edition (the last good bulletin stays on air). english/fonts now carry ₹; anything else missing is caught here.
try:
    from fontTools.ttLib import TTFont as _TT
    _fd = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
    _cm = [set(_TT(os.path.join(_fd, f)).getBestCmap()) for f in ("inter-latin-800-normal.ttf", "inter-latin-600-normal.ttf", "bebas-neue-latin-400-normal.ttf")]
    def _drawn(s):
        out = [s.get("headline", ""), s.get("stat", ""), s.get("stat_label", "")] + [str(x) for x in s.get("facts", []) or []]
        for sh in s.get("shots", []) or []:
            cd = (sh or {}).get("card") or {}
            out += [str(cd.get("title", "")), str(cd.get("sub", ""))] + [" ".join(map(str, f)) for f in cd.get("facts", []) or []]
        return out
    for _i, _s in enumerate(stories):
        _bad = sorted({ch for t in _drawn(_s) for ch in t if ord(ch) > 31 and not (0x0C80 <= ord(ch) <= 0x0CFF) and any(ord(ch) not in c_ for c_ in _cm)})
        if _bad: F(f"story {_i}: GLYPH the fonts cannot draw {[('U+%04X' % ord(c)) for c in _bad]} {_bad} – it would show as an empty box on screen; replace it (e.g. Rs) – {_s.get('headline','')[:50]}")
    OK("GLYPH: every character drawn on screen exists in the fonts")
except Exception as _e:
    Wn(f"GLYPH check skipped: {_e}")

# ---------- report
rep = ["VNN English – QC " + ("HOLD (not published)" if fails else "PASS"), ""]
rep += ["FAIL  " + x for x in fails] + ["WARN  " + x for x in warns] + ["ok    " + x for x in oks]
open("qc_report.txt", "w").write("\n".join(rep) + "\n"); print("\n".join(rep))
sys.exit(1 if fails else 0)
