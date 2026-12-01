"""English version of the Kannada Earthen Hues / Lake Botanica wish promo (v6) for Vijay News.
Same shots and structure, English text, Puck narration (English key), plus a clip for each place named."""
import os, sys, subprocess, json, numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/vijay-news-server/english"); import brand
BUG = brand.bug(62)   # VNN corner bug, same size and corner as the bulletin (make_bulletin chrome)
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 25
D = "/home/claude/eh/v6en"; B = f"{D}/build"; os.makedirs(B, exist_ok=True)
DL = "/mnt/user-data/uploads/Downloads/earthenhues-promo-work"
CL = f"{DL}/clips"; AIR = f"{DL}/airport"
MAP = "/mnt/user-data/uploads/earthenhues/earthenhues drone shots/_promo/en_rebuild/map21-21.png"
LOGO = Image.open("/home/claude/eh/build/eh_logo.png").convert("RGBA")
MUSIC = f"{DL}/music/Vibe Check - Blue Deer Studio.mp3"
IB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; ISB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
IM = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"; IR = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
SERIF = "/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Regular.ttf"
GOLD = (241, 196, 84); WHITE = (255, 255, 255); GREEN = (22, 52, 38)
F = lambda p, s: ImageFont.truetype(p, s)
DRONE = "Actual site drone footage • Lake Botanica"; STOCK = "Representative visual • Pixabay"
AIRC = "Photo: Ank Kumar / Wikimedia Commons, CC BY-SA 4.0"

def shadowed(txt):
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    a = txt.split()[3].filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * .7))
    out.alpha_composite(Image.merge("RGBA", (*Image.new("RGB", (W, H)).split(), a))); out.alpha_composite(txt); return out

def band():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = Image.new("L", (1, H))
    for y in range(H): g.putpixel((0, y), int(max(0, (y - 640) / (H - 640)) ** 1.2 * 215))
    im.paste((8, 16, 10, 255), (0, 0, W, H), g.resize((W, H))); return im

def credit(d, text):
    d.text((W - 40, 1062), text, font=F(IR, 22), fill=(255, 255, 255, 225), anchor="rs")

def lower(title, sub=None, cr=DRONE, kicker=None):
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    y = 880                                   # title baseline
    ts = 68 if len(title) < 40 else 56
    if kicker: d.text((82, y - ts - 26), kicker, font=F(ISB, 30), fill=GOLD, anchor="ls")   # ~24 px clear above the title's capitals
    d.text((80, y), title, font=F(IB, ts), fill=WHITE, anchor="ls")
    if sub: d.text((82, y + 52), sub, font=F(IM, 32), fill=GOLD, anchor="ls")
    credit(d, cr)
    out = band(); out.alpha_composite(shadowed(txt)); return out

def logo_at(im, cx, top, h):
    lg = LOGO.resize((int(LOGO.width * h / LOGO.height), h), Image.LANCZOS); im.alpha_composite(lg, (int(cx - lg.width / 2), top))

# ---------------- cards
cards = {}
c = band(); txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
logo_at(txt, W // 2, 90, 230)
_wl = brand.logo_text("Wishing VNN", 96); txt.alpha_composite(_wl, (W // 2 - _wl.width // 2, 640 - int(96 * 0.62)))
d.text((W // 2, 745), "all the very best!", font=F(IB, 84), fill=GOLD, anchor="mm")
d.text((W // 2, 840), "— Earthen Hues Estates", font=F(IM, 38), fill=WHITE, anchor="mm")
credit(d, DRONE)
veil = Image.new("RGBA", (W, H), (0, 0, 0, 0)); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([300, 40, W - 300, 1000], fill=140)
veil.paste((6, 14, 8, 255), (0, 0, W, H), m.filter(ImageFilter.GaussianBlur(140)))
c.alpha_composite(veil); c.alpha_composite(shadowed(txt)); cards["wish"] = c
cards["presents"] = lower("Lake Botanica", "Villa plots by Earthen Hues Estates", kicker="Earthen Hues Estates presents")
cards["lake"] = lower("Premium villa plots beside a lake", "North Bengaluru • Devanahalli belt")
cards["airport"] = lower("Just 14 km to Kempegowda International Airport", "Devanahalli Road (NH 44)", cr=AIRC, kicker="CONNECTIVITY")
cards["tech"] = lower("Prestige Tech Cloud", "10 minutes from Lake Botanica", cr=STOCK, kicker="10 MIN")
cards["metro"] = lower("Doddajala Metro Station", "10 minutes from Lake Botanica", cr=STOCK, kicker="10 MIN")
cards["mall"] = lower("Upcoming Forum Mall", "10 minutes from Lake Botanica", cr=STOCK, kicker="10 MIN")
cards["cse"] = lower("Padukone-Dravid Centre for Sports Excellence", "12 minutes from Lake Botanica", cr=STOCK, kicker="12 MIN")
cards["school"] = lower("Stonehill International School", "Close by • Jala Hobli, North Bengaluru", cr=STOCK, kicker="NEARBY")
cards["plots"] = lower("261 premium villa plots", "1,200 – 3,000 sq ft • K-RERA registered")
cards["miya"] = lower("Miyawaki trees behind every home", "Native planting, Miyawaki-style")
cards["trees"] = lower("5,000+ native trees", "51% green & open • 7 gardens, parks & lawns")
cards["roads"] = lower("100% concrete roads", "Underground cabling • Rainwater harvesting • Secure gated community")
# clubhouse
c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.alpha_composite(Image.new("RGBA", (W, H), (6, 18, 10, 150)))
txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
d.text((W // 2, 200), "The Commune – clubhouse", font=F(IB, 76), fill=WHITE, anchor="mm")
d.text((W // 2, 270), "Lifetime access for plot owners", font=F(IM, 34), fill=GOLD, anchor="mm")
items = ["Swimming pool", "Gym", "Wellness spa", "Library café", "Banquet hall", "Restaurant", "Guest rooms", "Party lawn", "Cricket practice net", "Business centre"]
for i, it in enumerate(items):
    x = 520 + (i % 2) * 520; y = 390 + (i // 2) * 92
    d.ellipse([x - 40, y - 9, x - 22, y + 9], fill=GOLD); d.text((x, y), it, font=F(ISB, 44), fill=WHITE, anchor="lm")
d.text((W // 2, 900), "Clubhouse as shown in the brochure (artist's impression)", font=F(IR, 24), fill=(225, 225, 225), anchor="mm")
credit(d, DRONE); c.alpha_composite(shadowed(txt)); cards["club"] = c
# map / connectivity card (full frame)
c = Image.new("RGBA", (W, H), GREEN + (255,)); d = ImageDraw.Draw(c)
mp = Image.open(MAP).convert("RGBA"); mp = mp.resize((int(mp.width * 860 / mp.height), 860), Image.LANCZOS)
c.alpha_composite(mp, (90, 150)); d.rectangle((90, 150, 90 + mp.width, 150 + mp.height), outline=GOLD, width=3)
x0 = 90 + mp.width + 90
d.text((x0, 140), "Prime connectivity", font=F(IB, 72), fill=GOLD)
d.text((x0, 235), "Devanahalli Road (NH 44), North Bengaluru", font=F(IM, 34), fill=WHITE)
rows = [("Kempegowda International Airport", "14 km"), ("Prestige Tech Cloud", "10 min"), ("Doddajala Metro Station", "10 min"),
        ("Upcoming Forum Mall", "10 min"), ("Padukone-Dravid Centre for Sports Excellence", "12 min"), ("Stonehill International School", "close by")]
for i, (k, v) in enumerate(rows):
    y = 330 + i * 100
    d.rounded_rectangle((x0, y, W - 90, y + 80), 14, fill=(255, 255, 255, 22) if False else (36, 74, 55))
    d.text((x0 + 28, y + 40), k, font=F(ISB, 32 if len(k) < 34 else 27), fill=WHITE, anchor="lm")
    d.text((W - 118, y + 40), v, font=F(IB, 34), fill=GOLD, anchor="rm")
d.text((x0, 960), "Approximate drive times • Map: Lake Botanica brochure", font=F(IR, 24), fill=(205, 220, 210))
cards["map"] = c
# end card
c = Image.new("RGBA", (W, H), GREEN + (255,)); d = ImageDraw.Draw(c)
d.rectangle((0, 0, W, 8), fill=GOLD)
logo_at(c, W // 2, 70, 200)
d.text((W // 2, 360), "EARTHEN HUES ESTATES", font=F(ISB, 40), fill=GOLD, anchor="mm")
d.text((W // 2, 450), "LAKE BOTANICA", font=F(IB, 110), fill=WHITE, anchor="mm")
d.text((W // 2, 540), "Your own land, beside still water.", font=F(IM, 42), fill=(235, 230, 210), anchor="mm")
d.text((W // 2, 650), "Call / WhatsApp: +91 76767 63011", font=F(IB, 60), fill=WHITE, anchor="mm")
d.text((W // 2, 725), "sales@earthenhues.net   •   lakebotanica.earthenhues.net", font=F(IM, 34), fill=(225, 235, 228), anchor="mm")
d.text((W // 2, 850), "K-RERA No. 1: PRM/KA/RERA/1251/472/PR/250725/007954", font=F(IR, 28), fill=(215, 228, 220), anchor="mm")
d.text((W // 2, 895), "K-RERA No. 2: PRM/KA/RERA/1251/472/PR/101025/008159", font=F(IR, 28), fill=(215, 228, 220), anchor="mm")
d.text((W // 2, 975), "BIAAPA-approved layout • Site visits Mon – Sat, 9 am – 6 pm", font=F(IR, 26), fill=(200, 215, 205), anchor="mm")
cards["end"] = c
for k, v in cards.items():
    v.alpha_composite(BUG, (60, 50)); v.save(f"{B}/{k}.png")

# ---------------- voice timeline
GAP = 0.35; t = 0.5; vo = []; tl = {}
SR = 44100
def vload(n):
    a, sr = sf.read(f"{D}/puck_L{n:02d}.wav"); a = a if a.ndim == 1 else a.mean(1)
    if sr != SR:
        a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a)
    nz = np.where(np.abs(a) > 0.01)[0]; return a[max(0, nz[0] - 800): nz[-1] + 1600]
for n in range(1, 14):
    a = vload(n); tl[n] = (t, t + len(a) / SR); vo.append((t, a)); t += len(a) / SR + GAP
    if n == 8: tl["map"] = (t, t + 4.0); t += 4.0          # connectivity map (music only)
END = t + 3.0
mix_v = np.zeros(int(END * SR) + SR)
for s, a in vo: i = int(s * SR); mix_v[i:i + len(a)] += a
sf.write(f"{B}/voice.wav", mix_v, SR)
json.dump({str(k): v for k, v in tl.items()}, open(f"{B}/timeline.json", "w"), indent=1)

# ---------------- shots: (card, source, kind, offset, start, end)
b = lambda n: tl[n][0] - 0.15
L6m = (tl[6][0] + tl[6][1]) / 2 - 0.2      # "Doddajala Metro station, | and the upcoming Forum Mall."
L10m = (tl[10][0] + tl[10][1]) / 2 - 0.1
shots = [
    ("wish", f"{CL}/DJI_0032_0.mp4", "v", 0.0, 0, b(2)),
    ("presents", f"{CL}/DJI_0011_5.mp4", "v", 0.5, b(2), b(3)),
    ("lake", f"{CL}/DJI_0017_0.mp4", "v", 0.5, b(3), b(4)),
    ("airport", f"{AIR}/ank03.jpg", "p", 0, b(4), b(5)),
    ("tech", f"{D}/clip_techpark.mp4", "v", 2.0, b(5), b(6)),
    ("metro", f"{D}/clip_metro.mp4", "v", 1.0, b(6), L6m),
    ("mall", f"{D}/clip_mall.mp4", "v", 1.0, L6m, b(7)),
    ("cse", f"{D}/clip_sports2.mp4", "v", 2.0, b(7), b(8)),
    ("school", f"{D}/clip_school.mp4", "v", 2.0, b(8), tl["map"][0] - 0.1),
    ("map", None, "c", 0, tl["map"][0] - 0.1, b(9)),
    ("plots", f"{CL}/DJI_0033_4.mp4", "v", 0.3, b(9), b(10)),
    ("miya", f"{CL}/DJI_0035_0.mp4", "v", 0.3, b(10), L10m),
    ("trees", f"{CL}/DJI_0043_2.mp4", "v", 0.5, L10m, b(11)),
    ("roads", f"{CL}/DJI_0030_10.mp4", "v", 0.3, b(11), b(12)),
    ("club", f"{CL}/DJI_0041_0.mp4", "vb", 0.3, b(12), b(13)),
    ("end", None, "c", 0, b(13), END),
]
parts = []
for i, (card, src, kind, off, s, e) in enumerate(shots):
    s = round(s * FPS) / FPS; e = round(e * FPS) / FPS; dur = e - s; o = f"{B}/p{i:02d}.mp4"
    fin = "" if i == 0 else ",fade=in:st=0:d=0.2"
    if kind in ("v", "vb"):
        bl = ",gblur=sigma=12" if kind == "vb" else ""
        inp = ["-ss", str(off), "-t", str(dur), "-i", src]
        bg = f"[0:v]setpts=PTS-STARTPTS,fps={FPS},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080{bl}[bg]"
    elif kind == "p":
        inp = ["-loop", "1", "-t", str(dur), "-i", src]
        n = int(dur * FPS)
        bg = f"[0:v]scale=2400:-2,zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS}[bg]"
    else:
        inp = ["-f", "lavfi", "-t", str(dur), "-i", f"color=c=black:s=1920x1080:r={FPS}"]
        bg = "[0:v]null[bg]"
    vf = f"{bg};[1:v]format=rgba,fade=in:st=0.1:d=0.35:alpha=1[ov];[bg][ov]overlay=0:0{fin},setsar=1,format=yuv420p[v]"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inp, "-loop", "1", "-t", str(dur), "-i", f"{B}/{card}.png",
                    "-filter_complex", vf, "-map", "[v]", "-r", str(FPS), "-t", str(dur), "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", o], check=True)
    parts.append(o)
open(f"{B}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
out = "/mnt/user-data/outputs/ehpromo_vnn_v8.mp4"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{B}/list.txt", "-fflags", "+genpts",
                "-i", "/tmp/ehc/ehpromo.mp4", "-map", "0:v", "-map", "1:a", "-t", "60.92",
                "-vf", "fps=25,setsar=1,format=yuv420p", "-c:v", "libx264", "-profile:v", "high", "-level", "4.0", "-preset", "medium",
                "-b:v", "8M", "-maxrate", "9M", "-bufsize", "16M", "-g", "50", "-keyint_min", "50", "-sc_threshold", "0",
                "-c:a", "copy", "-movflags", "+faststart", out], check=True)
print("done", round(END, 2), out)
