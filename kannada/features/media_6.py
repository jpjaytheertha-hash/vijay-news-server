"""Official media for ವಿಶೇಷ 6 (NavIC). All URLs are the official X photos/videos already used in english/features/12_navic.json
(ISRO, ANI-relayed ISRO video, Dr Jitendra Singh, PM Modi, Indian Army/IAF, Dept of Fisheries). Looked at 9 Dec 2026."""
P = "https://pbs.twimg.com/media/"
V = "https://video.twimg.com/amplify_video/"
def p(code, credit): return {"image": f"{P}{code}?format=jpg&name=large", "credit": credit}
def v(path, credit): return {"image": f"{V}{path}", "credit": credit}
MEDIA = {
 'PAD':    p('HV5YvqkaoAAQ4Da', "ಇಸ್ರೋ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'SATR':   p('HVyujkhaUAA2_mT', "ಇಸ್ರೋ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'MCTRL':  p('F4dVLkJakAA5UcQ', "ನರೇಂದ್ರ ಮೋದಿ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'MSAT':   p('F4dVJ--a0AAqFN0', "ನರೇಂದ್ರ ಮೋದಿ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'MWOM':   p('F4dVWBQbYAEDUx8', "ನರೇಂದ್ರ ಮೋದಿ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'ARMY':   p('Gwxp6HobkAAHTOO', "ಭಾರತೀಯ ಸೇನೆ ADGPI (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'IAF1':   {**p('E7MkmQmVcAALVm5', "ಭಾರತೀಯ ವಾಯುಪಡೆ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"), 'textimg': True},
 'IAF2':   {**p('FYj9UM2akAEdYnj', "ಭಾರತೀಯ ವಾಯುಪಡೆ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"), 'textimg': True},
 'FISH1':  p('GgcL2VhWYAA-J4x', "ಮೀನುಗಾರಿಕೆ ಇಲಾಖೆ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'FISH2':  p('GgcL2VhXoAAXDYV', "ಮೀನುಗಾರಿಕೆ ಇಲಾಖೆ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'N02A':   p('GibJjCBaYAEhpk4', "ಇಸ್ರೋ (ಎಕ್ಸ್) • ಎನ್‌ವಿಎಸ್-02 ಉಡಾವಣೆ, ಕಡತ ಚಿತ್ರ"),
 'N02B':   p('GibJjCIbwAAfK6j', "ಇಸ್ರೋ (ಎಕ್ಸ್) • ಎನ್‌ವಿಎಸ್-02 ಉಡಾವಣೆ, ಕಡತ ಚಿತ್ರ"),
 'TOWERS': p('HVtejjvaoAATljZ', "ಇಸ್ರೋ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'PAD2':   p('HVvIDufbQAA0deW', "ಇಸ್ರೋ (ಎಕ್ಸ್) • ಕಡತ ಚಿತ್ರ"),
 'VL':     v('2116238835558559744/vid/avc1/1918x1080/qMzv2efrRRKzoB8d.mp4', "ಡಾ. ಜಿತೇಂದ್ರ ಸಿಂಗ್ (ಎಕ್ಸ್) • ಇಸ್ರೋ ಉಡಾವಣೆ ವಿಡಿಯೋ"),
 'VMC':    v('2116239513941147648/vid/avc1/1024x576/dklSWfMzfr1IQ1Fu.mp4', "ಎಎನ್‌ಐ (ಎಕ್ಸ್) • ಇಸ್ರೋ ವಿಡಿಯೋ"),
 'VI':     v('2116354850548224000/vid/avc1/848x478/me3sfb1ggQGg-sF2.mp4', "ಇಸ್ರೋ (ಎಕ್ಸ್) • ಕಡತ ವಿಡಿಯೋ"),
 'VC':     v('2116240203027480576/vid/avc1/1024x576/pNbqQmTZ2_RvpFv9.mp4', "ಎಎನ್‌ಐ (ಎಕ್ಸ್) • ಇಸ್ರೋ ವಿಡಿಯೋ"),
 'VCH':    v('2116253151275945984/vid/avc1/1280x720/d3vTMvI4rwx4d1mK.mp4', "ನ್ಯೂಸ್ ಅರೇನಾ ಇಂಡಿಯಾ (ಎಕ್ಸ್) • ಇಸ್ರೋ ಪತ್ರಿಕಾಗೋಷ್ಠಿ ವಿಡಿಯೋ"),
}
