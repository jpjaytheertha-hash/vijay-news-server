"""VNN IPL: premium player matte. usage: python3 ipl_matte.py photo.jpg isnet_cutout.png out_matte.png [cut_y]
rembg(isnet-general-use) gives a rough alpha; this refines it with closed-form matting (hair), removes the background colour from edge
pixels, and cuts above the fans. Output feeds ipl_anim.build_reel(cutout=...). Official photo only, never AI faces."""
import sys
import numpy as np, cv2
from PIL import Image
from pymatting import estimate_alpha_cf, estimate_foreground_ml
src = np.array(Image.open(sys.argv[1]).convert('RGB'), np.float64)/255
a0 = np.array(Image.open(sys.argv[2]).split()[-1])
# keep the biggest blob only (drops "24CR"/text), and only the person region above the fans
m = (a0>128).astype(np.uint8); m[945:,:]=0
n,lab,st,_ = cv2.connectedComponentsWithStats(m); k = 1+np.argmax(st[1:,cv2.CC_STAT_AREA]); m=(lab==k).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9,9),np.uint8))
fg = cv2.erode(m, np.ones((15,15),np.uint8)); bgm = 1-cv2.dilate(m, np.ones((15,15),np.uint8))
tri = np.full(m.shape, 0.5); tri[fg==1]=1; tri[bgm==1]=0
# the cut at y=1000 is a straight line: keep it solid (it is faded in the layout)
tri[915:945,:] = np.where(m[915:945,:]==1, 1, tri[915:945,:])
alpha = estimate_alpha_cf(src, tri)
alpha = np.clip(alpha,0,1)
alpha[945:,:]=0
F = estimate_foreground_ml(src, alpha); w=np.clip((alpha-0.9)/0.1,0,1)[...,None]; F = F*(1-w)+src*w   # true pixels inside, decontaminated colour on the edge      # background colour removed from edge pixels
out = np.dstack([np.clip(F,0,1), alpha]); 
im = Image.fromarray((out*255).astype(np.uint8),'RGBA')
bb = im.getchannel('A').getbbox(); print(bb)
im = im.crop(bb); im.save(sys.argv[3]); print(im.size)
bg = Image.new('RGB', im.size, (12,28,80)); bg.paste(im.convert('RGB'), mask=im.getchannel('A')); pass
