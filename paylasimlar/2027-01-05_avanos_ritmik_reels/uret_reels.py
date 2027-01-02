# Avanos Hamam — ritmik detay reels (havuz 2026-10-15_01): taş duvar, halı kaplı tezgâh, sivri kemerler, fenerler, ahşap kemerli kapılar;
# vuruşa oturan kesmeler (0,5–2 vuruş), her kesmede kısa derinlikli hareket, ortada sabit daktilo satırı.
# Kaynaklar 1080 px (şablonlu) → cropframe + sr.py x4. Hiç kullanılmamış kareler: 1, 2, 3, 4, 7, 12, 14, 24
# (Kasım'daki paylaşılmamış Avanos reels'inin 8/16/19/20/21/22'si ve Aralık karuselinin kareleri kullanılmadı).
# Tezgâhtaki 'Aladdin' yazısı ve yön tabelaları kadraj dışında. Kapak: RENDER, yazısız (yok) — proje adı ve tarif yok (Ahmet 2.1.2027).
import sys,os,json,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I, sr, ritmik_reel
from PIL import Image,ImageFilter
P=R+'/kaynak/PROJELER/AVANOS HAMAM/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
BPM=116
K=[('1.jpg',(0.55,0.50,1.0),2,{'dolly':0.06}),       # fenerli oturma alanı, genel
   ('1.jpg',(0.22,0.70,1.6),1,{'ty':-0.03}),          # fenerler
   ('2.jpg',(0.80,0.55,1.4),1,{'dolly':0.05}),        # aydınlatmalı raflar, basamaklar
   ('4.jpg',(0.15,0.55,1.3),1,{'tx':0.03}),           # beyaz sivri kemerler
   ('3.jpg',(0.60,0.60,1.4),1,{'dolly':0.05}),        # halı kaplı tezgâh
   ('3.jpg',(0.10,0.45,1.5),0.5,{'ty':0.03}),         # kırmızı halılı merdiven
   ('4.jpg',(0.45,0.15,1.6),0.5,{'tx':-0.03}),        # perde, raflar
   ('14.jpg',(0.90,0.35,1.4),1,{'dolly':0.05}),       # ışıklı kabartma duvar
   ('12.jpg',(0.42,0.55,1.2),1,{'dolly':0.05}),       # ahşap kemerli kapı
   ('12.jpg',(0.40,0.08,1.6),0.5,{'tx':0.03}),        # tavandan sarkan halılar
   ('7.jpg',(0.62,0.45,1.3),1,{'dolly':0.06}),        # ışıklı kemer, koridor
   ('7.jpg',(0.80,0.25,1.6),1,{'ty':0.03}),           # fener, kadife perde
   ('24.jpg',(0.72,0.75,1.5),1,{'dolly':0.04}),       # vazolar, mumlar
   ('1.jpg',(0.78,0.30,1.5),1,{'tx':-0.03}),          # pencere perdeleri
   ('24.jpg',(0.45,0.50,1.0),2,{'dolly':0.08})]       # final: kemer ve mermer zemin
def main():
    sp={'bpm':BPM,'sabit_yazi':'taş, halı ve sıcak ışık.','logo_end':R+'/marka/logo_kapanis_kareleri',
        'kesmeler':[{'file':P+f,'win':list(w),'vurus':v,'move':m} for f,w,v,m in K]}
    json.dump(sp,open(O+'spec.json','w'),indent=1,ensure_ascii=False)
    tmp='/home/claude/avanos_ritmik'; ritmik_reel.main(O+'spec.json',tmp); fr=tmp+'_fr'
    n=len(os.listdir(fr)); beat=60/BPM; icerik=sum(v for *_,v,_ in K)*beat
    dur=n/30+0.4; cuts=[]; t=0
    for *_,v,_ in K: cuts.append(t); t+=v*beat
    muzik.keman_ritmik(O+'muzik.wav',dur,cuts[1:],end_at=icerik,root=64,scale='dorian',bpm=BPM,seed=193)
    muzik.kaydet(R+'/muzik_kayit.json','avanos_ritmik_reels','keman_ritmik',64,'dorian',193)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{fr}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'avanos_ritmik_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write("Taş duvarlar, el dokuması halılar ve fenerlerin sıcak ışığıyla kurulan bir hamam.\n\n#içmimari #hamamtasarımı #spadesign #interiordesign #MotifoMimarlık")
    print('ok',n,n/30,'icerik',icerik)
def kapak():
    C={}
    def L(p):
        b=os.path.basename(p)
        if b not in C: C[b]=Image.open(sr.buyut(P+b)).convert('RGB')
        return C[b]
    I.load=L
    t=I.sade(P+'1.jpg',35,'','',stil='yok',fx=0.55)  # kapakta proje adı yok (Ahmet 2.1.2027)
    t.save(O+'izgara_34.jpg',quality=93)
    bg=I.cover(L(P+'1.jpg'),1080,1920,0.55).filter(ImageFilter.GaussianBlur(22))
    bg.paste(t,(0,240)); bg.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if 'kapak' in sys.argv: kapak()
    else: main()
