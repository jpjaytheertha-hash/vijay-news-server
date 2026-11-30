"""VNN – Vijay News Network: one shared sound family for both channels (original synthesis, no samples,
no copyright claims). Vijay, 30 Nov 2026: "new intro sting, outro sting and breaking-news sound, one shared sound
family for both channels … keep the same voices, volume levels and timing so nothing else breaks."

The sonic logo is three notes for V-N-N: A4 – D5 – D5 (rising fourth, then the repeated note = "N-N").

Drop-in replacements – SAME length, SAME hit positions and SAME loudness (RMS / peak) as the files they replace,
so make_bulletin.py timings (HIT1 = 1.2 s, HIT2 = 8.06 s, sting hit at +0.6 s, outro impact at 8 beats) stay valid:
  intro.wav     11.0 s  (slam at 1.2 s, final hit at 8.06 s)      RMS -19.4 dB
  sting.wav      2.6 s  (hit at 0.6 s)                             RMS -18.6 dB
  breaking.wav   2.6 s  (hit at 0.6 s, urgent version of sting)    RMS -18.6 dB
  outro.wav      7.5 s  (impact at 8 beats = 3.43 s, fades by 6.6 s) RMS -20.8 dB
plus the stand-alone 4 s sonic logo vnn_sting_4s.wav (for promos, Shorts, social).
bed.wav (music under the news) and signature.wav ("A Vijay Melpal Production") are NOT changed.

  python3 branding/vnn/vnn_audio.py <out_dir>
"""
import os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 44100
BPM = 140; B = 60 / BPM; S16 = B / 4
rng = np.random.default_rng(30112026)

def t(d): return np.arange(int(round(d * SR))) / SR
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, min(f, 20000), "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def env(n, a=0.004, r=0.3):
    e = np.exp(-np.arange(n) / (r * SR)); A = max(1, int(a * SR)); e[:A] *= np.linspace(0, 1, A); return e
def place(buf, s, at, g=1.0):
    if s.ndim == 1: s = np.stack([s, s], 1)
    s = s.copy(); n = min(len(s), int(.025 * SR)); s[-n:] *= np.linspace(1, 0, n)[:, None]   # no clicks at note ends
    i = int(round(at * SR))
    if i < 0: s = s[-i:]; i = 0
    if i >= len(buf): return
    j = min(len(buf), i + len(s)); buf[i:j] += s[:j - i] * g

A4, D5 = 69, 74                       # the V-N-N motif
MOTIF = [A4, D5, D5]

# ---------------------------------------------------------------- instruments
def bell(m, d=1.6, g=1.0):
    x = t(d); f = hz(m); out = np.zeros_like(x)
    for k, (r, a, dec) in enumerate([(1, 1, 1.0), (2.0, .45, .6), (2.76, .3, .35), (5.4, .12, .18), (8.9, .05, .1)]):
        out += a * np.sin(2 * np.pi * f * r * x + k) * np.exp(-x / dec)
    return out * env(len(x), .002, d) * g

def brass(m, d=0.5, cut=3200):
    x = t(d); f = hz(m); s = sum(2 * ((x * f * 2 ** (c / 1200) + rng.random()) % 1) - 1 for c in (-7, 0, 6)) / 3
    fe = cut * (0.35 + 0.65 * np.exp(-x * 6))
    y = np.zeros_like(s); st = 512                      # time-varying low-pass in blocks
    for i in range(0, len(s), st): y[i:i + st] = lp(s[max(0, i - 2048):i + st], float(fe[i]))[-len(s[i:i + st]):]
    return np.tanh(1.6 * y) * env(len(x), .01, d * .7)

def chord(ms, d, cut=2600, g=1.0):
    return sum(brass(m, d, cut) for m in ms) / len(ms) * g

def kick(d=0.5):
    x = t(d); f = 42 + 110 * np.exp(-x * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(2.4 * np.sin(ph) * np.exp(-x * 6)) + lp(rng.standard_normal(len(x)), 3500) * np.exp(-x * 80) * .25

def impact(d=2.2):
    x = t(d); boom = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-x * 9)) / SR) * np.exp(-x * 1.6)
    noise = lp(rng.standard_normal(len(x)), 2200) * np.exp(-x * 5) * .5
    air = hp(rng.standard_normal(len(x)), 6000) * np.exp(-x * 14) * .18
    return np.tanh(1.8 * (boom + noise + air))

def tick(d=0.05):
    x = t(d); return hp(rng.standard_normal(len(x)), 7000) * np.exp(-x * 120) * .5

def tom(m, d=0.4):
    x = t(d); f = hz(m) * (1 + .5 * np.exp(-x * 22)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 9)

def riser(d, f0=300, f1=6000):
    x = t(d); n = rng.standard_normal(len(x)); y = np.zeros_like(n); st = 1024
    for i in range(0, len(n), st):
        fc = f0 * (f1 / f0) ** (i / len(n)); y[i:i + st] = sosfilt(butter(2, [fc * .7, min(fc * 1.4, 19000)], "band", fs=SR, output="sos"), n[i:i + st])
    return y * np.linspace(0, 1, len(x)) ** 2 * .6

def pad(ms, d, g=.25):
    x = t(d); s = sum(np.sin(2 * np.pi * hz(m) * x + i) + .3 * np.sin(4 * np.pi * hz(m) * x) for i, m in enumerate(ms))
    e = np.minimum(1, x / .8) * np.minimum(1, (d - x) / .8)
    return lp(s, 2500) * e * g / len(ms)

def stereo(x, w=.0035):
    d = int(w * SR); L = x; R = np.concatenate([np.zeros(d), x[:-d]]) if d else x
    return np.stack([L, .92 * R + .08 * L], 1)

def motif(buf, at, step=B / 2, octave=0, g=1.0, last_len=2.2):
    for k, m in enumerate(MOTIF):
        place(buf, bell(m + 12 * octave, last_len if k == 2 else .9, g), at + k * step)
        place(buf, brass(m + 12 * octave - 12, .28 if k < 2 else .6, 2600), at + k * step, .5 * g)

def master(buf, rms_db, peak_db=-0.9, fade_out=None):
    y = buf.copy()
    if fade_out: n = int(fade_out * SR); y[-n:] *= np.linspace(1, 0, n)[:, None] ** 1.5
    y = np.tanh(y / (np.abs(y).max() + 1e-9) * 1.4)                 # gentle saturation, like a broadcast limiter
    for _ in range(6):                                              # match the replaced file's RMS, keep the peak ceiling
        r = np.sqrt((y.mean(1) ** 2).mean()); y *= 10 ** (rms_db / 20) / (r + 1e-12)
        pk = np.abs(y).max(); lim = 10 ** (peak_db / 20)
        if pk > lim: y = np.tanh(y / lim * .98) * lim
    return np.clip(y, -1, 1)

# ---------------------------------------------------------------- pieces
def intro():
    D, HIT1, HIT2 = 11.0, 1.2, 8.06
    b = np.zeros((int(D * SR), 2))
    for k, m in enumerate(MOTIF):                                    # the three opening words ride the motif
        place(b, stereo(brass(m - 12, .32, 3000)), k * B * 0.933, .8); place(b, stereo(tom(45 + 3 * k)), k * B * 0.933, .7)
        place(b, stereo(bell(m, .7)), k * B * 0.933, .5)
    place(b, stereo(riser(HIT1 - .2)), .2, .5)
    place(b, stereo(impact(2.6)), HIT1, 1.0); place(b, stereo(kick()), HIT1, .9)
    place(b, stereo(chord([50, 57, 62, 66], 1.6, 3000)), HIT1, .9)  # D major lift on the logo slam
    motif(b, HIT1 + .05, g=.9)
    x = HIT1 + 2 * B                                                 # driving section: ticks, low ostinato, toms
    while x < HIT2 - .05:
        place(b, stereo(tick()), x, .35)
        q = round((x - HIT1) / S16)
        if q % 2 == 0: place(b, stereo(brass(38 if q % 8 < 6 else 41, .16, 900)), x, .45)
        if q % 4 == 0: place(b, stereo(kick(.35)), x, .55)
        if q % 16 == 12: place(b, stereo(tom(43)), x, .5)
        x += S16
    for bar in range(int((HIT2 - HIT1) / (4 * B))):                   # motif echoes on the bells every bar
        place(b, stereo(bell(MOTIF[bar % 3] + 12, .8, .35)), HIT1 + (bar + 1) * 4 * B)
    place(b, stereo(pad([50, 57, 62], HIT2 - HIT1)), HIT1, .9)
    place(b, stereo(riser(1.6, 400, 9000)), HIT2 - 1.6, .7)
    place(b, stereo(impact(2.9)), HIT2, 1.0); place(b, stereo(kick()), HIT2, 1.0)
    place(b, stereo(chord([38, 50, 57, 62, 66], 2.8, 2600)), HIT2, 1.0)
    motif(b, HIT2 + .02, octave=0, g=1.0, last_len=2.8)
    return master(b, -19.4, fade_out=1.2)

def sting(urgent=False):
    D, HIT = 2.6, 0.6
    b = np.zeros((int(D * SR), 2))
    place(b, stereo(riser(HIT, 500, 9000)), 0, .7)
    if urgent:                                                       # BREAKING: rapid alarm pulses into the hit
        for k in range(8): place(b, stereo(brass(D5 if k % 2 else A4, .05, 4500)), k * HIT / 8, .45)
    place(b, stereo(impact(2.0)), HIT, 1.0); place(b, stereo(kick()), HIT, .9)
    if urgent:
        place(b, stereo(chord([50, 53, 57, 62], 1.6, 3600)), HIT, 1.0)   # D minor = serious
        motif(b, HIT + .01, step=.11, octave=1, g=.8, last_len=1.6)
        for k in range(10): place(b, stereo(tick()), HIT + .3 + k * S16, .3)
    else:
        place(b, stereo(chord([50, 57, 62], 1.3, 2800)), HIT, .8)
        motif(b, HIT + .01, step=.12, g=.85, last_len=1.6)
    return master(b, -18.6, fade_out=.5)

def outro():
    D, HIT = 7.5, 8 * B
    b = np.zeros((int(D * SR), 2))
    x = 0.0
    while x < HIT - .05:
        place(b, stereo(tick()), x, .3)
        q = round(x / S16)
        if q % 2 == 0: place(b, stereo(brass(38, .16, 900)), x, .4)
        if q % 4 == 0: place(b, stereo(kick(.35)), x, .5)
        x += S16
    place(b, stereo(pad([50, 57, 62], HIT + .3)), 0, .9)              # held chord under the groove (no dead gaps)
    motif(b, 4 * B, step=B / 2, g=.7, last_len=1.0)                  # V-N-N one bar before the end
    place(b, stereo(riser(1.4, 400, 8000)), HIT - 1.4, .6)
    place(b, stereo(impact(3.2)), HIT, 1.0); place(b, stereo(kick()), HIT, 1.0)
    place(b, stereo(chord([38, 50, 57, 62, 66], 3.0, 2400)), HIT, 1.0)
    place(b, stereo(bell(D5, 3.0, .8)), HIT + .02); place(b, stereo(bell(A4 + 12, 2.6, .4)), HIT + .02)
    y = master(b, -20.8)
    n0, n1 = int(5.2 * SR), int(6.6 * SR)                              # same tail as before: silent by ~6.6 s
    y[n0:n1] *= np.linspace(1, 0, n1 - n0)[:, None] ** 2; y[n1:] = 0
    return y

def logo4():
    D, HIT = 4.0, 1.0
    b = np.zeros((int(D * SR), 2))
    place(b, stereo(riser(HIT, 300, 9000)), 0, .7)
    place(b, stereo(impact(2.8)), HIT, 1.0); place(b, stereo(kick()), HIT, .9)
    place(b, stereo(chord([38, 50, 57, 62, 66], 2.8, 2600)), HIT, .9)
    motif(b, HIT + .02, step=.16, g=1.0, last_len=2.8)
    return master(b, -18.6, fade_out=1.0)

def write(path, y):
    wavfile.write(path, SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "audio")
    os.makedirs(out, exist_ok=True)
    for name, fn in (("intro", intro), ("sting", sting), ("breaking", lambda: sting(True)), ("outro", outro), ("vnn_sting_4s", logo4)):
        y = fn(); write(os.path.join(out, name + ".wav"), y)
        print(f"{name:13s} {len(y)/SR:5.2f} s  rms {20*np.log10(np.sqrt((y.mean(1)**2).mean())):6.1f} dB  peak {20*np.log10(np.abs(y).max()):5.1f} dB")
