# Oyster Pırlanta (Kayseri İldem) tasarım karuseli — ızgara döngüsü: RENDER (2/4), kapak şablonu 'cerceve'
# (yan karedeki Florya reels kapağı 'kenar'; önceki render kapaklar: dergi, alt_orta).
# Akış: render kapak → tam ekran renderlar (sade_sayfa, tek küçük etiket). Kapak eskiz değil → geçiş sayfası yok.
# Kaynaklar: 'Yeni klasör' 3600 px → SR'siz (CLAUDE.md); 3.jpg 1080 px → sr.py x4. Ekim reels'inde kullanılan 1,2,5,12,13,14 ve onların
# 3600 px eşleri kullanılmadı.
import sys,os
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I, sr
from cropframe import crop_render
from PIL import Image
P=R+'/kaynak/PROJELER/OYSTER PIRLANTA/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
os.makedirs(O+'izgara_34',exist_ok=True)
C={}
def L(f):
    if f not in C: C[f]=(crop_render(P+f) if f.startswith('Yeni') else Image.open(sr.buyut(P+f))).convert('RGB')
    return C[f]
def kirp(f,fx,fy=0.5,z=1.0):
    src=L(f); h=src.height/z; w=h*3/4
    x=min(max(0,fx*src.width-w/2),src.width-w); y=min(max(0,fy*src.height-h/2),src.height-h)
    return src.crop((int(x),int(y),int(x+w),int(y+h)))
KAP=('Yeni klasör/2 kopya 5.jpg',0.62)
SAY=[('Yeni klasör/2 kopya 4.jpg','Kemerli vitrinler',0.40,0.5,1.0),
     ('Yeni klasör/2 kopya 2.jpg','Delikli bölme',0.20,0.5,1.0),
     ('Yeni klasör/2 kopya 8.jpg','Vitrin duvarı',0.58,0.5,1.0),
     ('3.jpg','Giriş konsolu',0.20,0.5,1.0)]
top=len(SAY)+1
I.load=lambda p: L(KAP[0])
kap=I.sade(KAP[0],30,'Oyster Pırlanta','Mücevher mağazası · Kayseri',stil='cerceve',fx=KAP[1])
ims=[(kap,KAP[0])]+[(I.sade_sayfa(kirp(f,fx,fy,z),e,sayfa=i+2,toplam=top),f) for i,(f,e,fx,fy,z) in enumerate(SAY)]
for i,(im,f) in enumerate(ims):
    im.save(O+f'izgara_34/{i+1:02d}.jpg',quality=93)
    I.dort_bes(im,L(f)).save(O+f'{i+1:02d}.jpg',quality=93)
open(O+'aciklama.txt','w').write("Oyster Pırlanta: kemerler, bakır tonlar ve ışıkla çerçevelenen vitrinler.\n\n#mağazatasarımı #içmimari #Kayseri #mimarlık #MotifoMimarlık")
print('ok',[f for _,f in ims])
