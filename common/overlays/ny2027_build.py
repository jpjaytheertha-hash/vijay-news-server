import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1920,1080; FPS=25; DUR=7.0; N=int(FPS*DUR)
KN='/home/claude/vijay-news-server/kannada/fonts/NotoSansKannada-700.ttf'
LAT='/home/claude/vijay-news-server/kannada/fonts/inter-latin-800-normal.ttf'
def grad(w,h,top,bot):
    g=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(g)
    for y in range(h):
        t=y/h; c=tuple(int(top[i]*(1-t)+bot[i]*t) for i in range(3))+(255,)
        d.line([(0,y),(w,y)],fill=c)
    return g
TW,TH=1500,620
def text_mask():
    m=Image.new('L',(TW,TH),0); d=ImageDraw.Draw(m)
    f1=ImageFont.truetype(KN,118,layout_engine=ImageFont.Layout.RAQM)
    f2=ImageFont.truetype(LAT,330)
    t1='ಹೊಸ ವರ್ಷದ ಶುಭಾಶಯಗಳು'; t2='2027'
    b1=d.textbbox((0,0),t1,font=f1); b2=d.textbbox((0,0),t2,font=f2)
    d.text(((TW-(b1[2]-b1[0]))/2-b1[0],40-b1[1]),t1,font=f1,fill=255)
    d.text(((TW-(b2[2]-b2[0]))/2-b2[0],200-b2[1]+20),t2,font=f2,fill=255)
    return m
mask=text_mask()
face=Image.composite(grad(TW,TH,(255,246,190),(232,160,20)),Image.new('RGBA',(TW,TH),(0,0,0,0)),mask)
# white edge highlight
edge=ImageChops.subtract(mask,mask.filter(ImageFilter.MinFilter(7)))
face=Image.alpha_composite(face,Image.composite(Image.new('RGBA',(TW,TH),(255,255,255,200)),Image.new('RGBA',(TW,TH),(0,0,0,0)),edge))
side=Image.composite(Image.new('RGBA',(TW,TH),(150,90,8,255)),Image.new('RGBA',(TW,TH),(0,0,0,0)),mask)
glow=Image.composite(Image.new('RGBA',(TW,TH),(255,190,60,255)),Image.new('RGBA',(TW,TH),(0,0,0,0)),mask).filter(ImageFilter.GaussianBlur(28))
random.seed(7)
stars=[(random.randint(80,W-80),random.randint(60,H-60),random.random()*6.28,random.uniform(.6,1.4)) for _ in range(70)]
conf=[(random.randint(0,W),random.uniform(-H,0),random.uniform(120,260),random.choice([(255,120,120),(120,200,255),(255,220,90),(140,255,160),(255,150,230)]),random.random()*6.28) for _ in range(90)]
def ease_out_back(t):
    c1=1.70158;c3=c1+1; return 1+c3*(t-1)**3+c1*(t-1)**2
def theta(t):
    if t<1.3: return (1-ease_out_back(t/1.3))*math.pi*0.5*2.0 if False else (math.pi/2*2.0)*(1-ease_out_back(t/1.3))
    if t<5.9: return 0.16*math.sin((t-1.3)*1.9)
    if t<6.8: u=(t-5.9)/0.9; return -(math.pi/2)*u*u*(3-2*u)
    return -math.pi/2
def alpha_env(t):
    if t<0.25: return t/0.25
    if t>6.6: return max(0,(7.0-t)/0.4)
    return 1
os.makedirs('frames',exist_ok=True)
DEPTH=18
for n in range(N):
    t=n/FPS; th=theta(t); a=alpha_env(t)
    canvas=Image.new('RGBA',(W,H),(0,0,0,0))
    # confetti burst during 1.0-5.5s
    cd=ImageDraw.Draw(canvas)
    if 0.9<t<6.2:
        for (x,y,v,c,ph) in conf:
            yy=(y+v*(t-0.9)*1.6)%(H+200)-100
            xx=x+math.sin(t*2+ph)*30
            wdt=6+4*abs(math.sin(t*5+ph))
            cd.rectangle([xx,yy,xx+wdt,yy+12],fill=c+(int(220*a),))
    c=math.cos(th); s=math.sin(th)
    sx=max(0.03,abs(c))
    sc=1.0
    wscaled=max(2,int(TW*sx*sc)); hscaled=int(TH*sc*(1+0.04*abs(s)))
    cx,cy=W//2,H//2
    grp=Image.new('RGBA',(W,H),(0,0,0,0))
    gl=glow.resize((wscaled,hscaled)); 
    grp.alpha_composite(gl,(cx-wscaled//2,cy-hscaled//2))
    sd=side.resize((wscaled,hscaled))
    for i in range(DEPTH,0,-1):
        off=int(s*i*2.2); dy=int(i*1.1)
        shade=1-i/DEPTH*0.35
        l=sd.point(lambda p:int(p*shade)) if False else sd
        grp.alpha_composite(l,(cx-wscaled//2+off,cy-hscaled//2+dy))
    fc=face.resize((wscaled,hscaled))
    grp.alpha_composite(fc,(cx-wscaled//2,cy-hscaled//2))
    # shine sweep
    if 1.3<t<2.6:
        p=(t-1.3)/1.3; xs=int(cx-wscaled//2+p*wscaled)
        sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).polygon([(xs-40,cy-300),(xs+10,cy-300),(xs-30,cy+330),(xs-80,cy+330)],fill=(255,255,255,170))
        m=fc.split()[3]; mm=Image.new('L',(W,H),0); mm.paste(m,(cx-wscaled//2,cy-hscaled//2))
        sh.putalpha(ImageChops.multiply(sh.split()[3],mm)); grp.alpha_composite(sh)
    if a<1: grp.putalpha(grp.split()[3].point(lambda p:int(p*a)))
    canvas.alpha_composite(grp)
    # sparkles
    sp=ImageDraw.Draw(canvas)
    for (x,y,ph,sz) in stars:
        k=max(0,math.sin(t*4+ph))*a
        if k>0.05 and 0.6<t<6.4:
            r=int(14*sz*k); col=(255,250,220,int(255*k))
            sp.line([(x-r,y),(x+r,y)],fill=col,width=3); sp.line([(x,y-r),(x,y+r)],fill=col,width=3)
    canvas.save(f'frames/f{n:04d}.png')
print('done',N)
