import json,sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from src_6a import A, P
from src_6b import B
stories=[]
for (tag,place,hl,hls,stat,sl,facts,body,shots) in A+B:
    for ln,_ in shots:
        assert ln in body, (hl, ln)
    stories.append({"section":"ವಿಎನ್‌ಎನ್ ವಿಶೇಷ","tag":tag,"place":place,"headline":hl,"headline_spoken":hls,
      "stat":stat,"stat_label":sl,"icon":"parliament","facts":facts,"highlights":facts,"body":body,
      "source":"PIB/MoD official; reported proposal attributed; facts as of 6 Dec 2026",
      "shots":[{"line":ln,"image":P+c+".jpg","credit":"ಚಿತ್ರ ಕೃಪೆ: ವಿಎನ್‌ಎನ್ ಗ್ರಾಫಿಕ್ಸ್","textimg":True} for ln,c in shots]})
cfg={"channel":"ವಿಎನ್‌ಎನ್ ಕನ್ನಡ","channel_en":"VNN","byline":"A Vijaymelpal Production","date_kn":"ವಿಎನ್‌ಎನ್ ವಿಶೇಷ",
 "intro":"ವಿಎನ್‌ಎನ್ ಕನ್ನಡದ ವಿಶೇಷ ಕಾರ್ಯಕ್ರಮಕ್ಕೆ ಸ್ವಾಗತ. ಇಂದಿನ ವಿಷಯ: ಮೂರು ರಂಗ ಕಮಾಂಡ್‌ಗಳು, ಭಾರತದ ರಣತಂತ್ರದ ಹೊಸ ಅಧ್ಯಾಯ.",
 "outro":"ಇದು ವಿಎನ್‌ಎನ್ ಕನ್ನಡದ ವಿಶೇಷ. ಮುಂದಿನ ಸುದ್ದಿಗಳೊಂದಿಗೆ ಮತ್ತೆ ಬರುತ್ತೇವೆ. ನಮಸ್ಕಾರ.",
 "stories":stories,
 "feature":{"slot":6,"name":"theatre_commands","title_kn":"ಮೂರು ರಂಗ ಕಮಾಂಡ್‌ಗಳು: ಭಾರತದ ರಣತಂತ್ರದ ಹೊಸ ಅಧ್ಯಾಯ","series":"ವಿಎನ್‌ಎನ್ ವಿಶೇಷ – ರಣತಂತ್ರ",
  "theme":"defence","made":"2026-12-06","facts_as_of":"6 Dec 2026","active":True,"youtube":{}}}
json.dump(cfg,open("6_theatre_commands.json","w"),ensure_ascii=False,indent=1)
n=sum(len(s["body"]) for s in stories); print(len(stories),"chapters",n,"chars")
