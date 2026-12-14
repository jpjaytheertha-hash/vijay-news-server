"""Official pictures for ವಿಶೇಷ 1 (Agnipath second tour of duty). Collected 14 Dec 2026 from official X accounts
(ADGPI @adgpi, IAF @IAF_MCC, Navy @indiannavy, Rajnath Singh @rajnathsingh, HQ IDS @HQ_IDS_India, PIB @PIB_India, HAL @HALHQBLR).
Every picture was looked at on a contact sheet on 14 Dec 2026; see line_audit_1.md for weak (nearest-picture) lines."""
X = "https://pbs.twimg.com/{}?format=jpg&name=large"
def m(code, credit, text=False):
    path = code if "/" in code else "media/" + code
    d = {"image": X.format(path), "credit": credit}
    if text: d["textimg"] = True
    return d
ARMY = "ಎಡಿಜಿ ಪಿಐ – ಭಾರತೀಯ ಸೇನೆ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
IAF = "ಭಾರತೀಯ ವಾಯುಪಡೆ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
NAVY = "ಭಾರತೀಯ ನೌಕಾಪಡೆ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
RAJ = "ರಾಜನಾಥ್ ಸಿಂಗ್ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
IDS = "ಎಚ್‌ಕ್ಯೂ ಐಡಿಎಸ್ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
PIB = "ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
HAL = "ಎಚ್‌ಎಎಲ್ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
MEDIA = {
 # Army photos
 'A1': m("HB90MYVawAAo1ht", ARMY), 'A3': m("G5soj4racAEjqsj", ARMY), 'A10': m("FpAIVy2X0AAnIAT", ARMY),
 'A19': m("Fy1H7KZakAABIXa", ARMY), 'A20': m("GECO8WsXEAA0dtP", ARMY), 'A21': m("FnTPHLkXEAEgHjX", ARMY),
 'A25': m("GDKKhm8bwAAyZ0n", ARMY), 'A26': m("GdXKw3MaoAAFDfS", ARMY), 'A27': m("FpU-9PoX0AARY55", ARMY),
 'A29': m("FnuFyexWIAQvfj-", ARMY), 'A30': m("Fy1IVT4aMAM4SZd", ARMY), 'A32': m("GlQ7ofza4AIB-AI", ARMY),
 'A34': m("FmljN9nX0AEc15s", ARMY), 'A36': m("FjxOGxPWQAAUJU5", ARMY), 'A45': m("Fqh4yeyaQAAlHdh", ARMY),
 'A6': m("HS0Aja0boAAM_1F", ARMY),
 # Army information cards (their own text, shown whole)
 'T12': m("FVQokutXoAAXSrC", ARMY, True),   # Agnipath selection criteria and enrolment (age 17.5-21, 4 years)
 'T16': m("FVM5j6JagAA3Ztp", ARMY, True),   # Agnipath scheme: pay 30,000-40,000, Seva Nidhi, Rs 48 lakh cover
 'T17': m("FVXGfZsXoAMoJ9d", ARMY, True),   # Terms of service
 'T31': m("FoS4p55X0AAH6hT", ARMY, True),   # New recruitment procedure, 7 steps
 'T14': m("FpyFoTFWAAAJwyu", ARMY, True),   # Be an Agniveer poster
 # IAF
 'I1': m("HWDVbGLbgAAtqxU", IAF), 'I3': m("HWl9HDYbMAAjuPj", IAF), 'I21': m("FsUCYilXwAA6_Wp", IAF),
 'I6': m("ext_tw_video_thumb/1816858948709892096/pu/img/R5x33klkB3vbwxS_", IAF),
 # Navy
 'N5': m("amplify_video_thumb/2121586070601252864/img/gSwMWNbaO8COeaEI", NAVY), 'N7': m("HKGMDaSaQAAfcCc", NAVY),
 'N14': m("HD1oftSakAAlI4H", NAVY, True), 'N17': m("ext_tw_video_thumb/1822477658183131137/pu/img/qTKSOO_3yV0TOD2c", NAVY),
 'N21': m("G_wXTMXbYAAPJTx", NAVY),
 # Rajnath Singh
 'R6': m("HZVd9S_aYAAGfm0", RAJ), 'R9': m("HY7YD0kaUAAsg6p", RAJ), 'R15': m("HW6bxUPboAAiiKI", RAJ),
 # HQ IDS
 'C6': m("HZPXhjpbEAA4gwb", IDS), 'C7': m("HZApV2yaMAA-L7W", IDS), 'C10': m("HZAsSnPaQAEytCY", IDS),
 # PIB
 'P1': m("HZPaaBHbIAAQkYy", PIB),
 # HAL
 'H0': m("HNwaJqQbMAA69UD", HAL), 'H8': m("Fs9JY8VXgAUtbq8", HAL), 'H2': m("GJvs9nDW0AA7NJa", HAL),
 # second ADGPI pull (14 Dec): drone / technology / training / formations
 'D5': m("HZRdhA_bEAAGNC5", ARMY), 'D6': m("G1Hxr0jWYAAZREw", ARMY), 'D7': m("HUWYHSwasAAHEX7", ARMY), 'D8': m("HFmDYhXb0AAFpid", ARMY),
 'D14': m("HLvvd2GbIAA7AyA", ARMY), 'D16': m("HAjUOwVbIAAtiQD", ARMY), 'D17': m("HICLbUgawAAQtE3", ARMY), 'D1': m("HXc471AbQAAB-qd", ARMY),
 'D0': m("FnybkHbacAAIhpZ", ARMY),
}
