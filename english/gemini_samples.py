"""Female Google (Gemini) voice samples for Vijay to choose the bulletin reader (Vijay, 29 Nov 10:36: "try something
similar [to Puck] female, it must be sounding like real human"). Same news text and same newsreader brief as the bulletin.
Usage: python3 gemini_samples.py [bulletin.json] -> voice_samples/google_<voice>.mp3"""
import json, os, sys, subprocess
import tts

VOICES = ["Kore", "Aoede", "Sulafat", "Despina", "Erinome", "Gacrux", "Leda", "Achernar"]
cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json"))
st = cfg["stories"][0]
sample = "Hello, welcome to Vijay News. " + (st.get("headline_spoken") or st["headline"]).rstrip(".") + ". " + st["body"]
os.makedirs("voice_samples", exist_ok=True)
only = [v for v in os.environ.get("ONLY", "").split(",") if v]
for v in [v for v in VOICES if not only or v in only]:
    tts.GEMINI_VOICE = v
    wav = f"voice_samples/google_{v}.wav"
    try:
        tts._gemini(sample, wav)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", wav[:-4] + ".mp3"], check=True)
        os.remove(wav); print("wrote", wav[:-4] + ".mp3", flush=True)
    except Exception as e:
        print("FAIL", v, str(e)[:200], flush=True)
