"""Accent trial 2 (Vijay, 9 Dec 21:00: all four samples wrong – hard T heard as 'tha'; wants neutral Indian-English news anchor).
Sarvam Bulbul (built for Indian English, correct unaspirated T) – several male speakers on the same paragraph."""
import os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import tts as T
TEXT = ("In Hyderabad on Tuesday, Chief Minister Revanth Reddy said the Karnataka and Tamil Nadu governments will share data on the Nipah scare. "
        "The Sensex fell three hundred points, while the Reserve Bank kept its schedule for the lakh crore rupee liquidity plan. "
        "Gukesh lost game twelve in Singapore, and Modi will address the Mahagathbandhan rally in Bengaluru, near Thiruvananthapuram's border. "
        "Vaccine trials will begin in Chennai next month, officials said. Tata Motors and Telangana's Tech Mahindra reported strong data.")
OUT = "trial_accent2"; os.makedirs(OUT, exist_ok=True); rep = open(os.path.join(OUT, "report2.txt"), "a")
T.SARVAM_PACE = 0.95
for model in ("bulbul:v3",):
    for sp in ("shubh", "aditya", "rahul", "rohan", "amit", "dev", "kabir", "varun", "manan", "sumit", "ritu", "priya"):
        T.SARVAM_MODEL = model; T.SARVAM_VOICE = sp
        try:
            raw = f"/tmp/s_{sp}.wav"; open(raw, "wb").write(T._sarvam_req(T.normalize(TEXT)))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-ac", "1", "-ar", "44100", "-b:a", "128k", f"{OUT}/accent_E_sarvam_{sp}.mp3"], check=True)
            rep.write(f"{sp} ok\n")
        except Exception as e: rep.write(f"{sp} FAILED {str(e)[:150]}\n")
        rep.flush()
