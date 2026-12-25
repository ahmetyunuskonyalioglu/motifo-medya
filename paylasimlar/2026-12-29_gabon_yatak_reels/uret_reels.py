# Gabon Villası — 'Yatak katı': yavaş, derinlikli iç mekân reels (parallax.py, Depth Anything V2).
# Kaynaklar 1080 px şablonlu → cropframe + sr.py (Real-ESRGAN x4). AFRİKA 31, 19, 16, 23, 14 (hiçbiri daha önce kullanılmadı;
# 26 = müştemilat salonu, 27/28/32/3 müştemilat olabilir → kullanılmadı; 17 = 16'nın kopyası).
# Izgara döngüsü: RENDER (1/4), kapak şablonu 'dergi' (yanındaki 24.12 kare krem eskiz; Gabon'un önceki kapağı 'kenar').
import sys,os,shutil,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I, sr
from parallax import shot_frames, ease
from reel import shade, overlay
from PIL import Image
P=R+'/kaynak/PROJELER/AFRİKA/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
FPS=30; XF=int(0.6*FPS)
SRC=lambda f: Image.open(sr.buyut(P+f)).convert('RGB')
SH=[('31.jpg',4.4,(0.50,0.50,1.0),{'dolly':0.08},'GABON  ·  VİLLA','Yatak katı'),   # geniş yatak odası, bahçe ışığı
    ('19.jpg',4.0,(0.52,0.52,1.0),{'tx':0.025,'dolly':0.04},'',''),                     # kapitone başlık, dar pencereler
    ('16.jpg',4.0,(0.44,0.50,1.0),{'dolly':0.07},'',''),                                 # makyaj masası, yuvarlak ayna
    ('23.jpg',3.8,(0.40,0.50,1.0),{'tx':-0.025,'dolly':0.04},'',''),                     # gri yatak odası, perde ışığı
    ('14.jpg',4.6,(0.36,0.52,1.0),{'dolly':0.08,'ty':-0.01},'','')]                      # final: giyinme odası, altın dikmeli raflar
def main():
    tmp='/home/claude/gabon_fr'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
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
    muzik.keman(O+'muzik.wav',dur,cuts[1:],end_at=end_at,root=65,scale='dorian',bpm=66,seed=173)
    muzik.kaydet(R+'/muzik_kayit.json','gabon_yatak_reels','keman',65,'dorian',173)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'gabon_yatak_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write("Gabon Villası'nın yatak katı: kapitone başlıklar, yumuşak gri tonlar ve altın dikmeli bir giyinme odası.\n\n#içmimari #villatasarımı #yatakodası #mimarlık #MotifoMimarlık")
    print('ok',n,n/FPS,'icerik',end_at)
def kapak():
    I.load=lambda p: SRC(os.path.basename(p))
    t=I.tile('render',P+'31.jpg',33,'Yatak katı','Gabon Villası',stil='dergi',fx=0.36)
    t.save(O+'izgara_34.jpg',quality=93)
    full=I.cover(SRC('31.jpg'),1080,1920,0.5).convert('RGB').filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(24))
    full.paste(t,(0,240)); full.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if 'kapak' in sys.argv: kapak()
    else: main()
