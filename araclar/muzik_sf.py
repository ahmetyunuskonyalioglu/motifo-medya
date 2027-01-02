# Gerçek enstrüman örnekleriyle (FluidR3_GM SoundFont, MIT lisans — ticari kullanım serbest) müzik.
# Ahmet 2.1.2027: kodla sentezlenen müzikler 'çok saçma' → sentez yerine kayıtlı enstrüman örnekleri (piyano, Rhodes, bas, yaylı, davul).
# Kurulum: apt-get install -y fluidsynth fluid-soundfont-gm ; pip install --break-system-packages mido
# Kullanım: muzik_sf.parca(out_wav, dur, end_at, stil='lounge'|'piyano', root=62, bpm=116, seed=0)
import os, subprocess, tempfile, random
import mido
SF2='/usr/share/sounds/sf2/FluidR3_GM.sf2'
TPB=480
# Akor dereceleri (kök yarım ses, aralıklar) — caz/lounge voicing'leri (maj9, m9, sus13)
PROGS={
 'lounge':[[(0,[0,4,7,11,14])],[(9,[0,3,7,10,14])],[(5,[0,4,7,11,14])],[(7,[0,5,7,10,14])]],
 'lounge2':[[(5,[0,4,7,11,14])],[(4,[0,3,7,10,14])],[(2,[0,3,7,10,14])],[(7,[0,5,7,10,14])]],
 'piyano':[[(0,[0,4,7,11,14])],[(4,[0,3,7,10])],[(5,[0,4,7,11,14])],[(2,[0,3,7,10,14])]],
}
def _ev(track_events,t,msg): track_events.append((int(t),msg))
def _note(ev,ch,n,t0,dur,vel,rng,hum=12):
    j=rng.randint(-hum,hum); vel=max(1,min(127,vel+rng.randint(-8,8)))
    _ev(ev,max(0,t0+j),mido.Message('note_on',channel=ch,note=n,velocity=vel))
    _ev(ev,max(0,t0+j+dur),mido.Message('note_off',channel=ch,note=n,velocity=0))
def _write(ev,bpm,path,programs):
    mid=mido.MidiFile(ticks_per_beat=TPB); tr=mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(bpm),time=0))
    for ch,(prog,vol,rev) in programs.items():
        tr.append(mido.Message('program_change',channel=ch,program=prog,time=0))
        tr.append(mido.Message('control_change',channel=ch,control=7,value=vol,time=0))
        tr.append(mido.Message('control_change',channel=ch,control=91,value=rev,time=0))
    ev.sort(key=lambda x:(x[0],0 if x[1].type=='note_off' else 1)); last=0
    for t,m in ev: tr.append(m.copy(time=t-last)); last=t
    mid.save(path)
def _lounge(root,bpm,bars,icerik_bar,rng,prog):
    ev=[]; B=TPB; bar=4*B
    P=PROGS[prog]
    for b in range(bars):
        deg,iv=P[b%4][0]; r=root+deg-12 if root+deg>66 else root+deg
        ch_notes=[r+i for i in iv]; t=b*bar; kapanis=b>=icerik_bar
        if kapanis and b==icerik_bar:   # logo: son akor uzun çalar, sonra sessizlik
            for n in ch_notes: _note(ev,0,n,t,bar*2,62,rng,4)
            for n in ch_notes[:4]: _note(ev,2,n,t,bar*3,48,rng,0)
            _note(ev,1,r-24,t,bar*2,80,rng,0); break
        # Rhodes: 1. vuruşta uzun, 2&'de kısa stab
        for n in ch_notes: _note(ev,0,n,t,int(B*1.6),64,rng)
        for n in ch_notes[1:]: _note(ev,0,n,t+int(B*2.5),int(B*0.45),52,rng)
        # pad (yaylı) çok hafif
        for n in ch_notes[:4]: _note(ev,2,n,t,bar,36,rng,0)
        # bas: 1, 2&, 3&
        for off,nn,d in ((0,r-24,0.9),(2.5,r-12,0.4),(3.5,r-24,0.4)):
            _note(ev,1,nn,t+int(off*B),int(d*B),86,rng,6)
        # davul (ilk ölçü davulsuz giriş)
        if b>=1:
            for k in range(4):
                if k in (0,2): _note(ev,9,36,t+k*B,B//2,74 if k==0 else 60,rng,4)      # kick
                if k in (1,3): _note(ev,9,37,t+k*B,B//2,46,rng,6)                      # rim
                _note(ev,9,42,t+k*B+B//2,B//4,44,rng,10)                                  # kapalı hi-hat (8'lik arka)
                for s in range(4): _note(ev,9,70,t+k*B+s*B//4,B//8,20+(8 if s==2 else 0),rng,6)  # maraka 16'lık
        # vibrafon: 3. ölçüden sonra seyrek, akor notalarından kısa motif
        if b>=2:
            mel=sorted(set((n%12) for n in ch_notes)); base=root+12
            for j,beat in enumerate(rng.sample([0,1.5,2,3],2)):
                pc=rng.choice(mel); nn=base+((pc-base)%12)
                _note(ev,3,nn,t+int(beat*B),int(B*0.9),58,rng)
    progs={0:(4,100,70),1:(33,110,30),2:(89,70,90),3:(11,84,80),9:(0,88,40)}
    return ev,progs
def _piyano(root,bpm,bars,icerik_bar,rng,prog):
    ev=[]; B=TPB; bar=4*B; P=PROGS['piyano']
    for b in range(bars):
        deg,iv=P[b%4][0]; r=root+deg-12 if root+deg>66 else root+deg
        ch_notes=[r+i for i in iv]; t=b*bar
        if b>=icerik_bar:
            for n in ch_notes: _note(ev,0,n,t,bar*2,58,rng,20)
            _note(ev,0,r-24,t,bar*2,60,rng,0)
            for n in ch_notes[:4]: _note(ev,1,n,t,bar*3,44,rng,0)
            break
        _note(ev,0,r-24,t,bar,66,rng,6)                             # sol el kök
        arp=[ch_notes[i] for i in (0,2,1,3,4 if len(ch_notes)>4 else 2,3,1,2)]
        for k,n in enumerate(arp): _note(ev,0,n+12,t+k*B//2,int(B*1.2),50+(10 if k==0 else 0),rng,14)   # açık arpej
        for n in ch_notes[:4]: _note(ev,1,n,t,bar,40,rng,0)       # yaylı zemin
        if b>=2:
            mel=sorted(set((n%12) for n in ch_notes)); base=root+24
            pc=rng.choice(mel); _note(ev,0,base+((pc-base)%12),t+int(2*B),int(B*1.5),60,rng,10)
    progs={0:(0,110,70),1:(49,70,95)}
    return ev,progs
def parca(out,dur,end_at,stil='lounge',root=62,bpm=116,seed=0):
    rng=random.Random(seed); bar_s=4*60/bpm
    icerik_bar=max(1,int(round(end_at/bar_s))); bars=icerik_bar+3
    f={'lounge':_lounge,'lounge2':_lounge,'piyano':_piyano}[stil]
    ev,progs=f(root,bpm,bars,icerik_bar,rng,stil if stil!='piyano' else 'piyano')
    with tempfile.TemporaryDirectory() as d:
        mp=os.path.join(d,'p.mid'); raw=os.path.join(d,'raw.wav'); _write(ev,bpm,mp,progs)
        subprocess.run(['fluidsynth','-ni','-q','-g','0.7','-r','44100','-R','1','-C','1','-F',raw,SF2,mp],check=True,
                       stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        fo=1.8
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af',
            f'atrim=0:{dur},afade=t=in:d=0.3,afade=t=out:st={max(0,dur-fo)}:d={fo},loudnorm=I=-16:TP=-1.5:LRA=9',
            '-ar','44100','-ac','2',out],check=True)
    return out
