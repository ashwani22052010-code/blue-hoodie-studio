import numpy as np,soundfile as sf,mido,subprocess,math,glob
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
import score
from score import S,V,dur,HIT,TICK,INK,FLICK,END
du=dur; SR=48000; NN=int((END+1.5)*SR); rng=np.random.default_rng(5); a0=lambda n:S[n][0]; a1=lambda n:S[n][1]; T=a0('title')
ev={}
def note(pr,t,d,p,v): t+=rng.normal(0,.006); ev.setdefault(pr,[]).append((max(0,t),d,p,int(max(1,min(127,v+rng.normal(0,5))))))
def chord(pr,t,d,ps,v):
    for i,p in enumerate(ps): note(pr,t+.010*i,d,p,v)
# 1. curious school-morning groove (D dorian), stops when the eyes widen
bt=60/112; t=0.; b=0; stop=a0('eyes'); prog=[(38,[62,65,69]),(38,[62,65,69]),(43,[62,65,71]),(36,[60,64,67])]; mel=[(0,74),(.5,77),(1.5,76),(2,74),(3,69),(3.5,72),(4,74),(5.5,72),(6,71),(7,67)]
while t<stop-.05:
    r,c=prog[int(b//2)%4]; q=b%4
    note(32,t,.32,r if q%2==0 else r+7,74 if q==0 else 60)
    if t+bt/2<stop: chord(45,t+bt/2,.14,c,54+8*(q==1))
    for o,p in mel:
        if int(o)==b%8 and t+(o-int(o))*bt<stop-.05: note(8,t+(o-int(o))*bt,.7,p,52); note(45,t+(o-int(o))*bt,.2,p-12,44)
    if q in(1,3): note(115,t,.1,79,24)
    b+=1; t+=bt
# 2. the letter: held breath
e=a0('eyes'); chord(48,e+.10,.5,[61,62,68],58); chord(44,e+.1,a0('friend')-e-.2,[38,45,50],44); chord(44,a0('window'),a0('friend')-a0('window')-.1,[57,58],34)
for x,p in((a0('line')+.1,81),(a0('line')+1.3,80),(a0('window')+.1,77),(a0('window')+.8,76)): note(8,x,1.6,p,46)
# 3. the friend: cheeky
f=V['f1']
for i,(o,p) in enumerate(((0,62),(.27,65),(.54,69),(.81,68),(1.08,65),(1.62,62),(1.75,65),(1.88,69),(2.02,74))): note(70 if i<6 else 71,f+o,.16,p,56)
for i in range(5): note(32,f+i*.54,.2,38 if i%2==0 else 45,58)
# 4. riser into the tick
x=a0('tense'); L=TICK-.30-x; chord(44,x,L,[38,39,45],66)
for i in range(10): chord(48,x+L*i/10,L/10+.03,[62+i//2,63+i//2,69+i//2],38+7*i)
# 5. slow motion: one long held cluster, then nothing
chord(48,a0('slow'),1.45,[74,81,86],40); chord(52,a0('slow'),1.45,[62,69],46); note(116,HIT,1,31,124); chord(61,HIT,.35,[38,45,50],96)
# 6. shaky comedown
z=a0('after')+.15
for i,(o,p) in enumerate(((0,50),(.54,57),(1.07,53),(1.61,56),(2.1,50))): note(45,z+o,.2,p,56); note(32,z+o,.25,p-12,54)
# 7. new line
e=a0('newline'); chord(44,e,a1('eyes2')-e,[33,40,45],58); chord(44,INK,a1('eyes2')-INK,[57,58,64],48); chord(52,INK+.2,2.2,[45,52,57],40)
for i,p in enumerate((69,70,64,63)): note(8,INK+i*.42,1.5,p,58)
# 8. behind you
e=a0('behind'); chord(42,e,FLICK-e,[33,34],64); chord(44,FLICK+.42,a0('door')-FLICK-.45,[39,45,51,57,63],72); chord(61,FLICK+.42,.6,[33,39,45],92); note(116,FLICK+.42,.8,30,120)
for i in range(9): note(116,FLICK+.9+i*.20*(1-.03*i),.15,36,44+8*i)
# 9. the door
k=a0('door'); chord(48,k,a0('last')-k,[45,51,57,63],70); chord(61,k,.5,[33,45,51],92); note(116,k,.6,30,116); note(116,V['b1']+du('b1')+.02,.5,30,120)
for i in range(6): chord(48,a0('last')+i*.1,.12,[69+i,70+i,76+i],70+9*i)
chord(61,T,1.6,[26,38,45,50],98); note(116,T,1.2,28,126)
for o,p in((.35,74),(.75,77),(1.15,73)): note(8,T+o,1.6,p,64)
def render(prs):
    m=mido.MidiFile(ticks_per_beat=960); M=[]
    for c,pr in enumerate(prs):
        ch=(c if c<9 else c+1)
        M.append((0,mido.Message('program_change',channel=ch,program=pr)))
        for t,d,p,v in ev[pr]: M+=[(t,mido.Message('note_on',channel=ch,note=p,velocity=v)),(t+d,mido.Message('note_off',channel=ch,note=p))]
    M.sort(key=lambda x:x[0]); tr=mido.MidiTrack(); m.tracks.append(tr); last=0
    for t,g in M: k=round(t*1920); tr.append(g.copy(time=k-last)); last=k
    m.save('audio/m.mid'); subprocess.run(['fluidsynth','-ni','-g','.6','-r',str(SR),'-R','1','-C','0','-F','audio/m.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','audio/m.mid'],capture_output=True,check=True)
    x,_=sf.read('audio/m.wav'); y=np.zeros((NN,2)); n=min(NN,len(x)); y[:n]=x[:n]; return y
assert len(ev)<=15,len(ev); music=render(list(ev))
fx=np.zeros((NN,2)); amb=np.zeros((NN,2))
bp=lambda x,lo,hi,o=2: sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
lp=lambda x,f,o=2: sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
hp=lambda x,f,o=2: sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
nz=lambda d: rng.standard_normal(max(1,int(d*SR))); tt=lambda d: np.arange(max(1,int(d*SR)))/SR
def put(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),NN-i)
    if n>0: b[i:i+n,0]+=x[:n]*g*math.sqrt((1-pan)/2)*1.41; b[i:i+n,1]+=x[:n]*g*math.sqrt((1+pan)/2)*1.41
def modes(f,rs,d,br=.0): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t+rng.uniform(0,6))*np.exp(-t/(d*q)) for r,a,q in rs)+(br*bp(nz(d),800,7000)*np.exp(-t/(d*.05)) if br else 0)
wood=lambda f=300,d=.14: modes(f,((1,1,.25),(2.1,.5,.15),(3.7,.3,.08)),d,.35)
def whoosh(t,d,g,lo=300,hi=2600,p=0,pk=.5): k=tt(d)/d; e=np.where(k<pk,(k/pk)**2,((1-k)/(1-pk))**1.5); put(fx,bp(nz(d),lo,hi)*e,t,g,p)
def paper(t,d,g,p=0):
    x=np.zeros(int(d*SR))
    for _ in range(int(d*70)): i=rng.integers(0,max(1,len(x)-900)); m=rng.integers(120,900); x[i:i+m]+=rng.standard_normal(m)*np.hanning(m)*rng.uniform(.2,1)
    put(fx,bp(x,1800,9500),t,g,p)
def tick(t,g=.5,f=2600): put(fx,modes(f,((1,1,.12),(1.7,.6,.08),(2.9,.4,.05)),.06,.5),t,g,.05); put(fx,modes(f*.36,((1,1,.3),),.08),t,g*.5)
def bounce(t,g,p=0): put(fx,modes(210,((1,1,.2),(2.3,.4,.12)),.16,.30),t,g,p); put(fx,lp(nz(.08),500)*np.exp(-tt(.08)/.015),t,g*1.4,p)
def glass(t,g,p=0,f=None): f=f or rng.uniform(2200,6800); d=rng.uniform(.12,.5); put(fx,modes(f,((1,1,.22),(1.52,.6,.16),(2.31,.45,.1),(3.1,.25,.07)),d),t,g,p)
def step(t,g=.3,p=0): put(fx,lp(nz(.09),700)*np.exp(-tt(.09)/.02),t,g,p); put(fx,wood(rng.uniform(180,230),.08),t,g*.3,p)
# air of a classroom: fan, birds, children murmuring
fan=lp(nz(END+1.5),340)[:NN]*.020*(1+.25*np.sin(2*np.pi*2.3*np.arange(NN)/SR)); amb[:,0]+=fan; amb[:,1]+=np.roll(fan,900)
day=np.interp(np.arange(NN)/SR,[0,HIT-.05,HIT,a0('after'),a0('after')+1,a0('newline'),INK,INK+.6],[1,1,0,.0,.35,.35,.2,0])
wl=np.zeros((NN,2)); src=[sf.read(f)[0] for f in ('audio/f1_1.wav','audio/b1_0.wav','audio/f1_0.wav','audio/n4_0.wav','audio/n2_1.wav')]
for i in range(34):
    x=src[i%5][::-1]; r=rng.choice([0,1,2]); x=resample_poly(x,(4,5,1)[r],(5,6,1)[r]); L=int(min(len(x),SR*rng.uniform(1.2,3))); x=x[:L]*np.hanning(L); put(wl,lp(x,1500)*.5,rng.uniform(0,END*.7),rng.uniform(.10,.3),rng.uniform(-.8,.8))
amb+=wl*day[:,None]*.35
bd=np.zeros((NN,2))
for i in range(22):
    t0=rng.uniform(0,HIT-1.5); f=rng.uniform(2800,4600); p=rng.uniform(-.9,-.2)
    for k in range(rng.integers(2,6)): d=rng.uniform(.05,.10); u=tt(d); put(bd,np.sin(2*np.pi*(f*u+rng.uniform(-9000,9000)*u*u))*np.hanning(len(u)),t0+k*.12,.022,p)
amb+=bd
# beats of the story
paper(a0('pull')+.55,.7,.32,-.2); put(fx,wood(240),a0('pull')+.36,.18,-.2); whoosh(a0('pull')+.55,.5,.05,900,5000); paper(a0('read')-.02,.35,.30)
whoosh(a0('board')-.10,.26,.16); put(fx,wood(420,.1),a0('board')+.06,.18); x=a0('eyes')+.10; put(fx,np.sin(2*np.pi*(180*tt(.3)+900*tt(.3)**2))*np.exp(-tt(.3)/.10),x,.13); put(fx,lp(nz(.5),110)*np.exp(-tt(.5)/.12),x,1.2)
paper(a0('line')+.05,.25,.18)
w=a0('window'); put(fx,modes(720,((1,1,.18),(2.4,.7,.1),(4.2,.4,.06)),.12,.4),w+1.18,.26,-.55); put(fx,bp(nz(.9),500,1800)*np.hanning(int(.9*SR))*(1+.5*np.sin(2*np.pi*6*tt(.9))),w+1.2,.035,-.6)   # bat on ball, far cheer
for k in range(4): tick(a0('clock')+k/2.2+.02,.42)
tick(a0('lookup')+.45,.22); tick(a0('lookup')+.9,.26); whoosh(a0('lookup')+.03,.25,.07)
f=V['f1']; whoosh(f-.02,.25,.09,p=.2); put(fx,wood(260,.16),f+1.72,.38,.2); put(fx,wood(250,.16),f+2.05,.28,.2)
hb=lambda t,g: (put(fx,lp(nz(.22),85,3)*np.exp(-tt(.22)/.05),t,g*7),put(fx,lp(nz(.2),75,3)*np.exp(-tt(.2)/.04),t+.22,g*4.6))
for k in range(3): hb(a0('tense')+.05+k*.45,.8+.15*k)
for x in(.12,.58,.98): whoosh(a0('tense')+x-.03,.14,.06,1200,6000)
for k in range(2): tick(TICK-.70+k*.333,.55)
tick(TICK,1.5,1500); put(fx,modes(95,((1,1,.3),(2.,.3,.2)),.7),TICK,.5)
# ball in: whistle, crash, slow motion
whoosh(HIT-.36,.36,.13,700,5200,-.7,.93); d=.7; put(fx,bp(nz(d),900,14000)*np.exp(-tt(d)/.09),HIT,2.3,-.35); put(fx,lp(nz(.4),240)*np.exp(-tt(.4)/.05),HIT,4.0,-.2)
for i in range(70): t0=HIT+abs(rng.exponential(.13)); glass(t0,.50*math.exp(-(t0-HIT)/.35)*rng.uniform(.3,1),rng.uniform(-.8,.4))
whoosh(HIT+.02,.35,.5,250,2600,.4,.35)
s=a0('slow'); u=tt(1.9); put(fx,np.sin(2*np.pi*(62*u-9*u*u))*np.exp(-u/.7),s-.02,.75); whoosh(s,1.75,.22,120,900,0,.62)
for i in range(16): glass(s+rng.uniform(.05,1.6),.045,rng.uniform(-.9,.9),rng.uniform(3000,7800))
hb(s+.35,.8); hb(s+1.1,.8)
c=a0('class'); put(fx,wood(190,.25),c-.02,.75,.5); put(fx,lp(nz(.3),300)*np.exp(-tt(.3)/.04),c-.02,1.4,.5)
for t0,g in((c+.42,.55),(c+.76,.40),(c+1.0,.28),(c+1.16,.20),(c+1.27,.13)): bounce(t0,g,.3)
for i in range(9): glass(c+abs(rng.exponential(.35)),.07,rng.uniform(-.8,0))
gasp=lambda t,g,p: put(fx,bp(nz(.38),900,4200)*np.interp(tt(.38)/.38,[0,.7,1],[0,1,0])**1.4,t,g,p); gasp(c+.10,.14,-.3); gasp(c+.15,.12,.4)
for k in range(4): t0=a0('after')+.05+k*.55; (put(fx,bp(nz(.26),700,3000)*np.hanning(int(.26*SR)),t0,.075),put(fx,bp(nz(.28),450,1900)*np.hanning(int(.28*SR)),t0+.27,.06)) if t0<a0('floor') or t0>a0('after2') else None
g=a0('floor'); L=a1('floor')-g; x=lp(nz(L),420)*np.linspace(1,.05,int(L*SR))*(1+.6*np.sin(2*np.pi*9*tt(L))); put(fx,x,g,.9,.1); put(fx,wood(240,.1),g+L-.12,.22,.1)
# the pen that nobody holds
paper(a0('newline')+.05,.3,.25)
for i in range(19): d=rng.uniform(.04,.08); put(fx,bp(nz(d),2600,8200)*np.hanning(int(d*SR)),INK+1.35*i/19+rng.uniform(0,.02),.34,.1)
for k in range(5): hb(a0('newline')+1.9+k*.62*(1-.03*k),.55+.07*k)
for k in range(4): hb(a0('eyes2')+.5+k*.5,.8)
bz=lambda d: np.sign(np.sin(2*np.pi*100*tt(d)))*.5+nz(d)*.25
for o,d in((0,.08),(.17,.14),(.38,.04)): put(fx,modes(2100,((1,1,.1),(1.9,.6,.07)),.05,.6),FLICK+o,.35,.4); put(fx,bp(bz(d+.05),300,6000),FLICK+o,.10,.4)
put(fx,bp(bz(a0('door')-FLICK),90,1800)*.5,FLICK+.42,.035,.4); whoosh(FLICK+.10,.34,.35,200,2200,.3,.95)
k=S['behind'][1]; put(fx,bp(nz(.5),200,900)*np.hanning(int(.5*SR)),k-1.3,.06); put(fx,modes(330,((1,1,.5),(1.03,.8,.5),(2.7,.2,.3)),.5)*np.sin(np.pi*tt(.5)/.5),k-1.25,.05)   # chair creak
k=a0('door'); 
for q in range(2): put(fx,bp(nz(.24),600,2600)*np.hanning(int(.24*SR)),k+.06+q*.30,.13,.1)
step(k+.02,.7,.2); whoosh(V['b1']-.20,.22,.16); whoosh(a0('last'),.62,.5,300,6000,0,.97); put(fx,lp(nz(1.6),95,3)*np.exp(-tt(1.6)/.45),T,6.)
paper(T+.30,.5,.12)
for i in range(16): put(fx,bp(nz(.05),2600,8200)*np.hanning(int(.05*SR)),T+.28+i*.055,.16)
# voices
vo=np.zeros((NN,2)); act=np.zeros(NN)
def rv(d,dec,sd): r=np.random.default_rng(sd); t=tt(d); return np.stack([lp(r.standard_normal(len(t)),4600)*np.exp(-t/dec) for _ in(0,1)],1)
room=rv(.4,.07,1); hall=rv(1.0,.25,2)
for id,t in V.items():
    x,_=sf.read(f'audio/{id}.wav'); x=hp(x,80 if id[0]=='n' else 140); b=np.abs(x)>.02; x=x/np.sqrt((x[b]**2).mean())*dict(f1=.115,b1=.21,n8=.135).get(id,.125); x=x+.25*bp(x,2500,6000,1); x=np.tanh(x*1.5)/1.5
    imp,w=(room,.03) if id[0]=='n' else (hall,.16); w=.14 if id=='n8' else w; imp=hall if id=='n8' else imp; st=np.stack([x,x],1); wet=np.stack([fftconvolve(x,imp[:,c]) for c in(0,1)],1); wet*=w*np.sqrt((x**2).mean())/np.sqrt((wet**2).mean()+1e-9)*2
    i=int(t*SR); n=min(len(wet),NN-i); vo[i:i+n]+=wet[:n]; vo[i:i+len(st)]+=st[:NN-i]; act[i:i+len(st)]=1
s_=int(.16*SR); sm=np.clip(fftconvolve(act,np.ones(s_)/s_,'same'),0,1); duck=1-.55*sm
rm=np.sqrt((music[int(.2*SR):int(a0('eyes')*SR)]**2).mean()); music*=.036/rm
lv=np.interp(np.arange(NN)/SR,[0,a0('eyes'),a0('eyes')+.05,a0('friend'),a0('tense'),TICK-.33,TICK-.30,HIT-.02,HIT,a0('slow'),a1('slow')-.1,a1('slow'),a0('after'),a0('newline'),a0('behind'),T,END],[1,1,1.3,1.2,1.3,1.5,0,0,1.4,1.2,1.2,0,1.,1.5,1.5,1.35,1.2])
g_=np.ones(NN); i_=int((V['b1']-.08)*SR); j_=int((V['b1']+du('b1'))*SR); g_[i_:j_]=.30; g_=fftconvolve(g_,np.ones(2400)/2400,'same'); lv=lv*g_
wet_cut=1-.8*np.clip((np.arange(NN)/SR-(TICK-.30))/.02,0,1)*(np.arange(NN)/SR<HIT)*1.
mus=music*(duck*lv*wet_cut)[:,None]; fxm=fx*.40*(1-.30*sm)[:,None]; am=amb*2.4
mix=(vo+mus+fxm+am)[:int(END*SR)]; f=int(.5*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]**1.5
R=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); print('dB vo',R(vo[act>0]),'mus|vo',R(mus[act>0]),'mus open',R(mus[act==0]),'fx|vo',R(fxm[act>0]),'fx open',R(fxm[act==0]),'amb',R(am))
sf.write('audio/pre.wav',mix*.7,SR,subtype='FLOAT')
subprocess.run('ffmpeg -y -loglevel error -i audio/pre.wav -af "acompressor=threshold=-19dB:ratio=2.2:attack=12:release=150,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000" audio/mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -hide_banner -i audio/mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I: |Peak: |LRA: "',shell=True,capture_output=True,text=True).stdout)
