"""Free pronunciation check for the civic promo: Meta MMS speech recognition (facebook/mms-1b-all, Kannada
adapter) transcribes each scene clip; the transcript is written next to the intended text (check_asr.json)."""
import os, json, sys, numpy as np, soundfile as sf, torch
from transformers import Wav2Vec2ForCTC, AutoProcessor
import scipy.signal as ss
proc = AutoProcessor.from_pretrained("facebook/mms-1b-all", target_lang="kan")
model = Wav2Vec2ForCTC.from_pretrained("facebook/mms-1b-all", target_lang="kan", ignore_mismatched_sizes=True)
out = {}
for k, text in json.load(open(os.environ.get("SRC") or "voice/civic_promo.json")):
    if not os.path.exists(f"{sys.argv[1]}/{k}.wav"): continue
    a, sr = sf.read(f"{sys.argv[1]}/{k}.wav", dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    a = ss.resample_poly(a, 16000, sr).astype("float32")
    with torch.no_grad():
        ids = model(**proc(a, sampling_rate=16000, return_tensors="pt")).logits.argmax(-1)[0]
    out[k] = {"text": text, "heard": proc.decode(ids)}
    print(k, "|", text, "\n   heard:", out[k]["heard"], flush=True)
json.dump(out, open(f"{sys.argv[1]}/check_asr.json", "w"), ensure_ascii=False, indent=1)
