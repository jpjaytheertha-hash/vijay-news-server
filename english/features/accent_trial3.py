"""Accent trial 3 (Vijay 9 Dec 21:04: 'Try gemini'). Gemini TTS told to speak neutral Indian-English news-anchor style, crisp unaspirated T."""
import os, sys, subprocess, wave
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import tts as T
TEXT = ("In Hyderabad on Tuesday, Chief Minister Revanth Reddy said the Karnataka and Tamil Nadu governments will share data on the Nipah scare. "
        "The Sensex fell three hundred points, while the Reserve Bank kept its schedule for the lakh crore rupee liquidity plan. "
        "Gukesh lost game twelve in Singapore, and Modi will address the Mahagathbandhan rally in Bengaluru, near Thiruvananthapuram's border. "
        "Vaccine trials will begin in Chennai next month, officials said. Tata Motors and Telangana's Tech Mahindra reported strong data.")
STYLE = ("Read this as a neutral Indian English TV news anchor from Delhi would, like an All India Radio or NDTV English presenter. "
         "Indian English accent, not American, British or Australian. Use crisp, unaspirated retroflex T and D sounds (T as in 'ticket', never 'tha' or 'th'), "
         "pronounce Indian names and places the Indian way, calm steady normal reading pace, clear and authoritative:\n")
OUT = "trial_accent3"; os.makedirs(OUT, exist_ok=True); rep = open(os.path.join(OUT, "report3.txt"), "a")
for v in ("Puck", "Charon", "Orus", "Fenrir", "Kore"):
    T.GEMINI_VOICE = v
    try:
        pcm = T._gemini_pcm(STYLE + T.normalize(TEXT)).tobytes(); raw = f"/tmp/g_{v}.wav"
        with wave.open(raw, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-ac", "1", "-ar", "44100", "-b:a", "128k", f"{OUT}/accent_G_gemini_{v}.mp3"], check=True)
        rep.write(f"{v} ok\n")
    except Exception as e: rep.write(f"{v} FAILED {str(e)[:200]}\n")
    rep.flush()
