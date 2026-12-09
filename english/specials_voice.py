"""Who narrates the VNN Specials (one place, used by features/f5_voice.py and make_bulletin.py).

Vijay, 7 Dec 2026: "for the special segment news, please use the narrator audio to be from Indian english accent, for all
types. if possible the audio what it uses in the kannada channel use the same male audio".
The Kannada channel speaks in the male Google "Puck" voice, cloned for free from kannada/voice/ref/puck_ref*.wav (read
only – the Kannada files are never changed). Options (samples: release english-voice-trial, special_*.mp3):
  kore      – the old female Kore clone (until 7 Dec)
  puck_kn2  – Kannada channel's Puck voice (ref2) speaking English with its Indian accent (F5-TTS cross-lingual clone)
  puck_kn1  – the same voice from the longer ref1 recording
  puck_en   – our English Puck recording (the act-title announcer since 6 Dec) – CHOSEN by Vijay, 7 Dec 2026 ("F is good")
Clip names: kore keeps md5(text) so old clips stay valid; every other narrator uses md5("nar_<name>|" + text), so a
change of narrator re-voices every Special once (free, in parallel) and never mixes two voices in one Special.
If any clip is missing at render time the whole Special falls back to ONE free Microsoft voice: Indian-English male
Prabhat for a male narrator (Neerja only for Kore) – never a paid voice.
"""
import hashlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NARRATOR = os.environ.get("VN_NARRATOR", "kore")   # Vijay, 9 Dec 2026 21:20: Puck/Kannada-reference voice says hard T as "tha" and all trials failed; "go ahead with the female voice we had earlier" (Kore clone, free). Was puck_kn2 (7 Dec)
# announcer (act titles / Coming up) clip names: "anncr1|" = one-breath F5 (6 Dec), "anncr2|" = paced reading (7 Dec)
ANN_PREFIX = "anncr1|" if NARRATOR == "kore" else "anncr2|"

# reference recording, its words (Latin letters for the Kannada ones so F5 can align them), speaking speed
REFS = {
    "puck_kn2": (os.path.join(ROOT, "kannada", "voice", "ref", "puck_ref2.wav"),
                 "aaropigalu innashtu aparadha krityagalige sanchu roopisuttiddaru endu poleesaru tilisiddare.", 0.95),
    "puck_kn1": (os.path.join(ROOT, "kannada", "voice", "ref", "puck_ref1.wav"),
                 "prati shanivara nadeyuva e-khata mukta mane karyakrama, ee shanivara aidu nagara palikegalalli nadeyuvudilla "
                 "endu greater bengaluru pradhikara tiliside.", 0.95),
    "puck_en": (os.path.join(HERE, "sponsor", "earthenhues_wish_voice_vnn.wav"),
                "Wishing VNN all the very best, from Lake Botanica Villa Plots, by Earthen Hues Estates.", 0.95),
}
MALE = NARRATOR != "kore"
EDGE_FALLBACK = "en-IN-PrabhatNeural" if MALE else "en-IN-NeerjaExpressiveNeural"
LABEL = {"kore": "Kore clone", "puck_kn2": "Puck clone (Kannada channel voice, Indian English)",
         "puck_kn1": "Puck clone (Kannada channel voice, Indian English)", "puck_en": "Puck clone (English)"}.get(NARRATOR, NARRATOR)


# 8 Dec 2026 09:13 (Vijay): "Mahagathbandhan" lost its G and T, "Karnataka" lost its last 'a' – both respelled in tts.PRON.
# Clips already voiced with the old reading must not be reused, so their file key carries a "pron2" salt.
PRON_RE = re.compile(r"karnataka|maha[- ]?gath?[- ]?bandhan", re.I)


def salt(text):
    return text + "|pron2" if PRON_RE.search(text) else text


def nkey(text):
    """File key of a narration clip for the current narrator."""
    t = salt(text.strip())
    return hashlib.md5((t if NARRATOR == "kore" else f"nar_{NARRATOR}|{t}").encode()).hexdigest()[:12]
