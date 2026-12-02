"""Rajya Sabha vote on the delimitation / women's reservation Bill → updates the vote story (the one with "breaking_votes").
Prepared by the hourly breaking desk, 2 Dec 2026 12:20 IST (Lok Sabha passed it 363–166 on 1 Dec; Rajya Sabha debate 2–3 Dec).

python3 kannada/breaking_vote_rs.py <ayes> <noes> <passed 1|0> <rs_video_url> [rs_video_credit]
  - numbers ONLY from the Chairman's declared division (Sansad TV / Rajya Sabha / PIB), confirmed in a 2nd reliable source.
  - rs_video_url: ORIGINAL Rajya Sabha footage of the vote/debate (Sansad TV X video, video.twimg.com …/1920x1080/….mp4). Rule 0b.
Lok Sabha shots already in the story are kept for the Lok Sabha line only (rule 2f: picture = the line)."""
import sys, json, os
from gfx_cards import card, GOLD, WHITE
import tts

ayes, noes, passed, rs_video = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == "1", sys.argv[4]
rs_credit = sys.argv[5] if len(sys.argv) > 5 else "ಸಂಸದ್ ಟಿವಿ (ಎಕ್ಸ್) • ರಾಜ್ಯಸಭೆ ಮತದಾನ"
assert rs_video.startswith("http"), "need the official Rajya Sabha video URL"
voting = ayes + noes; need = -(-2 * voting // 3)          # two-thirds of members present and voting (ceil)
here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
card("vn_delimit_rs_result.jpg", "ರಾಜ್ಯಸಭೆ ಮತದಾನ ಫಲಿತಾಂಶ",
     [(str(ayes), "ಪರ", GOLD), (str(noes), "ವಿರುದ್ಧ", WHITE), (str(need), "ಅಗತ್ಯ (2/3)", WHITE)], None,
     "ಸಂವಿಧಾನ (132ನೇ ತಿದ್ದುಪಡಿ) ಮಸೂದೆ • " + ("ರಾಜ್ಯಸಭೆಯಲ್ಲೂ ಅಂಗೀಕಾರ" if passed else "ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಅಂಗೀಕಾರ ವಿಫಲ"))
card_path = next((c for c in ("pictures/vn_delimit_rs_result.jpg", "vn_delimit_rs_result.jpg") if os.path.exists(c)), "pictures/vn_delimit_rs_result.jpg")

p = os.path.join(here, "bulletin.json"); d = json.load(open(p))
s = next(x for x in d["stories"] if x.get("breaking_votes"))
old = {x["image"]: x for x in s["shots"]}
ls_video = next((x for x in s["shots"] if "2127746822852759553" in x["image"]), s["shots"][0])
seat_img = next((x for x in s["shots"] if "HYcsaq5bIAAV-GP" in x["image"]), None)

if passed:
    s["headline"] = f"ಪುನರ್ವಿಂಗಡಣೆ ಮಸೂದೆ ರಾಜ್ಯಸಭೆಯಲ್ಲೂ ಅಂಗೀಕಾರ: {ayes}–{noes}"
    s["headline_spoken"] = "ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನ ತಿದ್ದುಪಡಿ ಮಸೂದೆಗೆ ರಾಜ್ಯಸಭೆಯೂ ಒಪ್ಪಿಗೆ ನೀಡಿದೆ."
    first = "ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನದ ನೂರ ಮೂವತ್ತೆರಡನೇ ತಿದ್ದುಪಡಿ ಮಸೂದೆಗೆ ರಾಜ್ಯಸಭೆಯೂ ಒಪ್ಪಿಗೆ ನೀಡಿದೆ. "
    end = "ಇದರೊಂದಿಗೆ ಮಸೂದೆ ಸಂಸತ್ತಿನ ಎರಡೂ ಸದನಗಳ ಅಂಗೀಕಾರ ಪಡೆದಂತಾಗಿದೆ. "
    status = "ರಾಜ್ಯಸಭೆಯಲ್ಲೂ ಅಂಗೀಕಾರ • ಲೋಕಸಭೆ 363–166"
else:
    s["headline"] = f"ಪುನರ್ವಿಂಗಡಣೆ ಮಸೂದೆಗೆ ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಸೋಲು: {ayes}–{noes}"
    s["headline_spoken"] = "ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನ ತಿದ್ದುಪಡಿ ಮಸೂದೆ ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಅಗತ್ಯ ಬಹುಮತ ಪಡೆಯಲು ವಿಫಲವಾಗಿದೆ."
    first = "ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ ಮೀಸಲಾತಿಗೆ ಸಂಬಂಧಿಸಿದ ಸಂವಿಧಾನದ ನೂರ ಮೂವತ್ತೆರಡನೇ ತಿದ್ದುಪಡಿ ಮಸೂದೆ ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಅಗತ್ಯ ಬಹುಮತ ಪಡೆಯಲಿಲ್ಲ. "
    end = "ರಾಜ್ಯಸಭೆಯ ಒಪ್ಪಿಗೆ ಇಲ್ಲದೆ ಸಂವಿಧಾನ ತಿದ್ದುಪಡಿ ಜಾರಿಗೆ ಬರುವುದಿಲ್ಲ. "
    status = "ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಮಸೂದೆಗೆ ಸೋಲು • ಲೋಕಸಭೆ 363–166"
votes = (f"ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಮಸೂದೆಯ ಪರವಾಗಿ {tts.kn_number(ayes)} ಮತಗಳು, ವಿರುದ್ಧವಾಗಿ {tts.kn_number(noes)} ಮತಗಳು ಬಿದ್ದವು. "
         f"ಮೂರನೇ ಎರಡರಷ್ಟು ಬಹುಮತಕ್ಕೆ {tts.kn_number(need)} ಮತಗಳು ಬೇಕಾಗಿದ್ದವು. ")
ls = "ಮಂಗಳವಾರ ಲೋಕಸಭೆಯಲ್ಲಿ ಪರವಾಗಿ ಮುನ್ನೂರ ಅರವತ್ತಮೂರು, ವಿರುದ್ಧವಾಗಿ ನೂರ ಅರವತ್ತಾರು ಮತಗಳೊಂದಿಗೆ ಮಸೂದೆ ಅಂಗೀಕಾರಗೊಂಡಿತ್ತು. "
seats = "ಮಸೂದೆಯ ಪ್ರಕಾರ ಲೋಕಸಭೆಯ ಗರಿಷ್ಠ ಸ್ಥಾನಗಳ ಮಿತಿ ಐನೂರ ಐವತ್ತರಿಂದ ಎಂಟುನೂರ ಐವತ್ತಕ್ಕೆ ಏರಲಿದ್ದು, ಪ್ರಸ್ತಾವಿತ ಸೂತ್ರದಂತೆ ಕರ್ನಾಟಕದ ಸ್ಥಾನಗಳು ಇಪ್ಪತ್ತೆಂಟರಿಂದ ನಲವತ್ತೆರಡಕ್ಕೆ ಹೆಚ್ಚಲಿವೆ. "
s["body"] = (first + votes + ls + seats + end).strip()
s["facts"] = [f"ರಾಜ್ಯಸಭೆ: ಪರ {ayes} • ವಿರುದ್ಧ {noes}", f"ಮೂರನೇ ಎರಡರಷ್ಟು ಬಹುಮತಕ್ಕೆ {need} ಅಗತ್ಯ"]
s["stat"], s["stat_label"] = f"{ayes}–{noes}", "ರಾಜ್ಯಸಭೆ ಪರ–ವಿರುದ್ಧ"
s["breaking_votes"] = {"for": ayes, "against": noes, "need": need, "status": status}
s["section"] = "ಬ್ರೇಕಿಂಗ್ ನ್ಯೂಸ್"
rs = {"image": rs_video, "credit": rs_credit}
s["shots"] = [dict(rs, line="ಕ್ಷೇತ್ರ ಪುನರ್ವಿಂಗಡಣೆ ಹಾಗೂ ಮಹಿಳಾ"),
              {"line": "ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಮಸೂದೆಯ ಪರವಾಗಿ", "image": card_path, "credit": "ಚಿತ್ರ ಕೃಪೆ: ವಿಎನ್‌ಎನ್ ಗ್ರಾಫಿಕ್ಸ್"},
              dict(ls_video, line="ಮಂಗಳವಾರ ಲೋಕಸಭೆಯಲ್ಲಿ", credit="ಸಂಸದ್ ಟಿವಿ (ಎಕ್ಸ್) • ಲೋಕಸಭೆ ಮತದಾನ, ಮಂಗಳವಾರ")]
if seat_img: s["shots"].append(dict(seat_img, line="ಮಸೂದೆಯ ಪ್ರಕಾರ ಲೋಕಸಭೆಯ"))
s["shots"].append(dict(rs, line=end.split()[0] + " " + end.split()[1]))
for x in s["shots"]: assert x["line"] in s["body"], x["line"]
# story order: the vote result leads the bulletin
d["stories"].remove(s); d["stories"].insert(0, s)
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("story 1:", s["headline"]); print(s["body"]); print([x["line"] for x in s["shots"]])
