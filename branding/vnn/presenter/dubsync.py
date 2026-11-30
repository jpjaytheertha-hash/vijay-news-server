"""Lip-sync dub: time-warp a clean voice (Puck) onto the timing of the clip's own speech (whose lips we keep).
DTW on MFCCs between guide (clip audio) and voice -> piecewise-linear warp -> phase-vocoder stretch per segment.
  python3 dubsync.py guide.wav voice.wav out.wav"""
import sys, numpy as np, librosa, soundfile as sf
from audiotsm import wsola as _wsola
from audiotsm.io.array import ArrayReader, ArrayWriter
def wsola(x, rate):
    r = ArrayReader(x[None, :].astype(np.float32)); w = ArrayWriter(1)
    _wsola(1, speed=rate).run(r, w); return w.data[0]
g, sr = librosa.load(sys.argv[1], sr=22050, mono=True); v, _ = librosa.load(sys.argv[2], sr=22050, mono=True)
def trim(x):
    i = librosa.effects.split(x, top_db=32); return (i[0, 0], i[-1, 1]) if len(i) else (0, len(x))
gs, ge = trim(g); vs, ve = trim(v)
G, V = g[gs:ge], v[vs:ve]; H = 256
fg = librosa.feature.mfcc(y=G, sr=sr, n_mfcc=20, hop_length=H); fv = librosa.feature.mfcc(y=V, sr=sr, n_mfcc=20, hop_length=H)
fg = (fg - fg.mean(1, keepdims=True)) / (fg.std(1, keepdims=True) + 1e-9); fv = (fv - fv.mean(1, keepdims=True)) / (fv.std(1, keepdims=True) + 1e-9)
_, wp = librosa.sequence.dtw(X=fv, Y=fg, metric="cosine"); wp = wp[::-1]          # (voice frame, guide frame)
# anchor points every ~120 ms, monotonic
pts = [(0, 0)]
for vi, gi in wp:
    if vi * H - pts[-1][0] >= 0.25 * sr and gi * H - pts[-1][1] >= 0.1 * sr: pts.append((vi * H, gi * H))
pts.append((len(V), len(G)))
out = []
for (a0, b0), (a1, b1) in zip(pts[:-1], pts[1:]):
    seg = V[a0:a1]; tgt = b1 - b0
    if len(seg) < 64 or tgt < 64: out.append(np.zeros(max(tgt, 0))); continue
    rate = float(np.clip(len(seg) / tgt, 0.7, 1.45))
    y = wsola(seg, rate)                      # WSOLA keeps the voice natural (no phase-vocoder "robot" sound)
    y = librosa.util.fix_length(y, size=tgt); out.append(y)
# join with 8 ms crossfades
n = int(0.008 * sr); W = out[0]
for y in out[1:]:
    if len(W) > n and len(y) > n:
        r = np.linspace(0, 1, n); W = np.concatenate([W[:-n], W[-n:] * (1 - r) + y[:n] * r, y[n:]])
    else: W = np.concatenate([W, y])
res = np.zeros(len(g)); res[gs:gs + len(W)] = W[:len(g) - gs]
sf.write(sys.argv[3], res, sr); print("dub ok: guide speech", round(gs / sr, 2), "-", round(ge / sr, 2), "s; voice", round((ve - vs) / sr, 2), "s ->", round(len(W) / sr, 2), "s; anchors", len(pts))
