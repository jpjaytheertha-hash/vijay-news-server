#!/usr/bin/env python3
"""SUBJECT-COVER QC (Vijay, 23 Dec 2026 11:55: a Kannada story about M K Stalin calling an all-party meeting showed
only the Tamil Nadu CM's (Vijay's) video and posters - Stalin himself never appeared. "QC check why you missed that...
common sense would have helped").
RULE: every well-known person NAMED in a story's headline or first 3 sentences must be SHOWN by at least one of that
story's shots (a photo or video of that person), unless the person is only mentioned in passing in a later sentence.
A shot counts for a person when the person's name/handle is in the shot's credit (owner = the person's own account),
in the picture file name, or in the shot's `shows` list (writer declares who is visible, e.g. "shows": ["Modi"]).
If the story is about two people (Stalin calls the meeting, Vijay wrote the letter) BOTH must appear.
usage: python3 common/subject_cover.py kannada/bulletin.json   (exit 1 = FAIL)"""
import json, re, sys
R = {  # key: aliases (lower-case; Kannada, English, X handle)
 "Stalin": ["stalin","ಸ್ಟಾಲಿನ್","@mkstalin"], "Joseph Vijay": ["joseph vijay","ಜೋಸೆಫ್ ವಿಜಯ್","c joseph","@actorvijay","tvk","ತಮಿಳುನಾಡು ಮುಖ್ಯಮಂತ್ರಿ","cmotamilnadu","tamil nadu chief minister"],
 "Modi": ["modi","ಮೋದಿ","pmo","@narendramodi","pib"], "Siddaramaiah": ["siddaramaiah","ಸಿದ್ದರಾಮಯ್ಯ","cmofkarnataka","ಮುಖ್ಯಮಂತ್ರಿ ಕಚೇರಿ","karnataka chief minister"],
 "Shivakumar": ["shivakumar","ಶಿವಕುಮಾರ್","@dkshivakumar"], "Rahul Gandhi": ["rahul","ರಾಹುಲ್","@rahulgandhi","congress"], "Kharge": ["kharge","ಖರ್ಗೆ"],
 "Amit Shah": ["amit shah","ಅಮಿತ್ ಶಾ","@amitshah"], "Kohli": ["kohli","ಕೊಹ್ಲಿ","bcci","@imvkohli"], "Rohit": ["rohit sharma","ರೋಹಿತ್ ಶರ್ಮ","bcci"], "Gill": ["shubman","ಶುಭಮನ್ ಗಿಲ್","bcci"],
 "Bumrah": ["bumrah","ಬುಮ್ರಾ","bcci"], "Iyer": ["shreyas","ಶ್ರೇಯಸ್ ಅಯ್ಯರ್","bcci"], "Trump": ["trump","ಟ್ರಂಪ್","whitehouse","white house"], "Putin": ["putin","ಪುಟಿನ್","kremlin"],
 "Netanyahu": ["netanyahu","ನೆತನ್ಯಾಹು"], "Xi Jinping": ["xi jinping","ಷಿ ಜಿನ್‌ಪಿಂಗ್","ಜಿನ್‌ಪಿಂಗ್"], "Musk": ["musk","ಮಸ್ಕ್","spacex","tesla"], "Sudeep": ["sudeep","ಸುದೀಪ್","kichcha","colors kannada","ಕಲರ್ಸ್"],
 "Darshan": ["darshan","ದರ್ಶನ್"], "Yash": ["rocking star","ಯಶ್ ಅವರ"], "Sitharaman": ["sitharaman","ನಿರ್ಮಲಾ ಸೀತಾರಾಮನ್","@nsitharaman","finance ministry","ಹಣಕಾಸು ಸಚಿವಾಲಯ"],
 "Kumaraswamy": ["kumaraswamy","ಕುಮಾರಸ್ವಾಮಿ","hdk"], "Vijayendra": ["vijayendra","ವಿಜಯೇಂದ್ರ","bjp karnataka"], "Ashoka": ["r ashoka","ಆರ್. ಅಶೋಕ","ashoka","ಅಶೋಕ"],
 "Bommai": ["bommai","ಬೊಮ್ಮಾಯಿ"], "Yediyurappa": ["yediyurappa","ಯಡಿಯೂರಪ್ಪ"], "Palaniswami": ["palaniswami","ಪಳನಿಸ್ವಾಮಿ","@edappadiofficial","aiadmk"],
 "Annamalai": ["annamalai","ಅಣ್ಣಾಮಲೈ"], "Kanimozhi": ["kanimozhi","ಕನಿಮೊಳಿ"], "Mamata": ["mamata","ಮಮತಾ"], "Kejriwal": ["kejriwal","ಕೇಜ್ರಿವಾಲ್"],
 "Naidu": ["chandrababu","ಚಂದ್ರಬಾಬು","naidu"], "Revanth": ["revanth","ರೇವಂತ್"], "Pinarayi": ["pinarayi","ಪಿಣರಾಯಿ"], "Sunita Williams": ["sunita williams","ಸುನಿತಾ ವಿಲಿಯಮ್ಸ್"],
 "Shukla": ["shubhanshu","ಶುಭಾಂಶು"], "Sachin": ["sachin","ಸಚಿನ್"], "Dhoni": ["dhoni","ಧೋನಿ","csk"],
}
# name tokens that count as a mention in the TEXT (Kannada/English names only, not institutional credit words)
MENTION = {k: [a for a in v if not a.startswith("@") and a not in ("tvk","pib","pmo","bcci","csk","congress","aiadmk","spacex","tesla","hdk","kremlin","whitehouse","white house","cmotamilnadu","cmofkarnataka","bjp karnataka","colors kannada","ಕಲರ್ಸ್","kichcha","finance ministry","ಹಣಕಾಸು ಸಚಿವಾಲಯ","ಮುಖ್ಯಮಂತ್ರಿ ಕಚೇರಿ","ತಮಿಳುನಾಡು ಮುಖ್ಯಮಂತ್ರಿ","tamil nadu chief minister","karnataka chief minister")] for k, v in R.items()}
def _sents(b): return [x for x in re.split(r"(?<=[.?!])\s+", b or "") if x.strip()]
def check(stories):
    out = []
    for n, s in enumerate(stories, 1):
        head = (s.get("headline") or "") + " " + " ".join(_sents(s.get("body"))[:3])
        low = head.lower()
        shots = s.get("shots") or []
        blob = []
        for sh in shots:
            blob.append(" ".join([str(sh.get("credit") or ""), str(sh.get("image") or sh.get("video") or "").split("?")[0], " ".join(sh.get("shows") or [])]).lower())
        for k, al in MENTION.items():
            if not any(a in low for a in al): continue
            if any(any(a in b for a in R[k]) for b in blob): continue
            out.append((n, k, (s.get("headline") or "")[:50]))
    return out
if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else "kannada/bulletin.json"
    d = json.load(open(p, encoding="utf-8")); bad = check(d["stories"])
    for n, k, h in bad: print(f"FAIL story {n}: {k} is named in the headline/first sentences but no shot shows them (credit/file name/`shows` must name them) - {h}")
    print("SUBJECT-COVER " + ("FAIL" if bad else "OK")); sys.exit(1 if bad else 0)
