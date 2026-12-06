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


def key(text, voice="kore"):
    # narration (Kore clone): md5(text) as before; announcer (male Puck clone, 6 Dec 2026): md5("anncr1|" + text)
    t = text.strip()
    return hashlib.md5((t if voice == "kore" else "anncr1|" + t).encode()).hexdigest()[:12]


# Vijay, 6 Dec 2026 14:08: "'kul' word is again coming". Cause: the Kore reference was cut at 11 s, in the middle of
# "The biggest pol-", and F5 leaked that half-word into the start of many clips. Now the reference ends on a full stop
# in silence (9.72 s) and its text is given exactly (no automatic transcription).
KORE_REF_SECS = 9.72
KORE_REF_TEXT = ("Hello, welcome to Vijay News. The Lok Sabha will take up a constitution amendment bill on Monday that could "
                 "raise its strength to as many as eight hundred and fifty seats.")
# Male announcer for the act titles / "Coming up" lines (Vijay, 6 Dec 2026: "sub pointers … read as announcements …
# the audio can be male also, like the one we have on kannada channel"): clone of our own Puck recording (English).
ANN_REF = os.path.join(os.path.dirname(HERE), "sponsor", "earthenhues_wish_voice_vnn.wav")
ANN_REF_TEXT = "Wishing VNN all the very best, from Lake Botanica Villa Plots, by Earthen Hues Estates."


def texts_of(cfg_path):
    """The exact (key, text) list make_bulletin.py speaks for a feature (keep in step with make_bulletin.main)."""
    import make_bulletin as mb
    cfg = json.load(open(cfg_path))
    outro = os.environ.get("VN_OUTRO", cfg.get("outro", ""))
    t = [(mb.spoken_intro(cfg["intro"]), "kore")]
    hv = "anncr" if os.environ.get("VN_ANNOUNCER", "1") == "1" else "kore"
    t += [(s.get("headline_spoken") or mb.spoken_headline(s["headline"]), hv) for s in cfg["stories"]]
    t += [(s["body"], "kore") for s in cfg["stories"]]
    t += [(outro, "kore")]
    return [(x, v) for x, v in t if x and x.strip()]


if sys.argv[1] == "plan":
    have = set(open(sys.argv[2]).read().split()) if os.path.exists(sys.argv[2]) else set()
    n = int(sys.argv[3])
    items = {}
    for f in sys.argv[4:]:
        for t, v in texts_of(f):
            k = key(t, v)
            if k + ".wav" not in have: items[k] = (t, v)
    todo = sorted(items.items(), key=lambda kv: -len(kv[1][0]))
    chunks = [[] for _ in range(n)]; load = [0] * n
    for k, (t, v) in todo:   # greedy: longest first into the lightest chunk
        i = load.index(min(load)); chunks[i].append([k, t, v]); load[i] += len(t)
    chunks = [c for c in chunks if c]
    json.dump(chunks, open("f5_manifest.json", "w"), ensure_ascii=False)
    print(json.dumps(list(range(len(chunks)))))
    sys.stderr.write(f"{len(todo)} clips to voice ({sum(len(t) for _, (t, v) in todo)} chars) in {len(chunks)} chunks\n")

elif sys.argv[1] == "voice":
    import subprocess, time
    from tts import normalize
    from f5_tts.api import F5TTS
    chunk = json.load(open("f5_manifest.json"))[int(sys.argv[2])]
    out = sys.argv[4]; os.makedirs(out, exist_ok=True)
    ref = os.path.join(out, "_ref.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", sys.argv[3], "-t", str(KORE_REF_SECS), "-ac", "1", "-ar", "24000",
                    "-af", "afade=t=out:st=%.2f:d=0.08" % (KORE_REF_SECS - 0.08), ref], check=True)
    aref = os.path.join(out, "_aref.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", ANN_REF, "-ac", "1", "-ar", "24000", aref], check=True)
    tts = F5TTS(model="F5TTS_v1_Base", device="cpu")
    REFS = {"kore": (ref, KORE_REF_TEXT, 0.95), "anncr": (aref, ANN_REF_TEXT, 0.9)}
    print("reference:", KORE_REF_TEXT, "| announcer:", ANN_REF_TEXT, flush=True)
    t0 = time.time()
    for item in chunk:
        k, t = item[0], item[1]; v = item[2] if len(item) > 2 else "kore"
        rf, rt, sp = REFS.get(v, REFS["kore"])
        t1 = time.time(); p = os.path.join(out, k + ".wav")
        try:
            tts.infer(ref_file=rf, ref_text=rt, gen_text=normalize(t), file_wave=p, remove_silence=False,
                      speed=sp, nfe_step=32, seed=7)
            print(f"{k}: {len(t)} chars in {time.time() - t1:.0f}s", flush=True)
        except Exception as e:
            print(f"{k}: FAILED {str(e)[:200]}", flush=True)
    os.remove(ref); os.remove(aref)
    print(f"chunk done in {time.time() - t0:.0f}s", flush=True)
