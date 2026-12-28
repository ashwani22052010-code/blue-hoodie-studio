"""Music and noises of 'hear'. One tune for the whole film: the old dog's tune. First on tiptoe and as jokes, then slow on a piano when he waits, great in the flood, whole at nine o'clock.
What the boy hears instead of people is really there: a vacuum cleaner, rain, the sea, the wind. Under the strongest words there is nothing at all."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k)); N_=lambda l:len([s for s in SHOTS if s['line']==l])
FLU,HRN,TIMP,VIB,GLK,GTR,MBOX,PADW,TRP,TUBA=73,60,47,11,9,24,10,89,56,58
MEL=((0,72,1.5),(1.5,69,.5),(2,65,1),(3,67,1),(4,69,1.5),(5.5,74,.5),(6,72,2),(8,70,1),(9,69,1),(10,65,1),(11,62,1),(12,67,1.5),(13.5,69,.5),(14,67,2)); CH=((41,(57,60,65)),(38,(57,62,65)),(46,(58,62,65)),(36,(55,60,64)))
VO_={0:[41,53,57,60,65],1:[38,53,57,62,65],2:[46,53,58,62,65],3:[36,52,55,60,64]}; TUNES=[]; PADS=[]
def tune(a,b,bpm,pr,v,acc=None,av=30,oct_=0,leg=1.15,start=0,bass=0):
    bt=60/bpm; t=a-start*bt; TUNES.append((a,b,t,bt))
    while t<b-.3:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt+.1),p+12*oct_,v) for o,p,d in MEL if a-.02<=t+o*bt<b-.18]
        for c in range(4):
            r,ch=CH[c]; x=t+c*4*bt
            if acc is not None: [note(acc,x+i*bt*.5,bt*1.2,(r+12 if r<44 else r,ch[0],ch[1],ch[2],ch[1],ch[2],ch[1],ch[0])[i],av) for i in range(8) if a-.02<=x+i*bt*.5<b-.15]
            if bass: [note(BASS,x+i*bt,bt*1.6,(r if r<44 else r-12)+(0 if i==0 else 7 if r<40 else -5),bass) for i in(0,2) if a-.02<=x+i*bt<b-.2]
        t+=16*bt
def groove(a,b,bpm,v=1.,seq=((36,0),(42,.5),(38,1),(42,1.5))):
    bt=60/bpm; t=a
    while t<b-.05: [hit(t+o*bt,p,(54 if p!=42 else 28)*v) for p,o in seq if t+o*bt<b-.05]; t+=2*bt
def tip(a,b,bpm=112,v=1.,ps=(41,48,45,48,38,45,43,40),off=(57,60)):
    bt=60/bpm
    for i,t in enumerate(np.arange(a,b-.12,bt)): note(PIZ,t,bt*.5,ps[i%len(ps)],52*v); t+bt*.5<b-.1 and [note(PIZ,t+bt*.5,bt*.3,p,32*v) for p in off]
def run_(a,b,bpm=152,v=1.,ps=(38,38,41,38,45,43,41,36)):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): note(PIZ,t,bt*.8,ps[i%8]+12*((i//8)%2),(58 if i%2==0 else 42)*v); i%4==0 and hit(t,36,44*v)
def drums(a,b,bpm=138,v0=40,v1=84):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): f=(t-a)/(b-a); hit(t,(41,43,41,45)[i%4],(v0+(v1-v0)*f)*(1. if i%4==0 else .7)); i%8==0 and note(TIMP,t,.5,38,v0+(v1-v0)*f)
pad=lambda a,b,ps,v=26,pr=STR: PADS.append((a,b,ps,v,pr))
def lay_pads():
    """a long chord under the tune changes with the tune; alone it stays as written"""
    for a,b,ps,v,pr in PADS:
        ts=[x for x in TUNES if min(b,x[1])-max(a,x[0])>.6]
        if not ts: drone(a,b,ps,v,pr); continue
        cut=sorted({a,b}|{q for x in ts for q in [max(a,x[0]),min(b,x[1])]+[x[2]+k*4*x[3] for k in range(400) if max(a,x[0])<x[2]+k*4*x[3]<min(b,x[1])]})
        for p,q in zip(cut,cut[1:]):
            if q-p<.12: continue
            m=(p+q)/2; x=[x for x in ts if x[0]<=m<x[1]]
            if x: x=x[-1]; drone(p,q+.12,VO_[int((m-x[2])/(4*x[3]))%4][:max(3,len(ps))],v*.72,pr)
            else: drone(p,q,ps,v,pr)
gliss=lambda t,ps,v=38,d=.06,pr=HARP: [note(pr,t+d*i,2.,p,v+i) for i,p in enumerate(ps)]
drops=lambda t,ps,gap=.9,v=36,pr=PNO,d=3.: [note(pr,t+gap*i,d,p,v) for i,p in enumerate(ps)]
UP=(53,57,60,65,69,72,77,81); F__,B__,C__,D__=[41,53,57,60,65],[46,53,58,62],[36,52,55,60,64],[38,53,57,62]; COLD=[38,45,52,57]; FEAR=[38,39,45]
# ---- a
pad(S_('a01'),at('a01',3),FEAR+[50],34,TREM); note(BASS,S_('a01')+.1,4.,26,64); drums(at('a01',1),at('a01',3),92,30,64); chord(TREM,at('a01',4),X('a01')-at('a01',4),[50,56,62,68],46); pad(S_('a02'),X('a02'),[38,44,50],30,TREM); note(PNO,at('a02',2)+.25,4.,38,60); note(PNO,at('a02',2)+.27,4.,62,34); pad(S_('a03'),X('a03'),FEAR,26,CELLO); note(PNO,at('a03',1)+.25,4.,38,56)
tune(S_('a04')+.05,X('a04'),138,CLAR,58,PIZ,40,bass=58); groove(S_('a04'),X('a04'),138,.9); drops(S_('a05')+.3,(65,64),1.2,36); [note(PNO,at('a05',k)+.05,2.4,p,44) for k,p in((2,62),(3,60),(4,57))]; pad(S_('a05'),X('a05'),COLD,22,CELLO)
tune(S_('a06')+.1,at('a06',2),62,PNO,42,None); pad(S_('a06'),at('a06',2),F__,18); note(CELLO,at('a06',2)+.2,3.2,50,34)
# ---- b
tune(S_('b01'),X('b01')+.05,122,FLU,56,PIZ,40,bass=54); note(BSN,S_('b02')+.05,.5,41,54); note(BSN,at('b02',1)+.1,.6,38,54); note(BSN,at('b02',1)+.9,.8,36,50); gliss(S_('b03')+.1,UP,50,.05); [note(TRP,at('b03',1)+.1*i,.12,77-i*2,54) for i in range(8)]; chord(BRASS,at('b03',2)+.15,.7,[41,53,56,62],70); hit(at('b03',2)+.14,49,66)
tip(S_('b04'),X('b04'),92,.9); note(TUBA,at('b04',1)+.3,.8,36,50); drops(at('b05',1)+.1,(53,52),1.,36,CELLO,1.4); tip(S_('b06'),X('b06'),84,.8); drops(at('b06',1)+.2,(72,69,65,67),.7,38,CLAR,.9); tip(S_('b07'),X('b07'),104); note(BSN,X('b07')-.6,.5,41,54); chord(BRASS,S_('b08')+.03,.5,[50,56,62,68],74); tip(at('b08',1)+.2,X('b08'),96,.8)
pad(S_('b09'),X('b09'),[38,45,50],26,TREM); [note(PNO,Z('b09',3,q),3.,38,48+6*i) for i,q in enumerate((.05,.38,.70))]; drums(at('b09',2),X('b09'),96,24,60); pad(S_('b10'),X('b10'),COLD,22,CELLO); drops(at('b10',1)+.6,(65,64),1.4,34)
# ---- c
tune(S_('c01'),X('c01'),144,TRP,58,GTR,46,bass=60); groove(S_('c01'),X('c01'),144); pad(S_('c01'),X('c01'),F__,36); tip(S_('c02'),X('c02'),120,1.05); drops(at('c02',2)+.2,(60,59,58),.5,42,BSN,.5); tip(S_('c03'),X('c03'),88,.9,ps=(38,45,41,45)); drops(S_('c03')+.4,(74,73,72),.8,36,CLAR,.8)
[note(GLK,S_('c04')+.15+.22*i,.5,p,46) for i,p in enumerate((77,81,84,81))]; [note(GLK,at('c04',1)+.10*i,.5,(77,81,84,89)[i%4],34) for i in range(int((at('c04',2)-at('c04',1))/.10))]; [note(GLK,at('c04',2)+.05+.22*i,.5,p,46) for i,p in enumerate((77,81,84,81))]
tip(S_('c05'),X('c05'),126); note(TUBA,at('c05',1)+.1,.6,41,56); chord(PIZ,at('c05',3)+.05,.3,[53,57,60,65],60); tune(S_('c06')+.05,X('c06'),76,FLU,52,HARP,32); pad(S_('c06'),X('c06'),F__,24); note(BSN,S_('c07')+.4,.5,41,50); chord(BRASS,at('c07',1)+.08,1.3,[37,49,53,56,62],72); hit(at('c07',1)+.07,49,64)
tune(S_('c08'),X('c08'),138,CLAR,58,PIZ,44,bass=58,start=8); groove(S_('c08'),X('c08'),138,.9); gliss(at('c08',2)+.05,UP,46); tip(S_('c09'),X('c09'),116); tune(S_('c10')+.05,at('c10',1),96,FLU,48,HARP,28); pad(at('c10',1),X('c10'),COLD,24,TREM); [note(PNO,at('c10',k)+.04,2.6,p,50) for k,p in((2,38),(3,37),(4,36))]
# ---- d
tune(S_('d01')+.05,X('d01'),92,PNO,50,HARP,32); pad(S_('d01'),X('d01'),F__,28); drops(at('d01',3)+.6,(65,64),.4,40,BSN,.5); tip(S_('d02'),X('d02'),108); tip(S_('d03'),at('d03',2),92,.8); note(BSN,at('d03',2)+.55,.6,36,54); note(BSN,at('d03',2)+1.2,.8,34,48)
tip(S_('d04'),at('d04',2),100,.8); chord(CEL,at('d04',2)+.05,1.6,[65,69,72,77],54); gliss(at('d04',2)+.1,UP,48,.045); chord(BRASS,S_('d05')+.02,.4,[50,56,62],66); tip(S_('d05')+.6,X('d05'),112); tune(S_('d06'),X('d06'),132,CLAR,56,PIZ,42,bass=56); gliss(at('d06',1)+.05,UP,44)
tune(S_('d07'),at('d07',2)+.2,84,CEL,50,HARP,34); pad(S_('d07'),at('d07',2)+.2,F__,30); tune(S_('d08')+.02,at('d08',1),132,TRP,56,GTR,44,bass=58); groove(S_('d08'),at('d08',1),132,.8); pad(at('d08',1),X('d08'),COLD,26,TREM); drops(at('d08',2)+.4,(65,64),1.2,32)
# ---- e
tip(S_('e01'),at('e01',1),92,.8); pad(S_('e02'),X('e02'),COLD,16,PADW); note(BSN,at('e02',1)+.3,.8,38,46); drops(S_('e03')+.3,(65,69,67),.9,34,CLAR,1.2); pad(at('e03',1),X('e04'),COLD,24,CELLO); [note(PNO,at('e04',k)+.05,2.8,p,42) for k,p in((0,57),(1,55),(2,53),(3,50))]
pad(S_('e05'),X('e05'),[38,45,50],24,TREM); drops(S_('e05')+.5,(74,73),1.6,30,VIB); drums(at('e05',2),X('e05'),76,22,48); note(PNO,at('e05',3)+.1,3.,38,50); drops(S_('e06')+.5,(69,67),1.4,32); tune(at('e06',1)+.1,X('e06')+.2,64,CEL,40,None); pad(at('e06',1),X('e06')+.3,B__,20)
tune(S_('e07')+.2,at('e07',3),60,PNO,40,None); pad(S_('e07'),at('e07',3),D__,20); note(CELLO,S_('e08')+.3,3.2,50,36); note(PNO,S_('e09')+.9,4.,38,52); pad(S_('e09'),X('e09'),FEAR,24,TREM)
# ---- f: he waits
note(PNO,at('f01',1)+.3,3.,57,32); tune(at('f01',2)+.1,X('f02')+.2,58,PNO,44,None); pad(at('f01',3),X('f02')+.3,D__,18); drops(S_('f05')+.2,(65,67,69),.5,34,CLAR,.9)      # f03 f04 f06: nothing
tune(S_('f07')+.05,X('f07')+.3,96,MBOX,52,HARP,34); pad(S_('f07'),X('f07')+.3,F__,34); tune(at('f07',2),X('f07')+.3,96,STR,46,start=8); drops(S_('f08')+.4,(72,69,65),1.5,30,MBOX,2.6); note(CELLO,at('f08',1)+.3,3.2,50,34)
note(PNO,X('f09')-1.0,4.,65,32); drops(S_('f10')+.4,(65,64),1.8,32); note(CELLO,at('f10',1)+.3,3.6,46,40); pad(at('f10',1),X('f10')+.2,[46,53,57,62],20)
# ---- g
pad(S_('g01'),X('g01'),COLD,24,TREM); [note(PNO,S_('g01')+t,2.,p,46) for t,p in((1.7,57),(2.5,53))]; note(PNO,at('g01',1)+.1,4.,38,54); drops(at('g01',2)+.4,(65,64,62),1.2,32); drops(S_('g02')+.3,(69,67,65,64),1.7,32); pad(S_('g02'),X('g03')+.2,D__,20,CELLO); note(CELLO,at('g04',2)+.4,3.4,45,36)
tune(S_('g05')+.1,X('g05')+.1,84,STR,40,PIZ,34,start=8); tune(S_('g06'),X('g06')+.2,144,FLU,60,GTR,48,bass=60); tune(at('g06',1),X('g06')+.2,144,HRN,56,STR,34,oct_=0,start=0); groove(at('g06',1),X('g06'),144); pad(at('g06',1),X('g06')+.2,F__,44); chord(BRASS,at('g06',1)+.03,1.,[41,53,57,60,65],66)
tune(S_('g07')+.1,at('g07',3),72,PNO,46,HARP,28); pad(S_('g07'),at('g07',3),F__,24); drops(S_('g08')+.4,(65,67),1.2,32,CEL); tune(at('g08',2)+.1,at('g08',4),66,CEL,46,HARP,26); note(CELLO,at('g08',4)+.2,3.,50,38); drops(S_('g09')+.4,(65,64,62),1.3,34); pad(S_('g09'),X('g09')+.3,D__,24); note(PNO,S_('g10')+.1,4.,38,58); pad(S_('g10'),X('g10'),FEAR,28,TREM)
# ---- h
pad(S_('h01'),X('h02'),[38,45,53],24,CELLO); drops(S_('h01')+.6,(65,64),2.0,32); tune(at('h02',1)+.1,X('h02')+.2,54,PNO,42,None); [note(BASS,t,1.6,26,40) for t in np.arange(S_('h03')+.1,X('h03')-.4,1.4)]; pad(at('h03',2),X('h03'),[38,45,50,56],24,TREM)      # then nothing until he is no donkey
chord(BRASS,at('h05',3)+D_(nth('h05',3))*.62,.9,[41,53,57,60,65],60); tip(S_('h06'),X('h06'),112); tune(S_('h07')+.1,X('h07'),112,CLAR,52,PIZ,38,bass=50); chord(BRASS,S_('h08')+.02,.8,[38,50,56,62],76); drums(S_('h08'),X('h08'),132,44,80); pad(S_('h08'),X('h09'),[38,44,50,56],36,TREM); note(BASS,at('h09',2)+.1,3.,26,72); chord(BRASS,at('h09',2)+.1,1.4,[38,45,50,57,62],78)
# ---- i
run_(S_('i01'),X('i01'),164,1.15); drums(S_('i01'),X('i01'),164,56,80); pad(S_('i01'),X('i01'),[38,45,50,57],42,TREM); pad(S_('i02'),X('i02'),COLD,30,TREM); chord(BRASS,at('i02',1)+.05,1.4,[41,53,57,60],58); drums(S_('i03'),X('i03'),150,40,84); pad(S_('i03'),X('i03'),[43,50,55,59],40,TREM)
tune(at('i04',1),at('i04',4),150,TRP,66,STR,46,bass=66); pad(at('i04',1),at('i04',4),F__,54,BRASS); groove(at('i04',1),at('i04',4),150,1.2); chord(BRASS,at('i04',1)+.02,1.,[41,53,60,65,69],80); tip(at('i04',4),X('i05'),104,.9); drops(at('i05',1)+.2,(74,73,72),.6,36,CLAR,.7)
chord(BRASS,S_('i06')+.05,2.,[38,45,50,57],70); pad(S_('i06'),at('i06',4),[38,45,50],40,TREM); drums(S_('i06'),at('i06',4),120,40,66); note(BSN,at('i06',4)+.3,.4,41,54); run_(S_('i07'),X('i07'),168,1.2); drums(S_('i07'),X('i07'),168,56,92); pad(S_('i07'),X('i07'),[38,44,50,56],46,TREM)
tune(S_('i08')+.02,X('i08')+.1,92,HRN,66,STR,46); pad(S_('i08'),X('i08')+.2,F__,54); chord(TIMP,S_('i08')+.02,1.,[41],80); pad(S_('i09'),at('i09',1),[46,53,58],36,TREM); tune(at('i09',1),X('i09'),88,BRASS,64,STR,44,start=8); pad(at('i09',1),X('i09'),B__,52); drums(at('i09',1),X('i09'),88,44,76)
run_(S_('i10'),X('i10'),156,1.2,(41,41,45,41,48,45,43,40)); note(BSN,at('i10',1)+.1,.6,38,58); tune(S_('i11')+.1,X('i11')+.1,72,CEL,50,HARP,34); pad(S_('i11'),X('i11')+.1,F__,30); [note(GLK,Z('i11',2,.12+.21*i),1.,p,48) for i,p in enumerate((65,69,72,77,81))]; tune(S_('i12'),at('i12',2),108,CLAR,54,PIZ,42); chord(BRASS,at('i12',2)+.05,1.4,[37,49,55,61],72); drums(at('i12',2),X('i13'),160,50,96)
run_(S_('i13'),X('i13'),172,1.3); pad(S_('i13'),X('i13'),[38,45,50,57,62],52,TREM); chord(BRASS,at('i13',2)+.05,.9,[38,50,57,62],82); pad(S_('i14')+.2,X('i14')+.3,[34,46,53,58,62],56); note(CELLO,S_('i14')+.6,4.,46,50); tune(at('i14',1),X('i14')+.5,60,HRN,54,None,start=8)
# ---- j
tune(S_('j01')+.05,at('j01',3),84,FLU,46,HARP,30); pad(S_('j01'),at('j01',3),F__,28); pad(at('j01',3),X('j01')+.2,COLD,20,CELLO); drops(S_('j02')+.6,(74,73),1.4,30,VIB); note(PNO,at('j02',2)+.1,3.2,38,46); drops(S_('j03')+.5,(65,64),1.6,32)
note(CELLO,S_('j04')+.6,3.4,46,34); tune(S_('j05')+.2,X('j05')+.2,60,PNO,44,HARP,24); pad(S_('j05'),X('j05')+.3,B__,22)                       # his last words: nothing, then the whole tune
t_=X('j07')-1.55; tune(t_,X('j07')+.1,66,PNO,50,HARP,30); pad(t_,X('j07')+.2,F__,30); tune(X('j07')+.1,X('j08'),72,CLAR,46,PIZ,30,start=2); tune(S_('j09')+.3,X('j09')+.3,63,STR,52,HARP,32); pad(S_('j09'),X('j09')+.3,F__,36); note(HRN,at('j09',2)+.1,3.4,65,44)
# ---- k
chord(PIZ,S_('k01')+.1,.4,[53,57,60,65],56); tune(S_('k01')+.5,X('k01')+.1,126,FLU,58,GTR,46,bass=56); tune(S_('k02'),X('k02'),96,CEL,52,HARP,36); gliss(at('k02',2)+.5,UP,48); tune(S_('k03')+.1,X('k03')+.3,76,STR,58,HARP,36); pad(S_('k03'),X('k03')+.3,F__,42); tune(S_('k04'),X('k04')+.2,112,CLAR,56,PIZ,42,bass=54)
tune(S_('k05')+.1,at('k05',2),84,PNO,52,HARP,34); tune(at('k05',2),X('k05')+.4,132,HRN,66,GTR,48,bass=62); tune(at('k05',3),X('k05')+.4,132,STR,58,oct_=0,start=8); pad(at('k05',2),X('k05')+.4,F__,54); groove(at('k05',2),X('k05')+.2,132,1.05)
drops(S_('k06')+.7,(65,69),1.7,32,VIB); pad(S_('k06'),X('k06'),COLD,18,PADW); tune(S_('k07')+.1,X('k07')+.1,58,MBOX,50,None); pad(at('k07',2),X('k07')+.2,D__,20); drops(S_('k08')+.5,(65,67,69,72),1.1,34); pad(at('k08',1),X('k08')+.2,F__,30); note(HRN,at('k08',1)+.8,3.,60,36)
tip(S_('k09'),X('k09'),96,.9); note(BSN,S_('k10')+.05,.4,41,50); [note(GLK,at('k10',1)+.1+.18*i,.7,p,48) for i,p in enumerate((77,81,84,89))]; chord(PIZ,END-.95,.4,[41,53,57,60,65],66); chord(BRASS,END-.95,.5,[41,53,57,60,65],58)
lay_pads(); music=render(list(ev))
# ================================================================ voices of animals, made here
def saw(f): ph=np.cumsum(f)/SR; return 2*(ph%1)-1
def bark(t,g=.5,f=300,p=0.,d=.17):
    u=tt(d); F=f*(1+.75*np.sin(np.pi*np.minimum(1,u/d*1.3))**2-.3*u/d); x=saw(F)+.7*nz(d)[:len(u)]; put(fx,(bp(x,350,1100)+.7*bp(x,1300,2700))*np.minimum(1,u*160)*np.exp(-u/(d*.36)),t,g*2.1,p)
def howl(t,d=1.8,g=.2,f=360,p=0.):
    u=tt(d); k=u/d; F=f*(1+.62*np.sin(np.pi*np.minimum(1,k*1.15))**.7)*(1+.012*np.sin(2*np.pi*5.4*u)); ph=2*np.pi*np.cumsum(F)/SR; put(fx,(np.sin(ph)+.5*np.sin(2*ph)+.22*np.sin(3*ph))*np.minimum(1,np.minimum(u*6,(d-u)*3.2)),t,g*.55,p)
def meow(t,g=.3,f=560,d=.5,p=0.): u=tt(d); F=f*(1+.45*np.sin(np.pi*u/d)-.25*u/d); x=saw(F); put(fx,(bp(x,700,1500)*(1-u/d)+bp(x,1500,3000)*np.sin(np.pi*u/d))*np.sin(np.pi*u/d)**.6,t,g*1.5,p)
def moo(t,g=.3,f=118,d=1.3,p=0.): u=tt(d); F=f*(1+.22*np.sin(np.pi*np.minimum(1,u/d*1.2))-.14*u/d); x=saw(F)+.4*saw(F*1.006); put(fx,(lp(x,420)+.35*bp(x,600,1300)*np.minimum(1,u*2.))*np.minimum(1,np.minimum(u*7,(d-u)*4)),t,g,p)
def coo(t,g=.22,f=430,p=0.): [put(fx,(lambda u,dd:np.sin(2*np.pi*np.cumsum(f*(1+.10*np.sin(np.pi*u/dd))*(1+.02*np.sin(2*np.pi*24*u)))/SR)*np.sin(np.pi*u/dd)**.7)(tt(dd),dd),t+o,g*a,p) for o,dd,a in((0,.16,.7),(.20,.36,1.),(.60,.14,.6))]
def caw(t,g=.3,f=620,p=0.): u=tt(.28); x=saw(f*(1-.25*u/.28)*(1+.10*np.sign(np.sin(2*np.pi*70*u))))+.8*nz(.28)[:len(u)]; put(fx,bp(x,800,2600)*np.sin(np.pi*u/.28)**.5,t,g*1.2,p)
def honk(t,g=.3,f=250): u=tt(.42); put(fx,bp(saw(f*(1+.10*np.sin(2*np.pi*22*u))),300,2600)*np.sin(np.pi*u/.42)**.5,t,g)
def camel(t,d=.8,g=.26,f=104): u=tt(d); put(fx,bp(saw(f*(1+.15*np.sin(2*np.pi*7*u)))+.4*nz(d)[:len(u)],140,900)*np.sin(np.pi*u/d)**.5,t,g*1.3)
def chirp(t,n=4,g=.10,p=0.): [put(fx,(lambda u:np.sin(2*np.pi*np.cumsum(3300+1500*np.sin(np.pi*u/.07))/SR)*np.hanning(len(u)))(tt(.07)),t+.11*i,g,p) for i in range(n)]
def bub(t,n=5,g=.16): [put(fx,(lambda u,f:np.sin(2*np.pi*np.cumsum(f*(1+1.6*u/.07))/SR)*np.hanning(len(u)))(tt(.07),rng.uniform(380,800)),t+rng.uniform(.05,.12)*i,g) for i in range(n)]
def splat(t,g=.8,d=.9): u=tt(d); put(fx,bp(nz(d),350,6000)*np.exp(-u/(d*.24))*np.minimum(1,u*90),t,g*.55); put(fx,lp(nz(d),240)*np.exp(-u/(d*.2)),t,g*1.5)
def thunder(t,g=.8,d=2.8): u=tt(d); put(fx,lp(nz(d),130,3)*np.exp(-u/(d*.3))*(1+.6*np.sin(u*11))*np.minimum(1,u*14),t,g*4.); put(fx,bp(nz(.5),900,6000)*np.exp(-tt(.5)/.08),t,g*.22)
def knock(t,g=1.): put(fx,modes(150,((1,1,.2),(2.2,.5,.1)),.16,.4),t,g); put(fx,lp(nz(.12),500)*np.exp(-tt(.12)/.02),t,g*1.4)
def creak(t,d=.8,g=.14): u=tt(d); put(fx,bp(saw(70+40*np.sin(np.pi*u/d)+12*np.sin(u*31)),500,2400)*np.hanning(len(u)),t,g)
def slip(t): u=tt(.45); put(fx,np.sin(2*np.pi*np.cumsum(420+1500*(u/.45)**1.5)/SR)*np.hanning(len(u))**.5,t,.17)
def cont(a,b,x,g,fade=.18): u=np.arange(len(x))/SR; d=len(x)/SR; put(fx,x*np.minimum(1,np.minimum(u/fade,(d-u)/fade)),a,g)
def paws(a,b,gap=.115,g=.16): [step(t,g*rng.uniform(.6,1.),rng.uniform(-.2,.2)) for t in np.arange(a+.05,b-.05,gap)]
people_noises()
R=rng
def pack(a,b,g=.4,rate=5.): [bark(t,g*R.uniform(.4,1.),R.uniform(210,420),R.uniform(-.8,.8)) for t in np.sort(R.uniform(a,b,int((b-a)*rate)))]
# a, b
[howl(S_('a01')+.1+.55*i,R.uniform(1.5,2.4),.26,R.uniform(290,430),(-.6,.5,-.2,.7,0)[i]) for i in range(5)]; pack(at('a01',1),at('a01',3),.42,6); pack(at('a01',3)+.3,X('a01'),.16,4); put(fx,bp(nz(.35),500,3500)*np.hanning(int(.35*SR)),Z('a01',3,.12),.3); [hb(t,.18) for t in np.arange(at('a01',4),X('a01')-.2,.6)]; bark(at('a02',0)+.05,.6,300); bark(at('a02',0)+.4,.5,310); bark(at('a02',1)+.05,.6,240); bark(at('a02',2)+.30,.34,190,0,.26); boom(at('a02',2)+.05,.4); pack(S_('a03'),X('a03')-.5,.13,4); meow(at('a03',1)+.7,.10,420,.7)
coo(at('a04',1)+.05,.2); moo(at('a04',2)+.1,.28); meow(at('a04',3)+.1,.18); chirp(at('a05',1)+.2,5,.10); [tick(t,.16,1700) for t in np.arange(S_('a06')+.2,X('a06'),1.)]
[tick(S_('b01')+.3+.21*i,.10,3300) for i in range(9)]; latch=lambda t,g=.6:(put(fx,modes(1500,((1,1,.06),(1.6,.5,.04)),.05,.4),t,g*.5),put(fx,wood(260,.1),t+.05,g*.5)); latch(at('b01',1)+.05); creak(at('b01',1)+.15,.6,.10); put(fx,modes(620,((1,1,.2),(2.3,.6,.12)),.25,.4),Z('b03',0,.75),.4); slip(at('b03',1)+.05); whoosh(at('b03',1),.8,.34,300,2400); splat(at('b03',2)+.12,.7,.6); boom(at('b03',2)+.12,.6); bub(S_('b04')+.2,7,.18)
bark(at('b05',1)+.12,.20,170,.3,.2); bark(S_('b07')+.2,.10,170,.3,.2); howl(at('b08',1)+.05,.9,.06,190); howl(at('b09',1)+.1,1.4,.2,330); pack(at('b09',2),at('b09',3)-.05,.4,8); pack(at('b09',3),X('b09'),.16,5); [bark(Z('b09',3,q),.26,200,.1,.25) for q in(.06,.38,.70)]; pack(S_('b10'),X('b10'),.05,3)
# c
[f_(t) for f_,t in zip([lambda t:bark(t,.3,330,-.5),lambda t:caw(t,.22,600,.4),lambda t:coo(t,.2,430,-.2),lambda t:meow(t,.2,560,.45,.5),lambda t:chirp(t,5,.10,-.6),lambda t:bark(t,.26,240,.6),lambda t:caw(t,.2,680,-.4),lambda t:coo(t,.18,400,.5),lambda t:chirp(t,6,.1,.3)]*2,np.arange(S_('c01')+.1,X('c01'),.27))]; coo(S_('c02')+.1); coo(at('c02',2)+.1,.18,390); meow(Z('c03',0,.5),.14,460,.6); bub(S_('c04')+.1,6); bub(at('c04',1)+.1,12,.12); bub(at('c04',2)+.05,5); camel(at('c05',1)+.1,1.); [tick(Z('c05',2,q),.35,2300) for q in(.22,.30,.52,.72)]; honk(at('c05',3)+.02,.3); moo(S_('c06')+.2,.14,112,1.4,-.4); moo(at('c06',1)+.1,.12,126,1.1,.4); [moo(at('c07',1)+.03*i,.18,f,1.2,p) for i,(f,p) in enumerate(((150,-.5),(172,.1),(138,.5),(190,.2)))]
caw(S_('c08')+.1,.24); caw(at('c08',1)+.05,.24,560); [put(fx,modes(R.uniform(2600,4200),((1,1,.2),(1.5,.6,.15)),.25,.2),at('c08',2)+.1+.07*i,.10) for i in range(7)]; [put(fx,wood(900,.05),at('c08',3)+.5+.09*i,.3) for i in range(5)]; coo(S_('c09')+.05); chirp(S_('c10')+.2,3,.05,.6); note_=None; boom(at('c10',2),.3); camel(at('c10',3)+.05,.5,.16); bub(at('c10',4)+.05,6)
# d
bark(S_('d02')+.15,.26,380,0,.12); bark(at('d04',1)+.05,.18,340,0,.13); bark(at('d04',2)+.05,.26,400,0,.12); splat(S_('d05')+.02,.5,.4); whoosh(S_('d05'),.3,.3,800,6000); bark(at('d06',3)+.05,.3,360,0,.14); put(fx,modes(310,((1,1,.5),(2.76,.6,.35),(5.4,.3,.2)),1.1,.4),Z('d07',2,.80),.9); boom(Z('d07',2,.80),.4); paws(S_('d08'),at('d08',1)); chirp(at('d08',1)+.3,4,.07)
s=nth('d08',2); m_=nz(D_(s)); cont(s['t0'],s['t1'],bp(m_,200,900)*np.linspace(1,0,len(m_)),.10)
# e: what he hears
s=nth('e01',1); u=tt(D_(s)+.05); vac=lp(saw(118+6*np.sin(u*2)+26*np.minimum(1,u*3)),900)*.5+.8*bp(nz(D_(s)+.05),300,3800)[:len(u)]*(.8+.2*np.sin(u*37)); cont(s['t0'],s['t1'],vac,.34); s=nth('e03',1); cont(s['t0'],s['t1'],bp(nz(D_(s)),900,8000)*.5+hp(nz(D_(s)),3000)*.3,.20,.4)
for k in(0,1): s=nth('e04',k); cont(s['t0']+.1,s['t1'],bp(nz(D_(s)-.1),(250,500)[k],(900,1500)[k])*(.6+.4*np.sin(tt(D_(s)-.1)*np.pi*2*(4.1,5.2)[k])),.22)
s=nth('e04',2); cont(s['t0'],s['t1'],sum(bp(nz(D_(s)),f,f*2.2)*(.6+.4*np.sin(tt(D_(s))*2*np.pi*r)) for f,r in((220,4),(420,5.3),(800,3.4)))*np.linspace(1,.1,int(D_(s)*SR)),.20); meow(S_('e05')+.4,.12,420,.6); chirp(at('e06',1)+.15,5,.14); chirp(at('e06',2)+.4,2,.06)
def surf(a,b,g): d=b-a; u=tt(d); cont(a,b,(lp(nz(d),500)[:len(u)]*1.4+.5*bp(nz(d),700,4500)[:len(u)])*(.45+.55*np.sin(np.pi*2*u/3.4-1.2)**2),g,.5)
surf(at('e07',1)+.2,X('e07')+.3,.22); surf(S_('e08'),X('e08'),.10); [bark(Z('e09',0,q),.22,300,-.2,.22) for q in(.55,.72)]; pack(S_('e09'),X('e09'),.06,3)
# f, g
[tick(t,.20,1700) for t in np.arange(S_('f01')+.1,X('f04'),1.)]; [tick(t,.13,1700) for t in np.arange(S_('f05')+.1,X('f06'),1.)]; [tick(t,.13,1700) for t in np.arange(S_('f09')+.1,X('f10'),1.)]; paws(at('f01',2)+.1,at('f01',3),.30,.16); latch(S_('f07')+.05); paws(S_('f07'),at('f07',1),.12,.12); paws(at('f07',2),at('f07',3),.115,.16); bounce(at('f08',1)+.3,.3); bounce(at('f08',1)+.7,.16); put(fx,modes(1900,((1,1,.1),(1.5,.4,.1)),.12),S_('f08')+.3,.10); put(fx,modes(1900,((1,1,.1),(1.5,.4,.1)),.12),at('f10',1)+.2,.08)
paws(at('g01',2)+.1,X('g01'),.26,.16); coo(S_('g02')+.1,.12); [step(at('g02',3)+.3+.7*i,.3) for i in range(3)]; put(fx,wood(300,.2),S_('g05')+.7,.6); put(fx,lp(nz(.3),300)*np.hanning(int(.3*SR)),at('g05',2)+.05,.6); [put(fx,bp(nz(.08),500,2600)*np.hanning(int(.08*SR)),S_('g06')+.2+.17*i,.2) for i in range(8)]; paws(at('g06',1),X('g06'),.11,.2); bark(at('g06',1)+.2,.3,300); bark(at('g06',2)+.3,.3,320); [bounce(Z('g06',3,q),.3) for q in(.1,.42,.75)]; bark(at('g06',3)+.3,.24,310)
s=nth('g07',3); u=tt(D_(s)+.2); cont(s['t0']-.1,s['t1'],sum(bp(nz(D_(s)+.2),f*.8,f*1.25)[:len(u)]*(.4+.6*np.sin(u*w_+f)**2) for f,w_ in((300,1.3),(520,2.1),(260,.9)))*1.6,.30,.4); bark(at('g08',2)+.02,.08,340,0,.12); paws(at('g09',1),X('g09'),.3,.10); howl(S_('g10')+.1,1.9,.2,330,-.4); howl(S_('g10')+.6,1.8,.2,410,.4); pack(S_('g10')+.8,X('g10'),.24,6)
# h
[tick(t,.24,1500) for t in np.arange(S_('h02')+.1,at('h04',0)+.4,1.)]; paws(at('h02',1)+.1,at('h02',2),.34,.14); [hb(t,.2) for t in np.arange(at('h03',1),X('h03'),.8)]; [put(fx,bp(nz(.2),500,2400)*np.hanning(int(.2*SR)),S_('h05')+.25+.5*i,.10) for i in range(4)]; bark(at('h05',2)+.02,.2,180,0,.2); coo(S_('h06')+.1,.2); whoosh(Z('h06',0,.45),.8,.25,400,2400); put(fx,lp(nz(.2),400)*np.exp(-tt(.2)/.04),Z('h06',0,.95),1.1); [knock(S_('h08')+.1+.17*i,1.) for i in range(6)]; opened_=at('h08',1); latch(opened_); creak(opened_+.03,.35,.14); s=nth('h08',2); cont(s['t0'],X('h08'),bp(nz(X('h08')-s['t0']),400,2600)*(.5+.5*np.sin(tt(X('h08')-s['t0'])*2*np.pi*4.6)**2),.24); bark(at('h09',1)+.03,.3,220,0,.2)
# lightning where it is seen
for s in SHOTS:
    for f in s.get('livefx',[]):
        if getattr(f,'__qualname__','').startswith('flash_') : [thunder(s['t0']+k+.12,.55) for k in f.__closure__[[c for c in f.__code__.co_freevars].index('ts')].cell_contents]
# i
for l in('i01',): [splat(t,.16,.25) for t in np.arange(S_(l)+.1,X(l),.21)]
bark(at('i01',0)+.3,.3,260,.3); s=nth('i02',0); cont(s['t0'],s['t1'],bp(nz(D_(s)),300,1500)*(.6+.4*np.sin(tt(D_(s))*2*np.pi*4.4)),.14); [whoosh(at('i04',1)+.15*i,.5,.18,300,2200,(-.6,.6)[i%2]) for i in range(8)]; [coo(t,.18,R.uniform(380,480),R.uniform(-.7,.7)) for t in np.arange(at('i04',1)+.1,at('i04',3),.22)]; [caw(t,.24,R.uniform(520,720),R.uniform(-.7,.7)) for t in np.arange(at('i04',3),at('i04',4),.14)]; [caw(t,.10,R.uniform(520,720),R.uniform(-.7,.7)) for t in np.arange(at('i04',1)+.3,at('i04',3),.4)]; [put(fx,modes(3300,((1,1,.05),),.06),at('i04',4)+.4+.12*i,.10) for i in range(4)]; meow(S_('i05')+.2,.22,460,.7); meow(at('i05',1)+.1,.12,400,.5)
splat(at('i06',1)+.2,1.,1.4); bark(at('i06',4)+.05,.2,360,0,.13); splat(S_('i07')+.15,.8); splat(Z('i07',0,.6),.8); splat(at('i07',1)+.05,.9,1.); splat(at('i07',2)+.12,1.,1.2); bub(at('i07',2)+.5,10,.18); splat(S_('i08')+.02,.8); [put(fx,bp(nz(.22),300,1600)*np.hanning(int(.22*SR)),t,.18) for t in np.arange(S_('i08')+.3,X('i08'),.45)]; moo(at('i09',1)+.1,.34,104,1.9,-.2); moo(at('i09',1)+.35,.26,126,1.7,.4); moo(at('i09',2)+.02,.14,112,.7)
paws(S_('i10'),at('i10',1),.20,.4); [moo(S_('i10')+.2+.5*i,.18,f,.5,(-.3,.3)[i%2]) for i,f in enumerate((150,128,160,140)) if S_('i10')+.2+.5*i<at('i10',1)]; moo(at('i10',1)+.05,.2,118,.6); [bark(Z('i11',2,.12+.19*i),.09,760+40*i,(-.4,.4)[i%2],.08) for i in range(5)]; coo(at('i11',4)+.1,.18); [bark(t,.08,R.uniform(700,900),R.uniform(-.4,.4),.07) for t in np.arange(S_('i12')+.3,at('i12',2),.31)]; creak(at('i12',2)+.02,1.2,.40); creak(at('i12',2)+.5,.9,.30); [put(fx,wood(R.uniform(140,260),.2),t,.6) for t in np.arange(S_('i13')+.05,at('i13',1),.13)]; paws(at('i13',1),at('i13',2),.10,.4); moo(at('i13',1)+.2,.16,140,.7); [put(fx,wood(R.uniform(160,320),.25),at('i13',2)+.05+.05*i,1.1) for i in range(5)]; splat(at('i13',2)+.15,1.)
s=nth('i14',0); creak(s['t0']+.15,1.6,.5); creak(s['t0']+.9,1.6,.45); u=tt(D_(s)); cont(s['t0'],X('i14'),lp(nz(X('i14')-s['t0']),130,3)*1.,3.2,.6); [put(fx,wood(R.uniform(120,240),.3),Z('i14',0,q),.9) for q in(.35,.45,.55,.62,.7)]; [splat(Z('i14',0,q),1.3,1.8) for q in(.55,.72,.80)]
# j, k
[bark(t,.06,R.uniform(700,900),R.uniform(-.4,.4),.07) for t in np.arange(S_('j01')+.2,at('j01',3),.45)]; s=nth('j01',3); cont(s['t0'],s['t1'],bp(nz(D_(s)),900,8000)*.6,.16,.4); meow(S_('j02')+.3,.10,400,.6); [tick(t,.13,1700) for t in np.arange(S_('j04')+.1,X('j07')-1.6,1.)]; put(fx,bp(nz(.3),500,2400)*np.hanning(int(.3*SR)),at('j07',1)+.2,.12); bub(S_('j08')+.2,9,.2); bark(at('j09',1)+.12,.5,250,0,.2); knock(S_('k01')+.05,.4)
[put(fx,wood(R.uniform(150,200),.15),S_('k03')+.05+.11*i,.6) for i in range(4)]; [put(fx,lp(nz(.12),500)*np.exp(-tt(.12)/.03),S_('k03')+q,.7) for q in(.9,1.1)]; [bark(t,.13,R.uniform(620,820),R.uniform(-.5,.5),.08) for t in np.arange(S_('k04')+.1,at('k04',1),.33)]; [tick(t,.18,1700) for t in np.arange(S_('k05')+.1,at('k05',2),1.)]; paws(at('k05',1)+.1,at('k05',2),.26,.16); bark(at('k05',2)+.3,.3,280); latch(X('k05')-.05 if 0 else at('k05',3)-.2,.7); paws(at('k05',3),X('k05'),.11,.2); bark(at('k05',3)+.4,.3,300); bark(at('k05',3)+.75,.16,720,.3,.08)
s=nth('k07',2); d_=.8*D_(s); cont(Z('k07',2,.10),Z('k07',2,.9),bp(nz(d_),350,1700)*np.abs(np.sin(tt(d_)*np.pi*1.5))**.6,.17,.2); put(fx,modes(620,((1,1,.2),(2.3,.6,.12)),.2,.3),at('k07',3)-.05,.16); latch(at('k08',1)+.1,.4); bub(S_('k09')+.4,8,.16); bub(at('k10',1)+.05,9,.16)
# the air of places
rs=mask(lambda s:s['mood']=='storm' and s['set'] not in('foyer','loft'),.1); ri=mask(lambda s:s['set'] in('foyer','loft') and s['mood']=='storm',.0); rd=mask(lambda s:s['mood']=='rain'); fl_=mask(lambda s:s['set'] in('flood','floodx'),.1); dy=mask(lambda s:s['set'] in('river','zoo','town') and s['mood'] in('day','gold')); ng=mask(lambda s:s['mood']=='night')
rain=hp(nz(NN/SR+.01)[:NN],1600)*.5+bp(nz(NN/SR+.01)[:NN],500,3000)*.6; air(rain,rs,.020); air(lp(rain,1200),ri,.022); air(rain,rd,.008); air(sea_(.9),fl_,.030); air(wind_(.12),rs,.010); air(gullcry(4.,7)*0+bp(n2,2200,5200)*lfo(0,1.,1.7)**6,dy,.006); air(low,mask(lambda s:s['set']=='town'),.030); air(sea_(.05),mask(lambda s:s['set']=='river'),.007); air(bp(n2,4200,5200)*lfo(.2,1.,.45),ng,.004); air(low,mask(lambda s:s['set'] in('den','foyer','home','klas','coach')),.012)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}; C_=[(0,1.05)]
for l,v in dict(a02=.9,a04=1.1,a05=.8,a06=.75,b01=1.,b03=1.1,b04=.9,b09=.95,c01=1.15,c02=1.,c08=1.1,c10=.9,d01=1.,d07=1.05,d08=1.05,e01=.9,e03=.8,e07=.75,f01=.7,f07=1.05,f08=.75,f10=.8,g01=.9,g05=1.,g06=1.2,g07=.95,g09=.9,h01=.8,h03=.75,h05=.95,h08=1.1,i01=1.15,i04=1.25,i05=1.,i06=1.1,i08=1.25,i09=1.2,i11=.95,i12=1.05,i13=1.2,i14=1.15,j01=.9,j03=.7,j05=.75,j07=.95,j09=1.1,k01=1.05,k03=1.1,k05=1.25,k06=.75,k07=.85,k08=.9,k09=1.).items(): C_.append((S_(l),v))
finish(music,.036,spec=hall_('a02 a06 e07 f04 f06 f08 f09 f10 g03 g08 h03 j04 j05 j06 j07 k07 k08',.05),curve=sorted(C_)+[(END-.8,1.1),(END,.9)])
