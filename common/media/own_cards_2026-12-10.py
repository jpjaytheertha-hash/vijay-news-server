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

if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    which=sys.argv[1:] or ['nano','bepi','anaemia']
    if 'nano' in which: render('sci-nanoparticle-drug-carrier_textfree.mp4',9,nano)
    if 'bepi' in which: render('sci-bepicolombo-orbiter-separation_textfree.mp4',9,bepi)
    if 'anaemia' in which: render('sci-india-anaemia-pictogram_textfree.mp4',8,anaemia)
