"""Music and noises of the test scene: a morning tune on guitar and flute, piano at home, strings on the palm. The street sounds full of people."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
B,E_=sh0,sh1; S_=lambda i:B[i]; X=lambda i:E_[i]; GTR,FLU=25,73
MEL=((0,67,1),(1,69,.5),(1.5,71,.5),(2,72,1.5),(3.5,71,.5),(4,69,1),(5,67,.5),(5.5,64,.5),(6,65,2),(8,64,1),(9,65,.5),(9.5,67,.5),(10,69,1.5),(11.5,67,.5),(12,65,1),(13,62,1),(14,60,2)); CH=((48,(60,64,67)),(41,(60,65,69)),(45,(57,60,64)),(43,(59,62,67)))
def tune(a,b,bpm,pr,v,tr=0,acc=None,av=34,leg=1.15):
    bt=60/bpm; t=a
    while t<b-.4:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt),p+tr,v) for o,p,d in MEL if t+o*bt<b-.2]
        if acc is not None:
            for c in range(4):
                r,ch=CH[c]; x=t+c*4*bt
                if x>b-.4: break
                note(acc,x,min(3.8*bt,b-x),r+tr,av+8); [note(acc,x+(i+1)*bt*.5,min(bt*1.6,max(.2,b-x-(i+1)*bt*.5)),(ch+(ch[0]+12,)+ch[::-1])[i]+tr,av) for i in range(7) if x+(i+1)*bt*.5<b-.1]
        t+=16*bt
tune(S_('t01')+.1,X('t02'),100,FLU,48,0,GTR,42); tune(S_('t03'),X('t03'),76,PNO,40,-3); drone(S_('t03'),X('t03'),[45,52,60],26,STR)
tune(S_('t04')+.1,X('t05'),66,PNO,44,-3,PNO,28); drone(S_('t04'),X('t06'),[45,52,57],24,STR); tune(S_('t06')+.1,X('t06'),60,PNO,42,-3); note(CELLO,S_('t06')+1.6,3.4,57,40)
tune(S_('t07')+.1,X('t08')-.2,66,PNO,46,0,HARP,34); tune(S_('t08'),X('t08')-.1,66,STR,48,0); drone(S_('t07'),X('t08'),[48,55,64],28,STR); chord(HARP,X('t08')-1.7,1.7,[60,64,67,72,76],46)
music=render(list(ev)); bed('hall',lp(n2,420),.014); bed('str',lp(n_,420),.030)
# birds and a full street: many voices far away, children nearer
bd=np.zeros(NN); mur=np.zeros(NN); T_=np.arange(NN)/SR
for i in range(int(NN/SR/1.4)):
    t0=rng.uniform(0,NN/SR-1.5); f=rng.uniform(2800,4600)
    for k in range(rng.integers(2,6)): u=tt(rng.uniform(.05,.10)); j=int((t0+k*.12)*SR); m=min(len(u),NN-j); bd[j:j+m]+=(np.sin(2*np.pi*(f*u+rng.uniform(-9000,9000)*u*u))*np.hanning(len(u)))[:m]
for v in range(26):      # one talker each: a buzz with moving vowels, syllable by syllable
    t=rng.uniform(0,.5); f0=rng.choice([120,140,210,260,300,330]); 
    while t<NN/SR-.5:
        d=rng.uniform(.10,.24); u=tt(d); f=f0*rng.uniform(.9,1.2)*(1+.12*np.sin(u*9)); ph=np.cumsum(f)/SR; y=(2*(ph%1)-1); y=bp(y,rng.uniform(300,700),rng.uniform(1100,2600))*np.hanning(len(u)); j=int(t*SR); m=min(len(u),NN-j); mur[j:j+m]+=y[:m]*rng.uniform(.3,1); t+=d*rng.uniform(.8,1.3)+(rng.uniform(.3,1.4) if rng.random()<.16 else 0)
bed('str',bd,.026,-.3); bed('str',lp(mur,2400),.020,.15)
for s in SHOTS:       # only the steps of the two we follow
    s['cast_']=s['cast']; s['cast']={k:a for k,a in s['cast'].items() if k in('boy','close')}
people_noises()
s0=SHOTS[0]; d=(s0['t1']-s0['t0'])*.62+.5; u=tt(d); k=u/d; eng=lp(nz(d),170,3)*(.9+.5*np.sign(np.sin(2*np.pi*np.cumsum(34-14*k)/SR)))*(.3+.7*k)*np.minimum(1,(1-k)*8); put(fx,eng,s0['t0'],2.2,.5); u=tt(.5); put(fx,np.sin(2*np.pi*(1900*u+260*u*u))*np.hanning(len(u))*.5,s0['t0']+d-.85,.05,.5); put(fx,bp(nz(.55),1800,9000)*np.exp(-tt(.55)/.16),s0['t0']+d-.25,.16,.5)      # the bus: engine, brakes, air
for x in(.35,.52): put(fx,modes(2350,((1,1,.4),(2.7,.5,.25)),.30),SHOTS[1]['t0']+x,.10,-.5)                                        # a bicycle bell
t4=[s for s in SHOTS if s['line']=='t04']; glass(t4[0]['t0']+.5,.07); glass(t4[1]['t0']+.35,.10); glass(t4[1]['t1']-.5,.06)
i6=S_('t06'); [put(fx,bp(nz(.20),900,3600)*np.hanning(int(.20*SR))**.7,i6+x,.07) for x in(1.5,1.72,3.9)]       # a sniff
for n in range(int(np.ceil(S_('t08'))),int(END)): tick(n,.12)
finish(music,.034,spec=dict(t08=(hall,.10)),curve=[(0,1.1),(S_('t03')-.2,1),(S_('t03'),.7),(S_('t07'),.9),(S_('t08'),1.2),(END,1.2)])
