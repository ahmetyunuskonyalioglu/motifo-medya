# Afra Park (Bahçeşehir) — daire içi tasarım karuseli. Izgara döngüsü: RENDER (1/4), kapak şablonu alt_orta
# (Afra'nın 1.12 reels kapağı 'dergi' idi → aynı proje tekrarında farklı şablon). Yanındaki kare 24.12 krem eskiz → yan yana aynı şablon yok.
# Kaynaklar 3576 px → cropframe ile şablon kırpılır, SR gerekmez. IG arşivinde olan 'A…' serisi kullanılmadı (dhash kontrolü);
# fisheye/kuşbakışı kareler (1,4,5) ve yüzü bulanık figürlü 14 dışarıda.
import sys,os
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I
from cropframe import crop_render
from PIL import Image
P=R+'/kaynak/PROJELER/REPORTAGE AFRA PARK PROJECT/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
os.makedirs(O+'izgara_34',exist_ok=True)
C={}
def L(f):
    if f not in C: C[f]=crop_render(P+f).convert('RGB')
    return C[f]
I.load=lambda p: L(os.path.basename(p))
def kirp(f,fx,fy=0.5,z=1.0):
    src=L(f); h=src.height/z; w=h*3/4
    x=min(max(0,fx*src.width-w/2),src.width-w); y=min(max(0,fy*src.height-h/2),src.height-h)
    return src.crop((int(x),int(y),int(x+w),int(y+h)))
KAP=('13.jpg',0.56)
SAY=[('7.jpg','Salon',0.72,0.62,1.2),
     ('2.jpg','Yatak odası',0.52,0.5,1.0),
     ('11.jpg','İkinci oda',0.64,0.5,1.0),
     ('15.jpg','Mutfak',0.30,0.5,1.0),
     ('6.jpg','Banyo',0.66,0.5,1.0)]
top=len(SAY)+1
kap=I.sade(P+KAP[0],34,'Afra Park','Daire içi · Bahçeşehir',stil='alt_orta',fx=KAP[1])
ims=[(kap,KAP[0])]+[(I.sade_sayfa(kirp(f,fx,fy,z),e,sayfa=i+2,toplam=top),f) for i,(f,e,fx,fy,z) in enumerate(SAY)]
for i,(im,f) in enumerate(ims):
    im.save(O+f'izgara_34/{i+1:02d}.jpg',quality=93)
    I.dort_bes(im,L(f)).save(O+f'{i+1:02d}.jpg',quality=93)
open(O+'aciklama.txt','w').write("Afra Park'ta bir daire: salondan banyoya aynı sıcak gri, ahşap ve yumuşak ışık.\n\n#içmimari #konutprojesi #Bahçeşehir #mimarlık #MotifoMimarlık")
print('ok',[f for _,f in ims])
