"""FREE English voice trial for VNN English (Vijay, 2 Dec 2026 13:15: "Try anything free" – Google AI Studio credit is
used up, Sarvam costs credit). Reads the same paragraph with free engines and writes samples to trial/:
  edge    – every Microsoft en-IN female voice (free, instant)
  kokoro  – Kokoro-82M open model (Apache-2.0), CPU
  f5      – F5-TTS open model cloning OUR Kore voice from the Kore sample Vijay picked on 29 Nov (CPU)
  parler  – AI4Bharat Indic Parler-TTS, Indian English speakers (CPU)
Usage: python3 voice_trial_en.py <engine>   (writes trial/<engine>_*.wav|mp3 and trial/report_<engine>.txt)
"""
import os, subprocess, sys, time

TEXT = ("India's Army is one of the largest in the world, with about one point two million soldiers. "
        "Over the last two years, it has begun the biggest change to its own structure in decades. "
        "Every infantry battalion is getting its own drone platoon, and new battle groups can be ready within forty-eight hours.")
OUT = "trial"; os.makedirs(OUT, exist_ok=True)
eng = sys.argv[1]
rep = open(os.path.join(OUT, f"report_{eng}.txt"), "a")


def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); rep.write(s + "\n"); rep.flush()


def dur(p):
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                    capture_output=True, text=True).stdout.strip())
    except Exception:
        return 0.0


if eng == "edge":
    import asyncio, edge_tts
    vs = asyncio.run(edge_tts.list_voices())
    names = [v["ShortName"] for v in vs if v["Locale"] == "en-IN" and v["Gender"] == "Female"]
    log("en-IN female voices:", names)
    for n in names:
        for rate in ("+0%", "-5%"):
            p = os.path.join(OUT, f"edge_{n}_{rate.replace('%', 'pct').replace('+', 'p').replace('-', 'm')}.mp3")
            try:
                asyncio.run(edge_tts.Communicate(TEXT, n, rate=rate).save(p)); log("edge", n, rate, "ok", f"{dur(p):.1f}s")
            except Exception as e:
                log("edge", n, rate, "FAILED", str(e)[:120])

elif eng == "kokoro":
    t0 = time.time()
    from kokoro import KPipeline
    import soundfile as sf, numpy as np
    for lang, voices in (("a", ["af_heart", "af_bella", "hf_alpha", "hf_beta"]), ("b", ["bf_emma", "bf_isabella"])):
        pipe = KPipeline(lang_code=lang)
        for v in voices:
            t1 = time.time()
            try:
                audio = np.concatenate([a for _, _, a in pipe(TEXT, voice=v, speed=0.95)])
                p = os.path.join(OUT, f"kokoro_{v}.wav"); sf.write(p, audio, 24000)
                log("kokoro", v, f"{len(audio) / 24000:.1f}s audio in {time.time() - t1:.0f}s")
            except Exception as e:
                log("kokoro", v, "FAILED", str(e)[:150])
    log("kokoro total", f"{time.time() - t0:.0f}s")

elif eng == "f5":
    # reference: the first ~11 s of the Kore sample (google_Kore.mp3), its words from sample_text.txt
    ref_mp3, ref_txt = sys.argv[2], sys.argv[3]
    words = open(ref_txt).read().split()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", ref_mp3, "-t", "11", "-ac", "1", "-ar", "24000", "ref.wav"], check=True)
    # rough transcript of those 11 s: Kore read ~2.6 words/s; let F5 transcribe it itself if words are unsure
    ref_text = ""   # empty → F5-TTS transcribes the reference with Whisper (exact words matter for cloning quality)
    t0 = time.time()
    p = os.path.join(OUT, "f5_kore_clone.wav")
    r = subprocess.run(["f5-tts_infer-cli", "--model", "F5TTS_v1_Base", "--ref_audio", "ref.wav", "--ref_text", ref_text,
                        "--gen_text", TEXT, "--output_dir", OUT, "--output_file", "f5_kore_clone.wav", "--device", "cpu"],
                       capture_output=True, text=True)
    log("f5 rc", r.returncode, (r.stderr or "")[-600:])
    log("f5", f"{dur(p):.1f}s audio in {time.time() - t0:.0f}s" if os.path.exists(p) else "no output")

elif eng == "parler":
    import torch, soundfile as sf
    from parler_tts import ParlerTTSForConditionalGeneration
    from transformers import AutoTokenizer
    t0 = time.time()
    mid = "ai4bharat/indic-parler-tts"
    model = ParlerTTSForConditionalGeneration.from_pretrained(mid)
    tok = AutoTokenizer.from_pretrained(mid); dtok = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path)
    log("parler load", f"{time.time() - t0:.0f}s")
    for spk in ("Mary", "Swapna", "Thoma"):
        desc = (f"{spk} speaks in a warm, confident, clear Indian English voice at a moderate, natural pace, like a "
                f"national news presenter. The recording is very high quality with no background noise.")
        t1 = time.time()
        try:
            d = dtok(desc, return_tensors="pt"); pr = tok(TEXT, return_tensors="pt")
            g = model.generate(input_ids=d.input_ids, attention_mask=d.attention_mask,
                               prompt_input_ids=pr.input_ids, prompt_attention_mask=pr.attention_mask)
            a = g.cpu().numpy().squeeze(); p = os.path.join(OUT, f"parler_{spk}.wav")
            sf.write(p, a, model.config.sampling_rate)
            log("parler", spk, f"{len(a) / model.config.sampling_rate:.1f}s audio in {time.time() - t1:.0f}s")
        except Exception as e:
            log("parler", spk, "FAILED", str(e)[:150])
