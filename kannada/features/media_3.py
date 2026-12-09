"""Official media for ವಿಶೇಷ 3 (Census 2027). Reused unchanged from english/features/src_4_census.py (official X posts of PIB India,
Census India 2027, Narendra Modi, Amit Shah). URLs exactly as in the English JSON; credits translated (no "ಚಿತ್ರ ಕೃಪೆ:" prefix).
Looked at 9 Dec 2026 (frames/pictures downloaded and viewed): what each one really shows is noted beside it, used by line_audit_3.md."""
X = "https://pbs.twimg.com/media/{}?format=jpg&name=large"
P = "https://pbs.twimg.com/media/{}?format=png&name=large"
V = "https://video.twimg.com/amplify_video/{}"

PIB_P = "PIB ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
CEN_P = "ಸೆನ್ಸಸ್ ಇಂಡಿಯಾ 2027 (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
MODI_P = "ನರೇಂದ್ರ ಮೋದಿ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"

MEDIA = {
    # PM Modi fills his own household details on a tablet with Census officials (1 Apr 2026)
    "MODI1": {"image": X.format("HE00S1nbkAAsbnA"), "credit": MODI_P},
    # PM Modi receives a memento from the Census team after self-enumeration
    "MODI2": {"image": X.format("HE00UcZbwAAX3rK"), "credit": MODI_P},
    # PIB card: Cabinet approves Census 2027, Rs 11,718.24 crore, two phases, caste data in phase two (12 Dec 2025)
    "SHAH_CAB": {"image": X.format("G7-o3diagAQsCr-"), "credit": "ಅಮಿತ್ ಶಾ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ", "textimg": True},
    # New India Samachar cover (PIB): 'Census Fostering Progress of the Nation', data lays the foundation for policies
    "PIB_PREP": {"image": P.format("HI0k9KPbEAAc77H"), "credit": PIB_P, "textimg": True},
    # President Murmu with Home Secretary / Registrar General at self-enumeration (1 Apr 2026)
    "CARDS1": {"image": P.format("HE4FK9Fa0AA5DpP"), "credit": PIB_P, "textimg": True},
    # second dignitary hands over / receives the self-enumeration tablet with the Registrar General (1 Apr 2026)
    "CARDS2": {"image": P.format("HE4FLhHaAAAmiwX"), "credit": PIB_P, "textimg": True},
    # PM Modi with the Census team and a memento
    "CARDS3": {"image": P.format("HE4FM4GbwAAe48X"), "credit": PIB_P, "textimg": True},
    # PIB 'Today in Parliament' graphic (Parliament hall, 9 Dec 2025 answer on census technology)
    "PIB_TECH": {"image": X.format("G7uhA5pbEAA6D_K"), "credit": PIB_P, "textimg": True},
    # Gazette of India 30 Oct 2026: Phase II dates for all states except Manipur, Goa, UP, Punjab, Uttarakhand, snow-bound areas
    "PHASE2_NOTIF": {"image": X.format("HV5F2QZbkAAti3o"), "credit": CEN_P, "textimg": True},
    # PIB card 16 Nov 2026: self-enumeration for Phase II commences in Goa, Punjab, UP, non-snow-bound Uttarakhand
    "PHASE2_SELF": {"image": X.format("HXQMHB4aUAASB_G"), "credit": PIB_P, "textimg": True},
    # PIB card 2 Dec 2026: field operation for population enumeration commences in the same four states
    "PHASE2_FIELD": {"image": X.format("HYge6UubkAAg6k0"), "credit": "PIB ಇಂಡಿಯಾ (ಎಕ್ಸ್)", "textimg": True},
    # Gazette 14 Aug 2026 page 1: the 40-question notification, items 1-6
    "Q1": {"image": X.format("HPqR0noaIAAGk9U"), "credit": CEN_P, "textimg": True},
    # Gazette page 2: items 7-37 (Hindi)
    "Q2": {"image": X.format("HPqR2VNaoAAbaaT"), "credit": CEN_P, "textimg": True},
    # Gazette page 3: items 38-40 (Hindi) and the English list items 1-23
    "Q3": {"image": X.format("HPqR43VbAAA9qbn"), "credit": CEN_P, "textimg": True},
    # Gazette 3 Aug 2026: snow-bound areas population enumeration 1-30 Sep 2026, self-enumeration 17-31 Aug
    "NOTIF_AUG": {"image": X.format("HO0DhrubMAAZrOZ"), "credit": CEN_P, "textimg": True},
    # Census India official campaign film (17 Nov 2026): self-enumeration 16-30 Nov and field enumeration 1 Dec - 4 Jan dates
    "FILM_NATION": {"image": V.format("2122591486151917568/vid/avc1/1920x1080/OE-QsFs652CYDS26.mp4"), "credit": "ಸೆನ್ಸಸ್ ಇಂಡಿಯಾ 2027 (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"},
    # Prime Minister at the Red Fort, Independence Day (15 Aug 2026), clip shared by Census India 2027
    "FILM_REDFORT": {"image": V.format("2088544616241041408/vid/avc1/1920x1080/cMHf-DTgXv8UoSyF.mp4"), "credit": "ಸೆನ್ಸಸ್ ಇಂಡಿಯಾ 2027 (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"},
    # PIB explainer on self-enumeration (6 Apr 2026, vertical)
    "FILM_SELFENUM": {"image": V.format("2041098833925664768/vid/avc1/1080x1920/kgwglAbCProBbqpM.mp4"), "credit": "PIB ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"},
    # PIB press briefing with slides: background, administrative set-up, reference date and phases (30 Mar 2026)
    "PIB_EXPLAINER": {"image": V.format("2038517383430860800/vid/avc1/1920x1080/z9y_DPm8GC3-U2wa.mp4"), "credit": "PIB ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"},
}
