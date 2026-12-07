"""VNN Specials – narrator voice trial (Vijay, 7 Dec 2026: "for the special segment news, please use the narrator audio to be
from Indian english accent, for all types. if possible the audio what it uses in the kannada channel use the same male audio").

The Kannada channel's voice is the male Google "Puck" voice, cloned for free with AI4Bharat IndicF5 from
kannada/voice/ref/puck_ref1.wav / puck_ref2.wav (our own 28 Nov Puck bulletin; read here, never changed). IndicF5 has no
English, so this trial clones the SAME Kannada Puck recordings with the English F5-TTS model (cross-lingual cloning: the
voice and its Indian accent come from the Kannada reference; the reference words are given in Latin letters so F5 can
align them). Free Indian-English male voices are made too, for comparison:
  f5      – Kannada Puck clone (ref1, ref2) speaking English, speed 0.95 and 0.9; plus our English Puck announcer clone
  edge    – Microsoft en-IN-PrabhatNeural (free, male Indian English), +0% and -5%
  parler  – AI4Bharat Indic Parler-TTS, Indian-English male speakers (CPU)
Usage: python3 features/special_voice_trial.py <engine>   → trial_special/special_<engine>_*.mp3 + report_<engine>.txt
Nothing here changes what goes on air; features/f5_voice.py switches only after Vijay picks a sample.
"""
import os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
TEXT = ("Every year, India destroys about seventeen hundred crore notes that are too dirty or torn to use. "
        "Now the Reserve Bank wants your ten and twenty-rupee notes to be made of plastic. "
        "Act one. Two hundred crore notes. "
        "Fourth of December, Mumbai, and the Reserve Bank's Governor is taking questions after the interest-rate decision. "
        "One question is not about loans at all, but about the notes in your pocket.")
# Kannada Puck references (read-only) with their words in Latin letters (IAST without accents, from kannada/voice/ref/refs.json)
REFS = {
    "puck1": (os.path.join(ROOT, "kannada", "voice", "ref", "puck_ref1.wav"),
              "prati shanivara nadeyuva e-khata mukta mane karyakrama, ee shanivara aidu nagara palikegalalli nadeyuvudilla "
              "endu greater bengaluru pradhikara tiliside."),
    "puck2": (os.path.join(ROOT, "kannada", "voice", "ref", "puck_ref2.wav"),
              "aaropigalu innashtu aparadha krityagalige sanchu roopisuttiddaru endu poleesaru tilisiddare."),
    # our English Puck clone reference (announcer of the Specials since 6 Dec)
    "puck_en": (os.path.join(ROOT, "english", "sponsor", "earthenhues_wish_voice_vnn.wav"),
                "Wishing VNN all the very best, from Lake Botanica Villa Plots, by Earthen Hues Estates."),
}
OUT = "trial_special"; os.makedirs(OUT, exist_ok=True)
eng = sys.argv[1]
rep = open(os.path.join(OUT, f"report_{eng}.txt"), "a")


def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); rep.write(s + "\n"); rep.flush()


def mp3(wav, name):
    p = os.path.join(OUT, f"special_{name}.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "44100", "-b:a", "128k", p], check=True)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True).stdout.strip()
    log(name, "ok", d, "s")


if eng == "f5":
    from f5_tts.api import F5TTS
    tts = F5TTS(model="F5TTS_v1_Base", device="cpu")
    for ref, speeds in (("puck2", (0.95, 0.9)), ("puck1", (0.95,)), ("puck_en", (0.95,))):
        src, rt = REFS[ref]
        r24 = f"/tmp/{ref}.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "24000", r24], check=True)
        for sp in speeds:
            t0 = time.time(); w = f"/tmp/{ref}_{sp}.wav"
            try:
                tts.infer(ref_file=r24, ref_text=rt, gen_text=TEXT, file_wave=w, remove_silence=False, speed=sp, nfe_step=32, seed=7)
                mp3(w, f"f5_{ref}_speed{int(sp * 100)}"); log("  time", f"{time.time() - t0:.0f}s")
            except Exception as e:
                log(ref, sp, "FAILED", str(e)[:200])

elif eng == "edge":
    import asyncio, edge_tts
    for rate in ("+0%", "-5%"):
        w = f"/tmp/prabhat_{rate}.mp3"
        try:
            asyncio.run(edge_tts.Communicate(TEXT, "en-IN-PrabhatNeural", rate=rate).save(w))
            mp3(w, "edge_prabhat_" + ("normal" if rate == "+0%" else "slower"))
        except Exception as e:
            log("edge", rate, "FAILED", str(e)[:150])

elif eng == "parler":
    import torch, soundfile as sf
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer
    mid = "ai4bharat/indic-parler-tts"
    model = ParlerTTSForConditionalGeneration.from_pretrained(mid)
    tok = AutoTokenizer.from_pretrained(mid); dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
    for spk in ("Thoma", "Rohit"):
        desc = (f"{spk} speaks in an Indian English accent with a confident, warm, moderately paced documentary narration, "
                "very clear audio with no background noise.")
        t0 = time.time()
        try:
            d = dtok(desc, return_tensors="pt"); p = tok(TEXT, return_tensors="pt")
            g = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask, prompt_input_ids=p.input_ids,
                               prompt_attention_mask=p.attention_mask)
            w = f"/tmp/parler_{spk}.wav"; sf.write(w, g.cpu().numpy().squeeze(), model.config.sampling_rate)
            mp3(w, f"parler_{spk}"); log("  time", f"{time.time() - t0:.0f}s")
        except Exception as e:
            log("parler", spk, "FAILED", str(e)[:150])
