"""What if you could hear what animals really say? Every shot. a hook, b the bowl, c the loudest city, d Mia, e the silence, f who are you waiting for, g the count, h zero, i the mill, j us or them, k nine o'clock"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
# ================================================================ a: the hook
HOWL=[dog_('stray0',(-9,-1.5),.5,look=(-2,4,40),talk=1,f='shocked'),dog_('stray1',(-3.5,3.4),1.1,look=(4,2,44),talk=1,f='shocked'),dog_('stray2',(5.6,-2.4),2.4,look=(0,6,44),talk=1,f='shocked'),dog_('stray3',(13,3.6),2.9,look=(6,2,44),talk=1),dog_('stray4',(1.6,-6.6),1.4,look=(3,6,40),talk=1),dog_('stray5',(-17,4),-.2,look=(-9,0,44),talk=1)]
T3=dict(mood='night',alone=1)
B('a01',('',tn(KA((-30,-13,21),(-23,-14.5,3.0),(-2,3,9),(-1,0,3.6),22),{},livefx=HOWL,**T3)),
 ('every dog in',tn(KA((-6.6,-7.4,1.2),(-6.2,-6.4,1.4),(-9,-1.4,4.0),None,30),{},livefx=HOWL[:2]+HOWL[5:],**T3)),
 ('started to scream',tn(KA((2.0,-6.8,1.1),(3.2,-6.2,1.1),(6.0,-2.0,4.2),None,26),{},livefx=HOWL[2:4],**T3)),
 ('And tonight',den(KA((-2.8,-3.4,4.2),(-1.6,-1.6,4.9),(1.9,3.6,6.0),None,32),dict(boy=P(BED,-.35,'asleep',seat=2.55,look=(0,-6,4),beat=[(.10,dict(f='shocked',cp=-.10,kL='open',kR='open',aL=(-1.4,-1.0,4.6),aR=(1.4,-1.0,4.6),dur=.18))])),**NIG())),
 ('you understood',den(K('cu','boy',az=8,h=.0,move='push',lens=44,amt=.55),dict(boy=P(BED,-.35,'terror',seat=2.55,look=(-6,-3,6))),**NIG())),post=.5)
B('a02',('',tn(K(2.6,(-3.1,3.9,5.0),az=24,h=-.9,move='push',rel=0,lens=46),{},livefx=[dog_('stray1',(-3.5,3.4),-H2+.5,look='cam',talk=1,f='angry')],**T3)),
 (.34,tn(K(3.2,(6.,-2.2,5.2),az=-20,h=-1.,move='push',rel=0,lens=46),{},livefx=[dog_('stray2',(5.6,-2.4),-H2-.4,look='cam',talk=1,f='angry')],**T3)),
 ('Six',FO(KA((.1,.2,3.6),(.1,1.0,3.7),(.2,6,3.6),None,48),{},bis((.2,7.0),S__,look='cam',talk=(.15,.6),f='sad'),m='night',h=(3,0))),post=.75)
B('a03',('',tn(KA((26,-8.6,14),(17,-8,9),(-6,3,5),None,24),{},livefx=[dog_('stray3',(4,-1),1.8,look=(0,8,40),talk=1),dog_('stray0',(-6,2),.6,look=(0,8,40),talk=1),cat((9.,-9.4),2.6,z=G,look='cam')],**T3)),
 ("it's five",tn(K(2.6,(9.2,-9.6,3.9),az=-30,h=.1,move='push',rel=0,lens=50),{},livefx=[cat((9.2,-9.4),-H2-.5,z=G,look='cam',lid=[(0,1.),(.3,.02)])],**T3)),post=.6)
WIR=wire_(-26,12,-3.,14.6); PZ_=lambda x:WIR.z(x)-.02
pig=lambda i,x,r,**k:bird_('pigeon%d'%i,(x,-3.),r,z=PZ_(x),pose='stand',**k)
BOYC=dict(aL=(-1.2,-.4,4.2),aR=(1.2,-.4,4.2),_arms=1)
B('a04',('',town(KA((-9.0,-12.4,9.4),(-7.0,-9.6,12.6),(-4.4,-2.4,12.2),(-4.2,-3,15.6),30),{},livefx=[WIR,pig(0,-5.8,-H2+.7,look=[(0,(-3,-3,16)),(.5,(4,-9,3))],talk=1),pig(1,-2.7,-H2-.7,look=(-5,-3,16),talk=(.5,1),f='sly')],alone=1)),
 ('The pigeons are',town(K(4.2,(-4.2,-3,15.9),az=0,h=.2,move='push',rel=0,lens=50),{},livefx=[WIR,pig(0,-5.8,E_+.05,look=(-2,-7,16.4),talk=(0,.5),f='sly'),pig(1,-2.7,W__,look=(-6,-7,16.2),talk=(.5,1.),f='shocked')],alone=1)),
 ('The cow has',riv(KA((3.2,-1.0,5.0),(2.0,-2.2,5.2),(-1.6,-8.0,5.7),None,28),{},livefx=meadow(talk=1,look='cam',f='angry'),alone=1)),
 ("And your neighbour",town(KA((-6.2,-8.0,6.2),(-7.4,-9.8,6.9),(-9.4,-14.4,7.9),None,34),{},livefx=[WALL,cw(look='cam',talk=(.1,.8),f='sly')],alone=1)),post=.4)
T8=lambda f,**k:P((-1.5,9.4),0,f,**{**dict(look='boy',p=dict(aR=(1.35,-1.45,5.5),kR='open',_arms=1)),**k})
B('a05',('',FO(K('cu','boy',az=-14,h=.0,move='push',lens=46),SIT('worried',rot=.5,at=(-1,2),look=(1,-6,5)),m='lamp')),
 ('Every time you',town(K('ms','boy',az=30,h=.1,move='orbit',lens=32),dict(boy=P((-2,-10.),-.3,'happy',z=G,look=(0,-13,1.6),talk='lively',yak=(0,1))),livefx=[bird_('sparrow',(-.2,-12.0),2.2,z=G,look='boy',talk=1)],alone=1)),
 ('First your teacher',klas(K('mcu','teach',az=-10,h=.0,move='push',lens=40),dict(teach=T8('stern',yak=(0,1)),**pupil('boy',1,0,'confused')),clock=(9,40),grade='memory')),
 ('Then your best',town(K('mcu','best',az=12,h=.0,move='push',lens=42),dict(best=P((3,-10),-.2,'happy',z=G,look=(1,-16,6),talk='lively',yak=(0,1))),alone=1,grade='memory')),
 ('Then, your mom',den(K('mcu','mother',az=-16,h=.0,move='push',lens=44,amt=.35),dict(mother=P((1.6,3.2),-.3,'tearful',seat=2.55,look=(-3,-3,5),yak=(0,.8))),mood='lamp',clock=(20,30),alone=1)),post=.55)
B('a06',('',FO(F_BACK(),{},bis(DP,N_,look=(0,9,3.5)))),
 ("He's waiting",FO(F_FACE(40),{},bis(DP,N_,look=(.4,9.4,3.6),f='tired'))),
 ("you'll wish",FO(KA((2.4,-3,2.6),(1.5,-0.8,2.8),(0.3,4,3.4),None,40),{},bis(DP,N_-.5,look=[(0,(0,9,3.4)),(.35,'cam')],f='sad'))),post=.8)
# ================================================================ b: the bowl
AFT=dict(m='day',h=(15,45)); BW=(.1,2.6); BWL=put('dbowl',BW,.12,(0,0,0),1.05); PHW=dict(PH(5.5))
B('b01',('',town(K('ws','boy',az=-38,h=-.6,move='follow',lens=26),dict(boy=dict(W((-10,10.9),(0,10.9),'smile',z=G,look=(4,10,4.4),**PHW)),**street(3,av=[(-10,10.9),(-5,10.9),(0,10.9)],n=5)),livefx=[moving.traffic(seed=4,n=4)])),
 ('You come home',FO(KA((3.6,-3.2,2.0),(3.0,-4.4,2.4),(-.2,8,4.6),None,24),dict(boy=dict(W((0,13.2),(0,7.6),'smile',look=(0,3,4),**PHW))),BWL,door=1.,**AFT)),post=.2)
B('b02',('',FO(KA((-1.9,-.6,.9),(-1.5,-.2,.9),(.3,5.6,1.7),None,30),dict(boy=dict(W((0,9.2),(.1,5.0),'smile',look=(0,1,4),**PHW))),BWL,door=1.,**AFT,ok='CUT NONE HIDE SMALL AWAY')),
 ("It's never",FO(K(3.6,(BW[0],BW[1],.5),az=-12,h=2.6,move='push',rel=0,lens=40),{},BWL,door=1.,**AFT)),post=.45)
FLY=A_(aL=(-1.8,-.5,7.0),aR=(1.8,-.5,7.0),kL='open',kR='open',fL=(-.6,-1.7,1.7),fR=(.6,-1.9,2.3),uL=-.6,uR=-.6)
B('b03',('',FO(KA((-1.6,.2,.8),(-1.5,.3,.8),(.1,3.0,.9),None,34),dict(boy=dict(W((0,5.4),(.1,3.0),'smile',look=(0,1,4),**PHW))),BWL,door=1.,**AFT,ok='CUT NONE HIDE SMALL AWAY')),
 ('Your legs go',FO(KA((8.6,-7.2,2.2),(8.0,-6.6,2.8),(.2,2.6,4.2),None,23),dict(boy=P((.1,2.4),-H2,'shocked',z=1.2,zto=2.5,noblob=1,p=dict(FLY,pitch=-1.15))),put('dbowl',(-.8,1.7),2.0,(48,30,0),1.05),drops_((-.6,1.8,2.2),0.,34,8.),door=1.,**AFT,ok='CUT AWAY')),
 ('And your face',FO(KA((3.2,-6.6,2.6),(2.8,-6.0,2.5),(-.4,2.6,2.6),None,28),dict(boy=P((-.9,4.9),.38,'dizzy',seat=.62,legs='tuck',look=(.2,2.6,.4),p=A_(cp=1.05,hp=.35,aL=(-1.5,-1.6,1.2),aR=(1.5,-1.6,1.2),kL='open',kR='open'))),put('dbowl',(.15,2.6),.12,(0,0,0),1.05),drops_((.2,2.4,.6),0.,30,6.),door=1.,**AFT,ok='AWAY CUT HIDE NONE')),post=.5)
FLR=lambda f,**k:{'boy':P((.0,1.8),-.35,f,**{**dict(seat=.62,legs='cross',look=(1,-6,4)),**k})}
B('b04',('',FO(K('mcu','boy',az=6,h=.0,move='push',lens=42),FLR('tasting'),put('dbowle',(2.0,1.2),.12),drops_((0,.9,3.6),0.,14,2.,.8,1.2),door=1.,**AFT)),
 ('It tastes',FO(K('cu','boy',az=-8,h=.0,move='push',lens=48),FLR('embarrassed',k=[(.3,.2,dict(ht=.18))]),door=1.,**AFT)),post=.45)
BY=(4.2,1.4)
B('b05',('',FO(K('ms','boy',az=22,h=.2,move='push',lens=32),FLR('surprised',look=(3,-8,6)),put('dbowle',(2.0,1.2),.12),door=1.,**AFT)),
 ('that was mine',FO(KA((-4.4,-5.6,3.6),(-3.8,-4.8,3.5),(1.8,1.6,3.0),None,27),FLR('shocked',look=(4,1.2,3.6)),bis(BY,W__+.35,look='boy',talk=(0,.6),f='tired'),put('dbowle',(2.0,1.2),.12),door=1.,**AFT)),post=.5)
B('b06',('',FO(KA((-6.2,-8.6,8.6),(-5.0,-7.6,7.6),(1.6,2.4,2.6),None,24),FLR('confused',look=(-8,-2,5),k=[(.4,.25,dict(ht=.2))]),bis(BY,W__+.35,look='boy',f='calm'),put('dbowle',(2.0,1.2),.12),door=1.,**AFT)),
 ('Eleven years',FO(K(4.6,(4.0,1.3,3.7),az=-24,h=.0,move='orbit',rel=0,lens=46),{},bis(BY,S__-.45,look='cam',f='tired',tilt=.10),door=1.,**AFT)),post=.5)
B('b07',('',FO(K(5.2,(3.4,1.2,2.6),az=-20,h=.4,move='push',rel=0,lens=40),{},bis(BY,W__+.9,look=[(0,(2,1.2,.4)),(.5,(0,1.8,4.4))],f='tired'),put('dbowle',(2.0,1.2),.12),door=1.,**AFT)),
 ('Are you going',FO(KA((-.6,-1.2,3.7),(-.2,-.8,3.7),(3.6,1.3,3.5),None,42),{},bis(BY,W__+.6,look='cam',talk=(0,.72),f='sly'),door=1.,**AFT)),
 ('or do I',FO(K('mcu','boy',az=-20,h=.0,move='still',lens=42),FLR('shocked',look=(4,1.2,3.6)),door=1.,**AFT)),post=.5)
B('b08',('',FO(K('cu','boy',az=4,h=.0,move='push',lens=40,amt=.6),FLR('terror',look=(2,-6,5),shake=1.2),door=1.,**AFT)),
 ('He sighs',FO(KA((-.8,-2.6,3.5),(-.4,-2.0,3.5),(3.8,1.3,3.3),None,38),{},bis(BY,W__+.6,look=[(0,(0,-4,6)),(.35,'cam')],talk=(.4,1),lid=.6),door=1.,**AFT)),post=.55)
B('b09',('',den(KA((-6.4,-9.8,8.2),(-5.4,-8.6,7.4),(2.4,5,4.2),None,23),dict(boy=P(BED,-.35,'sleepy',seat=2.55,look=(-9,0,7))),livefx=[bis((-3.2,.4),S__+.6,pose='lie',look=(-10,0,7),f='sad')],**NIG(3,0))),
 ('One dog',tn(K('ms',(-3.2,3.6,4.2),az=-20,h=-1.2,move='push',rel=0,lens=30),{},livefx=[dog_('stray1',(-3.5,3.4),-H2+.5,look=(0,-8,30),talk=1)],**T3)),
 ('Then ten',tn(KA((-24,-15,6),(-22,-14,8),(0,2,4),None,24),{},livefx=HOWL,**T3)),
 ('Six. Six',den(KA((-9.9,-3.0,6.3),(-9.8,-2.4,6.3),(-6.2,0,6.3),None,36),dict(boy=P((-6.2,-.2),-H2,'scared',look=(-11,0,7),p=A_(aL=(-.8,-1.1,6.4),aR=(.8,-1.1,6.4),kL='flat',kR='flat'))),**NIG(3,1),free=1)),post=.45)
B('b10',('',den(KA((2.8,-7.6,4.6),(2.2,-6.8,4.4),(-3.4,.2,3.5),None,30),dict(boy=P((-5.6,.4),.9,'scared',seat=.62,legs='tuck',look=(-2.6,0,3))),livefx=[bis((-2.2,.2),W__-.1,pose='sit',look='boy',f='sad')],**NIG(3,2))),
 ('And Biscuit',den(KA((1.6,-5.6,3.6),(1.0,-4.6,3.6),(-2.4,.3,3.2),None,38),{},livefx=[bis((-2.2,.2),E_+.35,pose='sit',look=[(0,(-6,0,4)),(.10,(6,6,3))],talk=(.55,1),f='sad')],**NIG(3,2))),post=.7)
# ================================================================ c: the loudest city
B('c01',('',town(KA((-34,-15,22),(-22,-15,11),(6,6,9),(2,4,6),21),street(5,n=9,south=4),livefx=[moving.traffic(seed=6,n=5),flock((-6,2),12,'pigeon',11,15,.7),dog_('stray3',(-4,10.6),.3,z=G,talk=1),dog_('stray4',(10,-10.6),2.,z=G,talk=1)])),
 ('in the loudest',town(K('ms','boy',az=10,h=-.4,move='orbit',lens=26,amt=34,k=1.25,dz=.8),dict(boy=P((-3,-10.2),.1,'amazed',z=G,look=(3,-16,14),p=A_(aL=(-1.12,-.75,7.4),aR=(1.12,-.75,7.4),kL='flat',kR='flat',dL=(.6,.2,.6),dR=(-.6,.2,.6)))),livefx=[flock((-3,-8),8,'pigeon',5,9.4,1.1,.9),bird_('crow',(1.4,-8.4),3.6,z=G,look='boy',talk=1),cat((-6.6,-8.8),.5,z=G,look='boy',talk=1)],alone=1)),post=.35)
B('c02',('',town(KA((-1.6,-15.5,15.4),(-2.4,-13.6,15.8),(-4.4,-3,15.6),None,34),dict(boy=P((3.0,10.8),0,'neutral',z=G,look=(-4,-3,15))),livefx=[WIR,pig(0,-5.8,-H2+.5,look=[(0,(3,10,6)),(.45,(-3,-4,16))],talk=(.3,1),f='sly'),pig(1,-2.7,-H2-.5,look=(3,10,6)),pig(2,2.2,-H2),pig(3,-10.5,-H2+.3)],ok='SMALL HIDE',alone=1)),
 ("That's the one",town(K(3.4,(-4.8,-3,16.0),az=-14,h=.1,move='push',rel=0,lens=52),{},livefx=[WIR,pig(0,-5.8,-H2+.6,look=(-3,-6,16.2),talk=1,f='sly'),pig(1,-2.7,-H2-.7,look=(-5,-4,16))],alone=1)),
 ('The other one',town(K(3.2,(-3.2,-3,16.0),az=12,h=.0,move='push',rel=0,lens=52),{},livefx=[WIR,pig(1,-2.7,-H2-.2,look=(-2,-9,15),talk=(.45,1),lid=1.)],alone=1)),
 ('I was there',town(K('mcu','boy',az=8,h=1.2,move='still',lens=38),dict(boy=P((3.0,10.8),0,'embarrassed',z=G,look=(-4,-3,15)),**street(7,av=[(3,10.8)],n=5,south=0)))),post=.55)
B('c03',('',town(KA((-2.6,-3.4,5.6),(-3.8,-4.6,6.0),(-9.9,-13.4,6.6),None,28),dict(boy=dict(W((-15.6,-11.0),(-11.6,-11.0),'happy',z=G,look=(-9.4,-14,8),stop=1))),livefx=[WALL,cw(look=(-4,-8,5),talk=(.55,.95),f='tired')],alone=1)),
 ('On the third',town(K(3.6,(-9.4,-14.1,8.4),az=168,h=.0,move='push',rel=0,lens=50),{},livefx=[WALL,cw(look=[(0,(-2,-6,8)),(.5,'cam')],talk=(.2,.95),f='sly')],alone=1)),
 ('I have it',town(K('mcu','boy',az=-18,h=.3,move='push',lens=40),dict(boy=P((-11.4,-11.0),PI_-.2,'confused',z=G,look=(-9.4,-14,8),p=A_(aL=(-.55,-1.1,5.0),aR=(.55,-1.1,5.0),kL='pinch',kR='pinch',hp=.2))),livefx=[WALL],alone=1)),post=.5)
FB_=(8.6,9.0); FZ=4.12
B('c04',('',klas(KA((3.6,3.0,5.9),(5.0,4.4,5.8),(8.6,9.0,5.4),None,32),dict(boy=P((11.9,7.4),2.4,'curious',look=(8.6,9,5.4))),livefx=[fish_(FB_,FZ,1.0,talk=1,swim=0)],clock=(10,5),alone=1)),
 ('Then he swims',klas(K(4.2,(8.6,9,5.3),az=-6,h=.1,move='push',rel=0,lens=48),{},livefx=[fish_(FB_,FZ,1.0)],clock=(10,5),alone=1)),
 ('Hello, he says',klas(K(2.9,(8.5,9,5.3),az=-4,h=.0,move='push',rel=0,lens=52),{},livefx=[fish_(FB_,FZ,1.0,talk=(.0,.9),swim=0)],clock=(10,6),alone=1)),post=.55)
CML=camel_((17.5,8.8),W__+.55,.05,1.15); 
B('c05',('',zo(KA((2,-20,7),(5,-13,5.6),(15,8,5.4),(14,8,5.8),24),dict(boy=P((11.4,1.6),PI_-.4,'surprised',look=(13,8,7)),**visitors(3,av=[(11.4,1.6),(8,-6)],n=7)),livefx=[CML])),
 ('wants to speak',zo(KA((5.6,-2.0,7.0),(6.8,-.8,7.0),(12.2,6.8,6.4),None,36),{},livefx=[CML],alone=1)),
 ('And the penguin',zo(KA((-20,-9.6,4.4),(-17,-8.2,4.4),(-13,5,4.0),None,27),dict(kidA=P((-14.6,1.7),PI_-.1,'happy',look=(-13,6,4),beat=[(.2,dict(aR=(.6,-1.9,5.6),kR='point')),(.5,dict(aR=(.6,-1.4,5.4))),(.7,dict(aR=(.6,-1.9,5.6)))]),boy=P((-9.6,1.4),PI_+.3,'smile',look=(-12.6,6,4))),livefx=[pengu((-12.6,6.6),0,.55,1.05),pengu((-19,9.4),.6,.3),pengu((-6.6,10),-.5,.3)],alone=1)),
 ('Do I come',zo(K('ms',(-12.6,6.4,4.4),az=8,h=.2,move='push',rel=0,lens=42),{},livefx=[pengu((-12.6,6.6),0.1,.55,1.05,do='flap')],alone=1)),post=.55)
B('c06',('',riv(KA((12,-22,11.5),(7,-21,10.5),(1.2,-5,4.6),None,25),dict(boy=P((1.2,-3.8),.0,'smile',look=(0,-9,6),p=A_(aL=(-1.0,-1.45,4.4),aR=(1.0,-1.45,4.4),kL='flat',kR='flat')),mia=dict(W((-34,-.6),(-30,-.6),'happy',bg=1))),livefx=meadow(look='boy')+[moving.birds((20,40),5,16,26)],alone=1)),
 ('The cows have',riv(KA((1.4,3.2,6.4),(1.2,1.6,6.2),(1.0,-10,5.2),None,24),{},livefx=meadow(look='cam',f='calm'),alone=1)),
 ('Where does',riv(K(4.6,(-1.2,-6.4,5.8),az=172,h=.0,move='push',rel=0,lens=46,amt=.4),{},livefx=meadow(talk=(.1,.9),look='cam',f='shy'),alone=1)),post=.5)
B('c07',('',riv(K('mcu','boy',az=8,h=.0,move='push',lens=40),dict(boy=P((1.2,-3.8),.0,'nervous',look=(0,-9,6),talk='shy',yak=(0,1))),alone=1)),
 ("That's a mistake",riv(KA((1.4,2.8,5.4),(1.2,.9,5.4),(1.0,-10,5.4),None,24),{},livefx=meadow(look='cam',f='shocked',jaw=lambda i:.9),alone=1)),post=.75)
B('c08',('',town(K('ms','boy',az=-16,h=.1,move='orbit',lens=32),dict(boy=P((1,-10.4),.1,'proud',z=G,look=(3,-14,5),p=A_(aL=(-1.4,-1.1,5.4),aR=(1.2,-.5,4.6),kL='open',dL=(-.4,-.8,.2))),**street(9,av=[(1,-10.4)],n=5,south=0)),livefx=[bird_('crow',(3.6,-12.2),2.6,z=G,look='boy',talk=1),bird_('crow',(-1.6,-12.6),1.0,z=G,look='boy')])),
 ('The crows know',town(K(4.0,(3.4,-12,2.6),az=160,h=.3,move='push',rel=0,lens=44),{},livefx=[bird_('crow',(3.4,-12.2),N_+.4,z=G,look='cam',talk=1,f='sly')],alone=1)),
 ("you've found",town(K('ms','boy',az=6,h=.3,move='push',lens=36),dict(boy=P((1,-10.4),.0,'excited',z=G,look=(1,-12,5),hold=[('keysr','R','main',(0,0,0),1.25)],p=A_(aR=(.75,-1.45,6.4),aL=(-1.0,-.6,4.4),kL='fist'))),alone=1)),
 ('And Mister' if 0 else 'and Mister',town(K('mws',('boy','uncle2'),az=0,h=.2,move='push',lens=34,rel=0),dict(boy=P((-1.9,-10.4),H2-.5,'grin',z=G,look='uncle2',hold=[('teeth','R','main',(0,0,0),.72)],p=A_(aR=(.7,-1.6,5.3),aL=(-1.1,-.5,4.2))),uncle2=P((2.2,-10.4),-H2+.5,'surprised',z=G,look='boy',p=OPEN)),alone=1)),post=.5)
B('c09',('',town(KA((-1.0,-13.6,16.4),(-2.6,-10.6,16.2),(-4.3,-3,15.9),None,42),{},livefx=[WIR,pig(0,-5.8,-H2+.5,look=[(0,(-3,-4,16)),(.3,'cam')],talk=(.3,1),f='sly'),pig(3,-3.6,-H2-.2,look='cam')],alone=1)),
 ('The pigeons know',town(KA((-5.2,-9.6,16.2),(-5.2,-8.0,16.2),(-5.2,-3,15.95),None,50),{},livefx=[WIR,pig(0,-5.8,-H2,look='cam',f='angry')],alone=1)),post=.45)
B('c10',('',town(KA((-18,-6,3.4),(-14,-7.6,4.0),(-9.6,-14,6.6),None,28),dict(boy=P((-7.0,-11.0),-2.6,'smile',z=G,look=(-9.4,-14,8))),livefx=[WALL,cw(look=(-7,-11,7),talk=(0,.5)),bird_('crow',(-13,-12),.4,z=G),bird_('pigeon1',(-4,-13),2.2,z=G,look='boy')],mood='gold',alone=1)),
 ('And say a',town(K('cu','boy',az=-10,h=.0,move='push',lens=46),dict(boy=P((-7.0,-11.0),.2,'confused',z=G,look=(-4,-16,7))),mood='gold',alone=1)),
 ('Four, says the cat',town(K(2.9,(-9.4,-14.1,8.4),az=172,h=.0,move='push',rel=0,lens=52),{},livefx=[WALL,cw(look='cam',talk=(.0,.5),lid=.1)],mood='gold',alone=1)),
 ('Four, says the camel',zo(KA((6.4,-1.2,7.0),(7.6,0,7.0),(12.2,6.8,6.6),None,40),{},livefx=[CML],alone=1)),
 ('Hello, says',klas(K(2.7,(8.5,9,5.3),az=-4,h=.0,move='push',rel=0,lens=54,amt=.4),{},livefx=[fish_(FB_,FZ,1.0,talk=(.0,.95),swim=0)],clock=(15,6),alone=1)),post=.8)
# ================================================================ d: Mia
GO=dict(mood='gold'); MI=(2.7,11.0); BO=(-2.3,11.0); LU=(.4,10.2)
B('d01',('',town(K('mws','mia',az=30,h=-.2,move='follow',lens=34),dict(mia=dict(W((-4,-10.6),(5,-10.6),'happy',z=G,look=(8,-14,6))),**street(11,av=[(-4,-10.6),(0,-10.6),(5,-10.6)],n=5,south=0)),livefx=[dog_('luna',(-6,-12.2),0.,z=G,to=(3.4,-12.2),pose='walk',f='happy')],**GO)),
 ('She laughs',town(K('cu','mia',az=-10,h=.0,move='orbit',lens=48),dict(mia=P((2,-10.6),.1,'laughing',z=G,look=(6,-16,6),loop='laugh')),alone=1,**GO)),
 ("You've known",town(K('ms','boy',az=-38,h=.0,move='push',lens=24),dict(boy=P((1.4,-10.4),.5,'shy',z=G,look=(9,-12,6),p=A_(aL=(-.3,-1.2,4.8),aR=(.3,-1.25,4.7),kL='relax',kR='relax'))),alone=1,**GO)),
 ("you've said, hi",town(K('mws',('boy','mia'),az=0,h=.1,move='still',lens=22,rel=0),dict(boy=P((-1.6,-10.4),H2-.5,'nervous',z=G,look='mia',p=A_(aR=(1.1,-1.0,6.2),kR='open',aL=(-1,-.4,4.1)),beat=[(.75,dict(aR=(1.1,-.4,4.2),kR='relax'))]),mia=P((3.0,-10.4),-H2+.5,'smile',z=G,look='boy')),alone=1,**GO)),post=.5)
B('d02',('',town(KA((4.9,3.6,1.6),(3.5,4.6,1.8),(0.5,10.2,3),None,32),{},livefx=[lun(LU,S__+.1,z=G,look='cam',f='happy')],**GO,alone=1)),
 ('very, very direct',town(K(3.0,(.4,9.7,3.9),az=4,h=.0,move='push',rel=0,lens=50),{},livefx=[lun(LU,S__,z=G,look='cam',f='sly',lid=.35)],**GO,alone=1)),post=.45)
JU=dict(hold=[('juice','R','main',(0,0,0),1.1)],p=A_(aR=(.55,-1.4,5.2),aL=(-1.1,-.4,4.1)))
DTWO=lambda:KA((-1.3,-3.6,5.2),(-.5,-1.8,5.1),(.3,11,4.6),None,30)
def mia(f='smile',**k): return {'mia':P(MI,-H2+.55,f,z=G,**{**dict(look='boy'),**k})}
def boyd(f='nervous',**k): return {'boy':P(BO,H2-.55,f,z=G,**{**dict(look='mia'),**JU,**k})}
B('d03',('',town(DTWO(),{**mia('happy',p=A_(aL=(-1.2,-.9,6.3),kL='open',dL=(-.1,-.3,1),aR=(1.,-.4,4.1))),**boyd()},livefx=[lun(LU,S__,z=G,look='mia')],**GO,alone=1)),
 ('You want to',town(K('mcu','boy',az=-20,h=.0,move='push',lens=42),boyd('thoughtful',look=(.5,0,9)),**GO,alone=1)),
 ('You say',town(K('cu','boy',az=-12,h=.0,move='still',lens=46),boyd('embarrassed'),**GO,alone=1)),post=.65)
B('d04',('',town(KA((2.1,1.8,3.6),(1.5,3.2,3.6),(0.4,10.2,3.9),None,36),{**mia('confused'),**boyd('embarrassed')},livefx=[lun(LU,S__,z=G,look=[(0,'boy'),(.45,'mia')],f='sly')],**GO,alone=1,ok='CUT HIDE')),
 ('Oh, for',town(K(3.4,(.4,9.7,3.8),az=-10,h=.1,move='push',rel=0,lens=50),{},livefx=[lun(LU,S__,z=G,look=[(0,(.5,0,20)),(.4,'cam')],talk=(0,1),f='tired')],**GO,alone=1)),
 ('She likes you',town(K(2.7,(.4,9.6,3.8),az=2,h=.0,move='push',rel=0,lens=54,amt=.5),{},livefx=[lun(LU,S__,z=G,look='cam',talk=(0,.8),f='happy')],**GO,alone=1)),post=.5)
SPIT=lambda a:drops_(a,.0,26,4.2,.8,2.6,3)
B('d05',('',town(K('mcu','boy',az=-6,h=.0,move='still',lens=42),boyd('shocked',look=(.4,8,3.6)),livefx=[SPIT((-2.0,9.9,7.0))],**GO,alone=1)),
 ('What? you',town(KA((-5.1,3.8,5.8),(-4.5,4.4,5.7),(-0.1,11,5.2),None,32),{**boyd('shocked',look=(.4,10,3.6)),**mia('confused')},livefx=[lun(LU,S__,z=G,look='boy',f='sly')],**GO,alone=1)),
 ("I didn't say",town(K('mcu','mia',az=16,h=.0,move='push',lens=42),mia('confused'),**GO,alone=1)),post=.45)
NB=lambda f,**k:P((1.0,-3.0),.1,f,**k)
B('d06',('',town(K(3.6,(.4,9.7,3.8),az=-16,h=.1,move='orbit',rel=0,lens=48),{},livefx=[lun(LU,S__+.1,z=G,look='boy',talk=1,f='sly')],**GO,alone=1)),
 ('Forty-one times',den(KA((3.4,-9.4,7.2),(2.8,-8.6,7.0),(1.2,-3.8,5.0),None,30),dict(mia=P((1.2,-3.0),0,'loving',look=(1.2,-5,4),hold=[('hnote','LR',('main','other'),(-60,0,0),1.05)],p=A_(aL=(-.7,-1.55,5.0),aR=(.7,-1.55,5.0)))),livefx=[hearts_((1.2,-4.4,5.6),6,.45)],mood='lamp',clock=(21,30),alone=1,ok='CUT HIDE AWAY')),
 ('And she talks',den(KA((-5.4,-5.8,4.4),(-4.6,-5.0,4.4),(1.0,3.0,4.2),None,28),dict(mia=P((3.4,3.5),-.5,'loving',seat=2.55,look=(-2,-6,9),talk='warm',yak=(0,1))),livefx=[lun((-.8,1.4),S__-.2,pose='sit',look=(-4,-6,3.6),f='tired',lid=.6)],mood='lamp',clock=(23,30),alone=1)),
 ("I'm trying",den(K(3.6,(-.8,.9,3.2),az=-24,h=.1,move='push',rel=0,lens=48),{},livefx=[lun((-.8,1.4),S__-.4,pose='sit',look='cam',f='angry',talk=(0,.8),lid=.4)],mood='lamp',clock=(23,30),alone=1)),post=.5)
B('d07',('',town(K('cu','boy',az=-4,h=.0,move='push',lens=46),boyd('blushing',look='mia'),livefx=[hearts_((-2.3,10.2,8.2),7,.6)],**GO,alone=1)),
 ('Then you turn',town(K('cu','boy',az=8,h=.0,move='push',lens=50,amt=.5),boyd('giddy'),livefx=[hearts_((-2.3,10.2,8.0),11,.8)],**GO,alone=1)),
 ('And then you',town(KA((6.4,-.4,6.0),(6.4,.4,6.0),(6.0,10.2,5.9),None,29),{'boy':dict(W((1.0,9.9),(6.9,9.9),'loving',z=G,look=(-6,8,7)),beat=[(.80,dict(f='dizzy',cp=-.35,hp=-.3,aL=(-1.6,-.4,6),aR=(1.6,-.4,6),kL='open',kR='open',dur=.16))])},**GO,alone=1)),post=.55)
B('d08',('',riv(KA((-26,-13,8),(-16,-15,6),(-7,2,5),None,24),{'boy':dict(W((-14,-.6),(-3,-.6),'happy',mv='run',p=A_(cp=-.05)))},livefx=[bis((-17,-2.6),0.,to=(-6,-2.6),pose='run',f='happy'),flock((-8,2),9,'pigeon',7,10,.9),bird_('crow',(-7,1),0.,z=8,pose='fly',to=(4,1))],mood='gold',alone=1)),
 ("So of course",town(KA((-8.6,-17.4,14.8),(-9.4,-18.0,16.4),(0,-3,3.6),None,25),{'boy':P((-1,-10.4),2.6,'smile',z=G,look=(1,-12,1)),**street(13,av=[(-1,-10.4)],n=9,south=4,walk=.3)},livefx=[bird_('sparrow',(.6,-11.8),2.6,z=G,look='boy',talk=1)],mood='gold',ok='SMALL AWAY')),
 ("notice the silence",town(K('mcu','boy',az=10,h=.1,move='pull',lens=40,amt=.5),{'boy':P((-1,-10.4),.4,'happy',z=G,look=(1,-12,2))},mood='gold',alone=1)),post=.7)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots2.py')).read())
START=0; END=T[0]; KEY=set(); HITS=[]
