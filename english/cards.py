"""VNN own information card for a story line that has NO real picture (Vijay, 5 Dec 2026, QC upgrade).

Vijay, 5 Dec 11:24: "Today's live news some bulletin points like UPSC exams, a political leader's death news has
irrelevant images and video. Please have a proper QC in place. It is a reputation question."
Rule: where no official photo/video exists, the line shows THIS card (the person / the numbers / the topic in our
own design, credited "VNN Graphics") – never place scenery, never a stock clip that merely shares a word.

shot spec in bulletin.json:  {"line": "...", "card": {"label": "OBITUARY", "title": "Madan Mitra", "sub": "Former West Bengal minister",
                              "facts": [["72", "years"], ["Kamarhati", "MLA"]]}, "credit": "VNN Graphics"}
Safe area: the bulletin puts its logo top-left (y<120), the section/place chip at y 220–270 and the caption band below
y 860 – the card keeps x 200–1720, y 320–840 for content."""
import os
from PIL import Image, ImageDraw, ImageFont
import numpy as np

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


def make_card(spec, out_png):
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    m = (y * .7 + x * .3)[..., None]
    arr = np.array(NAVY, np.float32) * (1 - m) + np.array(NAVY2, np.float32) * m
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
    for k in range(-H, W, 120):
        d.polygon([(k, H), (k + 50, H), (k + 50 + H, 0), (k + H, 0)], fill=(255, 255, 255, 7))
    X0, XW = 240, 1440
    d.rectangle((200, 330, 208, 830), fill=GOLD)
    ty = 330
    if spec.get("label"):
        fl = _f("inter-latin-800-normal.ttf", 34); lab = spec["label"].upper()
        d.rounded_rectangle((X0, ty, X0 + d.textlength(lab, font=fl) + 44, ty + 56), 10, fill=RED)
        d.text((X0 + 22, ty + 28), lab, font=fl, fill=WHITE, anchor="lm"); ty += 96
    title = spec.get("title", "")
    for size in range(124, 59, -4):
        ft = _f("inter-latin-800-normal.ttf", size); ls = _wrap(d, title, ft, XW)
        if len(ls) <= 2: break
    for l in ls[:2]:
        d.text((X0, ty), l, font=ft, fill=WHITE, anchor="la"); ty += int(size * 1.12)
    if spec.get("sub"):
        fs = _f("inter-latin-600-normal.ttf", 46)
        for l in _wrap(d, spec["sub"], fs, XW)[:2]:
            ty += 8; d.text((X0, ty), l, font=fs, fill=GOLD, anchor="la"); ty += 56
    facts = [f for f in (spec.get("facts") or [])][:3]
    if facts:
        ty = max(ty + 40, 600); tw = (XW - 40 * (len(facts) - 1)) // len(facts)
        fv, fk = _f("bebas-neue-latin-400-normal.ttf", 120), _f("inter-latin-600-normal.ttf", 34)
        for i, (val, key) in enumerate(facts):
            x0 = X0 + i * (tw + 40)
            d.rounded_rectangle((x0, ty, x0 + tw, ty + 200), 18, fill=(255, 255, 255, 16), outline=(255, 255, 255, 40), width=2)
            sz = 120
            while d.textlength(str(val), font=_f("bebas-neue-latin-400-normal.ttf", sz)) > tw - 40 and sz > 50: sz -= 6
            d.text((x0 + tw // 2, ty + 20), str(val), font=_f("bebas-neue-latin-400-normal.ttf", sz), fill=GOLD, anchor="ma")
            d.text((x0 + tw // 2, ty + 158), str(key), font=fk, fill=WHITE, anchor="ma")
    im.save(out_png)
    return out_png


if __name__ == "__main__":
    import json, sys
    make_card(json.loads(sys.argv[1]), sys.argv[2])
