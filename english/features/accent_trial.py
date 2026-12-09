"""Accent trial (Vijay, 9 Dec 2026 09:29: "the narration pronunciation is still not Indian – several terms sound American or
Australian"). Reads the SAME news paragraph (full of Indian names / words) four ways so the Indian-English one can be picked by ear:
  A_kn2_now      – what is on air now: Kannada-channel Puck ref2 cloned by F5 (English text, Kannada reference)
  B_puck_en      – our English Puck recording as the reference
  C_prabhat_clone– F5 cloning an Indian-English reference made with Microsoft en-IN-PrabhatNeural (accent comes from the reference)
  D_prabhat      – Microsoft en-IN-PrabhatNeural direct, -5 %
Usage: python3 features/accent_trial.py   → trial_accent/accent_*.mp3 (+ report)"""
import asyncio, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
import tts as T
TEXT = ("In Hyderabad on Tuesday, Chief Minister Revanth Reddy said the Karnataka and Tamil Nadu governments will share data on the Nipah scare. "
        "The Sensex fell three hundred points, while the Reserve Bank kept its schedule for the lakh crore rupee liquidity plan. "
        "Gukesh lost game twelve in Singapore, and Modi will address the Mahagathbandhan rally in Bengaluru, near Thiruvananthapuram's border. "
        "Vaccine trials will begin in Chennai next month, officials said.")
OUT = "trial_accent"; os.makedirs(OUT, exist_ok=True)
rep = open(os.path.join(OUT, "report.txt"), "a")
def log(*a): s = " ".join(map(str, a)); print(s, flush=True); rep.write(s + "\n"); rep.flush()
def mp3(wav, name):
    p = os.path.join(OUT, f"accent_{name}.mp3")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "44100", "-b:a", "128k", p], check=True); log(name, "ok")
import edge_tts
spoken = T.normalize(TEXT)
async def edge(text, voice, rate, out): await edge_tts.Communicate(text, voice, rate=rate).save(out)
asyncio.run(edge(spoken, "en-IN-PrabhatNeural", "-5%", "/tmp/d.mp3")); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/d.mp3", "/tmp/d.wav"], check=True); mp3("/tmp/d.wav", "D_prabhat")
REFT = "Good evening. This is the Vijay News bulletin from Bengaluru, with the latest headlines from India and around the world."
asyncio.run(edge(REFT, "en-IN-PrabhatNeural", "-5%", "/tmp/pref.mp3")); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/pref.mp3", "-ac", "1", "-ar", "24000", "/tmp/pref.wav"], check=True)
import specials_voice as SV
from f5_tts.api import F5TTS
tts = F5TTS(model="F5TTS_v1_Base", device="cpu")
for name, (src, rt) in (("A_kn2_now", (SV.REFS["puck_kn2"][0], SV.REFS["puck_kn2"][1])), ("B_puck_en", (SV.REFS["puck_en"][0], SV.REFS["puck_en"][1])), ("C_prabhat_clone", ("/tmp/pref.wav", REFT))):
    r24 = f"/tmp/{name}_ref.wav"; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "24000", r24], check=True)
    t0 = time.time(); w = f"/tmp/{name}.wav"
    try: tts.infer(ref_file=r24, ref_text=rt, gen_text=spoken, file_wave=w, remove_silence=False, speed=0.9, nfe_step=32, seed=7); mp3(w, name); log(name, f"{time.time()-t0:.0f}s")
    except Exception as e: log(name, "FAILED", repr(e)[:200])
