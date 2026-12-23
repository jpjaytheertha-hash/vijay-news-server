"""Google CLOUD Text-to-Speech Indian-English (en-IN) MALE voice samples (Vijay, 23 Dec 2026 18:25: "Try any Google India voice, male preferred").
Uses the same AI Studio / Cloud API keys as ~/.vijaynews_en_gemini_key*; prints Google's error if the Text-to-Speech API is not enabled for the key's project.
Usage: python3 gcloud_samples.py [bulletin.json] -> voice_samples/gcloud_<voice>.mp3"""
import os, sys, json, base64, urllib.request, urllib.error
import tts
cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json"))
sts = cfg["stories"]; st = next((s for s in sts if len(s.get("body", "")) > 300), sts[0])
text = "Hello, welcome to Vijay News. " + (st.get("headline_spoken") or st["headline"]).rstrip(".") + ". " + st["body"]
text = " ".join(text.split()[:110])
VOICES = ["en-IN-Chirp3-HD-Orus", "en-IN-Chirp3-HD-Charon", "en-IN-Chirp3-HD-Fenrir", "en-IN-Neural2-B", "en-IN-Neural2-C", "en-IN-Wavenet-B", "en-IN-Wavenet-C", "en-IN-Standard-B"]
os.makedirs("voice_samples", exist_ok=True)
keys = [open(f).read().strip() for f in tts.GEMINI_KEYFILES if os.path.exists(f)]
done = 0
for v in VOICES:
    ok = False; err = ""
    for ki, key in enumerate(keys, 1):
        body = {"input": {"text": text}, "voice": {"languageCode": "en-IN", "name": v}, "audioConfig": {"audioEncoding": "MP3", "speakingRate": 1.0}}
        req = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            d = json.loads(urllib.request.urlopen(req, timeout=120).read())
            open(f"voice_samples/gcloud_{v}.mp3", "wb").write(base64.b64decode(d["audioContent"])); print(f"wrote gcloud_{v}.mp3 (key{ki})", flush=True); ok = True; break
        except urllib.error.HTTPError as e:
            try: m = json.loads(e.read().decode())["error"]; err = f"HTTP {e.code} {m.get('status')} {m.get('message','')[:260]!r}"
            except Exception: err = f"HTTP {e.code}"
        except Exception as e:
            err = f"{type(e).__name__} {str(e)[:100]}"
    done += ok
    if not ok: print(f"FAIL {v}: {err}", flush=True)
open("voice_samples/gcloud_README.txt", "w").write(f"Google Cloud TTS en-IN samples, same text: {text}\n")
print("samples:", done, flush=True)
