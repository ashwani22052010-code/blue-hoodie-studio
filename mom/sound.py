"""Music and noises of 'mom'. One lullaby for the whole film: a music box when she tucks him in, cheeky on clarinet and pizzicato while her words run wild, alone on a piano when she fades, on all the strings when her hand squeezes back."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
from cine import WORDS
B,E_=sh0,sh1; S_=lambda i:B[i]; X=lambda i:E_[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']
GTR,ACC,FLU,HRN,TIMP,UKU,TUBA,SQR,VIB,TRP,PADW,GLK,MUT=24,21,73,60,47,24,58,80,11,56,89,9,59
MEL=((0,67,2),(2,64,1),(3,72,3),(6,71,1),(7,69,1),(8,67,1),(9,69,3),(12,65,2),(14,69,1),(15,67,2),(17,64,1),(18,62,1),(19,64,1),(20,65,1),(21,60,3)); CH=((48,(60,64,67)),(45,(57,60,64)),(41,(57,60,65)),(41,(60,65,69)),(50,(57,62,65)),(48,(60,64,67)),(43,(59,62,67)),(48,(60,64,67)))      # 3/4, C
def lull(a,b,bpm,pr,v,tr=0,acc=None,av=30,leg=1.2,start=0,oct_=0,rest=0):
    bt=60/bpm; t=a-start*bt
    while t<b-.3:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt),p+tr+12*oct_,v) for o,p,d in MEL if a-.02<=t+o*bt<b-.2]
        if acc is not None:
            for c in range(8):
                r,ch=CH[c]; x=t+c*3*bt
                if a-.02<=x<b-.3: note(acc,x,min(2.8*bt,b-x),r+tr,av+8); [note(acc,x+(i+1)*bt*.5,min(bt*1.4,max(.2,b-x-(i+1)*bt*.5)),(ch[0],ch[1],ch[2],ch[1],ch[0])[i]+tr,av) for i in range(5) if x+(i+1)*bt*.5<b-.15]
        t+=(24+rest*3)*bt
MEL4=((0,67,.5),(.5,64,.5),(1,72,1),(2,71,.5),(2.5,69,.5),(3,67,1),(4,69,1),(5,65,.5),(5.5,69,.5),(6,67,1),(7,64,1),(8,62,.5),(8.5,64,.5),(9,65,1),(10,69,.5),(10.5,67,.5),(11,64,1),(12,62,1),(13,67,1),(14,60,1.5)); CH4=((48,(60,64,67)),(41,(57,60,65)),(43,(59,62,65)),(48,(60,64,67)))
def band(a,b,bpm,lead=CLAR,v=1.,drums=1,tr=0,style='pizz',minor=0):
    bt=60/bpm; t=a; i=0
    while t<b-.05:
        r,ch=CH4[(i//4)%4]; r-=3*minor; ch=tuple(x-3*minor for x in ch)
        if i%2==0: note(BASS,t,bt*.7,r+tr-(0 if i%4==0 else 5),64*v)
        else: chord(PIZ if style=='pizz' else UKU,t,bt*.35,[x+tr for x in ch],46*v)
        if style!='pizz': chord(UKU,t+bt/2,bt*.3,[x+tr for x in ch],30*v)
        if drums: hit(t,42,32*v); hit(t+bt/2,42,20*v); hit(t,36 if i%2==0 else 38,(56 if i%2==0 else 34)*v)
        if drums>1: hit(t+.5*bt,70,40*v)
        i+=1; t+=bt
    t=a
    while t<b-.4: [note(lead,t+o*bt,min(d*bt*.9,b-t-o*bt),p+tr-3*minor,56*v) for o,p,d in MEL4 if t+o*bt<b-.12]; t+=20*bt
def sneaky(a,b,bpm=100,v=1.,tr=0):
    bt=60/bpm; t=a; i=0; L=[45,None,52,None,51,None,50,48]
    while t<b-.05: p=L[i%8]; p and note(PIZ,t,bt*.4,p+tr,56*v); i%4==2 and note(BSN,t,bt*.6,(p or 57)+tr,42*v); i+=1; t+=bt*.5
def ost(a,b,bpm,v=1.,seq=(57,60,64,60,57,60,65,60),rise=0.,pr=PIZ,lo=1):
    bt=60/bpm/2; t=a; i=0
    while t<b-.05: k=(t-a)/(b-a); note(pr,t,bt*.8,seq[i%len(seq)]+int(rise*k//1),(40+18*k)*v); lo and i%4==0 and note(BASS,t,bt*2.5,seq[0]-12+int(rise*k//1),54*v); t+=bt; i+=1
pad=lambda a,b,ps,v=26,pr=STR: drone(a,b,ps,v,pr)
C1,A1,F1,G1,D1=[48,55,64],[45,52,60],[41,53,60],[43,55,62],[50,57,65]
stab=lambda t,ps=(48,55,60,64),v=62,d=.5,pr=TRP: chord(pr,t,d,ps,v)
# ================================================================ a: the hook
for k in range(4): t=at('a01',k); chord(PIZ,t+.03,.4,[[48,60,64,67],[45,57,60,64],[41,53,57,60],[43,50,55,59]][k],66); hit(t+.02,36,70); note(BASS,t+.02,.6,[36,33,29,31][k],70)
drone(S_('a01'),at('a01',3),[45,52],30); pad(at('a01',3),X('a01'),[43,50,59],30); note(CEL,at('a01',3)+.25,2.,79,40); note(CEL,at('a01',3)+.6,2.,83,36)
band(S_('a02'),X('a03')-.05,132,CLAR,.9); t=S_('a04'); [hit(t+.02,q,86) for q in(36,49)]; chord(BRASS,t+.02,1.3,[45,52,57,60],66); [hit(t+.35+.18*i,(45,47,43,41)[i%4],58) for i in range(12)]; note(TIMP,t+.02,1.2,33,80)
lull(S_('a05'),X('a05')-.05,92,CEL,50,0,HARP,28); note(CEL,S_('a06')+.55,3,88,26); note(VIB,S_('a06')+.55,3,76,22)
band(S_('a07'),at('a07',1)-.05,140,TRP,.95,2); drone(at('a07',1),X('a07'),[33,45,52],30); note(PNO,at('a07',1)+.1,3,57,40); note(PNO,at('a07',2)+.2,3,53,38); drone(at('a07',3),X('a07')+.2,[33,40,46],36,TREM)
ost(S_('a08'),at('a08',1),96,.6); pad(at('a08',1),X('a08'),A1,28); lull(at('a08',1)+.1,X('a08')-.1,72,PNO,46,-3); note(CELLO,at('a08',2),3.4,57,44)
# ================================================================ b: the birthday
lull(S_('b01'),X('b02')-.1,132,ACC,48,0,GTR,38); sneaky(S_('b03'),at('b03',1),104,.85); ost(at('b03',1),X('b03'),160,1.); sneaky(S_('b04'),X('b05')-.3,96,.9); note(BSN,X('b04')-.42,.4,45,50)
pad(S_('b06'),at('b06',1)+.2,F1,22); drone(at('b06',1),X('b07'),[45,52,57],24); q=at('b07',0)+.3*D_(nth('b07',0)); [note(CEL,q+.09*i,1.6,p,34+i) for i,p in enumerate((69,72,76,81,84,88,93,96,88,84,81,76,72,69))]; [note(HARP,q+.09*i,1.6,p-12,30) for i,p in enumerate((69,72,76,81,84,88,93,96))]; lull(at('b07',1)+.1,X('b07')-.2,80,CEL,40)
# ================================================================ c: the jungle
lull(S_('c01'),X('c02')-.1,104,CLAR,42,0,UKU,32); sneaky(S_('c03'),X('c04')-.1,92,.85); note(BSN,at('c04',1)+.5,.9,42,52); band(S_('c05'),X('c05'),150,BSN,.95,2,-5); sneaky(S_('c06'),X('c06')-.1,112,.95); [note(PIZ,at('c06',k)+.04,.3,60+2*k,62) for k in(1,2,3)]
chord(BRASS,S_('c07')+.02,.9,[45,51,57],56); drone(S_('c08'),X('c08'),[33,39,45],34); [hit(t,45,40) for t in np.arange(S_('c08')+.4,X('c08'),.62)]
ost(S_('c09'),at('c09',2)-.02,176,1.15,(57,60,64,60,57,60,65,63)); [hit(t,(45,43,45,47)[i%4],56) for i,t in enumerate(np.arange(S_('c09'),at('c09',2)-.1,60/176))]; pad(at('c09',2),X('c09'),C1,34); [note(HARP,at('c09',2)+.08*i,1.4,p,42) for i,p in enumerate((60,64,67,72,76,79,84))]; sneaky(at('c10',1),X('c10')-.6,92,.8)
# ================================================================ d: words that go wrong
band(S_('d01'),X('d02')-.1,116,CLAR,.88); note(BSN,S_('d03')+.4,.5,48,52); note(BSN,S_('d03')+.95,.8,43,52); band(S_('d04'),at('d04',3)-.05,128,BSN,.92,2,-5); chord(PIZ,at('d04',3)+.62*D_(nth('d04',3))+.08,.4,[48,60,64,67],60)
sneaky(S_('q01'),X('q01'),100,.9); note(TUBA,S_('q02')+.25,.4,41,62); note(TUBA,S_('q02')+1.05,.7,36,62)
def chip(a,b,bpm=150):
    bt=60/bpm; t=a; i=0
    while t<b-.05: r,ch=CH4[(i//8)%4]; note(SQR,t,bt*.22,(ch+(ch[0]+12,))[i%4]+12,40); i%2==0 and note(81,t,bt*.4,r-12,46); i%2 and hit(t,42,34); i+=1; t+=bt*.5
    t=a
    while t<b-.4: [note(SQR,t+o*bt,min(d*bt*.7,b-t-o*bt),p+12,52) for o,p,d in MEL4 if t+o*bt<b-.12]; t+=16*bt
chip(S_('q03'),X('q03')-.35); ost(S_('d05'),X('d05')-.05,150,1.); note(CEL,S_('d06')+.05,1.8,91,44); note(CEL,S_('d06')+.12,1.8,86,40); band(S_('d07'),X('d07'),104,BSN,.8,1,-5)
sneaky(S_('d08'),at('d08',2),88,.85); ost(at('d08',2),X('d08')+.02,184,1.1,rise=4.); chord(PIZ,S_('d09')+.05,.5,[48,55,60,64],50); band(S_('d10'),X('d10')-.5,138,CLAR,1.,2)
# ================================================================ e: the rules
lull(S_('e01'),X('e01')-.1,96,CEL,42,0,PNO,28); band(S_('e02'),X('e02')-.1,110,FLU,.72,1,0,'uku'); band(S_('e03'),at('e03',2)-.05,120,CLAR,.82); note(BSN,at('e03',2)+.35,.5,45,50); sneaky(S_('e04'),X('e05')-.1,100,.88)
t=S_('e06'); [note(HARP,t+.05*i,1.8,p,46+i) for i,p in enumerate((48,55,60,64,67,72,76,79,84,88,91))]; chord(BRASS,t+.05,1.6,[48,55,60,64,67],62); hit(t+.03,49,70); band(S_('e07'),X('e07')-.05,146,TRP,.98,2,0,'uku')
lull(S_('r01'),X('r01')-.1,112,CLAR,46,0,UKU,34); chord(TUBA,S_('r02')+.05,1.6,[24+12,31+12,36+12],70); note(TIMP,S_('r02')+.05,1.6,36,86); [note(TUBA,S_('r03')+.5*i,.35,(36,43,41,43)[i%4],56) for i in range(int((X('r03')-S_('r03'))/.5))]; lull(S_('r03'),X('r03')-.1,120,BSN,48,-12)
sneaky(S_('e08'),at('e08',1)-.05,100,.9); chord(BRASS,at('e08',1)+.02,1.7,[41,53,57,60,65],62); hit(at('e08',1)+.02,49,66); sneaky(at('e08',2),X('e08'),100,.8); lull(S_('e09'),X('e09')-.1,108,ACC,42,0,GTR,32); drone(S_('e10'),X('e10'),[45,57,64],30,TREM); [hit(t,36,52) for t in(S_('e10')+.3,S_('e10')+.9)]
band(S_('e11'),X('e11')-.05,160,TRP,1.08,2); chord(BRASS,S_('e12')+.03,2.,[48,55,60,64,72],66); lull(S_('e12')+.1,at('e12',1)-.05,120,TRP,64,0,None); pad(S_('e12'),at('e12',1),C1,40); pad(at('e12',1),X('e12'),A1,24); lull(at('e12',1)+.2,X('e12'),66,PNO,40,-3)
lull(S_('e13'),at('e13',1),112,CLAR,44,0,UKU,30); [note(HARP,at('e13',1)+.06*i,1.2,48+i*2,40) for i in range(22)]; pad(S_('e14'),X('e14'),[48,55,64,71],24,PADW); lull(S_('e14')+.2,X('e14')-.1,88,FLU,42,0,HARP,28)
lull(S_('e15'),X('e16')-.05,84,CEL,48,0,HARP,28); pad(S_('e15')+3,X('e16'),C1,18); drone(at('e17',1),X('e17'),[45,52,57,63],40,TREM); [note(HARP,at('e17',1)+.05*i,1.,57+i,40) for i in range(26)]
pad(S_('e18'),X('e19'),[36,48,55,62],30,PADW); lull(S_('e18')+.9,X('e19')-.2,58,CEL,40); note(VIB,S_('e18')+.4,4,79,28); pad(at('e19',1),X('e19'),F1,24); t=S_('e20'); [note(HARP,t+.05*i,1.4,p,44) for i,p in enumerate((55,59,62,67,71,74,79,83,86))]; band(at('e20',1),X('e20')-.3,132,CLAR,.8)
# ================================================================ f: the line, the six words
band(S_('f01'),X('f03')-.05,118,CLAR,.82,1,0,'uku'); note(BSN,S_('f04')+.6,.5,45,48); note(BSN,S_('f04')+1.2,.8,40,48); drone(S_('f05'),X('f05'),[45,52],24); note(CEL,at('f05',1)+.3,2.4,76,36); note(CEL,at('f05',1)+.9,2.4,72,34); note(CEL,at('f05',1)+1.5,2.8,69,32)
sneaky(S_('f06'),X('f06'),84,.8); drone(S_('f07'),X('f07')-.1,[33,45,51],34); ost(S_('f07'),X('f07')-.4,132,.85,(45,45,48,45,45,45,51,48)); lull(S_('f08')+.2,X('f09'),62,PNO,44,-3); pad(S_('f08')+2,X('f09'),A1,20); note(CELLO,S_('f09')+.3,4,45,34)
drone(S_('f11')+1.,X('f12'),[33,39,45],34,TREM); note(PNO,S_('f12')+.1,3,45,44); note(PNO,at('f12',1)+.1,4,33,56)
# ================================================================ g: she fades
band(S_('g01'),X('g01')-.4,100,CLAR,.55,0); drone(at('g02',0)+.46*D_(nth('g02',0)),X('g02'),[45,51],30); pad(S_('g03'),X('g05'),A1,24); lull(S_('g03')+.3,X('g05'),58,PNO,46,-3,None); lull(S_('g05'),X('g05'),58,CELLO,38,-15); lull(S_('g14')+.1,X('g14'),66,CLAR,36,-3,PIZ,28)
ost(S_('g06'),X('g06'),124,.8,(57,60,64,60,56,59,64,59),pr=STR); lull(S_('g07')+.2,X('g07'),60,CEL,40,-3,HARP,24); note(PNO,at('g08',1)+.2,3.4,57,40); note(PNO,at('g08',1)+1.6,3.4,53,38); pad(S_('g09'),X('g12'),F1,20); lull(S_('g09')+.4,X('g12'),58,PNO,42,-3,None); lull(S_('g11'),X('g12'),58,STR,34,-3); drone(S_('g13'),X('g13'),[33,45,52],32,TREM); [note(CELLO,S_('g13')+.5*i,.4,(45,45,48,50)[i%4],50) for i in range(int((X('g13')-S_('g13'))/.5))]
# ================================================================ h: the sea
ost(S_('h01'),X('h01'),108,.9,(45,52,57,52,45,52,58,52),pr=CELLO,lo=0); pad(S_('h01'),X('h02'),A1,28); lull(S_('h02'),X('h07'),66,GTR,46,-3); pad(S_('h07'),X('h07'),F1,26); ost(S_('h03'),X('h03'),132,1.05,(45,52,57,60,57,52,45,51),2.,STR); lull(S_('h03'),X('h03'),88,HRN,54,-15); [hit(t,41,56) for t in np.arange(S_('h03'),X('h03'),60/66)]
pad(S_('h04'),X('h04'),D1,30); lull(S_('h04')+.2,X('h04'),72,CELLO,46,-15); lull(S_('h08')+.2,X('h08')-.8,56,PNO,44,-3); drone(S_('h08'),X('h08')-.5,[45,52],20,STR); ost(S_('h05'),X('h05')+.02,168,1.2,(57,64,60,64,57,65,62,65),6.,STR); pad(S_('h06')+.1,X('h06'),[41,48,57,64],26); note(CEL,S_('h06')+.3,3,88,36); note(CEL,S_('h06')+1.1,3,84,32)
# ================================================================ i: whose power it was
pad(S_('i01'),X('i02'),A1,22); lull(S_('i01')+.3,X('i02'),56,CEL,38,-3,None); note(PNO,S_('i03')+.2,3,57,40); drone(S_('i03'),X('i04'),[45,52,57],22,STR); note(PNO,at('i04',1)+.05,4,48,54); note(PNO,at('i04',1)+.05,4,55,46)
q=S_('i05'); lull(q,X('i08'),76,PNO,48,0,HARP,32); pad(q,X('i09'),C1,26); lull(S_('i07'),X('i08'),76,FLU,44); lull(S_('i08'),X('i09'),76,STR,46); lull(S_('i09')+.2,X('i09'),64,CEL,42)
lull(S_('i10'),X('i11')-.3,60,PNO,48,-3,None); pad(S_('i10'),X('i11'),F1,26); lull(S_('i11'),X('i11')-.3,60,CELLO,44,-15); note(PNO,S_('i12')+.5,4,45,36); pad(S_('i13'),X('i13'),A1,20); lull(S_('i19'),X('i20'),66,CLAR,42,0,HARP,30); pad(S_('i19'),X('i20'),F1,24); lull(S_('i20'),X('i20'),66,STR,42)
drone(S_('i14'),X('i14'),[43,50,55],30,TREM); note(PNO,S_('i15')+.1,4,53,38); note(PNO,at('i15',1)+.1,4,50,36); pad(S_('i16'),X('i16')+.1,[41,53,57,60],30); lull(S_('i16')+.2,X('i16'),58,STR,46,5,None); q=S_('i17'); pad(q,q+.55*D_(nth('i17',0)),G1,34); q=q+.55*D_(nth('i17',0)); [note(HARP,q-.5+.05*i,1.8,p,38+i) for i,p in enumerate((43,50,55,59,62,67,71,74,79))]; pad(q,X('i18'),[36,48,55,60,64,72],58); lull(q,X('i18'),72,STR,82,0,HARP,44); lull(q,X('i18'),72,HRN,62,-12); note(TIMP,q+.02,2.2,36,78); lull(S_('i18'),X('i18'),72,CEL,50,12)
# ================================================================ j: the best nothing
lull(S_('j01')+.05,X('j02')-.1,138,ACC,48,0,GTR,38); pad(S_('j01'),X('j01'),C1,28); band(S_('j03'),X('j04')-.2,116,CLAR,.8,1,0,'uku'); lull(S_('j05'),X('j05')-.05,84,CEL,48,0,HARP,28); note(BSN,S_('j06')+.35,.4,45,50); note(BSN,S_('j06')+.85,.8,40,50)
q=at('j07',1); lull(S_('j07'),q,120,CLAR,42,0,UKU,30); lull(q+.05,END-.6,84,PNO,46,0,HARP,34); lull(at('j07',2),END-.5,84,STR,54); pad(at('j07',3),END-.3,C1,32); q=at('j07',4); pad(q,END-.3,[36,48,55,60,64],44); lull(q,END-.4,84,CEL,44,12); chord(HARP,END-2.4,2.4,[48,60,64,67,72,79],52)
music=render(list(ev))
# ------------------------------------------------------------------ air
def birds_(n,seed=0):
    bd=np.zeros(NN); r=np.random.default_rng(seed)
    for i in range(int(NN/SR/n)):
        t0=r.uniform(0,NN/SR-1.5); f=r.uniform(2600,4600)
        for k in range(r.integers(2,6)): u=tt(r.uniform(.05,.10)); j=int((t0+k*.12)*SR); m=min(len(u),NN-j); bd[j:j+m]+=(np.sin(2*np.pi*(f*u+r.uniform(-9000,9000)*u*u))*np.hanning(len(u)))[:m]
    return bd
def murmur(voices,seed,lo=1100,hi=2600):
    mur=np.zeros(NN); r=np.random.default_rng(seed)
    for v_ in range(voices):
        t=r.uniform(0,.5); f0=r.choice([120,140,210,260,300,330])
        while t<NN/SR-.5:
            d=r.uniform(.10,.24); u=tt(d); f=f0*r.uniform(.9,1.2)*(1+.12*np.sin(u*9)); ph=np.cumsum(f)/SR; y=bp(2*(ph%1)-1,r.uniform(300,700),r.uniform(lo,hi))*np.hanning(len(u)); j=int(t*SR); m=min(len(u),NN-j); mur[j:j+m]+=y[:m]*r.uniform(.3,1); t+=d*r.uniform(.8,1.3)+(r.uniform(.3,1.4) if r.random()<.16 else 0)
    return lp(mur,2400)
n0=nz(NN/SR+.01)[:NN]; ms=lambda f:mask(f,.10); inn=ms(lambda s:s['set'] in('home','den','klas')); air(lp(n0,420),inn,.012); air(lp(n0,420),ms(lambda s:s['set'] in('lane','bank','yard')),.022)
air(birds_(1.4,1),ms(lambda s:s['set'] in('lane','bank','yard') and s['mood'] in('day','gold')),.020,-.3); air(birds_(.45,2)+.6*birds_(.9,5),ms(lambda s:s['set']=='jungle'),.034,.2); air(bp(n0,400,5200)*lfo(.8,1.1,2.),ms(lambda s:s['set']=='jungle'),.042)
mu=murmur(12,3); air(mu,ms(lambda s:len(s['cast'])>6 and s['set'] in('lane','bank','yard','klas') and s['line'] not in('f04','r02')),.016,.15); crowd_=murmur(30,8,900,3000)+.5*bp(n0,500,2200)*lfo(.6,1.2,3.); air(crowd_,ms(lambda s:s['set']=='arena' and s['line'] not in('e10',)),.050); air(crowd_,ms(lambda s:s['line']=='e10'),.018)
air(wind_(.8),ms(lambda s:s['set']=='above'),.05); air(wind_(1.),ms(lambda s:s['set']=='lantern' and s['mood']=='night'),.030,.2); air(wind_(.35),ms(lambda s:s['set']=='spire'),.022); air(sea_(.35),ms(lambda s:s['set']=='cape'),.075,-.1); air(sea_(1.1),ms(lambda s:s['set']=='brine' and s['mood']=='night'),.19); air(wind_(.9),ms(lambda s:s['set']=='brine' and s['mood']!='day'),.09,.2); air(sea_(.5),ms(lambda s:s['set']=='brine' and s['mood']!='night'),.10); air(sea_(.2),ms(lambda s:s['set']=='lantern' and s['mood']=='dawn'),.03); air(gullcry(2.,8),ms(lambda s:(s['set'] in('cape','brine') and s['mood'] in('day','dawn'))),.040,.3)
cr=np.zeros(NN); t=0.
while t<NN/SR-1:
    for k in range(4): i=int((t+k*.055)*SR); q=int(.03*SR); cr[i:i+q]+=np.sin(2*np.pi*4300*np.arange(q)/SR)*np.hanning(q)
    t+=rng.uniform(.5,.9)
air(cr,ms(lambda s:s['mood']=='night' and s['set'] in('lane','den')),.012,-.4)
# ------------------------------------------------------------------ what happens
for s in SHOTS: s['all_']=s['cast']; s['cast']={k:a for k,a in s['cast'].items() if not a.get('bg')}
people_noises()
def clap(t,g=.3,p=0): put(fx,bp(nz(.05),900,4200)*np.exp(-tt(.05)/.010),t,g,p)
def cheer(t,d,g=.2): u=tt(d); put(fx,bp(nz(d),500,2600)*np.clip(u/.25,0,1)*np.exp(-u/(d*.55)),t,g); [clap(t+rng.uniform(.1,d*.9),g*.7,rng.uniform(-.7,.7)) for _ in range(int(d*34))]
def growl(t,d=1.5,g=.5): u=tt(d); f=62+22*np.sin(np.pi*u/d); ph=np.cumsum(f)/SR; x=(2*(ph%1)-1)*(.55+.45*np.sin(2*np.pi*27*u))+.5*lp(nz(d),700)[:len(u)]; put(fx,(bp(x,90,900)+.4*bp(x,900,2200))*np.sin(np.pi*np.minimum(1,u/d))**.6,t,g)
def meow(t,g=.2,f=560,p=0,d=.55): u=tt(d); q=u/d; F=f*(1+.45*np.sin(np.pi*q)**1.2-.12*q); ph=np.cumsum(F)/SR; x=2*(ph%1)-1; put(fx,(bp(x,700,1500)+.7*bp(x,1800,3400))*np.sin(np.pi*q)**.7,t,g,p)
def bark(t,g=.3,f=230,p=0): d=.16; u=tt(d); ph=np.cumsum(f*(1.25-1.6*u))/SR; put(fx,bp(2*(ph%1)-1+.5*nz(d)[:len(u)],300,2400)*np.exp(-u/.05)*np.minimum(1,u*120),t,g,p)
def horn(t,d=.35,g=.16): u=tt(d); put(fx,lp(np.sign(np.sin(2*np.pi*349*u))+np.sign(np.sin(2*np.pi*440*u)),2600)*np.minimum(1,np.minimum(u*60,(d-u)*30)),t,g)
def kick(t,g=1.): put(fx,lp(nz(.12),420)*np.exp(-tt(.12)/.03),t,2.2*g); put(fx,modes(130,((1,1,.2),(2.1,.4,.1)),.14,.4),t,.6*g)
def slam(t,g=1.): put(fx,lp(nz(.4),300)*np.exp(-tt(.4)/.06),t,2.8*g); put(fx,wood(120,.25),t,.9*g); put(fx,bp(nz(.12),800,3000)*np.exp(-tt(.12)/.02),t,.4*g)
def zap(t,d=.9,f0=300,f1=1800,g=.10): u=tt(d); ph=np.cumsum(f0*(f1/f0)**(u/d))/SR; put(fx,np.sin(2*np.pi*ph)*np.sin(np.pi*u/d)**.8+.3*np.sin(4*np.pi*ph)*np.sin(np.pi*u/d),t,g)
def shimmer(t,g=.12): put(fx,modes(1568,((1,1,.6),(1.5,.6,.5),(2.01,.5,.4),(3.02,.3,.3),(4.1,.2,.2)),1.3),t,g); whoosh(t-.25,.7,g*1.4,2400,9000,0,.4)
def crash(t,g=.3): [glass(t+rng.uniform(0,.10),g*rng.uniform(.4,1),rng.uniform(-.3,.3)) for _ in range(9)]; put(fx,bp(nz(.16),1800,9000)*np.exp(-tt(.16)/.03),t,g)
def pop(t,g=.4,f=520): u=tt(.09); put(fx,np.sin(2*np.pi*(f*u+2600*u*u))*np.exp(-u/.025),t,g)
def boing(t,g=.25,f=180,d=.6): u=tt(d); put(fx,np.sin(2*np.pi*(f*u+30*np.sin(2*np.pi*7*u)*u))*np.exp(-u/.2)*(1+.6*np.sin(2*np.pi*14*u)),t,g)
def rev_tick(a,b,p=.085,g=.30):
    for t in np.arange(a,b,p): x=modes(2600,((1,1,.12),(1.7,.6,.08)),.06,.5)[::-1]; put(fx,x,t,g)
W_=lambda l,w:V[l]+next((WORDS[l][i][0] for i,x in enumerate(film.TX[l].lower().split()) if x.strip('.,!?')==w),0.)
prev=None
for s in SHOTS:
    D=D_(s); m=s.get('grade')=='memory'
    if m and (prev is None or prev.get('grade')!='memory'): whoosh(s['t0']-.10,.42,.24,400,7000,0,.55); put(fx,modes(1568,((1,1,.5),(2.01,.4,.3),(3.02,.2,.2)),.55),s['t0']+.02,.08)
    if s.get('clock') and s['set'] in('home','den') and s['mood'] in('night','lamp') and s['line'] not in('f10','f11','f12') and not s['line'].startswith('b'): [tick(n,.13) for n in range(int(np.ceil(s['t0'])),int(np.ceil(s['t1'])))]
    for k,a in s['cast'].items():
        if a.get('stair'): c=a['stair']; n=int(abs(c['k1']-c['k0'])); [(step(s['t0']+(j+.5)/n*D,.40,.2*(-1)**j),put(fx,modes(170,((1,1,.2),(2.3,.4,.1)),.16,.2),s['t0']+(j+.5)/n*D,.12)) for j in range(n)]
        if a.get('loop')=='clap': [clap(t,.30) for t in np.arange(s['t0']+.12,s['t1']-.05,math.pi/8.5)]
    prev=s
Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k))
# hook
for k in range(1,4): whoosh(at('a01',k)-.16,.34,.36,500,6500,.2*(-1)**k,.6)
[meow(at('a01',1)+.1+.23*i,.13,rng.uniform(450,720),rng.uniform(-.6,.6)) for i in range(4)]; bark(at('a01',1)+.35,.28); cheer(S_('a01'),1.2,.10); whoosh(S_('a04')-.25,.5,.5,200,5000,0,.55); boom(S_('a04'),.5); growl(S_('a04')+.25,1.6,.55); zap(S_('a06')-.18,.5,300,2400,.07); cheer(S_('a07'),1.9,.24); tick(at('a07',3)+.05,.5); [tick(at('a07',3)+.05+j,.5) for j in range(1,4) if at('a07',3)+j<X('a07')]; shimmer(at('a08',2),.10)
# birthday
s=nth('b03',1); strike(s['t0']+.02,.5); flames(s['t0']+.1,D_(s),.24); puffout(S_('b04')-.05,.8); s=nth('b06',0); whoosh(Z('b06',0,.30),.7,.5,300,2600,0,.4); puffout(Z('b06',0,.42),.7); [clap(t,.22,rng.uniform(-.4,.4)) for t in np.arange(at('b06',1)+.1,at('b06',1)+1.3,.17)]; shimmer(Z('b07',0,.30),.12); flames(Z('b07',0,.34),X('b07')-Z('b07',0,.34),.07); [clap(t,.20,.3) for t in np.arange(at('b07',1)+.1,X('b07')-.2,.36)]
# morning
[ (put(fx,lp(nz(.8),380)*np.sin(np.pi*tt(.8)/.8)**2,t,.9)) for t in(at('c01',1)+.3,at('c01',1)+1.7)]; [put(fx,bp(nz(.35),200,900)*np.hanning(int(.35*SR))*(1+.5*np.sin(2*np.pi*30*tt(.35))),Z('c04',0,q),.5) for q in(.1,.35,.6)]
for t in np.arange(S_('c05')+.1,X('c05'),.42): put(fx,lp(nz(.2),260)*np.exp(-tt(.2)/.05),t,1.8); put(fx,modes(210,((1,1,.2),(1.7,.5,.12)),.2,.5),t+.05,.25)
[pop(at('c06',k)+.03,.30,420+90*k) for k in(1,2,3)]; whoosh(S_('c08')-.3,.6,.45,200,5000,0,.6); growl(Z('c08',1,.05),1.1,.42); growl(Z('c08',1,.60),1.5,.75); growl(S_('c09')+.3,1.2,.5); [put(fx,lp(nz(.14),200)*np.exp(-tt(.14)/.04),t,1.6) for t in np.arange(S_('c09'),at('c09',1),.21)]; slam(S_('c10')+.02,.9); [put(fx,lp(nz(.2),240)*np.exp(-tt(.2)/.05),t,1.7) for t in(S_('c10')+1.1,S_('c10')+1.45,S_('c10')+2.3)]; growl(S_('c10')+1.2,1.2,.16)
# d
pop(Z('d01',1,.30),.35); put(fx,modes(2100,((1,1,.05),(1.7,.6,.04)),.08,.9),Z('d04',3,.60),.8); whoosh(Z('d04',3,.6),.5,.25,3000,9000,0,.1); s=nth('d06',0); crash(s['t0']+.02,.22); whoosh(s['t0']-.2,.5,.4,2500,9000,0,.6); [glass(s['t0']+.2+.13*i,.08,0,rng.uniform(3500,7000)) for i in range(6)]
s=nth('d07',0); motor(s['t0'],D_(s),.26,38,48); t=s['t0']+.30*D_(s); horn(t,.30,.13); horn(t+.42,.42,.13); [put(fx,modes(rng.uniform(900,1500),((1,1,.05),),.05,.2),t,.16) for t in np.arange(S_('d08')+.1,at('d08',1),.31)]; whoosh(at('d08',2),.6,.35,200,2200,0,.6)
r_=np.random.default_rng(3); T0,T1=S_('d10')+.05,at('d10',2)
[(meow(t,.10,r_.uniform(430,760),r_.uniform(-.8,.8),r_.uniform(.35,.6)) if r_.random()<.68 else bark(t,.22,r_.uniform(180,300),r_.uniform(-.8,.8))) for t in np.arange(T0,T1,.19)]; [boing(t,.10,r_.uniform(140,240),.3) for t in np.arange(T0+.3,T1,.47)]; whoosh(Z('d10',2,.22),.4,.25,800,3000); boing(Z('d10',2,.34),.22,210,.5); meow(Z('d10',2,.62),.18,640)
pop(S_('q02')+.12,.4,300); pop(S_('q02')+.30,.4,360)
# e
s=nth('e03',2); [put(fx,modes(700,((1,1,.1),(2.4,.3,.05)),.12,.1),s['t0']+.5,.10)]; shimmer(S_('e06')+.02,.14); [paper(t,.35,.06,rng.uniform(-.5,.5)) for t in np.arange(S_('e06')+.3,X('e07'),.33)]; cheer(S_('e07'),2.6,.14); zap(at('r01',1)+.9*D_(nth('r01',1)),.9,120,900,.10); [boom(t,.42) for t in(S_('r02')+.05,S_('r02')+1.2)]; put(fx,lp(nz(1.4),160,3)*np.exp(-tt(1.4)/.5),at('r03',1)+.05,4.); [put(fx,wood(rng.uniform(90,140),.3),at('r03',1)+.05+.07*i,.4) for i in range(6)]
kick(Z('e11',0,.20)); whoosh(Z('e11',0,.22),.5,.3,400,3000); cheer(Z('e11',0,.60),1.5,.30); kick(Z('e11',1,.02)); cheer(Z('e11',1,.5),1.3,.32); bounce(Z('e11',2,.12),.4); cheer(Z('e11',2,.7),1.2,.32); boing(at('e11',3)+.1,.16,150,.5); cheer(S_('e12'),4.2,.42); u=tt(1.0); put(fx,np.sin(2*np.pi*(2750+60*np.sign(np.sin(2*np.pi*22*u)))*u)*np.minimum(1,u*30)*np.minimum(1,(1.-u)*20),at('e10',0)+.75*D_(nth('e10',0)),.05)
zap(Z('e13',1,.18),2.0,160,1500,.10); s=nth('e14',2); u=tt(D_(s)+1.2); put(fx,lp(nz(D_(s)+1.2),900)[:len(u)]*np.exp(-((u-.9)/.7)**2),s['t0']-.2,1.6); pop(at('e14',3)+.15,.25)
zap(at('e17',1),1.3,200,2600,.10); whoosh(at('e17',1)-.1,1.6,.5,200,5000,0,.75); shimmer(at('e19',0)+1.0,.06); zap(S_('e20'),1.,1800,240,.08); whoosh(S_('e20')+.2,1.0,.4,300,4000,0,.8); put(fx,lp(nz(.3),260)*np.exp(-tt(.3)/.07),at('e20',1)+.02,2.2); boing(at('e20',1)+.04,.20,130,.7)
# f
bark(S_('f04')+1.4,.07,260,.6); tick(S_('f11')+.05,.8); s0,s1=Z('f11',1,.14),X('f11'); rev_tick(s0,s1,.085,.34); rev_tick(S_('f12'),X('f12'),.17,.12); put(fx,modes(98,((1,1,1.),(1.5,.5,.8),(2.02,.4,.6)),1.8),S_('f11')+.05,.5); [put(fx,bp(nz(.3),600,2600)*np.hanning(int(.3*SR)),t,.18) for t in np.arange(S_('f08'),X('f08')-.3,.75)]
# g
crash(Z('g02',1,.22),.42); shimmer(S_('g03'),.05); slam(at('g06',1)+.25,.35); put(fx,modes(1900,((1,1,.05),(1.6,.6,.04)),.07,.7),at('g06',1)+.6,.5); rev_tick(S_('g06'),at('g06',1),.10,.22); paper(at('g09',1)-.05,.3,.10); [hb(t,.10) for t in np.arange(S_('g13')+.2,X('g13'),.86)]
# h, i
motor(at('h02',1),D_(nth('h02',1))+.1,.22,30,38); [whoosh(t,1.1,.32,120,900,.3*(-1)**i,.6) for i,t in enumerate(np.arange(S_('h03')+.1,X('h03'),1.2))]; [hb(t,.11) for t in np.arange(S_('h08')+.2,X('h08'),.95)]; flames(S_('h06'),X('i02')-S_('h06'),.07); shimmer(at('h06',1),.07); slam(at('i04',1)+.02,.12); [hb(t,.12) for t in np.arange(S_('i12')+.2,X('i12'),.98)]; [hb(t,.12) for t in np.arange(S_('i15')+.1,X('i16')-.4,.92)]; shimmer(Z('i17',0,.52),.16); boom(Z('i17',0,.55),.30)
[put(fx,modes(rng.uniform(1700,1900),((1,1,.05),),.05,.2),t,.05) for t in np.arange(S_('i08'),X('i08'),.13)]; motor(S_('j02'),X('j02')-S_('j02'),.13,28,30); meow(X('j02')-.5,.12,650); pop(S_('j06')+.05,.4,360); put(fx,modes(1200,((1,1,.08),(1.4,.6,.06)),.1,.1),Z('j06',0,.55),.12); meow(at('j07',4)+2.2,.05,620,.4)
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}
cv=[(0,1.1),(S_('a05')-.1,.9),(S_('a06'),.7),(S_('a07'),1.),(S_('a08'),.8),(S_('b01'),1.),(S_('b06'),.75),(S_('c01'),.95),(S_('c09'),1.2),(at('c10',1),.8),(S_('d01'),1.),(S_('d03'),.7),(S_('d04'),1.),(S_('d06'),.5),(S_('d07'),.95),(S_('e01'),.85),(S_('e06'),1.25),(S_('e08'),.95),(S_('e11'),1.25),(at('e12',1),.75),(S_('e13'),.95),(S_('e15'),.85),(S_('e18'),.8),(S_('e20'),1.05),(S_('f04'),.6),(S_('f06'),.9),(S_('f08'),.72),(S_('f10')-.3,.25),(X('f11')-1.5,.45),(S_('f12'),.9),(S_('g01'),.8),(S_('g03'),.75),(S_('g08'),.55),(S_('g13'),.95),(S_('h03'),1.15),(S_('h08'),.7),(S_('h05'),1.2),(S_('h06'),.7),(S_('i03'),.6),(at('i04',1),.65),(S_('i05'),.85),(S_('i08'),1.),(S_('i10'),.8),(S_('i12')-.1,.35),(X('i12'),.3),(S_('i13'),.6),(S_('i14'),.85),(S_('i15'),.40),(X('i15'),.35),(S_('i16')+.5,.75),(S_('i17'),1.),(Z('i17',0,.55),1.55),(X('i18')-.3,1.6),(S_('j01'),1.),(S_('j06'),.7),(S_('j07'),.9),(at('j07',4),1.35),(END,1.4)]
finish(music,.034,spec=hall_('h05 h06 i01 i02 i04 i05 i10 i11 i12 i13 i14 i15 i16 i17 i18',.07),curve=cv)
