"""Civic promo narration in Puck, with an automatic pronunciation check (Vijay, 2 Dec 08:52:
'ತಿಳಿಯಿರಿ' was heard as 'ತಿಳಿಯರಿ' – correct those, check).
Each scene: record in Puck (scene text + pronunciation notes for its own words), then let Gemini listen to the
take and list every word not said exactly as written. A scene with issues is recorded again (max 4 takes);
the take with the fewest issues is kept. Writes civic_vo/sNN.wav + civic_vo/check.json."""
import json, os, re, sys, base64, urllib.request, time, subprocess
import tts

VOWEL_NOTE = (" EVERY VOWEL SIGN EXACTLY AS WRITTEN: ಿ is a short 'i', ೆ is 'e', ು is 'u' – never turn an 'i' into 'a'. "
              "Imperatives ending in -ಯಿರಿ have FOUR clear syllables with 'yi': ತಿಳಿಯಿರಿ = 'thi-li-yi-ri' (NEVER 'thi-li-ya-ri'), "
              "ನಡೆಯಿರಿ = 'na-de-yi-ri' (NEVER 'na-de-ya-ri'). Likewise ಇಳಿಯುವವರಿಗೆ = 'i-Li-yu-va-va-ri-ge', ಉಳಿಸಿ = 'u-Li-si', "
              "ಉಳಿಸುವುದು = 'u-Li-su-vu-du', ನಿಲ್ಲಿ = 'nil-li', ನಿಲ್ಲಿಸಿ = 'nil-li-si', ನಿಲ್ಲೋಣ = 'nil-lo-Na'. Read at a calm, clear public-service pace. ")

def record(text):
    t = tts.normalize(text)
    pcm = tts._gemini_pcm(tts.GEMINI_STYLE.replace(" Text:", "") + tts.letter_notes(t) + VOWEL_NOTE + " Text:\n" + t)
    raw = "/tmp/take.pcm.wav"; tts._write24(pcm, raw); return raw

def check(wav, text, key):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ar", "16000", "-ac", "1", "/tmp/chk.wav"], check=True)
    audio = base64.b64encode(open("/tmp/chk.wav", "rb").read()).decode()
    prompt = ("You are a strict native Kannada speech checker for a TV channel. The audio is a reading of this exact Kannada text:\n"
              + text + "\nListen very carefully, syllable by syllable. List EVERY word that is not pronounced exactly as written "
              "(a changed, dropped or added vowel or consonant – e.g. ತಿಳಿಯಿರಿ said as ತಿಳಿಯರಿ, ಭಾರತ said as ಭಾರತ್, a hard English T/D for ತ/ದ, "
              "ರ said as ಲ), and any skipped or extra word. Do not report accent or speed. Reply ONLY with JSON: "
              '{"issues":[{"word":"<as written>","heard":"<what was said, in Kannada letters>"}]} – an empty list if it is all correct.')
    body = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/wav", "data": audio}}, {"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0}}
    for model in ("gemini-2.5-pro", "gemini-2.5-flash"):
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": key})
            with urllib.request.urlopen(req, timeout=180) as r: d = json.load(r)
            out = json.loads(d["candidates"][0]["content"]["parts"][0]["text"])
            return [i for i in out.get("issues", []) if i.get("word") and i.get("word") != i.get("heard")], model
        except Exception as e:
            print("  check failed on", model, e, flush=True)
    return None, None

if __name__ == "__main__":
    key = open(os.path.expanduser("~/.vijaynews_gemini_key")).read().strip()
    items = json.load(open("voice/civic_promo.json"))
    only = [x.strip() for x in os.environ.get("ONLY", "").split(",") if x.strip()]
    if only: items = [x for x in items if x[0] in only]
    os.makedirs("civic_vo", exist_ok=True); report = {}
    for k, text in items:
        best = None
        for take in range(1, int(os.environ.get('MAX_TAKES') or 4) + 1):
            raw = record(text)
            issues, model = check(raw, text, key)
            n = 99 if issues is None else len(issues)
            print(f"{k} take {take}: {n} issue(s) {issues} [{model}]", flush=True)
            if best is None or n < best[0]:
                best = (n, take, issues); tts._post(raw, f"civic_vo/{k}.wav")
            if n == 0: break
        report[k] = {"take": best[1], "issues": best[2]}
    json.dump(report, open("civic_vo/check.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(report, ensure_ascii=False, indent=1))
