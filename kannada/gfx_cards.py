from PIL import Image, ImageDraw, ImageFont
import os; U=os.path.dirname(os.path.abspath(__file__))+'/'
NAVY=(10,22,48); NAVY2=(18,36,74); GOLD=(245,196,66); WHITE=(255,255,255); MUTE=(190,200,225); RED=(226,60,70)
def KF(s): return ImageFont.truetype(U+'fonts/NotoSansKannada-700.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def LF(s): return ImageFont.truetype((lambda p: p if os.path.exists(p) else U+'fonts/inter-latin-800-normal.ttf')('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'),s)
def runs(t):
    out=[];cur='';kn=None
    for ch in t:
        k=('ಀ'<=ch<='೿')
        if ch==' ' or kn is None or k==kn:
            cur+=ch
            if kn is None and ch!=' ': kn=k
        else: out.append((cur,kn)); cur=ch; kn=k
    out.append((cur,kn if kn is not None else True)); return out
def fnt(k,s): return KF(s) if k else LF(int(s*0.95))
def tw(d,t,s): return sum(d.textlength(x,font=fnt(k,s)) for x,k in runs(t))
def text(d,x,top,t,s,fill=WHITE,anchor='l'):
    # Vijay 28 Nov 18:34: Kannada letters and digits on ONE common baseline (anchor 'ls')
    w=tw(d,t,s); base=top+int(s*0.95)
    if anchor=='m': x-=w/2
    if anchor=='r': x-=w
    for x_,k in runs(t):
        f=fnt(k,s); d.text((x,base),x_,font=f,fill=fill,anchor='ls'); x+=d.textlength(x_,font=f)
def card(name,title,items,src=None,sub=None):
    # 8 Dec 2026 (Vijay): NEVER use this as a bulletin/live shot – full-screen boxed cards are banned there. Numbers go in story["strips"]
    # (bottom blocks over the playing picture, make_bulletin.strip_layer). card() stays only for thumbnails and natively vertical Reels/Shorts.
    W,H=1920,1080; im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im)
    for x in range(0,W,60): d.line((x,0,x,H),fill=(16,30,62))
    for y in range(0,H,60): d.line((0,y,W,y),fill=(16,30,62))
    d.rectangle((0,0,W,12),fill=GOLD)
    s0=64 if tw(d,title,64)<W-160 else int(64*(W-160)/tw(d,title,64))
    text(d,W/2,140,title,s0,WHITE,'m')
    if sub: text(d,W/2,250,sub,40,MUTE,'m')
    n=len(items); bw=min(760,(W-200-(n-1)*60)//n); x0=(W-(n*bw+(n-1)*60))/2
    for i,(big,lab,col) in enumerate(items):
        x=x0+i*(bw+60); d.rounded_rectangle((x,380,x+bw,820),28,fill=NAVY2,outline=col,width=6)
        s=150 if tw(d,big,150)<bw-60 else int(150*(bw-60)/tw(d,big,150))
        text(d,x+bw/2,600-int(s*0.95)-10,big,s,col,'m')
        words=lab.split(' '); lines=['']
        for w_ in words:
            if tw(d,(lines[-1]+' '+w_).strip(),44)>bw-60: lines.append(w_)
            else: lines[-1]=(lines[-1]+' '+w_).strip()
        for j,l in enumerate(lines[:2]): text(d,x+bw/2,660+j*62,l,44,WHITE,'m')
    text(d,60,975,'ವಿಎನ್‌ಎನ್ ಗ್ರಾಫಿಕ್ಸ್',30,GOLD)
    im.save(os.path.join(U,'pictures',name),quality=92)
# usage: from gfx_cards import card; card("vn_<topic>_v1.jpg", title, [(big, label, GOLD|WHITE|RED), ...], None, subtitle)
