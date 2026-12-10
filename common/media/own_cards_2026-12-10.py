# Text-free explainer animations made by VNN (original work, no third-party material). 1920x1080, 25 fps.
import math, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS=1920,1080,25
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'own')
BG=(10,18,38)
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def mix(c1,c2,t): return tuple(int(lerp(a,b,t)) for a,b in zip(c1,c2))
def render(name,seconds,fn):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',os.path.join(OUT,name)],stdin=subprocess.PIPE)
    n=int(seconds*FPS)
    for i in range(n):
        im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
        fn(im,d,i/(n-1))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    # poster still
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(seconds*0.8),'-i',os.path.join(OUT,name),'-frames:v','1',os.path.join(OUT,name.replace('.mp4','.png'))])
def circ(d,x,y,r,fill=None,outline=None,width=1): d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=outline,width=width)

# 1. nanoparticle carries drug into acidic tumour region, releases, cancer cell dies
def nano(im,d,t):
    # tumour region (right) acidic glow grows
    acid=ease((t-0.3)/0.2)
    cx,cy=1350,540
    glow=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(glow)
    circ(g,cx,cy,380,fill=mix((0,0,0),(120,60,20),acid))
    glow=glow.filter(ImageFilter.GaussianBlur(90)); im.paste(Image.blend(im,Image.composite(glow,im,Image.new('L',(W,H),255)),0),(0,0))
    from PIL import ImageChops; im.paste(ImageChops.add(im,glow))
    d=ImageDraw.Draw(im)
    # blood vessel band
    d.rounded_rectangle((60,470,1100,610),70,fill=(60,20,40),outline=(110,40,60),width=4)
    # cancer cell
    die=ease((t-0.72)/0.25)
    cellc=mix((150,60,120),(70,60,70),die); rr=int(lerp(190,110,die))
    circ(d,cx,cy,rr,fill=cellc,outline=mix((220,110,170),(110,100,110),die),width=6)
    circ(d,cx,cy,int(rr*0.38),fill=mix((90,20,80),(40,36,40),die))
    # particle travels along vessel then to cell
    pt=ease(t/0.45)
    px=lerp(140,1030,pt); py=540+ (lerp(0,0,pt))
    if t>0.45: 
        q=ease((t-0.45)/0.25); px=lerp(1030,cx-rr-70,q); py=lerp(540,540,q)
    drug=ease((t-0.55)/0.25)  # release
    R=62
    circ(d,px,py,R,fill=(210,170,70),outline=(255,225,140),width=5)
    for k in range(9):
        a=k*2*math.pi/9+ t*2
        if drug<=0:
            circ(d,px+math.cos(a)*(R+14),py+math.sin(a)*(R+14),12,fill=(80,230,200))
        else:
            far=drug*(cx-px+ (rr-30))*(0.4+0.6*((k%3)/2))
            # drift toward cell centre
            ex=lerp(px+math.cos(a)*(R+14),cx+math.cos(a)*rr*0.45,drug); ey=lerp(py+math.sin(a)*(R+14),cy+math.sin(a)*rr*0.45,drug)
            circ(d,ex,ey,int(lerp(12,9,drug)),fill=(80,230,200))
    # small normal cell lower left (stays healthy)
    circ(d,420,820,95,fill=(40,120,110),outline=(110,210,190),width=5); circ(d,420,820,34,fill=(20,70,66))
    circ(d,780,860,80,fill=(40,120,110),outline=(110,210,190),width=5); circ(d,780,860,28,fill=(20,70,66))

# 2. BepiColombo: composite orbit -> two orbiters separate into own orbits
def bepi(im,d,t):
    mx,my=960,540
    # sun glow left
    for r,c in ((420,(60,40,10)),(300,(110,70,15)),(200,(190,120,20))):
        circ(d,-120,my,r,fill=c)
    circ(d,mx,my,95,fill=(140,138,135),outline=(190,188,185),width=3)
    for (ox,oy,r) in ((-28,-20,16),(30,26,22),(8,-44,10)): circ(d,mx+ox,my+oy,r,fill=(110,108,105))
    def ell(a,b,col,w=3):
        d.ellipse((mx-a,my-b,mx+a,my+b),outline=col,width=w)
    sep=ease((t-0.45)/0.3)
    aC,bC=520,190         # composite orbit
    aM,bM=lerp(520,700,sep),lerp(190,290,sep)   # outer (Mio)
    aP,bP=lerp(520,330,sep),lerp(190,150,sep)   # inner (MPO)
    ell(aM,bM,(70,90,140)); ell(aP,bP,(70,120,110))
    def pos(a,b,ph): return mx+a*math.cos(ph),my+b*math.sin(ph)
    ph=-1.2+t*5.2*math.pi
    if sep<=0:
        x,y=pos(aC,bC,ph)
        d.rectangle((x-28,y-14,x+28,y+14),fill=(220,200,120)); d.rectangle((x-70,y-5,x-30,y+5),fill=(80,140,230)); d.rectangle((x+30,y-5,x+70,y+5),fill=(80,140,230))
    else:
        x,y=pos(aM,bM,ph*0.8); circ(d,x,y,22,fill=(230,120,90),outline=(255,200,170),width=3)   # Mio (round-ish)
        x2,y2=pos(aP,bP,ph*1.25); d.rectangle((x2-24,y2-14,x2+24,y2+14),fill=(220,200,120)); d.rectangle((x2-60,y2-4,x2-26,y2+4),fill=(80,140,230)); d.rectangle((x2+26,y2-4,x2+60,y2+4),fill=(80,140,230))

# 3. anaemia pictogram: four 10x10 dot grids fill to exact percentages
def anaemia(im,d,t):
    vals=[56,46,42,22]; cols=[(235,90,110),(240,150,80),(240,200,90),(110,180,235)]
    pw=380; gap=70; x0=(W-(4*pw+3*gap))//2; y0=360; s=pw/10
    for g,(v,c) in enumerate(zip(vals,cols)):
        gx=x0+g*(pw+gap)
        n=int(ease(t/0.8)*v+0.0001)
        for k in range(100):
            r,cc=divmod(k,10); row=9-r
            fx=gx+cc*s+s/2; fy=y0+(9-row)*s*1.0+s/2+ (0)
            idx=k  # fill from bottom-left upward
            filled = (row*10+cc) < n
            circ(d,fx,fy,s*0.34,fill=c if filled else (34,44,70))
        # icon above: person glyph
        ix,iy=gx+pw/2,230
        circ(d,ix,iy-30,26,fill=c); d.rounded_rectangle((ix-38,iy,ix+38,iy+70),22,fill=c)


# 4. lithium-metal battery: protective layer cracks/thins; timed pulses heal it (schematic)
def battery(im,d,t):
    x0,x1,y0,y1=360,1560,280,800
    d.rounded_rectangle((x0,y0,x1,y1),30,outline=(90,110,160),width=6,fill=(16,26,52))
    d.rectangle((x0+10,y0+10,x0+60,y1-10),fill=(120,130,150)); d.rectangle((x1-60,y0+10,x1-10,y1-10),fill=(80,110,170))
    heal=ease((t-0.45)/0.35)
    thick=lerp(40,16,ease(t/0.4)) if t<0.45 else lerp(16,46,heal)
    # protective layer on lithium surface
    col=mix((230,120,90),(90,220,170),heal) if t>0.45 else (230,120,90)
    d.rectangle((x0+60,y0+10,x0+60+thick,y1-10),fill=col)
    import random; random.seed(3)
    for k in range(26):
        yy=y0+40+k*(y1-y0-80)/25
        ph=(t*3+k*0.37)%1
        xx=lerp(x1-80,x0+70+thick,ph)
        circ(d,xx,yy,10,fill=(255,230,120))
    # pulse indicator: bars at bottom, active after 0.45
    for k in range(10):
        on=(t>0.45) and ((int(t*40)+k)%3==0 or True) and (k<=int((t-0.45)/0.55*10))
        d.rectangle((560+k*80,860,600+k*80,860+ (70 if k%2==0 else 40)) if on else (0,0,0,0),fill=(120,230,255))

# 5. Sargassum mats sink and carry carbon to the deep seafloor
def sarg(im,d,t):
    for y in range(H):
        c=mix((20,90,140),(6,14,36),y/H); d.line((0,y,W,y),fill=c)
    d.rectangle((0,900,W,H),fill=(60,50,45))
    import random; random.seed(7)
    for k in range(14):
        bx=140+k*130; sink=ease((t*1.2-(k%5)*0.08))
        y=lerp(120,880,sink); sc=lerp(1.0,0.6,sink)
        col=mix((150,130,40),(90,80,40),sink)
        for j in range(7):
            circ(d,bx+math.sin(j*1.7+k)*32*sc,y+math.cos(j*2.3)*18*sc,int(14*sc),fill=col)
        if sink>0.9: 
            for j in range(3): circ(d,bx+(j-1)*26,892,8,fill=(150,130,40))
    # carbon bubbles dots drifting down
    for k in range(40):
        xx=100+k*45; yy=(150+ (t*600+k*61)%700)
        circ(d,xx,yy,5,fill=(180,240,255))

# 6. gharial counts (bar of icons): 3,037 total; Chambal 2,097; Ghaghra 463; Girwa 158; others 319
def gharial(im,d,t):
    vals=[2097,463,158,319]; cols=[(120,200,120),(240,200,100),(120,180,240),(200,140,220)]
    base=880; maxh=650; bw=260; gap=110; x0=(W-(4*bw+3*gap))//2
    f=ease(t/0.8)
    for i,(v,c) in enumerate(zip(vals,cols)):
        h=maxh*v/2097*f
        x=x0+i*(bw+gap)
        d.rounded_rectangle((x,base-h,x+bw,base),18,fill=c)
        # gharial snout glyph on top
        gx,gy=x+bw/2,base-h-40
        d.rounded_rectangle((gx-60,gy-8,gx+70,gy+8),8,fill=c); circ(d,gx-40,gy-6,14,fill=c)
    d.line((x0-40,base,x0+4*bw+3*gap+40,base),fill=(120,130,160),width=4)

# 7. drone follows a walker and measures distances to a car and a cycle (schematic)
def drone(im,d,t):
    d.rectangle((0,760,W,H),fill=(30,36,52)); 
    for k in range(0,W,160): d.rectangle((k+20,900,k+100,912),fill=(80,86,110))
    wx=lerp(300,1100,t); 
    dx=wx+170; dy=420+math.sin(t*14)*10
    d.polygon([(dx,dy+12),(wx-60,820),(wx+60,820)],fill=(40,70,110))
    # walker with cane
    circ(d,wx,640,34,fill=(240,200,160)); d.rounded_rectangle((wx-34,680,wx+34,800),18,fill=(80,150,220)); d.line((wx+30,740,wx+120,830),fill=(240,240,240),width=6)
    # drone ahead-above
    dx=wx+170; dy=420+math.sin(t*14)*10
    d.rounded_rectangle((dx-45,dy-12,dx+45,dy+12),10,fill=(220,220,230))
    for sx in (-70,70): d.line((dx+sx-22,dy-22,dx+sx+22,dy-22),fill=(160,170,190),width=5); d.line((dx+sx,dy-22,dx,dy),fill=(160,170,190),width=4)
    # car and cycle approaching
    cx=lerp(1900,1450,ease(t)); d.rounded_rectangle((cx,700,cx+260,800),24,fill=(220,90,80)); circ(d,cx+60,810,26,fill=(20,20,24)); circ(d,cx+200,810,26,fill=(20,20,24))
    bx=lerp(1600,1330,ease(t)); circ(d,bx,820,34,outline=(240,200,90),width=6); circ(d,bx+90,820,34,outline=(240,200,90),width=6)
    # distance beams
    for tx,ty,col in ((cx,720,(255,150,130)),(bx+45,790,(255,220,120))):
        d.line((dx+40,dy+14,tx,ty),fill=col,width=3)

if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    which=sys.argv[1:] or ['nano','bepi','anaemia']
    if 'nano' in which: render('sci-nanoparticle-drug-carrier_textfree.mp4',9,nano)
    if 'bepi' in which: render('sci-bepicolombo-orbiter-separation_textfree.mp4',9,bepi)
    if 'battery' in which: render('sci-lithium-metal-pulse-charging_textfree.mp4',9,battery)
    if 'sarg' in which: render('sci-sargassum-carbon-sinking_textfree.mp4',9,sarg)
    if 'gharial' in which: render('sci-gharial-counts_textfree.mp4',8,gharial)
    if 'drone' in which: render('sci-drone-guides-walker_textfree.mp4',9,drone)
    if 'anaemia' in which: render('sci-india-anaemia-pictogram_textfree.mp4',8,anaemia)
