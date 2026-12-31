"""Music and noises that any film can use. A film's sound.py: from tunekit import *; theme(MEL,CH,VO); tune/groove/tip/run_/pad/... ; lay_pads(); music=render(list(ev)); noises; finish(...)
Chords under a tune change with the tune (lay_pads). Times: S_(line) start, X(line) end, at(line,k) k-th shot, Z(line,k,q) a moment in it, Q(i) shot by number."""
import numpy as np
import soundkit; from soundkit import *
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k)); Q=lambda i,q=0.:SHOTS[i]['t0']+q*D_(SHOTS[i]); QE=lambda i:SHOTS[i]['t1']
FLU,HRN,TIMP,VIB,GLK,GTR,MBOX,PADW,TRP,TUBA,ACC,XYL,OBO,HPS,OCA,BAR,KAL,WHI,MTR=73,60,47,11,9,24,10,89,56,58,21,13,68,6,79,67,108,78,59
MEL=[];CH=[];VO_={};TUNES=[];PADS=[]
def theme(mel,ch,vo): MEL[:]=mel; CH[:]=ch; VO_.clear(); VO_.update(vo)
def tune(a,b,bpm,pr,v,acc=None,av=30,oct_=0,leg=1.08,start=0,bass=0):
    bt=60/bpm; t=a-start*bt; TUNES.append((a,b,t,bt))
    while t<b-.3:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt+.1),p+12*oct_,v+(5 if o%4==0 else 0)) for o,p,d in MEL if a-.02<=t+o*bt<b-.18]
        for c in range(4):
            r,ch=CH[c]; x=t+c*4*bt
            if acc is not None:
                for k in range(8):
                    y=x+k*bt/2
                    if a-.02<=y<b-.15: note(acc,y,bt*.5,ch[k%3] if k%2 else (ch[0]-12 if k%4==0 else ch[2]),av+(5 if k%4==0 else 0))
                    if k in(0,4) and a-.02<=y<b-.2: note(BASS if bass else acc,y,bt*1.7,r if k==0 else r+(7 if r<41 else -5),bass or av+6)
        t+=16*bt
def oom(a,b,bpm,v=1.,pr=TUBA,off=ACC,start=0):
    """oom-pah that follows the chords of the tune"""
    bt=60/bpm; t=a-start*bt; i=0
    while t+i*bt<b-.1:
        x=t+i*bt; r,ch=CH[(i//4)%4]
        if x>=a-.02: note(pr,x,bt*.6,(r-12 if r>43 else r) if i%4==0 else (r-5 if r>43 else r+7) if i%4==2 else r,60*v) if i%2==0 else [note(off,x,bt*.35,p,38*v) for p in ch]
        i+=1
def groove(a,b,bpm,v=1.):
    bt=60/bpm; t=a
    while t<b-.05: [hit(t+o*bt,p,g*v) for p,o,g in((36,0,60),(42,.5,28),(38,1,42),(42,1.5,28),(36,2,54),(36,2.5,34),(38,3,44),(42,3.5,30)) if t+o*bt<b-.05]; t+=4*bt
def tip(a,b,bpm=112,v=1.,ps=(41,48,45,48,36,43,40,43),off=(57,60)):
    bt=60/bpm
    for i,t in enumerate(np.arange(a,b-.12,bt)): note(PIZ,t,bt*.5,ps[i%len(ps)],52*v); t+bt*.5<b-.1 and [note(PIZ,t+bt*.5,bt*.3,p,32*v) for p in off]
def spy(a,b,bpm=118,v=1.,root=38):
    """a walking bass, a brush, one cheeky vibraphone"""
    bt=60/bpm; ps=(0,0,3,5,6,5,3,-2); ln=((1.5,12,.4),(2,15,.4),(2.5,18,1.2),(5.5,17,.4),(6,15,.4),(6.5,12,1.2))
    for i,t in enumerate(np.arange(a,b-.12,bt)): note(BASS,t,bt*.8,root+ps[i%8],66*v); hit(t,42,24*v); t+bt*.66<b and hit(t+bt*.66,42,16*v); i%2 and hit(t,37,30*v)
    for t in np.arange(a,b,8*bt): [note(VIB,t+o*bt,d*bt,root+24+p,44*v) for o,p,d in ln if t+o*bt<b-.3]
def run_(a,b,bpm=152,v=1.,ps=(38,38,41,38,45,43,41,36)):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): note(PIZ,t,bt*.8,ps[i%8]+12*((i//8)%2),(58 if i%2==0 else 42)*v); i%4==0 and hit(t,36,44*v)
def ost(a,b,bpm=150,v=1.,ps=(50,50,53,50,56,55,53,50),pr=STR):
    """strings that push: for danger and speed"""
    bt=60/bpm*.5; [note(pr,t,bt*.7,ps[i%len(ps)]+(12 if i%16>=8 else 0)*0,(64 if i%4==0 else 46)*v) for i,t in enumerate(np.arange(a,b-.05,bt))]
def drums(a,b,bpm=138,v0=40,v1=84):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): f=(t-a)/(b-a); hit(t,(41,43,45)[i%3],(v0+(v1-v0)*f)*(1. if i%4==0 else .7)); i%4==0 and note(TIMP,t,.5,41,v0+(v1-v0)*f)
def roll(a,b,v0=20,v1=90,p=38): [hit(t,p,v0+(v1-v0)*((t-a)/(b-a))**1.4) for t in np.arange(a,b,.052)]
pad=lambda a,b,ps,v=26,pr=STR: PADS.append((a,b,ps,v,pr))
def lay_pads():
    for a,b,ps,v,pr in PADS:
        ts=[x for x in TUNES if min(b,x[1])-max(a,x[0])>.6]
        if not ts: drone(a,b,ps,v,pr); continue
        cut=sorted({a,b}|{q for x in ts for q in [max(a,x[0]),min(b,x[1])]+[x[2]+k*4*x[3] for k in range(400) if max(a,x[0])<x[2]+k*4*x[3]<min(b,x[1])]})
        for p,q in zip(cut,cut[1:]):
            if q-p<.12: continue
            m=(p+q)/2; x=[x for x in ts if x[0]<=m<x[1]]
            if x: x=x[-1]; drone(p,q+.12,VO_[int((m-x[2])/(4*x[3]))%4][:max(3,len(ps))],v*.75,pr)
            else: drone(p,q,ps,v,pr)
gliss=lambda t,ps,v=38,d=.06,pr=HARP: [note(pr,t+d*i,2.,p,v+i) for i,p in enumerate(ps)]
drops=lambda t,ps,gap=.9,v=36,pr=PNO,d=3.: [note(pr,t+gap*i,d,p,v) for i,p in enumerate(ps)]
stab=lambda t,ps,v=70,d=.35: (chord(BRASS,t,d,ps,v),hit(t,49,v*.7),hit(t,36,v))
tada=lambda t,ps=(53,57,60,65),v=74: (chord(BRASS,t,.16,ps,v),chord(BRASS,t+.2,.9,[p for p in ps]+[ps[0]+24],v+6),hit(t,38,50),hit(t+.2,49,60),hit(t+.2,36,70))
wah=lambda t,v=62,ps=(58,57,56,55),d=.34: [note(MTR,t+i*d,d*.95 if i<len(ps)-1 else 1.1,p,v) for i,p in enumerate(ps)]      # the sad trombone
# ================================================================ noises
people_noises(); R=rng
def saw(f): ph=np.cumsum(f)/SR; return 2*(ph%1)-1
def cont(a,b,x,g,fade=.18,p=0.): u=np.arange(len(x))/SR; d=len(x)/SR; put(fx,x*np.minimum(1,np.minimum(u/fade,(d-u)/fade)),a,g,p)
sine=lambda f:np.sin(2*np.pi*np.cumsum(f)/SR)
def squeak(t,g=.14,f=900): u=tt(.16); put(fx,sine(f*(1+.6*np.sin(np.pi*u/.16)))*np.sin(np.pi*u/.16),t,g)
def cheer(a,b,g=.3): d=b-a; u=tt(d); x=sum(bp(nz(d),f,f*1.5)[:len(u)]*(.55+.45*np.sin(2*np.pi*r*u+f)) for f,r in((420,3.1),(700,4.3),(1100,5.2),(1700,2.7))); cont(a,b,x,g*.5,.12)
def gasp(t,g=.2): u=tt(.42); put(fx,sum(bp(nz(.42),f,f*1.6)[:len(u)] for f in(600,1300,2400))*np.sin(np.pi*(u/.42)**.7),t,g)
def horn(t,d=.9,g=.22,fs=(311,370,466)): u=tt(d); put(fx,sum(np.sin(2*np.pi*f*u)+.45*np.sin(2*np.pi*2*f*u)+.25*np.sin(2*np.pi*3*f*u) for f in fs)*np.minimum(1,np.minimum(u*18,(d-u)*9)),t,g*.35)
def crackle(a,b,g=.3): cont(a,b,lp(nz(b-a),420)*1.2+bp(nz(b-a),900,3000)*.12,g*.7,.15); [put(fx,bp(nz(.02),1400,7000)*np.exp(-tt(.02)/.004),t,g*R.uniform(.3,1.4),R.uniform(-.5,.5)) for t in np.sort(R.uniform(a,b,int((b-a)*13)))]
def drip(t,g=.3): put(fx,sine(700+900*tt(.09)/.09)*np.hanning(int(.09*SR)),t,g)
def bubble(t,g=.16): d=R.uniform(.05,.11); u=tt(d); put(fx,sine(R.uniform(260,520)*(1+1.3*u/d))*np.hanning(len(u)),t,g,R.uniform(-.6,.6))
def bubbles(a,b,n=14,g=.14): [bubble(t,g) for t in R.uniform(a,b,int(n))]
def slurp(t,g=.2): d=.42; u=tt(d); put(fx,bp(nz(d),900,3600)*(.5+.5*np.sin(2*np.pi*34*u))*np.sin(np.pi*u/d),t,g)
def bell_(t,g=.4,f=1046): put(fx,modes(f,((1,.8,1.),(2.,.5,.6),(2.7,.3,.4),(4.1,.15,.15)),1.2,.08),t,g*.4)
def pof(t,g=.35,p=0.): put(fx,lp(nz(.14),700)*np.exp(-tt(.14)/.03),t,g,p)
def pop(t,g=.35,f=420): u=tt(.10); put(fx,sine(f*(1+2.2*u/.10))*np.exp(-u/.03),t,g)
def knock(t,g=.8,n=2,d=.24): [put(fx,lp(nz(.12),420,3)*np.exp(-tt(.12)/.022)*2.2+modes(170,((1,1,.06),(2.1,.5,.04)),.12)*.5,t+i*d,g) for i in range(n)]
def switch(t,g=.8): put(fx,bp(nz(.03),900,7000)*np.exp(-tt(.03)/.005),t,g); put(fx,modes(210,((1,1,.05),),.1),t,g*.5)
def lamps(t,g=.6): switch(t,g); put(fx,sine(420*np.exp(-tt(.5)/.16)+50)*np.exp(-tt(.5)/.15),t+.01,g*.18)
def windy(a,b,g=.06,lo=200,hi=620): cont(a,b,bp(nz(b-a),lo,hi)*(.6+.4*np.sin(tt(b-a)*1.3)),g,.4)
def engine(a,b,g=.4,f=46): d=b-a; u=tt(d); cont(a,b,lp(saw(f+6*np.sin(u*1.7)),260)*1.1+lp(nz(d),180)*1.4,g*.5,.25)
def skid(t,d=.7,g=.2): u=tt(d); put(fx,bp(saw(620+120*np.sin(u*50)+rng.normal(0,30)),500,3200)*np.sin(np.pi*u/d)**.6*.6+bp(nz(d),900,3600)*np.sin(np.pi*u/d)*.4,t,g)
def crash(t,g=.6): boom(t,g*.6,.8); put(fx,bp(nz(.7),300,6000)*np.exp(-tt(.7)/.14),t,g*.7); [glass(t+R.uniform(0,.5),g*.10,R.uniform(-.6,.6)) for _ in range(9)]; [put(fx,wood(R.uniform(160,420),.14),t+R.uniform(0,.55),g*.35,R.uniform(-.5,.5)) for _ in range(7)]
def splashy(t,g=.5): put(fx,bp(nz(1.),400,5200)*np.exp(-tt(1.)/.25)*np.minimum(1,tt(1.)*40),t,g); put(fx,lp(nz(.5),260)*np.exp(-tt(.5)/.1)*3,t,g); [drip(t+.35+R.uniform(0,.8),g*.25) for _ in range(6)]
def thunder(t,g=.8): put(fx,bp(nz(.5),500,7000)*np.exp(-tt(.5)/.06),t,g*.6); u=tt(2.8); put(fx,lp(nz(2.8),150,3)*(np.exp(-u/.9)*(.7+.3*np.sin(u*9)))*4,t+.03,g)
def rainy(a,b,g=.05): cont(a,b,bp(nz(b-a),1200,7000)*.5+bp(nz(b-a),350,1200)*.5,g,.25); [drip(t,g*1.2) for t in R.uniform(a,b,int((b-a)*4))]
def twinkle(t,g=.05,n=6,d=.09): [put(fx,modes(1800+420*i,((1,1,.4),(2.2,.3,.15)),.5),t+d*i,g,R.uniform(-.5,.5)) for i in range(n)]
def whistle_down(t,d=1.,g=.12,f0=1900,f1=420): u=tt(d); put(fx,sine(f0+(f1-f0)*(u/d)**1.3)*np.minimum(1,np.minimum(u*12,(d-u)*14)),t,g)
whistle_up=lambda t,d=.6,g=.12: whistle_down(t,d,g,420,1900)
def boing(t,g=.25,f=150): u=tt(.55); put(fx,sine(f*(1+.55*np.exp(-u/.12)*np.sin(2*np.pi*13*u))+60*u)*np.exp(-u/.17),t,g); put(fx,modes(f*3.1,((1,1,.12),),.3),t,g*.3)
def crow_(t,g=.2):
    for o,d,f0,f1 in((0,.16,520,820),(.20,.14,760,900),(.38,.62,820,560)): u=tt(d); F=f0+(f1-f0)*(u/d)+60*np.sin(2*np.pi*13*u); x=saw(F); put(fx,(bp(x,700,3400)+.4*lp(x,900))*np.sin(np.pi*u/d)**.5,t+o,g)
def quack(t,g=.22): u=tt(.17); put(fx,bp(saw(330*(1+.12*np.sin(np.pi*u/.17))),700,2600)*np.sin(np.pi*u/.17)**.5,t,g)
def coo(t,g=.2):
    for o,d in((0,.18),(.24,.42)): u=tt(d); put(fx,(sine(330+60*np.sin(np.pi*u/d)+10*np.sin(2*np.pi*24*u)))*np.sin(np.pi*u/d)*(.7+.3*np.sin(2*np.pi*24*u)),t+o,g)
def birdsong(a,b,n=6,g=.05): [put(fx,sine(R.uniform(2600,3600)*(1+.25*np.sin(np.pi*tt(.12)/.12)))*np.hanning(int(.12*SR)),t,g,R.uniform(-.7,.7)) for t in np.sort(R.uniform(a,b,int(n)))]
def cricket(a,b,g=.02): [put(fx,np.sin(2*np.pi*4300*tt(.05))*np.hanning(int(.05*SR)),t+o,g,.4) for t in np.arange(a,b,.62) for o in(0,.07,.14)]
def phone(t,n=3,g=.12): [put(fx,(np.sin(2*np.pi*(880 if int(k)%2 else 1100)*tt(.07)))*np.hanning(int(.07*SR)),t+k*.08+(k//6)*.3,g) for k in range(n*6)]
def shutter(t,g=.3): put(fx,bp(nz(.03),1500,8000)*np.exp(-tt(.03)/.006),t,g); put(fx,bp(nz(.03),1200,6000)*np.exp(-tt(.03)/.006),t+.07,g*.8)
# ---- a dragon: size s from 1 (as big as a cat) to 8 (as big as a house)
def drgvoice(t,d,f0,f1,g,rough=.5,p=0.):
    u=tt(d); F=(f0+(f1-f0)*np.sin(np.pi*(u/d)**.8))*(1+.03*np.sin(2*np.pi*(11+3*rough)*u)); x=saw(F)*.6+saw(F*1.007)*.4; y=lp(x,F.max()*5)+rough*bp(nz(d),F.max()*2,F.max()*9)[:len(u)]*(.5+.5*np.sin(2*np.pi*31*u)); put(fx,y*np.sin(np.pi*np.minimum(1,u/d))**.6,t,g,p)
chirp_=lambda t,g=.2,s=1.,up=1.6: drgvoice(t,.26,520/s,520*up/s,g*.6,.15)       # a small question
def purr(a,b,g=.2,s=1.): u=tt(b-a); r=22/max(1,s**.35); cont(a,b,lp(nz(b-a),700/s**.5)[:len(u)]*(.5+.5*np.sin(2*np.pi*r*u))**3*(.65+.35*np.sin(2*np.pi*.45*u))*3+.5*sine(np.full(len(u),70/s**.3))*(.5+.5*np.sin(2*np.pi*r*u))**3,g,.25)
def roar(t,d=1.6,g=.8,s=4.): drgvoice(t,d,150/s**.4,300/s**.4,g*.7,.9); drgvoice(t+.02,d,75/s**.4,150/s**.4,g*.6,.6); put(fx,lp(nz(d),160,3)*np.sin(np.pi*tt(d)/d)*4,t,g*.7)
def fire_(t,d=.9,g=.6): u=tt(d); put(fx,(lp(nz(d),900)*1.2+bp(nz(d),600,4200)*.4)*np.minimum(1,u*14)*np.exp(-np.maximum(0,u-d*.45)/(d*.22)),t,g); put(fx,lp(nz(d),130,3)*np.exp(-u/.25)*3,t,g*.8)
def sneeze(t,g=.6,s=1.): drgvoice(t-.62,.5,420/s**.5,700/s**.5,g*.22,.2); fire_(t,.6+.12*s,g); put(fx,bp(nz(.16),900/s**.3,5200)*np.exp(-tt(.16)/.04),t,g*.8)
def flapw(t,g=.4,s=4.): d=.22+.05*s; put(fx,lp(nz(d),520/s**.3)*np.sin(np.pi*tt(d)/d)**1.5*2,t,g); put(fx,bp(nz(d),300,1600)*np.sin(np.pi*tt(d)/d)**2,t,g*.25)
def flaps(a,b,rps=1.1,g=.3,s=4.): [flapw(t,g*R.uniform(.8,1.1),s) for t in np.arange(a+.1,b-.1,1/rps)]
def stomp(t,g=.8): put(fx,lp(nz(.5),90,3)*np.exp(-tt(.5)/.10)*6,t,g); put(fx,lp(nz(.2),420)*np.exp(-tt(.2)/.03),t,g*.6); [glass(t+.05+R.uniform(0,.3),g*.03,R.uniform(-.7,.7)) for _ in range(4)]
def chomp(t,g=.5): put(fx,bp(nz(.10),300,3400)*np.exp(-tt(.10)/.02),t,g); [put(fx,bp(nz(.05),700,4600)*np.exp(-tt(.05)/.012),t+.08+.05*i,g*R.uniform(.3,.8)) for i in range(5)]
def burp(t,g=.3,f=80): d=.75; u=tt(d); x=saw(f*(1+.25*np.sin(np.pi*u/d))*(1+.12*np.sin(2*np.pi*19*u))); put(fx,(lp(x,620)+.4*bp(x,500,1200))*np.sin(np.pi*u/d)**.5,t,g)
def snore(a,b,g=.12,s=1.,per=2.2):
    for t in np.arange(a,b-.6,per): d=.95; u=tt(d); put(fx,lp(nz(d),700/s**.4)[:len(u)]*(.4+.6*(.5+.5*np.sin(2*np.pi*27/s**.3*u)))*np.sin(np.pi*u/d)*2,t,g); d=.8; u=tt(d); put(fx,bp(nz(d),300,1100)*np.sin(np.pi*u/d)*.7,t+1.1,g*.6)
def toastpop(t,g=.5): put(fx,modes(820,((1,1,.10),(2.4,.5,.06)),.2,.4),t,g*.6); boing(t,g*.3,260); bell_(t+.02,g*.25,1568)
def stampy(t,g=1.): put(fx,lp(nz(.16),300,3)*np.exp(-tt(.16)/.03)*4,t,g); put(fx,wood(150,.12),t,g*.7)
nn=lambda lo,hi: bp(nz(NN/SR+.01)[:NN],lo,hi)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}
def ambience(out=('elm',),inn=('home','den','dend')):
    """the quiet air of the places"""
    air(low,mask(lambda s:s['set'] in out and s['mood'] in('day','gold'),.0),.020); air(lp(nz(NN/SR+.01)[:NN],160),mask(lambda s:s['set'] in inn,.0),.011); air(nn(3600,5600)*(.5+.5*np.sin(2*np.pi*.31*np.arange(NN)/SR))**4,mask(lambda s:s['set'] in out and s['mood'] in('night','lit'),.0),.004)
__all__=[k for k in globals() if not k.startswith('__')]
