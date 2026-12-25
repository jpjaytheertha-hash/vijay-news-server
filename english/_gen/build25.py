import json,re,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from stories25a import A
from stories25b import B
STORIES=A+B
R='/home/claude/vijay-news-server/english/'
base=json.load(open(R+'archive/science_20261224_1.json'))
def ext(n):
    return n
out=[]
for si,s in enumerate(STORIES,1):
    sents=re.split(r'(?<=[.!?])\s+',s['body'].strip())
    files=s['files']; cards={c[0]:c for c in s.get('cards',[])}
    ncards=len(cards)
    need=len(sents)-ncards
    k=0
    while files and len(files)*3<need and k<12:
        # zoom-crop variants of existing pictures
        basef=[f for f in files if not f[0].split('_')[-1].startswith('v') and '_z' not in f[0]]
        if not basef: break
        f=basef[k%len(basef)]; z=k//len(basef)+1; name=f[0]+f'_z{z}'
        from PIL import Image
        im=Image.open(R+f[0]+'.jpg'); w,h=im.size; sc=1.35; cw,ch=int(w/sc),int(h/sc)
        pos=[(0,0),(w-cw,h-ch),(w-cw,0),(0,h-ch),((w-cw)//2,(h-ch)//2)][(z-1)%5]
        im.crop((pos[0],pos[1],pos[0]+cw,pos[1]+ch)).resize((max(cw,1280),int(max(cw,1280)*ch/cw))).save(R+name+'.jpg',quality=90)
        files=files+[(name,f[1],f[2])]; k+=1
    cap=3*len(files)+ncards if files else ncards
    idxs=list(range(len(sents)))
    if len(idxs)>cap:
        keep=sorted(set([0]+[round(k*(len(sents)-1)/(cap-1)) for k in range(cap)]))
        # make sure card sentences kept
        keep=sorted(set(keep)|set(cards))
        while len(keep)>cap:
            drop=[k for k in keep if k not in cards and k!=0]; keep.remove(drop[len(drop)//2])
        idxs=keep
    shots=[]; fi=0; last=None
    for i in idxs:
        ln=' '.join(sents[i].split()[:5])
        if i in cards:
            c=cards[i]; shots.append({"line":ln,"card":{"label":c[1],"title":c[2],"sub":c[3]},"credit":"VNN Graphics"}); last=None; continue
        for _ in range(len(files)):
            f=files[fi%len(files)]; fi+=1
            if f[0]!=last or len(files)==1: break
        last=f[0]; path=f[0]+('.mp4' if f[0].split('_')[-1].startswith('v') else '.jpg')
        assert os.path.exists(R+path),path
        cr=f[1]+(' \u2022 '+f[2] if f[2] else '')
        sh={"line":ln,"image":path,"credit":cr}
        if path.endswith('.mp4'): sh["start"]=0.0
        shots.append(sh)
    strips=[]
    for (kw,title,items) in s['strips']:
        i=[k for k,x in enumerate(sents) if kw.lower() in x.lower()]
        assert i,(si,kw); i=i[0]
        strips.append({"line":' '.join(sents[i].split()[:5]),"title":title,"items":items})
    d={"section":"National and International News","tag":s['tag'],"place":s['place'],"headline":s['head'],"headline_spoken":s['spoken'],"data_card":False,"stat":"","stat_label":"","icon":s['icon'],"facts":s['facts'],"sources_checked":s['src'],"body":s['body'],"image_query":"","image_queries":[],"place_query":"","shots":shots,"strips":strips,"visual_check":s['vc']}
    if s.get('no_official'): d['no_official']=s['no_official']
    if s.get('video_checked'): d['video_checked']=s['video_checked']
    out.append(d)
top={k:base[k] for k in ['channel','channel_en','byline']}
top['date_en']='Friday, 25 December 2026'
top.update({"segment":"national_international","segment_part":1,"segment_parts":1,
"intro":"Hello and welcome to VNN English. This is National and International News, part one: today's research, innovation, science and technology from India and around the world.",
"outro":"That was National and International News from VNN. You're watching VNN, Vijay News Network.","stories":out})
json.dump(top,open(R+'science_1.json','w'),indent=1,ensure_ascii=False)
for i,s in enumerate(out,1): print(i,len(s['body'].split()),len(s['shots']),sum(1 for x in s['shots'] if x.get('card')))
