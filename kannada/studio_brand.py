"""VNN Kannada studio clips (Vijay, 30 Nov 2026 22:46 / 1 Dec 06:53): the Canva studio films with the same AI anchor
(studio/src_intro.mp4, studio/src_outro.mp4) branded for air:
  - a 3D VNN logo (extruded, turning, with a light sweep) that flies in and lands as the corner bug,
  - the VNN corner bug and the "AI ನಿರೂಪಕ" disclosure whenever the anchor is shown,
  - the channel's own music (audio2/), never the clip's sound.
Writes studio/studio_intro.mp4 (plays before the AI presenter greeting) and studio/studio_outro.mp4 (after the last
story, before the "A VIJAY MELPAL PRODUCTION" card), both in the bulletin's exact format so they join without re-encoding.
Run:  python3 studio_brand.py"""
import os, subprocess, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import brand
from make_bulletin import W, H, FPS, SR, draw_text, text_w, load

HERE = os.path.dirname(os.path.abspath(__file__)); SD = os.path.join(HERE, "studio"); A2 = os.path.join(HERE, "audio2")
GOLD = (245, 183, 10)

def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

# ---------- 3D logo: the square VNN mark, extruded and turned about its vertical axis
MARK = np.asarray(brand.mark(520).convert("RGBA")).astype(np.float32)
MH, MW = MARK.shape[:2]
def logo3d(size, yaw, pitch=0.12, sweep=None, depth=0.16):
    """RGBA (size x size) image of the extruded mark; yaw/pitch in radians; sweep 0..1 = light band position."""
    s = size; cx = cy = s / 2; f = s * 2.4; half = s * 0.30; dz = s * depth
    def proj(x, y, z):
        # rotate (yaw about y, pitch about x), then perspective
        x1 = x * math.cos(yaw) + z * math.sin(yaw); z1 = -x * math.sin(yaw) + z * math.cos(yaw)
        y1 = y * math.cos(pitch) - z1 * math.sin(pitch); z2 = y * math.sin(pitch) + z1 * math.cos(pitch)
        k = f / (f + z2); return (cx + x1 * k, cy + y1 * k)
    front = [proj(-half, -half, -dz / 2), proj(half, -half, -dz / 2), proj(half, half, -dz / 2), proj(-half, half, -dz / 2)]
    back = [proj(-half, -half, dz / 2), proj(half, -half, dz / 2), proj(half, half, dz / 2), proj(-half, half, dz / 2)]
    out = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    # side walls (only those facing the camera), dark crimson with a gold rim
    sides = [(0, 1), (1, 2), (2, 3), (3, 0)]
    shade = [(150, 10, 22), (120, 6, 18), (95, 4, 14), (130, 8, 20)]
    for (a, b), col in zip(sides, shade):
        poly = [front[a], front[b], back[b], back[a]]
        area = sum(poly[i][0] * poly[(i + 1) % 4][1] - poly[(i + 1) % 4][0] * poly[i][1] for i in range(4))
        if area < 0: d.polygon(poly, fill=col + (255,)); d.line(poly + [poly[0]], fill=GOLD + (200,), width=max(1, s // 220))
    # the logo on whichever big face looks at the camera (read correctly from behind as well – a two-sided block)
    facing = sum(front[i][0] * front[(i + 1) % 4][1] - front[(i + 1) % 4][0] * front[i][1] for i in range(4)) > 0
    quad = front if facing else [back[1], back[0], back[3], back[2]]
    src = np.float32([[0, 0], [MW, 0], [MW, MH], [0, MH]]); M = cv2.getPerspectiveTransform(src, np.float32(quad))
    face = cv2.warpPerspective(MARK, M, (s, s), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    if sweep is not None:   # diagonal light band across the face
        yy, xx = np.mgrid[0:s, 0:s].astype(np.float32); u = (xx + yy) / (2 * s)
        band = np.exp(-((u - sweep) / 0.045) ** 2)[..., None] * 0.55
        face[..., :3] = face[..., :3] + (255 - face[..., :3]) * band * (face[..., 3:4] / 255)
    out.alpha_composite(Image.fromarray(np.clip(face, 0, 255).astype(np.uint8), "RGBA"))
    return out

def glow(im, col=GOLD, r=28, a=0.55):
    al = im.getchannel("A").filter(ImageFilter.GaussianBlur(r)); g = Image.new("RGBA", im.size, col + (0,))
    g.putalpha(al.point(lambda v: int(v * a))); g.alpha_composite(im); return g

BUG = brand.bug(62)                                     # same corner bug as the bulletin (top-left, 60/50)
BUG_XY = (60, 50)
def ai_tag():
    tw = text_w("AI ನಿರೂಪಕ", 30) + 40; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = W - tw - 60; d.rounded_rectangle((x, 50, x + tw, 100), 10, fill=(0, 0, 0, 150)); draw_text(d, x + 20, 88, "AI ನಿರೂಪಕ", 30, bold=False)
    return im
AI_TAG = ai_tag()

def frames(src):
    """the Canva clip as 25 fps frames, filled to 1920x1080"""
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf",
                          f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=5:5:0.6",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 3)).convert("RGBA")

def encode(out, frame_iter, audio):
    wav = out[:-4] + ".wav"; a = np.clip(audio, -1, 1)
    import wave
    with wave.open(wav, "wb") as w_:
        w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((a * 32767).astype("<i2").tobytes())
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-profile:v", "high",
                           "-g", "50", "-keyint_min", "50", "-sc_threshold", "0", "-b:v", "4500k", "-maxrate", "4500k", "-bufsize", "9000k",
                           "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
                           "-af", "loudnorm=I=-14:TP=-1.2:LRA=9,apad", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = 0
    for fr in frame_iter: ff.stdin.write(fr.convert("RGB").tobytes()); n += 1
    ff.stdin.close(); ff.wait(); os.remove(wav); print("wrote", out, n / FPS, "s", flush=True)

def mix(dur, parts):
    m = np.zeros((int(dur * SR) + SR, 2), np.float32)
    for sig, at, g in parts:
        i = int(at * SR); j = min(len(m), i + len(sig)); m[i:j] += sig[:j - i] * g
    return m[:int(dur * SR)]

def fly_logo(fr, lt, t0, t_land, spin=2 * math.pi, big=560):
    """3D logo: rises at centre from t0, turns once with a light sweep, then flies to the corner and becomes the bug."""
    if lt < t0: return fr
    p_in = ease((lt - t0) / 0.6); p_fly = ease((lt - (t_land - 0.9)) / 0.9)
    yaw = spin * (1 - ease((lt - t0) / max(0.1, t_land - 0.9 - t0))) + (0.0)
    sweep = ((lt - t0) / max(0.1, t_land - t0)) * 1.4 - 0.2
    size = int(big * (0.6 + 0.4 * p_in) * (1 - 0.82 * p_fly)) or 1
    lg = glow(logo3d(size, yaw, 0.12 * (1 - p_fly), sweep), r=max(4, size // 18), a=0.6 * (1 - p_fly))
    cx = W / 2 + (BUG_XY[0] + BUG.width * 0.28 - W / 2) * p_fly; cy = H * 0.44 + (BUG_XY[1] + BUG.height / 2 - H * 0.44) * p_fly
    a = p_in * (1 - ease((lt - t_land) / 0.25))
    if a > 0.01:
        lg2 = lg.copy(); lg2.putalpha(lg.getchannel("A").point(lambda v: int(v * a))); fr.alpha_composite(lg2, (int(cx - lg.width / 2), int(cy - lg.height / 2)))
    return fr

def with_a(im, a):
    im2 = im.copy(); im2.putalpha(im.getchannel("A").point(lambda v: int(v * a))); return im2

def make_intro():
    src = os.path.join(SD, "src_intro.mp4"); out = os.path.join(SD, "studio_intro.mp4")
    T_LOGO, T_LAND, T_ANCHOR = 4.4, 7.6, 8.0      # 3D logo over the wide crew shot; anchor close-up from 8.45 s
    # Vijay, 1 Dec 16:14: the Canva clip's own close-up (a different man at the desk, from 8.45 s) "sits and waits" – looks odd.
    # The intro now ENDS when the logo has landed: wide studio shot (anchor far) → 3D logo → straight to our anchor's ನಮಸ್ಕಾರ.
    END = T_ANCHOR - 0.04   # the clip cuts to the close-up at 8.04 s
    def gen():
        for fi, fr in enumerate(frames(src)):
            lt = fi / FPS
            if lt >= END: break
            fr = fly_logo(fr, lt, T_LOGO, T_LAND)
            if lt >= T_LAND - 0.05: fr.alpha_composite(BUG, BUG_XY)
            if lt >= T_ANCHOR: fr.alpha_composite(with_a(AI_TAG, ease((lt - T_ANCHOR) / 0.4)))
            if lt < 0.4: fr = Image.blend(Image.new("RGBA", fr.size, (0, 0, 0, 255)), fr, ease(lt / 0.4))
            yield fr
    dur = END
    au = mix(dur, [(load(os.path.join(A2, "intro.wav")), 0.0, 0.9), (load(os.path.join(A2, "sting.wav")), T_LOGO - 0.1, 0.55)])
    fade = np.ones(len(au)); n = int(0.6 * SR); fade[-n:] = np.linspace(1, 0.35, n); au *= fade[:, None]
    encode(out, gen(), au)

_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((_xx - W / 2) / (W * 0.36)) ** 2 + ((_yy - H * 0.47) / (H * 0.30)) ** 2)
_g = np.zeros((H, W, 4), np.uint8); _g[..., 3] = (np.clip(1.3 - _r, 0, 1) ** 0.8 * 185).astype(np.uint8)
SHADE = Image.fromarray(_g, "RGBA")

def make_outro():
    src = os.path.join(SD, "src_outro.mp4"); out = os.path.join(SD, "studio_outro.mp4")
    T_WIDE = 7.0
    full = brand.full(260)
    def gen():
        for fi, fr in enumerate(frames(src)):
            lt = fi / FPS
            if lt < 3.4: fr.alpha_composite(with_a(AI_TAG, 1 - ease((lt - 3.0) / 0.4)))
            fr.alpha_composite(with_a(BUG, 1 - ease((lt - T_WIDE + 0.3) / 0.3)), BUG_XY)
            if lt >= T_WIDE - 0.3:   # the 3D logo turns in over the wide studio, then the full VNN lockup below it
                p = ease((lt - T_WIDE + 0.3) / 0.7)
                yaw = (1 - ease((lt - T_WIDE + 0.3) / 1.6)) * 2 * math.pi
                lg = glow(logo3d(int(300 + 60 * p), yaw, 0.1, (lt - T_WIDE) / 2.2 * 1.4 - 0.2), r=18, a=0.55)
                q = ease((lt - T_WIDE - 1.1) / 0.5)   # one VNN on screen: the 3D block hands over to the lockup
                fr.alpha_composite(with_a(lg, p * (1 - q)), (W // 2 - lg.width // 2, int(H * 0.40 - lg.height / 2)))
                if q > 0: fr.alpha_composite(with_a(SHADE, q)); fr.alpha_composite(with_a(full, q), (W // 2 - full.width // 2, int(H * 0.40 - full.height / 2)))
                ln = ease((lt - T_WIDE - 1.4) / 0.6)
                if ln > 0:
                    d = ImageDraw.Draw(fr); draw_text(d, W // 2, int(H * 0.40 + full.height / 2 + 80), "ವಿಜಯ್ ನ್ಯೂಸ್ ನೆಟ್‌ವರ್ಕ್", 46,
                                                       fill=(255, 255, 255, int(255 * ln)), anchor="m")
            yield fr
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    bed = load(os.path.join(A2, "bed.wav")); out_m = load(os.path.join(A2, "outro.wav"))
    au = mix(dur, [(bed, 0.0, 0.32), (load(os.path.join(A2, "sting.wav")), T_WIDE - 0.35, 0.6), (out_m, max(0.0, dur - len(out_m) / SR + 0.0), 0.0)])
    n = int(1.2 * SR); au[-n:] *= np.linspace(1, 0.0, n)[:, None]
    encode(out, gen(), au)

# Vijay, 1 Dec 2026 10:56: "sync mismatch between the first video and the 'ನಮಸ್ಕಾರ VNN…' – match them and sync them well".
# The greeting (opener/opener.mp4, Puck lip-synced) is re-made here so it continues the studio intro seamlessly:
#  - same corner bug (top-left) and "AI ನಿರೂಪಕ" (top-right) as the intro – no more swapping sides at the cut;
#  - reframed (x1.06, centred on the face) so the anchor sits where he is in the intro's last frame;
#  - 0.5 s dissolve from the intro's last frame; the silent lead-in trimmed (voice starts ~0.5 s in instead of ~1 s);
#  - picture and sound trimmed by the same amount, so the lip-sync of the greeting is unchanged.
G_TRIM, G_FADE, G_SCALE, G_FACE_X = 0.44, 0.5, 1.06, 956   # face centre in the intro's last frame (full-res px)
def make_greet():
    src = os.path.join(HERE, "opener", "opener.mp4"); intro = os.path.join(SD, "studio_intro.mp4"); out = os.path.join(SD, "studio_greet.mp4")
    if not (os.path.exists(src) and os.path.exists(intro)): return
    last = subprocess.run(["ffmpeg", "-v", "error", "-sseof", "-0.2", "-i", intro, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                          capture_output=True).stdout
    last = Image.fromarray(np.frombuffer(last[-W * H * 3:], np.uint8).reshape(H, W, 3)).convert("RGBA")
    sw, sh = int(W * G_SCALE) // 2 * 2, int(H * G_SCALE) // 2 * 2
    cx = min(max(0, int(950 * G_SCALE - G_FACE_X)), sw - W)       # greeting face centre ~950 px
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{G_TRIM}", "-i", src, "-vf",
                          f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},scale={sw}:{sh}:flags=lanczos,crop={W}:{H}:{cx}:0",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    def gen():
        fi = 0
        while True:
            b = p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            fr = Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 3)).convert("RGBA"); lt = fi / FPS
            if lt < G_FADE: fr = Image.blend(last, fr, ease(lt / G_FADE))
            fr.alpha_composite(BUG, BUG_XY); fr.alpha_composite(AI_TAG)
            yield fr; fi += 1
    wav = out[:-4] + "_src.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{G_TRIM}", "-i", src, "-vn", "-ar", str(SR), "-ac", "2", wav], check=True)
    au = load(wav); os.remove(wav)
    au = np.stack([au, au], 1) if au.ndim == 1 else au
    n = int(0.25 * SR); au[:n] *= np.linspace(0.3, 1, n)[:, None]
    encode(out, gen(), au)

if __name__ == "__main__":
    import sys
    if "greet" not in sys.argv[1:]: make_intro(); make_outro()
    make_greet()
