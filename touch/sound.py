"""Music and noises of 'touch'. One small tune for the whole film: on a celesta when the power is new, cheeky on clarinet and pizzicato when he plays with it,
alone on a piano when it hurts, and on strings when he understands. Every place has its own air."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
B,E_=sh0,sh1; GTR,MAR,FLU,VIB,UKU=25,12,73,11,24
S_=lambda i:B[i]; X=lambda i:E_[i]
MEL=((0,64,1),(1,67,.5),(1.5,69,.5),(2,72,1.5),(3.5,71,.5),(4,69,1),(5,67,.5),(5.5,64,.5),(6,67,2),(8,65,1),(9,69,.5),(9.5,72,.5),(10,76,1.5),(11.5,74,.5),(12,72,1),(13,71,.5),(13.5,69,.5),(14,67,2)); CH=((48,(60,64,67)),(45,(57,60,64)),(41,(60,65,69)),(43,(59,62,67)))
def tune(a,b,bpm,pr,v,tr=0,acc=None,av=34,leg=1.15,rest=0,oct_=0):
    bt=60/bpm; t=a
    while t<b-.4:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt),p+tr+12*oct_,v) for o,p,d in MEL if t+o*bt<b-.2]
        if acc is not None:
            for c in range(4):
                r,ch=CH[c]; x=t+c*4*bt
                if x>b-.4: break
                note(acc,x,min(3.8*bt,b-x),r+tr,av+8); [note(acc,x+(i+1)*bt*.5,min(bt*1.6,max(.2,b-x-(i+1)*bt*.5)),(ch+(ch[0]+12,)+ch[::-1])[i]+tr,av) for i in range(7) if x+(i+1)*bt*.5<b-.1]
        t+=(16+rest*4)*bt
def band(a,b,bpm,lead=CLAR,v=1.,drums=1,tr=0,style='pizz'):
    bt=60/bpm; t=a; i=0
    while t<b-.05:
        r,ch=CH[(i//4)%4]
        if i%2==0: note(BASS,t,bt*.7,r+tr-(0 if i%4==0 else 5),64*v)
        else: chord(PIZ if style=='pizz' else UKU,t,bt*.35,[x+tr for x in ch],46*v)
        if style!='pizz': chord(UKU,t+bt/2,bt*.3,[x+tr for x in ch],30*v)
        if drums: hit(t,42,32*v); hit(t+bt/2,42,20*v); hit(t,36 if i%2==0 else 38,(56 if i%2==0 else 34)*v)
        if drums>1: hit(t+.5*bt,70,40*v)
        i+=1; t+=bt
    tune(a,b,bpm,lead,56*v,tr,rest=1)
def sneaky(a,b,bpm=100,v=1.):
    bt=60/bpm; t=a; i=0; L=[45,None,52,None,51,None,50,48]
    while t<b-.05: p=L[i%8]; p and note(PIZ,t,bt*.4,p,56*v); i%4==2 and note(BSN,t,bt*.6,p or 57,42*v); i+=1; t+=bt*.5
def pad(a,b,ps,v=26): drone(a,b,ps,v,STR)
C1,A1,F1,G1=[48,55,64],[45,52,60],[41,53,60],[43,55,62]
# a wonder / b play
pad(S_('a01'),X('a02'),C1,20); tune(S_('a01')+.4,X('a02'),72,CEL,44); pad(S_('a03')+1.,X('a05'),A1,30); tune(S_('a04'),X('a05'),60,PNO,44,0,HARP,30); note(CEL,S_('a06')+.4,1.4,84,40); sneaky(S_('a06')+1.,X('a06'),92,.8)
band(S_('b01'),X('b04')-.1,118,CLAR,.88); tune(S_('b05'),X('b05'),84,CEL,44,0,UKU,34); sneaky(S_('b06'),X('b06')-.4,96,.9); band(S_('b07'),X('b07'),126,CLAR,.9,2)
# c school, cricket / p bus
band(S_('c01'),X('c02')-.1,122,FLU,.92,2,2,'uku'); pad(S_('c03'),X('c03'),A1,28); [note(PIZ,S_('c03')+.25*i,.14,45+(0,7,0,8)[i%4],40+i*.7) for i in range(int((X('c03')-S_('c03')-.2)/.25))]; band(S_('c04')+.35,X('c05')-.1,130,CLAR,.95,2,2,'uku'); band(S_('c06'),X('c06')-.1,108,CLAR,.75,1,0)
sneaky(S_('p01'),X('p01'),104,.9); band(S_('p02'),X('p02')-.1,150,BSN,.9,1,-3); tune(S_('p03'),X('p03'),76,BSN,46,-12); band(S_('p04'),X('p04')-.1,110,CLAR,.82,1,0)
# d Rocky
drone(S_('d01'),X('d02'),[33,45,52],30); sneaky(S_('d01'),X('d02'),84,.8); drone(S_('d03'),X('d03'),[33,45,51],36); note(CELLO,S_('d04')+.2,3,33,44); tune(S_('d05')+.3,X('d08')-.2,54,PNO,44,-3); pad(S_('d05'),X('d08'),A1,26); tune(S_('d08'),X('d08'),54,CELLO,34,-15); drone(S_('d09'),X('d10'),[33,45,52],28); pad(S_('d11'),X('d12'),C1,26); tune(S_('d11'),X('d12'),64,PNO,42,0,HARP,28); band(S_('d13'),X('d13'),104,CLAR,.7,1,0,'uku')
# t teacher
band(S_('t01'),X('t01')-.3,126,BSN,.85,1,-3); tune(S_('t02'),X('t03')-.1,66,CEL,42,0,PNO,26); pad(S_('t02'),X('t03'),F1,22); sneaky(S_('t04'),X('t04')-.6,92,.75)
# e the note: grows from one instrument to all
pad(S_('e01'),X('e02'),C1,24); tune(S_('e01'),X('e02'),76,GTR,44); q=S_('e03'); tune(q,X('e08'),80,GTR,46,0,GTR,34); tune(S_('e05'),X('e08'),80,FLU,44); pad(S_('e06'),X('e09'),C1,28); tune(S_('e08'),X('e09'),80,STR,50); band(S_('e09'),X('e09'),112,FLU,.8,1,0,'uku'); tune(S_('e10'),X('e10'),66,PNO,44,0,HARP,28)
# s the bear
band(S_('s01'),X('s01')-.1,116,FLU,.8,1,0,'uku'); drone(S_('s02')+.8,X('s02'),[45,51,57],32); tune(S_('s02')+1.5,X('s02'),50,CEL,34,-3); drone(S_('s03'),X('s03'),[33,45],30); [note(PIZ,S_('s04')+.17*i,.12,45+(0,7,12,7,0,8,12,8)[i%8],44+min(22,i*.6)) for i in range(int((X('s05')-S_('s04'))/.17))]; [hit(S_('s04')+.34*i,36 if i%2==0 else 42,34) for i in range(int((X('s05')-S_('s04'))/.34))]; tune(S_('s05'),X('s05'),150,FLU,46); pad(S_('s06'),X('s08'),C1,28); tune(S_('s06')+.6,X('s07'),72,PNO,42,0,HARP,28); tune(S_('s08'),X('s08'),72,STR,50,0,HARP,32)
# k the guitar itself is the music
pad(S_('k01'),X('k02'),F1,20); note(24,S_('k02')+1.3,2,52,50); 
def twang(a,b,bpm,v=52,wrong=.10):
    t=a; bt=60/bpm; r_=np.random.default_rng(int(a)); n=0
    while t<b-.3:
        for o,p,d in MEL:
            if t+o*bt<b-.2: note(24,t+o*bt+r_.uniform(-.03,.05),d*bt*1.2,p-12+(1 if r_.random()<wrong else 0),v)
        for c in range(4): 
            r,ch=CH[c]; x=t+c*4*bt
            for q in(0,2): x+q*bt<b-.3 and chord(24,x+q*bt+r_.uniform(0,.04),1.6*bt,[y-12 for y in ch],v-14)
        t+=16*bt
twang(S_('k03'),X('k04'),92,54,.22); twang(S_('k05'),X('k05'),76,50,.05); pad(S_('k05'),X('k06'),C1,24); tune(S_('k06'),X('k07'),60,CEL,34); twang(S_('k08')+.2,X('k08')-.2,88,56,.10); tune(S_('k08')+2.,X('k08')-.2,88,STR,40)
# f rain
band(S_('f01'),X('f01')-.1,124,CLAR,.7,1,0); tune(S_('f02'),X('f02'),84,CEL,42,0,UKU,30); pad(S_('f03')+.4,X('f07'),A1,28); tune(S_('f04')+.2,X('f07'),54,PNO,46,-3); tune(S_('f05'),X('f06'),54,CELLO,36,-15); pad(S_('f08'),X('f09'),C1,32); tune(S_('f08'),X('f09'),92,STR,50,0,GTR,42); band(S_('f09'),X('f09'),112,FLU,.8,1,0,'uku')
# g father
drone(S_('g01'),X('g03'),[45,52],22,STR); tune(S_('g01')+.3,X('g02'),60,PNO,36,-3); pad(S_('g04'),X('g05'),A1,24); tune(S_('g04'),X('g05'),58,PNO,42,-3); tune(S_('g06'),X('g06'),66,STR,48,0,PNO,34); tune(S_('g06')+.1,X('g06'),66,CEL,34); note(PNO,S_('g07')+.3,3,57,38); note(PNO,S_('g07')+2.2,3,53,34); pad(S_('g08'),X('g08'),F1,26); tune(S_('g08'),X('g08'),58,CELLO,38,-12)
# h the hand
pad(S_('h01'),X('h02'),F1,24); tune(S_('h01')+.3,X('h02'),60,CEL,38,0,PNO,24); note(CELLO,S_('h03')+.2,5,45,34); note(PNO,S_('h04')+.2,3,52,32); pad(S_('h05'),X('h07'),A1,20); tune(S_('h05'),X('h07'),50,PNO,36,-3); drone(S_('h08'),X('h08'),[45,52],18,STR)
q=S_('h09')+.9; pad(q,X('h13'),C1,30); tune(q,X('h13'),60,PNO,48,0,HARP,34); tune(S_('h11'),X('h13'),60,STR,48); tune(S_('h13'),X('h13'),60,CELLO,40,-12); note(PNO,S_('h14')+.2,4,57,34); note(PNO,S_('h14')+2.6,4,53,32); pad(S_('h15'),X('h16'),C1,34); tune(S_('h15')+.6,X('h16'),56,STR,56,0,HARP,40); tune(S_('h16'),X('h16'),56,PNO,46)
# i
tune(S_('i01'),X('i02'),62,PNO,40,0,PNO,26); band(S_('i03'),X('i03')-.1,96,CLAR,.6,0,0); pad(S_('i04'),X('i05'),F1,22); tune(S_('i04')+.3,X('i05'),66,CEL,40); tune(S_('i06'),END-1.2,66,CEL,46,0,GTR,38); pad(S_('i06'),END-.4,C1,30); tune(S_('i07'),END-.8,66,STR,48); chord(HARP,END-2.6,2.6,[60,64,67,72,76],50)
music=render(list(ev))
# ------------------------------------------------------------------ air
def mask(f):
    m=np.zeros(NN,'f4')
    for s in SHOTS:
        if f(s): m[int(s['t0']*SR):min(NN,int(s['t1']*SR))]=1
    return sm(m)
def air(x,m,g,pan=0): amb[:,0]+=x*m*g*(1-pan); amb[:,1]+=np.roll(x,700)*m*g*(1+pan)
inn=mask(lambda s:s['set'] in('home','den','klas','ward','cell','bureau')); out=mask(lambda s:s['set'] in('town','yard','site','depot','hamlet')); air(lp(n2,420),inn,.012); air(lp(n_,420),out,.028)
def birds_(n):
    bd=np.zeros(NN)
    for i in range(int(NN/SR/n)):
        t0=rng.uniform(0,NN/SR-1.5); f=rng.uniform(2800,4600)
        for k in range(rng.integers(2,6)): u=tt(rng.uniform(.05,.10)); j=int((t0+k*.12)*SR); m=min(len(u),NN-j); bd[j:j+m]+=(np.sin(2*np.pi*(f*u+rng.uniform(-9000,9000)*u*u))*np.hanning(len(u)))[:m]
    return bd
air(birds_(1.5),mask(lambda s:s['set'] in('yard','hamlet','site','town') and s['mood']!='rain'),.022,-.3)
def murmur(voices,seed,lo=1100,hi=2600):
    mur=np.zeros(NN); r=np.random.default_rng(seed)
    for v in range(voices):
        t=r.uniform(0,.5); f0=r.choice([120,140,210,260,300,330])
        while t<NN/SR-.5:
            d=r.uniform(.10,.24); u=tt(d); f=f0*r.uniform(.9,1.2)*(1+.12*np.sin(u*9)); ph=np.cumsum(f)/SR; y=bp(2*(ph%1)-1,r.uniform(300,700),r.uniform(lo,hi))*np.hanning(len(u)); j=int(t*SR); m=min(len(u),NN-j); mur[j:j+m]+=y[:m]*r.uniform(.3,1); t+=d*r.uniform(.8,1.3)+(r.uniform(.3,1.4) if r.random()<.16 else 0)
    return lp(mur,2400)
mu=murmur(14,3); crowded=mask(lambda s:len(s['cast'])>7 and s['line']!='d04'); air(mu,crowded,.018,.15)
ps=np.arange(NN)/SR; eng=lp(nz(NN/SR+.01)[:NN],150,3)*(1+.35*np.sin(2*np.pi*31*ps)); air(eng,mask(lambda s:s['set']=='town'),.10,.1); air(eng,mask(lambda s:s['set']=='coach'),.20)
rn=bp(nz(NN/SR+.01)[:NN],900,7000); air(rn,mask(lambda s:s['mood']=='rain'),.040); air(lp(rn,1400),mask(lambda s:s['mood']=='rain'),.05,-.2); air(eng*(.6+.4*np.sin(2*np.pi*2.2*ps)),mask(lambda s:s['set']=='depot'),.12)
cr=np.zeros(NN); t=0.
while t<NN/SR-1:
    for k in range(4): i=int((t+k*.055)*SR); q=int(.03*SR); cr[i:i+q]+=np.sin(2*np.pi*4300*np.arange(q)/SR)*np.hanning(q)
    t+=rng.uniform(.5,.9)
air(cr,mask(lambda s:s['mood'] in('night','lamp')),.010,-.4)
# ------------------------------------------------------------------ what people do
for s in SHOTS: s['all_']=s['cast']; s['cast']={k:a for k,a in s['cast'].items() if not a.get('bg')}
people_noises()
def clap(t,g=.3): put(fx,bp(nz(.05),900,4200)*np.exp(-tt(.05)/.010),t,g)
def cheer(t,d,g=.2): u=tt(d); put(fx,bp(nz(d),500,2600)*np.clip(u/.25,0,1)*np.exp(-u/(d*.55)),t,g); [clap(t+rng.uniform(.1,d*.9),g*.7) for _ in range(int(d*34))]
prev=None
for s in SHOTS:
    D=s['t1']-s['t0']; m=s.get('grade')=='memory'
    if m and (prev is None or prev.get('grade')!='memory'): whoosh(s['t0']-.10,.42,.30,400,7000,0,.55); put(fx,modes(1568,((1,1,.5),(2.01,.4,.3),(3.02,.2,.2)),.55),s['t0']+.02,.10)      # into a memory: a breath and a small bell
    if prev is not None and prev.get('grade')=='memory' and not m: whoosh(s['t0']-.06,.20,.24,900,5200,0,.8); tick(s['t0']+.02,.45,2100)
    for k,a in s['cast'].items():
        for d in a.get('take',[]):
            q0,q1=d.get('on',(0,1)); th=d['th']
            for q in ([q0] if q0>0 else [])+([q1] if q1<1 else []):
                t=s['t0']+q*D
                if th in('cup','glass','plate','jar'): glass(t,.13,0,rng.uniform(2400,3400))
                elif th in('key',): [glass(t+.04*i,.06,0,rng.uniform(4200,6800)) for i in range(3)]
                elif th in('money','note4','ticket','openbook','book'): paper(t-.05,.22,.10)
                else: put(fx,lp(nz(.09),900)*np.exp(-tt(.09)/.02),t,.40)
        if a.get('loop')=='clap': [clap(t,.34) for t in np.arange(s['t0']+.12,s['t1']-.05,math.pi/8.5)]
        if a.get('seat') is not None and a.get('sit'): put(fx,lp(nz(.25),420)*np.exp(-tt(.25)/.07),s['t0']+a['sit'][1]*D,.6)
    if s.get('clock') and s['set'] in('home','bureau','klas','den') and s['mood'] in('night','lamp','dawn'): [tick(n,.14) for n in range(int(np.ceil(s['t0'])),int(np.ceil(s['t1'])))]
    if s['set']=='depot' : [put(fx,lp(nz(.12),300)*np.exp(-tt(.12)/.03),t,.5) for t in np.arange(s['t0'],s['t1'],.62) if s['line']=='e05']
    if s['set']=='coach' and s['mood']=='night': [(put(fx,lp(nz(.10),380)*np.exp(-tt(.10)/.022),t,.55),put(fx,lp(nz(.10),380)*np.exp(-tt(.10)/.022),t+.16,.40)) for t in np.arange(s['t0'],s['t1'],1.05)]
    prev=s
sh_=lambda l,n=0:[s for s in SHOTS if s['line']==l][n]
s=sh_('c04',0); put(fx,modes(420,((1,1,.18),(2.4,.7,.10),(4.1,.4,.06)),.09,.9),s['t0']+.28*(s['t1']-s['t0']),1.25); cheer(sh_('c04',1)['t0'],2.6,.26); cheer(sh_('c04',0)['t0']+.9,1.4,.12)
s=sh_('t01',2); whoosh(s['t0']-.35,.5,.30,900,6000); clap(s['t0']+.34*(s['t1']-s['t0']),.5); s=sh_('d03',2); whoosh(s['t0'],.55,.5,150,1200); put(fx,lp(nz(.2),300)*np.exp(-tt(.2)/.05),s['t0']+.62*(s['t1']-s['t0']),1.4)
s=sh_('a05',0); u=tt(s['t1']-s['t0']); put(fx,bp(rng.standard_normal(len(u)),500,2400)*(.7+.3*np.sin(u*40))*np.minimum(1,u*6),s['t0'],.12); s=sh_('e05',0); u=tt(1.6); put(fx,(np.sin(2*np.pi*392*u)+np.sin(2*np.pi*494*u)+.7*np.sin(2*np.pi*587*u))*np.hanning(len(u))**.5,sh_('e05',2)['t0']-.2,.11)
s=sh_('p02',0); boom(s['t0'],.45); s=sh_('d04',0); boom(s['t0']+.05,.35); [hb(x,.10) for x in np.arange(sh_('d04',1)['t0'],sh_('d04',1)['t1'],.85)]; [hb(x,.10) for x in np.arange(S_('h08')+.2,X('h08'),.9)]
s=sh_('f01',0); [put(fx,lp(nz(1.8),90,3)*np.exp(-tt(1.8)/.6),s['t0']+.1,5.),whoosh(s['t0'],.8,.2,300,3000)]; [step(t,.32,rng.uniform(-.4,.4)) for t in np.arange(S_('f09'),X('f09'),.24)]
s=sh_('b04',1); [put(fx,bp(nz(.12),250,900)*np.hanning(int(.12*SR)),s['t0']+x,.5) for x in(.15,.42)]; s=sh_('i03',1); [put(fx,bp(nz(.10),300,1100)*np.hanning(int(.10*SR)),s['t0']+x,.22) for x in(.4,.8,1.2)]
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}
cv=[(0,1),(S_('d04')-.2,.9),(S_('d04'),.3),(S_('d05'),.85),(S_('g03'),.35),(S_('g04'),.8),(S_('g06'),1.1),(S_('h03'),.55),(S_('h08'),.40),(S_('h09')+.6,.9),(S_('h13'),1.2),(S_('h14'),.6),(S_('h16'),1.25),(S_('i01'),.8),(S_('i07'),1.05),(END,1.2)]
finish(music,.032,spec=hall_('a04 a05 d05 d06 d07 d08 t02 t03 g04 g05 g06 g07 h09 h10 h11 h12 h13',.08),curve=cv)
