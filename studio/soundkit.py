"""Instruments (FluidR3), foley and mixing for any film. A film's sound.py does: from soundkit import *; writes notes and noises; finish(...)"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); TMP=f'/tmp/snd{os.getpid()}_'; from narrator import narr; import film; from film import F,V,WHO,dur
import shots,numpy as np,soundfile as sf,mido,subprocess,math; from shots import SHOTS,MARK,END
from scipy.signal import butter,sosfilt,fftconvolve
os.chdir(F); START=0; SR=48000; NN=int((END+1)*SR); rng=np.random.default_rng(5); fin=lambda i:V[i]+dur(i)
sh0={};sh1={}
for s in SHOTS:
    if s['line']: sh0.setdefault(s['line'],s['t0']); sh1[s['line']]=s['t1']
nth=lambda line,k:[s for s in SHOTS if s['line']==line][k]
ev={}
def note(pr,t,d,p,v): t+=rng.normal(0,.006); ev.setdefault(pr,[]).append((max(0.,t),max(.05,d),p,int(max(1,min(127,v+rng.normal(0,4))))))
def chord(pr,t,d,ps,v):
    for i,p in enumerate(ps): note(pr,t+.010*i,d,p,v)
PNO,CEL,PIZ,STR,TREM,CEB,CELLO,BASS,TKO,WOOD,BRASS,CLAR,CHO,BSN,HARP=0,8,45,48,44,43,42,32,116,115,61,71,52,70,46
TAB=[]   # percussion on channel 10
def hit(t,p,v): TAB.append((max(0,t+rng.normal(0,.004)),p,int(max(1,min(127,v+rng.normal(0,5))))))
def drone(a,b,ps,v=44,pr=TREM): chord(pr,a,max(.3,b-a),ps,v)
def render(prs):
    y=np.zeros((NN,2))
    for g in range(0,len(prs),14):
        m=mido.MidiFile(ticks_per_beat=960); M=[]
        for c,pr in enumerate(prs[g:g+14]):
            ch=c if c<9 else c+1; M.append((0,mido.Message('program_change',channel=ch,program=pr)))
            for t,d,p,v in ev[pr]: M+=[(t,mido.Message('note_on',channel=ch,note=int(p),velocity=v)),(t+d,mido.Message('note_off',channel=ch,note=int(p)))]
        if g==0: M+=[(t,mido.Message('note_on',channel=9,note=p,velocity=v)) for t,p,v in TAB]
        M.sort(key=lambda x:x[0]); tr=mido.MidiTrack(); m.tracks.append(tr); last=0
        for t,q in M: k=round(t*1920); tr.append(q.copy(time=k-last)); last=k
        m.save(TMP+'m.mid'); subprocess.run(['fluidsynth','-ni','-g','.5','-r',str(SR),'-R','1','-C','0','-F',TMP+'m.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',TMP+'m.mid'],capture_output=True,check=True); x,_=sf.read(TMP+'m.wav'); n=min(NN,len(x)); y[:n]+=x[:n]
    return y
# ------------------------------------------------ foley
fx=np.zeros((NN,2),'f4'); amb=np.zeros((NN,2),'f4')
bp=lambda x,lo,hi,o=2: sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,f,o=2: sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
hp=lambda x,f,o=2: sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
nz=lambda d: rng.standard_normal(max(1,int(d*SR))); tt=lambda d: np.arange(max(1,int(d*SR)))/SR
def put(b,x,t,g=1,pan=0):
    i=int(t*SR); n=min(len(x),NN-i)
    if n>0 and i>=0: b[i:i+n,0]+=x[:n]*g*math.sqrt((1-pan)/2)*1.41; b[i:i+n,1]+=x[:n]*g*math.sqrt((1+pan)/2)*1.41
def modes(f,rs,d,br=.0): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t+rng.uniform(0,6))*np.exp(-t/(d*q)) for r,a,q in rs)+(br*bp(nz(d),800,7000)*np.exp(-t/(d*.05)) if br else 0)
wood=lambda f=300,d=.14: modes(f,((1,1,.25),(2.1,.5,.15),(3.7,.3,.08)),d,.35)
def whoosh(t,d,g,lo=300,hi=2600,p=0,pk=.5): k=tt(d)/d; put(fx,bp(nz(d),lo,hi)*np.where(k<pk,(k/pk)**2,((1-k)/(1-pk))**1.5),t,g,p)
def paper(t,d,g,p=0):
    x=np.zeros(int(d*SR))
    for _ in range(int(d*70)): i=rng.integers(0,max(1,len(x)-900)); m=rng.integers(120,900); n=min(m,len(x)-i); x[i:i+n]+=(rng.standard_normal(m)*np.hanning(m)*rng.uniform(.2,1))[:n]
    put(fx,bp(x,1800,9500),t,g,p)
def pen(t,d,g=.34):
    for i in range(int(d*14)): q=rng.uniform(.04,.08); put(fx,bp(nz(q),2600,8200)*np.hanning(int(q*SR)),t+i/14+rng.uniform(0,.02),g,.1)
def tick(t,g=.5,f=2600): put(fx,modes(f,((1,1,.12),(1.7,.6,.08),(2.9,.4,.05)),.06,.5),t,g); put(fx,modes(f*.36,((1,1,.3),),.08),t,g*.5)
def bounce(t,g,p=0): put(fx,modes(210,((1,1,.2),(2.3,.4,.12)),.16,.30),t,g,p); put(fx,lp(nz(.08),500)*np.exp(-tt(.08)/.015),t,g*1.4,p)
def glass(t,g,p=0,f=None): d=rng.uniform(.12,.5); put(fx,modes(f or rng.uniform(2200,6800),((1,1,.22),(1.52,.6,.16),(2.31,.45,.1)),d),t,g,p)
def step(t,g=.3,p=0): put(fx,lp(nz(.09),700)*np.exp(-tt(.09)/.02),t,g,p); put(fx,wood(rng.uniform(180,230),.08),t,g*.3,p)
def hb(t,g): put(fx,lp(nz(.22),85,3)*np.exp(-tt(.22)/.05),t,g*7); put(fx,lp(nz(.2),75,3)*np.exp(-tt(.2)/.04),t+.22,g*4.6)
def boom(t,g=1.,d=1.4): u=tt(d); put(fx,np.sin(2*np.pi*(58*u-10*u*u))*np.exp(-u/.35),t,g*.8); put(fx,lp(nz(d),120,3)*np.exp(-u/.3),t,g*4)
SETA={}
for s in SHOTS:
    a,b=int(s['t0']*SR),min(NN,int(s['t1']*SR)); SETA.setdefault(s['set'],np.zeros(NN,'f4'))[a:b]=1 if not s.get('white') else 0
sm=lambda x,d=.12: np.clip(fftconvolve(x,np.ones(int(d*SR))/int(d*SR),'same'),0,1)
def bed(set_,x,g,pan=0):
    if set_ not in SETA: return
    m=sm(SETA[set_]); amb[:,0]+=x*m*g*(1-pan); amb[:,1]+=np.roll(x,700)*m*g*(1+pan)
n_=nz(NN/SR+.01)[:NN]; low=lp(n_,340); n2=nz(NN/SR+.01)[:NN]
def people_noises():
    """steps, breath, cloth: from the acting itself"""
    for s in SHOTS:
        t0,t1,D=s['t0'],s['t1'],s['t1']-s['t0']; cast=s['cast']
        for k,a in cast.items():
            if a.get('mv') and a.get('pose')!='skating':
                w=(9.4 if a['mv']=='run' else 6.0)/math.pi; g=(.42 if a['mv']=='run' else .16)*(.5 if s.get('slow') else 1); t=t0+.05
                while t<t1: step(t,g,rng.uniform(-.3,.3)); t+=1/w*(1 if not s.get('slow') else D/s['slow'])
            if a.get('pant'):
                t=t0+.05
                while t<t1-.4: put(fx,bp(nz(.26),700,3000)*np.hanning(int(.26*SR)),t,.05); put(fx,bp(nz(.28),450,1900)*np.hanning(int(.28*SR)),t+.3,.04); t+=.7
            for x in a.get('k',[]):
                if isinstance(x[2],str) and 'g:' in x[2]: put(fx,bp(nz(.22),500,2400)*np.hanning(int(.22*SR)),t0+(x[0]*D if x[0]<=1 else x[0]),.045)
        if s.get('grade')=='memory': whoosh(t0-.12,.35,.22,500,6000,0,.6)
vo=np.zeros((NN,2)); act=np.zeros(NN)
def rv(d,dec,sd): r=np.random.default_rng(sd); t=tt(d); return np.stack([lp(r.standard_normal(len(t)),4600)*np.exp(-t/dec) for _ in(0,1)],1)
room,hall,dream=rv(.4,.07,1),rv(1.0,.22,2),rv(2.2,.6,3)
def speak(x,t,who,rev=None,g=1.):
    # 'n' and 'e' (English) are the narrator: full, close voice, only a breath of room. Until 2026-12-29 'e' was cut below 130 Hz and stood in a hall
    nar=who in('n','e'); x=narr(x)*g if nar else hp(x,130)*g; x=x if nar else x+.25*bp(x,2500,6000,1); x=np.tanh(x*1.5)/1.5; st=np.stack([x,x],1); imp,w=rev or ((room,.02) if nar else (hall,.12)); wet=np.stack([fftconvolve(x,imp[:,c]) for c in(0,1)],1); wet*=w*np.sqrt((x**2).mean())/np.sqrt((wet**2).mean()+1e-9)*2; i=int(t*SR); n=min(len(wet),NN-i); vo[i:i+n]+=wet[:n]; n=min(len(st),NN-i); vo[i:i+n]+=st[:n]; act[i:i+n]=1
# ------------------------------------------------ the air of places. lead: the sound of the next place comes a little before its picture
def mask(f,lead=.0):
    m=np.zeros(NN,'f4')
    for s in SHOTS:
        if f(s): m[max(0,int((s['t0']-lead)*SR)):min(NN,int((s['t1']-lead)*SR))]=1
    return sm(m,.12+lead*.6)
def air(x,m,g,pan=0): amb[:,0]+=x*m*g*(1-pan); amb[:,1]+=np.roll(x,700)*m*g*(1+pan)
def lfo(lo,hi,per,seed=0): t=np.arange(NN)/SR; w=.5+.5*np.sin(2*np.pi*t/per+seed)*(.7+.3*np.sin(2*np.pi*t/(per*2.7)+seed*2)); return lo+(hi-lo)*w
def sea_(rough=.3):
    """waves that come and go; rough: hiss of the crests, weight of the water"""
    a=lp(nz(NN/SR+.01)[:NN],500)*lfo(.35,1.,4.3)+bp(nz(NN/SR+.01)[:NN],700,5200)*lfo(.02,.5,4.3,.9)**2*(.4+rough); return a+(lp(nz(NN/SR+.01)[:NN],110,3)*lfo(.2,1.,3.1,2)*3.*rough)
def wind_(howl=.5):
    n=nz(NN/SR+.01)[:NN]; o=np.zeros(NN); t=np.arange(NN)/SR
    for f,p,k in((330,5.1,0),(520,3.7,1),(810,2.9,2)): b=bp(n,f*.86,f*1.16,2); o+=b*lfo(.05,1.,p,k)*howl*3
    return o+bp(n,120,900)*lfo(.3,1.,4.4,3)
def gullcry(n,seed=3):
    y=np.zeros(NN); r=np.random.default_rng(seed)
    for _ in range(int(NN/SR/n)):
        t0=r.uniform(0,NN/SR-2.2); f0=r.uniform(900,1300)
        for k in range(r.integers(2,5)):
            u=tt(.30); f=f0*(1.+.55*np.sin(np.pi*u/.30)-.25*u/.30); ph=np.cumsum(f)/SR; x=(np.sin(2*np.pi*ph)+.45*np.sin(4*np.pi*ph)+.2*np.sin(6*np.pi*ph))*np.hanning(len(u))**.6; j=int((t0+k*.36)*SR); m=min(len(u),NN-j)
            if m>0: y[j:j+m]+=x[:m]*r.uniform(.5,1)
    return y
def motor(t,d,g=.3,f0=34,f1=52,p=0.):
    """an old engine that works hard"""
    u=tt(d); f=f0+(f1-f0)*np.clip(u/d,0,1)+4*np.sin(u*2.3); ph=np.cumsum(f)/SR; x=np.sign(np.sin(2*np.pi*ph))*.5+2*(ph*2%1)-1; x=lp(x,420)+.5*bp(nz(d),80,900)[:len(u)]*(.6+.4*np.sin(2*np.pi*ph)); put(fx,x[:len(u)]*np.minimum(1,np.minimum(u*8,(d-u)*8)),t,g,p)
def strike(t,g=1.): put(fx,bp(nz(.34),2200,9500)*np.exp(-tt(.34)/.11)*np.minimum(1,tt(.34)*60),t,.5*g); put(fx,bp(nz(.5),300,2600)*np.exp(-tt(.5)/.16),t+.05,.42*g)
def puffout(t,g=1.): whoosh(t-.10,.34,.55*g,180,1500,0,.35); put(fx,bp(nz(.5),2600,7000)*np.exp(-tt(.5)/.16),t+.05,.06*g)
def flames(t,d,g=.2):
    u=tt(d); put(fx,lp(nz(d),260)[:len(u)]*(.7+.3*np.sin(u*17))*np.minimum(1,np.minimum(u*5,(d-u)*5)),t,g)
    for _ in range(int(d*7)): put(fx,bp(nz(.02),1500,8000)*np.exp(-tt(.02)/.004),t+rng.uniform(0,d),g*rng.uniform(.3,1.4))
def foghorn(t,d=2.2,g=.3): u=tt(d); put(fx,(np.sin(2*np.pi*98*u)+.6*np.sin(2*np.pi*147*u)+.35*np.sin(2*np.pi*196*u)+.2*np.sin(2*np.pi*294*u))*np.minimum(1,np.minimum(u*3,(d-u)*2.2)),t,g)
def finish(music,level=.034,spec={},gain={},curve=((0,1),),extraduck=(),voice0=None):
    """voices, ducking, mix, loudness; writes <film>/track.m4a"""
    for id,t in V.items(): x,_=sf.read(f'audio/{id}.wav'); w=WHO[id]; speak(x,t,w,spec.get(id),gain.get(id,1.02 if w in('n','e') else 1.08))
    s_=int(.16*SR); smv=np.clip(fftconvolve(act,np.ones(s_)/s_,'same'),0,1); duck=1-.56*smv; quiet=act<.5; music=music*(level/np.sqrt((music[quiet]**2).mean())); T_=np.arange(NN)/SR; lv=np.interp(T_,[p[0] for p in curve],[p[1] for p in curve]); mus=music*(duck*lv)[:,None]; fxm=fx*.40*(1-.32*smv)[:,None]; am=amb*2.2; xd=np.ones(NN)
    for i in extraduck: xd[int(max(0,V[i]-.06)*SR):int((fin(i)+.05)*SR)]=.45
    xd=fftconvolve(xd,np.ones(2400)/2400,'same')[:,None]; mix=vo+mus*xd+fxm*np.sqrt(xd)+am; e=int(END*SR); mix=mix[:e]; f=int(1.1*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]**1.4
    R=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); O=act>0; print('dB voice',R(vo[O]),'music under',R(mus[O]),'music alone',R(mus[~O]),'fx alone',R(fxm[~O]),'air',R(am))
    sf.write(TMP+'film_pre.wav',mix*.7,SR,subtype='FLOAT'); subprocess.run('ffmpeg -y -loglevel error -i @film_pre.wav -af "acompressor=threshold=-19dB:ratio=2.2:attack=12:release=150,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=.70:level=disabled:attack=1:release=40" @film_mix.wav && ffmpeg -y -loglevel error -i @film_mix.wav -c:a aac -b:a 320k track.m4a'.replace('@',TMP),shell=True,check=True); print(subprocess.run('ffmpeg -hide_banner -i track.m4a -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I: |Peak: |LRA: "',shell=True,capture_output=True,text=True).stdout)
