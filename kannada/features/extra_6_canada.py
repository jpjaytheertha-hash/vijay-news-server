"""Post-import step for ವಿಶೇಷ 6 (Sat 26 Dec 2026): India-Canada - from rupture to reset (CEPA concluded in Ottawa 12 Dec 2026).
6_india_canada.json is first imported by tr_14_canada.py from the EN master english/features/14_india_canada.json (same research, same pictures, own language).
Adds 12 Kannada-only explainer chapters (map of questions, what a CEPA is, uranium/energy arithmetic, students, Canada's reasons, India's reasons, security, Karnataka/you,
both sides, myth vs fact, what next, 5-point recap), converts the master's graphic shots to bottom strips, thins the one-shot-per-sentence plan, caps every picture at 6 uses.
Facts re-checked 26 Dec 2026: Joint Statement on conclusion of CEPA negotiations (Global Affairs Canada / Commerce Ministry, 12 Dec 2026): 8 chapters, seven rounds,
 negotiations began 2 Mar 2026, C$70 bn / Rs 4.65 lakh crore by 2030, signing to be worked towards in 2027, sensitivities (agriculture and dairy for India, supply management for Canada),
 signatories Maninder Sidhu and Piyush Goyal; Canadian PMO release 12 Dec 2026: >95% of trade, ~1.5 bn people added, >27 commercial agreements up to C$10 bn, Joint Security Task Force,
 GSOIA, Defence Cooperation Arrangement, CMAA, MRA, Nuclear Cooperation Working Group, ISA framework tabled, Renewable Energy and Storage Summit 2027, Year of Culture 2027 (80 years),
 Raisina Canada May 2027, India = Canada's 7th largest goods+services partner (2025), Cameco C$2.6 bn / ~22 million lb 2027-2035.
 One-source items worded as reported (economist's lentil point; analysts' view on Canada's US-tariff motive; Sikh groups' criticism).
 Our arithmetic (labelled on air): 2.6 bn / 22 million lb = ~C$118 per lb.
Idempotent. Run from kannada/features after tr_14_canada.py."""
import json, re, collections
F = "6_india_canada.json"
d = json.load(open(F, encoding="utf-8"))
if len(d["stories"]) != 11:
    print("already extended:", len(d["stories"])); raise SystemExit
S = d["stories"]
SRC = ("ಕೆನಡಾ ಗ್ಲೋಬಲ್ ಅಫೇರ್ಸ್ ಮತ್ತು ಭಾರತದ ವಾಣಿಜ್ಯ ಸಚಿವಾಲಯದ ಜಂಟಿ ಹೇಳಿಕೆ (12 ಡಿಸೆಂಬರ್ 2026); ಕೆನಡಾ ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯದ ಪ್ರಕಟಣೆ (12 ಡಿಸೆಂಬರ್ 2026); "
       "ಭಾರತದ ವಿದೇಶಾಂಗ ವ್ಯವಹಾರಗಳ ಸಚಿವಾಲಯದ ಮಾಹಿತಿ; ಕೆಲವು ಲೆಕ್ಕಗಳು ವಿಎನ್‌ಎನ್ ಸ್ವಂತ ಲೆಕ್ಕ, ಅದನ್ನು ಹೇಳಲಾಗಿದೆ.")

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
  ["ಬಿರುಕು ಹೇಗೆ ಮರಳಿತು", "ಸೆಪಾ ಎಂದರೇನು", "ನಿಮಗೇನು"], [
 "ಈ ವಿಶೇಷದಲ್ಲಿ ನಾವು ಆರು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರ ಹುಡುಕುತ್ತೇವೆ.",
 "ಒಂದು: ಎರಡು ವರ್ಷಗಳ ಹಿಂದೆ ಮುರಿದುಬಿದ್ದ ಸಂಬಂಧ ಇಷ್ಟು ಬೇಗ ಹೇಗೆ ಮರಳಿತು?",
 "ಎರಡು: ಸೆಪಾ ಎಂದರೇನು, ಮತ್ತು ಒಟ್ಟಾವದಲ್ಲಿ ಯಾವುದು ನಿರ್ಧಾರವಾಯಿತು?",
 "ಮೂರು: ಕೆನಡಾ ಮತ್ತು ಭಾರತ, ಇಬ್ಬರಿಗೂ ಈ ಒಪ್ಪಂದ ಏಕೆ ಬೇಕು?",
 "ನಾಲ್ಕು: ವಿದ್ಯಾರ್ಥಿಗಳು, ಯುರೇನಿಯಂ ಮತ್ತು ಭದ್ರತೆ ಇದರಲ್ಲಿ ಎಲ್ಲಿ ಬರುತ್ತವೆ?",
 "ಐದು: ಕರ್ನಾಟಕಕ್ಕೆ ಮತ್ತು ನಿಮಗೆ ಇದರ ಅರ್ಥವೇನು?",
 "ಆರು: ಟೀಕಾಕಾರರು ಏನು ಹೇಳುತ್ತಾರೆ, ಮತ್ತು ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು?"])

E[2] = story("ಸೆಪಾ ಎಂದರೇನು? ಒಂದು ಸರಳ ಹೋಲಿಕೆ", "ಸೆಪಾ ಎಂದರೇನು? ಒಂದು ಸರಳ ಹೋಲಿಕೆ.", "ವಿವರಣೆ", "ನವದೆಹಲಿ", "8", "ಒಪ್ಪಂದದ ಅಧ್ಯಾಯಗಳು",
  ["ಸರಕು, ಸೇವೆ, ಹೂಡಿಕೆ", "ಎಂಟು ಅಧ್ಯಾಯ", "ಸಹಿ ಇನ್ನೂ ಆಗಿಲ್ಲ"], [
 "ಸೆಪಾ ಎಂದರೆ ಸಮಗ್ರ ಆರ್ಥಿಕ ಪಾಲುದಾರಿಕೆ ಒಪ್ಪಂದ, ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಕಾಂಪ್ರಿಹೆನ್ಸಿವ್ ಎಕನಾಮಿಕ್ ಪಾರ್ಟ್‌ನರ್‌ಶಿಪ್ ಅಗ್ರಿಮೆಂಟ್.",
 "ಸರಳವಾಗಿ ಹೇಳಬೇಕೆಂದರೆ, ಎರಡು ಊರುಗಳ ನಡುವಿನ ರಸ್ತೆಯಲ್ಲಿ ಹಲವು ಸುಂಕದ ಗೇಟುಗಳಿವೆ ಎಂದುಕೊಳ್ಳಿ.",
 "ಸಾಮಾನ್ಯ ವ್ಯಾಪಾರ ಒಪ್ಪಂದ ಸರಕುಗಳ ಗೇಟುಗಳನ್ನು ತೆರೆಯುತ್ತದೆ.",
 "ಆದರೆ ಸೆಪಾ ಸೇವೆಗಳು, ಕೆಲಸಗಾರರ ಸಂಚಾರ, ಡಿಜಿಟಲ್ ವ್ಯಾಪಾರ ಮತ್ತು ಹೂಡಿಕೆಯ ಗೇಟುಗಳನ್ನೂ ಮುಟ್ಟುತ್ತದೆ.",
 "ಜಂಟಿ ಹೇಳಿಕೆಯಲ್ಲಿ ಒಪ್ಪಂದದ ಎಂಟು ಅಧ್ಯಾಯಗಳ ಹೆಸರಿದೆ.",
 "ಸರಕು, ತಾಂತ್ರಿಕ ಅಡೆತಡೆಗಳು, ಆಹಾರ ಮತ್ತು ಸಸ್ಯ ಆರೋಗ್ಯದ ನಿಯಮಗಳು, ಹಾಗೂ ಸೇವೆಗಳು.",
 "ಜೊತೆಗೆ ವ್ಯಕ್ತಿಗಳ ತಾತ್ಕಾಲಿಕ ಸಂಚಾರ, ಡಿಜಿಟಲ್ ವ್ಯಾಪಾರ, ಹೂಡಿಕೆ ಉತ್ತೇಜನ, ಮತ್ತು ಆರ್ಥಿಕ-ತಾಂತ್ರಿಕ ಸಹಕಾರ.",
 "ಇದಕ್ಕೆ ಸಹಿ ಹಾಕಲಿರುವವರು ಕೆನಡಾದ ವ್ಯಾಪಾರ ಸಚಿವ ಮನಿಂದರ್ ಸಿಧು ಮತ್ತು ಭಾರತದ ವಾಣಿಜ್ಯ ಸಚಿವ ಪಿಯೂಷ್ ಗೋಯಲ್.",
 "ಇಂತಹ ಒಪ್ಪಂದಗಳು ಸಾಮಾನ್ಯವಾಗಿ ಸಹಿ ಬಿದ್ದ ಮೇಲೆ ಎರಡೂ ದೇಶಗಳ ಅಗತ್ಯ ಅನುಮೋದನೆ ಪಡೆದ ನಂತರವೇ ಜಾರಿಗೆ ಬರುತ್ತವೆ.",
 "ಒಂದು ಮುಖ್ಯ ವಿಷಯ: ಮಾತುಕತೆ ಮುಗಿದಿದೆ, ಆದರೆ ಒಪ್ಪಂದಕ್ಕೆ ಇನ್ನೂ ಸಹಿ ಬಿದ್ದಿಲ್ಲ, ಅದು ಜಾರಿಗೂ ಬಂದಿಲ್ಲ."],
 strips=[(4, "ಸೆಪಾದ ಅಧ್ಯಾಯಗಳು", [["8", "ಒಪ್ಪಂದದ ಅಧ್ಯಾಯಗಳು • ಜಂಟಿ ಹೇಳಿಕೆ", "gold"]])])

E[3] = story("ಕೆನಡಾಕ್ಕೆ ಭಾರತ ಏಕೆ ಬೇಕು?", "ಕೆನಡಾಕ್ಕೆ ಭಾರತ ಏಕೆ ಬೇಕು?", "ವಿಶ್ಲೇಷಣೆ", "ಒಟ್ಟಾವ", "150 ಕೋಟಿ", "ಕೆನಡಾದ ವ್ಯಾಪಾರ ಜಾಲಕ್ಕೆ ಸೇರುವ ಜನ",
  ["ಸುಮಾರು ನೂರೈವತ್ತು ಕೋಟಿ ಜನ", "ಏಳನೇ ದೊಡ್ಡ ಪಾಲುದಾರ", "ಒಂದೇ ದೇಶದ ಮೇಲೆ ಅವಲಂಬನೆ"], [
 "ಈಗ ಒಂದು ಮುಖ್ಯ ಪ್ರಶ್ನೆ: ಕೆನಡಾ ಈ ಒಪ್ಪಂದವನ್ನು ಏಕೆ ಬಯಸಿತು?",
 "ಅದರ ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯದ ಹೇಳಿಕೆಯ ಪ್ರಕಾರ, ಈ ಒಪ್ಪಂದ ಕೆನಡಾದ ವ್ಯಾಪಾರ ಜಾಲಕ್ಕೆ ಸುಮಾರು ನೂರೈವತ್ತು ಕೋಟಿ ಜನರನ್ನು ಸೇರಿಸುತ್ತದೆ.",
 "ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೈದರಲ್ಲಿ ಭಾರತ ಕೆನಡಾದ ಏಳನೇ ಅತಿದೊಡ್ಡ ಸರಕು ಮತ್ತು ಸೇವಾ ವ್ಯಾಪಾರ ಪಾಲುದಾರನಾಗಿತ್ತು.",
 "ಅಮೆರಿಕದ ಸುಂಕಗಳಿಂದ ಕೆನಡಾಕ್ಕೆ ಹೊಡೆತ ಬಿದ್ದಿದೆ; ಹಾಗಾಗಿ ಇದು ಒಂದೇ ದೇಶದ ಮೇಲಿನ ಅವಲಂಬನೆ ಕಡಿಮೆ ಮಾಡುವ ಹೆಜ್ಜೆ ಎಂದು ವಿಶ್ಲೇಷಕರು ಓದುತ್ತಾರೆ.",
 "ಕೆನಡಾ ತನ್ನ ಬೇಳೆಕಾಳು, ಪೊಟ್ಯಾಶ್, ಕಾಗದ, ಖನಿಜ ಮತ್ತು ಈಗ ಯುರೇನಿಯಂಗೆ ಹೊಸ ಖರೀದಿದಾರರನ್ನು ಹುಡುಕುತ್ತಿದೆ.",
 "ಇನ್ನೊಂದು ಲೆಕ್ಕ: ಭಾರತೀಯ ವಿದ್ಯಾರ್ಥಿಗಳ ಶುಲ್ಕ ಮತ್ತು ಖರ್ಚೇ ಕೆನಡಾದ ಅತಿದೊಡ್ಡ ಸೇವಾ ಮಾರಾಟ, ಸುಮಾರು ಹದಿನೈದು ಶತಕೋಟಿ ಕೆನಡಾ ಡಾಲರ್.",
 "ಭಾರತದಲ್ಲಿ ನೂರು ಶತಕೋಟಿ ಕೆನಡಾ ಡಾಲರ್‌ಗಿಂತ ಹೆಚ್ಚು ಹೂಡಿರುವ ತನ್ನ ಪಿಂಚಣಿ ನಿಧಿಗಳು ಮತ್ತು ಹೂಡಿಕೆದಾರರ ಹಿತವನ್ನೂ ಕೆನಡಾ ನೋಡುತ್ತದೆ.",
 "ಸೆಪಾ ಮಾತುಕತೆ ಅಧಿಕೃತವಾಗಿ ಆರಂಭವಾದದ್ದು ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತಾರರ ಮಾರ್ಚ್ ಎರಡರಂದು, ಮುಗಿದದ್ದು ಡಿಸೆಂಬರ್ ಹನ್ನೆರಡರಂದು.",
 "ಹೀಗೆ ಕೆನಡಾಕ್ಕೆ ಇದು ಭಾವನೆಯ ವಿಷಯಕ್ಕಿಂತ ಲೆಕ್ಕದ ವಿಷಯ."],
 strips=[(1, "ಕೆನಡಾದ ವ್ಯಾಪಾರ ಜಾಲಕ್ಕೆ ಸೇರುವ ಜನ", [["150 ಕೋಟಿ", "ಸುಮಾರು 1.5 ಶತಕೋಟಿ • ಕೆನಡಾ ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ", "gold"]])])

E[4] = story("ಭಾರತದ ಲೆಕ್ಕ ಏನು?", "ಭಾರತದ ಲೆಕ್ಕ ಏನು?", "ವಿಶ್ಲೇಷಣೆ", "ನವದೆಹಲಿ", "4", "ಭಾರತಕ್ಕೆ ಲಾಭದ ಕ್ಷೇತ್ರಗಳು",
  ["ಹೆಚ್ಚು ಉದ್ಯೋಗದ ಕ್ಷೇತ್ರಗಳು", "ಇಂಧನ ಮತ್ತು ಖನಿಜ", "ರೈತರ ರಕ್ಷಣೆ"], [
 "ಭಾರತದ ಕಡೆಯಿಂದ ನೋಡಿದರೆ ಲೆಕ್ಕ ನಾಲ್ಕು ಭಾಗಗಳದು.",
 "ಒಂದು: ಜವಳಿ, ಚರ್ಮ, ಪಾದರಕ್ಷೆ, ರತ್ನ ಮತ್ತು ಆಭರಣದಂತಹ ಹೆಚ್ಚು ಉದ್ಯೋಗ ನೀಡುವ ಕ್ಷೇತ್ರಗಳಿಗೆ ಕೆನಡಾದ ಮಾರುಕಟ್ಟೆಯಲ್ಲಿ ಉತ್ತಮ ಪ್ರವೇಶ.",
 "ಎರಡು: ಅಣು ಇಂಧನಕ್ಕೆ ಯುರೇನಿಯಂ ಮತ್ತು ಶುದ್ಧ ಇಂಧನಕ್ಕೆ ಬೇಕಾದ ಖನಿಜಗಳ ಸ್ಥಿರ ಪೂರೈಕೆ.",
 "ಮೂರು: ಭಾರತೀಯ ವಿದ್ಯಾರ್ಥಿಗಳು, ನುರಿತ ಕೆಲಸಗಾರರು ಮತ್ತು ಸೇವಾ ಕಂಪನಿಗಳಿಗೆ ವಲಸೆ ಹಾಗೂ ಸಂಚಾರದ ಚೌಕಟ್ಟು.",
 "ನಾಲ್ಕು: ಹಲವು ದೇಶಗಳೊಂದಿಗೆ ವ್ಯಾಪಾರ ಒಪ್ಪಂದ ಮಾಡಿಕೊಳ್ಳುವ ಭಾರತದ ಹಾದಿಯಲ್ಲಿ ಇದು ಇನ್ನೊಂದು ಹೆಜ್ಜೆ.",
 "ಈ ಗುರಿ ಸಾಧಿಸಿದರೆ, ಎರಡು ಸಾವಿರದ ಮೂವತ್ತರ ವೇಳೆಗೆ ಎರಡು ಬದಿಯ ವ್ಯಾಪಾರ ನಾಲ್ಕು ಪಾಯಿಂಟ್ ಆರು ಐದು ಲಕ್ಷ ಕೋಟಿ ರೂಪಾಯಿ ತಲುಪುತ್ತದೆ, ಅಂದರೆ ಇಂದಿನ ಮಟ್ಟದ ಇಮ್ಮಡಿಗಿಂತ ಹೆಚ್ಚು.",
 "ಇದರ ಬದಲಿಗೆ ಭಾರತ ತನ್ನ ಕೃಷಿ ಮತ್ತು ಹೈನುಗಾರಿಕೆಯನ್ನು ಸೂಕ್ಷ್ಮ ವಲಯವಾಗಿ ರಕ್ಷಿಸಿದೆ; ಕೆನಡಾ ತನ್ನ ಸರಬರಾಜು ನಿರ್ವಹಣೆ ವ್ಯವಸ್ಥೆಯನ್ನು ಉಳಿಸಿಕೊಂಡಿದೆ.",
 "ಒಂದು ಟಿಪ್ಪಣಿ: ಯಾವ ಉತ್ಪನ್ನಕ್ಕೆ ಎಷ್ಟು ಸುಂಕ ಕಡಿಮೆ ಎಂಬ ಪೂರ್ಣ ಪಟ್ಟಿ, ಒಪ್ಪಂದದ ಪಠ್ಯ ಪ್ರಕಟವಾದಾಗ ಮಾತ್ರ ಸಿಗುತ್ತದೆ."],
 strips=[(0, "ಎರಡು ಸಾವಿರದ ಮೂವತ್ತರ ವ್ಯಾಪಾರ ಗುರಿ", [["4.65 ಲಕ್ಷ ಕೋಟಿ ₹", "ಕೆ$70 ಶತಕೋಟಿ • ಜಂಟಿ ಹೇಳಿಕೆ", "gold"]])])

E[5] = story("ಭದ್ರತೆ: ಸಂಬಂಧದ ಮುಳ್ಳು, ಹೊಸ ವ್ಯವಸ್ಥೆಗಳು", "ಭದ್ರತೆ. ಸಂಬಂಧದ ಮುಳ್ಳು ಮತ್ತು ಹೊಸ ವ್ಯವಸ್ಥೆಗಳು.", "ವಿಶ್ಲೇಷಣೆ", "ಒಟ್ಟಾವ", "5", "ಹೊಸ ಭದ್ರತಾ ವ್ಯವಸ್ಥೆಗಳು",
  ["ಜಂಟಿ ಭದ್ರತಾ ಕಾರ್ಯಪಡೆ", "ರಕ್ಷಣಾ ಸಹಕಾರ ವ್ಯವಸ್ಥೆ", "ಭಾರತದ ನಿಲುವು ಬದಲಾಗಿಲ್ಲ"], [
 "ವ್ಯಾಪಾರದಷ್ಟೇ ಮುಖ್ಯ ಭಾಗ ಭದ್ರತೆ, ಏಕೆಂದರೆ ಬಿರುಕು ಆರಂಭವಾದದ್ದೇ ಅಲ್ಲಿಂದ.",
 "ಕೆನಡಾ ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯದ ಪಟ್ಟಿಯ ಪ್ರಕಾರ ಈ ಭೇಟಿಯಲ್ಲಿ ಐದು ಭದ್ರತಾ ವ್ಯವಸ್ಥೆಗಳು ಮೂಡಿವೆ.",
 "ಮೊದಲನೆಯದು, ಸಂಘಟಿತ ಅಪರಾಧ, ಮಾದಕ ವಸ್ತು ಮತ್ತು ಸೈಬರ್ ಬೆದರಿಕೆಗಳ ವಿರುದ್ಧ ಜಂಟಿ ಭದ್ರತಾ ಕಾರ್ಯಪಡೆ.",
 "ಎರಡನೆಯದು, ರಹಸ್ಯ ಮಾಹಿತಿಯನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಹಂಚಿಕೊಳ್ಳುವ ಸಾಮಾನ್ಯ ಭದ್ರತಾ ಮಾಹಿತಿ ಒಪ್ಪಂದ.",
 "ಮೂರನೆಯದು ರಕ್ಷಣಾ ಸಹಕಾರ ವ್ಯವಸ್ಥೆ; ನಾಲ್ಕನೆಯದು ಕಸ್ಟಮ್ಸ್ ಪರಸ್ಪರ ನೆರವಿನ ಒಪ್ಪಂದ; ಐದನೆಯದು ವಿಶ್ವಾಸಾರ್ಹ ವ್ಯಾಪಾರಿಗಳ ಪರಸ್ಪರ ಮಾನ್ಯತೆ.",
 "ಇವು ಗಡಿ ವಂಚನೆ ಮತ್ತು ಮಾದಕ ವಸ್ತು ಸಾಗಣೆ ತಡೆಯಲು ಎಂದು ವರದಿಗಳು ಹೇಳುತ್ತವೆ.",
 "ಇದೇ ವೇಳೆ ಭಾರತದ ನಿಲುವು ಬದಲಾಗಿಲ್ಲ: ಕೆನಡಾದ ನೆಲದಿಂದ ಭಾರತದ ವಿರುದ್ಧ ನಡೆಯುವ ಉಗ್ರವಾದ ಮತ್ತು ಹಿಂಸೆ ಅದರ ಆತಂಕ.",
 "ಇನ್ನೊಂದು ಕಡೆ, ಕೆನಡಾದ ಕೆಲವು ಸಿಖ್ ಸಂಘಟನೆಗಳು ಮತ್ತು ವಿಶ್ಲೇಷಕರು, ಹಿಂದಿನ ಆರೋಪಗಳ ವಿಷಯದಲ್ಲಿ ಒಟ್ಟಾವ ತನ್ನ ಸಾರ್ವಜನಿಕ ಟೀಕೆ ಮೃದುಗೊಳಿಸಿದೆ ಎನ್ನುತ್ತಾರೆ.",
 "ಈ ವಿವಾದದ ಬಗ್ಗೆ ನಾವು ತೀರ್ಪು ಕೊಡುವುದಿಲ್ಲ; ಎರಡೂ ಕಡೆಯ ಹೇಳಿಕೆಗಳನ್ನು ಇದ್ದಂತೆಯೇ ಹೇಳುತ್ತೇವೆ."])

E[6] = story("ಯುರೇನಿಯಂ ಮತ್ತು ಇಂಧನ: ಲೆಕ್ಕ ಮತ್ತು ಅರ್ಥ", "ಯುರೇನಿಯಂ ಮತ್ತು ಇಂಧನ. ಲೆಕ್ಕ ಮತ್ತು ಅರ್ಥ.", "ವಿವರಣೆ", "ನವದೆಹಲಿ", "118", "ಪೌಂಡ್‌ಗೆ ಸರಾಸರಿ ಕೆ$ (ವಿಎನ್‌ಎನ್ ಅಂದಾಜು)",
  ["ಇಪ್ಪತ್ತೆರಡು ದಶಲಕ್ಷ ಪೌಂಡ್", "2027ರಿಂದ 2035", "ಇಂಧನ ಪಾಲುದಾರಿಕೆ"], [
 "ಯುರೇನಿಯಂ ಎಂದರೆ ಅಣು ವಿದ್ಯುತ್ ಸ್ಥಾವರಗಳ ಇಂಧನ.",
 "ಕೆನಡಾದ ಕ್ಯಾಮೆಕೊ ಕಂಪನಿ ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೇಳರಿಂದ ಮೂವತ್ತೈದರವರೆಗೆ ಸುಮಾರು ಇಪ್ಪತ್ತೆರಡು ದಶಲಕ್ಷ ಪೌಂಡ್ ಪೂರೈಸಲಿದೆ.",
 "ಗುತ್ತಿಗೆಯ ಮೌಲ್ಯ ಎರಡು ಪಾಯಿಂಟ್ ಆರು ಶತಕೋಟಿ ಕೆನಡಾ ಡಾಲರ್.",
 "ಇದು ವಿಎನ್‌ಎನ್ ಅಂದಾಜು ಲೆಕ್ಕ: ಆ ಮೊತ್ತವನ್ನು ಪೌಂಡ್‌ಗಳಿಂದ ಭಾಗಿಸಿದರೆ ಪೌಂಡ್‌ಗೆ ಸುಮಾರು ನೂರಹದಿನೆಂಟು ಕೆನಡಾ ಡಾಲರ್ ಬರುತ್ತದೆ.",
 "ಸಣ್ಣ ಮಾಡ್ಯುಲರ್ ರಿಯಾಕ್ಟರ್ ಎಂದರೆ ಕಾರ್ಖಾನೆಯಲ್ಲೇ ತಯಾರಾಗಿ ಜಾಗಕ್ಕೆ ತರುವ ಸಣ್ಣ ಅಣು ಸ್ಥಾವರಗಳು; ಅವುಗಳಲ್ಲೂ ಜೊತೆಗೂಡಿ ಕೆಲಸ ಮಾಡುವುದಾಗಿ ಪ್ರಧಾನಿ ಮೋದಿ ಹೇಳಿದ್ದರು.",
 "ಕೆನಡಾ ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯದ ಪ್ರಕಾರ ನವೀಕೃತ ಅಣು ಸಹಕಾರ ಕಾರ್ಯಕಾರಿ ಗುಂಪೂ ಈಗ ಕೆಲಸ ಮಾಡಲಿದೆ.",
 "ಕೆನಡಾ ಅಂತರರಾಷ್ಟ್ರೀಯ ಸೌರ ಮೈತ್ರಿಯ ಚೌಕಟ್ಟು ಒಪ್ಪಂದವನ್ನು ತನ್ನ ಸಂಸತ್ತಿನ ಮುಂದೆ ಮಂಡಿಸಿದೆ.",
 "ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೇಳರಲ್ಲಿ ಕೆನಡಾ-ಭಾರತ ನವೀಕರಿಸಬಹುದಾದ ಇಂಧನ ಮತ್ತು ಸಂಗ್ರಹ ಶೃಂಗ ನಡೆಯಲಿದೆ.",
 "ಅಂದರೆ ಯುರೇನಿಯಂ ಕೇವಲ ಒಂದು ಗುತ್ತಿಗೆಯಲ್ಲ, ಹೊಸ ಇಂಧನ ಪಾಲುದಾರಿಕೆಯ ಆರಂಭ."],
 strips=[(1, "ಯುರೇನಿಯಂ ಪೂರೈಕೆ", [["22", "ದಶಲಕ್ಷ ಪೌಂಡ್ • 2027ರಿಂದ 2035", "white"]]),
         (3, "ಪೌಂಡ್‌ಗೆ ಸರಾಸರಿ ಬೆಲೆ (ವಿಎನ್‌ಎನ್ ಅಂದಾಜು)", [["≈118", "ಕೆನಡಾ ಡಾಲರ್", "gold"]])])

E[7] = story("ಕರ್ನಾಟಕಕ್ಕೆ ಮತ್ತು ನಿಮಗೆ ಏನು?", "ಕರ್ನಾಟಕಕ್ಕೆ ಮತ್ತು ನಿಮಗೆ ಏನು?", "ಕರ್ನಾಟಕ", "ಬೆಂಗಳೂರು", "4", "ಕರ್ನಾಟಕದ ಮೇಲಿನ ಪರಿಣಾಮ ನೋಡುವ ಕ್ಷೇತ್ರಗಳು",
  ["ಐಟಿ ಮತ್ತು ಸೇವೆಗಳು", "ವಿದ್ಯಾರ್ಥಿಗಳು", "ಬೇಳೆ ಮತ್ತು ಜವಳಿ"], [
 "ಈಗ ಹೆಚ್ಚು ಜನ ಕೇಳುವ ಪ್ರಶ್ನೆ: ಇದರಿಂದ ಕರ್ನಾಟಕಕ್ಕೆ ಏನು?",
 "ಮೊದಲನೆಯದು ಸೇವೆಗಳು: ಒಪ್ಪಂದದಲ್ಲಿ ಸೇವಾ ವ್ಯಾಪಾರ, ಕೆಲಸಗಾರರ ತಾತ್ಕಾಲಿಕ ಸಂಚಾರ ಮತ್ತು ಡಿಜಿಟಲ್ ವ್ಯಾಪಾರದ ಅಧ್ಯಾಯಗಳಿವೆ.",
 "ಬೆಂಗಳೂರಿನ ಐಟಿ ಮತ್ತು ಸೇವಾ ಕಂಪನಿಗಳು ಆ ಅಧ್ಯಾಯಗಳ ಅಂತಿಮ ಪಠ್ಯವನ್ನು ಹತ್ತಿರದಿಂದ ನೋಡುವುದು ಸಹಜ.",
 "ಎರಡನೆಯದು ವಿದ್ಯಾರ್ಥಿಗಳು: ಕನ್ನಡ ಕುಟುಂಬಗಳ ಮಕ್ಕಳೂ ಕೆನಡಾದ ಕಾಲೇಜುಗಳಲ್ಲಿ ಓದುತ್ತಿದ್ದಾರೆ, ವೀಸಾ ಸುದ್ದಿ ಅವರಿಗೆ ನೇರವಾಗಿ ಸಂಬಂಧಿಸಿದ್ದು.",
 "ಮೂರನೆಯದು ಬೇಳೆ ಮತ್ತು ರೈತರು: ಕೆನಡಾದ ಬೇಳೆಕಾಳು ರಫ್ತಿನಲ್ಲಿ ಮಸೂರ ಮತ್ತು ಒಣ ಬಟಾಣಿ ಪ್ರಮುಖ, ತೊಗರಿ ಅಲ್ಲ.",
 "ಆದರೂ ಕಲಬುರಗಿಯ ತೊಗರಿ ಬೆಳೆಗಾರರು ಬೇಳೆಕಾಳುಗಳ ಬೆಲೆಯ ದಿಕ್ಕನ್ನು ಗಮನಿಸುತ್ತಾರೆ, ಏಕೆಂದರೆ ಬೇಳೆಗಳ ಬೆಲೆಗಳು ಒಂದಕ್ಕೊಂದು ಸಂಬಂಧಿತ.",
 "ಭಾರತ ಎಷ್ಟು ಪ್ರಮಾಣದ ಮಸೂರಕ್ಕೆ ಸುಂಕ ರಹಿತ ಪ್ರವೇಶ ನೀಡುತ್ತದೆ ಎಂಬುದು ಸ್ಪಷ್ಟವಿಲ್ಲ ಎಂದು ಒಬ್ಬ ಆರ್ಥಿಕ ತಜ್ಞರು ಹೇಳಿದ್ದಾರೆ.",
 "ನಾಲ್ಕನೆಯದು ಸಿದ್ಧ ಉಡುಪು ಮತ್ತು ಜವಳಿ: ಕರ್ನಾಟಕದ ಘಟಕಗಳು ಕೆನಡಾದ ಹೊಸ ಅವಕಾಶವನ್ನು ಅಳೆಯಲಿವೆ.",
 "ಕರ್ನಾಟಕದ ಬಗ್ಗೆ ಜಂಟಿ ಹೇಳಿಕೆಯಲ್ಲಿ ಪ್ರತ್ಯೇಕ ಉಲ್ಲೇಖವಿಲ್ಲ; ಈ ಪರಿಣಾಮಗಳು ವಿಎನ್‌ಎನ್ ವಿಶ್ಲೇಷಣೆ.",
 "ಇವೆಲ್ಲ ಒಪ್ಪಂದದ ಪಠ್ಯ ನೋಡಿದ ನಂತರವೇ ಖಚಿತವಾಗುವ ಸಂಗತಿಗಳು."])

E[8] = story("ವಿದ್ಯಾರ್ಥಿಗಳು ಮತ್ತು ಕುಟುಂಬಗಳಿಗೆ ಏನು?", "ವಿದ್ಯಾರ್ಥಿಗಳು ಮತ್ತು ಕುಟುಂಬಗಳಿಗೆ ಏನು?", "ವಿವರಣೆ", "ಟೊರೊಂಟೊ", "3,92,810", "2024ರ ಕೊನೆಗೆ ಕೆನಡಾದಲ್ಲಿದ್ದ ಭಾರತೀಯ ವಿದ್ಯಾರ್ಥಿಗಳು",
  ["ಒಪ್ಪಂದ ಇನ್ನೂ ಸಹಿ ಆಗಿಲ್ಲ", "ಅಧ್ಯಯನ ಪರವಾನಗಿ ಮಿತಿ ಕೆನಡಾದ್ದು", "ಅಧಿಕೃತ ಪುಟಗಳನ್ನೇ ನೋಡಿ"], [
 "ಕೆನಡಾದಲ್ಲಿ ಓದುತ್ತಿರುವ ಅಥವಾ ಓದಲು ಹೋಗಬೇಕೆಂದಿರುವ ಕುಟುಂಬಗಳ ಪ್ರಶ್ನೆ: ವೀಸಾ ಈಗ ಸುಲಭವಾಗುತ್ತದೆಯೇ?",
 "ಮೊದಲು ಸತ್ಯ: ಒಪ್ಪಂದಕ್ಕೆ ಇನ್ನೂ ಸಹಿ ಬಿದ್ದಿಲ್ಲ, ಹಾಗಾಗಿ ಇಂದಿನ ವೀಸಾ ನಿಯಮಗಳು ಬದಲಾಗಿಲ್ಲ.",
 "ಅಧ್ಯಯನ ಪರವಾನಗಿಗಳ ಮೇಲೆ ಕೆನಡಾ ತನ್ನದೇ ಮಿತಿ ಹಾಕಿದೆ; ಅದು ಅಲ್ಲಿನ ಸ್ವಂತ ನೀತಿ.",
 "ವಲಸೆ ಮತ್ತು ಚಲನಶೀಲತೆ ಪಾಲುದಾರಿಕೆ ವ್ಯವಸ್ಥೆ, ವಿದ್ಯಾರ್ಥಿಗಳು ಮತ್ತು ನುರಿತ ಕೆಲಸಗಾರರ ಸಂಚಾರಕ್ಕೆ ಚೌಕಟ್ಟು ನಿರ್ಮಿಸುತ್ತದೆ.",
 "ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೆರಡರಲ್ಲಿ ಹೊಸ ಅಧ್ಯಯನ ಪರವಾನಗಿಗಳ ಸುಮಾರು ನಲವತ್ತೊಂದು ಪ್ರತಿಶತ ಭಾರತೀಯರಿಗೆ ಹೋಗಿತ್ತು; ನಂತರ ಅದು ಹತ್ತಕ್ಕಿಂತ ಕೆಳಗೆ ಇಳಿಯಿತು.",
 "ಅಂದರೆ ಸಂಬಂಧದ ಬಿರುಕು ಮತ್ತು ಕೆನಡಾದ ಸ್ವಂತ ಮಿತಿ, ಎರಡೂ ಆ ಇಳಿಕೆಗೆ ಕಾರಣ.",
 "ವಿದ್ಯಾರ್ಥಿಗಳು ಈಗ ಮಾಡಬೇಕಾದದ್ದು: ಕಾಲೇಜು ಮತ್ತು ಕೆನಡಾ ವಲಸೆ ಇಲಾಖೆಯ ಅಧಿಕೃತ ಪುಟಗಳನ್ನೇ ನೋಡುವುದು, ಏಜೆಂಟರ ಭರವಸೆಗಳನ್ನು ನಂಬದಿರುವುದು.",
 "ಸೇವಾ ವೃತ್ತಿಪರರ ತಾತ್ಕಾಲಿಕ ಸಂಚಾರಕ್ಕೆ ಒಪ್ಪಂದದಲ್ಲಿ ಪ್ರತ್ಯೇಕ ಅಧ್ಯಾಯವಿದೆ, ಆದರೆ ವಿವರಗಳು ಪಠ್ಯ ಪ್ರಕಟವಾದ ಮೇಲೆ ತಿಳಿಯುತ್ತವೆ."],
 strips=[(4, "ಭಾರತದ ಪಾಲು, ಹೊಸ ಅಧ್ಯಯನ ಪರವಾನಗಿ", [["41% → <10%", "2022ರಿಂದ ನಂತರದ ವರ್ಷಗಳು", "gold"]])])

E[9] = story("ಎರಡೂ ಕಡೆಯ ವಾದ ಒಟ್ಟಿಗೆ", "ಎರಡೂ ಕಡೆಯ ವಾದ ಒಟ್ಟಿಗೆ.", "ಸಮತೋಲನ", "ನವದೆಹಲಿ", "2", "ವಾದದ ಎರಡು ಕಡೆ",
  ["ಸರ್ಕಾರಗಳ ವಾದ", "ಟೀಕಾಕಾರರ ವಾದ", "ಪಠ್ಯಕ್ಕಾಗಿ ಕಾಯಬೇಕು"], [
 "ಈಗ ಎರಡೂ ಕಡೆಯ ವಾದಗಳನ್ನು ಒಟ್ಟಿಗೆ ನೋಡೋಣ.",
 "ಸರ್ಕಾರಗಳ ವಾದ: ವ್ಯಾಪಾರ ಇಮ್ಮಡಿಗಿಂತ ಹೆಚ್ಚಾಗುತ್ತದೆ, ಉದ್ಯೋಗ ಸೃಷ್ಟಿಯಾಗುತ್ತದೆ, ಭದ್ರತಾ ಸಹಕಾರ ಗಟ್ಟಿಯಾಗುತ್ತದೆ.",
 "ಕೆನಡಾ ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ, ಇಪ್ಪತ್ತೇಳಕ್ಕೂ ಹೆಚ್ಚು ವಾಣಿಜ್ಯ ಒಪ್ಪಂದಗಳು ಹತ್ತು ಶತಕೋಟಿ ಡಾಲರ್‌ವರೆಗೆ ಮೌಲ್ಯದವು ಎನ್ನುತ್ತದೆ.",
 "ಆರ್ಥಿಕ ತಜ್ಞರ ಒಂದು ಟೀಕೆ: ಮಸೂರದ ಸುಂಕ ರಹಿತ ಪ್ರಮಾಣ ಸ್ಪಷ್ಟವಿಲ್ಲ, ಭಾರತೀಯ ರೈತ ಸಂಘಟನೆಗಳು ಆಕ್ಷೇಪಿಸುವ ಸಾಧ್ಯತೆ ಇದೆ.",
 "ಇನ್ನೊಂದು ಟೀಕೆ ಕೆನಡಾದ ಕೆಲವು ಸಿಖ್ ಗುಂಪುಗಳದು: ವ್ಯಾಪಾರವನ್ನು ತಮ್ಮ ಆತಂಕಗಳ ಮುಂದೆ ಇಡಲಾಗಿದೆ ಎಂದು ಅವರು ಹೇಳುತ್ತಾರೆ.",
 "ಭಾರತದ ನಿಲುವು: ಉಗ್ರವಾದ ಮತ್ತು ಹಿಂಸೆಯ ಬಗ್ಗೆ ಅದರ ಕಾಳಜಿ ಬದಲಾಗಿಲ್ಲ.",
 "ಅಂಕಿಗಳನ್ನು ಗಮನಿಸಿ: ಭಾರತ ವ್ಯಾಪಾರ ಗುರಿಯನ್ನು ಅಮೆರಿಕನ್ ಡಾಲರ್‌ನಲ್ಲಿ, ಕೆನಡಾ ತನ್ನ ಡಾಲರ್‌ನಲ್ಲಿ ಹೇಳುತ್ತದೆ, ಅದಕ್ಕೇ ಐವತ್ತು ಮತ್ತು ಎಪ್ಪತ್ತು ಎಂಬ ಎರಡು ಅಂಕಿಗಳು ಕಾಣುತ್ತವೆ.",
 "ಸರಳ ಸತ್ಯ: ಇದು ಅವಕಾಶವೂ ಹೌದು, ಎಚ್ಚರಿಕೆಯೂ ಹೌದು; ಪಠ್ಯ ಪ್ರಕಟವಾದ ಮೇಲೆ ಲೆಕ್ಕ ಹಾಕಬೇಕು."])

E[10] = story("ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳು", "ಮೂರು ತಪ್ಪು ತಿಳುವಳಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸೋಣ.", "ಸತ್ಯ ಪರಿಶೀಲನೆ", "ನವದೆಹಲಿ", "3", "ಪರಿಶೀಲಿಸಿದ ಮಾತುಗಳು",
  ["ಒಪ್ಪಂದ ಜಾರಿಗೆ ಬಂದಿಲ್ಲ", "ಕೃಷಿ ಮತ್ತು ಹೈನು ರಕ್ಷಿತ", "ವೀಸಾ ಕೆನಡಾದ ಸ್ವಂತ ನೀತಿ"], [
 "ಈ ಒಪ್ಪಂದದ ಬಗ್ಗೆ ಹರಿದಾಡಬಹುದಾದ ಮೂರು ಮಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸೋಣ.",
 "ಮೊದಲ ಮಾತು: ಒಪ್ಪಂದ ಈಗಲೇ ಜಾರಿಗೆ ಬಂದಿದೆ.",
 "ಸತ್ಯ: ಮಾತುಕತೆ ಮುಗಿದಿದೆ ಅಷ್ಟೇ; ಸಹಿ ಹಾಕುವ ಗುರಿ ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೇಳು.",
 "ಎರಡನೇ ಮಾತು: ಕೆನಡಾದ ಕೃಷಿ ಮತ್ತು ಹೈನು ಉತ್ಪನ್ನಗಳು ಭಾರತಕ್ಕೆ ಮುಕ್ತವಾಗಿ ಬರುತ್ತವೆ.",
 "ಸತ್ಯ: ಜಂಟಿ ಹೇಳಿಕೆಯ ಪ್ರಕಾರ ಭಾರತ ಕೃಷಿ ಮತ್ತು ಹೈನುಗಾರಿಕೆಯನ್ನು ಸೂಕ್ಷ್ಮ ವಲಯವಾಗಿ ರಕ್ಷಿಸಿದೆ.",
 "ಮೂರನೇ ಮಾತು: ಈ ಒಪ್ಪಂದದಿಂದ ಕೆನಡಾ ವೀಸಾ ತಕ್ಷಣ ಸಿಗುತ್ತದೆ.",
 "ಸತ್ಯ: ವೀಸಾ ಮತ್ತು ಅಧ್ಯಯನ ಪರವಾನಗಿ ನಿಯಮಗಳು ಕೆನಡಾದ ಸ್ವಂತ ನೀತಿ; ಒಪ್ಪಂದ ಮತ್ತು ಚಲನಶೀಲತೆ ಪಾಲುದಾರಿಕೆ ಚೌಕಟ್ಟು ಮಾತ್ರ ನೀಡುತ್ತವೆ."])

E[11] = story("ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು", "ಮುಂದೆ ಏನನ್ನು ಗಮನಿಸಬೇಕು?", "ಮುಂದೇನು", "ನವದೆಹಲಿ", "5", "ಗಮನಿಸಬೇಕಾದ ಅಂಶಗಳು",
  ["ಸಹಿ 2027ರಲ್ಲಿ", "ಸಂಸ್ಕೃತಿ ವರ್ಷ 2027", "ಯುರೇನಿಯಂ ಪೂರೈಕೆ ಆರಂಭ"], [
 "ಮುಂದಿನ ದಿನಗಳಲ್ಲಿ ಐದು ಸಂಗತಿಗಳನ್ನು ಗಮನಿಸಿ.",
 "ಒಂದು: ಒಪ್ಪಂದದ ಪಠ್ಯ, ಮತ್ತು ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೇಳರಲ್ಲಿ ಸಹಿ.",
 "ಎರಡು: ಅದೇ ವರ್ಷ ಕೆನಡಾ-ಭಾರತ ಸಂಸ್ಕೃತಿ ವರ್ಷ; ರಾಜತಾಂತ್ರಿಕ ಸಂಬಂಧಕ್ಕೆ ಎಂಬತ್ತು ವರ್ಷ ತುಂಬುವ ಹಂತ.",
 "ಮೂರು: ಅದೇ ವರ್ಷ ನವೀಕರಿಸಬಹುದಾದ ಇಂಧನ ಮತ್ತು ಸಂಗ್ರಹ ಶೃಂಗ, ಮತ್ತು ಮೇ ತಿಂಗಳಲ್ಲಿ ರೈಸಿನಾ ಕೆನಡಾ ಸಂವಾದ.",
 "ನಾಲ್ಕು: ಕ್ಯಾಮೆಕೊ ಯುರೇನಿಯಂ ಪೂರೈಕೆ ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೇಳರಿಂದ ಆರಂಭ.",
 "ಐದು: ವರದಿಗಳ ಪ್ರಕಾರ ಇಬ್ಬರು ನಾಯಕರ ವಾರ್ಷಿಕ ಶೃಂಗ, ಒಂದೊಂದು ವರ್ಷ ಒಂದೊಂದು ದೇಶದಲ್ಲಿ.",
 "ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ವಿಳಂಬವಾದರೆ ಅಥವಾ ಬದಲಾದರೆ ನಾವು ಈ ವಿಶೇಷವನ್ನು ನವೀಕರಿಸುತ್ತೇವೆ."])

E[12] = story("ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ", "ಕೊನೆಯಲ್ಲಿ ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ.", "ಸಾರಾಂಶ", "ನವದೆಹಲಿ", "5", "ಅಂಶಗಳು",
  ["ಬಿರುಕು ಮತ್ತು ಮರುಹೊಂದಾಣಿಕೆ", "ಸೆಪಾ ಮಾತುಕತೆ ಮುಗಿಯಿತು", "ಸಹಿ ಇನ್ನೂ ಆಗಿಲ್ಲ"], [
 "ಕೊನೆಯಲ್ಲಿ ಐದು ಅಂಶಗಳ ಸಾರಾಂಶ.",
 "ಒಂದು: ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತಮೂರರ ಆರೋಪ ಮತ್ತು ರಾಜತಾಂತ್ರಿಕರ ವಾಪಸಾತಿಗಳಿಂದ ಸಂಬಂಧ ಹಿಮಯುಗ ತಲುಪಿತ್ತು.",
 "ಎರಡು: ಇಪ್ಪತ್ತೈದರ ಫೋನ್ ಕರೆ, ಹೈಕಮಿಷನರ್‌ಗಳ ಮರುನೇಮಕ ಮತ್ತು ಯುರೇನಿಯಂ ಒಪ್ಪಂದ ಸಂಬಂಧವನ್ನು ಮರುಕಟ್ಟಿದವು.",
 "ಮೂರು: ಡಿಸೆಂಬರ್ ಹನ್ನೆರಡರಂದು ಒಟ್ಟಾವದಲ್ಲಿ ಸೆಪಾ ಮಾತುಕತೆ ಮುಗಿಯಿತು; ಶೇಕಡಾ ತೊಂಬತ್ತೈದಕ್ಕೂ ಹೆಚ್ಚು ವ್ಯಾಪಾರ, ಎಪ್ಪತ್ತು ಶತಕೋಟಿ ಕೆನಡಾ ಡಾಲರ್ ಗುರಿ.",
 "ನಾಲ್ಕು: ಭದ್ರತಾ ಕಾರ್ಯಪಡೆ, ರಕ್ಷಣಾ ವ್ಯವಸ್ಥೆ ಮತ್ತು ವಲಸೆ ಪಾಲುದಾರಿಕೆ ಒಪ್ಪಂದದ ಜೊತೆಗೇ ಬಂದವು.",
 "ಐದು: ಸಹಿ ಇನ್ನೂ ಆಗಿಲ್ಲ; ಆರೋಪಗಳ ಪ್ರಶ್ನೆ, ರೈತರ ಆತಂಕ ಮತ್ತು ವಿದ್ಯಾರ್ಥಿಗಳ ವೀಸಾ ಇನ್ನೂ ತೆರೆದ ವಿಷಯಗಳು."])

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
# ---------- order ----------
new = [S[0], E[1], S[1], S[2], S[3], S[4], S[5], S[6], S[7], E[6], S[8], S[9], E[8], E[2], S[10], E[5], E[3], E[4], E[7], E[9], E[10], E[11], E[12]]
for st in new:
    if st.get("stat") == "FILM": continue
    ln = [sh["line"] for sh in st["shots"]]; assert len(set(ln)) == len(ln), st["headline"]
    assert len({sh["image"] for sh in st["shots"]}) >= 2, st["headline"]
    assert st["body"].startswith(st["shots"][0]["line"]), (st["headline"], st["shots"][0]["line"])
    for sh in st["shots"]: assert sh["line"] in st["body"], (st["headline"], sh["line"])
    for sp in st.get("strips", []): assert sp["line"] in st["body"], (st["headline"], "strip", sp["line"])
d["stories"] = new
words = sum(len(s["body"].split()) for s in new)
f = d["feature"]; f["active"] = True; f["made"] = "26 Dec 2026"
f["facts_as_of"] = ("26 Dec 2026 (CEPA negotiations concluded in Ottawa 12 Dec 2026 after seven rounds; signing to be worked towards in 2027; >95% of trade; C$70 bn by 2030; "
                    "joint security task force, defence cooperation arrangement, mobility partnership; Cameco C$2.6 bn uranium 2027-2035; figures per the 12 Dec joint statement and Canadian PMO release)")
f["status"] = "built from the EN master english/features/14_india_canada.json via common/special_adapt.py (same research, same media, own language) + 12 Kannada-only explainer chapters (map, what a CEPA is, uranium/energy arithmetic, students, Canada's reasons, India's reasons, security, Karnataka/you, both sides, myth vs fact, what next, recap)"
json.dump(d, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("stories", len(new), "words", words, "shots", sum(len(s["shots"]) for s in new), "max reuse", max(use.values()), "distinct", len(use))
