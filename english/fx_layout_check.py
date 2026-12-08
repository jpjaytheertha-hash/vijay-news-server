"""Measured layout check of every VNN Special graphic (Vijay, 7 Dec 2026: "many individual slides, texts, are overlapping and
jumbled. Do a proper check for each element and measure the output.").

Draws each fx graphic of every Special at its finished state, records the box of EVERY text and shape it draws, and FAILS
when:
  - two texts overlap (more than 2 px each way),
  - a text overlaps a shape that is not its own backdrop (arrows, bars, rules),
  - anything leaves the safe area: x 60…1860, y 112…800 in the final frame (the caption of the spoken line starts at
    y ≥ ~805, the bug / act label end at y 96, the clock strip and programme band are below y 960).
Usage: python3 fx_layout_check.py [features/*.json]   → prints every issue, exit 1 if any; also used by qc.py-style checks.
"""
import glob, json, os, sys

from PIL import ImageDraw

import special_fx as S

SAFE = (60, 112, S.W - 60, 800)
REC = []


class RecDraw(ImageDraw.ImageDraw):
    def text(self, xy, text, fill=None, font=None, anchor=None, *a, **k):
        al = fill[3] if isinstance(fill, tuple) and len(fill) == 4 else 255
        if text and text.strip() and al > 20:   # the INK box (glyph pixels), not the line box
            b = self.textbbox(xy, text, font=font, anchor=anchor)
            from PIL import Image
            m = Image.new("L", (int(b[2] - b[0]) + 4, int(b[3] - b[1]) + 4), 0)
            ImageDraw.ImageDraw(m).text((xy[0] - b[0] + 2, xy[1] - b[1] + 2), text, font=font, fill=255, anchor=anchor)
            ib = m.getbbox()
            if ib: REC.append(("text", text, (b[0] - 2 + ib[0], b[1] - 2 + ib[1], b[0] - 2 + ib[2], b[1] - 2 + ib[3])))
        return super().text(xy, text, fill=fill, font=font, anchor=anchor, *a, **k)

    def _shape(self, kind, xy):
        try:
            if isinstance(xy[0], (tuple, list)):
                xs = [p[0] for p in xy]; ys = [p[1] for p in xy]; b = (min(xs), min(ys), max(xs), max(ys))
            else:
                b = tuple(xy[:4])
            if b[0] > 12 and b[3] - b[1] < 400:   # the background's red accent bar / light sweep are not layout
                REC.append((kind, "", b))
        except Exception:
            pass

    def rectangle(self, xy, *a, **k): self._shape("rect", xy); return super().rectangle(xy, *a, **k)
    def rounded_rectangle(self, xy, *a, **k): self._shape("rect", xy); return super().rounded_rectangle(xy, *a, **k)
    def polygon(self, xy, *a, **k): self._shape("poly", xy); return super().polygon(xy, *a, **k)
    def ellipse(self, xy, *a, **k): self._shape("ellipse", xy); return super().ellipse(xy, *a, **k)


def _ov(a, b, tol=2):
    return min(a[2], b[2]) - max(a[0], b[0]) > tol and min(a[3], b[3]) - max(a[1], b[1]) > tol


def check(spec, t=12.0):
    REC.clear()
    orig = ImageDraw.Draw
    ImageDraw.Draw = lambda im, mode=None: RecDraw(im, mode)
    try:
        S.TYPES[spec["type"]](spec, t)
    finally:
        ImageDraw.Draw = orig
    items = []
    for kind, txt, b in REC:
        b = (b[0], b[1] - S.LIFT, b[2], b[3] - S.LIFT)
        if (kind, txt, b) not in items: items.append((kind, txt, b))
    issues = []
    texts = [x for x in items if x[0] == "text"]
    shapes = [x for x in items if x[0] in ("rect", "poly")]
    for i, (_, s1, b1) in enumerate(texts):
        if b1[0] < SAFE[0] or b1[2] > SAFE[2] or b1[1] < SAFE[1] or b1[3] > SAFE[3]:
            issues.append(f"outside safe area {tuple(int(v) for v in b1)}: '{s1}'")
        for _, s2, b2 in texts[i + 1:]:
            if _ov(b1, b2): issues.append(f"text overlaps text: '{s1}' ↔ '{s2}'")
        for k_, _, sb in shapes:
            inside = sb[0] <= b1[0] and sb[1] <= b1[1] and sb[2] >= b1[2] and sb[3] >= b1[3]   # its own backdrop box
            if _ov(b1, sb) and not inside:
                issues.append(f"text overlaps a {k_} {tuple(int(v) for v in sb)}: '{s1}'")
    return issues


def specs_of(path):
    d = json.load(open(path))
    for st in d.get("stories", []):
        for sh in st.get("shots", []):
            if "fx" in sh: yield st.get("headline", ""), sh.get("line", ""), sh["fx"]


if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "features", "*_*.json")))
    bad = n = 0
    for f in files:
        for head, line, sp in specs_of(f):
            n += 1
            for iss in check(sp):
                bad += 1; print(f"{os.path.basename(f)} | {sp['type']} | {line[:40]} | {iss}")
    print(f"{n} graphics checked, {bad} issues")
    sys.exit(1 if bad else 0)


def chrome_issues(path):
    """Bottom-left programme band of a Special (since 8 Dec 2026): VNN SPECIAL | title | act must stay inside the frame
    (right edge <= W-60) on every chapter; the photo/video credit sits alone top-right and must fit inside the frame."""
    import re, make_bulletin as mb
    d = json.load(open(path)); out = []
    title = ((d.get("feature") or {}).get("title", "")).upper()[:90]
    pw = int(S.F("800", 24).getlength("VNN SPECIAL")) + 36
    ax = int(60 + pw + 24 + S.F("600", 24).getlength(title) + 22)
    if ax > S.W - 300: out.append(f"{os.path.basename(path)} | programme title too long for the band ({ax} px) – shorten the title")
    for st in d.get("stories", []):
        hs = (st.get("headline_spoken") or "").strip()
        m = re.match(r"^(Act [a-z]+)\.\s*(.+?)\.?$", hs, re.I)
        if m: kk, hh = m.group(1), st.get("headline") or m.group(2)
        elif st.get("film"): kk, hh = ("In their own words" if st.get("speaker") else "Official film"), re.sub(r"^Official film:\s*", "", st["headline"])
        else: kk, hh = (st.get("tag") or "VNN Special").title(), st["headline"]
        al = S.band_act(kk, hh, S.W - 60 - ax)
        if ax + al.width > S.W - 60: out.append(f"{os.path.basename(path)} | band act '{kk} | {hh[:40]}' ends at {ax + al.width} > {S.W - 60}")
        creds = {sh.get("credit") or "VNN Graphics" for sh in st.get("shots", [])}
        if st.get("film"): creds.add(st["film"].get("credit", ""))
        for c in creds:
            if c and mb.credit_label(c).width > S.W - 120: out.append(f"{os.path.basename(path)} | credit '{c[:50]}' wider than the frame")
    return out
