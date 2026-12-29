# ================================================================ d: one more
ROOFB=lambda f='sad',n='umb1',**k:{'boy':P(RF,.0,f,z=RZ,**{**dict(look=(-7,-2,26)),**UMB(n,6.4,.7),**k})}
LETGO=lambda n,q0=.25,at=(-6.6,8.0,20.4):(lambda T,s,u,q,t:T.P.t.put(n,M_((at[0]+2.2*max(0,q-q0)+.2*math.sin(t*2),at[1]-5*max(0,q-q0),at[2]-3.2+13*max(0,q-q0)),(8*math.sin(t*2),6*math.sin(t*1.6),t*20)),1.) if q>=q0 else None)
B('d01',('',lane(KA((-15,-9,9),(-13,-8,12),(-7.2,9,17.4),None,28),ROOFB(),livefx=[umbrellas_([('umb3',9,-6,17,1.)],up=.8)],**Q4)),
 ('You take an umbrella',lane(K('ms','boy',az=-22,h=.1,move='push',lens=34),ROOFB('gentle',look=(-6,6,22)),**Q4)),
 ('And you let',lane(KA((-11.6,3.4,15.6),(-12.4,2.8,16.8),(-7.0,8.6,19.8),(-6.0,6,25),26),{'boy':P(RF,.0,'sad',z=RZ,look=(-5,2,30),p=A_(aR=(.9,-1.4,7.4),kR='open',aL=(-1.2,-.4,4.1)))},livefx=[LETGO('umb1',.12)],**Q4)),post=.55)
B('d02',('',lane(KA((-8.4,3.8,16.4),(-8.4,3.4,16.0),(-5.4,-5,27),(-5,-6,33),26),{},livefx=[umbrellas_([('umb1',-4.6,-3,27,1.1)],up=2.4)],ok='AWAY CUT HIDE NONE',**Q4)),post=1.0)
B('d03',('',lane(K('ms','sister',az=16,h=.4,move='push',lens=36,k=1.3,dz=.4),dict(sister=F0((-9,3.6),6.4,.2,'unimpressed',dz=.5,k=2,look=(-7,8,19))),**Q4)),
 ('The lost property',los(KA((-1.2,-11.8,6.8),(-.6,-11.2,6.6),(.2,-1,5.6),None,24),dict(boy=P((-4.4,-4.8),PI_-.6,'innocent' if 0 else 'nervous',look='stiff',hold=[('umbrellac','R','main',(0,0,0),1.)],p=A_(aR=(.8,-.9,4.6),aL=(-1.1,.6,4.2))),stiff=P((2.0,2.2),-.1,'stern',look='boy',p=A_(aL=(-.9,-1.6,4.9),aR=(.9,-1.6,4.9),kL='flat',kR='flat'))),clock=(15,0),alone=1)),
 ("thinks you're a thief",los(K('mcu','stiff',az=-10,h=.0,move='push',lens=44),dict(stiff=P((2.0,2.2),-.1,'angry',look=(-2.6,-5,6))),clock=(15,0),alone=1)),post=.45)
NT=lambda k='onemore':dict(hold=[(k,'LR',('main','other'),(-28,0,0),1.)],p=A_(aL=(-.62,-1.55,5.1),aR=(.62,-1.55,5.1)))
B('d04',('',lane(KA((-16,-7,6.2),(-15,-6.4,5.6),(-7,3.4,6.4),(-8.6,3.2,2.0),28),{},livefx=[fly_('pplane',(6,-1,14),(-8.6,3.0,.45),0,.9,1.25)],**Q5)),
 ('It always says',lane(K('ms','boy',az=12,h=.4,move='push',lens=36),dict(boy=P((-8.6,3.6),.1,'curious',look=(-8.5,.5,4.6),**NT())),**Q5)),
 ('One more',lane(KA((-8.3,-2.6,7.2),(-8.35,-1.9,6.9),(-8.5,2.0,4.95),None,44),dict(boy=P((-8.6,3.6),.1,'curious',look=(-8.5,.5,4.6),**NT())),ok='CUT HIDE AWAY NONE',**Q5)),post=.75)
B('d05',('',sq(K('ms','guard',az=-14,h=.1,move='push',lens=36),dict(guard=P((-4,-11),.2,'confused',look=(-3.6,-13,5),**NT())),**Q3)),
 ('The professor',los(K('ms','sir',az=12,h=.1,move='push',lens=36),dict(sir=P((-1.0,-6.0),.1,'confident',look=(1,-12,7),p=A_(aR=(.9,-1.0,7.2),kR='point',dR=(.05,-.2,1),aL=(-1.1,-.5,4.4)))),clock=(11,0),alone=1)),post=.45)
B('d06',('',lane(K('mcu','boy',az=-14,h=.0,move='push',lens=44),dict(boy=P((-8.6,3.6),.1,'hopeful' if 0 else 'gentle',look=(-7,-4,14))),**CORE)),
 ('So you wait',den(KA((-4.4,-2.0,8.4),(-5.4,-.4,7.8),(-6.6,8.4,6.0),None,30),dict(boy=P((-2.4,3.4),2.2,'sad',look=(-6.6,8,6))),livefx=[tumble_([('pplane',-9.0+.82*(i%7),8.2-.3*(i//7),4.4+.42*(i//7),.62) for i in range(35)],spin=.04)],mood='lamp',clock=(20,0),alone=1,ok='AWAY')),
 ('Four hundred and eleven',lane(K('cu','boy',az=10,h=.2,move='push',lens=46),dict(boy=P((-8.6,3.6),.1,'nostalgic',look=(-7,-4,20))),**CORE)),post=.8)
B('d07',('',home(K('ms','grandma',az=-14,h=.2,move='push',lens=34),dict(grandma=dict(P((6.4,2.6),-.1,'content',seat=2.75,look=(6,-2,4)),**KNIT)),livefx=[put('sofab',(6.4,3.4),0.,(0,0,0),1.0),put('scarfpile',(2.6,.4),0.,(0,0,20),1.)],clock=(18,0),alone=1)),
 ('The same red',home(KA((-7.4,-9.8,5.0),(-6.0,-9.2,4.6),(4,1,3),None,23),dict(grandma=dict(P((6.4,2.6),-.1,'content',seat=2.75,look=(6,-2,4)),**KNIT),sister=P((-2.4,-3.0),.8,'confused',look=(2,0,2))),livefx=[put('sofab',(6.4,3.4),0.,(0,0,0),1.0),put('scarfpile',(2.6,.4),0.,(0,0,20),1.25),put('scarfpile',(-1.4,2.6),0.,(0,0,70),1.05),scarf_([(5.6,1.2,4.6),(4.6,.8,2.4),(2.6,.4,2.3)],.42,.1,20),scarf_([(-1.4,2.6,1.8),(-6,0,.35),(-9,-5,.35),(-4,-8,.35),(3,-7,.35)],.42,.3,46,side=(1,.3,0))],clock=(18,0),alone=1)),
 ("It's longer than",lane(KA((-17,-17,10),(-13,-17.4,10.6),(-1,2,4.6),None,22),{},livefx=[scarf_([(-4,10.8,3.4),(-4,5,1.0),(-9,.6,.55),(-14,-3.6,.6),(-4,-4.6,.6),(6,-4.6,.6),(16,-4.4,.6)],.5,.35,60,side=(0,1,.2))],**CORE)),
 ('And nobody dares',home(K('mcu','grandma',az=8,h=.0,move='push',lens=46),dict(grandma=dict(P((6.4,2.6),-.1,'wise',seat=2.75,look=(5,-6,7)),**KNIT)),livefx=[put('sofab',(6.4,3.4),0.,(0,0,0),1.0)],clock=(18,0),alone=1)),post=.7)
# ================================================================ e: last one
CR_=lambda f='curious',look=(0,2,9),n=9,seed=5,z=0.:{k:P((-13+i*3.4,-7.5-2.6*(i%2)),PI_+.03*(4-i)*4,f,look=look,bg=1,z=z) for i,k in enumerate(NAMES[:n])}
MAY=lambda f='proud',**k:{'mayor':P((0,-1.6),0,f,z=1.7,**{**dict(look=(0,-14,5),talk='lively',yak=(0,1)),**k})}
BOXM=put('matchbox',(0,-1.6),-9)
KIS=lambda T,s,u,q,t:T.P.t.put('screwbox',M_((0,-1.6,0.),(0,0,0)),3.2)
TH=dict(clock=(16,30),alone=1)
B('e01',('',sq(KA((-13,-22,7.4),(-10,-21,6.8),(0,4,8.4),None,23),{**CR_(),**MAY()},livefx=[put('matt',(0,-1.6),.0,(0,0,0),.95),put('matt',(0,-1.6),.75,(0,0,0),.85)],**TH)),
 ("We've repaired",sq(K('ms','mayor',az=10,h=-.5,move='push',lens=34),MAY('excited',p=A_(aL=(-1.7,-.6,7.2),aR=(1.7,-.6,7.2),kL='open',kR='open'),talk=None),livefx=[put('matt',(0,-1.6),.75,(0,0,0),.85)],**TH)),
 ('Tomorrow is the last',sq(K('mcu','boy',az=-12,h=.0,move='push',lens=42),{'boy':P((-6,-13),2.6,'surprised',look=(0,-1,8)),**CR_('happy')},**TH)),
 ('After that',sq(K('cu','boy',az=-6,h=.0,move='push',lens=50,amt=.5),{'boy':P((-6,-13),2.4,'shocked',look=(-3,-4,8))},**TH)),post=.7)
HATU=lambda T,s,u,q,t:[T.P.t.put('hat%d'%(i%6),M_((-13+i*2.9,-9+2.4*(i%3),max(6.5 if i%2 else 0.1,6+(15+i%4)*u-15*u*u)),(u*200+i*40,u*130,i*50)),1.15) for i in range(10)]
B('e02',('',sq(KA((-12,-23,3.0),(-11,-22.6,3.4),(0,0,9),None,22),{k:{**v,'f':'cheering','p':UPA} for k,v in CR_().items()},livefx=[HATU],**TH)),
 ('And they cheer',sq(K('ms',('aunty1','uncle1','lover'),az=0,h=.3,move='push',lens=30,rel=0),{k:{**v,'f':'laughing','p':UPA,'rot':0,'bg':0} for k,v in CR_().items() if k in('aunty1','uncle1','lover')},livefx=[tumble_([('hat1',2,-9,15,1.1),('hat3',5,-10,17,1.1),('hat5',8,-8,14,1.1)],fall=0.,g=22)],**TH)),post=.4)
B('e03',('',sq(K('mws','boy',az=0,h=1.4,move='pull',lens=28,amt=.5),{'boy':P((-4,-13),.0,'scared',look=(-3,-20,6)),**{k:{**v,'f':'cheering','p':UPA} for k,v in CR_().items()}},**TH)),
 ('Because whoever',sq(K('cu','boy',az=10,h=.1,move='push',lens=46,amt=.4),{'boy':P((-4,-13),.0,'terror',look=(-2,-14,26))},**TH)),
 ('stays up there. For',up(KA((-6,-22,3),(-7,-23.4,3),(3,8,11),None,22),{},livefx=[flower_(FLW),tumble_(SEA_[:14])],**CORE,ok='AWAY SMALL')),post=.75)
B('e04',('',lane(KA((-2.6,-6.4,6.0),(-3.4,-5.8,5.4),(-8.0,3.4,5.6),(-8.6,3.2,1.6),30),{},livefx=[fly_('pplane',(3,0,11),(-8.6,3.0,.45),0,.85,1.25)],clock=(16,54),mood='gold',alone=1)),
 ('You unfold it',lane(K('mcu','boy',az=-10,h=.2,move='push',lens=42),dict(boy=P((-8.6,3.6),.1,'nervous',look=(-8.5,.5,4.6),**NT('lastone'))),**CORE)),
 ('It says: last',lane(KA((-8.3,-2.6,7.2),(-8.35,-1.9,6.9),(-8.5,2.0,4.95),None,44),dict(boy=P((-8.6,3.6),.1,'shocked',look=(-8.5,.5,4.6),**NT('lastone'))),ok='CUT HIDE AWAY NONE',**CORE)),post=.9)
B('e05',('',lane(K('cu','boy',az=8,h=-.2,move='push',lens=48),dict(boy=P((-8.6,3.6),.1,'confused',look=(-8.2,.8,4.4),**NT('lastone'))),**CORE)),
 ('A tiny drawing',lane(KA((-8.0,-2.2,6.8),(-7.8,-1.4,6.4),(-7.72,2.0,3.5),None,66),dict(boy=P((-8.6,3.6),.1,'confused',look=(-8.2,.8,4.4),**NT('lastone'))),ok='CUT HIDE AWAY NONE WALL',**CORE)),
 ("You've seen",den(KA((-9.0,1.2,6.2),(-8.2,1.6,6.0),(-6.6,8.2,5.2),None,32),{},livefx=[tumble_([('pplane',-9.0+.82*(i%7),8.2-.3*(i//7),4.4+.42*(i//7),.62) for i in range(35)],spin=.04)],mood='lamp',clock=(20,0),alone=1)),
 ('You always',lane(KA((-7.62,-1.0,5.9),(-7.6,-.6,5.7),(-7.58,2.0,3.45),None,74),dict(boy=P((-8.6,3.6),.1,'confused',look=(-8.2,.8,4.4),**NT('lastone'))),ok='CUT HIDE AWAY NONE WALL',**CORE)),post=.7)
B('e06',('',lane(KA((-7.8,-1.4,6.4),(-7.8,-.8,6.1),(-7.6,2.0,3.3),None,84),dict(boy=P((-8.6,3.6),.1,'confused',look=(-8.2,.8,4.4),**NT('lastone'))),ok='CUT HIDE AWAY NONE WALL',**CORE)),
 ("It's an umbrella",lane(K('cu','boy',az=-6,h=.0,move='push',lens=48,amt=.6),dict(boy=P((-8.6,3.6),.1,'amazed',look=(-7,-4,18))),**CORE)),post=.75)
B('e07',('',den(K('ms','boy',az=16,h=.0,move='orbit',lens=32,amt=30),dict(boy=P((0,-1),.1,'excited',look=(-1,-6,7),talk='lively',yak=(0,1))),livefx=[tumble_([('pplane',-6+i*1.5,3+(i%3),4+(i*7)%6,.9) for i in range(9)],spin=.2)],mood='lamp',clock=(20,30),alone=1)),
 ("He's alive",den(K('cu','boy',az=-8,h=.0,move='push',lens=46,amt=.5),dict(boy=P((0,-1),.1,'tearful',look=(-1,-6,9))),mood='lamp',clock=(20,30),alone=1)),
 ("He's building",up(KA((8,-16,2),(7,-14.6,2.6),(1,8,15),None,24),{},livefx=[flower_(FLW),umbrellas_([('umb%d'%i,-12+i*4,2+i%3*3,5+i%4*2,1.1) for i in range(6)],up=1.4)],**CORE)),
 ('And he needs',up(K(15.,(1.6,.4,25.0),az=0,h=-3.,move='push',rel=0,lens=36),{},livefx=[flower_(FLW)],**CORE)),post=.6)
B('e08',('',lane(KA((-14,-14,4),(-12.6,-14.6,4.6),(-3,8,15),None,22),{},livefx=[moving.leaves((-6,0),26,18.)],mood='grey',clock=(8,0),alone=1)),
 ('And an umbrella alone',sky(KA((10,-18,4),(8,-18,5),(-2,0,2),None,28),{},livefx=[lambda T,s,u,q,t:T.P.t.put('umb1',M_((-14+34*q*q,2,2.4+4*math.sin(q*6)),(60*math.sin(t*4),50*math.sin(t*5),t*260)),1.7),RAINS()],**STO)),
 ('Somebody has to',den(K('cu','boy',az=8,h=.0,move='push',lens=48,amt=.5),dict(boy=P((0,-1),.1,'determined',look=(1,-8,8))),mood='lamp',clock=(20,40),alone=1)),post=.7)
# ================================================================ f: the scarf
B('f01',('',sq(CLOCK(24),{},livefx=[flash_([.7],(30,60,40)),RAINS(120)],mood='storm',clock=(16,40),alone=1)),
 ('The sky is black',lane(KA((-21,-15,3),(-18,-15.4,3.4),(-2,10,13),None,21),{},livefx=[moving.leaves((-8,0),30,18.),flash_([.4],(40,70,30))],mood='grey',clock=(16,40),alone=1,wind=1.4)),
 ('Everybody stays',home(KA((-1.4,-9.6,5.8),(-1.0,-8.8,5.6),(.2,2,5.0),None,28),dict(mother=P((-1.4,2.4),.2,'worried',look=(2,-6,6)),sister=P((1.8,2.0),-.1,'scared',look=(2,-6,6))),mood='lamp',alone=1)),post=.6)
FY=dict(mood='storm',clock=(16,41),alone=1); FD=hdoor_(0)
B('f02',('',foy(K('ms','boy',az=-14,h=.2,move='push',lens=34),dict(boy=P((-1.6,1.0),.3,'determined',seat=.62,legs='tuck',look=(-1.0,-1.6,1),p=A_(cp=.55,aL=(-.6,-1.9,2.6),aR=(.6,-1.9,2.6),kL='grip',kR='grip'))),livefx=[FD],**FY)),
 ('For the first time',foy(K(6.4,(1.5,.4,1.3),az=-16,h=1.8,move='push',rel=0,lens=42),{},livefx=[FD,put('boot',(1.0,.6),.1,(0,0,-14),1.15),put('boot',(2.3,.5),.42,(84,0,24),1.15)],**FY)),post=.65)
B('f03',('',foy(KA((-6.8,-8.0,5.0),(-5.6,-7.2,4.8),(0,2.6,4.6),None,27),dict(sister=P((1.7,2.2),-H2+.5,'pouting',look='boy',**UMB('umbd',3.4,.8)),boy=P((-2.4,2.0),H2-.4,'gentle',look='sister')),livefx=[FD],**FY)),
 ("It's yellow",foy(K('ms','sister',az=-12,h=.4,move='push',lens=34),dict(sister=P((1.7,2.2),-.2,'shy',look=(-1,-3,6),**UMB('umbd',3.4,.8))),livefx=[FD],**FY)),
 ('I want it back',foy(K('mcu','sister',az=4,h=.1,move='push',lens=44),dict(sister=P((1.7,2.2),-.2,'stern',look=(-1.4,-3,6))),livefx=[FD],**FY)),post=.55)
BUY=lambda f='surprised',**k:{'boy':P((-4.2,-.4),2.4,f,**{**dict(look='grandma'),**k})}
B('f04',('',foy(KA((-.2,-11,5.2),(.2,-10,5.0),(-.2,5,4.6),None,24),{**BUY(),'grandma':P((1.0,5.6),-.3,'wise',look='boy',p=A_(aL=(-.75,-1.5,4.8),aR=(.75,-1.5,4.8),kL='grip',kR='grip'))},livefx=[FD,put('scarfpile',(4.6,4.0),0.,(0,0,0),1.2),put('scarfpile',(6.6,-.6),0.,(0,0,60),1.0),scarf_([(1.0,4.2,5.0),(3.0,3.8,2.6),(4.6,4.0,2.6)],.42,.1,20),scarf_([(6.4,-.6,1.8),(3,-3.4,.4),(-2,-5,.4),(-6,-3,.4)],.42,.3,40,side=(1,.4,0))],ok='AWAY',**FY)),
 ('All of it',foy(KA((-5.6,-6.0,3.0),(-4,-5.8,3.0),(3,2,2.0),None,25),{},livefx=[FD,put('scarfpile',(4.6,4.0),0.,(0,0,0),1.3),put('scarfpile',(6.6,-.6),0.,(0,0,60),1.15),put('scarfpile',(1.2,3.4),0.,(0,0,120),1.0),scarf_([(6.4,-.6,1.8),(3,-3.4,.4),(-2,-5,.4),(-6,-3,.4)],.42,.3,40,side=(1,.4,0))],**FY)),post=.65)
GT=lambda f='loving',**k:{'grandma':P((1.55,-.2),-H2+.15,f,**{**dict(look='boy',p=A_(cp=.18,aL=(-.45,-1.95,4.4),aR=(.5,-1.95,4.3),kL='pinch',kR='pinch')),**k})}
BT_=lambda f='gentle',**k:{'boy':P((-1.5,-.4),H2-.55,f,**{**dict(look='grandma'),**k})}
B('f05',('',foy(K('mcu','grandma',az=-44,h=.0,move='push',lens=38,amt=.2),GT('wise'),livefx=[FD],**FY)),
 ('And she ties',foy(KA((-2.8,-10.6,5.6),(-2.2,-9.4,5.3),(0,-.2,5.0),None,30),{**GT(),**BT_()},livefx=[FD,belt_('boy',knots=0),scarf_([('boy',(.9,0,3.05)),(1.6,.8,2.2),(4.6,4.0,2.6)],.36,.1,24),put('scarfpile',(4.6,4.0),0.,(0,0,0),1.2)],**FY)),
 ('One knot',foy(K(3.6,(-1.1,-1.4,3.6),az=8,h=.2,move='push',rel=0,lens=46),{**BT_()},livefx=[FD,belt_('boy',knots=lambda q:min(3,1+int(q*3.2)))],ok='CUT NONE HIDE SMALL AWAY',**FY)),post=.75)
B('f06',('',foy(K('mcu','grandma',az=-34,h=.0,move='push',lens=40,amt=.2),GT('tearful'),livefx=[FD],**FY)),
 ("It's long enough",foy(K('mcu','boy',az=20,h=.0,move='push',lens=44),BT_('tearful'),livefx=[FD,belt_('boy')],**FY)),post=.95)
# ================================================================ g: up
LG=dict(mood='grey',alone=1); LS=dict(clock=(16,44),**LG)
YB={'hold':[('umbd','R','main',(0,0,0),1.)]}; ARU=dict(aR=(.75,-.7,7.6),kR='grip',aL=(-1.6,-.6,6.0),kL='open')
B('g01',('',sq(CLOCK(40),{},livefx=[flash_([.9],(30,60,40))],mood='storm',clock=(16,44),alone=1)),
 ('Click',lane(K('cu','boy',az=6,h=-.3,move='push',lens=46),dict(boy=P((-4,-1),.0,'determined',look=(-3,-9,16))),livefx=[belt_('boy')],**LS)),post=.35)
SCUP=lambda z0,z1:(lambda q:(-4+.3,-1.2,z0+(z1-z0)*q))
B('g02',('',lane(KA((-10,-9.4,1.4),(-9,-9.8,2.0),(-4,-1,4.6),(-3.6,-1,12),24),dict(boy=dict(F0((-4,-1),.2,.1,'cheering',dz=11,k=2,p=ARU),**YB)),livefx=[belt_('boy'),scarf_([('boy',(0,-.3,3.0)),lambda q:(-3.6,-.6,1.2+5*q),(-3.4,2.4,1.0),(-4,6.4,2.4)],.42,.3,40),moving.leaves((-4,0),18,12.)],**LS)),
 ('For the first time',lane(K('mcu','boy',az=8,h=-.8,move='push',lens=38,amt=.6),dict(boy=dict(F0((-4,-1),7.,.1,'laughing',dz=5,k=2,p=ARU,look=(-2,-8,30)),**YB)),livefx=[belt_('boy')],**LS)),post=.3)
B('g03',('',lane(KA((-13.6,1.4,17),(-13.4,.6,19.6),(-6.4,5,15),(-6,5,24),24),dict(boy=dict(F0((-6.0,4.4),9.,.4,'excited',dz=11,k=0,p=ARU,look=(-8,8,30)),**YB)),livefx=[belt_('boy'),scarf_([('boy',(0,-.3,3.0)),(-5,1,6),(-4,-1,1)],.42,.3,30)],**LS)),
 ('Past the piano',sky(KA((-14,-19,3),(-13,-19,5),(2,0,2.6),(2,0,5.6),27),dict(boy=dict(F0((-4,0),-5,.5,'amazed',dz=9,k=2,p=ARU,look=(5,0,2)),**YB)),livefx=[tumble_([('pianog',7,1.0,-.4,1.)],spin=.12),belt_('boy'),RAINS()],**STO)),
 ('Past a cow',sky(KA((-13,-17,3.6),(-12,-17,4.6),(1,0,4.0),(1,0,5.4),28),dict(boy=dict(F0((-4.6,0),-3,.8,'embarrassed',dz=6,k=0,p=ARU,look=(4,0,5)),**YB)),livefx=[cow_('cow1',(6.4,.4),W__-.35,z=-1.6,look='boy',f='tired',lean=.1),belt_('boy'),RAINS()],**STO)),
 ('who looks at you',sky(K(4.6,(2.6,-.8,4.0),az=-30,h=.2,move='push',rel=0,lens=44),{},livefx=[cow_('cow1',(6.4,.4),W__-.1,z=-1.6,look='cam',f='tired'),RAINS(100)],**STO)),post=.4)
SCD=lambda x=0,y=0:scarf_([('boy',(0,-.3,3.0)),(x+1.5,y+1,-9),(x-3,y+6,-34),(x-7,y+10,-70),(-10,14,-120)],.55,1.2,54)
B('g04',('',sky(KA((9,-13,19),(8,-12.6,20),(-1,2,-16),None,22),dict(boy=dict(F0((0,0),0,.3,'determined',dz=2.4,pitch=.35,k=2,p=ARU,look=(2,-4,24)),**YB)),livefx=[belt_('boy'),SCD(),RAINS()],**STO)),
 ('The wind throws you left',sky(dict(KA((3,-19,3),(-4,-19,4),(6,0,4),(-8,0,5),26),roll=14),dict(boy=dict(F0((7,0),0,.6,'terror',dz=1.2,roll=.9,to=(-8,0),k=0,p=ARU,shake=1.),**YB)),livefx=[belt_('boy'),SCD(),RAINS(),flash_([.4],(20,80,30))],**STO)),
 ('And the red scarf',lane(K('ms','grandma',az=14,h=.2,move='push',lens=34),dict(grandma=P((-3.6,-.6),.2,'determined',look=(-3,-4,16),p=A_(cp=-.1,aL=(-.15,-1.7,4.5),aR=(.75,-1.7,5.7),kL='grip',kR='grip'))),livefx=[scarf_([(2.6,-1.8,17),lambda q:(-.6+.2*math.sin(q*30),-1.9,9),(-1.75,-2.1,6.4),(-3.0,-2.35,4.7),(-3.0,-2.0,1.6),(-1.6,-.8,.6)],.34,.25,40),put('scarfpile',(-1.2,-.4),.1,(0,0,0),.9)],**LG)),post=.35)
STR_=[('grandma',-9.0),('mother',-5.4),('bellm',-1.8),('uncle0',1.8),('aunty1',5.2),('worker',8.6),('kidA',11.6),('stiff',14.6)]
ROW=lambda n0,n1,f='determined':{k:P((x,-10.4+.5*(i%2)),-H2+.35,f,look=(-16,-9,22),p=A_(cp=-.12,aL=(-.65,-1.55,4.9),aR=(.65,-1.5,4.7),kL='grip',kR='grip')) for i,(k,x) in enumerate(STR_[n0:n1],n0)}
SCR=scarf_([(-26,-12,34),(-15,-11.6,12),(-10.6,-11.7,5.3),(-4,-11.7,5.0),(4,-11.7,5.0),(12,-11.5,4.8),(17,-11,2.0),(20,-10,.4)],.44,.16,60,side=(0,.3,1))
SQ4=dict(mood='storm',clock=(16,45),alone=1)
B('g05',('',sq(K('ms',('grandma','mother'),az=-8,h=.2,move='push',lens=32,rel=0),ROW(0,2),livefx=[SCR,RAINS(130)],**SQ4)),
 ("Then Mister Bell",sq(K('ms',('bellm','uncle0'),az=8,h=.2,move='push',lens=32,rel=0),ROW(2,4),livefx=[SCR,RAINS(130)],**SQ4)),
 ('And then the whole',sq(KA((5,-28,5),(2,-29,7),(0,-8,8),(-3,-6,10),20),ROW(0,8),livefx=[SCR,RAINS(230),flash_([.5],(-20,70,40))],**SQ4)),post=.45)
CL=dict(mood='storm',alone=1); FG=dict(fog=dict(c='#9AA6C0',d=.035,z0=60.,h=60.))
B('g06',('',inc(KA((-5,-14,3),(-4,-12.6,3.6),(0,0,4.6),None,28),dict(boy=dict(F0((0,0),-.6,.2,'worried',dz=1.4,k=0,p=ARU),**YB)),livefx=[belt_('boy'),fx.mist((-14,14,-9,6),4.,30,6.,'#C8D2E4',.42),scarf_([('boy',(0,-.3,3.0)),(1,1,-6),(0,3,-20)],.5,.6,30)],**CL)),
 ('Four minutes',inc(K('cu','boy',az=10,h=.0,move='push',lens=44,amt=.5),dict(boy=dict(F0((0,0),0,.2,'scared',dz=.5,k=0,p=ARU,look=(1,-4,12)))),livefx=[fx.mist((-9,9,-7,2),7.,26,5.,'#D4DCEA',.5)],**CL)),
 ("your own hands",inc(K(3.4,(-1.2,-1.6,6.0),az=-10,h=.2,move='push',rel=0,lens=42),dict(boy=dict(F0((0,0),0,.2,'scared',dz=.3,p=dict(aL=(-1.2,-1.6,6.2),kL='open',dL=(-.1,-.4,1),aR=(1.6,-.5,5))))),livefx=[fx.mist((-6,6,-7,0),6.,26,4.4,'#DCE4F0',.55)],ok='CUT NONE HIDE SMALL AWAY',**CL)),post=.35)
B('g07',('',up(KA((-7,-14,1.4),(-6.4,-13.4,3.6),(0,-4,.6),(0,-4,5.4),26),dict(boy=dict(F0((0,-4),-6.8,.2,'closed',dz=6.6,k=2,p=ARU),**YB)),livefx=[belt_('boy'),fx.mist((-10,10,-9,4),.6,20,5.,'#FFE8D8',.4)],**CORE)),
 ('And you come out',up(K('cu','boy',az=-10,h=.1,move='push',lens=44),dict(boy=dict(F0((0,-4),.2,.2,'amazed',dz=.4,k=2,p=ARU,look=(4,-14,12)),**YB)),livefx=[belt_('boy')],**CORE)),post=.75)
BSM=lambda at,z,**k:dict(boy=dict(F0(at,z,PI_-.1,'amazed',k=0,p=ARU,look=(1,10,14),**k),**YB))
B('g08',('',up(KA((-9,-24,4),(-7,-23,5),(1,6,9),None,20),BSM((-6,-12),1.6),livefx=[belt_('boy'),tumble_(SEA_),flower_(FLW),umbrellas_([('umb%d'%i,-20+i*6,14+i%2*5,6+i%3*4,1.2) for i in range(7)])],ok='AWAY',**CORE)),
 ('Hats. Kites',up(KA((-12,-9,3.4),(-9,-9,4.2),(-7,6,6.4),None,27),{},livefx=[tumble_([('hat0',-9,1,4,1.5),('kite',-5,3,8.6,1.8),('balr',-11,5,8,1.6),('hat3',-3,0,3.6,1.5),('baly',-1,6,9,1.6),('hat4',-8,7,11,1.5),('kite',-14,9,11,1.9),('hat1',1,4,6,1.5),('umb4',-6,10,4,1.3)],spin=.3)],**CORE)),
 ('A sofa. And',up(KA((5,-9,3.4),(6.4,-8,3.6),(12,3,4.0),None,28),{},livefx=[tumble_([('sofab',13,4,2.4,1.)],spin=.1),tumble_([('sock%d'%(i%6),4+i*1.1,-2+(i*5)%9,1.0+(i*7)%8,1.25) for i in range(18)])],**CORE)),
 ("So that's where",up(K('mcu','boy',az=-14,h=.1,move='push',lens=40),dict(boy=dict(F0((0,-4),1.,.3,'confused',dz=.3,k=2,p=ARU,look=(1.2,-6,6.6)))),livefx=[tumble_([('sock2',1.5,-5.4,6.6,1.3),('sock5',-2.0,-5,7.4,1.2),('sock0',2.6,-2,8.4,1.2)],spin=.6)],**CORE)),post=.55)
B('g09',('',up(KA((-16,-22,1.0),(-10,-22,2.0),(1,8,15),None,22),BSM((-7,-11),1.),livefx=[belt_('boy'),flower_(FLW),tumble_(SEA_[9:20])],ok='AWAY SMALL',**CORE)),
 ('Sewn together',up(KA((14,-10,12),(10,-10,13.6),(2,6,20),None,28),{},livefx=[flower_(FLW)],**CORE)),
 ('With one single hole',up(K(15.,(1.6,.4,25.0),az=6,h=-3.,move='push',rel=0,lens=38,amt=.4),{},livefx=[flower_(FLW)],**CORE)),post=.8)
SOF=put('sofab',SOFA,1.0,(0,0,0),1.05)
DSO=lambda f='gentle',**k:{'dadup':P((SOFA[0]-1.2,SOFA[1]-.6),0.05,f,z=1.05,**{**dict(seat=2.75,look=(2.2,1.6,4.0),noblob=1,hold=[('pplane','R','main',(0,0,0),1.1)],p=A_(aR=(.35,-1.5,4.9),aL=(-.5,-1.5,4.8),kL='pinch')),**k})}
COWU=cow_('cow4',(-4.6,9.4),-.75,z=1.4,look='cam',f='calm')
B('g10',('',up(KA((-7,-12,3.4),(-5,-10.6,3.8),(2.6,4,5.4),None,26),DSO(),livefx=[SOF,flower_(FLW),COWU],**CORE)),
 ('there’s a man' if 0 else "there's a man",up(K('ms','dadup',az=-12,h=.1,move='push',lens=36),DSO(),livefx=[SOF],**CORE)),
 ("And he's folding",up(K(3.8,(2.6,1.9,5.7),az=-10,h=.9,move='push',rel=0,lens=46),DSO(),livefx=[SOF],ok='CUT NONE HIDE SMALL AWAY',**CORE)),post=.95)
# ================================================================ h: one arm's length
B0=(-5.6,-1.6); BH=lambda f='tearful',at=B0,z=1.6,**k:{'boy':dict(F0(at,z,H2-.2,f,dz=.2,k=2,**{**dict(p=ARU,look='dadup'),**k}),**({} if 'hold' in k else YB))}
B('h01',('',up(KA((-13.6,-10.6,7.0),(-12.6,-9.8,7.0),(-.4,1.6,5.4),None,28),{**BH(),**DSO()},livefx=[SOF,belt_('boy'),COWU],ok='AWAY HIDE',**CORE)),
 ("He doesn't turn",up(K('ms','dadup',az=-20,h=.1,move='push',lens=36),DSO('neutral',look=(2.2,1.6,4.0)),livefx=[SOF],**CORE)),
 ("I'm hearing voices",up(KA((-1.6,-6.4,5.4),(-1.2,-5.6,5.4),(-.6,6.6,5.2),None,27),DSO('tired',look=(-4,8,6),talk='warm',yak=(0,1)),livefx=[SOF,cow_('cow4',(-6.4,9.0),-.35,z=1.4,look=(2.4,4,6),f='tired')],**CORE)),post=.75)
B('h02',('',up(K('mcu','dadup',az=-26,h=.0,move='push',lens=42,amt=.4),DSO('neutral',look=(-6,-2,7),k=[(.02,.1,dict(ht=.3)),(.45,.2,dict(ht=0.))],hold=[]),livefx=[SOF],**CORE)),
 ('And the paper plane',up(KA((-.4,-3.6,4.4),(-.2,-3.2,4.2),(2.6,2,4.2),None,40),DSO('shocked',look=(-6,-2,7),hold=[],p=A_(aR=(.6,-1.4,4.9),aL=(-.7,-1.4,4.8),kL='open',kR='open')),livefx=[SOF,fly_('pplane',(2.7,1.7,4.6),(3.9,.2,2.6),0,1,1.1,(20,30,0),.2)],ok='CUT HIDE AWAY NONE',**CORE)),post=1.0)
D0=(1.9,-1.4); DF=lambda f='tearful',at=D0,z=1.4,**k:{'dadup':F0(at,z,-H2+.2,f,k=2,**{**dict(dz=.2,look='boy'),**k})}
B('h03',('',up(K('mcu','dadup',az=-18,h=.0,move='push',lens=46,amt=.3),DSO('tearful',look=(-6,-2,7),hold=[]),livefx=[SOF],**CORE)),
 (.62,up(K('cu','boy',az=16,h=.0,move='push',lens=48),BH('crying',hold=[]),livefx=[belt_('boy')],**CORE)),post=.95)
TETH=lambda:scarf_([('boy',(-.2,.6,3.0)),(-10,1.4,3.0),(-16,3,-2),(-19,5,-14)],.5,.06,40)
RCH=dict(aR=(.35,-2.35,6.0),kR='open',dR=(-.05,-1,.05),aL=(-1.6,.6,5.2)); RCD=dict(aL=(-.35,-2.45,6.2),kL='open',dL=(.05,-1,.0),aR=(1.6,.5,5.4))
B('h04',('',up(KA((-7,-15,5),(-5.6,-14.6,5),(-2.6,-1.5,5.4),None,27),{'boy':F0((-9,-1.6),1.6,H2,'crying',dz=.0,to=(-5.4,-1.6),k=0,p=RCH,look='dadup'),**DF('hopeful' if 0 else 'loving',p=RCD)},livefx=[belt_('boy'),TETH(),flower_(FLW)],**CORE)),
 ('And the scarf',up(K(3.8,(-5.9,-1.9,4.6),az=-8,h=.2,move='push',rel=0,lens=44),{'boy':F0((-5.4,-1.6),1.6,H2,'shocked',dz=.0,k=0,p=RCH,shake=1.2)},livefx=[belt_('boy'),TETH()],ok='CUT NONE HIDE SMALL AWAY',**CORE)),
 ("It's too short",up(K('mcu','boy',az=-40,h=.1,move='push',lens=40),{'boy':F0((-5.4,-1.6),1.6,H2,'panicked',dz=.0,k=0,p=RCH,look=(2,-1.6,8))},livefx=[belt_('boy'),TETH()],**CORE)),post=.45)
GAP=dict(boy=F0((-5.4,-1.6),1.6,H2,'crying',dz=.1,k=0,p=RCH,look='dadup'),dadup=F0((2.7,-1.4),1.5,-H2,'crying',dz=.1,k=0,p=RCD,look='boy'))
B('h05',('',up(KA((-2.2,-13.4,5.8),(-2.1,-12.4,5.8),(-1.4,-1.5,5.8),None,28),GAP,livefx=[belt_('boy'),TETH()],**CORE)),
 ("And there's nothing",up(K(4.6,(-1.35,-1.6,7.4),az=0,h=.1,move='push',rel=0,lens=46,amt=.4),GAP,livefx=[],ok='CUT NONE HIDE SMALL AWAY',**CORE)),post=.75)
B('h06',('',sq(CLOCK(40),{},livefx=[RAINS(120)],mood='storm',clock=(16,51),alone=1)),
 ('Eight',sq(KA((-13,-20,5),(-12,-19,5),(0,-9,6),None,26),{k:{**v,'f':'panicked','shake':1.} for k,v in ROW(0,6).items()},livefx=[SCR,RAINS(200),flash_([.2],(-20,70,40))],**SQ4)),post=.4)
B('h07',('',up(K('mcu','boy',az=-30,h=.3,move='push',lens=40),{'boy':F0((-5.4,-1.6),1.6,H2,'sad',dz=.0,k=2,look=(-4.6,-2.4,4),p=dict(aL=(-.6,-1.3,4.4),aR=(.6,-1.3,4.4),kL='pinch',kR='pinch',hp=.3))},livefx=[belt_('boy')],**CORE)),
 ("Don't, says",up(K('mcu','dadup',az=26,h=.0,move='push',lens=44),DF('panicked',p=RCD),**CORE)),
 ("Don't you dare",up(K('cu','dadup',az=20,h=.0,move='push',lens=48,amt=.4),DF('terror',p=RCD),**CORE)),post=.7)
KNH=dict(aL=(-.42,-1.25,4.0),aR=(.42,-1.25,4.0),kL='pinch',kR='pinch',hp=.25)
B('h08',('',up(K('cu','boy',az=-24,h=.0,move='push',lens=48),{'boy':F0((-5.4,-1.6),1.6,H2,'determined',dz=.0,k=2,look='dadup' if 0 else (2,-1.4,8.4),p=KNH)},livefx=[belt_('boy')],**CORE)),
 ('Three. Two',up(K(4.0,(-5.0,-2.4,5.0),az=6,h=.2,move='push',rel=0,lens=48),{'boy':F0((-5.0,-1.6),1.6,.25,'determined',dz=.0,k=2,p=dict(KNH,aL=(-1.25,-1.15,4.0),aR=(1.25,-1.15,4.0)))},livefx=[belt_('boy',knots=lambda q:2-int(min(.99,q)*3.6))],ok='CUT NONE HIDE SMALL AWAY',**CORE)),post=.55)
B('h09',('',up(KA((-6,-19,7),(-5,-20.4,7.6),(-1.4,0,7.4),None,24),{'boy':F0((-4.6,-1.8),1.8,H2,'closed',dz=.3,to=(-3.8,-1.8),k=2,p=dict(aL=(-2.0,-.6,6.0),aR=(2.0,-.6,6.0))),'dadup':F0((3.4,-1.4),1.6,-H2,'shocked',dz=.1,k=2,look='boy')},livefx=[scarf_([(-6.6,-1.4,4.4),(-10,0,2.4),(-15,2,-3),(-18,4,-12)],.5,.5,40),flower_(FLW),tumble_(SEA_[9:18])],**CORE)),
 ('that holds you',up(K('cu','boy',az=0,h=1.0,move='push',lens=44,rel=0),{'boy':F0((-3.8,-1.8),2.0,.2,'closed',dz=.2,k=2,p=dict(aL=(-2.0,-.6,6.0),aR=(2.0,-.6,6.0)))},**CORE)),post=1.1)
GRIPH=lambda q0=0:dict(boy=F0((-4.0,-1.6),1.8,H2,'amazed',dz=.05,k=0,p=dict(RCH,aR=(.25,-2.2,5.6),kR='relax'),look='dadup'),dadup=F0((.75,-1.75),1.5,-H2,'crying',dz=.05,k=0,p=dict(RCD,aL=(-.36,-1.7,5.4)),look='boy',touch=[dict(hand='L',who='boy',at='hand',side=1,off=(0,0,.17),on=(q0,1),t=.25)]))
B('h10',('',up(K(3.4,(-1.75,-1.8,7.2),az=0,h=.2,move='push',rel=0,lens=50,amt=.4),GRIPH(.1),ok='CUT NONE HIDE SMALL AWAY',**CORE)),
 ("there's a hand",up(K('ms',('boy','dadup'),az=0,h=.1,move='push',lens=34,rel=0),GRIPH(),livefx=[flower_(FLW)],**CORE)),post=1.4)
# ================================================================ i: down
HUGU=lambda fb='crying',ff='crying',z=1.4,**k:{'boy':F0((-1.25,-1.6),z+.9,H2,fb,dz=.1,k=2,look=(3,-7,8),p=dict(aL=(-1.1,-1.75,6.0),aR=(1.1,-1.75,6.0),kL='flat',kR='flat')),'dadup':F0((1.05,-1.8),z,-H2,ff,dz=.1,k=2,look=(-3,-7,8),p=dict(aL=(-1.1,-1.75,5.6),aR=(1.1,-1.75,5.6),kL='flat',kR='flat'))}
B('i01',('',up(KA((-1,-12.6,6.6),(-.6,-11.6,6.6),(-.1,-1.7,6.6),None,28),HUGU(),livefx=[flower_(FLW)],ok='HIDE AWAY',**CORE)),
 ('He sews in',up(KA((-5,-12,21),(-4,-11.4,22),(1.6,-.6,23.6),None,28),dict(dadup=F0((4.4,-3.4),16.4,2.4,'determined',dz=.2,k=2,look=(2,0,24),p=dict(aL=(-.7,-1.7,7.0),aR=(.6,-1.8,6.6),kL='flat',kR='pinch'))),livefx=[flower_(FLW,0)],ok='AWAY',**CORE)),
 ('A yellow one',up(K(7.,(2.0,-1.6,24.4),az=4,h=-1.6,move='push',rel=0,lens=42,amt=.4),{},livefx=[flower_(FLW,0),put('umbd',(2.0,-4.2),20.6,(40,0,0),1.0)],**CORE)),post=.5)
TW_=lambda fb='gentle',ff='loving',z=0.,dz=.2,**k:{'dadup':F0((.95,0),z,0.,ff,dz=dz,k=2,**{**dict(p=dict(aL=(-1.85,.35,5.3),kL='flat',dL=(-.8,-.4,0),aR=(1.7,-.6,7.0),kR='grip')),**k.get('d',{})}),'boy':F0((-1.25,-.35),z,0.,fb,dz=dz,k=2,**{**dict(p=dict(aL=(-1.2,-.9,4.9),aR=(.5,-1.2,5.0),kL='relax',kR='flat')),**k.get('b',{})})}
TB_=lambda n=2:[belt_('boy',3.05,knots=n)]
B('i02',('',up(KA((-6,-13,6),(-5,-12,5.8),(0,-1,5.8),None,28),TW_(),livefx=[flower_((0,2,19),0),*TB_(lambda q:min(2,int(q*3)))],**CORE)),
 ("And that's all",up(K(3.8,(-1.25,-1.0,3.6),az=-8,h=.3,move='push',rel=0,lens=48),TW_(),livefx=TB_(),ok='CUT NONE HIDE SMALL AWAY',**CORE)),
 ('This time, he says',up(K('mcu','dadup',az=-14,h=.0,move='push',lens=46,amt=.3),TW_('gentle','loving',d=dict(look=(-1,-4,5.6))),livefx=TB_(),ok='HIDE',**CORE)),
 ("one hand for you",up(KA((-1.0,-9.0,6.2),(-.7,-8.0,6.2),(-.1,-.2,6.0),None,32),TW_('tearful','loving'),livefx=TB_(),**CORE)),post=1.3)
B('i03',('',sq(KA((-5,14,33),(-4,15,34.6),(0,34,39.5),None,32),{},livefx=[BELL,RAINS(100)],mood='storm',clock=(16,53),alone=1)),post=.7)
B('i04',('',up(K('cu',('boy','dadup'),az=-6,h=.2,move='still',lens=38,rel=0),TW_('scared','determined'),livefx=TB_(),**CORE)),post=.55)
RAINT=lambda v=26.,n=30,s=1.4,seed=1:(lambda R_:(lambda T,s_,u,q,t:[T.P.t.put(k,M_((x,y,(z-v*w*u)%44-20),(a+u*w*160,b+u*w*120,a)),s*sz) for k,x,y,z,w,a,b,sz in R_]))([(('sock%d'%(i%6)) if i%3 else ('hat%d'%(i%6)),*xyz,.8+.05*(i%8),i*47.,i*31.,1.) for i,xyz in enumerate(np.random.default_rng(seed).uniform((-20,-6,-20),(20,18,24),(n,3)).tolist())])
B('i05',('',sky(KA((-10,-24,14),(-9,-24,10),(2,4,0),None,22),{},livefx=[RAINT(20,40,1.7),tumble_([('sofab',6,4,18,1.1),('matt',-8,6,24,1.1),('kite',-3,2,16,1.7),('kite',11,6,22,1.7)],fall=0.,g=16,floor=-90)],mood='gold',alone=1)),
 ("It's raining socks",sq(KA((-10,-23,2.6),(-9,-22.6,2.6),(0,2,9),None,22),{**CR_('amazed',(0,-4,20),8)},livefx=[RAINT(11,46,1.3,3)],mood='gold',clock=(16,54),alone=1)),post=.4)
FALLP=lambda z0,dz,**k:TW_('terror','determined',z0,dz,b=dict(shake=1.5,p=dict(aL=(-1.7,-.3,7.6),aR=(1.7,-.3,7.6),kL='open',kR='open',pitch=.25)),d=dict(p=dict(aL=(-1.85,.35,5.3),kL='flat',dL=(-.8,-.4,0),aR=(1.5,-.3,8.0),kR='grip',pitch=.25)))
B('i06',('',sky(KA((9,-13,26),(8,-12,25),(0,-1,-8),None,24),FALLP(4,-2),livefx=[*TB_(),RAINT(-22,26,1.4,5),flower_((0,2,24),0,.9,lambda q:.0)],mood='gold',alone=1)),
 ('and you scream',sky(dict(K('mcu',('boy','dadup'),az=8,h=-.6,move='push',lens=34,rel=0,k=1.2),roll=9),FALLP(0,0),livefx=[*TB_(),RAINT(-30,20,1.2,6)],mood='gold',alone=1)),
 ('And then, four hundred',sky(KA((-14,-44,5),(-12,-42,6),(0,2,15),None,25),TW_('amazed','happy',2,1.5),livefx=[*TB_(),flower_((0,2,22),0,1.,lambda q:(lambda x:1+2.2*(x-1)**3+1.2*(x-1)**2)(min(1,q*2.2)))],mood='gold',alone=1)),
 ('All at once',sky(KA((24,-30,24),(22,-31,24),(0,2,8),None,22),TW_('laughing','laughing',4,-.8),livefx=[*TB_(),flower_(lambda q:(0,2,24-.8*q),0)],mood='gold',alone=1)),post=.55)
B('i07',('',sky(KA((-26,-34,20),(-18,-38,16),(0,2,2),None,22),TW_('happy','happy',2,-3),livefx=[*TB_(),flower_(lambda q:(0,2,22-3*q),0),tumble_([('sock%d'%(i%6),-16+i*2.6,-6+i%5*4,14+(i*7)%18,1.3) for i in range(13)],up=-3.,spin=.5)],mood='gold',alone=1)),
 ('Slowly. Like',sky(K('ms',('boy','dadup'),az=-10,h=.2,move='push',lens=34,rel=0),TW_('content','warm',0,-.6),livefx=[*TB_(),tumble_([('sock%d'%(i%6),-7+i*2.2,2+i%3,4+(i*5)%9,1.1) for i in range(7)],up=-2.4,spin=.4)],mood='gold',alone=1)),post=.7)
SG=dict(mood='gold',clock=(16,56),alone=1)
CROW=lambda f='amazed',n=10:{k:P((-15+i*3.3,-13+2.2*(i%2)),.05*(i-4.5),f,look=(0,-6,22),bg=1) for i,k in enumerate(NAMES[:n])}
B('i08',('',sq(KA((-5,-29,3.0),(-4,-28.4,3.4),(0,-2,13),None,20),{k:{**v,'rot':PI_+v['rot']} for k,v in CROW().items()},livefx=[flower_(lambda q:(0,2,33-4*q),0,.8),put('matt',(-3,-4),0,(0,0,10),1.),put('matt',(5,-5),0,(0,0,-14),1.),tumble_([('sock%d'%(i%6),-16+i*3,-8+i%4*3,10+(i*7)%12,1.2) for i in range(11)],up=-2.6,spin=.5)],**SG)),
 ('With bedsheets',sq(KA((-9,-19,6),(-8,-18.4,6),(0,-9,4.4),None,25),{'aunty0':P((-4.6,-9),H2,'hopeful' if 0 else 'excited',look=(0,-6,20),p=A_(aL=(-.7,-1.8,4.8),aR=(.7,-1.8,4.8),kL='grip',kR='grip')),'worker':P((4.8,-9),-H2,'excited',look=(0,-6,20),p=A_(aL=(-.7,-1.8,4.8),aR=(.7,-1.8,4.8),kL='grip',kR='grip'))},livefx=[put('sheetb',(0,-9),5.6,(0,0,0),.84)],**SG)),
 ('And with one',sq(K('ms','groom',az=-12,h=.0,move='push',lens=34),dict(groom=P((8,-10),.2,'determined',look=(4,-8,24),hold=[('rodf','R','main',(0,0,0),1.1)],p=A_(aR=(.8,-1.2,6.2),aL=(-1.0,-.6,4.6)))),**SG)),post=.4)
LD=(0.,-10.)
LAND=lambda z,dz,fb='happy',ff='loving':{'dadup':F0((.95,-10.),z,0.,ff,dz=dz,k=2,p=dict(aL=(-1.85,.35,5.3),kL='flat',dL=(-.8,-.4,0),aR=(1.2,-.6,4.8),fL=(-.42,0,0),fR=(.42,0,0),uL=0,uR=0)),'boy':F0((-1.25,-10.35),z,0.,fb,dz=dz,k=2,p=dict(aL=(-1.2,-.9,4.9),aR=(.5,-1.2,5.0),kL='relax',kR='flat',fL=(-.42,0,0),fR=(.42,0,0),uL=0,uR=0))}
B('i09',('',sq(K(4.0,(0,-10.6,.9),az=-14,h=.6,move='push',rel=0,lens=42),LAND(1.8,-1.8),livefx=TB_(),ok='CUT NONE HIDE SMALL AWAY',**SG)),
 ('touch the ground',sq(KA((-9,-26,5),(-8.4,-25,5.2),(0,-8,6.6),None,24),{'dadup':P(LD,0,'tearful',look=(3,-18,6)),'boy':P((-2.6,-11.4),.2,'tearful',look='dadup'),**{k:v for k,v in {k:{**P((-14+i*4.2 if i<3 else 6+(i-3)*4.2,-6),0,'amazed',look=(0,-10,7)),'bg':1} for i,k in enumerate(NAMES[:6])}.items()}},livefx=[flower_((0,6,24),0,.8)],**SG)),post=1.2)
MF=lambda ff='nervous',fm='stern',**k:{'dadup':P((1.7,-10),-H2+.4,ff,**{**dict(look='mother'),**k.get('d',{})}),'mother':P((-2.2,-10.2),H2-.4,fm,**{**dict(look='dadup'),**k.get('m',{})})}
B('i10',('',sq(K('mws',('mother','dadup'),az=0,h=.1,move='push',lens=32,rel=0),MF(m=dict(p=A_(aL=(-1.25,-.3,4.5),aR=(1.25,-.3,4.5),kL='fist',kR='fist'))),**SG)),
 ('Four hundred',sq(K('mcu','mother',az=-22,h=.0,move='push',lens=44),MF(m=dict(yak=(0,1))),**SG)),
 ('And you couldn',sq(K('mcu','dadup',az=22,h=.0,move='push',lens=44),MF('embarrassed'),**SG)),post=.7)
HGM={'dadup':P((1.15,-10.0),-H2,'crying',look=(-4,-16,7),p=A_(cp=.06,aL=(-1.15,-1.75,5.6),aR=(1.15,-1.75,5.6),kL='flat',kR='flat',dL=(.7,-.7,0),dR=(-.7,-.7,0))),'mother':P((-1.1,-10.2),H2,'crying',look=(4,-16,7),p=A_(cp=.08,aL=(-1.15,-1.75,6.0),aR=(1.15,-1.75,6.0),kL='flat',kR='flat',dL=(.7,-.7,0),dR=(-.7,-.7,0)))}
B('i11',('',sq(K('mcu','dadup',az=16,h=.0,move='push',lens=46),MF('embarrassed',d=dict(yak=(0,.6))),**SG)),
 ('And then she holds',sq(KA((-3.6,-22,5.6),(-3.0,-21,5.6),(0,-10,5.6),None,28),HGM,ok='HIDE AWAY',**SG)),post=.95)
FAM={'mother':P((-2.6,-10.1),.3,'loving',look=(1,-20,6)),'dadup':P((.6,-9.2),0,'loving',look=(0,-12,5)),'boy':P((1.95,-12.0),-.1,'happy',look=(0,-22,7)),'sister':P((-.85,-12.9),.05,'happy',look=(0,-20,6))}
RNG=lambda n,z:[(.45+4.4*math.sin(a),-10.5-3.0*math.cos(a),z+.5*a/6.28) for a in np.linspace(.4,.4+n*TAU_,int(16*n)+1)]
TAU_=2*PI_
B('i12',('',sq(K('ms','grandma',az=-14,h=.2,move='push',lens=34),dict(grandma=P((6.4,-11),-.7,'loving',look=(1,-10,6),p=A_(aL=(-.8,-1.6,5.0),aR=(.8,-1.6,5.0),kL='grip',kR='grip'))),livefx=[scarf_([(4.4,-12.6,2.2),(5.2,-12.75,4.9),(6.6,-12.7,4.9),(7.6,-12.2,3),(10,-9,.6)],.36,.1,34,side=(0,.3,1)),put('scarfpile',(10.4,-8.4),0,(0,0,0),1.)],**SG)),
 ('And round your mom',sq(KA((-11,-22,6),(-8,-23,6),(0,-10,4.8),None,27),FAM,livefx=[scarf_(RNG(1.9,2.6),.40,.04,60,side=(0,0,1))],**SG)),
 ("It's long enough",sq(KA((-3,-30,9),(-4,-32,13),(0,-8,6.6),None,23),{**FAM,**{k:{**P((-16+i*3.6 if i<4 else 5.4+(i-4)*3.6,-5.4),0,'happy',look=(0,-10,6)),'bg':1} for i,k in enumerate(NAMES[:8])}},livefx=[scarf_(RNG(1.9,2.6),.40,.04,60,side=(0,0,1)),flower_((0,8,25),0,.8)],**SG)),post=1.3)
# ================================================================ j: after
B('j01',('',home(KA((-5.6,-6.4,6.4),(-6.0,-5.6,6.2),(-10.8,.2,4.8),None,30),dict(sister=P((-13,3.9),.1,'happy',seat=2.65,sc=1.16,look=(-11,0,4)),mother=P((-9,3.9),0,'warm',seat=2.65,look='sister')),livefx=[put('bowls',(-10.6,.4),4.1),put('plate',(-12.6,1.4),4.1)],clock=(16,44),alone=1)),
 ('And maths',klas(K('ms','boy',az=-8,h=.2,move='push',lens=34),dict(boy=P((-4.2,-4.2),PI_,'bored',seat=2.35,p=A_(cp=.05,aL=(-.95,-1.55,5.15),aR=(.95,-1.55,5.15),kL='flat',kR='flat'),look=(-1.5,12.6,8.4))),clock=(10,0),alone=1)),post=.5)
B('j02',('',lane(K('ms','sister',az=12,h=.4,move='push',lens=34),dict(sister=P((-4,2),.0,'suspicious' if 0 else 'serious',look=(-3.2,-.4,8),**UMB('umbd',3.6,.8))),alone=1)),
 ('Twice',lane(K('cu','sister',az=-6,h=.1,move='push',lens=46),dict(sister=P((-4,2),.0,'smug',look=(-3.2,-3,7))),alone=1)),post=.5)
WL=lambda x0,x1,**k:{'father':dict(W((x0+1.7,-4.6),(x1+1.7,-4.6),'warm',z=G,look='boy',hold=[('umbr','R','main',(0,0,0),1.1)],p=A_(aR=(.85,-.8,7.5),aL=(-1.9,.1,4.0),kL='grip'))),'boy':dict(W((x0-1.9,-4.9),(x1-1.9,-4.9),'happy',z=G,look='father',p=dict(aR=(1.55,.0,4.2),kR='relax')))}
LR_=dict(mood='grey',alone=1)
B('j03',('',lane(KA((-17,-13.6,4.4),(-13,-14,4.6),(-7,0,6.6),(-2,0,6.6),25),WL(-11,-6),livefx=[moving.rain((-26,14,-20,6),260,18)],**LR_)),
 ('You, and your dad',lane(K('mws',('boy','father'),az=-4,h=.0,move='follow',lens=30,rel=0),WL(-5,-.5),livefx=[moving.rain((-18,14,-18,4),220,17)],**LR_)),
 ('And he only ever',lane(K(3.6,(-1.6,-5.2,4.2),az=-6,h=.2,move='push',rel=0,lens=46),{'father':P((.3,-4.6),0,'warm',z=G,p=A_(aL=(-1.55,-.35,4.0),kL='grip',aR=(.8,-1.0,6.5))),'boy':P((-3.4,-4.9),0,'happy',z=G,p=A_(aR=(1.5,-.35,4.3),kR='relax',aL=(-1.1,-.3,4.0)))},livefx=[moving.rain((-14,10,-16,2),160,14)],ok='CUT NONE HIDE SMALL AWAY',**LR_)),post=.9)
B('j04',('',lane(KA((-9.6,1.4,6.2),(-8.8,2.0,6.1),(-4,8.0,5.6),None,30),dict(boy=P((-5.8,7.0),.1,'thoughtful',z=1.75,seat=.62,legs='tuck',look='father'),father=P((-2.4,7.0),-.1,'gentle',z=1.75,seat=.62,legs='tuck',look=(-5,0,8))),mood='night',alone=1)),
 ('On that first day',town(KA((7.0,4.4,8.2),(7.0,4.6,9.0),(10.6,8.2,17.4),(10.8,8.2,20),30),dict(father=DUP(11.4,3.4)),livefx=[RF_()],grade='memory',**RD)),
 ("Why didn't he",town(K('ms','father',az=-10,h=-.6,move='push',lens=34),dict(father=DUP(15.,2.0,'gentle')),grade='memory',**RD)),post=1.0)
B('j05',('',lane(K('mcu','father',az=-16,h=.0,move='push',lens=46,amt=.3),dict(father=P((-2.4,7.0),-.1,'loving',z=1.75,seat=.62,legs='tuck',look=(-5.8,6.4,8),yak=(0,.7))),mood='night',alone=1)),
 ('For as long',town(KA((12.4,3.4,6.4),(12.4,3.0,6.6),(12.6,30,48),None,42),dict(father=DUP(46,8.,at=(12.6,31))),livefx=[RF_()],ok='SMALL AWAY NONE',wide=1,grade='memory',**RD)),post=1.6)
B('j06',('',sq(KA((13.2,-17.4,4),(13.8,-16.4,4),(19.4,-4,4.8),None,25),dict(bellm=P((16.8,-9.4),.5,'proud',look=(18,-16,5),g='hips')),livefx=[put('pianog',PIANO,0.,(0,0,24),1.),*[string_((PIANO[0]+a,PIANO[1]+b,3.6),(PIANO[0]+a*2.1,PIANO[1]+b*2.4,.1),.02) for a,b in((-2.6,-2),(2.8,-1),(1.6,3),(-2.6,3))]],clock=(16,44),alone=1)),post=.45)
B('j07',('',up(KA((-9,-20,3),(-7.6,-18.6,3.6),(1,4,5),None,26),{},livefx=[cow_('cow1',(2,4),W__-.5,z=1.0,look='cam',f='tired',lean=.08),tumble_([('sofab',9,9,2.6,1.),('sock2',-5,2,5,1.3)],spin=.12)],**CORE)),
 ('is still missing',up(K(4.4,(-1.6,2.2,6.2),az=-24,h=.1,move='push',rel=0,lens=46),{},livefx=[cow_('cow1',(2,4),W__-.5,z=1.0,look='cam',f='tired',talk=(.55,.95))],**CORE)),pre=.3,post=2.2)
