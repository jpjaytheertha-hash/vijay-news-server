"""Free, non-Google Kannada voice trial (Vijay 2 Dec 10:06: 'find any python script or alternative so that we get the
required output as Puck but don't depend on Google'). Writes trial/<engine>.wav + trial/report.txt."""
import os, sys, time, json, subprocess, traceback
os.makedirs("trial", exist_ok=True)
TEXT = ("ಬೆಂಗಳೂರಿನ ಹತ್ತು ದಿನಗಳ ನಗರ ಉತ್ಸವ ಬೆಂಗಳೂರು ಜಾತ್ರೆ ಡಿಸೆಂಬರ್ ನಾಲ್ಕರಿಂದ ಹದಿಮೂರರವರೆಗೆ ನಡೆಯಲಿದೆ. "
        "ಸರ್ಕಾರಿ ಸಂಸ್ಥೆಗಳು ಆಯೋಜಿಸುವ ಎಲ್ಲಾ ಕಾರ್ಯಕ್ರಮಗಳಿಗೆ ಪ್ರವೇಶ ಉಚಿತ. "
        "ಲೋಕಸಭೆಯಲ್ಲಿ ಮಸೂದೆಯ ಪರವಾಗಿ ಮುನ್ನೂರ ಅರವತ್ತಮೂರು, ವಿರುದ್ಧವಾಗಿ ನೂರ ಅರವತ್ತಾರು ಮತಗಳು ಬಿದ್ದವು.")
refs = json.load(open("voice/ref/refs.json"))
if os.environ.get("VT_STORY"):   # a full news story (Vijay 2 Dec 12:01: judge on a real reading)
    _b = json.load(open("bulletin.json"))["stories"]
    TEXT = next((s_["body"] for s_ in _b if s_.get("headline","").find(os.environ["VT_STORY"]) >= 0), TEXT)
rep = []
def log(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); rep.append(s)
which = sys.argv[1:] or ["indicf5", "parler", "edge", "mms"]

if "indicf5" in which:
    try:
        t0 = time.time()
        from transformers import AutoModel
        import numpy as np, soundfile as sf
        m = AutoModel.from_pretrained("ai4bharat/IndicF5", trust_remote_code=True, token=os.environ.get("HF_TOKEN") or None)
        log("indicf5 load", round(time.time()-t0), "s")
        for ref in ("puck_ref1.wav", "puck_ref2.wav"):
            t0 = time.time()
            a = m(TEXT, ref_audio_path="voice/ref/" + ref, ref_text=refs[ref])
            a = np.asarray(a, dtype=np.float32); a = a / max(1e-6, float(np.abs(a).max())) * 0.9 if a.dtype != np.int16 else a
            out = f"trial/indicf5_{ref[:-4]}.wav"; sf.write(out, a, 24000)
            d = len(a) / 24000; log("indicf5", ref, "audio", round(d, 1), "s in", round(time.time()-t0), "s  (x%.2f realtime)" % ((time.time()-t0)/d))
    except Exception as e:
        log("indicf5 FAILED:", repr(e)[:400]); traceback.print_exc()

if "parler" in which:
    try:
        t0 = time.time()
        import torch, soundfile as sf
        from parler_tts import ParlerTTSForConditionalGeneration
        from transformers import AutoTokenizer
        mid = "ai4bharat/indic-parler-tts"; tok = dict(token=os.environ.get("HF_TOKEN") or None)
        model = ParlerTTSForConditionalGeneration.from_pretrained(mid, **tok)
        tz = AutoTokenizer.from_pretrained(mid, **tok)
        dtz = AutoTokenizer.from_pretrained(model.config.text_encoder._name_or_path, **tok)
        log("parler load", round(time.time()-t0), "s")
        for spk in ("Suresh", "Anu"):
            t0 = time.time()
            desc = (f"{spk} speaks in a clear, confident, warm news-reader voice at a natural moderate pace with natural intonation. "
                    "The recording is very high quality, close-sounding, with no background noise.")
            d_ = dtz(desc, return_tensors="pt"); p_ = tz(TEXT, return_tensors="pt")
            g = model.generate(input_ids=d_.input_ids, attention_mask=d_.attention_mask, prompt_input_ids=p_.input_ids, prompt_attention_mask=p_.attention_mask)
            a = g.cpu().numpy().squeeze(); out = f"trial/parler_{spk}.wav"; sf.write(out, a, model.config.sampling_rate)
            d = len(a) / model.config.sampling_rate; log("parler", spk, "audio", round(d, 1), "s in", round(time.time()-t0), "s")
    except Exception as e:
        log("parler FAILED:", repr(e)[:400]); traceback.print_exc()

if "edge" in which:
    for v in ("kn-IN-GaganNeural", "kn-IN-SapnaNeural"):
        try:
            subprocess.run(["edge-tts", "--voice", v, "--text", TEXT, "--write-media", f"trial/edge_{v}.mp3"], check=True, timeout=120)
            log("edge", v, "ok")
        except Exception as e:
            log("edge", v, "FAILED", repr(e)[:200])
if "mms" in which:
    try:
        t0 = time.time()
        import torch, soundfile as sf
        from transformers import VitsModel, AutoTokenizer
        m = VitsModel.from_pretrained("facebook/mms-tts-kan"); tk = AutoTokenizer.from_pretrained("facebook/mms-tts-kan")
        with torch.no_grad(): w = m(**tk(TEXT, return_tensors="pt")).waveform[0].numpy()
        sf.write("trial/mms_kan.wav", w, m.config.sampling_rate); log("mms ok", round(time.time()-t0), "s")
    except Exception as e:
        log("mms FAILED:", repr(e)[:300])
open(f"trial/report_{'_'.join(which)}.txt", "w").write("\n".join(rep) + "\n")
