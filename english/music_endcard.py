"""Original music for the "A VIJAY MELPAL PRODUCTION" card only (Vijay, 1 Dec 2026: "change the BGM for this alone").
Synthesised from scratch like music.py / music_promo2.py (no samples). 7.5 s, 44.1 kHz stereo, big hit at 1.0 s.
  gold    – cinematic: reverse-cymbal riser -> taiko boom + brass & string chord (D major) -> shimmering strings,
            choir-like pad, celesta sparkles on the shine sweeps, held chord, soft tail.
  elegant – softer: harp-like rising arpeggio -> piano + strings chord on the hit, warm pad, bell tones, gentle tail.
usage: python3 music_endcard.py gold out.wav"""
import numpy as np, sys
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100; DUR = 7.5; N = int(DUR * SR); HIT = 1.0
rng = np.random.default_rng(5)
def t(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, min(f, 20000), 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def env(n, a, r, hold=0.0):
    e = np.ones(n); A = int(a * SR); R = int(r * SR)
    if A: e[:A] = np.linspace(0, 1, A) ** 1.5
    if R and R < n: e[-R:] *= np.linspace(1, 0, R) ** 2
    return e
def put(buf, x, at, g=1.0, pan=0.0):
    i = int(at * SR); x = x[:max(0, N - i)]
    buf[i:i + len(x), 0] += x * g * (1 - max(0, pan)); buf[i:i + len(x), 1] += x * g * (1 + min(0, pan))
def saw(f, d, det=(0,), ph=None):
    tt = t(d); out = np.zeros(len(tt))
    for c in det:
        ff = f * 2 ** (c / 1200); p = rng.random()
        out += 2 * ((tt * ff + p) % 1) - 1
    return out / len(det)
def reverb(x, secs=3.2, wet=0.35):
    n = int(secs * SR); ir = rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / (SR * secs / 6.5))[:, None]
    ir[:, 0] = lp(ir[:, 0], 7000); ir[:, 1] = lp(ir[:, 1], 7000)
    y = np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in range(2)], 1)
    y *= np.abs(x).max() / (np.abs(y).max() + 1e-9)
    return x * (1 - wet) + y * wet

CHORD = [50, 57, 62, 66, 69, 74]          # D major, open voicing (D3 A3 D4 F#4 A4 D5)

def strings(notes, d, a=0.4, r=2.5, cut=3500):
    s = sum(saw(hz(m), d, det=(-9, -3, 4, 10)) for m in notes) / len(notes)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t(d))
    return lp(s * vib, cut) * env(len(s), a, r)
def brass(notes, d, a=0.06, r=2.0):
    tt = t(d); s = sum(saw(hz(m), d, det=(-6, 5)) for m in notes) / len(notes)
    cut = 600 + 3800 * np.exp(-tt * 2.5)                       # bright attack, mellowing
    y = np.zeros_like(s); blk = 512
    for i in range(0, len(s), blk): y[i:i + blk] = lp(s[i:i + blk + 0], cut[i])  # coarse sweep
    return lp(y, 5000) * env(len(s), a, r)
def boom(d=3.0):
    tt = t(d); f = 42 + 70 * np.exp(-tt * 9)
    b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.6)
    n = lp(rng.standard_normal(len(tt)), 900) * np.exp(-tt * 14) * 0.6
    return np.tanh((b + n) * 1.8)
def cymbal(d=4.0, rev=False):
    tt = t(d); n = hp(rng.standard_normal(len(tt)), 5000) * 0.5 + bp(rng.standard_normal(len(tt)), 3000, 9000) * 0.5
    e = np.exp(-tt * 1.1)
    if rev: e = (tt / d) ** 3
    return n * e
def bell(m, d=2.5):
    tt = t(d); f = hz(m)
    return (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 3) + 0.25 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 6)) * np.exp(-tt * 2.2) * env(len(tt), 0.002, 0.3)
def piano(m, d=4.0):
    tt = t(d); f = hz(m); y = sum(np.sin(2 * np.pi * f * k * tt * (1 + 0.0004 * k * k)) / k ** 1.3 * np.exp(-tt * (0.9 + 0.5 * k)) for k in range(1, 8))
    return y * env(len(tt), 0.003, 0.4)
def pluck(m, d=1.6):
    tt = t(d); f = hz(m); return sum(np.sin(2 * np.pi * f * k * tt) / k ** 2 for k in range(1, 6)) * np.exp(-tt * 3.5)

def gold():
    mix = np.zeros((N, 2))
    put(mix, cymbal(1.0, rev=True), HIT - 1.0, 0.55, -0.2)                     # riser
    rise = t(0.95); sw = lp(rng.standard_normal(len(rise)), 2500) * (rise / 0.95) ** 2
    put(mix, sw, HIT - 0.95, 0.35, 0.2)
    put(mix, strings([62, 69], 1.0, a=0.9, r=0.05, cut=2200), HIT - 1.0, 0.25)  # low string swell into the hit
    put(mix, boom(), HIT, 1.0)                                                 # THE HIT
    put(mix, cymbal(5.0), HIT, 0.5, 0.15)
    put(mix, brass([50, 57, 62, 66, 69], 4.2, r=2.6), HIT, 0.55)
    put(mix, strings(CHORD, 6.3, a=0.08, r=2.8), HIT, 0.5)
    put(mix, strings([74, 78, 81, 86], 5.8, a=1.2, r=2.6, cut=6000), HIT + 0.4, 0.2)  # shimmer on top
    put(mix, lp(saw(hz(38), 6.0, det=(-5, 5)), 180) * env(int(6.0 * SR), 0.05, 3.0), HIT, 0.5)  # sub
    for i, m in enumerate([86, 90, 93, 98, 93, 98, 102]):                     # celesta sparkles on the shine
        put(mix, bell(m), 1.5 + i * 0.22, 0.10, -0.6 + i * 0.2)
    for i, m in enumerate([81, 86, 90, 93]): put(mix, bell(m), 4.3 + i * 0.25, 0.08, 0.5 - i * 0.3)
    put(mix, boom(2.5) * 0.4, 4.0, 0.35)                                       # soft second accent
    return reverb(mix, 3.4, 0.38)

def elegant():
    mix = np.zeros((N, 2))
    for i, m in enumerate([50, 57, 62, 66, 69, 74, 78, 81]):                  # harp run up to the hit
        put(mix, pluck(m), i * 0.11 + 0.1, 0.32, -0.5 + i * 0.13)
    put(mix, cymbal(0.9, rev=True), HIT - 0.9, 0.3)
    for m in [38, 50, 57, 62, 66, 69]: put(mix, piano(m, 5.5), HIT, 0.28)
    put(mix, boom(2.5) * 0.6, HIT, 0.45)
    put(mix, strings(CHORD, 6.2, a=0.25, r=3.0, cut=2800), HIT, 0.45)
    put(mix, strings([74, 78, 81], 5.6, a=1.5, r=2.8, cut=5000), HIT + 0.6, 0.16)
    put(mix, cymbal(4.0) * 0.6, HIT, 0.25)
    for i, m in enumerate([81, 86, 90, 93]): put(mix, bell(m), 2.2 + i * 0.3, 0.09, -0.4 + i * 0.25)
    for i, m in enumerate([69, 74, 78, 86]): put(mix, piano(m, 3.0), 4.2 + i * 0.28, 0.14)
    return reverb(mix, 3.8, 0.42)

if __name__ == "__main__":
    mix = {"gold": gold, "elegant": elegant}[sys.argv[1]]()
    mix = hp(mix.T, 30).T
    e = int(0.35 * SR); mix[:int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))[:, None]; mix[N - e:] *= np.linspace(1, 0, e)[:, None]
    mix /= np.abs(mix).max() / 0.89
    wavfile.write(sys.argv[2], SR, (mix * 32767).astype(np.int16))
