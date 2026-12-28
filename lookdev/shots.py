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
finish_film() if 0 else None
START=0; END=T[0]; KEY=set(); HITS=[]
