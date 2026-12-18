# 'İki kat, iki ışık' — REPORTAGE SLYVANA PROJECT (ilk kez paylaşılıyor; konum bilinmiyor → yazılmaz).
# Yavaş, derinlikli iç mekân reels (parallax.py, Depth Anything V2): aydınlık salon katından karanlık bodrum salonuna iner.
# Kaynaklar 3576 px → cropframe ile şablon kırpılır, SR gerekmez (CLAUDE.md). TV ekranı ağırlıklı 'A kopya 2' kullanılmadı;
# diğer karelerde pencere TV'yi dışarıda bırakacak şekilde seçildi.
# Izgara döngüsü: KOYU çizim (3/4) — reels kapağı koyu zemin + altın eskiz (raf bölmesi ve merdiven), 9:16 içinde ortadaki 3:4.
import sys,os,shutil,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I
from parallax import shot_frames, ease
from cropframe import crop_render
from reel import shade, overlay
from PIL import Image
P=R+'/kaynak/PROJELER/REPORTAGE SLYVANA PROJECT/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
FPS=30; XF=int(0.6*FPS)
C={}
def SRC(f):
    if f not in C: C[f]=crop_render(P+f).convert('RGB')
    return C[f]
# (kaynak, süre, pencere (cx,cy,zoom), hareket, kicker, başlık)
SH=[('A kopya.jpg',4.4,(0.47,0.50,1.0),{'dolly':0.08,'tx':0.015},'KONUT  ·  İÇ MİMARİ','İki kat, iki ışık'),  # salon, pencere önü
    ('A kopya 3.jpg',4.0,(0.42,0.52,1.0),{'dolly':0.06,'tx':-0.02},'',''),                                       # yemek alanı, mermer panel
    ('A.jpg',4.0,(0.30,0.50,1.0),{'dolly':0.07},'',''),                                                         # raf bölmesi ve merdiven
    ('A kopya 4.jpg',4.2,(0.30,0.52,1.0),{'dolly':0.07,'ty':0.01},'',''),                                       # bodrum: merdiven ve bilardo
    ('A kopya 5.jpg',4.6,(0.62,0.52,1.0),{'dolly':0.08},'','')]                                                 # final: koyu salon
def main():
    tmp='/home/claude/ikikat_fr'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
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
    muzik.keman(O+'muzik.wav',dur,cuts[1:],end_at=end_at,root=61,scale='lidya',bpm=68,seed=157)
    muzik.kaydet(R+'/muzik_kayit.json','iki_kat_reels','keman',61,'lidya',157)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'iki_kat_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write('Aydınlık bir salon katından koyu tonlu bir bodrum salonuna: aynı evde iki ayrı ışık.\n\n#içmimari #interiordesign #konuttasarımı #mimarlık #MotifoMimarlık')
    print('ok',n,n/FPS,'icerik',end_at)
def kapak():
    I.load=lambda p: SRC(os.path.basename(p))
    t=I.cizim(P+'A.jpg',31,'İki kat, iki ışık','Salon ve merdiven · Konut','İç mimari',fx=0.33,koyu=True)
    t.save(O+'izgara_34.jpg',quality=93)
    c=Image.new('RGB',(1080,1920),(30,28,26)); c.paste(t,(0,240)); c.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if 'kapak' in sys.argv: kapak()
    else: main()
