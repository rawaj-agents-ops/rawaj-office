# -*- coding: utf-8 -*-
# AI Pulse reel engine. usage: python3 reel.py stories.json [story_id ...]   (resumable, ~90s budget per run)
import sys, os, json, math, time, wave, struct, subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T0=time.time(); BUDGET=float(os.environ.get("BUDGET","92"))
W,H=1080,1920; FPS=30; HOOKCLEAN=1.8
FB="/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
FBO="/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FR="/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FU="/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf"
NAVY=(9,14,28); CARD=(18,28,48); ACC=(56,132,255); CY=(90,200,255); AMB=(255,178,58); RED=(238,66,66); GRN=(64,210,160)
WHT=(255,255,255); MUT=(150,172,205)
PIPER="/tmp/ttsenv/bin/piper"; VOICE="/tmp/v/en/en_US-ryan-high.onnx"
_fc={}
def font(p,s):
    s=int(round(s/2.0)*2)
    k=(p,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(p,max(s,8))
    return _fc[k]
def eo(p): p=min(max(p,0.0),1.0); return 1-(1-p)**3
def eob(p):
    p=min(max(p,0.0),1.0); c1=1.8; c3=c1+1; return 1+c3*(p-1)**3+c1*(p-1)**2
def pulse_pts(x0,x1,y,amp):
    k=lambda v:(x0+(x1-x0)*v)
    return [(k(0),y),(k(.26),y),(k(.34),y-amp*.45),(k(.42),y+amp*.5),(k(.52),y-amp),(k(.62),y+amp*.85),(k(.70),y),(k(1),y)]

def bars_mark(d,x,y,h,col_main=(255,255,255),col_acc=None):
    col_acc=col_acc or ACC
    hs=[.42,.72,1.0,.6,.32]; w=h*.13; g=h*.05
    for i,k in enumerate(hs):
        bh=h*k; xx=x+i*(w+g); cy=y
        d.rounded_rectangle([xx,cy-bh/2,xx+w,cy+bh/2],radius=w/2,fill=(col_acc if i==2 else col_main)+(255,))
def make_bg():
    img=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(img)
    for y in range(H):
        f=y/H; d.line([(0,y),(W,y)],fill=(int(8+16*f),int(13+22*f),int(26+40*f)))
    g=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for r,a in [(760,26),(520,30),(330,34)]: gd.ellipse([540-r,320-r,540+r,320+r],fill=(40,110,210,a))
    return Image.alpha_composite(img.convert("RGBA"),g.filter(ImageFilter.GaussianBlur(90))).convert("RGB")
BG=make_bg()

import random
_rg=random.Random(7); PARTS=[(_rg.uniform(0,1080),_rg.uniform(0,1000),_rg.uniform(10,30),_rg.uniform(0.3,1.0),_rg.uniform(0,6.28)) for _ in range(34)]
def _mkglow():
    g=Image.new("RGBA",(600,600),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.ellipse([0,0,600,600],fill=(60,130,255,34))
    return g.filter(ImageFilter.GaussianBlur(70))
GLOW=_mkglow()
def streaks(img,t):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    # drifting glow orb
    ox=540+260*math.sin(t*0.5); oy=520+120*math.cos(t*0.37)
    img.paste(GLOW,(int(ox-300),int(oy-300)),GLOW)
    pts=[]
    for (x,y,sp,a,ph) in PARTS:
        px=(x+sp*t*2.2)%1080; py=130+((y+math.sin(t*0.8+ph)*30)%900)
        pts.append((px,py)); d.ellipse([px-3,py-3,px+3,py+3],fill=(150,200,255,int(110*a)))
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            dx=pts[i][0]-pts[j][0]; dy=pts[i][1]-pts[j][1]
            if dx*dx+dy*dy<150*150: d.line([pts[i],pts[j]],fill=(110,170,235,28),width=1)
    img.paste(ov,(0,0),ov)
    streaks_old(img,t)
def streaks_old(img,t):
    pass

def chip(d,cx,y,s,color,alpha=255,size=30):
    f=font(FU,size); tw=d.textlength(s,font=f); w=tw+46; h=size+22
    d.rounded_rectangle([cx-w/2,y,cx+w/2,y+h],radius=h/2,fill=color+(28,),outline=color+(alpha,),width=2)
    d.text((cx,y+h/2+1),s,font=f,fill=color+(alpha,),anchor="mm")
LABEL={"ALLEGATION":AMB,"REPORTED":CY,"CONFIRMED":GRN,"BREAKING":RED,"DENIED":RED,"CLAIM":AMB,"ATTRIBUTED":AMB,"COMPANY-STATED":AMB}

def chrome(img,t,total,idx,n,story):
    d=ImageDraw.Draw(img)
    # brand: pulse line + wordmark
    bars_mark(d,64,72,64)
    f=font(FB,44); d.text((150,72),"AI",font=f,fill=ACC+(255,),anchor="lm")
    d.text((150+d.textlength("AI ",font=f),72),"Pulse",font=f,fill=WHT+(255,),anchor="lm")
    tag=story.get("tag","TECH NEWS")
    f2=font(FU,28); w=d.textlength(tag,font=f2)+40
    d.rounded_rectangle([1016-w,46,1016,98],radius=26,fill=(20,32,54),outline=(45,70,110),width=2)
    d.text((1016-w/2,73),tag,font=f2,fill=(190,215,255),anchor="mm")
    p=min(t/total,1.0)
    d.rounded_rectangle([64,1850,1016,1860],radius=5,fill=(30,44,68)); d.rounded_rectangle([64,1850,64+int(952*p),1860],radius=5,fill=ACC)
    for i in range(n):
        x=64+952*(i/max(n-1,1)); d.ellipse([x-6,1849,x+6,1861],fill=ACC if i<=idx else (40,58,88))

def lower_third(img,t_local,story):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    sl=eo(t_local/0.35); x=int(-520*(1-sl))
    d.rounded_rectangle([x+64,116,x+64+560,176],radius=16,fill=(11,19,34,235),outline=(38,62,98,255),width=2)
    d.rounded_rectangle([x+64,116,x+76,176],radius=6,fill=ACC+(255,))
    d.text((x+96,146),"SOURCE",font=font(FU,22),fill=MUT+(255,),anchor="lm")
    ss=32
    while ss>16 and d.textlength(story["source"],font=font(FBO,ss))>400: ss-=2
    d.text((x+190,146),story["source"],font=font(FBO,ss),fill=WHT+(255,),anchor="lm")
    d.text((540,1010),"AI voice · AI-generated anchor",font=font(FU,26),fill=(150,172,205,255),anchor="mm")
    img.paste(ov,(0,0),ov)

def split_words(txt): return [w for w in re.findall(r"\S+",txt)]
def chunks(words,maxw=4,maxc=24):
    out=[];cur=[]
    for i,w in enumerate(words):
        if cur and (len(cur)>=maxw or sum(len(words[x])+1 for x in cur)+len(w)>maxc): out.append(cur);cur=[]
        cur.append(i)
        if re.search(r"[.,;:!?]$",w): out.append(cur);cur=[]
    if cur: out.append(cur)
    return out
def hook_graphics(d,story,local):
    # frame 1: huge hook text, slams in with overshoot
    lines=story["hook"]; sc=eob(local/0.22) if local>0 else 1.0
    shake=int(8*math.sin(local*90)*max(0,1-local/0.35))
    for i,ln in enumerate(lines):
        fs=int(120*(0.9+0.1*min(sc,1.15))); 
        while d.textlength(ln,font=font(FB,fs))>960 and fs>50: fs-=4
        col=ACC if i==len(lines)-1 and len(lines)>1 else WHT
        d.text((540+shake,300+i*128),ln,font=font(FB,fs),fill=col+(255,),anchor="ma",stroke_width=6,stroke_fill=NAVY+(255,))
    if story.get("hook_chip"):
        pulse=0.55+0.45*math.sin(local*14); chip(d,540,300+len(lines)*128+30,story.get("hook_chip","BREAKING"),LABEL.get(story.get("hook_chip_label","BREAKING"),RED),alpha=int(255*(0.6+0.4*pulse)))

from PIL import ImageChops
def whip(img,local,idx):
    if local>0.2: return img
    p=1-local/0.2; sh=int(150*p*p)*(1 if idx%2==0 else -1)
    r,g,b=img.split()
    r=ImageChops.offset(r,sh,0); b=ImageChops.offset(b,-sh,0)
    out=Image.merge("RGB",(r,g,b))
    sm=ImageChops.offset(out,sh//2,0)
    return Image.blend(out,sm,0.5*p)
def cam(img,local,dur):
    k=0.035*min(local/max(dur,0.5),1.0)+0.08*max(0,1-local/0.25)**2
    if k<=0.001: return img
    sc=1+k; cw=int(W/sc); ch=int(H/sc); x0=(W-cw)//2; y0=(H-ch)//2
    return img.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BILINEAR)
def transition(img,local,idx):
    # accent wipe sweeping across in the first 0.25s of each beat
    if local>0.25: return
    p=local/0.25; ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    x=int((-W+2*W*p) if idx%2==0 else (W-2*W*p))
    d.polygon([(x-60,0),(x+260,0),(x+60,H),(x-260,H)],fill=ACC+(150,))
    d.polygon([(x-200,0),(x-60,0),(x-260,H),(x-400,H)],fill=CY+(90,))
    img.paste(ov,(0,0),ov)

def envelope(wavpath,nframes):
    w=wave.open(wavpath); sr=w.getframerate(); n=w.getnframes(); raw=w.readframes(n)
    s=struct.unpack("<%dh"%n,raw); step=sr/FPS; env=[]
    for i in range(nframes):
        a=int(i*step); b=int((i+1)*step); seg=s[a:b] or [0]
        env.append(sum(abs(v) for v in seg)/len(seg)/32768.0)
    m=max(env) or 1.0
    return [min(1.0,e/(m*0.55)) for e in env]


def presenter(img,t,mouth):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    bob=math.sin(t*3.1)*5; cx=540; hy=1085+bob
    d.ellipse([cx-330,hy-250,cx+330,hy+330],fill=(22,38,64,120))
    d.rounded_rectangle([cx-190,hy+70,cx+190,hy+330],radius=90,fill=(28,44,74,255))
    d.polygon([(cx-40,hy+70),(cx,hy+140),(cx+40,hy+70)],fill=(236,240,248,255))
    d.polygon([(cx-16,hy+96),(cx,hy+112),(cx+16,hy+96),(cx+9,hy+230),(cx-9,hy+230)],fill=ACC+(255,))
    d.rounded_rectangle([cx-26,hy+30,cx+26,hy+90],radius=20,fill=(214,166,124,255))
    d.ellipse([cx-74,hy-70,cx+74,hy+66],fill=(224,176,134,255))
    d.chord([cx-76,hy-78,cx+76,hy+30],200,340,fill=(38,30,28,255))
    blink = (int(t*10)%38==0)
    if blink:
        d.line([(cx-32,hy+1),(cx-14,hy+1)],fill=(30,30,38,255),width=4); d.line([(cx+14,hy+1),(cx+32,hy+1)],fill=(30,30,38,255),width=4)
    else:
        d.ellipse([cx-30,hy-6,cx-16,hy+8],fill=(30,30,38,255)); d.ellipse([cx+16,hy-6,cx+30,hy+8],fill=(30,30,38,255))
    mh=3+int(20*mouth); mw=22+int(8*mouth)
    d.ellipse([cx-mw,hy+36-mh//2,cx+mw,hy+36+mh//2],fill=(120,52,52,255))
    d.line([(cx+150,hy+250),(cx+96,hy+120)],fill=(120,140,170,255),width=9)
    d.ellipse([cx+76,hy+96,cx+116,hy+136],fill=(70,86,112,255))
    d.rounded_rectangle([cx-350,hy+300,cx+350,hy+372],radius=22,fill=(14,24,42,255),outline=(40,64,100,255),width=3)
    d.rounded_rectangle([cx-350,hy+300,cx+350,hy+316],radius=8,fill=(30,50,82,255))
    img.paste(ov,(0,0),ov)


def word_times(words,dur):
    wt=[len(re.sub(r"\W","",w))+2+(3 if re.search(r"[.,;:!?]$",w) else 0) for w in words]
    tot=sum(wt); a=0.08; span=max(dur-0.2,0.5); t=a; out=[]
    for w in wt:
        s=t; t+=span*w/tot; out.append((s,t))
    return out


def kinetic_caption(img,words,times,local):
    cur=0
    for i,(s,e) in enumerate(times):
        if local>=s: cur=i
    ch=None
    for c in chunks(words):
        if cur in c: ch=c;break
    if ch is None: return
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    size=70; 
    def wlen(i,sz): return d.textlength(words[i].upper(),font=font(FB,sz))
    gap=22
    while sum(wlen(i,size) for i in ch)+gap*(len(ch)-1)>940 and size>40: size-=4
    tot=sum(wlen(i,size) for i in ch)+gap*(len(ch)-1); x=540-tot/2; y=1572
    for i in ch:
        s,e=times[i]; active=(i==cur); done=local>=s
        sz=size
        if active:
            pop=eob((local-s)/0.16); sz=int(size*(0.85+0.2*pop))
        if not done: continue
        wtxt=words[i].upper(); f=font(FB,sz); w=d.textlength(wtxt,font=f)
        col=ACC if active else WHT
        if active:
            d.rounded_rectangle([x-12,y-sz*0.62,x+w+12,y+sz*0.62],radius=18,fill=(14,26,52,230))
        d.text((x,y),wtxt,font=f,fill=col+(255,),anchor="lm",stroke_width=7,stroke_fill=NAVY+(255,))
        x+=wlen(i,size)+gap
    img.paste(ov,(0,0),ov)


def headline(d,lines,local,alpha,size=84):
    sl=eob(local/0.3); dy=int((1-sl)*60)
    for i,ln in enumerate(lines):
        fs=size
        while d.textlength(ln,font=font(FB,fs))>940 and fs>40: fs-=4
        d.text((540,232+i*98+dy),ln,font=font(FB,fs),fill=WHT+(alpha,),anchor="ma")
    wb=int(110*eo(local/0.4)); d.rounded_rectangle([64,196,64+wb,204],radius=4,fill=ACC+(alpha,))


def card(d,x,y,w,h,alpha=240,fill=CARD):
    d.rounded_rectangle([x,y,x+w,y+h],radius=28,fill=fill+(alpha,),outline=(48,76,118,255),width=2)


def beat_graphics(d,beat,local,dur,t_glob):
    kind=beat.get("kind","card"); A=255
    lab=beat.get("label")
    if lab and not (kind=="number" and beat.get("label_under")):
        chip(d,540,420 if kind!="number" else 400,lab,LABEL.get(lab,AMB),alpha=A)
    if kind=="card":
        sl=eo(local/0.4); dx=int((1-sl)*(380 if beat.get("dir","r")=="r" else -380))
        card(d,90+dx,480,900,250)
        lines=beat["title"] if isinstance(beat["title"],list) else [beat["title"]]
        for i,ln in enumerate(lines[:2]):
            fs=64
            while d.textlength(ln,font=font(FB,fs))>840 and fs>34: fs-=4
            d.text((540+dx,516+i*80),ln,font=font(FB,fs),fill=(WHT if i==0 else ACC)+(255,),anchor="ma")
        if beat.get("sub"):
            card(d,90+dx,750,900,86,fill=(16,26,44))
            sub=beat["sub"]; fs=30
            while d.textlength(sub,font=font(FU,fs))>840 and fs>20: fs-=2
            d.text((540+dx,793),sub,font=font(FU,fs),fill=(198,214,238,255),anchor="mm")
            d.rounded_rectangle([90+dx,850,90+dx+int(900*eo(local/0.9)),860],radius=5,fill=AMB+(180,))
    elif kind=="number":
        e=eo(local/0.9); val=beat["number"]
        txt=("%d"%round(val*e)) if float(val).is_integer() else ("%.1f"%(val*e))
        txt=beat.get("prefix","")+txt+beat.get("suffix","")
        sc=eob(local/0.35); fs=int(220*max(sc,0.3))
        while d.textlength(txt,font=font(FB,fs))>900 and fs>80: fs-=8
        if lab and beat.get("label_under"):
            d.text((540,556),txt,font=font(FB,fs),fill=WHT+(255,),anchor="mm")
            chip(d,540,700,lab,LABEL.get(lab,AMB),alpha=A); uy=812; by=872
        else:
            d.text((540,620),txt,font=font(FB,fs),fill=WHT+(255,),anchor="mm")
            uy=770; by=820
        us=34
        while us>20 and d.textlength(beat["unit"],font=font(FU,us))>820: us-=2
        d.text((540,uy),beat["unit"],font=font(FU,us),fill=ACC+(255,),anchor="mm")
        d.rounded_rectangle([140,by,940,by+16],radius=8,fill=(32,48,74,255)); d.rounded_rectangle([140,by,140+int(800*e),by+16],radius=8,fill=GRN+(255,))
    elif kind=="versus":
        sl=eo(local/0.45); lx=int(80-(1-sl)*420); rx=int(1000+(1-sl)*420)
        for (x0,x1,txt) in [(lx-70,lx+230,beat["a"]),(rx-230,rx+70,beat["b"])]:
            card(d,x0,520,300,170); fs=56
            while d.textlength(txt,font=font(FB,fs))>260 and fs>26: fs-=4
            d.text(((x0+x1)/2,605),txt,font=font(FB,fs),fill=WHT+(255,),anchor="mm")
        d.text((540,605),"VS",font=font(FB,50),fill=AMB+(255,),anchor="mm")
        if beat.get("sub"):
            d.text((540,740),beat["sub"],font=font(FU,34),fill=(198,214,238,255),anchor="mm")


def end_frame(story,total,tail,t):
    img=BG.copy(); streaks(img,total-tail+t); presenter(img,total-tail+t,0.0)
    d=ImageDraw.Draw(img); sl=eob(t/0.3)
    rc=story.get("recap","New AI news every day.")
    fs=int(76*max(sl,0.3)); l1="ONE AI STORY THAT MATTERS,"
    while d.textlength(l1,font=font(FB,fs))>900 and fs>40: fs-=2
    d.text((540,238),l1,font=font(FB,fs),fill=WHT,anchor="ma")
    d.text((540,326),"EVERY DAY.",font=font(FB,int(84*max(sl,0.3))),fill=ACC,anchor="ma")
    d.rounded_rectangle([390,452,690,512],radius=30,outline=ACC+(255,),width=4)
    d.text((540,482),"SUBSCRIBE",font=font(FB,40),fill=WHT,anchor="mm")
    lines=[rc] if d.textlength(rc,font=font(FU,44))<880 else [rc[:len(rc)//2].rsplit(" ",1)[0], rc[len(rc[:len(rc)//2].rsplit(" ",1)[0])+1:]]
    for li,ln in enumerate(lines): d.text((540,580+li*62),ln,font=font(FU,44),fill=(205,220,242),anchor="ma")
    bars_mark(d,540-110,760,150)
    d.text((540,860),"AI Pulse",font=font(FB,56),fill=(205,220,242),anchor="ma")
    return img

def sub_pill(img,a):
    al=int(235*max(0.0,min(1.0,a)))
    if al<=0: return
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    w=420; x0=(W-w)//2; y0=880; h=76
    d.rounded_rectangle([x0,y0,x0+w,y0+h],radius=38,fill=(18,28,48,al),outline=ACC+(al,),width=4)
    d.text((W//2,y0+h//2),"SUBSCRIBE",font=font(FB,44),fill=(255,255,255,al),anchor="mm")
    img.paste(ov,(0,0),ov)

def render_frame(story,bi,local,t_glob,total,env_v,beats,words,times,durs):
    img=BG.copy(); streaks(img,t_glob)
    presenter(img,t_glob,env_v)
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    b=beats[bi]
    if bi==0: hook_graphics(d,story,local)
    else:
        headline(d,b["head"],local,255); beat_graphics(d,b,local,durs[bi],t_glob)
    img.paste(ov,(0,0),ov)
    if bi==0 and local<HOOKCLEAN:
        d2=ImageDraw.Draw(img); d2.text((540,980),"SOURCE: "+story["source"].upper(),font=font(FU,28),fill=(150,172,205),anchor="mm")
    if not (bi==0 and local<HOOKCLEAN):
        chrome(img,t_glob,total,bi,len(beats),story)
        lower_third(img,(local-HOOKCLEAN) if bi==0 else 1.0,story)
    if not (bi==0 and local<HOOKCLEAN): img=cam(img,local,durs[bi])
    kinetic_caption(img,words[bi],times[bi],local)
    img=whip(img,local,bi)
    if bi==0 and local<0.10:   # flash cut on frame 1-3
        fl=Image.new("RGB",(W,H),WHT); img=Image.blend(img,fl,0.5*(1-local/0.10))
    if bi==story.get("sub_at",len(beats)-1) and local<1.6:
        sub_pill(img,min(1.0,local/0.2)*min(1.0,max(0.0,(1.6-local)/0.3)))
    return img

def sfx(od,starts,total):
    R=lambda a: subprocess.run(["ffmpeg","-y","-loglevel","error"]+a,check=True)
    R(["-f","lavfi","-i","sine=f=62:d=%.2f"%total,"-af","volume=0.05,lowpass=f=140",f"{od}/bed.wav"])
    R(["-f","lavfi","-i","anoisesrc=d=0.32:c=pink:a=0.5","-af","afade=t=in:d=0.12,afade=t=out:st=0.16:d=0.16,highpass=f=500,lowpass=f=5200,volume=0.35",f"{od}/wh.wav"])
    R(["-f","lavfi","-i","sine=f=1300:d=0.05","-af","afade=t=out:st=0.01:d=0.04,volume=0.2",f"{od}/tick.wav"])
    ins=["-f","lavfi","-t","%.2f"%total,"-i","anullsrc=r=44100:cl=mono","-i",f"{od}/bed.wav","-i",f"{od}/wh.wav","-i",f"{od}/tick.wav"]
    parts=[];mix=["[1:a]"]
    for i,st in enumerate(starts):
        ms=max(int((st-0.12)*1000),0); parts.append(f"[2:a]adelay={ms}|{ms},volume=0.45[w{i}]"); mix.append(f"[w{i}]")
    fc=";".join(parts)+";"+"".join(mix)+f"amix=inputs={len(mix)}:normalize=0:duration=longest,alimiter=limit=0.95[o]"
    R(ins+["-filter_complex",fc,"-map","[o]","-ar","44100",f"{od}/a_mix.wav"])
def probe(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip())

def build(story):
    sid=story["id"]; od=f"/tmp/reels/{sid}"; os.makedirs(od,exist_ok=True)
    beats=[dict(tts=story["hook_tts"],cap=story["hook_tts"])]+story["beats"]
    GAP=0.08; TAIL=1.8
    OUTRO="/downloads/outro_promise.wav"
    tail=TAIL
    if os.path.exists(OUTRO): tail=max(tail,probe(OUTRO)+0.9)
    durs=[]
    for i,b in enumerate(beats):
        wv=f"{od}/b{i}.wav"
        if not os.path.exists(wv):
            if time.time()-T0>BUDGET: return "budget"
            subprocess.run([PIPER,"--model",VOICE,"--output_file",wv,"--length-scale","0.95","--sentence-silence","0.12"],input=b["tts"].encode(),check=True,capture_output=True)
        hd=b.get("hold",0.9 if b.get("kind")=="number" else 0)
        if hd and not os.path.exists(wv+".held"):
            subprocess.run(["ffmpeg","-y","-loglevel","error","-i",wv,"-af","apad=pad_dur=%s"%hd,wv+".h.wav"],check=True); os.replace(wv+".h.wav",wv); open(wv+".held","w").write("1")
        durs.append(probe(wv))
    starts=[];t=0.0
    for d_ in durs: starts.append(t); t+=d_+GAP
    total=t+tail
    if total>=40: print(sid,"WARNING total %.1fs >= 40s"%total)
    words=[split_words(b.get("cap",b["tts"])) for b in beats]
    times=[word_times(words[i],durs[i]) for i in range(len(beats))]
    for i,b in enumerate(beats):
        seg=f"{od}/seg{i}.mp4"
        if os.path.exists(seg): continue
        if time.time()-T0>BUDGET: return "budget"
        n=int((durs[i]+GAP)*FPS); env=envelope(f"{od}/b{i}.wav",n+2)
        enc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","ultrafast","-crf","20","-pix_fmt","yuv420p",seg+".tmp.mp4"],stdin=subprocess.PIPE)
        for k in range(n):
            local=k/FPS; img=render_frame(story,i,local,starts[i]+local,total,env[k],beats,words,times,durs)
            enc.stdin.write(img.tobytes())
        enc.stdin.close(); enc.wait(); os.rename(seg+".tmp.mp4",seg)
    endseg=f"{od}/end.mp4"
    if not os.path.exists(endseg):
        if time.time()-T0>BUDGET: return "budget"
        enc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-an","-c:v","libx264","-preset","ultrafast","-crf","20","-pix_fmt","yuv420p",endseg],stdin=subprocess.PIPE)
        for k in range(int(tail*FPS)):
            img=end_frame(story,total,tail,k/FPS)
            enc.stdin.write(img.tobytes())
        enc.stdin.close(); enc.wait()
    # assemble
    final=f"/tmp/reels/{sid}.mp4"
    if os.path.exists(final): return "done"
    open(f"{od}/v.txt","w").write("".join(f"file 'seg{i}.mp4'\n" for i in range(len(beats)))+"file 'end.mp4'\n")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{od}/v.txt","-c","copy",f"{od}/v.mp4"],check=True)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t",str(GAP),f"{od}/gap.wav"],check=True)
    _a="".join(f"file 'b{i}.wav'\nfile 'gap.wav'\n" for i in range(len(beats)))
    if os.path.exists(OUTRO):
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUTRO,"-ar","24000","-ac","1","-c:a","pcm_s16le",f"{od}/outro.wav"],check=True)
        _a+="file 'outro.wav'\n"
    open(f"{od}/a.txt","w").write(_a)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{od}/a.txt","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100",f"{od}/a.wav"],check=True)
    sfx(od,starts,total)
    # final mux: mix the narration (a.wav, loudnorm'd) with the sound-design bed (a_mix.wav).
    # Muxing a_mix.wav alone drops the narration and leaves the video with sfx only.
    mix=f"{od}/a_mix.wav"
    if os.path.exists(mix):
        ins=["-i",f"{od}/v.mp4","-i",f"{od}/a.wav","-i",mix]
        fc=(f"[1:a]aresample=44100[n];[2:a]volume=0.85,aresample=44100[s];"
            f"[n][s]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.97,apad=whole_dur={total:.2f}[a]")
    else:
        ins=["-i",f"{od}/v.mp4","-i",f"{od}/a.wav"]
        fc=f"[1:a]apad=whole_dur={total:.2f}[a]"
    subprocess.run(["ffmpeg","-y","-loglevel","error",*ins,"-filter_complex",fc,"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",final],check=True)
    return "done (%.1fs)"%probe(final)

if __name__=="__main__":
    stories=json.load(open(sys.argv[1])); want=sys.argv[2:]
    for s in stories:
        if want and s["id"] not in want: continue
        r=build(s); print(s["id"],r,"elapsed %.0fs"%(time.time()-T0))
        if r=="budget": break

