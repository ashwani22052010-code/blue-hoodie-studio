"""Music and noises of 'Dada ji ki Jeb'. One tune, five times: music box (toffee), lonely piano, memory, the fair's band, and home again."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
B,E_=sh0,sh1; SAN,SIT,HAR,SHE,FLU,ACC=15,104,21,111,73,21; GTR=25
TUNE=((0,76,1),(1,79,.5),(1.5,81,1.5),(3,79,1),(4,76,1),(5,74,.5),(5.5,72,1.5),(7,74,1),(8,76,1),(9,79,.5),(9.5,84,1.5),(11,83,1),(12,81,1),(13,79,.5),(13.5,76,2.5))   # 16 beats in C
CH=((48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67)))
def tune(t,b,pr,v,tr=0,n=16,k0=0,acc=None,av=34,stop=None):
    bt=60/b
    for o,p,d in TUNE:
        if k0<=o<k0+n and (stop is None or t+(o-k0)*bt<stop): note(pr,t+(o-k0)*bt,d*bt*1.15,p+tr,v)
    if acc is not None:
        for c in range(int(n/4)):
            r,ch=CH[int(k0/4+c)%4]; x=t+c*4*bt
            if stop and x>stop: break
            note(acc,x,4*bt,r+tr,av+6); [note(acc,x+(i+1)*bt,bt*2,ch[i%3]+tr,av) for i in range(3)]
# home: music box and guitar
tune(.25,84,CEL,56,0,16,0,GTR,40,B['a02']+.4); note(FLU,B['a01']+3.2,1.6,79,34)
t=nth('a02',0)['t0']+.55*(nth('a02',0)['t1']-nth('a02',0)['t0']); note(CEL,t-.9,1,76,44); note(CEL,t-.3,1,79,36); note(CEL,t+.5,1.6,78,30)      # the tune stops on a wrong note
drone(t+.4,E_['a03'],[45,52,57],30,STR); note(CELLO,B['a03']+.2,3.2,57,44); note(CELLO,V['a03']+dur('a03')+.1,2.4,53,52)
x=B['a04']; tune(x,58,PNO,46,-3,8,0,None,0,E_['a04']); chord(STR,x,E_['a04']-x,[45,52,60,64],34); chord(PNO,MARK['TITLE'],2.6,[45,57,64,69],54); note(CEL,MARK['TITLE']+.25,1,76,52); note(CEL,MARK['TITLE']+.75,.8,79,52); note(CEL,MARK['TITLE']+1.0,1.8,81,54); note(CELLO,B['a05'],4.,57,48); note(CELLO,B['a05']+2.4,3.6,53,50); drone(B['a05'],E_['a05'],[41,48,57],30,STR)
# roof
tune(B['b01']+.2,56,PNO,44,-3,8,0,None,0,E_['b02']); drone(B['b01'],E_['b02'],[45,52,60],26,STR); x=B['b03']; tune(x+.6,66,SAN,46,0,16,0,PNO,30,E_['b03']); drone(x,E_['b03'],[48,55,64],30,STR); s=nth('b03',1); [note(HARP,s['t0']+i*.16,1.6,60+[0,4,7,12,16,19][i%6],38) for i in range(6)]
x=nth('b04',0)['t0']; D=nth('b04',0)['t1']-x; pulse=lambda a,b,p,n0,v:[note(PIZ,a+i*p,.14,n0+(0,7,12,7)[i%4],v+i*1.5) for i in range(int((b-a)/p))]; pulse(x,x+.5*D,.24,48,40); chord(PIZ,x+.52*D,.3,[72,76,79,84],80); note(CEL,x+.52*D,1.4,96,70); hit(x+.52*D,81,80); chord(STR,nth('b04',1)['t0'],E_['b04']-nth('b04',1)['t0'],[60,64,67,72],56)
# the street and the work: a bouncy band. 116 beats a minute, one bar = 4 beats
def band(a,b,bpm,v=1.,lead=ACC,dhol=1,bass=1,k0=0):
    bt=60/bpm; i=0; t=a
    while t<b-.04:
        q=i%8; r,ch=CH[(i//4)%4]
        if bass and i%2==0: note(BASS,t,bt*.8,r-(0 if i%4==0 else 5),70*v)
        if i%2: chord(GTR,t,bt*.45,ch,46*v)
        else: chord(GTR,t+bt/2,bt*.3,ch,34*v)
        if dhol:
            for o,p,vv in((0,64,96),(.5,62,52),(.75,62,58),(1.0,63,0)): 
                if vv: hit(t+o*bt,p,vv*v)
            if q in(3,7): hit(t+.25*bt,63,74*v)
            hit(t+.5*bt,54,40*v)
        i+=1; t+=bt
    n=0; t=a
    while t<b-.3: tune(t,bpm,lead,62*v,0,16,0,None,0,b-.15); t+=16*bt
band(B['c01'],B['c03'],112,.72,SAN,0,1); band(B['c03'],MARK['ON']-1.35,116,.95)
x=MARK['ON']; [hit(x-1.2+i*.10,38,24+5*i) for i in range(11)]; chord(STR,x-1.2,1.25,[55,59,62,65],52); chord(BRASS,x,1.6,[48,60,64,67,72],74); chord(STR,x,2.4,[60,67,72,76,84],66); [note(HARP,x+i*.055,1.6,60+[0,4,7,12,16,19,24,28,31][i],62) for i in range(9)]; hit(x,49,92); hit(x,81,70); note(CEL,x+.2,2,96,62)
# the fair
drone(B['d01'],B['d02'],[48,55,60],34,STR); tune(B['d01']+.3,62,FLU,46,0,8,0,HARP,34,B['d02']+.2); x=B['d02']; tune(x+.2,62,STR,56,0,8,8,HARP,40,B['d03']); chord(STR,x,B['d03']-x,[48,55,64,67],50); chord(CHO,x,B['d03']-x,[60,64,67],44); note(PNO,B['d03']+.1,2,60,40); drone(B['d03'],E_['d03'],[48,55,64],34,STR); [note(HARP,B['d03']+.4+i*.3,1.6,[72,76,79,84,88][i%5],40) for i in range(8)]
x=MARK['DANCE']; band(x,B['d04']-.05,120,1.12); tune(x,120,SHE,50,0,16,0,None,0,B['d04']-.2)
x=B['d04']; tune(x+.5,60,SAN,48,0,16,0,PNO,34,E_['d05']); drone(x,E_['d05'],[48,55,64],34,STR); note(CELLO,B['d05']+.3,3.4,60,54); note(CELLO,B['d05']+3.5,3.2,64,54)
drone(B['d06'],E_['d06'],[53,60,65],32,STR); note(PNO,B['d06']+.2,2.4,65,42); note(PNO,B['d06']+1.6,2.4,69,42); note(CELLO,B['d07']+.2,4.6,57,40); note(PNO,B['d08']+.3,3,57,42); note(PNO,B['d08']+1.7,3,53,38); tune(B['d09']+.2,54,PNO,42,-3,8,0,None,0,E_['d09']); drone(B['d09'],E_['d09'],[45,52,60],30,STR)
x=nth('d10',0); t=x['t0']+.46*(x['t1']-x['t0']); note(CEL,t,1,76,62); note(CEL,t+.6,1,79,60); note(CEL,t+.95,1.8,81,62); x=nth('d10',2)['t0']; [note(CEL,x+.30+.055*i+.62,.8,72+[0,4,7,9,12,16,19,21][i%8]+(12 if i>7 else 0),44) for i in range(14)]; drone(t,E_['d10'],[48,55,60],32,STR)
x=B['d11']; tune(x+.2,60,PNO,50,0,8,0,HARP,34,E_['d11']); drone(x,E_['d11'],[48,55,64,67],38,STR); x=B['d12']; tune(x+.1,62,STR,66,0,16,0,HARP,44,E_['d12']+1); tune(x+.1,62,FLU,48,0,16,0,None,0,E_['d12']+1); chord(STR,x,4*60/62,[48,55,64,72],56); [chord(STR,x+4*60/62*i,4*60/62,(CH[i][0],*CH[i][1]),58) for i in(1,2,3) if x+4*60/62*i<E_['d12']]; chord(CHO,x+1.,E_['d12']-x-1,[60,64,67,72],50)
x=MARK['HOME']; tune(x+.1,84,CEL,58,0,16,0,GTR,42,END-1.2); drone(x+2,MARK['CARD'],[48,55,64],30,STR); chord(PNO,MARK['CARD']+.1,3.6,[48,60,64,67,72],50); note(CEL,MARK['CARD']+2.2,2,84,48)
music=render(list(ev))
# ---------------------------------------------------------------- air and noises
low=lp(n_,340); n2=nz(NN/SR+.01)[:NN]; bed('hall',lp(n2,420),.016); bed('roof',lp(n2,300),.020); cr=np.zeros(NN); t=0.
while t<NN/SR-1:
    for k in range(4): i=int((t+k*.055)*SR); q=int(.03*SR); cr[i:i+q]+=np.sin(2*np.pi*4300*np.arange(q)/SR)*np.hanning(q)
    t+=rng.uniform(.5,.9)
bed('roof',cr,.022,-.4); bed('str',lp(n_,420),.034); bd=np.zeros(NN)
for i in range(int(NN/SR/1.5)):
    t0=rng.uniform(0,NN/SR-1.5); f=rng.uniform(2800,4600)
    for k in range(rng.integers(2,6)): d=rng.uniform(.05,.10); u=tt(d); j=int((t0+k*.12)*SR); m=min(len(u),NN-j); bd[j:j+m]+=(np.sin(2*np.pi*(f*u+rng.uniform(-9000,9000)*u*u))*np.hanning(len(u)))[:m]
bed('str',bd,.030,-.3); bed('hall',bd,.010,-.6); day=np.zeros(NN); dusk=np.zeros(NN)
for s in SHOTS:
    if s['set']=='mela': (day if s['mood']=='day' else dusk)[int(s['t0']*SR):int(s['t1']*SR)]=1
amb[:,0]+=bd*sm(day)*.028; amb[:,1]+=np.roll(bd,900)*sm(day)*.024; crowd=sum(bp(nz(NN/SR+.01)[:NN],a,b)*(1+.7*np.interp(np.arange(NN)/SR,np.arange(0,NN/SR+1,.23),rng.uniform(-1,1,int(NN/SR/.23)+6)[:len(np.arange(0,NN/SR+1,.23))])) for a,b in((260,520),(500,1100),(1000,2100))); amb+=(crowd*sm(dusk,.5)*.012)[:,None]
people_noises(); clk=[s for s in SHOTS if s['set']=='hall']
for s in clk:                                                     # the wall clock ticks at home
    for k in range(int(np.ceil(s['t0'])),int(np.ceil(s['t1']))): tick(k,.20)
for line,k,q in(('a01',1,.46),('d10',0,.46)): s=nth(line,k); paper(s['t0']+q*(s['t1']-s['t0'])-.12,.30,.30)
s=[x for x in SHOTS if x['t0']==MARK['HOME']][0]; paper(s['t0']+.42*(s['t1']-s['t0']),.3,.28); s=nth('d10',2); [put(fx,wood(rng.uniform(700,1500),.06),s['t0']+.30+.055*i+.67+rng.uniform(0,.03),.30,rng.uniform(-.4,.4)) for i in range(14)]; paper(s['t0']+.25,.7,.22)
s=nth('a01',0); boom(MARK['ON'],.5,1.); whoosh(MARK['ON']-.5,.6,.35,200,3000,0,.9); [put(fx,modes(rng.uniform(1800,3200),((1,1,.1),),.08,.4),MARK['ON']+.02+i*.035,.12,rng.uniform(-.7,.7)) for i in range(10)]
w=[x for x in SHOTS if x['t0']>=MARK['WORK']][0]; put(fx,lp(nz(w['t1']-w['t0']),700)*np.hanning(int((w['t1']-w['t0'])*SR)),w['t0'],.5,.2); paper(w['t0']+.36*(w['t1']-w['t0']),.6,.4); w=[x for x in SHOTS if x['t0']>=MARK['WORK']][1]; [put(fx,bp(nz(.05),900,4000)*np.exp(-tt(.05)/.012),w['t0']+.1+i*.24,.35) for i in range(int((w['t1']-w['t0'])/.24))]
for b in('CARD','TITLE'):
    s=[x for x in SHOTS if x['t0']==MARK[b]][0]; paper(s['t0'],.35,.12); [pen(s['t0']+q[4],q[5],.20) for q in s['card'][:2]]
finish(music,.036,spec=dict(b03=(hall,.10),d12=(hall,.10),d05=(hall,.06)),curve=((0,1),(V['a03'],.8),(B['d07'],.7),(B['d08'],.6),(B['d10'],.9),(B['d12'],1.15),(END,1.1)))
