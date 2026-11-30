import sys, numpy as np
sys.path.insert(0, '/home/claude/gl/english'); import os; os.chdir('/home/claude/gl/english')
import brand
from PIL import Image, ImageDraw, ImageFont
F=lambda n,s:ImageFont.truetype('fonts/'+n,s)
B8,B6,BB='inter-latin-800-normal.ttf','inter-latin-600-normal.ttf','bebas-neue-latin-400-normal.ttf'
RED,GOLD,WHITE,GREY,NAVYC=(226,22,36),(242,176,30),(255,255,255),(196,204,222),(18,34,78)
W,H=1920,1080
def bg():
    y=np.linspace(0,1,H)[:,None];x=np.linspace(0,1,W)[None,:]
    a=np.array((8,18,44),np.float32);b=np.array((18,34,78),np.float32);c=np.array((70,22,60),np.float32)
    m=(y*.7+x*.3)[...,None];arr=a*(1-m)+b*m
    g=np.clip(x-.55,0,1)[...,None]*np.clip(.6-y,0,1)[...,None]*1.6;arr=arr*(1-g)+c*g
    im=Image.fromarray(arr.clip(0,255).astype(np.uint8)).convert('RGBA')
    st=Image.new('RGBA',(W,H));d=ImageDraw.Draw(st)
    for k in range(-H,W,110): d.polygon([(k,H),(k+50,H),(k+50+H,0),(k+H,0)],fill=(255,255,255,9))
    im.alpha_composite(st); return im
def bug(im): b=brand.bug(64); im.alpha_composite(b,(W-b.width-60,48))
def pill(h,t='LIVE 24x7'):
    f=F(B8,int(h*.55));w=int(f.getlength(t)+h*1.3)
    p=Image.new('RGBA',(w,h));d=ImageDraw.Draw(p);d.rounded_rectangle((0,0,w-1,h-1),h//2,fill=RED)
    d.ellipse((h*.32,h*.36,h*.6,h*.64),fill=WHITE);d.text((h*.78,h/2),t,font=f,fill=WHITE,anchor='lm');return p
# grid
im=bg();d=ImageDraw.Draw(im);bug(im)
d.text((W/2,150),'WHAT WE BRING YOU',font=F(BB,130),fill=GOLD,anchor='mm');d.rectangle((W/2-220,222,W/2+220,230),fill=RED)
items=['India','The World','Business','Sport & Cinema','Tech & AI','Education & Science']
cw,ch,gx,gy=520,200,40,40;x0=(W-3*cw-2*gx)//2;y0=300
for i,t in enumerate(items):
    r,c=divmod(i,3);x=x0+c*(cw+gx);y=y0+r*(ch+gy);hl=(i==5)
    d.rounded_rectangle((x,y,x+cw,y+ch),22,fill=RED if hl else NAVYC,outline=GOLD if not hl else WHITE,width=3)
    d.text((x+cw/2,y+ch/2-(22 if hl else 0)),t,font=F(B8,54 if len(t)<14 else 44),fill=WHITE,anchor='mm')
    if hl: d.text((x+cw/2,y+ch/2+44),'for students & researchers',font=F(B6,30),fill=WHITE,anchor='mm')
d.text((W/2,880),'Hand-picked stories  •  checked in 2+ sources  •  no noise, no agenda',font=F(B6,42),fill=WHITE,anchor='mm')
im.convert('RGB').save('/home/claude/ad5/c_grid.png')
# students
im=bg();d=ImageDraw.Draw(im);bug(im)
d.text((W/2,250),'FOR STUDENTS & RESEARCHERS',font=F(BB,140),fill=GOLD,anchor='mm');d.rectangle((W/2-300,330,W/2+300,338),fill=RED)
lt=brand.logo_text('Every day on VNN English',50,weight=600);im.alpha_composite(lt,((W-lt.width)//2,420-lt.height//2));d=ImageDraw.Draw(im)
t='Achievements  •  Research  •  Innovation  •  Space & science'
d.text((W/2,560),t,font=F(B8,58),fill=WHITE,anchor='mm')
d.text((W/2,720),'Explained simply: what it is, why it matters, what you can learn',font=F(B6,44),fill=GREY,anchor='mm')
im.convert('RGB').save('/home/claude/ad5/c_students.png')
# CTA
im=bg();d=ImageDraw.Draw(im)
lk=brand.full(230);im.alpha_composite(lk,((W-lk.width)//2,190))
f=F(B8,64);t='▶  WATCH LIVE NOW';
try: tw=d.textlength(t,font=f)
except: pass
bw=int(d.textlength('WATCH LIVE NOW',font=f))+200;bx=(W-bw)//2;by=600
d.rounded_rectangle((bx,by,bx+bw,by+120),60,fill=RED)
d.polygon([(bx+70,by+35),(bx+70,by+85),(bx+115,by+60)],fill=WHITE)
d.text((bx+140,by+60),'WATCH LIVE NOW',font=f,fill=WHITE,anchor='lm')
d.text((W/2,800),'India & the World  •  Accurate. Verified. Fast.',font=F(B8,48),fill=GOLD,anchor='mm')
d.text((W/2,880),'youtube.com/@VijayNewsEnglish',font=F(B6,42),fill=WHITE,anchor='mm')
im.convert('RGB').save('/home/claude/ad5/c_cta.png')
