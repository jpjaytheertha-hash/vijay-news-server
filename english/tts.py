"""Vijay News ENGLISH voice. Google Gemini TTS (only with its OWN key file ~/.vijaynews_en_gemini_key, so the
Kannada channel's free Puck quota is never used up) -> otherwise Microsoft neural Indian-English voice via edge-tts.
Usage: synth(text, out_wav).  Env: VN_VOICE (en-IN-PrabhatNeural | en-IN-NeerjaNeural), VN_RATE, VN_PITCH."""
import subprocess, shutil, os, asyncio, re
os.environ["PATH"] = "/opt/homebrew/bin:/usr/local/bin:" + os.environ.get("PATH", "")

VOICE = os.environ.get("VN_VOICE", "en-IN-NeerjaExpressiveNeural")   # Vijay, 28 Nov: sample 3 (Neerja, expressive)
RATE = os.environ.get("VN_RATE", "+10%")   # Vijay, 28 Nov: "increase the speed bit fast, 10% more"
PITCH = os.environ.get("VN_PITCH", "+0Hz")

# spoken forms for a natural Indian English news reader (screen text unchanged)
SPOKEN = [
    (r"₹\s?([\d,.]+)\s?(lakh crore|crore|lakh|billion|million|trillion)?", lambda m: m.group(1) + " " + ((m.group(2) + " ") if m.group(2) else "") + "rupees"),
    (r"\bRs\.?\s?([\d,.]+)\s?(lakh crore|crore|lakh|billion|million)?", lambda m: m.group(1) + " " + ((m.group(2) + " ") if m.group(2) else "") + "rupees"),
    (r"\$\s?([\d,.]+)\s?(billion|million|trillion|bn|mn)?", lambda m: m.group(1) + " " + ({"bn": "billion", "mn": "million"}.get(m.group(2), m.group(2) or "") + " dollars").strip()),
    (r"\bDr\.\s", "Doctor "), (r"\bProf\.\s", "Professor "), (r"\bGovt\b", "government"), (r"\bvs\.?\s", "versus "),
    (r"\bkm/h\b", "kilometres per hour"), (r"(\d)\s?km\b", r"\1 kilometres"), (r"(\d)\s?bps\b", r"\1 basis points"),
    (r"\bCM\b", "Chief Minister"), (r"\bPM\b", "Prime Minister"), (r"\bISRO\b", "Isro"), (r"\bNASA\b", "Nasa"),
    (r"\bT20I?\b", "T-twenty"), (r"\bODI\b", "O D I"), (r"\bIST\b", "I S T"), (r"\s*[–—]\s*", ", "),
]
# Vijay, 29 Nov 09:17 / 09:28: "the word LIVE is pronounced as LIV. Correct it asap" – the broadcast word (live news,
# watch us live, LIVE 24x7) must sound like "lyve". The verb (people live, to live, who live) keeps its own sound.
_VERB_BEFORE = (r"(?<!\bwe )(?<!\bthey )(?<!\byou )(?<!\bi )(?<!\bto )(?<!\bwho )(?<!\bpeople )(?<!\bfamilies )"
                r"(?<!\bresidents )(?<!\bcan )(?<!\bwill )(?<!\bcould )(?<!\bwould )(?<!\bmust )(?<!\bshould )"
                r"(?<!\bstill )(?<!\bthat )(?<!\bwhich )(?<!\bmillions )(?<!\bcrore )(?<!\blakh )(?<!\bthousands )")
SPOKEN.append((r"(?i)" + _VERB_BEFORE + r"\blive\b", "lyve"))
# VNN rebrand (Vijay, 30 Nov 2026): "make sure TTS pronounces VNN as V-N-N (letters), not as a word"
# Vijay, 30 Nov 15:37: "V-N-N" came out as "VN … N" (a gap before the last N) – spell the letters as words with
# even spacing so all three are said the same way.
# Vijay, 30 Nov 18:13: "Vee En En" still came out as "VN … N" (gap before the last N) – now written as ONE
# hyphenated word so the three letters run together evenly, and the voice brief says so too.
SPOKEN.append((r"\bVNN\b", "Vee-en-en"))
# Vijay, 7 Dec 2026 22:34: "english audio, the narration needs a proper optimization … sound like a real human … india
# accent". Respellings for names and words the voices (Microsoft, Google, F5 clone) said wrongly in the 7 Dec bulletin
# (speech-check of the render: "Gadi Isankot", "Nippah", "Riko Dick", "India Buy Nail", "J.P. Nada", "woman's reservation").
# Screen text never changes – only what is spoken. Add every new mispronounced name here the same day it is reported.
PRON = [
    (r"\bEisenkot\b", "Eyzenkot"), (r"\bGadi\b", "Gaadi"), (r"\bNipah\b", "Neepah"), (r"\bNipha\b", "Neepah"),
    (r"\bReko Diq\b", "Reko Dik"), (r"\bBiennale\b", "Bienaalay"), (r"\bNadda\b", "Naddaa"),
    (r"\bPurana Qila\b", "Puraana Kila"), (r"\bGukesh\b", "Gookesh"), (r"\bSindarov\b", "Sindaarov"),
    (r"\bBolsonaro\b", "Bolsonaaro"), (r"\bZelensky\b", "Zelenskee"),
    # Vijay, 8 Dec 2026 09:13: "maha gatbandhan" came out with the G and T silent; "Karnataka" lost its last 'a' (said "Karnatak").
    (r"(?i)\bMaha[- ]?gath?[- ]?bandhan\b", "Mahaa Gat Bandhan"), (r"\bKarnataka\b", "Karnaataakaa"),
    (r"\bKarnataka's\b", "Karnaataakaa's"),
    (r"\bUPI\b", "U P I"), (r"\bGST\b", "G S T"), (r"\bRBI\b", "R B I"), (r"\bSEBI\b", "Sebi"),
    # National and International News (science) – spoken forms, 10 Dec 2026 (add every reported word here the same day)
    (r"\bCRISPR\b", "Crisper"), (r"\bmRNA\b", "M R N A"), (r"\bDNA\b", "D N A"), (r"\bRNA\b", "R N A"),
    (r"\bISRO\b", "Iz-ro"), (r"\bDRDO\b", "D R D O"), (r"\bIIT\b", "I I T"), (r"\bIISc\b", "I I S C"), (r"\bCSIR\b", "C S I R"),
    (r"\bAIIMS\b", "A I I M S"), (r"\bICMR\b", "I C M R"), (r"\bCERN\b", "Sern"), (r"\bLIGO\b", "Lie-go"),
    (r"\bJWST\b", "J W S T"), (r"\bGPUs?\b", "G P U"), (r"\bCPUs?\b", "C P U"), (r"\bLLMs?\b", "L L M"),
    (r"\bqubits?\b", "kyoo-bit"), (r"\bJAXA\b", "Jax-ah"), (r"\bESA\b", "E S A"), (r"\bITER\b", "Eater"),
    (r"\bGaganyaan\b", "Gagan-yaan"), (r"\bChandrayaan\b", "Chandra-yaan"), (r"\bAditya-L1\b", "Aditya L one"),
    (r"\bNIA\b", "N I A"), (r"\bCBI\b", "C B I"), (r"\bAI\b", "A I"), (r"\bIT\b(?= stocks| sector| firms| majors)", "I T"),
    # science part 1, 10 Dec 2026: new names/terms (respelled so the voice says them right; screen text unchanged)
    (r"\bBepiColombo\b", "Beppy Colombo"), (r"\bBlastomussa\b", "Blasto-moosa"), (r"\bKorthalsia\b", "Kor-thal-see-ah"),
    (r"\brogersii\b", "ro-gers-ee-eye"), (r"\bangularis\b", "an-gyoo-lair-iss"), (r"\bDevasthal\b", "Dev-asthal"),
    (r"\bDeisseroth\b", "Dyess-er-oth"), (r"\bHegemann\b", "Haygeh-man"), (r"\bHalzen\b", "Halt-sen"), (r"\bSoai\b", "So-eye"),
    (r"\bcamptothecin\b", "camp-toe-thee-sin"), (r"\btrastuzumab\b", "tras-too-zoo-mab"), (r"\bpertuzumab\b", "per-too-zoo-mab"),
    (r"\bgemcitabine\b", "gem-site-a-been"), (r"\bdaraxonrasib\b", "dara-zon-ray-sib"), (r"\bbombykol\b", "bomb-ih-kol"),
    (r"\bgharials\b", "gur-yaals"), (r"\bgharial\b", "gur-yaal"), (r"\bChidiya Tapu\b", "Chiriya Taapoo"),
    (r"\bLakshadweep\b", "Lakshaa-deep"), (r"\bRaichur\b", "Rye-choor"), (r"\bSimmhan\b", "Sim-han"),
    (r"\bSargassum\b", "Sar-gas-um"), (r"\bMio\b", "Mee-oh"), (r"\bapoptosis\b", "ap-uh-toe-sis"),
    (r"\bMacquarie\b", "Mac-quarry"), (r"\bYucatan\b", "Yoo-ka-tahn"), (r"\bAries\b", "Aries"),
]
# science, 22 Dec 2026: new names/terms (screen text unchanged)
PRON += [
    (r"(?i)\bsaskemycin\b", "sass-kuh-my-sin"), (r"\bMcMaster\b", "Mac-master"), (r"\bNosema\b", "No-see-muh"), (r"\bceranae\b", "sir-ay-nee"),
    (r"\bHebe\b", "Hee-bee"), (r"\btokamak\b", "toe-kuh-mak"), (r"\bperovskites?\b", "puh-rov-skite"), (r"\bolivine\b", "ol-ih-veen"),
    (r"\bsevabertinib\b", "seh-vah-ber-tin-ib"), (r"\bKumamoto\b", "Koo-mah-moh-toh"), (r"\bmicroglia\b", "my-krog-lee-uh"),
    (r"\bHainan\b", "Hy-nahn"), (r"\bSabah\b", "Sah-bah"), (r"\bgermanium\b", "jer-may-nee-um"), (r"\bcryocooler\b", "cry-oh-cooler"),
    (r"\bUte\b", "Yoot"), (r"\bGuwahati\b", "Gu-wah-hah-tee"), (r"\bBaer\b", "Bear"), (r"\bphase locking\b", "phase locking"),
]
# science 24 Dec 2026 (spoken forms)
PRON += [
    (r"(?i)\bivosidenib\b", "eye-voh-sid-eh-nib"), (r"\bMemphremagog\b", "Mem-fruh-may-gog"), (r"\blanthanum\b", "lan-thuh-num"),
    (r"\bscandium\b", "scan-dee-um"), (r"\bSubathu\b", "Soo-bah-too"), (r"\bKalakot\b", "Kaa-laa-kot"), (r"\bRajouri\b", "Raa-jow-ree"),
    (r"\bLilliputia\b", "Lil-ih-pew-shuh"), (r"\bgujjarorum\b", "goo-jah-roar-um"), (r"\bGujjar\b", "Goo-jar"),
    (r"\bSch\u00f6ningen\b", "Shur-ning-en"), (r"\bT\u00fcbingen\b", "Tew-bing-en"), (r"\bSenckenberg\b", "Zenk-en-berg"),
    (r"\bmTOR\b", "M tor"), (r"\bmoir\u00e9\b|\bmoire\b", "mwah-ray"), (r"\bWillowsia\b", "Wil-oh-see-uh"), (r"\bjaswanti\b", "jus-wun-tee"),
    (r"\bKitpi\b", "Kit-pee"), (r"\bEl Ni\u00f1o\b", "El Neen-yo"), (r"\baurochs\b", "awe-rocks"), (r"\bMengzhou\b", "Mung-joe"),
    (r"\bHenan\b", "Huh-nahn"), (r"\bFudan\b", "Foo-dahn"), (r"\bMukherjee\b", "Mookh-er-jee"), (r"\bEnceladus\b", "En-sell-ah-dus"),
    (r"\bomega Centauri\b|\bOmega Centauri\b", "Oh-may-gah Sen-tor-ee"), (r"\bSagittarius\b", "Sadji-tair-ee-us"), (r"\bMesser\b", "Messier"),
    (r"\bhertz\b", "hurts"), (r"\bkelvin\b", "kel-vin"), (r"\bHydra\b", "Hy-druh"), (r"\bcholesterol\b", "kuh-less-ter-ol"),
    (r"\bPopes?\b(?= pit viper)", "Pope's"), (r"\bMizoram\b", "Mi-zo-rum"), (r"\bMeghalaya\b", "May-gaa-lie-uh"),
    (r"\bSheopur\b", "Shay-oh-poor"), (r"\bTawang\b", "Tah-wung"), (r"\bArunachal\b", "Aru-nachal"),
]
# science 25 Dec 2026 (spoken forms)
PRON += [
    (r"\bMukhopadhyay\b", "Mook-oh-pad-hyay"), (r"\bMotwani\b", "Moat-wah-nee"), (r"\bCelada\b", "Seh-lah-dah"), (r"\bNapoklu\b", "Naa-pok-loo"),
    (r"\bKodagu\b", "Ko-da-goo"), (r"\bJwalapuram\b", "Jwaa-laa-pu-ram"), (r"\bSamvidha\b", "Sum-vid-hah"), (r"\bNicolau\b", "Nick-oh-low"),
    (r"\bUdzungwa\b", "Oo-zoong-wah"), (r"\bWittemyer\b", "Whit-eh-my-er"), (r"\bHerlev\b", "Hair-lev"), (r"\bOlsen\b", "Ole-sen"),
    (r"\bagarose\b", "ag-uh-rose"), (r"\bzircons?\b", "zur-con"), (r"\bGeminiSouth\b", "Gemini South"), (r"\bsymbionts?\b", "sim-bee-onts"),
    (r"\bBharti\b", "Bar-tee"), (r"\bMako\b", "Mah-ko"), (r"\bLome\b", "Lo-may"), (r"\bHorace\b", "Horace"),
]

# science 25 Dec 2026: written (on-screen) spelling stays correct, the voice gets the spoken form
PRON += [
    (r"\bUMP-DLA-1\b", "U M P, D L A, one"), (r"\bGHOST\b", "Ghost"), (r"\bmini-ICAL\b", "mini I Cal"), (r"\bIICHEP\b", "I I C H E P"),
    (r"\bMcGill\b", "Mac-Gill"), (r"Link\u00f6ping", "Lin-shoe-ping"), (r"Olsn|Ols\u00e9n", "Ole-sen"), (r"\bLegendrea\b", "Lejendria"), (r"\bloyezae\b", "loy-ay-zee"),
    (r"\bEphoron\b", "Effo-ron"), (r"\bkanagae\b", "kuh-nah-guy"), (r"\bCynorkis\b", "Sin-ork-iss"), (r"\bronchiniana\b", "ron-kin-ee-ah-na"),
    (r"\bAnochetus\b", "Anno-keetus"), (r"\bCNRS\b", "C N R S"), (r"\bGPS\b", "G P S"), (r"\bS1PC\b", "S one P C"), (r"\beNAMPT\b", "E N A M P T"),
    (r"\bMIT\b", "M I T"), (r"\bSSRIs\b", "S S R Is"), (r"\bpH\b", "P H"), (r"\bB12\b", "B twelve"),
]
# science 26 Dec 2026
PRON += [
    (r"\bSLAC\b", "Slack"), (r"\bSPARC\b", "Spark"), (r"\bTESS\b", "Tess"), (r"\bMARUM\b", "Ma-room"), (r"\bpriapulids?\b", "pry-ah-pyoo-lids"),
    (r"\bAlfven\b", "Alf-vain"), (r"\bBRP3\b", "B R P three"), (r"\bGPR65\b", "G P R sixty-five"),
]
# science 27 Dec 2026
PRON += [
    (r"\bDAVINCI\b", "Da Vinchi"), (r"\bVERITAS\b", "Verri-tass"), (r"\bEnVision\b", "En-Vision"), (r"\bMOSAiC\b", "Mo-zay-ik"),
    (r"\bAIST\b", "A I S T"), (r"\bNIT\b", "N I T"), (r"\bMcDermid\b", "Mac-Dermid"), (r"\bMcGovern\b", "Mac-Guvern"),
    (r"\bSHANK\b", "Shank"), (r"\bPhelan\b", "Fay-lan"), (r"\bDholavira\b", "Dholaa-veera"), (r"\bRydberg\b", "Rid-berg"),
    (r"\bpolaritons?\b", "po-lari-tons"), (r"\bSedna\b", "Sed-na"), (r"\bRourkela\b", "Roor-kay-la"), (r"\bhyrax\b", "high-racks"),
    (r"\bmarmosets?\b", "mar-mo-sets"), (r"\badipic\b", "ah-dip-ik"), (r"\bFaradaic\b", "fa-ra-day-ik"), (r"\bKindai\b", "Kin-dye"),
    (r"\bAcinetobacter\b", "Ah-sin-ee-toh-bacter"), (r"\bbaylyi\b", "bay-lee-eye"), (r"\bAtsena\b", "At-seena"),
    (r"\bKaziranga\b", "Kaazi-rangaa"), (r"\bBhattacharjya\b", "Bhattaa-charjya"), (r"\bNagoya\b", "Na-goy-a"),
    (r"\bRigshospitalet\b", "Rigs-hospitalet"), (r"\bGreenland\b", "Green-land"),
]
# science 29 Dec 2026
PRON += [
    (r"\bDART\b", "Dart"), (r"\bKAIST\b", "Kayst"), (r"\bGABA\b", "Gabba"), (r"\bCOX\b", "Cox"), (r"\bMRI\b", "M R I"),
    (r"\bHiNa\b", "Hee-Naa"), (r"\bCOVID\b", "Covid"), (r"\bRSV\b", "R S V"), (r"\bMoonFall\b", "Moon-Fall"),
    (r"\bPFAS\b", "P-fass"), (r"\bVOC\b", "V O C"), (r"\bLEDs\b", "L E Ds"), (r"\bLED\b", "L E D"), (r"\bUK\b", "U K"),
    (r"\bGLP-1\b", "G L P one"), (r"\bGIP\b", "G I P"), (r"\bGDF15\b", "G D F fifteen"), (r"\bNGC 7027\b", "N G C seven oh two seven"),
    (r"\bIITs\b", "I I Ts"), (r"\bDidymos\b", "Did-ih-mos"), (r"\bDimorphos\b", "Dye-mor-fos"), (r"\bBenguella\b", "Ben-gwella"),
    (r"\biridophores?\b", "ih-rid-oh-fores"), (r"\bSriharikota\b", "Sree-harikota"), (r"\bsemaglutide\b", "sem-ah-gloo-tide"),
    (r"\bTechkriti\b", "Tek-kriti"), (r"\bGuwahati\b", "Gu-waha-ti"),
]
SPOKEN.extend(PRON)

SAY_INSTEAD = {}

def normalize(text, spell=True):
    for pat, rep in SPOKEN:
        text = re.sub(pat, rep, text)
    text = text.replace(";", ".")
    return re.sub(r"\s+", " ", text).strip()

def _edge(text, wav):
    import edge_tts
    mp3 = wav[:-4] + ".mp3"
    # Microsoft's free voice service sometimes refuses one request ("NoAudioReceived") – retry with a pause
    import time
    for attempt in range(6):
        try:
            asyncio.run(edge_tts.Communicate(normalize(text), VOICE, rate=RATE, pitch=PITCH).save(mp3))
            if os.path.exists(mp3) and os.path.getsize(mp3) > 1000: break
            raise RuntimeError("empty audio")
        except Exception as e:
            if attempt == 5: raise
            print(f"  Microsoft voice retry {attempt + 1}: {type(e).__name__}", flush=True); time.sleep(5 * (attempt + 1))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3,
                    "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-ac", "1", wav], check=True)

# SEPARATE key for the English channel (a second free Google AI Studio key in its own Google Cloud project has its own
# free quota). Without it the English channel uses the Microsoft Indian-English voice and never touches the Kannada key.
GEMINI_KEYFILE = os.path.expanduser("~/.vijaynews_en_gemini_key")
# Vijay, 19 Dec 2026 20:54: "you can use google AI studio also" – a SECOND English AI Studio key (own Google Cloud project, own daily
# quota; GitHub secret GEMINI_EN_KEY2 -> ~/.vijaynews_en_gemini_key2, pasted by Vijay) is used when every model of the first key hit its
# daily limit, so the bulletin stays in Fenrir instead of dropping to the Microsoft backup voice (16:45 render of 19 Dec).
# Vijay, 23 Dec 2026 16:45 ("sounds like AI is reading ... use google AI studio if required"): the 14:53 render fell back to the Microsoft voice for the WHOLE bulletin
# ("only 0 stories in Puck") because every Gemini TTS model of every key was out of its free daily quota. Up to FOUR keys are used now (secrets GEMINI_EN_KEY ..4, each from its
# OWN Google AI Studio project = its own daily quota).
GEMINI_KEYFILES = [GEMINI_KEYFILE] + [os.path.expanduser(f"~/.vijaynews_en_gemini_key{n}") for n in (2, 3, 4)]
# Vijay, 25 Nov 2026: "the news read for Rahul Gandhi section voice is good. Try retaining that for all."
# That clip was a single-story request on gemini-2.5-flash-preview-tts (Puck) -> make that the standard.
GEMINI_MODEL = os.environ.get("VN_GEMINI_MODEL", "gemini-2.5-flash-preview-tts")
GEMINI_VOICE = os.environ.get("VN_GEMINI_VOICE", "Puck")   # female: Kore, Aoede · male: Charon, Puck
# Vijay, 27 Nov: "India English tone, but a standard real one, near to normal human speaking or reading tone and pronunciations"
# 15 Dec 2026 (Vijay: "sudden voice change in the middle of the news, male to female"): the batch prompts (intro, headlines)
# told the male voice to be "an Indian woman newsreader", so those clips came out in a female timbre while the single-story
# clips (neutral VN_GEMINI_STYLE) stayed male. The brief now follows the voice's gender, and CACHE_SALT makes every clip
# recorded under the old wording be recorded again once.
_MALE = {"Fenrir", "Puck", "Charon", "Orus", "Alnilam", "Algenib", "Achird", "Enceladus", "Iapetus", "Rasalgethi", "Sadaltager", "Schedar", "Umbriel", "Zubenelgenubi", "Gacrux", "Algieba"}
_WHO = "man" if os.environ.get("VN_GEMINI_VOICE", "Puck") in _MALE else "woman"
CACHE_SALT = "|m2" + _WHO
VOICE_BRIEF = ("a warm, confident Indian " + _WHO + " newsreader – a standard Indian English newsreader on a national English news channel: a natural, educated Indian English "
               "accent that is clear and neutral – never exaggerated, never American or British, never sing-song or robotic. "
               "Speak like a real person reading the news to the viewer: normal conversational pace, natural pauses and "
               "intonation, slight emphasis on the key fact, relaxed and confident. Indian names, places and words "
               "(crore, lakh, rupees, Lok Sabha) pronounced the way Indians say them; English words with standard pronunciation. 'Vee-en-en' is the channel name VNN: say the three letters V N N "
               "smoothly and evenly in one breath, with no pause between them.")
GEMINI_STYLE = os.environ.get("VN_GEMINI_STYLE", "Read the following English news text exactly as written, as " + VOICE_BRIEF + " Text:")

GEMINI_MODELS = [GEMINI_MODEL] + [m for m in ("gemini-2.5-flash-preview-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-pro-preview-tts") if m != GEMINI_MODEL]
_SPENT = set()   # models whose free quota ran out in this run

def _gemini_pcm(prompt):
    """One Gemini TTS request -> int16 numpy array at 24 kHz. Same voice (Puck) on every model;
    when one model's free quota is used up, the next model is tried (each has its own quota)."""
    import json, base64, urllib.request, urllib.error, time
    import numpy as np
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": GEMINI_VOICE}}}}}
    last = None
    for ki, kf in enumerate([f for f in GEMINI_KEYFILES if os.path.exists(f)]):
      key = open(kf).read().strip()
      for model in [m for m in GEMINI_MODELS if (ki, m) not in _SPENT]:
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
                      print(f"  quota used up on {model} – trying next model/key", flush=True)
                      _SPENT.add((ki, model)); last = RuntimeError(f"Google TTS HTTP 429 per day: {model}"); break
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
    pcm = _gemini_pcm(GEMINI_STYLE + "\n" + normalize(text)).tobytes()
    import wave
    raw = wav[:-4] + ".pcm.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw,
                    "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-ac", "1", wav], check=True)

BATCH_STYLE = (
    "You are " + VOICE_BRIEF + " Read the numbered English paragraphs below exactly as written: "
    "Do NOT read the paragraph numbers aloud. "
    "After each paragraph, stay completely silent for two full seconds before the next one.\n\n")
HEAD_STYLE = BATCH_STYLE.replace("Read the numbered English paragraphs below exactly as written: ",
    "Read the numbered English paragraphs below exactly as written. Most of them are short news HEADLINES: say each one "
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
        h = hashlib.md5((GEMINI_VOICE + CACHE_SALT + GEMINI_MODEL + normalize(text[k])).encode()).hexdigest()[:10]
        p_ = os.path.join(work, f"{k}.puck_{h}.npy")
        if not os.path.exists(p_):   # same text already recorded by another Puck model -> reuse it (saves requests)
            for m in GEMINI_MODELS:
                for nt in (normalize(text[k]), normalize(text[k], spell=False)):
                    h2 = hashlib.md5((GEMINI_VOICE + CACHE_SALT + m + nt).encode()).hexdigest()[:10]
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
        prompt = style + "\n\n".join(f"{n+1}. {normalize(text[k])}" for n, k in enumerate(todo))
        try:
            a = _gemini_pcm(prompt) if len(todo) > 1 else _gemini_pcm(GEMINI_STYLE + "\n" + normalize(text[todo[0]]))
            parts = split_on_pauses(a, len(todo), [len(normalize(text[k])) for k in todo]) if len(todo) > 1 else [a]
            for k, part in zip(todo, parts):
                np.save(cache_path(k), part); out[k] = part
            time.sleep(float(os.environ.get("VN_GEMINI_SLEEP", "22")))  # free tier per-minute limit; paid tier: short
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
            h = hashlib.md5((GEMINI_VOICE + CACHE_SALT + m + normalize(t)).encode()).hexdigest()[:10]
            for nt in (normalize(t), normalize(t, spell=False)):   # also reuse clips recorded before numbers were spelled out
                h = hashlib.md5((GEMINI_VOICE + CACHE_SALT + m + nt).encode()).hexdigest()[:10]
                q = os.path.join(work, f"{k}.puck_{h}.npy")
                if os.path.exists(q): break
            if os.path.exists(q):
                got[k] = np.load(q); break
    return got

def write_clip(audio, work, k):
    raw = os.path.join(work, k + ".g24.wav"); _write24(audio, raw); _post(raw, os.path.join(work, k + ".wav"))

# ---------------------------------------------------------------------------------------------------------------
# Sarvam Bulbul (Vijay, 29 Nov 09:50: "use sarvam" – the Microsoft / free-Google voices sounded robotic).
# Key: GitHub secret SARVAM_KEY -> ~/.vijaynews_en_sarvam_key (typed by Vijay, never in the code).
# Paid per character (Bulbul v3 Rs 30 / v4 Flash Rs 20 per 10,000 chars) – every clip is cached by its text, so a
# re-render only pays for new or changed stories.
SARVAM_KEYFILE = os.path.expanduser("~/.vijaynews_en_sarvam_key")
SARVAM_MODEL = os.environ.get("VN_SARVAM_MODEL", "bulbul:v3")
SARVAM_VOICE = os.environ.get("VN_SARVAM_VOICE", "ritu")       # female, to match the female AI presenter
SARVAM_PACE = float(os.environ.get("VN_SARVAM_PACE", "1.05"))
SARVAM_LANG = os.environ.get("VN_SARVAM_LANG", "en-IN")

def _sarvam_chunks(text, limit=2300):
    """Split at sentence ends so every request is under Sarvam's 2,500-character limit."""
    if len(text) <= limit: return [text]
    out, cur = [], ""
    for s in re.split(r"(?<=[.!?])\s+", text):
        if cur and len(cur) + 1 + len(s) > limit: out.append(cur); cur = s
        else: cur = (cur + " " + s).strip()
    if cur: out.append(cur)
    return out

def _sarvam_req(text):
    import json, base64, urllib.request, time
    key = open(SARVAM_KEYFILE).read().strip()
    body = {"text": text, "target_language_code": SARVAM_LANG, "speaker": SARVAM_VOICE, "model": SARVAM_MODEL,
            "pace": SARVAM_PACE, "speech_sample_rate": 24000, "output_audio_codec": "wav"}
    last = None
    for attempt in range(4):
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
            if code in (400, 401, 402, 403): break        # bad text / key / no credit – retrying will not help
            time.sleep(10 * (attempt + 1))
    raise RuntimeError(f"Sarvam TTS failed: {last}")

def _sarvam(text, wav):
    import hashlib
    t = normalize(text)
    cache_dir = os.path.join(os.path.dirname(os.path.abspath(wav)), "sarvam_cache"); os.makedirs(cache_dir, exist_ok=True)
    h = hashlib.md5("|".join([SARVAM_MODEL, SARVAM_VOICE, str(SARVAM_PACE), SARVAM_LANG, t]).encode()).hexdigest()[:12]
    cached = os.path.join(cache_dir, h + ".wav")
    if not os.path.exists(cached):
        parts = []
        for n, c in enumerate(_sarvam_chunks(t)):
            pw = cached[:-4] + f".p{n}.wav"; open(pw, "wb").write(_sarvam_req(c)); parts.append(pw)
        if len(parts) == 1: os.replace(parts[0], cached)
        else:
            lst = cached[:-4] + ".txt"; open(lst, "w").write("".join(f"file '{q}'\n" for q in parts))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, cached], check=True)
    _post(cached, wav)

def sarvam_all(items, work):
    """All clips of a bulletin in the Sarvam voice – all-or-nothing, so a bulletin never mixes two voices."""
    for k, txt in items:
        _sarvam(txt, os.path.join(work, k + ".wav"))
    return "sarvam"

def _espeak(text, wav):
    raw = wav[:-4] + ".raw.wav"
    subprocess.run(["espeak-ng", "-v", "en", "-s", "135", "-p", "45", "-w", raw, normalize(text)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af",
                    "highpass=f=90,lowpass=f=7000,acompressor=threshold=-18dB:ratio=3,volume=1.4",
                    "-ar", "44100", "-ac", "1", wav], check=True)

def synth(text, wav, engine=os.environ.get("VN_TTS", "auto")):
    if engine == "sarvam":
        if os.path.exists(SARVAM_KEYFILE):
            try:
                _sarvam(text, wav); return "sarvam"
            except Exception as e:
                print("Sarvam voice unavailable:", str(e)[:160], flush=True)
        else:
            print("No Sarvam key (SARVAM_KEY secret)", flush=True)
        # Vijay, 29 Nov 10:26: "google ai studio is set, paid, utilise" – the human Google voice before Microsoft
        if os.path.exists(GEMINI_KEYFILE):
            try:
                _gemini(text, wav); return "gemini"
            except Exception as e:
                print("Google voice unavailable, using Microsoft voice:", str(e)[:120], flush=True)
        engine = "edge"
    if engine == "gemini" and os.path.exists(GEMINI_KEYFILE):
        # Google sometimes returns "no audio (OTHER)" for one line (29 Nov 11:00: promo2 was left in Neerja because of it) –
        # paid tier now, so try the same line again before giving up
        import time
        for attempt in range(4):
            try:
                _gemini(text, wav); return "gemini"
            except Exception as e:
                print(f"  Google voice retry {attempt + 1}: {str(e)[:120]}", flush=True); last = e; time.sleep(4 * (attempt + 1))
        raise last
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
    for v in ("en-IN-PrabhatNeural", "en-IN-NeerjaNeural"):
        for r in ("+4%", "+10%"):
            out = f"voice_samples/{v.split('-')[2].replace('Neural', '')}_{r.replace('%', 'pct').replace('+', 'plus')}.mp3"
            try: asyncio.run(edge_tts.Communicate(normalize(sample), v, rate=r, pitch=PITCH).save(out))
            except Exception as e: print("edge fail", e); continue
            print("wrote", out)
