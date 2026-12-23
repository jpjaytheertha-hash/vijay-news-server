"""English 'human anchor' voice samples (Vijay, 23 Dec 2026 16:45: "please use a standard audio to read the news ... currently it is like AI is reading, make it
like how kannada channel uses ... sound like some human reading"). Same story text, same Gemini TTS, four candidates so Vijay can LISTEN and pick:
  A  Fenrir + today's calm brief            (what is on air now)
  B  Fenrir + the KANNADA anchor brief      (energetic broadcast delivery - same voice, new delivery)
  C  Puck   + the KANNADA anchor brief      (the voice the Kannada channel uses)
  D  Charon + the KANNADA anchor brief
Usage: python3 anchor_samples.py [bulletin.json] -> voice_samples/anchor_<id>.mp3 (+ voice_samples/anchor_README.txt)"""
import json, os, sys, subprocess
import tts

KN_STYLE = ("You are a top Indian English TV news anchor on a national news channel. Read the following English news text exactly as written: "
            "confident, energetic, crisp, fast-paced broadcast delivery with natural rise and fall, clear emphasis on the key facts, never flat and never "
            "like reading out a list - exactly how a real, experienced human newsreader sounds, with natural breaths and the occasional short pause, not a machine. "
            "A natural, educated, neutral Indian English accent - never American or British, never sing-song or robotic. "
            "Every person's name, place name, organisation, set of initials and number is spoken as ONE smooth connected unit, with no gap in the middle. "
            "Indian words (crore, lakh, rupees, Lok Sabha) pronounced the way Indians say them. 'VNN' is the channel name: say V N N smoothly and evenly in one breath. Text:")
VARIANTS = [("A_Fenrir_current", "Fenrir", None), ("B_Fenrir_kannada_style", "Fenrir", KN_STYLE),
            ("C_Puck_kannada_style", "Puck", KN_STYLE), ("D_Charon_kannada_style", "Charon", KN_STYLE)]
cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json"))
sts = cfg["stories"]
st = next((s for s in sts if len(s.get("body", "")) > 300), sts[0])
sample = "Hello, welcome to Vijay News. " + (st.get("headline_spoken") or st["headline"]).rstrip(".") + ". " + st["body"]
sample = " ".join(sample.split()[:110])          # about 40 s of speech
os.makedirs("voice_samples", exist_ok=True)
base_style = tts.GEMINI_STYLE
for vid, voice, style in VARIANTS:
    tts.GEMINI_VOICE = voice; tts.GEMINI_STYLE = style or base_style
    wav = f"voice_samples/anchor_{vid}.wav"
    try:
        tts._gemini(sample, wav)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", wav[:-4] + ".mp3"], check=True)
        os.remove(wav); print("wrote", wav[:-4] + ".mp3", flush=True)
    except Exception as e:
        print("FAIL", vid, str(e)[:200], flush=True)
open("voice_samples/anchor_README.txt", "w").write("Same text in 4 voices/deliveries: A = on air now; B/C/D = Kannada-style anchor delivery.\nText: " + sample + "\n")
