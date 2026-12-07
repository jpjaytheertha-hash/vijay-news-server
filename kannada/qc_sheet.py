"""Vijay News – visual QC sheet (Vijay, 27 Nov: "have a QC in place before publishing it to the final version").

python3 qc_sheet.py [render.log] [out.jpg]
One row per story: number, section and Kannada headline on the left, then one frame of every clip/picture that
will be shown for it (in order, with the moment it starts and its source). A person or Claude looks at this sheet
and approves the render (build/qc/<video>.ok) or fixes the shot queries in bulletin.json.
Also writes <out>.json with the clip list, so an identical visual set can be auto-approved later."""
import os, re, sys, json, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "render.log")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "build", "qc", "qc_latest.jpg")
TW, TH, LW = 320, 180, 470


def font(name, size):
    try: return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)
    except Exception: return ImageFont.load_default()


def thumb(path):
    p = path if os.path.isabs(path) else os.path.join(HERE, "broll", path)
    if not os.path.exists(p): p = os.path.join(HERE, "features", "broll", os.path.basename(path))   # VNN Specials (feature renders)
    if not os.path.exists(p): p = os.path.join(HERE, "specials", os.path.basename(path))
    if not os.path.exists(p): return None
    if p.lower().endswith((".mp4", ".mov", ".webm")):
        import tempfile; tmp = os.path.join(tempfile.gettempdir(), "vn_qc_t.jpg")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "2", "-i", p, "-frames:v", "1", tmp])
        if not os.path.exists(tmp): return None
        im = Image.open(tmp).convert("RGB"); im.load(); os.remove(tmp)
    else:
        im = Image.open(p).convert("RGB")
    sc = max(TW / im.width, TH / im.height); im = im.resize((int(im.width * sc) + 1, int(im.height * sc) + 1))
    x0, y0 = (im.width - TW) // 2, (im.height - TH) // 2
    return im.crop((x0, y0, x0 + TW, y0 + TH))


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    log = open(LOG, encoding="utf-8", errors="ignore").read().splitlines()
    shots, visual = {}, {}
    for ln in log:
        m = re.match(r"shots for story (\d+) : (.*)", ln)
        if m:
            shots[int(m.group(1))] = [re.match(r"(.+?)@([\d.]+)\((\w+)\)", x.strip()).groups() for x in m.group(2).split(", ")]
        m = re.match(r"visual for story (\d+) : (.*)", ln)
        if m: visual[int(m.group(1))] = [x.strip() for x in m.group(2).split(", ")]
    try: stories = json.load(open(os.path.join(HERE, "bulletin.json")))["stories"]
    except Exception: stories = []
    rows = sorted(set(shots) | set(visual))
    cols = max([len(shots.get(n) or visual.get(n) or []) for n in rows] + [1])
    W, H = LW + cols * (TW + 8), len(rows) * (TH + 10) + 10
    sheet = Image.new("RGB", (W, H), (18, 22, 34)); d = ImageDraw.Draw(sheet)
    fk, fk2, fe = font("NotoSansKannada-700.ttf", 24), font("NotoSansKannada-400.ttf", 19), font("inter-latin-600-normal.ttf", 16)
    record = {}
    for r, n in enumerate(rows):
        y = 10 + r * (TH + 10)
        s = stories[n - 1] if 0 < n <= len(stories) else {}
        d.text((12, y + 4), f"{n}", font=fk, fill=(255, 200, 60))
        d.text((52, y + 4), s.get("tag", ""), font=fk2, fill=(150, 200, 255))
        head = s.get("headline", ""); lines = [head[i:i + 22] for i in range(0, len(head), 22)][:3]
        for j, t in enumerate(lines): d.text((12, y + 40 + j * 32), t, font=fk, fill=(255, 255, 255))
        d.text((12, y + TH - 30), s.get("place", ""), font=fk2, fill=(180, 180, 180))
        items = shots.get(n) or [(v, "", "") for v in visual.get(n, [])]
        record[n] = [os.path.basename(i[0]) for i in items]
        for c, (path, start, kind) in enumerate(items):
            x = LW + c * (TW + 8); im = thumb(path)
            if im: sheet.paste(im, (x, y))
            else: d.rectangle((x, y, x + TW, y + TH), outline=(200, 60, 60), width=3)
            lab = f"{os.path.basename(path)[:22]}  {('@' + str(int(float(start) * 100)) + '%') if start else ''} {kind}"
            d.rectangle((x, y + TH - 22, x + TW, y + TH), fill=(0, 0, 0)); d.text((x + 6, y + TH - 20), lab, font=fe, fill=(255, 255, 0))
    sheet.save(OUT, quality=88)
    json.dump(record, open(OUT[:-4] + ".json", "w"), indent=1)
    print(OUT, len(rows), "stories")


if __name__ == "__main__":
    main()
