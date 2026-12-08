import numpy as np, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFilter
W,H,FPS=1920,1080,25
BG=(7,13,30); GOLD=(245,183,10); CY=(90,200,255)
def bg(t):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    for y in range(0,H,60): d.line((0,y,W,y),fill=(14,24,50))
    for x in range(0,W,60): d.line((x,0,x,H),fill=(14,24,50))
    return im
def rot(P,ax,ay,az):
    cx,sx,cy,sy,cz,sz=math.cos(ax),math.sin(ax),math.cos(ay),math.sin(ay),math.cos(az),math.sin(az)
    Rx=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]]);Ry=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]]);Rz=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return P@Rx.T@Ry.T@Rz.T
def sphere_lines(n_lat=9,n_lon=14,res=60):
    L=[]
    for i in range(1,n_lat):
        la=-math.pi/2+math.pi*i/n_lat; th=np.linspace(0,2*math.pi,res)
        L.append(np.stack([np.cos(la)*np.cos(th),np.cos(la)*np.sin(th),np.full(res,math.sin(la))],1))
    for j in range(n_lon):
        lo=2*math.pi*j/n_lon; la=np.linspace(-math.pi/2,math.pi/2,res)
        L.append(np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],1))
    return L
def draw_sphere(d,cx,cy,R,t,tilt,color,lines,width=2):
    for P in lines:
        Q=rot(P,tilt,t,0.3*tilt); z=Q[:,2]; pts=[(cx+R*q[0],cy-R*q[1]) for q in Q]
        for k in range(len(pts)-1):
            a=0.25+0.75*(z[k]+1)/2; c=tuple(int(BG[i]+(color[i]-BG[i])*a) for i in range(3))
            d.line((pts[k],pts[k+1]),fill=c,width=width)
def writer(path):
    return subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",path],stdin=subprocess.PIPE)
def glow(im):
    b=im.filter(ImageFilter.GaussianBlur(10)); return Image.blend(im,Image.eval(b,lambda v:min(255,int(v*1.8))),0.35)
# A: one big sphere + orbiting points, 8 s
def clipA(path,secs=8):
    w=writer(path); L=sphere_lines()
    for f in range(secs*FPS):
        t=f/FPS; im=bg(t); d=ImageDraw.Draw(im)
        draw_sphere(d,W//2,H//2,380,t*0.7,0.5+0.1*math.sin(t),CY,L,3)
        for k in range(7):
            a=t*0.9+k*2*math.pi/7; P=np.array([[math.cos(a)*math.cos(0.4*k),math.sin(a)*math.cos(0.4*k),math.sin(0.4*k)-0.4]])
            Q=rot(P,0.5,t*0.7,0.15)[0]; x,y=W//2+380*Q[0],H//2-380*Q[1]; r=9
            d.ellipse((x-r,y-r,x+r,y+r),fill=GOLD)
        w.stdin.write(glow(im).tobytes())
    w.stdin.close(); w.wait()
# B: many distinct spheres (a field of spheres), 8 s
def clipB(path,secs=8):
    w=writer(path); L=sphere_lines(6,9,40); rng=np.random.RandomState(4)
    cells=[(x,y) for y in (270,540,810) for x in (320,640,960,1280,1600)]
    tilts=rng.uniform(0.2,1.2,len(cells)); sp=rng.uniform(0.4,1.2,len(cells)); cols=[CY,GOLD,(150,230,190),CY,GOLD]
    for f in range(secs*FPS):
        t=f/FPS; im=bg(t); d=ImageDraw.Draw(im)
        for i,(x,y) in enumerate(cells):
            draw_sphere(d,x,y+int(12*math.sin(t*1.3+i)),120,t*sp[i]+i,tilts[i],cols[i%5],L,2)
        w.stdin.write(glow(im).tobytes())
    w.stdin.close(); w.wait()
# C: proof being checked: rows of blocks, check marks turn green one by one
def clipC(path,secs=8):
    w=writer(path); rng=np.random.RandomState(9); rows=11
    lens=[rng.randint(5,16) for _ in range(rows)]; ind=[rng.choice([0,1,1,2]) for _ in range(rows)]
    for f in range(secs*FPS):
        t=f/FPS; im=bg(t); d=ImageDraw.Draw(im)
        d.rounded_rectangle((260,120,1660,960),24,fill=(10,18,40),outline=(60,90,150),width=3)
        d.rectangle((260,120,1660,176),fill=(18,30,64))
        for k,c in enumerate([(230,70,70),(245,183,10),(80,200,120)]): d.ellipse((290+k*38,138,314+k*38,162),fill=c)
        for r in range(rows):
            y=215+r*66; x=330+ind[r]*70; xs=x
            for b in range(lens[r]//2):
                bw=int(np.random.RandomState(r*31+b).randint(60,170))
                col=[(90,200,255),(245,183,10),(150,160,190)][(r+b)%3]
                if xs+bw>1450: break
                d.rounded_rectangle((xs,y,xs+bw,y+26),8,fill=tuple(int(c*0.75) for c in col)); xs+=bw+18
            done=min(1,max(0,(t-0.4-r*0.55)/0.4))
            cxm,cym=1550,y+13
            if done>0:
                g=tuple(int(a+(b-a)*done) for a,b in zip((60,70,90),(80,230,130)))
                d.ellipse((cxm-24,cym-24,cxm+24,cym+24),outline=g,width=4)
                if done>0.5: d.line((cxm-11,cym,cxm-3,cym+9,cxm+13,cym-10),fill=g,width=5)
        w.stdin.write(glow(im).tobytes())
    w.stdin.close(); w.wait()
which=sys.argv[1]; {"A":clipA,"B":clipB,"C":clipC}[which](f"vn_math_{which}.mp4")
