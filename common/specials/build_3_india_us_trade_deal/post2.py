import json, copy, re, collections, runpy
S = '/tmp/claude-0/-home-claude-vijay-news-server/06c34c75-dccb-5619-a944-176e0d1e7089/scratchpad/'
g = runpy.run_path(S + 'post.py')
d = g['d']; P = g['P']; story = g['story']; fx = g['fx']; vid = g['vid']; img = g['img']; first5 = g['first5']
A, B, C, D, E = g['A'], g['B'], g['C'], g['D'], g['E']
V, pic = g['V'], g['pic']
GOY_BRIEF, GOY_SPICE, GOY_SHRIMP, GOY_ENERGY, GOY_MIA, WH = g['GOY_BRIEF'], g['GOY_SPICE'], g['GOY_SHRIMP'], g['GOY_ENERGY'], g['GOY_MIA'], g['WH']
CR_V, CR_PIB, CR_M, CR_G, CR_WH = g['CR_V'], g['CR_PIB'], g['CR_M'], g['CR_G'], g['CR_WH']
GOY_9O = V % ('2132669672185364480', '9oXZjs_5xSmuQ_1J'); GOY_9C = V % ('2132682733415804928', '9cigWa8xAm6JLsEB'); GOY_ZC = V % ('2132669776640262144', 'Z-cZ8DdeChPwh001')
MODI_V = V % ('2132960606705885184', 'JUhnwgDbmqKyYQL3')

# ---------- extra explainer chapters (facts only from the verified master / checked sources) ----------
SRC_F = 'Supreme Court ruling of 20 Feb 2026 (IEEPA does not authorise tariffs: DLA Piper 24 Feb 2026, CFR, Holland & Knight 20 Feb 2026); master chapter 3 (Section 122 surcharge, Section 301 from 24 Jul 2026, notice of 3 Dec 2026); Section 301 described generally.'
F = story('ಸರಳ ವಿವರಣೆ', 'ವಾಷಿಂಗ್ಟನ್', 'ಅಮೆರಿಕ ಸುಂಕವನ್ನು ಯಾವ ಕಾನೂನಿನಡಿ ವಿಧಿಸುತ್ತದೆ?', 'ಅಮೆರಿಕದ ಅಧ್ಯಕ್ಷರು ಬೇಕೆಂದಾಗ ಸುಂಕ ಹಾಕಬಹುದೇ?', '20 ಫೆಬ್ರವರಿ', 'ಸುಪ್ರೀಂ ಕೋರ್ಟ್ ತೀರ್ಪಿನ ದಿನ',
  ['ತುರ್ತು ಕಾನೂನು ರದ್ದು', 'ಸೆಕ್ಷನ್ ಮುನ್ನೂರ ಒಂದು', 'ತನಿಖೆ ಮುಂದುವರಿದಿದೆ'], [
 ('ಅಮೆರಿಕದ ಅಧ್ಯಕ್ಷರು ಬೇಕೆಂದಾಗ ಸುಂಕ ಹಾಕಬಹುದೇ? ಇದನ್ನು ಸರಳವಾಗಿ ನೋಡೋಣ.', vid(GOY_MIA, 0)),
 ('ಅಮೆರಿಕದ ಸಂವಿಧಾನದ ಪ್ರಕಾರ ಸುಂಕ ವಿಧಿಸುವ ಅಧಿಕಾರ ಮೂಲತಃ ಸಂಸತ್ತಿನದು. ಅಧ್ಯಕ್ಷರು ಬೇರೆ ಬೇರೆ ಕಾನೂನುಗಳ ಮೂಲಕ ಆ ಅಧಿಕಾರವನ್ನು ಬಳಸುತ್ತಾರೆ.', img('HZol-F0a4AAgVRw')),
 ('ಕಳೆದ ವರ್ಷದ ಪ್ರತಿ-ಸುಂಕಗಳು ಒಂದು ತುರ್ತು ಕಾನೂನಿನ ಆಧಾರದ ಮೇಲೆ ಇದ್ದವು. ಫೆಬ್ರವರಿ ಇಪ್ಪತ್ತರಂದು ಅಮೆರಿಕದ ಸುಪ್ರೀಂ ಕೋರ್ಟ್, ಆ ಕಾನೂನು ಸುಂಕ ವಿಧಿಸಲು ಅಧಿಕಾರ ಕೊಡುವುದಿಲ್ಲ ಎಂದು ತೀರ್ಪು ನೀಡಿತು.',
  fx({'type': 'number', 'value': 20, 'suffix': ' ಫೆಬ್ರವರಿ', 'label': 'ಅಮೆರಿಕ ಸುಪ್ರೀಂ ಕೋರ್ಟ್ ತೀರ್ಪು', 'sub': 'ತುರ್ತು ಕಾನೂನಿನಡಿ ಸುಂಕಕ್ಕೆ ಅಧಿಕಾರವಿಲ್ಲ', 'kicker': '2026'})),
 ('ಅದರ ಬಳಿಕ ಸರ್ಕಾರ ಬೇರೆ ಕಾನೂನುಗಳತ್ತ ಹೋಯಿತು. ಒಂದು, ಕಡಿಮೆ ಅವಧಿಗೆ ಹತ್ತು ಪ್ರತಿಶತ ಹೆಚ್ಚುವರಿ ಶುಲ್ಕ ವಿಧಿಸುವ ಕಾನೂನು.', img('HZjrVw6aMAAOa67')),
 ('ಇನ್ನೊಂದು, ಸೆಕ್ಷನ್ ಮುನ್ನೂರ ಒಂದು. ಇದರಲ್ಲಿ ಅಮೆರಿಕದ ವ್ಯಾಪಾರ ಕಚೇರಿ ಬೇರೆ ದೇಶಗಳ ವ್ಯಾಪಾರ ನೀತಿಗಳನ್ನು ತನಿಖೆ ಮಾಡಿ, ಸುಂಕ ಪ್ರಸ್ತಾವಿಸಬಹುದು.', vid(GOY_MIA, 8)),
 ('ಡಿಸೆಂಬರ್ ಮೂರರ ನೋಟಿಸ್ ಬಂದದ್ದು ಇದೇ ಹಾದಿಯಲ್ಲಿ. ಮತ್ತು ವಾಷಿಂಗ್ಟನ್‌ನಲ್ಲಿ ಈ ಪ್ರಕ್ರಿಯೆ ಇನ್ನೂ ಮುಂದುವರಿದಿದೆ.', img('HZjtbQjbsAE8KHU')),
 ('ಅಂದರೆ ಒಪ್ಪಂದಕ್ಕೆ ಸಹಿ ಬಿದ್ದರೂ, ಅಮೆರಿಕದ ಕಡೆಯ ಕಾನೂನು ಪ್ರಕ್ರಿಯೆಗಳೂ ಮುಗಿಯಬೇಕು. ಅದಕ್ಕಾಗಿಯೇ ಹದಿನೇಳು ಪ್ರತಿಶತ ಈಗ ಪ್ರಸ್ತಾವಿತ ದರ ಮಾತ್ರ.', img('HZiFkTFbwAAqs0r', CR_M, False)),
 ], SRC_F)

SRC_G = 'PIB 15 Dec 2026 (interim bilateral trade agreement; first part of a larger pact); master chapters 0, 3, 11 (three days of talks in New Delhi; signing at the G20 in Miami; legal text and domestic procedures pending; detailed tariff schedules to follow).'
G = story('ನಿರ್ಧಾರ ಹೇಗಾಯಿತು', 'ನವದೆಹಲಿ ಮತ್ತು ಮಯಾಮಿ', 'ಮಧ್ಯಂತರ ಒಪ್ಪಂದ ಎಂದರೇನು? ನಿರ್ಧಾರ ಹೇಗಾಯಿತು?', 'ಇದನ್ನು ಮಧ್ಯಂತರ ಒಪ್ಪಂದ ಎನ್ನುವುದು ಏಕೆ?', '3 ದಿನ', 'ನವದೆಹಲಿಯಲ್ಲಿ ಮಾತುಕತೆ',
  ['ಮೊದಲ ಭಾಗ ಮಾತ್ರ', 'ಗೋಯಲ್ ಮತ್ತು ಗ್ರೀರ್', 'ಕಾನೂನು ಪಠ್ಯ ಮುಂದೆ'], [
 ('ಇದನ್ನು ಮಧ್ಯಂತರ ಒಪ್ಪಂದ ಎಂದು ಕರೆಯುವುದು ಏಕೆ?', vid(WH, 10, CR_WH)),
 ('ಏಕೆಂದರೆ ಇದು ಎರಡೂ ದೇಶಗಳ ನಡುವಿನ ದೊಡ್ಡ ವ್ಯಾಪಾರ ಒಪ್ಪಂದದ ಮೊದಲ ಭಾಗ ಮಾತ್ರ. ಉಳಿದ ವಿಷಯಗಳ ಮಾತುಕತೆ ದೊಡ್ಡ ಒಪ್ಪಂದದ ಭಾಗವಾಗಿ ಮುಂದುವರಿಯುತ್ತದೆ.', img('HZol-F0a4AAgVRw', 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಹಿನ್ನೆಲೆ ಟಿಪ್ಪಣಿ')),
 ('ನಿರ್ಧಾರ ಹೇಗಾಯಿತು ಎಂದು ನೋಡಿ. ಮಾತುಕತೆ ನಡೆಸಿದವರು ಇಬ್ಬರು: ಭಾರತದ ವಾಣಿಜ್ಯ ಸಚಿವ ಪಿಯೂಷ್ ಗೋಯಲ್ ಮತ್ತು ಅಮೆರಿಕದ ವ್ಯಾಪಾರ ಪ್ರತಿನಿಧಿ ಜೇಮಿಸನ್ ಗ್ರೀರ್.', vid(GOY_MIA, 0)),
 ('ಅಮೆರಿಕದ ತಂಡ ನವದೆಹಲಿಗೆ ಬಂದು ಮೂರು ದಿನ ಮಾತುಕತೆ ನಡೆಸಿತು. ಆಮೇಲೆ ಜಿ ಇಪ್ಪತ್ತರ ಪಕ್ಕದಲ್ಲಿ, ನಾಯಕರ ಮುಂದೆ ಸಹಿ ಬಿತ್ತು.', img('HZiFhkHaUAA5EtP', CR_M, False)),
 ('ಮುಂದೆ ಕಾನೂನು ಪಠ್ಯ ಸಿದ್ಧವಾಗುತ್ತದೆ. ಎರಡೂ ದೇಶಗಳು ತಮ್ಮ ತಮ್ಮ ನಿಯಮಗಳ ಪ್ರಕಾರ ಅದನ್ನು ಒಪ್ಪಬೇಕು.', vid(GOY_BRIEF, 0)),
 ('ಹಾಗಾಗಿ ಇದನ್ನು ಅಂತಿಮ ಒಪ್ಪಂದ ಎನ್ನುವುದು ಅಕಾಲಿಕ. ಅದು ಜಾರಿಗೆ ಬರುವವರೆಗೆ ಹದಿನೇಳು ಪ್ರತಿಶತ ಒಪ್ಪಿಗೆಯ ದರ ಮಾತ್ರ, ಜಾರಿಯಾದ ದರ ಅಲ್ಲ.', vid(GOY_9O, 4)),
 ('ಯಾವ ಉತ್ಪನ್ನಕ್ಕೆ ಎಷ್ಟು ಸುಂಕ ಎಂಬ ವಿವರವಾದ ಪಟ್ಟಿ ಆಮೇಲೆ ಬರಲಿದೆ. ಅಲ್ಲಿಯವರೆಗೆ ರಫ್ತುದಾರರು ಕಾಯಬೇಕು.', img('HZjtb4ObsAAox4Y')),
 ], SRC_G)

SRC_H = 'PIB 15 Dec 2026 infographics and Commerce Minister briefing (what India exports to the US and what it intends to buy); master chapters 5 and 9.'
H = story('ಹೋಲಿಕೆ', 'ಭಾರತ ಮತ್ತು ಅಮೆರಿಕ', 'ಯಾರು ಏನು ಕಳುಹಿಸುತ್ತಾರೆ? ಒಂದು ಹೋಲಿಕೆ', 'ಭಾರತ ಏನು ಕಳುಹಿಸುತ್ತದೆ, ಅಮೆರಿಕ ಏನು ಕಳುಹಿಸುತ್ತದೆ?', '2 ದಾರಿ', 'ಭಾರತ ಕಳುಹಿಸುವುದು, ಅಮೆರಿಕ ಕಳುಹಿಸುವುದು',
  ['ಜವಳಿ, ರತ್ನ, ಔಷಧ', 'ಇಂಧನ, ವಿಮಾನ, ಚಿಪ್', 'ಎರಡೂ ಕಡೆ ವ್ಯಾಪಾರ'], [
 ('ಒಂದು ವ್ಯಾಪಾರ ಒಪ್ಪಂದ ಎರಡೂ ಕಡೆಯ ಕೊಡು-ಪಡೆ. ಭಾರತ ಏನು ಕಳುಹಿಸುತ್ತದೆ, ಅಮೆರಿಕ ಏನು ಕಳುಹಿಸುತ್ತದೆ ಎಂದು ಒಂದೇ ನೋಟದಲ್ಲಿ ನೋಡೋಣ.', img('HZjtbQjbsAE8KHU')),
 ('ಭಾರತದಿಂದ ಅಮೆರಿಕಕ್ಕೆ ಹೋಗುವುದು: ಜವಳಿ, ಚರ್ಮ, ರತ್ನ ಮತ್ತು ಆಭರಣ, ಆಟಿಕೆ, ಜೆನೆರಿಕ್ ಔಷಧ, ಸ್ಮಾರ್ಟ್‌ಫೋನ್, ಸೀಗಡಿ, ಮಸಾಲೆ, ಚಹಾ ಮತ್ತು ಕಾಫಿ.', vid(GOY_BRIEF, 12)),
 ('ಅಮೆರಿಕದಿಂದ ಭಾರತಕ್ಕೆ ಬರುವ ಸರಕುಗಳು: ಇಂಧನ, ವಿಮಾನ, ಮತ್ತು ಕೃತಕ ಬುದ್ಧಿಮತ್ತೆಗೆ ಬೇಕಾದ ಚಿಪ್‌ಗಳು. ಜೊತೆಗೆ ಕೆಲವು ಕೈಗಾರಿಕಾ ಸರಕುಗಳು.', img('HZiG4XlaQAAr8kF')),
 ('ಒಂದು ಕಡೆ ಭಾರತದ ಲಕ್ಷಾಂತರ ಜನರಿಗೆ ಉದ್ಯೋಗ ಕೊಡುವ ಕಾರ್ಖಾನೆಗಳು, ಇನ್ನೊಂದು ಕಡೆ ಭಾರತದ ಇಂಧನ ಮತ್ತು ತಂತ್ರಜ್ಞಾನದ ಅಗತ್ಯ.', vid(GOY_ENERGY, 10)),
 ('ಹಾಗಾಗಿ ಈ ಒಪ್ಪಂದ ಎರಡೂ ದೇಶಗಳಿಗೆ ತಮ್ಮ ತಮ್ಮ ಬಲವನ್ನು ಒಂದಕ್ಕೊಂದು ಮಾರುವ ಅವಕಾಶ ಎಂದು ಸರ್ಕಾರ ಹೇಳುತ್ತದೆ.', img('HZiFl-vbwAAvnaC', CR_M, False)),
 ], SRC_H)

SRC_M = 'Government side: Commerce Minister Piyush Goyal (Miami briefing 14-15 Dec 2026), PIB 15 Dec 2026. Critics: Congress party and trade think-tank GTRI as reported 15-16 Dec 2026 (master chapter 11). No verdict.'
M = story('ಎರಡೂ ಬದಿ', 'ನವದೆಹಲಿ', 'ಸರ್ಕಾರದ ವಾದ ಮತ್ತು ಟೀಕಾಕಾರರ ವಾದ', 'ಈ ಒಪ್ಪಂದದ ಬಗ್ಗೆ ಎರಡೂ ಬದಿಯ ಮಾತು.', '2 ಬದಿ', 'ಸರ್ಕಾರ ಮತ್ತು ಟೀಕಾಕಾರರು',
  ['ಸರ್ಕಾರ: ರಾಜಿ ಇಲ್ಲ', 'ಟೀಕೆ: ಅಸ್ಪಷ್ಟ', 'ಅಂತಿಮ ಪಠ್ಯವೇ ಉತ್ತರ'], [
 ('ಈ ಒಪ್ಪಂದದ ಬಗ್ಗೆ ಎರಡೂ ಬದಿಯ ಮಾತನ್ನು ಸಮನಾಗಿ ಕೇಳೋಣ. ಮೊದಲು ಸರ್ಕಾರದ ವಾದ.', vid(GOY_9O, 0)),
 ('ಸರ್ಕಾರ ಹೇಳುತ್ತದೆ: ಹದಿನೇಳು ಪ್ರತಿಶತ ದರ ಭಾರತದ ಸ್ಪರ್ಧಿ ದೇಶಗಳಿಗಿಂತ ಕಡಿಮೆ. ಜವಳಿ, ರತ್ನ, ಚರ್ಮ, ಔಷಧ, ಫೋನ್ ಕ್ಷೇತ್ರಗಳ ಉದ್ಯೋಗ ಉಳಿಯುತ್ತದೆ.', img('HZkZniXaAAIyWK6')),
 ('ರೈತರ ವಿಷಯದಲ್ಲಿ ಹೈನುಗಾರಿಕೆ, ಧಾನ್ಯ, ಸಿರಿಧಾನ್ಯ ಮತ್ತು ಜೀನ್ ಬದಲಿಸಿದ ಆಹಾರಕ್ಕೆ ಅವಕಾಶವಿಲ್ಲ. ರಾಷ್ಟ್ರೀಯ ಹಿತಾಸಕ್ತಿಯಲ್ಲಿ ರಾಜಿ ಇಲ್ಲ ಎಂದು ಸಚಿವರು ಹೇಳುತ್ತಾರೆ.', vid(GOY_9C, 40)),
 ('ಈಗ ಟೀಕಾಕಾರರ ವಾದ. ಒಪ್ಪಂದದ ಷರತ್ತುಗಳು ಸ್ಪಷ್ಟವಾಗಿಲ್ಲ, ಅವು ವಾಷಿಂಗ್ಟನ್ ಕಡೆ ವಾಲಿವೆ ಎಂದು ಕಾಂಗ್ರೆಸ್ ಪಕ್ಷ ಹೇಳುತ್ತದೆ.', img('HZol-F0a4AAgVRw', 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಹಿನ್ನೆಲೆ ಟಿಪ್ಪಣಿ')),
 ('ವ್ಯಾಪಾರ ಚಿಂತಕರ ಚಾವಡಿ ಜಿಟಿಆರ್‌ಐ, ಐದು ವರ್ಷಗಳಲ್ಲಿ ಐನೂರು ಬಿಲಿಯನ್ ಡಾಲರ್ ಖರೀದಿಸುವ ಬದ್ಧತೆಯ ಬಗ್ಗೆ ಪ್ರಶ್ನೆ ಎತ್ತಿದೆ.', vid(GOY_ENERGY, 20)),
 ('ಸರ್ಕಾರ ಹೇಳುವ ಲಾಭ ಮತ್ತು ಟೀಕಾಕಾರರು ಎತ್ತುವ ಪ್ರಶ್ನೆ, ಎರಡೂ ಒಂದೇ ವಿಷಯದ ಬೇರೆ ಬೇರೆ ಕೋನಗಳು. ಒಂದು ಬದಿಯ ಮಾತನ್ನು ಮಾತ್ರ ನಂಬುವ ಬದಲು, ಸಂಖ್ಯೆ ಮತ್ತು ದಾಖಲೆಯನ್ನು ನೋಡುವುದು ಒಳ್ಳೆಯದು.', vid(GOY_9O, 12)),
 ('ಇಬ್ಬರ ವಾದಕ್ಕೂ ಉತ್ತರ ಅಂತಿಮ ಕಾನೂನು ಪಠ್ಯದಲ್ಲೇ ಇದೆ. ಅದು ಬಂದ ಮೇಲೆ, ಯಾವ ಮಾತು ಎಷ್ಟು ಸರಿ ಎಂದು ಜನ ಲೆಕ್ಕ ಹಾಕಬಹುದು.', img('HZiFi1ybsAAL1u5', CR_M, False)),
 ], SRC_M)

SRC_J = 'Glossary written from the verified master facts (apple minimum import price Rs 50 and benchmark Rs 75 per kg, quota, zero duty, Section 301); definitions are general explanations.'
J = story('ಪದಗಳ ಅರ್ಥ', 'ವ್ಯಾಪಾರದ ಪದಕೋಶ', 'ಈ ವಿಡಿಯೋದ ಆರು ಪದಗಳು: ಸರಳ ಅರ್ಥ', 'ಈ ವಿಡಿಯೋದಲ್ಲಿ ಬಂದ ಆರು ಪದಗಳ ಅರ್ಥ.', '6 ಪದಗಳು', 'ಸರಳ ಅರ್ಥ',
  ['ಸುಂಕ, ಕೋಟಾ', 'ಶೂನ್ಯ ಸುಂಕ', 'ಕನಿಷ್ಠ ಆಮದು ಬೆಲೆ'], [
 ('ಈ ವಿಡಿಯೋದಲ್ಲಿ ಕೆಲವು ಪದಗಳು ಮತ್ತೆ ಮತ್ತೆ ಬಂದವು. ಅವುಗಳ ಸರಳ ಅರ್ಥ ಇಲ್ಲಿದೆ.', img('HZjrVw6aMAAOa67')),
 ('ಸುಂಕ ಎಂದರೆ, ಗಡಿ ದಾಟಿ ಬರುವ ಸರಕಿನ ಮೇಲೆ ಸರ್ಕಾರ ವಿಧಿಸುವ ತೆರಿಗೆ. ಪ್ರತಿ-ಸುಂಕ ಎಂದರೆ, ಇನ್ನೊಂದು ದೇಶದ ಸುಂಕಕ್ಕೆ ಪ್ರತಿಯಾಗಿ ಹಾಕುವ ಸುಂಕ.', vid(GOY_BRIEF, 30)),
 ('ಶೂನ್ಯ ಸುಂಕ ಎಂದರೆ, ಆ ಸರಕಿಗೆ ಯಾವ ತೆರಿಗೆಯೂ ಇಲ್ಲ. ವಿನಾಯಿತಿ ಎಂದರೆ, ಹೆಚ್ಚುವರಿ ಸುಂಕದಿಂದ ಹೊರಗೆ ಇಡುವುದು.', img('HZkZoAdbMAAiPqr')),
 ('ಕೋಟಾ ಎಂದರೆ, ಇಷ್ಟು ಪ್ರಮಾಣದವರೆಗೆ ಮಾತ್ರ ರಿಯಾಯಿತಿ ಬೆಲೆಯಲ್ಲಿ ಆಮದು ಮಾಡಿಕೊಳ್ಳಬಹುದು ಎಂಬ ಮಿತಿ.', vid(GOY_9C, 60)),
 ('ಕನಿಷ್ಠ ಆಮದು ಬೆಲೆ ಎಂದರೆ, ಇದಕ್ಕಿಂತ ಕಡಿಮೆ ಬೆಲೆಯಲ್ಲಿ ಆ ಸರಕನ್ನು ದೇಶದೊಳಗೆ ತರಬಾರದು ಎಂಬ ನಿಯಮ. ಇದು ರೈತರನ್ನು ರಕ್ಷಿಸುತ್ತದೆ.', img('HZjrWYRaoAAXcBK')),
 ('ಜಿ ಇಪ್ಪತ್ತು ಎಂದರೆ, ಜಗತ್ತಿನ ಪ್ರಮುಖ ಆರ್ಥಿಕತೆಗಳ ನಾಯಕರು ವರ್ಷಕ್ಕೊಮ್ಮೆ ಸೇರುವ ಶೃಂಗ. ಈ ಬಾರಿ ಅದು ಅಮೆರಿಕದ ಮಯಾಮಿಯಲ್ಲಿ ನಡೆಯಿತು.', vid(MODI_V, 20, 'ನರೇಂದ್ರ ಮೋದಿ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ')),
 ('ಮಧ್ಯಂತರ ಒಪ್ಪಂದ ಎಂದರೆ, ದೊಡ್ಡ ಒಪ್ಪಂದದ ಮೊದಲ ಭಾಗ. ಇದು ಈಗ ಮಾತುಕತೆಯ ಮಟ್ಟದಲ್ಲಿ ಮುಗಿದಿದೆ, ಜಾರಿಗೆ ಇನ್ನೂ ಬಂದಿಲ್ಲ.', vid(WH, 24, CR_WH)),
 ], SRC_J)


SRC_I = 'Master chapter 2 (sectors hit: shrimp, garments, carpets, jewellery); Deccan Herald (Karnataka exporters hit). Explanation only, no new figures.'
I = story('ಸರಳ ವಿವರಣೆ', 'ರಫ್ತು ಕಾರ್ಖಾನೆ', 'ಐವತ್ತು ಪ್ರತಿಶತದ ಹೊಡೆತ: ಆರ್ಡರ್ ಪುಸ್ತಕದಲ್ಲಿ ಏನಾಗುತ್ತದೆ?', 'ಐವತ್ತು ಪ್ರತಿಶತ ಸುಂಕದ ಹೊಡೆತ ಕಾರ್ಖಾನೆಯಲ್ಲಿ ಹೇಗೆ ಕಾಣಿಸುತ್ತದೆ?', '2 ದಾರಿ', 'ಬೆಲೆ ಇಳಿಸಿ ಲಾಭ ಕಳೆಯುವುದು, ಇಲ್ಲವೇ ಆರ್ಡರ್ ಕಳೆಯುವುದು',
  ['ಬೆಲೆ ಏರಿದರೆ ಆರ್ಡರ್ ಕುಗ್ಗುತ್ತದೆ', 'ಲಾಭ ಇಳಿಯುತ್ತದೆ', 'ಉದ್ಯೋಗ ಅಪಾಯ'], [
 ('ಐವತ್ತು ಪ್ರತಿಶತ ಸುಂಕ ಎಂದರೆ ಕೇವಲ ಒಂದು ಸಂಖ್ಯೆ ಅಲ್ಲ. ಅದು ಒಂದು ಕಾರ್ಖಾನೆಯ ಆರ್ಡರ್ ಪುಸ್ತಕದಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ.', img('HZjrVw6aMAAOa67')),
 ('ಬೆಲೆ ಏರಿದಾಗ ಅಮೆರಿಕದ ಖರೀದಿದಾರ ಕಡಿಮೆ ಪ್ರಮಾಣದ ಆರ್ಡರ್ ಕೊಡಬಹುದು, ಇಲ್ಲವೇ ಬೇರೆ ದೇಶಕ್ಕೆ ಹೋಗಬಹುದು.', vid(GOY_BRIEF, 4)),
 ('ಆಗ ರಫ್ತುದಾರನ ಮುಂದೆ ಎರಡು ದಾರಿ ಇರುತ್ತದೆ: ಬೆಲೆ ಇಳಿಸಿ ಲಾಭ ಕಳೆದುಕೊಳ್ಳುವುದು, ಇಲ್ಲವೇ ಆರ್ಡರ್ ಕಳೆದುಕೊಳ್ಳುವುದು.', img('HZjtbQjbsAE8KHU')),
 ('ಸೀಗಡಿ, ಸಿದ್ಧ ಉಡುಪು, ಕಾರ್ಪೆಟ್ ಮತ್ತು ಆಭರಣ ಕ್ಷೇತ್ರಗಳಿಗೆ ಇದು ಹೆಚ್ಚು ಕಷ್ಟ ಕೊಟ್ಟಿತು. ಏಕೆಂದರೆ ಅಮೆರಿಕ ಇವುಗಳ ದೊಡ್ಡ ಖರೀದಿದಾರ.', vid(GOY_SHRIMP, 0)),
 ('ಭಾರತ ಪ್ರತೀಕಾರದ ಸುಂಕ ಹಾಕದೆ ಮಾತುಕತೆಯ ದಾರಿ ಆರಿಸಿತು. ಹಾಗಾಗಿ ಒಪ್ಪಂದದ ಸುದ್ದಿ ಈ ಕ್ಷೇತ್ರಗಳಿಗೆ ಅತ್ಯಂತ ಮುಖ್ಯ.', img('HZol-F0a4AAgVRw', 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಹಿನ್ನೆಲೆ ಟಿಪ್ಪಣಿ')),
 ], SRC_I)
SRC_L = 'PIB 15 Dec 2026; master chapter 11 (legal text 2-3 months reported; Section 301 process continues); detailed tariff schedules expected; EU Council cleared the India-EU agreement for signing on 16 Dec 2026 (Swarajya).'
L = story('ಮುಂದೇನು?', 'ಗಮನಿಸಬೇಕಾದ ವಿಷಯಗಳು', 'ಮುಂದೆ ಗಮನಿಸಬೇಕಾದ ನಾಲ್ಕು ವಿಷಯಗಳು', 'ಮುಂದಿನ ದಿನಗಳಲ್ಲಿ ಯಾವ ನಾಲ್ಕು ವಿಷಯಗಳನ್ನು ಗಮನಿಸಬೇಕು?', '4', 'ಗಮನಿಸಬೇಕಾದ ವಿಷಯಗಳು',
  ['ಅಂತಿಮ ಕಾನೂನು ಪಠ್ಯ', 'ಸುಂಕದ ಪೂರ್ಣ ಪಟ್ಟಿ', 'ಯುರೋಪ್ ಒಪ್ಪಂದಕ್ಕೆ ಇಂದು ಸಹಿ'], [
 ('ಮುಂದಿನ ದಿನಗಳಲ್ಲಿ ಈ ನಾಲ್ಕು ವಿಷಯಗಳ ಮೇಲೆ ಕಣ್ಣಿಡಿ.', vid(WH, 36, CR_WH)),
 ('ಒಂದು: ಅಂತಿಮ ಕಾನೂನು ಪಠ್ಯ. ಅದು ಸಿದ್ಧವಾಗಲು ಎರಡರಿಂದ ಮೂರು ತಿಂಗಳು ಬೇಕಾಗಬಹುದು ಎಂದು ವರದಿಗಳು ಹೇಳುತ್ತವೆ.', img('HZol-F0a4AAgVRw', 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಹಿನ್ನೆಲೆ ಟಿಪ್ಪಣಿ')),
 ('ಎರಡು: ಯಾವ ಉತ್ಪನ್ನಕ್ಕೆ ಎಷ್ಟು ಸುಂಕ ಎಂಬ ವಿವರವಾದ ಪಟ್ಟಿ. ಅದರಲ್ಲೇ ಜವಳಿ, ಔಷಧ ಮತ್ತು ಕಾಫಿ ರಫ್ತುದಾರರಿಗೆ ನಿಜವಾದ ಲೆಕ್ಕ ಸಿಗುತ್ತದೆ.', vid(GOY_BRIEF, 44)),
 ('ಮೂರು: ಅಮೆರಿಕದ ಸೆಕ್ಷನ್ ಮುನ್ನೂರ ಒಂದು ಪ್ರಕ್ರಿಯೆ ಯಾವ ದಿಕ್ಕಿಗೆ ಹೋಗುತ್ತದೆ ಎಂಬುದು.', img('HZjtb4ObsAAox4Y')),
 ('ನಾಲ್ಕು: ಯುರೋಪಿಯನ್ ಒಕ್ಕೂಟದೊಂದಿಗಿನ ಒಪ್ಪಂದಕ್ಕೆ ಇಂದು ಸಹಿ ನಿಗದಿಯಾಗಿದೆ. ಭಾರತದ ರಫ್ತುದಾರರಿಗೆ ಅಲ್ಲಿಯೂ ಹೊಸ ಅವಕಾಶ ತೆರೆಯಬಹುದು.', img('HZnasmrWQAAd_HO', 'ವಿದೇಶಾಂಗ ಸಚಿವಾಲಯ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ', False)),
 ], SRC_L)

SRC_K2 = 'Master chapters 2 and 3 (dates verified against Business Standard and Business Today timelines 15 Dec 2026, PIB 15 Dec 2026, Supreme Court ruling 20 Feb 2026).'
K = story('ಕಾಲರೇಖೆ', 'ವಾಷಿಂಗ್ಟನ್ ಮತ್ತು ನವದೆಹಲಿ', 'ಒಂದು ವರ್ಷದ ಹಾದಿ ಒಂದೇ ನೋಟದಲ್ಲಿ', 'ಈಗ ಒಂದು ವರ್ಷದ ಹಾದಿ, ಒಂದೇ ನೋಟದಲ್ಲಿ.', '10 ತಿಂಗಳು', 'ಮಯಾಮಿಗೆ ಹಾದಿ',
  ['ಐವತ್ತಕ್ಕೆ ಏರಿಕೆ', 'ಕೋರ್ಟ್ ತೀರ್ಪು', 'ಹದಿನೇಳಕ್ಕೆ ಇಳಿಕೆ'], [
 ('ಈಗ ಒಂದು ವರ್ಷದ ಹಾದಿಯನ್ನು ಒಂದೇ ನೋಟದಲ್ಲಿ ನೋಡೋಣ.', img('HZol-F0a4AAgVRw', 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಹಿನ್ನೆಲೆ ಟಿಪ್ಪಣಿ')),
 ('ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೈದರ ಫೆಬ್ರವರಿ: ಮಾತುಕತೆ ಆರಂಭ, ಐನೂರು ಬಿಲಿಯನ್ ಡಾಲರ್ ಗುರಿ.', vid(GOY_MIA, 0)),
 ('ಏಪ್ರಿಲ್: ಭಾರತಕ್ಕೆ ಇಪ್ಪತ್ತಾರು ಪ್ರತಿಶತ ಘೋಷಣೆ, ಹತ್ತು ಪ್ರತಿಶತ ಮೂಲ ಸುಂಕ ಜಾರಿ. ಆಗಸ್ಟ್ ಏಳು: ಇಪ್ಪತ್ತೈದು ಪ್ರತಿಶತ. ಆಗಸ್ಟ್ ಇಪ್ಪತ್ತೇಳು: ಐವತ್ತು ಪ್ರತಿಶತ.',
  fx({'type': 'timeline', 'title': '2025: ಸುಂಕ ಏರಿದ ಹಾದಿ', 'items': [['ಏಪ್ರಿಲ್', '10% ಮೂಲ ಸುಂಕ'], ['ಆಗಸ್ಟ್ 7', '25%'], ['ಆಗಸ್ಟ್ 27', '50%']], 'active': 2})),
 ('ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತಾರರ ಫೆಬ್ರವರಿ: ಚೌಕಟ್ಟು, ಹದಿನೆಂಟು ಪ್ರತಿಶತ. ಫೆಬ್ರವರಿ ಇಪ್ಪತ್ತು: ಅಮೆರಿಕದ ಸುಪ್ರೀಂ ಕೋರ್ಟ್ ತೀರ್ಪು.', img('HZiFkTFbwAAqs0r', CR_M, False)),
 ('ಜುಲೈ ಇಪ್ಪತ್ತನಾಲ್ಕು: ಸೆಕ್ಷನ್ ಮುನ್ನೂರ ಒಂದರ ಅಡಿ ಹತ್ತು ಪ್ರತಿಶತ. ಡಿಸೆಂಬರ್ ಮೂರು: ಇಪ್ಪತ್ತೈದು ಪ್ರತಿಶತದವರೆಗೆ ಎಚ್ಚರಿಕೆ.',
  fx({'type': 'timeline', 'title': '2026: ಮಯಾಮಿಯವರೆಗೆ', 'items': [['ಫೆಬ್ರವರಿ', '18% ಚೌಕಟ್ಟು'], ['ಜುಲೈ', '10%'], ['ಡಿಸೆಂಬರ್ 3', '25% ಎಚ್ಚರಿಕೆ'], ['ಡಿಸೆಂಬರ್ 14', '17% ಒಪ್ಪಂದ']], 'active': 3})),
 ('ಡಿಸೆಂಬರ್ ಹದಿನಾಲ್ಕು: ಮಯಾಮಿಯಲ್ಲಿ ಹದಿನೇಳು ಪ್ರತಿಶತದ ಮಧ್ಯಂತರ ಒಪ್ಪಂದ.', vid(WH, 4, CR_WH)),
 ('ಈ ಹಾದಿ ನೇರವಾಗಿ ಒಂದೇ ದಿಕ್ಕಿನಲ್ಲಿ ಸಾಗಲಿಲ್ಲ. ಕೋರ್ಟ್, ಕಾನೂನು ಮತ್ತು ರಾಜಕೀಯ, ಎಲ್ಲವೂ ಇದರಲ್ಲಿ ಬೆರೆತಿದ್ದವು.', img('HZjrVw6aMAAOa67')),
 ], SRC_K2)

st = d['stories']
SPK = {'Donald Trump': 'ಡೊನಾಲ್ಡ್ ಟ್ರಂಪ್', 'Narendra Modi': 'ನರೇಂದ್ರ ಮೋದಿ', 'Piyush Goyal': 'ಪಿಯೂಷ್ ಗೋಯಲ್',
       'President of the United States • Miami': 'ಅಮೆರಿಕದ ಅಧ್ಯಕ್ಷ • ಮಯಾಮಿ', 'Prime Minister of India • Miami, G20': 'ಭಾರತದ ಪ್ರಧಾನಿ • ಮಯಾಮಿ, ಜಿ ಇಪ್ಪತ್ತು',
       'Commerce and Industry Minister • Miami': 'ವಾಣಿಜ್ಯ ಮತ್ತು ಕೈಗಾರಿಕೆ ಸಚಿವ • ಮಯಾಮಿ'}
STAT = {'FILM': 'ವಿಡಿಯೋ', '$30 BN': '$30 ಬಿಲಿಯನ್', '$149 BN': '$149 ಬಿಲಿಯನ್', 'NO ENTRY': 'ಪ್ರವೇಶ ಇಲ್ಲ'}
for s_ in st:
    s_['section'] = 'ವಿಎನ್‌ಎನ್ ವಿಶೇಷ'; s_['stat'] = STAT.get(s_['stat'], s_['stat'])
    if 'speaker' in s_: s_['speaker'] = {k: SPK[v] for k, v in s_['speaker'].items()}
# EU signing is scheduled for 16 Dec (Swarajya / EU Council): do not say it is done
for s_ in st:
    s_['body'] = s_['body'].replace('ಮಯಾಮಿಯಿಂದ ಪ್ರಧಾನಿ ಬ್ರಸೆಲ್ಸ್‌ಗೆ ಹೋಗಿ, ಯುರೋಪಿಯನ್ ಒಕ್ಕೂಟದೊಂದಿಗಿನ ಒಪ್ಪಂದಕ್ಕೆ ಸಹಿ ಹಾಕಿದರು.',
                                    'ಇಂದು, ಡಿಸೆಂಬರ್ ಹದಿನಾರರಂದು, ಪ್ರಧಾನಿ ಬ್ರಸೆಲ್ಸ್‌ನಲ್ಲಿ ಯುರೋಪಿಯನ್ ಒಕ್ಕೂಟದೊಂದಿಗಿನ ಒಪ್ಪಂದಕ್ಕೆ ಸಹಿ ಹಾಕಲು ನಿಗದಿಯಾಗಿದೆ.')
order = [st[0], st[1], A, st[2], I, st[3], st[4], F, K, st[5], st[6], st[7], st[8], st[9], st[10], G, H, B, C, st[11], M, L, D, J, E]
d['stories'] = order

# ---------- convert master graphic-card (fx) shots: Kannada renderer shows real pictures + data strips only ----------
PIBI = {k: pic(k) for k in []}
PIC = {  # name -> (url, credit, textimg)
 'tx': (pic('HZjtbQjbsAE8KHU'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಮಾಹಿತಿ ಚಿತ್ರ', True), 'hit': (pic('HZjrVw6aMAAOa67'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಮಾಹಿತಿ ಚಿತ್ರ', True),
 'back': (pic('HZol-F0a4AAgVRw'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಹಿನ್ನೆಲೆ ಟಿಪ್ಪಣಿ', True), 'tex': (pic('HZjtb4ObsAAox4Y'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಮಾಹಿತಿ ಚಿತ್ರ', True),
 'med': (pic('HZkZoAdbMAAiPqr'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಮಾಹಿತಿ ಚಿತ್ರ', True), 'gem': (pic('HZkZniXaAAIyWK6'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಮಾಹಿತಿ ಚಿತ್ರ', True),
 'farm': (pic('HZjrWYRaoAAXcBK'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಮಾಹಿತಿ ಚಿತ್ರ', True), 'ai': (pic('HZiG4XlaQAAr8kF'), 'ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಮಾಹಿತಿ ಚಿತ್ರ', True),
 'm1': (pic('HZiFhkHaUAA5EtP'), CR_M, False), 'm2': (pic('HZiFi1ybsAAL1u5'), CR_M, False), 'm3': (pic('HZiFkTFbwAAqs0r'), CR_M, False), 'm4': (pic('HZiFl-vbwAAvnaC'), CR_M, False),
 'mea': (pic('HZnasmrWQAAd_HO'), 'ವಿದೇಶಾಂಗ ಸಚಿವಾಲಯ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ', False),
 'WH': (WH, CR_WH, False), 'MIA': (GOY_MIA, CR_V, False), 'MODIV': (MODI_V, 'ನರೇಂದ್ರ ಮೋದಿ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ', False),
 'BRIEF': (GOY_BRIEF, CR_V, False), 'SPICE': (GOY_SPICE, CR_V, False), 'SHRIMP': (GOY_SHRIMP, CR_V, False), 'ENERGY': (GOY_ENERGY, CR_V, False),
 'G9O': (GOY_9O, CR_V, False), 'G9C': (GOY_9C, CR_V, False), 'GZC': (GOY_ZC, CR_V, False)}
SAFE = {'WH': [2, 10, 20, 32], 'MIA': [0, 6, 12], 'MODIV': [16, 24, 32], 'BRIEF': [0, 8, 16, 24, 36, 48, 60], 'SPICE': [0, 8, 16, 24], 'SHRIMP': [0, 5], 'ENERGY': [2, 10, 18, 26],
        'G9O': [0, 8, 16], 'G9C': [0, 20, 40, 70, 90], 'GZC': [0, 20, 40, 70, 100]}
POOLS = {'ಮಯಾಮಿಯಲ್ಲಿ': ['m1', 'm2', 'm3', 'WH', 'MIA', 'tx'], 'ಸುಂಕ ಎಂದರೇನು': ['hit', 'tx', 'BRIEF', 'MIA', 'tex'],
         'ಐವತ್ತು ಪ್ರತಿಶತ': ['hit', 'back', 'MIA', 'tx', 'BRIEF', 'tex'], 'ನಿಯಮಗಳೇ': ['back', 'm3', 'MIA', 'MODIV', 'hit', 'tx'],
         'ಅಮೆರಿಕ ಸುಂಕವನ್ನು': ['back', 'MIA', 'hit', 'tx', 'm3'], 'ಹದಿನೇಳು ಪ್ರತಿಶತ: ಭಾರತಕ್ಕೆ': ['tx', 'tex', 'med', 'gem', 'BRIEF', 'ai'],
         'ಕೆಂಪು ಗೆರೆಗಳು': ['farm', 'hit', 'G9O', 'G9C', 'GZC'], 'ಸಂಖ್ಯೆಗಳ ಹಿಂದಿನ': ['SPICE', 'SHRIMP', 'ENERGY', 'm4', 'ai', 'tex'],
         'ಇನ್ನೂ ಸಹಿ-ಮುದ್ರೆ': ['back', 'mea', 'WH', 'BRIEF', 'm2', 'tx', 'farm'], 'ಕರ್ನಾಟಕಕ್ಕೆ': ['tex', 'SPICE', 'BRIEF', 'ENERGY', 'tx'],
         'ನಿಮಗೇನು': ['tx', 'farm', 'BRIEF', 'ai'], 'ಮೂರು ಸಾಮಾನ್ಯ': ['back', 'med', 'G9O', 'farm'], 'ಐದು ಮುಖ್ಯ': ['tx', 'BRIEF', 'farm', 'MIA', 'm3', 'WH'],
         'ಅಮೆರಿಕ ಸುಂಕವನ್ನು ಯಾವ': ['back', 'MIA', 'hit']}
ALL = list(PIC)
use = collections.Counter(); startuse = collections.Counter()
for s_ in d['stories']:
    for sh in s_['shots']:
        if sh.get('image'): use[sh['image']] += 1
def mk(name, prev):
    url, cr, ti = PIC[name]; sh = {'image': url, 'credit': cr}
    if ti: sh['textimg'] = True
    if name in SAFE:
        k = startuse[name]; sh['start'] = SAFE[name][k % len(SAFE[name])]; startuse[name] += 1
    return sh
def pick(pool, prev_url):
    c = [n for n in pool if PIC[n][0] != prev_url and use[PIC[n][0]] < 6]
    if not c: c = [n for n in ALL if PIC[n][0] != prev_url and use[PIC[n][0]] < 6]
    if not c: return None
    return min(c, key=lambda n: (use[PIC[n][0]], pool.index(n) if n in pool else 99))
def money(v): return v
def strip_of(spec):
    t = spec['type']; col = ['gold', 'white', 'red']
    if t in ('number', 'ring'):
        big = '%s%s%s' % (spec.get('prefix', ''), spec['value'], spec.get('suffix', ''))
        if 'from' in spec: big = '%s%% → %s' % (spec['from'], big) if spec.get('suffix', '') == '%' else big
        return {'title': spec.get('kicker', ''), 'items': [[big.replace('  ', ' ').strip(), spec.get('label', ''), 'gold']]}
    if t == 'versus':
        return {'title': spec.get('title', ''), 'items': [[spec['left'][0], spec['left'][1], 'red'], [spec['right'][0], spec['right'][1], 'gold']]}
    if t == 'timeline':
        items = spec['items']; act = spec.get('active', len(items) - 1)
        return {'title': spec.get('title', ''), 'items': [[it[0], it[1], 'gold' if i == act else 'white'] for i, it in enumerate(items)][:5]}
    return None
PRI = {'timeline': 0, 'versus': 1, 'number': 2, 'ring': 3}
total_strips = 0
for s_ in d['stories']:
    key = next((k for k in sorted(POOLS, key=len, reverse=True) if k in s_['headline']), None)
    pool = POOLS.get(key, ['tx', 'BRIEF', 'm3', 'hit'])
    shots = s_['shots']; prev = None; cand = []
    for i, sh in enumerate(shots):
        if 'fx' in sh and strip_of(sh['fx']): cand.append((PRI[sh['fx']['type']], i))
    chosen = set(i for _, i in sorted(cand)[:2]) if not s_.get('strips') else set()
    strips = []; new = []; last_kept = -9
    for i, sh in enumerate(shots):
        if 'fx' in sh:
            fxs = sh['fx']
            if i in chosen:
                stp = strip_of(fxs); stp['line'] = sh['line']; strips.append(stp)
            if i != 0 and i - last_kept < 2: continue          # sentence stays on the previous picture (pace: a new picture about every 2 sentences)
            name = pick(pool, prev)
            if name is None:
                if i == 0: raise SystemExit('no picture for first shot of ' + s_['headline'])
                continue
            nsh = mk(name, prev); nsh['line'] = sh['line']; use[nsh['image']] += 1
            sh = nsh
        prev = sh.get('image'); last_kept = i; new.append(sh)
    s_['shots'] = new
    if strips: s_['strips'] = sorted(strips, key=lambda x: [t['line'] for t in shots].index(x['line'])); total_strips += len(strips)
# reuse limiter for real shots (qc_pre: no picture more than 6x)
cnt = collections.Counter()
for s_ in d['stories']:
    key = next((k for k in sorted(POOLS, key=len, reverse=True) if k in s_['headline']), None); pool = POOLS.get(key, ['tx', 'BRIEF', 'm3', 'hit'])
    for j, sh in enumerate(s_['shots']):
        if sh.get('image') and cnt[sh['image']] >= 6 and 'film' not in s_:
            name = min([n for n in pool + ALL if PIC[n][0] != sh['image'] and cnt[PIC[n][0]] < 6], key=lambda n: cnt[PIC[n][0]])
            ln = sh['line']; sh.clear(); sh.update(mk(name, None)); sh['line'] = ln
        if sh.get('image'): cnt[sh['image']] += 1
use = cnt
f = d['feature']
f['made'] = '2026-12-16'
f['facts_as_of'] = '2026-12-16 (interim agreement concluded in Miami 14 Dec US time; legal text and domestic procedures pending; Section 301 notice of 3 Dec; EU deal signing scheduled 16 Dec)'
f['theme'] = 'ಷೇರು ಮಾರುಕಟ್ಟೆ ಮತ್ತು ನಿಮ್ಮ ಹಣ: ವ್ಯಾಪಾರ ಒಪ್ಪಂದ'
f['status'] = 'built 16 Dec from the EN master english/features/3_india_us_trade_deal.json via common/special_adapt.py (same research and official media; graphic-card shots converted to pictures + data strips for the Kannada renderer) plus Kannada-only explainer, Karnataka, you, both-sides, glossary and recap chapters'
d['date_kn'] = 'ವಿಶೇಷ ವರದಿ'; d['byline'] = 'A Vijaymelpal Production'
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
words = sum(len(x['body'].split()) for x in d['stories'])
print('chapters', len(d['stories']), 'words', words, 'strips', total_strips, 'max use', max(use.values()), 'distinct', len(use))
