"""Music and noises of 'Har Jhooth Par Ek Inch'. One small tune: cheeky (clarinet, pizzicato), sneaky, lonely (piano), and at the end whole (strings)."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
from acting import grown
B,E_=sh0,sh1; GTR,MAR,FLU,SAN,ACC,TUB,XYL,HRM=25,12,73,15,21,58,13,22
TUNE=((0,67,.5),(.5,72,.5),(1,76,1),(2.5,74,.5),(3,72,1),(4,69,.5),(4.5,72,.5),(5,77,1),(6.5,76,.5),(7,74,1),(8,67,.5),(8.5,71,.5),(9,74,1),(10.5,77,.5),(11,76,1),(12,72,.5),(12.5,74,.5),(13,72,2.5))
CH=((48,(60,64,67)),(41,(60,65,69)),(43,(59,62,67)),(48,(60,64,67)))
def tune(a,b,bpm,pr,v,tr=0,acc=None,av=34,leg=1.1,rest=0):
    """plays from a to b, again and again; rest = silent bars between two rounds"""
    bt=60/bpm; t=a; n=0
    while t<b-.3:
        for o,p,d in TUNE:
            x=t+o*bt
            if x<b-.15: note(pr,x,min(d*bt*leg,b-x),p+tr+(12 if n%3==2 and pr in(CEL,XYL,FLU) else 0),v)
        if acc is not None:
            for c in range(4):
                r,ch=CH[c]; x=t+c*4*bt
                if x>b-.3: break
                note(acc,x,min(3.8*bt,b-x),r+tr,av+6); [note(acc,x+(i+1)*bt,min(bt*2,max(.2,b-x-(i+1)*bt)),ch[i%3]+tr,av) for i in range(3) if x+(i+1)*bt<b-.1]
        t+=(16+rest*4)*bt; n+=1
def band(a,b,bpm,lead=CLAR,v=1.,drums=1,style='pizz',tr=0,rest=1):
    bt=60/bpm; t=a; i=0
    while t<b-.05:
        r,ch=CH[(i//4)%4]
        if i%2==0: note(BASS if style!='tuba' else TUB,t,bt*.7,r+tr-(0 if i%4==0 else 5),66*v)
        else: chord(PIZ if style=='pizz' else GTR if style=='gtr' else ACC,t,bt*.35,[x+tr for x in ch],48*v)
        if style=='gtr': chord(GTR,t+bt/2,bt*.3,[x+tr for x in ch],32*v)
        if drums:
            hit(t,42,36*v); hit(t+bt/2,42,24*v); hit(t,36 if i%2==0 else 38,(62 if i%2==0 else 40)*v)
            if drums>1: hit(t+.75*bt,63,60*v); hit(t+.5*bt,62,54*v); hit(t,64,80*v)
        if i%16==15: hit(t+bt*.5,76,46*v); hit(t+bt*.75,77,46*v)
        i+=1; t+=bt
    tune(a,b,bpm,lead,58*v,tr,rest=rest)
def sneaky(a,b,bpm=96,v=1.):
    bt=60/bpm; t=a; i=0; L=[45,None,52,None,51,None,50,48]
    while t<b-.05:
        p=L[i%8]; p and note(PIZ,t,bt*.4,p,58*v); 
        if i%4==2: note(BSN,t,bt*.6,p or 57,46*v)
        if i%8==7: note(XYL,t+bt/2,.2,69,40*v)
        i+=1; t+=bt/2*2 if 0 else bt*.5
def lonely(a,b,v=1.,tr=-3): tune(a+.1,b,58,PNO,44*v,tr,rest=0); drone(a,b,[45,52,60],24*v,STR)
S_=lambda i:B[i]; X=lambda i:E_[i]
# 1 hook
[note(PIZ,S_('a01')+.25*i,.14,45+(0,7,0,8)[i%4],40+i*.6) for i in range(int((X('a03')-S_('a01')-1.2)/.25))]; drone(S_('a01'),X('a03')-.6,[33,45,52,57],34); note(CELLO,S_('a02'),3.4,57,46); note(CELLO,S_('a03'),3.6,56,50); note(HARP,S_('a04')+.05,1,72,50); tune(S_('a04')+.1,X('a04'),92,CEL,50)
# 2-3 monday
band(S_('b01'),X('b08')-.1,112,CLAR,.86); band(S_('c01'),S_('c10')-.1,118,CLAR,.92,1,'gtr',2); note(TUB,S_('c10')+.2,.5,41,70); note(TUB,S_('c10')+.75,.9,36,70); band(S_('c11'),X('c16')-.1,108,BSN,.8,1,'pizz',0)
# 4 roof
drone(S_('d01'),X('d08'),[45,52,60],28,STR); tune(S_('d01')+.2,X('d01'),72,CEL,46,-3); [note(PIZ,S_('d02')+.42*i,.2,57+[0,3,7,10,12,15,19][i%7],46) for i in range(9)]; tune(S_('d03'),X('d05'),84,XYL,34,-3,rest=1); lonely(S_('d06'),X('d07'),.9); [note(PIZ,S_('d08')+.26*i,.14,48+i,40+i*3) for i in range(int((X('d08')-S_('d08'))/.26))]
# 5 tuesday
band(S_('e01'),X('e05c')-.1,126,ACC,1.,2,'gtr',0,0); band(S_('e06'),X('e11')-.1,116,CLAR,.86,1,'pizz',2); tune(S_('e12'),X('e12'),84,CEL,44,0,rest=1); [note(PNO,S_('e13')+.5*i,.4,64-i%4*2-i//4,44) for i in range(int((X('e13')-S_('e13'))/.5))]; drone(S_('e12'),X('e14'),[45,52,57],26,STR); note(CELLO,S_('e14'),3.4,53,46)
# 6 wednesday
sneaky(S_('f01'),X('f01b'),100); band(S_('f02'),X('f04')-.1,138,BSN,.9,1,'pizz',-3,2); drone(S_('f02'),X('f04'),[45,52,57],34); lonely(S_('f05'),X('f05c')); tune(S_('f06')+.2,X('f07'),84,SAN,46,0,GTR,34); drone(S_('f08'),X('f09'),[45,52],24,STR); note(PNO,X('f09')-.7,2.5,57,40)
f=S_('f11'); [note(STR,f+.18*i,.5,84-i*2,44+i) for i in range(18)]; boom(f+.35,.6); lonely(S_('f12'),X('f14'))
# 7 the journey
sneaky(S_('g01'),X('g04'),92); tune(S_('g03'),X('g03'),104,FLU,42,0,rest=1); 
t=S_('g04b')
while t<X('g04c')-.6: [note(TUB,t+.10*i,.22,34+i,52) for i in range(8)]; note(TUB,t+1.3,1.0,31,56); t+=2.62
tune(S_('g04d'),X('g04e'),72,CEL,46,0,PNO,30); drone(S_('g04e'),X('g04e'),[48,55,64],28,STR); sneaky(S_('g05'),X('g05'),104); chord(HARP,S_('g06')+.1,1.6,[60,64,67,72,76],50); lonely(S_('g07'),S_('g10')-.1,.95)
note(PNO,S_('g11')+.3,3,45,46); note(PNO,S_('g12')+.4,3,44,44); drone(S_('g11'),X('g12'),[33,45],26,STR)
# 8 the marks
tune(S_('h01')+.3,X('h03'),56,PNO,46,-3); drone(S_('h02'),X('h03'),[45,52,57],30,STR); tune(S_('h04'),X('h06b'),66,PNO,46,0,rest=0); drone(S_('h04'),X('h06b'),[48,55,64],32,STR); tune(S_('h05'),X('h06b'),66,CELLO,38,-12); tune(S_('h07'),X('h09'),60,STR,56,-3); tune(S_('h07'),X('h09'),60,PNO,42,-3,HARP,34); note(CELLO,S_('h08')+.2,4.4,45,54)
# 9 one inch
[note(PIZ,S_('i01')+.2*i,.12,45+(0,3,7,3)[i%4],46) for i in range(int((X('i01')-S_('i01'))/.2))]; drone(S_('i01'),X('i06'),[45,51,57],36); [hb(x,.10) for x in np.arange(S_('i05')+.6,X('i06'),.95)]
t=S_('i07'); u=X('i09b'); [note(STR,t+i*.30,.28,45+(0,7,12,7)[i%4]+(3 if i>16 else 0),36+min(34,i*.8)) for i in range(int((u-t)/.30))]; tune(S_('i08'),u,96,CELLO,50,-15,rest=0); [hit(t+.6*i,41,30+min(40,i*1.6)) for i in range(int((u-t)/.6))]; note(CEL,S_('i10')+.4,1.6,72,44); note(CEL,S_('i10')+1.4,2.4,76,42); chord(STR,S_('i11')+.2,X('i11')-S_('i11'),[53,60,65,69],36); tune(S_('i12')+.2,X('i12'),62,STR,54,0,HARP,36); tune(S_('i12')+.2,X('i12'),62,CEL,40)
# 10 truths
tune(S_('j01'),X('j01'),84,CEL,42,0,rest=1); x=S_('j02'); band(S_('j02')+.8,X('j04b'),112,CLAR,.82,1,'pizz',0,0); drone(S_('j04c'),X('j04c'),[45,52,60],28,STR); note(CELLO,S_('j04c')+.2,3.8,57,44); band(S_('j05'),X('j06'),122,FLU,1.,1,'gtr',2,0); [note(HARP,S_('j05')+.5+i*.09,1.2,62+[0,4,7,12,16,19,24][i%7],54) for i in range(14)]; tune(S_('j05'),X('j06'),122,STR,56,2)
note(PNO,S_('j07')+.2,3,60,38); note(PNO,S_('j08')+.3,3,57,36); note(PNO,S_('j09')+.6,3,53,32); x=S_('j11'); chord(STR,x+.5,X('j11')-x,[48,60,64,67,72],58); [note(HARP,x+.6+i*.10,2,60+[0,4,7,12,16,19,24,28][i],56) for i in range(8)]; tune(x+1.4,X('j13'),70,STR,58,0,HARP,40); tune(S_('j12'),X('j13'),70,CEL,44)
# 11 day of truth
band(S_('k01'),S_('k02')-.1,104,CLAR,.7,0,'pizz',0,1); chord(STR,S_('k02')+1.5,2.2,[60,64,67,72],52); band(S_('k03'),X('k04c')-.1,124,CLAR,.95,1,'gtr',2,0); tune(S_('k04d')+.2,X('k04d'),76,STR,52,0,HARP,38); band(S_('k05'),X('k05')-.1,120,ACC,1.15,2,'gtr',0,0); tune(S_('k05'),X('k05'),120,111,46); tune(S_('k06'),X('k06'),72,PNO,48,0,HARP,34); drone(S_('k06'),X('k06'),[48,55,64],28,STR); band(S_('k07'),X('k07')-.1,112,BSN,.8,1,'pizz')
# 12 the last pop
band(S_('l01'),S_('l04')-.15,104,CLAR,.66,0,'pizz',0,1); note(TUB,S_('l04')+1.0,.5,41,56); note(TUB,S_('l04')+1.45,.8,36,56); tune(S_('l05')+.2,END-1.2,74,CEL,50,0,GTR,40); tune(S_('l06'),END-.6,74,STR,44); chord(PNO,END-2.4,2.6,[48,60,64,67,72],52)
music=render(list(ev))
# ---------------------------------------------------------------- air
bed('hall',lp(n2,420),.014); bed('kit',lp(n2,420),.012); bed('bed',lp(n2,300),.012); bed('cor',lp(n2,600),.014); bed('cls',lp(n2,600),.014); bed('str',lp(n_,420),.030); bed('mela',lp(n_,500),.016); bed('roof',lp(n2,300),.018)
cr=np.zeros(NN); t=0.
while t<NN/SR-1:
    for k in range(4): i=int((t+k*.055)*SR); q=int(.03*SR); cr[i:i+q]+=np.sin(2*np.pi*4300*np.arange(q)/SR)*np.hanning(q)
    t+=rng.uniform(.5,.9)
bed('roof',cr,.020,-.4); bd=np.zeros(NN)
for i in range(int(NN/SR/1.6)):
    t0=rng.uniform(0,NN/SR-1.5); f=rng.uniform(2800,4600)
    for k in range(rng.integers(2,6)): d=rng.uniform(.05,.10); u=tt(d); j=int((t0+k*.12)*SR); m=min(len(u),NN-j); bd[j:j+m]+=(np.sin(2*np.pi*(f*u+rng.uniform(-9000,9000)*u*u))*np.hanning(len(u)))[:m]
bed('str',bd,.028,-.3); bed('mela',bd,.014,.3); bed('cor',bd,.007,.4)
people_noises()
# ---------------------------------------------------------------- pops: a cork, a spring, and the size of it
def pop(t,big=0,up=False,g=1.):
    u=tt(.16); f=(320 if not up else 420)*(1.2-.35*big); y=np.sin(2*np.pi*(f*u+(f*5 if not up else f*7)*u*u))*np.exp(-u/.030); put(fx,y,t,.95*g); put(fx,bp(nz(.03),900,5000)*np.exp(-tt(.03)/.006),t,.5*g)
    u=tt(.5); w=(620 if not up else 380)*(1+(-.45 if not up else .9)*u/.5)*(1+.10*np.sin(2*np.pi*13*u)); put(fx,np.sin(2*np.pi*np.cumsum(w)/SR)*np.exp(-u/.16),t+.05,.17*g)
for s in SHOTS:
    D=s['t1']-s['t0']; night=s['mood'] in('lamp','night')
    if s['set'] in('hall','kit') and night:
        for k in range(int(np.ceil(s['t0'])),int(np.ceil(s['t1']))): tick(k,.16)
    for k,a in s['cast'].items():
        g=a.get('grow'); g=[] if not g else [g] if not isinstance(g[0],(tuple,list)) else g; z=a.get('sc',1)
        for w,s1,*d in g:
            if d and d[0]>.7: whoosh(s['t0']+w*D,d[0],.30,150,1400,0,.3); u=tt(d[0]); put(fx,np.sin(2*np.pi*np.cumsum(np.linspace(900,120,len(u)))/SR)*np.hanning(len(u)),s['t0']+w*D,.20)
            else: pop(s['t0']+w*D+.02,0,s1>z,.8 if k=='mother' else 1.)
            z=s1
        if a.get('loop')=='dhol':
            t=s['t0']+.05
            while t<s['t1']-.05: put(fx,modes(92,((1,1,.2),(1.8,.4,.1)),.16,.3),t,.55); put(fx,modes(240,((1,1,.1),(2.1,.5,.06)),.08,.4),t+.262,.35); t+=.524
        if a.get('hop'): [bounce(t,.25) for t in np.arange(s['t0'],s['t1']-.1,.62)]
        if a.get('loop')=='snore' and k=='grandpa':
            t=s['t0']; 
            while t<s['t1']-.5: u=tt(1.1); put(fx,lp(nz(1.1),420)*np.hanning(int(1.1*SR))*(1+.9*np.sign(np.sin(2*np.pi*27*u))),t+.1,1.5); put(fx,bp(nz(1.0),500,2200)*np.hanning(int(1.0*SR)),t+1.4,.16); t+=2.62
    if s.get('hud') and s['hud'][0]!=s['hud'][1]: whoosh(s['t0'],.18,.10,900,5000,.5,.6)
def nz_(i): return S_(i)
s=nth('f03',0); whoosh(s['t0'],s['t1']-s['t0'],.8,200,1800,0,.95); boom(s['t1']-.12,.7); boom(nth('f03',1)['t1']-.1,.5); [boom(nth('f02',0)['t0']+.2+.42*i,.22) for i in range(int((X('f02')-S_('f02'))/.42))]
for i in ('i08','i09','i09b'):
    t=S_(i)
    while t<X(i)-.3: pen(t,.28,.22); t+=.42
s=nth('g05',0); [put(fx,bp(nz(.09),500,2500)*np.hanning(int(.09*SR)),t,.10) for t in np.arange(s['t0'],X('g05'),.5)]; put(fx,bp(nz(1.4),900,3000)*np.hanning(int(1.4*SR)),nth('b05',1)['t0'],.16)
for i in('f06','f09','f12'): t=nth(i,0)['t0']+.12; put(fx,modes(880,((1,1,.2),),.18),t,.35); put(fx,modes(1320,((1,1,.2),),.22),t+.13,.35)
cl=sum(bp(nz(NN/SR+.01)[:NN],a,b) for a,b in((700,1500),(1500,3500))); s=nth('k05',2); m=np.zeros(NN); m[int(s['t0']*SR):int(s['t1']*SR)]=1; amb+=(cl*sm(m,.4)*(.6+.4*np.sin(np.arange(NN)/SR*70))*.05)[:,None]
quiet=[(V['g10']-.9,X('g10')),(S_('j09'),X('j10')-.2)]
cv=[(0,1),(S_('g10')-.3,1),(S_('g10'),.25),(S_('g12'),.6),(S_('h01'),.95),(S_('h09'),1.15),(S_('i10'),.7),(S_('i12'),1.05),(S_('j07'),.6),(S_('j10'),.4),(S_('j11')+.6,1.15),(S_('k01'),1),(END,1.1)]
finish(music,.034,spec=dict(a04=(hall,.05),h08=(hall,.10),h09=(hall,.12),i10=(hall,.10),g10=(hall,.12)),curve=cv)
