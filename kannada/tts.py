"""Kannada voice: Microsoft neural voice via edge-tts (Mac), offline espeak-ng fallback.
Usage: synth(text, out_wav).  Env: VN_VOICE (kn-IN-SapnaNeural | kn-IN-GaganNeural), VN_RATE, VN_PITCH."""
import subprocess, shutil, os, asyncio, re
os.environ["PATH"] = "/opt/homebrew/bin:/usr/local/bin:" + os.environ.get("PATH", "")

VOICE = os.environ.get("VN_VOICE", "kn-IN-SapnaNeural")
RATE = os.environ.get("VN_RATE", "+10%")
PITCH = os.environ.get("VN_PITCH", "+2Hz")

KN = "ಀ-೿‌‍"
VIRAMA, ZWNJ = "್", "‌"

# Spoken forms (longest keys first so "ಡಿಸಿಎಂ" wins over "ಸಿಎಂ")
SPOKEN = {
    "ಡಿಸಿಎಂ": "ಉಪಮುಖ್ಯಮಂತ್ರಿ", "ಸಿಎಂ": "ಮುಖ್ಯಮಂತ್ರಿ", "ಕಿ.ಮೀ.": "ಕಿಲೋಮೀಟರ್",
    "COP31": "ಕಾಪ್ ಮೂವತ್ತೊಂದು", "CNN": "ಸಿಎನ್ಎನ್", "EU": "ಯುರೋಪಿಯನ್ ಒಕ್ಕೂಟ",
    "–": " ", "—": ", ",
}
# Kannada spellings of single English letters, used as initials in names
LETTERS = ["ಡಬ್ಲ್ಯು", "ಎಕ್ಸ್", "ಕ್ಯೂ", "ಜೆಡ್", "ಎಚ್", "ಹೆಚ್", "ಎಫ್", "ಎಲ್", "ಎಂ", "ಎನ್", "ಆರ್", "ಎಸ್",
           "ಎ", "ಬಿ", "ಸಿ", "ಡಿ", "ಇ", "ಜಿ", "ಐ", "ಜೆ", "ಕೆ", "ಒ", "ಪಿ", "ಟಿ", "ಯು", "ವಿ", "ವೈ"]
INIT = "(?:" + "|".join(LETTERS) + ")"


# Month abbreviations before a date: "ಡಿ.4" -> "ಡಿಸೆಂಬರ್ 4"
MONTHS = {"ಜ": "ಜನವರಿ", "ಫೆ": "ಫೆಬ್ರವರಿ", "ಮಾ": "ಮಾರ್ಚ್", "ಏ": "ಏಪ್ರಿಲ್", "ಜೂ": "ಜೂನ್", "ಜು": "ಜುಲೈ",
          "ಆ": "ಆಗಸ್ಟ್", "ಸೆ": "ಸೆಪ್ಟೆಂಬರ್", "ಅ": "ಅಕ್ಟೋಬರ್", "ನ": "ನವೆಂಬರ್", "ಡಿ": "ಡಿಸೆಂಬರ್"}
KN_NUM = ["", "ಒಂದು", "ಎರಡು", "ಮೂರು", "ನಾಲ್ಕು", "ಐದು", "ಆರು", "ಏಳು", "ಎಂಟು", "ಒಂಬತ್ತು", "ಹತ್ತು", "ಹನ್ನೊಂದು",
          "ಹನ್ನೆರಡು", "ಹದಿಮೂರು", "ಹದಿನಾಲ್ಕು", "ಹದಿನೈದು", "ಹದಿನಾರು", "ಹದಿನೇಳು", "ಹದಿನೆಂಟು", "ಹತ್ತೊಂಬತ್ತು", "ಇಪ್ಪತ್ತು",
          "ಇಪ್ಪತ್ತೊಂದು", "ಇಪ್ಪತ್ತೆರಡು", "ಇಪ್ಪತ್ತಮೂರು", "ಇಪ್ಪತ್ನಾಲ್ಕು", "ಇಪ್ಪತ್ತೈದು", "ಇಪ್ಪತ್ತಾರು", "ಇಪ್ಪತ್ತೇಳು",
          "ಇಪ್ಪತ್ತೆಂಟು", "ಇಪ್ಪತ್ತೊಂಬತ್ತು", "ಮೂವತ್ತು", "ಮೂವತ್ತೊಂದು"]
_TENS = {20: "ಇಪ್ಪತ್ತು", 30: "ಮೂವತ್ತು", 40: "ನಲವತ್ತು", 50: "ಐವತ್ತು", 60: "ಅರವತ್ತು", 70: "ಎಪ್ಪತ್ತು", 80: "ಎಂಬತ್ತು", 90: "ತೊಂಬತ್ತು"}
_VSIGN = {"ಒ": "ೊ", "ಎ": "ೆ", "ಐ": "ೈ", "ಆ": "ಾ", "ಏ": "ೇ", "ಇ": "ಿ", "ಉ": "ು", "ಓ": "ೋ"}
# Vijay, 1 Dec 17:33: 776 was read "ಏಳನೂಲ ಎಪ್ಪತ್ತಾರು" – the joined ಏಳುನೂರ is slurred, so 600/700/800 are two clear words
_HUND = {1: "ನೂರು", 2: "ಇನ್ನೂರು", 3: "ಮುನ್ನೂರು", 4: "ನಾನೂರು", 5: "ಐನೂರು", 6: "ಆರು ನೂರು", 7: "ಏಳು ನೂರು", 8: "ಎಂಟು ನೂರು", 9: "ಒಂಬೈನೂರು"}
def kn_number(n):
    """Integer -> spoken Kannada words, the way a news reader says it (390 -> ಮುನ್ನೂರ ತೊಂಬತ್ತು, 2027 -> ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೇಳು)."""
    if n == 0: return "ಸೊನ್ನೆ"
    if n < 20: return ["", "ಒಂದು", "ಎರಡು", "ಮೂರು", "ನಾಲ್ಕು", "ಐದು", "ಆರು", "ಏಳು", "ಎಂಟು", "ಒಂಬತ್ತು", "ಹತ್ತು", "ಹನ್ನೊಂದು",
                       "ಹನ್ನೆರಡು", "ಹದಿಮೂರು", "ಹದಿನಾಲ್ಕು", "ಹದಿನೈದು", "ಹದಿನಾರು", "ಹದಿನೇಳು", "ಹದಿನೆಂಟು", "ಹತ್ತೊಂಬತ್ತು"][n]
    if n < 100:
        t, u = _TENS[n // 10 * 10], n % 10
        if not u: return t
        uw = kn_number(u); stem = t[:-1]          # "ಇಪ್ಪತ್ತ"
        return stem + _VSIGN[uw[0]] + uw[1:] if uw[0] in _VSIGN else stem + uw
    if n < 1000:
        h, r = _HUND[n // 100], n % 100
        return h if not r else h[:-1] + " " + kn_number(r)          # ಮುನ್ನೂರ ತೊಂಬತ್ತು
    for size, word, joined in ((10**7, "ಕೋಟಿ", "ಕೋಟಿ"), (10**5, "ಲಕ್ಷ", "ಲಕ್ಷದ"), (1000, "ಸಾವಿರ", "ಸಾವಿರದ")):
        if n >= size:
            q, r = divmod(n, size)
            # Vijay, 8 Dec: nifty 25,100 was voiced "ಸಾವಿರದ ... ನೂರು" with a gap, so the nooru sounded like a separate number;
            # 100-199 after a thousand/lakh is run on as ONE word (ಸಾವಿರದನೂರು) so the voice does not pause before it
            rest = kn_number(r) if r else ""
            sep = "" if (r and 100 <= r < 200 and size < 10**7) else " "
            return (kn_number(q) + " " + (joined if r else word) + (sep + rest if r else "")).strip()
def _num_words(m):
    ip, dp, suf = m.group(1).replace(",", ""), m.group(2), m.group(3) or ""
    try: w = kn_number(int(ip))
    except Exception: return m.group(0)
    if dp: w += " ಪಾಯಿಂಟ್ " + " ".join(kn_number(int(c)) for c in dp)
    if suf:   # Kannada suffix glued to the number: "4ನೇ" -> "ನಾಲ್ಕನೇ", "390ರಷ್ಟು" -> "ಮುನ್ನೂರ ತೊಂಬತ್ತರಷ್ಟು"
        w = (w[:-1] if w.endswith("ು") else w) + suf
    return w
def spell_numbers(text):
    text = re.sub(r"(\d+)\s*[-–]\s*(\d+)\s*%", lambda m: "ಶೇಕಡಾ " + kn_number(int(m.group(1)))[:-1] + "ರಿಂದ " + kn_number(int(m.group(2))), text)
    text = re.sub(r"(\d+(?:,\d{2,3})*(?:\.\d+)?)\s*%", lambda m: "ಶೇಕಡಾ " + m.group(1), text)
    text = re.sub(r"(\d)\s+(ರಂದು|ರಿಂದ|ರವರೆಗೆ|ರಷ್ಟು|ರಲ್ಲಿ|ನೇ)(?![{KN}])".replace("{KN}", KN), r"\1\2", text)
    return re.sub(rf"(?<![\d.])(\d{{1,3}}(?:,\d{{2,3}})+|\d+)(?:\.(\d+))?([{KN}][{KN}\u200c]*)?", _num_words, text)
def _date_range(m):
    # Vijay, 26 Nov: "ಫೆ.8-12" must be read "ಫೆಬ್ರವರಿ ಎಂಟರಿಂದ ಹನ್ನೆರಡನೇ ತಾರೀಕಿನವರೆಗೆ", not "ಎಂಟು ಹನ್ನೆರಡು"
    mon, a, b = m.group(1), int(m.group(2)), int(m.group(3))
    mon = MONTHS.get(mon.rstrip(". "), mon.rstrip(". "))
    if not (1 <= a <= 31 and 1 <= b <= 31): return m.group(0)
    return f"{mon} {KN_NUM[a][:-1]}ರಿಂದ {KN_NUM[b][:-1]}ನೇ ತಾರೀಕಿನವರೆಗೆ"
TITLES = {"ಡಾ": "ಡಾಕ್ಟರ್", "ಪ್ರೊ": "ಪ್ರೊಫೆಸರ್", "ಶ್ರೀ": "ಶ್ರೀ", "ಶ್ರೀಮತಿ": "ಶ್ರೀಮತಿ"}
# Acronyms written in Kannada letters are read letter by letter: "ಐಸಿಎಂಆರ್" -> "ಐ ಸಿ ಎಂ ಆರ್"
ACR_SUFFIX = ["ಯೊಂದಿಗೆ", "ನೊಂದಿಗೆ", "ಯಲ್ಲಿ", "ನಲ್ಲಿ", "ಗಳಲ್ಲಿ", "ಯಿಂದ", "ನಿಂದ", "ಯನ್ನು", "ನ್ನು", "ಗಳನ್ನು", "ಗಳು", "ಗಳ",
              "ಗೆ", "ಕ್ಕೆ", "ಯು", "ಯ", "ನ", "ದ", "ಇಂದ", "ಅನ್ನು", "ಅಲ್ಲಿ", "ಇಗೆ", "ಉ", "ಎ", ""]
ACR_KEEP = {"ಬಿಸಿ", "ಸಿಡಿ", "ಇಡೀ", "ಎಂದು"}
ACR_TOK = sorted(LETTERS + ["ಐ", "ಒ", "ಯೂ", "ಇಎ"], key=len, reverse=True)
def _spell(word):
    w = word.replace(ZWNJ, "")
    if w in ACR_KEEP: return None
    for suf in ACR_SUFFIX:
        if suf and not w.endswith(suf): continue
        core = w[:len(w) - len(suf)] if suf else w
        toks, i = [], 0
        while i < len(core):
            t = next((t for t in ACR_TOK if core.startswith(t, i)), None)
            if not t: break
            toks.append(t); i += len(t)
        if i == len(core) and len(toks) >= 2 and core not in ACR_KEEP:
            return " ".join(toks) + (ZWNJ + suf if suf and toks[-1].endswith(VIRAMA) else suf)
    return None

def _join(parts):
    out = parts[0]
    for p in parts[1:]:
        out += (ZWNJ if out.endswith(VIRAMA) else "") + p
    return out

# Words the voices mispronounce -> spoken alternative with the same meaning (screen text unchanged).
# Vijay, 25 Nov 2026: "the pronunciation of mattu is incorrect".
# Vijay, 27 Nov: "ಬಣ್ಣಿಸಲಾಗಿದೆ is pronounced wrong as 'bannalisalagide'" – the voice stumbles on ಣ್ಣಿಸ; say the
# same meaning with ವರ್ಣಿಸಲಾಗಿದೆ (clear and natural). Spoken text only – on-screen text is unchanged.
# Vijay, 27 Nov 23:04: "ಮತ್ತು is again pronounced maTTu … rules to be followed strictly" – he chose: the voice says ಹಾಗೂ
# wherever the script has ಮತ್ತು (guaranteed, no hard T). On-screen text keeps ಮತ್ತು. ಮತ್ತೆ ("again") is a different word – unchanged.
SAY_INSTEAD = {"VNN": "ವಿಎನ್‌ಎನ್", "ಮತ್ತು": "ಹಾಗೂ", "ಬಣ್ಣಿಸಲಾಗಿದೆ": "ವರ್ಣಿಸಲಾಗಿದೆ", "ಬಣ್ಣಿಸಿದ್ದಾರೆ": "ವರ್ಣಿಸಿದ್ದಾರೆ", "ಬಣ್ಣಿಸಿದರು": "ವರ್ಣಿಸಿದರು", "ಬಣ್ಣಿಸಿದೆ": "ವರ್ಣಿಸಿದೆ"}
# Vijay, 27 Nov: "the word FINAL should be pronounced as in English" – ಫ here is the English 'f', not 'ph'
ENGLISH_F_HINT = (" English loanwords are said the way Indian TV anchors say them (Indian English, not American or British): ಫ಼ೈನಲ್ = 'fai-nal' with a clear 'f' and the 'nal' fully spoken, "
                  "ಸೆಮಿಫ಼ೈನಲ್ = 'semi-fainal' said as ONE word in one breath with no pause, ಕ್ವಾರ್ಟರ್‌ಫ಼ೈನಲ್ likewise one word "
                  "(never an aspirated 'ph'); likewise ಫುಟ್‌ಬಾಲ್ = 'football', ಫೋನ್ = 'phone', ಫೇಸ್‌ಬುಕ್ = 'Facebook', ಫಿಲ್ಮ್ = 'film'. Wherever a ಫ carries a dot (ಫ಼) it is the English 'f' sound (ಆಫ಼್ = 'off', ಫ಼್ರೀ = 'free', ಟ್ರೋಫ಼ಿ = 'trophy'). "
                  "Read ONLY the numbered/given text – never add a greeting, a sign-off or the channel name that is not in the text. "
                  "The channel name ವಿಎನ್‌ಎನ್ is the three English letters V-N-N, said one by one like an international news network ('vee en en'), never as a word. "
                  "If the text itself contains the channel's sign-off line, say it warmly like a TV anchor.")   # e.g. {"ಮತ್ತು": "ಹಾಗೂ"} – Vijay chose to keep ಮತ್ತು with the corrected pronunciation hint (25 Nov)

# Vijay, 27 Nov: "the word FINAL should be pronounced as in English" (in every script: bulletin, promo, Shorts, both
# voices) – English sports words are given to the voice in English letters, so neither voice says 'phainal'.
# Vijay, 27 Nov (later): "FINAL is like in English, make it Indian accent, and 'semi final' to be said as one word,
# as real humans pronounce" -> Kannada letters with the English-f mark (ಫ಼), Indian TV-anchor style 'fai-nal';
# semi-final / quarter-final joined into ONE word (no space, no hyphen) so there is no pause in the middle.
ENGLISH_WORDS = [("ಕ್ವಾರ್ಟರ್‌ಫೈನಲ್", "ಕ್ವಾರ್ಟರ್‌ಫ಼ೈನಲ್"), ("ಕ್ವಾರ್ಟರ್ ಫೈನಲ್", "ಕ್ವಾರ್ಟರ್‌ಫ಼ೈನಲ್"), ("ಕ್ವಾರ್ಟರ್-ಫೈನಲ್", "ಕ್ವಾರ್ಟರ್‌ಫ಼ೈನಲ್"),
                 ("ಸೆಮಿಫೈನಲ್", "ಸೆಮಿಫ಼ೈನಲ್"), ("ಸೆಮಿ ಫೈನಲ್", "ಸೆಮಿಫ಼ೈನಲ್"), ("ಸೆಮಿ-ಫೈನಲ್", "ಸೆಮಿಫ಼ೈನಲ್"), ("ಫೈನಲ್", "ಫ಼ೈನಲ್"),
                 ("semi-final", "ಸೆಮಿಫ಼ೈನಲ್"), ("semi final", "ಸೆಮಿಫ಼ೈನಲ್"), ("semifinal", "ಸೆಮಿಫ಼ೈನಲ್"), ("quarter-final", "ಕ್ವಾರ್ಟರ್‌ಫ಼ೈನಲ್"),
                 # Vijay, 27 Nov: "pronunciation of FINANCIAL is said a P ..make it as in english. Check all thoroughly"
                 ("ಫೈನಾನ್ಶಿಯಲ್", "financial"), ("ಫೈನಾನ್ಷಿಯಲ್", "financial"), ("ಫೈನಾನ್ಸ್", "finance"), ("ಫಿನ್‌ಟೆಕ್", "fintech"),
                 ("ಫೇಸ್‌ಬುಕ್", "Facebook"), ("ಫೇಸ್ ಬುಕ್", "Facebook"), ("ಫುಟ್‌ಬಾಲ್", "football"), ("ಫುಟ್ಬಾಲ್", "football"),
                 ("ಫೋನ್", "phone"), ("ಸ್ಮಾರ್ಟ್‌ಫೋನ್", "smartphone"), ("ಫೋಟೋ", "photo"), ("ಫ್ಲೈಟ್", "flight"), ("ಫೀಚರ್", "feature"),
                 ("ಫ್ಯಾಕ್ಟರಿ", "factory"), ("ಫೆಡರಲ್", "federal"), ("ಫೆಡರೇಶನ್", "federation"), ("ಫಂಡ್", "fund"), ("ಫೈಲ್", "file"),
                 ("ಫಾಸ್ಟ್‌ಟ್ಯಾಗ್", "FASTag"), ("ಫ್ರಾನ್ಸ್", "France"), ("ಫಿಫಾ", "FIFA"), ("ಟ್ರೋಫಿ", "trophy"), ("ಆಫೀಸ್", "office"),
                 ("ಸಾಫ್ಟ್‌ವೇರ್", "software"), ("ಇನ್ಫೋಸಿಸ್", "Infosys"), ("ಡಿಫೆನ್ಸ್", "defence"), ("ಫಿಲ್ಮ್", "film"), ("ಫ್ಯಾಷನ್", "fashion"),
                 ("ಫೀಸ್", "fees"), ("ಫಿಟ್ನೆಸ್", "fitness"), ("ಫಾರೆಕ್ಸ್", "forex"), ("ಫಾರ್ಮುಲಾ", "formula"), ("ಫ್ರೀ", "free")]
ENGLISH_WORDS.sort(key=lambda kv: -len(kv[0]))   # longest first (ಸ್ಮಾರ್ಟ್‌ಫೋನ್ before ಫೋನ್)

F_LOANS = ["ಟ್ರೋಫಿ", "ಆಫೀಸ್", "ಆಫೀಸರ್", "ಫೋನ್", "ಫೇಸ್‌ಬುಕ್", "ಫುಟ್‌ಬಾಲ್", "ಫಿಲ್ಮ್", "ಫ್ಯಾಷನ್", "ಫೀಸ್", "ಫೋಟೋ", "ಫ್ಲೈಟ್",
           "ಫೆಡರೇಶನ್", "ಫಂಡ್", "ಫಾರ್ಮ್", "ಫೈಲ್", "ಫ್ಯಾನ್", "ಫಾಸ್ಟ್", "ಫಿಟ್", "ಫಿಫಾ", "ಡಿಫೆನ್ಸ್", "ಇನ್ಫೋಸಿಸ್", "ಸಾಫ್ಟ್‌ವೇರ್"]

def _english_f(word):
    """English loanwords (ಆಫ್, ಫ್ರೀ, ಫೀಡ್, ಫೈನಾನ್ಶಿಯಲ್, ಟ್ರೋಫಿ…): ಫ is the English 'f' -> write ಫ಼ (nukta), which
    both voices read as 'f'. Native Kannada words (ಫಲ, ಫಲಿತಾಂಶ…) never end in ್ and keep ಫ."""
    if "ಫ" not in word: return word
    if "ಫ್" in word or word.rstrip("\u200c").endswith("್") or any(word.startswith(l) for l in F_LOANS):
        return word.replace("ಫ಼", "ಫ").replace("ಫ", "ಫ಼")
    return word


# Vijay, 27 Nov: "the letters ta, tha, da, dha – check once for all and add to the script checks, so that no future glitch".
# Before every recording the text is scanned: each word with a dental (ತ ಥ ದ ಧ) or retroflex (ಟ ಠ ಡ ಢ) letter is
# romanised (dental = th / dh, retroflex = capital T / D) and listed for the voice. English letters only – a Kannada
# example in the instructions was once read aloud by the voice.
_CONS = {"ಕ":"k","ಖ":"kh","ಗ":"g","ಘ":"gh","ಙ":"ng","ಚ":"ch","ಛ":"chh","ಜ":"j","ಝ":"jh","ಞ":"ny",
         "ಟ":"T","ಠ":"Th","ಡ":"D","ಢ":"Dh","ಣ":"N","ತ":"th","ಥ":"thh","ದ":"dh","ಧ":"dhh","ನ":"n",
         "ಪ":"p","ಫ":"ph","ಬ":"b","ಭ":"bh","ಮ":"m","ಯ":"y","ರ":"r","ಲ":"l","ವ":"v","ಶ":"sh","ಷ":"Sh",
         "ಸ":"s","ಹ":"h","ಳ":"L","ೞ":"zh","ಱ":"r"}
_VOW = {"ಅ":"a","ಆ":"aa","ಇ":"i","ಈ":"ee","ಉ":"u","ಊ":"oo","ಋ":"ru","ಎ":"e","ಏ":"ay","ಐ":"ai","ಒ":"o","ಓ":"oh","ಔ":"au"}
_SIGN = {"ಾ":"aa","ಿ":"i","ೀ":"ee","ು":"u","ೂ":"oo","ೃ":"ru","ೆ":"e","ೇ":"ay","ೈ":"ai","ೊ":"o","ೋ":"oh","ೌ":"au"}

def romanise(word):
    out = []; w = word.replace("‌", "").replace("‍", "")
    for i, c in enumerate(w):
        if c in _CONS:
            out.append(_CONS[c]); nx = w[i + 1] if i + 1 < len(w) else ""
            if nx not in _SIGN and nx != "್" and nx != "಼": out.append("a")
        elif c in _SIGN: out.append(_SIGN[c])
        elif c in _VOW: out.append(_VOW[c])
        elif c == "ಂ": out.append("m")
        elif c == "ಃ": out.append("h")
    return "".join(out)

def letter_notes(text, limit=None):
    """English-only pronunciation notes for EVERY dental/retroflex word of this text (Vijay, 27 Nov 23:11:
    ta/da wrong "in some places" – the old 12-word limit left most words of a long story without a note,
    and doubled ತ್ತ/ದ್ದ (ಸುದ್ದಿ, -ುತ್ತಿದೆ, -ದ್ದಾರೆ) had no rule of their own)."""
    import re as _re
    dental, double, retro = [], [], []
    for w in _re.findall(r"[\u0C80-\u0CFF\u200c]+", text):
        r_ = romanise(w)
        if not r_: continue
        if _re.search("ತ್ತ|ದ್ದ|ತ್ಥ|ದ್ಧ", w):
            if r_ not in double: double.append(r_)
        elif any(c in w for c in "ತಥದಧ") and r_ not in dental: dental.append(r_)
        if any(c in w for c in "ಟಠಡಢ") and r_ not in retro: retro.append(r_)
    if not (dental or double or retro): return ""
    cut = (lambda L: L) if not limit else (lambda L: L[:limit])
    n = (" PRONUNCIATION CHECK FOR THIS TEXT (instructions only – never read these romanised words aloud). "
         "RULE: in Kannada every th/dh is a SOFT DENTAL sound (tongue touching the back of the upper front teeth, "
         "like Hindi त/द in 'pathar', 'dil'); Kannada has NO English T or D. Only the letters written here as capital "
         "T/D are retroflex. "
         "FINAL VOWELS: every Kannada word keeps its last vowel exactly as written – a word ending in a consonant + a "
         "(Bhaaratha, shaasana, kaarana, samaya, vishaya) is said WITH the final a, clearly but softly; never cut it like Hindi "
         "(never Bharat, shasan, karan). Read like a Kannada TV anchor: warm, natural pace, human pauses at commas and full stops. ")
    if double: n += ("DOUBLED SOFT DENTAL (hold it a little longer but keep it soft – 'th-th', 'dh-dh', like Hindi "
                     "'patthar', 'uddeshya'; NEVER a hard 'TT' or 'DD'): " + ", ".join(cut(double)) + ". ")
    if dental: n += "SOFT DENTAL th/dh: " + ", ".join(cut(dental)) + ". "
    if retro: n += "HARD RETROFLEX T/D (tongue curled back): " + ", ".join(cut(retro)) + ". "
    return n

# Vijay, 27 Nov 18:03: "again 'Final' pronunciation is incorrect" – that bulletin used the Microsoft backup voice
# (Puck quota used up), which ignores the English-f mark ಫ಼ and says 'ph'. For the Microsoft voice, English
# loanwords with ಫ಼ are given in English letters (it reads them the Indian way: 'final', 'semifinal').
EDGE_LATIN = [("ಕ್ವಾರ್ಟರ್‌ಫ಼ೈನಲ್", "quarterfinal"), ("ಸೆಮಿಫ಼ೈನಲ್", "semifinal"), ("ಫ಼ೈನಲ್", "final"),
              ("ಫ಼ೈನಾನ್ಶಿಯಲ್", "financial"), ("ಫ಼ೈನಾನ್ಸ್", "finance"), ("ಟ್ರೋಫ಼ಿ", "trophy"), ("ಆಫ಼ೀಸ್", "office"),
              ("ಫ಼ೋನ್", "phone"), ("ಫ಼್ರೀ", "free"), ("ಫ಼ಿಲ್ಮ್", "film"), ("ಫ಼ುಟ್‌ಬಾಲ್", "football")]

def edge_text(t):
    import re as _re
    for k, v in EDGE_LATIN: t = t.replace(k + "\u200c", v + " ").replace(k, v + " ")
    return _re.sub(r"[ ]{2,}", " ", t)


def normalize(text, spell=True, latin=True):
    # Vijay, 10 Dec 2026 (13:10 bulletin): "it is reading AI as eye ... It should be said as A I." Latin AI / A.I. is ALWAYS spoken as the
    # two letters ಎ ಐ (a Kannada suffix stays attached: "AIಯ" -> "ಎ ಐಯ"). Rule: claude/voice-ai-letters-rule.md
    text = re.sub(r"(?<![A-Za-z])Open\s?AI(?![A-Za-z])", "ಓಪನ್ ಎ ಐ", text)
    text = re.sub(r"(?<![A-Za-z])A\.\s?I\.?(?![A-Za-z])", "ಎ ಐ", text)
    text = re.sub(r"(?<![A-Za-z])(?:AI|Ai)(?![A-Za-z])", "ಎ ಐ", text)
    for k, v in ENGLISH_WORDS:
        if not latin and not re.match(r"[\u0C80-\u0CFF]", v): continue   # F5 voice reads Kannada script only
        text = re.sub(k + "\u200c?", v + ("\u200c" if re.match(r"[\u0C80-\u0CFF]", v) else " "), text)   # Kannada keeps its suffix joined (ಫ಼ೈನಲ್‌ಗೆ)
    text = re.sub(r"[\u0C80-\u0CFF\u200c]+", lambda m: _english_f(m.group(0)), text)
    _mon = "|".join(sorted([re.escape(k) + r"\." for k in MONTHS] + list(MONTHS.values()), key=len, reverse=True))
    text = re.sub(rf"(?<![{KN}])({_mon})\s*(\d{{1,2}})\s*[-–]\s*(\d{{1,2}})(?!\d)", _date_range, text)
    for k, v in SAY_INSTEAD.items():
        text = re.sub(rf"(?<![{KN}]){k}(?![{KN}])", v, text)
    for k in sorted(SPOKEN, key=len, reverse=True):   # whole words only ("ಸಿಎಂ" but not inside "ಐಸಿಎಂಆರ್")
        text = re.sub(rf"(?<![{KN}]){re.escape(k)}", SPOKEN[k], text) if re.match(rf"[{KN}]", k) else text.replace(k, SPOKEN[k])
    for k, v in TITLES.items():   # "ಡಾ. ರಾಜೀವ್" -> "ಡಾಕ್ಟರ್ ರಾಜೀವ್"
        text = re.sub(rf"(?<![{KN}]){k}\.\s*", v + " ", text)
    for k, v in MONTHS.items():   # "ಡಿ.4" / "ಡಿ. 4" -> "ಡಿಸೆಂಬರ್ 4"
        text = re.sub(rf"(?<![{KN}]){k}\.\s*(?=\d)", v + " ", text)
    # Vijay 1 Dec 21:19: 840 heard as 'yentu-nula' – write 6/7/8/9 hundred as two words so the ರ stays clear
    text = re.sub(r"(ಆರು|ಏಳು|ಎಂಟು)ನೂರ", r"\1 ನೂರ", text)
    text = re.sub(r"ಒಂಬೈನೂರ", "ಒಂಬತ್ತು ನೂರ", text)
    if spell: text = spell_numbers(text)   # Vijay, 26 Nov: read numbers like a human news reader, in Kannada words
    text = re.sub(r"(?<=\S)-(?=\S)", " ", text)   # "ಜಿಪಿಟಿ-6" -> "ಜಿಪಿಟಿ 6"
    # Initials spoken as ONE word, like Kannada TV: "ಡಿ.ಕೆ. ಶಿವಕುಮಾರ್" -> "ಡಿಕೆ ಶಿವಕುಮಾರ್".
    # Vijay, 16 Dec 2026: scripts write initials space-separated with NO dots ("ಡಿ ಕೆ ಶಿವಕುಮಾರ್"), which this rule
    # never matched (it required a dot after every letter) - so each initial was read as its own word with a pause.
    # A dot (optionally + space) OR a bare space now both count as the separator between initials.
    _ISEP = r"(?:\.\s?|\s)"
    text = re.sub(rf"(?<![{KN}])({INIT}{_ISEP}(?:{INIT}{_ISEP}){{1,3}})",
                  lambda m: (_join if latin else " ".join)([g for g in re.split(r"\.\s?|\s", m.group(1)) if g]) + "\x01 ", text)
    # acronyms letter by letter (ಐಸಿಎಂಆರ್ -> ಐ ಸಿ ಎಂ ಆರ್); joined initials (marked \x01 above) are kept as one word.
    # Vijay, 16 Dec 2026: this checked for "\x00" but the marker written above is "\x01" - the joined initials were
    # silently re-split back into separate letters by _spell() right here, undoing the fuse every time (dotted or not).
    text = re.sub(rf"[{KN}]+\x01?", lambda m: m.group(0) if m.group(0).endswith("\x01") else (_spell(m.group(0)) or m.group(0)), text)
    # standalone abbreviations only (not word endings like "ಹಾಸನ.")
    text = re.sub(rf"(?<![{KN}])ಶೇ\.\s*", "ಶೇಕಡಾ ", text)
    text = re.sub(rf"(?<![{KN}])ರೂ\.\s*", "ರೂಪಾಯಿ ", text)
    text = re.sub(rf"([{KN}]+)\x01", r"\1", text).replace("\x01", "")
    # Vijay, 18 Dec 2026: "again the AI is pronounced as Aie...it should be said as A I" - ಎ ಐ was already split
    # correctly (both from Latin "AI" above and from any script that still writes the joined Kannada "ಎಐ", e.g.
    # promo.py's voice lines, which _spell() splits into "ಎ ಐ" a few lines up) but TWO THINGS still glide it back
    # into one blended sound ("Aie"): (1) the 16 Dec initials-joiner just above this (INIT/_ISEP regex) treats a
    # bare "ಎ ಐ" exactly like two single-letter initials and silently re-fuses it into "ಎಐ" with NO space at all
    # (confirmed: normalize("...new AI model.") returned "...new ಎಐ model." - zero space - even though this line
    # used to insert a space); (2) even where a bare space does survive, the voice still blends the two vowel
    # letters across the word boundary (Kannada-style vowel sandhi). Match BOTH the fused and the spaced form
    # here (this runs after the initials-joiner and after its \x01 marker is stripped, so it sees whichever form
    # is actually left) and force a real comma pause so each letter is said on its own, the way real initials are
    # read. Rule: claude/voice-ai-letters-rule.md
    text = re.sub(r"ಎ\s*ಐ", "ಎ, ಐ", text)
    text = text.replace(";", ".")
    return re.sub(r"\s+", " ", text).strip()

def _edge(text, wav):
    import edge_tts
    mp3 = wav[:-4] + ".mp3"
    asyncio.run(edge_tts.Communicate(edge_text(normalize(text)), VOICE, rate=RATE, pitch=PITCH).save(mp3))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3,
                    "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-ac", "1", wav], check=True)

GEMINI_KEYFILE = os.path.expanduser("~/.vijaynews_gemini_key")
GEMINI_PREPAID_KEYFILE = os.path.expanduser("~/.vijaynews_gemini_key_prepaid")   # Vijay, 10 Dec 2026: prepaid AI Studio key FIRST, current key after it runs dry
_DEAD_KEYS = set()   # key index -> prepaid balance finished in this run (HTTP 402)


def gemini_plain(t):
    """Vijay, 10 Dec 2026 20:21 ("no punctuation at most of the places"): the Google voice gets the text with commas, colons,
    semicolons, dashes, quotes and brackets removed - only the sentence-end full stop / ? / ! stay (they are the pauses between sentences)."""
    # Vijay, 10 Dec 21:05: a serial number ("ಒಂದು", "ಎರಡನೆಯದು" ...) must not run into the next word - it keeps its own full stop (pause)
    _SER = "ಒಂದನೆಯದಾಗಿ|ಒಂದನೆಯದು|ಎರಡನೆಯದಾಗಿ|ಎರಡನೆಯದು|ಮೂರನೆಯದಾಗಿ|ಮೂರನೆಯದು|ನಾಲ್ಕನೆಯದು|ಐದನೆಯದು|ಮೊದಲನೆಯದಾಗಿ|ಮೊದಲನೆಯದು|ಒಂದು|ಎರಡು|ಮೂರು|ನಾಲ್ಕು|ಐದು|ಆರು|ಏಳು|ಎಂಟು|ಒಂಬತ್ತು|ಹತ್ತು"
    t = re.sub(rf"(^|[.?!\n]\s*)({_SER})\s*[,:;)\-\u2013\u2014]+\s*(?=\S)", lambda m: f"{m.group(1)}{m.group(2)}. ", t)
    t = re.sub(r"\.{2,}|…", " ", t)
    t = re.sub(r"[,;:\u0964\u2013\u2014\"'\u201c\u201d\u2018\u2019()\[\]{}]", " ", t)
    t = re.sub(r"\s+([.?!])", r"\1", t)
    return re.sub(r"[ \t]{2,}", " ", t).strip()


def _gn(t, **kw):
    return gemini_plain(normalize(t, **kw))
# Vijay, 25 Nov 2026: "the news read for Rahul Gandhi section voice is good. Try retaining that for all."
# That clip was a single-story request on gemini-2.5-flash-preview-tts (Puck) -> make that the standard.
GEMINI_MODEL = os.environ.get("VN_GEMINI_MODEL", "gemini-2.5-flash-preview-tts")
GEMINI_VOICE = os.environ.get("VN_GEMINI_VOICE", "Puck")   # female: Kore, Aoede · male: Charon, Puck
GEMINI_STYLE = os.environ.get("VN_GEMINI_STYLE",
    "Read the following Kannada news text exactly as written, like a top Kannada TV news anchor: "
    "confident, energetic, crisp and fast-paced broadcast delivery, clear native Kannada pronunciation, "
    "names spoken smoothly as single words, short natural pauses at commas and full stops. "
    "Pronounce like a native Bengaluru/Mysuru Kannada anchor (no Hindi or Tamil accent): the Kannada ತ and ದ are DENTAL (tongue touching the back of the upper teeth: the soft Indian 'th' and 'dh' sounds) – never the hard English or retroflex 't'/'d' (ಟ/ಡ); only ಟ ಠ ಡ ಢ ಣ are retroflex. This applies to EVERY form: ತ ತಾ ತಿ ತು ತೆ ತೇ ತೊ ತ್ತ ತ್ತೆ ತ್ತಿ ತ್ರ – e.g. ಮತ್ತೆ = 'muth-the', ಇತ್ತೀಚಿನ = 'ith-thee-chi-na', ಬರುತ್ತೇವೆ = 'ba-ruth-thay-ve', ತೆರಿಗೆ = 'the-ri-ge', ಸಮಿತಿ = 'sa-mi-thi' – a soft 'the/thi/thu', NEVER a hard 'Te/Ta' as in English 'ten' or 'table'. Example: ಪಂದ್ಯ (match) = 'pan-dhya' with a soft dental dh, never 'pan-Da'; ದೇಶ = 'dhesha'; ಆದಾಯ (income) = 'aa-dhaa-ya' – soft dental 'dh', NOT a hard 'Da', and no stress on it; same for ಆದರೆ 'aa-dha-re', ಆದೇಶ 'aa-dhe-sha', ಉದ್ಯೋಗ 'udh-yo-ga', ಸುದ್ದಿ 'sudh-dhi'. ಮತ್ತು (= 'and') is said 'muth-thu': the double ತ್ತ is the SOFT DENTAL 'th' (tongue touching the back of the upper teeth, like Hindi त in 'तुम'), NEVER the hard English 'T' of 'mutt' or 'butter'; it ends in a clearly spoken short 'u'; light, quick and unstressed. Do not stress or force these dental syllables (ತ್ತ, ದ್ಯ, ತ್ಯ…) – keep them soft and even; same for ಮತ್ತೆ 'math-the', ಹತ್ತು 'hath-thu', ಎತ್ತು 'eth-thu'. Numbers too, all with soft dental th and even rhythm: ಹತ್ತೊಂಬತ್ತು 'hath-thom-bath-thu' (19), ತೊಂಬತ್ತು 'thom-bath-thu' (90), ಇಪ್ಪತ್ತು 'ip-path-thu' (20), ಮೂವತ್ತು 'moo-vath-thu' (30), ಎಂಬತ್ತು 'em-bath-thu' (80), ಎಪ್ಪತ್ತು 'ep-path-thu' (70), ಅರವತ್ತು 'a-ra-vath-thu' (60), ಐವತ್ತು 'ai-vath-thu' (50) – say each number smoothly as one word; ನೂರು (hundred) = 'noo-ru' with a clear tapped Kannada ರ 'r' – NEVER 'noo-lu' (Vijay 1 Dec: 'ನೂರು ರೂಪಾಯಿ' was heard as 'ನೂಲು'); same 'r' in ಇನ್ನೂರು 'in-noo-ru', ಮುನ್ನೂರು 'mun-noo-ru', ಐನೂರು 'ai-noo-ru', ನೂರಾರು 'noo-raa-ru'; the joined form before another number is ನೂರ = 'noo-ra' with the same clear 'r' – ಎಂಟು ನೂರ ನಲವತ್ತು (840) = 'en-tu noo-ra na-la-vath-thu', ಏಳು ನೂರ ಎಪ್ಪತ್ತಾರು (776) = 'ay-lu noo-ra ep-path-thaa-ru', ಮುನ್ನೂರ ಅರವತ್ತಮೂರು (363) = 'mun-noo-ra a-ra-vath-tha-moo-ru' – NEVER 'noo-la' or 'nu-la'; ರೂಪಾಯಿ = 'roo-paa-yi' with a clear 'r'; ಳ and ಣ retroflex; every short final vowel clearly spoken." + ENGLISH_F_HINT + " Text:")

GEMINI_MODELS = [GEMINI_MODEL] + [m for m in ("gemini-2.5-flash-preview-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-pro-preview-tts") if m != GEMINI_MODEL]
_SPENT = set()   # models whose free quota ran out in this run

def _gemini_pcm(prompt):
    """One Gemini TTS request -> int16 numpy array at 24 kHz. Same voice (Puck) on every model;
    when one model's free quota is used up, the next model is tried (each has its own quota)."""
    import json, base64, urllib.request, urllib.error, time
    import numpy as np
    # Vijay, 27 Nov: "make it almost real time human reading" – the Microsoft backup voice sounds robotic, so every
    # free Google key is tried (each Google project has its own free daily quota): ~/.vijaynews_gemini_key,
    # ~/.vijaynews_gemini_key2, ~/.vijaynews_gemini_key3 (Vijay types the keys himself).
    keys = [k_ for k_ in (open(f).read().strip() for f in [GEMINI_PREPAID_KEYFILE, GEMINI_KEYFILE] + [GEMINI_KEYFILE + str(n_) for n_ in (2, 3, 4)] if os.path.exists(f)) if k_]
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": GEMINI_VOICE}}}}}
    last = None
    for ki, key in enumerate(keys):
      for model in [m for m in GEMINI_MODELS if (ki, m) not in _SPENT]:
          if ki in _DEAD_KEYS: break
          url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
          for attempt in range(4):
              req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                           headers={"Content-Type": "application/json", "x-goog-api-key": key})
              try:
                  with urllib.request.urlopen(req, timeout=120) as r:
                      data = json.load(r)
                  try:
                      pcm = base64.b64decode(data["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                      return np.frombuffer(pcm, dtype=np.int16)
                  except (KeyError, IndexError):
                      why = (data.get("candidates") or [{}])[0].get("finishReason") or str(data.get("promptFeedback", ""))[:120]
                      last = RuntimeError(f"Google TTS returned no audio ({why})")
                      if attempt < 1: time.sleep(20); continue
                      raise last
              except urllib.error.HTTPError as e:
                  msg = e.read().decode("utf-8", "ignore")
                  if e.code in (500, 503) and attempt < 3:
                      time.sleep(20 * (attempt + 1)); continue
                  if e.code == 429:
                      daily = "perday" in msg.lower().replace("_", "").replace(" ", "") or "per day" in msg.lower()
                      if not daily and attempt < 1:
                          time.sleep(65); continue   # per-minute limit: wait once
                      print(f"  quota used up on {model} (key {ki + 1}) – trying next", flush=True)
                      _SPENT.add((ki, model)); last = RuntimeError(f"Google TTS HTTP 429 per day: {model}"); break
                  if e.code == 402 or "prepayment" in msg.lower() or "credits are depleted" in msg.lower():
                      _DEAD_KEYS.add(ki); last = RuntimeError(f"Google TTS HTTP 402: key {ki + 1} balance finished")
                      print("PREPAID EXHAUSTED -> switched to current key" if ki == 0 and os.path.exists(GEMINI_PREPAID_KEYFILE) else f"key {ki + 1} balance finished - next key", flush=True)
                      break
                  if e.code == 404:
                      _SPENT.add((ki, model)); last = RuntimeError(f"Google TTS model not available: {model}"); break
                  raise RuntimeError(f"Google TTS HTTP {e.code}: {msg[:300]}")
    raise last or RuntimeError("Google TTS: no model available")

def _post(raw, wav):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw,
                    "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-ac", "1", wav], check=True)

def _write24(arr, path):
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(arr.astype("int16").tobytes())

def _gemini(text, wav):
    pcm = _gemini_pcm(GEMINI_STYLE + "\n" + _gn(text)).tobytes()
    import wave
    raw = wav[:-4] + ".pcm.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw,
                    "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-ac", "1", wav], check=True)

BATCH_STYLE = (
    "You are a top Kannada TV news anchor. Read the numbered Kannada paragraphs below exactly as written: "
    "confident, energetic, crisp, fast-paced broadcast delivery with clear native Kannada pronunciation; "
    "every person's name, place name, organisation name, set of initials, and number (phone number, date, score, price, count) is spoken as ONE smooth connected entity, with no pause or gap in the middle, exactly as a real newsreader says it as a single meaningful unit, never broken into separate halves. Do NOT read the paragraph numbers aloud. "
    "Pronounce like a native Bengaluru/Mysuru Kannada anchor (no Hindi or Tamil accent): the Kannada ತ and ದ are DENTAL (tongue touching the back of the upper teeth: the soft Indian 'th' and 'dh' sounds) – never the hard English or retroflex 't'/'d' (ಟ/ಡ); only ಟ ಠ ಡ ಢ ಣ are retroflex. This applies to EVERY form: ತ ತಾ ತಿ ತು ತೆ ತೇ ತೊ ತ್ತ ತ್ತೆ ತ್ತಿ ತ್ರ – e.g. ಮತ್ತೆ = 'muth-the', ಇತ್ತೀಚಿನ = 'ith-thee-chi-na', ಬರುತ್ತೇವೆ = 'ba-ruth-thay-ve', ತೆರಿಗೆ = 'the-ri-ge', ಸಮಿತಿ = 'sa-mi-thi' – a soft 'the/thi/thu', NEVER a hard 'Te/Ta' as in English 'ten' or 'table'. Example: ಪಂದ್ಯ (match) = 'pan-dhya' with a soft dental dh, never 'pan-Da'; ದೇಶ = 'dhesha'; ಆದಾಯ (income) = 'aa-dhaa-ya' – soft dental 'dh', NOT a hard 'Da', and no stress on it; same for ಆದರೆ 'aa-dha-re', ಆದೇಶ 'aa-dhe-sha', ಉದ್ಯೋಗ 'udh-yo-ga', ಸುದ್ದಿ 'sudh-dhi'. ಮತ್ತು (= 'and') is said 'muth-thu': the double ತ್ತ is the SOFT DENTAL 'th' (tongue touching the back of the upper teeth, like Hindi त in 'तुम'), NEVER the hard English 'T' of 'mutt' or 'butter'; it ends in a clearly spoken short 'u'; light, quick and unstressed. Do not stress or force these dental syllables (ತ್ತ, ದ್ಯ, ತ್ಯ…) – keep them soft and even; same for ಮತ್ತೆ 'math-the', ಹತ್ತು 'hath-thu', ಎತ್ತು 'eth-thu'. Numbers too, all with soft dental th and even rhythm: ಹತ್ತೊಂಬತ್ತು 'hath-thom-bath-thu' (19), ತೊಂಬತ್ತು 'thom-bath-thu' (90), ಇಪ್ಪತ್ತು 'ip-path-thu' (20), ಮೂವತ್ತು 'moo-vath-thu' (30), ಎಂಬತ್ತು 'em-bath-thu' (80), ಎಪ್ಪತ್ತು 'ep-path-thu' (70), ಅರವತ್ತು 'a-ra-vath-thu' (60), ಐವತ್ತು 'ai-vath-thu' (50) – say each number smoothly as one word; ನೂರು (hundred) = 'noo-ru' with a clear tapped Kannada ರ 'r' – NEVER 'noo-lu' (Vijay 1 Dec: 'ನೂರು ರೂಪಾಯಿ' was heard as 'ನೂಲು'); same 'r' in ಇನ್ನೂರು 'in-noo-ru', ಮುನ್ನೂರು 'mun-noo-ru', ಐನೂರು 'ai-noo-ru', ನೂರಾರು 'noo-raa-ru'; the joined form before another number is ನೂರ = 'noo-ra' with the same clear 'r' – ಎಂಟು ನೂರ ನಲವತ್ತು (840) = 'en-tu noo-ra na-la-vath-thu', ಏಳು ನೂರ ಎಪ್ಪತ್ತಾರು (776) = 'ay-lu noo-ra ep-path-thaa-ru', ಮುನ್ನೂರ ಅರವತ್ತಮೂರು (363) = 'mun-noo-ra a-ra-vath-tha-moo-ru' – NEVER 'noo-la' or 'nu-la'; ರೂಪಾಯಿ = 'roo-paa-yi' with a clear 'r'; ಳ and ಣ retroflex; every short final vowel clearly spoken." + ENGLISH_F_HINT + " "
    "After each paragraph, stay completely silent for two full seconds before the next one.\n\n")
# Vijay, 27 Nov: "the headline reading pronunciation should be same as detailed reader tone ... currently it is
# reading like a bot, make it near to human" -> headlines get the same anchor voice, read as real spoken sentences.
HEAD_STYLE = BATCH_STYLE.replace("Read the numbered Kannada paragraphs below exactly as written: ",
    "Read the numbered Kannada paragraphs below exactly as written. Most of them are short news HEADLINES: say each one "
    "as a complete, natural spoken sentence with the same warm, human anchor voice, tone and pronunciation you use for "
    "a full news report – natural rise and fall, emphasis on the key word, never flat, never like reading out a list: ")

def split_on_pauses(a, n, lens, sr=24000):
    """Cut int16 audio `a` into n parts at the n-1 longest pauses. lens = text lengths for a sanity check."""
    import numpy as np
    x = a.astype(np.float32) / 32768.0
    hop = int(sr * 0.02); m = len(x) // hop
    if m < 10: raise ValueError("audio too short")
    rms = np.sqrt((x[: m * hop].reshape(m, hop) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms); thr = max(db.max() - 38, np.percentile(db, 10) + 6)
    quiet = db < thr
    runs, i = [], 0
    while i < m:
        if quiet[i]:
            j = i
            while j < m and quiet[j]: j += 1
            if i > 0 and j < m: runs.append((j - i, i, j))
            i = j
        else: i += 1
    if len(runs) < n - 1: raise ValueError(f"found {len(runs)} pauses, need {n-1}")
    cuts = sorted(sorted(runs, reverse=True)[: n - 1], key=lambda r: r[1])
    if n > 1 and cuts[-1][0] * 0.02 < 0.45: raise ValueError("pauses too short to split safely")
    bounds, prev = [], 0
    for _, i0, j0 in cuts: bounds.append((prev, i0)); prev = j0
    bounds.append((prev, m))
    parts = []
    for i0, j0 in bounds:
        seg = quiet[i0:j0]; nz = np.where(~seg)[0]
        if len(nz) == 0: raise ValueError("empty part")
        s0 = max(0, (i0 + nz[0] - 4) * hop); s1 = min(len(a), (i0 + nz[-1] + 6) * hop)
        parts.append(a[s0:s1])
    secs = np.array([len(p) / sr for p in parts]); L = np.array(lens, dtype=float)
    rate = secs / L; med = np.median(rate)
    if np.any(rate < med * 0.45) or np.any(rate > med * 2.2):
        raise ValueError("part lengths don't match the text: " + ", ".join(f"{s:.1f}s/{int(l)}" for s, l in zip(secs, L)))
    return parts

def synth_batch(items, work, groups=None):
    """items: [(key, text)] -> writes work/<key>.wav for all, in small Gemini requests.
    All-or-nothing: raises if any part fails, so a bulletin never mixes two voices.
    Saves every finished group in work/ (cache), so a retry never repeats a request that worked;
    a group that fails is split in half instead of being re-sent whole."""
    import time, hashlib
    keys = [k for k, _ in items]; text = dict(items)
    if groups is None:
        st = [k for k in keys if k.startswith("s") and k != "intro"]
        head = [k for k in keys if k == "intro" or k.startswith("h")]
        tail = [k for k in keys if k == "outro"]
        size = max(1, int(os.environ.get("VN_BODY_GROUP", "1")))   # each story read on its own (best, most natural)
        groups = [head + tail] + [st[i:i + size] for i in range(0, len(st), size)]
    out = {}
    def cache_path(k):
        h = hashlib.md5((GEMINI_VOICE + GEMINI_MODEL + _gn(text[k])).encode()).hexdigest()[:10]
        p_ = os.path.join(work, f"{k}.puck_{h}.npy")
        if not os.path.exists(p_):   # same text already recorded by another Puck model -> reuse it (saves requests)
            for m in GEMINI_MODELS:
                for nt in (_gn(text[k]), _gn(text[k], spell=False)):
                    h2 = hashlib.md5((GEMINI_VOICE + m + nt).encode()).hexdigest()[:10]
                    q = os.path.join(work, f"{k}.puck_{h2}.npy")
                    if os.path.exists(q): return q
        return p_
    def run(g, depth=0):
        import numpy as np
        todo = [k for k in g if not os.path.exists(cache_path(k))]
        for k in g:
            if k not in todo: out[k] = np.load(cache_path(k))
        if not todo: return
        style = HEAD_STYLE if any(k.startswith("h") for k in todo) else BATCH_STYLE
        _notes = letter_notes(" ".join(_gn(text[k]) for k in todo))
        prompt = style + _notes + "\n\n" + "\n\n".join(f"{n+1}. {_gn(text[k])}" for n, k in enumerate(todo))
        try:
            a = _gemini_pcm(prompt) if len(todo) > 1 else _gemini_pcm((GEMINI_STYLE.rstrip()[:-5] if GEMINI_STYLE.rstrip().endswith("Text:") else GEMINI_STYLE) + letter_notes(_gn(text[todo[0]])) + " Text:\n" + _gn(text[todo[0]]))
            parts = split_on_pauses(a, len(todo), [len(_gn(text[k])) for k in todo]) if len(todo) > 1 else [a]
            for k, part in zip(todo, parts):
                np.save(cache_path(k), part); out[k] = part
            time.sleep(22)  # stay under the free per-minute limit
        except Exception as e:
            msg = str(e)
            print(f"  Google voice part ({len(todo)} clips) failed:", msg[:160], flush=True)
            if "per day" in msg.lower() or "PerDay" in msg or depth >= 2: raise
            time.sleep(25)
            if len(todo) == 1: return run(todo, depth + 1)
            half = (len(todo) + 1) // 2
            run(todo[:half], depth + 1); run(todo[half:], depth + 1)
    for g in groups:
        if g: run(g)
    for k in keys:
        raw = os.path.join(work, k + ".g24.wav"); _write24(out[k], raw); _post(raw, os.path.join(work, k + ".wav"))
    return "gemini"

def puck_cached(items, work):
    """{key: audio} for every clip of items already recorded in the Puck voice (any Puck model)."""
    import hashlib, numpy as np
    got = {}
    for k, t in items:
        for m in [GEMINI_MODEL] + GEMINI_MODELS:
            h = hashlib.md5((GEMINI_VOICE + m + _gn(t)).encode()).hexdigest()[:10]
            for nt in (_gn(t), _gn(t, spell=False)):   # also reuse clips recorded before numbers were spelled out
                h = hashlib.md5((GEMINI_VOICE + m + nt).encode()).hexdigest()[:10]
                q = os.path.join(work, f"{k}.puck_{h}.npy")
                if os.path.exists(q): break
            if os.path.exists(q):
                got[k] = np.load(q); break
    return got

def write_clip(audio, work, k):
    raw = os.path.join(work, k + ".g24.wav"); _write24(audio, raw); _post(raw, os.path.join(work, k + ".wav"))

def _espeak(text, wav):
    raw = wav[:-4] + ".raw.wav"
    subprocess.run(["espeak-ng", "-v", "kn", "-s", "135", "-p", "45", "-w", raw, normalize(text)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af",
                    "highpass=f=90,lowpass=f=7000,acompressor=threshold=-18dB:ratio=3,volume=1.4",
                    "-ar", "44100", "-ac", "1", wav], check=True)

# ---------------------------------------------------------------------------------------------------------------
# Sarvam Bulbul – Kannada (Vijay, 29 Nov 10:06: "use chaitra"; 10:12: "you can use sarvam … go ahead and use").
# Vijay's own playground settings: kn-IN, chaitra_kn_narration, bulbul:v4-flash, pace 1.15, loudness 1.1.
# Key: GitHub secret SARVAM_KEY -> ~/.vijaynews_sarvam_key (typed by Vijay, never in the code). Paid per character
# (~Rs 20 per 10,000 chars) – every clip is cached by its text, so a re-render only pays for new/changed text.
SARVAM_KEYFILE = os.path.expanduser("~/.vijaynews_sarvam_key")
SARVAM_MODEL = os.environ.get("VN_SARVAM_MODEL", "bulbul:v4-flash")
SARVAM_VOICE = os.environ.get("VN_SARVAM_VOICE", "chaitra_kn_narration")
SARVAM_PACE = float(os.environ.get("VN_SARVAM_PACE", "1.15"))
SARVAM_LOUD = float(os.environ.get("VN_SARVAM_LOUDNESS", "1.1"))
SARVAM_LANG = "kn-IN"
_SARVAM_NO_LOUD = False

def _sarvam_chunks(text, limit=2000):
    if len(text) <= limit: return [text]
    out, cur = [], ""
    for s_ in re.split(r"(?<=[.!?।])\s+", text):
        if cur and len(cur) + 1 + len(s_) > limit: out.append(cur); cur = s_
        else: cur = (cur + " " + s_).strip()
    if cur: out.append(cur)
    return out

def _sarvam_req(text):
    global _SARVAM_NO_LOUD
    import json, base64, urllib.request, time
    key = open(SARVAM_KEYFILE).read().strip()
    last = None
    for attempt in range(4):
        body = {"text": text, "target_language_code": SARVAM_LANG, "speaker": SARVAM_VOICE, "model": SARVAM_MODEL,
                "pace": SARVAM_PACE, "speech_sample_rate": 24000, "output_audio_codec": "wav"}
        if not _SARVAM_NO_LOUD: body["loudness"] = SARVAM_LOUD
        try:
            req = urllib.request.Request("https://api.sarvam.ai/text-to-speech", data=json.dumps(body).encode(),
                                         headers={"api-subscription-key": key, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                data = json.load(r)
            return b"".join(base64.b64decode(a) for a in data["audios"])
        except Exception as e:
            last = e; code = getattr(e, "code", None)
            detail = getattr(e, "read", lambda: b"")()[:300]
            print(f"  Sarvam voice retry {attempt + 1}: {type(e).__name__} {code or ''} {detail!r}", flush=True)
            if code == 400 and b"loudness" in detail and not _SARVAM_NO_LOUD:
                _SARVAM_NO_LOUD = True; continue          # this model takes no loudness – send without it
            if code in (400, 401, 402, 403): break
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"Sarvam TTS failed: {last}")

def _sarvam(text, wav):
    import hashlib
    t = normalize(text)
    cache_dir = os.path.join(os.path.dirname(os.path.abspath(wav)), "sarvam_cache"); os.makedirs(cache_dir, exist_ok=True)
    h = hashlib.md5("|".join([SARVAM_MODEL, SARVAM_VOICE, str(SARVAM_PACE), str(SARVAM_LOUD), SARVAM_LANG, t]).encode()).hexdigest()[:12]
    cached = os.path.join(cache_dir, h + ".wav")
    if not os.path.exists(cached):
        parts = []
        for n, c in enumerate(_sarvam_chunks(t)):
            pw = cached[:-4] + f".p{n}.wav"; open(pw, "wb").write(_sarvam_req(c)); parts.append(pw)
        if len(parts) == 1: os.replace(parts[0], cached)
        else:
            lst = cached[:-4] + ".txt"; open(lst, "w").write("".join(f"file '{q}'\n" for q in parts))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, cached], check=True)
    # same loudness/format as the other voices
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", cached, "-af", "loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-ac", "1", wav], check=True)

def sarvam_all(items, work):
    """Every clip of a bulletin in the Sarvam voice – all-or-nothing, so a bulletin never mixes two voices."""
    for k, txt in items:
        _sarvam(txt, os.path.join(work, k + ".wav"))
    return "sarvam"

# ---- Puck clone (IndicF5) text fixes – Vijay 3 Dec 10:20: "Nifty is pronounced as nifatty … footpath is said wrong as fatpath".
# IndicF5 does not know the nukta (ಫ಼ = English f, which Edge/Gemini need): with it, the vowel / virama after ಫ is lost
# (ನಿಫ಼್ಟಿ -> "ni-fa-tty", ಫ಼ುಟ್‌ಪಾತ್ -> "fat-path"). For F5 the nukta is removed; F5_WORDS respells words it still gets wrong.
# Vijay, 28 Dec 2026 11:37 (Bengaluru News): "ಸಾವಿರದ" was voiced without the 'ರ' and "ವಿಧಾನ ಮಂಡಲದ" without the 'ಲ' (most of the time).
# IndicF5 swallows an inner ರ/ಲ before ದ. Same respelling idea as ಫುಟ್ ಪಾತ್: the swallowed letter starts its own word, so it is voiced.
F5_WORDS = {"ಫುಟ್‌ಪಾತ್": "ಫುಟ್ ಪಾತ್", "ಫುಟ್‌ಬಾಲ್": "ಫುಟ್ ಬಾಲ್", "ಸಾವಿರ": "ಸಾವಿ ರ", "ಮಂಡಲ": "ಮಂಡ ಲ"}
F5_TEXT_VERSION = 4   # bump when f5_text changes, so clips whose text changed are voiced again (others stay cached)


_LIST = re.compile(rf"(?<![{KN}])([{KN}\u200c]{{2,14}}(?:, [{KN}\u200c]{{2,14}}){{3,}})(?![{KN}])")


def _list_pauses(t):
    """Vijay, 8 Dec 22:31: the opening 'ರಾಜ್ಯ, ದೇಶ, ವಿದೇಶ, ಕ್ರೀಡೆ…' was voiced as one run-on word. IndicF5 drops commas and
    periods (same clip length with either) but makes a ~0.2 s gap at '...', so a list of 4+ one-word items gets '...' between items."""
    return _LIST.sub(lambda m: m.group(1).replace(", ", "... "), t)


_NUMW = "\u0c92\u0c82\u0ca6\u0cc1|\u0c8e\u0cb0\u0ca1\u0cc1|\u0cae\u0cc2\u0cb0\u0cc1|\u0ca8\u0cbe\u0cb2\u0ccd\u0c95\u0cc1|\u0c90\u0ca6\u0cc1|\u0c86\u0cb0\u0cc1|\u0c8f\u0cb3\u0cc1|\u0c8e\u0c82\u0c9f\u0cc1|\u0c92\u0c82\u0cac\u0ca4\u0ccd\u0ca4\u0cc1|\u0cb9\u0ca4\u0ccd\u0ca4\u0cc1"
_ORDW = "\u0cae\u0cca\u0ca6\u0cb2\u0ca8\u0cc6\u0caf\u0ca6\u0cc1|\u0c8e\u0cb0\u0ca1\u0ca8\u0cc6\u0caf\u0ca6\u0cc1|\u0cae\u0cc2\u0cb0\u0ca8\u0cc6\u0caf\u0ca6\u0cc1|\u0ca8\u0cbe\u0cb2\u0ccd\u0c95\u0ca8\u0cc6\u0caf\u0ca6\u0cc1|\u0c90\u0ca6\u0ca8\u0cc6\u0caf\u0ca6\u0cc1|\u0c86\u0cb0\u0ca8\u0cc6\u0caf\u0ca6\u0cc1|\u0c8f\u0cb3\u0ca8\u0cc6\u0caf\u0ca6\u0cc1|\u0c8e\u0c82\u0c9f\u0ca8\u0cc6\u0caf\u0ca6\u0cc1"
_MYTH_NO = re.compile(rf"(\u0cae\u0cbf\u0ca5\u0ccd\u0caf\u0cc6|\u0cae\u0cbf\u0ca5\u0ccd\u0caf|\u0cb8\u0ca4\u0ccd\u0caf)\s+({_NUMW})\s*[:,]?\s+")
_MYTH_FACT = re.compile(r"(\u0cae\u0cbf\u0ca5\u0ccd\u0caf\u0cc6|\u0cae\u0cbf\u0ca5\u0ccd\u0caf|\u0cb8\u0ca4\u0ccd\u0caf)\s*[:\-\u2013.]\s*")
_POINTER = re.compile(rf"(?:^|(?<=[.?!] ))({_ORDW}|{_NUMW})\s*[,:]\s+")


def _pointer_pauses(t):
    """Vijay, 10 Dec 2026: 'Sathya' and 'Mithya' were run into the next word, and list pointers ('\u0c92\u0c82\u0ca6\u0cc1, \u0c8e\u0cb0\u0ca1\u0cc1, ...') were read
    as part of the news text. IndicF5 drops commas, colons and periods but leaves a ~0.2 s gap at '...', so the label word,
    its number and every sentence-start pointer get '...' after them (label, pause, number, pause, text)."""
    t = _MYTH_NO.sub(lambda m: f"{m.group(1)}... {m.group(2)}... ", t)
    t = _MYTH_FACT.sub(lambda m: f"{m.group(1)}... ", t)
    t = _POINTER.sub(lambda m: f"{m.group(1)}... ", t)
    return t


def f5_text(text, lists=True):
    t = normalize(text, latin=False).replace("\u0cbc", "")
    # Vijay, 28 Dec 2026 00:21 (Japan robot-AI story): "AI is pronounced wrong". normalize() spells it "ಎ, ಐ", but IndicF5 drops
    # commas, so the two letters glide into one sound ("Aie"/"eye"). IndicF5 leaves a ~0.2 s gap at "...", so the letters get that.
    t = re.sub(r"ಎ[,.\s]*ಐ", "ಏ ಐ", t)  # 28 Dec 18:58 Vijay: still wrong; say it like Google's Indian-accent "ey-eye": long ಏ glides into ಐ
    t = _pointer_pauses(t)
    for k, v in F5_WORDS.items():
        t = t.replace(k, v)
    if lists:
        # Vijay, 9 Dec 17:58: the opening list lost 'ದೇಶ' ("ರಾಜ್ಯ, ವಿದೇಶ…"). IndicF5 drops or glues a bare one-word item (tested with
        # MMS speech recognition: a bare 'ದೇಶ' is read as nothing, 'ರಾಜ್ಯ ಸುದ್ದಿ… ದೇಶ ಸುದ್ದಿ… ವಿದೇಶ ಸುದ್ದಿ…' is read in full).
        # Vijay 9 Dec 22:34: "rajya, desha, videshagala suddi". 10 Dec: a bare first 'ರಾಜ್ಯ' was dropped on air; the lead-in 'ಇಂದಿನ' keeps it (ASR test intro5 m2: all three heard).
        t = t.replace("ರಾಜ್ಯ, ದೇಶ, ವಿದೇಶ, ", "ಇಂದಿನ ರಾಜ್ಯ... ದೇಶ... ವಿದೇಶಗಳ ಸುದ್ದಿ... ").replace("ಕ್ರೀಡೆ, ಸಿನಿಮಾ, ", "ಕ್ರೀಡೆ... ಸಿನಿಮಾ... ")
    return _list_pauses(t) if lists else t


def f5_key(text):
    """Clip file name. Text that the F5 fixes change gets a new name (old cached clip ignored); the rest keep theirs."""
    import hashlib
    old = normalize(text)
    salt = "" if f5_text(text, lists=False) == old else "|f5v%d" % F5_TEXT_VERSION
    if f5_text(text) != f5_text(text, lists=False): salt += "|lst4"   # list pauses (8 Dec): voiced again, other clips keep their names
    return hashlib.md5((text + salt).encode()).hexdigest()[:16]


# Vijay, 9 Dec 2026: "words squeezed, not fully completed and the next word added, a few words swallowed … '20 ra average'
# read as '20 vaege'". IndicF5 fits a whole story paragraph into one fast take and slurs/drops words in long input.
# Fix: voice ONE SENTENCE (at most ~110 characters) per take and join the takes with a short fixed pause.
F5_PIECE_MAX = 110
F5_GAP = 0.45       # s between sentences (9 Dec 2026, Vijay: "give enough time to spell each word, no overlapping")
F5_GAP_COMMA = 0.25 # s between the halves of a long sentence
F5_TEMPO = float(os.environ.get("VN_F5_TEMPO", "0.90"))   # slow each take 10 % (pitch kept) so every word is fully spoken


# Vijay, 29 Dec 2026 21:35: "Narendra" | "Modi" and "ಜಂಟಿ" | "ಆಯುಕ್ತ" were heard as separate words. Cause: a long sentence was cut
# at the last space before 110 characters, even inside a name or a title, and the two takes were joined with a gap.
# Rule: cut only where a phrase ends (comma, "...", a case/verb ending, or before a joining word), never at a bare space.
F5_GAP_JOIN = 0.06   # s between two takes of one sentence when there is no comma
F5_PIECE_HARD = 150  # a take may run this long to reach the end of a phrase
_PHRASE_END = re.compile(r"(?:ಲ್ಲಿ|ದಿಂದ|ಯಿಂದ|ನಿಂದ|ಗಳಿಂದ|ಕ್ಕೆ|ಗೆ|ನ್ನು|ದ್ದು|ದರೂ|ಎಂದು|ಅವರು|ಬಗ್ಗೆ|ಮಾಡಿ|ಲಾಗಿ|ಯಾಗಿ|ಂತೆ|ದೆ|ರೆ|ಲು)$")
_JOINERS = {"ಹಾಗೂ", "ಆದರೆ", "ಅಲ್ಲದೆ", "ಇದರಿಂದ", "ಜೊತೆಗೆ"}
_STICKS_BACK = {"ಎಂದು", "ಎಂಬ", "ಅವರ", "ಅವರು", "ಅವರಿಗೆ", "ಅವರನ್ನು", "ಅನ್ನು", "ಬಗ್ಗೆ", "ಮೇಲೆ", "ನೀಡಿದೆ", "ಮಾಡಿದೆ", "ಇದೆ"}


def _f5_cut(sent):
    """Index where the next take of a long sentence starts, or None to keep the sentence whole."""
    spaces = [m.start() for m in re.finditer(" ", sent)]
    def words(i):
        return sent[:i].rsplit(" ", 1)[-1], sent[i + 1:].split(" ", 1)[0]
    def good(i):
        a, b = words(i)
        if b in _STICKS_BACK: return False
        if a.endswith(",") or a.endswith("..."): return True
        return b in _JOINERS or (a not in _JOINERS and bool(_PHRASE_END.search(a)))
    ok = [i for i in spaces if i >= 30 and len(sent) - i >= 20 and good(i)]
    near = [i for i in ok if i < F5_PIECE_MAX]
    if near: return near[-1] + 1
    far = [i for i in ok if i < F5_PIECE_HARD]
    if far: return far[0] + 1
    if len(sent) <= F5_PIECE_HARD: return None
    last = [i for i in spaces if 30 <= i < F5_PIECE_MAX]
    return (last[len(last) // 2] + 1) if last else None


def f5_pieces(text):
    """The text for F5 as short takes: [(piece_text, gap_after_seconds), …]. Pieces are already normalised F5 text."""
    t = f5_text(text)
    out = []
    for sent in re.split(r"(?<=[.?!])(?<!\.\.)\s+", t):   # "..." is a pause inside a take, not a sentence end (9 Dec 17:58: one-word takes were dropped)
        sent = sent.strip()
        if not sent: continue
        parts = []
        while len(sent) > F5_PIECE_MAX:
            cut = _f5_cut(sent)
            if not cut: break
            parts.append(sent[:cut].strip()); sent = sent[cut:].strip()
        if sent: parts.append(sent)
        for i, p in enumerate(parts):
            gap = F5_GAP if i == len(parts) - 1 else (F5_GAP_COMMA if p.endswith((",", "...")) else F5_GAP_JOIN)
            out.append((p, gap))
    return out


def f5_piece_key(piece):
    import hashlib
    return hashlib.md5(("f5s1|" + piece).encode()).hexdigest()[:16]


def _trim_quiet(a, sr=24000, pad=0.04, thr=0.012):
    import numpy as np
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx): return a
    p = int(pad * sr)
    return a[max(0, idx[0] - p): idx[-1] + p]


def strip_noise_bursts(a, sr=24000, tag=""):
    """Vijay, 10 Dec 2026 (GST Special: "audio glitch, a short-circuit kind of noise"): IndicF5 sometimes puts a hard-edged block of
    flat full-band noise (0.25-0.4 s, LOUDER than the speech) into a take. Such a block (spectral flatness > 0.5, level well above the
    speech) is cut out and replaced by silence of the same length. Normal sibilants are shorter and quieter, so they are kept."""
    import numpy as np
    n = int(sr * 0.02); m = len(a) // n
    if m < 6: return a   # 10 Dec: was 20 - a short take that is mostly the burst slipped through (GST 1:10 and 16:20)
    fr = a[: m * n].reshape(m, n)
    rms = np.sqrt((fr ** 2).mean(1)); sp = np.abs(np.fft.rfft(fr * np.hanning(n), axis=1)) + 1e-9
    flat = np.exp(np.log(sp).mean(1)) / sp.mean(1)
    ref = max(0.12, 1.5 * float(np.percentile(rms, 90)))
    bad = (flat > 0.5) & (rms > ref)
    out = a.copy(); i = 0; hit = 0
    while i < m:
        if bad[i]:
            j = i
            while j + 1 < m and bad[j + 1]: j += 1
            if (j - i + 1) * 0.02 >= 0.16:
                out[max(0, i - 1) * n: min(m, j + 2) * n] = 0; hit += 1
                print(f"F5 noise burst removed {tag} at {i * 0.02:.2f}s len {(j - i + 1) * 0.02:.2f}s", flush=True)
            i = j + 1
        else: i += 1
    return out


def f5_join(text, f5dir, wav):
    """Join the sentence takes of `text` into wav (44.1 kHz mono). False when any take is missing. (ffmpeg + numpy only.)"""
    import numpy as np
    pcs = f5_pieces(text)
    paths = [os.path.join(f5dir, f5_piece_key(p) + ".wav") for p, _ in pcs]
    if not pcs or not all(os.path.exists(p) for p in paths): return False
    sr, segs = 24000, []
    for (p, gap), path in zip(pcs, paths):
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                             check=True, capture_output=True).stdout
        segs.append(_trim_quiet(strip_noise_bursts(np.frombuffer(raw, dtype="<f4"), sr, os.path.basename(path)), sr)); segs.append(np.zeros(int(gap * sr), dtype="<f4"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"atempo={F5_TEMPO}", "-ar", "44100", "-ac", "1", wav],
                   input=np.concatenate(segs[:-1]).astype("<f4").tobytes(), check=True)
    return True


def synth(text, wav, engine=os.environ.get("VN_TTS", "auto")):
    if engine == "f5" and f5_join(text, os.environ.get("VN_F5_DIR", "f5_voice"), wav):
        return "f5"
    if engine == "f5":   # Vijay 2 Dec 13:18 "Ref2 is good": Puck clone (IndicF5), pre-made in parallel by f5_voice.py
        src = os.path.join(os.environ.get("VN_F5_DIR", "f5_voice"), f5_key(text) + ".wav")
        if os.path.exists(src):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ar", "44100", "-ac", "1", wav], check=True); return "f5"   # renderer SR = 44100 (24000 played 1.8x fast)
        print("F5 clip MISSING – Gagan for this clip:", text[:60], flush=True)
        _edge(text, wav); return "f5+edge"
    if engine == "gemini" and os.path.exists(GEMINI_KEYFILE):  # single clips: opt-in only (free tier ~10 requests/day)
        try:
            _gemini(text, wav); return "gemini"
        except Exception as e:
            if engine == "gemini": raise
            print("Gemini TTS unavailable, using Microsoft voice:", type(e).__name__, str(e)[:120])
    if engine in ("auto", "edge", "gemini"):
        try:
            _edge(text, wav); return "edge"
        except Exception as e:
            if engine == "edge": raise
            print("edge-tts unavailable, falling back to espeak-ng:", type(e).__name__)
    if not shutil.which("espeak-ng"):
        raise RuntimeError("No TTS engine: pip install edge-tts, or install espeak-ng")
    _espeak(text, wav); return "espeak"

if __name__ == "__main__":  # voice samples for comparison
    import json, sys, edge_tts
    cfg = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "bulletin.json"))
    sample = cfg["intro"] + " " + cfg["stories"][0]["body"]
    os.makedirs("voice_samples", exist_ok=True)
    if os.path.exists(GEMINI_KEYFILE):
        log = open("voice_samples/google_log.txt", "w")
        for m in (GEMINI_MODEL, "gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"):
            GEMINI_MODEL = m; ok = 0
            for gv in ("Kore", "Aoede", "Charon", "Puck"):
                GEMINI_VOICE = gv
                try:
                    _gemini(sample, f"voice_samples/Google_{gv}.wav"); ok += 1
                    print("wrote", f"voice_samples/Google_{gv}.wav"); log.write(f"OK {m} {gv}\n")
                except Exception as e:
                    body = getattr(e, "read", lambda: b"")()[:600]
                    msg = f"FAIL {m} {gv}: {type(e).__name__} {e} {body!r}"
                    print(msg); log.write(msg + "\n"); log.flush()
                    if ok == 0: break
            if ok: break
        log.close()
    else:
        print("No Google key found at", GEMINI_KEYFILE)
    for v in ("kn-IN-SapnaNeural", "kn-IN-GaganNeural"):
        for r in ("+4%", "+10%"):
            out = f"voice_samples/{v.split('-')[2].replace('Neural', '')}_{r.replace('%', 'pct').replace('+', 'plus')}.mp3"
            try: asyncio.run(edge_tts.Communicate(normalize(sample), v, rate=r, pitch=PITCH).save(out))
            except Exception as e: print("edge fail", e); continue
            print("wrote", out)



def trim_signoff(clips, sr=24000):
    """Vijay, 27 Nov: the voice once added 'Vijay News noduttiri' at the end of story clips. Uses the outro's own
    recording of that line as a template; any other clip whose LAST ~2.5 s matches it is cut at the pause before it."""
    import numpy as np
    from scipy.signal import stft
    if "outro" not in clips: return []
    def mono(a):
        a = np.asarray(a, dtype=np.float32); return a if a.ndim == 1 else a.mean(1)
    def pauses(x):
        w = int(sr * 0.02); e = np.array([np.sqrt((x[i:i + w] ** 2).mean()) for i in range(0, len(x) - w, w)]); thr = e.max() * 0.05
        out = []; run = 0
        for i, v in enumerate(e < thr):
            if v: run += 1
            else:
                if run >= 8: out.append(((i - run) * 0.02, i * 0.02))
                run = 0
        return out
    o = mono(clips["outro"]); ps = [p for p in pauses(o) if p[0] > 0.5]
    if len(ps) < 2: return []
    a0, a1 = ps[-2][1], ps[-1][0]          # the line between the last two pauses = "Vijay News noduttiri"
    if not 0.6 < a1 - a0 < 3.6: return []   # VNN sign-off "ನೀವು ವೀಕ್ಷಿಸುತ್ತಿರುವುದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡ" is a little longer
    n = 40; f = np.linspace(0, sr / 2, 257); m = lambda x: 2595 * np.log10(1 + x / 700); im = lambda y: 700 * (10 ** (y / 2595) - 1)
    pts = im(np.linspace(m(80), m(7600), n + 2)); FB = np.zeros((n, 257))
    for i in range(n):
        l, c, r = pts[i:i + 3]; FB[i] = np.clip(np.minimum((f - l) / (c - l), (r - f) / (r - c)), 0, None)
    def feat(x):
        _, _, Z = stft(x, sr, nperseg=512, noverlap=32); M = np.log(FB @ (np.abs(Z) ** 2) + 1e-6).T; M = M - M.mean(0)
        return M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-9)
    T = feat(o[int(a0 * sr):int(a1 * sr)]); fixed = []
    for k, a in list(clips.items()):
        if k == "outro" or not (k.startswith("s") or k.startswith("h")): continue
        x = mono(a); tail = x[-int(sr * 3.0):]
        if len(tail) < sr: continue
        C = 1 - T @ feat(tail).T; mm, nn = C.shape; D = np.full((mm, nn), np.inf); D[0] = C[0]
        for i in range(1, mm):
            p = D[i - 1]; b = np.minimum(p, np.concatenate([[np.inf], p[:-1]])); b = np.minimum(b, np.concatenate([[np.inf, np.inf], p[:-2]])); D[i] = C[i] + b
        if D[-1].min() / mm < 0.25:
            pz = [q for q in pauses(x) if q[1] < len(x) / sr - 0.6]
            if pz:
                cut = int((pz[-1][0] + 0.15) * sr); clips[k] = a[:cut]; fixed.append(k)
    return fixed
