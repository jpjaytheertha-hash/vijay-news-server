"""VNN own information card for a story line that has NO real picture (Vijay, 5 Dec 2026, QC upgrade).

Vijay, 5 Dec 11:24: "Today's live news some bulletin points like UPSC exams, a political leader's death news has
irrelevant images and video. Please have a proper QC in place. It is a reputation question."
Rule: where no official photo/video exists, the line shows THIS card (the person / the numbers / the topic in our
own design, credited "VNN Graphics") – never place scenery, never a stock clip that merely shares a word.

shot spec in bulletin.json:  {"line": "...", "card": {"label": "OBITUARY", "title": "Madan Mitra", "sub": "Former West Bengal minister",
                              "facts": [["72", "years"], ["Kamarhati", "MLA"]]}, "credit": "VNN Graphics"}
Safe area: the bulletin puts its logo top-left (y<120), the section/place chip at y 220–270 and the caption band below
y 860 – the card keeps x 200–1720, y 320–840 for content."""
import os, re
from PIL import Image, ImageDraw, ImageFont
import numpy as np

SENSITIVE = re.compile(r"\b(dies|died|death|dead|dying|passes away|passed away|demise|obituar\w*|last respects|funeral|cremat\w*|killed|kills|murder\w*|stabbed|shot dead|rape\w*|suicide|lynch\w*|stampede|massacre|drown\w*|burnt alive|body found|attack\w*|blast|crash\w*|terror\w*|arrest\w*)\b", re.I)   # same as qc.py + crime words

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
NAVY, NAVY2, RED, GOLD, WHITE, GREY = (16, 36, 82), (8, 18, 44), (225, 29, 46), (245, 183, 10), (255, 255, 255), (190, 200, 222)


def _f(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


def _wrap(d, text, font, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    return out


def _cover(img, w, h):
    r = max(w / img.width, h / img.height); im2 = img.resize((int(img.width * r) + 1, int(img.height * r) + 1), Image.LANCZOS)
    x0 = (im2.width - w) // 2; y0 = (im2.height - h) // 2
    return im2.crop((x0, y0, x0 + w, y0 + h))


def _base(bg=None, art=None):
    """picture (or navy backdrop with faint icon) + bottom shade, RGBA 1920x1080 – shared by the still card and the animated card."""
    if bg and os.path.exists(bg):
        try: im = _cover(Image.open(bg).convert("RGB"), W, H)
        except Exception: im = None
    else: im = None
    if im is None:
        y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
        m = (y * .7 + x * .3)[..., None]
        arr = np.array(NAVY, np.float32) * (1 - m) + np.array(NAVY2, np.float32) * m
        im = Image.fromarray(arr.astype(np.uint8)).convert("RGB"); d0 = ImageDraw.Draw(im, "RGBA")
        for k in range(-H, W, 120):
            d0.polygon([(k, H), (k + 50, H), (k + 50 + H, 0), (k + H, 0)], fill=(255, 255, 255, 7))
        if art is not None:
            a = art.convert("RGBA"); sc = 560 / max(a.size); a = a.resize((int(a.width * sc), int(a.height * sc)), Image.LANCZOS)
            al = a.getchannel("A").point(lambda v: int(v * 0.22)); a.putalpha(al)
            im = im.convert("RGBA"); im.alpha_composite(a, (W // 2 - a.width // 2, 300 - a.height // 2 + 90)); im = im.convert("RGB")
    im = im.convert("RGBA")
    g = np.zeros((H, W), np.uint8); g[430:, :] = (np.linspace(0, 1, H - 430) ** 1.4 * 225).astype(np.uint8)[:, None]
    shade = Image.new("RGBA", (W, H), (6, 12, 30, 0)); shade.putalpha(Image.fromarray(g, "L")); im.alpha_composite(shade)
    im.alpha_composite(Image.new("RGBA", (W, H), (6, 12, 30, 40)))
    return im


def make_card(spec, out_png, bg=None, art=None):
    """Vijay, 8 Dec 2026 08:09 ("the live streaming shows a lot of text slides … annoying … show these pointers at the bottom
    of the visuals, not entirely text slide"): the card is now a LOWER-THIRD over a picture – bg = a real picture of the same
    story (its own official photo / a still of its own clip) when there is one, else our own backdrop with a large faint
    topic icon (art). The words sit in a strap at the bottom (title, sub-line, label chip), numbers as small chips above it –
    never a full-screen text slide. Safe area: chip y 220-270 and caption band y > 860 stay free."""
    im = _base(bg, art)
    d = ImageDraw.Draw(im, "RGBA")
    X0, XW = 240, 1440
    title = spec.get("title", ""); ftt = None
    for size in range(76, 47, -4):
        ft = _f("inter-latin-800-normal.ttf", size); ls = _wrap(d, title, ft, XW)
        if len(ls) <= 2: break
    ls = ls[:2]; sub = _wrap(d, spec.get("sub", ""), _f("inter-latin-600-normal.ttf", 38), XW)[:1] if spec.get("sub") else []
    hh = 36 + len(ls) * int(size * 1.12) + (52 if sub else 0) + 24
    top = 850 - hh
    d.rounded_rectangle((200, top, 1720, 850), 14, fill=(10, 20, 48, 232)); d.rectangle((200, top, 210, 850), fill=GOLD)
    ty = top + 24
    for l in ls:
        d.text((X0, ty), l, font=ft, fill=WHITE, anchor="la"); ty += int(size * 1.12)
    if sub: d.text((X0, ty + 6), sub[0], font=_f("inter-latin-600-normal.ttf", 38), fill=GOLD, anchor="la")
    if spec.get("label"):
        fl = _f("inter-latin-800-normal.ttf", 28); lab = spec["label"].upper(); lw = d.textlength(lab, font=fl) + 36
        d.rounded_rectangle((X0 - 20, top - 25, X0 - 20 + lw, top + 25), 8, fill=RED); d.text((X0 - 2, top), lab, font=fl, fill=WHITE, anchor="lm")
    facts = [f for f in (spec.get("facts") or [])][:3]
    if facts:   # small number chips above the strap (only for stories that have numbers)
        fv, fk = _f("bebas-neue-latin-400-normal.ttf", 64), _f("inter-latin-600-normal.ttf", 28); x0 = 200
        for val, key in facts:
            wv = d.textlength(str(val), font=fv); wk = d.textlength(str(key), font=fk); cw = int(wv + wk + 70)
            d.rounded_rectangle((x0, top - 110, x0 + cw, top - 40), 14, fill=(10, 20, 48, 215), outline=(255, 255, 255, 50), width=2)
            d.text((x0 + 22, top - 75), str(val), font=fv, fill=GOLD, anchor="lm"); d.text((x0 + 36 + wv, top - 73), str(key), font=fk, fill=WHITE, anchor="lm")
            x0 += cw + 20
    im.convert("RGB").save(out_png)
    return out_png

def blur_faces(path, out=None):
    """Vijay, 8 Dec 2026 08:19: "even if it is a crime or death, blur the original photo's face and show". Every face OpenCV finds in a
    photo of a death / crime / disaster story is blurred (heavy, elliptical); photos without a face are returned unchanged.
    Video clips are not touched here (still frames taken from them are)."""
    try:
        import cv2
        out = out or (os.path.splitext(path)[0] + "_blur.jpg")
        if os.path.exists(out): return out
        img = cv2.imread(path)
        if img is None: return path
        g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); g = cv2.equalizeHist(g); H0, W0 = g.shape
        found = []; ms = (max(24, W0 // 40),) * 2
        def _det(name, nb, flip=False):
            cas = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, name)); gg = cv2.flip(g, 1) if flip else g
            return [((W0 - x - w) if flip else x, y, w, h) for (x, y, w, h) in cas.detectMultiScale(gg, 1.1, nb, minSize=ms)]
        def _iou(a, b):
            ax, ay, aw, ah = a; bx, by, bw, bh = b
            iw = max(0, min(ax + aw, bx + bw) - max(ax, bx)); ih = max(0, min(ay + ah, by + bh) - max(ay, by)); i_ = iw * ih
            return i_ / float(aw * ah + bw * bh - i_ + 1e-6)
        # photos of a death / crime / disaster story: a false blur on a wall is harmless, a missed face is not -> permissive thresholds
        found += _det("haarcascade_frontalface_default.xml", 4) + _det("haarcascade_frontalface_alt2.xml", 3)
        for fl in (False, True): found += _det("haarcascade_profileface.xml", 5, fl)
        if not found: return path
        mask = np.zeros((H0, W0), np.uint8)
        for (x, y, w, h) in found:
            cx, cy = x + w // 2, y + h // 2
            cv2.ellipse(mask, (cx, cy), (int(w * 0.72), int(h * 0.88)), 0, 0, 360, 255, -1)
        k = max(31, (min(W0, H0) // 12) | 1)
        blurred = cv2.GaussianBlur(img, (k, k), 0); blurred = cv2.GaussianBlur(blurred, (k, k), 0)
        m = cv2.GaussianBlur(mask, (31, 31), 0)[..., None] / 255.0
        res = (img * (1 - m) + blurred * m).astype(np.uint8)
        cv2.imwrite(out, res, [cv2.IMWRITE_JPEG_QUALITY, 92])
        return out
    except Exception as e:
        print("blur_faces skipped:", str(e)[:100], flush=True); return path


if __name__ == "__main__":
    import json, sys
    make_card(json.loads(sys.argv[1]), sys.argv[2])


# ---------------------------------------------------------------------------------------------------------------------
# Vijay, 17 Dec 2026: "VNN graphics … are good but add a bit of animation and add text labels so viewers can understand
# without audio". The card is now a short video: the strap slides up and fades in, the label chip pops, number chips
# count up, the picture breathes (slow 4 % push-in). A label chip is ALWAYS shown (defaults from the story's own tag),
# so the card names what it is without sound. Layout is identical to make_card (same safe areas).
def _ease(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def _count_text(val, k):
    """'19.75 Cr' at k=0.5 -> '9.88 Cr'; non-numeric values are returned unchanged."""
    m = re.match(r"^\s*([\d,]*\.?\d+)(.*)$", str(val))
    if not m or k >= 1: return str(val)
    num = m.group(1).replace(",", ""); dec = len(num.split(".")[1]) if "." in num else 0
    v = float(num) * k
    txt = f"{v:,.{dec}f}" if "," in m.group(1) else f"{v:.{dec}f}"
    return txt + m.group(2)


def make_card_video(spec, out_mp4, bg=None, art=None, dur=7.0, fps=25, default_label=""):
    import subprocess
    spec = dict(spec)
    if not spec.get("label"): spec["label"] = (default_label or "NEWS UPDATE")
    base = _base(bg, art)
    probe = ImageDraw.Draw(base, "RGBA")
    X0, XW = 240, 1440
    title = spec.get("title", ""); ft = None
    for size in range(76, 47, -4):
        ft = _f("inter-latin-800-normal.ttf", size); ls = _wrap(probe, title, ft, XW)
        if len(ls) <= 2: break
    ls = ls[:2]; fsub = _f("inter-latin-600-normal.ttf", 38)
    sub = _wrap(probe, spec.get("sub", ""), fsub, XW)[:1] if spec.get("sub") else []
    hh = 36 + len(ls) * int(size * 1.12) + (52 if sub else 0) + 24
    top = 850 - hh
    # strap layer (box + words) drawn once, moved per frame
    strap = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(strap, "RGBA")
    d.rounded_rectangle((200, top, 1720, 850), 14, fill=(10, 20, 48, 232)); d.rectangle((200, top, 210, 850), fill=GOLD)
    ty = top + 24
    for l in ls:
        d.text((X0, ty), l, font=ft, fill=WHITE, anchor="la"); ty += int(size * 1.12)
    if sub: d.text((X0, ty + 6), sub[0], font=fsub, fill=GOLD, anchor="la")
    crop_box = (190, top - 40, 1730, 860)
    strap_c = strap.crop(crop_box)
    # label chip layer
    fl = _f("inter-latin-800-normal.ttf", 28); lab = spec["label"].upper(); lw = int(probe.textlength(lab, font=fl) + 36)
    chip = Image.new("RGBA", (lw + 8, 58), (0, 0, 0, 0)); dc = ImageDraw.Draw(chip, "RGBA")
    dc.rounded_rectangle((0, 4, lw, 54), 8, fill=RED); dc.text((18, 29), lab, font=fl, fill=WHITE, anchor="lm")
    facts = [f for f in (spec.get("facts") or [])][:3]
    fv, fk = _f("bebas-neue-latin-400-normal.ttf", 64), _f("inter-latin-600-normal.ttf", 28)
    n = int(dur * fps); t_in = 0.15            # strap starts 0.15 s in
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        import cv2
        base_np = np.array(base.convert("RGB"))
    except Exception: cv2 = None
    for fi in range(n):
        t = fi / fps
        if cv2 is not None:   # slow push-in 1.00 -> 1.04 over the clip, then hold
            z = 1.0 + 0.04 * min(1.0, t / dur)
            M = np.array([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]], np.float32)
            fr = Image.fromarray(cv2.warpAffine(base_np, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)).convert("RGBA")
        else: fr = base.copy()
        a = _ease((t - t_in) / 0.6)
        if a > 0:   # strap slides up 70 px while fading in
            sc = strap_c.copy()
            if a < 1: sc.putalpha(sc.getchannel("A").point(lambda v, a=a: int(v * a)))
            fr.alpha_composite(sc, (crop_box[0], crop_box[1] + int((1 - a) * 70)))
        a2 = _ease((t - (t_in + 0.35)) / 0.35)
        if a2 > 0:  # label chip pops (scale 0.7 -> 1) at the strap's top-left
            sc = 0.7 + 0.3 * a2; ch = chip.resize((max(1, int(chip.width * sc)), max(1, int(chip.height * sc))), Image.LANCZOS)
            ch.putalpha(ch.getchannel("A").point(lambda v, a=a2: int(v * a)))
            fr.alpha_composite(ch, (X0 - 20, top - 25 - 4 + (chip.height - ch.height) // 2))
        if facts:   # number chips slide in one by one and count up
            dd = ImageDraw.Draw(fr, "RGBA"); x0 = 200
            for j, (val, key) in enumerate(facts):
                st = t_in + 0.6 + 0.25 * j; aj = _ease((t - st) / 0.4)
                wv = dd.textlength(str(val), font=fv); wk = dd.textlength(str(key), font=fk); cw = int(wv + wk + 70)
                if aj > 0:
                    lay = Image.new("RGBA", (cw + 4, 74), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay, "RGBA")
                    dl.rounded_rectangle((0, 2, cw, 72), 14, fill=(10, 20, 48, 215), outline=(255, 255, 255, 50), width=2)
                    shown = _count_text(val, _ease((t - st - 0.1) / 0.9))
                    dl.text((22, 37), shown, font=fv, fill=GOLD, anchor="lm"); dl.text((36 + wv, 39), str(key), font=fk, fill=WHITE, anchor="lm")
                    lay.putalpha(lay.getchannel("A").point(lambda v, a=aj: int(v * a)))
                    fr.alpha_composite(lay, (x0, top - 112 + int((1 - aj) * 24)))
                x0 += cw + 20
        pr.stdin.write(fr.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait()
    return out_mp4
