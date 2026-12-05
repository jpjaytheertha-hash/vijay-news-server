"""Vijay News – free stock visuals from Pixabay (Pixabay Content License: free, no attribution required;
we still show "Pixabay" in the label). Vijay, 26 Nov 2026: "for each news bit we could use relevant images" /
"or short AI videos for each news bit and play it in loop until the script reading is done".

fetch(story, used, broll_dir) -> (path, kind) where kind is "video" or "photo", or (None, None).
Key: ~/.vijaynews_pixabay_key (typed by Vijay). Query: story["image_query"] (English, written by the bulletin
task) or keywords mapped from the English headline/body below.
"""
import json, os, re, subprocess, urllib.parse

KEYFILE = os.path.expanduser("~/.vijaynews_pixabay_key")
FAKE_TAGS = ("cartoon", "animation", "animated", "3d", "render", "illustration", "vector", "texture", "abstract", "background",
             "motion graphic", "particles", "loop", "icon", "clipart", "drawing", "emoji", "fractal", "digital art")
INDIA_TAGS = ("india", "indian", "bangalore", "bengaluru", "mumbai", "delhi", "kerala", "rajasthan", "kolkata", "chennai",
              "hyderabad", "mysore", "karnataka", "goa", "varanasi", "jaipur", "hindu", "rupee", "assam")

# English keyword in headline/body (lower case) -> Pixabay search words, most specific first
KW = [
    ("hockey", "field hockey"), ("cricket", "cricket match"), ("football", "football match"), ("kabaddi", "kabaddi"),
    ("badminton", "badminton"), ("tennis", "tennis"), ("chess", "chess"), ("olympic", "athletics stadium"),
    ("air force", "fighter jet"), ("fighter", "fighter jet"), ("airline", "airplane"), ("airport", "airport"), ("rocket", "rocket launch"),
    ("isro", "rocket launch"), ("satellite", "satellite space"), ("space", "space satellite"),
    ("sensex", "stock market"), ("nifty", "stock market"), ("shares", "stock market"), ("stock", "stock market"), ("gold price", "gold jewellery"),
    ("rupee", "indian rupee notes"), ("currency", "indian rupee notes"), ("loan", "indian bank branch"), ("atm", "indian atm"), ("inflation", "market vegetables"), ("gdp", "economy finance"), ("rbi", "indian bank branch"),
    ("port", "container port"), ("ship", "cargo ship"), ("railway", "train india"), ("train", "train india"), ("metro", "metro train"),
    ("traffic", "city traffic"), ("highway", "highway traffic"), ("tunnel", "tunnel road"),
    ("elephant", "elephants"), ("tiger", "tiger"), ("forest", "forest"), ("power", "power lines"), ("electricity", "power lines"),
    ("rain", "heavy rain"), ("flood", "flood water"), ("cyclone", "storm clouds"), ("storm", "storm clouds"), ("earthquake", "cracked ground"),
    ("heatwave", "hot sun"), ("pollution", "smog city"), ("smog", "smog city"), ("fog", "fog winter morning"), ("mining", "mining"),
    ("virus", "virus laboratory"), ("hospital", "hospital"), ("vaccine", "vaccine"), ("health", "healthcare"), ("doctor", "doctor stethoscope"),
    ("film festival", "film festival cinema"), ("box office", "movie theater"), ("film", "cinema"), ("ott", "streaming tv"),
    ("artificial intelligence", "artificial intelligence"), ("ai ", "artificial intelligence"), ("chatbot", "chatbot"),
    ("robot", "robot"), ("whatsapp", "smartphone chat"), ("google", "search engine laptop"), ("smartphone", "smartphone"),
    ("youtube", "video streaming"), ("instagram", "social media phone"), ("social media", "social media phone"), ("meta", "social media phone"),
    ("semiconductor", "computer chip"), ("chip", "computer chip"), ("data centre", "data center servers"), ("cyber", "cyber security"),
    ("electric vehicle", "electric car charging"), ("ev ", "electric car charging"), ("car", "car"), ("motorcycle", "motorcycle"),
    ("bank", "indian bank branch"), ("msme", "small business workshop"), ("startup", "startup team office"), ("it ", "software office"),
    ("jobs", "office workers"), ("election", "election voting"), ("vote", "election voting"), ("constitution", "constitution"),
    ("supreme court", "court justice"), ("court", "court justice"), ("police", "police"), ("school", "school classroom"),
    ("university", "university students"), ("farmer", "farmer field"), ("agriculture", "agriculture field"), ("water", "water"),
    ("budget", "money budget"), ("tariff", "trade containers"), ("trade", "trade"), ("oil", "oil refinery"), ("drone", "drone"),
    ("army", "army"), ("military", "army"), ("war", "army"), ("summit", "handshake flags"), ("agreement", "handshake agreement"),
    ("deal", "handshake agreement"), ("parliament", "parliament building"), ("lok sabha", "parliament building"),
]
# Vijay, 27 Nov: "when it is india related bank news show indian related banks, currencies etc not dollar or other
# country essence" – clips for Indian stories must never show foreign money, flags or cities.
FOREIGN_TAGS = ("dollar", "dollars", "usd", "euro", "pound sterling", "british pound", "yen", "yuan", "renminbi", "won",
                "american flag", "us flag", "usa flag", "united states", "america", "wall street", "new york", "manhattan", "spacex", "tesla",
                "london", "british", "england", "chinese", "china", "japan", "japanese", "europe", "european", "germany",
                "france", "canada", "australia", "dubai", "saudi", "russia", "brazil", "mexico", "bitcoin", "crypto")
INDIA_WORDS = ("india", "indian", "bhopal", "lucknow", "ahmedabad", "patna", "chandigarh", "amritsar", "srinagar", "kochi",
               "guwahati", "agra", "udaipur", "bhubaneswar", "jaipur", "varanasi", "mizoram", "nagaland", "manipur", "meghalaya", "delhi", "mumbai", "bengaluru", "bangalore", "chennai", "kolkata", "hyderabad", "pune",
               "kerala", "karnataka", "tamil nadu", "maharashtra", "gujarat", "punjab", "bihar", "uttar pradesh", "rajasthan",
               "assam", "odisha", "telangana", "andhra", "goa", "jammu", "kashmir", "rbi", "sebi", "isro", "rupee", "lok sabha",
               "rajya sabha", "sensex", "nifty", "bcci", "iit", "aiims", "infosys", "tcs", "wipro", "reliance", "tata", "adani", "hdfc", "sbi", "ಕರ್ನಾಟಕ", "ಬೆಂಗಳೂರು", "ಭಾರತ")
def is_india(s):
    """True when the story is about India (all NATIONAL stories, and any other story whose place/headline is Indian)."""
    if s.get("tag") in ("NATIONAL", "ರಾಜ್ಯ", "ರಾಷ್ಟ್ರೀಯ"): return True
    if s.get("tag") in ("INTERNATIONAL", "ಅಂತರರಾಷ್ಟ್ರೀಯ"): return False
    t = (s.get("place", "") + " " + s.get("headline", "")).lower()
    return any(w in t for w in INDIA_WORDS)

TAG_DEFAULT = {"NATIONAL": "india", "INTERNATIONAL": "world globe", "BUSINESS": "stock market", "SPORTS": "sports stadium",
               "CINEMA": "cinema film", "TECH": "technology", "SCIENCE": "science laboratory"}


# the clip's tags MUST contain one of these words (Vijay, 26 Nov: hockey story showed football)
REQUIRE = {"field hockey": ["hockey"], "football match": ["football", "soccer"], "cricket match": ["cricket"],
           "kabaddi": ["kabaddi"], "badminton": ["badminton"], "tennis": ["tennis"], "chess": ["chess"],
           "fighter jet": ["jet", "aircraft", "airplane", "plane", "air show"], "elephants": ["elephant"], "tiger": ["tiger"]}
EXCLUDE = {"indian bank branch": ["river", "bank of", "shore"], "field hockey": ["ice", "puck", "soccer", "football"], "football match": ["american football", "rugby"], "cricket match": ["insect"], "fighter jet": ["toy"]}
STOP = {"and", "the", "of", "a", "in", "city", "match", "india", "indian", "players", "training", "field", "stock", "footage", "video", "clip", "news"}


def _fits(q, tags):
    """The clip's own tags must contain a main word of the query, and none of the excluded words."""
    t = (tags or "").lower()
    if any(x in t for x in EXCLUDE.get(q, [])): return False
    base = q[7:] if q.startswith("indian ") else q
    if base in REQUIRE: return any(x in t for x in REQUIRE[base]) and not any(x in t for x in EXCLUDE.get(base, []))
    # Vijay, 27 Nov: hockey story showed tennis – a sport named in the search MUST be in the clip's tags,
    # and a clip tagged with a different sport is rejected
    SPORTS = ["hockey", "cricket", "football", "soccer", "tennis", "badminton", "kabaddi", "chess", "basketball",
              "volleyball", "baseball", "golf", "rugby", "athletics", "wrestling", "boxing"]
    ql = base.lower(); want = [sp for sp in SPORTS if sp in ql]
    if want:
        if not any(sp in t for sp in want): return False
        if any(sp in t for sp in SPORTS if sp not in want and not (sp == "soccer" and "football" in want)): return False
        if "hockey" in want and "ice" not in ql and any(x in t for x in ("ice", "puck", "skate", "rink")): return False   # Indian hockey = field hockey
    words = [w for w in ql.split() if w not in STOP]
    return not words or any(w.rstrip('s')[:6] in t for w in words)


def queries(s):
    out = []
    for q in list(s.get("image_queries") or [])[:1] + [s.get("image_query")]:
        if q and q not in out: out.append(q)
    text = (s.get("headline", "") + " " + s.get("body", "")).lower() + " "
    hits = sorted(((text.find(k), v) for k, v in KW if k in text), key=lambda x: x[0])
    for _, v in hits[:2]:
        if v not in out: out.append(v)
    out.append(TAG_DEFAULT.get(s.get("tag", ""), "news"))
    return out


_CACHE = {}
def _get(url):
    """Pixabay allows ~100 requests a minute; a 32-story bulletin asks for more. 29 Nov: after story 12 every request
    failed silently and 12 stories got no picture at all. Now: cache repeats, wait and retry on 429/5xx, log failures."""
    if url in _CACHE: return _CACHE[url]
    import time
    for attempt in range(6):
        r = subprocess.run(["curl", "-sSL", "-m", "30", "-w", "\n%{http_code}", url], capture_output=True, text=True)
        body, _, code = (r.stdout or "").rpartition("\n")
        if code == "200" and body:
            try: _CACHE[url] = json.loads(body); return _CACHE[url]
            except ValueError: pass
        if code in ("429", "500", "502", "503", "504", "000"):
            wait = 20 * (attempt + 1); print(f"pixabay HTTP {code} – waiting {wait}s (rate limit)", flush=True); time.sleep(wait); continue
        print(f"pixabay request failed: HTTP {code}", flush=True); break
    return {}


def _download(url, dest):
    if os.path.exists(dest): return True
    r = subprocess.run(["curl", "-sSfL", "-m", "120", "-o", dest + ".part", url])
    if r.returncode == 0 and os.path.exists(dest + ".part") and os.path.getsize(dest + ".part") > 20000:
        os.replace(dest + ".part", dest); return True
    try: os.remove(dest + ".part")
    except OSError: pass
    return False


GENERIC_NEED = {"man", "woman", "people", "person", "india", "indian", "city", "student", "students", "government", "news", "meeting", "conference"}

CTX_STOP = STOP | {"is", "are", "was", "were", "be", "been", "has", "have", "had", "will", "would", "can", "could", "to", "for",
    "on", "at", "by", "with", "from", "that", "this", "it", "its", "as", "an", "or", "but", "not", "after", "before", "over",
    "into", "about", "says", "said", "say", "their", "they", "he", "she", "his", "her", "who", "which", "more", "most", "than",
    "also", "now", "today", "new", "first", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
    "hundred", "thousand", "lakh", "crore", "million", "per", "cent", "year", "years", "week", "day", "days", "minister", "government"}

def _words(text):
    import re as _re
    return [w for w in _re.findall(r"[a-z]+", (text or "").lower()) if len(w) > 2 and w not in CTX_STOP]

def _has(word, tags):
    import re as _re
    st = word.rstrip("s")
    return bool(_re.search(r"(?<![a-z])" + _re.escape(st[:7] if len(st) > 7 else st), tags))

GENERIC_CTX = {"building", "buildings", "view", "landscape", "light", "lights", "night", "plant", "people", "man", "woman",
    "architecture", "travel", "water", "nature", "close", "closeup", "screen", "great", "hall", "aerial", "old", "big", "small",
    "work", "working", "office", "public", "official", "officials", "house", "centre", "center", "area", "scene", "street"}
# Countries / cities / national markers: a clip tagged with a place the story is not about shows the wrong country
# (30 Nov QC: Brazil's congress for Madrid, Israel's Masada for Pakistan, Addis Ababa hall for Delhi, Prague army
# helicopter, NASA shuttle for DRDO)
PLACES_WORLD = ["afghanistan", "albania", "algeria", "argentina", "armenia", "australia", "austria", "azerbaijan", "bahrain",
    "bangladesh", "belarus", "belgium", "bhutan", "bolivia", "bosnia", "brazil", "brasilia", "bulgaria", "cambodia", "cameroon",
    "canada", "chile", "china", "beijing", "shanghai", "colombia", "croatia", "cuba", "cyprus", "czech", "prague", "denmark",
    "egypt", "cairo", "ethiopia", "addis ababa", "finland", "france", "paris", "georgia", "germany", "berlin", "ghana", "greece",
    "athens", "hungary", "iceland", "indonesia", "jakarta", "bali", "iran", "tehran", "iraq", "ireland", "israel", "jerusalem",
    "tel aviv", "masada", "italy", "rome", "venice", "japan", "tokyo", "kyoto", "jordan", "kazakhstan", "kenya", "nairobi",
    "korea", "seoul", "pyongyang", "kuwait", "laos", "lebanon", "libya", "malaysia", "kuala lumpur", "maldives", "mexico",
    "mongolia", "morocco", "myanmar", "nepal", "kathmandu", "netherlands", "amsterdam", "hague", "new zealand", "nigeria", "norway",
    "oman", "muscat", "pakistan", "islamabad", "karachi", "lahore", "peru", "philippines", "manila", "poland", "warsaw", "portugal",
    "lisbon", "qatar", "doha", "romania", "russia", "moscow", "saudi", "riyadh", "mecca", "singapore", "slovakia", "slovenia",
    "south africa", "spain", "madrid", "barcelona", "sri lanka", "colombo", "sudan", "sweden", "switzerland", "geneva", "zurich",
    "syria", "taiwan", "taipei", "tanzania", "thailand", "bangkok", "turkey", "istanbul", "uganda", "ukraine", "kyiv", "kiev",
    "emirates", "dubai", "abu dhabi", "england", "london", "british", "scotland", "wales", "somerset", "usa", "america", "american",
    "new york", "manhattan", "washington", "california", "los angeles", "las vegas", "chicago", "miami", "texas", "florida", "nasa",
    "uruguay", "uzbekistan", "venezuela", "vietnam", "hanoi", "yemen", "zambia", "zimbabwe", "europe", "european", "africa",
    "india", "indian", "delhi", "mumbai", "bangalore", "bengaluru", "kolkata", "chennai", "hyderabad", "kerala", "goa", "varanasi",
    "ganges", "ganga", "rajasthan", "jaipur", "agra", "punjab", "himalaya", "kashmir", "assam", "sikkim", "darjeeling", "christchurch"]
PLACE_ALIAS = {"usa": "america united states us american washington new york", "america": "united states us american usa washington",
    "american": "united states usa us america washington", "british": "england uk britain london", "england": "uk britain london",
    "nasa": "united states usa america space", "spacex": "spacex starlink musk", "tesla": "tesla musk", "brasilia": "brazil", "masada": "israel", "addis ababa": "ethiopia",
    "prague": "czech", "pyongyang": "north korea", "ganges": "ganga india", "ganga": "ganges india", "indian": "india",
    "himalaya": "india nepal sikkim", "darjeeling": "india west bengal", "somerset": "england uk britain"}

INDIAN_PLACES = ["india", "indian", "delhi", "mumbai", "bangalore", "bengaluru", "kolkata", "chennai", "hyderabad", "kerala",
    "goa", "varanasi", "ganges", "ganga", "rajasthan", "jaipur", "agra", "punjab", "himalaya", "kashmir", "assam", "sikkim",
    "darjeeling", "west bengal", "bengal", "farakka", "andhra", "visakhapatnam", "tamil nadu", "karnataka", "gujarat", "bihar",
    "odisha", "maharashtra", "uttar pradesh", "madhya pradesh", "bhopal", "mizoram", "aizawl", "madurai"]

def place_conflict(tags, context):
    """A clip tagged with a country/city that the story's place and sentence never mention -> wrong country."""
    import re as _re
    ctx = " " + (context or "").lower() + " "
    for p_ in PLACES_WORLD:
        if _re.search(r"(?<![a-z])" + _re.escape(p_) + r"(?![a-z])", tags):
            if p_ in INDIAN_PLACES and (any(w in ctx for w in INDIA_WORDS) or any(w in ctx for w in INDIAN_PLACES)): continue
            ok_ = [p_] + PLACE_ALIAS.get(p_, "").split()
            if not any(_re.search(r"(?<![a-z])" + _re.escape(a) + r"(?![a-z])", ctx) for a in ok_ if a): return p_
    return None

CONFLICT = [("airsoft", "asg", "paintball", "gunshow", "cosplay", "reenactment"), ("food", "cuisine", "dish", "meal", "recipe", "vegetable", "cabbage", "cooking"), ("weed", "cannabis", "marijuana", "thc", "cbd", "hemp"), ("trump", "biden", "republican", "democrat", "warren"),
    ("stadium", "bleachers", "soccer", "football", "arena"), ("storm", "clouds", "cloudy", "thunderstorm"),
    ("shuttle", "apollo", "saturn", "challenger", "columbia"), ("windmill", "turbine", "wind power", "wind farm", "wind energy"),   # 5 Dec QC: a Space Shuttle liftoff on a Falcon 9 line, wind turbines on a shadow-fleet line
    ("christmas", "halloween", "easter", "santa"), ("wedding", "bride", "groom"), ("great wall",),
    ("dog", "cat", "monkey", "macaque", "puppy", "kitten"), ("toy", "lego", "miniature"), ("covid", "coronavirus", "pandemic")]

def context_score(q, tags, context="", need=None, place=""):
    """Vijay, 30 Nov: "the video search should be whole context not just one word from the news pointer".
    A clip must match the WHOLE line, not one word: at least 2 main words of the search (all of them when it has
    only 1–2), and it is ranked by how much of the spoken sentence, the need words and the place its tags cover.
    Returns -1 when the clip does not fit the context."""
    t = (tags or "").lower()
    ctx_all = " ".join([q, context or "", " ".join(need or []), place or ""]).lower()
    # 30 Nov QC: a clip whose tags carry an off-topic subject the line never mentions is rejected (cannabis photo for
    # "scales of justice", a football stadium for Spain's parliament, a Trump/Biden ballot for Spain's vote, storm clouds
    # for a refinery at night)
    for grp in CONFLICT:
        if any(_has(c, t) for c in grp) and not any(c in ctx_all for c in grp): return -1
    if place_conflict(t, ctx_all): return -1
    # 5 Dec 2026 (QC upgrade): a search that NAMES a place ("tirupati temple hills") only accepts a clip whose tags carry
    # that place – "temple" + "hills" alone gave a Ladakh monastery for Tirupati
    import re as _re2
    for p_ in PLACES_WORLD + _words(place):
        if p_ in ("india", "indian") or not _re2.search(r"(?<![a-z])" + _re2.escape(p_) + r"(?![a-z])", (q or "").lower()): continue
        ok_ = [p_] + PLACE_ALIAS.get(p_, "").split()
        if not any(_re2.search(r"(?<![a-z])" + _re2.escape(a_) + r"(?![a-z])", t) for a_ in ok_ if a_): return -1
    qw = list(dict.fromkeys(w for w in _words(q) if w not in GENERIC_CTX))   # generic words never count as a match
    hit_q = [w for w in qw if _has(w, t)]
    if qw and len(hit_q) < min(2, len(qw)): return -1
    cw = [w for w in dict.fromkeys(_words(context)) if w not in qw]
    hit_c = [w for w in cw if _has(w, t)]
    hit_n = [x for x in (need or []) if _has(x.lower(), t)]
    hit_p = [w for w in _words(place) if _has(w, t)]
    return 3 * len(hit_q) + 2 * len(hit_n) + len(hit_c) + 2 * len(hit_p)


def fetch(s, used, broll_dir, want_video=True, photos=True, qlist=None, need=None, context=None):
    """Order (Vijay, 27 Nov: videos, Indian where the story is Indian): Indian video -> general video ->
    Indian photo -> general photo. Returns (path, "video"|"photo") or (None, None)."""
    if not os.path.exists(KEYFILE): return None, None
    key = open(KEYFILE).read().strip()
    os.makedirs(broll_dir, exist_ok=True)
    qs = _indian_first(s, qlist or queries(s)); india = is_india(s)
    def ok(q, h):
        t = (h.get("tags") or "").lower()
        if not _fits(q, t): return False
        if context_score(q, t, (context or "") + " " + s.get("body", "") + " " + s.get("headline", ""), need, s.get("place", "")) < 0: return False   # whole-context match (30 Nov)
        # Vijay, 29 Nov: RBI story showed monkeys – "man" matched "human"/"macaque" as a substring. Need words now
        # match whole words of the clip's tags only, and generic words alone never qualify a clip.
        if need:
            import re as _re
            nz = [x for x in need if x.lower() not in GENERIC_NEED] or need
            if not any(_re.search(r"(?<![a-z])" + _re.escape(x.lower()) + r"(?![a-z])", t) for x in nz): return False
        # Vijay, 30 Nov 15:19: a Supreme Court line showed a TENNIS court – a court of law never gets a sports court
        if any(w in (q + " " + " ".join(need or [])).lower() for w in ("court", "judge", "justice", "gavel", "law")) and \
           any(w in t for w in ("tennis", "basketball", "badminton", "volleyball", "squash", "sport", "ball", "racket", "playground", "food court")): return False
        if q.startswith("indian ") and not any(x in t for x in INDIA_TAGS): return False
        if india and not s.get("place_query_active") and any(x in t for x in FOREIGN_TAGS): return False   # no dollars, foreign flags or cities for Indian news (a line naming a foreign place may show it)
        return True
    if india and not need and os.environ.get("VN_INDIA_STRICT", "1") == "1":
        # Vijay, 27 Nov: Indian stories must LOOK Indian – try Indian-tagged clips first, then an Indian-tagged
        # PHOTO (slow zoom) – only then a general clip. A real rupee photo beats an unrelated animation.
        r = fetch(s, used, broll_dir, want_video=want_video, photos=photos, qlist=qlist, need=INDIA_TAGS, context=context)
        if r[0]: return r
    if want_video:
        for q in qs:
            d = _get(f"https://pixabay.com/api/videos/?key={key}&q={urllib.parse.quote(q)}&safesearch=true&per_page=15&order=popular")
            hits_ = sorted(d.get("hits", []), key=lambda h: -context_score(q, (h.get("tags") or "").lower(), context or "", need, s.get("place", "")))
            for h in hits_:
                vid = "pxv_%s" % h.get("id")
                if vid in used or h.get("duration", 0) < 5 or not ok(q, h): continue
                # Vijay, 27 Nov: "very relevant and near to real" – real camera footage only, no cartoons/animations/textures
                if h.get("type", "film") != "film" or any(x in (h.get("tags") or "").lower() for x in FAKE_TAGS): continue
                v = h.get("videos", {})   # clips play full screen – take the HD (medium, ~1920x1080) file
                hd = v.get("medium") if (v.get("medium") or {}).get("width", 0) <= 1920 else None
                u = (hd or v.get("small") or v.get("tiny") or {}).get("url")
                if not u: continue
                dest = os.path.join(broll_dir, vid + ("_hd" if hd else "") + ".mp4")
                if _download(u, dest):
                    used.add(vid); print(f"pixabay video for '{q}': {vid} [tags: {h.get('tags') or ''}]", flush=True); return dest, "video"
    if photos:
        for q in qs:
            d = _get(f"https://pixabay.com/api/?key={key}&q={urllib.parse.quote(q)}&image_type=photo&orientation=horizontal&safesearch=true&per_page=15&order=popular")
            hits_ = sorted(d.get("hits", []), key=lambda h: -context_score(q, (h.get("tags") or "").lower(), context or "", need, s.get("place", "")))
            for h in hits_:
                pid = "pxp_%s" % h.get("id")
                if pid in used or not ok(q, h) or any(x in (h.get("tags") or "").lower() for x in FAKE_TAGS): continue
                u = h.get("largeImageURL") or h.get("webformatURL")
                if not u: continue
                dest = os.path.join(broll_dir, pid + ".jpg")
                if _download(u, dest):
                    used.add(pid); print(f"pixabay photo for '{q}': {pid} [tags: {h.get('tags') or ''}]", flush=True); return dest, "photo"
    return None, None


def still_from_video(path):
    """A still frame (for the vertical Shorts, which use pictures)."""
    out = path[:-4] + "_still.jpg"
    if not os.path.exists(out):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2", "-i", path, "-frames:v", "1", "-q:v", "3", out])
    return out if os.path.exists(out) else None


# Vijay, 27 Nov: "for mentioning ASSAM or BENGALURU ... show one signage video clip or place's landmark", and
# "show 2-3 short clips for one story" (e.g. USA rain: rain, a US landmark, vehicles stuck in rain).
# English place word -> (search, tag words the clip MUST have, so we never show the wrong city)
PLACES = [
    ("bengaluru", "bangalore city", ["bangalore", "bengaluru"]), ("bangalore", "bangalore city", ["bangalore", "bengaluru"]),
    ("mysuru", "mysore palace", ["mysore", "mysuru"]), ("karnataka", "karnataka", ["karnataka", "hampi", "mysore", "bangalore"]),
    ("new delhi", "india gate delhi", ["delhi", "india gate"]), ("delhi", "india gate delhi", ["delhi", "india gate"]),
    ("mumbai", "mumbai city", ["mumbai"]), ("chennai", "chennai", ["chennai"]), ("hyderabad", "hyderabad charminar", ["hyderabad", "charminar"]),
    ("kolkata", "kolkata howrah bridge", ["kolkata", "howrah"]), ("assam", "assam tea garden", ["assam"]), ("kerala", "kerala backwaters", ["kerala"]),
    ("goa", "goa beach", ["goa"]), ("tamil nadu", "tamil nadu temple", ["tamil", "chennai", "madurai"]), ("varanasi", "varanasi ghats", ["varanasi"]),
    ("jaipur", "jaipur", ["jaipur"]), ("rajasthan", "rajasthan", ["rajasthan", "jaipur"]),
    ("bhopal", "bhopal city", ["bhopal"]), ("lucknow", "lucknow", ["lucknow"]), ("ahmedabad", "ahmedabad", ["ahmedabad"]),
    ("pune", "pune city", ["pune"]), ("patna", "patna", ["patna"]), ("chandigarh", "chandigarh", ["chandigarh"]),
    ("amritsar", "amritsar golden temple", ["amritsar", "golden temple"]), ("srinagar", "srinagar dal lake", ["srinagar", "dal lake"]),
    ("kochi", "kochi kerala", ["kochi", "kerala"]), ("guwahati", "guwahati", ["guwahati", "assam"]), ("agra", "taj mahal agra", ["taj mahal", "agra"]),
    ("udaipur", "udaipur", ["udaipur"]), ("bhubaneswar", "odisha temple", ["odisha", "bhubaneswar", "konark"]),
    ("washington", "washington capitol", ["washington", "capitol"]), ("new york", "new york city", ["new york", "manhattan"]),
    ("united states", "new york city skyline", ["new york", "manhattan", "usa", "america"]), ("us ", "new york city skyline", ["new york", "manhattan", "usa", "america"]),
    ("london", "london big ben", ["london"]), ("britain", "london big ben", ["london"]), ("uk ", "london big ben", ["london"]),
    ("paris", "paris eiffel tower", ["paris", "eiffel"]), ("france", "paris eiffel tower", ["paris", "eiffel"]),
    ("japan", "tokyo city", ["tokyo", "japan"]), ("china", "shanghai city", ["china", "shanghai", "beijing"]),
    ("dubai", "dubai skyline", ["dubai"]), ("uae", "dubai skyline", ["dubai", "abu dhabi"]), ("singapore", "singapore skyline", ["singapore"]),
    ("australia", "sydney opera house", ["sydney", "australia"]), ("indonesia", "indonesia", ["indonesia", "jakarta", "bali"]),
    ("germany", "berlin city", ["berlin", "germany"]), ("canada", "toronto city", ["toronto", "canada"]), ("russia", "moscow kremlin", ["moscow", "kremlin", "russia"]),
]


def place_clip(s, used, broll_dir):
    """A landmark / skyline clip of the story's place (s["place_query"] from the bulletin writer wins)."""
    if s.get("place_query"):
        GENERIC = {"city", "skyline", "street", "palace", "garden", "tea", "gate", "opera", "house", "sign", "beach",
                   "tower", "bridge", "temple", "building", "aerial", "view", "night", "the", "of", "big", "marine", "drive"}
        need = [w for w in s["place_query"].lower().split() if w not in GENERIC][:1]   # the place's own name must be in the clip's tags
        return fetch(s, used, broll_dir, photos=False, qlist=[s["place_query"]], need=need or None)[0]
    # Vijay, 28 Nov: the story's PLACE decides (an India-vs-China match in Bhopal must not get Shanghai);
    # the headline is only read when the place is empty or not an Indian place.
    place = (s.get("place", "") or "").lower() + " "
    for k, q, need in PLACES:
        if k in place:
            return fetch(s, used, broll_dir, photos=False, qlist=[q], need=need)[0]
    if place.strip() and is_india({"place": place}): return None
    if place.strip() and not s.get("tag") in ("INTERNATIONAL", "WORLD"): return None
    txt = (place + " " + s.get("headline", "")).lower() + " "
    for k, q, need in PLACES:
        if k in txt:
            return fetch(s, used, broll_dir, photos=False, qlist=[q], need=need)[0]
    return None


def extra_clips(s, used, broll_dir, first_path, n=3):
    """Up to n clips for one story: [topic clip, place landmark clip, second topic clip]."""
    clips = [first_path]
    try:
        pc = place_clip(s, used, broll_dir)
        if pc: clips.append(pc)
    except Exception as e: print("place clip skipped:", e, flush=True)
    if len(clips) < n:
        qs = list(s.get("image_queries") or [])[1:] + queries(s)
        try:
            p2, k2 = fetch(s, used, broll_dir, photos=False, qlist=qs)
            if p2: clips.append(p2)
        except Exception as e: print("second clip skipped:", e, flush=True)
    return clips[:n]


def _indian_first(s, qs):
    """Vijay, 27 Nov: Indian stories must look Indian ("Indian bank videos, very relevant and near to real") –
    for Karnataka/India stories try an Indian version of every search first, then the plain one."""
    if not is_india(s): return qs
    out = []
    for q in qs:
        if q and not any(w in q.lower() for w in ("india", "bangalore", "bengaluru", "mysore", "karnataka", "kerala", "delhi", "mumbai", "assam")):
            out.append("indian " + q)
        out.append(q)
    return out
