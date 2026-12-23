"""Prints, per English Gemini key file and per TTS model, the HTTP status and Google's error summary (quota id / limit) for one tiny request. Never prints a key."""
import os, json, urllib.request, urllib.error, hashlib
import tts
body = {"contents": [{"parts": [{"text": "Say: good evening."}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Fenrir"}}}}}
for i, kf in enumerate(tts.GEMINI_KEYFILES, 1):
    if not os.path.exists(kf): print(f"key{i}: file missing"); continue
    key = open(kf).read().strip(); fp = hashlib.sha256(key.encode()).hexdigest()[:6]
    for m in tts.GEMINI_MODELS:
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json", "x-goog-api-key": key})
        try:
            r = urllib.request.urlopen(req, timeout=90); print(f"key{i} [{fp}] {m}: HTTP {r.status} OK audio returned")
        except urllib.error.HTTPError as e:
            t = e.read().decode("utf-8", "ignore")
            try:
                d = json.loads(t)["error"]; ids = [x.get("quotaId") or x.get("violations") for x in d.get("details", []) if isinstance(x, dict)]
                print(f"key{i} [{fp}] {m}: HTTP {e.code} {d.get('status')} :: {d.get('message','')[:230]!r} :: {str(ids)[:300]}")
            except Exception:
                print(f"key{i} [{fp}] {m}: HTTP {e.code} {t[:200]!r}")
        except Exception as e:
            print(f"key{i} [{fp}] {m}: {type(e).__name__} {str(e)[:120]}")
