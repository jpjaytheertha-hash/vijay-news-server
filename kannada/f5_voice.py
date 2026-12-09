"""Puck-clone voice (AI4Bharat IndicF5, free, no Google) – Vijay, 2 Dec 2026 13:18: "Ref2 is good".
The model runs ~17x slower than real time on a free CPU runner, so every clip is voiced in parallel:

  python3 f5_voice.py plan texts.json f5_voice 20 > matrix.json   # which clips are missing, split into <=20 jobs
  python3 f5_voice.py gen chunk_<n>.json f5_voice                 # one parallel job: voice its clips
Clip file name = md5(text)[:16].wav (the same key tts.synth(engine="f5") looks up), so unchanged
stories and headlines are never voiced twice (the folder is kept in the Actions cache).
Reference voice: voice/ref/puck_ref2.wav (5.5 s of our own 28 Nov Puck bulletin) + its exact text."""
import os, sys, json, hashlib

REF = os.environ.get("VN_F5_REF", "puck_ref2.wav")


def key(text):
    import tts
    return tts.f5_key(text)   # same name tts.synth(engine="f5") looks up


def plan(texts_path, outdir, n_jobs):
    import tts
    texts = [t for _, t in json.load(open(texts_path)) if t and t.strip()]
    seen, todo = set(), []
    for t in [p for x in texts for p, _ in tts.f5_pieces(x)]:   # one sentence per take (9 Dec 2026: swallowed words)
        k = tts.f5_piece_key(t)
        if k in seen or os.path.exists(os.path.join(outdir, k + ".wav")):
            continue
        seen.add(k); todo.append(t)
    todo.sort(key=len, reverse=True)
    n = max(1, min(int(n_jobs), len(todo)))
    chunks = [[] for _ in range(n)]; load = [0] * n
    for t in todo:                      # longest first into the least-loaded job
        i = load.index(min(load)); chunks[i].append(t); load[i] += len(t)
    os.makedirs("f5_chunks", exist_ok=True)
    for i, c in enumerate(chunks):
        json.dump(c, open(f"f5_chunks/chunk_{i}.json", "w"), ensure_ascii=False)
    print(json.dumps({"chunk": list(range(n)) if todo else [], "count": len(todo)}))


def gen(chunk_path, outdir):
    import numpy as np, soundfile as sf
    from transformers import AutoModel
    import tts
    refs = json.load(open("voice/ref/refs.json"))
    model = AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True, token=os.environ.get("HF_TOKEN") or None)
    os.makedirs(outdir, exist_ok=True)
    for t in json.load(open(chunk_path)):
        out = os.path.join(outdir, tts.f5_piece_key(t) + ".wav")
        if os.path.exists(out):
            continue
        a = model(t, ref_audio_path="voice/ref/" + REF, ref_text=refs[REF])
        a = np.asarray(a, dtype=np.float32)
        if a.dtype != np.int16:
            a = a / max(1e-6, float(np.abs(a).max())) * 0.9
        sf.write(out, a, 24000)
        print("voiced", tts.f5_piece_key(t), round(len(a) / 24000, 1), "s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "plan":
        plan(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        gen(sys.argv[2], sys.argv[3])
