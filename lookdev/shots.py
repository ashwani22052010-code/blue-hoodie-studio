"""every kind of picture once: whole body, face, a cup, crossed arms, two people outside, sitting, a big hand, running"""
from cine import *
den,town,home=[sh(n) for n in('den','town','home')]
A=(1.2,-3.2); D=dict(clock=(9,5),alone=1)
CUP=lambda h='R': [('cup',h,'main',(0,0,0),1.)]
B('t1',('',den(K('ws','boy',az=22,h=.3,move='still'),dict(boy=P(A,0,'smile')),**D)))
B('t2',('',den(K('mcu','boy',az=-26,h=.1,move='still'),dict(boy=P(A,0,'happy')),**D)))
B('t3',('',den(K('mcu','boy',az=20,h=.0,move='still'),dict(boy=P(A,0,'smirk',hold=CUP(),p=dict(aR=(.75,-1.45,5.6),aL=(-1.25,-.35,4.1),_arms=1))),**D)))
B('t4',('',den(K('ms','boy',az=-18,h=.2,move='still'),dict(boy=P(A,0,'thinking',pose='thinking')),**D)))
B('t5',('',town(K('ws',('boy','mother'),az=12,h=.4,move='still',rel=0),dict(boy=P((0,0),.25,'laughing',loop='wave',p=dict(aR=(1.55,-.6,7.4),kR='open',_arms=1)),mother=P((4.9,.4),-.35,'warm',look='boy')),alone=1)))
B('t6',('',den(K('mws','boy',az=48,h=.6,move='still'),dict(boy=P((2.6,-3.2),0,'tired',pose='sitting')),**D)))
B('t7',('',den(KA((3.2,-7.4,7.0),(3.2,-7.4,7.0),(1.95,-4.7,5.75),None,58),dict(boy=P(A,0,'neutral',hold=CUP(),p=dict(aR=(.75,-1.45,5.6),aL=(-1.25,-.35,4.1),_arms=1))),**D)))
B('t8',('',town(K('ws','boy',az=-38,h=.2,move='follow'),dict(boy=go((-4,0),(6.,0),'run',f='determined')),alone=1)))
G_=[('umbrella','main',(0,0,0),(.75,-1.35,5.0)),('bat','main',(180,0,-14),(1.05,-1.25,5.0)),('rope','main',(0,0,0),(.75,-1.45,5.3)),('book','side',(0,0,75),(1.15,-.55,4.15)),('spoon','main',(0,0,0),(.7,-1.5,5.5)),('book','main',(0,0,0),(.95,-1.35,5.1)),('bottle','main',(0,0,0),(.75,-1.45,5.3)),('bat','main',(0,0,0),(1.2,-.75,4.0))]
for i_,(n_,g_,r_,w_) in enumerate(G_): B(f'g{i_+1}',('',den(K('ms','boy',az=24,h=.1,move='still',rel=0),dict(boy=P(A,0,'smile',hold=[(n_,'R',g_,r_,1.)],p=dict(aR=w_,aL=(-1.25,-.35,4.1),_arms=1))),**D)))
for i_,g_ in enumerate([('mother','father','sister'),('grandpa','grandma','chef'),('best','nerd','cool'),('close','sporty','rocker')]): B(f'c{i_+1}',('',town(K('ws',g_,az=0,h=.3,move='still',rel=0),{n:P(((j-1)*3.1,0),0,'happy') for j,n in enumerate(g_)},alone=1)))
for i_,(p0_,p1_) in enumerate((((3.6,-7.2,1.9),(1.2,-3.7,.7)),((-2.6,-6.6,1.5),(1.2,-3.6,.6)))): B(f's{i_+1}',('',den(KA(p0_,p0_,p1_,None,46),dict(boy=P(A,.2,'neutral')),**D)))      # the shoes
for i_,r_ in enumerate((.0,1.57,3.14)): B(f'r{i_+1}',('',town(K('ws','boy',az=0,h=.2,move='still',rel=0),dict(boy=P((0,0),r_,'smile')),alone=1)))
B('r4',('',town(K('ws','boy',az=60,h=.1,move='follow',rel=0),dict(boy=go((-6,0),(6.,0),'run',f='determined')),alone=1)))
B('r5',('',town(K('ws','boy',az=50,h=.1,move='follow',rel=0),dict(boy=go((-3,0),(3.,0),'walk',f='happy')),alone=1)))
B('r6',('',den(K('ws','boy',az=-40,h=.3,move='still',rel=0),dict(boy=P((2.6,-3.2),0,'neutral',pose='sitting')),**D)))
B('r7',('',town(K('mws','boy',az=10,h=.1,move='still',rel=0),dict(boy=P((0,0),.1,'laughing',p=dict(aL=(-2.1,-.5,7.6),aR=(2.1,-.5,7.6),kL='open',kR='open',_arms=1))),alone=1)))
B('r8',('',town(K('mws','boy',az=10,h=.1,move='still',rel=0),dict(boy=P((0,0),.1,'thinking',p=dict(aL=(-.55,-1.0,4.4),aR=(.35,-1.35,5.9),kL='flat',kR='point',_arms=1))),alone=1)))
NC=lambda l=62: KA((1.77,-10.2,6.7),(1.77,-10.2,6.7),(1.77,-4.7,6.45),None,l)
for i_,(k_,r_,d_) in enumerate((('open',0.,(0,-.12,1)),('relax',math.pi,(.15,-.12,1)),('fist',math.pi,(0,-.12,1)),('point',math.pi*.5,(-1,-.1,.12)))): B(f'r{9+i_}',('',den(NC(),dict(boy=P((0,-3.4),0,'smile',p=dict(aR=(1.5,-1.2,6.3),dR=d_,kR=k_,rR=r_,aL=(-1.2,-.3,3.6),_arms=1))),**D)))      # hands from close
for i_,g_ in enumerate([('walter','trader','toyman'),('dada','lampboy','rosie'),('astro','picker','uncle0'),('aunty0','stu0','stu1')]): B(f'x{i_+1}',('',town(K('ws',g_,az=0,h=.3,move='still',rel=0),{n:P(((j-1)*3.1,0),0,'happy') for j,n in enumerate(g_)},alone=1)))      # the people of the films
AR=lambda **k: dict(k,_arms=1)
Z=lambda c,d,**k: B(None,('',c),d=d)      # z: a small film of the rig in motion
Z(town(K('ws','boy',az=38,h=-1.2,move='follow',lens=24),dict(boy=go((-9,.5),(5.,.5),'run',f='determined')),alone=1),1.7)
Z(town(KA((-5.2,-5.4,1.1),(3.2,-5.4,1.1),(-4.6,.5,1.0),(3.8,.5,1.0),34),dict(boy=go((-5.4,.5),(4.6,.5),'run',f='determined')),alone=1),1.1)
RP=lambda y,z,**k: dict(aR=(.78,y+.35,z),aL=(.40,y-.25,z+.08),**k); RO=dict(hold=[('rope','LR',('pulll','pullr'),(0,-8,-120),1.15)])
Z(den(KA((-.8,-11.6,3.4),(-.2,-10.6,3.5),(1.0,-3.0,3.7),(1.2,-3.0,3.6),19),dict(boy=P((2.6,-3.0),.82,'determined',p=AR(cp=.22,pp=.10,fL=(-.45,-1.15,0),fR=(.45,.85,0),**RP(-1.35,4.7)),beat=[(.14,dict(f='determined',pp=-.42,cp=-.10,py=.55,pz=-.42,hp=.22,**RP(-1.05,4.75))),(.50,dict(pp=-.22,cp=.08,py=.20,pz=-.20,hp=.05,**RP(-1.25,4.7))),(.68,dict(pp=-.55,cp=-.12,py=.75,pz=-.55,hp=.30,f='angry',**RP(-.95,4.85)))],**RO)),**D),1.5)
Z(den(KA((2.9,-8.8,5.0),(2.7,-8.2,4.9),(2.7,-4.1,4.35),None,44),dict(boy=P(A,1.10,'determined',p=AR(**RP(-1.05,4.7)),beat=[(.35,dict(**RP(-.80,4.85)))],**RO)),**D),1.3)
Z(town(K('mws','boy',az=-12,h=.0,move='push',lens=28),dict(boy=P((0,0),.1,'smile',p=AR(aR=(1.2,-.3,3.8),aL=(-1.2,-.3,3.8)),beat=[(.10,dict(f='laughing',aR=(1.9,-.6,7.5),kR='open',cl=-.08,hl=.08)),(.36,dict(aR=(2.25,-.6,7.1))),(.50,dict(aR=(1.75,-.6,7.6))),(.64,dict(aR=(2.25,-.6,7.1))),(.78,dict(aR=(1.8,-.6,7.5)))])),alone=1),1.7)
Z(home(KA((.6,-13.6,5.6),(1.2,-12.8,5.4),(1.0,-1.4,4.4),None,17),dict(grandma=P((-6.9,-1.2),.30,'gentle',look='sister',beat=[(.40,dict(f='laughing',aR=(.45,-1.15,5.6),kR='flat',cp=.12,hp=.10))]),mother=P((-2.2,-.8),.12,'happy',look='sister',beat=[(.22,dict(aL=(-1.25,.02,4.35),dL=(.75,-.2,-.6),kL='fist',cl=.07,pl=-.06)),(.62,dict(f='laughing',hp=-.10,cp=-.08))]),sister=P((1.2,-2.0),-.05,'happy',beat=[(.08,dict(f='laughing',pz=-.45,aR=(1.0,.3,4.0),aL=(-1.0,.3,4.0),cp=.25)),(.20,dict(f='laughing',aR=(1.25,-.4,7.3),aL=(-1.25,-.4,7.3),kL='open',kR='open',pz=.10,cp=-.10,z=1.1)),(.36,dict(z=0.,pz=-.35,cp=.10)),(.46,dict(pz=0.,cp=0.))]),father=P((5.1,-.8),-.22,'happy',look='sister',beat=[(.30,dict(f='laughing',aR=(1.3,.02,4.35),dR=(-.75,-.2,-.6),kR='fist',cp=-.12,hp=-.08))]),grandpa=P((9.4,-1.4),-.42,'chuckling',look='sister',beat=[(.50,dict(f='laughing',cp=.16,aL=(-.45,-1.15,5.5),kL='flat'))])),alone=1),2.0)
Z(town(KA((1.6,-13.2,5.0),(1.5,-11.0,5.2),(1.5,0,6.2),(1.5,0,6.6),24),dict(boy=P((0,0),.0,'neutral',p=AR(aL=(-1.15,.1,4.1),kL='fist',dL=(.7,-.2,-.6),aR=(1.2,-.3,3.8)),beat=[(.22,dict(f='smirk',aR=(2.3,-1.0,6.2),kR='point',dR=(1,-.32,.10),cp=.04,ct=-.14,hl=.07))])),alone=1),1.4)
Z(den(K('mws','boy',az=-34,h=.4,move='push',rel=0,lens=30),dict(boy=P((2.6,-3.2),0,'tired',pose='sitting',beat=[(.35,dict(f='surprised',cp=-.05,hp=-.22,aL=(-.9,-1.5,4.2),aR=(.9,-1.5,4.2),kL='open',kR='open'))])),**D),1.4)
for i_,(k_,k2_) in enumerate((('open','relax'),('fist','point'),('thumb','ok'),('peace','flat'))): B(f'h{i_+1}',('',den(K('mcu','boy',az=0,h=.0,move='still',lens=36,rel=0),dict(boy=P((0,-3.4),0,'smile',p=dict(aR=(1.35,-1.25,5.9),kR=k_,aL=(-1.35,-1.25,5.9),kL=k2_,_arms=1))),**D)))      # the ball hand
for i_,(h_,p_) in enumerate((([('phone1','R','main',(0,0,0),.62)],dict(aR=(.42,-1.45,5.45),aL=(-1.25,-.35,4.1))),([('jar','LR',('main','other'),(0,0,0),.72)],dict(aR=(.45,-1.5,5.0),aL=(-.45,-1.5,5.0))),([('pen','R','main',(0,0,0),1.)],dict(aR=(.75,-1.45,5.3),aL=(-1.25,-.35,4.1))),([('cup','L','handle',(0,0,0),1.)],dict(aL=(-.75,-1.45,5.3),aR=(1.25,-.35,4.1))))): B(f'k{i_+1}',('',den(K('ms','boy',az=-18 if i_==0 else 16,h=.1,move='still',rel=0),dict(boy=P(A,0,'smile',hold=h_,p=dict(p_,_arms=1))),**D)))      # holding with the ball hand
WP=dict(aL=(.25,-1.30,5.35),dL=(1,-.12,.10),rL=-1.75,eL=(-1,-.1,-.5),kL='relax',aR=(1.25,-.35,4.1),_arms=1)
B('v1',('',den(K('ms','boy',az=10,h=.1,move='still',rel=0),dict(boy=P(A,0,'surprised',on=['watch'],p=WP)),**D)))
B('v2',('',den(KA((1.3,-9.3,5.9),(1.3,-9.3,5.9),(1.45,-4.9,5.15),None,66),dict(boy=P(A,0,'surprised',on=['watch'],p=WP)),**D)))
PT=dict(aR=(.75,-1.35,3.0),dR=(.15,-1,.02),rR=0,kR='point',aL=(-.95,-.75,2.5),kL='flat',dL=(.1,-1,-.3),pz=-1.25,cp=.30,hp=.05,fL=(-.55,-.35,0),fR=(.55,.25,0),_arms=1)
FG=dict(th='finger',hand='R',grip='front',world=1,of=('boy','R',0,.60),keys=[(0,(.96,-3.54,3.58),(0,0,0))],on=(0,1))      # her hand follows his real finger
SB=lambda: dict(boy=P((-1.3,-3.4),1.0,'warm',look='sister',p=PT),sister=P((1.95,-3.55),-1.50,'happy',look='boy',take=[dict(FG)],p=dict(aL=(-1.1,-.3,3.8),_arms=1)))
B('v3',('',den(K('mws',('boy','sister'),az=0,h=.0,move='still',rel=0,lens=34,k=.8),SB(),**D)))
B('v4',('',den(KA((.6,-9.2,3.2),(.6,-9.2,3.2),(.88,-3.8,2.62),None,70),SB(),nearhand=.2,**D)))
# y: a small film of the hand: a rope is taken, the watch, late, phone, cup, a small hand round a finger
W0=dict(aL=(-1.2,-.3,3.8),aR=(1.2,-.3,3.8),kL='relax',kR='relax')
Z(town(K('ms','boy',az=-10,h=.0,move='push',lens=32),dict(boy=P((0,0),.05,'neutral',on=['watch'],p=AR(**W0),beat=[(.16,dict(aL=(.25,-1.30,5.35),dL=(1,-.12,.10),rL=-1.75,eL=(-1,-.1,-.5),hp=.22,ht=-.10,cp=.06)),(.52,dict(f='shocked',hp=-.10,cp=-.10,hz=.06))])),alone=1,clock=(8,52)),1.6)
Z(town(KA((.5,-7.0,6.4),(.4,-6.3,6.1),(.30,-1.7,5.15),None,60),dict(boy=P((0,0),.0,'shocked',on=['watch'],p=AR(aL=(.25,-1.30,5.35),dL=(1,-.12,.10),rL=-1.95,eL=(-1,-.1,-.5),kL='relax2',aR=(1.2,-.3,3.8)),beat=[(.22,dict(rL=-1.70,kL='loose'))])),alone=1,clock=(8,52)),1.2)
Z(town(K('ws','boy',az=42,h=-1.4,move='follow',lens=22),dict(boy=go((-9,.5),(6.,.5),'run',f='shocked',walk='run')),alone=1),1.1)
Z(den(K('ms','mother',az=14,h=.1,move='push',lens=34),dict(mother=P(A,.1,'smile',hold=[('phone1','L','main',(0,0,0),.62)],p=AR(aL=(-.45,-1.35,5.25),aR=(.35,-1.55,4.7),kR='point',dR=(-.55,-.35,.75),hp=.20),beat=[(.18,dict(aR=(.10,-1.62,5.02))),(.32,dict(aR=(.30,-1.55,4.75))),(.46,dict(f='laughing',aR=(.10,-1.62,5.10))),(.64,dict(aR=(.75,-1.3,5.3),kR='open',dR=(.4,-.4,.8),hp=.02,cp=-.06))])),**D),1.8)
Z(den(K('ms','boy',az=-12,h=.1,move='push',lens=34),dict(boy=P(A,0,'determined',hold=[('jar','LR',('main','other'),(0,0,0),.72)],p=AR(aR=(.45,-1.5,4.8),aL=(-.45,-1.5,4.8),cp=.10),beat=[(.20,dict(aR=(.45,-1.35,5.2),aL=(-.45,-1.35,5.2),cp=-.08,ct=.16)),(.50,dict(f='happy',aR=(.45,-1.7,5.7),aL=(-.45,-1.7,5.7),ct=0.,cp=-.12,hp=-.10))])),**D),1.4)
def ROPED(keys,hands,yaw=0,**k):
    """a rope that hangs by itself and the hands that take it: (hand, how much higher on the rope); yaw: where the person looks, degrees"""
    U=(0,-90,yaw); return [dict(th='rope',hand='',world=1,own=0,s=1.45,keys=[(q,p,U) for q,p in keys])]+[dict(dict(th='finger',hand=h,grip=dict(R='right',L='left')[h],world=1,own=0,s=1.23,keys=[(q,(p[0],p[1],p[2]+dz),U) for q,p in keys]),**k) for h,dz in hands]
Z(den(KA((2.6,-9.6,5.5),(2.3,-8.7,5.3),(1.62,-5.0,4.75),None,56),dict(boy=P(A,0,'determined',take=ROPED([(0,(1.62,-5.1,4.7))],[('R',0.)],on=(.30,1.),ct=.30),p=AR(aR=(1.15,-.9,4.2),aL=(-1.2,-.3,3.8),kR='open'))),**D),1.5)
Z(den(K('mws','boy',az=-22,h=-.3,move='push',rel=0,lens=26,amt=.25,off=-.08),dict(boy=P((.6,-3.0),.55,'determined',take=ROPED([(0,(1.66,-4.72,5.8)),(.28,(1.66,-4.72,5.8)),(.44,(1.66,-4.72,4.8)),(1,(1.66,-4.72,4.7))],[('R',-.34),('L',.36)],yaw=31,on=(0,1.)),p=AR(aR=(.5,-1.2,6.),aL=(-.3,-1.2,6.)),beat=[(.26,dict(f='angry',pz=-.60,cp=.02)),(.62,dict(f='happy',pz=-.25,cp=-.04))])),**D),1.5)
F2=lambda **k: dict(boy=P((-1.3,-3.4),1.0,'warm',look='sister',p=PT),sister=P((1.95,-3.55),-1.50,'happy',look='boy',take=[dict(FG,**k)],p=dict(aL=(-1.1,-.3,3.8),aR=(.9,-.9,3.6),_arms=1),beat=[(.55,dict(f='laughing',cp=-.10,hp=-.08))]))
Z(den(K('mws',('boy','sister'),az=0,h=.0,move='push',rel=0,lens=34,k=.8),F2(on=(.16,1.)),**D),1.7)
Z(den(KA((.4,-9.6,3.3),(.65,-8.7,3.1),(.88,-3.8,2.62),None,66),F2(on=(.12,1.)),nearhand=.2,**D),1.7)
Z(town(K('mws','boy',az=-8,h=.0,move='push',lens=28),dict(boy=P((0,0),.05,'smile',p=AR(**W0),beat=[(.10,dict(f='laughing',aR=(1.75,-.7,7.4),kR='open',aL=(-1.75,-.7,7.4),kL='open',cp=-.10,pz=-.10)),(.42,dict(aR=(2.1,-.7,7.0),aL=(-2.1,-.7,7.0))),(.62,dict(aR=(1.75,-.7,7.5),aL=(-1.75,-.7,7.5)))])),alone=1),1.4)
# u: shoulder and wrist in motion, for the owner
Z(den(K('mws','boy',az=0,h=.0,move='push',rel=0,lens=28,k=1.22,dz=.75),dict(boy=P((0,-3.2),0,'smile',p=AR(aL=(-1.2,-.3,3.8),aR=(1.2,-.3,3.8)),beat=[(.06,dict(f='happy',aL=(-2.6,-.3,5.6),aR=(2.6,-.3,5.6),kL='open',kR='open',dur=.32)),(.24,dict(f='laughing',aL=(-1.5,-.3,8.2),aR=(1.5,-.3,8.2),dur=.32)),(.44,dict(aL=(-.95,-2.0,5.7),aR=(.95,-2.0,5.7),cp=.10,dur=.32)),(.62,dict(aL=(-1.15,.02,4.35),aR=(1.15,.02,4.35),dL=(.75,-.2,-.6),dR=(-.75,-.2,-.6),kL='fist',kR='fist',cp=-.10,f='proud',dur=.30))])),**D),2.4)
Z(den(K('mcu','boy',az=-14,h=.0,move='push',rel=0,lens=36,k=1.1,dz=-.55),dict(boy=P((0,-3.2),.1,'smile',p=AR(aL=(-1.2,-.3,3.8),aR=(1.10,-1.30,5.5),dR=(.1,-.3,1),kR='open')),**{}) if 0 else dict(boy=P((0,-3.2),.1,'smile',p=AR(aL=(-1.2,-.3,3.8),aR=(1.10,-1.30,5.5),dR=(.1,-.3,1),kR='open'),beat=[(.10,dict(dR=(.95,-.3,.45),dur=.26)),(.26,dict(dR=(-.70,-.3,.75),dur=.26)),(.42,dict(dR=(.95,-.3,.45),dur=.26)),(.58,dict(dR=(.1,-.3,1),rR=1.5,dur=.28)),(.74,dict(rR=3.05,kR='fist',f='smirk',dur=.28))])),**D),2.4)
# j: the joints. j1 both arms once round, j2 the wrist bends and turns, j3 one arm across, forward, back
AR0=dict(p=AR(aL=(-1.2,-.3,3.8),aR=(1.2,-.3,3.8)))
B('j1',('',den(K('mws','boy',az=0,h=.0,move='still',rel=0,lens=30),dict(boy=P((0,-3.2),0,'smile',p=AR(aL=(-1.2,-.3,3.8),aR=(1.2,-.3,3.8)),beat=[(.10,dict(aL=(-2.6,-.3,5.4),aR=(2.6,-.3,5.4),kL='open',kR='open',dur=.5)),(.28,dict(aL=(-1.9,-.3,7.6),aR=(1.9,-.3,7.6),dur=.5)),(.46,dict(aL=(-.5,-.5,8.4),aR=(.5,-.5,8.4),dur=.5)),(.64,dict(aL=(-.7,-1.9,5.8),aR=(.7,-1.9,5.8),dur=.5)),(.82,dict(aL=(-1.2,-.3,3.8),aR=(1.2,-.3,3.8),kL='relax',kR='relax',dur=.5))])),**D)))
B('j2',('',den(K('ms','boy',az=0,h=.0,move='still',rel=0,lens=36),dict(boy=P((0,-3.2),0,'smile',p=AR(aL=(-1.2,-.3,3.8),aR=(1.05,-1.35,5.2),dR=(.1,-.3,1),kR='open')),beat=[]) if 0 else dict(boy=P((0,-3.2),0,'smile',p=AR(aL=(-1.2,-.3,3.8),aR=(1.05,-1.35,5.2),dR=(.1,-.3,1),kR='open'),beat=[(.12,dict(dR=(.9,-.3,.5),dur=.4)),(.27,dict(dR=(-.7,-.3,.8),dur=.4)),(.42,dict(dR=(.1,-1,.1),dur=.4)),(.57,dict(dR=(.1,-.3,1),rR=1.57,dur=.4)),(.72,dict(rR=3.1,dur=.4)),(.87,dict(rR=0.,dur=.4))])),**D)))
B('j3',('',den(K('mws','boy',az=30,h=.0,move='still',rel=0,lens=30),dict(boy=P((0,-3.2),0,'smile',p=AR(aL=(-1.2,-.3,3.8),aR=(1.2,-.3,3.8)),beat=[(.12,dict(aR=(-.7,-1.2,5.6),kR='flat',dur=.4)),(.32,dict(aR=(.6,-2.3,5.6),kR='open',dur=.4)),(.52,dict(aR=(2.3,-.6,6.0),kR='point',dur=.4)),(.72,dict(aR=(1.0,.9,4.6),kR='fist',dur=.4))])),**D)))
# q: the same joints and grips on everybody. q1-q6 the arms go round, q7-q12 everybody holds something, q13-q18 a hand from near
QG=[('mother','father','sister'),('grandma','grandpa','chef'),('best','nerd','cool'),('close','sporty','rocker'),('stu0','aunty0','uncle0'),('walter','rosie','toyman')]
for i_,g_ in enumerate(QG):
    B(f'q{i_+1}',('',town(K('ws',g_,az=0,h=.3,move='still',rel=0),{n:P(((j-1)*5.2,0),0,'happy',p=AR(aL=(-1.2,-.3,3.8),aR=(1.2,-.3,3.8)),beat=[(.12,dict(aL=(-2.6,-.3,5.4),aR=(2.6,-.3,5.4),kL='open',kR='open',dur=.4)),(.34,dict(aL=(-1.5,-.3,8.0),aR=(1.5,-.3,8.0),dur=.4)),(.56,dict(aL=(-.9,-1.9,5.7),aR=(-.5,-1.2,5.5),dur=.4)),(.78,dict(aL=(-1.15,.02,4.35),aR=(1.05,-1.35,5.2),dR=(.9,-.3,.5),kL='fist',dur=.4))]) for j,n in enumerate(g_)},alone=1)))
    B(f'q{i_+7}',('',town(K('ws',g_,az=0,h=.3,move='still',rel=0),{n:P(((j-1)*4.2,0),.25,'smile',hold=[(('umbrella','cup','spoon')[(i_+j)%3],'R','main',(0,0,0),1.)],p=AR(aR=(.75,-1.35,5.1),aL=(-1.25,-.35,4.1))) for j,n in enumerate(g_)},alone=1)))
for i_,n_ in enumerate(('mother','grandpa','sister','chef','rosie','uncle0')): B(f'q{i_+13}',('',den(K('ms',n_,az=20,h=.0,move='still',rel=0),{n_:P(A,0,'smile',hold=[('jar','LR',('main','other'),(0,0,0),.72)] if i_%2 else [('cup','R','main',(0,0,0),1.)],p=AR(aR=(.75,-1.45,5.2),aL=(-1.25,-.35,4.1)))},**D)))
finish_film() if 0 else None
START=0; END=T[0]; KEY=set(); HITS=[]

# ---- y: what the owner found on 2026-12-29: trousers without anything between the legs, women in trousers, a young father
FL=dict(aL=(-1.7,-.6,6.6),aR=(1.7,-.6,6.6),kL='open',kR='open',fL=(-.5,-.7,.7),fR=(.5,.5,.4),pz=.3,_arms=1)
YW=[('boy',0.,'run'),('boy',math.pi,'run'),('uncle0',.4,'run'),('aunty0',.3,'walk'),('stu1',2.6,'run'),('father',-.3,'walk')]
for i_,(k_,r_,m_) in enumerate(YW): B(f'y{i_+1}',('',town(K('ws',k_,az=0,h=-.4,move='still',rel=0),{k_:P((0,0),r_,'determined',mv=m_,v=(0.001,0))},alone=1)))
B('y7',('',town(K('ws',('mother','father','grandpa'),az=0,h=.2,move='still',rel=0),{n:P(((j-1)*3.3,0),0,'happy') for j,n in enumerate(('mother','father','grandpa'))},alone=1)))
B('y8',('',town(K('ws',('aunty0','stu1','picker'),az=0,h=.0,move='still',rel=0),{n:P(((j-1)*3.1,0),0,'happy') for j,n in enumerate(('aunty0','stu1','picker'))},alone=1)))
B('y9',('',town(K('ws','boy',az=10,h=-1.6,move='still',rel=0),dict(boy=P((0,0),0,'shocked',z=2.2,p=FL)),alone=1)))
B('y10',('',town(K('ws','father',az=150,h=-1.6,move='still',rel=0),dict(father=P((0,0),0,'shocked',z=2.2,p=FL)),alone=1)))
B('y11',('',den(K('mws','boy',az=30,h=.4,move='still'),dict(boy=P((2.6,-3.2),0,'happy',pose='sitting')),**D)))
B('y12',('',den(K('mcu','father',az=-16,h=.1,move='still'),dict(father=P(A,0,'happy')),**D)))

from hearkit import *      # puppies in both arms
B('y13',('',den(K('ms','boy',az=8,h=.0,move='still',lens=36),dict(boy=P(A,0,'warm',p=CARRY,look=(1.2,-5,3))),livefx=[pups_()],**D)))
B('y14',('',town(K('ws','boy',az=40,h=.0,move='follow',rel=0),dict(boy=dict(go((-5,0),(5.,0),'run',f='panicked'),p=CARRY)),livefx=[pups_()],alone=1)))
B('y15',('',den(K('ms','boy',az=-60,h=.2,move='still',lens=36),dict(boy=P(A,0,'happy',p=CARRY)),livefx=[pups_(n=2,only=(1,3))],**D)))

WAT=dict(z=.0,amp=.12,deep='#3A5870',top='#5F86A4',sky='#A9BCD0',foam=.6)
B('y16',('',town(K('ws','boy',az=150,h=-.4,move='still',rel=0),dict(boy=P((0,0),0,'fear.6 brave.5',z=-1.3,mv='run',v=(0.001,0))),sea=WAT,alone=1)))
FM=['brave_smile','through_tears','holding_back','nervous_laugh','caught','disgusted','straining','ouch','cocky']
for i_,f_ in enumerate(FM): B(f'y{17+i_}',('',den(K('mcu','boy' if i_%3 else 'father',az=(-24,18,-10)[i_%3],h=.05,move='still'),{'boy' if i_%3 else 'father':P(A,0,f_)},**D)))
# ---- w: hands, elbows and shoulders from close by (owner, 2026-12-29: straight clean fingers, no swelling at the joints, a grip that really closes)
HP=lambda a,b,da=(0,-.12,1),db=(0,-.12,1),**k: dict(aL=(-1.15,-1.35,5.75),aR=(1.15,-1.35,5.75),dL=da,dR=db,kL=a,kR=b,_arms=1,**k)
HC=lambda: KA((0,-10.6,6.0),(0,-10.6,6.0),(0,-4.7,5.9),None,58)
WH=[('open','fist'),('point','peace'),('flat','relax'),('thumb','ok'),('grip','pinch'),('loose','cup')]
for i_,(a_,b_) in enumerate(WH): B(f'w{i_+1}',('',den(HC(),dict(boy=P((0,-3.4),0,'smile',p=HP(a_,b_))),**D)))
for i_,(a_,b_) in enumerate((('open','fist'),('relax','grip'))): B(f'w{i_+7}',('',den(HC(),dict(boy=P((0,-3.4),math.pi,'smile',p=HP(a_,b_,(.1,-.3,1),(-.1,-.3,1)))),nearhand=9,**D)))      # the far drawing, from behind
WT=[('cup','main',(0,0,0),1.25),('bat','main',(180,0,-14),1.),('rope','main',(0,0,0),1.),('phone1','main',(0,0,0),1.),('bottle','main',(0,0,0),1.),('umbrella','main',(0,0,0),1.),('spoon','main',(0,0,0),1.),('tennisball','main',(0,0,0),1.)]
for i_ in range(4): B(f'w{i_+9}',('',den(HC(),dict(boy=P((0,-3.4),0,'smile',hold=[(WT[2*i_][0],'L',*WT[2*i_][1:]),(WT[2*i_+1][0],'R',*WT[2*i_+1][1:])],p=dict(aL=(-.95,-1.45,5.6),aR=(.95,-1.45,5.6),_arms=1))),**D)))
AW=[dict(aL=(-.95,-1.55,5.2),aR=(1.0,-.9,7.3)),dict(aL=(-1.45,-.25,4.35),aR=(.35,-1.4,5.0)),dict(aL=(-1.9,-.6,6.4),aR=(1.9,-.6,6.4)),dict(aL=(-.4,-1.5,6.0),aR=(1.6,.6,4.6))]
for i_,a_ in enumerate(AW): B(f'w{i_+13}',('',den(K('ms',('boy','father')[i_%2],az=(-28,24,0,30)[i_],h=.1,move='still',rel=0),{('boy','father')[i_%2]:P((0,-3.4),0,'smile',p=dict(a_,_arms=1))},**D)))
# a: the hero at 1, 5, 10 and now; their faces; the women's trousers, standing and in the air; Father; the walk
LN=lambda ns,g=2.7,f='happy',**k: {n:P(((j-(len(ns)-1)/2)*g,0),0,f,**k) for j,n in enumerate(ns)}
AG=('babe','tot','lad','boy')
B('a1',('',town(KA((0,-19,4.2),(0,-19,4.2),(0,0,4.3),None,33),LN(AG,3.6),alone=1)))
for i_,(n_,f_) in enumerate((('babe','smile'),('tot','happy'),('lad','smirk'))): B(f'a{i_+2}',('',town(K('mcu',n_,az=-16,h=.1,move='still',rel=0),{n_:P((0,0),0,f_,on=['paci'] if n_=='babe' else [])},alone=1)))
B('a5',('',town(K('ws',('mother','grandma','aunty0'),az=0,h=.2,move='still',rel=0),LN(('mother','grandma','aunty0'),3.2),alone=1)))
FL=lambda **k: dict(p=dict(dict(pp=-.35,fL=(-.55,-.9,1.4),fR=(.55,.7,.9),aL=(-2.1,-.5,6.6),aR=(2.1,-.5,6.6),kL='open',kR='open',_arms=1),**k))
B('a6',('',town(K('ws',('mother','grandma','aunty0'),az=24,h=.2,move='still',rel=0),{k:{**v,'z':2.2} for k,v in LN(('mother','grandma','aunty0'),3.6,'surprised',**FL()).items()},alone=1)))
B('a7',('',town(K('mcu','father',az=18,h=.1,move='still',rel=0),dict(father=P((0,0),0,'warm')),alone=1)))
B('a8',('',town(KA((0,-19,4.2),(0,-19,4.2),(0,0,4.3),None,33),LN(('father','mother','grandma','tot'),3.0,'warm'),alone=1)))
B('a9',('',town(K('ws','boy',az=62,h=.1,move='follow',rel=0),dict(boy=go((-3,0),(3.,0),'walk',f='happy')),alone=1)))
B('a10',('',town(K('ws','mother',az=62,h=.1,move='follow',rel=0),dict(mother=go((-3,0),(3.,0),'walk',f='happy')),alone=1)))
B('a11',('',town(K('ws','tot',az=50,h=.1,move='follow',rel=0),dict(tot=go((-2.4,0),(2.4,0),'walk',f='happy')),alone=1)))
WL=lambda d: B(None,('',town(KA((-d*.5,-17,3.3),(d*.5,-17,3.3),(-d*.5,0,3.3),(d*.5,0,3.3),30),{'tot':go((-d*.5-3.4,.2),(d*.5-3.4,.2),'walk',f='happy'),'boy':go((-d*.5,0),(d*.5,0),'walk',f='happy'),'mother':go((-d*.5+3.6,.3),(d*.5+3.6,.3),'walk',f='happy')},alone=1)),d=2.0)
WL(8.6)      # three people walk side by side past the camera (a small film)
# ---- d: Toast the dragon (film 'toast'): kitten, dog, cow, house; sitting, walking, flying
from dragon import *
DS=lambda c,t,l=36: KA(c,c,t,None,l)
B('d1',('',den(DS((1.2,-10.4,4.4),(1.2,0,3.5),27),dict(boy=P((-1.7,-1.6),.55,'amazed',look=(3.0,-2.6,2.4))),livefx=[drg_('toast',(3.2,-2.4),-PI_/2-.35,s=.78,age=0,pose='sit',look='boy',f='happy')],**D)))
B('d2',('',town(DS((0,-19,4.4),(0,0,4.3),32),dict(boy=P((-3.6,0),.3,'happy')),livefx=[drg_('toast',(2.4,.2),-PI_/2+.3,s=1.35,age=1,pose='sit',look='cam',f='happy',talk=0)],alone=1)))
B('d3',('',town(DS((2,-30,6.4),(1.2,0,6.4),30),dict(boy=P((-6.2,-1),.3,'happy')),livefx=[drg_('toast',(3.2,1.),-PI_/2-.7,s=2.5,age=2,pose='stand',look='boy',f='love')],alone=1)))
B('d4',('',town(DS((0,-34,7.),(0,0,11.),26),dict(boy=P((-4.4,-9),.2,'happy')),livefx=[drg_('toast',(1.5,4.),-PI_/2+.25,s=4.2,age=3,pose='sit',look='boy',f='happy')],alone=1)))
B('d5',('',town(DS((-6,-28,3.4),(0,0,13.),28),{},livefx=[drg_('toast',(0,0),-.9,z=9.,s=2.4,age=2,pose='fly',f='happy',ph=lambda q:q*2.,look=None)],alone=1)))
B('d6',('',den(DS((1.4,-9.5,3.4),(1.6,0,2.9),30),{},livefx=[drg_('toast',(1.6,-2.0),-PI_/2,s=.9,age=0,pose='sit',look='cam',f='sad')],**D)))
from darkland import hz as hz_
hill=sh('hill')
B('d7',('',hill(DS((-7.,-34,8.2),(1.0,0,10.6),27),dict(boy=P((-5.4,-9),.75,'love.6 awe.4',look=(3,-3,15))),mood='lit',livefx=[drg_('toast',(4.5,1.),-PI_/2-.55,z=hz_(4.5,1.)-.2,s=4.0,age=2.6,pose='sit',look='boy',f='love')],alone=1)))
B('d8',('',den(DS((1.2,-10.6,4.9),(1.2,0,4.7),20),dict(boy=P((-1.7,-1.6),.55,'amazed',look=(3.0,-2.6,2.4))),livefx=[drg_('toast',(3.0,-2.4),-PI_/2-.35,s=.95,age=0,pose='sit',look='boy',f='happy')],**D)))
from toastkit import *
import toastkit as tk_
bath=sh('bath'); TN=dict(alone=1)
B('d9',('',town(DS((0,-26,5.0),(0,0,4.6),30),LN(('insp','insph','smile','smiles','goon0','goon1','vet','vets','bad'),3.0,'happy'),**TN)))
B('d10',('',town(DS((0,-26,5.0),(0,0,4.6),30),LN(('prof','profs','boyn','sisn','boyso','soot0','soot3','mumc','guardl','inspp'),2.8,'surprise.9'),**TN)))
B('d11',('',town(DS((0,-26,5.0),(0,0,4.6),30),LN(('swim0','swim1','swim2','swim3','swim4','swim5','swim6','swim7','swim8','swim9'),2.8,'happy'),**TN)))
B('d12',('',town(DS((0,-26,6.0),(0,0,4.8),30),{},livefx=[drg_('toast',(-9.5,0),-PI_/2,s=1.,age=0,key='da',wear=[tk_.CAT],look='cam'),drg_('toast',(-5.6,0),-PI_/2,s=1.,age=0,key='db',wear=[tk_.SHELL],look='cam',f='shocked'),drg_('toast',(-.6,0),-PI_/2+.3,s=1.7,age=1.4,key='dc',wear=[tk_.GRAN],look='cam',f='love'),drg_('toast',(5.0,0),-PI_/2,s=1.5,age=1.4,key='dd',wear=[tk_.TIE,tk_.CAPB],look='cam'),drg_('toast',(10.,1),-PI_/2-.2,s=1.7,age=2.,key='de',wear=[tk_.XMAS],look='cam',f='happy',col=1)],**TN)))
_th=['pram','brd0','brd1','cfood','ctrolley','tinheap','tstand','tstack','posterb','sniffer','gsocks','scaleo','nbook0','nbookc','oldph','bisc','toaster2','bowr','carrotb','phoned','jamcl','colb','stampn','xstar','teapot2','deskb']
_put=lambda n,x,y,z,s=1.,r=0.:(lambda T,sh_,u,q,t:T.P.t.put(n,Matrix.Translation((x,y,z))@Matrix.Rotation(r,4,'Z'),s))
B('d13',('',town(DS((0,-26,8.0),(0,0,5.6),30),{},livefx=[_put(n,-11+(i%9)*2.9,0-(i//9)*3.,.4 if i//9 else 7.6 if i<9 else 0,1.) if n in('brd0','brd1','cfood','scaleo','nbook0','nbookc','oldph','bisc','carrotb','phoned','gsocks','xstar','stampn','jamcl') else _put(n,-11+(i%9)*2.9,2.5-(i//9)*3.,0,.6) for i,n in enumerate(_th)],**TN)))
B('d14',('',town(DS((0,-40,12.0),(0,0,6.6),30),{},livefx=[_put('cageb',-13,0,0,1.),_put('btruck',4,0,0,.9),_put('sofabn',16,-3,0,1.),_put('tvwall',-1,8,0,1.),tk_.egg_((12,-7),glow=1.)],**TN)))
_nh=PEOPLE['lampboy']
B('d15',('',town(KA((.6,-21,5.2),(.6,-21,5.2),(.6,0,6.0),None,34),dict(lampboy=P((-2.6,-1.4),.1,'joy.8 love.3',look='cam')),livefx=[drg_('biscuit_',(3.0,2.2),-PI_/2-.12,s=2.3,age=1.8,pose='sit',look='cam',f='happy',key='drg_bp')],alone=1)))
# ---- the pictures for YouTube
elm,above=sh('elm'),sh('above'); PIH=PI_/2
_wh=dict(p=dict(aL=(-1.5,-1.15,5.7),aR=(1.5,-1.15,5.7),kL='open',kR='open',_arms=1))
B('d16',('',elm(KA((0,-24.6,7.4),(0,-24.6,7.4),(.2,0,9.4),None,27),dict(boy=P((-5.4,-12.6),.16,'nervous_laugh',look='cam',**_wh),sister=P((4.6,-13.6),-.2,'joy.8',z=2.3,noblob=1,look='cam')),mood='day',livefx=[drg_('toast',(.6,2.),-PIH,s=4.1,age=2.3,pose='sit',look='cam',f='shocked',lid=.02,hc=(1.55,-.35,2.75),wing=.7,key='drg_th',col=1)],alone=1)))
from pizzakit import Shop; import darkkit
_ov=dict(at=(0,0),rot=0.,b='stand',k=[],f='fear.9 loud',noblob=1,stiff=1.,p=dict(aL=(-.55,-.25,9.0),aR=(.55,-.25,9.0),kL='fist',kR='fist',fL=(-.5,.3,.7),fR=(.5,-.3,.9),_arms=1))
_sh=Shop([(13,34,20.)],1.,yaw=-.12,tilt=.10,key='sth',sway=0.)
_cap=lambda T,s,u,q,t:T.P.t.put('capx',darkkit.headm(T.C['boyc'])@Matrix.Translation((0,-.02,.62))@Matrix.Rotation(-PIH,4,'Z'),1.06)
B('d17',('',above(KA((0,-24,14.),(0,-24,14.),(1.5,6,22.),None,26),dict(boyc=P((-4.5,-12.0),.36,'fear.9 loud',z=8.9,noblob=1,look='cam',hold=[('pbox','LR',('main','other'),(0,0,0),.92)],p=dict(aL=(-.75,-1.75,4.0),aR=(.75,-1.75,4.0),fL=(-.6,.6,1.0),fR=(.6,.9,.8),cp=-.05,pitch=-.1,roll=.16,_arms=1)),bruno=dict(_ov,**{'in':_sh.on(-6.,-8.6,-14.6)})),mood='day',livefx=[_sh.fx,_cap],alone=1)))
