# Yılbaşı 2027 story — konsept: "2027, bir kat planı olarak kendini çizer."
# (2026: 8 Kasım kent planı, 10 Kasım koyu pafta cephe → bu kez krem pafta + PLAN dili: rakamlar duvar olarak çizilir,
#  sonra poşe taraması dolar, kapı açılımları ve ölçü zinciri gelir; antette altın logo, renklerine dokunulmadan.)
# Satış dili yok; tek satır: 'İyi yıllar.' Gelecek yıllarda farklı konsept.
import sys,os,math,shutil,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I, muzik
O=os.path.dirname(os.path.abspath(__file__))+'/'
SS=2; W,H=1080*SS,1920*SS; FPS=30; DUR=10.0
PAPER=(244,240,233); INK=(40,36,32); BR=I.BRONZE
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
def seg(t,a,b): return ease((t-a)/(b-a))
U=84*SS; T=int(0.30*U)                        # birim (rakam ızgarası) ve duvar kalınlığı
X0=(W-(2*3*U+1.3*U))/2; Y0=330*SS              # iki kat: üstte '20', altta '27' (3 birim genişlik, 1,3 birim aralık)
DIG={'2':[[(0,0),(3,0),(3,2.5),(0,2.5),(0,5),(3,5)]],
     '0':[[(0,0),(3,0),(3,5),(0,5),(0,0)]],
     '7':[[(0,0),(3,0),(3,5)]]}
# kapı boşlukları: (rakam sırası, x, y, yön) — boşluk 1 birim, kanat + açılım yayı
# kapı: (rakam, menteşe x,y, kapalı kanat yönü (derece, PIL: 0=sağ 90=aşağı), açılım (+/-90))
DOORS=[(1,0,2.6,270,90),(0,1.0,5,0,-90)]
def P(i,x,y): return (X0+(i%2)*4.3*U+x*U, Y0+(i//2)*6.3*U+y*U)
PATHS=[]
for i,ch in enumerate('2027'):
    for pl in DIG[ch]: PATHS.append([P(i,x,y) for x,y in pl])
def plen(pl): return sum(math.dist(pl[k],pl[k+1]) for k in range(len(pl)-1))
def partial(pl,p):
    L=plen(pl)*p; out=[pl[0]]
    for k in range(len(pl)-1):
        d=math.dist(pl[k],pl[k+1])
        if L>=d: out.append(pl[k+1]); L-=d
        else:
            a,b=pl[k],pl[k+1]; out.append((a[0]+(b[0]-a[0])*L/d,a[1]+(b[1]-a[1])*L/d)); break
    return out
def wall_mask(p):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    for pl in PATHS:
        q=partial(pl,p)
        if len(q)>1:
            d.line(q,fill=255,width=T,joint='curve')
            for pt in q[1:-1]: d.rectangle([pt[0]-T/2,pt[1]-T/2,pt[0]+T/2,pt[1]+T/2],fill=255)
            for pt in (q[0],q[-1]): d.rectangle([pt[0]-T/2,pt[1]-T/2,pt[0]+T/2,pt[1]+T/2],fill=255)
    for i,x,y,a0,sw in DOORS:
        cx,cy=P(i,x,y); ex,ey=cx+U*math.cos(math.radians(a0)),cy+U*math.sin(math.radians(a0))
        d.rectangle([min(cx,ex)-T*0.6,min(cy,ey)-T*0.6,max(cx,ex)+T*0.6,max(cy,ey)+T*0.6],fill=0)
    return m
HATCH=None
def hatch():
    h=Image.new('L',(W,H),0); d=ImageDraw.Draw(h)
    for k in range(-H,W,14*SS): d.line([(k,0),(k+H,H)],fill=255,width=2*SS)
    return h
GRID=None
def grid():
    g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g)
    s=int(U/2)
    for x in range(int(X0)%s,W,s): d.line([(x,0),(x,H)],fill=255,width=1*SS)
    for y in range(int(Y0)%s,H,s): d.line([(0,y),(W,y)],fill=255,width=1*SS)
    return g
F=lambda f,s: ImageFont.truetype(f,s*SS)
LOGO=Image.open(R+'/marka/logo_altin.png'); LOGO.thumbnail((280*SS,280*SS),Image.LANCZOS)
def frame(t):
    global HATCH,GRID
    if HATCH is None: HATCH=hatch(); GRID=grid()
    im=Image.new('RGB',(W,H),PAPER)
    g=seg(t,0.0,1.0)
    im.paste(Image.new('RGB',(W,H),(222,214,202)),(0,0),GRID.point(lambda v:int(v*0.55*g)))
    d=ImageDraw.Draw(im)
    # pafta çerçevesi
    a=seg(t,0.2,1.2); m=60*SS
    if a>0:
        w=int(2*SS); L=a
        d.line([(m,m),(m+(W-2*m)*L,m)],fill=INK,width=w); d.line([(W-m,H-m),(W-m-(W-2*m)*L,H-m)],fill=INK,width=w)
        d.line([(W-m,m),(W-m,m+(H-2*m)*L)],fill=INK,width=w); d.line([(m,H-m),(m,H-m-(H-2*m)*L)],fill=INK,width=w)
    # duvarlar: önce kontur (1,0–5,0 sn), sonra poşe taraması (4,6–6,0)
    p=seg(t,1.0,5.0)
    if p>0:
        mk=wall_mask(p)
        edge=mk.filter(ImageFilter.MaxFilter(5)).point(lambda v:255 if v>0 else 0)
        edge=Image.composite(Image.new('L',(W,H),255),Image.new('L',(W,H),0),edge)
        inner=mk.filter(ImageFilter.MinFilter(3))
        edge=Image.fromarray(np.clip(np.asarray(edge,np.int16)-np.asarray(inner,np.int16),0,255).astype(np.uint8))
        f=seg(t,4.6,6.0)
        if f>0:
            hm=Image.fromarray((np.asarray(HATCH,np.float32)*(np.asarray(mk,np.float32)/255)*0.85*f).astype(np.uint8))
            im.paste(Image.new('RGB',(W,H),INK),(0,0),hm)
        im.paste(Image.new('RGB',(W,H),INK),(0,0),edge)
    d=ImageDraw.Draw(im)
    # kapı kanatları + açılım yayları
    q=seg(t,5.6,7.0)
    if q>0:
        for i,x,y,a0,sw in DOORS:
            hx,hy=P(i,x,y); r=U; ang=a0+sw*q
            d.line([(hx,hy),(hx+r*math.cos(math.radians(ang)),hy+r*math.sin(math.radians(ang)))],fill=INK,width=3*SS)
            lo,hi=sorted([a0,ang]); d.arc([hx-r,hy-r,hx+r,hy+r],lo,hi,fill=BR,width=2*SS)
    # ölçü zinciri (üstte)
    k=seg(t,6.2,7.4)
    if k>0:
        dl=ImageDraw.Draw(im,'RGBA'); col=BR+(int(255*k),)
        yy=Y0-110*SS; xa=P(0,0,0)[0]; xb=P(1,3,0)[0]; xe=xa+(xb-xa)*k
        dl.line([(xa,yy),(xe,yy)],fill=col,width=2*SS)
        for x in (xa,xb):
            if x<=xe+1: dl.line([(x-14*SS,yy+14*SS),(x+14*SS,yy-14*SS)],fill=col,width=3*SS); dl.line([(x,yy-30*SS),(x,yy+70*SS)],fill=col,width=1*SS)
        if k>0.6: dl.text(((xa+xb)/2,yy-18*SS),'2027',font=F(I.INTER_M,26),fill=BR+(int(255*(k-0.6)/0.4),),anchor='ms')
        xv=X0-110*SS; ya=P(0,0,0)[1]; yb=P(2,0,5)[1]; ye=ya+(yb-ya)*k
        dl.line([(xv,ya),(xv,ye)],fill=col,width=2*SS)
        for y_ in (ya,(ya+yb)/2,yb):
            if y_<=ye+1: dl.line([(xv-14*SS,y_+14*SS),(xv+14*SS,y_-14*SS)],fill=col,width=3*SS); dl.line([(xv-30*SS,y_),(xv+70*SS,y_)],fill=col,width=1*SS)
    # başlık ve antet
    h=seg(t,7.2,8.4)
    if h>0:
        dl=ImageDraw.Draw(im,'RGBA')
        dl.text((W/2,1445*SS),'İyi yıllar.',font=F(I.SERIF_I,120),fill=INK+(int(255*h),),anchor='ms')
        I.track(dl,(W/2,1500*SS),I.up('yeni yıl, yeni pafta'),F(I.INTER_M,26),BR+(int(230*h),),8*SS,'m')
    a2=seg(t,0.6,1.6)
    if a2>0:
        dl=ImageDraw.Draw(im,'RGBA'); top=H-m-300*SS
        dl.line([(m,top),(W-m,top)],fill=INK+(int(255*a2),),width=2*SS)
        dl.line([(W-m-330*SS,top),(W-m-330*SS,H-m)],fill=INK+(int(255*a2),),width=2*SS)
        fs=F(I.INTER_M,22); fl=F(I.INTER_L,30)
        for r_,(k1,v1) in enumerate([('PROJE','2027'),('PAFTA','01 / 01'),('TARİH','01.01.2027')]):
            yy=top+50*SS+r_*80*SS
            I.track(dl,(m+50*SS,yy),k1,fs,MUTE_A(a2),6*SS)
            dl.text((m+230*SS,yy-6*SS),v1,font=fl,fill=INK+(int(255*a2),))
        lg=LOGO.copy(); al=lg.getchannel('A').point(lambda v:int(v*seg(t,7.6,8.8)))
        lg.putalpha(al); im.paste(lg,(int(W-m-165*SS-lg.width/2),int(top+150*SS-lg.height/2)),lg)
    return im.resize((1080,1920),Image.LANCZOS)
def MUTE_A(a): return I.MUTE+(int(255*a),)
if __name__=='__main__':
    if 'kare' in sys.argv:
        for tt in [3.0,5.5,9.5]: frame(tt).save(f'/tmp/claude-0/-home-claude-motifo-medya/1b54a2a4-ae3c-5d43-a67a-5fe9d7e8e257/scratchpad/yb_{tt}.jpg',quality=90)
        sys.exit()
    tmp='/home/claude/yb_fr'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    N=int(DUR*FPS)
    for n in range(N): frame(n/FPS).save(f'{tmp}/f{n:05d}.jpg',quality=93)
    muzik.keman(O+'yilbasi.wav',DUR+0.3,[1.0,5.0,7.2],end_at=8.4,root=60,scale='lidya',bpm=72,seed=167)
    muzik.kaydet(R+'/muzik_kayit.json','story_yilbasi_2027','keman',60,'lidya',167)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{tmp}/f%05d.jpg','-i',O+'yilbasi.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'4_cum_yilbasi_2027.mp4'],check=True)
    frame(DUR).save(O+'4_cum_yilbasi_2027_son_kare.jpg',quality=93)
    print('ok')
