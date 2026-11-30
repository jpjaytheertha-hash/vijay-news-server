"""VNN – Vijay News Network: logo system (original design, Vijay 30 Nov 2026 rebrand).
Single source: this script writes every SVG (text as outlines from Inter 800, so the files need no font)
and renders the PNGs with rsvg-convert. Colours: crimson, charcoal, white.
    python3 branding/vnn/make_logo.py [out_dir]
"""
import os, sys, subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "export")
CRIMSON, CRIMSON_D, CHAR, WHITE, GREY = "#C8102E", "#9E0B22", "#1E2024", "#FFFFFF", "#B9BCC2"
FONTS = {w: TTFont(os.path.join(ROOT, "english", "fonts", f"inter-latin-{w}-normal.ttf")) for w in (800, 600)}

def text_path(s, size, x, y, weight=800, track=0.0):
    """SVG path data for string s, left baseline at (x, y), font size in px, extra tracking in em."""
    f = FONTS[weight]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    sc = size / upm; pen = SVGPathPen(gs); cx = 0.0
    for ch in s:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (sc, 0, 0, -sc, x + cx, y)))
        cx += gs[g].width * sc + track * size
    return pen.getCommands(), cx - track * size

def text_w(s, size, weight=800, track=0.0):
    return text_path(s, size, 0, 0, weight, track)[1]

def ink_box(s, size, weight=800):
    """Exact ink bounds (x0, top above baseline, x1) of the string's caps."""
    from fontTools.pens.boundsPen import BoundsPen
    f = FONTS[weight]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); sc = size / f["head"].unitsPerEm
    pen = BoundsPen(gs); cx = 0
    for ch in s:
        g = cmap[ord(ch)]; gs[g].draw(TransformPen(pen, (sc, 0, 0, sc, cx, 0))); cx += gs[g].width * sc
    x0, y0, x1, y1 = pen.bounds; return x0, y1, x1

# ---------------------------------------------------------------- building blocks
def vnn_block(x, y, h, fill=CRIMSON, ink=WHITE):
    """Crimson VNN block of height h at (x, y). Returns (svg, width). The right edge is cut at a slight
    forward angle (movement, 'always on'); a thin white rule under the letters = broadcast horizon."""
    size = h * 0.78; x0, top, x1 = ink_box("VNN", size); trk = -0.02
    tw = text_w("VNN", size, track=trk) - x0
    pad = h * 0.20; slant = h * 0.16; w = pad + tw + pad + slant * 0.55
    base = y + h / 2 + top / 2 - h * 0.045
    d, _ = text_path("VNN", size, x + pad - x0, base, track=trk)
    body = (f'<path d="M{x},{y}H{x + w}L{x + w - slant},{y + h}H{x}Z" fill="{fill}"/>'
            f'<path d="{d}" fill="{ink}"/>'
            f'<rect x="{x + pad}" y="{base + h * 0.075:.2f}" width="{tw:.2f}" height="{h * 0.035:.2f}" fill="{ink}" opacity="0.9"/>')
    return body, w

def tag_block(x, y, h, label, fill, ink, slant_in=True):
    """Language tab beside the VNN block (same height, parallel slant)."""
    size = h * 0.40; trk = 0.14; tw = text_w(label, size, 800, trk)
    slant = h * 0.16; pad = h * 0.30
    x_l = x - slant * 0.45 + h * 0.06   # tuck under the slanted edge with a hairline gap
    w = slant + pad + tw + pad
    d, _ = text_path(label, size, x_l + slant + pad * 0.85, y + h / 2 + size * 0.36, 800, trk)
    poly = f'M{x_l + slant},{y}H{x_l + w}V{y + h}H{x_l}Z'
    return f'<path d="{poly}" fill="{fill}"/><path d="{d}" fill="{ink}"/>', x_l + w - x

def svg(w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">'
            f'<title>VNN – Vijay News Network</title>{b}{body}</svg>')

# ---------------------------------------------------------------- the marks
def primary(scheme="dark"):
    h = 200; body, w = vnn_block(0, 0, h); return svg(w, h, body)

def full_lockup(scheme="dark"):
    """VNN block over 'VIJAY NEWS NETWORK' (tracked caps, width-matched)."""
    h = 200; blk, w = vnn_block(0, 0, h)
    ink = WHITE if scheme == "dark" else CHAR
    label = "VIJAY NEWS NETWORK"; trk = 0.12; size = 40
    tw = text_w(label, size, 600, trk); size = size * (w - 8) / tw; tw = text_w(label, size, 600, trk)
    ty = h + 30 + size * 0.73
    d, _ = text_path(label, size, (w - tw) / 2, ty, 600, trk)
    return svg(w, ty + size * 0.30, blk + f'<path d="{d}" fill="{ink}"/>')

def lang_lockup(lang, scheme="dark"):
    h = 200; blk, w = vnn_block(0, 0, h)
    fill, ink = (WHITE, CHAR) if scheme == "dark" else (CHAR, WHITE)
    tb, tw = tag_block(w, 0, h, lang, fill, ink)
    return svg(w + tw, h, blk + tb)

def lang_full(lang, scheme="dark"):
    """Language lockup with 'VIJAY NEWS NETWORK' underneath (slates)."""
    h = 200; blk, w = vnn_block(0, 0, h)
    fill, ink = (WHITE, CHAR) if scheme == "dark" else (CHAR, WHITE)
    tb, tw = tag_block(w, 0, h, lang, fill, ink); W = w + tw
    label = "VIJAY NEWS NETWORK"; trk = 0.16; size = 46
    ltw = text_w(label, size, 600, trk); size = size * (W - 6) / ltw   # width-matched to the lockup
    ty = h + 30 + size * 0.73
    d, _ = text_path(label, size, 2, ty, 600, trk)
    sub = WHITE if scheme == "dark" else CHAR
    return svg(W, ty + size * 0.3, blk + tb + f'<path d="{d}" fill="{sub}"/>')

def icon(scheme="crimson", label=None):
    """Square icon (YouTube / social profile; content kept inside the centre circle)."""
    S = 1000; bg = CRIMSON if scheme == "crimson" else CHAR
    size = 330; x0, top, x1 = ink_box("VNN", size); trk = -0.02; tw = text_w("VNN", size, track=trk) - x0
    by = S / 2 + top / 2 - (40 if label else 10)
    d, _ = text_path("VNN", size, (S - tw) / 2 - x0, by, track=trk)
    body = f'<rect width="{S}" height="{S}" fill="{bg}"/><path d="{d}" fill="{WHITE}"/>'
    body += f'<rect x="{(S - tw) / 2}" y="{by + 30}" width="{tw}" height="12" fill="{WHITE}" opacity="0.9"/>'
    if label:
        ls = 62; ltw = text_w(label, ls, 800, 0.2)
        d2, _ = text_path(label, ls, (S - ltw) / 2, by + 125, 800, 0.2)
        body += f'<path d="{d2}" fill="{WHITE}"/>'
    return svg(S, S, body)

def wide(lang=None, scheme="dark"):
    """16:9 1920x1080 transparent canvas, lockup centred (for video overlays/slates)."""
    inner = lang_full(lang, scheme) if lang else full_lockup(scheme)
    vb = inner.split('viewBox="')[1].split('"')[0].split(); iw, ih = float(vb[2]), float(vb[3])
    W, H = 1920, 1080; sc = min(1100 / iw, 520 / ih); body = inner.split('</title>', 1)[1].rsplit('</svg>', 1)[0]
    return svg(W, H, f'<g transform="translate({(W - iw * sc) / 2:.1f},{(H - ih * sc) / 2:.1f}) scale({sc:.4f})">{body}</g>')

def bug(lang):
    """Small corner bug master (on-air top-left): VNN + language tab, dark-background colours."""
    return lang_lockup(lang, "dark")

# ---------------------------------------------------------------- export
def render(svg_text, name, width=None):
    p = os.path.join(OUT, name + ".svg"); open(p, "w").write(svg_text)
    png = os.path.join(OUT, name + ".png")
    cmd = ["rsvg-convert", p, "-o", png] + (["-w", str(width)] if width else [])
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for sch in ("dark", "light"):
        render(primary(sch), f"vnn_primary_{sch}", 1600)
        render(full_lockup(sch), f"vnn_lockup_network_{sch}", 2000)
        for L in ("KANNADA", "ENGLISH"):
            render(lang_lockup(L, sch), f"vnn_{L.lower()}_{sch}", 2400)
            render(lang_full(L, sch), f"vnn_{L.lower()}_network_{sch}", 2400)
            render(wide(L, sch), f"vnn_{L.lower()}_16x9_{sch}")
        render(wide(None, sch), f"vnn_16x9_{sch}")
    render(icon("crimson"), "vnn_icon_1x1", 1000); render(icon("charcoal"), "vnn_icon_1x1_charcoal", 1000)
    for L in ("KANNADA", "ENGLISH"):
        render(icon("crimson", L), f"vnn_icon_1x1_{L.lower()}", 1000)
        render(bug(L), f"vnn_bug_{L.lower()}", 320)          # small corner-bug size (~320 px wide)
        render(bug(L), f"vnn_bug_{L.lower()}_master", 2400)  # same design, large master used by the renderers
    print("written to", OUT)
