# Avanos Hamam (ikinci bakış) tasarım karuseli — ızgara döngüsü: RENDER (kapak şablonu: alt_orta).
# Akış: 1 render kapak → tam ekran renderlar (sade_sayfa, tek küçük etiket).
# Kaynaklar 1080 px şablonlu → cropframe + sr.py (Real-ESRGAN x4).
import sys,os
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I, sr
from PIL import Image
P=R+'/kaynak/PROJELER/AVANOS HAMAM/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
C={}
def L(f):
    if f not in C: C[f]=Image.open(sr.buyut(P+f)).convert('RGB')
    return C[f]
I.load=lambda p: L(os.path.basename(p))
def kirp(f,fx,fy=0.5,z=1.0):
    src=L(f); h=src.height/z; w=h*3/4
    x=min(max(0,fx*src.width-w/2),src.width-w); y=min(max(0,fy*src.height-h/2),src.height-h)
    return src.crop((int(x),int(y),int(x+w),int(y+h)))
KAP=('15.jpg',0.62)
SAY=[('17.jpg','Göbek taşı',0.62,0.5,1.0),('18.jpg','Kemer altı',0.40,0.5,1.0),('23.jpg','Mozaik niş',0.50,0.5,1.0),('25.jpg','Cam bölme',0.40,0.5,1.0),('11.jpg','Giriş koridoru',0.50,0.5,1.0)]
top=len(SAY)+1
kap=I.sade(P+KAP[0],26,'Avanos Hamam','Hamam',stil='alt_orta',fx=KAP[1])
ims=[(kap,KAP[0])]+[(I.sade_sayfa(kirp(f,fx,fy,z),e,sayfa=i+2,toplam=top),f) for i,(f,e,fx,fy,z) in enumerate(SAY)]
for i,(im,f) in enumerate(ims):
    im.save(O+f'izgara_34/{i+1:02d}.jpg',quality=93)
    I.dort_bes(im,L(f)).save(O+f'{i+1:02d}.jpg',quality=93)
open(O+'aciklama.txt','w').write("Avanos Hamam’a ikinci bakış: taş kemerler, mermer göbek taşı ve ışıkla yumuşayan mozaik yüzeyler.\n\n#hamamtasarımı #içmimari #Kapadokya #mimarlık #MotifoMimarlık")
print('ok',[f for _,f in ims])
