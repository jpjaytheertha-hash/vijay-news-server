#!/usr/bin/env python3
"""OUTLET GUARD for every public caption/description/credit text (Vijay, 22 Dec 2026 07:51: "Information credit error - again you
mentioned the information credit to some TV channels. Don't mention anything." - 4th time: 10, 16, 18, 22 Dec).
A Facebook Bigg Boss Kannada post carried the line "ಮಾಹಿತಿ: TV9 ಕನ್ನಡ, ವಿಶ್ವವಾಣಿ, ಕಲರ್ಸ್ ಕನ್ನಡ". Writing the rule in prompts did not stop it, so
this is a mechanical check that every posting task runs on the FINAL caption text right before publishing.
usage:  python3 common/caption_guard.py "<caption text>"      or      python3 common/caption_guard.py -f caption.txt
exit 0 = clean; exit 1 = prints each problem - rewrite and re-run until exit 0; never post a caption that exits 1.
Rules: (1) no news outlet / agency / entertainment-news site name anywhere (Kannada, English, Hindi spellings);
(2) no 'information / source / according to' line at all (ಮಾಹಿತಿ: ಮೂಲ: ಆಧಾರ: Source: Info: Via: Courtesy-of-outlet): the only credit lines
allowed name the OWNER of a picture/video: 'ಚಿತ್ರ ಕೃಪೆ: <owner>', 'Photo: <owner>', 'Video: <owner>'.
Owner names such as Colors Kannada / JioHotstar are fine ONLY inside such a credit line."""
import re, sys
OUTLETS_CI = [
 # Kannada outlets
 "tv9", "tv 9", "ಟಿವಿ9", "ಟಿವಿ 9", "vishwavani", "vishwavani", "ವಿಶ್ವವಾಣಿ", "udayavani", "ಉದಯವಾಣಿ", "prajavani", "ಪ್ರಜಾವಾಣಿ",
 "vijaya karnataka", "ವಿಜಯ ಕರ್ನಾಟಕ", "vijayavani", "ವಿಜಯವಾಣಿ", "suvarna news", "ಸುವರ್ಣ ನ್ಯೂಸ್", "public tv", "ಪಬ್ಲಿಕ್ ಟಿವಿ", "kasturi", "ಕಸ್ತೂರಿ",
 "asianet", "ಏಷ್ಯಾನೆಟ್", "news first", "ನ್ಯೂಸ್ ಫಸ್ಟ್", "samaya", "ಸಮಯ ನ್ಯೂಸ್", "kannada prabha", "ಕನ್ನಡ ಪ್ರಭ", "kannadaprabha", "varthabharati", "ವಾರ್ತಾಭಾರತಿ",
 "tv5 kannada", "news18", "ನ್ಯೂಸ್18", "ನ್ಯೂಸ್ 18", "dh news", "deccan herald", "ಡೆಕ್ಕನ್ ಹೆರಾಲ್ಡ್", "bangalore mirror", "star of mysore", "mysuru mithra",
 # entertainment / aggregator sites that were used as retrieval points
 "filmibeat", "ಫಿಲ್ಮಿಬೀಟ್", "oneindia", "ಒನ್ಇಂಡಿಯಾ", "bestmediainfo", "pinkvilla", "bollywood hungama", "koimoi", "ottplay", "cinemaexpress", "news9", "tv9 kannada",
 # national / international
 "ndtv", "times of india", "timesofindia", "the hindu", "indian express", "hindustan times", "india today", "aaj tak", "zee news", "republic tv", "republic bharat",
 "mint", "economic times", "business standard", "moneycontrol", "firstpost", "news nation", "abp news", "cnbc", "cnn", "bbc", "al jazeera", "reuters", "associated press",
 "bloomberg", "the print", "theprint", "scroll.in", "the wire", "dd news", "doordarshan", "all india radio", "wion", "news arena", "tribune", "telegraph", "livemint",
 "star sports", "sony liv", "sky sports", "espn", "cricbuzz", "cricinfo", "cric tracker", "crictracker",
]
OUTLETS_CS = ["ANI", "PTI", "IANS", "UNI", "AP", "AFP", "TOI", "HT"]   # short acronyms: case-sensitive whole words only
SOURCE_LINE = re.compile(r"(?im)(?:^|[.!?।\n]|\s[-–—|•·]\s)\s*[\W_]*(ಮಾಹಿತಿ|ಮೂಲ|ಆಧಾರ|ವರದಿ ಕೃಪೆ|ಸುದ್ದಿ ಕೃಪೆ|source|sources|info|information|via|courtesy|credit|credits|reported by|according to|h/t)\s*[:：\-–—]")
CREDIT_OK = re.compile(r"(?im)^\s*[\W_]*(ಚಿತ್ರ ಕೃಪೆ|ವಿಡಿಯೋ ಕೃಪೆ|photo|video|image|graphics?|ಗ್ರಾಫಿಕ್ಸ್)\s*[:：]")
COLORS_ONLY = re.compile(r"(?i)\s*(colors\s*kannada|ಕಲರ್ಸ್\s*ಕನ್ನಡ|iplt20\.com)\s*")   # Vijay 23-24 Dec: show channel for Bigg Boss; iplt20.com (IPL official site) is the root source for IPL stats
def check(text):
    bad = []
    low = text.lower()
    for o in OUTLETS_CI:
        if o in low: bad.append(f"outlet name '{o}'")
    for o in OUTLETS_CS:
        if re.search(rf"(?<![A-Za-z0-9]){o}(?![A-Za-z0-9])", text): bad.append(f"agency/outlet acronym '{o}'")
    for m in SOURCE_LINE.finditer(text):
        st = m.start(1); en = text.find("\n", st); ln = text[st: en if en != -1 else len(text)].strip()
        body = ln.split(":",1)[-1] if ":" in ln else ln
        body = re.sub(r"#\S+|@\S+","",body)
        if COLORS_ONLY.fullmatch(body.strip(" .,।-–—|")):  # Vijay 23 Dec: only the show's own channel may be named
            continue
        bad.append(f"information/source line may name ONLY Colors Kannada (never any TV/news outlet): '{ln[:80]}'")
    # Vijay 29 Dec 2026: spoken lines must be news, never talk about the picture/edit ("video is in the next scene")
    for pat in (r"ಮುಂದಿನ\s*ದೃಶ್ಯ(ದಲ್ಲಿ|ದಲ್ಲಿದೆ)", r"ವಿಡಿಯೋ\s*ಮುಂದಿನ\s*(ಭಾಗ|ದೃಶ್ಯ)", r"ವೀಡಿಯೊ\s*ಮುಂದಿನ\s*(ಭಾಗ|ದೃಶ್ಯ)", r"(?i)\bvideo (is )?in the next (scene|part|shot)\b"):
        if re.search(pat, text):
            bad.append("meta line about the video/edit ('video is in the next scene') - every spoken line must be news")
            break
    return sorted(set(bad))
if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    t = open(a[1], encoding="utf-8").read() if a[0] == "-f" else " ".join(a)
    b = check(t)
    if b:
        print("CAPTION GUARD FAIL - rewrite, never post:"); [print("  -", x) for x in b]; sys.exit(1)
    print("CAPTION GUARD OK"); sys.exit(0)
