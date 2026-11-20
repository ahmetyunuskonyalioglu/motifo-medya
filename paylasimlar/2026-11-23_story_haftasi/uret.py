# Hafta 23–27 Kasım story'leri: (1) Aden Rezidans cephe, aşağıdan yukarı yavaş derinlikli video (SR x4),
# (2) Aden reels duyurusu (reels kapağı: koyu çizim), (3) ofis karuseli duyurusu (karusel kapağı: krem eskiz). Yeni kaynak kullanılmaz.
import sys,os,shutil,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I, muzik, sr
from parallax import shot_frames, ease
from PIL import Image,ImageDraw,ImageFont
O=os.path.dirname(os.path.abspath(__file__))+'/'; P=R+'/kaynak/PROJELER/'
SW,SH=1080,1920; CREAM_BG=(244,240,234)
SRC=lambda p: Image.open(sr.buyut(P+p)).convert('RGB')
def kunye(fr,a,ust,alt):
    fr=fr.convert('RGBA'); g=Image.new('L',(1,256)); [g.putpixel((0,i),int(150*max(0,(i-170)/86)**1.6)) for i in range(256)]
    sh=Image.new('RGBA',fr.size,(14,12,10,0)); sh.putalpha(g.resize(fr.size).point(lambda v:int(v*a))); fr.alpha_composite(sh)
    d=ImageDraw.Draw(fr,'RGBA')
    d.text((SW//2,SH-250),ust,font=ImageFont.truetype(I.SERIF_I,84),fill=(255,255,255,int(250*a)),anchor='ms')
    I.track(d,(SW//2,SH-200),I.up(alt),ImageFont.truetype(I.INTER_M,24),(255,255,255,int(200*a)),7,'m')
    return fr.convert('RGB')
def aden_video():
    tmp='/home/claude/st_aden2'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    N=int(7.0*30); A=shot_frames(SRC('ADEN REZİDANS/2.jpg'),(0.49,0.50,1.0),N,{'dolly':0.05,'ty':0.035})
    for i in range(N):
        f=kunye(next(A),ease((i/30-0.5)/0.8),'Aden Rezidans','konut  ·  cephe')
        f.save(f'{tmp}/f{i:05d}.jpg',quality=93)
    muzik.keman(O+'aden.wav',N/30+0.3,[2.3,4.6],end_at=N/30,root=65,scale='majör',bpm=72,seed=101)
    muzik.kaydet(R+'/muzik_kayit.json','story_aden_cephe','keman',65,'majör',101)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{tmp}/f%05d.jpg','-i',O+'aden.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'1_pzt_aden_cephe.mp4'],check=True)
def duyuru(src,etiket,baslik,satir,out):
    """Kart: kendi gönderisinin 3:4 kapağı ortada (yeni kaynak görsel yok)."""
    im=Image.new('RGB',(SW,SH),CREAM_BG); d=ImageDraw.Draw(im)
    I.track(d,(SW//2,195),etiket,ImageFont.truetype(I.INTER_M,26),I.BRONZE,9,'m')
    d.text((SW//2,290),baslik,font=ImageFont.truetype(I.SERIF_I,92),fill=I.INK,anchor='ms')
    ph=src.resize((840,1120),Image.LANCZOS); im.paste(ph,((SW-840)//2,345))
    d.text((SW//2,1560),satir,font=ImageFont.truetype(I.INTER_L,34),fill=I.MUTE,anchor='ms')
    lg=Image.open(R+'/marka/logo_siyah.png'); lg.thumbnail((230,230),Image.LANCZOS); im.paste(lg,((SW-lg.width)//2,1650),lg)
    im.save(O+out,quality=93)
if __name__=='__main__':
    if 'video' in sys.argv: aden_video()
    Y=R+'/paylasimlar/'
    duyuru(Image.open(Y+'2026-11-24_aden_ritmik_reels/izgara_34.jpg'),'YENİ REELS','Aden Rezidans','Kapıdan içeri.','2_car_aden_reels_duyuru.jpg')
    duyuru(Image.open(Y+'2026-11-26_ofis_karusel/izgara_34/01.jpg'),'YENİ GÖNDERİ','Ofis, ikinci bakış','Eskizden renderlara, altı karede.','3_cum_ofis_duyuru.jpg')
    print('ok')
