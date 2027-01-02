# Avanos Hamam — ritmik detay reels (havuz 2026-10-15_01): taş duvar, halı kaplı tezgâh, sivri kemerler, fenerler, ahşap kemerli kapılar;
# vuruşa oturan kesmeler (0,5–2 vuruş), her kesmede kısa derinlikli hareket, videoda yazı yok (Ahmet 2.1.2027).
# Kaynaklar 1080 px (şablonlu) → cropframe + sr.buyut (GERÇEK DETAY: Lanczos x4, uydurma yok; derinlik guc 0.35). Hiç kullanılmamış kareler: 1, 3, 4, 5, 6, 7, 9, 12, 24
# (Kasım'daki paylaşılmamış Avanos reels'inin 8/16/19/20/21/22'si ve Aralık karuselinin kareleri kullanılmadı).
# Tezgâhtaki 'Aladdin' yazısı ve yön tabelaları kadraj dışında. Kapak: RENDER, yazısız (yok) — proje adı ve tarif yok (Ahmet 2.1.2027).
import sys,os,json,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, muzik_sf, izgara as I, sr, ritmik_reel
from PIL import Image,ImageFilter
P=R+'/kaynak/PROJELER/AVANOS HAMAM/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
BPM=116
# Ahmet 2.1.2027: düşük çözünürlüklü (1056x586 / 716x796) kaynaklarda zoom/kırpma YOK → 'tam': görselin tamamı, ortada;
# üst/alt aynı görselin bulanık hali. Hafif derinlik hareketi. Zoom'lu ritmik sadece yüksek çözünürlüklü kaynaklarda.
# 2 (ön yüzde 'Aladdin' yazısı), 10, 13 (12'nin tekrarı), 14 (yön tabelaları) kullanılmadı.
K=[('1.jpg',None,2,{'dolly':0.04,'tam':1}),   # fenerli oturma alanı
   ('4.jpg',None,2,{'tx':0.02,'tam':1}),      # sivri kemerler, merdiven, tezgâh
   ('6.jpg',None,2,{'dolly':0.04,'tam':1}),   # tezgâh ve kemerli geçit
   ('3.jpg',None,2,{'tx':-0.02,'tam':1}),     # kırmızı halılı merdiven
   ('5.jpg',None,2,{'dolly':0.04,'tam':1}),   # taş kolonlar, oturma alanı
   ('7.jpg',None,2,{'dolly':0.04,'tam':1}),   # ışıklı kemerli koridor
   ('12.jpg',None,2,{'tx':0.02,'tam':1}),     # ahşap kemerli kapılar
   ('9.jpg',None,2,{'dolly':0.04,'tam':1}),   # koridor
   ('24.jpg',None,3,{'dolly':0.05,'tam':1})]  # final: kemer ve mermer zemin
def main():
    sp={'bpm':BPM,'sabit_yazi':'','logo_end':R+'/marka/logo_kapanis_kareleri',
        'kesmeler':[{'file':P+f,'win':[0.5,0.5,1.0],'vurus':v,'tam':bool(m.pop('tam',0)),'move':m} for f,w,v,m in K]}
    json.dump(sp,open(O+'spec.json','w'),indent=1,ensure_ascii=False)
    tmp='/home/claude/avanos_ritmik'; ritmik_reel.main(O+'spec.json',tmp); fr=tmp+'_fr'
    n=len(os.listdir(fr)); beat=60/BPM; icerik=sum(v for *_,v,_ in K)*beat
    dur=n/30+0.4; cuts=[]; t=0
    for *_,v,_ in K: cuts.append(t); t+=v*beat
    muzik_sf.parca(O+'muzik.wav',dur,icerik,'lounge',root=62,bpm=BPM,seed=1)   # gerçek enstrüman örnekleri (Ahmet seçti: lounge)
    muzik.kaydet(R+'/muzik_kayit.json','avanos_ritmik_reels','sf_lounge',62,'lounge',1)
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
    t=I.sade(P+'7.jpg',35,'','',stil='yok',fx=1.0)  # kapakta proje adı yok (Ahmet 2.1.2027)
    t.save(O+'izgara_34.jpg',quality=93)
    bg=I.cover(L(P+'7.jpg'),1080,1920,1.0).filter(ImageFilter.GaussianBlur(22))
    bg.paste(t,(0,240)); bg.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if 'kapak' in sys.argv: kapak()
    else: main()
