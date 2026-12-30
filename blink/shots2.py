# ================================================================ d: somebody needs help
DA_=dict(clock=(16,20),alone=1); OM='uncle2'; OX=(30.,-.2); RZ_=.55
STUCK=lambda f='pain.6 fear.5',**k:{OM:P(OX,.35,f,z=RZ_,**{**dict(p=A_(cp=.70,pz=-.35,fL=(-.45,-.9,0),fR=(.40,.55,0),aL=(-.35,-1.5,2.4),aR=(.55,-1.4,2.4),kL='grip',kR='grip')),**k})}
B('d01',('',den(K('ms','boy',az=-14,h=.1,move='push',lens=34),boyat(D0,.1,'calm.6 joy.3',hold=[('openbook','LR',('main','other'),(0,0,0),1.1)],p=A_(aR=(.6,-1.45,4.8),aL=(-.6,-1.45,4.8))),**DA_)),
 ('you hear',O(den(K('cu','boy',az=10,h=.0,move='push',lens=48,amt=.6),boyat(D0,-.2,'surprise.8 fear.3',look=(-5,-8,9)),**DA_),.14)),post=.3)
B('d02',('',I(rail(KA((18,-22,4.6),(20,-20,4.8),(29,0,5.0),None,27),STUCK(),alone=1))),
 ('His foot',rail(K(4.8,(30.0,-.6,1.5),az=-24,h=2.6,move='push',rel=0,lens=44),STUCK(shake=.8),alone=1,ok='CUT NONE HIDE SMALL AWAY')),
 ('And the express',rail(KA((40,-9.6,2.2),(38,-9.0,2.4),(4,0,5.6),(10,0,6.0),25,roll=-6),{},livefx=[express_(lambda q,t:-46+40*q,n=5)],alone=1)),
 ('It never',rail(K('cu',OM,az=-26,h=.1,move='push',lens=44,amt=.6),STUCK('fear.9 loud',look=(-30,0,8),shake=1.2,p=A_(cp=.1,aL=(-.9,-1.3,5.6),aR=(.9,-1.3,5.6),kL='open',kR='open')),glows=[((26,-3,8),(1.,.85,.6),6.)],alone=1)),post=.2)
B('d03',('',rail(KA((42,-10.5,4.4),(41,-10.0,4.6),(20,0,5.6),(22,0,5.8),24,roll=5),STUCK('fear.9 loud'),livefx=[express_(lambda q,t:-14+22*q,n=4)],alone=1)),
 ('Two',rail(K('mcu','boy',az=20,h=-.2,move='push',lens=40,amt=.8),boyat((24,-13),2.4,'brave.9',look=(30,0,5)),alone=1)),
 ('One',rail(K('xcu','boy',az=-10,h=.0,move='push',lens=60,amt=.35),boyat((24,-13),0,'brave.8 quiet',look=(24,-20,8)),alone=1)),
 ('Blink!',rail(KA((44,-15,4.2),(42,-14,4.4),(28,0,5.0),None,26),{**STUCK('surprise.8',p=A_(cp=.1,aL=(-.9,-1.3,5.6),aR=(-.2,-1.5,4.6))),'boy':P((32.4,-2.4),1.9,'effort.7 brave.5',z=.3,look=OM,p=A_(aL=(-1.0,-1.5,5.2),aR=(.6,-1.7,5.2),kL='grip',kR='grip'))},livefx=[express_(lambda q,t:-2+34*q,n=5),pop_('boy',.0,.4),gone_('boy',.55),gone_(OM,.55,mark=0),fx.dustcloud((30,-2,.4),.5,2.4,'#E4DCC8',18,2.)],alone=1)),post=.55)
YB=(-6.,-7.); BE=lambda:[put('bench',(-6.,-6.6),.30,(0,0,0),1.25)]; BZ=.30
PAIR=lambda f1='shut fear.4',f2='joy.5 pride.4',**k:{OM:P((-7.6,-7.0),.12,f1,seat=2.2,z=BZ,p=A_(aL=(-1.0,-1.0,3.8),aR=(1.05,-1.25,4.0),kL='flat',kR='flat')),'boy':P((-4.4,-7.0),-.12,f2,seat=2.2,z=BZ,look=OM,p=A_(aR=(1.05,-.95,3.9),kR='flat'),touch=[dict(hand='L',who=OM,at='hand',side=1,on=(0,1))],**k)}
yd=lambda c,cast=None,**k:town(c,cast,**{**dict(alone=1),**k})
B('d04',('',I(yd(KA((-8.6,-23,5.4),(-7.6,-21.4,5.6),(-6,-6,4.6),None,30),PAIR(),livefx=BE()+PO(OM)+PO('boy',s=.7)))),
 ("He's holding",yd(K(4.4,(-6.0,-8.0,3.4),az=-6,h=1.0,move='push',rel=0,lens=44),PAIR(),livefx=BE(),ok='CUT NONE HIDE SMALL AWAY')),
 ('He still has',yd(K('mcu',OM,az=-10,h=.0,move='push',lens=42),PAIR(),livefx=BE())),post=.6)
B('d05',('',lane(KA((-1.6,-19.6,1.5),(-1.2,-18.4,1.4),(0,-10,6.0),(0,-10,6.8),27),boyat((0,-10),.0,'pride.9 joy.4',p=A_(aL=(-1.25,-.2,4.7),aR=(1.25,-.2,4.7),kL='fist',kR='fist',cp=-.12,hp=-.08)),alone=1)),
 ('So you listen',O(lane(K('mcu','boy',az=22,h=.0,move='push',lens=42),boyat((0,-10),.1,'think.6 brave.4 left',look=(-5,-18,9),p=A_(aR=(1.25,-.30,7.6),kR='flat',dR=(-.1,-.5,.9),aL=(-1.2,-.3,4.1)),beat=[(.5,dict(f='surprise.7',look=(5,-18,9)))]),alone=1))),post=.3)
b2=boat(0,0,(2.35,1.85)); b1=boat(0,0,.35)
B('d06',('',brine(KA((-30,-32,13),(-26,-28,11),(0,2,4.5),None,27),{'sailor':deck(b2,rot=PI_/2,f='fear.8 brave.3',look=(60,30,20))},livefx=[b2],**STORM)),
 ('a hundred',brine(K('ms','sailor',az=-20,h=.2,move='follow',lens=34),{'sailor':deck(b1,(1.2,-1.55,2.74),rot=.2,f='fear.9 loud',shake=1.,p=A_(cp=.1,aL=(-1.4,-1.0,6.8),aR=(1.4,-1.0,6.8),kL='open',kR='open'))},livefx=[b1],**STORM)),
 ('Got you',I(brine(K('mws',('sailor','boy'),az=-8,h=.3,move='follow',lens=32,rel=0),{'sailor':deck(b1,(1.0,-1.55,2.74),rot=.4,f='surprise.9 loud'),'boy':deck(b1,(4.9,-1.5,2.74),rot=-.5,f='brave.8 joy.3',look='sailor',p=A_(aL=(-1.2,-1.5,5.0),aR=(.4,-1.7,5.0),kL='grip',kR='grip'))},livefx=[b1,pop_('boy',.0,.4)],**STORM),.12)),
 ('Dry socks',I(home(K('mws',('sailor','boy'),az=6,h=.2,move='push',lens=31,rel=0),{'sailor':P((7.6,6.6),.15,'relief.8 joy.4',seat=2.4,hold=[('cup','R','main',(0,0,0),1.3)],p=A_(aR=(.5,-1.4,5.1),aL=(-1.1,-.9,3.9))),'boy':P((12.4,5.0),-.7,'pride.6 joy.6',look='sailor',hold=[('sock3','R','main',(0,0,0),1.0),('sock1','L','main',(0,0,0),1.0)],p=A_(aR=(1.15,-1.3,5.0),aL=(-1.15,-1.3,4.8)))},livefx=[*PO('boy',s=.8)],alone=1,clock=(16,40)))),post=.35)
LM='worker'
B('d07',('',dune(KA((-8,-20,4.0),(-5,-19,4.0),(1,2,5),None,27),{LM:W((-4,0),(1.2,0),'tired.8 hungry.4',walk='tired',look=(8,-4,3))},alone=1)),
 ('One more step',dune(K('mcu',LM,az=-14,h=.0,move='push',lens=40),{LM:P((1.6,0),.2,'tired.9 pain.3',p=A_(cp=.3,cl=.12,aL=(-1.0,-.5,3.6),aR=(1.0,-.5,3.6)),beat=[(.6,dict(cl=.30,cp=.42,dur=.4))])},alone=1)),
 ('Water!',I(dune(K('mws',(LM,'boy'),az=-6,h=.2,move='push',lens=31,rel=0),{LM:P((0,0),.7,'surprise.6 joy.8',look='boy',p=A_(aL=(-.6,-1.6,5.6),aR=(.8,-1.6,5.6),kL='open',kR='open')),'boy':P((4.2,-.4),-.8,'joy.7 pride.4',look=LM,hold=[('bottle','R','main',(0,0,0),1.35)],p=A_(aR=(.1,-1.85,4.7),aL=(-1.2,-.4,4.2)))},livefx=PO('boy'),alone=1),.14)),post=.4)
KD='gopi'; FR_=lambda s=1.5:[fx.fire((RF[0]-5.6,RF[1]+1.4,RZ-.6),s,8,.8),fx.fire((RF[0]+6.4,RF[1]+1.8,RZ-.6),s*1.15,8,.8),fx.smoke((RF[0]-6,RF[1]+3,RZ+3),1.6),fx.smoke((RF[0]+7,RF[1]+3,RZ+3),1.8)]; RL=dict(mood='gold',alone=1)
KR=lambda f='fear.8 tears',**k:{KD:P((RF[0]-.6,RF[1]),.1,f,z=RZ,**{**dict(seat=.55,legs='tuck',p=A_(cp=.25,aL=(-.5,-1.2,3.6),aR=(.5,-1.2,3.6),kL='grip',kR='grip')),**k})}
BR=lambda f='love.6 calm.4',**k:{'boy':P((RF[0]+3.0,RF[1]),-.25,f,z=RZ,**{**dict(seat=.75,legs='cross',look=KD,p=A_(cp=.18,aL=(-.8,-1.0,3.2),aR=(.9,-1.1,3.2),kL='flat',kR='flat')),**k})}
B('d08',('',lane(KA((-19,-12,9),(-17,-10,10),(-7.4,10,15.4),None,30),KR(),livefx=FR_(1.9),**RL)),
 ("He won't",lane(KA((RF[0]-3.4,.8,RZ+4.2),(RF[0]-2.8,1.8,RZ+4.0),(RF[0]-.5,RF[1],RZ+2.6),None,38),KR(shake=.8),livefx=FR_(),**RL)),
 ('So you sit',I(lane(KA((RF[0]+4.4,-3.6,RZ+4.4),(RF[0]+3.6,-2.6,RZ+4.2),(RF[0]+.8,RF[1],RZ+3.2),None,35),{**KR('surprise.5 fear.4 tears',look='boy'),**BR()},livefx=FR_()+PO('boy',s=.7),**RL))),
 ('Close your',lane(KA((RF[0]+4.2,1.2,RZ+5.6),(RF[0]+4.0,1.8,RZ+5.5),(RF[0]+1.4,RF[1],RZ+4.0),None,33),{**KR(look='boy'),**BR()},livefx=FR_(),**RL)),
 ('Think of',O(lane(KA((RF[0]-2.6,2.2,RZ+3.6),(RF[0]-2.0,3.2,RZ+3.4),(RF[0]-.4,RF[1],RZ+2.7),None,42),{**KR('shut love.5 tears'),**BR('shut')},livefx=FR_(),**RL),.4)),post=.5)
B('d09',('',I(lane(KA((-3,-24.6,5.4),(-2.4,-22.4,5.2),(-1,-10,4.6),None,31),{'lass':P((-3.0,-10.4),H2-.5,'love.8 tears relief.5',look=KD,p=A_(cp=.45,hp=.1,pz=-.5,aL=(-.4,-1.9,4.2),aR=(.9,-1.9,4.0),kL='open',kR='open')),KD:P((-.4,-10.8),-H2+.3,'joy.7 relief.5',look='lass',p=A_(aL=(-1.2,-1.4,6.0),aR=(1.2,-1.4,6.0),kL='open',kR='open')),'boy':P((4.4,-10),-.9,'love.5 pride.5',look=KD)},livefx=PO(KD,s=.7)+PO('boy',s=.8)+[fx.smoke((-14,24,18),2.4)],**RL),.3)),post=1.1)
B('d10',('',town(KA((-15,-17,6),(-11,-16.4,6),(2,7,5),None,25),crowd(['aunty0','uncle0','stu5','lass','stu2','rider'],(-14,16,3,10),7,0.,.7,D=2,v=(5,7)),alone=1)),
 ('The newspapers',town(K('ms','uncle0',az=-12,h=.0,move='push',lens=35),{'uncle0':P((0,4),.1,'surprise.6 awe.4',hold=[('newspaper','LR',('main','other'),(-14,0,0),1.12)],p=A_(hp=.2,aL=(-1.15,-1.45,4.8),aR=(1.15,-1.45,4.8)))},alone=1)),
 ('in a blue',town(K('mws','boy',az=34,h=.1,move='follow',lens=32,rel=0),{'boy':W((-5,1.4),(3,1.4),'cocky',look=(16,-12,7),p=A_(kL='pocket',kR='pocket',aL=(-.95,-.55,3.9),aR=(.95,-.55,3.9))),'uncle0':P((-5.4,5.6),.6,'surprise.7',look='boy',hold=[('newspaper','R','main',(-14,0,0),1.0)])},alone=1)),post=.4)
DR=lambda **k:dict(hold=[('crayon','R','main',(0,0,0),1.1)],p=A_(cp=.22,hp=.18,aR=(.45,-1.75,4.3),aL=(-.7,-1.5,4.0),kL='flat'),look=(-12.4,.6,4.2),**k)
EV2=dict(mood='lamp',alone=1,clock=(19,20))
B('d11',('',home(TW(27),{**SI('calm.5 joy.4',**DR()),**BO('proud',beat=[(.5,dict(f='think.4 left',look=(-2,-4,8)))]),**MU()},livefx=table_(draw=1),**EV2)),
 ('The soup',home(KA((-11.6,-4.4,7.6),(-11.8,-3.4,7.2),(-12.4,.8,4.1),None,46),{**SI('calm.6',**DR())},livefx=table_(draw=1,moth=0),ok='CUT NONE HIDE SMALL AWAY',**EV2)),
 ('The lamp',home(KA((-8.6,-5.4,7.6),(-9.0,-4.6,7.8),(-11,1.2,9.2),None,42),{},livefx=table_(),**EV2)),
 ('You. And',home(K('mcu','boy',az=-12,h=.0,move='push',lens=42),{**BO('tired.3 think.4 right',look=(-2,-4,8),shake=.3)},livefx=table_(),**EV2)),
 ('And every evening, she',home(K('cu','sister',az=8,h=.1,move='push',lens=46,rel=0),SI('hope.6 love.4',beat=[(.4,dict(f='hope.9'))]),livefx=table_(),**EV2)),post=.35)
B('d12',('',home(KA((-7.6,-6.6,7.2),(-8.0,-6.0,7.2),(-11.8,4,6.4),None,36),{**SI('hope.9 joy.4'),**BO('brave.4 think.4',look=(-2,-4,8))},livefx=table_(),**EV2)),
 ('Next time!',home(KA((-5.4,-8.8,7.4),(-5.8,-8.2,7.2),(-10.8,3.6,6.0),None,31),{**SI('hope.4 sad.3',beat=[(.6,dict(f='sad.5 surprise.3'))]),'boy':P((-7.0,-1.4),.2,'brave.7 joy.4',look=(-3,-9,8),p=A_(aR=(1.3,-.9,7.4),kR='fist',aL=(-1.2,-.3,4.2)))},livefx=[*table_(),gone_('boy',.62)],**EV2)),post=.95)
# ================================================================ e: further
B('e01',('',lane(KA((-7,-22,3.0),(-6.4,-20.6,2.8),(0,-9,7.4),(0,-9,8.6),26),boyat((0,-10),PI_-.4,'think.6 up',look=(4,10,30)),mood='gold',alone=1)),
 ('So you look',O(lane(K('mcu','boy',az=-12,h=-.4,move='push',lens=42,dz=.7),boyat((0,-10),.1,'awe.6 hope.5 up',look=(-3,-20,20)),mood='gold',alone=1))),post=.15)
B('e02',('',I(mars(KA((-6,-26,5.4),(-3,-23,5.2),(3,6,7),None,23),boyat((0,0),.2,'awe.9'),livefx=PO('boy'),alone=1),.3)),
 ('The sand',mars(K('ws','boy',az=30,h=-.6,move='orbit',lens=25,amt=22),boyat((0,0),.4,'joy.8 awe.4',p=A_(aL=(-1.8,-.4,6.0),aR=(1.8,-.4,6.0),kL='open',kR='open')),alone=1)),
 ('Only the sunset',mars(KA((9,-22,3.4),(7,-19,3.6),(-7,20,10),None,27),boyat((0,0),PI_-.25,'awe.8'),mood='gold',alone=1)),post=.65)
B('e03',('',mars(KA((2,-21,4.6),(2.6,-19.6,4.8),(5,2,5),None,28),boyat((3.0,-.6),1.1,'joy.8',look=(11,3,6),p=A_(aR=(1.6,-.8,7.6),kR='open',aL=(-1.2,-.3,4.1)),beat=[(.3,dict(aR=(2.1,-.8,7.2),dur=.2)),(.45,dict(aR=(1.5,-.8,7.7),dur=.2)),(.6,dict(aR=(2.1,-.8,7.2),dur=.2))]),mood='gold',alone=1)),
 ('And your dinner',home(KA((-8.4,-3.4,8.8),(-8.6,-2.6,8.4),(-9.0,2.0,4.3),None,42),{},livefx=table_(hot=0),**{**EV,'clock':(19,44)})),post=.4)
EM=dict(mood='lamp',alone=1,clock=(19,44))
B('e04',('',home(K('mcu','mother',az=-12,h=.1,move='push',lens=40,rel=0),dict(mother=P((-5.4,-1.6),.3,'anger.7 loud',look=(-1,-9,7),p=A_(aL=(-1.25,-.2,4.6),aR=(1.35,-1.3,6.4),kL='fist',kR='point'),beat=[(.5,dict(aR=(1.2,-1.6,6.0)))])),**EM)),
 ("We've been",home(KA((-9.6,-13.6,6.4),(-8.6,-12.6,6.3),(-4.6,-1,5.8),None,28),dict(mother=P((-6.6,-1.6),.7,'anger.6 worry.4',look='boy',p=A_(aL=(-1.25,-.2,4.6),aR=(1.25,-.2,4.6),kL='fist',kR='fist')),father=P((-10.2,-.4),.6,'worry.7',look='boy'),boy=P((-1.6,-2.6),-.9,'caught',look='mother')),**EM)),post=.35)
B('e05',('',home(K('mcu','boy',az=-10,h=.0,move='push',lens=42),boyat((-1.6,-2.6),-.2,'surprise.4 think.6',on=['watch'],p=WR,look=(-1.4,-4.6,4.8),beat=[(.45,dict(f='worry.5 think.4',look=(-4,-8,7)))]),**EM)),post=.6)
B('e06',('',I(rng(KA((-15,-25,5.6),(-12,-24,5.2),(6,8,9.5),None,21),boyat((-3,-1),2.6,'awe.9'),livefx=PO('boy'),alone=1),.3)),
 ('You run',rng(KA((-16,-13,3.0),(8,-13,3.0),(-12.6,-1,5.2),(11.4,-1,5.2),27,e='l'),dict(boy=W((-14,-1),(10,-1),'joy.9 loud',mv='run')),alone=1)),
 ('Every stone',rng(KA((-12,-14.5,1.6),(-10,-14.0,1.6),(4,3,6.4),None,23),dict(boy=W((2,-1),(8,-1),'awe.6 joy.6',mv='run')),alone=1)),
 ("It's like",rng(KA((0,-31,3.4),(5,-31,3.4),(5,8,10.4),(10,8,10.4),21),dict(boy=W((-10,-1),(12,-1),'joy.9',mv='run')),alone=1)),post=.8)
ED=dict(mood='night',alone=1,clock=(21,52))
SL=lambda:{'sister':P(SS,.0,'asleep',seat=3.5,hold=[('crayon','R','main',(0,0,0),1.1)],p=A_(cp=.86,hp=.42,hl=.26,aL=(-.85,-1.65,4.40),aR=(.85,-1.70,4.42),kL='flat'))}
B('e07',('',I(home(KA((-2,-13.6,7.2),(-3.4,-12,6.8),(-9,2,5.4),None,25),boyat((-3.4,-3.0),1.9,'think.5 worry.4',look=(-11,2,6)),livefx=PO('boy')+table_(hot=0,moth=0,draw=1),**ED),.4)),
 ("Everybody's",sh('foyer')(KA((6,-9.6,7),(4,-8,6.6),(-2,8,6.4),None,24),{},**ED)),
 ('And your sister',home(KA((-9.0,-6.0,7.4),(-9.8,-4.6,6.8),(-12.4,3.0,5.0),None,34),SL(),livefx=table_(hot=0,moth=0,draw=1),ok='HIDE',**ED)),
 ('Next to',home(KA((-6.6,-3.6,6.8),(-7.4,-2.6,6.4),(-9.6,2.2,4.3),None,36),SL(),livefx=table_(hot=0,moth=0,draw=1),ok='HIDE CUT AWAY NONE SMALL',**ED)),post=.75)
B('e08',('',home(WC((-4.,-3.)),boyat((-4.,-3.),0,'worry.5',on=['watch'],p=WR),solid=0,mood='night',alone=1,clock=(19,12))),
 ('The clock on',home(KA((11,-2.0,10.0),(13,1.6,10.8),(17.2,12,11.7),None,42),{},mood='night',alone=1,clock=(22,0))),post=.7)
B('e09',('',home(K('cu','boy',az=-10,h=.0,move='push',lens=46,amt=.5),boyat((-4.,-3.),0,'think.8 worry.4',on=['watch'],p=WR,look=(-3.8,-5,4.6),beat=[(.6,dict(f='dawning',look=(4,2,11)))]),**ED)),
 ("You're so close",home(K('xcu','boy',az=6,h=.0,move='push',lens=58),boyat((-4.,-3.),0,'surprise.4 think.6 worry.4',look=(-3,-9,8)),**ED)),
 ("But you're four",home(K('mcu','boy',az=14,h=.0,move='push',lens=40),boyat((-4.,-3.),.1,'tired.6 think.2',p=A_(aL=(-1.2,-.3,4.1),aR=(.35,-1.2,6.3),kR='flat'),beat=[(.15,dict(f='tired.9 loud',hp=-.22)),(.7,dict(f='tired.8',hp=.05))]),**ED)),
 ('And you go',den(KA((-3.6,-8.6,8.2),(-2.6,-7.4,7.6),(2.6,6.6,3.8),None,28),BEDB('asleep'),livefx=[COV],mood='night',alone=1,clock=(22,10))),post=.75)
# ================================================================ f: one more
B('f01',('',home(KA((-3.0,-13,8.2),(-4.4,-11.2,7.8),(-11,3,5.8),None,24),{**SI('joy.6'),**BO('joy.4 calm.5'),**MU('love.5 joy.4'),**DA('joy.5')},livefx=table_(),**EV)),
 ('Seven forty',home(KA((12,1.0,10.6),(13,3.0,11.0),(17.2,12,11.7),None,44),{},**EV)),
 ('Soup.',home(KA((-12.2,-3.0,8.8),(-12.4,-2.0,8.4),(-12.9,2.0,4.3),None,42),{},livefx=table_(moth=0),**EV)),
 ("Everybody's",home(TW(27),{**SI('joy.8 loud',look='father'),**BO('joy.6',look='father'),**MU('joy.6'),**DA('joy.8 loud',p=A_(aL=(-1.4,-1.2,6.0),aR=(1.2,-1.0,5.0),kL='open'))},livefx=table_(),**EV)),
 ('For once',home(K('mcu',('sister','boy'),az=0,h=.0,move='push',lens=36,rel=0,k=1.25),{**SI('love.8 joy.4'),**BO('love.5 joy.5')},livefx=table_(),**EV)),post=.55)
STAR=lambda s=2.1,at=(-14.9,12.4,10.0):(lambda T,sh_,u,q,t:(fx.ember(T,at,(.30+.05*math.sin(t*7))*s,'#FFB08A',1.),fx.ember(T,at,(.62+.14*math.sin(t*5))*s,'#FF7A5A',.55),T.glows.append((at,(1.,.55,.4),.9*s))) and None)
B('f02',('',home(KA((-10.6,-1.0,8.6),(-11.6,1.4,9.0),(-14.6,12,9.7),None,44),{},livefx=[STAR(),*table_(moth=0)],**EV)),
 ('And around',home(K('cu','boy',az=-8,h=.0,move='push',lens=46,amt=.5),BO('dreamy',look=(-8,-5,12)),livefx=[STAR(),*table_()],**EV)),
 ("You've seen",ast(KA((12,-22,3.0),(10,-20,3.4),(18,60,30),(18,60,32),26),{},grade='memory',alone=1)),post=.4)
B('f03',('',home(K('cu','boy',az=10,h=.0,move='push',lens=48,amt=.5),BO('plotting',look=(-8,-5,12),beat=[(.5,dict(f='dare',look=(-8,-6,8)))]),livefx=table_(),**EV)),
 ('The soup',home(KA((-8.2,-2.6,8.2),(-8.4,-1.8,7.8),(-8.9,2.0,4.4),None,44),{},livefx=table_(moth=0),**EV)),post=.45)
B('f04',('',home(K('cu','sister',az=8,h=.1,move='push',lens=46,rel=0),SI('hope.9 love.4'),livefx=table_(),**EV)),
 ('Next time',home(KA((-6.4,-7.4,7.2),(-6.8,-6.8,7.0),(-10.4,3.8,6.1),None,34),{**SI('sad.4 hope.3'),**BO('joy.7 brave.4',look=(-8,-5,9),beat=[(.4,dict(aL=(-1.5,-1.2,6.6),kL='open'))])},livefx=table_(),**EV)),
 ("Don't touch",home(KA((-5.0,-7.4,7.8),(-5.4,-6.6,7.6),(-9.6,3.0,5.8),None,33),{**SI('joy.4'),**BO('sly.5 joy.6',look='sister',p=A_(cp=.1,aL=(-1.1,-1.2,4.3),aR=(.95,-1.65,4.75),kR='point',dR=(.1,-.6,-.8)))},livefx=table_(),ok='HIDE CUT',**EV)),post=.7)
B('f05',('',home(K('cu','boy',az=0,h=.0,move='push',lens=50,amt=.45),BO('dare',look=(-9,-9,9)),livefx=table_(),**EV)),
 ('What would',home(K('xcu','boy',az=0,h=.0,move='push',lens=60,amt=.30),BO('brave.4 quiet',look=(-9,-14,8.6),steady=1),livefx=table_(),**EV)),post=3.2)
B('f06',('',O(home(K('xcu','boy',az=0,h=.0,move='still',lens=64),BO('closed',steady=1),livefx=table_(),**EV),.55)),post=.75)
