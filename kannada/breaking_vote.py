"""Lok Sabha delimitation vote result → story 1 (Vijay, 1 Dec 18:04 "make the lok sabha news … with vote numbers. Asap").
python3 breaking_vote.py <ayes> <noes> <passed 1|0>   – numbers only from the Speaker's declared division (official)."""
import sys, json, os
from gfx_cards import card, GOLD, WHITE
import tts

ayes, noes, passed = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == "1"
consider = len(sys.argv) > 4 and sys.argv[4] == "consider"   # first division: motion to take the Bill into consideration
voting = ayes + noes; need = -(-2 * voting // 3)          # two-thirds of members present and voting (ceil)
RED = (239, 68, 68)
card("vn_delimit_result.jpg", "ಲೋಕಸಭೆ ಮತದಾನ ಫಲಿತಾಂಶ",
     [(str(ayes), "ಪರ", GOLD), (str(noes), "ವಿರುದ್ಧ", WHITE), (str(need), "ಅಗತ್ಯ (2/3)", WHITE)], None,
     "ಸಂವಿಧಾನ (132ನೇ ತಿದ್ದುಪಡಿ) ಮಸೂದೆ • " + ("ಪರಿಗಣನೆಗೆ ಒಪ್ಪಿಗೆ – ಅಂತಿಮ ಮತ ಎಣಿಕೆ ಬಾಕಿ" if consider else ("ಅಂಗೀಕಾರ" if passed else "ಅಂಗೀಕಾರ ವಿಫಲ")))

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bulletin.json"); d = json.load(open(p)); s = next((x for x in d["stories"] if x.get("breaking_votes")), d["stories"][0])   # 2 Dec: the vote story, not blindly story 1
if consider:
    s["headline"] = f"ಪುನರ್ವಿಂಗಡಣೆ ಮಸೂದೆ: ಮೊದಲ ಮತದಾನದಲ್ಲಿ {ayes}–{noes}"
    s["headline_spoken"] = "ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನ ತಿದ್ದುಪಡಿ ಮಸೂದೆಯನ್ನು ಪರಿಗಣನೆಗೆ ತೆಗೆದುಕೊಳ್ಳಲು ಲೋಕಸಭೆ ಒಪ್ಪಿಗೆ ನೀಡಿದೆ."
    first = (f"ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನದ ನೂರ ಮೂವತ್ತೆರಡನೇ ತಿದ್ದುಪಡಿ ಮಸೂದೆಯನ್ನು ಪರಿಗಣನೆಗೆ ತೆಗೆದುಕೊಳ್ಳಲು ಲೋಕಸಭೆ ಒಪ್ಪಿಗೆ ನೀಡಿದೆ. "
             f"ಮೊದಲ ಮತದಾನದಲ್ಲಿ ಮಸೂದೆಯ ಪರವಾಗಿ {tts.kn_number(ayes)} ಮತಗಳು, ವಿರುದ್ಧವಾಗಿ {tts.kn_number(noes)} ಮತಗಳು ಬಿದ್ದವು. "
             f"ಮೂರನೇ ಎರಡರಷ್ಟು ಬಹುಮತಕ್ಕೆ {tts.kn_number(need)} ಮತಗಳು ಬೇಕಾಗಿದ್ದವು. ")
    s["facts"] = [f"ಪರ {ayes} • ವಿರುದ್ಧ {noes}", "ಅಂತಿಮ ಮತ ಎಣಿಕೆ ನಡೆಯುತ್ತಿದೆ"]
    tail = "ಚೀಟಿ ಮೂಲಕ ಮತದಾನ ಮುಂದುವರಿದಿದ್ದು, ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ಸ್ಪೀಕರ್ ಪ್ರಕಟಿಸಬೇಕಿದೆ. "
elif passed:
    s["headline"] = f"ಪುನರ್ವಿಂಗಡಣೆ ಮಸೂದೆ ಲೋಕಸಭೆಯಲ್ಲಿ ಅಂಗೀಕಾರ: {ayes}–{noes}"
    s["headline_spoken"] = f"ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನ ತಿದ್ದುಪಡಿ ಮಸೂದೆ ಲೋಕಸಭೆಯಲ್ಲಿ ಅಂಗೀಕಾರಗೊಂಡಿದೆ."
    first = (f"ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನದ ನೂರ ಮೂವತ್ತೆರಡನೇ ತಿದ್ದುಪಡಿ ಮಸೂದೆ ಲೋಕಸಭೆಯಲ್ಲಿ ಅಂಗೀಕಾರಗೊಂಡಿದೆ. "
             f"ಮಸೂದೆಯ ಪರವಾಗಿ {tts.kn_number(ayes)} ಮತಗಳು, ವಿರುದ್ಧವಾಗಿ {tts.kn_number(noes)} ಮತಗಳು ಬಿದ್ದವು. "
             f"ಮೂರನೇ ಎರಡರಷ್ಟು ಬಹುಮತಕ್ಕೆ {tts.kn_number(need)} ಮತಗಳು ಬೇಕಾಗಿದ್ದವು. ")
    s["facts"] = [f"ಪರ {ayes} • ವಿರುದ್ಧ {noes}", f"ಮೂರನೇ ಎರಡರಷ್ಟು ಬಹುಮತಕ್ಕೆ {need} ಅಗತ್ಯ"]
    tail = "ಇನ್ನು ಮಸೂದೆ ರಾಜ್ಯಸಭೆಯ ಮುಂದೆ ಬರಲಿದೆ. "
else:
    s["headline"] = f"ಪುನರ್ವಿಂಗಡಣೆ ಮಸೂದೆಗೆ ಸೋಲು: {ayes}–{noes}"
    s["headline_spoken"] = "ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನ ತಿದ್ದುಪಡಿ ಮಸೂದೆ ಲೋಕಸಭೆಯಲ್ಲಿ ಅಗತ್ಯ ಬಹುಮತ ಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ."
    first = (f"ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನದ ನೂರ ಮೂವತ್ತೆರಡನೇ ತಿದ್ದುಪಡಿ ಮಸೂದೆ ಲೋಕಸಭೆಯಲ್ಲಿ ಅಂಗೀಕಾರಗೊಳ್ಳಲಿಲ್ಲ. "
             f"ಮಸೂದೆಯ ಪರವಾಗಿ {tts.kn_number(ayes)} ಮತಗಳು, ವಿರುದ್ಧವಾಗಿ {tts.kn_number(noes)} ಮತಗಳು ಬಿದ್ದವು. "
             f"ಮೂರನೇ ಎರಡರಷ್ಟು ಬಹುಮತಕ್ಕೆ {tts.kn_number(need)} ಮತಗಳು ಬೇಕಾಗಿದ್ದವು. ")
    s["facts"] = [f"ಪರ {ayes} • ವಿರುದ್ಧ {noes}", f"ಅಗತ್ಯ {need} – ಮಸೂದೆಗೆ ಸೋಲು"]
    tail = ""
s["stat"], s["stat_label"] = f"{ayes}–{noes}", "ಪರ–ವಿರುದ್ಧ"
s["breaking_votes"] = {"for": ayes, "against": noes, "need": need,
    "status": "ಮೊದಲ ಮತದಾನ • ಅಂತಿಮ ಫಲಿತಾಂಶ ಪ್ರಕಟವಾಗಬೇಕಿದೆ" if consider else ("ಮಸೂದೆ ಅಂಗೀಕಾರ • ಮುಂದೆ ರಾಜ್ಯಸಭೆ" if passed else "ಮಸೂದೆಗೆ ಸೋಲು")}
s["section"] = "ಬ್ರೇಕಿಂಗ್ ನ್ಯೂಸ್"
rest = ("ಸೋಮವಾರ ತಡರಾತ್ರಿವರೆಗೆ ನಡೆದ ಚರ್ಚೆ ಇಂದು ಮತ್ತೆ ಮುಂದುವರಿದು, ಒಟ್ಟು ಸುಮಾರು ಹದಿಮೂರು ಗಂಟೆಗಳ ಕಾಲ ನಡೆಯಿತು. "
        "ಸ್ವತಂತ್ರ ಪುನರ್ವಿಂಗಡಣಾ ಆಯೋಗ ರಚಿಸಲಾಗುವುದು ಎಂದು ಗೃಹ ಸಚಿವ ಅಮಿತ್ ಶಾ ಸದನಕ್ಕೆ ಭರವಸೆ ನೀಡಿದರು. "
        "ಜನಗಣತಿ ಪೂರ್ಣಗೊಳ್ಳುವ ಮೊದಲೇ ಕ್ಷೇತ್ರಗಳನ್ನು ಮರುರೂಪಿಸುವುದು ಏಕೆ ಎಂದು ಕಾಂಗ್ರೆಸ್ ನಾಯಕ ಗೌರವ್ ಗೊಗೊಯ್ ಪ್ರಶ್ನಿಸಿದರು. ")
s["body"] = first + tail + rest
sh = s["shots"]
sh[0]["line"] = "ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ"
sh[1]["line"] = "ಸೋಮವಾರ ತಡರಾತ್ರಿವರೆಗೆ ನಡೆದ"
sh[2]["line"] = "ಮಸೂದೆಯ ಪರವಾಗಿ"   # Sansad TV voting video; the numbers are on screen (breaking_votes panel)
sh[3]["line"] = "ಸ್ವತಂತ್ರ ಪುನರ್ವಿಂಗಡಣಾ ಆಯೋಗ"
sh[4]["line"] = "ಜನಗಣತಿ ಪೂರ್ಣಗೊಳ್ಳುವ ಮೊದಲೇ"
del sh[5:]   # 5 shots
for x in sh: assert x["line"] in s["body"], x["line"]
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("story 1:", s["headline"]); print(s["body"])
