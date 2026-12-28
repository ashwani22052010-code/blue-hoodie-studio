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
for i_,(k_,r_) in enumerate((('open',0.),('relax',0.),('fist',0.),('point',2.6))): B(f'r{9+i_}',('',den(KA((1.2,-10.6,5.0),(1.2,-10.6,5.0),(1.2,-5.2,4.5),None,60),dict(boy=P((0,-3.4),0,'smile',p=dict(aR=(1.0,-1.5,4.3),dR=(.05,-.15,1),kR=k_,rR=r_,aL=(-1.2,-.3,3.6),_arms=1))),**D)))      # hands from close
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
finish_film() if 0 else None
START=0; END=T[0]; KEY=set(); HITS=[]
