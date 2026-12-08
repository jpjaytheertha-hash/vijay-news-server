"""Official / official-origin pictures for ವಿಶೇಷ 2 (Iran war). Files live in kannada/pictures/iran_*.jpg (looked at 8 Dec 2026).
Licences: White House / State / DoD / US Navy / NASA = US-government public domain; PMO + MEA = GODL-India; khamenei.ir = CC BY 4.0;
IAEA Imagebank = CC BY 2.0/4.0 (credit shown on screen and in the YouTube description)."""
def m(key, credit): return {"image": f"pictures/iran_{key}.jpg", "credit": credit}
WH = "ಚಿತ್ರ ಕೃಪೆ: ಶ್ವೇತಭವನ • ಕಡತ ಚಿತ್ರ"
KH = "ಚಿತ್ರ ಕೃಪೆ: khamenei.ir (CC BY 4.0) • ಕಡತ ಚಿತ್ರ"
MEDIA = {
 'TRUMP': m('TRUMP', WH), 'TRUMP_BIBI': m('TRUMP_BIBI', WH), 'VANCE': m('VANCE', WH),
 'RUBIO': m('RUBIO', "ಚಿತ್ರ ಕೃಪೆ: ಅಮೆರಿಕ ವಿದೇಶಾಂಗ ಇಲಾಖೆ • ಕಡತ ಚಿತ್ರ"), 'HEGSETH': m('HEGSETH', "ಚಿತ್ರ ಕೃಪೆ: ಅಮೆರಿಕ ರಕ್ಷಣಾ ಇಲಾಖೆ • ಕಡತ ಚಿತ್ರ"),
 'PEZ': m('PEZ', KH), 'ALI_K': m('ALI_K', KH), 'MOJ': m('MOJ', KH),
 'ARAGH': m('ARAGH', "ಚಿತ್ರ ಕೃಪೆ: IAEA (CC BY 2.0) • ಕಡತ ಚಿತ್ರ (2021)"), 'GROSSI': m('GROSSI', "ಚಿತ್ರ ಕೃಪೆ: IAEA (CC BY 4.0)"),
 'HORMUZ_ISS': m('HORMUZ_ISS', "ಚಿತ್ರ ಕೃಪೆ: NASA • ಕಡತ ಚಿತ್ರ"), 'HORMUZ_MODIS': m('HORMUZ_MODIS', "ಚಿತ್ರ ಕೃಪೆ: NASA MODIS • ಕಡತ ಚಿತ್ರ"),
 'NAVY_DDG': m('NAVY_DDG', "ಚಿತ್ರ ಕೃಪೆ: ಅಮೆರಿಕ ನೌಕಾಪಡೆ • ಕಡತ ಚಿತ್ರ"), 'NAVY_MCM': m('NAVY_MCM', "ಚಿತ್ರ ಕೃಪೆ: ಅಮೆರಿಕ ನೌಕಾಪಡೆ • ಕಡತ ಚಿತ್ರ (2011)"),
 'MODI': m('MODI', "ಚಿತ್ರ ಕೃಪೆ: ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ • ಕಡತ ಚಿತ್ರ"), 'JAISH_A': m('JAISH_A', "ಚಿತ್ರ ಕೃಪೆ: ವಿದೇಶಾಂಗ ಸಚಿವಾಲಯ • ಕಡತ ಚಿತ್ರ"),
 'JAISH_B': m('JAISH_B', "ಚಿತ್ರ ಕೃಪೆ: ವಿದೇಶಾಂಗ ಸಚಿವಾಲಯ"), 'LPG': m('LPG', "ಚಿತ್ರ ಕೃಪೆ: ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ • ಕಡತ ಚಿತ್ರ (2016)"),
 'CM': m('CM', "ಚಿತ್ರ ಕೃಪೆ: ಪ್ರಧಾನಿ ಕಾರ್ಯಾಲಯ • ಕಡತ ಚಿತ್ರ (2014)"), 'RBI_CHART': m('RBI_CHART', "ಚಿತ್ರ ಕೃಪೆ: ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ ಆಫ್ ಇಂಡಿಯಾ"),
}
