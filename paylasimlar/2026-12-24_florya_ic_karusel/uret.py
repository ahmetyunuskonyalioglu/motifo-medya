# Florya Mavikoru — daire içi tasarım karuseli. Izgara döngüsü: KREM çizim (4/4, kapak eskiz).
# Akış: 1 krem eskiz kapak → 2 aynı karede eskizden render'a yumuşak geçiş → tam ekran renderlar (sade_sayfa, tek küçük etiket).
# Kaynaklar 'İÇ MEKAN' 1380–3600 px, şablonsuz → SR'siz (CLAUDE.md: SR sadece küçük kaynaklara); 3:4 kırpımlar ≥1380 px genişlikte.
# 1.jpg dar (1380 px) → 3:4 için zoom 1,1. Ekim ritmik reels'inde kullanılan 3,5,6,7,9,10,12,5,14 kullanılmadı. 2 ve 11'deki sol siyah şerit kırpımla dışarıda bırakıldı.
import sys,os
import numpy as np
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I
from PIL import Image
P=R+'/kaynak/PROJELER/FLORYA MAVİKORU/İÇ MEKAN/'; O=os.path.dirname(os.path.abspath(__file__))+'/'
os.makedirs(O+'izgara_34',exist_ok=True)
C={}
def L(f):
    if f not in C: C[f]=Image.open(P+f).convert('RGB')
    return C[f]
I.load=lambda p: L(os.path.basename(p))
def kirp(f,fx,fy=0.5,z=1.0):
    src=L(f); h=src.height/z; w=h*3/4
    x=min(max(0,fx*src.width-w/2),src.width-w); y=min(max(0,fy*src.height-h/2),src.height-h)
    return src.crop((int(x),int(y),int(x+w),int(y+h)))
def gecis(f,fx):
    im=I.cover(kirp(f,fx),I.W,I.H); s=I.sketch(im)
    paper=np.array(I.STONE,np.float32); ink=np.array(I.BRONZE,np.float32)*0.5+np.array(I.INK,np.float32)*0.5
    sk=paper*s[...,None]+ink*(1-s[...,None])
    x=np.linspace(0,1,I.W)[None,:,None]; m=np.clip((x-0.30)/0.32,0,1); m=m*m*(3-2*m)
    out=sk*(1-m)+np.asarray(im,np.float32)*m
    return Image.fromarray(out.astype(np.uint8))
KAP=('4.jpg',0.56)
SAY=[('8.jpg','Yemek köşesi',0.50,0.5,1.0),
     ('1.jpg','Misafir banyosu',0.50,0.5,1.1),
     ('2.jpg','Duş',0.64,0.5,1.0),
     ('13.jpg','Asansör holü',0.62,0.5,1.0)]
top=len(SAY)+2
kap=I.cizim(P+KAP[0],32,'Florya Mavikoru','Daire içi · Florya','İç mimari',fx=KAP[1],koyu=False)
ims=[(kap,KAP[0]),(gecis(KAP[0],KAP[1]),KAP[0])]+[(I.sade_sayfa(kirp(f,fx,fy,z),e,sayfa=i+3,toplam=top),f) for i,(f,e,fx,fy,z) in enumerate(SAY)]
for i,(im,f) in enumerate(ims):
    im.save(O+f'izgara_34/{i+1:02d}.jpg',quality=93)
    I.dort_bes(im,L(f)).save(O+f'{i+1:02d}.jpg',quality=93)
open(O+'aciklama.txt','w').write("Florya Mavikoru'da daire içi: girişten mutfağa, banyodan asansör holüne aynı sakin malzeme dili.\n\n#içmimari #konutprojesi #Florya #mimarlık #MotifoMimarlık")
print('ok',[f for _,f in ims])
