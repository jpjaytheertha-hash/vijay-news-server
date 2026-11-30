"""VNN – Vijay News Network sound family (original composition, Vijay 30 Nov 2026 rebrand).
One 3-note signature, 'V-N-N' (D – A – A, short-long-long), carried by brass stabs, timpani and a string
ostinato at 120 BPM in D minor. Writes intro.wav, sting.wav, breaking.wav and outro.wav (44.1 kHz stereo) with
the SAME lengths and loudness as the old audio2/ files, so the bulletin timing and mix levels do not change.
bed.wav and signature.wav (the 'A VIJAY MELPAL PRODUCTION' card) are kept as they are.
    python3 branding/vnn/sound.py <out_dir>"""
import numpy as np, sys, os, subprocess, json
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; rng = np.random.default_rng(30)
B = 60 / 120
LEN = {"intro": 11.0, "outro": 7.5, "sting": 2.6, "breaking": 2.6}
LUFS = {"intro": -17.3, "outro": -17.8, "sting": -14.2, "breaking": -14.2}   # matched to the old files

def t(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, f): return sosfilt(butter(2, min(f, 20000), 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def env(n, a=0.004, r=0.3):
    e = np.exp(-np.arange(n) / (r * SR)); A = max(1, int(a * SR)); e[:A] *= np.linspace(0, 1, A); return e
def place(buf, s, at, g=1.0):
    i = int(at * SR)
    if i >= len(buf) or i < 0: return
    j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g
def saw(f, d, det=(-7, 0, 7)):
    x = t(d); return sum(2 * ((x * f * 2 ** (c / 1200) + rng.random()) % 1) - 1 for c in det) / len(det)

def brass(m, d, bright=4500):
    """Bright synth-brass chord stab: root, fifth, octave."""
    x = sum(saw(hz(n), d) for n in (m, m + 7, m + 12, m - 12)) / 4
    n = len(x); e = env(n, 0.012, d * 0.45); sweep = lp(x, bright) * e
    return np.tanh(1.6 * sweep)
def timp(m, d=1.2):
    x = t(d); f = hz(m) * (1 + 0.15 * np.exp(-x * 20)); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.exp(-x * 3.5) + lp(rng.standard_normal(len(x)), 900) * np.exp(-x * 40) * 0.4
def kick(d=0.4):
    x = t(d); f = 42 + 110 * np.exp(-x * 32); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(2.2 * np.sin(ph) * np.exp(-x * 8))
def hat(d=0.06): x = t(d); return hp(rng.standard_normal(len(x)), 7000) * np.exp(-x * 70) * 0.35
def impact(d=2.5):
    x = t(d); boom = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-x * 9)) / SR) * np.exp(-x * 1.6)
    return boom + lp(rng.standard_normal(len(x)), 2500) * np.exp(-x * 6) * 0.5
def riser(d):
    x = t(d); n = rng.standard_normal(len(x)); out = np.zeros_like(n)
    for k in range(8):   # stepped sweep
        a, b = int(k * len(x) / 8), int((k + 1) * len(x) / 8)
        out[a:b] = sosfilt(butter(2, [300 + 900 * k, 900 + 1500 * k], 'band', fs=SR, output='sos'), n[a:b])
    return out * (x / d) ** 2 * 0.8
def whoosh(d=0.6):
    x = t(d); n = rng.standard_normal(len(x)); e = np.sin(np.pi * x / d) ** 2
    return sosfilt(butter(2, [800, 6000], 'band', fs=SR, output='sos'), n) * e * 0.7
def pulse(f, d=0.09):
    x = t(d); return np.sign(np.sin(2 * np.pi * f * x)) * np.exp(-x * 25) * 0.35
def ostinato(d, root=50):
    """16th-note string ostinato D minor (D–D–F–A pattern)."""
    out = np.zeros(int(d * SR)); pat = [0, 0, 3, 7, 0, 0, 3, 8]; step = B / 4
    for i in range(int(d / step)):
        m = root + 12 + pat[i % len(pat)]; s = saw(hz(m), step * 0.9, (-5, 5))
        place(out, lp(s, 3000) * env(len(s), 0.003, 0.08), i * step, 0.5)
    return out

def motif(buf, at, scale=1.0, low=50):
    """The V-N-N signature: D (short) – A – A (long), brass + timpani."""
    for k, (m, dur) in enumerate(((low, 0.22), (low + 7, 0.3), (low + 7, 1.1))):
        place(buf, brass(m, dur + 0.5), at + k * 0.25, 0.9 * scale)
        place(buf, timp(m - 12), at + k * 0.25, 0.8 * scale)
    place(buf, impact(1.8), at + 0.5, 0.5 * scale)

def stereo(x, width=0.0018):
    d = int(width * SR); r = np.concatenate([np.zeros(d), x[:-d]]); return np.stack([x, 0.85 * x + 0.15 * r], 1)

def finish(x, name, out):
    n = int(LEN[name] * SR); x = x[:n] if len(x) >= n else np.pad(x, (0, n - len(x)))
    rev = fftconvolve(x, rng.standard_normal(int(0.9 * SR)) * np.exp(-np.arange(int(0.9 * SR)) / (0.25 * SR)) * 0.02)[:n]
    x = x + rev
    f = int(0.05 * SR); x[:f] *= np.linspace(0, 1, f); fo = int(0.35 * SR); x[-fo:] *= np.linspace(1, 0, fo) ** 2
    st = stereo(x); st /= np.abs(st).max() / 0.85
    raw = os.path.join(out, f"_{name}.wav"); wavfile.write(raw, SR, (st * 32767).astype(np.int16))
    dst = os.path.join(out, f"{name}.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", f"loudnorm=I={LUFS[name]}:TP=-1.0:LRA=11",
                    "-ar", str(SR), "-ac", "2", "-t", str(LEN[name]), dst], check=True)
    os.remove(raw)

def make(out):
    os.makedirs(out, exist_ok=True)
    # INTRO 11 s: riser -> V-N-N hit -> driving ostinato with kick -> V-N-N again -> ring out
    x = np.zeros(int(11.5 * SR)); place(x, riser(2.0), 0, 0.9)
    motif(x, 2.0, 1.0)
    place(x, ostinato(6.0), 3.0, 0.8)
    for i in range(int(6.0 / B)): place(x, kick(), 3.0 + i * B, 0.7); place(x, hat(), 3.0 + i * B + B / 2, 1)
    place(x, whoosh(0.8), 8.2, 0.8); motif(x, 9.0, 1.1); finish(x, "intro", out)
    # STING 2.6 s: whoosh into the V-N-N hit (between stories)
    x = np.zeros(int(3 * SR)); place(x, whoosh(0.6), 0, 1); motif(x, 0.55, 0.9, low=50); finish(x, "sting", out)
    # BREAKING 2.6 s: urgent alert pulses, then the V-N-N hit an octave up with a big impact
    x = np.zeros(int(3 * SR))
    for k in range(4): place(x, pulse(1318.5), k * 0.12, 1)
    place(x, impact(2.2), 0.55, 0.8); motif(x, 0.55, 1.0, low=62); finish(x, "breaking", out)
    # OUTRO 7.5 s: ostinato settles, V-N-N resolves (D – A – high D) and rings to the end card
    x = np.zeros(int(8 * SR)); place(x, ostinato(4.0) * np.linspace(1, 0.3, int(4.0 * SR)), 0, 0.8)
    for i in range(int(4 / B)): place(x, kick(), i * B, 0.5)
    for k, (m, dur) in enumerate(((50, 0.25), (57, 0.35), (62, 2.6))):
        place(x, brass(m, dur + 1.2), 4.0 + k * 0.3, 0.9); place(x, timp(m - 12, 2.0), 4.0 + k * 0.3, 0.8)
    place(x, impact(3.0), 4.6, 0.5); finish(x, "outro", out)

if __name__ == "__main__":
    make(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio"))
