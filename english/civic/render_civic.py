#!/usr/bin/env python3
"""Civic Sense promo – Vijay News English (Vijay, 29 Nov 06:16: "play civic sense promos after every news segment
gets over, once in 2 hours … at least 2 mins"). Vijay's own Bengaluru clips (src/) + Vijay News Graphics cards,
one caption at a time, the bulletin voice, channel music (audio2/), the official "A VIJAY MELPAL PRODUCTION" card.
Output = stream format for -c copy: 1920x1080 25 fps, H.264 High 4.0, GOP 50, AAC 44.1 kHz stereo.
usage: render_civic.py <voice_dir> <out.mp4>   (missing voice lines are recorded with tts.synth)"""
import json, os, subprocess, sys, math, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 25
BASE = os.path.dirname(os.path.abspath(__file__))
VOICE, OUT = sys.argv[1], sys.argv[2]
TMP = os.path.join(BASE, "tmp"); os.makedirs(TMP, exist_ok=True)
FONTS = os.path.join(os.path.dirname(BASE), "fonts")   # the channel's own fonts (english/fonts)
F_BOLD = os.path.join(FONTS, "inter-latin-800-normal.ttf")
F_SEMI = os.path.join(FONTS, "inter-latin-600-normal.ttf")
F_BLACK = os.path.join(FONTS, "inter-latin-800-normal.ttf")
def font(p, s): return ImageFont.truetype(p, s)
NAVY, GOLD, RED, WHITE, GREEN, BLUE = (10, 22, 48), (245, 190, 60), (220, 40, 40), (255, 255, 255), (40, 170, 90), (40, 120, 220)

EN = os.path.dirname(BASE)
sys.path.insert(0, EN)
os.makedirs(VOICE, exist_ok=True)
def record_voice():
    import tts
    for x in json.load(open(os.path.join(BASE, "script.json"))):
        w = os.path.join(VOICE, x["id"] + ".wav")
        if os.path.exists(w) and os.path.getsize(w) > 1000: continue
        text = tts.normalize(x["text"])
        try: eng = tts.synth(text, w, engine=os.environ.get("VN_TTS", "gemini"))
        except Exception as e:
            print("Google voice failed, Neerja:", str(e)[:120]); eng = tts.synth(text, w, engine="edge")
        print("voice", x["id"], eng, flush=True)
if not os.environ.get("CIV_NO_TTS"): record_voice()
import brand as BR, make_bulletin as MB   # the channel's own logo + bulletin helpers (Vijay, 29 Nov 21:54: "use channel logo")
LOGO_S, WM_BUG = BR.bug(62), Image.new("RGBA", (1, 1), (0, 0, 0, 0))   # VNN rebrand: the bulletin's single VNN ENGLISH corner bug         # exactly the bulletin's corner logo (make_bulletin: LOGO_S @ (60,40), WM_BUG @ (166,50))
script = {x["id"]: x["text"] for x in json.load(open(os.path.join(BASE, "script.json")))}

# ---- shot plan: one shot per sentence --------------------------------------
# kind: clip (src, start) | card (icon, headline, sub) | title | end
PLAN = [
 ("s01", "title", {}),
 ("s02", "clip", {"src": "c3", "ss": 0, "label": "Road side parking • Bengaluru"}),
 ("s03", "clip", {"src": "c6", "ss": 0, "label": "Narrowed road • Bengaluru"}),
 ("s04", "clip", {"src": "c2", "ss": 0, "then": ("c3", 9), "label": "Bikes on the footpath • Bengaluru"}),
 ("s05", "clip", {"src": "c7", "ss": 0, "label": "Bengaluru"}),
 ("s06", "clip", {"src": "c1", "ss": 0, "then": ("c6", 5), "label": "Bengaluru"}),
 # Vijay, 29 Nov 22:08: "add AI video for walking on footpath, spitting in public, rushing people, in Indian context"
 # – Canva AI clips (src/ai_*.mp4, fetched by english-civic-fetch.yml), labelled as AI per rule 2b/2a.7
 ("s07", "clip", {"src": "ai_footpath", "ss": 0, "label": "AI illustrative visual"}),
 ("s08", "clip", {"src": "ai_spit", "ss": 0.8, "label": "AI illustrative visual"}),
 ("s09", "card", {"icon": "bins", "head": "DO NOT LITTER", "sub": "Use the dustbin • Give wet and dry waste separately", "bg": ("c3", 14)}),
 ("s10", "clip", {"src": "ai_rush", "ss": 0, "label": "AI illustrative visual"}),
 ("s11", "card", {"icon": "seat", "head": "LET THEM GET DOWN FIRST", "sub": "Offer your seat to those who need it more", "bg": ("c6", 2)}),
 ("s12", "card", {"icon": "plane", "head": "NO RUSH ON FLIGHTS", "sub": "Every passenger has a seat • Wait for your row", "bg": ("c7", 2)}),
 ("s13", "quote", {"head": "Your degree does not show your education.", "head2": "Your behaviour in public does."}),
 ("s14", "clip", {"src": "c1", "ss": 0.2, "then": ("c7", 4), "label": "Bengaluru"}),
 ("s14b", "card", {"icon": "flag", "head": "KNOW YOUR RESPONSIBILITY", "sub": "Act like a civilised citizen • Save our country's reputation", "bg": ("c1", 3)}),
 ("s15", "clip", {"src": "c5", "ss": 0, "then": ("c4", 0), "label": "Police stations • Banashankari, Bengaluru"}),
 ("s16", "check", {}),
 ("s17", "clip", {"src": "c3", "ss": 15, "label": "Bengaluru"}),
 ("s18", "end", {}),
]

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2500:]); raise SystemExit(1)

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())

def vfile(sid):
    for ext in ("wav", "mp3"):
        p = os.path.join(VOICE, f"{sid}.{ext}")
        if os.path.exists(p): return p
    raise SystemExit("missing voice " + sid)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def brand(im):
    # the channel's corner logo, same size and place as in the bulletin; top-right stays clear
    im.alpha_composite(LOGO_S, (60, 40)); im.alpha_composite(WM_BUG, (166, 50))

def label_chip(d, text):
    f = font(F_SEMI, 26); w = d.textlength(text, font=f)
    d.rounded_rectangle((60, 150, 60 + w + 40, 196), 10, fill=(0, 0, 0, 150))
    d.text((80, 156), text, font=f, fill=WHITE)

def caption_chunks(text):
    # split into sentences, then pair so each caption fits in 2 lines
    import re
    sents = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
    d = ImageDraw.Draw(Image.new("RGB", (10, 10))); f = font(F_SEMI, 52)
    chunks, cur = [], ""
    for s in sents:
        t = (cur + " " + s).strip()
        if len(wrap(d, t, f, 1640)) <= 2: cur = t
        else:
            if cur: chunks.append(cur)
            cur = s
    if cur: chunks.append(cur)
    out = []
    for c in chunks:  # a single over-long sentence → split at commas
        if len(wrap(d, c, f, 1640)) > 2:
            parts, cur = [p.strip() for p in c.split(",")], ""
            for i, p in enumerate(parts):
                p2 = p + ("," if i < len(parts) - 1 else "")
                t = (cur + " " + p2).strip()
                if len(wrap(d, t, f, 1640)) <= 2: cur = t
                else: out.append(cur); cur = p2
            out.append(cur)
        else: out.append(c)
    return out

def caption_png(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(F_SEMI, 52); lines = wrap(d, text, f, 1640)
    h = 28 + 66 * len(lines)
    d.rectangle((0, H - h - 40, W, H - 40), fill=(5, 10, 25, 190))
    d.rectangle((0, H - h - 40, 12, H - 40), fill=GOLD)
    for i, l in enumerate(lines):
        d.text((W // 2, H - h - 40 + 14 + 66 * i), l, font=f, fill=WHITE, anchor="ma")
    im.save(path)

# ---- simple pictograms (Vijay News Graphics) --------------------------------
def person(d, x, y, s, col, walking=False):
    d.ellipse((x - 0.22*s, y, x + 0.22*s, y + 0.44*s), fill=col)
    lw = int(0.16*s)
    d.line((x, y + 0.5*s, x, y + 1.25*s), fill=col, width=lw)
    if walking:
        d.line((x, y + 0.7*s, x + 0.4*s, y + 1.0*s), fill=col, width=lw)
        d.line((x, y + 0.7*s, x - 0.35*s, y + 1.05*s), fill=col, width=lw)
        d.line((x, y + 1.2*s, x + 0.4*s, y + 1.95*s), fill=col, width=lw)
        d.line((x, y + 1.2*s, x - 0.35*s, y + 1.95*s), fill=col, width=lw)
    else:
        d.line((x, y + 0.65*s, x + 0.35*s, y + 1.2*s), fill=col, width=lw)
        d.line((x, y + 0.65*s, x - 0.35*s, y + 1.2*s), fill=col, width=lw)
        d.line((x, y + 1.2*s, x + 0.22*s, y + 1.95*s), fill=col, width=lw)
        d.line((x, y + 1.2*s, x - 0.22*s, y + 1.95*s), fill=col, width=lw)

def icon(d, kind, cx, cy):
    if kind == "walk":
        d.rectangle((cx - 300, cy + 150, cx + 300, cy + 190), fill=(200, 200, 200))
        for i in range(-3, 4):
            d.rectangle((cx + i*80 - 25, cy + 210, cx + i*80 + 25, cy + 250), fill=WHITE)  # zebra
        person(d, cx - 90, cy - 170, 160, GREEN, True); person(d, cx + 120, cy - 120, 130, GREEN, True)
    elif kind == "nospit":
        d.ellipse((cx - 70, cy - 150, cx + 70, cy - 10), fill=(230, 230, 230))
        d.polygon([(cx + 40, cy - 70), (cx + 140, cy - 40), (cx + 40, cy - 30)], fill=(230, 230, 230))
        for i, (dx, dy) in enumerate([(160, -10), (190, 40), (150, 80)]):
            d.ellipse((cx + dx - 18, cy + dy - 18, cx + dx + 18, cy + dy + 18), fill=(120, 190, 240))
        d.ellipse((cx - 230, cy - 230, cx + 230, cy + 230), outline=RED, width=40)
        d.line((cx - 160, cy - 160, cx + 160, cy + 160), fill=RED, width=40)
    elif kind == "bins":
        for dx, col, t in ((-150, GREEN, "WET"), (150, BLUE, "DRY")):
            d.rectangle((cx + dx - 100, cy - 110, cx + dx + 100, cy + 200), fill=col)
            d.rectangle((cx + dx - 120, cy - 150, cx + dx + 120, cy - 110), fill=col)
            d.rectangle((cx + dx - 30, cy - 175, cx + dx + 30, cy - 150), fill=col)
            for k in (-50, 0, 50):
                d.line((cx + dx + k, cy - 80, cx + dx + k, cy + 170), fill=(255, 255, 255, 120), width=10)
            d.text((cx + dx, cy + 220), t, font=font(F_BOLD, 48), fill=WHITE, anchor="ma")
    elif kind == "queue":
        for i in range(5):
            person(d, cx - 330 + i * 125, cy - 150, 140, WHITE if i else GOLD)
        d.line((cx - 400, cy + 160, cx + 230, cy + 160), fill=GOLD, width=10)
    elif kind == "seat":
        d.rectangle((cx + 60, cy - 60, cx + 260, cy + 10), fill=BLUE)
        d.rectangle((cx + 200, cy - 220, cx + 260, cy + 10), fill=BLUE)
        d.rectangle((cx + 80, cy + 10, cx + 110, cy + 150), fill=BLUE); d.rectangle((cx + 210, cy + 10, cx + 240, cy + 150), fill=BLUE)
        person(d, cx - 200, cy - 200, 170, WHITE)
        d.line((cx - 120, cy - 60, cx + 30, cy - 90), fill=GOLD, width=18)  # offering arm/arrow
        d.polygon([(cx + 40, cy - 92), (cx + 5, cy - 120), (cx + 15, cy - 60)], fill=GOLD)
    elif kind == "flag":   # Indian tricolour (Vijay, 29 Nov 18:25: "know your responsibility, act like a civilised citizen")
        x0, y0, w, h = cx - 270, cy - 180, 540, 360
        d.rectangle((x0, y0, x0 + w, y0 + h // 3), fill=(255, 153, 51))
        d.rectangle((x0, y0 + h // 3, x0 + w, y0 + 2 * h // 3), fill=WHITE)
        d.rectangle((x0, y0 + 2 * h // 3, x0 + w, y0 + h), fill=(19, 136, 8))
        r0 = h // 6 - 8; d.ellipse((cx - r0, cy - r0, cx + r0, cy + r0), outline=(0, 0, 128), width=6)
        for k in range(24):
            ang = 2 * math.pi * k / 24; d.line((cx, cy, cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)), fill=(0, 0, 128), width=2)
    elif kind == "plane":
        d.polygon([(cx - 320, cy - 20), (cx + 260, cy - 30), (cx + 330, cy), (cx + 260, cy + 30), (cx - 320, cy + 20)], fill=WHITE)
        d.polygon([(cx - 20, cy - 25), (cx + 80, cy - 25), (cx - 120, cy - 240), (cx - 180, cy - 240)], fill=WHITE)
        d.polygon([(cx - 20, cy + 25), (cx + 80, cy + 25), (cx - 120, cy + 240), (cx - 180, cy + 240)], fill=WHITE)
        d.polygon([(cx - 300, cy - 15), (cx - 240, cy - 15), (cx - 300, cy - 120), (cx - 340, cy - 120)], fill=WHITE)

def card_png(kind, a, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if kind not in ("end", "title"): brand(im)
    if kind == "card":
        d.rounded_rectangle((120, 230, 1800, 830), 36, fill=(10, 22, 48, 225))
        icon(d, a["icon"], 520, 500)
        lines = wrap(d, a["head"], font(F_BLACK, 96), 900)
        for i, l in enumerate(lines):
            d.text((900, 330 + i * 110), l, font=font(F_BLACK, 96), fill=GOLD)
        sub = wrap(d, a["sub"], font(F_SEMI, 44), 860)
        y0 = 340 + len(lines) * 110 + 20
        for i, l in enumerate(sub):
            d.text((900, y0 + i * 58), l, font=font(F_SEMI, 44), fill=WHITE)
        _g = BR.logo_text("VNN Graphics", 22, fill=(200, 200, 200, 255), weight=600); im.alpha_composite(_g, (1780 - _g.width, 800 - _g.height))
    elif kind == "quote":
        d.rounded_rectangle((160, 260, 1760, 800), 36, fill=(10, 22, 48, 230))
        d.text((240, 250), "“", font=font(F_BLACK, 260), fill=GOLD)
        for i, l in enumerate(wrap(d, a["head"], font(F_BLACK, 80), 1300)):
            d.text((W // 2, 400 + i * 96), l, font=font(F_BLACK, 80), fill=WHITE, anchor="ma")
        for i, l in enumerate(wrap(d, a["head2"], font(F_BLACK, 80), 1300)):
            d.text((W // 2, 600 + i * 96), l, font=font(F_BLACK, 80), fill=GOLD, anchor="ma")
    elif kind == "check":
        d.rounded_rectangle((260, 200, 1660, 860), 36, fill=(10, 22, 48, 230))
        d.text((W // 2, 230), "EVERY DAY, EVERY ONE OF US", font=font(F_BOLD, 54), fill=GOLD, anchor="ma")
        items = ["Park right", "Walk on the footpath", "Do not spit", "Do not litter", "Wait for your turn"]
        for i, t in enumerate(items):
            y = 330 + i * 100
            d.rounded_rectangle((520, y, 580, y + 60), 10, fill=GREEN)
            d.line((534, y + 30, 548, y + 46, 568, y + 14), fill=WHITE, width=9, joint="curve")
            d.text((620, y - 4), t, font=font(F_BOLD, 58), fill=WHITE)
    elif kind == "title":
        d.rectangle((0, 0, W, H), fill=(5, 12, 30, 150))
        lk = BR.lockup(150); im.alpha_composite(lk, (W // 2 - lk.width // 2, 170))
        d.text((W // 2, 400), "CIVIC SENSE", font=font(F_BLACK, 170), fill=GOLD, anchor="ma")
        d.line((660, 610, 1260, 610), fill=GOLD, width=4)
        d.text((W // 2, 640), "A small message for every one of us", font=font(F_SEMI, 48), fill=WHITE, anchor="ma")
    elif kind == "end":   # built like the bulletin's closing card (same background, mark, wordmark, LIVE 24x7 pill)
        im.paste(MB.make_bg().crop((0, 0, W, H)).convert("RGBA"), (0, 0))
        im.alpha_composite(BR.mark(400).resize((260, 260), Image.LANCZOS), (W // 2 - 130, 200))
        wm = BR.wordmark(84); im.alpha_composite(wm, (W // 2 - wm.width // 2, 490))
        d = ImageDraw.Draw(im)
        MB.draw_text(d, W // 2, 735, "For a better India", 52, fill=MB.GOLD, anchor="m")
        bw = MB.text_w("LIVE 24x7", 44) + 160; bx0 = W // 2 - bw / 2
        MB.rrect(d, (bx0, 785, bx0 + bw, 877), 46, MB.RED)
        MB.draw_text(d, W // 2 + 20, 847, "LIVE 24x7", 44, anchor="m")
        dx = W // 2 + 20 - MB.text_w("LIVE 24x7", 44) // 2 - 34; d.ellipse((dx - 10, 821, dx + 10, 841), fill=WHITE)
    im.save(path)

def bg_video(src, ss, length, out, blur=False, then=None):
    """Footage scaled to 1080p with a slow push-in; blurred+darkened for cards."""
    srcs = [(src, ss)] + ([then] if then else [])
    parts = []
    each = length / len(srcs)
    for i, (s, st) in enumerate(srcs):
        p = os.path.join(BASE, "src", s + ".mp4"); L = dur(p)
        st = min(st, max(0, L - each - 0.1))
        slow = ""
        if s.startswith("ai_") and L - st < each:      # AI clips are 8 s: slow down (max 1.5x) rather than loop visibly
            k = min(1.5, each / max(0.5, L - st)); slow = f"setpts={k:.4f}*PTS,"
        vf = f"{slow}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},zoompan=z='min(1+0.0008*on,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}"
        if blur: vf += ",gblur=sigma=22,eq=brightness=-0.18:saturation=0.8"
        loop = ["-stream_loop", "-1"] if L < st + each else []
        o = f"{out}.p{i}.mp4"
        run(["ffmpeg", "-y", "-v", "error", *loop, "-ss", str(st), "-i", p, "-t", f"{each:.3f}", "-an", "-vf", vf + ",setsar=1,format=yuv420p",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", o])
        parts.append(o)
    if len(parts) == 1: os.replace(parts[0], out)
    else:
        lst = out + ".txt"; open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])

GAP = 0.55
segs, t_total, starts = [], 0.0, {}
for sid, kind, a in PLAN:
    vd = dur(vfile(sid))
    lead = 1.2 if kind == "title" else 0.25
    tail = 1.6 if kind == "end" else GAP
    L = lead + vd + tail
    starts[sid] = t_total
    bg = os.path.join(TMP, f"{sid}_bg.mp4")
    seg = os.path.join(TMP, f"{sid}.mp4"); sa = os.path.join(TMP, f"{sid}.wav")
    key = f"{vfile(sid)}|{os.path.getsize(vfile(sid))}|{kind}|{json.dumps(a)}|{script[sid]}"
    kf = seg + ".key"
    if os.path.exists(seg) and os.path.exists(sa) and os.path.exists(kf) and open(kf).read() == key:
        segs.append((seg, sa)); t_total += L; print(sid, "cached"); continue
    if kind == "clip": bg_video(a["src"], a["ss"], L, bg, then=a.get("then"))
    elif kind == "card": bg_video(a["bg"][0], a["bg"][1], L, bg, blur=True)
    elif kind in ("quote", "check"): bg_video("c7", 1, L, bg, blur=True)
    elif kind == "title": bg_video("c1", 0, L, bg, blur=True)
    else:
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}", "-t", f"{L:.3f}",
             "-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", bg])
    ov = os.path.join(TMP, f"{sid}_ov.png")
    if kind == "clip":
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); brand(im); label_chip(d, a["label"]); im.save(ov)
    else: card_png(kind, a, ov)
    # captions timed to the voice by character share
    chunks = caption_chunks(script[sid]) if kind not in ("title", "end") else []
    tot = sum(len(c) for c in chunks) or 1
    inputs = ["-i", bg, "-loop", "1", "-i", ov]; fc = "[0][1]overlay=0:0:shortest=1[v0]"; t = lead
    for j, c in enumerate(chunks):
        cp = os.path.join(TMP, f"{sid}_c{j}.png"); caption_png(c, cp); inputs += ["-loop", "1", "-i", cp]
        dt = vd * len(c) / tot; t1 = t + dt + (tail if j == len(chunks) - 1 else 0)
        fc += f";[v{j}][{j+2}]overlay=0:0:enable='between(t,{t:.2f},{t1:.2f})':shortest=1[v{j+1}]"; t = t + dt
    last = f"v{len(chunks)}"
    fade = f";[{last}]fade=t=in:st=0:d=0.3,fade=t=out:st={L-0.3:.2f}:d=0.3[vo]" if kind != "title" else f";[{last}]fade=t=out:st={L-0.3:.2f}:d=0.3[vo]"
    seg = os.path.join(TMP, f"{sid}.mp4")
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc + fade, "-map", "[vo]", "-t", f"{L:.3f}", "-r", str(FPS),
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", seg])
    # voice for this segment, padded to L
    sa = os.path.join(TMP, f"{sid}.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", vfile(sid), "-af", f"aresample=48000,adelay={int(lead*1000)}:all=1,apad=whole_dur={L:.3f}",
         "-ac", "2", "-ar", "48000", "-t", f"{L:.3f}", sa])
    open(kf, "w").write(key)
    segs.append((seg, sa)); t_total += L
    print(sid, kind, round(L, 2))

lst = os.path.join(TMP, "v.txt"); open(lst, "w").write("".join(f"file '{s}'\n" for s, _ in segs))
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(TMP, "video.mp4")])
la = os.path.join(TMP, "a.txt"); open(la, "w").write("".join(f"file '{a}'\n" for _, a in segs))
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", la, "-c", "pcm_s16le", os.path.join(TMP, "voice.wav")])

# channel music (rule 2c, brand BGM): bed 0.22 throughout, intro 0.55 at the start, outro 0.8 ending where the
# gold card starts, voice x1.3, -14 LUFS; then the official gold "A VIJAY MELPAL PRODUCTION" card (7.5 s, with its own
# signature music) from make_bulletin.build_credit() – since 1 Dec 2026 the CREST card (credit_crest.py) with its own
# new music (audio2/signature.wav, alone: CREDIT_BED_GAIN 0) – Vijay 1 Dec 09:17 "Use the 2nd one".
A2 = os.path.join(EN, "audio2")
outro_at = max(0, t_total - 7.5)
STINGS = [starts[k] for k in ("s07", "s13", "s16") if k in starts]   # sting 0.5 before each section change (rule 2c)
sting_in = []; sting_fc = ""; sting_lbl = ""
for j, st in enumerate(STINGS):
    sting_in += ["-i", os.path.join(A2, "sting.wav")]
    sting_fc += f"[{5 + j}]aresample=44100,volume=0.5,adelay={int(max(0, st - 0.3) * 1000)}:all=1[s{j}];"
    sting_lbl += f"[s{j}]"
main = os.path.join(TMP, "main.mp4")
run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(TMP, "video.mp4"), "-i", os.path.join(TMP, "voice.wav"),
     "-stream_loop", "-1", "-i", os.path.join(A2, "bed.wav"), "-i", os.path.join(A2, "intro.wav"), "-i", os.path.join(A2, "outro.wav"), *sting_in,
     "-filter_complex", sting_fc +
     f"[1]aresample=44100,volume=1.3,highpass=f=70[v];[2]aresample=44100,atrim=0:{t_total:.3f},volume=0.22[b];"
     f"[3]aresample=44100,volume=0.55,afade=t=out:st=8:d=3[i];[4]aresample=44100,volume=0.8,adelay={int(outro_at*1000)}:all=1[o];"
     f"[v][b][i][o]{sting_lbl}amix=inputs={4 + len(STINGS)}:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,"
     f"afade=t=in:d=0.03,afade=t=out:st={t_total-0.35:.3f}:d=0.35[a]",
     "-map", "0:v", "-map", "[a]", "-t", f"{t_total:.3f}", "-c:v", "copy", "-c:a", "pcm_s16le", "-f", "matroska", main])
CR, credit = 7.5, os.path.join(TMP, "credit.mkv")
cf = MB.build_credit()
ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", os.path.join(A2, "signature.wav"), "-stream_loop", "-1", "-i", os.path.join(A2, "bed.wav"),
                       "-filter_complex", f"[1]aresample=44100,volume={MB.CREDIT_SIG_GAIN},apad[s];[2]aresample=44100,atrim=0:{CR},"
                       f"volume={MB.CREDIT_BED_GAIN},afade=t=in:d=0.5,afade=t=out:st={CR-0.5}:d=0.5[b];[s][b]amix=inputs=2:duration=longest:normalize=0,"
                       f"atrim=0:{CR},afade=t=out:st={CR-0.4}:d=0.4,aformat=channel_layouts=stereo[a]",
                       "-map", "0:v", "-map", "[a]", "-t", f"{CR}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                       "-c:a", "pcm_s16le", credit], stdin=subprocess.PIPE)
for i in range(int(CR * FPS)): ff.stdin.write(cf(i / FPS, CR).convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
run(["ffmpeg", "-y", "-v", "error", "-i", main, "-i", credit,
     "-filter_complex", "[0:v]fps=25,setsar=1,format=yuv420p[v0];[1:v]fps=25,setsar=1,format=yuv420p[v1];"
     "[0:a]aresample=44100,aformat=channel_layouts=stereo[a0];[1:a]aresample=44100,aformat=channel_layouts=stereo[a1];"
     "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]",
     "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-profile:v", "high", "-level:v", "4.0",
     "-b:v", "10M", "-maxrate", "12M", "-bufsize", "20M", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
     "-r", str(FPS), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart", OUT])
print("DONE", OUT, round(t_total + 7.5, 1), "s")
