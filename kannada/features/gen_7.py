import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src_7 import CH, P
stories=[]
for (tag,place,hl,hls,stat,sl,facts,body,shots) in CH:
    stories.append({"section":"ವಿಎನ್‌ಎನ್ ವಿಶೇಷ","tag":tag,"place":place,"headline":hl,"headline_spoken":hls,"stat":stat,"stat_label":sl,
      "icon":"sports","facts":facts,"highlights":facts,"body":body,"source":"FIDE, worldchess.com, Deccan Herald, Outlook, Wikipedia; facts as of 6 Dec 2026 (after game 10)",
      "shots":[{"line":ln,"image":P+c+".jpg","credit":"ಚಿತ್ರ ಕೃಪೆ: ವಿಎನ್‌ಎನ್ ಗ್ರಾಫಿಕ್ಸ್","textimg":True} for ln,c in shots]})
cfg={"channel":"ವಿಎನ್‌ಎನ್ ಕನ್ನಡ","channel_en":"VNN","byline":"A Vijaymelpal Production","date_kn":"ವಿಎನ್‌ಎನ್ ವಿಶೇಷ",
 "intro":"ವಿಎನ್‌ಎನ್ ಕನ್ನಡದ ವಿಶೇಷ ಕಾರ್ಯಕ್ರಮಕ್ಕೆ ಸ್ವಾಗತ. ಇಂದಿನ ವಿಷಯ: ವಿಶ್ವ ಚೆಸ್ ಚಾಂಪಿಯನ್‌ಶಿಪ್, ಗುಕೇಶ್ ಅವರ ಅತಿ ದೊಡ್ಡ ಹೋರಾಟ.",
 "outro":"ಇದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡದ ವಿಶೇಷ. ಹೊಸ ಫಲಿತಾಂಶಗಳೊಂದಿಗೆ ಮತ್ತೆ ಬರುತ್ತೇವೆ. ನಮಸ್ಕಾರ.",
 "stories":stories,
 "feature":{"slot":8,"name":"gukesh_defence","title_kn":"ಗುಕೇಶ್ ಪಟ್ಟ ಉಳಿಸಿಕೊಳ್ಳುವರೇ? ವಿಶ್ವ ಚೆಸ್ ಚಾಂಪಿಯನ್‌ಶಿಪ್ 2026","series":"ವಿಎನ್‌ಎನ್ ವಿಶೇಷ – ಟ್ರೆಂಡಿಂಗ್","theme":"sports",
  "made":"2026-12-07","facts_as_of":"6 Dec 2026 (after game 10: draw, 43 moves, 6-4)","min_s":540,"active":True,"youtube":{}}}
json.dump(cfg,open("8_gukesh_defence.json","w"),ensure_ascii=False,indent=1)
print(len(stories),sum(len(s["body"]) for s in stories))
