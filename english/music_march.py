"""Original VNN 'steady march' bed, synthesised from scratch (no samples, no melody taken from any recording).
Vijay, 8 Dec 2026: a copyright claim ("Unshakable March") hit a VNN Special that played an official Navy film with its own music.
"replicate the music as it is but created one" -> an ORIGINAL march-feel track (snare roll pattern, bass drum, low brass chords,
rising horn motif of our own) that can replace a claimed film soundtrack.  Output: march_bed.wav (mono, 44.1 kHz, ~96 s, loops).
  python3 music_march.py [outdir]
"""
import numpy as np, sys, os
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(23)
OUT = sys.argv[1] if len(sys.argv) > 1 else "audio2"
os.makedirs(OUT, exist_ok=True)
BPM = 112; BEAT = 60 / BPM; BARS = 48                      # 4/4, 48 bars ~ 103 s
N = int(BARS * 4 * BEAT * SR)

def note(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, fc, o=2): return sosfilt(butter(o, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def add(buf, x, at):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += x[:j - i]

def kick():
    n = int(0.35 * SR); x = np.arange(n) / SR
    f = 120 * np.exp(-x * 22) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 11) * 1.0
def snare(v=1.0):
    n = int(0.16 * SR); x = np.arange(n) / SR
    s = hp(rng.standard_normal(n), 1800) * np.exp(-x * 30) * 0.55 + np.sin(2 * np.pi * 190 * x) * np.exp(-x * 40) * 0.25
    return s * v
def brass(m, d, vol=0.2):
    n = int(d * SR); x = np.arange(n) / SR; f = note(m)
    s = sum(((x * f * (1 + dt)) % 1) * 2 - 1 for dt in (-0.004, 0, 0.004))
    s = lp(s / 3, 2200) * (0.6 + 0.4 * np.minimum(1, x / 0.12))
    a = np.minimum(1, x / 0.04) * np.minimum(1, np.maximum(0, (d - x) / 0.08))
    return s * a * vol
def bass(m, d, vol=0.3):
    n = int(d * SR); x = np.arange(n) / SR
    s = lp(((x * note(m)) % 1) * 2 - 1, 380)
    return s * np.exp(-x * 2.2) * np.minimum(1, x / 0.01) * vol

# chord progression (our own): i - VI - III - VII in D minor, 4 bars each, repeated 3 times at different heights
prog = [([50, 57, 62], 38), ([46, 53, 58], 34), ([53, 60, 65], 41), ([48, 55, 60], 36)]
# motif: rising fourth then stepwise return - written for this track
motif = [(62, 1.0), (67, 0.5), (69, 0.5), (70, 1.5), (69, 0.5), (67, 0.5), (65, 1.0), (62, 1.0), (60, 2.0), (62, 2.0)]

mix = np.zeros(N)
for bar in range(BARS):
    t0 = bar * 4 * BEAT
    chord, root = prog[(bar // 4) % 4]
    lift = 0 if bar < 16 else (0 if bar < 32 else 2)
    for b in range(4):                                         # kick on 1 and 3, snare on 2 and 4
        if b in (0, 2): add(mix, kick() * 0.9, t0 + b * BEAT)
        else: add(mix, snare(), t0 + b * BEAT)
    for k in range(8):                                         # snare ghost notes (march feel)
        if k % 2 == 1 and bar % 2 == 1: add(mix, snare(0.25), t0 + k * BEAT / 2)
    add(mix, bass(root, 1.7 * BEAT), t0); add(mix, bass(root, 1.7 * BEAT), t0 + 2 * BEAT)
    if bar >= 4:
        for m in chord: add(mix, brass(m + lift, 3.6 * BEAT, 0.07), t0)
    if bar >= 8 and bar % 4 == 0:                              # horn motif once per 4 bars from bar 8
        tt = t0
        for m, ln in motif[:6 if bar < 24 else 10]:
            add(mix, brass(m + lift, ln * BEAT * 0.9, 0.13), tt); tt += ln * BEAT
mix = lp(mix, 9000)
fade = int(0.05 * SR); mix[:fade] *= np.linspace(0, 1, fade); mix[-fade:] *= np.linspace(1, 0, fade)
mix = mix / np.max(np.abs(mix)) * 0.8
wavfile.write(os.path.join(OUT, "march_bed.wav"), SR, (mix * 32767).astype(np.int16))
print("march_bed.wav", round(N / SR, 1), "s")
