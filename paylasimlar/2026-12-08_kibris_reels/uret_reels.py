# Kıbrıs (KKTC) — yavaş, derinlikli iç mekân reels (parallax.py, Depth Anything V2); son 3 reels ritmikti → bu hafta sakin tempo.
# Kaynaklar 1080 px şablonlu → cropframe + sr.py (Real-ESRGAN x4). KIBRIS 1 ve 5 story'lerde kullanıldı; burada 7,2,3,6,4.
# Izgara döngüsü: KOYU çizim (3/4) — reels kapağı koyu zemin + altın eskiz, 9:16 içinde ortadaki 3:4.
import sys,os,shutil,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I, sr
from parallax import shot_frames, ease
from reel import shade, overlay
from PIL import Image
P=R+'/kaynak/PROJELER/KIBRIS/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
FPS=30; XF=int(0.6*FPS)
SRC=lambda f: Image.open(sr.buyut(P+f)).convert('RGB')
# (kaynak, süre, pencere (cx,cy,zoom), hareket, kicker, başlık)
SH=[('7.jpg',4.2,(0.50,0.50,1.0),{'dolly':0.09},'KKTC','Kıbrıs'),          # koridor, ahşap ve ışık
    ('2.jpg',4.0,(0.45,0.52,1.0),{'tx':0.03,'dolly':0.04},'',''),            # taş duvar önünde vitrin
    ('3.jpg',4.0,(0.55,0.52,1.0),{'dolly':0.08},'',''),                      # spa odası, kemerli niş
    ('6.jpg',3.8,(0.50,0.50,1.0),{'tx':-0.03,'dolly':0.04},'',''),           # toplantı salonu
    ('4.jpg',4.4,(0.50,0.48,1.0),{'dolly':0.07,'ty':-0.01},'','')]           # final: uzun masa, tavan ışığı
def main():
    tmp='/home/claude/kibris_fr'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    n=0; tail=[]; cuts=[]
    for si,(a,dur,win,mv,kic,bas) in enumerate(SH):
        N=int(dur*FPS); A=shot_frames(SRC(a),win,N,mv)
        last=si==len(SH)-1; prev=tail; tail=[]; cuts.append(n/FPS)
        for i in range(N):
            f=overlay(shade(next(A)),kic,bas,i/FPS,dur,'bottom')
            if i<len(prev): f=Image.blend(prev[i],f,ease((i+1)/(len(prev)+1)))
            if not last and i>=N-XF: tail.append(f); continue
            f.save(f'{tmp}/f{n:05d}.jpg',quality=93); n+=1
    end_at=n/FPS; lastf=Image.open(f'{tmp}/f{n-1:05d}.jpg'); LD=R+'/marka/logo_kapanis_kareleri'
    for k,name in enumerate(sorted(os.listdir(LD))[3:]):
        f=Image.open(os.path.join(LD,name)).convert('RGB')
        if k<24: f=Image.blend(lastf,f,ease((k+1)/24))
        f.save(f'{tmp}/f{n:05d}.jpg',quality=93); n+=1
    dur=n/FPS+0.4
    muzik.keman(O+'muzik.wav',dur,cuts[1:],end_at=end_at,root=62,scale='lidya',bpm=70,seed=137)
    muzik.kaydet(R+'/muzik_kayit.json','kibris_reels','keman',62,'lidya',137)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'kibris_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write('Kıbrıs: ahşap, taş ve dolaylı ışıkla kurulan sakin bir iç mekân dili.\n\n#içmimari #interiordesign #KKTC #mimarlık #MotifoMimarlık')
    print('ok',n,n/FPS,'icerik',end_at)
def kapak():
    I.load=lambda p: Image.open(sr.buyut(p)).convert('RGB')
    t=I.cizim(P+'4.jpg',27,'Kıbrıs','Toplantı salonu · KKTC','İç mimari',fx=0.5,koyu=True)
    t.save(O+'izgara_34.jpg',quality=93)
    c=Image.new('RGB',(1080,1920),(30,28,26)); c.paste(t,(0,240)); c.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if 'kapak' in sys.argv: kapak()
    else: main()
