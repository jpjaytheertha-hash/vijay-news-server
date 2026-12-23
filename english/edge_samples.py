"""Microsoft Indian-English NEURAL voices (free, no key, no spend cap) - male first (Vijay, 23 Dec 2026 18:25: "Try any Google India voice ... male preferred"; Google Cloud TTS
refuses these API keys, so this is the free alternative). Usage: python3 edge_samples.py [bulletin.json] -> voice_samples/edge_<voice>_<rate>.mp3"""
import sys, json, os, asyncio
import edge_tts
cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json"))
sts = cfg["stories"]; st = next((s for s in sts if len(s.get("body", "")) > 300), sts[0])
text = "Hello, welcome to Vijay News. " + (st.get("headline_spoken") or st["headline"]).rstrip(".") + ". " + st["body"]
text = " ".join(text.split()[:110])
os.makedirs("voice_samples", exist_ok=True)
CASES = [("en-IN-PrabhatNeural", "+0%", "+0Hz"), ("en-IN-PrabhatNeural", "+8%", "-2Hz"), ("en-IN-NeerjaExpressiveNeural", "+5%", "+0Hz"), ("en-IN-NeerjaNeural", "+5%", "+0Hz")]
async def main():
    for v, r, p in CASES:
        out = f"voice_samples/edge_{v}_{r.replace('+','p').replace('%','')}.mp3"
        try:
            await edge_tts.Communicate(text, v, rate=r, pitch=p).save(out); print("wrote", out, flush=True)
        except Exception as e:
            print("FAIL", v, str(e)[:160], flush=True)
asyncio.run(main())
