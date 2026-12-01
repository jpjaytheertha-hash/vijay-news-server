"""VNN Kannada promo with real backgrounds, like the English promo (Vijay, 1 Dec 11:43: "There is a channel promo which
has Indian flag flying, use that in this Kannada channel also. Customise as per this channel and use it").

Takes the APPROVED promo_ready.mp4 and redraws only three plain parts with real footage – same text, same animation,
same timing; the sound track is copied unchanged (no new voice):
   7.04–16.04  ರಾಜ್ಯ | ದೇಶ | ವಿದೇಶ            → waving Indian flag (tiranga)
  16.04–25.04  ಪರಿಶೀಲಿಸಿದ ಸುದ್ದಿ • ಸ್ಪಷ್ಟ ಕನ್ನಡ  → Vidhana Soudha, Bengaluru
  25.04–34.04  ಸಂಪೂರ್ಣ AI ಸುದ್ದಿ ವಾಹಿನಿ • 24x7  → Bengaluru city
Everything else (AI presenter, 100% AI, end slate, office walkthrough, credit, Earthen Hues) is copied frame for frame.
python3 promo_flag.py promo_ready.mp4 out.mp4   (needs ~/.vijaynews_pixabay_key – CI only)"""
import os, sys, re, json, math, subprocess, urllib.parse
from PIL import Image, ImageDraw
import make_bulletin as mb
import brand
import pixabay_vis as pv

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = mb.W, mb.H, mb.FPS
GOLD, RED, WHITE, GREY = mb.GOLD, mb.RED, mb.WHITE, mb.GREY

SEGS = [  # start, seconds, kind, on-screen text, background key
    (7.04, 9.0, "words", "ರಾಜ್ಯ|ದೇಶ|ವಿದೇಶ", "flag"),
    (16.04, 9.0, "clip", "ಪರಿಶೀಲಿಸಿದ ಸುದ್ದಿ • ಸ್ಪಷ್ಟ ಕನ್ನಡ", "soudha"),
    (25.04, 9.0, "clip", "ಸಂಪೂರ್ಣ AI ಸುದ್ದಿ ವಾಹಿನಿ • 24 x 7 ಲೈವ್", "city"),
]
IND = ["india", "indian", "tiranga", "tricolor", "tricolour"]
NOT_FLAG = ("prayer", "mountain", "himalaya", "tibet", "nepal", "buddhist", "river", "landscape", "pakistan", "bangladesh",
            "ireland", "irish", "niger", "ivory", "italy", "italian", "mexico", "hungary")
QUERIES = {
    "flag": [("indian flag waving", [IND, ["flag"]]), ("indian flag", [IND, ["flag"]]), ("tiranga", [IND, ["flag"]])],
    "soudha": [("vidhana soudha", [["vidhana", "soudha", "vidhan"]]), ("vidhana soudha bangalore", [["vidhana", "soudha", "vidhan"]]),
               ("bangalore", [["bangalore", "bengaluru"]])],
    "city": [("bangalore city", [["bangalore", "bengaluru"]]), ("bengaluru", [["bangalore", "bengaluru"]]),
             ("bangalore traffic", [["bangalore", "bengaluru"]]), ("bangalore skyline", [["bangalore", "bengaluru"]])],
}
CGI_OK = {"flag"}
SKIP = {"pxv_273564"}   # QC 1 Dec: big NOKIA sign (another company's brand) – not for our promo
# QC 1 Dec: a passer-by's face comes close to the camera ~8 s into the Vidhana Soudha clip – use 0–7 s, slowed to fill 9 s
PLAY = {"soudha": (0.0, 7.0)}   # a rendered waving tricolour is standard broadcast material

def fetch(work):
    key = open(pv.KEYFILE).read().strip(); os.makedirs(work, exist_ok=True)
    fake = [x for x in pv.FAKE_TAGS if x not in ("background", "loop")]
    has = lambda t, w: re.search(r"\b" + re.escape(w) + r"\b", t) is not None
    got, used = {}, set()
    for seg, qs in QUERIES.items():
        fk = [] if seg in CGI_OK else fake; bad = NOT_FLAG if seg == "flag" else ()
        def good(h, groups):
            t = (h.get("tags") or "").lower()
            return all(any(has(t, w) for w in g) for g in groups) and not any(has(t, x) for x in pv.FOREIGN_TAGS) \
                and not any(has(t, x) for x in fk) and not any(has(t, x) for x in bad)
        for minw in (1920, 1280):
            for q, groups in qs:
                d = pv._get(f"https://pixabay.com/api/videos/?key={key}&q={urllib.parse.quote(q)}&safesearch=true&per_page=50&order=popular")
                for h in d.get("hits", []):
                    vid = "pxv_%s" % h.get("id")
                    if vid in used or vid in SKIP or h.get("duration", 0) < 10 or (h.get("type", "film") != "film" and seg not in CGI_OK) or not good(h, groups): continue
                    v = h.get("videos", {}); r = None
                    for name in ("medium", "large"):
                        x = v.get(name) or {}
                        if x.get("url") and minw <= x.get("width", 0) <= 3840 and x.get("height", 0) * 16 <= x.get("width", 0) * 9 + 32:
                            r = x; break
                    if not r: continue
                    dest = os.path.join(work, f"{seg}_{vid}.mp4")
                    if pv._download(r["url"], dest):
                        used.add(vid); got[seg] = dest; print(f"{seg}: '{q}' {vid} {r['width']}x{r['height']} tags={h.get('tags')}", flush=True); break
                if seg in got: break
            if seg in got: break
        if seg not in got:   # a large photo with a slow zoom
            for q, groups in qs:
                d = pv._get(f"https://pixabay.com/api/?key={key}&q={urllib.parse.quote(q)}&image_type=photo&orientation=horizontal&safesearch=true&per_page=50&order=popular&min_width=1920")
                for h in d.get("hits", []):
                    pid = "pxp_%s" % h.get("id")
                    if pid in used or not good(h, groups) or not h.get("largeImageURL"): continue
                    dest = os.path.join(work, f"{seg}_{pid}.jpg")
                    if pv._download(h["largeImageURL"], dest):
                        used.add(pid); got[seg] = dest; print(f"{seg}: photo '{q}' {pid} tags={h.get('tags')}", flush=True); break
                if seg in got: break
        if seg not in got: print(f"{seg}: NOTHING found – this part stays as it is", flush=True)
    json.dump(got, open(os.path.join(work, "picked.json"), "w"), indent=1)
    return got

class Clip:
    def __init__(self, path, start=0.5, span=None, seconds=9.0):
        if path.lower().endswith((".jpg", ".jpeg", ".png")):
            src = ["-loop", "1", "-framerate", str(FPS), "-i", path]
            vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                  f"zoompan=z='min(1+0.0009*on,1.25)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}")
        else:
            src = ["-ss", str(start), "-i", path]; vf = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
            if span:   # play only span seconds, slowed to fill the part
                src = ["-ss", str(start), "-t", str(span), "-i", path]
                vf = f"setpts={seconds / span:.4f}*PTS,fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", *src, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombytes("RGB", (W, H), b)
        return self.last

def main(src, out):
    work = os.path.join(HERE, "build_promo_flag"); bg = fetch(work)
    WMS = brand.wordmark(46, kn=False)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shade)
    for y in range(H // 2, H, 8): sd.rectangle((0, y, W, y + 8), fill=(5, 10, 30, int(200 * (y - H / 2) / (H / 2))))
    DIM = Image.new("RGBA", (W, H), (6, 14, 40, 120))   # flag: dimmed so the white/gold words stay readable on the white stripe
    rng = [(int(round(s * FPS)), int(round((s + d) * FPS)), s, d, k, txt, key) for s, d, k, txt, key in SEGS if key in bg]
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-g", "50", "-keyint_min", "50",
                            "-sc_threshold", "0", "-b:v", "4500k", "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    cur, cur_key, fi = None, None, 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        seg = next((r for r in rng if r[0] <= fi < r[1]), None)
        if not seg:
            enc.stdin.write(b); fi += 1; continue
        f0, f1, s, d, kind, txt, key = seg; lt = (fi - f0) / FPS
        if cur_key != key:
            st_, sp_ = PLAY.get(key, (0.5, None)); cur, cur_key = Clip(bg[key], st_, sp_, d), key
        im = cur.next()
        fr = (im or Image.frombytes("RGB", (W, H), b)).convert("RGBA")
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(L)
        if kind == "words":
            # Vijay, 1 Dec 16:14: "covered with black shadow, make it no shadow let it be normal" – flag at full brightness;
            # only the words carry a thin dark outline so they stay readable on the white stripe
            def outlined(x, y, t, sz, fill):
                o = max(2, sz // 28)
                for dx, dy in ((-o, 0), (o, 0), (0, -o), (0, o), (-o, -o), (o, o), (-o, o), (o, -o)):
                    mb.draw_text(d2, x + dx, y + dy, t, sz, fill=(8, 16, 40, 230), anchor="m")
                mb.draw_text(d2, x, y, t, sz, fill=fill, anchor="m")
            for j, wd in enumerate(txt.split("|")):
                q = mb.back((lt - 0.6 - j * 0.9) / 0.4)
                if q > 0:
                    sz = max(10, int(150 * min(q, 1.15))); x = W // 2 + (j - 1) * 560
                    outlined(x, 600, wd, sz, GOLD if j == 1 else WHITE)
            if lt > 3.6: outlined(W // 2, 780, "ಪ್ರಮುಖ ಸುದ್ದಿಗಳು, ಒಂದೇ ಕಡೆ", 56, (245, 247, 252))
            L.alpha_composite(WMS, (W - WMS.width - 60, 50))
        else:
            a = mb.ease((lt - 0.4) / 0.5); w = mb.text_w(txt, 64) + 80; x0, y0 = 120, 880
            if a > 0:
                mb.rrect(d2, (x0 - 30, y0 - 78, x0 - 30 + w * a, y0 + 28), 14, RED + (230,))
                if a > 0.6: mb.draw_text(d2, x0 + 10, y0, txt, 64)
            L.alpha_composite(WMS, (W - WMS.width - 60, 50))
            mb.rrect(d2, (W - 360, 120, W - 60, 160), 10, (0, 0, 0, 140)); mb.draw_text(d2, W - 210, 149, "ಸಾಂಕೇತಿಕ ದೃಶ್ಯ • Pixabay", 22, anchor="m", bold=False)
        fr.alpha_composite(L)
        kk = math.exp(-lt * 9) if lt < 0.5 else 0
        if kk > 0.02: fr = mb.punch(fr, kk, fi)
        enc.stdin.write(fr.convert("RGB").tobytes()); fi += 1
    enc.stdin.close(); enc.wait(); dec.wait(); print("done", out, fi, "frames")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
