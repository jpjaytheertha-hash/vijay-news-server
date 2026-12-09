"""AI illustrative backdrops for story lines that have no real picture (Vijay, 8 Dec 2026 12:54: "most live news run on plain
text slides … make sure each has some original video/images, and where not found add AI images").
Order is always: the story's own official picture -> relevance-checked stock -> THIS (AI picture) -> navy icon backdrop.
Free, keyless: Pollinations (flux); optional Gemini image key as a second try. Never real people: prompts ask for scenes,
objects and places only. Callers label the result "AI illustrative visual"."""
import base64, concurrent.futures as cf, hashlib, json, os, re, urllib.parse, urllib.request

GEMKEY = os.path.expanduser("~/.vijaynews_en_gemini_key")
STYLE = ("photorealistic news photograph, natural light, wide shot, sharp focus, no text, no letters, no logos, no watermark, "
         "no recognizable people, no faces")

def prompt(headline, line_title="", place=""):
    h = re.sub(r"\s+", " ", f"{headline}. {line_title}").strip()
    h = re.sub(r"[^A-Za-z0-9 ,.\-']", " ", h)[:220]
    return f"{h}. {place} {STYLE}".replace("  ", " ")

SIZE = (1280, 720)    # set to (1080, 1920) for vertical reels

def _pollinations(p, dest, seed):
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(p) + f"?width={SIZE[0]}&height={SIZE[1]}&nologo=true&model=flux&seed={seed}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 VNN"})
    with urllib.request.urlopen(req, timeout=70) as r: data = r.read()
    if len(data) < 15000 or data[:3] != b"\xff\xd8\xff" and data[:4] != b"\x89PNG": raise ValueError("not an image")
    open(dest, "wb").write(data)

def _gemini(p, dest, seed):
    if not os.path.exists(GEMKEY): raise RuntimeError("no gemini key")
    key = open(GEMKEY).read().strip()
    body = json.dumps({"contents": [{"parts": [{"text": "Generate a 16:9 image. " + p}]}], "generationConfig": {"responseModalities": ["IMAGE"]}}).encode()
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent?key={key}",
                                 data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=90) as r: d = json.load(r)
    for part in d["candidates"][0]["content"]["parts"]:
        if "inlineData" in part: open(dest, "wb").write(base64.b64decode(part["inlineData"]["data"])); return
    raise ValueError("no image part")

def make(p, outdir, seed=1):
    """-> path of a jpg/png or None. Cached by prompt."""
    os.makedirs(outdir, exist_ok=True)
    dest = os.path.join(outdir, "ai_" + hashlib.md5((p + str(SIZE)).encode()).hexdigest()[:14] + ".jpg")
    if os.path.exists(dest) and os.path.getsize(dest) > 15000: return dest
    for fn in (_pollinations, _pollinations, _gemini):
        try:
            fn(p, dest + ".part", seed); os.replace(dest + ".part", dest); print("ai picture:", os.path.basename(dest), "|", p[:80], flush=True); return dest
        except Exception as e:
            print("ai picture try failed:", fn.__name__, str(e)[:80], flush=True); seed += 7
    return None

def many(prompts, outdir, workers=5):
    with cf.ThreadPoolExecutor(workers) as ex: return list(ex.map(lambda ps: make(ps[1], outdir, 1 + ps[0] * 13), enumerate(prompts)))


# ---- Wikimedia Commons (keyless, free licences) – real photographs of named people / places / things ------------------
_OK_LIC = re.compile(r"^(cc0|pd|public domain|cc[- ]by(?:[- ]sa)?[- ][0-9.]+|cc[- ]by(?:[- ]sa)?$)", re.I)

def commons(query, outdir, must=()):
    """-> (path, credit) of a real, freely licensed photo whose title/description contains one of `must`, else (None, None)."""
    try:
        q = urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrsearch": query + " filetype:bitmap",
                                    "gsrlimit": 12, "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", "iiurlwidth": 1920})
        req = urllib.request.Request("https://commons.wikimedia.org/w/api.php?" + q, headers={"User-Agent": "VNNEnglishBot/1.0 (news; jpjaytheertha@gmail.com)"})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        pages = sorted((d.get("query", {}).get("pages", {})).values(), key=lambda p: p.get("index", 99))
        for p in pages:
            ii = (p.get("imageinfo") or [{}])[0]; em = ii.get("extmetadata") or {}
            lic = (em.get("LicenseShortName", {}).get("value") or "").strip()
            if ii.get("mime") != "image/jpeg" or ii.get("width", 0) < 1280 or ii.get("width", 0) < ii.get("height", 1) * 1.2: continue
            if not _OK_LIC.match(lic.replace("CC BY", "cc-by")) and "public domain" not in lic.lower(): continue
            txt = (p.get("title", "") + " " + re.sub("<[^>]+>", " ", (em.get("ImageDescription", {}).get("value") or ""))).lower()
            if must and not any(re.search(r"(?<![a-z])" + re.escape(m.lower()) + r"(?![a-z])", txt) for m in must): continue
            u = ii.get("thumburl") or ii.get("url")
            dest = os.path.join(outdir, "wc_" + hashlib.md5(u.encode()).hexdigest()[:14] + ".jpg")
            if not os.path.exists(dest):
                data = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "VNNEnglishBot/1.0"}), timeout=60).read()
                if len(data) < 30000: continue
                open(dest, "wb").write(data)
            art = re.sub(r"\s+", " ", re.sub("<[^>]+>", "", em.get("Artist", {}).get("value") or "")).strip()[:40] or "Wikimedia contributor"
            print("commons photo:", p.get("title"), "|", lic, flush=True)
            return dest, f"{art} / Wikimedia Commons"
    except Exception as e: print("commons skipped:", str(e)[:90], flush=True)
    return None, None
