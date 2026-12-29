"""What if gravity stopped for ten minutes every day? a hook, b how it works, c the first day, d one more, e last one, f the scarf, g up, h one arm's length, i down, j after"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
MUM=lambda at,z,**k:{'mother':F0(at,z,**k)}
# ================================================================ a
B('a01',('',sq(CLOCK(),{},**Q3)),
 ('at four forty-four',sq(KA((-8,-25,3.4),(-4,-25,4.0),(1,4,6),None,23),{**{k:dict(W(a,b,f)) for k,a,b,f in(('aunty0',(-9,-8),(-3,-9),'gentle'),('uncle0',(9,-6),(2,-7),'neutral'),('kidA',(-2,-14),(4,-13),'happy'),('worker',(13,-1),(9,-6),'neutral'))},'lover':P((-7,-2),.3,'happy',bg=1)},**Q3)),
 ('gravity just',sq(KA((-5,-25,4.6),(-5,-26,9.0),(0,4,8),(0,6,13),20),floaters(3,8,(1.2,3.2),(-15,17,-9,3),dz=11,fs=('amazed','surprised','laughing')),livefx=[tumble_([(n,x,y,.8+i*.25,s) for i,(n,x,y,z,s) in enumerate(STUFF)],up=3.2)],**Q4)),post=.35)
SOUP=[('soupball',-10.6+.75*math.cos(i*1.9),-.6+.6*math.sin(i*2.3),6.0+.45*i,.8+.12*(i%3)) for i in range(7)]
B('a02',('',home(KA((-5.4,-6.6,6.6),(-6.0,-5.4,6.9),(-10.6,0,6.7),None,31),dict(sister=F0((-13.4,.6),2.3,.9,'excited',dz=.6,look=(-10.6,-.6,7))),livefx=[tumble_(SOUP,up=.5),tumble_([('plate',-9.4,.6,5.2,1.),('plate',-12.0,-1.,5.6,1.)],up=.4)],clock=(16,44),alone=1)),
 ('Your cow leaves',yard(KA((-9,-19,2.6),(-7,-18,2.8),(2,2,7),(2,2,11),24),{},livefx=[cow_('cow0',(2,2),.35,z=lambda q:.4+7*q,look='cam',f='shocked',lean=.12),cow_('cow1',(15,9),2.4,z=lambda q:3+7*q,look=(0,0,10),f='calm',lean=-.1),string_((2,-1,0),lambda q:(2,1.8,4+7*q))],alone=1)),
 ('And your grandma',home(KA((-1.6,-8.4,6.0),(-.6,-7.4,6.6),(5.0,2.4,6.6),None,30),dict(grandma=dict(F0((5.0,2.0),2.6,-.2,'content',dz=1.1,k=2,look=(4.4,0,8)),**KNIT)),livefx=[tumble_([('sofab',8.8,4.6,2.6,.8)],up=.5,spin=.15)],clock=(16,45),alone=1)),post=.4)
B('a03',('',sq(SQW(),floaters(5,9,(6,17)),livefx=[tumble_(STUFF),put('pianog',PIANO,9,(12,8,20))],**Q4)),
 ('Never nine',sq(CLOCK(44),{},clock=(16,53),alone=1)),post=.5)
FALL=[(n,x,y,z+3,s) for n,x,y,z,s in STUFF]
B('a04',('',sq(KA((-12,-24,2.6),(-11,-23.4,2.6),(3,2,11),None,21),dict(boy=P((-6,-9),PI_*.85,'nervous',look=(6,2,15))),livefx=[tumble_(FALL),put('pianog',PIANO,14,(20,10,30))],**Q5)),
 ('comes down',sq(KA((16.4,-16.4,2.4),(16.8,-15.4,2.4),(20,-3,5.0),None,24),{},livefx=[tumble_([('pianog',*PIANO,13,1.)],fall=.05,spin=.10,g=40),tumble_([('hat0',9,-7,11,1.1),('sofab',29,2,15,1.),('hat2',11,-3,9,1.1),('sock1',18,-8,8,1.2)],fall=.1,g=30),fx.dustcloud((20,-4,.4),.85,2.2,'#D9C4A0')],**Q5)),post=.6)
B('a05',('',sq(KA((13,-20,5.4),(9,-20,6.0),(-3,-2,6.6),None,25),dict(uncle0=F0((-5,-5),4.6,.5,'neutral',dz=.2,k=2,look=(-3,-9,8),p=dict(aL=(-.8,-1.4,5.2),aR=(.8,-1.4,5.2),kL='grip',kR='grip')),aunty1=F0((3,-3),3.4,-.4,'gentle',dz=.3,look='uncle0'),**{k:v for k,v in floaters(9,5,(9,17)).items() if k not in('uncle0','aunty1')}),livefx=[tumble_(STUFF[2:6])],**Q4)),
 ("But there's a line",sq(KA((-3,-12,9),(-2,-10,22),(2,10,24),(2,16,60),21),{},livefx=[tumble_([('hat2',4,8,26,1.2),('sock3',-3,10,31,1.3),('umb1',9,12,34,1.2),('balr',-6,14,40,1.4)],up=2.2)],**Q4)),
 ('And whatever',up(KA((4,-20,-1.),(3,-18.6,2.6),(0,6,6),None,24),{},livefx=[tumble_([('hat2',-3,0,-1.5,1.4),('sock3',4,2,-3,1.5),('balr',7,8,-2,1.5)],up=2.6),umbrellas_([('umb1',0,5,1.,1.3)],up=2.4)],**CORE)),post=.55)
B('a06',('',town(KA((13.4,-2.4,3.4),(13.8,-3.4,4.4),(9.2,9.6,7.4),(9.6,9.6,13),27),dict(father=F0((10.2,8.6),3.4,-.5,'warm',dz=6.5,look=(8,9,6),p=dict(aR=(.75,-.6,7.6),kR='grip'),hold=[('umbr','R','main',(0,0,0),1.)])),livefx=[rainstop_((9,6))],grade='memory',**RD)),
 ('And every day since',lane(KA((-13,-9,7),(-12,-8,5.4),(-5,3,7.4),(-7,3,3.4),27),{},livefx=[fly_('pplane',(4,-3,16),(-8.4,3.0,1.0),0,1,1.25)],**CORE)),
 ('With two words',lane(K(3.0,(-8.6,2.6,.7),az=-14,h=2.0,move='push',rel=0,lens=42),{},livefx=[put('pplane',(-8.6,2.6),.42,(8,-6,30),1.25)],**CORE)),post=.8)
# ================================================================ b
B('b01',('',sq(K('ms','boy',az=20,h=.1,move='push',lens=32,k=1.12,dz=.6),dict(boy=P((-6,-12),.3,'nervous',look=(3,10,24)),**crowd(['aunty0','uncle1','stu5','worker'],(-20,14,-6,0),4,0.,.9,D=2,v=(6,8))),**Q3)),
 ("there's a bell",sq(KA((-5,14,33),(-3,16,35),(0,34,39.5),None,30),{},livefx=[BELL,bird_('pigeon0',(-2.3,30.2),S__,z=36.45,look='cam',f='shocked',shake=2,talk=1)],**Q3)),
 ('You have one',sq(KA((22,-22,3.6),(16,-21,3.6),(-2,0,5.4),None,24),{k:dict(W(a,b,'panicked',mv='run')) for k,a,b in(('aunty1',(-14,-8),(-3,-9)),('uncle0',(8,-10),(-3,-12)),('kidA',(-4,-14),(6,-13)),('stu2',(14,-6),(4,-4)),('worker',(-9,-2),(-16,-5)))},**Q3)),post=.35)
B('b02',('',home(K('ms','mother',az=10,h=.2,move='push',lens=34),dict(mother=P((-6.6,4.2),.3,'determined',look=(-4,2,8),hold=[('pan','R','main',(0,0,0),1.)],p=A_(aR=(1.1,-1.1,7.0),aL=(-1.0,-.8,4.8)),beat=[(.4,dict(aR=(1.2,-.8,7.9)))])),clock=(16,43),alone=1)),
 ('Cats in',foy(K(3.4,(-1.0,1.2,2.2),az=-10,h=.4,move='push',rel=0,lens=42),{},livefx=[hdoor_(0),put('basketb',(-1.0,1.0),.1,(0,0,0),1.7),cat_('madam',(-1.0,1.1),S__,z=1.0,look='cam',f='angry',talk=(.4,.9))],mood='day',clock=(16,43),alone=1)),
 ('Babies in',lane(K('ms','lass',az=-14,h=.3,move='push',lens=34),dict(lass=P((-9,2.4),.2,'happy',look=(-7.4,-.4,6)),babe=F0((-6.9,-.6),4.4,.1,'excited',dz=.5,k=2)),livefx=[string_((-8.2,1.4,5.0),(-7.2,-.3,5.2),.2)],alone=1)),
 ('And every cow',yard(KA((-13,-15,5),(-12,-14.4,5),(1,0,4.6),None,25),dict(worker=P((-2.4,-2.6),.8,'concentrating',look=(1,0,4),p=A_(cp=.2,aL=(-.4,-1.7,4.6),aR=(.6,-1.8,4.8),kL='pinch',kR='pinch'))),livefx=[cow_('cow1',(2.6,1.0),-2.2,look='cam',f='tired'),cow_('cow4',(11,6),-2.0,look='cam'),cow_('cow2',(-12,9),-.9,look=(0,-2,4)),string_((-2.0,-3.2,4.4),(1.0,-.6,4.0),.4),string_((11,2,0),(9.6,4.6,4),.3)],alone=1)),post=.4)
B('b03',('',sq(K('cu','boy',az=-8,h=-.2,move='still',lens=44),dict(boy=P((-6,-12),.0,'scared',look=(2,-20,12))),**Q3)),
 ('And the whole',sq(KA((-10,-27,2.8),(-8,-28,8),(0,2,6),(0,8,14),21),floaters(12,10,(.6,2.6),(-17,17,-10,6),dz=12),livefx=[tumble_([(n,x,y,.7+.2*i,s) for i,(n,x,y,z,s) in enumerate(STUFF)],up=3.6),tumble_([('pianog',*PIANO,.4,1.)],up=2.6,spin=.12)],**Q4)),post=.45)
CEIL=lambda x,y,k_,f,rot=0.,**k:P((x,y),rot,f,z=13.6,noblob=1,p=dict(roll=PI_,aL=(-1.0,-1.3,4.9),aR=(1.0,-1.3,4.9),kL='flat',kR='relax',_arms=1),**k)
B('b04',('',klas(KA((-2,-15.6,3.2),(-1,-14,3.8),(-1,2,9.6),None,20),dict(teach=CEIL(-1.5,8.6,0,'stern'),stu0=CEIL(-7,1,0,'bored',PI_),stu1=CEIL(-1,.4,0,'confused',PI_),stu2=CEIL(5,1.4,0,'sleepy',PI_),stu5=CEIL(-4,-5,0,'neutral',PI_),stu8=CEIL(3,-4.6,0,'curious',PI_)),livefx=[tumble_([('book',-5,-2,6,1.2),('pen',2,1,5,1.6),('book',4,4,5.4,1.2),('satchel',8,-3,4.6,1.),('pen',-8,3,7,1.6)])],clock=(16,46),ok='AWAY CUT')),
 ("It isn't",klas(KA((-3.6,-6.4,6.4),(-3.0,-5.6,6.6),(-1.2,2,7.0),None,30),dict(boy=CEIL(-1.4,1.0,0,'confused',.2,look=(-2,-6,7))),clock=(16,46),alone=1,ok='CUT AWAY')),post=.45)
BL_=lambda T,s,u,q,t:T.P.t.put('football',M_((-9+18*q,3+2*math.sin(q*5),7+9*math.sin(q*2.4)),(t*300,t*200,0)),1.25)
B('b05',('',yard(KA((-16,-20,5),(-13,-20.6,7),(1,4,9.6),None,23),dict(stu2=F0((-7,1),5.4,1.2,'excited',pitch=-.7,dz=1.4,k=1),stu4=F0((2,4),11,-1.0,'determined',pitch=.6,roll=.9,dz=-1.,k=1),stu6=F0((9,0),4.,-1.4,'laughing',pitch=-.5,dz=2.,k=2),sporty=F0((-1,8),16,.3,'shocked',roll=2.6,dz=1)),livefx=[BL_],alone=1)),
 ('The goalkeeper',yard(KA((-6,-10,4),(-5,-10,4.4),(3,14,26),(3,16,33),25),dict(guard=F0((3,16),30,.2,'panicked',dz=5,k=2,roll=.4,look=(0,-10,8))),alone=1,ok='SMALL',wide=1)),post=.5)
BR_,GR_=(-2.4,-9.),(2.4,-9.)
B('b06',('',sq(K('mws',('bride','groom'),az=0,h=.1,move='push',lens=32,rel=0),dict(bride=P(BR_,H2-.45,'loving',look='groom'),groom=P(GR_,-H2+.45,'loving',look='bride'),mayor=P((0,-6.4),0,'proud',look=(0,-14,6))),**Q3)),
 ('And then she leaves',sq(KA((-7,-23,3.4),(-6,-23,4.4),(.2,-8,6),(.2,-8,9.6),25),dict(bride=F0(BR_,1.,.5,'happy',dz=9.,k=2,look=(2,-9,5)),groom=P(GR_,-H2,'shocked',look='bride',p=A_(aL=(-1.4,-1.5,7.2),aR=(1.2,-1.5,7.2),kL='open',kR='open')),mayor=P((0,-6.4),0,'shocked',look='bride')),livefx=[tumble_([('hat3',4,-8,3,1.1)],up=3)],**Q4)),
 ('The groom gets',sq(KA((9.6,-22,4.4),(8.8,-21.4,4.8),(-1,-8,9.0),None,24),dict(bride=F0((-5.4,-7),10.,.6,'laughing',dz=-1.6,k=0,look='groom'),groom=P((3.4,-9),-H2+.4,'determined',look='bride',hold=[('rodf','R','main',(0,-34,0),1.1)],p=A_(aR=(.5,-1.5,6.0),aL=(-.6,-1.6,5.2),kL='grip',cp=-.12))),livefx=[string_((-.6,-10.6,11.4),lambda q:(-4.8,-7.6,14.6-1.6*q),.25)],**Q4)),post=.45)
B('b07',('',sq(K('ms','stiff',az=-12,h=.1,move='push',lens=36),dict(stiff=P((-9,-14),.2,'embarrassed',look=(-14,-20,6)),aunty0=P((-4.6,-13),-.5,'embarrassed',look=(2,-20,8))),**Q5)),post=.75)
B('b08',('',sq(KA((-5,15,34),(-4,16,35),(0,34,39.5),None,34),{},livefx=[BELL,bird_('pigeon0',(2.3,30.2),S__,z=36.45,look='cam',f='angry',talk=1,shake=2)],clock=(16,53),alone=1)),
 ('You find a mattress',sq(KA((-14,-22,4),(-10,-22,4),(0,-6,3.4),None,25),{**{k:dict(W(a,b,'panicked',mv='run')) for k,a,b in(('uncle0',(-12,-8),(-3,-8)),('aunty1',(12,-10),(5,-10)),('kidA',(-8,-14),(0,-13)))}},livefx=[put('matt',(-1,-7.4),0.,(0,0,8),1.),put('matt',(8,-9),0.,(0,0,-12),1.),put('matt',(1.4,-13),0.,(0,0,30),.9)],clock=(16,53),alone=1)),post=.3)
B('b09',('',sq(K('cu','uncle0',az=-14,h=.6,move='push',lens=42),dict(uncle0=P((-2,-8),.2,'nervous',z=.9,look=(4,-12,20))),livefx=[put('matt',(-1,-7.4),0.,(0,0,8),1.)],**Q5)),
 ('The hats come',sq(KA((-11,-23,2.4),(-10,-22.6,2.4),(2,-2,5),None,23),{k:P(a,r,'scared',look=(a[0],a[1]-6,14),p=A_(cp=.3,aL=(-.7,-.5,8.0),aR=(.7,-.5,8.0),kL='flat',kR='flat')) for k,a,r in(('aunty1',(6,-10),-.2),('kidA',(-4,-12),.3),('stu2',(12,-8),0.))},livefx=[tumble_([('hat%d'%(i%6),-14+i*3.1,-12+(i*7)%13,9+(i*5)%9,1.15) for i in range(11)],fall=.0,g=26)],**Q5)),
 ('The cows come',sq(KA((-13,-20,3.0),(-12,-19.4,3.0),(-1,-3,5),None,24),{},livefx=[cow_('cow0',(-3,-5),.6,z=lambda q:max(0,13-34*q*q)+(0 if q<.62 else .5*abs(math.sin((q-.62)*14))*math.exp(-5*(q-.62))),look='cam',f='shocked'),cow_('cow3',(8,0),2.6,z=lambda q:max(0,18-34*q*q),look='cam',f='tired'),fx.dustcloud((-3,-5,.3),.9,1.6,'#D9C4A0')],**Q5)),
 ('Mister Bell',sq(KA((13.8,-17.6,3.6),(14.4,-16.6,3.8),(19.4,-3,6),None,24),dict(bellm=P((14.2,-9.8),2.6,'unimpressed',look=(20,-3,9),p=A_(aL=(-1.1,-.4,4.2),aR=(1.1,-.4,4.2)))),livefx=[tumble_([('pianog',*PIANO,17,1.)],fall=.25,spin=.06,g=34),fx.dustcloud((20,-4,.4),1.2,2.4,'#D9C4A0')],**Q5)),
 ('He still hasn',sq(K('mcu','bellm',az=-20,h=.0,move='push',lens=42),dict(bellm=P((17.0,-9.6),.1,'embarrassed',look=(15,-17,6),p=A_(aL=(-1.3,-1.2,5.4),aR=(1.3,-1.2,5.4),kL='open',kR='open',dL=(-.6,-.6,.4),dR=(.6,-.6,.4)))),livefx=[put('pianog',PIANO,0.,(0,0,24),1.)],**Q5)),post=.5)
B('b10',('',yard(K('ms','stiff',az=-10,h=.0,move='push',lens=34),dict(stiff=P((-3,-4),.1,'bored',look=(1,-12,7),p=A_(aR=(.8,-1.2,5.6),kR='fist',aL=(-1.1,-.4,4.2)))),livefx=[string_((-2.2,-5.0,5.7),(4,1,18),-.3)],alone=1)),
 ("hasn't subscribed",yard(KA((-8,-12,3),(-7.6,-12,3.4),(5,3,15),None,27),{},livefx=[cow_('cow1',(4.6,3),-.9,z=lambda q:12+1.5*q,look='cam',f='shocked',talk=(.3,.9)),string_((-2,-5,5),lambda q:(4,1.4,15+1.5*q),-.2)],alone=1)),post=.5)
# ================================================================ c
B('c01',('',sq(SQH(),floaters(21,9,(6,16)),livefx=[tumble_(STUFF)],clock=(16,46),alone=1)),
 ('Everybody, except',home(KA((-6,-10.2,5.6),(-4,-9.6,4.6),(5,1.4,3.4),None,27),dict(boy=P((4.6,1.6),0,'scared',seat=.62,legs='cross',look=(3,-6,4),p=A_(cp=.25,aL=(-1.0,-1.2,3.0),aR=(1.0,-1.2,3.0)))),livefx=[put('ktable',(4.6,1.6),0.),tumble_([('plate',1.4,.2,8.4,1.),('cup',7.8,1.0,8.8,1.),('glass',4.4,.0,9.4,1.)],up=.2)],clock=(16,46),alone=1,ok='HIDE CUT')),post=.5)
UT=lambda f='scared',**k:{'boy':P((3.4,1.0),.15,f,**{**dict(seat=.62,legs='cross',look=(3,-6,3.4),p=A_(cp=.22,aL=(-1.75,-.55,3.4),aR=(-1.0,-1.25,4.2),kL='grip',kR='grip')),**k})}
KT=put('ktable',(5.8,1.6),0.); BO=onfeet('boot','boy',.70)
B('c02',('',home(KA((-1.2,-6.6,4.2),(-.2,-5.8,3.9),(3.6,1.0,3.4),None,32),UT(),livefx=[KT,BO],clock=(16,47),alone=1,ok='HIDE CUT')),
 ("You're wearing",home(K(5.6,(3.4,-.9,1.3),az=-16,h=1.4,move='push',rel=0,lens=40),UT(),livefx=[KT,BO],clock=(16,47),alone=1,ok='CUT NONE HIDE SMALL AWAY')),
 ('And you hold',home(K('mcu','boy',az=14,h=-.1,move='push',lens=40),UT('worried',shake=.5),livefx=[KT,BO],clock=(16,47),alone=1,ok='HIDE')),post=.5)
B('c03',('',home(K('cu','boy',az=6,h=.0,move='push',lens=46,amt=.4),UT('nostalgic'),livefx=[KT],clock=(16,48),alone=1,ok='HIDE')),
 ('There was no bell',town(KA((-22,-14,9),(-16,-13.4,7),(4,8,6),None,24),{},livefx=[RAINF(-4,0,260)],**RD)),post=.6)
WK=lambda x0,x1,**k:{'father':dict(W((x0+1.5,10.4),(x1+1.5,10.4),'happy',z=G,look=(x1-2,9,6),hold=[('umbr','R','main',(0,0,0),1.1)],p=A_(aR=(.85,-.8,7.5),aL=(-1.2,-.3,4.1)))),'boy':dict(W((x0-1.6,10.2),(x1-1.6,10.2),'happy',z=G,look='father'),sc=.9)}
B('c04',('',town(K('mws',('boy','father'),az=-6,h=.0,move='follow',lens=30,rel=0),WK(-5.6,.6),livefx=[RAINF(-6,6,230)],**RD)),
 ('and a big red',town(KA((-1,-4.4,3.0),(0,-4.0,3.2),(4.0,10.2,7.4),None,28),WK(-.4,3.4),livefx=[RAINF(3,6,230)],**RD)),post=.5)
RF_=lambda on=-9.,fall=None,n=270:rainstop_((6,5),n,14,12,on=on)
B('c05',('',town(K('cu','boy',az=14,h=.0,move='push',lens=44),dict(boy=P((4.4,8.8),-.1,'curious',sc=.9,z=G,look=(5,2,8))),livefx=[RF_(1.1)],**RD)),
 ('Not up in',town(KA((-4,-8,5),(-2,-7,5),(5,8,7),None,25),dict(boy=P((3.6,8.8),.1,'amazed',sc=.9,z=G,look=(4,2,7)),father=P((6.6,9.4),-.2,'surprised',z=G,look=(4,2,9),hold=[('umbr','R','main',(0,0,0),1.1)],p=A_(aR=(.65,-1.1,6.2),aL=(-1.1,-.5,4.3)))),livefx=[RF_()],**RD)),
 ('Right in front',town(K('xcu','boy',az=20,h=.1,move='push',lens=60),dict(boy=P((4.4,8.8),.3,'amazed',sc=.9,z=G,look=(4.8,6.6,6.4))),livefx=[RF_(),put('wdrop',(4.75,7.1),6.2,(0,0,0),3.2),put('wdrop',(5.2,7.3),6.9,(0,0,0),2.2)],ok='CUT',**RD)),post=.6)
B('c06',('',town(K(4.2,(3.9,8.6,1.2),az=-20,h=.6,move='push',rel=0,lens=40),dict(boy=dict(P((3.9,8.8),.2,'amazed',sc=.9,z=G),zto=2.4,noblob=1)),livefx=[RF_()],ok='CUT NONE HIDE SMALL AWAY',**RD)),
 ('You laughed',town(K('ms','boy',az=10,h=-.4,move='push',lens=34),dict(boy=F0((3.9,8.8),2.2,.2,'laughing',dz=1.0,sc=.9,k=2)),livefx=[RF_()],**RD)),
 ("Your dad didn't",town(K('cu','father',az=-10,h=.0,move='push',lens=46,amt=.5),dict(father=F0((7.2,9.2),1.6,-.3,'terror',dz=.6,look=(3.6,8,8))),livefx=[RF_()],**RD)),post=.5)
TIE=lambda f='determined',**k:F0((9.7,8.2),1.0,2.0-PI_*.5+.1,f,**{**dict(dz=.0,look=(7.4,8.8,6),p=dict(aL=(-.55,-1.95,5.2),aR=(.5,-1.95,5.0),kL='pinch',kR='pinch')),**k})
BP_=lambda f='surprised',**k:F0((7.1,8.9),1.0,.35,f,sc=.9,k=2,**{**dict(dz=0.,look='father'),**k})
B('c07',('',town(KA((-2,-6,5),(0,-4,5),(7.6,9,6),None,28),dict(father=dict(F0((10.6,8.4),1.4,-1.3,'panicked',dz=-.2,look='boy',p=dict(aL=(-.6,-2.0,5.6),aR=(.6,-2.0,5.6)))),boy=BP_('confused')),livefx=[RF_(),scarf_([(9.2,8.0,6.6),(8.4,7.6,5.8),(7.2,7.8,5.2)],.36,.2,20)],**RD)),
 ('One knot',town(KA((3.6,1.0,5.8),(4.0,1.6,5.6),(7.7,8.8,5.0),None,34),dict(boy=BP_(),father=TIE()),livefx=[RF_(),belt_('boy',3.05,knots=lambda q:min(3,1+int(q*3)))],**RD)),
 ('Three',town(K(3.2,(7.0,8.0,4.2),az=-16,h=.1,move='push',rel=0,lens=48),dict(boy=BP_()),livefx=[RF_(),belt_('boy',3.05)],ok='CUT NONE HIDE SMALL AWAY',**RD)),post=.45)
B('c08',('',town(KA((13.6,1.6,7.4),(13.0,2.2,7.8),(9.4,8.8,6.6),None,34),dict(boy=BP_(),father=TIE('worried')),livefx=[RF_(),belt_('boy',3.05)],**RD)),
 ('he needed both',town(K('mcu','boy',az=30,h=.3,move='push',lens=40),dict(boy=BP_('scared',look=(11,7,9))),livefx=[RF_(),belt_('boy',3.05)],**RD)),post=.95)
DUP=lambda z,dz,f='warm',at=(10.4,8.2),**k:F0(at,z,-.5,f,dz=dz,**{**dict(look='boy',hold=[('umbr','R','main',(0,0,0),1.1)],p=dict(aR=(.75,-.6,7.7),kR='grip',aL=(-1.5,-1.0,5.2)),k=2),**k})
B('c09',('',town(KA((-1.6,-7.0,3.4),(-1.2,-7.4,4.4),(8.6,8.6,8.0),(8.9,8.6,10.6),27),dict(boy=BP_('scared'),father=DUP(2.6,4.6)),livefx=[RF_(),belt_('boy',3.05)],**RD)),
 ('With the red',town(KA((7.0,4.4,8.2),(7.0,4.6,9.0),(10.6,8.2,17.4),(10.8,8.2,20),30),dict(father=DUP(11.4,3.4)),livefx=[RF_()],**RD)),
 ('And he smiled',town(K('mcu','father',az=-6,h=-.8,move='push',lens=44,amt=.4),dict(father=DUP(17.,1.6,'gentle',look=(8,2,16))),livefx=[umbrellas_([])],**RD)),
 ('so that you',town(K('cu','boy',az=10,h=.6,move='push',lens=46),dict(boy=BP_('tearful',look=(10,2,22))),livefx=[RF_(),belt_('boy',3.05)],**RD)),post=.9)
SK_=lambda z0,z1,s0,s1:(lambda T,s,u,q,t:None)
B('c10',('',town(KA((12.4,3.6,6.4),(12.4,3.4,6.4),(12,22,34),None,34),dict(father=DUP(30,7.,at=(12,24))),livefx=[RF_()],ok='SMALL AWAY',wide=1,**RD)),
 ('And smaller',town(KA((12.4,3.4,6.4),(12.4,3.2,6.4),(13,34,58),None,34),dict(father=DUP(58,9.,at=(13,36))),ok='SMALL AWAY NONE',wide=1,**RD)),
 ('And then he was only a dot',town(KA((6.4,-3.0,4.6),(6.0,-5.6,5.0),(7.6,9,8),(7.6,9,11),24),dict(boy=BP_('sad',look=(9,14,40),dz=0.)),livefx=[RF_(),belt_('boy',3.05)],ok='AWAY',**RD)),post=1.0)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots2.py')).read())
START=0; END=T[0]; KEY=set(); HITS=[]
