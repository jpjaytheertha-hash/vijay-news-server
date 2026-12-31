import math, random, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np
R='/home/claude/vijay-news-server/'
W,H=1920,1080; FPS=25; DUR=10.0; N=int(FPS*DUR)
OPAQUE = (sys.argv[1]!='alpha') if len(sys.argv)>1 else True
KN=R+'kannada/fonts/NotoSansKannada-700.ttf'; LAT8=R+'kannada/fonts/inter-latin-800-normal.ttf'; LAT6=R+'kannada/fonts/inter-latin-600-normal.ttf'
def clear(w,h): return Image.new('RGBA',(w,h),(0,0,0,0))
def grad(w,h,top,bot):
    a=np.linspace(0,1,h)[:,None,None]; t=np.array(top)[None,None,:]; b=np.array(bot)[None,None,:]
    arr=(t*(1-a)+b*a)*np.ones((1,w,1)); arr=np.dstack([arr,np.full((h,w),255)]).astype('uint8'); return Image.fromarray(arr,'RGBA')
# ---------- 3D text assets
TW,TH=1500,620
m=Image.new('L',(TW,TH),0); d=ImageDraw.Draw(m)
f1=ImageFont.truetype(KN,118,layout_engine=ImageFont.Layout.RAQM); f2=ImageFont.truetype(LAT8,330)
t1='ಹೊಸ ವರ್ಷದ ಶುಭಾಶಯಗಳು'; t2='2027'
b1=d.textbbox((0,0),t1,font=f1); b2=d.textbbox((0,0),t2,font=f2)
d.text(((TW-(b1[2]-b1[0]))/2-b1[0],40-b1[1]),t1,font=f1,fill=255)
d.text(((TW-(b2[2]-b2[0]))/2-b2[0],220-b2[1]),t2,font=f2,fill=255)
face=Image.composite(grad(TW,TH,(255,246,190),(232,160,20)),clear(TW,TH),m)
edge=ImageChops.subtract(m,m.filter(ImageFilter.MinFilter(7)))
face=Image.alpha_composite(face,Image.composite(Image.new('RGBA',(TW,TH),(255,255,255,210)),clear(TW,TH),edge))
side=Image.composite(Image.new('RGBA',(TW,TH),(150,90,8,255)),clear(TW,TH),m)
glow=Image.composite(Image.new('RGBA',(TW,TH),(255,190,60,255)),clear(TW,TH),m).filter(ImageFilter.GaussianBlur(30))
# ---------- logo
lg=Image.open(R+'branding/vnn/out/vnn_kannada/vnn_kannada_lockup_dark_transparent.png').convert('RGBA')
LW=640; lg=lg.resize((LW,int(lg.height*LW/lg.width)),Image.LANCZOS)
lglow=Image.new('RGBA',lg.size,(255,255,255,0)); lglow.putalpha(lg.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda p:int(p*.5)))
# ---------- production line
PL='A VIJAY MELPAL PRODUCTION'; fP=ImageFont.truetype(LAT6,46)
def prod_layer(p):
    """p in 0..1 : letters reveal left->right, tracking wide"""
    L=Image.new('RGBA',(1500,90),(0,0,0,0)); dd=ImageDraw.Draw(L)
    track=14; widths=[dd.textlength(c,font=fP)+track for c in PL]; tot=sum(widths); x=(1500-tot)/2
    n=len(PL)
    for i,c in enumerate(PL):
        u=min(1,max(0,p*(n+6)-i)/6.0)
        if u>0:
            yo=int((1-u)*22); col=(245,183,10,int(255*u)) if c!=' ' else (0,0,0,0)
            dd.text((x,20+yo),c,font=fP,fill=col)
        x+=widths[i]
    return L
# ---------- fireworks
random.seed(11)
bursts=[]
for k in range(22):
    t0=0.9+k*0.4+random.random()*0.2; cx=random.choice([random.randint(180,620),random.randint(1300,1760),random.randint(620,1300)]); cy=random.randint(160,520)
    col=random.choice([(255,210,90),(255,110,110),(120,200,255),(140,255,170),(255,160,230),(255,245,200)])
    parts=[(random.random()*6.283,random.uniform(120,430)) for _ in range(70)]
    bursts.append((t0,cx,cy,col,parts))
stars=[(random.randint(0,W),random.randint(0,H),random.random()*6.28,random.uniform(.4,1)) for _ in range(120)]
random.seed(5)
RC=[(225,29,46),(245,183,10),(40,110,255),(255,255,255),(60,220,140),(255,110,200)]
ribbons=[(random.randint(60,1860),random.uniform(0.8,6.5),random.random()*6.28,random.choice(RC),random.uniform(190,330),random.uniform(30,70)) for _ in range(30)]
def ease_back(t): c1=1.70158;c3=c1+1; return 1+c3*(t-1)**3+c1*(t-1)**2
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def theta(t):
    if t<2.8: return (math.pi)*(1-ease_back(max(0,(t-1.3))/1.5)) if t>=1.3 else math.pi
    if t<8.3: return 0.15*math.sin((t-2.8)*1.7)
    if t<9.2: u=(t-8.3)/0.9; return -(math.pi/2)*u*u*(3-2*u)
    return -math.pi/2
os.makedirs('f2',exist_ok=True)
bg0=grad(W,H,(6,12,34),(16,36,82))
vign=Image.new('L',(W,H),0); ImageDraw.Draw(vign).ellipse([-300,-250,W+300,H+250],fill=255); vign=vign.filter(ImageFilter.GaussianBlur(220))
bgfinal=bg0.copy(); dark=Image.new('RGBA',(W,H),(0,0,0,255)); bgfinal=Image.composite(bgfinal,dark,vign)
DEPTH=18
for n in range(N):
    t=n/FPS
    fade_out=1 if t<9.3 else max(0,(10.0-t)/0.7)
    cv=bgfinal.copy() if OPAQUE else clear(W,H)
    spark=clear(W,H); sd=ImageDraw.Draw(spark)
    for (x,y,ph,sz) in stars:
        k=0.5+0.5*math.sin(t*2.2+ph)
        sd.ellipse([x-1.5*sz,y-1.5*sz,x+1.5*sz,y+1.5*sz],fill=(255,255,255,int(150*k*sz)))
    for (t0,cx,cy,col,parts) in bursts:
        u=t-t0
        if -0.7<u<=0:
            q=(u+0.7)/0.7; ry=H-(H-cy)*(1-(1-q)**2); rx=cx+math.sin(q*9)*6
            for k in range(14):
                yy=ry+k*13; al=int(230*(1-k/14)); sd.ellipse([rx-3+k*0.2,yy-3,rx+3,yy+3],fill=(255,200,90,al))
            sd.ellipse([rx-6,ry-6,rx+6,ry+6],fill=(255,255,220,255))
        if 0<u<2.2:
            if u<0.25: r=int(8+u*200); sd.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col+(int(120*(1-u/.25)),))
            for (a,v) in parts:
                dist=v*(1-math.exp(-u*2.6))/2.6*3.0; x=cx+math.cos(a)*dist; y=cy+math.sin(a)*dist+60*u*u
                al=int(255*max(0,1-u/2.2)); rr=5 if u<1.5 else 3
                sd.ellipse([x-rr,y-rr,x+rr,y+rr],fill=col+(al,))
                tx=cx+math.cos(a)*dist*0.93; ty=cy+math.sin(a)*dist*0.93+55*u*u
                sd.line([(tx,ty),(x,y)],fill=col+(int(al*.5),),width=2)
    spark=spark.filter(ImageFilter.GaussianBlur(0.8))
    cv.alpha_composite(spark)

    # ground fire-cracker fountains (bottom corners)
    fl=clear(W,H); fd=ImageDraw.Draw(fl)
    if 2.6<t<8.2:
        ka=min(1,(t-2.6)/0.4)*min(1,(8.2-t)/0.6)
        for fx in (150,1770):
            for j in range(55):
                rr=random.Random(n*131+j+fx); ang=-math.pi/2+rr.uniform(-0.55,0.55); v=rr.uniform(260,640); tt=rr.uniform(0,0.9)
                px=fx+math.cos(ang)*v*tt; py=H-10+math.sin(ang)*v*tt+520*tt*tt
                c=rr.choice([(255,220,120),(255,170,60),(255,255,230)]); fd.ellipse([px-3,py-3,px+3,py+3],fill=c+(int(230*ka*(1-tt/1.0)),))
    cv.alpha_composite(fl.filter(ImageFilter.GaussianBlur(0.6)))
    # ribbons / streamers
    rb=clear(W,H); rd=ImageDraw.Draw(rb)
    for (x0,st,ph,col,spd,A) in ribbons:
        if t<st: continue
        head=-40+(t-st)*spd; tail=head-420
        pts=[]
        y=tail
        while y<=head:
            if -20<=y<=H+20:
                xx=x0+A*math.sin(y/85+ph+(t-st)*2.2)+30*math.sin((t-st)*1.3+ph)
                wd=3+15*abs(math.sin(y/46+ph*2+t*3)); sh=0.65+0.35*abs(math.sin(y/46+ph*2+t*3))
                c=tuple(int(v*sh) for v in col)
                al=int(235*min(1,(head-y)/80+0.15)*min(1,(H+60-y)/120))
                rd.line([(xx,y),(xx+ (A*math.cos(y/85+ph+(t-st)*2.2)/85*8),y+8)],fill=c+(al,),width=int(wd))
            y+=6
    cv.alpha_composite(rb)
    # logo
    lt=ease_back(min(1,max(0,(t-0.3)/0.9)))
    if t>0.3:
        sc=0.6+0.4*lt; la=min(1,(t-0.3)/0.5)
        L=lg.resize((int(lg.width*sc),int(lg.height*sc)),Image.LANCZOS)
        G=lglow.resize(L.size)
        L.putalpha(L.split()[3].point(lambda p:int(p*la*fade_out)))
        px=(W-L.width)//2; py=int(48+(1-min(1,lt))*-60)
        cv.alpha_composite(G,(px,py)); cv.alpha_composite(L,(px,py))
    # 3D text group
    if t>1.3:
        th=theta(t); c=math.cos(th); s=math.sin(th); sx=max(0.03,abs(c)); SC=0.86
        ws=max(2,int(TW*SC*sx)); hs=int(TH*SC*(1+0.04*abs(s))); cx,cy=W//2,655
        grp=clear(W,H)
        grp.alpha_composite(glow.resize((ws,hs)),(cx-ws//2,cy-hs//2))
        sdI=side.resize((ws,hs))
        for i in range(DEPTH,0,-1): grp.alpha_composite(sdI,(cx-ws//2+int(s*i*2.2),cy-hs//2+int(i*1.1)))
        fc=face.resize((ws,hs)); grp.alpha_composite(fc,(cx-ws//2,cy-hs//2))
        if 2.8<t<4.2:
            p=(t-2.8)/1.4; xs=int(cx-ws//2+p*ws); sh=clear(W,H)
            ImageDraw.Draw(sh).polygon([(xs-40,cy-300),(xs+10,cy-300),(xs-30,cy+330),(xs-80,cy+330)],fill=(255,255,255,175))
            mm=Image.new('L',(W,H),0); mm.paste(fc.split()[3],(cx-ws//2,cy-hs//2))
            sh.putalpha(ImageChops.multiply(sh.split()[3],mm)); grp.alpha_composite(sh)
        a=min(1,(t-1.3)/0.3)*fade_out
        if a<1: grp.putalpha(grp.split()[3].point(lambda p:int(p*a)))
        cv.alpha_composite(grp)
    # production line + gold rule
    if t>5.0:
        p=min(1,(t-5.0)/1.8); pl=prod_layer(p); pa=fade_out
        if pa<1: pl.putalpha(pl.split()[3].point(lambda q:int(q*pa)))
        cv.alpha_composite(pl,((W-1500)//2,935))
        lw=int(900*ease(min(1,(t-4.8)/1.2)))
        dr=ImageDraw.Draw(cv); 
        if lw>2: dr.line([(W//2-lw//2,925),(W//2+lw//2,925)],fill=(245,183,10,int(255*fade_out)),width=3)
    # final fade to black for opaque version
    if OPAQUE and t>9.3:
        ov=Image.new('RGBA',(W,H),(0,0,0,int(255*(1-fade_out)))); cv.alpha_composite(ov)
    cv.convert('RGB' if OPAQUE else 'RGBA').save(f'f2/f{n:04d}.png')
print('ok',N,OPAQUE)
