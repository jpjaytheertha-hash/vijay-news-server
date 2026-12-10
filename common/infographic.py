"""VNN INFOGRAPHIC LAYER (both channels) - Vijay, 10 Dec 2026 18:38:
"use infographics when video or image runs behind for statistical news: e.g. Infosys / HCL share price - a logo and a line graph
flowing upward to show the price increased. Let the video or image stay behind; like the text box coming now, these infographics too."
One implementation, imported by kannada/make_bulletin.py and english/make_bulletin.py (language split = only the text helpers they inject).

story["infographics"] = [ {                         # 0-3 per story, shown while the sentence that starts with "line" is read
  "line": "<first words of the sentence>",
  "type": "line" | "bars" | "ring",
  "title": "Infosys", "sub": "NSE - today",         # sub optional (language text is written by the channel's writer)
  "logo": "pictures/infosys_logo.png",              # optional OFFICIAL logo file (path under the channel folder); else a letter badge from "ticker"
  "ticker": "INFY",
  "value": "Rs 1,642", "change": "+3.2%",          # big number + coloured badge (sign decides up/down; "direction" overrides)
  "series": [1590, 1601, ...],                      # line: >= 5 REAL points (intraday/closing); bars use "items"
  "data_kind": "intraday" | "closing" | "indicative",   # "indicative" = only open/close known: panel says so (note text below)
  "note": "Indicative trend" ,                      # shown small when data_kind == indicative (channel language)
  "items": [["Label", 12.5, "gold|white|red|green"], ...],   # bars (2-6)
  "percent": 72, "label": "..."                     # ring
  "source": "NSE close 10 Dec 15:30 IST"            # REQUIRED (QC): where the numbers come from
} ]
Panel: right side (x 1130-1830, y 250-740), glass navy, never full screen; the picture/video stays visible behind and around it.
"""
import math, os, re
from PIL import Image, ImageDraw

PW, PH = 700, 470            # panel size
PX, PY = 1920 - 90 - PW, 250 # panel position (right side, below the top bar, above the credit/ticker rows)
MIN_SHOW, DRAW_T = 4.2, 1.8  # seconds on screen at least; seconds the line/bars take to draw
UP, DOWN, GOLDC, WHITEC = (46, 204, 113), (255, 92, 104), (245, 183, 10), (255, 255, 255)
COLS = {"gold": GOLDC, "white": WHITEC, "red": DOWN, "green": UP}
_cache = {}

def _num(x):
    try: return float(x)
    except Exception: return None

def valid(sp):
    """None if usable else the reason (the renderer logs it and skips the graphic; the QC gate FAILs it)"""
    t = sp.get("type")
    if not sp.get("source"): return "no source"
    if t == "line":
        s = [_num(v) for v in (sp.get("series") or [])]
        if len(s) < 5 or any(v is None for v in s): return "line needs >= 5 numeric points"
        if sp.get("data_kind") not in ("intraday", "closing", "indicative"): return "data_kind missing"
        if sp.get("data_kind") == "indicative" and not sp.get("note"): return "indicative needs a note"
        ch = str(sp.get("change", ""))
        up = s[-1] >= s[0]
        if ch.startswith("+") and not up or ch.startswith("-") and up and s[-1] != s[0]: return "change sign contradicts the series"
    elif t == "bars":
        it = sp.get("items") or []
        if not (2 <= len(it) <= 6) or any(_num(i[1]) is None for i in it): return "bars need 2-6 numeric items"
    elif t == "ring":
        if _num(sp.get("percent")) is None or not (0 <= _num(sp.get("percent")) <= 100): return "ring needs percent 0-100"
    else: return "unknown type"
    return None

def compile(s, log=print):
    """[(start_frac, end_frac, spec)] from story body + spec lines (same sentence timing as the data strips)"""
    body = s.get("body", "").replace("\n", " "); n = max(1, len(body)); out = []
    for k, x in enumerate(s.get("infographics") or []):
        bad = valid(x)
        if bad: log(f"INFOGRAPHIC skipped ({s.get('headline','')[:30]}): {bad}"); continue
        pos = body.find((x.get("line") or "").strip()[:25]) if x.get("line") else -1
        t0 = pos / n if pos >= 0 else min(0.85, 0.25 + 0.3 * k)
        m = re.search(r"\S{3,}[.!?](\s|$)", body[pos:]) if pos >= 0 else None
        t1 = (pos + m.end()) / n if m else min(1.0, t0 + 0.2)
        out.append((t0, t1, x))
    for k in range(len(out) - 1):
        if out[k][1] > out[k + 1][0]: out[k] = (out[k][0], out[k + 1][0], out[k][2])
    return out

def active(s, lt, ln, head_hold=3.0):
    """(spec, alpha, progress 0..1) at story time lt, else None"""
    for t0, t1, sp in s.get("_infos", []):
        a0 = max(t0 * ln, head_hold + 0.3); a1 = min(max(t1 * ln, a0 + MIN_SHOW), ln - 0.3)
        if a0 <= lt < a1:
            a = min(1, (lt - a0) / 0.45) * min(1, (a1 - lt) / 0.35)
            return sp, a, min(1, max(0, (lt - a0 - 0.25) / DRAW_T))
    return None

def _ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def _logo(sp, root, d, x, y, size, H):
    """official logo file if given, else a round letter badge (never a fake logo)"""
    p = sp.get("logo")
    if p:
        pth = p if os.path.isabs(p) else os.path.join(root, p)
        if os.path.exists(pth):
            try:
                im = Image.open(pth).convert("RGBA"); im.thumbnail((size * 2, size)); return im
            except Exception: pass
    return None

def _static(sp, H, root):
    """background panel + header (title, logo, value, change) - cached per spec"""
    key = repr(sorted((k, str(v)) for k, v in sp.items() if k != "line"))
    if key in _cache: return _cache[key]
    draw_text, text_w = H["draw_text"], H["text_w"]
    S = 2
    im = Image.new("RGBA", (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, PW - 1, PH - 1), 26, fill=(5, 12, 34, 226)); d.rounded_rectangle((0, 0, PW - 1, PH - 1), 26, outline=(255, 255, 255, 70), width=2)
    d.rectangle((0, 30, 8, 150), fill=GOLDC)
    ch = str(sp.get("change", "")); down = (sp.get("direction") == "down") or (not sp.get("direction") and ch.startswith("-"))
    if sp.get("type") == "line" and not ch and not sp.get("direction"):
        s = sp["series"]; down = s[-1] < s[0]
    col = DOWN if down else UP
    # logo or badge
    lg = _logo(sp, root, d, 0, 0, 84, H); x = 34
    if lg is not None:
        d.rounded_rectangle((26, 22, 26 + lg.width + 20, 22 + 104), 16, fill=(255, 255, 255, 245)); im.alpha_composite(lg, (36, 22 + (104 - lg.height) // 2)); x = 26 + lg.width + 40
    elif sp.get("ticker"):
        d.ellipse((26, 26, 122, 122), fill=(14, 30, 70, 255), outline=GOLDC, width=4)
        draw_text(d, 74, 88, str(sp["ticker"])[:4], 30 if len(str(sp["ticker"])) > 3 else 36, anchor="m"); x = 142
    t = sp.get("title", ""); size = 44
    while text_w(t, size) > PW - x - 40 and size > 28: size -= 2
    draw_text(d, x, 70, t, size)
    if sp.get("sub"): draw_text(d, x, 112, sp["sub"], 26, fill=(170, 182, 205))
    if sp.get("value"):
        val = str(sp["value"]); sd, sw = H.get("stat_draw"), H.get("stat_w")
        if sd and sw: sd(d, 34, 196, val, 66, WHITEC, anchor="ls"); vw = sw(val, 66)   # channel font that has the rupee sign
        else:
            val = val.replace("\u20b9", "Rs "); draw_text(d, 34, 196, val, 66, fill=WHITEC); vw = text_w(val, 66)
        if ch:
            w = vw + 34 + 30; bw = int(text_w(ch, 36)) + 70
            d.rounded_rectangle((w, 146, w + bw, 204), 14, fill=col + (255,))
            tri = [(w + 16, 188), (w + 44, 188), (w + 30, 162)] if not down else [(w + 16, 162), (w + 44, 162), (w + 30, 188)]
            d.polygon(tri, fill=(255, 255, 255)); draw_text(d, w + 54, 190, ch, 36, fill=(255, 255, 255))
    _cache[key] = (im, col)
    if len(_cache) > 40: _cache.clear()
    return _cache[key]

def _chart_line(sp, p, col, H):
    CW, CH = PW - 68, 190; S = 2
    ch = Image.new("RGBA", (CW * S, CH * S), (0, 0, 0, 0)); d = ImageDraw.Draw(ch)
    s = [float(v) for v in sp["series"]]; lo, hi = min(s), max(s); rng = (hi - lo) or 1.0
    pad = 16 * S; X = lambda i: pad + (CW * S - 2 * pad) * i / (len(s) - 1); Y = lambda v: (CH * S - pad) - (CH * S - 2 * pad) * (v - lo) / rng
    for g in range(4):   # faint grid
        y = pad + (CH * S - 2 * pad) * g / 3; d.line((0, y, CW * S, y), fill=(255, 255, 255, 34), width=2)
    n = (len(s) - 1) * _ease(p); k = int(n); fr = n - k
    pts = [(X(i), Y(s[i])) for i in range(k + 1)]
    if k < len(s) - 1: pts.append((X(k) + (X(k + 1) - X(k)) * fr, Y(s[k]) + (Y(s[k + 1]) - Y(s[k])) * fr))
    if len(pts) >= 2:
        area = Image.new("RGBA", ch.size, (0, 0, 0, 0)); ad = ImageDraw.Draw(area)
        poly = pts + [(pts[-1][0], CH * S), (pts[0][0], CH * S)]; ad.polygon(poly, fill=col + (70,))
        ch.alpha_composite(area)
        d = ImageDraw.Draw(ch); d.line(pts, fill=col + (255,), width=9, joint="curve")
        for q in (pts[0], pts[-1]):
            pass
        ex, ey = pts[-1]
        for r, a in ((26, 55), (17, 120)): d.ellipse((ex - r, ey - r, ex + r, ey + r), fill=col + (a,))
        d.ellipse((ex - 11, ey - 11, ex + 11, ey + 11), fill=(255, 255, 255, 255))
    return ch.resize((CW, CH), Image.LANCZOS)

def _chart_bars(sp, p, H):
    CW, CH = PW - 68, (160 if sp.get("value") else 250); im = Image.new("RGBA", (CW, CH + 44), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    it = sp["items"]; vals = [abs(float(i[1])) for i in it]; mx = max(vals) or 1; n = len(it); gap = 18; bw = (CW - gap * (n - 1)) // n
    for j, i in enumerate(it):
        pj = _ease(p * 1.25 - j * 0.12); h = int((CH - 30) * vals[j] / mx * pj); x = j * (bw + gap)
        col = COLS.get(i[2] if len(i) > 2 else "gold", GOLDC)
        d.rounded_rectangle((x, CH - h, x + bw, CH), 10, fill=col + (255,))
        if pj > 0.55:
            H["draw_text"](d, x + bw / 2, CH - h - 8, (i[3] if len(i) > 3 else f"{i[1]:g}"), 28, anchor="m")
        lab = str(i[0]); sz = 24
        while H["text_w"](lab, sz) > bw + gap and sz > 16: sz -= 2
        H["draw_text"](d, x + bw / 2, CH + 34, lab, sz, fill=(210, 218, 232), anchor="m")
    return im

def _chart_ring(sp, p, col, H):
    S = 2; D = 210; im = Image.new("RGBA", (D * S, D * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc((14, 14, D * S - 14, D * S - 14), 0, 360, fill=(255, 255, 255, 50), width=26)
    pct = float(sp["percent"]) * _ease(p); d.arc((14, 14, D * S - 14, D * S - 14), -90, -90 + 360 * pct / 100, fill=col + (255,), width=26)
    im = im.resize((D, D), Image.LANCZOS); d2 = ImageDraw.Draw(im)
    H["draw_text"](d2, D // 2, D // 2 + 20, f"{pct:.0f}%".replace(".0", ""), 56, anchor="m")
    return im

def frame(fr, sp, a, p, H, root="."):
    """composite the infographic onto the 1920x1080 RGBA frame. H = {"draw_text", "text_w"} from the channel (its own fonts/scripts)."""
    base, col = _static(sp, H, root); im = base.copy(); d = ImageDraw.Draw(im)
    t = sp["type"]; y0 = 226 if (t == "line" or sp.get("value")) else 140
    if t == "line":
        im.alpha_composite(_chart_line(sp, p, col, H), (34, y0 + 4))
        if sp.get("data_kind") == "indicative":
            H["draw_text"](d, 34, PH - 18, sp.get("note", ""), 24, fill=(170, 182, 205))
        else:
            H["draw_text"](d, 34, PH - 18, sp.get("foot", ""), 24, fill=(170, 182, 205)) if sp.get("foot") else None
    elif t == "bars": im.alpha_composite(_chart_bars(sp, p, H), (34, y0 + 12))
    elif t == "ring":
        im.alpha_composite(_chart_ring(sp, p, col, H), (34, y0 + 6))
        H["draw_text"](d, 270, y0 + 110, sp.get("label", ""), 34)
    if a < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * max(0, a))))
    off = int((1 - _ease(min(1, a * 1.4))) * 60)
    fr.alpha_composite(im, (PX + off, PY))
