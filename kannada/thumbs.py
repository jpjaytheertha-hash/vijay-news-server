"""Story thumbnails for every story of an edition (Vijay, 2 Dec 19:10: "Thumbnails are not done properly for reels and shorts").

For each story in bulletin.json:
  thumbs/t916_NN.jpg  1080x1920  – YouTube Short thumbnail / Instagram + Facebook reel cover
  thumbs/t169_NN.jpg  1280x720   – YouTube video thumbnail
  thumbs/index.json   [{n, headline, t916, t169, photo}]
Design: VNN logo + section on top, the story's own official photo big, the headline in big Kannada letters
(part before ':' in gold), @VNNKannada at the bottom. Never the intro card or the end card.
Usage: python3 thumbs.py bulletin.json thumbs/
"""
import hashlib, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps
import gfx_cards as g

U = os.path.dirname(os.path.abspath(__file__)) + "/"
NAVY, GOLD, WHITE, RED, MUTE = g.NAVY, g.GOLD, g.WHITE, g.RED, g.MUTE


def fetch(url, cdir):
    """Same cache name as make_bulletin.py (broll/shot_<md5>.jpg|mp4)."""
    if not url.startswith("https://"):
        p = url if os.path.isabs(url) else os.path.join(cdir, url)
        return p if os.path.exists(p) else None
    ext = ".mp4" if ".mp4" in url.split("?")[0] else ".jpg"
    os.makedirs(os.path.join(cdir, "broll"), exist_ok=True)
    dest = os.path.join(cdir, "broll", "shot_" + hashlib.md5(url.split("?")[0].encode()).hexdigest()[:12] + ext)
    if not os.path.exists(dest):
        r = subprocess.run(["curl", "-sSfL", "-m", "60", "-A", "Mozilla/5.0", "-o", dest + ".part", url])
        if r.returncode == 0 and os.path.exists(dest + ".part") and os.path.getsize(dest + ".part") > 5000:
            os.replace(dest + ".part", dest)
    return dest if os.path.exists(dest) else None


def as_image(p):
    if p.endswith(".mp4"):
        jpg = p[:-4] + "_thumbframe.jpg"
        if not os.path.exists(jpg):
            try:
                dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                           capture_output=True, text=True).stdout.strip() or 3)
            except ValueError:
                dur = 3
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.2f" % (dur * 0.4), "-i", p, "-frames:v", "1", jpg])
        p = jpg
    try:
        return Image.open(p).convert("RGB")
    except Exception:
        return None


def pick_photo(s, cdir):
    """First real (non text-card) official picture; falls back to any shot, then a VNN card."""
    shots = s.get("shots") or []
    order = [sh for sh in shots if sh.get("image") and sh.get("credit") and not sh.get("textimg")
             and not os.path.basename(sh["image"]).startswith("vn_")]
    order += [sh for sh in shots if sh.get("image") and sh not in order]
    for sh in order:
        p = fetch(sh["image"], cdir)
        im = as_image(p) if p else None
        if im and min(im.size) >= 200:
            im.info["card"] = bool(sh.get("textimg") or os.path.basename(sh["image"]).startswith("vn_"))
            return im, sh.get("credit") or ""
    return None, ""


def wrap(d, t, size, width):
    lines = [""]
    for w in t.split(" "):
        cand = (lines[-1] + " " + w).strip()
        if lines[-1] and g.tw(d, cand, size) > width:
            lines.append(w)
        else:
            lines[-1] = cand
    return lines


def headline_block(d, x, y, text, width, max_lines, sizes):
    """Big headline; part before ':' in gold. Returns bottom y."""
    head, _, rest = text.partition(":")
    parts = [(head.strip() + (":" if rest else ""), GOLD if rest else WHITE)] + ([(rest.strip(), WHITE)] if rest else [])
    for size in sizes:
        lines = []
        for t, col in parts:
            lines += [(l, col) for l in wrap(d, t, size, width)]
        if len(lines) <= max_lines and all(g.tw(d, l, size) <= width for l, _ in lines):
            break
    lh = int(size * 1.32)
    for l, col in lines:
        g.text(d, x, y, l, size, col)
        y += lh
    return y


def logo(h):
    for f in ("full_kannada_dark.png", "primary.png", "icon_kannada.png"):
        p = U + "branding/vnn/" + f
        if os.path.exists(p):
            im = Image.open(p).convert("RGBA")
            return im.resize((int(im.width * h / im.height), h))
    return None


def cover(im, w, h):
    if im.info.get("card"):   # text / number cards: show the whole card (no cut-off words) on a blurred copy
        bg = ImageOps.fit(im, (w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
        bg = Image.blend(bg, Image.new("RGB", (w, h), NAVY), 0.5)
        fg = ImageOps.contain(im, (w, h), Image.LANCZOS)
        bg.paste(fg, ((w - fg.width) // 2, (h - fg.height) // 2)); return bg
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, 0.4))


def t916(s, photo, credit, out):
    W, H = 1080, 1920
    bg = cover(photo, W, H).filter(ImageFilter.GaussianBlur(40)) if photo else Image.new("RGB", (W, H), NAVY)
    bg = Image.blend(bg, Image.new("RGB", (W, H), NAVY), 0.72)
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 0, W, 10), fill=GOLD)
    lg = logo(96)
    if lg: bg.paste(lg, (48, 44), lg)
    sec = s.get("section") or ""
    if sec: g.text(d, W - 48, 64, sec, 46, GOLD, "r")
    py, ph = 190, 860
    if not photo:   # no picture: the headline is the picture
        y = 420
        tag = " • ".join(t for t in (s.get("tag"), s.get("place")) if t)
        if tag:
            tw_ = g.tw(d, tag, 48) + 56
            d.rounded_rectangle((48, y, 48 + tw_, y + 84), 16, fill=RED); g.text(d, 76, y + 10, tag, 48, WHITE); y += 140
        headline_block(d, 48, y, s.get("headline", ""), W - 96, 6, (140, 128, 116, 104, 96))
        d.rectangle((0, H - 130, W, H), fill=(8, 16, 36))
        g.text(d, W / 2, H - 112, "24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್ • @VNNKannada", 42, WHITE, "m")
        bg.save(out, quality=92); return
    if photo:
        bg.paste(cover(photo, W - 64, ph), (32, py))
        d.rectangle((32, py, W - 33, py + ph - 1), outline=GOLD, width=4)
        if credit:
            cr = "ಚಿತ್ರ ಕೃಪೆ: " + credit
            cw = min(g.tw(d, cr, 26) + 28, W - 100)
            d.rectangle((44, py + ph - 52, 44 + cw, py + ph - 12), fill=(0, 0, 0))
            g.text(d, 58, py + ph - 50, cr[:70], 26, WHITE)
    y = py + ph + 46
    tag = " • ".join(t for t in (s.get("tag"), s.get("place")) if t)
    if tag:
        tw_ = g.tw(d, tag, 40) + 48
        d.rounded_rectangle((48, y, 48 + tw_, y + 70), 14, fill=RED)
        g.text(d, 72, y + 8, tag, 40, WHITE)
        y += 104
    headline_block(d, 48, y, s.get("headline", ""), W - 96, 4, (104, 96, 88, 80, 72))
    d.rectangle((0, H - 130, W, H), fill=(8, 16, 36))
    g.text(d, W / 2, H - 112, "24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್ • @VNNKannada", 42, WHITE, "m")
    bg.save(out, quality=92)


def t169(s, photo, credit, out):
    W, H = 1280, 720
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im)
    if photo:
        im.paste(cover(photo, 620, 720), (660, 0))
        d.rectangle((656, 0, 660, H), fill=GOLD)
    d.rectangle((0, 0, 656, 8), fill=GOLD)
    lg = logo(64)
    if lg: im.paste(lg, (36, 30), lg)
    sec = s.get("section") or ""
    if sec: g.text(d, 620, 40, sec, 32, GOLD, "r")
    headline_block(d, 36, 150, s.get("headline", ""), 580, 4, (72, 64, 58, 52, 46))
    d.rectangle((0, H - 70, 656, H), fill=RED)
    g.text(d, 36, H - 60, "24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್ • @VNNKannada", 32, WHITE)
    im.save(out, quality=92)


def main(cfg, outdir):
    cdir = os.path.dirname(os.path.abspath(cfg))
    b = json.load(open(cfg)); stories = b.get("stories", b)
    os.makedirs(outdir, exist_ok=True); idx = []
    for n, s in enumerate(stories, 1):
        photo, credit = pick_photo(s, cdir)
        a = os.path.join(outdir, "t916_%02d.jpg" % n); c = os.path.join(outdir, "t169_%02d.jpg" % n)
        t916(s, photo, credit, a); t169(s, photo, credit, c)
        idx.append({"n": n, "headline": s.get("headline"), "t916": os.path.basename(a), "t169": os.path.basename(c), "photo": bool(photo)})
        print("thumb", n, "photo" if photo else "NO PHOTO", s.get("headline"), flush=True)
    json.dump(idx, open(os.path.join(outdir, "index.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "thumbs")
