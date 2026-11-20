# Aden Rezidans — ritmik detay reels (havuz 2026-10-15_01): dış kapıdan içeri, vuruşa oturan kesmeler,
# her kesmede kısa derinlikli hareket, ortada sabit daktilo satırı. Kaynaklar 3600 px → SR'siz (CLAUDE.md).
# Kapak: ızgara döngüsünde KOYU çizim (koyu zemin + altın eskiz), 9:16 içinde ortadaki 3:4.
import sys,os,json,subprocess,hashlib
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import muzik, izgara as I, sr, ritmik_reel
from cropframe import crop_render
from PIL import Image
P=R+'/kaynak/PROJELER/ADEN REZİDANS 2/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
def buyut_buyuk(path,cache_dir='/home/claude/sr_cache'):
    """3600 px kaynaklar büyütülmez; sadece şablon kırpılır."""
    os.makedirs(cache_dir,exist_ok=True); out=f'{cache_dir}/k_{hashlib.md5(path.encode()).hexdigest()[:12]}.jpg'
    if not os.path.exists(out): crop_render(path).save(out,quality=95)
    return out
sr.buyut=buyut_buyuk; ritmik_reel.sr.buyut=buyut_buyuk
BPM=120
K=[('10.jpg',(0.47,0.62,1.5),2,{'dolly':0.06}),       # ferforje bahçe kapısı
   ('10.jpg',(0.13,0.55,1.7),1,{'ty':-0.03}),         # aplikli babalar
   ('1.jpg',(0.58,0.40,1.9),1,{'dolly':0.05}),        # pirinç batarya, mutfak
   ('1.jpg',(0.15,0.27,1.6),1,{'tx':0.03}),           # kabartma tablolar
   ('2.jpg',(0.30,0.20,1.8),2,{'dolly':0.025}),        # avize
   ('3.jpg',(0.43,0.42,1.3),1,{'dolly':0.05}),        # yuvarlak ayna, lavabo
   ('3.jpg',(0.19,0.40,1.7),0.5,{'ty':0.03}),         # siyah havlupan
   ('3.jpg',(0.68,0.48,1.6),0.5,{'tx':-0.03}),        # cam duş
   ('8.jpg',(0.45,0.42,1.4),1,{'dolly':0.05}),        # ceviz TV duvarı
   ('8.jpg',(0.15,0.82,1.7),1,{'tx':0.03}),           # tezgâhta havan, tahta
   ('6.jpg',(0.56,0.16,1.8),2,{'dolly':0.025}),        # yatak odası avizesi
   ('7.jpg',(0.47,0.55,1.6),1,{'dolly':0.05}),        # makyaj masası, ayna
   ('7.jpg',(0.62,0.55,1.7),0.5,{'ty':-0.03}),        # dolap kulpu
   ('6.jpg',(0.87,0.45,1.5),0.5,{'tx':-0.03}),        # tül perde, ışık
   ('1.jpg',(0.30,0.72,1.6),1,{'dolly':0.05}),        # koltuk, dallı vazo
   ('2.jpg',(0.55,0.55,1.0),2,{'dolly':0.08})]        # final: salon-mutfak geneli
def main():
    sp={'bpm':BPM,'sabit_yazi':'kapıdan içeri, sakin bir ev.','logo_end':R+'/marka/logo_kapanis_kareleri',
        'kesmeler':[{'file':P+f,'win':list(w),'vurus':v,'move':m} for f,w,v,m in K]}
    json.dump(sp,open(O+'spec.json','w'),indent=1,ensure_ascii=False)
    tmp='/home/claude/aden_ritmik'; ritmik_reel.main(O+'spec.json',tmp); fr=tmp+'_fr'
    n=len(os.listdir(fr)); beat=60/BPM; icerik=sum(v for *_,v,_ in K)*beat
    dur=n/30+0.4; cuts=[]; t=0
    for *_,v,_ in K: cuts.append(t); t+=v*beat
    muzik.keman_ritmik(O+'muzik.wav',dur,cuts[1:],end_at=icerik,root=62,scale='dorian',bpm=BPM,seed=97)
    muzik.kaydet(R+'/muzik_kayit.json','aden_ritmik_reels','keman_ritmik',62,'dorian',97)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{fr}/f%05d.jpg','-i',O+'muzik.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'aden_reels.mp4'],check=True)
    kapak()
    open(O+'aciklama.txt','w').write("Aden Rezidans: ferforje kapıdan içeri; ceviz, keten doku ve yumuşak ışıkla kurulmuş bir daire.\n\n#içmimari #konutprojesi #interiordesign #mimarlık #MotifoMimarlık")
    print('ok',n,n/30,'icerik',icerik)
def kapak():
    I.load=lambda p: Image.open(buyut_buyuk(p)).convert('RGB')
    t=I.cizim(P+'10.jpg',23,'Aden Rezidans','Cepheden iç mekâna','Konut',fx=0.47,koyu=True)
    t.save(O+'izgara_34.jpg',quality=93)
    c=Image.new('RGB',(1080,1920),(30,28,26)); c.paste(t,(0,240)); c.save(O+'reels_kapak.jpg',quality=93)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='kapak': kapak()
    else: main()
