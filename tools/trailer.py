# -*- coding: utf-8 -*-
# AI Pulse channel trailer, 1920x1080. usage: python3 trailer.py frames|render
import sys, os, math, time, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1920,1080; FPS=30
FB="/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"; FU="/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf"
NAVY=(9,14,28); CARD=(18,28,48); ACC=(56,132,255); AMB=(255,178,58); CY=(90,200,255); GRN=(64,210,160); WHT=(255,255,255); MUT=(150,172,205)
_fc={}
def font(p,s):
    s=int(round(s/2.0)*2); k=(p,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(p,max(s,8))
    return _fc[k]
def eo(p): p=min(max(p,0.0),1.0); return 1-(1-p)**3
def eob(p):
    p=min(max(p,0.0),1.0); c1=1.8; c3=c1+1; return 1+c3*(p-1)**3+c1*(p-1)**2
def bars_mark(d,x,y,h,col_main=(255,255,255),col_acc=ACC):
    hs=[.42,.72,1.0,.6,.32]; w=h*.13; g=h*.05
    for i,k in enumerate(hs):
        bh=h*k; xx=x+i*(w+g)
        d.rounded_rectangle([xx,y-bh/2,xx+w,y+bh/2],radius=w/2,fill=(col_acc if i==2 else col_main)+(255,))
def mark_w(h): return h*.13*5+h*.05*4
def make_bg():
    img=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(img)
    for y in range(H):
        f=y/H; d.line([(0,y),(W,y)],fill=(int(8+16*f),int(13+22*f),int(26+40*f)))
    g=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for r,a in [(900,26),(620,30),(380,34)]: gd.ellipse([W//2-r,H//2-r,W//2+r,H//2+r],fill=(40,110,210,a))
    return Image.alpha_composite(img.convert("RGBA"),g.filter(ImageFilter.GaussianBlur(110))).convert("RGB")
BG=make_bg()
import random
_rg=random.Random(7); PARTS=[(_rg.uniform(0,W),_rg.uniform(0,H),_rg.uniform(8,24),_rg.uniform(0.3,1.0),_rg.uniform(0,6.28)) for _ in range(40)]
def drift(img,t):
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); pts=[]
    for (x,y,sp,a,ph) in PARTS:
        px=(x+sp*t*3)%W; py=(y+math.sin(t*0.8+ph)*30)%H
        pts.append((px,py)); d.ellipse([px-3,py-3,px+3,py+3],fill=(150,200,255,int(100*a)))
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            dx=pts[i][0]-pts[j][0]; dy=pts[i][1]-pts[j][1]
            if dx*dx+dy*dy<200*200: d.line([pts[i],pts[j]],fill=(110,170,235,24),width=1)
    img.paste(ov,(0,0),ov)
def fit(d,s,f,maxw,size,minsize=40):
    while d.textlength(s,font=font(f,size))>maxw and size>minsize: size-=2
    return size
def txt(img,s,y,size,col=WHT,t=0,delay=0,maxw=1700,f=FB):
    p=eo((t-delay)/0.35)
    if p<=0: return
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    size=fit(d,s,f,maxw,size); yy=y+int(30*(1-p))
    d.text((W//2,yy),s,font=font(f,size),fill=col+(int(255*p),),anchor="mm")
    img.paste(ov,(0,0),ov)
def card(img,cx,cy,w,h,s,size,t,delay,col=WHT,outline=(40,64,100),fill=CARD,lab=None):
    p=eob((t-delay)/0.4)
    if t<delay: return
    sc=max(p,0.05); ww=int(w*sc); hh=int(h*sc)
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); a=int(255*min(1,(t-delay)/0.2))
    d.rounded_rectangle([cx-ww//2,cy-hh//2,cx+ww//2,cy+hh//2],radius=26,fill=fill+(a,),outline=outline+(a,),width=4)
    if sc>0.9:
        size=fit(d,s,FB,w-60,size); d.text((cx,cy),s,font=font(FB,size),fill=col+(a,),anchor="mm")
    img.paste(ov,(0,0),ov)
def chip(img,cx,cy,s,col,t,delay,size=64):
    p=eob((t-delay)/0.4)
    if t<delay: return
    ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); f=font(FB,int(size*max(p,0.3)))
    tw=d.textlength(s,font=f); w=tw+120; h=size+70
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],radius=h/2,fill=(14,24,42,255),outline=col+(255,),width=6)
    d.text((cx,cy),s,font=f,fill=col+(255,),anchor="mm")
    img.paste(ov,(0,0),ov)
def disclosure(img):
    d=ImageDraw.Draw(img); d.text((W//2,H-46),"AI voice \u00b7 AI-generated narration",font=font(FU,30),fill=MUT,anchor="mm")
def sub_chip(img,cx,cy,t,delay,size=56,solid=False):
    if t<delay: return
    p=eo((t-delay)/0.3); ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    f=font(FB,size); tw=d.textlength("SUBSCRIBE",font=f); w=tw+110; h=size+60; a=int(255*p)
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],radius=h/2,fill=(ACC if solid else (14,24,42))+(a,),outline=ACC+(a,),width=6)
    d.text((cx,cy),"SUBSCRIBE",font=f,fill=WHT+(a,),anchor="mm"); img.paste(ov,(0,0),ov)

def s1(img,t):
    txt(img,"THREE AI STORIES BROKE OVERNIGHT.",420,118,WHT,t,0.0)
    txt(img,"ONE MATTERS.",620,170,ACC,t,2.6)
def s2(img,t):
    p=eob(t/0.5); d=ImageDraw.Draw(img); h=int(300*max(p,0.2))
    bars_mark(d,W//2-mark_w(300)/2,400,h)
    txt(img,"AI PULSE",760,170,WHT,t,0.3)
def s3(img,t):
    xs=[W//2-560,W//2,W//2+560]
    for i,(s,c) in enumerate([("ONE STORY",WHT),("30 SECONDS",ACC),("NAMED SOURCE",WHT)]):
        card(img,xs[i],H//2,500,300,s,64,t,0.2+i*0.9,c)
def s4(img,t):
    txt(img,"NO THREADS.",440,170,WHT,t,0.0)
    txt(img,"NO 40-MINUTE PODCAST.",640,130,ACC,t,1.4)
def s5(img,t):
    for i,(s,c) in enumerate([("CONFIRMED",GRN),("REPORTED",CY),("RUMOR",MUT)]):
        chip(img,W//2,300+i*240,s,c,t,0.3+i*1.8,size=96)
def s6(img,t):
    txt(img,"ONE QUESTION AT THE END",H//2-20,130,WHT,t,0.0)
def s7(img,t):
    txt(img,"NEW SHORTS WHEN THERE IS A STORY",440,104,WHT,t,0.0)
    txt(img,"WORTH YOUR 30 SECONDS",620,130,ACC,t,0.9)
def s8(img,t):
    txt(img,"ONE AI STORY THAT MATTERS,",400,124,WHT,t,0.0)
    txt(img,"EVERY DAY.",570,170,ACC,t,0.5)
    sub_chip(img,W//2,790,t,1.3)
def s9(img,t):
    d=ImageDraw.Draw(img); p=eob(t/0.4)
    bars_mark(d,W//2-mark_w(160)/2,330,int(160*max(p,0.2)))
    sub_chip(img,W//2,640,t,0.3,size=100,solid=True)
    txt(img,"AI Pulse",850,64,MUT,t,0.6)
SC=[("tr1",s1),("tr2",s2),("tr3",s3),("tr4",s4),("tr5",s5),("tr6",s6),("tr7",s7),("promise",s8),("tr9",s9)]
def wavpath(k):
    import glob; return sorted(glob.glob(f"/downloads/{k}-*.wav") or glob.glob(f"/downloads/{k}.wav"))[-1]
def probe(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]).decode())
def frame(fn,t,tg):
    img=BG.copy(); drift(img,tg); fn(img,t); disclosure(img); return img
if __name__=="__main__":
    mode=sys.argv[1]; durs=[probe(wavpath(k)) for k,_ in SC]
    if mode=="frames":
        for i,((k,fn),du) in enumerate(zip(SC,durs)):
            frame(fn,max(du-0.25,0.1),sum(durs[:i])+du-0.25).save(f"/tmp/trl/f{i+1}.png")
        print(durs)
    else:
        od="/tmp/trl/out"; os.makedirs(od,exist_ok=True); T0=time.time(); tg=0
        for i,((k,fn),du) in enumerate(zip(SC,durs)):
            seg=f"{od}/seg{i}.mp4"; n=int(round(du*FPS)); base=sum(durs[:i])
            if os.path.exists(seg): continue
            if time.time()-T0>85: print("budget"); sys.exit(0)
            enc=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","24","-pix_fmt","yuv420p",seg+".tmp.mp4"],stdin=subprocess.PIPE)
            for f in range(n):
                enc.stdin.write(frame(fn,f/FPS,base+f/FPS).tobytes())
            enc.stdin.close(); enc.wait(); os.rename(seg+".tmp.mp4",seg)
        open(f"{od}/v.txt","w").write("".join(f"file 'seg{i}.mp4'\n" for i in range(len(SC))))
        open(f"{od}/a.txt","w").write("".join(f"file '{wavpath(k)}'\n" for k,_ in SC))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{od}/a.txt","-ar","44100","-ac","1",f"{od}/a.wav"],check=True)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{od}/v.txt","-i",f"{od}/a.wav","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart","/downloads/trailer.mp4"],check=True)
        print("done")
