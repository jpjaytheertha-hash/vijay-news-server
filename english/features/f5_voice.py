"""FREE Kore-clone voice for the VNN Specials (Vijay, 2 Dec 2026 20:06: Specials → "F – Kore clone"; bulletin stays Sarvam).

F5-TTS (open model, CPU) clones the Kore voice from the Kore sample Vijay picked on 29 Nov (release english-voice-samples
google_Kore.mp3). Every spoken clip of a Special (intro, chapter headlines, chapter bodies, outro) is made ONCE and kept
on release 'english-f5-voice' as <md5(text)[:12]>.wav; make_bulletin.py uses them when VN_PREVOICED points to a folder
holding all of them (otherwise it falls back to its usual voices).

  python3 f5_voice.py plan  <have.txt> <chunks> feature.json…   → prints a JSON matrix of chunk ids, writes f5_manifest.json
  python3 f5_voice.py voice <chunk> <ref.mp3> <outdir>             → voices that chunk of f5_manifest.json
"""
import hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))


def key(text):
    return hashlib.md5(text.strip().encode()).hexdigest()[:12]


def texts_of(cfg_path):
    """The exact (key, text) list make_bulletin.py speaks for a feature (keep in step with make_bulletin.main)."""
    import make_bulletin as mb
    cfg = json.load(open(cfg_path))
    outro = os.environ.get("VN_OUTRO", cfg.get("outro", ""))
    t = [mb.spoken_intro(cfg["intro"])]
    t += [s.get("headline_spoken") or mb.spoken_headline(s["headline"]) for s in cfg["stories"]]
    t += [s["body"] for s in cfg["stories"]]
    t += [outro]
    return [x for x in t if x and x.strip()]


if sys.argv[1] == "plan":
    have = set(open(sys.argv[2]).read().split()) if os.path.exists(sys.argv[2]) else set()
    n = int(sys.argv[3])
    items = {}
    for f in sys.argv[4:]:
        for t in texts_of(f):
            k = key(t)
            if k + ".wav" not in have: items[k] = t
    todo = sorted(items.items(), key=lambda kv: -len(kv[1]))
    chunks = [[] for _ in range(n)]; load = [0] * n
    for k, t in todo:   # greedy: longest first into the lightest chunk
        i = load.index(min(load)); chunks[i].append([k, t]); load[i] += len(t)
    chunks = [c for c in chunks if c]
    json.dump(chunks, open("f5_manifest.json", "w"), ensure_ascii=False)
    print(json.dumps(list(range(len(chunks)))))
    sys.stderr.write(f"{len(todo)} clips to voice ({sum(len(t) for _, t in todo)} chars) in {len(chunks)} chunks\n")

elif sys.argv[1] == "voice":
    import subprocess, time
    from tts import normalize
    from f5_tts.api import F5TTS
    chunk = json.load(open("f5_manifest.json"))[int(sys.argv[2])]
    out = sys.argv[4]; os.makedirs(out, exist_ok=True)
    ref = os.path.join(out, "_ref.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", sys.argv[3], "-t", "11", "-ac", "1", "-ar", "24000", ref], check=True)
    tts = F5TTS(model="F5TTS_v1_Base", device="cpu")
    ref_text = tts.transcribe(ref)
    print("reference:", ref_text, flush=True)
    t0 = time.time()
    for k, t in chunk:
        t1 = time.time(); p = os.path.join(out, k + ".wav")
        try:
            tts.infer(ref_file=ref, ref_text=ref_text, gen_text=normalize(t), file_wave=p, remove_silence=False,
                      speed=0.95, nfe_step=32, seed=7)
            print(f"{k}: {len(t)} chars in {time.time() - t1:.0f}s", flush=True)
        except Exception as e:
            print(f"{k}: FAILED {str(e)[:200]}", flush=True)
    os.remove(ref)
    print(f"chunk done in {time.time() - t0:.0f}s", flush=True)
