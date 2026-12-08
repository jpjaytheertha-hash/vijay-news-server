"""FREE Kore-clone voice for the VNN Specials (Vijay, 2 Dec 2026 20:06: Specials → "F – Kore clone"; bulletin stays Sarvam).

F5-TTS (open model, CPU) clones the Kore voice from the Kore sample Vijay picked on 29 Nov (release english-voice-samples
google_Kore.mp3). Every spoken clip of a Special (intro, chapter headlines, chapter bodies, outro) is made ONCE and kept
on release 'english-f5-voice' as <md5(text)[:12]>.wav; make_bulletin.py uses them when VN_PREVOICED points to a folder
holding all of them (otherwise it falls back to its usual voices).

  python3 f5_voice.py plan  <have.txt> <chunks> feature.json…   → prints a JSON matrix of chunk ids, writes f5_manifest.json
  python3 f5_voice.py voice <chunk> <ref.mp3> <outdir>             → voices that chunk of f5_manifest.json
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import specials_voice as SV   # who narrates (Vijay, 7 Dec 2026: Indian-English male, the Kannada channel's Puck voice)


def key(text, voice="kore"):
    # narration (Kore clone): md5(text) as before; announcer (male Puck clone, 6 Dec 2026): md5("anncr1|" + text)
    # ("kore" = the narration voice, whoever narrates – specials_voice.NARRATOR decides the clip names)
    t = text.strip()
    return SV.nkey(t) if voice == "kore" else hashlib.md5(((SV.ANN_PREFIX) + SV.salt(t)).encode()).hexdigest()[:12]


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
    if not cfg.get("feature"):   # the news bulletin (Vijay, 7 Dec 2026): same texts and same rewrites as make_bulletin.main
        o = re.sub(r"[^.]*(subscribe|bell icon|hit the bell)[^.]*\.", " ", cfg.get("outro", ""), flags=re.I)
        outro = os.environ.get("VN_OUTRO", "Those were the top stories right now. We will be back shortly with the latest updates. You're watching VNN, Vijay News Network.")
        intro = re.sub(r"welcome to Vijay News( English)?", "welcome to VNN English", cfg.get("intro", ""), flags=re.I)
        intro = re.sub(r"Vijay News( English)?", "VNN English", intro, flags=re.I)
        t = [(mb.spoken_intro(intro), "kore")]
        t += [(s.get("headline_spoken") or mb.spoken_headline(s["headline"]), "kore") for s in cfg["stories"]]   # headings: the narrator (no announcer in the news)
        t += [(s["body"], "kore") for s in cfg["stories"]] + [(outro, "kore")]
        return [(x, v) for x, v in t if x and x.strip()]
    outro = os.environ.get("VN_OUTRO", cfg.get("outro", ""))
    t = [(mb.spoken_intro(cfg["intro"]), "kore")]
    hv = "anncr" if os.environ.get("VN_ANNOUNCER", "1") == "1" else "kore"
    t += [(s.get("headline_spoken") or mb.spoken_headline(s["headline"]), hv) for s in cfg["stories"]]
    t += [(s["body"], "kore") for s in cfg["stories"]]
    t += [(outro, "kore")]
    return [(x, v) for x, v in t if x and x.strip()]



# Paced reading (Vijay, 7 Dec 2026: "F is good. but fix the punctuations and pauses etc."). F5 reads a long paragraph in
# one breath and its own pauses wander, so the narrator voice speaks one sentence (or clause after ":" / ";") at a time,
# every piece is trimmed of its own silence, and the pieces are joined with fixed pauses: a clear stop after a full
# stop / question / exclamation, a shorter one after a colon or semicolon. Commas are left to the voice itself.
PAUSE_STOP, PAUSE_CLAUSE, PAUSE_COMMA, LEAD, TAIL = 0.42, 0.24, 0.14, 0.08, 0.15


# Vijay, 7 Dec 2026 22:50: "take care of the punctuations, sentence reading" – a full stop inside an abbreviation (Mr., Dr., No.,
# U.S., a.m., St.) is not the end of a sentence; quotes / brackets / dashes / ellipses are turned into the pause a reader makes.
_ABBR = r"(?:Mr|Mrs|Ms|Dr|Prof|St|Mt|No|Nos|Jr|Sr|Gen|Col|Capt|Lt|Sen|Rep|Gov|Hon|vs|etc|approx|Rs|Inc|Ltd|Co)\."
def _clean_punct(s):
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    s = re.sub(r"\s*[\u2013\u2014]\s*|\s+-\s+", ", ", s)                      # dash = a short pause
    s = re.sub(r"\s*\(([^)]{1,80})\)\s*", r", \1, ", s)                        # (aside) = commas
    s = re.sub(r'(?<![A-Za-z])"|"(?![A-Za-z])', "", s)                             # quote marks are not spoken
    s = re.sub(r"\.{2,}|\u2026", ",", s)                                          # ellipsis = a pause
    s = re.sub(r",\s*,", ",", s); s = re.sub(r"\s+([,.!?;:])", r"\1", s)
    s = re.sub(r",\s*([.!?])", r"\1", s)
    return re.sub(r"\s+", " ", s).strip(" ,")


def pieces(text):
    out = []
    text = _clean_punct(text)
    text = re.sub(r"\b(" + _ABBR[:-2] + r")\.(?=\s)", lambda m: m.group(1) + "\u2024", text)   # hide the dot from the splitter
    text = re.sub(r"\b([ap])\.m\.(?=\s[a-z])", lambda m: m.group(1) + "\u2024m\u2024", text)                  # 9 a.m. today
    text = re.sub(r"\b((?:[A-Z]\.){2,})(?=\s[a-z])", lambda m: m.group(1).replace(".", "\u2024"), text)    # U.S. army
    for seg in re.split(r"(?<=[.!?;:])\s+", text.strip()):
        seg = seg.replace("\u2024", ".")   # a stop needs a space after it: 4,875.2 stays whole
        seg = seg.strip()
        if not seg: continue
        gap = PAUSE_CLAUSE if seg[-1] in ";:" else PAUSE_STOP
        if seg[-1] in ";:": seg = seg[:-1].rstrip() + ","   # read the clause to a natural comma, then the fixed pause
        if len(seg) > 95 and "," in seg:   # Vijay, 7 Dec 22:49 "mindful of the punctuations": a long sentence is read in comma
            parts_, cur = [], ""            # groups (each >= 40 chars) with a short real pause at every comma, as a human reader breathes
            for w in re.split(r"(?<=,)\s+", seg):
                cur = (cur + " " + w).strip()
                if len(cur) >= 40 and cur.endswith(","): parts_.append(cur); cur = ""
            if cur: parts_.append(cur if not parts_ or len(cur) >= 25 else parts_.pop() + " " + cur)
            if len(parts_) > 1:
                for q in parts_[:-1]: out.append((q, PAUSE_COMMA))
                out.append((parts_[-1], gap)); continue
        if out and not re.search(r"[A-Za-z]{2}", seg):          # stray fragment without a word → join the previous piece
            out[-1] = (out[-1][0] + " " + seg, gap); continue
        out.append((seg, gap))
    return out


def _trim(x, sr, keep=0.03, thr=0.012):
    import numpy as np
    a = np.abs(x); idx = np.where(a > thr * max(1e-6, float(a.max())) * 8)[0]
    if not len(idx): return x
    k = int(keep * sr)
    return x[max(0, idx[0] - k): min(len(x), idx[-1] + k)]


def speak_paced(tts, rf, rt, sp, text, out_path):
    import numpy as np, soundfile as sf
    sr = 24000; parts = [np.zeros(int(LEAD * sr), np.float32)]
    segs = pieces(text) or [(text, PAUSE_STOP)]
    for n, (seg, gap) in enumerate(segs):
        tmp = out_path + f".p{n}.wav"
        tts.infer(ref_file=rf, ref_text=rt, gen_text=seg, file_wave=tmp, remove_silence=False, speed=sp, nfe_step=32, seed=7)
        x, r = sf.read(tmp, dtype="float32"); os.remove(tmp)
        if x.ndim > 1: x = x.mean(axis=1)
        if r != sr:
            x = np.interp(np.linspace(0, len(x), int(len(x) * sr / r), endpoint=False), np.arange(len(x)), x).astype(np.float32)
        parts.append(_trim(x, sr))
        parts.append(np.zeros(int((gap if n < len(segs) - 1 else TAIL) * sr), np.float32))
    sf.write(out_path, np.concatenate(parts), sr, subtype="PCM_16")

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

elif sys.argv[1] == "need":   # clip file names one config needs (the news bulletin render downloads only these)
    for _t, _v in texts_of(sys.argv[2]): print(key(_t, _v) + ".wav")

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
    if SV.NARRATOR != "kore":   # narration in the chosen male Indian-English voice (Kannada channel's Puck, read-only ref)
        nsrc, ntext, nsp = SV.REFS[SV.NARRATOR]; nref = os.path.join(out, "_nref.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", nsrc, "-ac", "1", "-ar", "24000", nref], check=True)
        REFS["kore"] = (nref, ntext, nsp)
    print("narrator:", SV.NARRATOR, "|", REFS["kore"][1], "| announcer:", ANN_REF_TEXT, flush=True)
    t0 = time.time()
    for item in chunk:
        k, t = item[0], item[1]; v = item[2] if len(item) > 2 else "kore"
        rf, rt, sp = REFS.get(v, REFS["kore"])
        t1 = time.time(); p = os.path.join(out, k + ".wav")
        try:
            if SV.NARRATOR == "kore":
                tts.infer(ref_file=rf, ref_text=rt, gen_text=normalize(t), file_wave=p, remove_silence=False,
                          speed=sp, nfe_step=32, seed=7)
            else:   # Vijay, 7 Dec 2026: "F is good. but fix the punctuations and pauses" – one sentence at a time
                speak_paced(tts, rf, rt, sp, normalize(t), p)
            print(f"{k}: {len(t)} chars in {time.time() - t1:.0f}s", flush=True)
        except Exception as e:
            print(f"{k}: FAILED {str(e)[:200]}", flush=True)
    os.remove(ref); os.remove(aref)
    if os.path.exists(os.path.join(out, "_nref.wav")): os.remove(os.path.join(out, "_nref.wav"))
    print(f"chunk done in {time.time() - t0:.0f}s", flush=True)
