"""Voice samples for Vijay to choose the Sarvam reader: the same news text in a few voices.
Usage: python3 sarvam_samples.py [bulletin.json]  ->  voice_samples/sarvam_<model>_<voice>.mp3
About 700 characters per voice (≈ Rs 1.5–2 each from the Sarvam credit)."""
import json, os, sys, subprocess
import tts

CANDIDATES = [   # (model, voice) – female first (the AI presenter is female), one male for a future switch
    ("bulbul:v3", "ritu"), ("bulbul:v3", "kavya"), ("bulbul:v3", "priya"), ("bulbul:v3", "shreya"),
    ("bulbul:v4-flash", "simran_en_narration"), ("bulbul:v4-flash", "sanchita_en_market"),
    ("bulbul:v3", "shubh"),
]
cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json"))
st = cfg["stories"][0]
sample = "Hello, welcome to Vijay News. " + (st.get("headline_spoken") or st["headline"]).rstrip(".") + ". " + st["body"]
os.makedirs("voice_samples", exist_ok=True)
open("voice_samples/sample_text.txt", "w").write(sample + "\n")
for model, voice in [c for c in CANDIDATES if not os.environ.get("ONLY") or c[1] in os.environ["ONLY"].split(",")]:
    tts.SARVAM_MODEL, tts.SARVAM_VOICE = model, voice
    wav = f"voice_samples/sarvam_{model.split(':')[1]}_{voice}.wav"
    try:
        tts._sarvam(sample, wav)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", wav[:-4] + ".mp3"], check=True)
        os.remove(wav); print("wrote", wav[:-4] + ".mp3", flush=True)
    except Exception as e:
        print("FAIL", model, voice, str(e)[:200], flush=True)
print(len(sample), "characters per sample")
