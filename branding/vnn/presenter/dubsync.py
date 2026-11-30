"""Lip-sync dub, phrase level (Vijay, 30 Nov 2026: v1 word-level warp made the "audio breaking" – this version never
cuts inside a phrase). The clip's own speech (whose lips we keep) is the timing guide:
  1. find the speech phrases in the guide and in the clean voice (pauses >= 120 ms split phrases);
  2. pair them in order (if the counts differ, the closest neighbours are merged until they match);
  3. each voice phrase stays WHOLE: one gentle tempo change (0.85-1.15) to the guide phrase's length, placed 80 ms
     before it (lips open just before the sound), 30 ms fades only inside the pauses.
  python3 dubsync.py guide.wav voice.wav out.wav"""
import sys, subprocess, numpy as np, librosa, soundfile as sf

def phrases(path):
    y, sr = librosa.load(path, sr=None, mono=True)
    iv = librosa.effects.split(y, top_db=30, frame_length=1024, hop_length=128)
    m = [list(iv[0])]
    for a, b in iv[1:]:
        if (a - m[-1][1]) / sr < 0.12: m[-1][1] = b
        else: m.append([a, b])
    return [(a / sr, b / sr) for a, b in m], len(y) / sr

def merge_to(p, n):
    p = list(p)
    while len(p) > n:
        gaps = [p[i + 1][0] - p[i][1] for i in range(len(p) - 1)]; i = int(np.argmin(gaps))
        p[i:i + 2] = [(p[i][0], p[i + 1][1])]
    return p

def best_groups(G, V):
    """Split the guide phrases into len(V) contiguous groups whose lengths best match the voice phrases."""
    import itertools
    k = len(V); best = None
    for cuts in itertools.combinations(range(1, len(G)), k - 1):
        b = (0,) + cuts + (len(G),); grp = [(G[b[i]][0], G[b[i + 1] - 1][1]) for i in range(k)]
        cost = sum(abs(np.log((v1 - v0) / (g1 - g0))) for (g0, g1), (v0, v1) in zip(grp, V))
        if best is None or cost < best[0]: best = (cost, grp)
    return best[1]

guide, voice, out = sys.argv[1:4]
G, gdur = phrases(guide); V, _ = phrases(voice)
if len(V) > len(G): V = merge_to(V, len(G))
G = best_groups(G, V) if len(G) > len(V) else G
parts, labels = [], []
for k, ((g0, g1), (v0, v1)) in enumerate(zip(G, V)):
    tempo = float(np.clip((v1 - v0) / (g1 - g0), 0.85, 1.15)); dur = (v1 - v0) / tempo
    start = max(0.0, g0 - 0.08)
    parts.append(f"[0:a]aresample=44100,atrim={max(0, v0 - 0.05):.3f}:{v1 + 0.08:.3f},asetpts=PTS-STARTPTS,atempo={tempo:.4f},"
                 f"afade=t=in:d=0.03,afade=t=out:st={max(0, dur + 0.1 - 0.05):.3f}:d=0.05,adelay={int(start * 1000)}:all=1[p{k}]")
    labels.append(f"[p{k}]"); print(f"phrase {k + 1}: voice {v0:.2f}-{v1:.2f} -> {start:.2f}s, tempo {tempo:.3f}")
fc = ";".join(parts) + ";" + "".join(labels) + f"amix=inputs={len(labels)}:normalize=0,apad=whole_dur={gdur:.3f}[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voice, "-filter_complex", fc, "-map", "[o]", "-ac", "1", out], check=True)
print("dub ok:", out)
