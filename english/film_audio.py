"""Speech-aware soundtrack swap for official films (Vijay, 8 Dec 2026: "only during the speech you allow it and rest can be
added as asked above" – keep the film's own sound while someone speaks, replace everything else with our own music).
  speech_ranges(wav, ...) -> [(start, end), ...] seconds, found with WebRTC VAD (smoothed; short blips and music dropped)
  swap(film_wav, bed_wav, out_wav, ranges=None) -> mixes: original audio only inside speech ranges, march bed elsewhere
                                                   (bed ducked to ~-17 dB under speech).  ranges may be given by the story json
                                                   ("speech": [[a, b], ...]) to override the detector.
"""
import numpy as np, subprocess, os, wave

SR = 16000


def _read16(path):
    tmp = path + ".16k.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp, "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    os.remove(tmp)
    return x


def speech_ranges(path, min_speech=1.0, join_gap=1.0):
    """Where a person speaks (faster-whisper tiny.en on the film's audio).  Returns None when no detector is available or it
    fails – the caller then keeps the film's own sound (speech is never cut).  WebRTC VAD was tried first and rejected: it
    marks pure music as speech."""
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel("tiny.en", device="cpu", compute_type="int8")
        segs, _ = m.transcribe(path, language="en", vad_filter=False, condition_on_previous_text=False, word_timestamps=False)
        rng = []
        for sg in segs:
            txt = (sg.text or "").strip().lower()
            if sg.no_speech_prob > 0.6 or sg.avg_logprob < -1.0: continue            # music / noise
            if not txt or "music" in txt or "\u266a" in txt or txt.startswith("["): continue
            if len(txt.split()) < 3: continue
            rng.append([sg.start, sg.end])
    except Exception as e:
        print("speech detector unavailable:", str(e)[:120], flush=True)
        return None
    merged = []
    for a, b in rng:
        if merged and a - merged[-1][1] <= join_gap: merged[-1][1] = b
        else: merged.append([a, b])
    return [(max(0.0, a - 0.2), b + 0.3) for a, b in merged if b - a >= min_speech]


def swap(film_wav, bed_wav, out_wav, ranges=None, sr=44100):
    def load(p):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(sr), p + ".tmp.wav"], check=True)
        with wave.open(p + ".tmp.wav", "rb") as w:
            a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        os.remove(p + ".tmp.wav"); return a
    film = load(film_wav); bed = load(bed_wav)
    if ranges is None: ranges = speech_ranges(film_wav)
    if ranges is None: return None                       # no detector: caller keeps the film's own sound
    n = len(film)
    bed = np.resize(bed, n) if len(bed) < n else bed[:n]
    gate = np.zeros(n, dtype=np.float32)
    for a, b in ranges: gate[int(a * sr):int(b * sr)] = 1.0
    k = int(0.25 * sr)                                   # 250 ms smoothing of the gate (no clicks)
    gate = np.convolve(gate, np.ones(k) / k, mode="same")
    mix = film * gate + bed * (1.0 - 0.86 * gate)       # bed down to ~-17 dB under speech
    peak = np.max(np.abs(mix)) or 1.0
    mix = mix / peak * 0.9
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return ranges
