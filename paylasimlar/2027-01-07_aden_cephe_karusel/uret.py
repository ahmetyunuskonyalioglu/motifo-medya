# Aden Rezidans — cephe karuseli. Konum bilinmiyor → yazılmaz.
# Kapak: RENDER (şablon: alt_orta, sadece 'Cephe') — Ahmet 2.1.2027: 'anasayfada aşırı fazla eskiz' → eskiz kapak + geçiş sayfası yerine render kapak.
# Akış: 1 render kapak → tam ekran renderlar (sade_sayfa, tek küçük etiket).
# Kaynaklar 'ADEN REZİDANS 2' 3600 px → cropframe ile şablon kırpılır, SR'siz (CLAUDE.md). Ekim/Kasım'da kullanılan
# 1,2,3,6,7,8,10,14 kullanılmadı; IG arşiviyle dhash mesafesi ≥61 (yeni). 12 (sadece kemer ışığı) ve 4/5 (yatak odası) dışarıda.
import sys,os
import numpy as np
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I
from cropframe import crop_render
from PIL import Image
P=R+'/kaynak/PROJELER/ADEN REZİDANS 2/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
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
def gecis(f,fx,fy=0.5,z=1.0):
    im=I.cover(kirp(f,fx,fy,z),I.W,I.H); s=I.sketch(im)
    paper=np.array(I.STONE,np.float32); ink=np.array(I.BRONZE,np.float32)*0.5+np.array(I.INK,np.float32)*0.5
    sk=paper*s[...,None]+ink*(1-s[...,None])
    x=np.linspace(0,1,I.W)[None,:,None]; m=np.clip((x-0.30)/0.32,0,1); m=m*m*(3-2*m)
    out=sk*(1-m)+np.asarray(im,np.float32)*m
    return Image.fromarray(out.astype(np.uint8))
KAP=('15.jpg',0.5)
SAY=[('13.jpg','Giriş kemeri',0.50,0.5,1.0),
     ('11.jpg','Bahçe duvarı ve kapı',0.56,0.5,1.0),
     ('9.jpg','Sokak cephesi',0.20,0.22,1.35),
     ('16.jpg','Akşam',0.50,0.5,1.0)]
top=len(SAY)+1
kap=I.sade(P+KAP[0],36,'Cephe','Konut',stil='alt_orta',fx=KAP[1])  # kapakta proje adı yok (Ahmet 2.1.2027)
ims=[(kap,KAP[0])]+[(I.sade_sayfa(kirp(f,fx,fy,z),e,sayfa=i+2,toplam=top),f) for i,(f,e,fx,fy,z) in enumerate(SAY)]
for i,(im,f) in enumerate(ims):
    im.save(O+f'izgara_34/{i+1:02d}.jpg',quality=93)
    I.dort_bes(im,L(f)).save(O+f'{i+1:02d}.jpg',quality=93)
open(O+'aciklama.txt','w').write("Aden Rezidans: tek bir kemerin etrafında kurulan, gündüz taşıyla akşam ışığıyla okunan bir cephe.\n\n#mimarlık #cephetasarımı #konutprojesi #architecture #MotifoMimarlık")
print('ok',[f for _,f in ims])
