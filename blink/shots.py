"""What if you could teleport anywhere? a hook, b the glass of water, c school / clouds / moon, d help, e Mars and Saturn, f one more, g the planet, h home, i the box, j Yes."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
D0=(1.2,-3.2); MO=dict(alone=1); NI=dict(mood='lamp',alone=1); PO=lambda *a,**k:[pop_(*a,**k)]
# ================================================================ a
B('a01',('',moon(KA((-13,-26,9.5),(-9,-21,7.4),(3,24,15),(3,24,14.5),19),boyat((0,0),(-2,-14),'amazed',z=MZ,look=(16,150,46)),alone=1)),
 ('in the blink',O(den(K('xcu','boy',az=8,h=.0,move='push',lens=60),boyat(D0,0,'smirk',beat=[(.5,dict(f='joy.4'))]),clock=(9,5),alone=1),.22)),post=.25)
B('a02',('',I(moon(K('ws','boy',az=-24,h=.6,move='push',lens=26),boyat((0,0),.2,'laughing',z=MZ,p=A_(pz=-.1,aL=(-1.8,-.7,7.4),aR=(1.8,-.7,7.4),kL='open',kR='open')),livefx=PO('boy'),alone=1))),
 ('The bottom',I(seab(KA((-4,-19,5),(-3,-17,5.4),(1,4,6.4),None,25),boyat((0,0),.2,'amazed',p=A_(pz=.2,aL=(-1.7,-.9,6.6),aR=(1.7,-.9,6.6),kL='open',kR='open')),livefx=[fishes_(12,(3,14),(3,12),5.,1.2),bubbles_((0,-1,8.6)),*PO('boy')],alone=1))),
 ('A volcano',I(vol(KA((-7,-20,4.4),(-6,-18.6,4.6),(1,8,7),None,25),boyat((0,-2),.3,'excited'),livefx=PO('boy'),alone=1))),
 ('Wrong. Wrong',O(vol(K('mcu','boy',az=-12,h=.1,move='push',lens=38),boyat((0,-2),.1,'panicked',shake=1.4,p=A_(aL=(-1.5,-1.0,6.9),aR=(1.5,-1.0,6.9),kL='open',kR='open'),k=[(.1,.12,dict(uL=.5,fL=(-.5,-.4,.9))),(.4,.12,dict(fL=(-.45,0,0),fR=(.5,-.4,.9)))]),alone=1))),post=.25)
B('a03',('',floe(KA((-10,-21,4.6),(-8,-20,4.8),(1,4,5),None,25),boyat((-2,0),.2,'proud'),livefx=[pengu((3+3.4*i,.8+.4*(i%2)),-1.45,0,.95) for i in range(4)]+PO('boy'),alone=1)),
 ('No traffic',town(KA((-16,-17,7),(-10,-16.4,7),(4,2,4.6),None,24),{},livefx=[moving.traffic(-4.2,4.2,3,2.4)],alone=1)),
 ('No... are',sh('coach')(K('mcu','sister',az=12,h=.1,move='push',lens=38,rel=0,dz=.95),dict(sister=P((-4.2,-1.55),.35,'annoyed',seat=2.7,look=(-3,-6,6),beat=[(.5,dict(f='bored'))])),alone=1)),post=.3)
B('a04',('',ast(KA((8,-20,3.4),(6,-18,3.4),(-2,14,13),None,22),boyat((0,0),PI_+.2,'amazed'),livefx=[fireflies_(),whale_((40,64,30),(-20,70,38),1.5)],alone=1)),
 ('And nobody',den(K('cu','boy',az=-10,h=.0,move='push',lens=46),boyat(D0,0,'curious',look=(1.4,-8,4.4)),**NI)),
 ("It's been",den(WC(D0),boyat(D0,0,'worried',on=['watch'],p=WR),clock=(19,42),mood='lamp',alone=1,solid=0)),post=.4)
B('a05',('',homef(K('cu','boy',az=10,h=.0,move='push',lens=48,amt=.6),boyat((-4.,-3.),.1,'worried',on=['watch'],p=WR,look=(-3.6,-5,4.6),beat=[(.55,dict(f='scared',look=(-10,-1,8)))]),**NI)),
 ('someone',homef(KA((-3.4,-10.5,6.2),(-5.4,-6.6,6.0),(-13,8,6.4),None,27),dict(sisb=P((-14.4,8.2),PI_,'sad',look=(-13.4,14,9))),livefx=[dome_(TB,4.05),put('slice',TB,4.55,(0,0,0),1.)],**NI)),post=.9)
# ================================================================ b
BEDB=lambda f='tired',**k:{'boyk':P((.9,6.9),-H2,f,lie=1,z=2.42,front=-.5,noblob=1,p=A_(aL=(-1.1,-.75,4.4),aR=(1.1,-.75,4.4),kL='relax',kR='relax',dL=(.2,-.3,-1),dR=(-.2,-.3,-1),ht=.25,uL=1.1,uR=1.1),**k)}; COV=put('cover',(2.7,6.9),3.35,(0,0,0),1.)
NN=dict(mood='night',alone=1,clock=(1,20))
B('b01',('',den(KA((-4.4,-9.6,8.6),(-2.6,-7.4,7.8),(3.0,6.6,3.8),None,27),BEDB('sleepy'),livefx=[COV,put('glass',(-1.6,4.4),2.9)],**NN)),
 ("You're thirsty",den(KA((5.4,-1.8,8.0),(6.0,-.6,7.6),(7.6,6.9,4.0),None,36),BEDB('tired',beat=[(.4,dict(f='tasting'))]),livefx=[COV],**NN)),
 ('And the kitchen',home(KA((18.4,-9.4,5.6),(16.4,-8.4,5.4),(-13,8,5.0),None,20),{},**NN)),post=.4)
B('b02',('',den(KA((5.8,-1.2,7.8),(6.3,.0,7.4),(7.7,6.9,4.1),None,42),BEDB('closed'),livefx=[COV],**NN)),
 ('The blue cup',home(KA((-11.2,2.6,6.0),(-11.6,3.6,5.8),(-12.4,10.4,4.9),None,46),{},livefx=[put('bcup',(-12.1,10.0),4.75,(0,0,0),1.35)],grade='memory',alone=1,mood='lamp')),
 ('The dripping tap',home(KA((-14.4,5.8,6.2),(-14.2,6.6,6.0),(-13.4,10.5,5.0),None,52),{},livefx=[lambda T,s,u,q,t:T.P.t.put('wdrop',M_((-13.4,10.5,5.15-6*((t*1.1)%1)**2*.16*1.)),.7)],grade='memory',alone=1,mood='lamp')),
 ('The cold floor',home(KA((-6.4,-13,4.4),(-6.4,-11.6,3.8),(-6.4,-4,.2),None,32),{},grade='memory',alone=1,mood='lamp')),post=.3)
KB=(-6.4,-4.2)
B('b03',('',I(home(K(4.4,(KB[0],KB[1]-.4,.9),az=-16,h=.8,move='push',rel=0,lens=42),{'boyk':P(KB,0,'surprised',tL=.3,tR=-.3,k=[(.45,.2,dict(uL=-.5)),(.7,.2,dict(uL=0.,uR=-.5))])},livefx=PO('boyk',s=.8),**NL),.35)),
 ('is cold',home(K('mcu','boyk',az=10,h=.0,move='push',lens=40),{'boyk':P(KB,0,'shocked',beat=[(.5,dict(f='amazed'))])},**NL)),post=.4)
B('b04',('',home(K('ms','boyk',az=-14,h=.1,move='push',lens=34),{'boyk':P(KB,.1,'content',hold=[('bcup','R','main',(0,0,0),1.25)],p=A_(aR=(.35,-1.35,6.0),aL=(-1.2,-.35,4.1)),beat=[(.55,dict(f='smirk',aR=(.7,-1.4,5.2)))])},**NL)),
 ('You go back',home(KA((-6.0,-14.4,5.4),(-6.2,-13.6,5.4),(-6.4,-4,5.0),None,26),{'boyk':P(KB,.2,'smirk',hold=[('bcup','R','main',(0,0,0),1.25)],p=A_(aR=(.7,-1.4,5.2),aL=(-1.2,-.35,4.1)))},livefx=[gone_('boyk',.62)],**NL)),
 ('The same way',den(K('ms','boyk',az=-12,h=.2,move='push',lens=32),{'boyk':P((3.4,4.4),.0,'laughing',seat=2.6,hold=[('bcup','R','main',(0,0,0),1.25)],p=A_(aR=(.8,-1.4,5.0),aL=(-1.1,-.9,3.9)))},livefx=[COV,*PO('boyk')],**NN)),post=.45)
B('b05',('',den(K('ms','boy',az=14,h=.1,move='push',lens=34),boyat(D0,0,'excited',beat=[(.4,dict(aR=(1.7,-.8,7.4),kR='open',f='joy.8'))]),clock=(8,10),alone=1)),
 ('The beach',den(K('cu','boy',az=-8,h=.0,move='push',lens=48),boyat(D0,0,'closed',beat=[(.3,dict(f='content'))]),clock=(8,10),alone=1)),
 ('You picture sand',dune(KA((4,-12,3),(8,-10.5,4),(18,14,8),(20,14,12),28),{},grade='memory',alone=1)),
 ('A palm tree',O(dune(KA((14,-4,3.0),(14.6,-3,3.2),(21,13,13),None,30),{},grade='memory',alone=1))),post=.12)
B('b06',('',I(dune(KA((0,-40,15),(0,-37,14),(0,6,5),None,24),boyat((0,0),.1,'smile',beat=[(.6,dict(f='neutral'))]),livefx=PO('boy'),alone=1,ok='SMALL',wide=1),.4)),post=1.0)
CA=(5.6,2.0)
B('b07',('',dune(KA((-3.4,-8.6,6.0),(-2.6,-8.0,6.2),(3.6,1.4,6.2),None,36),{},livefx=[camel_(CA,PI_)],alone=1)),
 ('You look at',dune(K('cu','boy',az=-16,h=.1,move='push',lens=46),boyat((-4.4,-.6),.9,'unimpressed',look=(3,1,7)),alone=1)),
 ('Neither of',dune(KA((-.6,-21,4.6),(-.4,-19.4,4.8),(-.2,2,5.2),None,28),boyat((-5.4,-.6),H2-.25,'confused',look=(3,1,7),beat=[(.55,dict(f='embarrassed',look=(-3,-16,6)))]),livefx=[camel_(CA,PI_)],alone=1)),post=.55)
B('b08',('',dune(K('ms','boy',az=-10,h=.1,move='push',lens=34),boyat((-5.4,-.6),.1,'thinking',beat=[(.4,dict(f='resolve',aR=(1.25,-1.2,7.0),kR='point',dR=(.05,-.2,1)))]),alone=1)),
 ('It has to be',den(K('cu','boy',az=8,h=.0,move='push',lens=48),boyat(D0,0,'closed'),clock=(8,20),alone=1)),
 ('Not almost',dune(K('mcu','boy',az=6,h=.0,move='push',lens=42),boyat((-5.4,-.6),.0,'serious',look=(-5,-14,7)),alone=1)),post=.45)
SD=(-3.0,-3.4); DS=dict(clock=(8,25),alone=1)
B('b09',('',I(den(K('ms','boy',az=-16,h=.1,move='push',lens=33),boyat(D0,-.35,'awe.5 joy.5',beat=[(.45,dict(f='relief.6 joy.5',hl=.16)),(.7,dict(hl=-.12))]),livefx=[*PO('boy'),lambda T,s,u,q,t:[fx.ember(T,(D0[0]+1.2*(fx.H(i,1)-.5),D0[1]-.8*fx.H(i,2),7.6-7.*((t*.9+fx.H(i,3))%1)),.09,'#F0C070',.9) for i in range(34)] and None],**DS),.3)),
 ('your little sister',den(KA((6.4,-11.4,6.6),(5.4,-11.0,6.4),(-1.0,-3.2,5.6),None,25),dict(boy=P(D0,-.9,'surprised',look='sister'),sister=P(SD,.8,'amazed',look='boy',**CR)),**DS)),
 ('With a crayon',den(K('mcu','sister',az=14,h=.1,move='push',lens=44,rel=0),dict(sister=P(SD,.2,'joy.7 awe.4',look=(-1.6,-12,7.2),hold=[('crayon','R','main',(0,0,0),1.2)],p=A_(aR=(.7,-1.3,5.6),aL=(-1.1,-.3,4.0)))),**DS)),post=.35)
B('b10',('',den(K('cu','sister',az=14,h=.2,move='push',lens=48,rel=0),dict(sister=P(SD,.2,'hope.8 joy.5',look=(-1.4,-12,7.6))),**DS)),
 ('Next time',den(KA((-8,-9.6,5.0),(-7.4,-9.2,5.0),(-.6,-3.3,5.4),None,30),dict(boy=P(D0,-.6,'wink',look='sister',beat=[(.3,dict(f='smile',aL=(-1.7,-1.0,6.6),kL='open'))]),sister=P(SD,1.1,'disappointed' if 0 else 'worried',look='boy',**CR)),**DS)),post=.55)
# ================================================================ c
MR=dict(clock=(7,59),alone=1,mood='dawn')
B('c01',('',den(KA((-3.0,2.6,10.8),(-3.2,3.6,10.8),(-2.4,8.9,10.9),None,40),{},**MR)) if 0 else ('',den(KA((-5,-8.6,8.0),(-3.4,-6.6,7.4),(2.6,6.8,3.8),None,28),BEDB('asleep'),livefx=[COV],**MR)),
 ("You're not even",den(KA((5.6,-1.0,7.8),(6.2,.2,7.4),(7.7,6.9,4.1),None,42),BEDB('asleep',beat=[(.3,dict(drool=1.))]),livefx=[COV],**MR)),
 ('And the school',yard(KA((-16,-24,6),(-12,-23,7),(0,24,18),None,22),{},alone=1,clock=(7,59))),post=.35)
B('c02',('',den(K('ms','boy',az=-12,h=.1,move='push',lens=34),boyat(D0,.1,'content',hold=[('brush','R','main',(0,0,60),.8)],p=A_(aR=(.42,-1.42,6.35),aL=(-1.2,-.3,4.1)),beat=[(.2,dict(aR=(.62,-1.42,6.4),dur=.14)),(.32,dict(aR=(.36,-1.42,6.35),dur=.14)),(.44,dict(aR=(.62,-1.42,6.4),dur=.14)),(.56,dict(aR=(.36,-1.42,6.35),dur=.14)),(.7,dict(f='smirk'))]),clock=(7,59),alone=1)),
 ('You take',den(K('mws','boy',az=20,h=.3,move='truck',lens=30),boyat(D0,.3,'cool',p=A_(aL=(-1.9,-.1,7.0),aR=(1.9,-.1,7.0),kL='fist',kR='fist',cp=-.12)),clock=(7,59),alone=1)),
 ('You picture the',O(den(K('cu','boy',az=6,h=.0,move='push',lens=50),boyat(D0,0,'closed'),clock=(7,59),alone=1))),post=.1)
KL=dict(clock=(8,0)); DT=put('dtue',(-6.2,11.25),10.25); DW=put('dwed',(-6.2,11.25),10.25); LE=lambda s=3:lesson(s,skip=[(1,0),(2,0)])
BP=lambda f='neutral',**k:pupil('boy',1,0,f,**k); BF=lambda f='happy',**k:pupil('best',2,0,f,**k); bx,by=desk(1,0); fx2,fy2=desk(2,0)
FR=lambda p0,p1,t,l:KA((bx+p0[0],by+p0[1],p0[2]),(bx+p1[0],by+p1[1],p1[2]),(bx+t[0],by+t[1],t[2]),None,l)      # cameras that look at him from the board
B('c03',('',I(klas(FR((5.5,10.5,8.6),(4.6,9.6,8.2),(0,0,5.4),27),{**LE(),**BP('proud'),**BF('neutral')},livefx=[DT,*PO('boy',s=.8)],**KL))),
 ('Not even',klas(FR((-1.6,7.0,6.6),(-1.2,6.4,6.4),(0,.2,5.9),40),{**BP('smug'),**LE()},livefx=[DT],**KL)),post=.4)
B('c04',('',klas(KA((-4.4,2.4,8.2),(-5.0,4.6,8.8),(-5.6,12,9.7),None,40),{},livefx=[DT],**KL)),
 ('And today',klas(FR((1.6,6.6,6.4),(1.2,5.8,6.6),(0,.2,6.9),38),{**BP('confused',look=(-6,11,10)),**LE()},livefx=[DT],**KL)),post=.6)
TT=dict(look='boy',talk='lively',yak=(0,1))
B('c05',('',klas(FR((3.0,8.4,6.8),(3.0,7.6,6.6),(3.0,.2,5.7),33),{**BP('curious',look='best'),**BF('laughing',**TT),**LE()},livefx=[DT],**KL)),
 ('The same joke',klas(FR((4.0,6.4,6.4),(4.4,5.8,6.3),(6.0,.3,5.9),42),{**BF('laughing',**TT),**LE()},livefx=[DT],**KL)),
 ('In the same',klas(FR((-1.0,5.6,6.2),(-.8,5.0,6.7),(0,.3,7.0),42),{**BP('suspicious' if 0 else 'thinking',look=(-3.5,9,7.4)),**LE()},livefx=[DT],**KL)),post=.4)
B('c06',('',klas(FR((1.0,5.0,6.2),(.8,4.6,6.8),(0,.3,7.1),42),{**BP('awe.6 think.4',look=(-6,11,10))},livefx=[DT],**KL)),
 ('You pictured',klas(FR((7,-9.6,8.4),(6,-8.6,8.2),(-2,7,7.2),24),{**LE(5),**BP('neutral'),**BF('happy')},livefx=[DT],grade='memory',**KL)),post=.5)
B('c07',('',O(klas(FR((-1.8,6.4,6.4),(-1.6,6.0,6.3),(0,.2,5.9),42),{**BP('unimpressed',k=[(.2,.25,'g:shrug')]),**LE()},livefx=[DT],**KL))),
 ("you're back",I(klas(KA((-3.4,3.0,8.4),(-4.0,4.6,8.8),(-5.6,12,9.7),None,40),{},livefx=[DW],**KL))),
 ('and you never',klas(FR((4.6,9.0,7.4),(5.2,8.6,7.2),(1.4,.2,5.6),30),{**BP('laughing',look='best'),**BF('laughing',look='boy'),**LE()},livefx=[DW],**KL)),
 ('But you should',klas(KA((-5.6,4.4,9.2),(-5.9,6.0,9.6),(-6.2,12,10.2),None,46),{},livefx=[DT],grade='memory',**KL)),post=.7)
B('c08',('',den(K('cu','boy',az=-8,h=.0,move='push',lens=46),boyat(D0,0,'joy.9 loud'),clock=(16,0),alone=1)),
 ('Breakfast',I(above(KA((-4,-15,2.6),(-3,-13,2.4),(.6,4,3.0),None,27),boyat((0,0),.2,'content',z=UPZ,look=(-3,-9,4),noblob=1,hold=[('slice','R','main',(0,0,0),.9),('ycup','L','main',(0,0,0),1.)],p=A_(aR=(.6,-1.4,6.0),aL=(-1.1,-1.3,5.0))),livefx=[moving.birds((14,40),6,12,9),*PO('boy')],alone=1))),
 ('Homework at',I(floe(KA((-8,-17,3.4),(-7,-16,3.6),(1,2,4),None,28),boyat((0,0),.15,'cold.7 brave.3',shake=.8,hold=[('openbook','LR',('main','other'),(0,0,0),1.1)],p=A_(aR=(.6,-1.45,4.9),aL=(-.6,-1.45,4.9))),livefx=[pengu((-3.6,1.6),.6,0,.95),pengu((3.8,1.2),-.7,0,.95),pengu((5.4,4.6),-.4,0,.9),*PO('boy')],alone=1))),
 ('The big final',arena(KA((-60,-30,20),(-46,-25,15),(30,8,12),(36,8,11),20),{**team()},livefx=[flashes(90)],alone=1)),
 ('Best seat',I(arena(KA((36,-15,3.2),(37,-14,3.6),(46,2,6.0),None,24),{**{k:x for k,x in team([(46,0)]).items()},'boy':P((46,0),-.3,'proud',p=A_(aL=(-1.9,-.6,7.2),aR=(1.9,-.6,7.2),kL='open',kR='open'))},livefx=[flashes(),*PO('boy')],alone=1))),post=.3)
B('c09',('',arena(K('mcu','boy',az=-10,h=.1,move='push',lens=36),{'boy':P((46,0),.1,'surprised',look=(52,-9,8),beat=[(.45,dict(f='ouch',hl=.3,dur=.1))])},livefx=[lambda T,s,u,q,t:T.P.t.put('football',M_((56-10.2*min(1,q/.42)-(0 if q<.42 else 8*(q-.42)),-9+8.0*min(1,q/.42)-(0 if q<.42 else 8*(q-.42)),8.6-(0 if q<.42 else 22*(q-.42)**2)+1.6*math.sin(min(1,q/.42)*3.14),),(t*400,t*300,0)),1.15),flashes(40)],alone=1)),post=.65)
B('c10',('',den(KA((-2.6,-8.6,5.4),(-3.4,-7.0,5.6),(-6.4,8,7.4),None,30),dict(boy=P((-5.0,3.6),PI_-.2,'hope.5',look=(-6.6,14,14))),**NI)),
 ('And you think',O(den(K('cu','boy',az=-14,h=.0,move='push',lens=48),boyat((-4.0,.6),.2,'think.5 up',look=(-6,-8,12),beat=[(.55,dict(f='dare'))]),**NI))),post=.2)
B('c11',('',I(moon(KA((-15,-28,10),(-12,-24,8.6),(3,24,15),(3,24,14.5),19),{'boyk':P((0,0),(-2,-14),'awe.8',z=MZ,look=(-4,-12,5))},livefx=PO('boyk'),alone=1),.45)),
 ('You hold',moon(K('cu','boyk',az=-12,h=.0,move='push',lens=46),{'boyk':P((0,0),(-3,-14),'neutral',z=MZ,k=[(.0,.05,dict(puff=1.,ms=0,mo=0,mw=.12))])},alone=1)),
 ('No wind',moon(K('cu',(0,-.5,MZ+.9),az=-24,h=.9,move='push',lens=44),{'boyk':P((0,0),(-6,-14),'neutral',z=MZ,tL=.4,k=[(.2,.2,dict(tL=.3,tR=-.3)),(.6,.2,dict(tL=-.3,tR=.3))])},alone=1,ok='CUT NONE HIDE SMALL AWAY')),
 ('Just your own',moon(K('ms','boyk',az=24,h=.1,move='orbit',lens=34),{'boyk':P((0,0),(5,-14),'awe.6 calm.4',z=MZ,look=(16,150,40),p=A_(aR=(.35,-1.15,5.6),kR='flat',aL=(-1.2,-.3,4.1)))},alone=1)),
 ('And the whole',moon(KA((-2.6,-9.5,7.4),(-1.8,-7.8,7.6),(6.0,50,20),(6.6,50,20.5),30),{'boyk':P((0,0),(16,150),'amazed',z=MZ,look=(16,150,40),steady=1,p=dict(aR=(.55,-1.3,8.2),kR='pinch',dR=(-.2,-.4,.9),_arms=1))},alone=1)),post=.7)
B('c12',('',O(moon(K('mcu','boyk',az=10,h=.0,move='push',lens=40),{'boyk':P((0,0),(1,-14),'content',z=MZ)},alone=1))),
 ('Home',I(den(K('ms','boyk',az=-12,h=.1,move='push',lens=34),{'boyk':P(D0,0,'joy.8')},livefx=PO('boyk'),clock=(20,30),**NI))),
 ('And your watch',den(WC(D0),{'boyk':P(D0,0,'curious',on=['watch'],p=WR)},clock=(20,30),solid=0,**NI)),
 ('Cheap watch',den(K('mcu','boyk',az=8,h=.0,move='push',lens=42),{'boyk':P(D0,0,'unimpressed',on=['watch'],p=WR,look=(1.5,-5,4.6),beat=[(.5,dict(f='smug',look=(1,-9,7)))])},clock=(20,30),**NI)),post=.45)
B('c13',('',den(K('mcu','sister',az=14,h=.1,move='push',lens=42,rel=0),dict(sister=P(SD,.2,'awe.8 joy.5',look=(-1.4,-12,7.6),beat=[(.5,dict(f='hope.9'))],**CR)),clock=(20,31),**NI)),
 ('Next time',den(KA((-7.4,-10,5.2),(-6.8,-9.6,5.2),(-.8,-3.3,5.2),None,29),dict(boyk=P(D0,-.3,'distracted' if 0 else 'smile',look=(2.6,-8,5),on=['watch'],p=WR),sister=P(SD,1.2,'hope.4 sad.4',look='boyk',**CR)),clock=(20,31),**NI)),post=.6)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots2.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots3.py')).read())
START=0; END=T[0]; KEY=set(); HITS=[]
