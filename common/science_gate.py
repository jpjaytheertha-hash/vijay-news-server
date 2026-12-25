#!/usr/bin/env python3
"""Strict pre-render gate for National and International News parts (both channels).
usage: python3 common/science_gate.py <english|kannada>/science_N.json   -> exit 1 on any FAIL
Encodes Vijay's past reports (picture-relevance, data-strip, AI-letters, pointer pauses, overlay) as hard checks.
Written 10 Dec 2026. Static checks only; the render-time QC (english/qc.py, kannada strict QC) still runs after."""
import json, os, re, sys, collections
f = sys.argv[1]; d = json.load(open(f)); ch = "kannada" if "kannada" in f else "english"; root = os.path.dirname(os.path.abspath(f))
KN = ch == "kannada"; fails = []; warns = []; oks = []
def F(m): fails.append(m)
def W(m): warns.append(m)
LABEL = "ರಾಷ್ಟ್ರೀಯ ಮತ್ತು ಅಂತರರಾಷ್ಟ್ರೀಯ ಸುದ್ದಿ" if KN else "National and International News"
S = d.get("stories", [])
if d.get("segment") != "national_international": F("top-level segment != national_international")
if not isinstance(d.get("segment_part"), int) or not isinstance(d.get("segment_parts"), int): F("segment_part / segment_parts missing")
# FEATURE stories (Vijay 25 Dec 2026): a story with "feature": true plays an original official video up to 2-5 min with its own sound;
# it counts as 4 normal stories for length and as 400 spoken words. Fewer, more detailed stories are fine.
FEAT = sum(1 for s in S if s.get("feature"))
if not (10 <= len(S) <= 30) or len(S) + 3 * FEAT < 18 or len(S) > 30: F(f"{len(S)} stories + {FEAT} feature(s) (need 18-30 story-equivalents, a feature = 4, for 20-30 min)")
words = sum(len((s.get("body") or "").split()) for s in S)
if words + 400 * FEAT < (1900 if KN else 2900): F(f"only {words} spoken words (+{FEAT} feature(s)): too short for 20 min (need >= {1900 if KN else 2900})")
if words > (3600 if KN else 4800): F(f"{words} spoken words: too long for 30 min")
for k in ("intro", "outro"):
    t = d.get(k, "")
    if not t: F(f"{k} missing")
    if re.search(r"\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|february|march|april|may|june|july|august|september|october|november|december)\b", t, re.I): F(f"{k} speaks a date")
if LABEL.lower() not in (d.get("intro", "")).lower(): F("intro does not say the programme name")
if "VNN" not in (d.get("outro", "")) and "ವಿಎನ್‌ಎನ್" not in d.get("outro", ""): W("outro lacks VNN")
POL = r"\b(election|poll|bjp|congress|aap|tmc|dmk|mla|mp\b|chief minister|opposition|rally|manifesto|assembly|lok sabha|rajya sabha|cabinet|coalition|vote)\b|ಚುನಾವಣೆ|ಬಿಜೆಪಿ|ಕಾಂಗ್ರೆಸ್|ವಿಧಾನಸಭೆ|ಮುಖ್ಯಮಂತ್ರಿ|ವಿರೋಧ ಪಕ್ಷ|ಸಂಸತ್ತು"
STOCK = r"pixabay|pexels|unsplash|shutterstock|istock|stock|getty|alamy|freepik"
OUTLET = r"ndtv|times of india|hindu|indian express|hindustan|bbc|cnn|reuters|ani\b|pti\b|ians|deccan|india today|news18|republic|zee|aaj tak|prajavani|vijay karnataka|tv9|ಪ್ರಜಾವಾಣಿ"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try: import infographic as _IG
except Exception: _IG = None
used = collections.Counter(); vids = 0; nums = 0; strips_n = 0; cards = 0; shots_n = 0; labels = collections.Counter()
for i, s in enumerate(S, 1):
    p = f"S{i} '{(s.get('headline') or '')[:40]}'"
    if s.get("section") != LABEL: F(f"{p}: section must be exactly '{LABEL}'")
    if not s.get("tag"): F(f"{p}: topic chip (tag) missing")
    if not s.get("icon"): F(f"{p}: icon missing (dynamic icon)")
    if not s.get("headline") or not s.get("headline_spoken"): F(f"{p}: headline/headline_spoken missing")
    b = s.get("body") or ""; bw = len(b.split())
    if bw < (55 if KN else 85): F(f"{p}: body {bw} words (too thin; need what/who/how/number/why/next)")
    if re.search(POL, b + " " + (s.get("headline") or ""), re.I): F(f"{p}: political/state content in the science programme")
    src = str(s.get("sources_checked") or s.get("source") or "")
    if len([x for x in re.split(r"[;|]| and |\+", src) if x.strip()]) < 2: F(f"{p}: needs >= 2 named sources (incl. primary) in source/sources_checked")
    if not re.search(r"\d{1,2}\s*(dec|ಡಿಸೆಂ)|2026|dec\s*\d", src, re.I): W(f"{p}: sources lack a date/time")
    if re.search(r"(\b[A-Z]{2,}\b)", s.get("headline_spoken") or "" if not KN else "") and not KN:
        pass
    # voice: Latin words in Kannada spoken text must be the AI letters or known; digits are normalised by tts but flag long Latin runs
    if KN:
        lat = re.findall(r"[A-Za-z]{3,}", s.get("headline_spoken", "") + " " + b)
        lat = [x for x in lat if x.upper() != "AI"]
        if lat: W(f"{p}: Latin words in spoken Kannada text {sorted(set(lat))[:6]} (write them in Kannada script unless tts has a rule)")
        if re.search(r"(?<![ಒಂದಎರಡ-ಹ0-9])\b[ಒಂದ|ಎರಡು|ಮೂರು]+\b", ""): pass
    else:
        for m in sorted(set(re.findall(r"\b[A-Z][A-Za-z]*[A-Z][A-Za-z]*\b|\b[A-Z]{3,}\b", b + " " + s.get("headline_spoken", "")))):
            if m in ("NASA", "ISRO", "CERN", "LIGO", "ESA", "JAXA", "NATO", "UNESCO", "WHO", "OpenAI", "DeepMind", "CRISPR", "JWST", "DRDO", "IIT", "IISc", "CSIR", "AIIMS", "ICMR", "DST", "MIT", "ITER", "SpaceX", "VNN", "AI", "GPU", "CPU", "DNA", "RNA", "mRNA", "LLM", "IIM", "DBT", "ONGC"): continue
            W(f"{p}: '{m}' - check the pronunciation (add to english/tts.py PRON or write it spoken)")
    sh = s.get("shots") or []
    if len(sh) < 2: F(f"{p}: needs >= 2 shots (real pictures/clips)")
    real = 0; story_has_video = False
    for x in sh:
        shots_n += 1; im = x.get("image") or x.get("video") or ""; cr = x.get("credit") or ""
        if x.get("card"): cards += 1
        if im:
            if re.search(STOCK, im + cr, re.I): F(f"{p}: stock/fallback picture '{im[-40:]}' (never for a named subject)")
            if im.startswith("http"):
                if not re.search(r"twimg\.com|nasa\.gov|esa\.int|isro\.gov|wikimedia|nature\.com|science\.org|cern\.ch|eso\.org|noirlab|jpl\.nasa|\.gov|\.int|\.edu|\.org|\.ac\.in", im): W(f"{p}: media host not a known official/open source: {im[:60]}")
            else:
                pth = os.path.join(root, im) if not im.startswith("/") else im
                if not (os.path.exists(pth) or os.path.exists(os.path.join(root, "..", im))): F(f"{p}: local file missing {im}")
            used[im] += 1; real += 1
            if im.lower().split("?")[0].endswith((".mp4", ".mov", ".webm")) or "video.twimg" in im: story_has_video = True
            if not cr: F(f"{p}: shot without credit ({im[-30:]})")
            if cr.count("ಚಿತ್ರ ಕೃಪೆ") > 1 or cr.count("Image credit") > 1: F(f"{p}: duplicated credit prefix")
            if re.search(OUTLET, cr, re.I): F(f"{p}: outlet name as picture credit '{cr}' (official owner accounts only)")
            labels[cr] += 1
        elif not x.get("card") and not x.get("query"):
            F(f"{p}: shot has neither picture nor card nor query")
        if not x.get("line"): F(f"{p}: shot without 'line' (cannot be timed to the script)")
    if story_has_video: vids += 1
    if real == 0 and not s.get("no_official"): F(f"{p}: no real media and no no_official reason")
    if not KN and not s.get("visual_check"): W(f"{p}: visual_check (written per-story picture check) missing")
    for _k, _x in enumerate(s.get("infographics") or []):
        _r = _IG.valid(_x) if _IG else None
        if _r: F(f"{p}: infographic {_k}: {_r}")
    hasnum = bool(re.search(r"\d", " ".join(map(str, s.get("facts") or [])) + " " + b)) and bool(re.search(r"\d", b))
    strips = s.get("strips") or []; strips_n += len(strips)
    if len(strips) > 3: F(f"{p}: > 3 strips")
    if hasnum: nums += 1
    for st in strips:
        its = st.get("items") or []
        if not (1 <= len(its) <= 5): F(f"{p}: strip needs 1-5 blocks")
    for x in sh:
        c = x.get("card") or {}
        if c and not KN and len(sh) and sum(1 for y in sh if y.get("card")) > len(sh) / 2: W(f"{p}: more than half of the shots are cards"); break
    if not KN and not strips and s.get("data_card") not in (True, "True", "true") and not s.get("stat") and re.search(r"\d", b): W(f"{p}: number story without a strip/data graphic")
    if KN and re.search(r"\d", b) and not strips and not s.get("infographics"): W(f"{p}: number story without a bottom strip")
    if re.search(r"ಸತ್ಯ|ಮಿಥ್ಯೆ", b) and not re.search(r"(ಸತ್ಯ|ಮಿಥ್ಯೆ)\s*[:\-]|ಒಂದು[,:]|ಎರಡು[,:]", b): W(f"{p}: pointer/ಸತ್ಯ-ಮಿಥ್ಯೆ not written 'pointer, text' (pause rule)")
rep = [(k, v) for k, v in used.items() if v > 3]
for k, v in rep: F(f"picture used {v}x (max 3): {k[-50:]}")
if S and vids < max(4, len(S) // 4): F(f"only {vids}/{len(S)} stories have a real video clip (need >= {max(4, len(S)//4)}; official channels have video for most science items)")
if shots_n and cards / shots_n > 0.25: F(f"{cards}/{shots_n} shots are cards (max 25%)")
if nums >= 6 and strips_n < nums // 3: F(f"{nums} number stories but only {strips_n} strips/graphics")
heads = [re.sub(r"\W+", " ", (s.get("headline") or "").lower()) for s in S]
if len(set(heads)) < len(heads): F("duplicate headlines")
for k in ("highlights",):
    pass
print(f"science_gate {f}: stories={len(S)} words={words} video-stories={vids} strips={strips_n} cards={cards}/{shots_n}")
for m in fails: print("FAIL ", m)
for m in warns: print("WARN ", m)
print("RESULT", "FAIL" if fails else "PASS", f"({len(fails)} fail, {len(warns)} warn)")
sys.exit(1 if fails else 0)
