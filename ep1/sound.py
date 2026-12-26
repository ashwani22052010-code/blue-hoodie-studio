"""music (sampled orchestra), foley and mix for episode 1; everything reads the shot list"""
import numpy as np,soundfile as sf,mido,subprocess,math,os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from shots import SHOTS,V,MARK,START,END0,END,WHO,dur
SR=48000; NN=int((END+1)*SR); rng=np.random.default_rng(5); fin=lambda i:V[i]+dur(i)
sh0={};sh1={}
for s in SHOTS:
    if s['line']: sh0.setdefault(s['line'],s['t0']); sh1[s['line']]=s['t1']
nth=lambda line,k:[s for s in SHOTS if s['line']==line][k]
ev={}
def note(pr,t,d,p,v): t+=rng.normal(0,.006); ev.setdefault(pr,[]).append((max(START-.05,t),d,p,int(max(1,min(127,v+rng.normal(0,4))))))
def chord(pr,t,d,ps,v):
    for i,p in enumerate(ps): note(pr,t+.010*i,d,p,v)
PNO,CEL,PIZ,STR,TREM,CEB,CELLO,BASS,TKO,WOOD,BRASS,CLAR,CHO,BSN,HARP=0,8,45,48,44,43,42,32,116,115,61,71,52,70,46
def chase(a,b,bpm=138,root=38,v=1.):
    bt=60/bpm; t=a; i=0; P=[(0,[24,27,31]),(0,[24,27,31]),(-4,[20,24,27]),(-2,[22,26,29])]
    while t<b-.05:
        r,c=P[(i//8)%4]; 
        note(CEB,t,bt*.42,root+r,74*v); note(CEB,t+bt/2,bt*.4,root+r+(12 if i%4==3 else 0),60*v)
        if i%2==0: note(TKO,t,.3,36,(96 if i%8==0 else 74)*v)
        note(TKO,t+bt/2,.15,43,46*v)
        for q in range(4): note(STR,t+q*bt/4,bt/4,root+r+[24,31,27,31][q]+(12 if (i//8)%2 else 0),50*v)
        if i%8==0: chord(BRASS,t,bt*2.6,[root+r+x-12 for x in c[:2]],62*v)
        i+=1; t+=bt
def drone(a,b,ps,v=44,pr=TREM): chord(pr,a,max(.3,b-a),ps,v)
def motif(t,pr=CEL,v=50,tr=0,g=.42):  # the letter's own five notes
    for i,(o,p) in enumerate(((0,81),(1,82),(2,76),(3.5,77),(5,69))): note(pr,t+o*g,1.6,p+tr,v)
def comic(a,b,bpm=112,v=1.):
    bt=60/bpm; t=a; k=0; pr=[(38,[62,65,69]),(38,[62,65,69]),(43,[62,65,71]),(36,[60,64,67])]; mel=[(0,74),(.5,77),(1.5,76),(2,74),(3,69),(3.5,72),(4,74),(5.5,72),(6,71),(7,67)]
    while t<b-.05:
        r,c=pr[(k//2)%4]; q=k%4; note(BASS,t,.32,r if q%2==0 else r+7,(72 if q==0 else 58)*v)
        if t+bt/2<b: chord(PIZ,t+bt/2,.14,c,(52+8*(q==1))*v)
        for o,p in mel:
            if int(o)==k%8 and t+(o-int(o))*bt<b-.05: note(CLAR,t+(o-int(o))*bt,.22,p,50*v); note(PIZ,t+(o-int(o))*bt,.2,p,40*v)
        if q in(1,3): note(WOOD,t,.1,79,24)
        k+=1; t+=bt
def tender(a,b,v=1.,bpm=70,strings=True,pr=((50,(62,65,69),77),(46,(62,65,70),74),(53,(60,65,69),72),(48,(60,64,67),76))):
    bt=60/bpm; t=a; k=0
    while t<b-.4:
        r,c,m=pr[k%4]; 
        for i,x in enumerate((r-12,c[0],c[1],c[2],c[1],c[2],c[1],c[0])):
            if t+i*bt/2<b: note(PNO,t+i*bt/2,1.2,x,(50 if i==0 else 38)*v)
        note(PNO,t,2.2,m,56*v); 
        if t+2.5*bt<b: note(PNO,t+2.5*bt,1.5,m-2 if k%2 else m+3,48*v)
        if strings: chord(STR,t,min(b-t,4*bt),[r,c[0],c[2]],34*v)
        k+=1; t+=4*bt
def pulse(a,b,p0,p1,v0,v1,pr=CEB,p=38):
    t=a
    while t<b: q=(t-a)/(b-a); note(pr,t,.16,p,v0+(v1-v0)*q); note(pr,t+.0,.12,p+12,(v0+(v1-v0)*q)*.6); t+=p0+(p1-p0)*q
def sting(t,ps=(38,39,45,57,63),v=92): chord(BRASS,t,.5,ps[:3],v); chord(TREM,t,1.1,ps,v*.7); note(TKO,t,.8,30,118)
B,E_=sh0,sh1
# B corridor
chase(START,B['b03']-.1); sting(V['b03'],v=60) if 0 else None
drone(B['b03'],B['b16'],[38,45,50],34,STR); [motif(B[x]+.2,v=44,tr=t) for x,t in(('b04',0),('b07',-2),('b13',-5))]; pulse(B['b08'],E_['b09'],.6,.5,34,50); note(CELLO,B['b10'],3.4,57,56); note(CELLO,B['b10']+3.3,3.0,53,54); note(CELLO,B['b12'],2.6,52,58); note(CELLO,B['b12']+2.5,3.4,50,60)
drone(B['b16'],E_['b20'],[38,39,45],46); drone(B['b17'],E_['b20'],[57,58],40); motif(B['b18']+.1,v=58,tr=-1); motif(B['b19'],v=60,tr=-6); note(TKO,nth('b20',1)['t0'],1,30,112); chord(CHO,nth('b20',1)['t0'],2.4,[50,51,57],58)
# C classroom
comic(B['c01'],B['c05'],104,.85); note(BASS,V['c05'],2.,34,70); drone(B['c05'],E_['c05'],[38,45,46],44); tender(B['c06'],E_['c09'],.9); tender(B['m01'],E_['m03'],1.05,76)
# D night
tender(B['d01'],B['d02'],.75,64,False); drone(B['d02'],E_['d03'],[38,45,51],36); motif(B['d03'],v=46); tender(B['d04'],B['d07'],1.,68)
drone(B['d07'],E_['d12'],[33,40,45],50); drone(B['d08'],E_['d12'],[57,58],30); motif(B['d08'],v=56)
for i,x in enumerate(('d09','d10','d11')): note(CEL,V[x]-.05,2.2,[81,80,77][i],72); note(HARP,V[x]-.05,2.,[57,56,53][i],66); note(TKO,V[x]-.05,.7,33,70)
motif(B['d12'],v=60,tr=-6,g=.5); chord(STR,B['d13'],E_['d13']-B['d13'],[38,45,53,57],50); note(CELLO,B['d13']+.4,2.6,50,62)
# X comedy
x8=V['x08']+dur('x08')*.62; comic(B['x01'],x8,118,1.); 
for i,p in enumerate((65,64,63,57)): note(BSN,x8+.05+i*.26,.24 if i<3 else .9,p-12,72)
drone(B['x09'],E_['x11'],[38,39,45],42); motif(B['x10']-.1,v=58); chord(CHO,B['x11'],E_['x11']-B['x11'],[50,57,58],44)
w4=V['w04']+dur('w04')*.62; comic(B['w01'],B['w02'],118,.9); tender(B['w02'],B['w03'],.6,72,False); comic(B['w03'],w4,118,.95)
for i,p in enumerate((65,64,63,57)): note(BSN,w4+.05+i*.26,.24 if i<3 else .9,p-12,70)
drone(B['w05'],E_['w05'],[38,45,50,53],46,STR); pulse(B['w05'],E_['w05'],.6,.5,34,52)
# E the street
drone(B['e01'],B['e04'],[38,45,50],36,STR); pulse(B['e02'],B['e04'],.62,.58,28,36,PIZ,50); motif(B['e01']+.4,v=48,tr=-12)
for x,v in(('e05',86),('e10',98),('e18',112)): t=V[x]-.04; note(TKO,t,1.,30,v); chord(BRASS,t,.8,[26,38],v*.62); note(CEL,t,2.,81,60); note(PNO,t,2.4,26,v*.8)
pulse(B['e06'],B['e09'],.56,.52,36,46); drone(B['e06'],B['e09'],[38,45,53],32,STR); pulse(B['e09'],B['e15'],.48,.38,44,62); drone(B['e09'],B['e15'],[38,44,51],42); drone(B['e15'],B['e18'],[39,45,51,57],52); pulse(B['e15'],B['e18'],.34,.30,58,74)
sc=MARK['SCREAM']; chase(B['e19'],sc+.05,152,39,1.05); sl=MARK['SLOW']; chord(CHO,sl,B['e24']-sl,[50,57,62],52); drone(sl,B['e24'],[38,45],40); [note(HARP,sl+i*.62,2.2,[74,77,81,76][i%4],38) for i in range(int((B['e24']-sl)/.62))]
tender(B['e24'],B['e25'],1.1,74); chord(STR,B['e25'],B['e26']-B['e25'],[38,45,50,57,62],58); [note(STR,B['e25']+i*(B['e26']-B['e25'])/16,.2,62+i,44+3*i) for i in range(16)]; [note(TKO,B['e25']+(B['e26']-B['e25'])*(i/14)**.8,.2,40,36+5*i) for i in range(14)]
wh=MARK['WHITE']; R0=fin('e26')+.05; chase(R0,wh-.5,150,38,1.25); chord(BRASS,R0,2.,[50,57,62],100); [note(BRASS,R0+o,.8,p,96) for o,p in((0,69),(.8,72),(1.6,74),(2.4,77),(3.2,81))]
# F
tender(B['f01']+.9,B['f04'],.8,62); drone(B['f04'],E_['f07'],[38,45,50],40,STR); drone(B['f05'],E_['f07'],[57,58,63],36); motif(B['f05']+.1,v=52); motif(B['f07'],v=60,g=.5); note(CELLO,B['f06'],3.,50,60); chord(CHO,B['f07'],E_['f07']-B['f07'],[50,53,57],56); pulse(B['f08'],B['f09'],.6,.55,32,40,PIZ,50); drone(B['f09'],E_['f10'],[33,39,45],54); motif(B['f10'],v=62,tr=-6); note(TKO,E_['f10'],1,30,110)
# G
drone(B['g01'],B['g04'],[38,45,51],36); motif(B['g02'],v=48); note(CELLO,B['g04'],4.,53,58); note(CELLO,B['g04']+3.8,3.5,50,58); tender(B['g05'],B['g06'],.8,66); chord(STR,B['g06'],MARK['BHAG']-B['g06'],[38,45,53,57],54); bh=MARK['BHAG']; note(TKO,bh,.8,30,118); chord(BRASS,bh,.5,[33,45,51],94); chase(bh+1.35,E_['g07']-.7,140,38,.85)
# H
drone(B['h01'],B['h04'],[33,40,45],48); motif(B['h01']+.5,v=50,g=.55); drone(B['h02'],B['h04'],[57,58],30); motif(B['h03']+.2,v=58,tr=-6,g=.55); sting(V['h04']-.12,v=84); tender(B['h05'],END0-.2,1.05,64); chord(CHO,B['h06'],END0-B['h06'],[50,57,62,65],50); note(CELLO,B['h06'],4.,62,64)
chord(BRASS,END0,2.2,[26,38,45,50],98); note(TKO,END0,1.4,28,124); motif(END0+.5,v=60,g=.5); chord(STR,END0,4.2,[38,45,50,57],46)
def render(prs):
    y=np.zeros((NN,2))
    for g in range(0,len(prs),14):
        m=mido.MidiFile(ticks_per_beat=960); M=[]
        for c,pr in enumerate(prs[g:g+14]):
            ch=c if c<9 else c+1; M.append((0,mido.Message('program_change',channel=ch,program=pr)))
            for t,d,p,v in ev[pr]: M+=[(t,mido.Message('note_on',channel=ch,note=int(p),velocity=v)),(t+d,mido.Message('note_off',channel=ch,note=int(p)))]
        M.sort(key=lambda x:x[0]); tr=mido.MidiTrack(); m.tracks.append(tr); last=0
        for t,q in M: k=round(t*1920); tr.append(q.copy(time=k-last)); last=k
        m.save('/tmp/m.mid'); subprocess.run(['fluidsynth','-ni','-g','.5','-r',str(SR),'-R','1','-C','0','-F','/tmp/m.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','/tmp/m.mid'],capture_output=True,check=True); x,_=sf.read('/tmp/m.wav'); n=min(NN,len(x)); y[:n]+=x[:n]
    return y
music=render(list(ev))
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
def bed(set_,x,g,pan=0): m=sm(SETA[set_]); amb[:,0]+=x*m*g*(1-pan); amb[:,1]+=np.roll(x,700)*m*g*(1+pan)
n_=nz(NN/SR+.01)[:NN]; low=lp(n_,340); n2=nz(NN/SR+.01)[:NN]
bed('cls',low,.022); bed('cor',lp(n2,500),.020); bed('bed',lp(n2,260),.020)
cr=np.zeros(NN); t=0.
while t<NN/SR-1:    # crickets at night
    for k in range(4): i=int((t+k*.055)*SR); q=int(.03*SR); cr[i:i+q]+=np.sin(2*np.pi*4300*np.arange(q)/SR)*np.hanning(q)
    t+=rng.uniform(.5,.9)
bed('bed',cr,.013,-.4); road=lp(n_,420)*(1+.4*np.sin(np.arange(NN)/SR*.6))+.25*bp(n2,500,1600); bed('str',road,.040)
bd=np.zeros(NN)
for i in range(int(NN/SR/1.7)):
    t0=rng.uniform(0,NN/SR-1.5); f=rng.uniform(2800,4600)
    for k in range(rng.integers(2,6)): d=rng.uniform(.05,.10); u=tt(d); j=int((t0+k*.12)*SR); bd[j:j+len(u)]+=(np.sin(2*np.pi*(f*u+rng.uniform(-9000,9000)*u*u))*np.hanning(len(u)))[:len(bd)-j]
bed('str',bd,.030,-.3); bed('cor',bd,.012,-.5)
for i in range(16):  # far horns
    t0=rng.uniform(B['e01'],B['e18']); f=rng.uniform(330,460); d=rng.uniform(.18,.5); u=tt(d); x=(np.sign(np.sin(2*np.pi*f*u))+np.sign(np.sin(2*np.pi*f*1.26*u)))*np.minimum(1,np.minimum(u,d-u)/.02); put(amb,lp(x,900),t0,.007,rng.uniform(-.8,.8))
for s in SHOTS:
    t0,t1,D=s['t0'],s['t1'],s['t1']-s['t0']; cast=s['cast']
    for k,a in cast.items():
        if a.get('mv') and s['cam'][0] : 
            w=(9.4 if a['mv']=='run' else 6.0)/math.pi; g=(.42 if a['mv']=='run' else .16)*(.5 if s.get('slow') else 1); t=t0+.05
            while t<t1: step(t,g,rng.uniform(-.3,.3)); t+=1/w*(1 if not s.get('slow') else D/s['slow'])
        if a.get('pant'):
            t=t0+.05
            while t<t1-.4: put(fx,bp(nz(.26),700,3000)*np.hanning(int(.26*SR)),t,.05); put(fx,bp(nz(.28),450,1900)*np.hanning(int(.28*SR)),t+.3,.04); t+=.7
        for x in a.get('k',[]):
            if isinstance(x[2],str) and 'g:' in x[2]: put(fx,bp(nz(.22),500,2400)*np.hanning(int(.22*SR)),t0+(x[0]*D if x[0]<=1 else x[0]),.045)
    L=s.get('letter')
    if L and L.get('ink'):
        a,w=L['ink']; 
        if a<1: x0=max(t0,t0+a*D); x1=min(t1,t0+(a+w)*D); 
        if a<1 and x1-x0>.15: pen(x0,x1-x0)
    if L and (s['cam'][0]=='pov' or 'dz' in L): paper(t0+.04,.25,.16)
    if s.get('grade')=='memory': whoosh(t0-.12,.35,.22,500,6000,0,.6)
for x in('b17','b19','d03','d12','e10','e11','f07','f10'):
    t=B[x]
    while t<E_[x]-.3: hb(t,.6); t+=.78
# single events
s=nth('b07',1); [glass(s['t0']+.08+i*.07,.12,.1,rng.uniform(3800,5200)) for i in range(4)]; put(fx,bp(nz(.12),2500,9000),nth('b07',1)['t0']+.3,.06); t=nth('b20',1)['t0']; whoosh(t-.35,.5,.5,200,3000,0,.8); boom(t,.8); whoosh(START,.4,.3)
t=B['c01']; put(fx,wood(200,.2),t+.02,.4,.5); t=B['d04']; put(fx,wood(160,.25),t+.02,.35,.6); put(fx,modes(330,((1,1,.5),(1.03,.8,.5)),.5)*np.sin(np.pi*tt(.5)/.5),t+.05,.03,.6)
t=B['d07']; put(fx,modes(1900,((1,1,.1),(1.9,.6,.07)),.05,.6),t+.12,.45,-.3); t=nth('d07',1)['t0']; put(fx,sum(np.sin(2*np.pi*f*tt(3.))*a for f,a in((1320,1),(1980,.6),(2640,.4)))*np.sin(np.pi*tt(3.)/3)**2,t,.035); s=nth('x03',1); put(fx,wood(230,.2),s['t0']+.80*(s['t1']-s['t0']),.45,-.3); t=V['x04']; glass(t+.1,.12,0,2637); glass(t+.22,.12,0,3520); s=nth('x07',1); [put(fx,lp(nz(.06),1400)*np.exp(-tt(.06)/.01),s['t0']+q,.5) for q in(.35,.5,.65)]
for s in [x for x in SHOTS if x['line'] in('e02','e11') and not x['cast']]: [tick(s['t0']+.1+k*.5,.45) for k in range(int((s['t1']-s['t0'])/.5)+1)]
s=nth('e04',1); [put(fx,modes(2350,((1,1,.5),(2.76,.5,.3),(5.4,.25,.15)),.5),s['t0']+q,.20,-.2) for q in(.12,.24,.62,.74)]; put(fx,bp(nz(1.4),1200,5000)*(np.sin(2*np.pi*22*tt(1.4))>.6)*np.hanning(int(1.4*SR)),s['t0'],.10)
s=nth('e09',0); t=s['t0']+.52*(s['t1']-s['t0']); put(fx,lp(nz(.2),400)*np.exp(-tt(.2)/.04),t,1.3); s=nth('e09',1); t=s['t0']+.55; put(fx,wood(700,.1),t,.4); [glass(t+abs(rng.exponential(.05)),.22) for _ in range(12)]; s=nth('e09',2); glass(s['t0']+.15,.10)
for ln in('e13','e14'):
    s=nth(ln,0); u=1/1.35
    while u<s['t1']-s['t0']: put(fx,lp(nz(.07),900)*np.exp(-tt(.07)/.012),s['t0']+u,.7); u+=1/1.35
s=nth('e15',0); bounce(min(s['t0']+1.0,s['t1']-.05),.5); s=nth('e15',1); [bounce(s['t0']+q,g) for q,g in((.1,.5),(.45,.4),(.8,.3),(1.1,.2),(1.35,.12))]; put(fx,lp(nz(1.6),420)*np.linspace(1,.05,int(1.6*SR)),s['t0']+.2,.5); s=nth('e17',0); put(fx,np.sin(2*np.pi*(500*tt(.3)+900*tt(.3)**2))*np.hanning(int(.3*SR)),s['t0']+.42*(s['t1']-s['t0']),.05); whoosh(nth('e17',1)['t0'],1.2,.12,400,1800)
# the truck: engine grows, horn, brakes
a,b=B['e19'],MARK['SLOW']; c,w0=MARK['RUN'],MARK['WHITE']
def engine(a,b,g0,g1,f0=44,f1=56):
    d=b-a; u=tt(d); k=u/d; f=f0+(f1-f0)*k; ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*h)*q for h,q in((1,1),(2,.7),(3,.5),(4.5,.3)))+.8*lp(nz(d)[:len(u)],300)*(1+.5*np.sin(ph/2)); put(fx,np.tanh(x*.8)*(g0+(g1-g0)*k),a,1.,-.2)
def horn(t,d,g,pitch=1.): u=tt(d); f0=pitch; x=sum(np.sign(np.sin(2*np.pi*f*f0*u)) for f in(277,349,415))*np.minimum(1,np.minimum(u,d-u)/.03); put(fx,lp(x,1700),t,g,-.2)
engine(a,b,.12,.42); horn(nth('e19',1)['t0']-.1,.9,.09); horn(B['e20']+.2,.5,.09); engine(b,c,.13,.18,24,26); horn(nth('e23',0)['t0'],2.2,.035,.5); engine(c,w0,.25,.75,46,64); horn(MARK['PUSH']-.2,2.6,.13); d=w0-MARK['PUSH']-.7; x=bp(nz(d),1700,3400)+sum(np.sin(2*np.pi*f*tt(d)*(1-.05*tt(d))) for f in(1850,2230,2710))*.35; put(fx,x*np.minimum(1,tt(d)/.2),MARK['PUSH']+.7,.20)
whoosh(MARK['SLOW']-.1,.8,.5,120,1200,0,.3); boom(MARK['SLOW'],1.); boom(w0,1.5,2.); put(fx,sum(np.sin(2*np.pi*f*tt(3.4)) for f in(3150,3162))*np.exp(-tt(3.4)/1.3),w0,.030); t=MARK['SLOW']+.3
while t<MARK['RUN']-.3: hb(t,.95); t+=1.05
put(fx,lp(nz(.5),300)*np.exp(-tt(.5)/.08),B['f01']+.05,.8); s=nth('f05',1); t=s['t0']+.4*(s['t1']-s['t0']); put(fx,bp(nz(.38),900,4200)*np.interp(tt(.38)/.38,[0,.7,1],[0,1,0])**1.4,t-.1,.12); whoosh(MARK['BLINK']-.2,.7,.55,300,6000,0,.6); boom(MARK['BLINK']+.1,.7)
bh=MARK['BHAG']; s=nth('h03',0); pen(s['t0'],nth('h03',2)['t0']-s['t0'],.30); s=nth('h03',2); put(fx,modes(330,((1,1,.5),(1.03,.8,.5),(2.7,.2,.3)),.6)*np.sin(np.pi*tt(.6)/.6),s['t0']+.5*(s['t1']-s['t0']),.05); boom(END0,1.3,2.); paper(END0+.3,.4,.14); pen(END0+.35,1.1,.2)
# ------------------------------------------------ voices and mix
vo=np.zeros((NN,2)); act=np.zeros(NN)
def rv(d,dec,sd): r=np.random.default_rng(sd); t=tt(d); return np.stack([lp(r.standard_normal(len(t)),4600)*np.exp(-t/dec) for _ in(0,1)],1)
room,hall,dream=rv(.4,.07,1),rv(1.0,.22,2),rv(2.2,.6,3); lines=dict(V); 
b1=sf.read('audio/b1_cut.wav')[0]
def speak(x,t,who,rev=None,g=1.):
    x=hp(x,80 if who=='n' else 130); x=x*g; x=x+.25*bp(x,2500,6000,1); x=np.tanh(x*1.5)/1.5; st=np.stack([x,x],1); imp,w=rev or ((room,.03) if who=='n' else (hall,.12)); wet=np.stack([fftconvolve(x,imp[:,c]) for c in(0,1)],1); wet*=w*np.sqrt((x**2).mean())/np.sqrt((wet**2).mean()+1e-9)*2; i=int(t*SR); n=min(len(wet),NN-i); vo[i:i+n]+=wet[:n]; n=min(len(st),NN-i); vo[i:i+n]+=st[:n]; act[i:i+n]=1
for id,t in V.items():
    x,_=sf.read(f'audio/{id}.wav'); w=WHO[id]; spec={'b19':(hall,.18),'d12':(hall,.18),'f10':(hall,.2),'x10':(hall,.15),'e24':(dream,.35),'h03':(hall,.15),'m02':(dream,.25)}.get(id); speak(x,t,w,spec,dict(e20=1.3,e26=1.35,e19=1.2,c01=1.15,h04=1.3,e25=1.2,f10=1.15,e10=1.2,e18=1.2,d11=1.15).get(id,1.02 if w=='n' else 1.08))
speak(b1,bh+.52,'f',None,1.45)
s_=int(.16*SR); smv=np.clip(fftconvolve(act,np.ones(s_)/s_,'same'),0,1); duck=1-.56*smv; a_,b_=int(B['c01']*SR),int(B['c05']*SR); rm=np.sqrt((music[a_:b_]**2).mean()); music*=.034/rm; T_=np.arange(NN)/SR
pts=[(0,1),(sc-.05,1.),(sc,.0),(MARK['SLOW']-.02,.0),(MARK['SLOW'],1.3),(MARK['RUN'],1.3),(w0-.02,1.5),(w0,.0),(B['f01']+.8,.0),(B['f01']+1.0,1.1),(END,1.2)]; lv=np.interp(T_,[p[0] for p in pts],[p[1] for p in pts]); mus=music*(duck*lv)[:,None]; fxm=fx*.40*(1-.32*smv)[:,None]; am=amb*2.2
wet=(T_>MARK['SLOW'])&(T_<MARK['RUN']); am=am*(1-.8*sm(wet.astype('f4')))[:,None]; xd=np.ones(NN)
for i in('b02','b11','c01','d11','e10','e18','e19','e25','e26','f10','h04','x06','e20'): xd[int((V[i]-.06)*SR):int((fin(i)+.05)*SR)]=.42
xd=fftconvolve(xd,np.ones(2400)/2400,'same')[:,None]; mix=vo+mus*xd+fxm*np.sqrt(xd)+am; mix[:int(START*SR)]=0; f=int(.9*SR); e=int(END*SR); mix=mix[:e]; mix[-f:]*=np.linspace(1,0,f)[:,None]**1.4
R=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); O=act[:NN]>0; print('dB voice',R(vo[O]),'music under',R(mus[O]),'music alone',R(mus[~O]),'fx under',R(fxm[O]),'fx alone',R(fxm[~O]),'air',R(am))
sf.write('/tmp/ep_pre.wav',mix[int(START*SR):]*.7,SR,subtype='FLOAT'); np.save('/tmp/ep_dbg.npy',np.array([0]))
subprocess.run('ffmpeg -y -loglevel error -i /tmp/ep_pre.wav -af "acompressor=threshold=-19dB:ratio=2.2:attack=12:release=150,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" /tmp/ep_mix.wav',shell=True,check=True)
print(subprocess.run('ffmpeg -hide_banner -i /tmp/ep_mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I: |Peak: |LRA: "',shell=True,capture_output=True,text=True).stdout)
