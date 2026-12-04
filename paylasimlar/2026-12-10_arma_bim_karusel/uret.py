# Arma (İstanbul Bahçeşehir) — BİM karuseli, 3 sayfa (CLAUDE.md tarifi):
# 1) bim_manset krem eskiz kapak (A-A kesiti şeffaf)  2) orijinal BİM (BETON_BEKLI, kesit zaten betonarme) + şematik oklar
# 3) BİM inşaat animasyonu (araclar/bim3d çıktısı, hiç paylaşılmamış taslak) + yeni keman müziği.
# Izgara döngüsü: KREM çizim (4/4) — "BİM şeffaf görsel krem çizim yerine geçebilir".
# Sahte eleman yok; renk→sistem eşlemesi bilinmediği için etiketler genel (rezervuar, düşey hat, döşeme).
import sys,os,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I, muzik
from PIL import Image
P=R+'/kaynak/PROJELER/BAHADIR_ARMA/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
INK=I.INK if hasattr(I,'INK') else (40,34,28)
def kapak():
    k=I.bim_manset(P+'A-A_KESİTİ-ŞEFFAF.jpg',['Görünmeyeni de','tasarlıyoruz.'],'Arma  ·  İstanbul Bahçeşehir',
                   kutu=(760,30,2360,1520),koyu=False)
    k.save(O+'izgara_34/01.jpg',quality=93); return k
def aciklamali():
    src=Image.open(P+'BETON_BEKLI.jpg').convert('RGB').crop((1312,0,2475,1549))
    TUR=(214,140,40); KIR=(200,40,40); GRI=(120,112,104); MAV=(40,90,190)
    notlar=[('Gömme rezervuar',(375,795),(80,560),KIR),
            ('Düşey tesisat hattı',(567,662),(600,470),TUR),
            ('Betonarme döşeme',(872,800),(560,900),GRI),
            ('Yatay dağıtım hattı',(436,1203),(80,1290),MAV)]
    a=I.bim_aciklamali(src,notlar,baslik='BİM  ·  ARMA',sayfa=2,toplam=3)
    a.save(O+'izgara_34/02.jpg',quality=93); return a
def animasyon():
    src=R+'/paylasimlar/taslak_bim_karusel/03_animasyon.mp4'; dur=30.6; end_at=27.2
    muzik.keman(O+'muzik.wav',dur+0.4,[],end_at=end_at,root=60,scale='majör',bpm=76,seed=131)
    muzik.kaydet(R+'/muzik_kayit.json','arma_bim_karusel_anim','keman',60,'majör',131)
    # taslak 1080x1440 içinde 810 px genişlikte (yanlarda siyah bant) → bant kesilir; 4:5 (1080x1350) ve 3:4 sürümlerde
    # içerik ortada, yanlar kenar pikselleriyle uzatılır (siyah bant yok)
    def yap(Wd,Hd,out,ses=True):
        fw=round(810*Hd/1440); fw+=fw%2
        L=(Wd-fw)//2
        fc=(f'[0:v]crop=806:1440:136:0,scale={fw}:{Hd},pad={Wd}:{Hd}:{L}:0,'
            f'fillborders=left={L}:right={Wd-fw-L}:mode=smear,format=yuv420p[v]')
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-i',O+'muzik.wav','-filter_complex',fc,'-map','[v]','-map','1:a',
                        '-c:v','libx264','-crf','19','-r','30','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
    yap(1080,1350,O+'03.mp4'); yap(1080,1440,O+'izgara_34/03.mp4')
def main():
    os.makedirs(O+'izgara_34',exist_ok=True)
    k=kapak(); a=aciklamali()
    I.dort_bes(k).save(O+'01.jpg',quality=93); I.dort_bes(a).save(O+'02.jpg',quality=93)
    if 'gorsel' not in sys.argv: animasyon()
    open(O+'aciklama.txt','w').write('Arma’da tesisat, duvar örülmeden önce modelde yerini buldu.\n\n#BİM #Archicad #mimarlık #tesisat #MotifoMimarlık')
if __name__=='__main__': main()
