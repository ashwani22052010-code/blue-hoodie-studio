"""Music and noises of 'door'. One small tune: a plucked string in the desert, a celesta in the snow, flute and harp above the clouds, a music box among the toys, a drum when he is ready for a volcano;
nothing at all when he sees whom the door meant; then a piano, and all the strings when he sits down."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
from cine import WORDS
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k)); LAST=SHOTS[-1]
FLU,HRN,TIMP,VIB,GLK,GTR,SIT,MBOX,PADW,TRP=73,60,47,11,9,24,104,10,89,56
MEL=((0,74,1),(1,79,1.5),(2.5,78,.5),(3,76,1),(4,74,1.5),(5.5,71,.5),(6,69,2),(8,71,1),(9,76,1.5),(10.5,74,.5),(11,71,1),(12,69,1),(13,71,.5),(13.5,69,.5),(14,67,2)); CH=((43,(59,62,67)),(38,(57,62,66)),(40,(55,59,64)),(38,(57,60,66)))
def tune(a,b,bpm,pr,v,acc=None,av=30,tr=0,oct_=0,leg=1.15,start=0,bass=0):
    bt=60/bpm; t=a-start*bt
    while t<b-.3:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt+.1),p+tr+12*oct_,v) for o,p,d in MEL if a-.02<=t+o*bt<b-.18]
        for c in range(4):
            r,ch=CH[c]; x=t+c*4*bt
            if acc is not None: [note(acc,x+i*bt*.5,bt*1.2,(r+12,ch[0],ch[1],ch[2],ch[1],ch[2],ch[1],ch[0])[i]+tr,av) for i in range(8) if a-.02<=x+i*bt*.5<b-.15]
            if bass: [note(BASS,x+i*bt,bt*1.6,r+tr-(0 if i==0 else 5),bass) for i in(0,2) if a-.02<=x+i*bt<b-.2]
        t+=16*bt
def groove(a,b,bpm,v=1.,seq=((36,0),(42,.5),(38,1),(42,1.5))):
    bt=60/bpm; t=a
    while t<b-.05: [hit(t+o*bt,p,(54 if p!=42 else 28)*v) for p,o in seq if t+o*bt<b-.05]; t+=2*bt
def hijaz(a,b,bpm=126,v=1.,pr=SIT):
    """the desert: a plucked string on two bass notes, hand drum"""
    bt=60/bpm; Q=(62,63,66,67,69,67,66,63,62,66,63,62,60,62,63,62); t=a; i=0
    while t<b-.05: i%8!=7 and note(pr,t,bt*.55,Q[i%16]+(12 if (i//16)%2 else 0),(54 if i%2==0 else 40)*v); i%4==0 and note(BASS,t,bt*1.2,38 if (i//8)%2==0 else 36,62*v); i%4==0 and hit(t,64,58*v); i%4 in(2,3) and hit(t,63,40*v); i+=1; t+=bt*.5
pad=lambda a,b,ps,v=26,pr=STR: drone(a,b,ps,v,pr)
gliss=lambda t,ps,v=38,d=.06,pr=HARP: [note(pr,t+d*i,2.,p,v+i) for i,p in enumerate(ps)]
G_,D__,E_,C_=[43,55,62,67,71],[38,57,62,66],[40,55,59,64],[36,55,60,64]
# ---- a
gliss(S_('a01')+.10,(62,67,71,74,79,83)); chord(PIZ,S_('a01')+.02,.4,[43,59,62,67],62); hijaz(at('a01',1),Z('a02',0,.78),132,1.); gliss(at('a02',1)+.05,(76,79,83,86,91),40,.07,CEL); tune(at('a02',1)+.1,at('a02',3)-.05,120,CEL,48,None,oct_=0); pad(at('a02',2),at('a02',3),[40,55,64,71],20,TREM)
gliss(at('a02',3)+.10,(55,62,67,71,74,79,83,86),44,.05); tune(at('a02',3)+.1,X('a02')+.1,104,FLU,58,HARP,34); pad(at('a02',3)+.1,X('a02')+.2,G_,38)
pad(S_('a03'),X('a03'),[40,52,59,66],24,PADW); [note(VIB,S_('a03')+.35+.62*i,2.4,p,38) for i,p in enumerate((71,78,76,83,79))]; drone(at('a03',1),X('a03'),[36,43,52,59],26,TREM)
[note(PIZ,S_('a04')+.12+.42*i,.3,p,50) for i,p in enumerate((52,55,59,58))]; tune(at('a04',1),at('a04',2)-.05,112,CLAR,46,PIZ,34); note(BSN,Z('a04',1,.72),.4,45,54); note(BSN,Z('a04',1,.72)+.32,.6,40,54); [note(PNO,at('a04',2)+.15+.62*i,2.2,p,44) for i,p in enumerate((71,74,79,78,74))]; pad(at('a04',2),X('a04'),[40,52,59],22)
# ---- b
hijaz(S_('b01'),at('b01',3)-.05,132,1.); groove(at('b01',1),at('b01',3)-.05,132,.8); note(BSN,at('b01',3)+.04,.5,43,60); note(BSN,at('b01',3)+.42,.4,42,54); gliss(at('b01',4)+.02,(50,55,59,62,67,71,74,79,83),50,.05); tune(at('b01',4)+.1,X('b01')+.15,138,TRP,66,GTR,48,bass=66); groove(at('b01',4)+.1,X('b01')+.1,138,1.)
# ---- c
tune(S_('c01')+.15,at('c01',2),76,CEL,44,None); pad(S_('c01'),at('c01',2),[40,52,59,67],20); tune(at('c01',2)+.05,X('c01')+.2,80,PNO,50,HARP,26); pad(at('c01',2),X('c01')+.3,G_,32); pad(at('c01',3),X('c01')+.3,[55,62,71,74],28)
# ---- d
tune(S_('d01')+.1,at('d01',1),108,MBOX,52,None,oct_=0); [note(MBOX,at('d01',1)+.25+.74*i,1.8,p,44) for i,p in enumerate((74,78,76,74,71))]; pad(at('d01',1),at('d01',3),[40,52,59],22,CELLO); note(CELLO,at('d01',2)+.1,1.9,52,40)
tune(at('d01',3)+.05,X('d01')+.2,84,MBOX,54,HARP,28); pad(at('d01',3)+.05,X('d01')+.3,G_,34); gliss(Z('d01',4,.70),(67,71,74,79,83,86,91),42,.06,CEL)
# ---- e
tune(S_('e01')+.03,at('e01',1),138,FLU,64,GTR,48,bass=62); groove(S_('e01'),at('e01',1),138,.85); tune(at('e01',1)+.02,X('e01')+.1,138,CLAR,60,GTR,48,bass=62,start=8); groove(at('e01',1),X('e01'),138,.85); pad(S_('e01'),X('e01'),G_,28)
# ---- f: ready for anything
t0,t1=S_('f01'),X('f01'); bt=60/150; [hit(t,36 if i%2==0 else 41,(52+22*(t-t0)/(t1-t0))) for i,t in enumerate(np.arange(t0,t1-.1,bt))]; [note(PIZ,t,bt*.4,(40,40,43,40,46,45,43,38)[i%8]+(2 if t>at('f01',3) else 0),58) for i,t in enumerate(np.arange(t0,t1-.1,bt/2))]; [chord(BRASS,at('f01',k)+.02,.42,[40,52,59,64],66+4*k) for k in(1,2)]; drone(at('f01',3),t1+.1,[40,47,52,58],40,TREM); [hit(t,38,30+60*(t-at('f01',3))/(t1-at('f01',3))) for t in np.arange(at('f01',3)+.3,t1-.05,.085)]
chord(BRASS,S_('f02')+.04,.7,[43,55,62,67],74); hit(S_('f02')+.03,49,70); note(BSN,at('f02',1)+.42,.45,47,58); note(BSN,at('f02',1)+.95,.8,42,56); [note(PIZ,S_('f03')+.12+.45*i,.3,p,42) for i,p in enumerate((55,54,52))]
note(PNO,at('f03',1)+.2,3.2,67,38); note(PNO,at('f03',1)+1.05,3.,66,34); note(PNO,at('f03',2)+.35,3.2,64,34); note(PNO,at('f03',3)+.35,3.,62,34); note(PNO,at('f03',3)+1.5,3.4,59,32)      # and then nothing under 'every single night'
note(CELLO,Z('f04',1,.45),2.2,55,30)
tune(S_('g01')+.25,X('g01')+.1,72,PNO,54,HARP,28); pad(at('g01',0)+1.1,at('g01',2),[43,55,59,62],28); pad(at('g01',2)-.05,END-1.4,[43,55,62,67,71,74],46); tune(at('g01',2),END-1.0,72,STR,60,HARP,34,start=6); note(HRN,at('g01',2),3.,55,44); gliss(at('g01',2),(43,50,55,59,62,67,71,74,79,83),38,.07); note(CEL,END-1.25,2.6,91,34); note(CEL,END-1.05,2.6,86,30)
music=render(list(ev))
# ================================================================ the air of the places
n0=nz(NN/SR+.01)[:NN]; ms=lambda f:mask(f,.10); st=lambda n,m=None:(lambda s:s['set']==n and (m is None or s['mood']==m)); T_=np.arange(NN)/SR
def chirps(n,seed):
    y=np.zeros(NN); r=np.random.default_rng(seed)
    for _ in range(int(NN/SR/n)):
        t0=r.uniform(0,NN/SR-1.5); f=r.uniform(2600,4400)
        for k in range(r.integers(2,5)): u=tt(r.uniform(.05,.10)); j=int((t0+k*.12)*SR); m=min(len(u),NN-j); y[j:j+m]+=(np.sin(2*np.pi*(f*u+r.uniform(-8000,8000)*u*u))*np.hanning(len(u)))[:m]
    return y
def crackle(rate=26,seed=4):
    y=np.zeros(NN); r=np.random.default_rng(seed)
    for t in r.uniform(0,NN/SR-.1,int(NN/SR*rate)): q=int(r.uniform(.002,.012)*SR); j=int(t*SR); y[j:j+q]+=r.standard_normal(q)*np.exp(-np.arange(q)/q*4)*r.uniform(.1,1)**2
    return hp(y,900)+.5*lp(n0,240)
air(wind_(.35),ms(st('dune')),.045,.15); air(bp(n0,2200,7000)*lfo(.1,1.,3.3),ms(st('dune')),.010,-.2); air(crackle(),ms(st('dune','night')),.05)
air(wind_(.8),ms(st('snowstop')),.050,-.1); air(hp(n0,5000)*lfo(.3,1.,2.7),ms(st('snowstop')),.004); air(chirps(.8,3),ms(st('teahill')),.022,.3); air(wind_(.25),ms(st('teahill')),.030)
air(lp(n0,320),ms(st('toyshop')),.014); air(lp(n0,300),ms(st('study')),.011); air(crackle(20,9),ms(st('study')),.042,.35); air(lp(n0,320),ms(st('den')),.011)
# ================================================================ noises
people_noises()
def latch(t,g=.5): put(fx,modes(2300,((1,1,.06),(1.6,.6,.05),(2.7,.4,.03)),.07,.6),t,g*.6); put(fx,wood(420,.10),t+.05,g*.7)
def creak(t,d,g=.16):
    u=tt(d); f=190+90*np.sin(np.pi*u/d)+22*np.sin(2*np.pi*3.1*u); ph=np.cumsum(f)/SR; put(fx,bp(2*(ph%1)-1,500,2600)*np.sin(np.pi*u/d)**.6*(.6+.4*np.sin(2*np.pi*31*u)),t,g*.55)
def slam(t,g=.8): put(fx,lp(nz(.3),240)*np.exp(-tt(.3)/.05),t,g*4.2); put(fx,wood(150,.25),t,g*.9); put(fx,modes(1800,((1,1,.05),(1.7,.5,.04)),.06,.5),t+.02,g*.25)
def opened(t,d=.5,g=1.): latch(t,.5*g); creak(t+.06,d,.16*g); whoosh(t+.08,d+.25,.34*g,220,3600,0,.45)
def shimmer(t,g=.10): put(fx,modes(1568,((1,1,.6),(1.5,.6,.5),(2.01,.5,.4),(3.02,.3,.3)),1.4),t,g); whoosh(t-.15,.6,g*1.3,2400,9000,0,.4)
def camel(t,d=.8,g=.4,f=120):
    u=tt(d); F=f*(1+.25*np.sin(np.pi*u/d)+.05*np.sin(2*np.pi*13*u)); ph=np.cumsum(F)/SR; x=2*(ph%1)-1; put(fx,(bp(x,260,900)+.6*bp(x,1000,1900)+.3*bp(nz(d),300,1500)[:len(u)])*np.sin(np.pi*u/d)**.6*(.7+.3*np.sin(2*np.pi*24*u)),t,g)
def crunch(t,g=.4): [put(fx,bp(nz(.05),1200,6500)*np.exp(-tt(.05)/.012),t+.035*i+rng.uniform(0,.012),g*rng.uniform(.5,1)) for i in range(4)]
opened(S_('a01')+.05,.7); shimmer(S_('a01')+.45,.09); whoosh(at('a01',1)-.15,.5,.35,300,5000,.2,.6); creak(Z('a02',0,.15),.4,.12); slam(Z('a02',0,.82),.85)
opened(at('a02',1)+.0,.4); whoosh(at('a02',1)+.15,.8,.40,300,2600,-.2,.4); [put(fx,modes(1500,((1,1,.03),),.03,.4),at('a02',2)+.05+.065*i,.13) for i in range(10)]      # teeth
opened(at('a02',3)+.02,.4); shimmer(at('a02',3)+.35,.12); whoosh(at('a02',4)-.1,.7,.25,300,3000,0,.5); opened(Z('a03',0,.08),.9,.8); latch(S_('a04')+.42,.7); latch(S_('a04')+.70,.5); bounce(Z('a04',1,.8),.2,.2)
camel(S_('b01')+1.05,1.0,.34,112); whoosh(at('b01',1)+.05,.5,.22,200,1400); [put(fx,bp(nz(.16),300,2400)*np.hanning(int(.16*SR)),at('b01',1)+.18*i,.22) for i in range(4)]; [put(fx,bp(nz(.12),500,2800)*np.hanning(int(.12*SR)),at('b01',2)+.16*i,.18) for i in range(5)]; camel(at('b01',2)+.2,.5,.26,150); camel(at('b01',3)+.25,.45,.20,175)
crunch(at('b01',4)-.05,.5); crunch(at('b01',4)+.22,.4); whoosh(at('b01',4)+.08,.9,.38,140,1800,0,.6); camel(at('b01',4)+.45,1.1,.42,135); [put(fx,lp(nz(.16),220)*np.exp(-tt(.16)/.04),Z('b01',4,q),1.7) for q in(.30,.44,.62)]
u=tt(1.3); put(fx,(np.sin(2*np.pi*311*u)+.7*np.sin(2*np.pi*370*u)+.5*np.sin(2*np.pi*466*u))*np.sin(np.pi*u/1.3)**.8,S_('c01')-.1,.030,-.7)      # the last train, far away
[put(fx,bp(nz(.14),700,3000)*np.exp(-tt(.14)/.04),at('c01',2)+.1+.3*i,.10) for i in range(2)]; put(fx,wood(240,.2),Z('c01',2,.55),.35)
[tick(t,.10,2100) for t in np.arange(S_('d01')+.1,X('d01'),.5)]; [put(fx,modes(rng.uniform(1300,1700),((1,1,.04),),.04,.3),t,.10) for t in np.arange(at('d01',1)+.1,at('d01',2)-.1,.12)]; s=nth('d01',4); put(fx,bp(nz(.62*D_(s)),2200,7000)*np.sin(np.pi*tt(.62*D_(s))/(.62*D_(s)))**.5,Z('d01',4,.08),.07); shimmer(Z('d01',4,.70),.13)
opened(S_('e01')-.02,.25,.8); whoosh(at('e01',1)-.12,.4,.3,300,4500,0,.6)
whoosh(at('f01',1)-.04,.3,.35,800,5000); put(fx,modes(900,((1,1,.05),(2.2,.5,.04)),.06,.7),at('f01',1)+.16,.4); whoosh(at('f01',2)-.05,.35,.35,300,2600,.2); put(fx,lp(nz(.14),700)*np.exp(-tt(.14)/.03),at('f01',2)+.16,.8); latch(at('f01',3)+.35,.7); boom(at('f01',3)+.9,.35)
opened(S_('f02')-.02,.35,1.2); boom(S_('f02')+.03,.5); [tick(t,.16,1700) for t in np.arange(at('f02',1)+.35,END-.6,1.)]; put(fx,wood(700,.08),Z('f04',0,.74),.45); put(fx,modes(520,((1,1,.1),(2.4,.4,.05)),.1,.2),Z('f04',0,.74),.2)
[hb(t,.09) for t in np.arange(at('f04',1)+.2,X('f04')-.2,.92)]; put(fx,lp(nz(.3),420)*np.hanning(int(.3*SR)),Z('g01',0,.38),.8); put(fx,wood(690,.08),Z('g01',2,.55),.32); [put(fx,wood(700,.08),t,.22) for t in(LAST['t0']+.7,LAST['t0']+1.5)]
t=LAST['t0']; creak(t+.18*D_(LAST),1.6,.12); latch(t+.86*D_(LAST),.8); put(fx,lp(nz(.25),260)*np.exp(-tt(.25)/.05),t+.86*D_(LAST),1.5)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}
cv=[(0,1.05),(S_('a03'),.85),(S_('a04'),.9),(S_('b01'),1.),(at('b01',4),1.2),(S_('c01'),.85),(at('c01',3),1.),(S_('d01'),.9),(at('d01',4),1.1),(S_('e01'),1.1),(S_('f01'),1.1),(at('f02',1),.9),(at('f03',1),.75),(S_('f04'),.55),(S_('g01'),.85),(at('g01',2),1.2),(END-1.,1.25),(END,.9)]
finish(music,.036,spec=hall_('f03 f04 g01',.055),curve=cv)
