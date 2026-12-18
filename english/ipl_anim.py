"""VNN English IPL animated 3D reel card (9:16, 1080x1920) - Vijay, 17 Dec 2026: "VNN graphics … add animation, text labels so
viewers understand without audio, 3D rich look … try IPL". Same IPL identity as ipl_card.py (navy-azure + gold + flame),
now with motion: photo panel slides in with a soft 3D shadow, gold numeral counts up with an extruded 3D look and a pop,
raised glossy chips and a flame ribbon with a light glint, slow parallax push-in. Everything is labelled on screen.

build_reel(out_mp4, photo, crop, tag, head, sub, num, num_suffix, chips, ribbon, credit, dur=8)
  photo = the sourced OFFICIAL still (X / iplt20.com) cropped to the player only (text-free); never AI, never a broadcaster."""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/mnt/user-data/uploads/VijayNews/vijay-news/shorts/ipl"); sys.path.insert(0, HERE)
import ipl_card as C
import brand
W, H = 1080, 1920
FD = os.path.join(HERE, "fonts")
INTER = os.path.join(FD, "inter-latin-800-normal.ttf"); INTER6 = os.path.join(FD, "inter-latin-600-normal.ttf"); BEB = os.path.join(FD, "bebas-neue-latin-400-normal.ttf")
F = lambda s, p=INTER: ImageFont.truetype(p, s)
GOLD, GOLD2, FLAME, WHITE = C.GOLD, C.GOLD2, C.FLAME, C.WHITE


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def back(x):   # overshoot pop
    x = max(0.0, min(1.0, x)); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def panel(w, h, r, top=(34, 62, 130), bot=(8, 18, 46), alpha=240, pad=30):
    out = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((pad, pad + 12, pad + w, pad + h + 12), r, fill=(0, 0, 0, 160))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    g = np.linspace(0, 1, h)[:, None, None]
    body = np.repeat((np.array(top, np.float32) * (1 - g) + np.array(bot, np.float32) * g), w, 1).astype(np.uint8)
    b = Image.fromarray(body, "RGB").convert("RGBA"); m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=alpha); b.putalpha(m)
    d = ImageDraw.Draw(b, "RGBA"); d.rounded_rectangle((1, 1, w - 2, h - 2), r, outline=(255, 228, 150, 70), width=2)
    d.line((r, 3, w - r, 3), fill=(255, 255, 255, 130), width=2); d.line((r, h - 3, w - r, h - 3), fill=(0, 0, 0, 100), width=2)
    out.alpha_composite(b, (pad, pad)); return out


def extruded_text(s, font, depth=14, top=GOLD2, bot=(235, 150, 20), side=(120, 62, 0), glow=FLAME):
    """3D numeral: stacked dark-gold copies for depth + gradient face + glow. Returns RGBA tight image and (face offset)."""
    d0 = ImageDraw.Draw(Image.new("L", (4, 4))); bb = d0.textbbox((0, 0), s, font=font, anchor="ls")
    w, h = bb[2] - bb[0] + depth + 80, bb[3] - bb[1] + depth + 80; ox, oy = 40 - bb[0], 40 - bb[1]
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).text((ox, oy), s, font=font, fill=255, anchor="ls")
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gl = Image.new("RGBA", (w, h), glow + (0,)); gl.putalpha(mask.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.8))); out.alpha_composite(gl)
    for k in range(depth, 0, -1):
        t = k / depth; col = tuple(int(side[i] * (0.6 + 0.4 * t)) for i in range(3))
        layer = Image.new("RGBA", (w, h), col + (255,)); m2 = Image.new("L", (w, h), 0); m2.paste(mask, (k, k)); layer.putalpha(m2); out.alpha_composite(layer)
    arr = np.linspace(0, 1, h)[:, None, None]; row = (np.array(top, np.float32) * (1 - arr) + np.array(bot, np.float32) * arr).astype(np.uint8)
    face = Image.fromarray(np.repeat(row, w, 1), "RGB").convert("RGBA"); face.putalpha(mask); out.alpha_composite(face)
    return out


def build_reel(out_mp4, photo, crop, tag, head, sub, num, num_suffix, chips, ribbon, credit, handle="@VNNmedia", dur=8.0, fps=25, cutout=None, ring=((205, 30, 55), (30, 70, 190))):
    import cv2
    # ---- static background (parallax layer) ----
    bg = C.blue_base(W, H)
    base_np = np.array(bg.convert("RGB"))
    # ---- player panel ----
    if cutout:
        # Vijay, 17 Dec 22:43 "the players image is looking like very poor skilled photo editor": no hard-edged duotone rectangle.
        # The sourced OFFICIAL photo is cut out (rembg), kept in natural colour, and lit like the rest of the card:
        # blue-gold glow behind, soft contact shadow, thin rim light on the edge, the bottom fading into the card.
        pl = Image.open(cutout).convert("RGBA"); TW = 560; sc = TW / pl.width; pl = pl.resize((TW, int(pl.height * sc)), Image.LANCZOS)
        px, py = (W - pl.width) // 2, 465          # 18 Dec: centred and fully visible (official handles: face is the hero, never cropped/covered; right edge = Reels/Shorts buttons)
        al = pl.getchannel("A")
        rgb = np.array(pl.convert("RGB"), np.float32)
        rgb = cv2.bilateralFilter(rgb, 7, 28, 7)                                   # retouch: smooth skin grain, keep edges
        rgb = np.where(rgb > 190, 190 + (rgb - 190) * 0.45, rgb)                    # tame blown highlights (left cheek glow)
        # light-matching grade: scene is cool IPL night with a gold kicker -> cool the shadows, warm the highlights, keep skin natural
        lum = rgb.mean(2, keepdims=True) / 255.0
        rgb = rgb * (1 + (0.5 - lum) * 0.0) + (1 - lum) * np.array([-4, 4, 26], np.float32) * 0.9            # blue lift in the shadows
        rgb = rgb + np.clip(lum - 0.55, 0, 1) * np.array([14, 8, -6], np.float32)                           # warm highlights
        # edge light-wrap: the card's blue spills over the silhouette edge by a few px, so the person sits IN the scene
        edge = np.array(al, np.float32) / 255; edge_in = cv2.GaussianBlur(edge, (0, 0), 6); wrap = np.clip(1 - edge_in * 1.0, 0, 1) * (edge > 0.02)
        wrap = np.clip(wrap * 1.8, 0, 1)[..., None]
        xs = np.linspace(0, 1, rgb.shape[1], dtype=np.float32)[None, :, None]
        rgb = rgb * (1 - 0.4 * wrap) + wrap * 0.4 * (np.array([70, 120, 235], np.float32) * (1 - xs) + np.array([255, 196, 110], np.float32) * xs)
        # fall into shadow toward the bottom (collar sinks into the card instead of a cut line)
        ys = np.linspace(0, 1, rgb.shape[0], dtype=np.float32)[:, None, None]; rgb = rgb * (1 - 0.65 * np.clip((ys - 0.62) / 0.38, 0, 1) ** 1.3)
        pl = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB").convert("RGBA"); pl.putalpha(al)
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        cx_, cy_ = W // 2, py + 450
        gd.ellipse((cx_ - 440, cy_ - 440, cx_ + 440, cy_ + 440), fill=ring[0] + (235,)); gd.ellipse((cx_ - 365, cy_ - 365, cx_ + 365, cy_ + 365), fill=ring[1] + (255,))
        gd.ellipse((cx_ - 310, cy_ - 310, cx_ + 310, cy_ + 310), fill=(255, 255, 255, 22)); gd.ellipse((cx_ - 440, cy_ - 440, cx_ + 440, cy_ + 440), outline=(255, 214, 120, 210), width=5)
        gd.ellipse((cx_ - 20, cy_ + 120, cx_ + 20, cy_ + 160), fill=(0, 0, 0, 0))
        pnl.alpha_composite(glow.filter(ImageFilter.GaussianBlur(2)))
        full = Image.new("RGBA", (W, H), (0, 0, 0, 0)); full.alpha_composite(pl, (px, py))
        fa = np.array(full.getchannel("A"), np.float32)
        sh = Image.new("RGBA", (W, H), (0, 0, 10, 0)); sh.putalpha(Image.fromarray(fa.astype(np.uint8)).filter(ImageFilter.GaussianBlur(24)).point(lambda v: int(v * 0.7)))
        pnl.alpha_composite(sh, (-22, 18))
        rim = Image.fromarray(fa.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
        rim_a = np.clip(fa - np.array(Image.fromarray(fa.astype(np.uint8)).filter(ImageFilter.MinFilter(9)), np.float32), 0, 255)
        rl = Image.new("RGBA", (W, H), (150, 200, 255, 0)); rl.putalpha(Image.fromarray(rim_a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)).point(lambda v: int(v * 0.8)))
        pnl.alpha_composite(full); pnl.alpha_composite(rl)
        fade = np.ones((H, 1), np.float32); y0 = 1060; fade[y0:1330, 0] = np.linspace(1, 0, 270) ** 1.2; fade[1330:, 0] = 0
        pnl.putalpha(Image.fromarray((np.array(pnl.getchannel("A"), np.float32) * fade).astype(np.uint8)))
    else:
        # ---- photo panel (diagonal, duotone, 3D shadow) ----
        stx, sbx = 640, 500
        ph = Image.open(photo).convert("RGB").crop(crop); sc = 640 / ph.width; ph = ph.resize((int(ph.width * sc), int(ph.height * sc)), Image.LANCZOS)
        duo = C.apply_duotone(ph, C.DEEP, (235, 244, 255))
        mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon([(stx, 400), (W, 400), (W, 1280), (sbx, 1280)], fill=255)
        pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); px = W - duo.width + 20; py = 520 - 0
        fade = np.ones((duo.height, 1), np.float32); n = int(duo.height * 0.2); fade[-n:, 0] = np.linspace(1, 0, n)
        pa = Image.fromarray((np.array(Image.new("L", duo.size, 255), np.float32) * fade).astype(np.uint8))
        tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); tmp.paste(duo.convert("RGBA"), (px, 1280 - duo.height), pa)
        tmp.putalpha(Image.fromarray(np.minimum(np.array(tmp.getchannel("A")), np.array(mask))))
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sm = tmp.getchannel("A").filter(ImageFilter.GaussianBlur(26)); shadow.paste((0, 0, 20, 190), (-18, 22), sm)
        pnl.alpha_composite(shadow); pnl.alpha_composite(tmp)
        seam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); C.seam_line(seam, (stx, 400), (sbx, 1280))
        pnl.alpha_composite(seam)
    # ---- static texts ----
    logo = brand.full(84); top_l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); top_l.alpha_composite(logo.convert("RGBA"), (36, 34))
    tf = F(32); tw = int(ImageDraw.Draw(Image.new("L", (4, 4))).textlength(tag, font=tf)) + 54
    tagc = panel(tw, 58, 14, top=(20, 40, 92), bot=(6, 14, 38), pad=14); ImageDraw.Draw(tagc).text((14 + tw // 2, 14 + 29), tag, font=tf, fill=GOLD2, anchor="mm")
    hl = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    for li, ln_ in enumerate(head.split("|")): C.glow_text(hl, (56, 150 + li * 104), ln_, F(84), WHITE, (120, 170, 255), glow_radius=8)
    ImageDraw.Draw(hl).text((60, 150 + (len(head.split("|"))) * 104 + 4), sub, font=F(40, INTER6), fill=(205, 220, 255))
    chip_imgs = []
    for txt, col in chips:
        f = F(36); w_ = int(ImageDraw.Draw(Image.new("L", (4, 4))).textlength(txt, font=f)) + 60
        top = (255, 80, 94) if col == "red" else (34, 62, 130); bot = (176, 14, 34) if col == "red" else (8, 18, 46)
        c = panel(w_, 68, 16, top=top, bot=bot, alpha=250, pad=16); ImageDraw.Draw(c).text((16 + w_ // 2, 16 + 34), txt, font=f, fill=WHITE, anchor="mm"); chip_imgs.append(c)
    # ribbon with glint
    rb = Image.new("RGBA", (W, 128), (0, 0, 0, 0)); ImageDraw.Draw(rb).polygon([(0, 28), (W, 0), (W, 128), (0, 128)], fill=FLAME + (240,))
    ImageDraw.Draw(rb).line([(0, 30), (W, 2)], fill=(255, 210, 160, 200), width=3)
    C.glow_text(rb, (W // 2, 76), ribbon, F(44), WHITE, (130, 30, 0), glow_radius=6, anchor="mm")
    rb_a = np.array(rb.getchannel("A"), np.float32) / 255
    foot = Image.new("RGBA", (W, 80), (0, 0, 0, 0)); fd = ImageDraw.Draw(foot)
    fd.text((36, 50), handle, font=F(34), fill=GOLD2, anchor="ls"); fd.text((W - 36, 50), credit, font=F(26, INTER6), fill=(220, 228, 245), anchor="rs")
    # numeral pieces
    big = F(330, BEB); sfx = extruded_text(num_suffix, F(120, BEB), depth=8)
    n_end = float(num); dec = len(str(num).split(".")[1]) if "." in str(num) else 0
    n_frames = int(dur * fps)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    gx = np.arange(W, dtype=np.float32)[None, :]; gy = np.arange(128, dtype=np.float32)[:, None]
    for fi in range(n_frames):
        t = fi / fps
        z = 1.0 + 0.045 * min(1, t / dur); M = np.array([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]], np.float32)
        fr = Image.fromarray(cv2.warpAffine(base_np, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)).convert("RGBA")
        # photo panel slides in from the right, then floats
        a = ease((t - 0.1) / 0.8); fl = 6 * np.sin(2 * np.pi * t / 3.4) if a >= 1 else 0
        p2 = pnl.copy(); p2.putalpha(p2.getchannel("A").point(lambda v, a=a: int(v * a)))
        fr.alpha_composite(p2, (0, int(fl) + int((1 - a) * 160)))
        fr.alpha_composite(top_l)
        a1 = ease((t - 0.3) / 0.5); tc = tagc.copy(); tc.putalpha(tc.getchannel("A").point(lambda v, a=a1: int(v * a))); fr.alpha_composite(tc, (W - tw - 14 - 40, 28 + int((1 - a1) * -30)))
        a2 = ease((t - 0.5) / 0.6); h2 = hl.copy(); h2.putalpha(h2.getchannel("A").point(lambda v, a=a2: int(v * a))); fr.alpha_composite(h2, (int((1 - a2) * -120), 50))
        # chips
        tot_w = sum(c.width - 32 for c in chip_imgs) + 14 * (len(chip_imgs) - 1); cx0 = (W - tot_w) // 2
        for j, c in enumerate(chip_imgs):
            aj = ease((t - (0.9 + 0.25 * j)) / 0.45)
            if aj > 0:
                cc = c.copy(); cc.putalpha(cc.getchannel("A").point(lambda v, a=aj: int(v * a))); fr.alpha_composite(cc, (cx0 - 16, 1545 - 16 + int((1 - aj) * 60)))
            cx0 += c.width - 32 + 14
        # price numeral: counts up 1.3 s -> 2.4 s with a pop at the end
        k = ease((t - 1.3) / 1.1); val = n_end * k
        txt = f"{val:.{dec}f}" if dec else f"{int(round(val))}"
        pop = 1.0
        nw_ = int(ImageDraw.Draw(Image.new('L', (4, 4))).textlength(f'{n_end:.{dec}f}' if dec else f'{int(round(n_end))}', font=big)) + 20; nx0 = (W - (nw_ + sfx.width)) // 2 - 20
        if t > 2.4: pop = 1 + 0.10 * max(0, 1 - (t - 2.4) / 0.35) * np.sin((t - 2.4) * 18)
        num_img = extruded_text(txt, big, depth=18)
        if t > 1.2:
            if pop != 1.0: num_img = num_img.resize((int(num_img.width * pop), int(num_img.height * pop)), Image.LANCZOS)
            an = ease((t - 1.2) / 0.3); num_img.putalpha(num_img.getchannel("A").point(lambda v, a=an: int(v * a)))
            fr.alpha_composite(num_img, (nx0, 1195 + int(fl * 0.3)))
            asf = ease((t - 1.9) / 0.4); s2 = sfx.copy(); s2.putalpha(s2.getchannel("A").point(lambda v, a=asf: int(v * a))); fr.alpha_composite(s2, (nx0 + nw_ + 6, 1385))
        # ribbon rises, glint sweeps
        ar = ease((t - 0.2) / 0.7); r2 = rb.copy()
        ph_ = ((t - 1.5) % 3.2) / 1.0
        if t >= 1.5 and ph_ < 1:
            cx = -300 + ph_ * (W + 600); band = np.clip(1 - np.abs((gx - gy * 0.8) - cx) / 120, 0, 1) * 0.35
            arr = np.array(r2); arr[..., :3] = np.clip(arr[..., :3].astype(np.int16) + (band * rb_a * 255).astype(np.int16)[..., None], 0, 255).astype(np.uint8); r2 = Image.fromarray(arr, "RGBA")
        fr.alpha_composite(r2, (0, H - 128 - 80 + int((1 - ar) * 200)))
        fr.alpha_composite(foot, (0, H - 80))
        pr.stdin.write(fr.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait(); return out_mp4


if __name__ == "__main__":
    build_reel("/tmp/ipl/baker_anim3.mp4", "/tmp/ipl/baker.jpg", (0, 70, 620, 1010), "IPL 2027 • AUCTION", "SECOND-COSTLIEST|BUY SO FAR", "Sonny Baker goes to Delhi Capitals", "24", "CRORE",
               [("DELHI CAPITALS", "blue"), ("ENGLAND • PACER", "blue"), ("SOLD", "red")], "ONLY PATHIRANA (28 CR) COST MORE", "Photo: IPL (X)", cutout="/tmp/ipl/baker_matte.png", dur=4.0)
