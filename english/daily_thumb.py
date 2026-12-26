#!/usr/bin/env python3
"""daily_thumb.py – 1280x720 thumbnail for the DAILY full-news video on YouTube.
Vijay, 26 Dec 2026: "the thumbnail needs to be any one of the top news of the day, with the date mentioned in big letters and fonts."
= a real frame of one of the day's TOP stories (default: story 1, or --story N) + that story's headline (2 lines max)
  + the DATE in very large letters + VNN bug.  Output JPEG < 2 MB.

  python3 daily_thumb.py OUT.jpg [--bulletin bulletin.json] [--video bulletin.mp4 | URL] [--story 1] [--date "26 DEC 2026"]
Without --video it downloads english-live/bulletin.mp4 and finds the story's number card (like auto_yt.py).
"""
import argparse, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFont
import auto_yt as Y

FONT = os.path.join(HERE, "fonts", "bebas-neue-latin-400-normal.ttf")


def fit_lines(txt, font, width, maxlines=2):
    lines, cur = [], ""
    for w in txt.split():
        if font.getlength((cur + " " + w).strip()) > width and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines[:maxlines]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--bulletin"); ap.add_argument("--video")
    ap.add_argument("--story", type=int, default=1); ap.add_argument("--date"); a = ap.parse_args()
    if a.bulletin: bj = json.load(open(a.bulletin))
    else:
        sha = re.search(r"commit:\s*(\w+)", Y.fetch(Y.REL + "/status.txt")).group(1)
        bj = json.loads(subprocess.check_output(["git", "-C", os.path.join(HERE, ".."), "show", f"{sha}:english/bulletin.json"]))
    st = bj["stories"][a.story - 1]
    date = (a.date or bj.get("date_en") or "").upper()
    m = re.search(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\s+(\d{4})", date) or re.search(r"([A-Za-z]{3})[A-Za-z]*\s+(\d{1,2}),?\s+(\d{4})", date)
    if m:
        g = m.groups(); date = f"{g[0]} {g[1].upper()} {g[2]}" if g[0].isdigit() else f"{g[1]} {g[0].upper()} {g[2]}"
    work = tempfile.mkdtemp(); os.chdir(work)
    vid = a.video or Y.fetch(Y.REL + "/bulletin.mp4", "bulletin.mp4")
    t0 = Y.find_cards(vid, len(bj["stories"]))[a.story - 1] if len(bj["stories"]) else 5
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0 + 6.0:.2f}", "-i", vid, "-frames:v", "1", "f.png"], check=True)
    im = Image.open("f.png").convert("RGB").crop((0, 0, 1920, 860))
    w = int(860 * 16 / 9); x0 = (1920 - w) // 2
    im = im.crop((x0, 0, x0 + w, 860)).resize((1280, 720), Image.LANCZOS).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(0, 720):   # dark top band for the date, dark bottom for the headline
        top = max(0, 1 - y / 260); bot = max(0, (y - 380) / 340)
        d.line((0, y, 1280, y), fill=(0, 0, 0, int(215 * max(top, bot))))
    im.alpha_composite(ov); dr = ImageDraw.Draw(im)
    big = ImageFont.truetype(FONT, 178)
    tw = big.getlength(date)
    if tw > 1200: big = ImageFont.truetype(FONT, int(178 * 1200 / tw)); tw = big.getlength(date)
    dr.text((40, 6), date, font=big, fill=(245, 183, 10), stroke_width=7, stroke_fill=(10, 10, 20))   # gold date, huge
    hf = ImageFont.truetype(FONT, 88)
    head = re.sub(r"[^A-Za-z0-9₹%$ ,.'\-:]", "", st["headline"]).upper()
    lines = fit_lines(head, hf, 1190); y = 720 - 28 - 92 * len(lines)
    for ln in lines: dr.text((44, y), ln, font=hf, fill=(255, 255, 255), stroke_width=6, stroke_fill=(10, 10, 20)); y += 92
    try:
        import brand; b = brand.bug(56).convert("RGBA"); im.alpha_composite(b, (max(0, 1280 - b.width - 24), 26))
    except Exception as e: print("(no VNN bug:", e, ")")
    im.convert("RGB").save(a.out, quality=90); print("thumbnail", a.out, "| date", date, "| story", a.story, st["headline"])


if __name__ == "__main__":
    main()
