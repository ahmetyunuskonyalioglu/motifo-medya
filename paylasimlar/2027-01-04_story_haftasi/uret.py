# Hafta 4–8 Ocak story'leri: (1) Avanos Hamam kemerli ılıklık, yavaş derinlikli video (1080 px → cropframe + sr.py x4),
# (2) Avanos Hamam ritmik reels duyurusu, (3) Aden Rezidans cephe karuseli duyurusu.
# Duyurularda yeni kaynak kullanılmaz (kendi gönderilerinin 3:4 kapağı).
import sys,os,shutil,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I, muzik, muzik_sf, sr
from parallax import shot_frames, tam_kare_frames, ease
from cropframe import crop_render
from PIL import Image,ImageDraw,ImageFont
O=os.path.dirname(os.path.abspath(__file__))+'/'; P=R+'/kaynak/PROJELER/'
SW,SH=1080,1920; CREAM_BG=(244,240,234)
def kunye(fr,a,ust,alt,y=SH-250):
    fr=fr.convert('RGBA'); g=Image.new('L',(1,256)); [g.putpixel((0,i),int(150*max(0,(i-170)/86)**1.6)) for i in range(256)]
    sh=Image.new('RGBA',fr.size,(14,12,10,0)); sh.putalpha(g.resize(fr.size).point(lambda v:int(v*a))); fr.alpha_composite(sh)
    d=ImageDraw.Draw(fr,'RGBA')
    d.text((SW//2,y),ust,font=ImageFont.truetype(I.SERIF_I,84),fill=(255,255,255,int(250*a)),anchor='ms')
    I.track(d,(SW//2,y+50),I.up(alt),ImageFont.truetype(I.INTER_M,24),(255,255,255,int(200*a)),7,'m')
    return fr.convert('RGB')
def logo_ekle(fr,a,govde=270,y=1500):
    """Ahmet 2.1.2027: proje story'sinde proje adı + altında altın logo. Logo renklerine dokunulmaz (gölgesi dahil, olduğu gibi);
    boyut ve yatay ortalama GÖVDEYE göre (dosyadaki gölge sağa/aşağı taşıyor — tüm kutuya göre ortalamak logoyu sola kaydırıp küçültüyordu)."""
    global _LOGO
    if '_LOGO' not in globals():
        import numpy as np
        lg=Image.open(R+'/marka/logo_altin.png').convert('RGBA'); bb=lg.getbbox(); lg=lg.crop(bb)
        A=np.array(lg.getchannel('A')); ys,xs=np.where(A>128)
        s=govde/(xs.max()-xs.min()+1); lg=lg.resize((round(lg.width*s),round(lg.height*s)),Image.LANCZOS)
        _LOGO=(lg,(xs.min()+xs.max())/2*s,ys.min()*s,(ys.max()-ys.min())*s)
    lg,cx,top,h=_LOGO; fr=fr.convert('RGBA'); l2=lg.copy(); l2.putalpha(l2.getchannel('A').point(lambda v:int(v*a)))
    fr.alpha_composite(l2,(round(SW/2-cx),round(y-top))); return fr.convert('RGB')
def alt_blok(fr,a,ad,yer,ust=1335):
    """Görselin altındaki alana ortalı blok: proje adı (serif italik) + konum (aralıklı küçük harf) + logo."""
    fr=fr.convert('RGBA'); d=ImageDraw.Draw(fr,'RGBA')
    f1=ImageFont.truetype(I.SERIF_I,92); f2=ImageFont.truetype(I.INTER_M,28)
    d.text((SW//2,ust),ad,font=f1,fill=(255,255,255,int(250*a)),anchor='mt')
    if yer: I.track(d,(SW//2,ust+122),I.up(yer),f2,(255,255,255,int(215*a)),8,'m')
    return logo_ekle(fr.convert('RGB'),a,govde=270,y=ust+190)
def avanos_video():
    # Ahmet 2.1.2027: 'bu videoya 1–2 görsel daha ekle' → 19 (kemerli ılıklık) → 16 (göbek taşı) → 21 (vazolar); yumuşak geçiş.
    # Düşük çözünürlük → zoom yok, tam görsel (tam_kare_frames, görsel yukarıda); ad + konum + logo bloğu tüm video boyunca sabit.
    tmp='/home/claude/st_avanos'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    SAH=[('19.jpg',4.2,{'dolly':0.04}),('16.jpg',3.8,{'tx':0.02,'dolly':0.02}),('21.jpg',4.0,{'dolly':0.04})]
    XF=int(0.7*30); n=0; tail=[]
    for si,(f,dsn,mv) in enumerate(SAH):
        src=crop_render(P+'AVANOS HAMAM/'+f).convert('RGB'); N=int(dsn*30)
        A=tam_kare_frames(src,N,mv,y=240); prev=tail; tail=[]; last=si==len(SAH)-1
        for i in range(N):
            fr=next(A)
            if i<len(prev): fr=Image.blend(prev[i],fr,ease((i+1)/(len(prev)+1)))
            if not last and i>=N-XF: tail.append(fr); continue
            t=n/30; a=ease((t-0.6)/0.9)
            alt_blok(fr,a,'Avanos Hamam','Kapadokya').save(f'{tmp}/f{n:05d}.jpg',quality=93); n+=1
    sure=n/30
    muzik_sf.parca(O+'avanos.wav',sure+0.3,sure-1.6,'lounge2',root=65,bpm=116,seed=4)   # gerçek enstrüman, lounge tarzı, farklı melodi
    muzik.kaydet(R+'/muzik_kayit.json','story_avanos_kemer','sf_lounge2',65,'lounge2',4)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{tmp}/f%05d.jpg','-i',O+'avanos.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'1_pzt_avanos_kemer.mp4'],check=True)
    print('story sn',round(sure,2))
def duyuru(src,etiket,baslik,satir,out):
    im=Image.new('RGB',(SW,SH),CREAM_BG); d=ImageDraw.Draw(im)
    I.track(d,(SW//2,195),etiket,ImageFont.truetype(I.INTER_M,26),I.BRONZE,9,'m')
    d.text((SW//2,290),baslik,font=ImageFont.truetype(I.SERIF_I,92),fill=I.INK,anchor='ms')
    ph=src.resize((840,1120),Image.LANCZOS); im.paste(ph,((SW-840)//2,345))
    d.text((SW//2,1560),satir,font=ImageFont.truetype(I.INTER_L,34),fill=I.MUTE,anchor='ms')
    lg=Image.open(R+'/marka/logo_siyah.png'); lg.thumbnail((230,230),Image.LANCZOS); im.paste(lg,((SW-lg.width)//2,1650),lg)
    im.save(O+out,quality=93)
if __name__=='__main__':
    if 'video' in sys.argv: avanos_video()
    Y=R+'/paylasimlar/'
    duyuru(Image.open(Y+'2027-01-05_avanos_ritmik_reels/izgara_34.jpg'),'YENİ REELS','Profilde.','','2_car_avanos_reels_duyuru.jpg')
    duyuru(Image.open(Y+'2027-01-07_aden_cephe_karusel/izgara_34/01.jpg'),'YENİ GÖNDERİ','Profilde.','','3_cum_aden_karusel_duyuru.jpg')
    print('ok')
