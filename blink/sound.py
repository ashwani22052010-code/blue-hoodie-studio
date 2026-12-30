"""Music and noises of 'blink'. One tune of four bars: it runs when he plays, it opens wide on the moon and on the far planet, a music box has it when she draws, one finger of a piano when he has lost everything.
Every blink has the same sound: air that is drawn in, a click, and the ring of a glass. In the kitchen of eight years later there is nothing, only a clock."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k))
FLU,HRN,TIMP,VIB,GLK,GTR,MBOX,PADW,TRP,TUBA,ACC=73,60,47,11,9,24,10,89,56,58,21
MEL=((0,67,1),(1,74,1),(2,72,.5),(2.5,71,.5),(3,67,1),(4,64,1.5),(5.5,66,.5),(6,67,2),(8,69,1),(9,76,1),(10,74,.5),(10.5,72,.5),(11,71,1),(12,69,1.5),(13.5,71,.5),(14,74,2))
CH=((43,(59,62,67)),(40,(59,64,67)),(45,(57,60,64)),(38,(57,62,66))); VO_={0:[43,55,59,62,67],1:[40,52,59,64,67],2:[45,52,57,60,64],3:[38,54,57,62,66]}; TUNES=[]; PADS=[]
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
UP=(55,59,62,67,71,74,79,83); G__,E__,A__,D__=VO_[0],VO_[1],VO_[2],VO_[3]; C__=[36,52,55,60,67]; COLD=[40,47,52,59]; FEAR=[40,41,47]
wait1=lambda a,b,gap=1.9,v=34: [note(PNO,t,3.,(67,71,74,71)[i%4],v) for i,t in enumerate(np.arange(a,b-.6,gap))]
lift=lambda t,v=46:(gliss(t,UP,v,.045),note(GLK,t+.36,1.6,86,v))
# ---- a
pad(S_('a01'),X('a01'),G__,30); drops(S_('a01')+.1,(67,74,79),.7,44,CEL); t=at('a02',0); tune(t,at('a02',2),168,HRN,60,STR,46,bass=58); groove(t,at('a02',2),168,1.); pad(at('a02',2),X('a02'),[40,46,52,58],40,TREM); drums(at('a02',2),X('a02'),168,50,90); tune(S_('a03'),X('a03'),144,CLAR,50,PIZ,38,bass=48)
pad(S_('a04'),X('a05'),FEAR,26,TREM); note(PNO,S_('a04')+.1,4.,40,54); [note(PNO,at('a04',2)+t,3.,p,46) for t,p in((.1,52),(1.3,51))]; note(CELLO,S_('a05')+.2,3.4,47,40); wait1(at('a05',1)+.2,X('a05'),1.35,42)
# ---- b
tip(S_('b01'),at('b01',2),84,.75); note(BSN,at('b01',1)+.3,.6,43,44); pad(at('b01',2),X('b01'),COLD,20,TREM); tune(S_('b02')+.1,X('b02'),92,MBOX,46,None); pad(S_('b02'),X('b02'),E__,14); note(GLK,S_('b03')+.1,1.6,86,50); drops(at('b03',1)+.1,(62,61),.5,46,BSN,.5); tip(S_('b04'),X('b04'),116,.95); note(TUBA,X('b04')-.45,.35,43,50)
tune(S_('b05'),at('b05',2),148,FLU,54,GTR,42,bass=52); tune(at('b05',2),X('b05'),132,GTR,54,HARP,32); note(BSN,Z('b06',0,.62),.5,43,56); note(BSN,Z('b06',0,.80),.9,38,52); tip(S_('b07'),X('b07'),72,.8,(40,46,43,46,38,45,40,43),(58,61)); note(TUBA,at('b07',2)+1.0,.8,40,50); pad(S_('b08'),X('b08'),G__,18); drops(S_('b08')+.3,(79,83,86),.9,36,CEL,2.); note(CEL,at('b08',2)+.2,2.,91,40)
tune(S_('b09')+.1,X('b09'),126,CLAR,50,PIZ,38,bass=46); tune(S_('b10')+.1,X('b10'),92,MBOX,48,None); drops(at('b10',1)+.5,(71,67),.7,40)
# ---- c
[tick(t,.34,1500) for t in np.arange(S_('c01')+.1,X('c01'),.5)]; run_(at('c01',1),X('c01'),144,.9); tune(S_('c02'),X('c02'),132,CLAR,54,PIZ,42,bass=52); groove(S_('c02'),X('c02'),132,.7); stab(S_('c03')+.12,[43,55,59,62,67],66); tip(at('c03',1),X('c03'),104,.8)
pad(S_('c04'),X('c06'),[40,47,53],24,TREM); drops(S_('c04')+.4,(64,65,64),1.1,40,CEL); drops(at('c05',2)+.2,(65,64),.9,40,PNO); note(CELLO,S_('c06')+.2,3.,52,38); drops(at('c06',1)+.2,(76,77,76),.8,38,CEL); tip(S_('c07'),at('c07',3),120,.9); note(PNO,at('c07',3)+.05,4.,40,60); note(CELLO,at('c07',3)+.1,2.6,41,42); drops(at('c07',3)+.5,(76,77,76),.7,34,CEL)
tune(S_('c08'),X('c08'),176,TRP,60,STR,46,bass=62); tune(S_('c08'),X('c08'),176,STR,54,oct_=1); groove(S_('c08'),X('c08'),176,1.1); note(TUBA,Z('c09',0,.5),.7,38,60); note(BSN,Z('c09',0,.72),.8,43,48)
tune(S_('c10')+.1,X('c10'),80,MBOX,46,None); pad(S_('c10'),X('c10'),E__,20); t=S_('c11'); pad(t,X('c11')+.2,G__,34); pad(t,X('c11')+.2,[55,62,67],22,CHO); tune(t+.2,at('c11',1)+.1,72,HRN,50,HARP,30); tune(at('c11',4),X('c11')+.3,76,STR,52,HARP,34); tip(S_('c12'),X('c12'),108,.85); drops(at('c12',2)+.4,(64,62),.8,42,PNO); tune(S_('c13')+.1,X('c13'),88,PNO,42,None); pad(S_('c13'),X('c13'),E__,16)
# ---- d
pad(at('d01',1),X('d02'),[40,46,52],34,TREM); drums(S_('d02'),X('d02'),132,36,76); run_(S_('d02'),X('d02'),152,.9); drums(S_('d03'),at('d03',3),176,70,104); pad(S_('d03'),at('d03',3),[40,46,52,58],46,TREM); stab(at('d03',3)+.03,[43,55,59,62,67],84,.9)
tune(S_('d04')+.1,X('d04'),108,CLAR,48,HARP,34,bass=42); pad(S_('d04'),X('d04'),G__,22); tune(S_('d05'),X('d05'),132,HRN,62,STR,46,bass=60); pad(S_('d05'),X('d05'),G__,34); groove(S_('d05'),X('d05'),132,.8)
for l in('d06','d07'): run_(S_(l),nth(l,2)['t0'],160,1.1); drums(S_(l),nth(l,2)['t0'],160,44,80); pad(S_(l),nth(l,2)['t0'],[40,46,52,58],36,TREM); tune(nth(l,2)['t0'],X(l),160,TRP,60,STR,44,bass=60); groove(nth(l,2)['t0'],X(l),160,1.)
pad(S_('d08'),at('d08',2),[40,46,53],38,TREM); drums(S_('d08'),at('d08',2),120,34,64); tune(at('d08',2)+.1,X('d08'),76,PNO,44,None); pad(at('d08',2),X('d08'),E__,24); lift(S_('d09')+.02,54); chord(STR,S_('d09')+.2,X('d09')-S_('d09'),[43,55,62,67,71],50); note(HRN,S_('d09')+.4,2.4,74,44)
tune(S_('d10'),X('d10'),144,TRP,56,PIZ,42,bass=54); groove(S_('d10'),X('d10'),144,.8); tune(S_('d11')+.1,X('d11')+.2,84,MBOX,46,HARP,24); pad(S_('d11'),X('d11')+.2,G__,18); drops(S_('d12')+.2,(74,),1.,40); note(CELLO,X('d12')-1.5,2.2,52,42); drops(X('d12')-1.3,(71,67),.7,38)
# ---- e
pad(S_('e01'),X('e01'),E__,26); drops(S_('e01')+.4,(67,71,76),1.1,38,HARP); t=S_('e02'); lift(t,50); tune(t+.2,X('e02')+.1,104,HRN,64,STR,48,bass=60); tune(t+.2,X('e02')+.1,104,STR,54,oct_=1); pad(t,X('e02')+.2,G__,42); tune(S_('e03'),at('e03',1),138,FLU,52,PIZ,40,bass=48); note(BSN,at('e03',1)+.25,.5,43,54); note(BSN,at('e03',1)+.85,.8,38,48)
tip(S_('e04'),X('e04'),152,1.05,(40,46,43,46)); [stab(at('e04',k)+.1,[40,52,58,64],58,.3) for k in(0,1)]; pad(S_('e05'),X('e05'),[40,47,53],22,TREM); drops(S_('e05')+.5,(64,65),1.,42,CEL)
t=S_('e06'); lift(t,54); tune(t+.2,X('e06')+.2,152,STR,64,HARP,42,bass=62); tune(t+.2,X('e06')+.2,152,HRN,58); tune(t+.2,X('e06')+.2,152,FLU,50,oct_=1); groove(at('e06',1),X('e06'),152,.8); pad(t,X('e06')+.2,G__,44); pad(at('e06',3),X('e06')+.2,[62,67,71],24,CHO)
pad(S_('e07'),X('e08'),COLD,20,TREM); drops(S_('e07')+.5,(64,62,59),1.6,38); tune(at('e07',2),X('e07')+.2,66,MBOX,40,None); [tick(t,.42,1500) for t in np.arange(S_('e08')+.1,X('e09')-2.,.5)]; note(PNO,at('e08',1)+.6,4.,40,56); pad(S_('e09'),at('e09',2),FEAR,24,TREM); drums(at('e09',1),at('e09',2),100,24,50); tune(at('e09',2)+.2,X('e09')+.2,60,PNO,40,None); pad(at('e09',2),X('e09')+.2,E__,14)
# ---- f
tune(S_('f01')+.05,X('f01')+.1,104,ACC,44,HARP,34); tune(S_('f01')+.05,X('f01')+.1,104,PNO,46,bass=0); pad(S_('f01'),X('f01'),G__,24); pad(S_('f02'),X('f02')+.1,[55,62,66,69],18,PADW); drops(S_('f02')+.5,(86,90,93,90),.9,34,CEL,2.); note(HRN,at('f02',2)+.1,2.2,62,44); tip(S_('f03'),X('f03'),108,.8); tune(S_('f04')+.1,X('f04'),92,MBOX,46,None); pad(at('f04',1),X('f04'),E__,18)
[hb(t,.30) for t in np.arange(S_('f05')+.15,X('f05')-.1,.92)]; note(CELLO,S_('f05')+.1,4.,40,34); drone(at('f05',1),X('f05'),[40,41],18,TREM)      # f06: nothing
# ---- g
t=S_('g01')+.55; chord(CHO,t,X('g01')-t+.6,[43,55,62,67,71,74],62); chord(STR,t,X('g01')-t+.6,G__,58); gliss(t,UP+(86,91),52,.09); note(TIMP,t,2.,43,70); note(HRN,t+1.2,3.2,74,56)
t=S_('g02'); tune(t+.1,X('g02')+.3,72,STR,60,HARP,38,bass=46); tune(t+.1,X('g02')+.3,72,HRN,52); pad(t,X('g02')+.3,G__,46); pad(t,X('g02')+.3,[62,67,71],34,CHO); tune(S_('g03'),X('g03'),152,FLU,58,PIZ,44,bass=56); tune(S_('g03'),X('g03'),152,CEL,48,oct_=1); groove(S_('g03'),X('g03'),152,.7); pad(S_('g03'),X('g03'),G__,30)
t=S_('g04'); tune(t,at('g04',2),84,STR,58,HARP,38,bass=48); pad(t,at('g04',2),G__,42); pad(t,at('g04',2),[62,67,71],28,CHO); note(CLAR,at('g04',2)+.4,2.8,67,40); drops(at('g04',2)+.6,(71,67),1.3,34); tune(S_('g05')+.1,X('g05')+.1,72,MBOX,48,HARP,26); pad(S_('g05'),X('g05')+.1,E__,24); tip(S_('g06'),X('g06'),100,.7); note(PNO,S_('g06')+.8,3.,41,46)
# ---- h: nothing, a clock, then one finger
[tick(t,.30,1300) for t in np.arange(S_('h01')+1.2,X('h03')-1.,.5)]; pad(S_('h02'),X('h02'),FEAR,20,TREM); note(CELLO,at('h02',2)+.2,4.,47,38); note(PNO,at('h02',3)+.2,4.,40,50); note(CELLO,S_('h05')+.1,3.4,52,44); pad(S_('h05'),X('h05')+.2,COLD,20,STR)
drops(S_('h06')+.5,(64,),2.,40); tune(at('h06',1),at('h06',2),88,MBOX,48,None); note(PNO,at('h06',2)+.1,3.5,45,46); note(CELLO,at('h06',2)+.1,2.4,57,40); pad(S_('h07'),X('h08'),COLD,24,STR); t=at('h07',1); gliss(t+.1,UP,40,.07); note(HRN,t+.5,2.8,64,48); drops(at('h07',2)+.1,(83,79),.9,32,CEL); tune(at('h07',3),X('h07')+.2,60,PNO,40,None)
[note(PNO,at('h08',k)+.1,3.2,p,48+3*k) for k,p in((0,52),(1,50),(2,47),(3,40))]; drums(at('h08',2),X('h08'),84,22,44); tune(S_('h09')+.2,X('h09')+.2,58,PNO,46,None); pad(S_('h09'),X('h09')+.2,E__,24); note(CELLO,at('h09',2)+.2,3.6,55,44); note(CELLO,at('h09',3)+.2,2.6,52,40); tune(S_('h10')+.2,at('h10',2),56,MBOX,38,None)      # then nothing
# ---- i
t=at('i01',1); run_(t,X('i01'),152,1.); pad(t,X('i01'),G__,34,TREM); drums(t,X('i02'),132,34,86); drops(at('i01',1)+.1,(76,77,76),.6,46,CEL); pad(S_('i02'),X('i02'),[40,46,52,58],38,TREM); stab(X('i02')-.02,[40,41,47,53],60,.5)      # i03: nothing
tune(S_('i04')+.2,X('i04'),62,PNO,42,None); pad(S_('i04'),X('i04'),E__,18); drops(S_('i05')+.5,(67,71),1.6,34); note(CELLO,at('i05',1)+.2,2.8,52,36); t=S_('i06'); tune(t+.2,X('i07')+.2,76,MBOX,54,HARP,30); pad(t,X('i07')+.2,G__,28); tune(at('i07',0),X('i07')+.2,76,STR,42); note(HRN,at('i07',4)+.2,2.8,67,42)
tune(S_('i08')+.1,X('i08')+.2,66,STR,50,HARP,30); pad(S_('i08'),X('i08')+.2,E__,34); note(CELLO,S_('i09')+.1,2.8,55,46); drops(S_('i10')+.3,(74,72,71,67),.62,42); chord(STR,S_('i10')+1.9,X('i10')-S_('i10')-1.7,[40,52,59,64,67],38)
t=S_('i11'); tune(t+.1,X('i11'),72,STR,56,HARP,36,bass=46); tune(at('i11',1),X('i11'),72,HRN,50); pad(t,X('i11'),G__,44); drums(at('i11',2),X('i11')-.2,72,26,66)
# ---- j
note(GLK,S_('j01')+1.3,2.,91,26); t=S_('j02'); chord(STR,t+.1,4.,[43,55,62,67,71],40); tune(t+.2,X('j02')+.1,84,PNO,50,HARP,32); pad(t,X('j02')+.2,G__,26); t=S_('j04'); tune(t+.1,X('j05')+.1,72,STR,54,HARP,34,bass=42); pad(t,X('j05')+.1,G__,38); gliss(X('j05')-.8,UP,52,.08)
t=S_('j06'); tune(t+.1,X('j07')+.4,84,STR,68,HARP,42,bass=60); tune(t+.1,X('j07')+.4,84,HRN,62); tune(t+.1,X('j07')+.4,84,FLU,52,oct_=1); pad(t,X('j07')+.5,G__,54); pad(t,X('j07')+.5,[62,67,71,74],36,CHO); note(TIMP,t+.1,2.,43,70); [note(GLK,X('j07')-2.6+.16*i,1.8,p,40) for i,p in enumerate((79,83,86,91))]
tune(S_('j08')+.1,X('j08'),88,MBOX,46,None); pad(at('j08',1),X('j08'),E__,18); chord(CEL,S_('j09')+.05,2.4,[67,71,74,79],54); drops(S_('j09')+.9,(83,86),.3,46,GLK,1.); tune(S_('j10'),X('j10')+.1,120,ACC,46,HARP,38,bass=46); tune(S_('j10'),X('j10')+.1,120,STR,46); groove(S_('j10'),X('j10'),120,.6); pad(S_('j10'),X('j10')+.1,G__,30)
tip(S_('j11')+.5,END-1.5,112); chord(PIZ,END-1.2,.4,[43,55,59,62,67],66); chord(BRASS,END-1.2,.5,[43,55,59,62,67],58)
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
for s in SHOTS:      # every blink
    if (s.get('lid') or (0,0))[0]>0: blink(s['t0']+.03,1.15 if s['line'] in('g01','h01','j01') else .8)
    for f in s.get('livefx',[]):
        n=getattr(f,'__qualname__','')
        if n.startswith('gone_') and not s.get('lid') and s['line']!='d03':
            q0=f.__closure__[[c for c in f.__code__.co_freevars].index('q0')].cell_contents; blink(s['t0']+q0*D_(s),.6)
[bubble(t) for t in np.sort(R.uniform(at('a02',1),at('a02',2),26))]; crackle(at('a02',2),X('a02'),.5); [bubble(t,.3) for t in np.sort(R.uniform(at('a02',2),X('a02'),14))]; [horn(at('a03',1)+t,.24,.10) for t in(.2,.55)]; [tick(t,.6,1500) for t in np.arange(S_('a04')+.1,X('a05')-.2,.5)]
[drip(t,.24) for t in np.arange(S_('b01')+.5,X('b01'),1.6)]; [drip(at('b02',2)+.25+.9*i,.5) for i in range(2)]; drip(Z('b03',0,.8),.2); slurp(S_('b04')+.5,.24); slurp(S_('b04')+1.1,.2); camel(S_('b07')+.3,.36); camel(at('b07',2)+1.2,.26); [put(fx,bp(nz(.25),2500,7000)*np.hanning(int(.25*SR)),S_('b09')+.6+.3*i,.05) for i in range(4)]; squeak(S_('b10')-.12,.05,1200)
[bell_(at('c01',2)+.1+.42*i,.5) for i in range(3)]; [put(fx,bp(nz(.11),2200,6000)*np.hanning(int(.11*SR)),S_('c02')+.15+.16*i,.13) for i in range(8)]; bell_(S_('c03')+.15,.4); cheer(at('c05',1)+.2,X('c05'),.05); cont(at('c08',1),at('c08',2),bp(nz(D_(nth('c08',1))),240,900),.10); cont(at('c08',2),at('c08',3),bp(nz(D_(nth('c08',2))),500,2400),.10); cheer(at('c08',3),X('c09'),.42); whoosh(S_('c09')+.05,.5,.4,400,3000); pof(Z('c09',0,.42),1.2); boom(Z('c09',0,.42),.3); put(fx,modes(1900,((1,1,.3),(1.5,.6,.25),(2.2,.4,.2)),.7),Z('c09',0,.45),.10)
[hb(t,.26) for t in np.arange(at('c11',1)+.2,at('c11',4)+1.2,1.0)]; tick(at('c12',3)+.3,.6,900); tick(at('c12',3)+.55,.6,900); paper(S_('c13')+.1,.3,.1)
put(fx,bp(saw(620*(1+.25*np.sin(np.pi*tt(.8)/.8))),700,2600)*np.sin(np.pi*tt(.8)/.8)**.6,at('d01',1)+.1,.10); trainrun(at('d02',2),at('d03',3)+.2,.62); horn(at('d02',2)+.2,1.0,.34); horn(S_('d03')+.05,.8,.40); trainrun(at('d03',3),X('d03')+.3,.9); whoosh(at('d03',3),1.1,.9,200,3000,0,.25); blink(Z('d03',3,.55),.9); [pof(at('d04',1)+.3+.4*i,.1) for i in range(2)]
st=lambda a,b: cont(a,b,lp(nz(b-a),520)*1.3+bp(nz(b-a),700,2400)*.35*(.6+.4*np.sin(tt(b-a)*2.2)),.42,.12); st(S_('d06'),at('d06',3)); [boom(S_('d06')+t,.5) for t in(.5,2.1)]; slurp(at('d06',3)+.5,.2); cont(S_('d07'),at('d07',2),bp(nz(at('d07',2)-S_('d07')),240,900)*lfo(.4,1.,1.3)[:int((at('d07',2)-S_('d07'))*SR)] if 0 else bp(nz(at('d07',2)-S_('d07')),240,900),.13); [drip(at('d07',2)+.5+.13*i,.22) for i in range(5)]
crackle(S_('d08'),X('d08')-.1,.62); [boom(S_('d08')+t,.28) for t in(.9,2.4)]; crackle(S_('d09'),X('d09'),.10); [paper(at('d10',1)+t,.4,.24) for t in(.1,.8)]; [pen(t,.8,.16) for t in np.arange(S_('d11')+.2,at('d11',2),1.1)]; flutter(at('d11',2),at('d11',3),.12); pen(at('d11',4),.5,.10)
cont(S_('e02'),X('e03')-1.,bp(nz(X('e03')-1.-S_('e02')),180,620),.12); [squeak(S_('e03')+.7+.18*i,.07,1500+300*i) for i in range(3)]; [step(t,.30,R.uniform(-.3,.3)) for t in np.arange(at('e06',1),X('e06'),.19)]; [put(fx,modes(R.uniform(1800,3400),((1,1,.2),(2.4,.3,.1)),.25),t,.05,R.uniform(-.6,.6)) for t in np.sort(R.uniform(S_('e06'),X('e06'),30))]; [put(fx,lp(nz(.9),300)*np.hanning(int(.9*SR)),at('e07',2)+.2+1.5*i,.35) for i in range(2)]; put(fx,lp(nz(.9),500)*np.hanning(int(.9*SR)),at('e09',2)+.4,.5)
slurp(at('f01',2)+.2,.2); [put(fx,modes(2400,((1,1,.1),(1.6,.5,.06)),.05),S_('f01')+.4+.5*i,.07) for i in range(9)]; cheer(at('f01',3)+.2,at('f01',4),.05); put(fx,modes(2093,((1,1,.5),(2.,.4,.3)),1.6),S_('f02')+.5,.05)
whale(at('g02',2)+.6,3.2,.30,150,1.4); whale(at('g02',4)-.1,3.4,.62,175,1.6); whale(S_('g04')+.4,2.6,.18,210,1.3); [put(fx,modes(1200+180*(i%5),((1,1,.3),(2.,.4,.2)),.4),t,.06,(-.3,.3)[i%2]) for i,t in enumerate(np.arange(S_('g03')+.1,at('g03',1),.17))]; [squeak(at('g03',1)+t,.16,f) for t,f in((.25,900),(.55,1200),(1.2,1000),(1.5,1500),(1.7,1700))]; [squeak(at('g03',2)+.4+.22*i,.12,1100+150*(i%3)) for i in range(5)]; squeak(at('g04',2)+1.6,.08,700); pof(at('g05',0)+1.1,.2); put(fx,modes(2093,((1,1,.5),(2.,.4,.3)),1.4),at('g05',1)+.1,.08)
t=Z('h03',1,.47); [glass(t+.02*i,.34,R.uniform(-.4,.4)) for i in range(9)]; put(fx,modes(700,((1,1,.2),(2.3,.6,.12)),.2,.6),t,.7); [glass(t+.25+.13*i,.08) for i in range(4)]; [hb(q,.24) for q in np.arange(S_('h05')+.3,X('h05'),1.05)]; whoosh(at('h07',1)+.1,2.2,.45,300,5200,0,.5); flutter(at('h07',3)+.4,X('h07'),.05); flutter(at('h09',1)+.3,at('h09',2),.05)
pof(at('i05',1)+.25,.5); [paper(t,.5,.32) for t in(S_('i06')+.2,at('i06',1)+.1,at('i06',1)+.8)]; [pen(at('i07',k)+.1,.45,.06) for k in range(5)]; [hb(q,.22) for q in np.arange(at('i11',2),X('i11'),.95)]; paper(S_('i11')+.2,.4,.2)
flutter(S_('j01')+.5,X('j01'),.24); [put(fx,modes(1400,((1,1,.12),(2.2,.5,.08)),.12),t,.12) for t in(S_('j01')+1.5,S_('j01')+2.3)]; flutter(at('j02',2),X('j03'),.05); slurp(at('j02',3)+.5,.14); paper(S_('j08')+1.2,.5,.3); paper(at('j08',2)-.3,.4,.34); squeak(at('g03',1),.0); whale(at('j10',1)+.2,2.6,.3,190,1.4); [put(fx,bp(nz(.09),900,3600)*np.exp(-tt(.09)/.03),S_('j11')+.7+.32*i,.30) for i in range(4)]
# the air of places
nn=lambda lo,hi: bp(nz(NN/SR+.01)[:NN],lo,hi); lfo_=lambda a,b,f: a+(b-a)*(.5+.5*np.sin(2*np.pi*f*np.arange(NN)/SR)); m_=lambda *k: mask(lambda s:s['set'] in k,.0)
air(nn(180,700)*lfo_(.4,1.,.21),m_('dune','mars','above','floe'),.012); air(lp(nn(60,500),300),m_('seabed'),.03); air(nn(300,1200)*lfo_(.5,1.,.13),m_('astra'),.007); air(nn(3600,5600)*lfo_(0,1.,.31)**4,mask(lambda s:s['set'] in('lane','astra') or s['set']=='den' and s['mood'] in('night','lamp'),.0),.004); air(low,m_('town','yard','klas','lane'),.022); air(lp(nz(NN/SR+.01)[:NN],160),m_('home','homef','den','foyer'),.010)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}; C_=[(0,1.05)]
for l,v in dict(a02=1.15,a03=.95,a04=1.,a05=.85,b01=.9,b05=1.,b06=.8,b08=.85,b10=.85,c01=1.,c04=.9,c08=1.15,c10=.85,c11=1.05,c12=.9,d01=1.,d03=1.2,d04=.9,d05=1.1,d08=1.,d09=1.15,d11=.85,e01=.9,e02=1.15,e04=1.,e05=.8,e06=1.25,e07=.8,f01=.95,f03=.85,f05=1.,g01=1.35,g02=1.2,g04=1.1,g05=.9,h01=.7,h06=.85,h09=.95,h10=.8,i01=1.05,i04=.8,i06=.95,i08=1.,i11=1.15,j01=.6,j02=.95,j04=1.05,j06=1.3,j08=.85,j10=1.).items(): C_.append((S_(l),v))
finish(music,.036,spec=hall_('a05 c11 g02 g04 h07 i04 j06 j07',.05),curve=sorted(C_)+[(END-.8,1.1),(END,.9)])
