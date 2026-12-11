# Florya Mavikoru — dış cephe, yavaş derinlikli reels; final sahnede aynı kadrajda gündüzden akşama geçiş.
# Kaynaklar 3600 px → cropframe ile kırpılır, SR gerekmez (CLAUDE.md). İç mekân (Ekim reels'i) ve '1 gece' (panorama) kullanılmadı.
# Izgara döngüsü: RENDER (1/4) — kapak şablonu 'kenar' (son render kapaklar: dergi, alt_orta).
import sys,os,shutil,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I
from parallax import shot_frames, ease
from cropframe import crop_render
from reel import shade, overlay
from PIL import Image, ImageFilter
P=R+'/kaynak/PROJELER/FLORYA MAVİKORU/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
FPS=30; XF=int(0.6*FPS)
# (gündüz, akşam|None, süre, pencere (cx,cy,zoom), hareket, geçiş (başlangıç, uzunluk) sn, kicker, başlık)
SH=[('4.jpg',None,4.4,(0.45,0.50,1.0),{'dolly':0.08,'ty':-0.01},None,'KONUT  ·  FLORYA','Florya Mavikoru'),  # kuşbakışı, ormanın içinde
    ('6.jpg',None,4.0,(0.50,0.50,1.0),{'dolly':0.06,'tx':0.02},None,'',''),                                   # bloklar arası bahçe
    ('8.jpg',None,4.0,(0.55,0.55,1.0),{'dolly':0.07},None,'',''),                                              # giriş ve tabela
    ('2.jpg','2 gece.jpg',7.0,(0.55,0.45,1.0),{'dolly':0.07,'tx':-0.015},(2.2,2.8),'','')]                       # cadde cephesi, gündüz → akşam
def main():
    tmp='/home/claude/florya_fr'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    n=0; tail=[]; cuts=[]
    for si,(a,b,dur,win,mv,gec,kic,bas) in enumerate(SH):
        N=int(dur*FPS); A=shot_frames(crop_render(P+a),win,N,mv)
        B=shot_frames(crop_render(P+b),win,N,mv) if b else None
        last=si==len(SH)-1; prev=tail; tail=[]; cuts.append(n/FPS)
        for i in range(N):
            f=next(A)
            if B is not None: f=Image.blend(f,next(B),ease((i/FPS-gec[0])/gec[1]))
            f=overlay(shade(f),kic,bas,i/FPS,dur,'bottom')
            if i<len(prev): f=Image.blend(prev[i],f,ease((i+1)/(len(prev)+1)))
            if not last and i>=N-XF: tail.append(f); continue
            f.save(f'{tmp}/f{n:05d}.jpg',quality=93); n+=1
    end_at=n/FPS; lastf=Image.open(f'{tmp}/f{n-1:05d}.jpg'); LD=R+'/marka/logo_kapanis_kareleri'
    for k,name in enumerate(sorted(os.listdir(LD))[3:]):
        f=Image.open(os.path.join(LD,name)).convert('RGB')
        if k<24: f=Image.blend(lastf,f,ease((k+1)/24))
        f.save(f'{tmp}/f{n:05d}.jpg',quality=93); n+=1
    dur=n/FPS+0.4
    muzik.keman(O+'muzik.wav',dur,cuts[1:],end_at=end_at,root=66,scale='majör',bpm=66,seed=149)
    muzik.kaydet(R+'/muzik_kayit.json','florya_reels_dis_cephe','keman',66,'majör',149)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'florya_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write('Florya Mavikoru: ormanın içinde, gündüzden akşama aynı sakin cephe.\n\n#konutprojesi #cephetasarımı #Florya #mimarlık #MotifoMimarlık')
    print('ok',n,n/FPS,'icerik',end_at)
def kapak():
    src=crop_render(P+'8.jpg')
    I.load=lambda p: src
    t=I.sade('8.jpg',29,'Florya Mavikoru','Konut · Florya',stil='kenar',fx=0.42)
    t.save(O+'izgara_34.jpg',quality=93)
    bg=I.cover(src,1080,1920,0.42).filter(ImageFilter.GaussianBlur(22))
    bg.paste(t,(0,240)); bg.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if 'kapak' in sys.argv: kapak()
    else: main()
