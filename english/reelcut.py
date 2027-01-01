#!/usr/bin/env python3
"""reelcut.py – TRUE FULL-BLEED 9:16 reel / Short cut from an ALREADY-PUBLISHED horizontal (16:9) video.
(identical copy in english/ and kannada/ – self-contained: Python 3, numpy, Pillow, ffmpeg; OpenCV optional for faces)

Vijay, 7 Dec 2026 22:08 (screenshot of a vnnkannada reel: a 16:9 card sitting in the middle of the screen with plain/blurred
strips above and below): "These posts on Instagram reels and YouTube shorts are taken from the YouTube horizontal video
which is already published. I am asking these videos to be originally cropped vertical in full – content occupying the full
screen, but currently the top and bottom of the screen is filled with plain strips. Crop it properly. And add this rule to
all reels and shorts publishes."

What it does (per scene of the horizontal video, scenes found with ffmpeg):
  PICTURE scene (photo / footage)  -> 9:16 cover crop around the subject (faces, else the centre of detail) that FILLS the
                                      whole 1080x1920 frame – no slab, no blurred strips, ever (a subject wider than the slice
                                      is centred and flagged by `probe` for a look).
  CARD scene (title card, number card, text graphic on a flat colour) -> NOT cropped (that would cut words) and NOT shrunk
                                      into a slab: the card's own background colour fills the whole frame and its text is
                                      lifted out and RE-FLOWED – the lines are re-wrapped to the vertical width and enlarged –
                                      so the card is native 9:16.
  Audio is copied from the same time range. The bulletin's own caption band + ticker (bottom 20 %) are never in the crop.

  python3 reelcut.py cut   SRC.mp4 OUT.mp4 [--start S --end E] [--ai-tag]     build the reel
  python3 reelcut.py probe SRC.mp4 [--start S --end E]                        print the plan per scene only
  python3 reelcut.py audit OUT.mp4|FRAME.png                                  FAIL if the picture is a slab / has bars

Rule (every reel, Short and vertical post, both channels): `audit` must PASS before anything is uploaded.
"""
import argparse, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 25
PIC_FRAC = 860 / 1080          # picture area of a bulletin frame (caption band + ticker sit below it)
MAXCW_FRAC = 640 / 1920        # widest crop of the source width (vertical.py v5)
SAFE = 120                     # phones trim ~10 % off each side: nothing readable outside x 120..960
KEEP = (W - 2 * SAFE) / W
HERE = os.path.dirname(os.path.abspath(__file__))
TRIM = 0.20                    # bottom share of a bulletin frame = caption band + ticker + LIVE strip: never part of a card's text (--trim-bottom 0 for an already-trimmed source)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-2500:])
    return r.stdout


def probe_size(p):
    w, h = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                "-of", "csv=p=0:s=x", p]).strip().split("x")
    return int(w), int(h)


def duration(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())


def grab(src, t):
    """One frame at t seconds as an RGB array (None if the time is past the end)."""
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", tmp])
    try:
        return np.array(Image.open(tmp).convert("RGB"))
    except Exception:
        return None
    finally:
        if os.path.exists(tmp): os.remove(tmp)


def scene_cuts(src, t0, t1):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(t0), "-to", str(t1), "-i", src, "-vf",
                        "scale=480:-1,select='gt(scene,0.28)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True)
    ts = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    # 1 Jan 2027: a headline card leaves/enters through a slow wipe that the scene filter misses -> the card and the next picture became ONE scene and the card was cropped.
    # Also cut where a frame turns flat-colour <-> picture (sampled 8x a second).
    try:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", src, "-vf", "fps=8,scale=96:54", "-an", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        sz = 96 * 54 * 3; i = 0; prev = None
        while True:
            b = p.stdout.read(sz)
            if len(b) < sz: break
            fr = np.frombuffer(b, np.uint8).reshape(54, 96, 3)
            flat = dominant(fr[:int(54 * (1 - TRIM))])[1] >= 0.80
            if prev is not None and flat != prev and not flat: ts.append(i / 8.0)        # card -> picture: the card ends here
            if prev is not None and flat != prev and flat: ts.append(i / 8.0)
            prev = flat; i += 1
        ts = sorted(ts)
    except Exception as e: print("flat-scan skipped:", e)
    cuts = [0.0] + [t for t in ts if t > 0.5] + [t1 - t0]
    out = [cuts[0]]
    for c in cuts[1:]:
        if c - out[-1] >= 0.5 or c == cuts[-1]: out.append(round(c, 2))
    if len(out) > 1 and out[-1] - out[-2] < 0.5: out.pop(-2)
    return out


# ───────────────────────────── card scenes: flat colour + text → re-flowed native 9:16 ─────────────────────────────
def dominant(fr):
    """(bg colour, share of pixels within a small distance of it) – a flat card has a big share."""
    small = fr[::6, ::6].reshape(-1, 3).astype(int)
    q = (small // 16)
    key = q[:, 0] * 256 + q[:, 1] * 16 + q[:, 2]
    vals, cnt = np.unique(key, return_counts=True)
    sel = small[key == vals[cnt.argmax()]]
    bg = np.median(sel, 0).astype(int)
    share = float((np.abs(fr[::3, ::3].astype(int) - bg).sum(2) <= 36).mean())
    return bg, share


def is_card(frames):
    s = [dominant(f[:int(len(f) * (1 - TRIM))])[1] for f in frames]
    s = sorted(s)                              # 1 Jan 2027: a wipe/transition frame in the sample (yellow stripe) made min() miss the red headline card -> it was cropped and its words cut
    return s[len(s) // 2] >= 0.78 and s[-1] >= 0.85   # flat colour + sparse text; a photo on a dark fill has far less flat area


def groups(flags, gap):
    """Runs of True in a 1-D bool array, joining runs separated by < gap."""
    idx = np.where(flags)[0]
    if not len(idx): return []
    out, a, b = [], idx[0], idx[0]
    for i in idx[1:]:
        if i - b > gap: out.append((a, b + 1)); a = i
        b = i
    out.append((a, b + 1))
    return out


def card_lines(fr, bg):
    """Words of the card's text, in reading order, grouped by text row: [[(x0,x1,y0,y1), …], …] (source px)."""
    h, w, _ = fr.shape
    mask = np.abs(fr.astype(int) - bg).sum(2) > 90
    m = int(0.02 * h); mask[:m] = 0; mask[-m:] = 0; mask[:, :m] = 0; mask[:, -m:] = 0
    mask[int(h * (1 - TRIM)):] = 0
    rows = []
    for (y0, y1) in groups(mask.any(1), max(3, int(0.012 * h))):
        if y1 - y0 < 0.012 * h: continue
        rm = mask[y0:y1]
        rh = y1 - y0
        words = [(a, b, y0, y1) for (a, b) in groups(rm.any(0), max(8, int(0.19 * rh))) if b - a >= 0.01 * w]
        if words: rows.append(words)
    return rows


def flow_card(fr, out_png, scale=1.0, maxw=W - 2 * SAFE):
    """Native 9:16 card: flat background across the whole frame, text re-wrapped to maxw and enlarged. Returns a log string."""
    bg, _ = dominant(fr)
    h, w, _ = fr.shape
    k = scale * (1920 / w)                       # source px → output px: a 1920-wide source gives 1.0 (text 1.78x bigger than a 16:9 slab)
    img = Image.fromarray(fr)
    alpha = np.clip((np.abs(fr.astype(int) - bg).sum(2) - 30) / 120.0, 0, 1)
    rows = card_lines(fr, bg)
    if not rows:
        return "no text found"
    # build output lines: words of one source row are re-wrapped greedily to maxw; each source row starts a new line
    lines = []                                  # (list of word boxes, height, gap_before)
    prev_y1 = None
    for words in rows:
        y0, y1 = words[0][2], words[0][3]
        gap_src = 0 if prev_y1 is None else max(0, y0 - prev_y1) * k
        prev_y1 = y1
        cur, curw = [], 0
        space = 0.28 * (y1 - y0) * k
        for wd in words:
            ww = (wd[1] - wd[0]) * k
            if cur and curw + space + ww > maxw:
                lines.append((cur, (y1 - y0) * k, gap_src))
                cur, curw = [], 0
                gap_src = 0.30 * (y1 - y0) * k           # wrapped continuation line: tight gap
            cur.append(wd); curw += (space if len(cur) > 1 else 0) + ww
        if cur:
            lines.append((cur, (y1 - y0) * k, gap_src))
    # shrink everything uniformly if a single word is wider than maxw or the block is too tall
    def line_w(ws, sp): return sum((b - a) * k for a, b, _, _ in ws) + sp * (len(ws) - 1)
    fit = 1.0
    for ws, lh, _ in lines:
        sp = 0.28 * lh
        if line_w(ws, sp) > maxw: fit = min(fit, maxw / line_w(ws, sp))
    total = sum(lh + g for _, lh, g in lines)
    if total * fit > H * 0.60: fit = min(fit, H * 0.60 / total)
    total *= fit
    canvas = Image.new("RGB", (W, H), tuple(int(v) for v in bg))
    # soft vignette so the flat colour reads as a designed full-screen card, not a bare fill
    yy = np.linspace(-1, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None, :]
    vig = 1 - 0.16 * np.clip(xx ** 2 * .5 + yy ** 2, 0, 1)
    canvas = Image.fromarray((np.array(canvas).astype(np.float32) * vig[..., None]).astype(np.uint8))
    y = H * 0.46 - total / 2
    for ws, lh, g in lines:
        y += g * fit
        sp = 0.28 * lh * fit
        x = (W - (line_w(ws, 0.28 * lh) * fit)) / 2
        for a, b, y0, y1 in ws:
            crop = img.crop((a, y0, b, y1)); am = Image.fromarray((alpha[y0:y1, a:b] * 255).astype(np.uint8))
            nw, nh = max(1, int(round((b - a) * k * fit))), max(1, int(round((y1 - y0) * k * fit)))
            crop = crop.resize((nw, nh), Image.LANCZOS); am = am.resize((nw, nh), Image.LANCZOS)
            canvas.paste(crop, (int(round(x)), int(round(y))), am)
            x += nw + sp
        y += lh * fit
    canvas.save(out_png)
    return f"{len(lines)} lines, text x{k * fit:.2f}"


# ───────────────────────────── picture scenes: 9:16 cover crop around the subject ─────────────────────────────
_CAS = {}


def faces_in(gray):
    try:
        import cv2
    except Exception:
        return []
    out = []
    for name, ms in (("haarcascade_frontalface_default.xml", 5), ("haarcascade_profileface.xml", 6)):
        if name not in _CAS:
            _CAS[name] = None
            for pth in (os.path.join(getattr(getattr(cv2, "data", None), "haarcascades", "") or "", name), os.path.expanduser(f"~/.cache/vnn/{name}")):
                if os.path.exists(pth):
                    c = cv2.CascadeClassifier(pth)
                    if not c.empty(): _CAS[name] = c; break
        c = _CAS[name]
        if c is None: continue
        out += [tuple(int(v) for v in f) for f in c.detectMultiScale(gray, 1.1, ms, minSize=(30, 30))]
        if "profile" in name:
            gw = gray.shape[1]
            out += [(gw - x - w_, y, w_, h_) for (x, y, w_, h_) in c.detectMultiScale(gray[:, ::-1].copy(), 1.1, ms, minSize=(36, 36))]
    return out


def subject_span(frames, sw, sh):
    """(left, right, kind) in source px: the part of the picture area that must stay visible."""
    f = sw / 1920.0
    allf, dls, drs = [], [], []
    for fr in frames:
        g = np.array(Image.fromarray(fr[:sh]).convert("L")).astype(np.float32)
        allf += faces_in(g.astype(np.uint8))
        e = np.abs(np.diff(g[int(.26 * sh):int(.80 * sh)], axis=1)) > 40   # 1 Jan 2027: below .80 is the bulletin's own lower-third strap (full width) – it must not widen the subject span
        prof = np.convolve(e.sum(0).astype(float), np.ones(max(3, int(41 * f))) / max(3, int(41 * f)), "same")
        on = np.where(prof > 0.18 * np.percentile(prof, 95))[0] if prof.max() > 0 else []
        if len(on): dls.append(int(on[0])); drs.append(int(on[-1]))
    faces = [q for q in allf if not (q[0] < 505 * f and q[1] < 0.26 * sh)]           # not the bulletin's logo corner
    dl, dr = (min(dls), max(drs)) if dls else (0, sw)
    if faces:
        l = max(0, int(min(x - .5 * w_ for x, y, w_, h_ in faces))); r = min(sw, int(max(x + 1.5 * w_ for x, y, w_, h_ in faces)))
        return (min(l, dl), max(r, dr), "photo+faces") if dr - dl <= 0.78 * sw else (l, r, "faces")
    if not dls: return 0, sw, "flat"
    return dl, dr, "detail"


def plan_picture(frames, sw, sh_full):
    sh = int(PIC_FRAC * sh_full)
    f = sw / 1920.0
    cw0 = int(sh * 9 / 16)
    l, r, kind = subject_span(frames, sw, sh)
    need = (r - l) / KEEP + 40 * f
    cw = cw0                                    # ALWAYS a full-bleed cover crop – no blurred strips (Vijay 7 Dec 22:08)
    cx = (l + r) / 2
    x = int(round(min(max(cx - cw / 2, 0), sw - cw)))
    cut = (r - l) / KEEP > cw0 * 1.05
    if cut:                                     # 1 Jan 2027 (Vijay: text going out of frame): a portrait clip with its own burned-in text is wider than a 9:16 slice.
        m = int(0.02 * sw); a = max(0, int(l) - m); b = min(sw, int(r) + m)     # Show the WHOLE span large (up to 960 px wide) over a blurred copy, never crop it.
        fw = min(W - 120, 1500 * (b - a) / sh)
        if sh * fw / (b - a) >= 1000:           # only when that leaves a big picture (portrait clips); a wide landscape photo stays a full-bleed crop
            return dict(kind=kind, cw=b - a, x=a, sh=sh, cw0=cw0, span=(l, r), cut=True, fit=True)
    sh2 = int(0.72 * sh_full)                   # 1 Jan 2027: the bulletin's lower-third strap starts at ~0.73 of the frame on two-line straps -> a plain crop must stop above it (else a navy band shows at the bottom of the reel)
    cw2 = int(sh2 * 9 / 16); x2 = int(round(min(max(cx - cw2 / 2, 0), sw - cw2)))
    return dict(kind=kind, cw=cw2, x=x2, sh=sh2, cw0=cw2, span=(l, r), cut=False, fit=False)


def pic_filter(p):
    if p.get("fit"):
        cw, sh = p["cw"] // 2 * 2, p["sh"] // 2 * 2
        fw = min(W - 120, int(1500 * cw / sh)) // 2 * 2
        return (f"crop={cw}:{sh}:{p['x']}:0,split[fa][fb];[fa]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                f"boxblur=40:4,eq=brightness=-0.10:saturation=1.3,noise=alls=10:allf=t[fbg];[fb]scale={fw}:-2:flags=lanczos[ffg];[fbg][ffg]overlay=(W-w)/2:(H-h)/2-60,setsar=1")
    return f"crop={p['cw0']}:{p['sh']}:{p['x']}:0,scale={W}:{H}:flags=lanczos,setsar=1"


def ai_tag_png(out_png):
    try:
        fb = ImageFont.truetype(os.path.join(HERE, "fonts", "inter-latin-800-normal.ttf"), 26)
        ft = ImageFont.truetype(os.path.join(HERE, "fonts", "inter-latin-800-normal.ttf"), 24)
    except Exception:
        return None
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    txt = "AI-GENERATED VOICE"
    aw = int(tmp.textlength("AI", font=fb)) + 24; tw = int(tmp.textlength(txt, font=ft))
    w, h = aw + tw + 30, 46
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 10, fill=(8, 16, 40, 225))
    d.rounded_rectangle((0, 0, aw, h - 1), 10, fill=(225, 29, 46)); d.rectangle((aw - 10, 0, aw, h - 1), fill=(225, 29, 46))
    d.text((aw // 2, h // 2), "AI", font=fb, fill=(255, 255, 255), anchor="mm")
    d.text((aw + 15, h // 2), txt, font=ft, fill=(255, 255, 255), anchor="lm")
    full = Image.new("RGBA", (W, H), (0, 0, 0, 0)); full.alpha_composite(t, (SAFE, 110))
    full.save(out_png)
    return out_png


# ───────────────────────────── plan / build ─────────────────────────────
def scene_plans(src, t0, t1):
    sw, shh = probe_size(src)
    cuts = scene_cuts(src, t0, t1)
    plans = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        d = b - a
        ts = [a + d / 2] if d < 0.8 else [a + .15 * d, a + .5 * d, a + .85 * d]
        frames = [fr for fr in (grab(src, t0 + t) for t in ts) if fr is not None]
        if not frames: plans.append(dict(type="none")); continue
        if is_card(frames): plans.append(dict(type="card", frame=frames[len(frames) // 2]))
        else: plans.append(dict(type="pic", **plan_picture(frames, sw, shh)))
    return cuts, plans


def describe(cuts, plans):
    for (a, b), p in zip(zip(cuts[:-1], cuts[1:]), plans):
        if p["type"] == "card": print(f"{a:6.2f}-{b:6.2f}s  CARD  -> re-flowed native 9:16 (flat colour full frame)")
        elif p["type"] == "pic": print(f"{a:6.2f}-{b:6.2f}s  PICTURE {p['kind']:12s} crop {p['cw']} px @ x {p['x']} -> full-bleed 9:16"
                                       + ("  -> FIT: portrait clip with text wider than a 9:16 slice, shown whole over a blurred copy (nothing cropped)" if p.get("fit") else ("  ⚠ wide subject, cropped to a 9:16 slice – check the frames" if p["cut"] else "")))


def cut(src, out, t0, t1, ai_tag):
    tdir = tempfile.mkdtemp(prefix="reelcut_")
    cuts, plans = scene_plans(src, t0, t1)
    describe(cuts, plans)
    parts = []
    for i, ((a, b), p) in enumerate(zip(zip(cuts[:-1], cuts[1:]), plans)):
        n = max(1, int(round(b * FPS)) - int(round(a * FPS)))
        seg = os.path.join(tdir, f"s{i:02d}.mp4")
        enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS)]
        if p["type"] == "card":
            png = os.path.join(tdir, f"c{i:02d}.png"); print("   card:", flow_card(p["frame"], png))
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-frames:v", str(n), *enc, seg])
        elif p["type"] == "pic":
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0 + a:.3f}", "-i", src, "-frames:v", str(n), "-an",
                 "-filter_complex", f"[0:v]fps={FPS},{pic_filter(p)}[o]", "-map", "[o]", *enc, seg])
        else:
            continue
        parts.append(seg)
    lst = os.path.join(tdir, "parts.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    vid = os.path.join(tdir, "video.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid])
    inputs, fc, last = ["-i", vid, "-ss", str(t0), "-to", str(t1), "-i", src], [], "0:v"
    tag = ai_tag_png(os.path.join(tdir, "ai.png")) if ai_tag else None
    if ai_tag and not tag: print("WARNING: --ai-tag needs fonts/inter-latin-800-normal.ttf next to reelcut.py – tag NOT drawn")
    if tag:
        inputs += ["-i", tag]; fc = ["[0:v][2:v]overlay=0:0[v]"]; last = "[v]"
    run(["ffmpeg", "-v", "error", "-y", *inputs, *(["-filter_complex", ";".join(fc)] if fc else []), "-map", last, "-map", "1:a?",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "3500k", "-bufsize", "7000k", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", "-shortest", out])
    print("OK", out, round(duration(out), 2), "s")


# ───────────────────────────── audit: is the picture a slab / does it have bars? ─────────────────────────────
def audit_frame(arr):
    """Return a list of problems for one 9:16 frame (empty = full-bleed)."""
    g = np.array(Image.fromarray(arr).convert("L").resize((270, 480), Image.BILINEAR)).astype(np.float32)
    h, w = g.shape
    sd = np.diff(g, axis=0)                           # (h-1, w) signed row-to-row change
    full = (np.abs(sd) > 5).mean(1)                   # share of columns where the row changes
    cons = np.abs(sd.mean(1)) / (np.abs(sd).mean(1) + 1e-6)   # 1.0 = every column changes the same way (a straight band edge)
    edge = (full >= 0.55) & (cons >= 0.6) & (np.abs(sd.mean(1)) > 6)
    top = [y for y in range(int(.10 * h), int(.46 * h)) if edge[y]]
    bot = [y for y in range(int(.54 * h), int(.90 * h)) if edge[y]]
    probs = []
    m = sd.mean(1)
    if top and bot:
        yt = max(top, key=lambda y: full[y] * abs(m[y])); yb = max(bot, key=lambda y: full[y] * abs(m[y]))
        # a slab's edges are ruler-straight: at least one spans (almost) the whole width and both are clear steps;
        # scrims, caption bars and the edges of objects in a real picture are neither that straight nor that long
        if max(full[yt], full[yb]) >= 0.9 and min(abs(m[yt]), abs(m[yb])) > 6 and max(abs(m[yt]), abs(m[yb])) > 15 and (yb - yt) / h > 0.2:
            probs.append(f"a full-width band edge at y≈{yt * 4} and y≈{yb * 4}: the picture is a slab with strips above/below")
    if np.abs(g[:int(.05 * h)] - g[:int(.05 * h)].mean()).max() < 2 and g[:int(.05 * h)].mean() < 14 and g[-int(.05 * h):].mean() < 14 and np.abs(g[-int(.05 * h):] - g[-int(.05 * h):].mean()).max() < 2 and g[int(.4 * h):int(.6 * h)].std() > 25:
        probs.append("black bars top and bottom")
    return probs


def plain_frame(arr):
    """True when the picture area of a 9:16 frame is one flat colour / gradient (no photo, no footage) – the plain-blue reel
    (Vijay, 9 Dec 2026 07:45: Facebook reel of the Google policy-head story had no picture of the person or the news)."""
    g = np.array(Image.fromarray(arr).convert("RGB").resize((270, 480), Image.BILINEAR)).astype(np.float32)
    band = g[int(.27 * 480):int(.68 * 480)].reshape(-1, 3)
    med = np.median(band, axis=0)
    near = (np.abs(band - med).max(axis=1) < 16).mean()      # share of pixels within a gradient's width of the middle colour
    return near > 0.88


def audit(path):
    if path.lower().endswith((".png", ".jpg", ".jpeg")):
        frames = [np.array(Image.open(path).convert("RGB"))]
    else:
        d = duration(path); frames = [fr for fr in (grab(path, max(0.1, d * q)) for q in (.08, .22, .38, .52, .66, .8, .93)) if fr is not None]
        w, h = probe_size(path)
        if (w, h) != (W, H) and abs(w / h - 9 / 16) > 0.01: print(f"FAIL: file is {w}x{h}, not 9:16"); return 1
    bad = 0
    for i, fr in enumerate(frames):
        pr = audit_frame(fr)
        if pr: bad += 1; print(f"frame {i + 1}: " + "; ".join(pr))
    if not path.lower().endswith((".png", ".jpg", ".jpeg")):
        pl = [i + 1 for i, fr in enumerate(frames[:-1]) if plain_frame(fr)]      # last sample may be the end card
        if len(pl) >= 2: bad += 1; print(f"frames {pl}: plain colour background – no photo or footage of the person / the news; use the story's real pictures (or the bulletin's AI / stock picture), never post")
    print("AUDIT FAIL – re-cut with reelcut.py cut" if bad else f"AUDIT PASS ({len(frames)} frames full-bleed)")
    return 1 if bad else 0


def main():
    global TRIM
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["cut", "probe", "audit"]); ap.add_argument("src"); ap.add_argument("out", nargs="?")
    ap.add_argument("--trim-bottom", type=float, default=TRIM); ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float); ap.add_argument("--ai-tag", action="store_true")
    a = ap.parse_args()
    TRIM = a.trim_bottom
    if a.mode == "audit": sys.exit(audit(a.src))
    t1 = a.end or duration(a.src)
    if a.mode == "probe":
        cuts, plans = scene_plans(a.src, a.start, t1); describe(cuts, plans); return
    if not a.out: ap.error("cut needs OUT.mp4")
    cut(a.src, a.out, a.start, t1, a.ai_tag)


if __name__ == "__main__":
    main()
