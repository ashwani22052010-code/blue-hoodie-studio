"""Music and noises of 'dark'. One tune, the lamp's: a music box has it when the sister says good night to the sun; one finger of a piano has it in the dark; it runs when the lost ones come; the whole orchestra has it when it gets light.
The bicycle has one noise, whirr, and it is heard whenever somebody pedals. When it stops there is nothing."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k))
FLU,HRN,TIMP,VIB,GLK,GTR,MBOX,PADW,TRP,TUBA,ACC=73,60,47,11,9,24,10,89,56,58,21
MEL=((0,76,1.5),(1.5,74,.5),(2,72,1),(3,69,1),(4,72,1),(5,77,1.5),(6.5,76,.5),(7,72,1),(8,76,1),(9,79,1.5),(10.5,77,.5),(11,76,1),(12,74,2),(14,71,1),(15,74,1))
CH=((45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))); VO_={0:[45,52,57,60,64],1:[41,53,57,60,65],2:[48,55,60,64,67],3:[43,55,59,62,67]}; TUNES=[]; PADS=[]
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
def groove(a,b,bpm,v=1.):
    bt=60/bpm; t=a
    while t<b-.05: [hit(t+o*bt,p,g*v) for p,o,g in((36,0,60),(42,.5,28),(38,1,42),(42,1.5,28),(36,2,54),(36,2.5,34),(38,3,44),(42,3.5,30)) if t+o*bt<b-.05]; t+=4*bt
def tip(a,b,bpm=112,v=1.,ps=(43,50,47,50,40,47,43,45),off=(59,62)):
    bt=60/bpm
    for i,t in enumerate(np.arange(a,b-.12,bt)): note(PIZ,t,bt*.5,ps[i%len(ps)],52*v); t+bt*.5<b-.1 and [note(PIZ,t+bt*.5,bt*.3,p,32*v) for p in off]
def run_(a,b,bpm=152,v=1.,ps=(40,40,43,40,47,45,43,38)):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): note(PIZ,t,bt*.8,ps[i%8]+12*((i//8)%2),(58 if i%2==0 else 42)*v); i%4==0 and hit(t,36,44*v)
def drums(a,b,bpm=138,v0=40,v1=84):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): f=(t-a)/(b-a); hit(t,(41,43,45)[i%3],(v0+(v1-v0)*f)*(1. if i%4==0 else .7)); i%4==0 and note(TIMP,t,.5,40,v0+(v1-v0)*f)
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
UP=(57,60,64,69,72,76,81,84); A__,F__,C_1,G__=VO_[0],VO_[1],VO_[2],VO_[3]; E__=F__; C__=[36,52,55,60,67]; COLD=[45,52,57,64]; FEAR=[45,46,52]
wait1=lambda a,b,gap=1.9,v=34: [note(PNO,t,3.,(69,72,76,72)[i%4],v) for i,t in enumerate(np.arange(a,b-.6,gap))]
lift=lambda t,v=46:(gliss(t,UP,v,.045),note(GLK,t+.36,1.6,88,v))
# ---- a: an alarm, then nothing that fits
pad(at('a01',1),X('a01'),COLD,18,TREM); note(PNO,at('a01',3)+.1,4.,45,56); note(PNO,at('a01',3)+.9,3.,46,40); [note(PNO,at('a02',k)+.05,3.2,p,50+4*k) for k,p in((0,45),(1,44),(2,40))]; pad(S_('a02'),X('a02'),FEAR,22,TREM); drums(S_('a03'),at('a03',2),126,34,70); run_(S_('a03'),at('a03',2),138,.8,(45,45,48,45,52,50,48,43)); note(TIMP,at('a03',2)+.05,2.,33,80); note(CELLO,at('a03',2)+.1,3.,45,50)
pad(S_('a04'),X('a04'),[45,52,57],24,TREM); drops(at('a04',1)+.2,(76,74,72),.8,46,PNO); note(CELLO,at('a04',2)+.1,3.,45,46); drums(at('a04',2),X('a04')-.3,100,26,60)
# ---- b: yesterday
tune(S_('b01')+.1,at('b01',2),104,CLAR,48,PIZ,38,bass=46); tip(at('b01',2),X('b01'),92,.8,(45,52,48,52,41,48,45,43),(60,64)); note(BSN,at('b01',2)+.5,.8,41,50); tip(S_('b02'),at('b02',3),126,.95,(45,52,48,52,41,48,45,43),(60,64)); tune(at('b02',3)+.05,X('b02')+.1,84,MBOX,54,HARP,28); pad(at('b02',3),X('b02'),F__,24)
tip(S_('b03'),X('b03'),108,.9,(45,52,48,52,41,48,45,43),(60,64)); [note(CEL,at('b03',k)+.05,1.2,p,48) for k,p in((1,81),(2,76),(3,79),(4,84))]; tune(S_('b04'),at('b04',1),132,CLAR,48,PIZ,40,bass=48); drops(at('b04',1)+.2,(76,74,72),.55,40,PNO); pad(at('b04',1),X('b04'),F__,18)
# ---- c
tune(S_('c01'),X('c01'),168,TRP,58,STR,46,bass=60); groove(S_('c01'),X('c01'),168,1.1); pad(S_('c02'),at('c02',1),C_1,20,CHO); drops(S_('c02')+.2,(88,84,81),.6,38,CEL); run_(at('c02',1),at('c02',2),168,1.,(45,46,45,51,45,46,52,51)); tip(at('c02',2),X('c02'),96,.9,(45,52,48,52,41,48,45,43),(60,64)); note(TUBA,Z('c02',2,.62),.9,33,58)
pad(S_('c03'),X('c03'),A__,22); drops(S_('c03')+.4,(76,72,69),1.2,40,CEL); note(CELLO,at('c03',1)+.1,3.,45,42); pad(S_('c04'),X('c04'),[45,52,59],20,PADW); drops(at('c04',1)+.1,(81,83,84,88),.5,40,CEL,2.); note(TIMP,at('c04',2)+.05,2.4,33,76); note(PNO,at('c04',2)+.05,4.,33,60); tune(at('c04',3),at('c04',4)+.4,138,MBOX,44,None); note(CELLO,at('c04',4)+.5,2.,44,46)
drops(S_('c05')+.1,(88,84,88,91),.35,38,GLK,1.4); note(BSN,at('c05',1)+.4,.6,41,54); pad(S_('c05'),X('c05'),C_1,18,PADW); tip(S_('c06'),X('c06'),116,1.,(45,52,48,52,41,48,45,43),(60,64)); pad(S_('c06'),X('c06'),A__,20,TREM); pad(S_('c07'),X('c07'),COLD,26,TREM); note(CELLO,S_('c07')+.2,3.4,45,46); [(note(PNO,at('c07',k)+.02,2.4,p,58+3*k),note(TIMP,at('c07',k)+.02,1.6,p-12,60)) for k,p in((2,52),(3,48),(4,45))]; tune(at('c08',1),X('c08')+.3,56,PNO,42,None)
# ---- d
pad(S_('d01'),X('d02'),COLD,18,TREM); wait1(S_('d01')+.4,X('d01'),1.3,36); tip(S_('d02'),at('d02',1),84,.6,(45,44,45,46),(57,)); note(CELLO,at('d02',2)+.1,2.,45,40)
tune(S_('d03')+.2,X('d03')+.1,92,PNO,46,HARP,28,bass=36); pad(S_('d03'),X('d03'),F__,22); note(CELLO,S_('d04')+.3,3.,57,42); drops(at('d04',1)+.3,(72,69),1.1,42); pad(S_('d04'),X('d05'),A__,18); drops(at('d05',1)+.2,(76,75),.9,42,CEL)
# ---- e
pad(S_('e01'),X('e01'),A__,26); tune(S_('e01')+.2,X('e01'),66,STR,44,None); note(CELLO,at('e01',5)+.2,3.,45,46); pad(S_('e02'),X('e02'),[45,46,52],26,TREM); drums(S_('e02'),X('e02'),96,20,44); wait1(S_('e02')+.3,X('e02'),1.6,38)
pad(S_('e03'),X('e03'),COLD,22,TREM); run_(at('e03',1),X('e03'),132,.8,(45,45,48,45,52,50,48,43)); lift(at('e03',1),40); drums(S_('e04'),X('e04'),132,50,86); stab(at('e04',0)+.05,[45,51,57,60],66,.4); stab(at('e04',1)+.05,[45,46,52,58],78,.5); note(PNO,S_('e05')+.2,4.,45,46); drops(at('e05',1)+.3,(64,63),.9,40)
pad(S_('e06'),X('e06'),FEAR,20,TREM); note(TIMP,at('e06',2)+.05,2.4,33,74); note(CELLO,at('e06',3)+.1,3.,52,46); drops(at('e06',4)+.2,(76,75,72),.8,40,CEL); tune(S_('e07')+.2,X('e07')+.2,58,PNO,42,None); pad(S_('e07'),X('e07'),F__,18)
pad(S_('e08'),at('e08',3),[45,52,57],22,TREM); [note(PNO,at('e08',k)+.1,3.4,p,48+4*k) for k,p in((0,45),(1,53),(2,52),(3,45))]; [hb(t,.34) for t in np.arange(at('e08',3)+.1,X('e08')-.1,.86)]
# ---- f
t=S_('f01'); drums(t,X('f01')+.2,150,60,96); run_(t,at('f02',1),150,1.1,(45,45,48,45,52,50,48,43)); tune(at('f02',1),at('f02',4),126,HRN,58,STR,46,bass=58); groove(at('f02',1),at('f02',4),126,.7); pad(at('f02',1),at('f02',4),A__,28); lift(at('f02',3),46); tune(at('f02',4)+.1,X('f02')+.1,84,MBOX,52,HARP,28); pad(at('f02',4),X('f02'),F__,24)
[tick(t,.4,1500) for t in np.arange(S_('f03')+.1,at('f03',3),.5)]; pad(S_('f03'),X('f03'),COLD,18,STR); [note(PNO,at('f03',k)+.05,3.,p,44) for k,p in((0,57),(1,56),(2,52),(4,48),(5,45))]      # f04: nothing but a knock
t=S_('f05'); pad(t,X('f05'),F__,28); tune(t+.4,at('f05',2),92,PNO,48,HARP,30); tune(at('f05',2),X('f05')+.1,92,STR,56,HARP,36,bass=46); gliss(at('f05',2),UP,42,.06)
t=S_('f06'); tune(t,X('f07'),152,TRP,60,STR,48,bass=62); tune(t,X('f07'),152,CLAR,52,PIZ,36); groove(t,X('f07'),152,1.); pad(t,X('f07'),A__,32); tune(at('f07',1),X('f07')+.2,152,HRN,64,oct_=0); drums(S_('f07'),at('f07',1),152,50,96); stab(at('f07',1)+.03,[41,53,57,60,65],82,.8); pad(at('f07',1),X('f07'),[65,69,72,77],28,CHO)
t=S_('f08'); chord(STR,t+.1,X('f08')-t,C_1,48); chord(CHO,t+.1,X('f08')-t,[60,64,67,72],34); tune(at('f08',1),X('f08')+.4,60,PNO,46,None); note(HRN,t+.5,3.,72,46)
# ---- g
tune(S_('g01')+.3,X('g01'),58,PNO,38,None); pad(S_('g02'),X('g02'),F__,18); drops(S_('g02')+.6,(76,74,72,69),1.2,40); note(CELLO,at('g02',2)+.2,2.6,57,44); tune(S_('g03')+.3,X('g03')+.1,66,MBOX,48,HARP,22); pad(S_('g03'),X('g03'),A__,22); note(CELLO,at('g03',1)+.2,3.,60,48)
pad(S_('g04'),at('g04',2),FEAR,26,TREM); stab(at('g04',1)+.05,[45,51,57],54,.5); pad(at('g04',2),X('g04'),A__,26); tune(at('g04',2)+.1,X('g04')+.1,60,CELLO,48,None,oct_=-1); tune(at('g04',3)+.1,X('g04')+.2,60,MBOX,44,None)
tune(S_('g05')+.3,X('g05')+.2,63,STR,46,HARP,28,bass=38); pad(S_('g05'),X('g05')+.2,F__,30); drops(at('g05',3)+.1,(88,84,81,84),.5,34,CEL,2.); drops(S_('g06')+.3,(76,72),1.5,38); note(CELLO,at('g06',2)+.1,3.6,57,48); chord(CHO,at('g06',2)+.1,X('g06')-at('g06',2),[57,64,69,72],36); chord(STR,at('g06',2)+.1,X('g06')-at('g06',2),A__,42)
t=at('g07',1); tune(t+.05,X('g07')+.3,66,STR,58,HARP,36,bass=46); tune(t+.05,X('g07')+.3,66,HRN,48); pad(t,X('g07')+.3,F__,40)
# ---- h
[tick(t,.34,1400) for t in np.arange(S_('h01')+.2,X('h01')-.4,.5)]; pad(S_('h01'),X('h01'),COLD,20,STR); note(CELLO,S_('h01')+.2,3.4,45,42); drops(at('h01',3)+.2,(72,71,69),.9,38); pad(at('h02',0),X('h02'),A__,20,TREM); gliss(at('h02',1),UP,40,.08); note(HRN,at('h02',1)+.3,2.6,64,44)
t=S_('h03'); tune(t+.1,X('h03')+.1,80,STR,54,HARP,38,bass=46); pad(t,X('h03')+.2,F__,36); drums(t,X('h03')-.4,80,18,58); pad(t,X('h03'),[65,69,72],22,CHO); [hb(q,.34) for q in np.arange(S_('h04')+.1,X('h04'),.8)]; note(TREM,S_('h04'),X('h05')-S_('h04')-.6,57,40); drums(at('h05',0),X('h05')-.1,96,30,96); gliss(X('h05')-.75,UP+(88,93),54,.07)
t=S_('h06'); tune(t+.02,X('h06')+.5,76,STR,72,HARP,44,bass=62); tune(t+.02,X('h06')+.5,76,HRN,66); tune(t+.02,X('h06')+.5,76,FLU,56,oct_=1); pad(t,X('h06')+.5,C_1,54); pad(t,X('h06')+.5,[60,64,67,72,76],40,CHO); note(TIMP,t+.02,2.4,45,82); hit(t,49,70); note(GLK,at('h06',2)+.2,2.,96,40); note(GLK,at('h06',2)+.5,2.,91,36)
tip(S_('h07'),at('h07',1),120,.95,(45,52,48,52,41,48,45,43),(60,64)); tune(at('h07',1)+.1,X('h07')+.1,84,MBOX,54,HARP,26); pad(at('h07',1),X('h07'),F__,22); tune(S_('h08')+.1,X('h08')+.2,76,PNO,50,HARP,32,bass=40); pad(S_('h08'),X('h08')+.2,F__,30); note(CELLO,at('h08',1)+.2,3.4,64,46); note(HRN,at('h08',2)+.2,2.6,72,42)
tune(S_('h09')+.1,X('h09'),104,CLAR,48,PIZ,38,bass=46); drops(at('h09',2)+.2,(84,88),.6,40,CEL); tip(S_('h10'),END-1.3,92,.9,(45,52,48,52,41,48,45,43),(60,64)); chord(PIZ,END-1.0,.4,[45,57,60,64,69],66); chord(BRASS,END-1.0,.5,[45,57,60,64,69],58)
lay_pads(); music=render(list(ev))
# ================================================================ noises
def saw(f): ph=np.cumsum(f)/SR; return 2*(ph%1)-1
def cont(a,b,x,g,fade=.18): u=np.arange(len(x))/SR; d=len(x)/SR; put(fx,x*np.minimum(1,np.minimum(u/fade,(d-u)/fade)),a,g)
def blink(t,g=1.):
    """air drawn in, a click, the ring of a glass"""
    d=.34; u=tt(d); put(fx,bp(nz(d),500,6500)*(u/d)**3,t-d,.62*g); put(fx,np.sin(2*np.pi*np.cumsum(240+900*(u/d)**3)/SR)*(u/d)**2.6,t-d,.13*g); put(fx,bp(nz(.05),1200,9000)*np.exp(-tt(.05)/.008),t,.8*g); put(fx,lp(nz(.2),160,3)*np.exp(-tt(.2)/.05),t,3.2*g); put(fx,modes(1568,((1,1,.4),(2.01,.5,.3),(2.76,.35,.22),(5.4,.12,.1)),1.1),t+.01,.11*g); whoosh(t,.55,.32*g,300,4200,0,.12)
def camel(t,g=.3): d=1.1; u=tt(d); x=saw(74*(1+.22*np.sin(np.pi*u/d))*(1+.05*np.sin(2*np.pi*21*u))); put(fx,(lp(x,500)+.4*bp(x,700,1400))*np.sin(np.pi*u/d)**.6,t,g)
def whale(t,d=3.,g=.3,f=190,up=1.5): u=tt(d); F=f*(1+(up-1)*np.sin(np.pi*u/d*.9)**2)*(1+.008*np.sin(2*np.pi*5*u)); x=np.sin(2*np.pi*np.cumsum(F)/SR)+.35*np.sin(2*np.pi*np.cumsum(F*2.01)/SR)+.15*np.sin(2*np.pi*np.cumsum(F*3.02)/SR); y=x*np.sin(np.pi*u/d)**.7; put(fx,y,t,g*.5); put(fx,y,t+.38,g*.18,-.5); put(fx,y,t+.77,g*.10,.5)
def squeak(t,g=.14,f=900): u=tt(.16); put(fx,np.sin(2*np.pi*np.cumsum(f*(1+.6*np.sin(np.pi*u/.16)))/SR)*np.sin(np.pi*u/.16),t,g)
def cheer(a,b,g=.3): d=b-a; u=tt(d); x=sum(bp(nz(d),f,f*1.5)[:len(u)]*(.55+.45*np.sin(2*np.pi*r*u+f)) for f,r in((420,3.1),(700,4.3),(1100,5.2),(1700,2.7))); cont(a,b,x,g*.5,.12)
def trainrun(a,b,g=.5):
    d=b-a; cont(a,b,lp(nz(d),190,3)*3.2+bp(nz(d),400,1500)*.35,g*.5,.12)
    for t in np.arange(a,b-.05,.32): [put(fx,lp(nz(.07),420)*np.exp(-tt(.07)/.015)+.25*modes(1900,((1,1,.1),),.07),t+o,g*.9) for o in(0,.09)]
def horn(t,d=.9,g=.22): u=tt(d); put(fx,sum(np.sin(2*np.pi*f*u)+.45*np.sin(2*np.pi*2*f*u)+.25*np.sin(2*np.pi*3*f*u) for f in(311,370,466))*np.minimum(1,np.minimum(u*18,(d-u)*9)),t,g*.35)
def crackle(a,b,g=.3): cont(a,b,lp(nz(b-a),420)*1.2+bp(nz(b-a),900,3000)*.12,g*.7,.15); [put(fx,bp(nz(.02),1400,7000)*np.exp(-tt(.02)/.004),t,g*R.uniform(.3,1.4),R.uniform(-.5,.5)) for t in np.sort(R.uniform(a,b,int((b-a)*13)))]
def drip(t,g=.3): put(fx,np.sin(2*np.pi*np.cumsum(700+900*tt(.09)/.09)/SR)*np.hanning(int(.09*SR)),t,g)
def bubble(t,g=.16): d=R.uniform(.05,.11); u=tt(d); put(fx,np.sin(2*np.pi*np.cumsum(R.uniform(260,520)*(1+1.3*u/d))/SR)*np.hanning(len(u)),t,g,R.uniform(-.6,.6))
def flutter(a,b,g=.10):
    for t in np.arange(a,b,.034): put(fx,bp(nz(.02),700,2600)*np.hanning(int(.02*SR)),t,g*(.5+.5*np.sin(t*7)**2))
def slurp(t,g=.2): d=.42; u=tt(d); put(fx,bp(nz(d),900,3600)*(.5+.5*np.sin(2*np.pi*34*u))*np.sin(np.pi*u/d),t,g)
def bell_(t,g=.4): put(fx,modes(1046,((1,.8,1.),(2.,.5,.6),(2.7,.3,.4),(4.1,.15,.15)),1.2,.08),t,g*.4)
def pof(t,g=.35,p=0.): put(fx,lp(nz(.14),700)*np.exp(-tt(.14)/.03),t,g,p)
people_noises(); R=rng
def whirr(a,b,g=.2,rps=1.1,v0=None):
    """chain, dynamo and an old floor: goes up and down with every push of a foot"""
    d=b-a; u=tt(d); r=np.full(len(u),float(rps)) if v0 is None else v0+(rps-v0)*np.minimum(1,u/d); ph=np.cumsum(r)/SR; w=.55+.45*np.sin(4*np.pi*ph); x=bp(nz(d),700,2600)[:len(u)]*w*.55+lp(saw(118*(r/1.1)*(1+.05*w)),900)*.10*w+np.sin(2*np.pi*np.cumsum(560*(r/1.1)*(1+.10*w))/SR)*.05*w; cont(a,b,x,g,.06)
    for t in np.arange(a+.1,b-.03,.5/rps): put(fx,modes(R.uniform(330,390),((1,1,.05),(2.7,.4,.03)),.09),t,.16*g*3)
def knock(t,g=.8,n=2,d=.24): [(put(fx,lp(nz(.12),420,3)*np.exp(-tt(.12)/.022)*2.2+modes(170,((1,1,.06),(2.1,.5,.04)),.12)*.5,t+i*d,g),) for i in range(n)]
def switch(t,g=.8): put(fx,bp(nz(.03),900,7000)*np.exp(-tt(.03)/.005),t,g); put(fx,modes(210,((1,1,.05),),.1),t,g*.5); put(fx,np.sin(2*np.pi*np.cumsum(420*np.exp(-tt(.5)/.16)+50)/SR)*np.exp(-tt(.5)/.15),t+.01,g*.18)
def alarm(a,b,g=.2): [put(fx,modes(2350 if i%2 else 2100,((1,1,.06),(2.4,.4,.03)),.09),t,g,.2) for i,t in enumerate(np.arange(a,b,.047))]
def cock(t,g=.2):
    for o,d,f0,f1 in((0,.16,520,820),(.20,.14,760,900),(.38,.62,820,560)): u=tt(d); F=f0+(f1-f0)*(u/d)+60*np.sin(2*np.pi*13*u); x=saw(F); put(fx,(bp(x,700,3400)+.4*lp(x,900))*np.sin(np.pi*u/d)**.5,t+o,g)
def wind_(a,b,g=.06): cont(a,b,bp(nz(b-a),200,620)*(.6+.4*np.sin(tt(b-a)*1.3)),g,.4)
def engine(a,b,g=.4): d=b-a; u=tt(d); cont(a,b,lp(saw(46+6*np.sin(u*1.7)),260)*1.1+lp(nz(d),180)*1.4,g*.5,.25)
def snowstep(t,g=.14): put(fx,bp(nz(.13),900,3600)*np.hanning(int(.13*SR)),t,g,R.uniform(-.2,.2))
# the bicycle: wherever somebody pedals
for s in SHOTS:
    if s['set']!='lampr': continue
    r=next((v['pedal'] for v in s['cast'].values() if v.get('pedal')),None); on=s['line'] not in('e06','e07','e08','g03') and s['grade_'] if 0 else s['line'][0] in 'dfgha' and s['line'] not in('g03','g04') 
    if on: v=1.1 if r is None or callable(r) else r; whirr(s['t0'],s['t1'],.30 if s['line'] in('d02','f02','f01') else .15 if s['line'] in('d03','f03') else .09,max(.4,v),.2 if s['line']=='f01' else None)
alarm(S_('a01')+.05,at('a01',1)+.7,.16); put(fx,bp(nz(.35),1200,5200)*np.hanning(int(.35*SR)),Z('a01',2,.32),.22); crow=[cock(at('c02',1)+.1+.95*i,.22) for i in range(2)]; [hb(t,.26) for t in np.arange(at('a04',2)+.1,X('a04'),.8)]
put(fx,lp(nz(1.6),120,3)*np.exp(-tt(1.6)/.5)*4,at('a03',2)+.02,.9); switch(at('a04',1)+.02,.9)
put(fx,bp(nz(.4),500,2400)*np.hanning(int(.4*SR)),at('b01',2)+.5,.2); put(fx,bp(nz(.35),1200,5200)*np.hanning(int(.35*SR)),Z('b02',2,.25),.24); cheer(at('b04',0)+.1,at('b04',1),.05); cheer(S_('c01'),X('c01')+.2,.34); bell_(S_('c01')+.05,.4)
[put(fx,modes(1700+300*(i%4),((1,1,.2),(2.2,.4,.1)),.3),S_('c02')+.2+.25*i,.05,R.uniform(-.6,.6)) for i in range(7)]; [snowstep(t) for t in(at('c06',1)+.35,)]; [knock(at('c06',1)+t,.30,1) for t in(.45,1.05)]; put(fx,modes(900,((1,1,.7),(1.53,.6,.5),(2.4,.3,.3)),1.2),at('c06',1)+1.05,.08)
[(switch(at('c07',k)+.03,1.0),boom(at('c07',k)+.03,.3)) for k in(2,3,4)]; put(fx,modes(1300,((1,1,.5),(2.7,.6,.3),(4.1,.3,.2)),1.),S_('c07')+.5,.06); wind_(S_('c05'),X('c08'),.05)
[snowstep(t,.2) for t in np.arange(S_('d02')+.1,at('d02',1),.27)]; put(fx,lp(saw(92*(1+.5*tt(.9)/.9)),900)*np.sin(np.pi*tt(.9)/.9)*.5,at('d02',1)+.1,.16); wind_(S_('d01'),at('d02',1),.05); whirr(at('d02',1)+.4,at('d02',3),.10)
crackle(S_('e01'),X('e01'),.12); crackle(S_('e03'),X('e05'),.08); wind_(S_('e02'),X('e02'),.16); engine(S_('e02'),at('e02',1),.12); cheer(S_('e03')+.1,at('e03',1),.04); [put(fx,lp(nz(.22),500)*np.exp(-tt(.22)/.05)*2,at('e04',0)+t,.12) for t in(.1,)]
[step(t,.30) for t in(S_('e06')+.35,S_('e06')+.8,S_('e06')+1.2)]; put(fx,np.sin(2*np.pi*np.cumsum(300*np.exp(-tt(1.6)/1.1))/SR)*np.exp(-tt(1.6)/.7),at('e06',4)+.1,.10); [put(fx,bp(nz(.05),2200,6000)*np.hanning(int(.05*SR)),at('e06',4)+t,.10) for t in(.3,.42,.9)]; crackle(S_('e08'),at('e08',1),.10); wind_(at('e08',2),at('e08',3),.07)
whoosh(at('f02',1)+.3,.6,.18,300,2600); lift_=[put(fx,modes(1568,((1,1,.5),(2.,.4,.3)),1.),at('f02',k)+.35,.06) for k in(1,3)]; put(fx,lp(nz(.3),600)*np.hanning(int(.3*SR)),at('f02',4)+.6,.3); pof(Z('f02',5,.42),.3); wind_(S_('f03'),X('f03'),.06)
knock(S_('f04')+.18,1.0,2,.52); [knock(at('f06',k)+.02,.8,2,.13) for k in(0,1,2)]; [snowstep(t,.12) for t in np.sort(R.uniform(at('f05',2),X('f05'),9))]; put(fx,lp(saw(96*(1+.4*tt(.6)/.6)),900)*np.sin(np.pi*tt(.6)/.6)*.5,S_('f05')+.02,.16)
[(put(fx,bp(saw(330*(1+.5*np.sin(np.pi*tt(.14)/.14))),500,2400)*np.hanning(int(.14*SR)),at('f06',1)+t,.22)) for t in(.75,.98)]; engine(S_('f07'),X('f07'),.6); [horn(at('f07',1)+t,.34,.24) for t in(.1,.5)]; cheer(at('f07',1)+.2,X('f07')+.4,.42)
knock(at('g01',1)+.35,.30,2,.5); put(fx,lp(saw(90*(1+.4*tt(.8)/.8)),800)*np.sin(np.pi*tt(.8)/.8)*.5,S_('g02')+.02,.10); put(fx,bp(nz(.4),500,2200)*np.hanning(int(.4*SR)),Z('g03',0,.4),.16); [snowstep(t,.08) for t in np.arange(at('g04',2)+.1,at('g04',3),.36)]; put(fx,lp(nz(.3),260)*np.exp(-tt(.3)/.06)*3,at('g04',2)+.02,.5); switch(at('g04',3)+.25,.5); wind_(at('g05',1),X('g05'),.05); engine(S_('g06'),at('g06',1),.05)
[hb(t,.24) for t in np.arange(S_('h01')+.3,X('h01'),.8)]; whoosh(at('h02',1)+.1,2.0,.4,200,3800,0,.5); cont(S_('h03'),at('h03',2),bp(nz(at('h03',2)-S_('h03')),500,3000)*(tt(at('h03',2)-S_('h03'))/4)**1.4*.3,.10); whoosh(X('h05')-.5,.8,.4,300,5200,0,.4); cheer(at('h06',3)+.6,X('h06')+.4,.05)
[put(fx,np.sin(2*np.pi*np.cumsum(R.uniform(2600,3600)*(1+.25*np.sin(np.pi*tt(.12)/.12)))/SR)*np.hanning(int(.12*SR)),t,.05,R.uniform(-.7,.7)) for l in('b01','b02','b04','h06','h09','h10') for t in np.sort(R.uniform(S_(l),X(l),7))]; cock(S_('h09')+.3,.09); cock(at('b01',1)+.4,.07); pof(Z('h10',0,.45),.4)
nn=lambda lo,hi: bp(nz(NN/SR+.01)[:NN],lo,hi); m_=lambda *k: mask(lambda s:s['set'] in k,.0)
air(low,mask(lambda s:s['set']=='elm' and s['mood'] in('day','gold'),.0),.022); air(lp(nz(NN/SR+.01)[:NN],160),m_('home','dend','lampr','gymn'),.011); air(nn(180,620),mask(lambda s:s['set'] in('hill','pond') or s['set']=='elm' and s['mood'] in('snow','dark','out1','out2','dim'),.0),.010); air(nn(3600,5600)*(.5+.5*np.sin(2*np.pi*.31*np.arange(NN)/SR))**4,mask(lambda s:s['set'] in('elm','townn') and s['mood']=='night',.0),.004)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}; C_=[(0,1.0)]
for l,v in dict(a02=.9,a03=1.1,a04=1.,b01=.9,b02=.9,b04=.9,c01=1.15,c02=.9,c03=.85,c05=.85,c07=1.05,c08=.8,d01=.8,d03=.95,d05=.75,e01=.95,e02=.9,e03=.9,e04=1.05,e05=.7,e06=.8,e07=.85,e08=.8,f01=1.1,f03=.7,f04=.3,f05=.95,f06=1.15,f08=1.05,g01=.7,g02=.8,g04=.95,g05=.95,g06=.9,g07=1.15,h01=.75,h03=1.1,h04=.8,h05=1.1,h06=1.4,h07=.85,h08=.95,h09=.85,h10=.9).items(): C_.append((S_(l),v))
finish(music,.036,spec=hall_('a04 c03 f08 g05 g06 h03 h06',.05),curve=sorted(C_)+[(END-.8,1.1),(END,.9)])
