"""Music and noises of 'light'. An accordion waltz by day; plucked strings that run and climb; almost nothing while the matches go out; then the whole orchestra when the light comes back."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
B,X_=sh0,sh1; S_=lambda i:B[i]; X=lambda i:X_[i]; at=lambda i,k:nth(i,k)['t0']
ACC,GTR,FLU,HRN,TIMP=21,24,73,60,47
MEL=((0,69,2),(2,72,1),(3,76,2),(5,74,1),(6,72,2),(8,71,1),(9,69,3),(12,67,2),(14,72,1),(15,76,2),(17,79,1),(18,77,2),(20,74,1),(21,72,3)); CH=((57,(60,64)),(53,(57,60)),(48,(55,64)),(55,(59,62)),(48,(55,60)),(53,(57,60)),(55,(59,62)),(48,(55,64)))      # 3/4, A minor to C
def tune(a,b,bpm,pr,v,tr=0,leg=1.05,start=0):
    bt=60/bpm; t=a-start*bt
    while t<b:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt),p+tr,v) for o,p,d in MEL if a-.01<=t+o*bt<b-.15]; t+=24*bt
def waltz(a,b,bpm,v=1.,tr=0,pr=GTR):
    bt=60/bpm; t=a; i=0
    while t<b-.1:
        r,c=CH[(i//3)%8]
        note(BASS,t,bt*.9,r-12+tr,58*v) if i%3==0 else chord(pr,t,bt*.5,[x+tr for x in c],44*v); i+=1; t+=bt
def ost(a,b,bpm,v=1.,seq=(57,60,64,60,57,60,65,60),tr=0,rise=0.,pr=PIZ):
    bt=60/bpm/2; t=a; i=0
    while t<b-.05: k=(t-a)/(b-a); note(pr,t,bt*.8,seq[i%len(seq)]+tr+int(rise*k//1),(40+18*k)*v); (i%4==0) and note(BASS,t,bt*2.5,seq[0]-12+tr+int(rise*k//1),54*v); t+=bt; i+=1
def pad(a,b,ps,v=28,pr=STR): drone(a,b,ps,v,pr)
AM,F_,C_,G_=[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62]
# a
pad(S_('a01'),at('a01',2),[45,52],30); note(CEL,S_('a01')+.5,2,81,34); note(CEL,S_('a01')+1.6,2,76,30); drone(at('a01',1)+.5,X('a01')+.3,[33,40,45],40,TREM); note(CELLO,at('a01',2),3.,45,48); note(TIMP,at('a01',2)+.05,1.2,33,62)
waltz(S_('a02')+.05,X('a03')-.2,168,.95); tune(S_('a02')+.05,X('a02'),168,ACC,58); tune(S_('a03'),X('a03')-.1,168,CLAR,46,0,1.05,12); pad(S_('a03'),X('a03'),C_,24)
pad(S_('a04'),X('a04'),AM,28); tune(S_('a04')+.4,X('a04'),92,PNO,40); drone(at('a04',2),X('a04')+.2,[33,45,52],34,TREM)
# b, c: running, driving, climbing
ost(S_('b01'),X('b01')+.02,152,1.); [hit(t,36,50) for t in np.arange(S_('b01'),X('b01'),60/152)]; [hit(t,42,26) for t in np.arange(S_('b01')+30/152,X('b01'),60/152)]
ost(S_('b02'),at('b02',2)-.05,152,1.05,(57,60,64,69,64,60,57,55)); [hit(t,36 if i%2==0 else 38,54) for i,t in enumerate(np.arange(S_('b02'),at('b02',2)-.1,60/152))]; tune(S_('b02')+.1,at('b02',2)-.1,190,BSN,52,-12); note(BSN,at('b02',2)+.35,.5,45,60); note(BSN,at('b02',2)+.80,.9,40,58)
ost(S_('c01'),at('c02',0)+.40*(nth('c02',0)['t1']-nth('c02',0)['t0'])-.02,160,1.05,(57,64,60,64,57,65,62,65),0,5.); pad(S_('c01'),S_('c02')+.6,AM,30,TREM); [hit(t,36,44) for t in np.arange(S_('c01'),S_('c02')+.6,60/80)]
q=at('c02',1); note(PNO,q+.25,3,57,40); note(PNO,q+1.1,2.6,53,36); pad(S_('c03'),X('c03'),F_,28); note(CELLO,S_('c03')+.2,2.4,53,48); note(CELLO,S_('c03')+1.2,1.8,57,54)
# d: three matches
drone(S_('d01'),X('d01'),[33,45],26,STR); note(CEL,at('d01',2)+.3,2,76,30); note(CEL,at('d01',2)+.75,2,72,28); note(CEL,at('d01',2)+1.2,2.4,69,28)
pad(S_('d04'),X('d04'),F_,24); tune(S_('d04')+.3,X('d04')-.1,80,PNO,42,0,1.2); note(CELLO,S_('d04')+.6,3.6,53,34)
L0=at('d05',1); [note(HARP,L0-1.15+.055*i,1.6,p,34+2*i) for i,p in enumerate((48,52,55,60,64,67,72,76,79,84,88,91))]; pad(S_('d05'),L0+.05,G_,26,TREM)
pad(L0,X('d05')+.05,[36,48,55,60,64,72],66); tune(L0,X('d05'),104,STR,86,12,1.2,14); tune(L0,X('d05'),104,HRN,66,-12,1.2,14); note(TIMP,L0+.02,2.2,36,92); note(TIMP,at('d05',2),2.2,36,86); hit(L0,49,72); [note(HARP,L0+.1+.14*i,1.2,(48,55,60,64,67,72,76,79)[i%8]+12*(i//8%2),50) for i in range(int((X('d05')-L0)/.14))]
# e, f
pad(S_('e01'),X('e01'),AM,38); tune(S_('e01'),X('e01'),104,HRN,54,-12,1.2); tune(S_('e01'),X('e01'),104,CELLO,50,-12,1.2); pad(at('e01',2),X('e01'),C_,40); tune(S_('e02')+.2,X('e02'),76,PNO,40,0,1.2); pad(S_('e02'),X('e02'),F_,26)
waltz(S_('f01')+.1,X('f01'),132,.75); tune(S_('f01')+.1,X('f01'),132,ACC,50); pad(S_('f01'),X('f01'),C_,26)
tune(S_('f02')+.2,X('f02')-.3,84,PNO,46,0,1.25); pad(S_('f02'),at('f02',3),F_,24); pad(at('f02',3)-.1,END-.2,C_,40); tune(at('f02',2),END-.4,84,STR,54,0,1.2,6); tune(at('f02',3),END-.4,84,ACC,40,0,1.1,12); chord(HARP,END-2.3,2.3,[48,60,64,67,72,79],52)
music=render(list(ev))
# ------------------------------------------------------------------ air: a sea for every hour, the wind, the birds
cp=lambda m:mask(lambda s:s['set'] in('cape','cliff') and s['mood'] in m,.28); air(sea_(.15),cp(('day','dawn')),.075); air(sea_(.35),cp(('dusk','night')),.085,-.1); air(sea_(1.1),mask(lambda s:s['set']=='brine',.28),.20); air(wind_(.9),mask(lambda s:s['set']=='brine',.28),.11,.2); air(wind_(1.),mask(lambda s:s['set']=='lantern' and s['mood']!='lamp',.28),.10); air(wind_(.6),mask(lambda s:s['set']=='lantern' and s['mood']=='lamp',.2),.035); air(wind_(.4),cp(('dusk','night')),.030,.3)
air(gullcry(1.3),cp(('day',)),.050,-.3); air(gullcry(2.2,8),cp(('dawn',)),.036,.3); air(wind_(.35),mask(lambda s:s['set']=='spire',.28),.020); air(lp(n2,420),mask(lambda s:s['set'] in('cottage','spire')),.012); air(murmur(10,3),mask(lambda s:s['set']=='cape' and s['mood'] in('day','dawn') and len(s['cast'])>5),.016,.15) if 'murmur' in globals() else None
# ------------------------------------------------------------------ what happens
for s in SHOTS: s['cast']={k:a for k,a in s['cast'].items() if not a.get('bg')}
people_noises(); D_=lambda s:s['t1']-s['t0']
for s in SHOTS:
    for k,a in s['cast'].items():
        if a.get('stair') and a['stair'].get('until',1.)>.1:
            c=a['stair']; n=int(abs(c['k1']-c['k0'])); u=c.get('until',1.); [ (step(s['t0']+(j+.5)/n*u*D_(s),.40,.2*(-1)**j),put(fx,modes(170,((1,1,.2),(2.3,.4,.1)),.16,.2),s['t0']+(j+.5)/n*u*D_(s),.12)) for j in range(n)]
        if a.get('trip') and a['trip']['q']>0: t=s['t0']+a['trip']['q']*D_(s); put(fx,bp(nz(.10),300,1800)*np.exp(-tt(.1)/.03),t,.8); put(fx,lp(nz(.3),260)*np.exp(-tt(.3)/.06),t+.36,2.4); put(fx,wood(150,.16),t+.38,.7); [glass(t+.42+.05*i,.05,0,rng.uniform(2400,3600)) for i in range(3)]
        if any(h[0]=='lantern' for h in a.get('hold',[])) and a.get('mv')=='run': [glass(t,.035,-.2,rng.uniform(2600,3400)) for t in np.arange(s['t0']+.1,s['t1'],.34)]
for k in(0,1): s=nth('b02',k); motor(s['t0']-.05,D_(s)+.08,.42,36+8*k,50+6*k); [ (put(fx,lp(nz(.12),240)*np.exp(-tt(.12)/.03),t,1.3),glass(t+.03,.04,0,rng.uniform(1500,2600))) for t in np.arange(s['t0']+.2,s['t1'],.47)]
s=nth('b02',2); motor(s['t0']-.02,.55,.36,44,16); put(fx,lp(nz(.4),200)*np.exp(-tt(.4)/.08),s['t0']+.55,2.2); put(fx,bp(nz(1.6),1800,7000)*np.exp(-tt(1.6)/.6),s['t0']+.6,.13)
b=nth('a01',1); tick(b['t0']+.38*D_(b),.8,900); put(fx,modes(110,((1,1,1.),(1.5,.5,.8)),1.6),b['t0']+.60*D_(b),.5); foghorn(nth('a04',2)['t0']-.25,2.4,.13); foghorn(nth('b01',0)['t0']+.7,1.7,.07)
for k in(0,1,2,3): whoosh(nth('a01',2)['t0']+.2+k*1.1,1.0,.30,120,900,.3*(-1)**k,.6)
for k in range(5): whoosh(S_('e01')+.1+k*1.25,1.1,.34,120,900,.3*(-1)**k,.6)
a3=nth('a03',0); strike(a3['t0']+.06,.6); flames(a3['t0']+.52*D_(a3),X('a03')-a3['t0']-.52*D_(a3),.20); flames(S_('a04'),nth('a04',2)['t0']-S_('a04'),.13)
for l,q0,q1 in(('d02',.22,.62),('d03',.18,.60)): s=nth(l,0); d=D_(s); strike(s['t0']+q0*d-.05); flames(s['t0']+q0*d+.1,(q1-q0)*d-.1,.10); puffout(s['t0']+q1*d-.03)
s=nth('d04',0); strike(s['t0']+.02,.8); flames(s['t0']+.15,X('d04')-s['t0'],.09); [hb(t,.10) for t in np.arange(S_('d04')+.2,L0-.3,.92)]
s=nth('d05',0); flames(s['t0'],.62*D_(s),.09); put(fx,lp(nz(.7),500)*np.sin(np.pi*tt(.7)/.7)**2,s['t0']+.55*D_(s),1.4); flames(s['t0']+.6*D_(s),X('d05')-s['t0'],.26); boom(L0-.02,.55); whoosh(L0-.35,.8,.45,200,5200,0,.45); put(fx,modes(392,((1,1,1.),(2.,.5,.8),(3.01,.3,.6),(4.2,.2,.4)),2.2),L0,.16); whoosh(at('d05',2)-.2,1.6,.35,120,2200,-.4,.35)
flames(S_('e02'),X('e02')-S_('e02'),.17); s=nth('f01',1); put(fx,bp(nz(.5),200,900)*np.hanning(int(.5*SR)),s['t0']+.1,.5); whoosh(at('f02',3)-.1,.5,.14,300,1800)
[paper(t,.25,.05) for t in np.arange(nth('d01',0)['t0']+.2,nth('d01',1)['t1'],.6)]
hall_=lambda ids,g:{i:(hall,g) for i in ids.split()}
cv=[(0,1.05),(S_('a04')-.1,.9),(S_('b01'),1.),(at('c02',1),.7),(S_('d01'),.6),(S_('d02')-.1,.32),(X('d03'),.25),(S_('d04'),.6),(L0-.8,.8),(L0,1.75),(X('d05')-.3,1.65),(S_('e01')+.4,1.),(S_('e02'),.75),(S_('f01'),.95),(S_('f02'),.75),(at('f02',3),1.25),(END,1.35)]
finish(music,.034,spec=hall_('c01 c02 c03 d02 d03',.07),curve=cv)
