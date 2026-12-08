"""Official / official-origin pictures for ವಿಶೇಷ 2 (Iran war). Files live in kannada/pictures/iran_*.jpg (looked at 8 Dec 2026).
Licences: White House / State / DoD / US Navy / NASA = US-government public domain; PMO + MEA = GODL-India; khamenei.ir = CC BY 4.0;
IAEA Imagebank = CC BY 2.0/4.0 (credit shown on screen and in the YouTube description)."""
def m(key, credit): return {"image": f"pictures/iran_{key}.jpg", "credit": credit}
WH = "ಶ್ವೇತಭವನ • ಕಡತ ಚಿತ್ರ"
KH = "khamenei.ir (CC BY 4.0) • ಕಡತ ಚಿತ್ರ"
MEDIA = {
 'TRUMP': m('TRUMP', WH), 'TRUMP_BIBI': m('TRUMP_BIBI', WH), 'VANCE': m('VANCE', WH),
 'RUBIO': m('RUBIO', "ಅಮೆರಿಕ ವಿದೇಶಾಂಗ ಇಲಾಖೆ • ಕಡತ ಚಿತ್ರ"), 'HEGSETH': m('HEGSETH', "ಅಮೆರಿಕ ರಕ್ಷಣಾ ಇಲಾಖೆ • ಕಡತ ಚಿತ್ರ"),
 'PEZ': m('PEZ', KH), 'ALI_K': m('ALI_K', KH), 'MOJ': m('MOJ', KH),
 'ARAGH': m('ARAGH', "IAEA (CC BY 2.0) • ಕಡತ ಚಿತ್ರ (2021)"), 'GROSSI': m('GROSSI', "IAEA (CC BY 4.0)"),
 'HORMUZ_ISS': m('HORMUZ_ISS', "NASA • ಕಡತ ಚಿತ್ರ"), 'HORMUZ_MODIS': m('HORMUZ_MODIS', "NASA MODIS • ಕಡತ ಚಿತ್ರ"),
 'NAVY_DDG': m('NAVY_DDG', "ಅಮೆರಿಕ ನೌಕಾಪಡೆ • ಕಡತ ಚಿತ್ರ"), 'NAVY_MCM': m('NAVY_MCM', "ಅಮೆರಿಕ ನೌಕಾಪಡೆ • ಕಡತ ಚಿತ್ರ (2011)"),
 'MODI': m('MODI', "ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ • ಕಡತ ಚಿತ್ರ"), 'JAISH_A': m('JAISH_A', "ವಿದೇಶಾಂಗ ಸಚಿವಾಲಯ • ಕಡತ ಚಿತ್ರ"),
 'JAISH_B': m('JAISH_B', "ವಿದೇಶಾಂಗ ಸಚಿವಾಲಯ"), 'LPG': m('LPG', "ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ • ಕಡತ ಚಿತ್ರ (2016)"),
 'CM': m('CM', "ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ • ಕಡತ ಚಿತ್ರ (2014)"), 'RBI_CHART': m('RBI_CHART', "ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ ಆಫ್ ಇಂಡಿಯಾ"),
}

def x(name, ext, credit): return {"image": f"pictures/x_{name}.{ext}", "credit": credit}
CC_V, CC_P = "CENTCOM (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ", "CENTCOM (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
MEDIA.update({
 'TANKER_DEC6': x('TANKER_DEC6','mp4', "CENTCOM (ಎಕ್ಸ್) • ಡಿಸೆಂಬರ್ 6, ಟ್ಯಾಂಕರ್ ನಿಷ್ಕ್ರಿಯ"),
 'SEADRONE_DEC3': x('SEADRONE_DEC3','mp4', "CENTCOM (ಎಕ್ಸ್) • ಡಿಸೆಂಬರ್ 3, ಹೋರ್ಮುಜ್‌ನಲ್ಲಿ ಇರಾನಿ ಡ್ರೋನ್ ದೋಣಿ"),
 'SEADRONE_NOV30': x('SEADRONE_NOV30','mp4', "CENTCOM (ಎಕ್ಸ್) • ನವೆಂಬರ್ 30, ನೆಲಬಾಂಬ್ ಹಾಕುವ ದೋಣಿ"),
 'VESSEL_NOV26': x('VESSEL_NOV26','mp4', "CENTCOM (ಎಕ್ಸ್) • ನವೆಂಬರ್ 26, ದಿಗ್ಬಂಧನ ಮುರಿಯಲು ಯತ್ನ"),
 'PEZ_VID': x('PEZ_VID','mp4', "ಅಧ್ಯಕ್ಷ ಪೆಜೆಶ್ಕಿಯಾನ್ (ಎಕ್ಸ್) • ಡಿಸೆಂಬರ್ 6"),
 'RBI_MPC': x('RBI_MPC','mp4', "ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಎಕ್ಸ್) • ಡಿಸೆಂಬರ್ 4 ನೀತಿ ಪ್ರಕಟಣೆ"),
 'BUSH1': x('BUSH1','jpg',CC_P), 'BUSH2': x('BUSH2','jpg',CC_P), 'BUSH_MAINT': x('BUSH_MAINT','jpg',CC_P),
 'MAKIN1': x('MAKIN1','jpg',CC_P), 'MAKIN2': x('MAKIN2','jpg',CC_P), 'JPJ': x('JPJ','jpg',CC_P), 'COOK': x('COOK','jpg',CC_P),
 'GROWLER': x('GROWLER','jpg',CC_P), 'WAYNE1': x('WAYNE1','jpg',CC_P), 'WAYNE2': x('WAYNE2','jpg',CC_P),
 'RBI_RAJ1': x('RBI_RAJ1','jpg',"ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಎಕ್ಸ್) • ಗವರ್ನರ್ ಸಂಜಯ್ ಮಲ್ಹೋತ್ರಾ"), 'RBI_RAJ2': x('RBI_RAJ2','jpg',"ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಎಕ್ಸ್)"),
 'FACTCHECK': x('FACTCHECK','jpg',"CENTCOM (ಎಕ್ಸ್)"),
})
