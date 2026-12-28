"""Vijay News – vertical YouTube Short (1080x1920, ~30 s) from a rendered bulletin.
Called at the end of make_bulletin.main(); re-uses the bulletin's voice clips and AI pictures.
Picks the top state story + the sports, cinema and first tech story. Output: shorts/short_<timestamp>.mp4
v2 (7 Dec 2026, Vijay: "on instagram reels and youtube shorts the video should be cropped vertical, currently it is showing
horizontal … a full vertical video occupying the entire vertical space"): every story picture now FILLS the whole 1080x1920
frame (9:16 crop of the picture around its faces/subject, slow push-in + drift) – no more landscape window floating on a
dark panel. Headline, chips and key points sit on a bottom scrim over the picture; the bottom 270 px keep only the
\"Full news\" button + handle. A picture too narrow/low-res for a 9:16 crop falls back to the old window."""
import os, subprocess, time, math
import numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile

SW, SH = 1080, 1920

def pick(stories):
    idx = [0]
    for tag in ("SPORTS", "CINEMA", "TECH"):
        j = next((i for i, s in enumerate(stories) if s.get("tag") == tag and i not in idx), None)
        if j is not None: idx.append(j)
    for i in range(len(stories)):
        if len(idx) >= 4: break
        if i not in idx: idx.append(i)
    return idx[:4]

def _focus_x(im):
    """x (0..1) of the picture's subject: centre of detected faces, else the middle. Never raises."""
    try:
        import vertical as V, numpy as _np
        import cv2
        g = cv2.cvtColor(_np.array(im.resize((640, int(640 * im.height / im.width)))), cv2.COLOR_RGB2GRAY)
        fs = V.detect_faces(g)
        if len(fs):
            a = sum(w * h for x, y, w, h in fs); cx = sum((x + w / 2) * w * h for x, y, w, h in fs) / a
            return max(0.0, min(1.0, cx / g.shape[1]))
    except Exception:
        pass
    return None   # no face found: full_bleed shows a wide picture whole instead of centre-cropping it (28 Dec 2026)

def full_bleed(im, fx, u, sw=SW, sh=SH):
    """9:16 window of the picture filling the whole Short: push-in (u 0..1) + a small drift around the subject."""
    iw, ih = im.size; ar = sw / sh
    if fx is None and iw / ih >= 1.5:
        # Vijay, 28 Dec 2026 20:14: a centre crop of a wide picture with no face lost the subject (empty wall / cropped headline text).
        # Show the whole picture over a blurred fill of itself, no zoom, so everything in the shot stays visible.
        fg = im.resize((sw, int(ih * sw / iw)), Image.LANCZOS)
        bg = im.resize((sw // 8, sh // 8), Image.BILINEAR).resize((sw, sh), Image.BILINEAR)
        bg = Image.eval(bg, lambda v: int(v * 0.55)); bg.paste(fg, (0, (sh - fg.height) // 2 - 120))
        return bg
    if fx is None: fx = 0.5
    cw, ch = (int(ih * ar), ih) if iw / ih >= ar else (iw, int(iw / ar))
    z = 1 - 0.10 * u; cw, ch = int(cw * z), int(ch * z)
    cx = fx * iw + (u - 0.5) * 0.05 * iw
    x0 = int(max(0, min(iw - cw, cx - cw / 2))); y0 = int(max(0, min(ih - ch, (ih - ch) * 0.35)))
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((sw, sh), Image.BILINEAR)

def make_short(cfg, voices, here, work, header="Top Stories Today", out_name=None):
    import make_bulletin as mb, brand
    FPS, SR = mb.FPS, mb.SR
    stories = cfg["stories"]; sel = pick(stories)
    A = lambda n: mb.load(os.path.join(here, os.environ.get("VN_MUSIC", "audio2"), n))
    sting, bed, intro_m = A("sting.wav"), A("bed.wav"), A("intro.wav")
    sig = os.path.join(here, "audio2", "signature.wav")
    # timeline
    OPEN, HOLD, END = 2.2, 2.4, 2.6
    CR = 7.5 if os.path.exists(os.path.join(here, "audio2", "signature.wav")) else 0.0
    credit = mb.build_credit() if CR else None
    segs, t = [], OPEN
    for i in sel:
        ln = len(voices[f"h{i}"]) / SR + HOLD
        segs.append((i, t, ln)); t += ln
    total = t + END + CR
    mix = np.zeros((int(total * SR) + SR, 2), np.float32)
    def put(sig_, at, g):
        a = int(at * SR); b = min(len(mix), a + len(sig_)); mix[a:b] += sig_[:b - a] * g
    put(intro_m[: int(2.6 * SR)], 0, 0.7)
    n = len(mix); put(np.tile(bed, (n // len(bed) + 1, 1))[:n], 0, 0.18)
    for i, st, ln in segs:
        put(sting, st - 0.55, 0.6); put(voices[f"h{i}"], st + 0.35, 1.05)
    if CR:   # gold "A VIJAY MELPAL PRODUCTION" with the brand signature + bed, slightly higher (Vijay, 29 Nov 07:59)
        sg = mb.load(sig); put(sg, t + END, mb.CREDIT_SIG_GAIN)
        # the Short's bed (0.18) already runs under the card – lift it to the card's bed level
        put(np.tile(bed, (len(sg) // len(bed) + 1, 1))[:len(sg)], t + END, max(0.0, mb.CREDIT_BED_GAIN - 0.18))
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    wav = os.path.join(work, "short_mix.wav"); wavfile.write(wav, SR, (mix * 32767).astype(np.int16))

    # static layers
    g = np.linspace(0, 1, SH)[:, None]
    top, bot = np.array([10, 20, 52]), np.array([30, 8, 22])
    bgarr = (top + (bot - top) * g)[:, None, :].repeat(SW, 1).astype(np.uint8)
    BG = Image.fromarray(bgarr, "RGB").convert("RGBA"); d = ImageDraw.Draw(BG)
    ov = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for k in range(-SH, SW, 90): od.line((k, 0, k + SH, SH), fill=(255, 255, 255, 9), width=18)
    BG.alpha_composite(ov); d = ImageDraw.Draw(BG)
    lg = brand.bug(96); BG.alpha_composite(lg, (60, 110))   # VNN: one corner bug (VNN + ENGLISH), no second logo
    mb.draw_text(d, 60, 300, header, 58, fill=mb.GOLD)
    d.rounded_rectangle((60, 1660, 1020, 1770), 55, fill=mb.RED)
    mb.draw_text(d, 540, 1735, "Full news 24x7 on our LIVE stream", 48, anchor="m")
    d.text((540, 1830), "@VijayNewsEnglish", font=mb.font("latr", 40), fill=mb.GREY, anchor="ms")
    mb.draw_text(d, 540, 1885, "Fully AI-produced news • AI voice • Representative visuals", 28, fill=mb.GREY, anchor="m", bold=False)

    pics, focus = {}, {}
    for i in sel:
        p = stories[i].get("broll_still") or stories[i].get("broll")
        if p and os.path.exists(p) and not p.lower().endswith((".mp4", ".mov", ".webm")):
            im = Image.open(p).convert("RGB")
            if im.width > 2200: im = im.resize((2200, int(im.height * 2200 / im.width)), Image.LANCZOS)
            pics[i] = im; focus[i] = _focus_x(im)
    # full-bleed layers: bottom scrim for the text, plus the fixed furniture (logo, button, handle) drawn over the picture
    sc_a = np.clip((np.linspace(0, 1, SH) - 0.36) / 0.27, 0, 1) ** 1.2 * 235 + np.clip((0.14 - np.linspace(0, 1, SH)) / 0.14, 0, 1) * 120
    SCRIM = Image.fromarray(np.dstack([np.zeros((SH, SW, 3), np.uint8), sc_a[:, None].repeat(SW, 1).astype(np.uint8)]), "RGBA")
    FG = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); fd = ImageDraw.Draw(FG)
    FG.alpha_composite(lg, (60, 110))
    fd.rounded_rectangle((60, 1660, 1020, 1770), 55, fill=mb.RED)
    mb.draw_text(fd, 540, 1735, "Full news 24x7 on our LIVE stream", 48, anchor="m")
    fd.text((540, 1830), "@VijayNewsEnglish", font=mb.font("latr", 40), fill=mb.GREY, anchor="ms")
    mb.draw_text(fd, 540, 1885, "Fully AI-produced news • AI voice • Representative visuals", 28, fill=mb.GREY, anchor="m", bold=False)
    mask = Image.new("L", (960, 600), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, 959, 599), 34, fill=255)

    out_dir = os.path.join(here, "shorts"); os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, out_name or time.strftime("short_%Y%m%d_%H%M.mp4"))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{SW}x{SH}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "27", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out + ".part.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        tt = fi / FPS; fr = BG.copy(); d = ImageDraw.Draw(fr)
        cur = next(((i, st, ln) for i, st, ln in segs if st <= tt < st + ln), None)
        if tt < OPEN:   # opening title
            a = mb.ease(tt / 0.5)
            mb.draw_text(d, 540, 900, "English News LIVE", int(96 * (0.8 + 0.2 * a)), anchor="m")
            mb.draw_text(d, 540, 1010, stories[sel[0]].get("section", "") if len(sel) == 1 else "India • World • Sports • Tech", 44, fill=mb.GOLD, anchor="m")
        elif cur:
            i, st, ln = cur; lt = tt - st; s = stories[i]; a = mb.ease(lt / 0.4); x = int((1 - a) * 200)
            if i in pics:
                u = min(1, lt / ln)
                fr = full_bleed(pics[i], focus.get(i, 0.5), u).convert("RGBA")      # the picture fills the whole vertical frame
                fr.alpha_composite(SCRIM); fr.alpha_composite(FG); d = ImageDraw.Draw(fr)
                d.rounded_rectangle((60 + x, 262, 310 + x, 302), 10, fill=(0, 0, 0, 170))
                mb.draw_text(d, 185 + x, 292, "Representative visual", 24, anchor="m", bold=False)
            else:
                ov2 = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(ov2).rounded_rectangle((60 + x, 380, 1020 + x, 980), 34, fill=(255, 255, 255, 18))
                fr.alpha_composite(ov2); d = ImageDraw.Draw(fr)
                if s.get("data_card"): d.text((540 + x, 760), s.get("stat", ""), font=mb.font("beb", 260), fill=mb.GOLD, anchor="ms")   # data stories only (Vijay 7 Dec)
            tw = mb.text_w(s["tag"], 40) + 50
            d.rounded_rectangle((60 + x, 1030, 60 + x + tw, 1100), 14, fill=mb.RED); mb.draw_text(d, 85 + x, 1080, s["tag"], 40)
            mb.draw_text(d, 90 + x + tw, 1080, "• " + s.get("place", ""), 38, fill=mb.GOLD)
            for j, l in enumerate(mb.wrap(s["headline"], 74, 960)[:3]): mb.draw_text(d, 60 + x, 1210 + j * 100, l, 74)
            hl_n = len(mb.wrap(s["headline"], 74, 960)[:3])
            if len(sel) == 1 and s.get("facts") and s.get("data_card"):   # one-story Short: the story's key points, one after another
                fs = s["facts"]; fk = min(len(fs) - 1, int(lt / max(0.1, ln / len(fs)))); fa = mb.ease((lt - fk * ln / len(fs)) / 0.4)
                y0 = 1210 + hl_n * 100 + 20
                lines = mb.wrap(fs[fk], 46, 900)[:2]
                ovl = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); od2 = ImageDraw.Draw(ovl)
                od2.rounded_rectangle((60, y0, 1020, y0 + 40 + 62 * len(lines)), 20, fill=(255, 255, 255, int(30 * fa)))
                od2.rectangle((60, y0, 68, y0 + 40 + 62 * len(lines)), fill=mb.GOLD + (int(255 * fa),))
                for j, l in enumerate(lines): mb.draw_text(od2, 95, y0 + 70 + j * 62, l, 46, fill=(255, 255, 255, int(255 * fa)))
                fr.alpha_composite(ovl); d = ImageDraw.Draw(fr)
            elif i in pics and s.get("stat") and s.get("data_card"):
                d.text((60 + x, 1590), s["stat"], font=mb.font("beb", 110), fill=mb.GOLD, anchor="ls")
                sw_ = mb.font("beb", 110).getlength(s["stat"])
                for j, l in enumerate(mb.wrap(s.get("stat_label", ""), 34, 900 - sw_)[:2]): mb.draw_text(d, 90 + x + sw_, 1545 + j * 42, l, 34, fill=mb.GREY)
            k = sel.index(i)
            for j in (range(len(sel)) if len(sel) > 1 else []): d.ellipse((480 + j * 40, 1615, 496 + j * 40, 1631), fill=(mb.GOLD if j == k else (90, 100, 130)))
        elif CR and tt >= t + END:   # gold production card (16:9) centred on black
            cf = credit(tt - t - END, CR).convert("RGB").resize((SW, int(SW * 1080 / 1920)), Image.LANCZOS)
            fr = Image.new("RGBA", (SW, SH), (6, 4, 2, 255)); fr.paste(cf, (0, (SH - cf.height) // 2))
            d = ImageDraw.Draw(fr)
            _bg = brand.bug(80); fr.alpha_composite(_bg, (540 - _bg.width // 2, 500))   # VNN: the logo, never plain text
            mb.draw_text(d, 540, 1420, "India's 100% AI news channel", 52, fill=(235, 225, 200), anchor="m")
        else:   # end card
            lt = tt - t; a = mb.ease(lt / 0.5)
            big = brand.mark(300); fr.alpha_composite(big, (390, 640))
            mb.draw_text(d, 540, 1080, "English News  •  LIVE 24x7", 72, fill=(255, 255, 255, int(255 * a)), anchor="m")
            mb.draw_text(d, 540, 1180, "India & the World  •  Accurate. Verified. Fast.", 40, fill=mb.GOLD, anchor="m")
            if False and brand.rebrand_note_active():   # Vijay, 3 Dec 09:16: no "Vijay News is now VNN" on Shorts/reels/social posts
                _rn = brand.logo_text(brand.REBRAND_NOTE, 40); _rn.putalpha(_rn.getchannel('A').point(lambda v: int(v * a))); fr.alpha_composite(_rn, (540 - _rn.width // 2, 1245))   # VNN, first 4 weeks
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    os.replace(out + ".part.mp4", out)
    # STRICT picture gate (Vijay, 28 Dec 2026): a Short whose picture has no visible subject is NOT published (renamed .QCFAIL)
    try:
        import sys as _s; _s.path.insert(0, os.path.join(here, "..", "common")); import short_qc
        _ok, _rep = short_qc.check(out); print("short_qc", os.path.basename(out), _rep)
        if not _ok: os.replace(out, out + ".QCFAIL"); print("SHORT QC FAIL - not published:", out)
    except Exception as _e:
        print("short_qc could not run:", _e)
    return out
