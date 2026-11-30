"""VNN – Vijay News Network: logo system generator (vector master -> SVG + PNG).

Run once on a dev machine (needs: pip install uharfbuzz fonttools cairosvg). The renders in GitHub Actions do NOT
run this – they load the committed PNG masters through kannada/brand.py and english/brand.py.

  python3 branding/vnn/build_logo.py          -> branding/vnn/out/...

Colours (Vijay, 30 Nov 2026: "keep crimson red, charcoal and white"):
  red #E11D2E   navy #102452   gold #F5B70A   white #FFFFFF (the channel's current on-screen colours)
Type: Inter ExtraBold / SemiBold (OFL), text converted to outlines so the SVGs need no font.
"""
import os, io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "..", "kannada", "fonts")
OUT = os.path.join(HERE, "out")
# Vijay, 30 Nov 11:06: "use the same colour combination as we currently have" – the bulletin's red, gold, navy, white
CRIMSON, CRIMSON_D, CHARCOAL, WHITE, GOLD = "#E11D2E", "#960612", "#102452", "#FFFFFF", "#F5B70A"

_fonts = {}
def _font(w):
    if w not in _fonts:
        p = os.path.join(FONTS, f"inter-latin-{w}-normal.ttf")
        blob = hb.Blob.from_file_path(p); face = hb.Face(blob); f = hb.Font(face)
        tt = TTFont(p); _fonts[w] = (f, tt, tt["head"].unitsPerEm, tt["OS/2"].sCapHeight)
    return _fonts[w]

def text_path(s, w, cap, x, base, track=0.0, fill=WHITE):
    """Shaped text as one SVG <path>. cap = cap height in px, x = left, base = baseline y, track = em fraction."""
    f, tt, upem, caph = _font(w)
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": True})
    sc = cap / caph; gs = tt.getGlyphSet(); order = tt.getGlyphOrder()
    pen = SVGPathPen(gs); cx = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        g = order[info.codepoint]
        tp = TransformPen(pen, (sc, 0, 0, -sc, x + (cx + pos.x_offset) * sc, base))
        gs[g].draw(tp); cx += pos.x_advance + track * upem
    return f'<path d="{pen.getCommands()}" fill="{fill}"/>', (cx - track * upem) * sc

def text_w(s, w, cap, track=0.0):
    return text_path(s, w, cap, 0, 0, track)[1]

def svg(W, H, body, bg=None):
    b = f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}{body}</svg>'

# ------------------------------------------------------------------ building blocks (return svg body, width, height)
def block_vnn(cap, pad_x=None, pad_y=None, fill=CRIMSON, txt=WHITE):
    """Crimson block with white VNN – the primary mark."""
    pad_x = cap * .42 if pad_x is None else pad_x; pad_y = cap * .36 if pad_y is None else pad_y
    tw = text_w("VNN", 800, cap, -0.02)
    W, H = tw + 2 * pad_x, cap + 2 * pad_y
    t, _ = text_path("VNN", 800, cap, pad_x, pad_y + cap, -0.02, txt)
    return f'<rect width="{W:.1f}" height="{H:.1f}" fill="{fill}"/>{t}', W, H

def icon(size=1000, radius=0.0, edition=None):
    """Square icon: crimson field, white VNN, charcoal base band (broadcast 'lower third' motif).
    edition='KANNADA'/'ENGLISH' writes the language in the band (profile pictures)."""
    S = size; band = S * (.24 if edition else .17)
    cap = S * .30; tw = text_w("VNN", 800, cap, -0.02)
    if tw > S * .80: cap *= S * .80 / tw; tw = S * .80
    area = S - band; base = area / 2 + cap / 2
    t, _ = text_path("VNN", 800, cap, (S - tw) / 2, base, -0.02)
    rx = f' rx="{S*radius:.1f}"' if radius else ""
    clip = f'<clipPath id="r"><rect width="{S}" height="{S}"{rx}/></clipPath>' if radius else ""
    g0, g1 = (f'<g clip-path="url(#r)">', "</g>") if radius else ("", "")
    ed = ""
    if edition:
        ec = band * .30; ew = text_w(edition, 800, ec, 0.16)
        if ew > S * .50: ec *= S * .50 / ew; ew = S * .50          # stays inside a circular crop (YouTube profile)
        e, _ = text_path(edition, 800, ec, (S - ew) / 2, area + band * .42 + ec / 2, 0.16, GOLD)
        ed = e
    rule = f'<rect x="{S*.5-S*.06:.1f}" y="{area - S*.012:.1f}" width="{S*.12:.1f}" height="{S*.012:.1f}" fill="{WHITE}"/>' if not edition else ""
    rule = f'<rect x="{S*.5-S*.16:.1f}" y="{base + cap*.20:.1f}" width="{S*.32:.1f}" height="{S*.018:.1f}" fill="{GOLD}"/>'
    body = (f'<defs>{clip}</defs>{g0}<rect width="{S}" height="{area:.1f}" fill="{CRIMSON}"/>{rule}'
            f'<rect y="{area:.1f}" width="{S}" height="{band:.1f}" fill="{CHARCOAL}"/>{t}{ed}{g1}')
    return body, S, S

def bug(cap, edition=None, dark=True):
    """Corner bug / language lockup: [VNN crimson][EDITION charcoal]. Without edition: just the VNN block."""
    b, bw, bh = block_vnn(cap)
    if not edition: return b, bw, bh
    ec = cap * .50; ew = text_w(edition, 800, ec, 0.14); px = cap * .42
    e, _ = text_path(edition, 800, ec, bw + px, bh / 2 + ec / 2, 0.14, GOLD)
    W = bw + ew + 2 * px
    return (f'<rect x="{bw:.1f}" width="{W-bw:.1f}" height="{bh:.1f}" fill="{CHARCOAL}"/>{b}{e}'), W, bh

def full(cap, edition=None, dark=True):
    """Full lockup for slates: VNN block (+ edition block) and VIJAY NEWS NETWORK underneath, same width."""
    b, bw, bh = bug(cap, edition, dark)
    fg = WHITE if dark else CHARCOAL
    # the name is set at a fixed, modest tracking and SIZED so it spans exactly the lockup width
    n = "VIJAY NEWS NETWORK"; tr = 0.12
    nc = cap * .22 * bw / text_w(n, 600, cap * .22, tr); gap = max(cap * .30, nc * .9)
    nt, _ = text_path(n, 600, nc, 0, bh + gap + nc, tr, fg)
    rule = f'<rect y="{bh + gap * .42:.1f}" width="{bw:.1f}" height="{max(2, cap*.03):.1f}" fill="{GOLD}"/>'
    return b + rule + nt, bw, bh + gap + nc + nc * .08

# ------------------------------------------------------------------ export helpers
def place(body, w, h, W, H, scale=1.0, bg=None, cx=None, cy=None):
    cx = W / 2 if cx is None else cx; cy = H / 2 if cy is None else cy
    x, y = cx - w * scale / 2, cy - h * scale / 2
    return svg(W, H, f'<g transform="translate({x:.1f},{y:.1f}) scale({scale:.4f})">{body}</g>', bg)

def save(name, s, png_w=None):
    os.makedirs(os.path.dirname(os.path.join(OUT, name)), exist_ok=True)
    open(os.path.join(OUT, name + ".svg"), "w").write(s)
    if png_w is None:   # default: 2x the design size, so big on-screen uses stay crisp
        import re as _r; png_w = int(2 * float(_r.search(r'viewBox="0 0 ([0-9.]+)', s).group(1)))
    png = cairosvg.svg2png(bytestring=s.encode(), output_width=png_w)
    open(os.path.join(OUT, name + ".png"), "wb").write(png)

def tight(body, w, h, pad=0):
    return svg(w + 2 * pad, h + 2 * pad, f'<g transform="translate({pad},{pad})">{body}</g>')

if __name__ == "__main__":
    DARK, LIGHT = "#0E0F12", "#F4F4F2"
    # --- masters used by brand.py at render time (transparent, tight, high-res)
    save("masters/icon", tight(*icon(1024)), 1024)
    save("masters/icon_rounded", tight(*icon(1024, .14)), 1024)
    for ed in ("KANNADA", "ENGLISH"):
        save(f"masters/icon_{ed.lower()}", tight(*icon(1024, 0, ed)), 1024)
        for dk in (True, False):
            tag = "dark" if dk else "light"
            save(f"masters/bug_{ed.lower()}", tight(*bug(200, ed)), None)
            save(f"masters/full_{ed.lower()}_{tag}", tight(*full(200, ed, dk)), None)
    save("masters/primary", tight(*bug(200)), None)
    for dk in (True, False):
        save(f"masters/full_{'dark' if dk else 'light'}", tight(*full(200, None, dk)), None)

    # --- delivery set: transparent PNG + SVG, light & dark, 1:1, 16:9, corner bug
    sets = {"vnn": None, "vnn_kannada": "KANNADA", "vnn_english": "ENGLISH"}
    for nm, ed in sets.items():
        for dk, bg in ((True, DARK), (False, LIGHT)):
            tag = "dark" if dk else "light"
            fb, fw, fh = full(200, ed, dk)
            save(f"{nm}/{nm}_lockup_{tag}_transparent", tight(fb, fw, fh, 20))
            save(f"{nm}/{nm}_1x1_{tag}", place(fb, fw, fh, 1080, 1080, 900 / max(fw, fh * 1.2) * (0.8), bg), 1080)
            save(f"{nm}/{nm}_16x9_{tag}", place(fb, fw, fh, 1920, 1080, 1100 / fw, bg), 1920)
        bb, bw, bh = bug(200, ed)
        save(f"{nm}/{nm}_cornerbug_transparent", tight(bb, bw, bh), None)
        save(f"{nm}/{nm}_cornerbug_64px", tight(bb, bw, bh), int(bw * 64 / bh))
    ib, iw, ih = icon(1024)
    save("vnn/vnn_icon_square", tight(ib, iw, ih), 1024)
    save("vnn/vnn_icon_square_rounded", tight(*icon(1024, .14)), 1024)
    for ed in ("KANNADA", "ENGLISH"):
        save(f"vnn_{ed.lower()}/vnn_{ed.lower()}_icon_square", tight(*icon(1024, 0, ed)), 1024)
    print("written to", OUT)


# ------------------------------------------------------------------ YouTube banners + profile pictures (PIL, Kannada text)
def channel_art():
    from PIL import ImageDraw, ImageFont, ImageFilter
    F = lambda n, s: ImageFont.truetype(os.path.join(FONTS, n), s, layout_engine=ImageFont.Layout.RAQM)
    CR, CH = (225, 29, 46), (16, 36, 82)
    KN = lambda ch: "\u0c80" <= ch <= "\u0cff" or ch in "\u200c\u200d"
    def mixed(d, xy, text, size, bold, fill, anchor="ms"):
        """Kannada runs in Noto Sans Kannada, everything else (digits, x, bullets, |) in Inter – one baseline."""
        fk = F("NotoSansKannada-700.ttf" if bold else "NotoSansKannada-400.ttf", size)
        fl = F("inter-latin-800-normal.ttf" if bold else "inter-latin-400-normal.ttf", size)
        runs = []
        for ch in text:
            k = KN(ch) if ch != " " else (runs[-1][0] if runs else False)
            if runs and runs[-1][0] == k: runs[-1][1] += ch
            else: runs.append([k, ch])
        tot = sum((fk if k else fl).getlength(t) for k, t in runs)
        x = xy[0] - tot / 2 if anchor == "ms" else xy[0]
        for k, t in runs:
            f = fk if k else fl; d.text((x, xy[1]), t, font=f, fill=fill, anchor="ls"); x += f.getlength(t)
    def banner(ed, line1, line2, f1, f2, path):
        W, H = 2560, 1440
        im = Image.new("RGB", (W, H), (8, 18, 44)); d = ImageDraw.Draw(im)
        # quiet broadcast background: charcoal field, crimson band low-left, thin crimson rules
        for k in range(0, H, 6): d.line((0, k, W, k), fill=(10, 21 + (k % 12 == 0), 50))
        d.polygon([(0, 960), (1150, 960), (1030, 1440), (0, 1440)], fill=(150, 6, 18))
        d.polygon([(1150, 960), (W, 960), (W, 972), (1147, 972)], fill=(245, 183, 10))
        d.rectangle((0, 466, W, 470), fill=(16, 36, 82))
        # safe area 1546 x 423 centred: x 507..2053, y 508..931
        lk = Image.open(os.path.join(OUT, f"masters/full_{ed}_dark.png")).convert("RGBA")
        h = 228; lk = lk.resize((int(lk.width * h / lk.height), h), Image.LANCZOS)
        x0 = (W - lk.width) // 2; im.paste(lk, (x0, 532), lk)
        mixed(d, (W // 2, 835), line1, 52, True, (255, 255, 255))
        mixed(d, (W // 2, 897), line2, 38, False, (245, 183, 10))
        im.save(path, quality=92)
    os.makedirs(os.path.join(OUT, "youtube"), exist_ok=True)
    banner("kannada", "ವಿಜಯ್ ನ್ಯೂಸ್ ನೆಟ್‌ವರ್ಕ್ • 24x7 ಕನ್ನಡ ನ್ಯೂಸ್ ಲೈವ್", "ರಾಜ್ಯ  |  ದೇಶ  |  ವಿದೇಶ  |  ಕ್ರೀಡೆ  |  ಸಿನಿಮಾ  |  ಟೆಕ್",
           F("NotoSansKannada-700.ttf", 56), F("NotoSansKannada-400.ttf", 40), os.path.join(OUT, "youtube/vnn_kannada_banner_2560x1440.jpg"))
    banner("english", "India & the World  •  LIVE 24x7", "National  |  World  |  Business  |  Sports  |  Cinema  |  Tech",
           F("inter-latin-800-normal.ttf", 56), F("inter-latin-400-normal.ttf", 40), os.path.join(OUT, "youtube/vnn_english_banner_2560x1440.jpg"))
    for ed in ("kannada", "english"):   # profile picture: square icon, edition in the band (YouTube shows it as a circle)
        ic = Image.open(os.path.join(OUT, f"masters/icon_{ed}.png")).convert("RGB").resize((800, 800), Image.LANCZOS)
        ic.save(os.path.join(OUT, f"youtube/vnn_{ed}_profile_800.png"))
    # safe-area check overlay (not for upload)
    for ed in ("kannada", "english"):
        b = Image.open(os.path.join(OUT, f"youtube/vnn_{ed}_banner_2560x1440.jpg")).convert("RGB"); d = ImageDraw.Draw(b)
        d.rectangle((507, 508, 2053, 931), outline=(0, 255, 0), width=4)                # all devices
        d.rectangle((0, 508, 2560, 931), outline=(255, 255, 0), width=2)                # desktop max
        b.resize((1280, 720)).save(os.path.join(OUT, f"youtube/_check_{ed}_banner_safe_area.jpg"))
    # circle-crop check of the profile picture
    from PIL import ImageChops
    for ed in ("kannada", "english"):
        p = Image.open(os.path.join(OUT, f"youtube/vnn_{ed}_profile_800.png")).convert("RGBA")
        m = Image.new("L", p.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 799, 799), fill=255)
        c = Image.new("RGBA", p.size, (255, 255, 255, 255)); c.paste(p, (0, 0), m); c.save(os.path.join(OUT, f"youtube/_check_{ed}_profile_circle.png"))

if __name__ == "__main__":
    channel_art(); print("channel art done")
