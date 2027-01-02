"""Colourful, varied 1080x1920 reel covers (Vijay, 2 Jan 2027 11:38: "same old blue cards ... use openart and gemini, make creatives
colourful and interesting").  Per-section vivid palette + bold shapes; optional Gemini-made abstract artwork (no people, no text,
labelled AI by the Instagram AI label) behind the story's own official picture, which stays the hero.
    vivid_cover.t916(story, photo_PIL_or_None, credit, out)        (same signature as thumbs.t916)
Gemini key: ~/.vijaynews_gemini_key (CI writes it from secret GEMINI_KEY). No key / quota / error -> palette art only (never blocks a post)."""
import base64, hashlib, json, math, os, re, urllib.request, random
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import gfx_cards as g
import thumbs as T

W, H = 1080, 1920
# (colour A, colour B, accent, hero-frame border, Gemini colour words)
PAL = {
 "ಬ್ರೇಕಿಂಗ್": ((255, 38, 64), (120, 0, 40), (255, 230, 0), "crimson red and gold"),
 "ಅಂತರರಾಷ್ಟ್ರೀಯ": ((0, 110, 255), (110, 0, 210), (0, 235, 255), "electric blue, violet and cyan"),
 "ರಾಜ್ಯ": ((235, 0, 40), (255, 190, 0), (255, 255, 255), "red and yellow, Karnataka flag colours"),
 "ರಾಷ್ಟ್ರೀಯ": ((255, 125, 0), (0, 140, 70), (255, 255, 255), "saffron orange, white and green"),
 "ವಾಣಿಜ್ಯ": ((0, 190, 160), (0, 60, 150), (255, 200, 0), "teal, deep blue and gold"),
 "ತಂತ್ರಜ್ಞಾನ": ((0, 205, 255), (125, 0, 255), (190, 255, 0), "cyan, purple and lime"),
 "ವಿಜ್ಞಾನ": ((20, 190, 130), (25, 40, 160), (255, 235, 90), "emerald, indigo and yellow"),
 "ಶಿಕ್ಷಣ": ((255, 170, 0), (225, 50, 120), (255, 255, 255), "amber and pink"),
 "ಕ್ರೀಡಾ": ((0, 205, 95), (0, 85, 205), (255, 140, 0), "green, blue and orange"),
 "ಸಿನಿಮಾ": ((255, 0, 135), (90, 0, 175), (255, 225, 0), "magenta, purple and yellow"),
}
DEFAULT = ((255, 90, 40), (175, 0, 110), (255, 225, 0), "orange, magenta and yellow")
GEMKEY = os.path.expanduser("~/.vijaynews_gemini_key")


def palette(s):
    sec = (s.get("section") or "") + " " + (s.get("tag") or "")
    for k, v in PAL.items():
        if k in sec: return v
    return DEFAULT


def grad(a, b, w=W, h=H):
    base = Image.new("RGB", (w, h)); px = base.load()
    for y in range(h):
        for x in range(0, w, 4):
            t = (y / h * 0.75 + x / w * 0.25)
            c = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
            for dx in range(4):
                if x + dx < w: px[x + dx, y] = c
    return base


def shapes(im, pal, seed):
    rnd = random.Random(seed); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    acc = pal[2]
    for _ in range(5):
        r = rnd.randint(180, 420); x = rnd.randint(-100, W); y = rnd.randint(-100, H // 2 + 300)
        d.ellipse((x - r, y - r, x + r, y + r), fill=acc + (rnd.randint(28, 55),))
    for i in range(3):
        x = rnd.randint(-200, W - 200)
        d.polygon([(x, 0), (x + 150, 0), (x + 150 - 650, H), (x - 650, H)], fill=(255, 255, 255, 26))
    for gx in range(40, W, 56):                       # halftone dots strip
        for gy in range(1250, 1420, 56):
            rr = max(2, int(10 - (gy - 1250) / 20)); d.ellipse((gx - rr, gy - rr, gx + rr, gy + rr), fill=(255, 255, 255, 40))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")


def gemini_art(s, pal):
    """Abstract topic artwork, no people/text. -> PIL image or None."""
    if not os.path.exists(GEMKEY): return None
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", s.get("topic_id") or "").replace("-", " ")
    if not slug: return None
    cache = "/tmp/vivid_art"; os.makedirs(cache, exist_ok=True)
    f = os.path.join(cache, hashlib.md5(slug.encode()).hexdigest()[:12] + ".jpg")
    if os.path.exists(f): return Image.open(f).convert("RGB")
    p = (f"Generate a vertical 9:16 image: a vivid, colourful, modern flat-design editorial illustration symbolising the news topic '{slug}'. "
         f"Palette: {pal[3]}. Bold geometric shapes, gradients, icons and objects only. NO people, NO faces, NO text, NO letters, NO logos, NO flags of real organisations.")
    try:
        key = open(GEMKEY).read().strip()
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent?key={key}",
            json.dumps({"contents": [{"parts": [{"text": p}]}], "generationConfig": {"responseModalities": ["IMAGE"]}}).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=90) as r: d = json.load(r)
        for part in d["candidates"][0]["content"]["parts"]:
            if "inlineData" in part:
                open(f, "wb").write(base64.b64decode(part["inlineData"]["data"])); return Image.open(f).convert("RGB")
    except Exception as e: print("  gemini art skipped:", str(e)[:80])
    return None


def t916(s, photo, credit, out):
    pal = palette(s); a, b, acc, _ = pal
    seed = int(hashlib.md5((s.get("headline") or "x").encode()).hexdigest()[:6], 16)
    bg = grad(a, b)
    art = gemini_art(s, pal)
    if art is not None:
        bg = Image.blend(bg, ImageOps.fit(art, (W, H), Image.LANCZOS), 0.62)
    bg = shapes(bg, pal, seed)
    d = ImageDraw.Draw(bg)
    lg = T.logo(92)
    if lg: bg.paste(lg, (44, 40), lg)
    sec = s.get("section") or ""
    if sec:
        tw_ = g.tw(d, sec, 42) + 52
        d.rounded_rectangle((W - 44 - tw_, 48, W - 44, 128), 40, fill=acc); g.text(d, W - 44 - tw_ + 26, 62, sec, 42, (20, 20, 30))
    py, ph = 190, 880
    if photo:
        fw = W - 120
        if photo.width / photo.height > 1.25:          # wide picture: show it WHOLE over a blurred copy, so faces/text are never cropped
            base = T.cover(photo, fw, ph).filter(ImageFilter.GaussianBlur(28)); base = Image.blend(base, Image.new("RGB", base.size, (0, 0, 0)), 0.25)
            ph_ = ImageOps.contain(photo, (fw, ph), Image.LANCZOS); base.paste(ph_, ((fw - ph_.width) // 2, (ph - ph_.height) // 2)); hero = base
        else:
            hero = T.cover(photo, fw, ph)
        mask = Image.new("L", hero.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, hero.width, hero.height), 46, fill=255)
        sh = Image.new("RGBA", (hero.width + 60, hero.height + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 40, hero.width + 30, hero.height + 40), 46, fill=(0, 0, 0, 130))
        sh = sh.filter(ImageFilter.GaussianBlur(22)); bg.paste(sh, (60 - 30, py - 30), sh)
        d = ImageDraw.Draw(bg); d.rounded_rectangle((60 - 10, py - 10, 60 + hero.width + 10, py + hero.height + 10), 54, fill=(255, 255, 255))
        bg.paste(hero, (60, py), mask)
        if credit:
            cr = "ಚಿತ್ರ ಕೃಪೆ: " + credit; cw = min(g.tw(d, cr, 26) + 28, W - 160)
            d.rounded_rectangle((80, py + ph - 56, 80 + cw, py + ph - 14), 14, fill=(0, 0, 0)); g.text(d, 94, py + ph - 54, cr[:70], 26, (255, 255, 255))
        y = py + ph + 60
    else:
        y = 420
    tag = " • ".join(t for t in (s.get("tag"), s.get("place")) if t)
    if tag:
        tw_ = g.tw(d, tag, 40) + 52
        d.rounded_rectangle((48, y, 48 + tw_, y + 72), 36, fill=acc); g.text(d, 74, y + 9, tag, 40, (20, 20, 30)); y += 104
    # headline on a dark translucent panel for guaranteed contrast
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((28, y - 16, W - 28, H - 170), 40, fill=(10, 10, 25, 150)); bg = Image.alpha_composite(bg.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(bg)
    T.headline_block(d, 56, y + 4, s.get("headline", ""), W - 112, 4 if photo else 6, (104, 96, 88, 80, 72) if photo else (136, 124, 112, 100, 90))
    d.rectangle((0, H - 130, W, H), fill=acc); d.rectangle((0, H - 130, W, H - 122), fill=(255, 255, 255))
    g.text(d, W / 2, H - 104, "24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್ • @VNNKannada", 40, (20, 20, 30), "m")
    bg.save(out, quality=93)
