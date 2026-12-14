"""Official / official-origin media for ವಿಶೇಷ 7 (RBI repo-rate hike). ORIGINAL media only: RBI, NSE, PIB official X posts and the
RBI Governor's own 4 Dec 2026 statement video (RBI official YouTube channel). Collected 14 Dec 2026; every picture looked at on a contact sheet.
No VNN cards, no stock, no AI."""
def m(f, credit, text=False):
    d = {"image": f"pictures/{f}", "credit": credit}
    if text: d["textimg"] = True
    return d
RBI = "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
RBIV = "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"
NSE = "ಎನ್‌ಎಸ್‌ಇ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"
PIB = "ಪಿಐಬಿ ಇಂಡಿಯಾ (ಎಕ್ಸ್)"
MEDIA = {
 'GOVF1': m('x_RBI_GOVF1.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 'GOVF2': m('x_RBI_GOVF2.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 'GOVF3': m('x_RBI_GOVF3.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 'GOVF4': m('x_RBI_GOVF4.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 'GOVF5': m('x_RBI_GOVF5.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 'GOVF6': m('x_RBI_GOVF6.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 'GOVF7': m('x_RBI_GOVF7.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 'GOVF8': m('x_RBI_GOVF8.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಗವರ್ನರ್ ಹೇಳಿಕೆ, ಡಿಸೆಂಬರ್ 4"),
 # Governor's own statement, 4 Dec 2026 (1280x720, original English speech) - used as film() clips with its own sound
 'GOV': {"image": "pictures/x_RBI_GOV_STATEMENT.mp4", "credit": "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಯೂಟ್ಯೂಬ್) • ಡಿಸೆಂಬರ್ 4 ಗವರ್ನರ್ ಹೇಳಿಕೆ"},
 'MPC': m('x_RBI_MPC.mp4', "ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ (ಎಕ್ಸ್) • ಡಿಸೆಂಬರ್ 4 ನೀತಿ ಪ್ರಕಟಣೆ"),
 'EXPL': m('x_RBI_MPC_EXPLAINER.mp4', RBIV + " • ನೀತಿ ಸಾರಾಂಶ"),
 # RBI photos (Governor at official events 5 and 11 Dec 2026)
 'RAJ1': m('x_RBI_RAJ1.jpg', RBI + " • ಗವರ್ನರ್ ಸಂಜಯ್ ಮಲ್ಹೋತ್ರಾ"),
 'RAJ2': m('x_RBI_RAJ2.jpg', RBI + " • ರಾಜಸ್ಥಾನ, ಡಿಸೆಂಬರ್ 5"),
 'RAJ3': m('x_RBI_RAJASTHAN2.jpg', RBI + " • ಹಣಕಾಸು ಸೇರ್ಪಡೆ ಅಭಿಯಾನ"),
 'SG1': m('x_RBI_SINGAPORE1.jpg', RBI + " • ಸಿಂಗಾಪುರ, ಡಿಸೆಂಬರ್ 11"),
 'SG2': m('x_RBI_SINGAPORE2.jpg', RBI + " • ಸಿಂಗಾಪುರ, ವಿದೇಶಿ ಹೂಡಿಕೆದಾರರೊಂದಿಗೆ ಸಭೆ"),
 'DIGI': m('x_RBI_DIGITAL_LENDING.jpg', RBI + " • ಡಿಜಿಟಲ್ ಸಾಲ", True),
 'FAKE': m('x_RBI_FRAUD_NOTICE.jpg', RBI + " • ಎಚ್ಚರಿಕೆ ಸಂದೇಶ", True),
 'MPR': m('iran_RBI_CHART.jpg', "ಭಾರತೀಯ ರಿಸರ್ವ್ ಬ್ಯಾಂಕ್ • ಬೆಳವಣಿಗೆ ಮತ್ತು ಹಣದುಬ್ಬರ ಅಂದಾಜು", True),
 # NSE (official X)
 'NSE1': m('x_NSE_BULL1.jpg', NSE), 'NSE2': m('x_NSE_BULL2.jpg', NSE), 'NSE3': m('x_NSE_CONCLAVE.jpg', NSE),
 'NSE4': m('x_NSE_FLOOR.jpg', NSE), 'NSE5': m('x_NSE_IUKFP.jpg', NSE + " • ಭಾರತ–ಬ್ರಿಟನ್ ಹಣಕಾಸು ಸಂವಾದ"),
 'NIFTY': m('x_NSE_NIFTY_UPDATE.jpg', "ಎನ್‌ಎಸ್‌ಇ (ಎಕ್ಸ್) • ದೈನಂದಿನ ಮಾರುಕಟ್ಟೆ ಅಪ್‌ಡೇಟ್", True),
 'GAIN': m('x_NSE_TOPGAINERS.jpg', "ಎನ್‌ಎಸ್‌ಇ (ಎಕ್ಸ್) • ದೈನಂದಿನ ಮಾರುಕಟ್ಟೆ ಅಪ್‌ಡೇಟ್", True),
 'LOSE': m('x_NSE_TOPLOSERS.jpg', "ಎನ್‌ಎಸ್‌ಇ (ಎಕ್ಸ್) • ದೈನಂದಿನ ಮಾರುಕಟ್ಟೆ ಅಪ್‌ಡೇಟ್", True),
 # PIB / MoSPI inflation graphics
 'CPI_OCT': m('x_PIB_CPI_OCT26.jpg', PIB + " • ಅಕ್ಟೋಬರ್ ಹಣದುಬ್ಬರ", True),
 'CPI_NOV': m('pib_cpi_nov26_chart.png', PIB + " • ನವೆಂಬರ್ ಹಣದುಬ್ಬರ", True),
 'CPI_DIV': m('pib_cpi_nov26_divisions.png', PIB + " • ನವೆಂಬರ್ ಹಣದುಬ್ಬರ, ವಿಭಾಗವಾರು", True),
 'WPI': m('x_PIB_WPI_NOV26.jpg', PIB + " • ಸಗಟು ಬೆಲೆ ಸೂಚ್ಯಂಕ", True),
}
