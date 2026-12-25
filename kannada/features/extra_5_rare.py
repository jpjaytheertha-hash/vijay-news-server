"""Post-import step for ವಿಶೇಷ 5 (Fri 25 Dec 2026, ಜಾಗತಿಕ ಬಿಕ್ಕಟ್ಟು): rare earth magnets - India vs China's grip.
5_rare_earth_magnets.json is first imported by tr_5_rare.py from the EN master english/features/1_rare_earth_magnets.json (same research, same pictures, own language).
Adds 11 Kannada-only chapters (map of questions, what rare earths really are, FRESH 23 Dec development: China weighing broader curbs, how a magnet is made,
what other countries do, Karnataka link, our own arithmetic, both sides, myth vs fact, what to watch, recap), converts master graphic shots to bottom strips,
thins the one-shot-per-sentence plan, caps every picture at 6 uses and keeps a real official video in every non-film chapter.
Facts used (master as of 20 Dec 2026; re-checked 25 Dec 2026 where marked):
 - Master: Hyderabad plant (Midwest Energy, IDA Bollaram, ~Rs 250 cr, 500 t/yr, opened 14 Dec 2026, sales Jan 2027, 5,000 t by 2029), Rs 7,280 cr Cabinet scheme (Rs 6,450 cr sales incentive + Rs 750 cr capital subsidy, 6,000 t),
   India 8.52 Mt REO (Rajya Sabha reply Apr 2026), China 60% mining / ~90% processing, India ~4,000 t/yr demand, 25-30% price premium, curbs Apr 2025 (7 metals), Oct 2025 (5 more, paused), pause to 10 Jan 2027.
 - 25 Dec 2026 re-check: Reuters exclusive of 23 Dec 2026 (carried by several outlets): China weighing broader rare earth export curbs incl. possible outright ban, in retaliation for the US MATCH Act (chip equipment), not decided,
   existing licences for 7 of 17 elements, yttrium/dysprosium/terbium exports down ~50% since Apr 2025 (customs data analysis), Oct 2025 rules suspended under the truce that expires 10 Jan, extension talks, China's Commerce Ministry threatened unspecified countermeasures; India not named.
 - Al Jazeera 15 Dec 2026: India needs ~4,000 t/yr, govt estimate 8,200 t by 2030; Midwest price 25-30% above Chinese, parity expected 2029; IREL supply to 2028.
 - US DoD July 2025: USD 400 mn equity in MP Materials + USD 110/kg NdPr price floor (public record, several sources).
 - Our arithmetic (labelled on air): 500/4,000 = 12.5%; 5,000/8,200 = 61%; 270,000/2,900 = 93x; 6,450/7,280 = 89%.
Idempotent. Run from kannada/features after tr_5_rare.py."""
import json, re, collections
F = "5_rare_earth_magnets.json"
d = json.load(open(F, encoding="utf-8"))
if len(d["stories"]) != 12:
    print("already extended:", len(d["stories"])); raise SystemExit
S = d["stories"]
SRC = ("ಪಿಐಬಿ ಮತ್ತು ಭಾರಿ ಕೈಗಾರಿಕೆ ಸಚಿವಾಲಯದ ಪ್ರಕಟಣೆಗಳು; ಕೇಂದ್ರ ಸಂಪುಟ ನಿರ್ಧಾರ (ನವೆಂಬರ್ 2025); ರಾಜ್ಯಸಭೆಗೆ ಸರ್ಕಾರದ ಉತ್ತರ (ಏಪ್ರಿಲ್ 2026); ಅಮೆರಿಕದ ಭೂವೈಜ್ಞಾನಿಕ ಸರ್ವೇಕ್ಷಣೆ; "
       "ಹೈದರಾಬಾದ್ ಘಟಕದ ಉದ್ಘಾಟನೆ ವರದಿಗಳು (14-15 ಡಿಸೆಂಬರ್ 2026); ಚೀನಾದ ಹೊಸ ನಿರ್ಬಂಧ ಪರಿಶೀಲನೆಯ ವರದಿಗಳು (23 ಡಿಸೆಂಬರ್ 2026, ದೃಢಪಟ್ಟಿಲ್ಲ); ಕೆಲವು ಲೆಕ್ಕಗಳು ವಿಎನ್‌ಎನ್‌ನವು, ಹಾಗೆಂದು ಹೇಳಲಾಗಿದೆ.")

pool = collections.OrderedDict()
for st in S:
    for sh in st["shots"]:
        if sh.get("image"): pool.setdefault(sh["image"], (sh["credit"], bool(sh.get("textimg"))))
VID = [u for u in pool if u.split("?")[0].lower().endswith((".mp4", ".mov", ".webm", ".m4v"))]
PICS = [u for u in pool if u not in VID]
def first5(t): return " ".join(t.split()[:5])

def story(headline, spoken, tag, place, stat, label, facts, sents, strips=None):
    body = " ".join(sents)
    for s in sents: assert len(s) <= 190, ("long sentence", len(s), s[:40])
    f5 = [first5(s)[:25] for s in sents]; assert len(set(f5)) == len(f5), ("dup first words", headline)
    assert not re.search(r"[0-9]", body), ("digit in spoken text", headline)
    st = {"section": "VNN Special", "stat": stat, "sources_checked": SRC, "headline": headline, "headline_spoken": spoken, "tag": tag, "place": place,
          "stat_label": label, "facts": facts, "highlights": facts, "body": body, "sents": sents, "shots": [], "strips": []}
    for i, title, items in (strips or []):
        st["strips"].append({"line": first5(sents[i]), "title": title, "items": items})
    return st

E = {}
E[1] = story("ಈ ವಿಶೇಷದಲ್ಲಿ ಆರು ಪ್ರಶ್ನೆಗಳು", "ಈ ವಿಶೇಷದಲ್ಲಿ ನಾವು ಉತ್ತರಿಸುವ ಪ್ರಶ್ನೆಗಳು.", "ಈ ವಿಡಿಯೋದಲ್ಲಿ", "ನವದೆಹಲಿ", "6", "ಉತ್ತರಿಸುವ ಪ್ರಶ್ನೆಗಳು",
  ["ಆಯಸ್ಕಾಂತ ಏಕೆ ಮುಖ್ಯ", "ಚೀನಾದ ಹಿಡಿತ ಹೇಗೆ", "ನಿಮ್ಮ ಜೇಬಿಗೆ ಏನು"], [
 "ಈ ವಿಶೇಷದಲ್ಲಿ ನಾವು ಆರು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರ ಹುಡುಕುತ್ತೇವೆ.",
 "ಒಂದು: ಅಪರೂಪದ ಭೂ ಆಯಸ್ಕಾಂತ ಎಂದರೇನು, ಮತ್ತು ಅದು ಏಕೆ ಇಷ್ಟು ಮುಖ್ಯ?",
 "ಎರಡು: ಒಂದೇ ದೇಶಕ್ಕೆ ಇಡೀ ಜಗತ್ತಿನ ಮೇಲೆ ಹಿಡಿತ ಹೇಗೆ ಬಂತು?",
 "ಮೂರು: ಭಾರತದ ಬಳಿ ಏನಿದೆ, ಮತ್ತು ಏನಿಲ್ಲ?",
 "ನಾಲ್ಕು: ಸರ್ಕಾರದ ಯೋಜನೆ ಏನು, ಮತ್ತು ಹೈದರಾಬಾದ್‌ನ ಕಾರ್ಖಾನೆ ಏನು ಮಾಡುತ್ತದೆ?",
 "ಐದು: ಚೀನಾ ಈಗ ಇನ್ನಷ್ಟು ಬಿಗಿಗೊಳಿಸಬಹುದೇ, ಮತ್ತು ಜನವರಿ ಹತ್ತರ ಗಡುವಿನ ಅರ್ಥವೇನು?",
 "ಆರು: ಕರ್ನಾಟಕಕ್ಕೆ ಮತ್ತು ನಿಮ್ಮ ಜೇಬಿಗೆ ಇದರ ಅರ್ಥವೇನು?",
 "ಕೊನೆಯಲ್ಲಿ ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ.",
 "ಅಧಿಕೃತ ಅಂಕಿಗಳನ್ನು ಅಧಿಕೃತ ಎಂದೂ, ನಮ್ಮದೇ ಲೆಕ್ಕವನ್ನು ನಮ್ಮ ಲೆಕ್ಕ ಎಂದೂ ಹೇಳುತ್ತೇವೆ.",
 "ಇದು ಕೇವಲ ಮಾಹಿತಿ; ಹೂಡಿಕೆ ಅಥವಾ ಷೇರು ಸಲಹೆಯಲ್ಲ."])

E[3] = story("ಅಪರೂಪದ ಭೂಲೋಹ ಎಂದರೆ ನಿಜವಾಗಿ ಏನು?", "ಅಪರೂಪದ ಭೂಲೋಹ ಎಂದರೆ ನಿಜವಾಗಿ ಏನು? ಹೆಸರಿನ ಹಿಂದಿನ ಸತ್ಯ.", "ವಿವರಣೆ", "ನವದೆಹಲಿ", "17", "ಲೋಹಗಳ ಕುಟುಂಬ",
  ["ಹದಿನೇಳು ಲೋಹಗಳು", "ಅಪರೂಪ ಎಂದರೆ ಬೇರ್ಪಡಿಸಲು ಕಷ್ಟ", "ತ್ಯಾಜ್ಯದ ಹೊಣೆ"], [
 "ಅಪರೂಪದ ಭೂಲೋಹ ಎಂಬ ಹೆಸರು ಸ್ವಲ್ಪ ತಪ್ಪುದಾರಿಗೆಳೆಯುತ್ತದೆ.",
 "ಹದಿನೇಳು ಲೋಹಗಳ ಈ ಕುಟುಂಬದಲ್ಲಿ ಹೆಚ್ಚಿನವು ಭೂಮಿಯ ಹೊರಪದರದಲ್ಲಿ ಸಾಕಷ್ಟಿವೆ.",
 "ಆದರೆ ಅವು ಒಂದೇ ಕಡೆ ಸಮೃದ್ಧವಾಗಿ ಸಿಗುವುದು ಅಪರೂಪ, ಮತ್ತು ಒಂದರಿಂದ ಇನ್ನೊಂದನ್ನು ಬೇರ್ಪಡಿಸುವುದು ಬಹಳ ಕಷ್ಟ.",
 "ಅಂದರೆ ಅಪರೂಪ ಎನ್ನುವುದು ಲೋಹ ಸಿಗದಿರುವುದಕ್ಕಲ್ಲ, ಅದನ್ನು ಶುದ್ಧಗೊಳಿಸುವ ಕಷ್ಟಕ್ಕೆ.",
 "ಒಂದು ಕಲ್ಲು ಅಥವಾ ಮರಳಿನಲ್ಲಿ ಹಲವು ಲೋಹಗಳು ಬೆರೆತಿರುತ್ತವೆ, ಮತ್ತು ಅವುಗಳ ರಾಸಾಯನಿಕ ಗುಣಗಳು ತುಂಬಾ ಹತ್ತಿರ.",
 "ಅದಕ್ಕೇ ಅವನ್ನು ಬೇರ್ಪಡಿಸಲು ಹಲವು ಹಂತಗಳ ರಾಸಾಯನಿಕ ಪ್ರಕ್ರಿಯೆ ಬೇಕಾಗುತ್ತದೆ.",
 "ಈ ಹಂತಗಳಲ್ಲಿ ರಾಸಾಯನಿಕ ತ್ಯಾಜ್ಯವೂ ಹುಟ್ಟುತ್ತದೆ, ಅದನ್ನು ನಿಭಾಯಿಸುವ ವೆಚ್ಚ ಮತ್ತು ಪರಿಸರದ ಹೊಣೆ ಎರಡೂ ಇವೆ.",
 "ಹಾಗಾಗಿ ಹಲವು ದೇಶಗಳು ಆ ಕೆಲಸವನ್ನು ಬೇರೆಯವರಿಗೆ ಬಿಟ್ಟುಕೊಟ್ಟವು, ಮತ್ತು ಚೀನಾ ಅದನ್ನು ವರ್ಷಗಳ ಕಾಲ ತನ್ನದಾಗಿಸಿಕೊಂಡಿತು.",
 "ಅದೇ ಇಂದಿನ ಹಿಡಿತದ ಬೀಜ."],
 strips=[(1, "ಭೂಲೋಹಗಳ ಕುಟುಂಬ", [["17", "ಲೋಹಗಳು", "gold"]])])

E[2] = story("ಈಗ ಚೀನಾ ಇನ್ನಷ್ಟು ಬಿಗಿಗೊಳಿಸುತ್ತದೆಯೇ?", "ತಾಜಾ ಬೆಳವಣಿಗೆ. ಈಗ ಚೀನಾ ಇನ್ನಷ್ಟು ಬಿಗಿಗೊಳಿಸುತ್ತದೆಯೇ?", "ತಾಜಾ ಬೆಳವಣಿಗೆ", "ಬೀಜಿಂಗ್ ಮತ್ತು ವಾಷಿಂಗ್ಟನ್", "7 / 17", "ಈಗ ನಿಯಂತ್ರಣದಲ್ಲಿರುವ ಲೋಹಗಳು",
  ["ಇನ್ನೂ ನಿರ್ಧಾರವಾಗಿಲ್ಲ", "ಅಮೆರಿಕದ ಚಿಪ್ ಕಾಯ್ದೆಗೆ ಪ್ರತಿಕ್ರಿಯೆ", "ಜನವರಿ ಹತ್ತರ ಗಡುವು"], [
 "ಈ ವಿಶೇಷ ತಯಾರಾಗುತ್ತಿದ್ದ ಹೊತ್ತಿಗೇ ಒಂದು ಹೊಸ ಬೆಳವಣಿಗೆ ಹೊರಬಿತ್ತು.",
 "ಡಿಸೆಂಬರ್ ಇಪ್ಪತ್ತೊಂದರಂದು ಅಮೆರಿಕದ ಕಾಂಗ್ರೆಸ್, ಚೀನಾಕ್ಕೆ ಅತ್ಯಾಧುನಿಕ ಚಿಪ್ ಮತ್ತು ಚಿಪ್ ತಯಾರಿಕಾ ಯಂತ್ರಗಳು ಸಿಗುವುದನ್ನು ಸೀಮಿತಗೊಳಿಸುವ ಮ್ಯಾಚ್ ಕಾಯ್ದೆಯನ್ನು ಅಂಗೀಕರಿಸಿತು.",
 "ಅದಕ್ಕೆ ಪ್ರತೀಕಾರವಾಗಿ ಚೀನಾ, ಸಂಪೂರ್ಣ ನಿಷೇಧವೂ ಸೇರಿದಂತೆ, ಅಪರೂಪದ ಭೂಲೋಹಗಳ ಮೇಲೆ ವ್ಯಾಪಕ ಹೊಸ ರಫ್ತು ನಿರ್ಬಂಧಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತಿದೆ ಎಂಬ ಮಾಹಿತಿ ಹೊರಬಂದಿದೆ.",
 "ಇದು ಇನ್ನೂ ಚೀನಾ ತೆಗೆದುಕೊಂಡ ನಿರ್ಧಾರವಲ್ಲ, ಮತ್ತು ಯಾವ ದೇಶಗಳು ಗುರಿ ಎಂಬುದೂ ಸ್ಪಷ್ಟವಿಲ್ಲ.",
 "ಚೀನಾದ ವಾಣಿಜ್ಯ ಸಚಿವಾಲಯ ಮಾತ್ರ, ಹೆಸರಿಸದ ಪ್ರತಿಕ್ರಮಗಳ ಎಚ್ಚರಿಕೆ ನೀಡಿದೆ.",
 "ಇಂದಿನ ನಿಯಂತ್ರಣದಲ್ಲಿ ಹದಿನೇಳು ಭೂಲೋಹಗಳಲ್ಲಿ ಏಳಕ್ಕೆ ಪರವಾನಗಿ ಕಡ್ಡಾಯ.",
 "ಯಿಟ್ರಿಯಂ, ಡಿಸ್ಪ್ರೋಸಿಯಂ ಮತ್ತು ಟೆರ್ಬಿಯಂ ರಫ್ತು ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೈದರ ಏಪ್ರಿಲ್‌ನಿಂದ ಸುಮಾರು ಅರ್ಧದಷ್ಟು ಕುಸಿದಿದೆ ಎಂದು ಕಸ್ಟಮ್ಸ್ ಅಂಕಿಗಳ ವಿಶ್ಲೇಷಣೆ ತೋರಿಸುತ್ತದೆ.",
 "ಅಕ್ಟೋಬರ್‌ನಲ್ಲಿ ಘೋಷಿಸಿದ ವ್ಯಾಪಕ ನಿಯಮಗಳನ್ನು ಅಮೆರಿಕದೊಂದಿಗಿನ ಕದನವಿರಾಮದಲ್ಲಿ ತಡೆಹಿಡಿಯಲಾಗಿದೆ.",
 "ಆ ತಡೆ ಜನವರಿ ಹತ್ತರಂದು ಮುಗಿಯುತ್ತದೆ, ಮತ್ತು ಅದನ್ನು ವಿಸ್ತರಿಸುವ ಮಾತುಕತೆ ನಡೆಯುತ್ತಿದೆ.",
 "ಈ ವರದಿಗಳಲ್ಲಿ ಭಾರತದ ಹೆಸರಿಲ್ಲ, ಆದರೆ ಭಾರತದ ಕಾರು ಕಾರ್ಖಾನೆಗಳು ಇದೇ ಪೂರೈಕೆ ಸರಪಳಿಯ ಮೇಲೆ ಅವಲಂಬಿತ.",
 "ಹಾಗಾಗಿ ಈ ಕಥೆಯ ಅಂತ್ಯ ಇನ್ನೂ ಬರೆಯಲ್ಪಟ್ಟಿಲ್ಲ."],
 strips=[(5, "ಚೀನಾದ ಪರವಾನಗಿ ನಿಯಂತ್ರಣ", [["7", "ನಿಯಂತ್ರಿತ", "gold"], ["17", "ಒಟ್ಟು ಭೂಲೋಹ", "white"]]),
         (7, "ಯಿಟ್ರಿಯಂ • ಡಿಸ್ಪ್ರೋಸಿಯಂ • ಟೆರ್ಬಿಯಂ ರಫ್ತು", [["-50%", "ಏಪ್ರಿಲ್ 2025ರಿಂದ", "gold"]]),
         (9, "ತಡೆಯ ಗಡುವು", [["10 ಜನವರಿ", "ಮುಗಿಯುತ್ತದೆ", "gold"]])])

E[4] = story("ಆಯಸ್ಕಾಂತ ಹೇಗೆ ತಯಾರಾಗುತ್ತದೆ?", "ಆಯಸ್ಕಾಂತ ಹೇಗೆ ತಯಾರಾಗುತ್ತದೆ? ಮರಳಿನಿಂದ ಮೋಟಾರಿನವರೆಗೆ.", "ವಿವರಣೆ", "ಹೈದರಾಬಾದ್", "4 ಹಂತ", "ಆಕ್ಸೈಡ್‌ನಿಂದ ಆಯಸ್ಕಾಂತಕ್ಕೆ",
  ["ಆಕ್ಸೈಡ್", "ಲೋಹ ಮತ್ತು ಮಿಶ್ರಲೋಹ", "ಒತ್ತಿ ಬೇಯಿಸುವುದು"], [
 "ಒಂದು ಆಯಸ್ಕಾಂತ ಹುಟ್ಟುವ ದಾರಿಯನ್ನು ಸರಳವಾಗಿ ನೋಡೋಣ.",
 "ಮೊದಲು ಮರಳು ಅಥವಾ ಬಂಡೆಯನ್ನು ಅಗೆದು, ಅದರಿಂದ ಭೂಲೋಹದ ಖನಿಜವನ್ನು ಬೇರ್ಪಡಿಸುತ್ತಾರೆ.",
 "ನಂತರ ರಾಸಾಯನಿಕ ಸಂಸ್ಕರಣೆಯಲ್ಲಿ ಪ್ರತಿ ಲೋಹವನ್ನೂ ಪ್ರತ್ಯೇಕಿಸಿ, ಆಕ್ಸೈಡ್ ಎಂಬ ಪುಡಿ ಮಾಡುತ್ತಾರೆ; ಸರ್ಕಾರದ ಯೋಜನೆಯ ಮೊದಲ ಹಂತ ಇದೇ.",
 "ಎರಡನೇ ಹಂತದಲ್ಲಿ ಆ ಆಕ್ಸೈಡ್‌ನಿಂದ ಶುದ್ಧ ಲೋಹ ತೆಗೆಯುತ್ತಾರೆ.",
 "ಮೂರನೇ ಹಂತದಲ್ಲಿ ಆ ಲೋಹವನ್ನು ಕಬ್ಬಿಣ ಮತ್ತು ಬೋರಾನ್ ಜೊತೆ ಕರಗಿಸಿ ಮಿಶ್ರಲೋಹ ಮಾಡುತ್ತಾರೆ.",
 "ನಾಲ್ಕನೇ ಹಂತದಲ್ಲಿ ಮಿಶ್ರಲೋಹವನ್ನು ನುಣ್ಣನೆ ಪುಡಿ ಮಾಡಿ, ಆಯಸ್ಕಾಂತೀಯ ಕ್ಷೇತ್ರದಲ್ಲಿ ಆಕಾರಕ್ಕೆ ಒತ್ತಿ, ಕುಲುಮೆಯಲ್ಲಿ ಬೇಯಿಸಿ ಗಟ್ಟಿ ಮಾಡುತ್ತಾರೆ.",
 "ಕೊನೆಯಲ್ಲಿ ಅದನ್ನು ಕತ್ತರಿಸಿ, ತುಕ್ಕು ಹಿಡಿಯದಂತೆ ಲೇಪನ ಹಾಕಿ, ಆಯಸ್ಕಾಂತ ಶಕ್ತಿ ತುಂಬುತ್ತಾರೆ.",
 "ಪ್ರತಿ ಹಂತಕ್ಕೂ ಬೇರೆಯೇ ಕೌಶಲ್ಯ, ಬೇರೆಯೇ ಯಂತ್ರ, ಬೇರೆಯೇ ಹೂಡಿಕೆ ಬೇಕು.",
 "ಅದಕ್ಕೇ ಕೊನೆಯ ಹಂತದ ಕಾರ್ಖಾನೆ ಕಟ್ಟಿದರೆ ಮಾತ್ರ ಸಾಲದು ಎಂದು ತಜ್ಞರು ಹೇಳುತ್ತಾರೆ.",
 "ಎಲ್ಲ ನಾಲ್ಕು ಹಂತಗಳನ್ನು ಭಾರತದಲ್ಲೇ ಮಾಡುವ ಘಟಕಗಳಿಗೆ ಮಾತ್ರ ಸರ್ಕಾರ ಬೆಂಬಲ ನೀಡುವುದು ಇದೇ ಕಾರಣಕ್ಕೆ."],
 strips=[(2, "ಯೋಜನೆಯ ನಾಲ್ಕು ಹಂತಗಳು", [["1", "ಆಕ್ಸೈಡ್", "white"], ["2", "ಲೋಹ", "white"], ["3", "ಮಿಶ್ರಲೋಹ", "white"], ["4", "ಆಯಸ್ಕಾಂತ", "gold"]])])

E[7] = story("ಬೇರೆ ದೇಶಗಳು ಏನು ಮಾಡುತ್ತಿವೆ?", "ಬೇರೆ ದೇಶಗಳು ಏನು ಮಾಡುತ್ತಿವೆ?", "ಜಗತ್ತು", "ವಾಷಿಂಗ್ಟನ್ ಮತ್ತು ನವದೆಹಲಿ", "110 ಡಾಲರ್", "ಕೆಜಿಗೆ ಅಮೆರಿಕದ ಕನಿಷ್ಠ ಬೆಲೆ ಖಾತರಿ",
  ["ಅಮೆರಿಕದ ಹೂಡಿಕೆ", "ಬೆಲೆ ಖಾತರಿ", "ಭಾರತದ ಬೇರೆ ದಾರಿ"], [
 "ಈ ಸವಾಲು ಭಾರತಕ್ಕೆ ಮಾತ್ರವಲ್ಲ.",
 "ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೈದರ ಜುಲೈನಲ್ಲಿ ಅಮೆರಿಕದ ರಕ್ಷಣಾ ಇಲಾಖೆ, ತನ್ನ ದೇಶದ ಪ್ರಮುಖ ಭೂಲೋಹ ಗಣಿ ಕಂಪನಿ ಎಂಪಿ ಮೆಟೀರಿಯಲ್ಸ್‌ನಲ್ಲಿ ನಾಲ್ಕು ನೂರು ದಶಲಕ್ಷ ಡಾಲರ್ ಹೂಡಿತು.",
 "ಜೊತೆಗೆ ಒಂದು ಕಿಲೋಗ್ರಾಂ ನಿಯೋಡಿಮಿಯಂ ಮತ್ತು ಪ್ರಸಿಯೋಡಿಮಿಯಂ ಮಿಶ್ರಣಕ್ಕೆ ನೂರ ಹತ್ತು ಡಾಲರ್‌ನ ಕನಿಷ್ಠ ಬೆಲೆಯ ಖಾತರಿ ನೀಡಿತು.",
 "ಅಂದರೆ ಚೀನಾ ಬೆಲೆ ಕುಸಿಸಿದರೂ ಆ ಉತ್ಪಾದಕ ನಷ್ಟಕ್ಕೆ ಸಿಲುಕದಂತೆ ಸರ್ಕಾರವೇ ಭದ್ರತೆ ಕೊಟ್ಟಿತು.",
 "ಸರ್ಕಾರಗಳು ಹೀಗೆ ಹಣ ಹೂಡುವುದಕ್ಕೆ ಕಾರಣ ಸರಳ: ಮಾರುಕಟ್ಟೆಯೊಂದೇ ಈ ಹಿಡಿತವನ್ನು ಮುರಿಯಲಾರದು.",
 "ಭಾರತದ ದಾರಿ ಬೇರೆ: ಮುಂಗಡವಾಗಿ ಹಣ ಕೊಡದೆ, ಮಾರಾಟವಾದ ಆಯಸ್ಕಾಂತಕ್ಕೆ ಮಾತ್ರ ಪ್ರೋತ್ಸಾಹಧನ ಕೊಡುತ್ತದೆ.",
 "ಜೊತೆಗೆ ಆಸ್ಟ್ರೇಲಿಯಾ ಮತ್ತು ಜಪಾನ್‌ನಂತಹ ಪಾಲುದಾರರೊಂದಿಗೆ ಗಣಿ ಮತ್ತು ಸಂಶೋಧನೆಯಲ್ಲಿ ಕೈಜೋಡಿಸುತ್ತಿದೆ.",
 "ಜಗತ್ತಿನ ಪ್ರತಿ ದೊಡ್ಡ ಆರ್ಥಿಕತೆ ಇದೇ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರ ಹುಡುಕುತ್ತಿದೆ: ಈ ಒಂದು ಹಿಡಿತದಿಂದ ಹೇಗೆ ಬಿಡಿಸಿಕೊಳ್ಳುವುದು?"],
 strips=[(1, "ಅಮೆರಿಕದ ರಕ್ಷಣಾ ಇಲಾಖೆ • ಜುಲೈ 2025", [["400 ದಶಲಕ್ಷ ಡಾಲರ್", "ಹೂಡಿಕೆ", "gold"]]),
         (2, "ನಿಯೋಡಿಮಿಯಂ-ಪ್ರಸಿಯೋಡಿಮಿಯಂ ಕನಿಷ್ಠ ಬೆಲೆ", [["110 ಡಾಲರ್", "ಪ್ರತಿ ಕಿಲೋಗ್ರಾಂ", "gold"]])])

E[5] = story("ಕರ್ನಾಟಕಕ್ಕೆ ಮತ್ತು ನಿಮಗೆ ಏನು?", "ಕರ್ನಾಟಕಕ್ಕೆ ಮತ್ತು ನಿಮಗೆ ಏನು?", "ಕರ್ನಾಟಕ", "ಬೆಂಗಳೂರು ಮತ್ತು ಮಂಡ್ಯ", "ಕರ್ನಾಟಕ", "ಕರ್ನಾಟಕದ ನಂಟು",
  ["ಕನ್ನಡಿಗ ಸಚಿವರಿಂದ ಉದ್ಘಾಟನೆ", "ವಿದ್ಯುತ್ ವಾಹನ ಮತ್ತು ರಕ್ಷಣಾ ಉದ್ಯಮ", "ಗಾಳಿ ವಿದ್ಯುತ್"], [
 "ಈ ಕಥೆಗೆ ಕರ್ನಾಟಕದ ನಂಟು ಹಲವು ದಾರಿಗಳಲ್ಲಿದೆ.",
 "ಮೊದಲನೆಯದಾಗಿ, ಹೈದರಾಬಾದ್‌ನ ಈ ಕಾರ್ಖಾನೆಯನ್ನು ಉದ್ಘಾಟಿಸಿದ ಭಾರಿ ಕೈಗಾರಿಕೆ ಸಚಿವ ಎಚ್ ಡಿ ಕುಮಾರಸ್ವಾಮಿ ಕರ್ನಾಟಕದವರು.",
 "ಎರಡನೆಯದಾಗಿ, ರಕ್ಷಣಾ ಉಪಕರಣ, ವಿಮಾನ ಮತ್ತು ಎಲೆಕ್ಟ್ರಾನಿಕ್ಸ್‌ನಲ್ಲಿ ಈ ಆಯಸ್ಕಾಂತಗಳು ಬೇಕು ಎಂದು ಸರ್ಕಾರವೇ ಹೇಳಿದೆ, ಮತ್ತು ಅಂತಹ ಕ್ಷೇತ್ರಗಳ ಹಲವು ಪ್ರಮುಖ ಸಂಸ್ಥೆಗಳ ಕೇಂದ್ರ ಬೆಂಗಳೂರು.",
 "ಮೂರನೆಯದಾಗಿ, ವಿದ್ಯುತ್ ವಾಹನ ಸ್ಟಾರ್ಟಪ್‌ಗಳು ಮತ್ತು ವಾಹನ ತಯಾರಿಕಾ ಘಟಕಗಳು ಕರ್ನಾಟಕದಲ್ಲಿ ಹಲವಿವೆ.",
 "ಮೋಟಾರಿನ ಆಯಸ್ಕಾಂತ ಸಿಗದಿದ್ದರೆ ಅಂತಹ ಉದ್ಯಮಗಳಿಗೆ ಮೊದಲ ಪೆಟ್ಟು ಬೀಳುತ್ತದೆ.",
 "ನಾಲ್ಕನೆಯದಾಗಿ, ಕರ್ನಾಟಕ ದೇಶದ ಪ್ರಮುಖ ಗಾಳಿ ವಿದ್ಯುತ್ ರಾಜ್ಯಗಳಲ್ಲಿ ಒಂದು, ಮತ್ತು ಕೆಲವು ಗಾಳಿಯಂತ್ರಗಳ ವಿನ್ಯಾಸದಲ್ಲಿ ಇಂತಹ ಆಯಸ್ಕಾಂತಗಳಿರುತ್ತವೆ.",
 "ಐದನೆಯದಾಗಿ, ನೆರೆಯ ತೆಲಂಗಾಣದಲ್ಲಿ ಘಟಕ ಬಂದಿರುವುದರಿಂದ ಕರ್ನಾಟಕದ ಉದ್ಯಮಗಳಿಗೆ ಹತ್ತಿರದ ಭಾರತೀಯ ಪೂರೈಕೆದಾರ ಸಿಗುವ ಸಾಧ್ಯತೆ ಇದೆ.",
 "ನಿಮ್ಮ ಜೇಬಿಗೆ ಇದರ ಅರ್ಥ: ಆಯಸ್ಕಾಂತ ವಿದೇಶದಿಂದ ಬರುವವರೆಗೆ, ಅದರ ಬೆಲೆ ಮತ್ತು ಲಭ್ಯತೆ ವಿದ್ಯುತ್ ವಾಹನದ ಬೆಲೆಯ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರಬಹುದು.",
 "ಆದರೆ ಯಾವುದೇ ಬೆಲೆ ಬದಲಾವಣೆಯನ್ನು ನಾವು ಭವಿಷ್ಯ ಹೇಳುತ್ತಿಲ್ಲ; ಅದು ಕಂಪನಿಗಳ ನಿರ್ಧಾರ."])

E[6] = story("ಅಂಕಿಗಳ ಹಿಂದಿನ ಸರಳ ಲೆಕ್ಕ", "ಅಂಕಿಗಳ ಹಿಂದಿನ ಸರಳ ಲೆಕ್ಕ. ಇದು ವಿಎನ್‌ಎನ್ ಲೆಕ್ಕ.", "ನಮ್ಮ ಲೆಕ್ಕ", "ನವದೆಹಲಿ", "12.5%", "ಹೊಸ ಘಟಕ ÷ ಇಂದಿನ ಬೇಡಿಕೆ • ನಮ್ಮ ಲೆಕ್ಕ",
  ["ಹನ್ನೆರಡೂವರೆ ಪ್ರತಿಶತ", "ಅರವತ್ತೊಂದು ಪ್ರತಿಶತ", "ತೊಂಬತ್ತಮೂರು ಪಟ್ಟು"], [
 "ಈಗ ಅಂಕಿಗಳ ಹಿಂದಿನ ಸರಳ ಲೆಕ್ಕ ನೋಡೋಣ, ಇದು ವಿಎನ್‌ಎನ್ ಲೆಕ್ಕ.",
 "ಭಾರತದ ವಾರ್ಷಿಕ ಬೇಡಿಕೆ ಸುಮಾರು ನಾಲ್ಕು ಸಾವಿರ ಟನ್, ಹೊಸ ಘಟಕದ ಮೊದಲ ಹಂತ ಐದುನೂರು ಟನ್.",
 "ಐದುನೂರನ್ನು ನಾಲ್ಕು ಸಾವಿರದಿಂದ ಭಾಗಿಸಿದರೆ ಹನ್ನೆರಡೂವರೆ ಪ್ರತಿಶತ ಬರುತ್ತದೆ.",
 "ಅಂದರೆ ಇಂದಿನ ಬೇಡಿಕೆಯ ಎಂಟರಲ್ಲಿ ಒಂದು ಭಾಗವನ್ನು ಮಾತ್ರ ಈ ಘಟಕ ಪೂರೈಸಬಲ್ಲದು.",
 "ಕಂಪನಿಯ ಗುರಿಯಾದ ಐದು ಸಾವಿರ ಟನ್ ಇಂದಿನ ಬೇಡಿಕೆಗಿಂತ ಹೆಚ್ಚು.",
 "ಆದರೆ ಬೇಡಿಕೆ ಎರಡು ಸಾವಿರದ ಮೂವತ್ತರ ವೇಳೆಗೆ ಸುಮಾರು ಎಂಟು ಸಾವಿರದ ಇನ್ನೂರು ಟನ್ ಆಗಬಹುದು ಎಂಬುದು ಸರ್ಕಾರದ ಅಂದಾಜು.",
 "ಆ ಲೆಕ್ಕದಲ್ಲಿ ಐದು ಸಾವಿರವನ್ನು ಎಂಟು ಸಾವಿರದ ಇನ್ನೂರರಿಂದ ಭಾಗಿಸಿದರೆ ಸುಮಾರು ಅರವತ್ತೊಂದು ಪ್ರತಿಶತ ಬರುತ್ತದೆ.",
 "ಇನ್ನು ಉತ್ಪಾದನೆ ನೋಡಿ: ಚೀನಾ ಸುಮಾರು ಎರಡು ಲಕ್ಷದ ಎಪ್ಪತ್ತು ಸಾವಿರ ಟನ್, ಭಾರತ ಸುಮಾರು ಎರಡು ಸಾವಿರದ ಒಂಬೈನೂರು.",
 "ಭಾಗಿಸಿದರೆ ಸುಮಾರು ತೊಂಬತ್ತಮೂರು ಪಟ್ಟು ವ್ಯತ್ಯಾಸ.",
 "ಸಂಪುಟ ಮಂಜೂರು ಮಾಡಿದ ಮೊತ್ತದ ಸುಮಾರು ಎಂಬತ್ತೊಂಬತ್ತು ಪ್ರತಿಶತ ಮಾರಾಟವಾದ ಆಯಸ್ಕಾಂತಕ್ಕೆ ಪ್ರೋತ್ಸಾಹಧನ, ಅಂದರೆ ಉತ್ಪಾದನೆ ನಡೆದರೆ ಮಾತ್ರ ಆ ಹಣ ಹೋಗುತ್ತದೆ.",
 "ಈ ಲೆಕ್ಕಗಳು ವಿಎನ್‌ಎನ್‌ನವು; ಅಧಿಕೃತ ಅಂಕಿಗಳನ್ನು ಬಳಸಿ ಮಾಡಿದ ಸರಳ ಭಾಗಾಕಾರ."],
 strips=[(2, "ಹೊಸ ಘಟಕ ÷ ಇಂದಿನ ಬೇಡಿಕೆ", [["12.5%", "ನಮ್ಮ ಲೆಕ್ಕ", "gold"]]),
         (5, "ಕಂಪನಿ ಗುರಿ ÷ 2030ರ ಬೇಡಿಕೆ", [["61%", "ನಮ್ಮ ಲೆಕ್ಕ", "gold"]]),
         (7, "ಚೀನಾ ÷ ಭಾರತದ ಉತ್ಪಾದನೆ", [["93 ಪಟ್ಟು", "ನಮ್ಮ ಲೆಕ್ಕ", "gold"]])])

E[8] = story("ಎರಡೂ ಕಡೆಯ ವಾದ ಒಟ್ಟಿಗೆ", "ಎರಡೂ ಕಡೆಯ ವಾದ ಒಟ್ಟಿಗೆ.", "ಸಮತೋಲನ", "ನವದೆಹಲಿ", "2", "ವಾದಗಳು",
  ["ಬೆಂಬಲಿಗರ ಮಾತು", "ಸಂದೇಹಿಗಳ ಮಾತು", "ಎರಡರಲ್ಲೂ ಸತ್ಯ"], [
 "ಇದೇ ಕಥೆಯನ್ನು ಎರಡು ಕಡೆಯಿಂದ ನೋಡೋಣ.",
 "ಬೆಂಬಲಿಗರು ಹೇಳುವುದು: ಇದು ಭಾರತದ ತಯಾರಿಕೆಯ ನಿರ್ಣಾಯಕ ಆರಂಭ.",
 "ತಂತ್ರಜ್ಞಾನ ಭಾರತದ್ದೇ, ಸರ್ಕಾರದ ಹಣ ಉತ್ಪಾದನೆ ಆದ ಮೇಲೆ ಮಾತ್ರ ಹೋಗುತ್ತದೆ, ಮತ್ತು ಮೂರು ಘಟಕಗಳ ಯೋಜನೆ ಸಿದ್ಧವಾಗಿದೆ.",
 "ಹಿಂದೆ ಇಲ್ಲದ ಒಂದು ಕಾರ್ಖಾನೆ ಈಗ ಹೈದರಾಬಾದ್‌ನಲ್ಲಿ ಇರುವುದೇ ದೊಡ್ಡ ಬದಲಾವಣೆ ಎಂದು ಅವರು ಹೇಳುತ್ತಾರೆ.",
 "ಸಂದೇಹಿಗಳು ಹೇಳುವುದು: ಈ ಪ್ರಮಾಣ ಇನ್ನೂ ಬಹಳ ಚಿಕ್ಕದು.",
 "ಆರಂಭದ ಬೆಲೆ ಚೀನಾದ್ದಕ್ಕಿಂತ ಇಪ್ಪತ್ತೈದರಿಂದ ಮೂವತ್ತು ಪ್ರತಿಶತ ಹೆಚ್ಚು, ಮತ್ತು ಅದು ಸಮನಾಗುವುದು ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೊಂಬತ್ತರ ವೇಳೆಗೆ ಎಂದು ಕಂಪನಿಯೇ ಹೇಳುತ್ತದೆ.",
 "ಆಕ್ಸೈಡ್ ಪೂರೈಕೆ ಸರ್ಕಾರಿ ಸಂಸ್ಥೆಯಿಂದ ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೆಂಟರವರೆಗೆ ಖಚಿತ; ಅದರ ನಂತರದ ಕಚ್ಚಾ ವಸ್ತುವಿನ ಪ್ರಶ್ನೆ ಇನ್ನೂ ತೆರೆದಿದೆ.",
 "ಒಬ್ಬ ತಜ್ಞರ ಮಾತಿನಲ್ಲಿ, ಪೂರೈಕೆ ಸರಪಳಿಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸಬಹುದು, ಆದರೆ ಬೇಡಿಕೆ ಮತ್ತು ವ್ಯಾವಹಾರಿಕ ಸಂಬಂಧಗಳೇ ಅವನ್ನು ರೂಪಿಸುತ್ತವೆ.",
 "ಅದಕ್ಕೇ ಹೈದರಾಬಾದ್ ಘಟಕಕ್ಕೆ ಇದು ನಿಜವಾದ ಪರೀಕ್ಷೆ ಎನ್ನುತ್ತಾರೆ ಆ ತಜ್ಞರು.",
 "ಎರಡೂ ಮಾತುಗಳಲ್ಲಿ ಸತ್ಯವಿದೆ: ಆರಂಭ ನಿಜ, ಗುರಿ ದೂರ ಎಂಬುದೂ ನಿಜ."])

E[9] = story("ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳು", "ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸೋಣ.", "ಸತ್ಯ ಪರಿಶೀಲನೆ", "ನವದೆಹಲಿ", "3", "ಮಾತುಗಳು, ಸತ್ಯಗಳು",
  ["ಅಪರೂಪ ಎಂದರೆ ಕಡಿಮೆ ಅಲ್ಲ", "ಅವಲಂಬನೆ ಇನ್ನೂ ಇದೆ", "ಎಲ್ಲ ರಫ್ತು ನಿಂತಿಲ್ಲ"], [
 "ಈಗ ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸೋಣ.",
 "ಮೊದಲ ಮಾತು: ಅಪರೂಪದ ಭೂಲೋಹಗಳು ಭೂಮಿಯಲ್ಲಿ ಬಹಳ ಕಡಿಮೆ ಇವೆ.",
 "ಸತ್ಯ: ಅವುಗಳಲ್ಲಿ ಹೆಚ್ಚಿನವು ಹೊರಪದರದಲ್ಲಿ ಸಾಕಷ್ಟಿವೆ; ಅಪರೂಪ ಎಂದರೆ ಶುದ್ಧವಾಗಿ ಬೇರ್ಪಡಿಸುವುದು ಕಷ್ಟ ಎಂದರ್ಥ.",
 "ಎರಡನೇ ಮಾತು: ಹೈದರಾಬಾದ್ ಕಾರ್ಖಾನೆಯಿಂದ ಭಾರತ ಇನ್ನು ಚೀನಾದ ಮೇಲೆ ಅವಲಂಬಿತವಲ್ಲ.",
 "ಸತ್ಯ: ಘಟಕ ವರ್ಷಕ್ಕೆ ಐದುನೂರು ಟನ್‌ನಿಂದ ಆರಂಭ, ದೇಶದ ಬೇಡಿಕೆ ಸುಮಾರು ನಾಲ್ಕು ಸಾವಿರ ಟನ್; ಅವಲಂಬನೆ ಕಡಿಮೆಯಾಗುವುದು ಕ್ರಮೇಣ.",
 "ಮೂರನೇ ಮಾತು: ಚೀನಾ ಈಗಾಗಲೇ ಎಲ್ಲ ಭೂಲೋಹ ರಫ್ತನ್ನು ನಿಲ್ಲಿಸಿದೆ.",
 "ಸತ್ಯ: ಹದಿನೇಳರಲ್ಲಿ ಏಳು ಲೋಹಗಳಿಗೆ ಪರವಾನಗಿ ಬೇಕು, ಮತ್ತು ಪರವಾನಗಿ ಸಿಕ್ಕ ರವಾನೆಗಳು ಹೋಗುತ್ತವೆ.",
 "ಇನ್ನಷ್ಟು ವ್ಯಾಪಕ ನಿರ್ಬಂಧಗಳು ಪರಿಶೀಲನೆಯಲ್ಲಿವೆ ಎಂಬ ಮಾಹಿತಿ ಇದೆ, ಆದರೆ ಅದು ಇನ್ನೂ ನಿರ್ಧಾರವಾಗಿಲ್ಲ."])

E[10] = story("ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು", "ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು?", "ಮುಂದೇನು", "ನವದೆಹಲಿ", "5", "ಗಮನಿಸಬೇಕಾದ ವಿಷಯಗಳು",
  ["ಜನವರಿ ಹತ್ತು", "ಹೈದರಾಬಾದ್‌ನ ಮೊದಲ ಮಾರಾಟ", "ಯೋಜನೆಯ ಅಂತಿಮ ಒಪ್ಪಂದ"], [
 "ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು ಎಂಬುದು ಇಲ್ಲಿದೆ.",
 "ಮೊದಲನೆಯದು, ಜನವರಿ ಹತ್ತು: ಚೀನಾದ ವಿಸ್ತೃತ ನಿಯಮಗಳ ತಡೆ ಮುಂದುವರಿಯುತ್ತದೆಯೇ ಎಂಬುದು.",
 "ಎರಡನೆಯದು, ಅಮೆರಿಕದ ಅಧ್ಯಕ್ಷರು ಮ್ಯಾಚ್ ಕಾಯ್ದೆಗೆ ಸಹಿ ಹಾಕುತ್ತಾರೆಯೇ, ಮತ್ತು ಚೀನಾ ಹೇಗೆ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ.",
 "ಮೂರನೆಯದು, ಜನವರಿಯಲ್ಲಿ ಹೈದರಾಬಾದ್‌ನ ಮೊದಲ ಆಯಸ್ಕಾಂತಗಳು ಯಾರಿಗೆ ಮತ್ತು ಯಾವ ಬೆಲೆಗೆ ಮಾರಾಟವಾಗುತ್ತವೆ.",
 "ನಾಲ್ಕನೆಯದು, ರಾಷ್ಟ್ರೀಯ ಯೋಜನೆಯಡಿ ಉದ್ದೇಶ ಪತ್ರ ಪಡೆದ ಘಟಕಗಳಿಗೆ ಅಂತಿಮ ಒಪ್ಪಂದಗಳು ಯಾವಾಗ ಆಗುತ್ತವೆ.",
 "ಐದನೆಯದು, ಹರಾಜಾದ ಭೂಲೋಹ ಗಣಿ ಬ್ಲಾಕ್‌ಗಳಲ್ಲಿ ನಿಜವಾದ ಉತ್ಪಾದನೆ ಯಾವಾಗ ಶುರುವಾಗುತ್ತದೆ.",
 "ಈ ಐದರಲ್ಲಿ ಮೊದಲ ಎರಡು ಭಾರತದ ಕೈಯಲ್ಲಿಲ್ಲ, ಕೊನೆಯ ಮೂರು ಭಾರತದ ಕೈಯಲ್ಲೇ ಇವೆ."])

E[11] = story("ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ", "ಕೊನೆಯಲ್ಲಿ ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ.", "ಸಾರಾಂಶ", "ನವದೆಹಲಿ", "5", "ಅಂಶಗಳು",
  ["ಆಯಸ್ಕಾಂತ ಎಲ್ಲದರ ಹೃದಯ", "ಚೀನಾದ ಹಿಡಿತ", "ಭಾರತದ ಹೆಜ್ಜೆ"], [
 "ಕೊನೆಯಲ್ಲಿ ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ.",
 "ಒಂದು: ಅಪರೂಪದ ಭೂ ಆಯಸ್ಕಾಂತ ವಿದ್ಯುತ್ ವಾಹನ, ಫೋನ್, ಗಾಳಿಯಂತ್ರ ಮತ್ತು ರಕ್ಷಣಾ ಉಪಕರಣಗಳ ಹೃದಯ.",
 "ಎರಡು: ಜಗತ್ತಿನ ಸಂಸ್ಕರಣೆಯ ಕನಿಷ್ಠ ಹತ್ತರಲ್ಲಿ ಒಂಬತ್ತು ಭಾಗ ಚೀನಾದಲ್ಲಿದೆ, ಮತ್ತು ಭಾರತದ ಆಮದಿನ ಹತ್ತರಲ್ಲಿ ಒಂಬತ್ತು ಅಲ್ಲಿಂದಲೇ ಬರುತ್ತದೆ.",
 "ಮೂರು: ಭಾರತದ ಬಳಿ ಸುಮಾರು ಎಂಬತ್ತೈದು ಲಕ್ಷ ಟನ್ ನಿಕ್ಷೇಪ ಇದೆ, ಆದರೆ ಸಂಸ್ಕರಣೆ ಮತ್ತು ಆಯಸ್ಕಾಂತ ತಯಾರಿಕೆ ಇನ್ನೂ ಬೆಳೆಯಬೇಕಿದೆ.",
 "ನಾಲ್ಕು: ಏಳು ಸಾವಿರದ ಇನ್ನೂರ ಎಂಬತ್ತು ಕೋಟಿ ರೂಪಾಯಿಯ ಯೋಜನೆ ಮತ್ತು ಹೈದರಾಬಾದ್‌ನ ಮೊದಲ ಕಾರ್ಖಾನೆ ಆರಂಭವಾಗಿವೆ, ಆದರೆ ಗುರಿ ಮೂರರಿಂದ ನಾಲ್ಕು ವರ್ಷ ದೂರ.",
 "ಐದು: ಜನವರಿ ಹತ್ತರ ಗಡುವು ಮತ್ತು ಚೀನಾ ಇನ್ನಷ್ಟು ಬಿಗಿಗೊಳಿಸುವ ಸಾಧ್ಯತೆ ಈ ಕಥೆಯ ಮುಂದಿನ ಅಧ್ಯಾಯ.",
 "ಹೈದರಾಬಾದ್‌ನ ಆ ಸಣ್ಣ ಆಯಸ್ಕಾಂತ ನಮ್ಮ ಕಾಲದ ದೊಡ್ಡ ಪೈಪೋಟಿಯ ಮೊದಲ ಹೆಜ್ಜೆ."])

E[12] = story("ಒಂದೇ ಅಂಗಡಿ: ಸರಳ ಹೋಲಿಕೆ", "ಒಂದೇ ಅಂಗಡಿಯ ಮೇಲೆ ಅವಲಂಬನೆ. ಒಂದು ಸರಳ ಹೋಲಿಕೆ.", "ವಿವರಣೆ", "ನವದೆಹಲಿ", "ನಮ್ಮ ಹೋಲಿಕೆ", "ಅಧಿಕೃತ ಲೆಕ್ಕವಲ್ಲ",
  ["ಒಂದೇ ಪೂರೈಕೆದಾರ", "ಬೇರೆ ದಾರಿ ಇರುವುದೇ ಬಲ", "ಯಂತ್ರ ಈಗ ಬಂದಿದೆ"], [
 "ಇದನ್ನು ಒಂದು ಸರಳ ಹೋಲಿಕೆಯಿಂದ ಅರ್ಥಮಾಡಿಕೊಳ್ಳೋಣ; ಇದು ನಮ್ಮ ಹೋಲಿಕೆ, ಅಧಿಕೃತ ಲೆಕ್ಕವಲ್ಲ.",
 "ಒಂದು ಊರಿನ ಎಲ್ಲ ಹೋಟೆಲುಗಳು ಒಂದೇ ಅಂಗಡಿಯಿಂದ ಮಸಾಲೆ ತರುತ್ತವೆ ಎಂದುಕೊಳ್ಳಿ.",
 "ಆ ಅಂಗಡಿ ಬೆಲೆ ಕಡಿಮೆ ಇಟ್ಟಿದ್ದರಿಂದ ಬೇರೆ ಅಂಗಡಿಗಳು ಒಂದೊಂದಾಗಿ ಮುಚ್ಚಿಹೋದವು.",
 "ಒಂದು ದಿನ ಆ ಅಂಗಡಿ, ನನ್ನ ಷರತ್ತು ಒಪ್ಪಿದರೆ ಮಾತ್ರ ಮಸಾಲೆ ಕೊಡುತ್ತೇನೆ ಎನ್ನುತ್ತದೆ.",
 "ಹೋಟೆಲುಗಳಿಗೆ ಆಗ ಎರಡೇ ದಾರಿ: ಷರತ್ತು ಒಪ್ಪುವುದು, ಅಥವಾ ತಾವೇ ಮಸಾಲೆ ಅರೆಯಲು ಕಲಿಯುವುದು.",
 "ತಾವೇ ಅರೆಯಲು ಕಲಿಯಲು ಸಮಯ ಬೇಕು, ಹಣ ಬೇಕು, ಮತ್ತು ಮೊದಲ ಕೆಲವು ತಿಂಗಳು ಮಸಾಲೆ ದುಬಾರಿಯಾಗುತ್ತದೆ.",
 "ಭಾರತದ ಈಗಿನ ಸ್ಥಿತಿ ಹಾಗೆಯೇ: ಅರೆಯುವ ಯಂತ್ರ ಈಗ ತಾನೇ ಬಂದಿದೆ, ಆದರೆ ಊರಿನ ಅಗತ್ಯದ ಎಂಟನೇ ಒಂದು ಭಾಗಕ್ಕೆ ಮಾತ್ರ ಸಾಕು.",
 "ಆದರೂ ಆ ಯಂತ್ರ ಇರುವುದರಿಂದ ಅಂಗಡಿಯವನ ಷರತ್ತಿಗೆ ಹಿಂದಿನಷ್ಟು ಬಲ ಇರುವುದಿಲ್ಲ.",
 "ಪೂರೈಕೆಯ ರಾಜಕಾರಣದ ಪಾಠ ಇದೇ: ಬೇರೆ ದಾರಿ ಇದೆ ಎಂದು ತಿಳಿದಿರುವುದೇ ಅರ್ಧ ಶಕ್ತಿ."])

# ---------- master chapters: fx graphic shots -> bottom strips (Kannada renderer has no cards) ----------
def fx_to_strip(sh):
    x = sh["fx"]; t = x["type"]; line = sh["line"]
    if t == "number":
        big = x.get("prefix", "") + (("%g" % x["value"]) if "dec" not in x else ("%.*f" % (x["dec"], x["value"]))) + x.get("suffix", "")
        return {"line": line, "title": x.get("kicker") or x.get("label", ""), "items": [[big.strip(), x.get("label", "") if x.get("kicker") else x.get("sub", ""), "gold"]]}
    if t == "ring":
        return {"line": line, "title": x.get("kicker") or x.get("label", ""), "items": [[("%g" % x["value"]) + x.get("suffix", ""), x.get("label", ""), "gold"]]}
    if t == "versus":
        return {"line": line, "title": x.get("title", ""), "items": [[x["left"][0], x["left"][1], "white"], [x["right"][0], x["right"][1], "gold"]]}
    if t == "timeline":
        its = x["items"][:5]; a = min(x.get("active", 0), len(its) - 1)
        return {"line": line, "title": x.get("title", ""), "items": [[i[0], i[1], "gold" if k == a else "white"] for k, i in enumerate(its)]}
    return None            # title / quote cards: narration carries them
PRI = {"versus": 0, "number": 1, "ring": 2, "timeline": 3}
for st in S:
    if st.get("stat") == "FILM": continue
    strips = []; keep = []
    cand = sorted((PRI.get(sh["fx"]["type"], 9), i) for i, sh in enumerate(st["shots"]) if "fx" in sh and sh["fx"]["type"] in PRI)
    chosen = {i for _, i in cand[:3]}
    for i, sh in enumerate(st["shots"]):
        if "fx" in sh:
            if i in chosen:
                z = fx_to_strip(sh)
                if z: strips.append(z)
            continue
        keep.append(sh)
    st["shots"] = keep; st["strips"] = strips

# ---------- shots for the explainer chapters; pictures pool; 6-use cap ----------
use = collections.Counter()
for st in S:
    for sh in st["shots"]:
        if sh.get("image"): use[sh["image"]] += 1
def credit(u): return pool[u][0]
def pick(here, want_video=False):
    cands = [u for u in (VID if want_video else PICS) if u not in here and use[u] < 6]
    return min(cands, key=lambda u: use[u]) if cands else None
def build_shots(st, vid_at):
    sents = st.pop("sents"); n = len(sents); shots = []; here = set()
    idx = list(range(0, n, 2)) if n <= 12 else list(range(0, n, 3)); idx = idx[:6]
    for k, i in enumerate(idx):
        a = (pick(here, want_video=(k == vid_at)) if k == vid_at else None) or pick(here)
        s = {"image": a, "credit": credit(a), "line": first5(sents[i])}
        if a in VID: s["start"] = (use[a] * 7) % 20
        shots.append(s); here.add(a); use[a] += 1
    st["shots"] = shots
for k, e in E.items(): build_shots(e, vid_at=1)

# ---------- thin the master chapters (one picture per ~3 sentences), first shot starts the chapter ----------
for st in S:
    if st.get("stat") == "FILM" or not st["shots"]: continue
    nsent = len(re.findall(r"[.?!](\s|$)", st["body"]))
    K = 4 if nsent >= 13 else 3
    keep = st["shots"]
    if len(keep) > K:
        idx = sorted({round(i * (len(keep) - 1) / (K - 1)) for i in range(K)})
        keep = [keep[i] for i in idx]
    keep[0] = dict(keep[0], line=first5(st["body"]))
    st["shots"] = keep
    # strips need their line to be a real sentence start: they already are (taken from shot lines)
# fresh use count
use = collections.Counter(sh["image"] for st in list(S) + list(E.values()) for sh in st["shots"] if sh.get("image"))
# every non-film chapter keeps a real video; >=2 distinct pictures; cap 6
def fix(st):
    if st.get("stat") == "FILM": return
    here = {o["image"] for o in st["shots"]}
    if not any(o["image"] in VID for o in st["shots"]):
        a = pick(here, want_video=True)
        if a:
            sh = st["shots"][len(st["shots"]) // 2]; use[sh["image"]] -= 1; use[a] += 1
            sh["image"], sh["credit"] = a, credit(a); sh.pop("textimg", None); sh["start"] = (use[a] * 7) % 20
    if len({o["image"] for o in st["shots"]}) < 2:
        sents = re.split(r"(?<=[.?!])\s+", st["body"]); a = pick({o["image"] for o in st["shots"]})
        if a and len(sents) > 3:
            st["shots"].append({"image": a, "credit": credit(a), "line": first5(sents[len(sents) // 2])}); use[a] += 1
            st["shots"].sort(key=lambda o: st["body"].find(o["line"]))
for st in S: fix(st)
for st in E.values(): fix(st)
allc = [st for st in list(S) + list(E.values())]
for u, nuse in list(use.items()):
    if nuse <= 6: continue
    for st in allc:
        if st.get("stat") == "FILM": continue
        for sh in st["shots"]:
            if sh.get("image") == u and use[u] > 6:
                here = {o["image"] for o in st["shots"]}
                a = pick(here, want_video=(u in VID)) or pick(here)
                if not a: continue
                use[u] -= 1; use[a] += 1; sh["image"], sh["credit"] = a, credit(a)
                for k in ("start", "textimg"): sh.pop(k, None)
                if a in VID: sh["start"] = (use[a] * 7) % 20

# ---------- order ----------
new = [S[0], E[1], E[3], S[1], E[2], S[2], S[3], E[4], S[4], S[5], S[6], E[7], S[7], S[8], S[9], S[10], E[5], S[11], E[6], E[12], E[8], E[9], E[10], E[11]]
for st in new:
    if st.get("stat") == "FILM": continue
    ln = [sh["line"] for sh in st["shots"]]; assert len(set(ln)) == len(ln), st["headline"]
    assert len({sh["image"] for sh in st["shots"]}) >= 2, st["headline"]
    assert st["body"].startswith(st["shots"][0]["line"]), (st["headline"], st["shots"][0]["line"])
    for sh in st["shots"]: assert sh["line"] in st["body"], (st["headline"], sh["line"])
    for sp in st.get("strips", []): assert sp["line"] in st["body"], (st["headline"], "strip", sp["line"])
d["stories"] = new
words = sum(len(s["body"].split()) for s in new)
f = d["feature"]; f["active"] = True; f["made"] = "25 Dec 2026"
f["facts_as_of"] = ("25 Dec 2026 (Hyderabad plant inaugurated 14 Dec 2026, sales from January 2027; China's paused curbs run to 10 Jan 2027; 23 Dec 2026 reports that China is weighing broader rare earth curbs "
                    "in retaliation for the US MATCH Act - not decided)")
f["status"] = "built from the EN master english/features/1_rare_earth_magnets.json via common/special_adapt.py (same research, same media, own language) + 11 Kannada-only chapters (map, what rare earths are, 23 Dec China-curbs development, how a magnet is made, other countries, Karnataka, our arithmetic, both sides, myth vs fact, what to watch, recap)"
json.dump(d, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("stories", len(new), "words", words, "shots", sum(len(s["shots"]) for s in new), "max reuse", max(use.values()), "distinct", len(use))
