"""VNN Kannada – TRUE vertical (9:16) story video for YouTube Shorts / Facebook Reels / Instagram Reels.

Vijay, 5 Dec 2026 11:11: "for all the vertical video uploads, be it reels, shorts, facebook or insta, make sure the video is
cropped vertically right – currently the horizontal video is cropped as vertical so it is still horizontal only but made to
look like vertical."  -> a 9:16 file is NEVER the 16:9 bulletin picture letterboxed/inset in a tall canvas. Each picture is
re-framed to FILL the 1080x1920 frame (cover crop focused on the face/subject, slow push-in), text sits in the lower third
inside the platforms' safe zone, and number graphics are redrawn natively vertical (tiles stacked), not shrunk.

Usage (Mac or cloud, needs numpy, scipy, Pillow; OpenCV optional for face-aware framing):
  python3 vertical_story.py --bulletin bulletin.json --story 3 --audio story3.wav --out s03_v.mp4 [--images DIR] [--music bed.wav]
    --story is 1-based (the story number NN as in thumb916_NN.jpg). --audio is the story's own voice (cut from the on-air
    bulletin.mp4: ffmpeg -ss <card start> -t <len> -i bulletin.mp4 -vn -ac 2 -ar 44100 story3.wav). Pictures come from the
    story's shots in bulletin.json (X media URLs are downloaded into --images; pictures/vn_* cards are redrawn vertically).
Layout rules (QC checks them): picture fills the whole frame; no text over a picture that carries its own text (poster /
press note / "textimg": shown whole on a blurred fill with NO overlay); all text inside x 60-900, y 1080-1650 (platform UI
safe zone); handle @VNNKannada; no intro card at the start; end card 2.4 s."""
import os, sys, json, argparse, hashlib, subprocess, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SW, SH = 1080, 1920
END = 2.4
ZOOM = 0.10          # total push-in over a shot


def _mb():
    import make_bulletin as mb
    if not getattr(mb, "_rupee_patched", False):      # Inter/Bebas have no rupee glyph: route it to the Kannada font
        _o = mb.is_kn
        mb.is_kn = lambda ch: _o(ch) or ch == "\u20b9"
        mb._rupee_patched = True
    return mb


def _face_focus(im):
    """(fx, fy) 0..1 centre of the largest face, else None. OpenCV is optional."""
    try:
        import cv2
        g = cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2GRAY)
        casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        faces = casc.detectMultiScale(g, 1.1, 5, minSize=(max(40, g.shape[1] // 25),) * 2)
        if len(faces):
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            return (x + w / 2) / g.shape[1], (y + h / 2) / g.shape[0]
    except Exception:
        pass
    return None


def cover(im, W, H, focus=None, scale=1.0):
    """Scale so the image fully covers W x H (never letterboxed) and crop around the focus point."""
    iw, ih = im.size
    s = max(W / iw, H / ih) * scale
    nw, nh = int(iw * s) + 1, int(ih * s) + 1
    im2 = im.resize((nw, nh), Image.LANCZOS)
    fx, fy = focus or (0.5, 0.42)      # no face found: slightly above centre (people/scenes keep their subject up)
    x0 = int(min(max(fx * nw - W / 2, 0), nw - W)); y0 = int(min(max(fy * nh - H / 2, 0), nh - H))
    return im2.crop((x0, y0, x0 + W, y0 + H))


def _grad(h, top_alpha, bot_alpha, y0, y1):
    a = np.zeros((h, SW), np.uint8)
    t = np.linspace(top_alpha, bot_alpha, max(1, y1 - y0))
    a[y0:y1] = t[:, None]; a[y1:] = bot_alpha
    return Image.fromarray(a, "L")


def fetch_image(sh, images_dir):
    p = sh.get("image") or ""
    if p.startswith("http"):
        os.makedirs(images_dir, exist_ok=True)
        f = os.path.join(images_dir, hashlib.md5(p.encode()).hexdigest()[:12] + ".jpg")
        if not os.path.exists(f):
            req = urllib.request.Request(p, headers={"User-Agent": "Mozilla/5.0"})
            open(f, "wb").write(urllib.request.urlopen(req, timeout=60).read())
        return _still(f)
    for base in (p, os.path.join(HERE, p), os.path.join(HERE, "pictures", os.path.basename(p))):
        if p and os.path.exists(base): return _still(base)
    return None


def _still(f):
    """A video clip (mp4/mov/webm, found by its header) is turned into a still frame so the vertical build can use it
    (Vijay 24 Dec 2026: the builder stopped on video shots). The frame is taken about 1.5 s in (or the middle of a shorter clip)."""
    try: head = open(f, "rb").read(12)
    except Exception: return f
    if not (head[4:8] == b"ftyp" or head[:4] == b"\x1aE\xdf\xa3"): return f
    out = f + ".frame.jpg"
    if not os.path.exists(out):
        try: dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip() or 0)
        except Exception: dur = 0
        t = min(1.5, dur / 2) if dur else 0
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", f, "-frames:v", "1", "-q:v", "2", out])
    return out if os.path.exists(out) else f


def vcard(story):
    """Native vertical number graphic from the story's own stat / key points (replaces the 16:9 vn_* card)."""
    mb = _mb()
    im = Image.new("RGB", (SW, SH), (10, 20, 52)); d = ImageDraw.Draw(im)
    for x in range(0, SW, 60): d.line((x, 0, x, SH), fill=(16, 30, 62))
    for y in range(0, SH, 60): d.line((0, y, SW, y), fill=(16, 30, 62))
    d.rectangle((0, 0, SW, 12), fill=mb.GOLD)
    stat = story.get("stat", "") or ""; lab = story.get("stat_label", "") or ""
    mb.draw_text(d, SW // 2, 560, story.get("tag", "") or story.get("section", ""), 54, fill=mb.GOLD, anchor="m")
    cut = next((i for i, ch in enumerate(stat) if ord(ch) > 127), len(stat))
    num, rest = stat[:cut].strip(), stat[cut:].strip()          # digits in the display font, Kannada units in the Kannada font
    fs = 300
    while fs > 90 and d.textlength(num, font=mb.font("beb", fs)) > 900: fs -= 12
    if "\u20b9" in num:   # Bebas has no rupee glyph: draw the whole figure in the Kannada font
        fk = 200
        while fk > 80 and d.textlength(num, font=mb.font("kn", fk)) > 900: fk -= 10
        mb.draw_text(d, SW // 2, 790, num, fk, fill=(255, 255, 255), anchor="m")
    else:
        d.text((SW // 2, 860), num, font=mb.font("beb", fs), fill=(255, 255, 255), anchor="ms")
    if rest: mb.draw_text(d, SW // 2, 935, rest, 60, fill=mb.GOLD, anchor="m")
    for j, l in enumerate(mb.wrap(lab, 52, 880)[:2]): mb.draw_text(d, SW // 2, 1030 + j * 70, l, 52, fill=(190, 200, 225), anchor="m")
    y = 1160
    for f in (story.get("facts") or [])[:3]:
        d.rounded_rectangle((90, y, 990, y + 110), 22, fill=(20, 38, 84), outline=mb.GOLD, width=3)
        ls = mb.wrap(f, 40, 820)[:2]
        for j, l in enumerate(ls): mb.draw_text(d, 130, y + 60 + (j * 46 if len(ls) > 1 else 0) - (23 if len(ls) > 1 else -14), l, 40)
        y += 140
    return im


def build_timeline(story, total):
    """Shot start times: the shot's `line` position in the body (fraction of the narration), as in the 16:9 render."""
    body = story.get("body", ""); n = max(1, len(body)); shots = story.get("shots") or []
    st = []
    for k, sh in enumerate(shots):
        i = body.find(sh.get("line", "")) if sh.get("line") else -1
        st.append(0.0 if k == 0 else (max(0.0, i) / n) * total if i >= 0 else (k / len(shots)) * total)
    for k in range(1, len(st)): st[k] = max(st[k], st[k - 1] + 1.2)       # a shot lasts at least 1.2 s
    return st


def render(bulletin, story_no, audio, out, images_dir="vertical_imgs", music=None):
    mb, brand = _mb(), __import__("brand")
    FPS, SR = mb.FPS, mb.SR
    story = json.load(open(bulletin))["stories"][story_no - 1]
    sr, wav = wavfile.read(audio); dur = len(wav) / sr
    total = dur + END
    mix = np.zeros((int(total * SR) + SR, 2), np.float32)
    w = wav.astype(np.float32) / (32768.0 if wav.dtype == np.int16 else 1.0)
    if w.ndim == 1: w = np.stack([w, w], 1)
    mix[: len(w)] += w[: len(mix)]
    if music and os.path.exists(music):
        sm, m = wavfile.read(music); m = m.astype(np.float32) / (32768.0 if m.dtype == np.int16 else 1.0)
        if m.ndim == 1: m = np.stack([m, m], 1)
        n = len(mix); mix += np.tile(m, (n // len(m) + 1, 1))[:n] * 0.12
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    wpath = out + ".mix.wav"; wavfile.write(wpath, SR, (mix * 32767).astype(np.int16))

    shots = []
    for sh in story.get("shots") or []:
        f = fetch_image(sh, images_dir)
        if not f: continue
        is_card = os.path.basename(f).startswith("vn_")
        if is_card: im = vcard(story)
        else: im = Image.open(f).convert("RGB")
        shots.append(dict(sh=sh, im=im, card=is_card, text=bool(sh.get("textimg")) and not is_card,
                          focus=None if (is_card or sh.get("textimg")) else _face_focus(im)))
    if not shots: raise SystemExit("no usable picture for this story")
    st = build_timeline(story, dur)
    st = st[: len(shots)] if len(st) >= len(shots) else st + [dur] * (len(shots) - len(st))

    # pre-scale each picture once (1 + ZOOM so the push-in never leaves the frame)
    for s in shots:
        if s["card"]:
            s["big"] = s["im"]
        elif s["text"]:            # poster / press note: shown WHOLE on a blurred fill, no overlay
            fg = s["im"].copy(); sc = min(SW / fg.width, 1500 / fg.height); fg = fg.resize((int(fg.width * sc), int(fg.height * sc)), Image.LANCZOS)
            bg = cover(s["im"], SW // 8, SH // 8).filter(ImageFilter.GaussianBlur(3)).resize((SW, SH), Image.BILINEAR)
            bg = Image.eval(bg, lambda v: int(v * 0.55)); bg.paste(fg, ((SW - fg.width) // 2, (SH - fg.height) // 2)); s["big"] = bg
        else:
            s["big"] = cover(s["im"], int(SW * (1 + ZOOM)), int(SH * (1 + ZOOM)), s["focus"])
    top_g = _grad(SH, 150, 0, 0, 420); bot_g = _grad(SH, 0, 215, 1000, 1500)
    black = Image.new("RGB", (SW, SH), (0, 0, 0))
    logo = brand.mark(120); wm = brand.wordmark(58, kn=False)
    tag = story.get("tag", ""); place = story.get("place", ""); head = story["headline"]
    hs = 76; hl = mb.wrap(head, hs, 880)
    for s_ in (68, 60, 54):
        if len(hl) <= 2: break
        hs = s_; hl = mb.wrap(head, hs, 880)
    hl = hl[:3]; lh = int(hs * 1.3)
    facts = story.get("facts") or []

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{SW}x{SH}", "-r", str(FPS),
                           "-i", "-", "-i", wpath, "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out + ".part.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        tt = fi / FPS
        if tt >= dur:                                   # end card (native vertical)
            lt = tt - dur; a = mb.ease(lt / 0.4)
            # Vijay, 10 Dec 2026 21:23: end = only the VNN logo + one small line "A Vijay Melpal Production"
            fr = Image.new("RGBA", (SW, SH), (8, 12, 26, 255)); d = ImageDraw.Draw(fr)
            lg = brand.full(260, dark=True); lg.putalpha(lg.getchannel("A").point(lambda v: int(v * a)))
            fr.alpha_composite(lg, (SW // 2 - lg.width // 2, 860 - lg.height // 2))
            mb.draw_text(d, 540, 1040, "A Vijay Melpal Production", 34, fill=(225, 225, 225, int(255 * a)), anchor="m", bold=False)
            ff.stdin.write(fr.convert("RGB").tobytes()); continue
        k = max(j for j in range(len(shots)) if st[j] <= tt + 1e-6)
        s = shots[k]; nxt = st[k + 1] if k + 1 < len(shots) else dur
        u = min(1.0, (tt - st[k]) / max(0.5, nxt - st[k]))
        if s["card"] or s["text"]:
            fr = s["big"].copy().convert("RGBA")
        else:
            big = s["big"]; z = 1 + ZOOM * (1 - u) if k % 2 == 0 else 1 + ZOOM * u      # alternate push-in / pull-out
            cw, ch = int(big.width / z * (1 + 0.0)), int(big.height / z)
            cw = min(cw, big.width); ch = min(ch, big.height)
            x0 = (big.width - cw) // 2; y0 = (big.height - ch) // 2
            fr = big.crop((x0, y0, x0 + cw, y0 + ch)).resize((SW, SH), Image.BILINEAR).convert("RGBA")
        if not s["text"] and not s["card"]:              # cards are drawn finished; pictures with their own text get no overlay
            pass
        if not s["text"]:                                # no overlay on pictures that carry their own text
            if not s["card"]: fr.paste(black, (0, 0), top_g); fr.paste(black, (0, 0), bot_g)
            fr.alpha_composite(logo, (50, 70)); fr.alpha_composite(wm, (190, 92))
            d = ImageDraw.Draw(fr)
            if not s["card"]:
                tw = mb.text_w(tag, 40) + 50
                d.rounded_rectangle((60, 1190, 60 + tw, 1260), 14, fill=mb.RED); mb.draw_text(d, 85, 1240, tag, 40)
                mb.draw_text(d, 90 + tw, 1240, "• " + place, 38, fill=mb.GOLD)
                for j, l in enumerate(hl): mb.draw_text(d, 60, 1350 + j * lh, l, hs)
                y = 1350 + (len(hl) - 1) * lh + int(hs * 0.9)
                if facts and y + 150 < 1650:
                    fz = 42; fk = min(len(facts) - 1, int(tt / max(0.1, dur / len(facts))))
                    ls = mb.wrap(facts[fk], fz, 820)[:2]; bh = 30 + int(fz * 1.35) * len(ls)
                    d.rounded_rectangle((60, y, 900, y + bh), 18, fill=(0, 0, 0, 120)); d.rectangle((60, y, 68, y + bh), fill=mb.GOLD)
                    for j, l in enumerate(ls): mb.draw_text(d, 92, y + 24 + fz + j * int(fz * 1.35) - 10, l, fz)
            mb.draw_text(d, 60, 1690, "@VNNKannada", 36, fill=mb.GOLD)
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    os.replace(out + ".part.mp4", out); os.remove(wpath)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--bulletin", default=os.path.join(HERE, "bulletin.json")); ap.add_argument("--story", type=int, required=True)
    ap.add_argument("--audio", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--images", default="vertical_imgs"); ap.add_argument("--music")
    a = ap.parse_args()
    print(render(a.bulletin, a.story, a.audio, a.out, a.images, a.music))
