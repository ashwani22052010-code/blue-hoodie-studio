"""Music and noises of 'wait'. One tune for the whole film (the lullaby of the two who wait), first as jokes in every country behind the door, then cold and in pieces, at last whole.
Walter has two bassoon notes. Under the strongest words there is nothing at all."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k)); N_=lambda l:len([s for s in SHOTS if s['line']==l]); LAST=SHOTS[-1]
FLU,HRN,TIMP,VIB,GLK,GTR,SIT,MBOX,PADW,TRP,TUBA,ACC=73,60,47,11,9,24,104,10,89,56,58,21
MEL=((0,74,1),(1,79,1.5),(2.5,78,.5),(3,76,1),(4,74,1.5),(5.5,71,.5),(6,69,2),(8,71,1),(9,76,1.5),(10.5,74,.5),(11,71,1),(12,69,1),(13,71,.5),(13.5,69,.5),(14,67,2)); CH=((43,(59,62,67)),(38,(57,62,66)),(40,(55,59,64)),(38,(57,60,66)))
TUNES=[]; PADS=[]
def tune(a,b,bpm,pr,v,acc=None,av=30,tr=0,oct_=0,leg=1.15,start=0,bass=0):
    bt=60/bpm; t=a-start*bt; TUNES.append((a,b,t,bt,tr))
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
    bt=60/bpm; Q=(62,63,66,67,69,67,66,63,62,66,63,62,60,62,63,62); t=a; i=0
    while t<b-.05: i%8!=7 and note(pr,t,bt*.55,Q[i%16]+(12 if (i//16)%2 else 0),(54 if i%2==0 else 40)*v); i%4==0 and note(BASS,t,bt*1.2,38 if (i//8)%2==0 else 36,62*v); i%4==0 and hit(t,64,58*v); i%4 in(2,3) and hit(t,63,40*v); i+=1; t+=bt*.5
def walk_(a,b,bpm=112,v=1.,ps=(43,50,47,50,40,47,45,42),pr=PIZ,off=(59,62)):
    """pizzicato on tiptoe"""
    bt=60/bpm
    for i,t in enumerate(np.arange(a,b-.12,bt)): note(pr,t,bt*.5,ps[i%len(ps)],52*v); t+bt*.5<b-.1 and [note(pr,t+bt*.5,bt*.3,p,32*v) for p in off]
def walter(t,v=1.): note(BSN,t,.34,43,62*v); note(BSN,t+.38,.62,38,58*v); note(PIZ,t+.38,.3,50,44*v)
def run_(a,b,bpm=152,v=1.,ps=(40,40,43,40,46,45,43,38)):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): note(PIZ,t,bt*.8,ps[i%8]+12*((i//8)%2),(58 if i%2==0 else 42)*v); i%4==0 and hit(t,36,44*v)
def drums(a,b,bpm=138,v0=40,v1=84):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): f=(t-a)/(b-a); hit(t,(41,43,41,45)[i%4],(v0+(v1-v0)*f)*(1. if i%4==0 else .7)); i%8==0 and note(TIMP,t,.5,38,v0+(v1-v0)*f)
pad=lambda a,b,ps,v=26,pr=STR: PADS.append((a,b,ps,v,pr))
VO_={0:[43,55,59,62,67],1:[38,54,57,62,66],2:[40,55,59,64,67],3:[38,54,60,62,66]}
def lay_pads():
    """a long chord under the tune changes with the tune (one chord held against it sounded wrong, owner 2026-12-28); alone it stays as written"""
    for a,b,ps,v,pr in PADS:
        ts=[x for x in TUNES if min(b,x[1])-max(a,x[0])>.6]
        if not ts: drone(a,b,ps,v,pr); continue
        cut=sorted({a,b}|{q for x in ts for q in [max(a,x[0]),min(b,x[1])]+[x[2]+k*4*x[3] for k in range(400) if max(a,x[0])<x[2]+k*4*x[3]<min(b,x[1])]})
        for p,q in zip(cut,cut[1:]):
            if q-p<.12: continue
            m=(p+q)/2; x=[x for x in ts if x[0]<=m<x[1]]
            if x: x=x[-1]; drone(p,q+.12,[n+x[4] for n in VO_[int((m-x[2])/(4*x[3]))%4]][:max(3,len(ps))],v*.72,pr)
            else: drone(p,q,ps,v,pr)
gliss=lambda t,ps,v=38,d=.06,pr=HARP: [note(pr,t+d*i,2.,p,v+i) for i,p in enumerate(ps)]
drops=lambda t,ps,gap=.9,v=36,pr=PNO,d=3.: [note(pr,t+gap*i,d,p,v) for i,p in enumerate(ps)]
UP=(55,62,67,71,74,79,83,86); G__,D__,E__,C__=[43,55,62,67,71],[38,57,62,66],[40,55,59,64],[36,55,60,64]; COLDC=[40,47,54,59]
# ---- a: three worlds, a rule, a promise
gliss(S_('a01')+.05,UP,50,.05); s=nth('a01',0); d=D_(s); hijaz(S_('a01')+.05,Z('a01',0,.33),138); tune(Z('a01',0,.33),Z('a01',0,.66),138,CEL,52,PIZ,34); walk_(Z('a01',0,.66),X('a01'),138,1.1)
hijaz(S_('a02'),at('a02',1)-.05,132); tune(at('a02',1),at('a02',2)-.05,120,FLU,60,HARP,36); pad(at('a02',1),at('a02',2),G__,34); walk_(at('a02',2),X('a02'),104,1.1,pr=PIZ); note(TUBA,Z('a02',2,.7),.5,38,56)
pad(S_('a03'),X('a03'),COLDC,24,PADW); drops(S_('a03')+.3,(71,78,76),.8,38,VIB); drops(at('a03',2)+.2,(74,79,78,76,74),.72,42,CEL,2.4)
tune(S_('a04')+.1,at('a04',2),76,CEL,46,None); pad(S_('a04'),at('a04',2),[40,52,59,67],22); drops(at('a04',2)+.9,(71,67),.8,34)
drops(S_('a05')+.4,(66,64),1.2,34); tune(at('a05',1)+.05,at('a05',2)-.02,96,PNO,46,HARP,28); note(PNO,at('a05',2)+.1,4.,47,40); note(CELLO,at('a05',2)+.2,3.,52,34)      # then nothing
# ---- b: the new door
tune(S_('b01')+.05,at('b01',1)-.05,132,CLAR,56,PIZ,38,bass=54); groove(S_('b01'),at('b01',1)-.05,132,.7); note(BSN,at('b01',1)+.05,.5,43,56); note(BSN,at('b01',1)+.5,.7,42,52); chord(PIZ,at('b01',2)+.05,.3,[55,62,67,71],60); tune(at('b01',2)+.3,X('b01'),132,FLU,54,PIZ,36,start=4)
walk_(S_('b02'),X('b02'),116); gliss(at('b02',2)+.05,UP,44); tune(at('b02',3)+.05,X('b02'),92,TUBA,52,None,tr=-24)
walk_(S_('b03'),at('b03',2)-.1,108,.9); tune(at('b03',2),at('b03',3),88,PNO,48,HARP,28); pad(at('b03',2),at('b03',3)+.3,G__,24); pad(at('b03',3),X('b03'),E__,28); note(HRN,at('b03',3)+.6,2.6,59,34)
drops(S_('b04')+.2,(71,74),.7,36,CLAR,1.); walk_(at('b04',2),X('b04'),104,.9); tune(at('b04',2),X('b04'),104,CLAR,44)
drops(S_('b05')+.2,(74,71,69),.9,34,CEL); pad(S_('b05'),X('b05'),COLDC,18,PADW); boom(S_('b06')+.02,.35); gliss(S_('b06')+.05,(50,55,59,62,66,69,74,78,81),48,.05); hijaz(S_('b06')+.5,X('b06')+.1,120,.8)
# ---- c: the camel
hijaz(S_('c01'),at('c02',2)-.05,126); hijaz(at('c02',2),X('c02'),100,1.1,ACC); note(BSN,Z('c02',4,.85),.5,37,58)
note(BSN,S_('c03')+.1,.5,43,54); note(BSN,S_('c03')+.75,.5,42,50); drops(at('c03',1)+.2,(62,63,66),.5,46,PIZ,.4); drops(S_('c04')+.1,(62,63,66,67,69),.16,46,PIZ,.3); chord(BRASS,at('c04',1)+.05,.8,[43,55,62,67,71],78); hit(at('c04',1)+.04,49,72); hijaz(at('c04',1)+.8,X('c04'),140,1.1)
hijaz(S_('c05'),at('c05',1)-.05,132); tune(at('c05',1)+.05,X('c05')+.2,84,GTR,54,HARP,30); pad(at('c05',1),X('c05')+.2,G__,28)
gliss(S_('c06')+.2,UP[::-1],36); drops(at('c06',2)+.2,(79,78,74),.5,38,CEL); walk_(at('c06',3),X('c06'),112); note(BSN,X('c06')-.7,.5,43,54)
# ---- d: a hero needs a groove
tune(S_('d01'),at('d01',4)-.05,138,TRP,58,GTR,44,bass=60); groove(S_('d01'),at('d01',4)-.05,138,.9); pad(at('d01',4),X('d01'),[42,54,60,66],30,TREM); gliss(S_('d02')+.2,UP,48); walter(at('d02',1)+.35)
walk_(S_('d03'),X('d03'),108); walter(S_('d03')+1.2,.8); note(BSN,at('d03',3)+.6,1.2,42,54); drops(at('d03',3)+.2,(55,54,52),.6,44,CELLO,.7)
tune(at('d04',1)+.10,at('d04',4),126,CLAR,54,PIZ,40,bass=54); walter(at('d04',4)-.75,.7); gliss(at('d04',4)+.1,UP,44); tune(at('d04',4)+.2,X('d04'),126,FLU,56,PIZ,40,start=8)
walk_(S_('d05'),X('d05'),120); [note(GLK,t,.4,67+i%8*2,40) for i,t in enumerate(np.arange(at('d05',1)+.1,X('d05')-.2,.28))]
tune(S_('d06')+.05,X('d06')+.1,96,PNO,48,HARP,32); pad(S_('d06'),X('d06'),G__,24); tune(S_('d07'),X('d07'),138,TRP,54,GTR,44,start=8,bass=58); groove(S_('d07'),X('d07'),138,.85)
tune(S_('d08'),X('d08')+.1,108,FLU,60,HARP,36); pad(S_('d08'),X('d08')+.2,G__,32); pad(S_('d09'),X('d10')+.2,[43,50,57,62,69],28,PADW); drops(S_('d09')+.3,(74,81,79,78,74,71),1.6,38,VIB,3.); drops(at('d10',1)+.2,(79,78,74),.9,42,CEL); walter(S_('d11')+.02)
tune(S_('d12'),X('d12')+.1,88,MBOX,54,HARP,26); pad(at('d12',2),X('d12')+.2,G__,30); walk_(S_('d13'),X('d13'),92,1.,ps=(43,43,42,42)); note(TUBA,at('d13',1)+.2,.6,38,54); walter(S_('d14')+.02); walter(at('d14',2)+.02,1.1); note(TUBA,X('d14')-.55,.5,31,56)
tune(S_('d15'),X('d15')+.1,120,HRN,62,STR,34,tr=0,oct_=-1); pad(at('d15',2),X('d15'),G__,46,BRASS); drums(at('d15',2),X('d15'),120,36,70); chord(BRASS,X('d15')-.75,.7,[43,55,62,67,71],72)
# ---- e: the girl on the bench
tune(S_('e01'),at('e01',3)-.05,138,FLU,56,GTR,44,bass=56); groove(S_('e01'),at('e01',3)-.05,138,.7); drops(at('e01',3)+.5,(79,78,74),.4,36,CEL,2.)
tune(S_('e02')+.1,X('e02'),72,CEL,46,None); pad(S_('e02'),X('e04')+.2,[40,52,59,67],20); drops(at('e03',3)+.4,(74,79,78,76),.95,38,PNO); tune(S_('e04')+.1,X('e04')+.3,72,PNO,44,HARP,26)
[note(PIZ,t,.2,(55,55,54,55)[i%4],34) for i,t in enumerate(np.arange(S_('e05')+.2,at('e05',2)-.1,.5))]; chord(BRASS,at('e05',2)+.05,1.1,[43,55,62,67],50); drops(at('e05',3)+.1,(62,60),.4,42,BSN,.5)
drops(S_('e06')+1.2,(71,67),.7,34); drops(S_('e07')+.6,(74,79,78),1.1,36); tune(at('e07',1)+.05,X('e07')+.2,72,CEL,44,None); pad(at('e07',1),X('e07')+.3,E__,24); note(CELLO,Z('e07',2,.55),3.,52,36)
pad(S_('e08'),X('e08'),COLDC,24,TREM); drops(at('e08',1)+.3,(66,64),1.4,34,VIB)
chord(BRASS,S_('e09')+.02,1.2,[38,50,57,62,66],70); drums(S_('e09'),at('e09',2),150,46,72); tune(at('e09',1),at('e09',2)-.05,144,TRP,58,GTR,44,bass=58); drops(at('e09',2)+.3,(74,71,69,67),.7,34,MBOX,2.); note(CELLO,at('e09',3)+.9,3.,40,46); note(PNO,at('e09',3)+.95,4.,35,44)
# ---- f: the house without her: pieces of the tune
drops(S_('f01')+.5,(74,79),1.6,30); pad(at('f01',1),X('f01'),COLDC,16,PADW); drops(S_('f02')+.3,(67,66),.8,30); walk_(at('f02',1),X('f02'),108,.8); note(BSN,at('f02',2)+.2,.9,42,50)
drops(S_('f03')+.4,(74,71),1.4,30,CEL); pad(at('f03',1),X('f03'),COLDC,20,PADW); note(PNO,at('f03',2)+1.6,3.5,59,32); drops(S_('f04')+.4,(74,),1,30); drops(at('f04',1)+.5,(66,64),1.6,30); pad(S_('f04'),X('f05'),[40,47,54],18,CELLO); drops(S_('f05')+.4,(74,79,78),1.1,32); drops(at('f05',1)+.3,(76,),1,34)
tune(S_('f06'),X('f07'),144,TRP,50,GTR,42,start=8,bass=54); groove(S_('f06'),X('f07'),144,.8); [walter(at('f07',k)+.02,1.) for k in(2,3,4)]
pad(S_('f08'),X('f08')+.3,COLDC,30); drops(S_('f08')+.6,(71,69,67,66),1.3,32); note(CELLO,at('f08',1)+.3,3.,47,38)
# ---- g: his own living room
run_(S_('g01'),X('g01'),148); drums(S_('g01'),X('g01'),148,40,78); pad(at('g01',3),X('g01'),[42,54,60,66],36,TREM); chord(BRASS,S_('g02')+.05,.6,[43,55,62,67],72); note(BSN,at('g02',1)+.5,.4,43,54); note(BSN,at('g02',1)+.95,.9,38,52); drops(S_('g03')+.1,(43,42,43,42,38),.7,50,PIZ,.4)
drops(at('g04',1)+.2,(67,66),1.6,34); note(PNO,at('g04',2)+.3,3.5,59,34); drops(at('g05',2)+.3,(74,79),1.7,32); note(PNO,at('g05',3)+.6,3.,71,32); drops(S_('g06')+.5,(74,79,78,76),1.0,34); pad(S_('g06'),X('g06'),E__,18)
drops(S_('g07')+.3,(71,69),1.4,30)                                                   # nothing under the red one
tune(at('g08',1)+.05,at('g08',3),66,MBOX,44,None); pad(at('g08',1),at('g08',3),COLDC,24,PADW); drops(at('g08',3)+.3,(67,66,64),1.3,34); note(CELLO,at('g08',4)+.2,3.,52,40)
note(BASS,S_('g09')+.2,3.4,28,60); pad(Z('g09',0,.45),X('g09')+.2,[40,41,47],26,TREM)
for k in range(5): pad(at('g10',k),at('g10',k+1),[[40,52,59],[43,55,59,62],[45,57,60,64],[47,59,62,66],[48,60,64,67]][k],30+7*k,STR); note(PNO,at('g10',k)+.03,2.2,(74,79,78,76,74)[k],44+4*k)
note(PNO,at('g10',5)+.3,4.,71,34)                                                     # her promise: one note
# ---- h: nobody can choose
run_(S_('h01'),at('h01',1),164); pad(S_('h01'),at('h01',1),[40,47,52],36,TREM); note(PNO,at('h01',1)+.3,3.,74,40); drops(at('h01',2)+.2,(79,78),1.,38)
run_(S_('h02'),at('h02',2),164,1.1); pad(S_('h02'),at('h02',2),[42,54,60],38,TREM); walter(at('h02',2)+.55,1.1); run_(at('h03',1),X('h03')-.3,172,1.15); drums(at('h03',1),X('h03')-.3,172,40,76); note(BSN,at('h03',3)+.1,.4,37,56); note(TUBA,X('h03')-.45,.5,31,58)
note(CELLO,S_('h04')+.8,3.4,52,40); note(CELLO,at('h04',1)+.4,2.4,50,42); note(CELLO,at('h04',1)+2.4,3.6,47,44)
tune(S_('h05')+.4,X('h05')+.2,66,PNO,42,None); pad(at('h05',1),X('h05')+.3,E__,22); drops(S_('h06')+.6,(74,71,69),1.5,32); drops(at('h06',1)+.4,(55,54),.6,40,PIZ,.4)      # I need you: nothing
note(PNO,X('h07')-1.0,3.6,59,32); pad(S_('h08'),X('h08')+.3,G__,34); pad(at('h08',1),X('h08')+.3,[62,67,74,79],30); gliss(S_('h08')+.4,UP,40,.14,CEL); note(HRN,at('h08',1)+.2,2.2,62,46); drums(at('h08',2),X('h08'),138,34,60)
# ---- i: the storm
note(PNO,S_('i01')+1.0,4.,59,32); pad(S_('i02'),X('i02'),[40,47,52],32,TREM); drops(at('i02',1)+.4,(74,71,69),1.1,36,VIB); pad(S_('i03'),X('i03')+.2,[40,41,47],30,CELLO); note(BASS,at('i03',1)+.3,3.,28,62); pad(S_('i04'),X('i04'),[42,49,54],32,TREM)
drops(at('i05',1)+.3,(79,78,74),.8,40,CEL); tune(S_('i06')+.2,X('i06')+.2,72,CEL,44,HARP,26); pad(S_('i06'),X('i06')+.2,G__,26); drops(S_('i07')+.5,(74,71),1.5,32); note(CELLO,S_('i08')+.4,3.,52,36); note(CELLO,S_('i08')+3.2,3.4,47,38)
drops(S_('i09')+.4,(74,79,78),1.1,36); tune(at('i09',1)+.3,at('i10',2)-.05,66,PNO,54,HARP,32); pad(S_('i10'),X('i10')+.4,G__,38); pad(at('i10',2),X('i10')+.3,[55,62,67,71,74],40); tune(at('i10',2),X('i10')+.3,66,STR,52,start=8)
pad(at('i11',1),X('i12'),[40,41,47],36,TREM); drums(S_('i12'),X('i13'),132,34,66); run_(S_('i13'),at('i13',2),156); pad(S_('i13'),at('i13',2),[42,48,54],42,TREM); gliss(at('i13',2)+.35,UP,46,.05); pad(S_('i14'),X('i14')+.2,[43,55,62,67,71,74],50); chord(BRASS,at('i14',1)+.05,2.2,[43,50,55,62,67],62)
drums(S_('i15'),at('i16',1),150,56,92); run_(S_('i15'),at('i16',1),150,1.2,(38,38,41,38,45,43,41,37)); chord(BRASS,at('i15',2)+.05,1.4,[38,50,57,60,66],72); pad(S_('i16'),at('i16',1),[42,48,54,60],50,TREM); chord(BRASS,S_('i16')+.05,1.6,[37,49,55,61],70)      # it stops: nothing
drops(at('i16',2)+1.6,(67,71),.3,40,PIZ,.3); tune(S_('i17')+.1,X('i17')+.2,92,CLAR,48,HARP,32); pad(at('i17',4),X('i17')+.3,G__,34)
tune(S_('i18')+.2,X('i18')+.2,72,PNO,46,HARP,28); pad(S_('i18'),X('i18')+.2,E__,26); pad(S_('i19'),X('i19')+.5,G__,42); tune(S_('i19')+.1,X('i19')+.5,72,STR,58,HARP,34,start=8); note(HRN,at('i19',2)+.2,3.,62,46)
# ---- j: home
note(PNO,at('j01',2)+.6,3.,59,30); note(CEL,Z('j02',0,.5),2.4,74,40); drops(at('j02',1)+.2,(79,78,76,74),.42,46,CEL,2.); pad(at('j02',1),X('j02')+.1,G__,34); run_(S_('j03'),X('j03'),160,.8,(43,47,50,55,59,55,50,47)); gliss(at('j03',1),UP[::-1],48,.07)
tune(S_('j04')+.05,X('j05'),84,STR,60,HARP,36); pad(S_('j04'),X('j04')+.1,G__,44); pad(at('j04',2),X('j05'),[55,62,67,71,74],40); note(HRN,at('j04',2)+.1,3.,67,48); drops(S_('j05')+.1,(67,71),.2,46,PIZ,.3)
tune(S_('j06')+.05,X('j06')+.3,72,STR,62,HARP,36,start=8); pad(S_('j06'),X('j06')+.4,G__,46); walk_(S_('j07'),at('j07',1)-.1,100,.7); drops(at('j07',1)+.5,(74,),1,32)
drops(S_('j08')+1.6,(71,69),1.5,32); pad(at('j08',2),X('j08')+.4,G__,40); tune(at('j08',2)+.05,X('j08')+.4,66,PNO,54,HARP,30); pad(at('j08',3),X('j08')+.4,[55,62,67,71,74],44)
gliss(S_('j09')+.2,UP,38,.12,CEL); drops(at('j09',1)+.4,(74,79,78),.7,40,CEL); chord(PIZ,X('j09')-.9,.3,[55,59,62,67],50)
# ---- k
tune(S_('k01'),at('k02',1)-.05,120,CLAR,54,PIZ,40,bass=54); groove(S_('k01'),X('k01'),120,.6); walter(at('k01',1)+.05,.8); pad(S_('k02'),X('k02')+.2,G__,34); tune(at('k02',1),X('k02')+.2,120,STR,48,start=8)
drops(S_('k03')+.2,(62,),1,44,PIZ,.3); drops(S_('k03')+1.1,(61,),1,44,PIZ,.3); walk_(S_('k04'),X('k04'),100,.8); chord(BRASS,S_('k05')+.05,1.2,[31,43,50,55,61],76); hit(S_('k05')+.04,49,72); note(BSN,Z('k05',1,.30),.4,43,56); note(BSN,Z('k05',1,.30)+.45,.8,38,54); chord(PIZ,END-1.0,.5,[43,55,59,62,67],62)
lay_pads(); MP=os.environ.get('MUSIC'); music=np.load(MP) if MP and os.path.exists(MP) else render(list(ev))      # MUSIC=file.npy keeps the played music while the noises are worked on
if MP and not os.path.exists(MP): np.save(MP,music)
# ================================================================ the air of the places
n0=nz(NN/SR+.01)[:NN]; ms=lambda f:mask(f,.10); st=lambda n,m=None:(lambda s:s['set']==n and (m is None or s['mood']==m))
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
CR=lp(crackle(7,9),5200); CH_=chirps(.8,3)
air(wind_(.35),ms(st('dune')),.045,.15); air(wind_(.15),ms(st('snowstop','night')),.026,-.1); air(hp(n0,5000)*lfo(.3,1.,2.7),ms(st('snowstop','night')),.004)
STO=ms(st('snowstop','storm'))*np.interp(np.arange(NN)/SR,[at('i16',1),at('i16',2)+1.],[1.,.28]); air(wind_(.12),STO,.046,-.1); air(lp(bp(n0,500,2400),3000)*lfo(.25,1.,1.9),STO,.008,.2); air(lp(n0,180),STO,.030)
air(CH_,ms(st('teahill')),.022,.3); air(wind_(.25),ms(st('teahill')),.030); air(lp(n0,320),ms(st('toyshop')),.014); air(lp(n0,300),ms(st('study')),.011); air(CR,ms(lambda s:s['set']=='study' and s['mood']!='cold'),.011,.35); air(wind_(.3),ms(st('study','cold')),.014)
air(lp(n0,320),ms(st('den')),.011); air(lp(n0,320),ms(lambda s:s['set'] in('home','pickles')),.012); air(CH_,ms(lambda s:s['set']=='home' and s['mood']!='lamp'),.006,.4); air(lp(n0,140)+.02*bp(n0,900,1100)*lfo(.4,1,3.),ms(st('orbit')),.040); air(wind_(.6),ms(st('floe')),.050); air(sea_(.35),ms(st('floe')),.030); air(CR,ms(st('crater')),.09); air(lp(n0,95),ms(st('crater')),.12)
def bubbling(a,b,g=.10):
    for t in np.arange(a,b-.1,.11): f=rng.uniform(240,520); u=tt(.07); put(fx,np.sin(2*np.pi*(f*u+1800*u*u))*np.hanning(len(u)),t+rng.uniform(0,.08),g*rng.uniform(.3,1),.2)
for l,k in(('b04',2),('g10',0),('j02',1),('k02',1)): bubbling(at(l,k),nth(l,k)['t1'])
# ================================================================ noises
people_noises()
def latch(t,g=.5): put(fx,modes(2300,((1,1,.06),(1.6,.6,.05),(2.7,.4,.03)),.07,.6),t,g*.6); put(fx,wood(420,.10),t+.05,g*.7)
def creak(t,d,g=.16):
    u=tt(d); f=190+90*np.sin(np.pi*u/d)+22*np.sin(2*np.pi*3.1*u); ph=np.cumsum(f)/SR; put(fx,bp(2*(ph%1)-1,500,2600)*np.sin(np.pi*u/d)**.6*(.6+.4*np.sin(2*np.pi*31*u)),t,g*.55)
def slam(t,g=.8): put(fx,lp(nz(.3),240)*np.exp(-tt(.3)/.05),t,g*4.2); put(fx,wood(150,.25),t,g*.9); put(fx,modes(1800,((1,1,.05),(1.7,.5,.04)),.06,.5),t+.02,g*.25)
def opened(t,d=.5,g=1.): latch(t,.5*g); creak(t+.06,d,.16*g); whoosh(t+.08,d+.25,.34*g,220,3600,0,.45)
def shimmer(t,g=.10): put(fx,modes(1568,((1,1,.6),(1.5,.6,.5),(2.01,.5,.4),(3.02,.3,.3)),1.4),t,g); whoosh(t-.15,.6,g*1.3,2400,9000,0,.4)
def camel(t,d=.8,g=.4,f=120): u=tt(d); F=f*(1+.25*np.sin(np.pi*u/d)+.05*np.sin(2*np.pi*13*u)); ph=np.cumsum(F)/SR; x=2*(ph%1)-1; put(fx,(bp(x,260,900)+.6*bp(x,1000,1900)+.3*bp(nz(d),300,1500)[:len(u)])*np.sin(np.pi*u/d)**.6*(.7+.3*np.sin(2*np.pi*24*u)),t,g)
def crunch(t,g=.4): [put(fx,bp(nz(.05),1200,6500)*np.exp(-tt(.05)/.012),t+.035*i+rng.uniform(0,.012),g*rng.uniform(.5,1)) for i in range(4)]
def pop(t,g=.9): u=tt(.10); put(fx,np.sin(2*np.pi*(260*u+3600*u*u))*np.exp(-u/.028),t,g); put(fx,lp(nz(.06),900)*np.exp(-tt(.06)/.012),t,g*1.5); [put(fx,modes(2900,((1,1,.05),(1.6,.5,.04)),.06,.3),t+.55+.16*i,g*.22/(i+1)) for i in range(3)]
def bell_(t,g=.4,n=1,gap=.17): [put(fx,modes(1175,((1,1,.7),(2.01,.6,.5),(2.76,.5,.35),(5.4,.25,.15)),.9,.2),t+i*gap+rng.uniform(-.01,.01),g*(1 if i%2==0 else .8),(-.2,.2)[i%2]) for i in range(n)]
def honk(t,g=.3,f=250): u=tt(.42); F=f*(1+.10*np.sin(2*np.pi*22*u)); ph=np.cumsum(F)/SR; put(fx,bp(2*(ph%1)-1,300,2600)*np.sin(np.pi*u/.42)**.5,t,g)
def chuff(a,b,per0,per1,g0,g1,pan=0):
    t=a
    while t<b-.1: f=(t-a)/(b-a); g=(g0+(g1-g0)*f)*.62; put(fx,bp(nz(.26),90,1500)*np.exp(-tt(.26)/.07),t,g,pan); put(fx,lp(nz(.2),130)*np.exp(-tt(.2)/.05),t,g*2.6,pan); t+=per0+(per1-per0)*f
def whistle(t,d=1.3,g=.2):
    u=tt(d); e=np.minimum(1,np.minimum(u*9,(d-u)*5)); put(fx,sum(a*np.sin(2*np.pi*f*u*(1+.0015*np.sin(30*u))) for f,a in((554,1),(659,.8),(831,.7),(1108,.25)))*e+.35*bp(nz(d),900,4000)[:len(u)]*e,t,g)
def screech(t,d,g=.25): u=tt(d); f=2700-700*u/d+60*np.sin(2*np.pi*9*u); put(fx,(np.sin(2*np.pi*np.cumsum(f)/SR)+.6*np.sin(2*np.pi*np.cumsum(f*1.51)/SR)+.8*bp(nz(d),1800,7000)[:len(u)])*np.minimum(1,np.minimum(u*12,(d-u)*3)),t,g)
def rumble(a,b,g0,g1): g0*=.38; g1*=.38; d=b-a; put(fx,lp(nz(d),110,3)*np.linspace(g0,g1,int(d*SR))[:len(nz(d))],a,1.)
shutd=lambda t,g=.7: slam(t,g)
# a
[(opened(Z('a01',0,k/3+.01),.25,.8),shutd(Z('a01',0,k/3+.31),.45)) for k in range(3)]; opened(S_('a02')+.05,.35); whoosh(at('a02',1)-.1,.7,.35,300,3000); honk(at('a02',2)+.25,.32); latch(S_('a03')+.25,.6); opened(at('a03',1),.4,.7); latch(S_('a04')+.05,.2); creak(at('a04',2)+.2,.8,.10)
whoosh(S_('a05')+.3,.5,.10,300,1500); whoosh(at('a05',2)-.05,1.4,.30,150,1800,0,.25)
# b, c
put(fx,wood(180,.2),at('b01',2)+.05,.5); tick(at('b02',0)+.05,.2); shimmer(at('b02',2)+.4,.10); [step(t,.8) for t in np.arange(at('b02',3)+.1,X('b02'),.46)]; [put(fx,bp(nz(.10),900,3800)*np.hanning(int(.10*SR)),S_('b03')+.15+.2*i,.12) for i in range(5)]; latch(Z('b05',1,.45),.8); opened(S_('b06')+.02,.5,1.1)
[put(fx,bp(nz(.9),1800,7000)*np.exp(-tt(.9)/.3),S_('b06')+.5+.35*i,.10) for i in range(3)]; camel(Z('c01',1,.45),1.0,.34,112); [put(fx,bp(nz(.24),300,1800)*np.hanning(int(.24*SR)),S_('c02')+.1+.36*i,.12) for i in range(2)]; camel(Z('c02',0,.5),.6,.24,100); creak(at('c02',1)+.1,.6,.14); camel(S_('c03')+.4,.7,.22,96)
crunch(at('c04',0)+.9,.5); whoosh(at('c04',1)+.05,.7,.42,140,1800,0,.6); camel(at('c04',1)+.35,1.,.40,138); whoosh(at('c04',2)+.2,.9,.16,200,900); bell_(at('c05',1)+.6,.22,3); bell_(at('c05',2)+.4,.26,2); latch(S_('c06')+.35,.9); creak(S_('c06')+.45,.6,.12); [tick(t,.2,1700) for t in np.arange(at('c06',2)+.1,nth('c06',2)['t1'],.5)]; put(fx,bp(nz(1.2),1800,7000)*np.exp(-tt(1.2)/.5),at('c06',3)+.3,.12)
# d
[put(fx,lp(nz(.10),500)*np.exp(-tt(.1)/.02),at('d01',2)+.05+.2*i,1.3) for i in range(2)]; [put(fx,bp(nz(.12),700,2600)*np.hanning(int(.12*SR)),at('d01',3)+.08+.2*i,.18) for i in range(2)]; opened(S_('d02')+.25,.5); creak(at('d02',1)+.5,.4,.08); [put(fx,wood(170,.2),Z('d03',2,q),.8) for q in(.55,)]; put(fx,bp(nz(.9),2500,8000)*np.hanning(int(.9*SR)),at('d03',1)+.2,.06)
POPT=[('d04',1),('d11',1),('d14',1),('d14',3),('f07',2),('f07',3),('f07',4),('k01',1)]; [pop(at(l,k)+.03,.8) for l,k in POPT]; [creak(at(l,0)+.1,.45,.10) for l in('d04','d11','d14')]; put(fx,bp(nz(.2),700,2600)*np.hanning(int(.2*SR)),at('d04',2)+.2,.3)
[put(fx,modes(rng.uniform(1900,2700),((1,1,.08),(1.6,.5,.06)),.07,.3),t,.12) for t in np.arange(at('d05',1)+.1,X('d05')-.1,.21)]; [(opened(Z('d06',1,k/3+.02),.25,.6),shutd(Z('d06',1,k/3+.31),.35)) for k in range(3)]; opened(at('d06',2)+.05,.4,.7); latch(S_('d07')+.1,.3); latch(at('d07',2)+.3,.6)
creak(S_('d08')+.2,.6,.10); put(fx,modes(900,((1,1,.1),(2.2,.5,.08)),.12,.3),at('d08',2)+.5,.18); [tick(t,.10,2100) for t in np.arange(S_('d12')+.1,at('d12',3),.5)]; s=nth('d12',2); put(fx,bp(nz(.6*D_(s)),2200,7000)*np.sin(np.pi*tt(.6*D_(s))/(.6*D_(s)))**.5,Z('d12',2,.10),.07); shimmer(Z('d12',2,.72),.12)
[put(fx,modes(900,((1,1,.05),),.05,.8),at('d10',0)+.5+.12*i,.08) for i in range(5)]; shimmer(at('d10',1)+.4,.06); honk(Z('d13',0,.6),.26); [honk(at('d13',1)+.3+.33*i,.20,rng.uniform(220,300)) for i in range(4)]; bell_(S_('d15')+.3,.2,2); boom(at('d15',2)+.05,.4)
# e
opened(at('e01',3)+.15,.5); [(put(fx,bp(nz(.09),900,3000)*np.hanning(int(.09*SR)),t,.07)) for t in np.arange(S_('e05')+.3,at('e05',2)-.2,.5)]; creak(at('e04',0)+.3,.6,.10); creak(at('e03',4)+.5,.5,.08); boom(at('e05',2)+.1,.7); put(fx,bp(nz(.35),600,3500)*np.hanning(int(.35*SR)),at('e07',1)+.3,.10)
latch(S_('e08')+.15,.6); creak(S_('e08')+.25,1.1,.13); [boom(S_('e09')+t,.8) for t in(.05,.75,1.5)]; whoosh(at('e09',3)+.6,.5,.12,300,1500); put(fx,lp(nz(.15),400)*np.exp(-tt(.15)/.04),Z('e09',3,.80),.6)
u=tt(1.6); put(fx,(np.sin(2*np.pi*311*u)+.7*np.sin(2*np.pi*370*u)+.5*np.sin(2*np.pi*466*u))*np.sin(np.pi*u/1.6)**.8,at('e02',1)+.6,.030,-.7)      # the last train, far away
# f, g
[tick(t,.12,1900) for t in np.arange(S_('f01')+.1,X('f01'),1.)]; put(fx,bp(nz(2.),2500,8000)*np.hanning(2*SR),at('f02',1)+.2,.05); flames(at('f02',2),D_(nth('f02',2)),.35); strike(at('f02',2)+.03,.5); [tick(t,.14,1700) for t in np.arange(S_('f04')+.2,X('f04'),1.)]; [tick(t,.14,1700) for t in np.arange(at('f08',0)+.2,X('f08'),1.)]
camel(at('f07',0)+.4,.6,.26,120); camel(at('f07',0)+.9,.6,.18,150); latch(at('g01',1)+.1,.3); whoosh(at('g01',2)+.05,.4,.2,400,2000); latch(at('g01',3)+.6,.7); opened(S_('g02')-.02,.35,1.2); boom(S_('g02')+.03,.5); shutd(Z('g03',0,.45),.8); opened(Z('g03',0,.62),.3,.9); slam(at('g03',2)+.25,1.); boom(at('g03',2)+.25,.3); opened(at('g03',3)-.02,.25,.9)
[tick(t,.15,1700) for t in np.arange(at('g04',1)+.1,X('g07'),1.)]; put(fx,wood(690,.08),Z('g05',4,.0)-.75,.4); [hb(t,.16) for t in np.arange(S_('g09')+.1,X('g09')-.1,.82)]; [hb(t,.14) for t in np.arange(S_('g10')+.1,at('g10',4),.74)]
u=tt(1.4); put(fx,(np.sin(2*np.pi*311*u)+.7*np.sin(2*np.pi*370*u)+.5*np.sin(2*np.pi*466*u))*np.sin(np.pi*u/1.4)**.8,at('g08',1)+.5,.035,-.6)
# h
put(fx,bp(nz(.8),90,900)*np.hanning(int(.8*SR)),S_('h01')+.9,.9); creak(S_('h01')+.95,.7,.18); latch(S_('h02')+.05,.9); opened(at('h02',2)-.05,.3,1.1); slam(at('h03',1)+.15,.9); opened(at('h03',2)+.05,.3,1.); camel(at('h03',3)+.05,.6,.3,118); slam(at('h03',3)-.12,.8); honk(at('h03',4)+.1,.3); [slam(Z('h03',5,q),.8) for q in(.30,.92)]; honk(at('h03',6)+.05,.36)
put(fx,bp(nz(1.1),300,1500)*np.hanning(int(1.1*SR)),at('h04',1)+.1,.16); [put(fx,bp(nz(.22),500,2400)*np.hanning(int(.22*SR)),at('h04',1)+1.1+.5*i,.10) for i in range(5)]; put(fx,wood(300,.12),S_('h07')+.5,.35); [put(fx,modes(1568*k_,((1,1,.9),(1.5,.5,.7),(2.01,.4,.5)),1.8),S_('h08')+.3+.5*i,.07) for i,k_ in enumerate((1,1.12,1.26))]; latch(at('h08',1)+.4,1.); creak(at('h08',1)+.5,.9,.16); opened(at('h08',2)+.02,.4,1.1)
# i
[crunch(t,.10) for t in np.arange(at('i02',2)+.2,X('i02'),.5)]; [crunch(t,.10) for t in np.arange(S_('i03')+.2,at('i03',1),.55)]; s=nth('i03',1); chuff(s['t0'],s['t1'],.34,.30,.10,.30); whistle(s['t0']+.5,1.1,.05); bell_(at('i04',1)+.6,.25,2); bell_(at('i04',2)+.05,.42,int((X('i04')-at('i04',2))/.17)); shimmer(Z('i06',3,.3),.05)
rumble(S_('i11'),X('i11'),.6,2.2); u=tt(X('i11')-S_('i11')); put(fx,(np.sin(2*np.pi*392*u)+.5*np.sin(2*np.pi*587*u))*np.minimum(1,u*.8)*(.7+.3*np.sin(2*np.pi*11*u)),S_('i11'),.035); chuff(S_('i12'),X('i12'),.42,.30,.12,.38); rumble(S_('i12'),X('i12'),2.2,3.2); whistle(at('i12',1)+.2,1.2,.10); chuff(S_('i13'),X('i14'),.30,.24,.34,.55); rumble(S_('i13'),X('i14'),3.,4.4); put(fx,modes(300,((1,1,.1),(2.4,.6,.08)),.12,.5),at('i12',3)+.2,.5)
bell_(S_('i13')+.05,.38,int((at('i13',1)-S_('i13'))/.17)); shimmer(at('i14',1)+.15,.22); shimmer(at('i14',1)+.7,.14); chuff(S_('i15'),at('i15',2)+.3,.24,.22,.60,.70); rumble(S_('i15'),at('i16',1),4.4,5.5); whistle(at('i15',1)+.1,1.5,.16); latch(at('i15',2)+.3,1.2); screech(at('i15',2)+.4,at('i16',1)-at('i15',2)-.3,.24); whistle(S_('i16')+.1,D_(nth('i16',0)),.12); boom(at('i16',1)+.02,.9); put(fx,bp(nz(1.6),1500,8000)*np.exp(-tt(1.6)/.5),at('i16',1)+.15,.35)
[put(fx,modes(420,((1,1,.18),(2.3,.6,.12),(3.9,.4,.08)),.2,.4),Z('i16',2,q),.5) for q in(.25,.62)]; put(fx,lp(nz(.2),500)*np.exp(-tt(.2)/.04),S_('i17')+.9,1.2); chuff(S_('i19')+.1,X('i19')+.6,.62,.40,.24,.10,.2); whistle(at('i19',2)+.4,1.4,.035)
# j, k
shutd(Z('j01',0,.75),.4); [put(fx,modes(rng.uniform(900,1500),((1,1,.05),),.04,.2),t,.07) for t in np.arange(at('j01',1)+.3,nth('j01',1)['t1'],.37)]; [put(fx,wood(rng.uniform(150,200),.15),at('j03',1)+.1+.13*i,.6) for i in range(3)]; step(X('j03')-.3,.7); [put(fx,wood(690,.08),at('j04',2)+q,.3) for q in(.8,1.9)]; put(fx,bp(nz(.3),500,2400)*np.hanning(int(.3*SR)),S_('j06')+.25,.3); put(fx,modes(2400,((1,1,.06),(1.5,.6,.05)),.06,.3),S_('j06')+.6,.14)
chuff(at('j08',2),nth('j08',2)['t1'],.5,.4,.12,.06); shimmer(S_('j09')+.5,.08); shimmer(X('j09')-.55,.07); latch(S_('k01')+.4,.7); put(fx,wood(690,.08),Z('k02',2,.5),.35); opened(at('k04',1)+.35,.7,.9); rumble(S_('k05'),END-1.2,3.,3.); flames(S_('k05'),D_(nth('k05',0))+D_(nth('k05',1))*.7,.5); boom(S_('k05')+.05,.7); creak(Z('k05',1,.62),.9,.16); slam(Z('k05',1,.93),1.)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}
C_=[(0,1.15)]
def lv(l,v): C_.append((S_(l),v))
for l,v in dict(a03=.9,a05=.8,b01=1.05,b03=.9,b06=1.2,c01=1.05,d01=1.1,d06=.9,d07=1.1,d08=1.,d09=.95,d14=1.,d15=1.2,e01=1.,e02=.85,e05=.8,e07=.85,e09=1.05,f01=.7,f06=1.05,f08=.85,g01=1.15,g04=.7,g07=.6,g08=.75,g09=.8,g10=1.,h01=1.1,h04=.8,h05=.75,h07=.6,h08=1.1,i01=.7,i02=.9,i06=.85,i07=.65,i10=1.05,i11=.8,i12=1.05,i14=1.2,i17=1.,i18=1.15,i19=1.15,j01=.6,j02=.9,j04=1.2,j06=1.15,j07=.75,j08=.85,j09=.9,k01=1.,k04=.8,k05=1.1).items(): lv(l,v)
finish(music,.036,spec=hall_('a05 e07 g05 g07 g08 g09 g10 h04 h06 h07 i01 i07 i08 i10 j08',.055),curve=sorted(C_)+[(END-.8,1.1),(END,.9)])
