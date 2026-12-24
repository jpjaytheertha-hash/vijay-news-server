"""Post-import step for ವಿಶೇಷ 4 (Thu 24 Dec 2026): Banking Corporate Governance Reforms Bill 2026 (49% foreign limit in public sector banks).
4_psb_banking_bill.json is first imported by tr_6_psb.py from the EN master english/features/6_psb_banking_bill.json (same research, same pictures, own language).
Adds 11 Kannada-only explainer chapters (map of questions, foreign-limit analogy, why a bank needs capital, world comparison, how a Bill becomes law, Karnataka banking history,
our own arithmetic, both sides, myth vs fact, what to watch, 5-point recap), converts the master's full-screen graphic shots to bottom strips (Kannada renderer has no cards),
thins the one-shot-per-sentence plan, caps every picture at 6 uses and keeps a real official video in every non-film chapter.
Facts used (all as in the master, re-checked 24 Dec 2026 where marked):
 - Master (English Special, 24 Dec 2026): Bill listed for introduction, amends 1955 SBI Act + 1970/1980 Acquisition Acts, 20% -> up to 49% foreign ceiling, govt >= 51%, RBI approval >= 5%, foreign votes 10%,
   board changes, PSB data (Finance Ministry): profit Rs 1.98 lakh cr 2025-26, H1 Rs 1,09,540 cr, GNPA 1.69%, business Rs 301.6 lakh cr, 1,60,501 branches of which 1,00,686 rural/semi-urban (PIB 2024), DICGC Rs 5 lakh since 4 Feb 2020.
 - Deccan Herald 21 Dec 2026: Bill not yet introduced then; agreement at the Lok Sabha Business Advisory Committee to refer it to the Standing Committee on Finance (government did not confirm formally).
 - Karnataka banking history (public record, Wikipedia 'Banking in Karnataka'): Canara Bank 1906 Mangaluru (HQ Bengaluru), Corporation Bank 1906 Udupi, Syndicate Bank 1925 Udupi, Vijaya Bank 1931 Mangaluru (merged into Bank of Baroda 1 Apr 2019),
   State Bank of Mysore 1913 (SBI associate 1960); 2020 mergers Syndicate -> Canara, Corporation -> Union Bank (in the master's 1 Apr 2020 ten-into-four merger).
 - Our arithmetic (labelled on air): 1,00,686 / 1,60,501 = 62.7%; 1,98,000 cr / 365 = ~Rs 542 cr a day; 1,98,000 / 3,01,60,000 = 0.66%; 49/20 = 2.45; 27 - 12 = 15.
Idempotent. Run from kannada/features after tr_6_psb.py."""
import json, re, collections
F = "4_psb_banking_bill.json"
d = json.load(open(F, encoding="utf-8"))
if len(d["stories"]) != 12:
    print("already extended:", len(d["stories"])); raise SystemExit
S = d["stories"]
SRC = ("ಹಣಕಾಸು ಸಚಿವಾಲಯ ಮತ್ತು ಪಿಐಬಿ ಪ್ರಕಟಣೆಗಳು; ಲೋಕಸಭೆ ಕಲಾಪ ಪಟ್ಟಿ ಮತ್ತು ವಿಧೇಯಕದ ವರದಿಯಾದ ಅಂಶಗಳು (24 ಡಿಸೆಂಬರ್ 2026); ಲೋಕಸಭಾ ಕಾರ್ಯಸಲಹಾ ಸಮಿತಿ ವರದಿ 21 ಡಿಸೆಂಬರ್ 2026; "
       "ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ ಮತ್ತು ಡಿಐಸಿಜಿಸಿ ಮಾಹಿತಿ; ಕರ್ನಾಟಕದ ಬ್ಯಾಂಕಿಂಗ್ ಇತಿಹಾಸ ಸಾರ್ವಜನಿಕ ದಾಖಲೆ; ಕೆಲವು ಲೆಕ್ಕಗಳು ವಿಎನ್‌ಎನ್‌ನವು, ಹಾಗೆಂದು ಹೇಳಲಾಗಿದೆ.")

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
    st = {"section": "VNN Special", "stat": stat, "sources_checked": SRC, "headline": headline, "headline_spoken": spoken, "tag": tag, "place": place,
          "stat_label": label, "facts": facts, "highlights": facts, "body": body, "sents": sents, "shots": [], "strips": []}
    for i, title, items in (strips or []):
        st["strips"].append({"line": first5(sents[i]), "title": title, "items": items})
    return st

E = {}
E[1] = story("ಈ ವಿಶೇಷದಲ್ಲಿ ಆರು ಪ್ರಶ್ನೆಗಳು", "ಈ ವಿಶೇಷದಲ್ಲಿ ನಾವು ಉತ್ತರಿಸುವ ಪ್ರಶ್ನೆಗಳು.", "ಈ ವಿಡಿಯೋದಲ್ಲಿ", "ನವದೆಹಲಿ", "6", "ಉತ್ತರಿಸುವ ಪ್ರಶ್ನೆಗಳು",
  ["ವಿಧೇಯಕ ಏನು ಬದಲಿಸುತ್ತದೆ", "ವಿರೋಧಿಗಳು ಏನು ಹೇಳುತ್ತಾರೆ", "ನಿಮ್ಮ ಠೇವಣಿಗೆ ಏನು"], [
 "ಈ ವಿಶೇಷದಲ್ಲಿ ನಾವು ಆರು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರ ಹುಡುಕುತ್ತೇವೆ.",
 "ಒಂದು: ವಿಧೇಯಕ ನಿಖರವಾಗಿ ಏನನ್ನು ಬದಲಿಸುತ್ತದೆ, ಮತ್ತು ವಿದೇಶಿ ಹೂಡಿಕೆಯ ಮಿತಿ ಎಂದರೆ ಏನು?",
 "ಎರಡು: ಚೇತರಿಸಿಕೊಂಡಿರುವ ಬ್ಯಾಂಕುಗಳಿಗೆ ಸರ್ಕಾರ ಈಗ ಹೆಚ್ಚು ಬಂಡವಾಳ ಏಕೆ ಬಯಸುತ್ತದೆ?",
 "ಮೂರು: ವಿರೋಧಿಗಳು ಏನು ಹೇಳುತ್ತಾರೆ, ಮತ್ತು ಸರ್ಕಾರದ ಮೂರು ಬೀಗಗಳು ಯಾವುವು?",
 "ನಾಲ್ಕು: ಒಂದು ವಿಧೇಯಕ ಕಾನೂನಾಗುವ ದಾರಿ ಯಾವುದು, ಮತ್ತು ಈಗ ನಾವು ಎಲ್ಲಿದ್ದೇವೆ?",
 "ಐದು: ಕರ್ನಾಟಕದ ಬ್ಯಾಂಕಿಂಗ್ ಇತಿಹಾಸಕ್ಕೆ ಇದರ ಸಂಬಂಧವೇನು?",
 "ಆರು: ನಿಮ್ಮ ಠೇವಣಿ, ಸಾಲ ಮತ್ತು ಶಾಖೆಗೆ ಇದರ ಅರ್ಥವೇನು?",
 "ಕೊನೆಯಲ್ಲಿ ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತೇವೆ.",
 "ಅಧಿಕೃತ ಅಂಕಿಗಳನ್ನು ಅಧಿಕೃತ ಎಂದೂ, ನಮ್ಮದೇ ಲೆಕ್ಕವನ್ನು ನಮ್ಮ ಲೆಕ್ಕ ಎಂದೂ ಹೇಳುತ್ತೇವೆ.",
 "ಇದು ಕೇವಲ ಮಾಹಿತಿ; ಷೇರು ಖರೀದಿ ಅಥವಾ ಮಾರಾಟದ ಸಲಹೆಯಲ್ಲ."])

E[2] = story("ವಿದೇಶಿ ಹೂಡಿಕೆಯ ಮಿತಿ ಎಂದರೇನು?", "ವಿದೇಶಿ ಹೂಡಿಕೆಯ ಮಿತಿ ಎಂದರೇನು? ಒಂದು ಸರಳ ಹೋಲಿಕೆ.", "ವಿವರಣೆ", "ನವದೆಹಲಿ", "20 → 49%", "ವಿದೇಶಿ ಮಿತಿ",
  ["ನೂರು ತುಂಡುಗಳ ರೊಟ್ಟಿ", "ಸರ್ಕಾರಕ್ಕೆ ಕನಿಷ್ಠ ಐವತ್ತೊಂದು", "ನಲವತ್ತೊಂಬತ್ತು ಗರಿಷ್ಠ"], [
 "ವಿದೇಶಿ ಹೂಡಿಕೆಯ ಮಿತಿ ಎಂದರೇನು ಎಂದು ಒಂದು ಹೋಲಿಕೆಯಿಂದ ತಿಳಿಯೋಣ.",
 "ಒಂದು ಬ್ಯಾಂಕನ್ನು ನೂರು ತುಂಡುಗಳ ಒಂದು ದೊಡ್ಡ ರೊಟ್ಟಿ ಎಂದುಕೊಳ್ಳಿ.",
 "ಪ್ರತಿ ತುಂಡನ್ನು ಹೊಂದಿರುವವರು ಬ್ಯಾಂಕಿನ ಒಂದು ಭಾಗದ ಮಾಲೀಕರು.",
 "ಇಂದಿನ ನಿಯಮದಲ್ಲಿ ಎಲ್ಲ ವಿದೇಶಿ ಹೂಡಿಕೆದಾರರು ಸೇರಿ ಇಪ್ಪತ್ತು ತುಂಡುಗಳಿಗಿಂತ ಹೆಚ್ಚು ಹೊಂದುವಂತಿಲ್ಲ.",
 "ವಿಧೇಯಕ ಕಾನೂನಾದರೆ ಕೇಂದ್ರ ಸರ್ಕಾರ ಆ ಮಿತಿಯನ್ನು ನಲವತ್ತೊಂಬತ್ತು ತುಂಡುಗಳವರೆಗೆ ಏರಿಸಬಹುದು.",
 "ಆದರೆ ಕನಿಷ್ಠ ಐವತ್ತೊಂದು ತುಂಡುಗಳು ತನ್ನ ಕೈಯಲ್ಲೇ ಇರುತ್ತವೆ ಎಂದು ಸರ್ಕಾರ ಹೇಳುತ್ತದೆ.",
 "ಅಂದರೆ ನೂರರಲ್ಲಿ ಐವತ್ತೊಂದು ಇರುವವರೆಗೆ ಬ್ಯಾಂಕಿನ ಮಾಲೀಕತ್ವ ಸರ್ಕಾರಕ್ಕೇ ಇರುತ್ತದೆ.",
 "ನಲವತ್ತೊಂಬತ್ತು ಎಂಬುದು ಗರಿಷ್ಠ ಮಿತಿ, ಕಡ್ಡಾಯ ಸಂಖ್ಯೆಯಲ್ಲ.",
 "ವಿದೇಶಿ ಹೂಡಿಕೆದಾರರು ಅಷ್ಟು ಪಾಲನ್ನು ಖರೀದಿಸಲೇಬೇಕು ಎಂದೇನೂ ಇಲ್ಲ.",
 "ಅವರು ಎಷ್ಟು ಖರೀದಿಸುತ್ತಾರೆ ಎಂಬುದು ಷೇರು ಮಾರುಕಟ್ಟೆಯ ಬೆಲೆ ಮತ್ತು ಅವರ ಆಸಕ್ತಿಯನ್ನು ಅವಲಂಬಿಸಿದೆ.",
 "ಮತದಾನ ಹಕ್ಕು ಬೇರೆ ವಿಷಯ: ವಿದೇಶಿಯರ ಮತ ಹತ್ತು ಪ್ರತಿಶತಕ್ಕೆ ಸೀಮಿತವಾಗಿ ಉಳಿಯುವ ನಿರೀಕ್ಷೆ ಇದೆ."],
 strips=[(3, "ವಿದೇಶಿ ಹೂಡಿಕೆ ಮಿತಿ", [["20%", "ಇಂದು", "white"], ["49%", "ಗರಿಷ್ಠ ಪ್ರಸ್ತಾವ", "gold"]]),
         (5, "ಸರ್ಕಾರ ಉಳಿಸಿಕೊಳ್ಳುವ ಪಾಲು", [["51%", "ಕನಿಷ್ಠ", "gold"]]),
         (10, "ವಿದೇಶಿ ಮತದಾನ ಹಕ್ಕು", [["10%", "ಮಿತಿ ಉಳಿಯುವ ನಿರೀಕ್ಷೆ", "gold"]])])

E[3] = story("ಬ್ಯಾಂಕಿಗೆ ಬಂಡವಾಳ ಏಕೆ ಬೇಕು?", "ಬ್ಯಾಂಕಿಗೆ ಬಂಡವಾಳ ಏಕೆ ಬೇಕು? ಒಂದು ಸರಳ ಉದಾಹರಣೆ.", "ವಿವರಣೆ", "ನವದೆಹಲಿ", "10 / 100", "ನಮ್ಮ ಸರಳ ಉದಾಹರಣೆ",
  ["ಠೇವಣಿ ನಿಮ್ಮ ಹಣ", "ಬಂಡವಾಳ ನಷ್ಟಕ್ಕೆ ಕವಚ", "ಮೂರು ದಾರಿ"], [
 "ಬ್ಯಾಂಕಿಗೆ ಬಂಡವಾಳ ಏಕೆ ಬೇಕು ಎಂದು ಒಂದು ಸರಳ ಉದಾಹರಣೆಯಿಂದ ನೋಡೋಣ.",
 "ನೀವು ಬ್ಯಾಂಕಿನಲ್ಲಿ ಇಡುವ ಹಣ ಬ್ಯಾಂಕಿನದಲ್ಲ, ಅದು ನಿಮಗೆ ವಾಪಸ್ ಕೊಡಬೇಕಾದ ಹಣ.",
 "ಬ್ಯಾಂಕ್ ಆ ಹಣವನ್ನು ಬೇರೆಯವರಿಗೆ ಸಾಲ ಕೊಡುತ್ತದೆ, ಅದರ ಬಡ್ಡಿಯೇ ಬ್ಯಾಂಕಿನ ಆದಾಯ.",
 "ಕೆಲವು ಸಾಲಗಳು ವಾಪಸ್ ಬರುವುದಿಲ್ಲ, ಅದು ಯಾವಾಗಲೂ ಸಾಧ್ಯ.",
 "ಅಂತಹ ನಷ್ಟವನ್ನು ಭರಿಸಲು ಬ್ಯಾಂಕ್ ತನ್ನದೇ ಹಣವನ್ನು ಇಟ್ಟುಕೊಳ್ಳಬೇಕು, ಅದೇ ಬಂಡವಾಳ.",
 "ಉದಾಹರಣೆಗೆ, ನೂರು ರೂಪಾಯಿ ಸಾಲ ಕೊಟ್ಟ ಬ್ಯಾಂಕಿನ ಬಳಿ ಹತ್ತು ರೂಪಾಯಿ ತನ್ನದೇ ಇದ್ದರೆ, ಹತ್ತು ರೂಪಾಯಿ ನಷ್ಟ ಬಂದರೂ ನಿಮ್ಮ ಠೇವಣಿಗೆ ತೊಂದರೆ ಆಗುವುದಿಲ್ಲ.",
 "ಇದು ನಮ್ಮ ಸರಳ ಉದಾಹರಣೆ, ಅಧಿಕೃತ ಅನುಪಾತವಲ್ಲ.",
 "ಬ್ಯಾಂಕ್ ಹೆಚ್ಚು ಸಾಲ ಕೊಡಬೇಕಾದರೆ ಹೆಚ್ಚು ಬಂಡವಾಳ ಬೇಕು.",
 "ಆ ಬಂಡವಾಳ ಮೂರು ದಾರಿಗಳಿಂದ ಬರುತ್ತದೆ: ಬ್ಯಾಂಕ್ ಗಳಿಸುವ ಲಾಭ, ಷೇರುಗಳ ಮಾರಾಟ, ಅಥವಾ ಸರ್ಕಾರದ ಹೂಡಿಕೆ.",
 "ಸರ್ಕಾರ ಹಣ ಹಾಕಿದರೆ ಅದು ತೆರಿಗೆದಾರರ ಹಣ.",
 "ಷೇರು ಮಾರಿದರೆ ಹೊಸ ಹೂಡಿಕೆದಾರರು ಬರುತ್ತಾರೆ, ಅವರಲ್ಲಿ ವಿದೇಶಿಯರೂ ಇರಬಹುದು.",
 "ವಿದೇಶಿ ಮಿತಿ ಏರಿದರೆ ಷೇರು ಮಾರಾಟದ ದಾರಿ ವಿಶಾಲವಾಗುತ್ತದೆ ಎಂಬುದು ಸರ್ಕಾರದ ವಾದ.",
 "ಆದರೆ ಹೆಚ್ಚು ಬಂಡವಾಳ ಬಂದ ಮೇಲೆ ಸಾಲ ಯಾರಿಗೆ ಹೋಗುತ್ತದೆ ಎಂಬುದೇ ವಿಮರ್ಶಕರ ಪ್ರಶ್ನೆ."],
 strips=[(5, "ನಮ್ಮ ಸರಳ ಉದಾಹರಣೆ", [["₹100", "ಸಾಲ", "white"], ["₹10", "ಬ್ಯಾಂಕಿನ ಸ್ವಂತ ಬಂಡವಾಳ", "gold"]])])

E[4] = story("ವಿಧೇಯಕ ಕಾನೂನಾಗುವ ದಾರಿ", "ವಿಧೇಯಕ ಕಾನೂನಾಗುವ ದಾರಿ ಹೇಗಿದೆ?", "ವಿವರಣೆ", "ನವದೆಹಲಿ", "5 ಹಂತ", "ಕಾನೂನಿನ ದಾರಿ",
  ["ಮಂಡನೆ", "ಸಮಿತಿ", "ಎರಡು ಸದನ ಮತ್ತು ರಾಷ್ಟ್ರಪತಿ"], [
 "ಒಂದು ವಿಧೇಯಕ ಕಾನೂನಾಗುವ ದಾರಿ ಹೇಗಿದೆ ಎಂದು ತಿಳಿಯೋಣ.",
 "ಮೊದಲು ಸಚಿವರು ಅದನ್ನು ಲೋಕಸಭೆ ಅಥವಾ ರಾಜ್ಯಸಭೆಯಲ್ಲಿ ಮಂಡಿಸುತ್ತಾರೆ.",
 "ನಂತರ ಅದನ್ನು ಸಂಸದೀಯ ಸ್ಥಾಯಿ ಸಮಿತಿಗೆ ಕಳುಹಿಸಬಹುದು, ಅಲ್ಲಿ ಎಲ್ಲ ಪಕ್ಷಗಳ ಸದಸ್ಯರು ತಜ್ಞರನ್ನು ಕರೆಸಿ ವಿಷಯವನ್ನು ಪರಿಶೀಲಿಸುತ್ತಾರೆ.",
 "ಸಮಿತಿ ವರದಿ ಕೊಟ್ಟ ಮೇಲೆ ಸದನದಲ್ಲಿ ಚರ್ಚೆ ಮತ್ತು ಮತದಾನ ನಡೆಯುತ್ತದೆ.",
 "ಇದೇ ಪ್ರಕ್ರಿಯೆ ಇನ್ನೊಂದು ಸದನದಲ್ಲೂ ನಡೆಯುತ್ತದೆ.",
 "ಎರಡೂ ಸದನಗಳು ಒಪ್ಪಿದ ಮೇಲೆ ರಾಷ್ಟ್ರಪತಿ ಒಪ್ಪಿಗೆ ನೀಡುತ್ತಾರೆ, ಆಗ ಅದು ಕಾನೂನು.",
 "ಸರ್ಕಾರ ಹೇಳಿದಂತೆ ಈ ವಿಧೇಯಕ ಮೊದಲು ಸಮಿತಿಗೆ ಹೋಗಲಿದೆ.",
 "ಅಂದರೆ ಇದು ಈಗಲೇ ಮತಕ್ಕೆ ಬರುವುದಿಲ್ಲ.",
 "ಸಮಿತಿ ತನ್ನ ವರದಿಯನ್ನು ಯಾವಾಗ ಕೊಡುತ್ತದೆ ಎಂಬುದು ಈಗ ಗೊತ್ತಿಲ್ಲ.",
 "ಸಮಿತಿ ಸಲಹೆ ನೀಡಿದರೂ ಸರ್ಕಾರ ಅದನ್ನು ಒಪ್ಪಲೇಬೇಕು ಎಂದಿಲ್ಲ, ಆದರೆ ಅದು ಚರ್ಚೆಗೆ ಮಹತ್ವದ ಆಧಾರ ಆಗುತ್ತದೆ."],
 strips=[(1, "ಕಾನೂನಿನ ದಾರಿ", [["1", "ಮಂಡನೆ", "gold"], ["2", "ಸಮಿತಿ", "white"], ["3", "ಲೋಕಸಭೆ", "white"], ["4", "ರಾಜ್ಯಸಭೆ", "white"], ["5", "ರಾಷ್ಟ್ರಪತಿ", "white"]])])

E[5] = story("ಬ್ಯಾಂಕಿಂಗ್‌ನ ತೊಟ್ಟಿಲು: ಕರಾವಳಿ ಕರ್ನಾಟಕ", "ಬ್ಯಾಂಕಿಂಗ್‌ನ ತೊಟ್ಟಿಲು: ಕರಾವಳಿ ಕರ್ನಾಟಕ ಮತ್ತು ಈ ವಿಧೇಯಕ.", "ಕರ್ನಾಟಕ", "ಮಂಗಳೂರು, ಉಡುಪಿ, ಬೆಂಗಳೂರು", "ಕರ್ನಾಟಕಕ್ಕೆ ಏನು?", "ಕರ್ನಾಟಕದ ನಂಟು",
  ["ಕೆನರಾ ಬ್ಯಾಂಕ್ 1906", "ಸಿಂಡಿಕೇಟ್ ಬ್ಯಾಂಕ್ 1925", "ಹಳ್ಳಿ ಶಾಖೆಗಳ ಪ್ರಶ್ನೆ"], [
 "ಈ ಕಥೆಗೆ ಕರ್ನಾಟಕದ ನಂಟು ಗಾಢವಾಗಿದೆ.",
 "ಕರಾವಳಿ ಕರ್ನಾಟಕವನ್ನು ಭಾರತೀಯ ಬ್ಯಾಂಕಿಂಗ್‌ನ ತೊಟ್ಟಿಲು ಎಂದು ಕರೆಯುತ್ತಾರೆ.",
 "ಕೆನರಾ ಬ್ಯಾಂಕ್ ಮಂಗಳೂರಿನಲ್ಲಿ ಸಾವಿರದ ಒಂಬೈನೂರ ಆರರಲ್ಲಿ ಹುಟ್ಟಿತು, ಇಂದು ಅದರ ಪ್ರಧಾನ ಕಚೇರಿ ಬೆಂಗಳೂರಿನಲ್ಲಿದೆ.",
 "ಸಿಂಡಿಕೇಟ್ ಬ್ಯಾಂಕ್ ಉಡುಪಿಯಲ್ಲಿ ಸಾವಿರದ ಒಂಬೈನೂರ ಇಪ್ಪತ್ತೈದರಲ್ಲಿ ಆರಂಭವಾಯಿತು.",
 "ಕಾರ್ಪೊರೇಷನ್ ಬ್ಯಾಂಕ್ ಉಡುಪಿಯಲ್ಲಿ ಮತ್ತು ವಿಜಯಾ ಬ್ಯಾಂಕ್ ಮಂಗಳೂರಿನಲ್ಲಿ ಹುಟ್ಟಿದವು.",
 "ಕೆನರಾ ಮತ್ತು ಸಿಂಡಿಕೇಟ್ ಬ್ಯಾಂಕುಗಳು ಒಂಬೈನೂರ ಅರವತ್ತೊಂಬತ್ತರ ರಾಷ್ಟ್ರೀಕರಣದಲ್ಲಿ ಸರ್ಕಾರಿ ಬ್ಯಾಂಕುಗಳಾದವು.",
 "ಕಾರ್ಪೊರೇಷನ್ ಮತ್ತು ವಿಜಯಾ ಬ್ಯಾಂಕುಗಳು ಎಂಬತ್ತರಲ್ಲಿ ರಾಷ್ಟ್ರೀಕೃತವಾದವು.",
 "ನಂತರದ ವಿಲೀನಗಳಲ್ಲಿ ವಿಜಯಾ ಬ್ಯಾಂಕ್ ಬ್ಯಾಂಕ್ ಆಫ್ ಬರೋಡಾ ಜೊತೆ ಸೇರಿತು.",
 "ಸಿಂಡಿಕೇಟ್ ಬ್ಯಾಂಕ್ ಕೆನರಾ ಬ್ಯಾಂಕಿನೊಳಗೆ, ಕಾರ್ಪೊರೇಷನ್ ಬ್ಯಾಂಕ್ ಯೂನಿಯನ್ ಬ್ಯಾಂಕಿನೊಳಗೆ ಸೇರಿದವು.",
 "ಹಾಗಾಗಿ ಸರ್ಕಾರಿ ಬ್ಯಾಂಕುಗಳ ಭವಿಷ್ಯದ ಚರ್ಚೆ ಕರಾವಳಿ ಕರ್ನಾಟಕದ ಜನರಿಗೆ ವೈಯಕ್ತಿಕ ಸಂಗತಿ.",
 "ಕರ್ನಾಟಕದ ರೈತರು, ಸಣ್ಣ ವ್ಯಾಪಾರಿಗಳು ಮತ್ತು ಸ್ವಸಹಾಯ ಗುಂಪುಗಳು ಸರ್ಕಾರಿ ಬ್ಯಾಂಕುಗಳ ಹಳ್ಳಿ ಶಾಖೆಗಳನ್ನು ನೆಚ್ಚಿಕೊಂಡಿವೆ.",
 "ಹಳ್ಳಿಯ ಶಾಖೆ ಮತ್ತು ಹೊಲದ ಸಾಲ ಉಳಿಯುತ್ತವೆಯೇ ಎಂಬುದೇ ಇಲ್ಲಿ ಕರ್ನಾಟಕದ ಪ್ರಶ್ನೆ.",
 "ಈ ವಿಧೇಯಕದಲ್ಲಿ ಕರ್ನಾಟಕಕ್ಕೆಂದೇ ಪ್ರತ್ಯೇಕ ಅಂಶವಿಲ್ಲ; ಪರಿಣಾಮ ಇತರ ರಾಜ್ಯಗಳಂತೆಯೇ ಇರುತ್ತದೆ."],
 strips=[(2, "ಕರ್ನಾಟಕದಲ್ಲಿ ಹುಟ್ಟಿದ ಬ್ಯಾಂಕುಗಳು", [["1906", "ಕೆನರಾ, ಮಂಗಳೂರು", "gold"], ["1906", "ಕಾರ್ಪೊರೇಷನ್, ಉಡುಪಿ", "white"], ["1925", "ಸಿಂಡಿಕೇಟ್, ಉಡುಪಿ", "white"], ["1931", "ವಿಜಯಾ, ಮಂಗಳೂರು", "white"]])])

E[6] = story("ಅಂಕಿಗಳ ಹಿಂದಿನ ಸರಳ ಲೆಕ್ಕ", "ಅಂಕಿಗಳ ಹಿಂದಿನ ಸರಳ ಲೆಕ್ಕ. ಇದು ವಿಎನ್‌ಎನ್ ಲೆಕ್ಕ.", "ನಮ್ಮ ಲೆಕ್ಕ", "ನವದೆಹಲಿ", "63%", "ಗ್ರಾಮೀಣ ಮತ್ತು ಅರೆ ನಗರ ಶಾಖೆಗಳು • ನಮ್ಮ ಲೆಕ್ಕ",
  ["ನೂರರಲ್ಲಿ ಅರವತ್ತಮೂರು ಶಾಖೆ ನಗರದ ಹೊರಗೆ", "ದಿನಕ್ಕೆ ಐನೂರ ನಲವತ್ತು ಕೋಟಿ ಲಾಭ", "ಹದಿನೈದು ಬ್ಯಾಂಕ್ ಕಡಿಮೆ"], [
 "ಈಗ ಕೆಲವು ಅಂಕಿಗಳನ್ನು ನಮ್ಮದೇ ಸರಳ ಲೆಕ್ಕದಲ್ಲಿ ನೋಡೋಣ; ಇವು ವಿಎನ್‌ಎನ್ ಲೆಕ್ಕ, ಅಧಿಕೃತ ಅಂಕಿಗಳಲ್ಲ.",
 "ಒಂದು ಲಕ್ಷದ ಅರವತ್ತು ಸಾವಿರದ ಐನೂರ ಒಂದು ಶಾಖೆಗಳಲ್ಲಿ ಒಂದು ಲಕ್ಷದ ಆರುನೂರ ಎಂಬತ್ತಾರು ಗ್ರಾಮೀಣ ಅಥವಾ ಅರೆ ನಗರ ಪ್ರದೇಶಗಳಲ್ಲಿವೆ.",
 "ಅಂದರೆ ಪ್ರತಿ ನೂರು ಶಾಖೆಗಳಲ್ಲಿ ಸುಮಾರು ಅರವತ್ತಮೂರು ಶಾಖೆಗಳು ದೊಡ್ಡ ನಗರಗಳ ಹೊರಗಿವೆ.",
 "ಕೆಟ್ಟ ಸಾಲ ಹದಿನಾಲ್ಕೂವರೆ ಪ್ರತಿಶತಕ್ಕಿಂತ ಹೆಚ್ಚಿನಿಂದ ಒಂದು ಪಾಯಿಂಟ್ ಆರು ಒಂಬತ್ತಕ್ಕೆ ಇಳಿದಿದೆ, ಅಂದರೆ ಹನ್ನೆರಡು ಪಾಯಿಂಟ್‌ಗಿಂತ ಹೆಚ್ಚು ಕುಸಿತ.",
 "ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೈದು-ಇಪ್ಪತ್ತಾರರ ಒಂದು ಲಕ್ಷದ ತೊಂಬತ್ತೆಂಟು ಸಾವಿರ ಕೋಟಿ ರೂಪಾಯಿ ಲಾಭವನ್ನು ಮುನ್ನೂರ ಅರವತ್ತೈದು ದಿನಗಳಿಂದ ಭಾಗಿಸಿದರೆ, ದಿನಕ್ಕೆ ಸುಮಾರು ಐನೂರ ನಲವತ್ತು ಕೋಟಿ ರೂಪಾಯಿ.",
 "ಅದನ್ನು ಸುಮಾರು ಮುನ್ನೂರು ಲಕ್ಷ ಕೋಟಿ ರೂಪಾಯಿಯ ವ್ಯವಹಾರಕ್ಕೆ ಹೋಲಿಸಿದರೆ, ನೂರು ರೂಪಾಯಿ ವ್ಯವಹಾರಕ್ಕೆ ಸುಮಾರು ಅರವತ್ತಾರು ಪೈಸೆ ಲಾಭ; ಇದು ಸ್ಥೂಲ ಲೆಕ್ಕ.",
 "ಅಂದರೆ ಬ್ಯಾಂಕಿಂಗ್ ದೊಡ್ಡ ವ್ಯವಹಾರ, ಆದರೆ ಪ್ರತಿ ರೂಪಾಯಿಯ ಮೇಲಿನ ಲಾಭ ತೆಳ್ಳಗಿದೆ, ಆದ್ದರಿಂದ ಬಂಡವಾಳ ಮತ್ತು ವಿಶ್ವಾಸ ಅಷ್ಟು ಮುಖ್ಯ.",
 "ವಿದೇಶಿ ಮಿತಿ ಇಪ್ಪತ್ತರಿಂದ ನಲವತ್ತೊಂಬತ್ತಕ್ಕೆ ಏರಿದರೆ ಅದು ಇಂದಿನ ಮಿತಿಯ ಎರಡೂವರೆ ಪಟ್ಟಿಗೆ ಹತ್ತಿರ.",
 "ಇಪ್ಪತ್ತೇಳು ಬ್ಯಾಂಕುಗಳು ಹನ್ನೆರಡಾದವು, ಅಂದರೆ ಹದಿನೈದು ಬ್ಯಾಂಕುಗಳು ಕಡಿಮೆಯಾದವು.",
 "ಈ ಲೆಕ್ಕಗಳು ಚಿತ್ರವನ್ನು ಸರಳಗೊಳಿಸಲು ಮಾತ್ರ; ಅಧಿಕೃತ ಅಂಕಿಗಳು ಹಣಕಾಸು ಸಚಿವಾಲಯದ ಪ್ರಕಟಣೆಗಳಲ್ಲಿವೆ."],
 strips=[(2, "ನಗರದ ಹೊರಗಿನ ಶಾಖೆಗಳು • ನಮ್ಮ ಲೆಕ್ಕ", [["63%", "1,00,686 / 1,60,501", "gold"]]),
         (3, "ಕೆಟ್ಟ ಸಾಲ", [["14.6%", "ಮಾರ್ಚ್ 2018", "white"], ["1.69%", "ಸೆಪ್ಟೆಂಬರ್ 2026", "gold"]]),
         (4, "ದಿನದ ಲಾಭ • ನಮ್ಮ ಲೆಕ್ಕ", [["₹540 ಕೋಟಿ", "ಸರಾಸರಿ, ದಿನಕ್ಕೆ", "gold"]])])

E[7] = story("ಎರಡೂ ಕಡೆಯ ವಾದ ಒಟ್ಟಿಗೆ", "ಎರಡೂ ಕಡೆಯ ವಾದ ಒಟ್ಟಿಗೆ.", "ಸಮತೋಲನ", "ನವದೆಹಲಿ", "2", "ವಾದಗಳು",
  ["ಸರ್ಕಾರದ ವಾದ", "ವಿರೋಧಿಗಳ ವಾದ", "ಎಲ್ಲರೂ ಒಪ್ಪುವ ಅಂಶ"], [
 "ಈಗ ಎರಡೂ ಕಡೆಯ ವಾದವನ್ನು ಒಟ್ಟಿಗೆ ನೋಡೋಣ.",
 "ಸರ್ಕಾರ ಹೇಳುತ್ತದೆ: ಬ್ಯಾಂಕುಗಳು ಈಗ ಬಲಿಷ್ಠವಾಗಿವೆ, ದೊಡ್ಡ ಕನಸುಗಳಿಗೆ ಅವುಗಳಿಗೆ ಹೆಚ್ಚು ಬಂಡವಾಳ ಮತ್ತು ಉತ್ತಮ ಮಂಡಳಿ ಬೇಕು.",
 "ವಿದೇಶಿ ಹಣ ಬಂದರೂ ಮಾಲೀಕತ್ವ, ನಿಯಂತ್ರಣ ಮತ್ತು ಮತದಾನ ಸರ್ಕಾರದ ಕೈಯಲ್ಲೇ ಇರುತ್ತದೆ ಎನ್ನುತ್ತದೆ.",
 "ವಿರೋಧಿಗಳು ಹೇಳುತ್ತಾರೆ: ಇಂದಿನ ಭರವಸೆಯನ್ನು ನಾಳೆಯ ತಿದ್ದುಪಡಿಯಿಂದ ಬದಲಿಸಬಹುದು.",
 "ಲಾಭದ ಒತ್ತಡ ಹೆಚ್ಚಾಗಿ ಹಳ್ಳಿಯ ಶಾಖೆಗಳಿಗೆ ಹೊಡೆತ ಬೀಳಬಹುದು ಎಂದೂ ಅವರು ಹೇಳುತ್ತಾರೆ.",
 "ನೌಕರರು ಮಂಡಳಿಯಲ್ಲಿ ತಮ್ಮ ಪ್ರತಿನಿಧಿ ಸ್ಥಾನ ಕಳೆದುಕೊಳ್ಳುವುದನ್ನು ಪ್ರಶ್ನಿಸುತ್ತಾರೆ.",
 "ಇಲ್ಲಿ ಎರಡೂ ಕಡೆಯವರು ಒಪ್ಪುವ ಒಂದು ಅಂಶವಿದೆ: ಬ್ಯಾಂಕುಗಳಿಗೆ ಬಂಡವಾಳ ಬೇಕು.",
 "ಭಿನ್ನಾಭಿಪ್ರಾಯ ಇರುವುದು ಆ ಬಂಡವಾಳ ಎಲ್ಲಿಂದ ಬರಬೇಕು, ಮತ್ತು ಅದರ ಜೊತೆ ಯಾವ ಕಾವಲು ಬೇಕು ಎಂಬುದರಲ್ಲಿ.",
 "ಇದಕ್ಕಾಗಿಯೇ ಸಂಸದೀಯ ಸ್ಥಾಯಿ ಸಮಿತಿಯಲ್ಲಿ ವಿವರವಾದ ಚರ್ಚೆ ನಡೆಯುತ್ತದೆ.",
 "ತೀರ್ಮಾನವನ್ನು ನಾವು ಹೇಳುವುದಿಲ್ಲ; ಎರಡೂ ವಾದಗಳನ್ನು ನೋಡಿ ನೀವೇ ನಿರ್ಧರಿಸಿ."])

E[8] = story("ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳು", "ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸೋಣ.", "ಸತ್ಯ ಪರಿಶೀಲನೆ", "ನವದೆಹಲಿ", "3", "ಮಾತುಗಳು, ಸತ್ಯಗಳು",
  ["ಬ್ಯಾಂಕ್ ವಿದೇಶಿಯರಿಗೆ ಮಾರಾಟವೇ", "ನಾಳೆಯಿಂದ ಬದಲಾವಣೆಯೇ", "ಠೇವಣಿ ಅಸುರಕ್ಷಿತವೇ"], [
 "ಈ ವಿಧೇಯಕದ ಬಗ್ಗೆ ಹರಡುತ್ತಿರುವ ಮೂರು ಮಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸೋಣ.",
 "ಮೊದಲ ಮಾತು: ನಿಮ್ಮ ಬ್ಯಾಂಕನ್ನು ವಿದೇಶಿಯರಿಗೆ ಮಾರಲಾಗುತ್ತಿದೆ.",
 "ಸತ್ಯ: ವಿಧೇಯಕದ ಪ್ರಕಾರ ವಿದೇಶಿ ಪಾಲು ಗರಿಷ್ಠ ನಲವತ್ತೊಂಬತ್ತು ಪ್ರತಿಶತ, ಸರ್ಕಾರದ ಪಾಲು ಕನಿಷ್ಠ ಐವತ್ತೊಂದು ಎಂದು ಸರ್ಕಾರ ಹೇಳುತ್ತದೆ.",
 "ವಿಮರ್ಶಕರ ಪ್ರಶ್ನೆ ಮುಂದಿನ ತಿದ್ದುಪಡಿಯ ಬಗ್ಗೆ; ಆ ವಾದ ಬೇರೆ, ಇಂದಿನ ವಿಧೇಯಕದ ಪಠ್ಯ ಬೇರೆ.",
 "ಎರಡನೇ ಮಾತು: ನಾಳೆಯಿಂದಲೇ ನಿಮ್ಮ ಖಾತೆ ಮತ್ತು ಶಾಖೆ ಬದಲಾಗುತ್ತವೆ.",
 "ಸತ್ಯ: ಇದು ಇನ್ನೂ ವಿಧೇಯಕ ಮಾತ್ರ, ಸಮಿತಿ ಮತ್ತು ಎರಡೂ ಸದನಗಳನ್ನು ದಾಟಿಲ್ಲ.",
 "ಮೂರನೇ ಮಾತು: ವಿದೇಶಿ ಪಾಲು ಬಂದರೆ ನಿಮ್ಮ ಠೇವಣಿ ಅಸುರಕ್ಷಿತ.",
 "ಸತ್ಯ: ಠೇವಣಿ ವಿಮೆ ಪ್ರತಿ ಠೇವಣಿದಾರರಿಗೆ ಪ್ರತಿ ಬ್ಯಾಂಕಿನಲ್ಲಿ ಐದು ಲಕ್ಷ ರೂಪಾಯಿವರೆಗೆ ಇದೆ, ಮತ್ತು ರಿಸರ್ವ್ ಬ್ಯಾಂಕಿನ ನಿಯಂತ್ರಣ ಮುಂದುವರಿಯುತ್ತದೆ.",
 "ಒಂದು ಎಚ್ಚರಿಕೆ: ವಿಧೇಯಕದ ವಿವರಗಳು ವರದಿಯಾದ ಅಂಶಗಳ ಆಧಾರದಲ್ಲಿವೆ; ಸಮಿತಿಯ ಹಂತದಲ್ಲಿ ಬದಲಾವಣೆ ಆಗಬಹುದು."],
 strips=[(7, "ನಿಮ್ಮ ಠೇವಣಿ ವಿಮೆ", [["₹5 ಲಕ್ಷ", "ಪ್ರತಿ ಠೇವಣಿದಾರ, ಪ್ರತಿ ಬ್ಯಾಂಕ್", "gold"]])])

E[9] = story("ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು", "ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು?", "ಮುಂದೇನು", "ನವದೆಹಲಿ", "5", "ಗಮನಿಸಬೇಕಾದ ವಿಷಯಗಳು",
  ["ಸಮಿತಿಯ ವರದಿ", "ವಿಧೇಯಕದ ಪಠ್ಯದ ಬದಲಾವಣೆ", "ಅಧಿಸೂಚಿತ ಮಿತಿ"], [
 "ಈ ಕಥೆ ಇನ್ನೂ ಮುಗಿದಿಲ್ಲ, ಹಾಗಾಗಿ ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು ಎಂದು ನೋಡೋಣ.",
 "ಒಂದು: ಸ್ಥಾಯಿ ಸಮಿತಿ ಯಾರನ್ನು ಕರೆಸುತ್ತದೆ, ಮತ್ತು ಅದರ ವರದಿ ಯಾವಾಗ ಬರುತ್ತದೆ.",
 "ಎರಡು: ವಿಧೇಯಕದ ಪಠ್ಯದಲ್ಲಿ ಬದಲಾವಣೆಗಳಾಗುತ್ತವೆಯೇ, ವಿಶೇಷವಾಗಿ ಮಂಡಳಿಯ ನೌಕರರ ಸ್ಥಾನಗಳ ಬಗ್ಗೆ.",
 "ಮೂರು: ಕಾನೂನಾದರೆ ಕೇಂದ್ರ ವಿದೇಶಿ ಮಿತಿಯನ್ನು ನಿಜವಾಗಿ ಎಷ್ಟಕ್ಕೆ ನಿಗದಿ ಮಾಡುತ್ತದೆ.",
 "ನಾಲ್ಕು: ಬ್ಯಾಂಕುಗಳು ಹೊಸ ಬಂಡವಾಳ ಸಂಗ್ರಹಿಸಿದಾಗ ಗ್ರಾಮೀಣ ಸಾಲ ಮತ್ತು ಶಾಖೆಗಳಿಗೆ ಏನಾಗುತ್ತದೆ.",
 "ಐದು: ಬ್ಯಾಂಕ್ ಷೇರು ಬೆಲೆಗಳಲ್ಲಿ ಏನಾದರೂ ಬದಲಾವಣೆ ಆಗುತ್ತದೆಯೇ; ಇದು ಮಾಹಿತಿ ಮಾತ್ರ, ಸಲಹೆಯಲ್ಲ.",
 "ಸಂಸತ್ತಿನ ದಾಖಲೆಗಳು ಮತ್ತು ಹಣಕಾಸು ಸಚಿವಾಲಯದ ಪ್ರಕಟಣೆಗಳೇ ಇದಕ್ಕೆ ಅಧಿಕೃತ ಮೂಲ."])

E[10] = story("ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ", "ಕೊನೆಯಲ್ಲಿ ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ.", "ಸಾರಾಂಶ", "ನವದೆಹಲಿ", "5", "ಅಂಶಗಳು",
  ["ಇಪ್ಪತ್ತರಿಂದ ನಲವತ್ತೊಂಬತ್ತು", "ಸರ್ಕಾರದ ಪಾಲು ಕನಿಷ್ಠ ಐವತ್ತೊಂದು", "ಠೇವಣಿ ಐದು ಲಕ್ಷ ವಿಮೆಯಲ್ಲಿ"], [
 "ಕೊನೆಯಲ್ಲಿ ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ.",
 "ಒಂದು: ವಿಧೇಯಕ ಸರ್ಕಾರಿ ಬ್ಯಾಂಕುಗಳಲ್ಲಿ ವಿದೇಶಿ ಹೂಡಿಕೆಯ ಮಿತಿಯನ್ನು ಇಪ್ಪತ್ತರಿಂದ ನಲವತ್ತೊಂಬತ್ತು ಪ್ರತಿಶತದವರೆಗೆ ಏರಿಸಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ.",
 "ಎರಡು: ಸರ್ಕಾರ ಕನಿಷ್ಠ ಐವತ್ತೊಂದು ಪ್ರತಿಶತ ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ, ವಿದೇಶಿ ಮತ ಹತ್ತು ಪ್ರತಿಶತಕ್ಕೆ ಸೀಮಿತ, ಐದು ಪ್ರತಿಶತಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ಪಾಲಿಗೆ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ ಒಪ್ಪಿಗೆ ಬೇಕು.",
 "ಮೂರು: ಮಂಡಳಿಗಳು ಚಿಕ್ಕದಾಗುತ್ತವೆ, ಮಹಿಳಾ ಸ್ವತಂತ್ರ ನಿರ್ದೇಶಕಿ ಕಡ್ಡಾಯ, ನೌಕರರ ನಿರ್ದೇಶಕ ಸ್ಥಾನಗಳು ಹೋಗುತ್ತವೆ.",
 "ನಾಲ್ಕು: ವಿರೋಧಿಗಳು ಖಾಸಗೀಕರಣ ಮತ್ತು ಗ್ರಾಮೀಣ ಶಾಖೆಗಳ ಭಯ ವ್ಯಕ್ತಪಡಿಸಿದ್ದಾರೆ, ವಿಧೇಯಕ ಸ್ಥಾಯಿ ಸಮಿತಿಗೆ ಹೋಗಲಿದೆ.",
 "ಐದು: ನಿಮ್ಮ ಠೇವಣಿ ಐದು ಲಕ್ಷ ರೂಪಾಯಿವರೆಗೆ ವಿಮೆಯಲ್ಲಿದೆ, ಮತ್ತು ಇದು ಇನ್ನೂ ಕಾನೂನಲ್ಲ.",
 "ಒಂದು ಸಂಖ್ಯೆ, ಆದರೆ ಅದರ ಹಿಂದೆ ಐವತ್ತೇಳು ವರ್ಷಗಳ ಕಥೆ."])

E[11] = story("ಜಗತ್ತಿನ ಬ್ಯಾಂಕುಗಳ ಮುಂದೆ ನಮ್ಮ ಬ್ಯಾಂಕುಗಳು", "ಜಗತ್ತಿನ ಬ್ಯಾಂಕುಗಳ ಮುಂದೆ ನಮ್ಮ ಬ್ಯಾಂಕುಗಳು ಎಲ್ಲಿವೆ?", "ಹೋಲಿಕೆ", "ಮುಂಬೈ", "43", "ಜಗತ್ತಿನಲ್ಲಿ ಎಸ್‌ಬಿಐ ಸ್ಥಾನ",
  ["ಹನ್ನೆರಡು ಬ್ಯಾಂಕ್, ಅರ್ಧಕ್ಕಿಂತ ಹೆಚ್ಚು ಆಸ್ತಿ", "ಖಾಸಗಿ ಬ್ಯಾಂಕ್ ಮಿತಿ ಎಪ್ಪತ್ನಾಲ್ಕು", "ಗಿಫ್ಟ್ ಸಿಟಿಯ ಆಹ್ವಾನ"], [
 "ಈಗ ನಮ್ಮ ಬ್ಯಾಂಕುಗಳನ್ನು ಜಗತ್ತಿನ ಬ್ಯಾಂಕುಗಳ ಮುಂದೆ ಇಟ್ಟು ನೋಡೋಣ.",
 "ಭಾರತದ ಹನ್ನೆರಡು ಸರ್ಕಾರಿ ಬ್ಯಾಂಕುಗಳು ದೇಶದ ಬ್ಯಾಂಕಿಂಗ್ ಆಸ್ತಿಯ ಅರ್ಧಕ್ಕಿಂತ ಹೆಚ್ಚನ್ನು ಹೊಂದಿವೆ.",
 "ಆದರೆ ಜಗತ್ತಿನ ಮೊದಲ ನೂರು ಬ್ಯಾಂಕುಗಳಲ್ಲಿ ಇರುವುದು ಸ್ಟೇಟ್ ಬ್ಯಾಂಕ್ ಒಂದೇ, ಅದೂ ನಲವತ್ಮೂರನೇ ಸ್ಥಾನದಲ್ಲಿ.",
 "ಅಂದರೆ ದೇಶದಲ್ಲಿ ದೊಡ್ಡವರಾದರೂ ಜಗತ್ತಿನ ಮಟ್ಟದಲ್ಲಿ ನಮ್ಮ ಬ್ಯಾಂಕುಗಳು ಇನ್ನೂ ಚಿಕ್ಕವು ಎಂಬುದು ಸರ್ಕಾರದ ವಾದ.",
 "ಖಾಸಗಿ ಬ್ಯಾಂಕುಗಳಲ್ಲಿ ವಿದೇಶಿ ಹೂಡಿಕೆಯ ಮಿತಿ ಈಗಾಗಲೇ ಎಪ್ಪತ್ನಾಲ್ಕು ಪ್ರತಿಶತ.",
 "ಸರ್ಕಾರಿ ಬ್ಯಾಂಕುಗಳಲ್ಲಿ ಅದು ಇಪ್ಪತ್ತು ಪ್ರತಿಶತ, ಅಂದರೆ ಇಬ್ಬರ ನಡುವೆ ದೊಡ್ಡ ಅಂತರವಿದೆ.",
 "ವಿದೇಶಿ ಹೂಡಿಕೆದಾರರು ಷೇರು ಮಾರುಕಟ್ಟೆಯ ಮೂಲಕ ಈಗಾಗಲೇ ಸ್ಟೇಟ್ ಬ್ಯಾಂಕ್, ಬ್ಯಾಂಕ್ ಆಫ್ ಬರೋಡಾ ಮತ್ತು ಪಂಜಾಬ್ ನ್ಯಾಷನಲ್ ಬ್ಯಾಂಕಿನ ಒಂದು ತುಣುಕನ್ನು ಹೊಂದಿದ್ದಾರೆ.",
 "ಹಣಕಾಸು ಸಚಿವೆ ಟೊರೊಂಟೊದಲ್ಲಿ, ಇನ್ನಷ್ಟು ವಿದೇಶಿ ಬ್ಯಾಂಕುಗಳು ಗಿಫ್ಟ್ ಸಿಟಿಗೆ ಬರಬಹುದು ಎಂದು ಆಹ್ವಾನ ನೀಡಿದರು.",
 "ಗಿಫ್ಟ್ ಸಿಟಿ ಎಂದರೆ ಗುಜರಾತಿನ ಅಂತರರಾಷ್ಟ್ರೀಯ ಹಣಕಾಸು ಕೇಂದ್ರ.",
 "ಈ ಎಲ್ಲ ಹೋಲಿಕೆಗಳ ನಿಜವಾದ ಪ್ರಶ್ನೆ ಒಂದೇ: ಗಾತ್ರ ಬೆಳೆದರೂ ಸಾರ್ವಜನಿಕ ಉದ್ದೇಶ ಉಳಿಯುತ್ತದೆಯೇ?",
 "ಅದಕ್ಕೆ ಉತ್ತರ ಸ್ಥಾಯಿ ಸಮಿತಿಯ ಚರ್ಚೆ ಮತ್ತು ನಂತರದ ನಿಯಮಗಳಲ್ಲಿ ಸಿಗಲಿದೆ."],
 strips=[(2, "ಜಗತ್ತಿನ ಬ್ಯಾಂಕುಗಳಲ್ಲಿ ಎಸ್‌ಬಿಐ", [["43", "ಆಸ್ತಿಯಲ್ಲಿ ಜಗತ್ತಿನ ಸ್ಥಾನ", "gold"]]),
         (4, "ವಿದೇಶಿ ಹೂಡಿಕೆ ಮಿತಿ", [["74%", "ಖಾಸಗಿ ಬ್ಯಾಂಕ್", "white"], ["20%", "ಸರ್ಕಾರಿ ಬ್ಯಾಂಕ್", "gold"]])])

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
new = [S[0], E[1], E[2], S[1], S[2], E[5], S[3], S[4], E[6], S[5], E[11], E[3], S[6], S[7], S[8], S[9], E[7], E[4], S[10], E[8], E[9], S[11], E[10]]
for st in new:
    if st.get("stat") == "FILM": continue
    ln = [sh["line"] for sh in st["shots"]]; assert len(set(ln)) == len(ln), st["headline"]
    assert len({sh["image"] for sh in st["shots"]}) >= 2, st["headline"]
    assert st["body"].startswith(st["shots"][0]["line"]), (st["headline"], st["shots"][0]["line"])
    for sh in st["shots"]: assert sh["line"] in st["body"], (st["headline"], sh["line"])
    for sp in st.get("strips", []): assert sp["line"] in st["body"], (st["headline"], "strip", sp["line"])
d["stories"] = new
words = sum(len(s["body"].split()) for s in new)
f = d["feature"]; f["active"] = True; f["made"] = "24 Dec 2026"
f["facts_as_of"] = ("24 Dec 2026 (Banking Corporate Governance Reforms Bill 2026 listed for introduction in the Lok Sabha 24 Dec; government said it will go to a standing committee; "
                    "provisions as reported from the Bill; PSB data H1 2026-27 of 18 Nov 2026; Karnataka bank history from public records)")
f["status"] = "built from the EN master english/features/6_psb_banking_bill.json via common/special_adapt.py (same research, same media, own language) + 11 Kannada-only explainer chapters (map, foreign-limit analogy, capital, world comparison, how a Bill becomes law, Karnataka banking history, our arithmetic, both sides, myth vs fact, what to watch, recap)"
json.dump(d, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("stories", len(new), "words", words, "shots", sum(len(s["shots"]) for s in new), "max reuse", max(use.values()), "distinct", len(use))
