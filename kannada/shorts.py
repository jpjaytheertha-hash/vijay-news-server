"""Vijay News – vertical YouTube Short (1080x1920, ~30 s) from a rendered bulletin.
Called at the end of make_bulletin.main(); re-uses the bulletin's voice clips and AI pictures.
Picks the top state story + the sports, cinema and first tech story. Output: shorts/short_<timestamp>.mp4"""
import os, subprocess, time, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.io import wavfile

SW, SH = 1080, 1920

# Vijay, 27 Nov: "such news like asha karyakartheyara strike, alok kumar IPS singing to be made as youtube shorts too"
# -> every bulletin also makes a Short of its people-centred story (workers'/women's/farmers' struggles, inspiring
# human moments), and stories that already have their own special Short (specials/<id>.json) are not repeated.
PEOPLE_WORDS = ("ಆಶಾ", "ಕಾರ್ಯಕರ್ತೆ", "ಅಂಗನವಾಡಿ", "ಮಹಿಳೆ", "ಮಹಿಳಾ", "ಹೋರಾಟ", "ಧರಣಿ", "ಮುಷ್ಕರ", "ಪ್ರತಿಭಟನೆ", "ರೈತ",
                "ಕಾರ್ಮಿಕ", "ನೌಕರ", "ಶಿಕ್ಷಕ", "ವಿದ್ಯಾರ್ಥಿ", "ಸ್ಫೂರ್ತಿ", "ಮಾನವೀಯ", "ಹಾಡು", "ಸಾಧನೆ", "ಹೆಮ್ಮೆ")


def _special_headlines():
    import glob, json
    out = set()
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "specials", "*.json")):
        if f.endswith("live.json"): continue
        try: out.add(json.load(open(f)).get("story", {}).get("headline", "").strip())
        except Exception: pass
    return out


def pick(stories):
    skip = _special_headlines()
    ok = [i for i, s in enumerate(stories) if not s.get("special_clip") and s.get("headline", "").strip() not in skip]
    if not ok: return []
    idx = [ok[0]]
    for tag in ("ಕ್ರೀಡೆ", "ಸಿನಿಮಾ", "ಟೆಕ್"):
        j = next((i for i in ok if stories[i].get("tag") == tag and i not in idx), None)
        if j is not None: idx.append(j)
    for i in ok:
        if len(idx) >= 4: break
        if i not in idx: idx.append(i)
    idx = idx[:4]
    def people(s):
        t = s.get("headline", "") + " " + s.get("body", "")
        return sum(w in t for w in PEOPLE_WORDS)
    best = max((i for i in ok if i not in idx), key=lambda i: people(stories[i]), default=None)
    if best is not None and people(stories[best]) >= 2 and not any(people(stories[i]) >= 2 and stories[i].get("tag") in ("ರಾಜ್ಯ", "ರಾಷ್ಟ್ರೀಯ") for i in idx[:1]):
        idx.append(best)   # 5th Short: the people story
    return idx


def make_short(cfg, voices, here, work, header="ಇಂದಿನ ಪ್ರಮುಖ ಸುದ್ದಿಗಳು", out_name=None):
    import make_bulletin as mb, brand
    FPS, SR = mb.FPS, mb.SR
    stories = cfg["stories"]; sel = [0] if len(stories) == 1 else pick(stories)   # one-story Short: always that story
    A = lambda n: mb.load(os.path.join(here, os.environ.get("VN_MUSIC", "audio2"), n))
    sting, bed, intro_m = A("sting.wav"), A("bed.wav"), A("intro.wav")
    sig = os.path.join(here, "audio2", "signature.wav")
    # timeline
    OPEN, HOLD, END = 0.0, 2.4, 2.4   # 9:16 rule: no intro card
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
    n = len(mix); put(np.tile(bed, (n // len(bed) + 1, 1))[:n], 0, 0.18)
    for i, st, ln in segs:
        put(sting, max(0.0, st - 0.55), 0.6) if st > 0.5 else None; put(voices[f"h{i}"], st + 0.25, 1.05)
    if CR: put(mb.load(sig), t + END, 1.0)   # gold "A VIJAY MELPAL PRODUCTION" with the beats
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    wav = os.path.join(work, "short_mix.wav"); wavfile.write(wav, SR, (mix * 32767).astype(np.int16))

    # ---- Vijay, 5 + 7 Dec 2026: every 9:16 file is TRULY vertical (claude/vertical-video-rule.md) ----
    # Each picture FILLS 1080x1920 (cover crop on the face/subject, slow push-in) - never a 16:9 box, side bars or a
    # blurred copy behind a smaller one. Posters/press notes (textimg) are shown whole on a blurred fill with no overlay.
    # Our 16:9 number cards (vn_*) are not used; a story without a usable picture gets a native vertical number tile.
    # No title card at the start; text only in the lower third (x 60-900, y 1150-1650); production card recomposed vertically.
    from vertical_story import cover, _face_focus, _grad
    g = np.linspace(0, 1, SH)[:, None]
    top, bot = np.array([10, 20, 52]), np.array([30, 8, 22])
    BG = Image.fromarray((top + (bot - top) * g)[:, None, :].repeat(SW, 1).astype(np.uint8), "RGB").convert("RGBA")
    ov = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for k in range(-SH, SW, 90): od.line((k, 0, k + SH, SH), fill=(255, 255, 255, 9), width=18)
    BG.alpha_composite(ov)
    logo = brand.mark(120); wm = brand.wordmark(58, kn=False)
    top_g = _grad(SH, 160, 0, 0, 430); bot_g = _grad(SH, 0, 225, 980, 1480)
    black = Image.new("RGB", (SW, SH), (0, 0, 0))
    ZOOM = 0.10

    def _still(p):
        if p.lower().endswith((".mp4", ".mov", ".webm")):
            o = p.rsplit(".", 1)[0] + "_vstill.jpg"
            if not os.path.exists(o):
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2", "-i", p, "-frames:v", "1", "-q:v", "2", o])
            return o if os.path.exists(o) else None
        return p

    def story_pics(s):
        cand = []
        if s.get("_shots"):
            sp_, st_, _kd = s["_shots"]; cr_ = s.get("_shot_credits") or []
            cand = [(p_, f_, cr_[j] if j < len(cr_) else None) for j, (p_, f_) in enumerate(zip(sp_, st_))]
        elif s.get("_official"):
            cand = [(p_, j / len(s["_official"]), s.get("credit")) for j, p_ in enumerate(s["_official"])]
        elif s.get("broll_still") or s.get("broll"):
            cand = [(s.get("broll_still") or s["broll"], 0.0, s.get("credit"))]
        out_ = []
        for p_, f_, cr_ in cand:
            if not p_ or not os.path.exists(p_) or os.path.basename(p_).startswith("vn_"): continue   # 16:9 number cards
            q = _still(p_)
            if not q: continue
            try: im = Image.open(q).convert("RGB")
            except Exception: continue
            txt = os.path.basename(p_) in getattr(mb, "TEXTIMG", set())
            if txt:   # poster / press note: whole, on a blurred fill of itself, no overlay
                fg = im.copy(); sc = min(SW / fg.width, 1500 / fg.height); fg = fg.resize((int(fg.width * sc), int(fg.height * sc)), Image.LANCZOS)
                big = cover(im, SW // 8, SH // 8).filter(ImageFilter.GaussianBlur(3)).resize((SW, SH), Image.BILINEAR)
                big = Image.eval(big, lambda v: int(v * 0.55)); big.paste(fg, ((SW - fg.width) // 2, (SH - fg.height) // 2))
            else:
                _ff = _face_focus(im)
                # Vijay, 28 Dec 2026 20:14 (Hasina Reel: a centre crop of a wide two-speaker frame showed only flowers and flags):
                # a wide (>=1.5:1) frame with no clear face must NOT be centre-cropped to 9:16 - the subject falls outside the slice.
                # Show it whole on a blurred fill of itself (like a poster) so everyone in the shot stays visible.
                if _ff is None and im.width / im.height >= 1.5:
                    fg = im.copy(); sc = SW / fg.width; fg = fg.resize((SW, int(fg.height * sc)), Image.LANCZOS)
                    big = cover(im, SW // 8, SH // 8).filter(ImageFilter.GaussianBlur(3)).resize((SW, SH), Image.BILINEAR)
                    big = Image.eval(big, lambda v: int(v * 0.55)); big.paste(fg, (0, (SH - fg.height) // 2 - 120))
                    txt = True   # same no-zoom treatment as a poster
                else:
                    big = cover(im, int(SW * (1 + ZOOM)), int(SH * (1 + ZOOM)), _ff)
            out_.append(dict(f=f_ or 0.0, big=big, text=txt, credit=cr_))
        out_.sort(key=lambda x: x["f"])
        if out_: out_[0]["f"] = 0.0
        return out_[:6]

    pics = {i: story_pics(stories[i]) for i in sel}
    credit_v = None
    if CR:   # production card recomposed for 9:16: the card's content band, full width, on the same dark gold-dust ground
        def credit_v(lt, ln):
            cf = credit(lt, ln).convert("RGB")
            band = cf.resize((int(cf.width * 0.74), int(cf.height * 0.74)), Image.LANCZOS)
            x0 = (band.width - SW) // 2; band = band.crop((x0, 0, x0 + SW, band.height))
            fr_ = Image.new("RGB", (SW, SH), band.getpixel((2, 2)))
            m = Image.new("L", band.size, 255); md = ImageDraw.Draw(m)
            for k in range(120): md.line((0, k, SW, k), fill=int(255 * k / 120)); md.line((0, band.height - 1 - k, SW, band.height - 1 - k), fill=int(255 * k / 120))
            fr_.paste(band, (0, (SH - band.height) // 2), m)
            return fr_.convert("RGBA")

    out_dir = os.path.join(here, "shorts"); os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, out_name or time.strftime("short_%Y%m%d_%H%M.mp4"))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{SW}x{SH}", "-r", str(FPS),
                           "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out + ".part.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        tt = fi / FPS
        cur = next(((i, st, ln) for i, st, ln in segs if st <= tt < st + ln), None)
        if cur is None and tt < t:
            cur = segs[0] if tt < segs[0][1] else None
        if cur:
            i, st, ln = cur; lt = max(0.0, tt - st); s = stories[i]; u = min(1.0, lt / ln)
            pl = pics.get(i) or []
            if pl:
                k = max(j for j in range(len(pl)) if pl[j]["f"] <= u + 1e-6); pc = pl[k]
                nxt = pl[k + 1]["f"] if k + 1 < len(pl) else 1.0
                v = min(1.0, (u - pc["f"]) / max(0.05, nxt - pc["f"]))
                if pc["text"]:
                    fr = pc["big"].copy().convert("RGBA")
                else:
                    big = pc["big"]; z = 1 + ZOOM * (1 - v) if k % 2 == 0 else 1 + ZOOM * v   # push-in / pull-out
                    cw, ch = min(big.width, int(big.width / z)), min(big.height, int(big.height / z))
                    x0, y0 = (big.width - cw) // 2, (big.height - ch) // 2
                    fr = big.crop((x0, y0, x0 + cw, y0 + ch)).resize((SW, SH), Image.BILINEAR).convert("RGBA")
                    fr.paste(black, (0, 0), top_g); fr.paste(black, (0, 0), bot_g)
            else:
                fr = BG.copy(); pc = None
                ov2 = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); ImageDraw.Draw(ov2).rounded_rectangle((60, 420, 1020, 1060), 40, fill=(255, 255, 255, 18))
                fr.alpha_composite(ov2); d = ImageDraw.Draw(fr)
                d.text((540, 820), s.get("stat", ""), font=mb.font("beb", 300), fill=mb.GOLD, anchor="ms")
                for j, l in enumerate(mb.wrap(s.get("stat_label", ""), 44, 860)[:2]): mb.draw_text(d, 540, 920 + j * 58, l, 44, fill=(220, 225, 240), anchor="m")
            if pc is None or not pc["text"]:   # no overlay on pictures that carry their own text
                fr.alpha_composite(logo, (50, 70)); fr.alpha_composite(wm, (190, 92))
                d = ImageDraw.Draw(fr)
                if pc is not None and pc.get("credit"):
                    mb.draw_text(d, 60, 1140, pc["credit"][:60], 26, fill=(225, 225, 225), bold=False)
                tw = mb.text_w(s["tag"], 40) + 50
                d.rounded_rectangle((60, 1180, 60 + tw, 1250), 14, fill=mb.RED); mb.draw_text(d, 85, 1230, s["tag"], 40)
                mb.draw_text(d, 90 + tw, 1230, "• " + s.get("place", ""), 38, fill=mb.GOLD)
                hs = 72; hl = mb.wrap(s["headline"], hs, 840)
                for hs_ in (64, 58, 52):
                    if len(hl) <= 2: break
                    hs = hs_; hl = mb.wrap(s["headline"], hs, 840)
                hl = hl[:3]; lh = int(hs * 1.3)
                for j, l in enumerate(hl): mb.draw_text(d, 60, 1340 + j * lh, l, hs)
                y0 = 1340 + (len(hl) - 1) * lh + int(hs * 0.85)
                fs = s.get("facts") or []
                if len(sel) == 1 and fs and y0 + 120 < 1650:
                    fk = min(len(fs) - 1, int(lt / max(0.1, ln / len(fs))))
                    for fz in (42, 38, 34):
                        fl = int(fz * 1.35); lines = mb.wrap(fs[fk], fz, 800)[:2]; bh = 28 + fl * len(lines)
                        if y0 + bh <= 1650: break
                    if y0 + bh <= 1650:
                        d.rounded_rectangle((60, y0, 900, y0 + bh), 18, fill=(0, 0, 0, 130)); d.rectangle((60, y0, 68, y0 + bh), fill=mb.GOLD)
                        for j, l in enumerate(lines): mb.draw_text(d, 92, y0 + 22 + fz + j * fl - 10, l, fz)
                elif len(sel) > 1:
                    kk = sel.index(i)
                    for j in range(len(sel)): d.ellipse((480 + j * 40, 1620, 496 + j * 40, 1636), fill=(mb.GOLD if j == kk else (90, 100, 130)))
                mb.draw_text(d, 60, 1690, "@VNNKannada", 36, fill=mb.GOLD)
        elif CR and tt >= t + END:   # gold production card, recomposed natively for 9:16
            fr = credit_v(tt - t - END, CR); d = ImageDraw.Draw(fr)
            mb.draw_text(d, 540, 560, brand.NAME, 64, fill=mb.GOLD, anchor="m")
            mb.draw_text(d, 540, 1420, "ಕನ್ನಡದ 100% AI ನ್ಯೂಸ್ ಚಾನೆಲ್", 52, fill=(235, 225, 200), anchor="m")
        else:   # end card (native vertical)
            fr = BG.copy(); d = ImageDraw.Draw(fr)
            lt = tt - t; a = mb.ease(lt / 0.5)
            fr.alpha_composite(brand.mark(300), (390, 640))
            mb.draw_text(d, 540, 1080, "24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್", 72, fill=(255, 255, 255, int(255 * a)), anchor="m")
            mb.draw_text(d, 540, 1180, "@VNNKannada", 44, fill=mb.GOLD, anchor="m")
            if brand.rebrand_note_active(): mb.draw_text(d, 540, 1270, brand.REBRAND_NOTE, 40, fill=(255, 255, 255, int(220 * a)), anchor="m")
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
