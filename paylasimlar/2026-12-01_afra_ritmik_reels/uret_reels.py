# Afra Park — ritmik detay reels (havuz 2026-10-15_01): yatak odasından çocuk odasına detaylar,
# vuruşa oturan kesmeler, her kesmede kısa derinlikli hareket, ortada sabit daktilo satırı.
# Kaynaklar 3600 px → SR'siz (CLAUDE.md), sadece şablon kırpılır. TV ekranı/yüzler kadraja alınmaz.
# Kapak: ızgara döngüsünde RENDER (şablon: dergi), 9:16 içinde ortadaki 3:4.
import sys,os,json,subprocess,hashlib
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I, sr, ritmik_reel
from cropframe import crop_render
from PIL import Image,ImageFilter
P=R+'/kaynak/PROJELER/REPORTAGE AFRA PARK PROJECT/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
def buyut_buyuk(path,cache_dir='/home/claude/sr_cache'):
    os.makedirs(cache_dir,exist_ok=True); out=f'{cache_dir}/k_{hashlib.md5(path.encode()).hexdigest()[:12]}.jpg'
    if not os.path.exists(out): crop_render(path).save(out,quality=95)
    return out
sr.buyut=buyut_buyuk; ritmik_reel.sr.buyut=buyut_buyuk
BPM=116
K=[('12.jpg',(0.63,0.14,1.7),2,{'dolly':0.05}),       # avize
   ('12.jpg',(0.61,0.38,1.5),1,{'tx':0.03}),          # kabartma tablolar
   ('12.jpg',(0.47,0.63,1.7),1,{'ty':-0.03}),         # başucu aplik, komodin
   ('12.jpg',(0.13,0.45,1.4),1,{'dolly':0.05}),       # banyo kapısı, duş
   ('3.jpg',(0.73,0.14,1.8),1,{'dolly':0.04}),        # kumaş sarkıt
   ('3.jpg',(0.34,0.86,1.9),2,{'dolly':0.05}),        # kırmızı puf, ahşap
   ('3.jpg',(0.345,0.50,1.7),1,{'ty':0.03}),           # tablo, koridor
   ('3.jpg',(0.85,0.72,1.6),0.5,{'tx':-0.03}),        # dolap kulpları, yastık
   ('8.jpg',(0.90,0.12,1.8),0.5,{'ty':0.03}),         # cam sarkıt
   ('9.jpg',(0.60,0.08,1.8),1,{'dolly':0.05}),        # yıldızlı tavan lambası, tablo
   ('12.jpg',(0.88,0.55,1.5),1,{'tx':-0.03}),         # perde, pencere ışığı
   ('10.jpg',(0.43,0.33,1.5),1,{'dolly':0.05}),       # kemerli yeşil dolap
   ('10.jpg',(0.59,0.42,1.6),0.5,{'ty':-0.03}),       # oyuncak rafı
   ('10.jpg',(0.92,0.33,1.6),0.5,{'tx':-0.03}),       # duvar rafı, kalemler
   ('9.jpg',(0.27,0.35,1.5),1,{'dolly':0.05}),        # aydınlatmalı kitaplık
   ('9.jpg',(0.86,0.60,1.3),1,{'tx':-0.03}),          # şövale, pencere ışığı
   ('12.jpg',(0.70,0.52,1.0),2,{'dolly':0.08})]       # final: yatak odası geneli
def main():
    sp={'bpm':BPM,'sabit_yazi':'ışıkla kurulan bir ev.','logo_end':R+'/marka/logo_kapanis_kareleri',
        'kesmeler':[{'file':P+f,'win':list(w),'vurus':v,'move':m} for f,w,v,m in K]}
    json.dump(sp,open(O+'spec.json','w'),indent=1,ensure_ascii=False)
    tmp='/home/claude/afra_ritmik'; ritmik_reel.main(O+'spec.json',tmp); fr=tmp+'_fr'
    n=len(os.listdir(fr)); beat=60/BPM; icerik=sum(v for *_,v,_ in K)*beat
    dur=n/30+0.4; cuts=[]; t=0
    for *_,v,_ in K: cuts.append(t); t+=v*beat
    muzik.keman_ritmik(O+'muzik.wav',dur,cuts[1:],end_at=icerik,root=64,scale='majör',bpm=BPM,seed=113)
    muzik.kaydet(R+'/muzik_kayit.json','afra_ritmik_reels','keman_ritmik',64,'majör',113)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{fr}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'afra_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write("Afra Park: yumuşak ışık, sakin tonlar ve her odada aynı özen.\n\n#içmimari #konutprojesi #interiordesign #mimarlık #MotifoMimarlık")
    print('ok',n,n/30,'icerik',icerik)
def kapak():
    t=I.tile('render',P+'12.jpg',25,'Afra Park','Konut · Bahçeşehir',stil='dergi',fx=0.68)
    t.save(O+'izgara_34.jpg',quality=93)
    bg=I.cover(Image.open(buyut_buyuk(P+'12.jpg')).convert('RGB'),1080,1920,0.7).filter(ImageFilter.GaussianBlur(22))
    bg.paste(t,(0,240)); bg.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='kapak': kapak()
    else: main()
