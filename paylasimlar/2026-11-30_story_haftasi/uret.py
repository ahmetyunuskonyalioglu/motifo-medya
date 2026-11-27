# Hafta 30 Kasım – 4 Aralık story'leri: (1) Florya Mavikoru gece vaziyet planı, kuşbakışı yavaş derinlikli video
# (3600 px → SR'siz, şablon kırpılır), (2) Afra Park reels duyurusu (reels kapağı: render/dergi),
# (3) Avanos Hamam karusel duyurusu (karusel kapağı: render/alt_orta). Duyurularda yeni kaynak kullanılmaz.
import sys,os,shutil,subprocess
R='/home/claude/motifo-medya'; sys.path.insert(0,R+'/araclar')
import izgara as I, muzik
from cropframe import crop_render
from parallax import shot_frames, ease
from PIL import Image,ImageDraw,ImageFont
O=os.path.dirname(os.path.abspath(__file__))+'/'; P=R+'/kaynak/PROJELER/'
SW,SH=1080,1920; CREAM_BG=(244,240,234)
def kunye(fr,a,ust,alt):
    fr=fr.convert('RGBA'); g=Image.new('L',(1,256)); [g.putpixel((0,i),int(150*max(0,(i-170)/86)**1.6)) for i in range(256)]
    sh=Image.new('RGBA',fr.size,(14,12,10,0)); sh.putalpha(g.resize(fr.size).point(lambda v:int(v*a))); fr.alpha_composite(sh)
    d=ImageDraw.Draw(fr,'RGBA')
    d.text((SW//2,SH-250),ust,font=ImageFont.truetype(I.SERIF_I,84),fill=(255,255,255,int(250*a)),anchor='ms')
    I.track(d,(SW//2,SH-200),I.up(alt),ImageFont.truetype(I.INTER_M,24),(255,255,255,int(200*a)),7,'m')
    return fr.convert('RGB')
def florya_video():
    tmp='/home/claude/st_florya_plan'; shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    src=crop_render(P+'FLORYA MAVİKORU/3 GECE.jpg')
    N=int(7.5*30); A=shot_frames(src,(0.50,0.45,1.15),N,{'dolly':0.06,'ty':0.02})
    for i in range(N):
        f=kunye(next(A),ease((i/30-0.6)/0.9),'Florya Mavikoru','vaziyet planı  ·  gece')
        f.save(f'{tmp}/f{i:05d}.jpg',quality=93)
    muzik.keman(O+'florya.wav',N/30+0.3,[2.5,5.0],end_at=N/30,root=67,scale='lidya',bpm=66,seed=127)
    muzik.kaydet(R+'/muzik_kayit.json','story_florya_vaziyet_gece','keman',67,'lidya',127)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{tmp}/f%05d.jpg','-i',O+'florya.wav','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',O+'1_pzt_florya_vaziyet.mp4'],check=True)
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
    if 'video' in sys.argv: florya_video()
    Y=R+'/paylasimlar/'
    duyuru(Image.open(Y+'2026-12-01_afra_ritmik_reels/izgara_34.jpg'),'YENİ REELS','Afra Park','Işıkla kurulan bir ev.','2_car_afra_reels_duyuru.jpg')
    duyuru(Image.open(Y+'2026-12-03_avanos_karusel/izgara_34/01.jpg'),'YENİ GÖNDERİ','Avanos Hamam','Taş, mermer ve ışık; altı karede.','3_cum_avanos_duyuru.jpg')
    print('ok')
