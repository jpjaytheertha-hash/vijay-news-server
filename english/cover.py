#!/usr/bin/env python3
"""Designed thumbnail / reel cover + safe-zone check (Vijay, 1 Jan 2027, rule 4u: every upload gets its own thumbnail with a
prominent headline block, and a crop/text-visibility check for every output shape).

  python3 cover.py SRC "HEADLINE WORDS" OUT.jpg [--shape 9x16|16x9] [--t 2.0] [--chip TAG] [--credit "Picture: X"] [--crop-top 860] [--no-bug]

SRC is an image or a video (a frame is taken at --t). --crop-top N keeps only the top N px of a 1920x1080 bulletin frame
(the picture area above the lower-third strap) so the cover never carries old text. Writes OUT.jpg and OUT_guides.jpg
(the same image with the safe area and the Instagram grid crops drawn on it, for a look with the Read tool).
The check is measured, not assumed: every text/bug box must sit inside the safe area or the script exits 2.
"""
import os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonts", "bebas-neue-latin-400-normal.ttf")
SHAPES = {"16x9": (1280, 720), "9x16": (1080, 1920)}
SAFE = {"16x9": (0.05, 0.06, 0.05, 0.06), "9x16": (0.06, 0.10, 0.06, 0.15)}   # left, top, right, bottom (fraction of the frame)


def _frame(src, t):
    if src.lower().endswith((".jpg", ".jpeg", ".png", ".webp")): return Image.open(src).convert("RGB")
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", tmp], check=True)
    im = Image.open(tmp).convert("RGB"); os.remove(tmp); return im


def is_card(im):
    """True for the red VNN intro/title card (no story picture): many saturated red pixels."""
    sm = im.resize((96, 54)); px = list(sm.getdata())
    return sum(1 for r, g, b in px if r > 170 and g < 75 and b < 85) / len(px) > 0.30


def _cover_crop(im, size):
    w, h = size; s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


STOP = {"AS", "OF", "IN", "TO", "AND", "FOR", "WITH", "THE", "A", "AN", "ON", "AT", "BY", "FROM", "OVER", "AFTER", "AMID", "OR", "IS", "ARE"}


def short_words(text, n=6):
    words = re.sub(r"[^A-Za-z0-9₹%$&'.,:\- ]", "", text).upper().split()
    w = words[:n]
    if w: w[-1] = w[-1].rstrip(",.:;-")
    while len(w) > 3 and w[-1] in STOP: w.pop(); w[-1] = w[-1].rstrip(",.:;-")          # never end on a dangling word ("... AS IAF")
    return " ".join(w)


def dhash(path):
    """64-bit difference hash of a picture, as an int."""
    im = Image.open(path).convert("L").resize((9, 8), Image.LANCZOS); px = list(im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata())
    h = 0
    for r in range(8):
        for x in range(8): h = (h << 1) | (1 if px[r * 9 + x] > px[r * 9 + x + 1] else 0)
    return h


def baked_text(path):
    """OCR the raw picture: words already burnt into it (screen grabs, banners) get cropped/hidden by the cover, so count confident words."""
    try:
        import subprocess, csv, io
        o = subprocess.run(["tesseract", path, "-", "--psm", "11", "tsv"], capture_output=True, text=True, timeout=60).stdout
        n = 0
        for r in csv.DictReader(io.StringIO(o), delimiter="\t", quoting=csv.QUOTE_NONE):
            t = (r.get("text") or "").strip()
            try: c = float(r.get("conf") or -1)
            except Exception: c = -1
            if c >= 70 and len(t) >= 3 and t.isalpha(): n += 1
        return n
    except Exception:
        return 0


def validate(result, headline, recent_hashes=(), plain=False, src=None):
    """STRICT gate (Vijay 2 Jan 2027): a cover is refused if ANY of these is true. Returns the list of problems (empty = pass)."""
    bad = []
    im = Image.open(result["out"]).convert("RGB")
    if not result["ok"]: bad.append("text/logo/credit outside the safe area")
    if is_card(im): bad.append("cover is the red title card, not the story's picture")
    top = im.crop((0, 0, im.width, im.height // 2)).convert("L").resize((64, 64))
    vals = list(top.get_flattened_data() if hasattr(top, "get_flattened_data") else top.getdata()); m = sum(vals) / len(vals)
    if (sum((v - m) ** 2 for v in vals) / len(vals)) ** 0.5 < 14: bad.append("picture area is flat (no real picture)")
    if not plain:
        words = short_words(headline).split()
        if len(words) < 2: bad.append("headline block has fewer than 2 words")
        if result["font"] < 90 and im.height > im.width: bad.append("headline text too small to read on a phone")
        if result["lines"] and len(result["lines"]) > 3: bad.append("headline wraps to more than 3 lines")
    if src and not plain and baked_text(src) >= 3: bad.append("picture already carries its own text (would be cropped or clash with the headline)")
    h = dhash(result["out"])
    for old in recent_hashes:
        if bin(h ^ int(old)).count("1") <= 9: bad.append("looks the same as a recent cover"); break
    result["hash"] = h
    return bad


def make_cover(src, headline, out, shape="9x16", t=2.0, chip=None, crop_top=None, bug=True, credit=None):
    W, H = SHAPES[shape]; sl, st, sr, sb = SAFE[shape]
    box = (int(W * sl), int(H * st), int(W * (1 - sr)), int(H * (1 - sb)))          # the safe area
    im = None
    for dt in ((0, 2, 4, 6, 9) if not src.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) else (0,)):
        try: cand = _frame(src, t + dt)
        except Exception: break
        if crop_top: cand = cand.crop((0, 0, cand.width, min(crop_top, cand.height)))
        im = cand
        if not is_card(cand): break                        # skip the red title card: the cover must show the story's own picture
    else: print("  (every sampled frame is a title card)")
    if im is None: raise RuntimeError("no frame")
    if is_card(im): raise RuntimeError("cover source is only the red title card")
    im = _cover_crop(im, (W, H)).convert("RGBA")
    boxes = []
    # darken the lower part so the block is readable on any picture
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    y0 = int(H * (0.38 if shape == "9x16" else 0.42))
    for y in range(y0, H):
        gd.line((0, y, W, y), fill=(0, 0, 0, int(215 * min(1, (y - y0) / (H - y0) * 1.25))))
    plain = not headline.strip()              # picture already carries its own large text (e.g. the New Year reel): keep it as is
    if not plain: im.alpha_composite(g)
    d = ImageDraw.Draw(im)
    text = short_words(headline); maxw = box[2] - box[0] - 2 * 14
    size = int(H * (0.085 if shape == "9x16" else 0.17))
    while True:                                   # largest size that wraps into at most 3 lines inside the safe width
        f = ImageFont.truetype(FONT, size); lines = []; cur = ""
        for wd in text.split():
            if f.getlength((cur + " " + wd).strip()) > maxw and cur: lines.append(cur); cur = wd
            else: cur = (cur + " " + wd).strip()
        lines.append(cur)
        if (len(lines) <= 3 and all(f.getlength(l) <= maxw for l in lines)) or size < 40: break
        size -= 4
    lh = int(size * 1.02); bh = lh * len(lines); bottom = box[3] - (int(H * 0.04) if shape == "9x16" else 0)
    top = bottom - bh
    for i, ln in enumerate([] if plain else lines):
        x = box[0] + max(4, size // 16); y = top + i * lh
        d.text((x, y), ln, font=f, fill=(255, 255, 255), stroke_width=max(4, size // 16), stroke_fill=(8, 8, 20))
        b = d.textbbox((x, y), ln, font=f, stroke_width=max(4, size // 16)); boxes.append(("text", b))
    chip = "" if plain else (chip or "").strip()
    if chip:
        cf = ImageFont.truetype(FONT, max(30, size // 3)); label = chip.upper(); cw = int(cf.getlength(label)) + 40; chh = int(cf.size * 1.25)
        cb = (box[0], top - chh - 18, box[0] + cw, top - 18)
        d.rectangle(cb, fill=(225, 29, 46)); d.text((cb[0] + 20, cb[1] + 2), label, font=cf, fill=(255, 255, 255)); boxes.append(("chip", cb))
    if credit:                                    # small picture/video credit, bottom-right, no box (standing rule), inside the safe area
        cr = ImageFont.truetype(os.path.join(HERE, "fonts", "inter-latin-600-normal.ttf"), max(20, int(H * (0.014 if shape == "9x16" else 0.03))))
        tw = int(cr.getlength(credit)); cx_, cy_ = box[2] - tw - 4, box[3] - cr.size - 18
        d.text((cx_, cy_), credit, font=cr, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        boxes.append(("credit", d.textbbox((cx_, cy_), credit, font=cr, stroke_width=2)))
    if bug:
        try:
            sys.path.insert(0, HERE); import brand
            b = brand.bug(int(H * (0.05 if shape == "9x16" else 0.09))).convert("RGBA"); pos = (box[0], box[1])
            im.alpha_composite(b, pos); boxes.append(("bug", (pos[0], pos[1], pos[0] + b.width, pos[1] + b.height)))
        except Exception as e: print("  (no VNN bug on cover:", e, ")")
    im.convert("RGB").save(out, quality=92)
    bad = [(k, b) for k, b in boxes if b[0] < box[0] or b[1] < box[1] or b[2] > box[2] or b[3] > box[3]]
    # guides sheet: safe area + Instagram grid crops
    gi = Image.open(out).convert("RGB"); gg = ImageDraw.Draw(gi)
    gg.rectangle(box, outline=(255, 220, 0), width=4)
    if shape == "9x16":
        for ratio, col in ((3 / 4, (0, 255, 255)), (4 / 5, (255, 0, 255))):
            ch = int(W / ratio); gg.rectangle((0, (H - ch) // 2, W - 1, (H + ch) // 2), outline=col, width=3)
    else:
        ch = W; gg.rectangle(((W - H) // 2, 0, (W + H) // 2, H - 1), outline=(0, 255, 255), width=3)
    for k, b in boxes: gg.rectangle(b, outline=(0, 255, 0), width=2)
    gpath = re.sub(r"\.jpe?g$", "", out) + "_guides.jpg"; gi.save(gpath, quality=85)
    return {"out": out, "guides": gpath, "ok": not bad, "outside": bad, "lines": lines, "font": size}


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3: print(__doc__); sys.exit(1)
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    r = make_cover(a[0], a[1], a[2], shape=opt("--shape", "9x16"), t=float(opt("--t", 2.0)), chip=opt("--chip"),
                   crop_top=int(opt("--crop-top")) if opt("--crop-top") else None, bug="--no-bug" not in a, credit=opt("--credit"))
    print(r); sys.exit(0 if r["ok"] else 2)
