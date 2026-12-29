"""Music and noises of 'speed'. Fast and light in G: plucked strings that run, brass for the train, one long breath before every start. 'Go' is silence, a crack, and wind.
At the end the same tune, slow, on the piano: the speed of a small sister."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); from soundkit import *
S_=lambda i:sh0[i]; X=lambda i:sh1[i]; at=lambda i,k:nth(i,k)['t0']; D_=lambda s:s['t1']-s['t0']; Z=lambda l,k,q:at(l,k)+q*D_(nth(l,k))
FLU,HRN,TIMP,GLK,GTR,TRP,TUBA=73,60,47,9,24,56,58
# the tune, four beats to a bar: (beat, note, length)
MEL=((0,67,.5),(.5,71,.5),(1,74,1),(2,79,1),(3,78,.5),(3.5,76,.5),(4,74,1.5),(5.5,71,.5),(6,72,1),(7,69,1),(8,67,.5),(8.5,71,.5),(9,74,1),(10,83,1),(11,81,.5),(11.5,79,.5),(12,78,1),(13,74,1),(14,79,2))
CH=((43,(59,62,67)),(36,(60,64,67)),(40,(59,64,67)),(38,(57,62,66)))
def tune(a,b,bpm,pr,v,acc=None,av=34,oct_=0,leg=1.05,start=0):
    bt=60/bpm; t=a-start*bt
    while t<b-.2:
        [note(pr,t+o*bt,min(d*bt*leg,b-t-o*bt+.1),p+12*oct_,v+(5 if o%4==0 else 0)) for o,p,d in MEL if a-.02<=t+o*bt<b-.14]
        if acc is not None:
            for c in range(4):
                r,ch=CH[c]; x=t+c*4*bt
                for k in range(8):
                    y=x+k*bt/2
                    if a-.02<=y<b-.1: note(acc,y,bt*.45,ch[k%3] if k%2 else ch[0]-12,av+(6 if k%4==0 else 0))
                    if k in(0,4) and a-.02<=y<b-.1: note(BASS,y,bt*1.6,r if k==0 else r+7 if r<40 else r-5,av+18)
        t+=16*bt
def groove(a,b,bpm,v=1.):
    bt=60/bpm; t=a
    while t<b-.05: [hit(t+o*bt,p,g*v) for p,o,g in((36,0,62),(42,.5,30),(38,1,46),(42,1.5,30),(36,2,58),(36,2.5,40),(38,3,48),(42,3.5,32)) if t+o*bt<b-.05]; t+=4*bt
def run_(a,b,bpm=160,v=1.,ps=(43,43,50,43,55,50,46,45)):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.05,bt)): note(PIZ,t,bt*.8,ps[i%8],(60 if i%2==0 else 44)*v); i%4==0 and hit(t,36,46*v)
def tip(a,b,bpm=112,v=1.,ps=(43,50,47,50,40,47,43,45),off=(59,62)):
    bt=60/bpm
    for i,t in enumerate(np.arange(a,b-.12,bt)): note(PIZ,t,bt*.5,ps[i%len(ps)],52*v); t+bt*.5<b-.1 and [note(PIZ,t+bt*.5,bt*.3,p,32*v) for p in off]
def drums(a,b,bpm=150,v0=40,v1=90):
    bt=60/bpm*.5
    for i,t in enumerate(np.arange(a,b-.04,bt)): f=(t-a)/(b-a); hit(t,(41,43,45)[i%3],(v0+(v1-v0)*f)*(1. if i%4==0 else .7)); i%4==0 and note(TIMP,t,.4,43,v0+(v1-v0)*f)
pad=lambda a,b,ps,v=26,pr=STR: drone(a,b,ps,v,pr)
stab=lambda t,ps,v=74,d=.35: (chord(BRASS,t,d,ps,v),hit(t,49,v*.8),hit(t,36,v))
gliss=lambda t,ps,v=40,d=.045,pr=HARP: [note(pr,t+d*i,1.6,p,v+i) for i,p in enumerate(ps)]
UP=(55,59,62,67,71,74,79,83); G__=[43,55,59,62,67]; C__=[36,52,55,60,67]; E__=[40,52,59,64,67]; D__=[38,54,57,62,66]; FEAR=[40,41,47]
go=at('b03',2)+.16      # the moment he is gone
# ---- a: the hook in full flight, then the present
drums(S_('a01'),at('a01',1),168,60,92); stab(at('a01',1)-.02,G__,66); run_(at('a01',1),at('a01',2),168,.8); tune(at('a01',2)-.02,X('a01')-.05,176,HRN,66,STR,44); tune(at('a01',2)-.02,X('a01')-.05,176,STR,54,oct_=1); groove(at('a01',2),X('a01')-.1,176,1.1); stab(X('a01')-.12,[43,55,62,67,71],80,.5)
tune(S_('a02')+.05,at('a02',2),104,CEL,50,HARP,28); pad(S_('a02'),at('a02',2),G__,20); [note(GLK,at('a02',k)+.10,1.,p,50) for k,p in((2,79),(3,83),(4,86))]; pad(at('a02',2),at('a02',4),C__,24); pad(at('a02',4),X('a02'),D__,34,TREM); gliss(at('a02',5)+.45,UP,48)
pad(S_('a03'),X('a03'),FEAR,24,TREM); [note(PNO,S_('a03')+t,2.4,p,46) for t,p in((.15,52),(1.0,51))]; note(TIMP,at('a03',1)+.55,1.2,40,64)
# ---- b: the race
tune(S_('b01'),at('b01',2),152,TRP,58,PIZ,42); groove(S_('b01'),at('b01',2),152,.8); drops_=[(66,.25),(65,.55),(64,.85)]; [note(BSN,at('b01',2)+t,.25,p-12,48) for p,t in drops_]
pad(S_('b02'),X('b02'),[43,50,55],26,TREM); note(GLK,S_('b02')+.24,1.,79,56); tip(at('b02',1),X('b02'),132,1.)
[note(TIMP,S_('b03')+t,.3,43,56+6*i) for i,t in enumerate((.10,.62))]; pad(S_('b03'),go-.12,[43,50,56,59],34,TREM); drums(at('b03',1),go-.12,170,34,88)
stab(at('b03',3)+.10,[43,55,59,62,67,71],84,.8); tune(at('b03',3)+.55,X('b03'),160,TRP,62,STR,42); groove(at('b03',3)+.55,X('b03'),160)
tip(S_('b04'),at('b04',1),84,.75); note(BSN,Z('b04',0,.35),.5,43,52); note(BSN,Z('b04',0,.72),.7,42,48); tune(at('b04',1),X('b04')-.25,138,CLAR,54,PIZ,40); chord(PIZ,X('b04')-.35,.3,[55,59,67],58)
# ---- c: bus and train
tune(S_('c01'),at('c01',1)-.02,96,TUBA,50,PIZ,34,oct_=-1); tune(at('c01',1),X('c01')+.05,176,FLU,60,GTR,46); groove(at('c01',1),X('c01')+.05,176,1.)
pad(S_('c02'),at('c02',1),C__,26); [note(HRN,at('c02',0)+t,.9,p,52) for t,p in((.35,55),(.95,62),(1.45,67))]; stab(at('c02',1),[36,48,55,60,64,67],80,1.1); drums(at('c02',1),at('c02',2),150,50,84); pad(at('c02',2),at('c02',3),D__,30,TREM); note(GLK,at('c02',2)+.2,1.,83,56); drums(at('c02',3),X('c02'),176,50,96)
a_,b_=S_('c03'),at('c03',2); tune(a_,b_,184,HRN,68,STR,50); tune(a_,b_,184,STR,60,oct_=1); groove(a_,b_,184,1.2); pad(a_,b_,G__,40); stab(a_,G__,80); tune(b_,X('c03'),132,ACC if 'ACC' in globals() else 21,52,PIZ,40); note(CEL,at('c03',3)+.35,1.4,86,48); note(CEL,at('c03',3)+.55,1.4,91,44)
drums(S_('c04'),at('c04',1),150,40,70); pad(S_('c04'),at('c04',1),C__,30); tune(at('c04',1),X('c04')-.1,100,CLAR,50,PIZ,36); chord(PIZ,X('c04')-.35,.3,[55,59,62,67],60)
# ---- d
pad(S_('d01'),X('d01')-.15,FEAR,30,TREM); [hb(t,.26) for t in np.arange(S_('d01')+.1,X('d01')-.3,.62)]; note(PNO,S_('d01')+.1,2.6,40,54); drums(at('d01',1),X('d01')-.12,176,30,100); note(TIMP,at('d01',1)+.65,.8,40,70)
a_,b_=S_('d02')+.02,at('d02',3)+.2; [stab(at('d02',k)+.02,c,84,.5) for k,c in((0,G__),(1,C__),(2,E__))]; tune(a_,b_,200,HRN,72,STR,54); tune(a_,b_,200,STR,64,oct_=1); groove(a_,b_,200,1.3); stab(b_+.02,[43,55,59,62,67,71,74],90,1.4); [note(GLK,X('d02')-.6+.12*i,.8,p,40) for i,p in enumerate((83,79,74))]
tune(S_('d03')+.1,at('d03',2),126,CLAR,50,PIZ,36); run_(at('d03',2),at('d03',4),176,1.); note(BSN,at('d03',4)+.7,.5,43,54); [note(CEL,at('d03',4)+1.15+.16*i,.8,p,48) for i,p in enumerate((74,79,83))]
tune(S_('d04')+.15,X('d04')-.2,76,PNO,48,None,leg=1.3); t0=S_('d04'); pad(t0,at('d04',1),G__,22); pad(at('d04',1),at('d04',2),C__,24); pad(at('d04',2),at('d04',3),E__,28); pad(at('d04',3),at('d04',4),D__,30); pad(at('d04',4),X('d04')+.2,G__,36); note(CELLO,at('d04',2)+.1,3.2,55,44); note(HRN,at('d04',4)+.1,2.4,74,40); gliss(at('d04',4),UP,34,.09); note(GLK,END-1.3,2.,91,34)
music=render(list(ev))
# ================================================================ noises
def cont(a,b,x,g,fade=.12): u=np.arange(len(x))/SR; d=len(x)/SR; put(fx,x*np.minimum(1,np.minimum(u/fade,(d-u)/fade)),a,g)
def pof(t,g=.35,p=0.): put(fx,lp(nz(.14),700)*np.exp(-tt(.14)/.03),t,g,p)
def zoom(t,d=.55,g=.7,p0=-.8,p1=.8):
    """he flies past: air, a falling tone, a thump"""
    u=tt(d); k=u/d; x=bp(nz(d),500,5200)*np.exp(-((k-.42)/.20)**2)+.7*lp(nz(d),420)*np.exp(-((k-.48)/.24)**2)*2.4; y=np.sin(2*np.pi*np.cumsum(900*(1.35-.75*k))/SR)*np.exp(-((k-.42)/.16)**2)*.18; put(fx,x+y,t,g,0.)
def crack(t,g=1.): put(fx,bp(nz(.05),900,9000)*np.exp(-tt(.05)/.010),t,1.5*g); boom(t+.01,.9*g,.9); whoosh(t,.5,.8*g,300,5200,0,.12)
def charge(a,b,g=.25):
    d=b-a; u=tt(d); f=180*(1+5.*(u/d)**2.2); put(fx,np.sin(2*np.pi*np.cumsum(f)/SR)*(u/d)**1.4*.5+bp(nz(d),2400,7000)*(u/d)**2*(.6+.4*np.sin(2*np.pi*31*u)),a,g)
def zap(a,b,n=14,g=.12): [put(fx,bp(nz(.03),2600,9800)*np.exp(-tt(.03)/.006),t,g*R.uniform(.4,1.),R.uniform(-.5,.5)) for t in np.sort(R.uniform(a,b,n))]
def dial(t,n=5,g=.4): [tick(t+.030*i,g*(.5+.12*i),2100+130*i) for i in range(n)]; put(fx,modes(1320,((1,1,.25),(2.,.5,.2)),.4),t+.03*n,.16)
def cheer(a,b,g=.3): d=b-a; u=tt(d); x=sum(bp(nz(d),f,f*1.5)[:len(u)]*(.55+.45*np.sin(2*np.pi*r*u+f)) for f,r in((420,3.1),(700,4.3),(1100,5.2),(1700,2.7))); cont(a,b,x,g*.5,.25); [put(fx,bp(nz(.03),900,4200)*np.exp(-tt(.03)/.008),t,g*R.uniform(.2,.5),R.uniform(-.7,.7)) for t in np.sort(R.uniform(a,b,int(d*26)))]
def trainrun(a,b,g=.5):
    d=b-a; cont(a,b,lp(nz(d),190,3)*3.2+bp(nz(d),400,1500)*.35,g*.5,.15)
    for t in np.arange(a,b-.05,.36): [put(fx,lp(nz(.07),420)*np.exp(-tt(.07)/.015)+.25*modes(1900,((1,1,.1),),.07),t+o,g*.9) for o in(0,.09)]
def horn(t,d=.9,g=.22): u=tt(d); put(fx,sum(np.sin(2*np.pi*f*u)+.45*np.sin(2*np.pi*2*f*u)+.25*np.sin(2*np.pi*3*f*u) for f in(311,370,466))*np.minimum(1,np.minimum(u*18,(d-u)*9)),t,g*.35)
def beep(t,g=.2): put(fx,(np.sin(2*np.pi*415*tt(.22))+.6*np.sin(2*np.pi*523*tt(.22)))*np.minimum(1,np.minimum(tt(.22)*60,(.22-tt(.22))*40)),t,g*.5)
def skid(t,d=.7,g=.35): u=tt(d); put(fx,bp(nz(d),1400,3600)*(.7+.3*np.sin(2*np.pi*58*u))*np.minimum(1,u*30)*(1-u/d)**.7+.25*np.sin(2*np.pi*np.cumsum(1500-500*u/d)/SR)*(1-u/d),t,g)
def crunch(t,g=.4): [put(fx,bp(nz(.05),700,4200)*np.exp(-tt(.05)/.012),t+o,g*a) for o,a in((0,1.),(.05,.7),(.11,.5))]
def quack(t,g=.2,f=420): u=tt(.22); ph=np.cumsum(f*(1-.25*u/.22))/SR; put(fx,bp(2*(ph%1)-1,600,2400)*np.sin(np.pi*u/.22)**.5,t,g)
R=rng; people_noises()
trainrun(S_('a01'),at('a01',1),.6); horn(S_('a01')+.05,.7,.25); zoom(S_('a01')+.62,.6,.9); dial(at('a01',1)+.32,6,.5); dial(at('a01',1)+.70,6,.5); zap(at('a01',2),at('a01',3),22,.14); cont(at('a01',2),at('a01',3),bp(nz(D_(nth('a01',2))),500,3000),.10); zoom(at('a01',3)+.10,1.1,.9); trainrun(at('a01',3),X('a01'),.3)
paper(S_('a02')+.25,.5,.3); dial(at('a02',2)+.12); dial(at('a02',3)+.12,6); dial(at('a02',4)+.12,8,.5); charge(at('a02',4)+.2,X('a02')-.3,.10); tick(at('a03',1)+.55,.6,900); charge(at('a03',1)+.2,X('a03'),.07)
cheer(S_('b01'),at('b01',2),.34); cheer(at('b01',2),S_('b02'),.10); dial(S_('b02')+.22,6,.6); hb(at('b02',1)+.2,.24); hb(at('b02',1)+.8,.24); cheer(S_('b03'),at('b03',1),.12); whoosh(S_('b03')+.34,.3,.3,500,2600); zap(at('b03',1),go,20,.16); charge(at('b03',1),go-.03,.22)
crack(go,1.); zoom(go+.02,.5,1.); skid(at('b03',3)-.02,.45,.3); whoosh(at('b03',3)+.05,.7,.35,300,1800); cheer(at('b03',3)+.5,X('b03')+.05,.30); pof(Z('b04',0,.5),.2); crunch(at('b04',1)+.05,.5); crunch(at('b04',1)+.42,.35); [pof(at('b04',2)+.3+.1*i,.16) for i in range(2)]
motor(S_('c01'),X('c01')-S_('c01'),.30); beep(S_('c01')+.35); zoom(at('c01',1)-.18,.45,.8); zap(at('c01',1),at('c01',3),16,.10); [beep(at('c01',3)+t,.2) for t in(.35,.65)]
trainrun(S_('c02')+.3,at('c02',2),.45); horn(at('c02',1)-.25,1.1,.32); trainrun(at('c02',1),at('c02',2),.5); dial(at('c02',2)+.16,8,.6); zap(at('c02',3),X('c02'),18,.16); charge(at('c02',3),X('c02'),.22); crack(X('c02')-.02,.7)
[zoom(at('c03',k)+.05+o,.6,.75) for k,o in((0,.1),(0,.65),(1,.05),(1,.55))]; trainrun(S_('c03'),X('c03'),.34); put(fx,modes(2100,((1,1,.2),(1.6,.5,.1)),.2),at('c03',2)+.9,.16); put(fx,modes(1900,((1,1,.2),(1.6,.5,.1)),.2),at('c03',3)+.25,.14)
trainrun(S_('c04'),at('c04',2),.40); horn(S_('c04')+.4,.6,.16); paper(at('c04',1)+.7,.5,.2); paper(at('c04',2)+.4,.6,.34); skid(at('c04',2)+.9,1.3,.10); puffout(at('c04',3)+.15,.6); paper(at('c04',3)+.2,.3,.25)
dial(at('d01',1)+.62,9,.7); charge(at('d01',1)+.6,X('d01')-.06,.30); zap(at('d01',2),X('d01'),22,.2); crack(X('d01')-.03,1.1)
[zoom(at('d02',k)-.04,.8,1.) for k in range(3)]; cont(S_('d02'),at('d02',1),hp(nz(D_(nth('d02',0))),1800),.12); cont(at('d02',1),at('d02',2),bp(nz(D_(nth('d02',1))),300,3800),.34); cont(at('d02',2),at('d02',3),hp(nz(D_(nth('d02',2))),2600),.10); [quack(at('d02',2)+.15+.16*i,.18,400+30*(i%3)) for i in range(4)]
skid(at('d02',3)-.05,.9,.5); boom(at('d02',3)+.22,.5); whoosh(at('d02',3)+.3,1.,.3,200,1400); puffout(S_('d03')+.3,.5); flames(at('d03',2),at('d03',4)-at('d03',2)+.2,.34); whoosh(at('d03',2),.5,.4,200,1600); quack(at('d03',4)+.75,.26,380); quack(at('d03',4)+1.05,.2,430)
dial(at('d04',1)+.52,5,.3); dial(at('d04',1)+1.05,5,.3); dial(at('d04',1)+1.76,3,.3); [step(t,.22,p) for i,t in enumerate(np.arange(at('d04',2)+.1,X('d04')-.8,.33)) for p in((-.2,.2)[i%2],)]; [pof(t,.10,.3) for t in np.arange(at('d04',2)+.2,X('d04')-.8,.29)]
# the air of places
fld=mask(lambda s:s['set'] in('sportday','rails') and s['mood']=='day',.0); eve=mask(lambda s:s['set']=='lane',.2); air(bp(nz(NN/SR+.01)[:NN],180,700)*lfo(.4,1.,4.1),fld,.010); air(bp(nz(NN/SR+.01)[:NN],2200,5200)*lfo(0,1.,1.7)**6,fld,.006); air(bp(nz(NN/SR+.01)[:NN],3600,5600)*lfo(0,1.,.31)**4,eve,.004)
finish(music,.038,curve=[(0,1.15),(S_('a02'),.9),(S_('a03'),.85),(S_('b01'),1.1),(S_('b02'),.9),(S_('b04'),.95),(S_('c01'),1.05),(S_('c03'),1.2),(S_('c04'),.95),(S_('d01'),1.05),(S_('d02'),1.25),(S_('d03'),.95),(S_('d04'),.9),(at('d04',4),1.1),(END-.8,1.1),(END,.9)])
