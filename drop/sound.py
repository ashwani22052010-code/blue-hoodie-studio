"""Music and noises of 'drop'. One waltz for the whole film: three beats, so that it floats. Light and plucked while the town plays, one finger on the piano when he waits,
the whole orchestra when the 412 umbrellas open. When gravity stops there is a click and then almost nothing. Under the strongest words there is nothing at all."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k))
FLU,HRN,TIMP,VIB,GLK,GTR,MBOX,PADW,TRP,TUBA,ACC=73,60,47,11,9,24,10,89,56,58,21
MEL=((0,67,2),(2,71,1),(3,74,3),(6,76,1),(7,74,1),(8,71,1),(9,67,3),(12,64,2),(14,67,1),(15,72,2),(17,71,1),(18,69,1),(19,71,1),(20,66,1),(21,69,2),(23,62,1))
CH=((43,(59,62,67)),(40,(59,64,67)),(36,(60,64,67)),(38,(57,62,66))); VO_={0:[43,55,59,62,67],1:[40,52,59,64,67],2:[36,52,55,60,67],3:[38,54,57,62,66]}; TUNES=[]; PADS=[]
def tune(a,b,bpm,pr,v,acc=None,av=30,oct_=0,leg=1.12,start=0,bass=0):
    bt=60/bpm; t=a-start*bt; TUNES.append((a,b,t,bt))
    while t<b-.3:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt+.1),p+12*oct_,v+(4 if o%3==0 else 0)) for o,p,d in MEL if a-.02<=t+o*bt<b-.18]
        for c in range(8):
            r,ch=CH[c//2]; x=t+c*3*bt
            if acc is not None: [note(acc,x+k*bt,bt*.9,p,av) for k in(1,2) for p in ch if a-.02<=x+k*bt<b-.15]
            if a-.02<=x<b-.2: acc is not None and note(BASS if bass else acc,x,bt*1.7,(r if c%2==0 else r+(7 if r<40 else -5)),bass or av+8)
        t+=24*bt
def groove(a,b,bpm,v=1.):
    bt=60/bpm; t=a
    while t<b-.05: [hit(t+o*bt,p,g*v) for p,o,g in((36,0,54),(42,1,28),(42,2,30),(37,2,22)) if t+o*bt<b-.05]; t+=3*bt
def tip(a,b,bpm=112,v=1.,ps=(43,50,47,50,40,47,43,45),off=(59,62)):
    bt=60/bpm
    for i,t in enumerate(np.arange(a,b-.12,bt)): note(PIZ,t,bt*.5,ps[i%len(ps)],52*v); t+bt*.5<b-.1 and [note(PIZ,t+bt*.5,bt*.3,p,32*v) for p in off]
def run_(a,b,bpm=152,v=1.,ps=(40,40,43,40,47,45,43,38)):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): note(PIZ,t,bt*.8,ps[i%8]+12*((i//8)%2),(58 if i%2==0 else 42)*v); i%4==0 and hit(t,36,44*v)
def drums(a,b,bpm=138,v0=40,v1=84):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): f=(t-a)/(b-a); hit(t,(41,43,45)[i%3],(v0+(v1-v0)*f)*(1. if i%3==0 else .7)); i%6==0 and note(TIMP,t,.5,40,v0+(v1-v0)*f)
pad=lambda a,b,ps,v=26,pr=STR: PADS.append((a,b,ps,v,pr))
def lay_pads():
    """a long chord under the tune changes with the tune; alone it stays as written"""
    for a,b,ps,v,pr in PADS:
        ts=[x for x in TUNES if min(b,x[1])-max(a,x[0])>.6]
        if not ts: drone(a,b,ps,v,pr); continue
        cut=sorted({a,b}|{q for x in ts for q in [max(a,x[0]),min(b,x[1])]+[x[2]+k*6*x[3] for k in range(400) if max(a,x[0])<x[2]+k*6*x[3]<min(b,x[1])]})
        for p,q in zip(cut,cut[1:]):
            if q-p<.12: continue
            m=(p+q)/2; x=[x for x in ts if x[0]<=m<x[1]]
            if x: x=x[-1]; drone(p,q+.12,VO_[int((m-x[2])/(6*x[3]))%4][:max(3,len(ps))],v*.72,pr)
            else: drone(p,q,ps,v,pr)
gliss=lambda t,ps,v=38,d=.06,pr=HARP: [note(pr,t+d*i,2.,p,v+i) for i,p in enumerate(ps)]
drops=lambda t,ps,gap=.9,v=36,pr=PNO,d=3.: [note(pr,t+gap*i,d,p,v) for i,p in enumerate(ps)]
UP=(55,59,62,67,71,74,79,83); G__,E__,C__,D__=VO_[0],VO_[1],VO_[2],VO_[3]; COLD=[40,47,52,59]; FEAR=[40,41,47]
wait1=lambda a,b,gap=1.9,v=34: [note(PNO,t,3.,(67,71,74,71)[i%4],v) for i,t in enumerate(np.arange(a,b-.6,gap))]
lift=lambda t,v=46:(gliss(t,UP,v,.045),note(GLK,t+.36,1.6,86,v))
# ---- a
pad(S_('a01'),at('a01',2),COLD,26,TREM); note(PNO,S_('a01')+.05,3.,40,56); lift(at('a01',2)+.05,54); tune(at('a01',2)+.25,X('a03')-2.9,168,FLU,56,PIZ,38,bass=52); pad(at('a01',2),X('a02'),G__,28)
[note(PNO,at('a03',1)+t,3.,p,50+5*i) for i,(t,p) in enumerate(((.1,40),(1.1,41),(2.0,40)))]; pad(at('a03',1),X('a03'),FEAR,26,TREM); chord(BRASS,at('a04',1)+.06,1.1,[40,52,58,64],78); hit(at('a04',1)+.05,49,70); pad(S_('a04'),at('a04',1),FEAR+[53],34,TREM); drums(S_('a04')+.8,at('a04',1),120,30,80)
tip(S_('a05'),at('a05',1),104,.9); pad(at('a05',1),X('a05'),COLD,22,TREM); note(CELLO,at('a05',2)+.2,3.2,52,36); note(PNO,at('a05',2)+.4,4.,40,50); wait1(S_('a06')+.4,at('a06',2),1.5,38); pad(S_('a06'),X('a06'),[52,55,59],18); note(CELLO,at('a06',2)+.2,2.8,47,34)
# ---- b
tune(S_('b01')+.05,X('b01'),150,CLAR,52,PIZ,38,bass=50); tune(S_('b02'),X('b02'),176,FLU,56,PIZ,42,bass=56); groove(S_('b02'),X('b02'),176,.9); note(PNO,S_('b03')+.05,2.,40,50); lift(at('b03',1)+.05,54); tune(at('b03',1)+.2,X('b03'),168,STR,54,HARP,38,bass=52); pad(at('b03',1),X('b03'),G__,32)
tip(S_('b04'),X('b04'),96,.95); drops(at('b04',1)+.3,(66,65,64),.6,42,BSN,.5); tune(S_('b05'),at('b05',1),184,TRP,54,GTR,44,bass=58); groove(S_('b05'),at('b05',1),184); drops(at('b05',1)+.1,(79,83,86,91),.55,34,GLK,1.4)
tune(S_('b06')+.05,at('b06',1),108,ACC,46,PIZ,36); lift(at('b06',1)+.02,52); tip(at('b06',2),X('b06'),120); note(BSN,X('b06')-.5,.4,43,54); tip(S_('b07'),X('b07'),84,.7); drops(S_('b07')+.8,(62,61),1.4,42,BSN,.6)
run_(S_('b08'),X('b08'),144,.9); pad(S_('b08'),X('b08'),[40,47,53],26,TREM); drums(at('b08',1),X('b08'),126,30,62); tip(S_('b09'),at('b09',3),132,1.); [chord(BRASS,at('b09',k)+t,.4,c,66) for k,t,c in((1,.15,[43,55,59,65]),(2,.85,[41,53,57,63]))]; pad(at('b09',3),at('b09',4),FEAR,30,TREM); drums(at('b09',3),Z('b09',3,.5),150,40,80); note(BSN,at('b09',4)+.4,.6,40,52); note(BSN,at('b09',4)+1.2,.9,38,46)
tip(S_('b10'),X('b10'),104,.9); note(TUBA,at('b10',1)+1.2,.7,43,56)
# ---- c
tune(S_('c01'),at('c01',1),168,FLU,54,PIZ,38,bass=50); note(PNO,at('c01',1)+.1,3.4,40,46); pad(S_('c02'),X('c02'),COLD,20,TREM); drops(S_('c02')+.5,(67,66,64),1.7,36); wait1(at('c02',1)+.6,X('c02'),1.9,34); tune(S_('c03')+.1,X('c03')+.1,96,MBOX,46,None); pad(S_('c03'),X('c03'),E__,16)
tune(S_('c04')+.05,X('c04'),126,PNO,48,HARP,32); pad(S_('c04'),X('c04'),G__,22); drops(at('c05',2)+.1,(91,95,98),.55,34,GLK,1.6); pad(at('c05',1),X('c05'),C__,18,PADW); lift(S_('c06')+.1,46); tune(S_('c06')+.4,at('c06',2),132,CEL,50,HARP,32); note(PNO,at('c06',2)+.08,4.,40,58); pad(at('c06',2),X('c06'),FEAR,30,TREM)
pad(S_('c07'),X('c07'),[40,47,52,58],30,TREM); drums(S_('c07'),X('c07'),108,30,56); [note(PNO,t,2.4,p,54) for t,p in((at('c07',1)+.1,52),(at('c07',1)+.75,51),(at('c07',2)+.15,50))]; note(CELLO,S_('c08')+.2,3.4,45,40)      # then nothing
tune(S_('c09')+.2,at('c09',3),84,STR,46,None); pad(S_('c09'),at('c09',3),G__,28); note(CELLO,at('c09',3)+.4,3.4,52,36); wait1(S_('c10')+.2,at('c10',2),1.15,40); tune(at('c10',2)+.2,X('c10')+.2,72,PNO,42,None); pad(at('c10',2),X('c10')+.2,E__,18)
# ---- d
tune(S_('d01')+.1,X('d01')+.2,100,PNO,46,HARP,28); pad(S_('d01'),X('d01'),G__,20); drops(S_('d02')+1.2,(74,),1.,34); tip(S_('d03'),X('d03'),108); chord(PIZ,at('d03',2)+.1,.3,[52,58,61],56); lift(S_('d04')+.3,36); drops(at('d04',2)+.3,(79,83),.6,36,CEL,2.); tip(S_('d05'),X('d05'),100,.9); note(BSN,X('d05')-.5,.4,40,52)
tune(S_('d06')+.1,X('d06')+.2,80,PNO,42,None); pad(S_('d06'),X('d06')+.2,C__,20); tune(S_('d07'),at('d07',3),132,CLAR,52,PIZ,38,bass=50); drops(at('d07',3)+.4,(64,67),1.,34)
# ---- e
tune(S_('e01'),at('e01',2),160,TRP,56,PIZ,42,bass=56); groove(S_('e01'),at('e01',2),160,.8); pad(at('e01',2),X('e01'),G__,26); note(PNO,at('e01',3)+.1,4.,40,56); pad(at('e01',3),X('e01'),FEAR,24,TREM); tune(S_('e02'),X('e02'),184,TRP,62,STR,44,bass=62); groove(S_('e02'),X('e02'),184,1.1); pad(S_('e02'),X('e02'),G__,42)
note(CELLO,S_('e03')+.1,3.,47,40); pad(S_('e03'),X('e03'),COLD,24,CELLO); [note(PNO,at('e03',k)+.1,3.4,p,50) for k,p in((1,40),(2,38))]; drops(S_('e04')+.5,(83,79),1.2,30,CEL); pad(at('e04',1),X('e04'),[40,47,52],20,TREM); note(PNO,at('e04',2)+.7,4.,40,58)
wait1(S_('e05')+.3,X('e05'),1.4,34); drops(at('e06',0)+.4,(71,),1.,40); chord(CEL,at('e06',1)+.05,2.,[67,71,74,79],50); lift(at('e06',1)+.1,44); run_(S_('e07'),at('e07',1),132,.9); tune(at('e07',1),X('e07'),138,STR,56,HARP,40,start=0,bass=54); pad(at('e07',1),X('e07'),G__,38); drums(at('e07',2),X('e07'),138,30,60)
pad(S_('e08'),X('e08'),COLD,24,TREM); drops(S_('e08')+.4,(64,62),1.6,36); note(CELLO,at('e08',2)+.1,2.8,52,42); note(HRN,at('e08',2)+.5,2.2,59,40)
# ---- f
pad(S_('f01'),X('f02'),FEAR,28,TREM); drums(S_('f01'),X('f01'),88,24,50); note(PNO,S_('f01')+.1,3.,40,54); wait1(at('f02',1)+.3,X('f02'),1.6,36); tip(S_('f03'),at('f03',1),96,.8); tune(at('f03',1),at('f03',2)+.2,120,CEL,50,PIZ,36); note(BSN,at('f03',2)+.6,.5,43,54); note(BSN,at('f03',2)+1.3,.7,40,48)
tune(S_('f04')+.2,X('f04')+.1,84,CLAR,42,None); pad(S_('f04'),X('f04')+.2,E__,24); tune(S_('f05')+.1,X('f05')+.1,76,PNO,44,HARP,28); pad(S_('f05'),X('f05'),G__,26); note(CELLO,at('f06',1)+.2,3.2,55,42); note(CELLO,S_('f06')+.2,2.4,52,36)
# ---- g
pad(S_('g01'),X('g01'),FEAR,34,TREM); lift(S_('g02')-.05,58); tune(S_('g02')+.1,at('g03',3),192,HRN,62,STR,46,bass=62); tune(S_('g02')+.1,at('g03',3),192,FLU,52,oct_=1); groove(S_('g02')+.1,at('g03',3),192,1.1); pad(S_('g02'),at('g03',3),G__,44); note(BSN,at('g03',3)+.9,.8,40,52)
drums(S_('g04'),at('g04',2),156,46,84); pad(S_('g04'),at('g04',2),[40,46,52,58],42,TREM); chord(BRASS,at('g04',1)+.05,1.4,[40,52,58,64],72); pad(at('g04',2),X('g04'),[40,47,52],30,TREM); drums(at('g04',2),X('g04'),120,34,58); tune(S_('g05'),X('g05')+.1,144,HRN,64,STR,46,bass=62); drums(S_('g05'),X('g05'),144,44,72); pad(S_('g05'),X('g05')+.1,E__,46); chord(BRASS,at('g05',2)+.02,1.5,[40,52,55,59,64],66)
pad(S_('g06'),X('g06'),[40,46,53],26,TREM); [note(BASS,t,1.4,28,44) for t in np.arange(S_('g06'),X('g06')-.3,1.2)]; gliss(at('g07',1)-.2,UP,44,.07); tune(at('g07',1)+.1,X('g08')+.1,104,STR,56,HARP,38); pad(at('g07',1)-.1,X('g08')+.1,G__,40); note(HRN,at('g07',1)+.1,3.,67,46); drops(at('g08',2)+.2,(79,78,79),.5,38,GLK,1.)
tune(S_('g09')+.05,at('g09',2)+.1,96,HRN,54,HARP,36); pad(S_('g09'),at('g09',2),C__,38); note(PNO,at('g09',2)+.7,4.,43,48); pad(S_('g10'),X('g10')+.3,E__,16,PADW); wait1(at('g10',1)+.1,X('g10'),1.7,36)
# ---- h
drops(S_('h01')+.5,(67,71),2.4,30); drops(at('h01',2)+.3,(64,62),1.4,36,CLAR,1.); note(CELLO,at('h02',1)+1.4,4.,47,40)                       # h03: nothing
pad(S_('h04'),at('h04',2),G__,30); gliss(S_('h04')+.1,UP,40); chord(TREM,at('h04',1)+.1,X('h04')-at('h04',1),[40,46,52,58],44); wait1(S_('h05')+.4,X('h05'),1.7,38); pad(S_('h05'),X('h05'),COLD,20,CELLO)
drums(S_('h06'),X('h06'),132,44,76); pad(S_('h06'),X('h07'),[40,46,52],34,TREM); [note(BASS,t,.9,28,54) for t in np.arange(S_('h07'),X('h07')-.4,.9)]; [note(PNO,Z('h08',1,q),2.6,p,52) for q,p in((.05,52),(.32,50),(.60,47))]; pad(S_('h08'),at('h08',1),[40,47],24,TREM)      # h09: nothing, h10: the hand
gliss(at('h10',1)-.05,UP,46,.09); chord(STR,at('h10',1)+.4,X('h10')-at('h10',1)+.3,[43,55,62,67,71],46); note(HRN,at('h10',1)+.6,2.6,74,40)
# ---- i
tune(S_('i01')+.05,X('i01')+.1,84,STR,56,HARP,36); pad(S_('i01'),X('i01')+.2,G__,40); [note(GLK,at('i01',2)+.4+.13*i,1.2,p,46) for i,p in enumerate((79,83,86,91))]; tune(S_('i02')+.1,at('i02',2),88,PNO,42,None); pad(S_('i02'),at('i02',2),E__,20); note(CELLO,at('i02',3)+.3,3.6,55,42)
[tick(t,.3,1500) for t in np.arange(S_('i03')+.1,X('i03'),.5)]; drums(S_('i03')+.6,S_('i04'),144,28,74); pad(S_('i03'),X('i03'),FEAR,32,TREM); lift(S_('i05')+.05,40); run_(S_('i05'),X('i05'),176,1.1); tune(S_('i05')+.1,X('i05'),176,CLAR,56,PIZ,42,bass=58); drums(S_('i06'),at('i06',2),180,60,96); pad(S_('i06'),at('i06',2),[40,46,52,58,64],50,TREM); gliss(at('i06',2)-.35,UP,60,.04)
t_=at('i06',2); tune(t_,X('i07')+.2,116,HRN,70,STR,50,bass=66); tune(t_,X('i07')+.2,116,STR,62,oct_=1); pad(t_,X('i07')+.2,G__,56); chord(BRASS,t_+.02,1.6,[43,55,59,62,67,71],82); hit(t_,49,84); chord(TIMP,t_,1.2,[43],84); drums(t_,X('i06'),116,50,62)
tune(S_('i08')+.05,X('i08')+.2,126,HRN,60,PIZ,44,bass=60); pad(S_('i08'),X('i08')+.2,C__,40); note(PNO,at('i09',1)+.6,4.,43,44); pad(at('i09',1),X('i09')+.2,G__,20); drops(S_('i10')+.4,(62,61),.8,40,BSN,.6); tip(at('i10',2),X('i10'),76,.6)
tune(at('i11',1)+.15,X('i11')+.2,80,STR,54,HARP,34); pad(at('i11',1),X('i11')+.3,G__,34); tune(S_('i12')+.05,at('i12',2),112,FLU,54,HARP,38,bass=48); t_=at('i12',2); tune(S_('i12')+.05,X('i12')+.4,112,STR,56); tune(at('i12',1),X('i12')+.4,112,HRN,60,start=6); pad(S_('i12'),X('i12')+.5,G__,46); chord(BRASS,t_+.02,1.6,[43,55,59,62,67],64)
# ---- j
tip(S_('j01'),at('j01',1),120,.95); note(TUBA,at('j01',1)+.9,.7,40,54); note(TUBA,at('j01',1)+1.6,.8,38,48); tip(S_('j02'),X('j02'),108); chord(PIZ,at('j02',1)+.3,.3,[55,59,67],58); tune(S_('j03')+.05,X('j03')+.2,116,ACC,46,HARP,34); tune(S_('j03')+.05,X('j03')+.2,116,STR,42); pad(S_('j03'),X('j03')+.2,G__,30)
wait1(S_('j04')+.4,X('j04'),2.1,32); tune(at('j05',1)+.1,X('j05')+.5,66,PNO,46,HARP,24); pad(at('j05',1),X('j05')+.5,G__,28); note(HRN,at('j05',1)+1.4,3.,74,36); tune(S_('j06'),X('j06'),168,CLAR,56,PIZ,42,bass=56); groove(S_('j06'),X('j06'),168,.8); tip(S_('j07'),at('j07',1)+1.6,112); chord(PIZ,END-.95,.4,[43,55,59,62,67],66); chord(BRASS,END-.95,.5,[43,55,59,62,67],58)
lay_pads(); music=render(list(ev))
# ================================================================ noises
def saw(f): ph=np.cumsum(f)/SR; return 2*(ph%1)-1
def moo(t,g=.3,f=118,d=1.3,p=0.): u=tt(d); F=f*(1+.22*np.sin(np.pi*np.minimum(1,u/d*1.2))-.14*u/d); x=saw(F)+.4*saw(F*1.006); put(fx,(lp(x,420)+.35*bp(x,600,1300)*np.minimum(1,u*2.))*np.minimum(1,np.minimum(u*7,(d-u)*4)),t,g,p)
def meow(t,g=.3,f=560,d=.5,p=0.): u=tt(d); F=f*(1+.45*np.sin(np.pi*u/d)-.25*u/d); x=saw(F); put(fx,(bp(x,700,1500)*(1-u/d)+bp(x,1500,3000)*np.sin(np.pi*u/d))*np.sin(np.pi*u/d)**.6,t,g*1.5,p)
def coo(t,g=.22,f=430,p=0.): [put(fx,(lambda u,dd:np.sin(2*np.pi*np.cumsum(f*(1+.10*np.sin(np.pi*u/dd))*(1+.02*np.sin(2*np.pi*24*u)))/SR)*np.sin(np.pi*u/dd)**.7)(tt(dd),dd),t+o,g*a,p) for o,dd,a in((0,.16,.7),(.20,.36,1.),(.60,.14,.6))]
def cont(a,b,x,g,fade=.18): u=np.arange(len(x))/SR; d=len(x)/SR; put(fx,x*np.minimum(1,np.minimum(u/fade,(d-u)/fade)),a,g)
def thunder(t,g=.8,d=2.8): u=tt(d); put(fx,lp(nz(d),130,3)*np.exp(-u/(d*.3))*(1+.6*np.sin(u*11))*np.minimum(1,u*14),t,g*4.); put(fx,bp(nz(.5),900,6000)*np.exp(-tt(.5)/.08),t,g*.22)
def bell_(t,g=.5): put(fx,modes(311,((1,.8,1.),(.5,.5,1.3),(1.2,.6,.7),(1.5,.45,.6),(2.,.6,.5),(2.67,.3,.3),(4.1,.15,.15)),2.4,.10),t,g*.42)
def rise(t,d=1.0,g=.3): u=tt(d); put(fx,np.sin(2*np.pi*np.cumsum(70+260*(u/d)**2)/SR)*np.sin(np.pi*u/d)**.8,t,g*.55); whoosh(t,d,g*.7,240,2200,0,.7)
def fall(t,d=1.0,g=.3): u=tt(d); put(fx,np.sin(2*np.pi*np.cumsum(1500-1100*(u/d))/SR)*np.sin(np.pi*u/d)**.5,t,g*.22)
def pianocrash(t,g=1.): boom(t,.9*g); [put(fx,modes(f,((1,1,1.),(2.01,.5,.6),(3.02,.3,.35)),2.6,.06),t+R.uniform(0,.06),.13*g,R.uniform(-.4,.4)) for f in(55,65,78,98,117,139,185,247,311,392,466)]; [put(fx,wood(R.uniform(140,300),.25),t+.03*i,.8*g) for i in range(4)]
def pof(t,g=.35,p=0.): put(fx,lp(nz(.14),700)*np.exp(-tt(.14)/.03),t,g,p)
def fwup(t,g=.4,p=0.): put(fx,bp(nz(.16),250,2600)*np.sin(np.pi*tt(.16)/.16)**.5*np.exp(-tt(.16)/.09),t,g,p); put(fx,lp(nz(.1),420)*np.exp(-tt(.1)/.02),t+.05,g*1.3,p)
def cloth(t,d=.35,g=.18): put(fx,bp(nz(d),500,2600)*np.hanning(int(d*SR))[:int(d*SR)],t,g)
def cheer(a,b,g=.3): d=b-a; u=tt(d); x=sum(bp(nz(d),f,f*1.5)[:len(u)]*(.55+.45*np.sin(2*np.pi*r*u+f)) for f,r in((420,3.1),(700,4.3),(1100,5.2),(1700,2.7))); cont(a,b,x,g*.5,.25); [put(fx,bp(nz(.03),900,4200)*np.exp(-tt(.03)/.008),t,g*R.uniform(.2,.5),R.uniform(-.7,.7)) for t in np.sort(R.uniform(a,b,int(d*26)))]
def ping(t,g=.10,p=0.): put(fx,modes(R.uniform(1500,3600),((1,1,.2),(2.4,.3,.1)),.16),t,g,p)
def rope(t,g=.3,d=.5): u=tt(d); put(fx,bp(saw(60+50*u/d+9*np.sin(u*47)),300,1700)*np.hanning(len(u)),t,g)
people_noises(); R=rng
# a, b
[tick(S_('a01')+.05+.5*i,.4,1500) for i in range(3)]; bell_(at('a01',1)+.1,.45); tick(at('a01',2)-.04,.8,1200); rise(at('a01',2),1.4,.5); [put(fx,np.sin(2*np.pi*np.cumsum(260+500*tt(.09)/.09)/SR)*np.hanning(int(.09*SR)),S_('a02')+.15+.23*i,.15) for i in range(6)]; moo(at('a02',1)+.1,.26,122,1.2); [put(fx,modes(2400,((1,1,.1),(1.6,.5,.06)),.05),at('a02',2)+.3+.32*i,.10) for i in range(9)]; [tick(at('a03',1)+.3*i,.3+.04*i,1500) for i in range(9)]
fall(S_('a04')+1.8,1.4,.4); fall(S_('a04')+2.3,.9,.3); pianocrash(at('a04',1)+.42,1.); [pof(at('a04',1)+.5+.13*i,.4,(-.5,.5)[i%2]) for i in range(5)]; pof(S_('a05')+1.6,.2); rise(at('a05',1),1.6,.3); [note(GLK,t,.6,p,28) for t,p in((at('a05',2)+.4,91),(at('a05',2)+.7,95))]; whoosh(at('a06',1)+.1,2.6,.22,500,3200,0,.4); pof(at('a06',1)+4.2,.25); paper(at('a06',1)+4.2,.3,.25)
[bell_(at('b01',1)+.05+.42*i,.5) for i in range(2)]; [step(t,.35,R.uniform(-.6,.6)) for t in np.arange(at('b01',2),X('b01'),.09)]; put(fx,modes(620,((1,1,.2),(2.3,.6,.12)),.3,.3),S_('b02')+.7,.5); meow(at('b02',1)+.6,.22,430,.6); put(fx,np.sin(2*np.pi*np.cumsum(520+240*np.sin(tt(.5)*22))/SR)*np.hanning(int(.5*SR)),at('b02',2)+.4,.10); moo(at('b02',3)+.6,.2,116,1.1); [cloth(at('b02',3)+.3+.5*i,.2,.2) for i in range(3)]
hb(S_('b03')+.3,.2); hb(S_('b03')+.9,.2); tick(at('b03',1)-.03,.8,1200); rise(at('b03',1),1.5,.5); cheer(at('b03',1)+.4,X('b03'),.10); [pof(S_('b04')+.4+.4*i,.2) for i in range(4)]; put(fx,lp(nz(.12),500)*np.exp(-tt(.12)/.03),S_('b05')+.3,1.2); put(fx,lp(nz(.12),500)*np.exp(-tt(.12)/.03),S_('b05')+1.1,1.); whoosh(at('b05',1)+.1,2.2,.22,300,1800); fall(at('b05',1)+.4,1.8,.10)
rise(at('b06',1)+.02,1.,.35); whoosh(at('b06',2)+.4,.4,.35,800,5000); put(fx,saw(np.full(int(.7*SR),46.))*np.hanning(int(.7*SR)),at('b06',2)+.9,.05); [bell_(S_('b08')+.05+.55*i,.5) for i in range(4)]; [step(t,.4,R.uniform(-.6,.6)) for t in np.arange(at('b08',1),X('b08'),.10)]; pof(at('b08',1)+.6,.6); pof(at('b08',1)+1.1,.5)
fall(S_('b09')+.9,1.2,.25); [pof(at('b09',1)+.1+.12*i,.4,(-.6,.6)[i%2]) for i in range(10)]; moo(at('b09',2)+.02,.24,150,.8); boom(Z('b09',2,.62),.6); boom(Z('b09',2,.85),.4); fall(at('b09',3)+.05,.9,.4); t_=at('b09',3)+.98; pianocrash(t_,1.1); [put(fx,modes(f,((1,1,1.),),1.6),t_+1.0+.3*i,.10) for i,f in enumerate((392,311))]; moo(at('b10',1)+.4,.14,140,1.1)
# c: the first day. The rain stops in the air
cheer(S_('c01'),at('c01',1),.06); [hb(t,.16) for t in np.arange(S_('c02')+.2,X('c02'),1.1)]; put(fx,wood(240,.15),at('c02',2)+.3,.4)
drop0=at('c05',0)+1.1; tick(drop0,.5,1200); [ping(t,.055,R.uniform(-.7,.7)) for t in np.sort(R.uniform(drop0+.1,X('c08'),70))]; [ping(at('c05',2)+.35+.5*i,.18) for i in range(3)]; rise(S_('c06')+.1,1.6,.3); [cloth(t,.3,.26) for t in (S_('c07')+1.2,S_('c07')+2.3,at('c07',1)+.1,at('c07',1)+.6,at('c07',1)+1.1,at('c07',2)+.2)]; [rope(t,.2,.25) for t in(at('c07',1)+.35,at('c07',1)+.85,at('c07',2)+.35)]; rise(S_('c09'),2.6,.28); whoosh(at('c09',1),1.4,.18,240,1400); [hb(t,.18) for t in np.arange(at('c09',3)+.2,X('c09'),1.)]; [ping(t,.05,R.uniform(-.7,.7)) for t in np.sort(R.uniform(S_('c09'),X('c10'),40))]
# d, e
whoosh(at('d01',2)+.2,1.8,.2,260,1800,0,.3); fwup(at('d01',1)+.4,.3); put(fx,wood(300,.2),at('d03',1)+.1,.5); whoosh(S_('d04')+.2,2.8,.2,500,3200,0,.4); paper(S_('d04')+3.7,.4,.3); paper(at('d04',1)+.2,.6,.34); paper(S_('d05')+.4,.5,.3); [paper(at('d06',1)+.3+.5*i,.3,.12) for i in range(3)]; [put(fx,modes(2400,((1,1,.1),(1.6,.5,.06)),.05),t,.09) for t in np.arange(S_('d07')+.2,at('d07',1)+1.3,.30)]
cheer(at('e01',1)+.8,at('e01',2),.12); cheer(S_('e02'),X('e02')+.1,.42); [whoosh(S_('e02')+.3+.5*i,.4,.2,600,3600,(-.4,.4)[i%2]) for i in range(5)]; cheer(S_('e03'),at('e03',1),.12); s=nth('e03',2); whoosh(s['t0'],D_(s),.12,200,1200); whoosh(S_('e04')+.1,3.0,.2,500,3200,0,.4); paper(S_('e04')+3.7,.3,.3); paper(at('e04',1)+.4,1.2,.4); paper(S_('e05')+.5,.3,.2); [step(S_('e07')+.3+.4*i,.2) for i in range(7)]; [fwup(at('e07',2)+.1+.22*i,.22,(-.5,.5)[i%2]) for i in range(5)]
whoosh(at('e08',1)+.05,2.2,.5,240,2600,0,.4); fwup(at('e08',1)+.2,.4); hb(at('e08',2)+.4,.2); hb(at('e08',2)+1.3,.2)
for s in SHOTS:
    for f in s.get('livefx',[]):
        if getattr(f,'__qualname__','').startswith('flash_') : [thunder(s['t0']+k+.12,.55) for k in f.__closure__[[c for c in f.__code__.co_freevars].index('ts')].cell_contents]
# f, g
[cloth(S_('f02')+.4+.8*i,.35,.24) for i in range(2)]; pof(at('f02',1)+.2,.3); fwup(at('f03',1)+.2,.26); put(fx,np.sin(2*np.pi*np.cumsum(620+260*np.sin(tt(.22)*28))/SR)*np.hanning(int(.22*SR)),at('f03',1)+1.6,.12); [cloth(t,.35,.24) for t in(at('f05',1)+.3,at('f05',1)+1.1,at('f05',2)+.2,at('f05',2)+.9,at('f05',2)+1.7)]; [rope(at('f05',2)+t,.16,.22) for t in(.4,1.1,1.9)]
[tick(S_('g01')+.02+.5*i,.4,1500) for i in range(2)]; tick(at('g01',1)+.35,1.,1200); rise(S_('g02')-.05,1.6,.7); whoosh(S_('g02'),1.6,.5,240,2600); [whoosh(at('g03',k)+.05,.9,.34,260,2200,(-.4,.4)[k%2]) for k in range(3)]; moo(at('g03',2)+.05,.24,112,.6); moo(at('g03',3)+1.5,.2,104,1.); [whoosh(at('g04',1)+.1+.8*i,1.1,.5,220,2400,(-.6,.6,-.3,.4)[i%4]) for i in range(4)]; [rope(at('g04',2)+.3+1.1*i,.3,.6) for i in range(4)]; [rope(t,.24,.5) for t in np.arange(S_('g05')+.3,X('g05'),.8)]; [step(t,.4,R.uniform(-.5,.5)) for t in np.arange(at('g05',2),X('g05')-.6,.12)]
[hb(t,.24) for t in np.arange(S_('g06')+.1,X('g06'),.75)]; whoosh(S_('g07')+1.5,1.2,.34,300,2600,0,.8); [pof(at('g08',1)+.5+.5*i,.12) for i in range(3)]; paper(at('g10',2)+.4,.8,.34); paper(at('g10',2)+1.6,.6,.3)
# h: up here it is quiet
moo(S_('h01')+.6,.05,104,1.2,-.6); paper(at('h01',1)+.3,.7,.22); [hb(t,.16) for t in np.arange(S_('h01')+.3,X('h01'),1.2)]; paper(at('h02',1)+.05,.3,.22); [hb(t,.18) for t in np.arange(at('h02',1)+.8,X('h02'),1.05)]; rope(at('h04',1)+.35,.55,.5); cloth(at('h04',1)+.3,.3,.3); [rope(t,.2,.6) for t in np.arange(S_('h05')+.4,X('h05'),1.5)]; tick(S_('h06')+.1,.5,1500); tick(S_('h06')+.6,.5,1500); [rope(at('h06',1)+.2+.4*i,.3,.4) for i in range(2)]; [hb(t,.24) for t in np.arange(S_('h07'),X('h08'),.8)]; [cloth(Z('h08',1,q),.35,.34) for q in(.08,.35,.62)]
s=nth('h09',0); cont(s['t0'],X('h09')+.5,bp(nz(X('h09')+.5-s['t0']),240,900),.05,.6); [hb(t,.26) for t in np.arange(S_('h09')+1.4,X('h09'),1.1)]; put(fx,bp(nz(.09),500,2600)*np.exp(-tt(.09)/.018),at('h10',1)-.12,.55); pof(at('h10',1)-.12,.7)
# i: down
[cloth(at('i01',1)+.2+.5*i,.3,.2) for i in range(3)]; fwup(at('i01',2)+.5,.4); [cloth(S_('i02')+.8+1.0*i,.35,.26) for i in range(2)]; [rope(S_('i02')+1.0+1.0*i,.16,.22) for i in range(2)]; [bell_(S_('i03')+.05+.62*i,.55) for i in range(5)]; tick(S_('i04')+.75,1.,1200)
s0=S_('i05')-.05; d_=at('i06',2)-s0; u=tt(d_); cont(s0,at('i06',2),bp(nz(d_),260,2400)[:len(u)]*(.35+.65*u/d_),.55,.12); [pof(t,.4,R.uniform(-.7,.7)) for t in np.sort(R.uniform(at('i05',1),X('i05'),34))]; [fall(at('i06',k)+.05,1.3,.35) for k in(0,1)]
t_=at('i06',2)+.02; [fwup(t_+.9*(i/120)**.7,R.uniform(.10,.34),R.uniform(-.9,.9)) for i in range(120)]; boom(t_+.3,.9); cont(at('i06',3),X('i07'),bp(nz(X('i07')-at('i06',3)),240,900),.07,.6); cheer(S_('i08')+.3,X('i08'),.18); cloth(at('i08',1)+.3,.6,.3); pof(Z('i09',0,.86),.5); pof(Z('i09',0,.9),.4); [step(at('i09',1)+t,.2) for t in(.5,1.1)]; put(fx,lp(nz(.3),300)*np.hanning(int(.3*SR)),at('i11',1)+.5,.6)
[cloth(t,.6,.2) for t in np.arange(at('i12',1)+.1,X('i12')-1.2,.9)]; cheer(at('i12',2)+.5,X('i12')+.3,.3)
# j
put(fx,modes(2100,((1,1,.2),(1.6,.5,.1)),.2),S_('j01')+1.2,.12); pof(S_('j01')+.8,.2); put(fx,np.sin(2*np.pi*np.cumsum(620+260*np.sin(tt(.22)*28))/SR)*np.hanning(int(.22*SR)),at('j02',1)+.3,.10); [note(PNO,S_('j06')+2.6+.12*i,.6,p,48) for i,p in enumerate((67,71,74))]; moo(at('j07',1)+2.0,.30,112,1.5)
# the air of places
SKY=('above',); rn=mask(lambda s:s['set']=='town' and s['mood']=='rain' and s['line'] in('c03','c04'),.0)+mask(lambda s:s['line']=='j03',.0); st=mask(lambda s:s['mood']=='storm' and s['set'] in('square','skytown'),.1); ins=mask(lambda s:s['set'] in('foyer','home') and s['line'][0]=='f',.0); wd=mask(lambda s:s['set'] in SKY or s['set']=='skytown' and s['mood']!='storm',.1); gr=mask(lambda s:s['set']=='lane' and s['mood']=='grey' and s['line'][0] in 'efg',.1); dy=mask(lambda s:s['set'] in('lane','yard','square') and s['mood'] in('day','gold')); ng=mask(lambda s:s['mood']=='night'); s_=nth('c05',0); rn[int(s_['t0']*SR):int(drop0*SR)]=1
rain=hp(nz(NN/SR+.01)[:NN],1600)*.5+bp(nz(NN/SR+.01)[:NN],500,3000)*.6; air(rain,rn,.022); air(rain,st,.014); air(lp(rain,1200),ins,.018); air(wind_(.10),st,.012); air(wind_(.08),gr,.012); air(bp(nz(NN/SR+.01)[:NN],180,700)*lfo(.4,1.,4.1),wd,.012); air(bp(nz(NN/SR+.01)[:NN],2200,5200)*lfo(0,1.,1.7)**6,dy,.006); air(low,mask(lambda s:s['set'] in('square','lane','town')),.022); air(bp(nz(NN/SR+.01)[:NN],4200,5200)*lfo(.2,1.,.45),ng,.004); air(low,mask(lambda s:s['set'] in('den','foyer','home','klas','lostroom')),.012)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}; C_=[(0,1.05)]
for l,v in dict(a03=.95,a04=1.15,a05=.9,a06=.75,b01=1.,b02=1.1,b04=.95,b05=1.05,b07=.8,b08=1.,c01=1.05,c02=.8,c04=.95,c06=1.,c07=.95,c08=.7,c09=.9,c10=.8,d01=.95,d03=.95,d04=.85,d06=.8,d07=1.,e01=1.1,e02=1.2,e03=.9,e05=.8,e07=1.1,e08=.85,f01=.95,f03=.9,f05=.95,f06=.8,g01=1.,g02=1.25,g04=1.15,g05=1.2,g06=.9,g07=1.1,g09=1.05,g10=.8,h01=.75,h04=.95,h05=.8,h06=1.,h08=.85,h10=1.,i01=1.05,i02=.85,i03=1.05,i05=1.2,i06=1.3,i07=1.2,i08=1.1,i09=.8,i11=1.,i12=1.15,j01=.95,j03=1.,j04=.8,j05=1.,j06=1.05).items(): C_.append((S_(l),v))
finish(music,.036,spec=hall_('a06 c08 c09 c10 d02 e06 f06 g10 h02 h03 h05 h07 h08 h09 h10 i02 i11 j04 j05',.05),curve=sorted(C_)+[(END-.8,1.1),(END,.9)])
