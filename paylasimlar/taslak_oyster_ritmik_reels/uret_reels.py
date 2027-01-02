# Oyster Pırlanta (Kayseri İldem) — ritmik detay reels (havuz 2026-10-15_01): kemerler, delikli bakır kolon, yuvarlak nişler,
# sarkıt lambalar; vuruşa oturan kesmeler (0,5–2 vuruş), her kesmede kısa derinlikli hareket, ortada sabit daktilo satırı.
# Kaynaklar 1080 px (şablonlu) → cropframe + sr.py x4 (CLAUDE.md: yakın kadrajlar büyütmesiz kullanılmaz).
# Kullanılmamış kareler: 4, 6, 7, 9, 11, 12, 13 (IG arşivi dhash ≥64). Ekim reels'i ve Aralık karuseli 'Yeni klasör' serisini kullandı.
# Kapak: RENDER (şablon: yok = yazısız) — Ahmet 2.1.2027: 'anasayfada aşırı fazla eskiz' → eskiz kapak yerine render. 9:16 içinde ortadaki 3:4.
import sys,os,json,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I, sr, ritmik_reel
from PIL import Image,ImageFilter
P=R+'/kaynak/PROJELER/OYSTER PIRLANTA/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
BPM=116
K=[('13.jpg',(0.45,0.50,1.0),2,{'dolly':0.06}),       # genel: delikli kolon, tezgâh
   ('11.jpg',(0.50,0.42,1.4),1,{'dolly':0.05}),       # istiridye logosu
   ('11.jpg',(0.17,0.50,1.3),1,{'ty':-0.03}),         # delikli bakır panel
   ('7.jpg',(0.35,0.35,1.5),1,{'tx':0.03}),           # yuvarlak nişler
   ('7.jpg',(0.66,0.28,1.5),1,{'dolly':0.05}),        # kemer lambalar
   ('7.jpg',(0.80,0.74,1.6),0.5,{'dolly':0.04}),      # cam fanus, kolye
   ('6.jpg',(0.88,0.30,1.6),0.5,{'ty':0.03}),         # sarkıt lambalar, logo
   ('6.jpg',(0.24,0.45,1.3),1,{'dolly':0.05}),        # kemerli vitrin
   ('9.jpg',(0.25,0.16,1.6),1,{'tx':0.03}),           # yay kollu sarkıtlar
   ('9.jpg',(0.45,0.76,1.4),1,{'tx':-0.03}),          # yivli tezgâh ayakları
   ('12.jpg',(0.45,0.35,1.3),1,{'ty':0.03}),          # bakır huni, delikli kolon
   ('12.jpg',(0.38,0.80,1.6),0.5,{'dolly':0.04}),     # zemin halkası, sehpa
   ('4.jpg',(0.42,0.10,1.7),1,{'tx':0.03}),           # kristal avize
   ('4.jpg',(0.70,0.62,1.3),1,{'dolly':0.05}),        # kemerler, koltuklar
   ('9.jpg',(0.72,0.50,1.5),1,{'dolly':0.05}),        # ahşap lamel duvar, niş
   ('11.jpg',(0.80,0.55,1.6),0.5,{'tx':-0.03}),       # yuvarlak niş
   ('13.jpg',(0.62,0.50,1.0),2,{'dolly':0.08})]       # final: kolon ve logo duvarı
def main():
    sp={'bpm':BPM,'sabit_yazi':'kemerlerle çerçevelenen ışık.','logo_end':R+'/marka/logo_kapanis_kareleri',
        'kesmeler':[{'file':P+f,'win':list(w),'vurus':v,'move':m} for f,w,v,m in K]}
    json.dump(sp,open(O+'spec.json','w'),indent=1,ensure_ascii=False)
    tmp='/home/claude/oyster_ritmik'; ritmik_reel.main(O+'spec.json',tmp); fr=tmp+'_fr'
    n=len(os.listdir(fr)); beat=60/BPM; icerik=sum(v for *_,v,_ in K)*beat
    dur=n/30+0.4; cuts=[]; t=0
    for *_,v,_ in K: cuts.append(t); t+=v*beat
    muzik.keman_ritmik(O+'muzik.wav',dur,cuts[1:],end_at=icerik,root=66,scale='dorian',bpm=BPM,seed=181)
    muzik.kaydet(R+'/muzik_kayit.json','oyster_ritmik_reels','keman_ritmik',66,'dorian',181)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{fr}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'oyster_ritmik_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write("Oyster Pırlanta: kemerler, bakır dokular ve vitrini çerçeveleyen ışık.\n\n#içmimari #mağazatasarımı #retaildesign #Kayseri #MotifoMimarlık")
    print('ok',n,n/30,'icerik',icerik)
def kapak():
    C={}
    def L(p):
        b=os.path.basename(p)
        if b not in C: C[b]=Image.open(sr.buyut(P+b)).convert('RGB')
        return C[b]
    I.load=L
    t=I.sade(P+'13.jpg',35,'','',stil='yok',fx=0.62)  # kapakta proje adı yok (Ahmet 2.1.2027)
    t.save(O+'izgara_34.jpg',quality=93)
    bg=I.cover(L(P+'13.jpg'),1080,1920,0.62).filter(ImageFilter.GaussianBlur(22))
    bg.paste(t,(0,240)); bg.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if 'kapak' in sys.argv: kapak()
    else: main()
