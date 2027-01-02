# Avanos Hamam — ritmik detay reels (havuz 2026-10-15_01): taş duvar, halı kaplı tezgâh, sivri kemerler, fenerler, ahşap kemerli kapılar;
# vuruşa oturan kesmeler (0,5–2 vuruş), her kesmede kısa derinlikli hareket, videoda yazı yok (Ahmet 2.1.2027).
# Kaynaklar 1080 px (şablonlu) → cropframe + sr.buyut (GERÇEK DETAY: Lanczos x4, uydurma yok; derinlik guc 0.35). Hiç kullanılmamış kareler: 1, 2, 3, 4, 7, 12, 24
# (Kasım'daki paylaşılmamış Avanos reels'inin 8/16/19/20/21/22'si ve Aralık karuselinin kareleri kullanılmadı).
# Tezgâhtaki 'Aladdin' yazısı ve yön tabelaları kadraj dışında. Kapak: RENDER, yazısız (yok) — proje adı ve tarif yok (Ahmet 2.1.2027).
import sys,os,json,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I, sr, ritmik_reel
from PIL import Image,ImageFilter
P=R+'/kaynak/PROJELER/AVANOS HAMAM/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
BPM=116
# Ahmet 2.1.2027: 'çok fazla zoom var; genel mekân ağırlıklı, ara ara zoom' → 8 genel kadraj (zoom 1.0, 2 vuruş), 3 yakın detay (1 vuruş).
K=[('1.jpg',(0.55,0.50,1.0),2,{'dolly':0.05}),       # genel: fenerli oturma alanı
   ('4.jpg',(0.25,0.50,1.0),2,{'tx':0.03}),           # genel: sivri kemerler, merdiven
   ('2.jpg',(0.62,0.50,1.0),2,{'dolly':0.05}),        # genel: raflar, basamaklar ('Aladdin' yazısı dışarıda)
   ('1.jpg',(0.22,0.70,1.6),1,{'ty':-0.03}),          # yakın: fenerler
   ('3.jpg',(0.35,0.50,1.0),2,{'tx':-0.03}),          # genel: kırmızı halılı merdiven, tezgâh
   ('12.jpg',(0.45,0.50,1.0),2,{'dolly':0.05}),       # genel: ahşap kemerli kapılar
   ('7.jpg',(0.55,0.50,1.0),2,{'dolly':0.06}),        # genel: ışıklı kemerli koridor
   ('24.jpg',(0.72,0.75,1.5),1,{'dolly':0.04}),       # yakın: vazolar, mumlar
   ('1.jpg',(0.86,0.50,1.0),2,{'tx':-0.03}),           # genel: oturma alanı, pencereler
   ('3.jpg',(0.60,0.60,1.4),1,{'dolly':0.05}),        # yakın: halı kaplı tezgâh
   ('24.jpg',(0.45,0.50,1.0),2,{'dolly':0.08})]       # final genel: kemer ve mermer zemin
def main():
    sp={'bpm':BPM,'sabit_yazi':'','logo_end':R+'/marka/logo_kapanis_kareleri',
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
