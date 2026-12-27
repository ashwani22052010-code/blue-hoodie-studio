# ================================================================ e: the rules, the greed, the moon
KT=onhead('kitten','boy',(0,0,1.0),(0,0,-90),.66)
SIT=(1.2,7.45)
LAP=dict(aL=(-.85,-1.35,3.35),aR=(.85,-1.35,3.35),kL='relax',kR='relax',_arms=1)
sitp=lambda f='thinking',**k: P(SIT,(0,-8),f,seat=2.3,**{**dict(p=LAP),**k})
B('e01',('',lane(K('ws','boy',az=16,h=.9,move='push',lens=26,drop=1.2),{'boy':sitp('unimpressed',look=(-2,-6,5))},livefx=[KT,still('cat1s',(-3.4,5.2),-1.9,.58,.9),still('dogsit',(4.6,4.6),-2.2,0,1.05),cars(8)])),
 ('And you finally',lane(K('mcu','boy',az=-10,h=.3,move='push',lens=42,drop=-.45,k=1.18),{'boy':sitp('thinking',look=(-3,-7,8),k=[(.55,.12,'f:amazed')])},livefx=[KT])),post=.35)
B('e02',('',lane(KA((-3.8,-3.6,5.6),(-3.3,-2.8,5.7),(3.4,8.6,5.6),None,28),{'boy':sitp('curious',look=(6.2,10.8,7)),'mother':P((5.4,10.0),(3,0),'singing',loop='dance',hold=[('cup','R','main',(0,0,90),1.)],p=dict(aR=(.7,-1.6,5.2),_arms=1),look=(4,2,6))},livefx=[KT])),
 ('She has no',lane(K('mcu','mother',az=-8,h=.1,move='push'),{'mother':P((5.4,10.0),(3,0),'content',loop='dance',look=(2,2,9))})),
 ('And you',lane(K('mcu','boy',az=8,h=.2,move='push',amt=.5,drop=-.5,k=1.0),{'boy':sitp('neutral',look=(1.6,-8,6.4),k=[(.30,.18,'f:mischievous')])},livefx=[KT])),post=.45)
B('e03',('',lane(K('ms','boy',az=-16,h=.3,move='push',lens=34),{'boy':P((-4,2.6),(-6,-8),'confident',look=(-6,-8,7.6),p=dict(aR=(1.3,-1.1,6.8),kR='point',dR=(.05,-.3,1),_arms=1))},livefx=[still('kitten',(-1.7,2.2),-2.0,.12,.9)])),
 ('You try it',lane(KA((-9.5,-8.6,2.6),(-8.5,-9.2,2.9),(-4,2.6,6.0),(-4,2.6,6.6),27),{'boy':P((-4,2.6),(-6,-8),'excited',look=(-4,-6,16),p=dict(aL=(-1.7,-.8,7.4),aR=(1.7,-.8,7.4),kL='open',kR='open',_arms=1),yak=(.1,.7))},livefx=[still('kitten',(-1.7,2.2),-2.0,.12,.9),cars(8)])),
 ('Nothing',lane(K('mcu','boy',az=4,h=.2,move='still',lens=40),{'boy':P((-4,2.6),(-4,-8),'confused',look=(-3.6,1.2,5.0),p=dict(aR=(.45,-1.7,5.2),kR='flat',dR=(-.1,-1,.1),_arms=1),k=[(.5,.2,'f:unimpressed')])})),post=.45)
B('e04',('',lane(K('mcu','boy',az=-12,h=.1,move='push',amt=.35),{'boy':P((-4,2.6),(-6,-8),'smirk',look=(-5,-8,7.4),p=dict(aR=(1.2,-1.2,6.7),kR='peace',dR=(.05,-.3,1),_arms=1),k=[(.5,.2,'f:mischievous')])})),post=.40)
DAYK=dict(clock=(11,20))
B('e05',('',home(K('ms',('boy','mother'),az=-12,h=.3,move='push',lens=34,rel=0),dict(boy=P((-9.7,7.4),(-7.0,6.4),'shy',look='mother',p=dict(aL=(-.24,-1.3,5.2),aR=(.24,-1.3,5.2),kL='flat',kR='flat',dL=(.3,-.6,.8),dR=(-.3,-.6,.8),_arms=1)),mother=P((-6.1,6.2),(-9.4,6.4),'neutral',look='boy',hold=[('plate','L','rim',(0,0,0),1.)],p=dict(aL=(-.7,-1.5,5.0),_arms=1))),**DAYK)),
 ('And she says',home(K('mcu','mother',az=4,h=.1,move='push',rel=0),dict(mother=P((-6.6,7.0),(-8,3),'unimpressed',look='boy',talk='lively',k=[(.4,.2,'f:smirk')]),boy=P((-9.9,6.2),(-7.6,7.4),'happy',look='mother')),**DAYK)),post=.40)
B('e06',('',bank(KA((-9,-15,3.0),(-7,-13.5,3.8),(6.5,1.5,9.0),(8.5,2.4,10.4),23),{'boy':P((1.0,-4.4),(6,3),'amazed',z=PV,look=(9,2.6,13),p=dict(aL=(-1.3,-.9,6.6),aR=(1.3,-.9,6.6),kL='open',kR='open',_arms=1))},livefx=[billrain((9,1),34,10,15),still('kitten',(-1.5,-4.0),-.4,PV,.9)],alone=1)),post=1.0)
grab=lambda a,z0=8.2: dict(p=dict(aL=(-1.1,-.9,z0),aR=(1.1,-.9,z0-.5),kL='claw',kR='claw',_arms=1),look=(a[0],a[1]-1,15))
B('e07',('',bank(KA((-7,-17,9.5),(-4,-15.5,8.4),(7,0,6.4),(8,0,6.8),23),{'boy':P((3.6,-4.6),(2,-12),'cheering',z=PV,**{**grab((3.6,-4.6)),'look':(6,-3,12)}),**{k:P(a,(9.6,2.6),f,z=z_,bg=1,**grab(a)) for k,a,f,z_ in(('aunty0',(5.6,1.6),'excited',0),('uncle2',(13.4,1.8),'happy',0),('oldie',(8.0,-.4),'giddy',0),('gopi',(11.2,-.8),'cheering',0),('chai',(7.0,-5.0),'amazed',PV),('worker',(16.6,-.2),'excited',0),('lass',(13.8,-5.0),'laughing',PV))},'salt':W((24,-4.8),(18,-4.6),'hyped','run',z=PV,bg=1),'tiny':W((-7,-5),(-1,-4.8),'hyped','run',z=PV,bg=1)},livefx=[billrain((9,-1),50,12,15,3)])),
 ('Your grandpa',bank(KA((-3.0,-3.2,5.6),(-2.2,-2.6,6.2),(6.6,.8,8.0),(6.8,.9,8.8),27),{'grandpa':P((6.4,.2),(8.6,3.0),'determined',z=2.6,loop='climb',look=(9,3,15)),'gopi':P((3.6,1.6),(6.4,.4),'laughing',look='grandpa')},livefx=[put('ladder',(7.1,1.1),4.9,(14,0,33),1.) if 0 else (lambda T,sh_,u,q,t:T.P.t.put('ladder2',M_((7.05,1.15,0),(-14,0,-36.3+0)),1.)),billrain((8,1),24,7,14,5)])),post=.45)
import things
things.BUILD['ladder2']=lambda:[things.rod([(q*.85,0,0),(q*.70,0,12.4)],.13,'ladw',.9,8) for q in(-1,1)]+[things.rod([(-.84+.011*i,0,.9+i*1.05),(.84-.011*i,0,.9+i*1.05)],.09,'ladw',.7,8) for i in range(11)]
GRB=dict(clock=(17,10))
B('r01',('',home(KA((9.4,-10.8,6.8),(10.4,-10.6,6.8),(17.4,-5.4,6.4),None,27),dict(boy=P((18.6,-6.2),-PI_/2,'proud',look=(8,-6,8),p=dict(hz=.12)),mother=P((16.2,-4.2),(18.6,-6.2),'happy',look='boy',p=dict(aR=(.9,-1.7,7.2),kR='flat',dR=(0,-1,0),_arms=1))),**GRB)),
 ("You're getting",home(K('mcu','mother',az=-26,h=.0,move='push'),dict(mother=P((16.2,-4.2),(14,-9),'proud',look=(13,-9,9),p=dict(aL=(-.24,-1.25,5.5),aR=(.24,-1.25,5.5),kL='flat',kR='flat',dL=(.4,-.5,.7),dR=(-.4,-.5,.7),_arms=1)),boy=P((18.6,-6.2),-PI_/2,'happy',look=(8,-6,8))),**GRB)),post=.30)
BIG=4.2
B('r02',('',lane(KA((-1,-30.5,3.0),(1,-30.5,3.6),(17,1,15),(18,1,21),17),{'boy':P((19.5,1.0),(-6,-16),'surprised',sc=BIG,grow=(.0,BIG),look=(-10,-14,8),p=dict(cp=.10)) if 0 else P((21.5,1.0),(6,-22),'surprised',sc=BIG,look=(-2,-26,6)),'mother':P((-4.2,-4.2),(16,0),'shocked',z=PV,look=(20,0,40)),'uncle0':W((4,-21.4),(-6,-21.4),'terror','run',z=PV),'aunty1':W((8,-5),(-1,-5),'terror','run',z=PV)},livefx=[moving.birds((21,2),7,17,44)])),post=1.0)
B('r03',('',yard(KA((-46,-34,5),(-42,-34,6),(-6,18,26),(-6,18,30),20),{**pupils(4,av=[(0,14)],n=9,up=False,sit=False),'boy':P((-8,50),(-14,-30),'curious',sc=6.6,look=(-14,-10,10),noblob=1)},livefx=[moving.birds((6,36),9,20,58)])),
 ('You can also',yard(KA((-34,-34,8),(-30,-34,10),(3,24,28),(3,24,31),24),{**{k:({**x,'f':'shocked','look':(4,22,44)} if not x.get('mv') else x) for k,x in pupils(8,av=[(0,14)],n=10,up=False,sit=False).items()},'boy':P((3,33),(0,-30),'embarrassed',z=28.6,sc=BIG*.72,seat=.3,p=dict(aL=(-1.25,-1.2,2.2),aR=(1.25,-1.2,2.2),kL='flat',kR='flat',_arms=1),look=(-8,-16,4),noblob=1,k=[(.6,.2,'f:happy')])},livefx=[fx.dustcloud((3,28,29),.05,5.,'#E8D2A8')])),post=.55)
B('e08',('',bank(K('ms','boy',az=10,h=.3,move='push',lens=34),{'boy':P((3.0,-4.6),(2,-14),'smug',z=PV,look=(2,-12,8),hold=[('note4g','R','main',(0,0,0),1.6)],p=dict(aR=(.8,-1.5,5.6),_arms=1),k=[(.4,.3,'f:mischievous')]),'oldie':P((8.0,-.4),(9.6,2.6),'giddy',bg=1,**grab((8,0)))},livefx=[billrain((6,-1),30,9,13,6)])),
 ('Tonight',arena(KA((-60,-30,20),(-48,-26,15),(30,8,12),(36,8,11),20),{**team(),'boy':P((10,0),(-10,-8),'confident',look=(-20,-10,8))},livefx=[flashes(90)])),
 ('And you know',lane(K('ms',('boy','mother'),az=-20,h=.2,move='push',lens=36,rel=0),{'boy':P((-6.2,-3.9),(-7,-12),'mischievous',z=PV,look='mother',p=dict(aL=(-.25,-1.35,5.4),aR=(.25,-1.35,5.4),kL='flat',kR='flat',dL=(.4,-.6,.6),dR=(-.4,-.6,.6),_arms=1)),'mother':P((-3.0,-3.3),(-1,-9),'gentle',z=PV,look=(2,-5,7))},mood='gold')),post=.40)
B('e09',('',lane(K('ms',('mother','aunty0'),az=10,h=.3,move='push',lens=34,rel=0),{'mother':P((-3.0,-3.3),(0,-3.6),'proud',z=PV,look='aunty0',talk='lively'),'aunty0':P((.4,-4.0),(-3,-3.4),'surprised',z=PV,look='mother')},mood='gold',livefx=[cars(4)])),
 ('he could',lane(K('cu','mother',az=-10,h=.0,move='push',amt=.4,rel=0),{'mother':P((-3.0,-3.3),(-2,-9),'proud',z=PV,look=(-1.4,-9,7.4),k=[(.6,.2,'f:closed'),(.6,.2,dict(ms=.8))]),'aunty0':P((1.0,-4.0),(-3,-3.4),'amazed',z=PV,look='mother')},mood='gold')),post=.35)
B('e10',('',arena(K('cu','boy',az=8,h=.0,move='push',amt=.5),{'boy':P((10,0),(6,-14),'confident',look=(6,-14,7.6),steady=1,k=[(.35,.12,'f:closed'),(.40,.15,dict(ms=.9,mw=.3))]),'ply4':P((16,7),(8,-10),'determined',bg=1)},livefx=[flashes()])),post=.70)
KICK=dict(fR=(.55,-1.9,1.5),fL=(-.5,.1,0),cp=-.16,aL=(-1.7,-.9,5.4),aR=(1.7,.3,4.8),kL='open',kR='open',_arms=1)
B('e11',('',arena(KA((40.0,-11,2.2),(41,-10.6,2.4),(47.6,-2,4.4),(52,-1,5),24),{'boy':P((46,-2),PI_/2,'closed',p=dict(KICK,ms=.9,mw=.3),k=[(.0,.10,dict(fR=(.55,.9,.9))),(.18,.10,dict(fR=(.55,-2.0,1.6)))]),'keeper' if 0 else 'ply5':keeper()},livefx=[ballpath((47.6,-1.5,.7),(69,7,7.4),1.6,.20,.62),flashes()],alone=1)),
 (.26,arena(KA((74.5,-9,4.6),(74.2,-7,4.8),(56,1,4.2),None,24),{'boy':P((52,3),PI_/2,'closed',p=dict(ms=.9,mw=.3,cp=.3),b='stand'),'ply5':keeper('panicked',(63.0,-3),p=dict(cl=.7,cp=.2,aL=(-1.6,-.6,7.6),aR=(1.6,-.6,7.6),kL='open',kR='open',pz=-.4,_arms=1))},livefx=[ballpath((53.4,3,5.4),(68.4,-5,2.6),2.2,.0,.55),flashes(60,3)],alone=1)),
 (.44,arena(KA((58,-20,3.0),(59,-19,3.4),(64.5,-3,5),None,26),{'boy':W((58,-9),(64.6,-11.6),'closed','run',look=None,p=dict(ms=.9,mw=.3)),'ply5':keeper('confused',(62.6,3),rot=None) if 0 else keeper('confused',(62.4,3))},livefx=[ballpath((54,-14,.7),(67.5,-6,.7),.4,.1,.9),flashes(60,5)],alone=1)),
 ("You don't",arena(K('ws','boy',az=-24,h=.4,move='push',lens=26),{'boy':P((63.2,-14.6),(68,-30),'closed',p=dict(ms=.9,mw=.34,aL=(-1.3,-.9,7.6),aR=(1.3,-.9,7.6),kL='fist',kR='fist',_arms=1)),'ply3':W((52,-20),(59.4,-15.8),'cheering','run'),'ply4':W((50,-12),(60.2,-12.2),'cheering','run'),'ply0':P((56,-6),(63,-14),'shocked',look='boy',g='head')},livefx=[flashes()])),post=.45)
B('e12',('',arena(KA((55,-29,5),(51.5,-27,8.5),(46,-8,8),(46,-6,10),24),{'boy':P((46,-10),(52,-30),'closed',z=3.4,p=dict(ms=.9,mw=.34,aL=(-1.3,-.7,8.0),aR=(1.3,-.7,8.0),kL='fist',kR='fist',fL=(-.6,-1.6,-1.0) if 0 else (-.6,-.9,.6),fR=(.6,-.9,.6),_arms=1)),'ply3':P((44.4,-9.6),(50,-30),'cheering',p=dict(aL=(-1.0,-.6,7.8),aR=(1.2,-.4,8.6),kL='flat',kR='flat',_arms=1)),'ply4':P((47.6,-9.4),(50,-30),'cheering',p=dict(aL=(-1.2,-.4,8.6),aR=(1.0,-.6,7.8),kL='flat',kR='flat',_arms=1)),'ply1':P((40,-12),(46,-10),'cheering',look='boy',g='up',loop='dance'),'ply2':P((52,-7),(46,-10),'cheering',look='boy',g='up',loop='dance')},livefx=[flashes(140,4)])),
 ("And you can't",arena(K('cu','boy',az=-6,h=.0,move='push',amt=.5),{'boy':P((46,-10),(52,-30),'closed',z=3.4,p=dict(ms=.7,mw=.28),k=[(.35,.4,dict(ms=-.3,mw=.18)),(.35,.4,dict(ba=-.6))])},livefx=[flashes(90,6)],alone=1)),post=.70)
B('e13',('',lane(K('ms',('boy','mother'),az=-44,h=.3,move='follow',lens=32,rel=0),{'boy':W((14.8,-5.2),(6.8,-5.2),'proud',z=PV,look='mother'),'mother':W((12.2,-3.6),(4.2,-3.6),'laughing',z=PV,look='boy')},mood='gold')),
 ("You've got",lane(KA((-9.5,-12.5,1.6),(-9.0,-12.0,1.8),(1.2,-4.8,7),(1.6,-4.8,14),20),{'boy':P((2.2,-5.0),(-4,-14),'happy',z=PV,look=(-4,-14,8),steady=1,k=[(.18,.75,dict(hz=26.))]),'mother':P((5.2,-3.8),(2,-6),'laughing',z=PV,look='boy',k=[(.4,.2,'f:shocked')])},mood='gold')),post=.55)
UPZ=-6.15
B('e14',('',above(KA((-5,-16,3.6),(-3.6,-12.5,3.0),(1,4,3.2),(.6,4,2.8),25),{'boy':P((0,0),(-2,-9),'content',z=UPZ,look=(-6,-14,5),noblob=1,k=[(.5,.2,'f:surprised')])},livefx=[moving.birds((14,40),6,12,9)])),
 ('A bit cold',above(K('mcu','boy',az=-14,h=.5,move='push',drop=-.3,lens=44),{'boy':P((0,0),(-2,-9),'nervous',z=UPZ,look=(-4,-14,2.6),noblob=1,loop='sob')})),
 ('A pilot',above(KA((-3.6,-12,2.6),(-3.0,-11.5,2.8),(1.5,4,3.4),(3.5,6,4.0),26),{'boy':P((0,0),(1,-9),'amazed',z=UPZ,noblob=1,look=(9,13,6))},livefx=[(lambda T,sh_,u,q,t:(T.P.t.put('plane',M_((-14+22*q,15.5,6.2+.25*math.sin(t*2)),(0,-2,0)),.92),T.P.t.put('pilothand',M_((-14+22*q+11.1,15.5-2.9,7.0+.25*math.sin(t*2)),(0,16*math.sin(t*9),0)),.92)))])),
 ('You wave',above(K('ms','boy',az=6,h=.4,move='push',drop=-.4,lens=40),{'boy':P((0,0),(1,-9),'grin',z=UPZ,noblob=1,look=(8,12,6),p=dict(aR=(1.5,-.7,9.6),kR='open',_arms=1),loop='wave')})),post=.55)
BNT=dict(mood='lamp',clock=(21,30))
TUCK=dict(p=dict(cp=.34),touch=[dict(hand='R',who='boyk',at='forehead',off=(0,-.04,.06),on=(.15,1),t=.5)])
B('e15',('',den(KA((-4.2,1.0,7.4),(-3.2,1.4,7.2),(5.2,5.6,5.3),None,23),dict(boyk=bedk('sleepy',look=(4,3,8)),mother=P((4.6,3.3),(7,7),'gentle',look='boyk',p=dict(cp=.30,aL=(-.6,-1.7,4.2),aR=(.6,-1.7,4.2),kL='flat',kR='flat',_arms=1))),livefx=[covers()],**BNT)),
 ('She kisses',den(KA((-.2,8.4,7.4),(.8,8.2,7.0),(6.8,5.4,4.4),None,30),dict(boyk=bedk('content',look=(6,4,8)),mother=P((5.2,3.3),(7.4,7.0),'loving',look='boyk',**TUCK)),livefx=[covers()],**BNT)),
 ('And she says',den(KA((-.6,8.9,7.2),(.2,8.7,7.1),(6.0,5.0,6.2),None,30),dict(boyk=bedk('content',look=(6,4,8),k=[(.6,.2,'f:worried')]),mother=P((5.0,3.2),(7.4,7.0),'loving',look='boyk',p=dict(cp=.2))),livefx=[covers()],**BNT)),post=.30)
B('e16',('',den(K('cu','mother',az=-26,h=-.1,move='push',amt=.4),dict(mother=P((5.0,3.2),(3.6,-2),'loving',look=(3,-3,7)),boyk=bedk('worried')),livefx=[covers()],**BNT)),post=.15)
B('e17',('',den(KA((6.0,3.4,8.8),(6.6,4.4,7.4),(7.2,6.9,3.5),None,44),dict(boyk=bedk('shocked',look=(6,3,9),k=[(.3,.1,'f:terror')])),livefx=[covers()],**BNT)),
 (.50,lane(KA((-20,-16,3.0),(-19,-15.5,3.4),(-3,11,18),(-3,11,40),20),{'boyk':P((-6.4,8.4),(-8,-6),'terror',z=19,zto=46,noblob=1,p=dict(cp=.1,aL=(-1.5,-.6,2.6),aR=(1.5,-.6,2.6),kL='open',kR='open',fL=(-.7,.5,.3),fR=(.7,.9,.2),_arms=1))},mood='night',alone=1)),post=1.35)
MZ=moonz(0,0)
B('e18',('',moon(KA((-13,-26,9.5),(-10,-22,7.6),(3,24,15),(3,24,14.5),19),{'boyk':P((0,0),(-2,-14),'nervous',z=MZ,look=(-4,-12,5))})),
 ('No homework',moon(K('ms','boyk',az=-20,h=.2,move='push',lens=34),{'boyk':P((0,0),(-6,-14),'confused',z=MZ,look=(-7,-12,7),k=[(.35,.2,'g:shrug')])})),
 ('in your socks',moon(K('cu',(0,-.5,MZ+.9),az=-24,h=.9,move='push',lens=44),{'boyk':P((0,0),(-6,-14),'confused',z=MZ,tL=.4,k=[(.2,.2,dict(tL=.3,tR=-.3)),(.5,.2,dict(tL=-.3,tR=.3)),(.8,.15,dict(tL=.3,tR=-.3))])})),
 ('And the whole',moon(KA((-2.6,-9.5,7.4),(-1.8,-7.8,7.6),(6.0,50,20),(6.6,50,20.5),30),{'boyk':P((0,0),(16,150),'amazed',z=MZ,look=(16,150,40),steady=1,p=dict(aR=(.55,-1.3,8.2),kR='pinch',dR=(-.2,-.4,.9),_arms=1))})),post=.35)
B('e19',('',moon(KA((4,30,24),(6,46,28),(16,150,46),None,46),{'boyk':P((-40,-40),0,'neutral',z=0)},livefx=[lambda T,sh_,u,q,t:T.P.t.put('star1',M_((13.4,147,49.0),(0,8*math.sin(t*2),0)),max(.02,1.35*(.55+.45*abs(math.sin(t*3.2)))*min(1,q*3)))],alone=1)),
 ("there's one small",lane(KA((-9,-21,15),(-8.4,-14,17),(-5,12,16.5),(-7.2,12,19),26,38),{'salt':P((40,-40),0,'neutral',bg=1)},mood='night',livefx=[lambda T,sh_,u,q,t:T.glows.append(((-7.4,11.4,19.4),(1.,.78,.42),3.2))],alone=1)),post=.70)
B('e20',('',moon(KA((-6,-15,3.2),(-5,-13.5,4.4),(2,10,8),(3,14,13),22),{'boyk':P((0,0),(-4,-12),'surprised',z=MZ,zto=MZ+15,noblob=1,p=dict(aL=(-1.5,-.6,5.6),aR=(1.5,-.6,5.6),kL='open',kR='open',_arms=1),k=[(.2,.2,'f:giddy')])})),
 ('Thank goodness',den(K('ms',(5.6,6.6,4.4),az=-8,h=2.8,move='push',lens=34),dict(boyk=bedk('dizzy',k=[(.35,.2,'f:laughing')],p=dict(aL=(-1.7,-.75,5.0),aR=(1.7,-.75,5.0),kL='open',kR='open',_arms=1))),livefx=[covers(-1.6)],**BNT)),post=.60)
# ================================================================ f: the line in front of the house, and six words
Q0=[('chef',(-2.0,-3.9)),('mayor',(1.2,-4.0)),('baldy',(4.2,-3.9)),('aunty1',(7.0,-4.1)),('uncle1',(9.7,-3.9)),('netta',(12.4,-4.1)),('gopi',(14.6,-3.8)),('oldie',(17.4,-4.6)),('worker',(20.4,-4.1)),('lass',(23.2,-4.0)),('mason',(26,-4.2))]
line_=lambda skip=(): {k:P(a,(a[0]-6,a[1]-.4),('happy','proud','curious','excited','bored','smile')[i%6],z=PV,look=(a[0]-7,a[1],6.4)) for i,(k,a) in enumerate(Q0) if k not in skip}
MOMP=(-4.0,8.4); mp=lambda f='gentle',to=(-3.6,0),**k: P(MOMP,to,f,z=PORCH,**k)
PHN=dict(on=['phones'])      # the boy hears nothing: remember that
boyph=lambda f='content',**k: P((1.2,7.45),(0,-8),f,seat=2.3,**{**PHN,**dict(loop='dance'),**k,'p':{**LAP,**k.get('p',{})}})
B('f01',('',lane(KA((-16,-15,10.5),(-12,-14,8.0),(3,0,4.6),(6,0,4.6),23),{**line_(),'mother':mp('surprised',look=(-2,-4,5)),'boy':boyph('smug',look=(4,-4,5))},livefx=[cars(9)])),post=.35)
BUN=dict(hold=[('bun','LR',('main','other'),(0,0,0),1.05)],p=dict(aL=(-.6,-1.6,5.0),aR=(.6,-1.6,5.0),_arms=1))
B('f02',('',lane(K('xws','mayor',az=62,h=1.2,move='truck',lens=30,k=.8),{**line_(),})),
 ('The baker',lane(K('mcu','chef',az=8,h=.2,move='push'),{'chef':P((-3.6,3.0),-.3,'excited',look=(-6,-4,10),**BUN),**{k:x for k,x in line_(('chef',)).items() if k in('mayor','baldy')}})),
 ('The mayor',lane(K('mcu','mayor',az=-8,h=.1,move='push'),{'mayor':P((-3.6,3.0),(-7,-6),'proud',look=(-6,-6,9),p=dict(aR=(.15,-1.05,5.75),kR='flat',dR=(-1,-.1,.35),_arms=1)),**{k:x for k,x in line_(('mayor','chef')).items() if k in('baldy',)}})),
 ('And one man',lane(K('mcu','baldy',az=6,h=.1,move='push'),{'baldy':P((-3.6,3.0),(-5,-6),'shy',look=(-5,-6,9),p=dict(aR=(.55,-.75,8.0),kR='point',dR=(-.3,.2,-.8),eR=(1,-.2,-.4),_arms=1))})),post=.45)
B('f03',('',lane(KA((-1.0,-1.6,7.6),(-1.2,-.9,7.7),(-3.2,7.2,8.0),None,25),{'mother':mp('gentle',look='chef',talk='warm',yak=(0,1)),'chef':P((-5.5,4.3),(-4,8),'happy',look='mother',**BUN),'boy':boyph('content')})),
 ('She says',lane(KA((8.4,1.2,7.2),(7.4,1.0,7.0),(-1.0,7.6,6.8),(-1.6,7.6,6.8),30),{'mother':mp('loving',(-3.2,2),look='mayor',talk='warm',yak=(0,1)),'mayor':P((-3.0,3.0),(-4,8),'proud',look='mother'),'boy':boyph('singing')})),post=.35)
B('f04',('',lane(KA((-9.2,-13,6.5),(-8,-12,6.2),(3,-1,4.6),None,26),{**{k:({**x,'f':'confused','look':(x['at'][0]-1,x['at'][1]-3,8)}) for k,x in line_().items()},'mother':mp('confused',look=(0,-4,6))})),
 (.55,lane(K('mcu','baldy',az=-6,h=.1,move='still'),{'baldy':P((-3.6,3.0),(-5,-6),'worried',look=(-6,-7,9),p=dict(aR=(.50,-.52,8.95),kR='flat',dR=(-.9,.05,-.10),eR=(1,-.2,-.4),_arms=1),k=[(.5,.2,'f:sad')])})),post=.95)
B('f05',('',lane(K('mcu','mother',az=-14,h=.1,move='push',amt=.5),{'mother':mp('thoughtful',look=(-1,4,6),k=[(.45,.3,dict(ht=.12))]),'boy':boyph('content')})),
 ('Remember',lane(KA((-5.6,-2.0,5.6),(-4.0,.4,5.8),(1.2,7.4,6.2),None,38),{'boy':boyph('closed',p=dict(ms=.8,mw=.3))},livefx=[still('kitten',(3.6,7.8),-1.9,2.3,.9)])),post=.65)
B('f06',('',lane(KA((-12,-16,7),(-10,-16.5,7.4),(4,-3,4.6),(8,-3,4.6),23),{'chef':W((0,-4.0),(-9,-4.4),'grumpy',z=PV,**{k:v_2 for k,v_2 in BUN.items()}),'mayor':W((3,-4.8),(13,-4.8),'angry',z=PV,walk='proud'),'baldy':W((5.4,-3.4),(14,-3.6),'sad',z=PV,walk='tired'),'uncle1':W((9,-5),(19,-5),'annoyed',z=PV),'netta':W((12,-3.8),(22,-3.8),'annoyed',z=PV),'mother':mp('sad',look=(4,-4,5)),'boy':P((1.4,2.0),(4,-6),'annoyed',look=(8,-6,6),p=dict(aL=(-.55,-1.15,5.0),aR=(.55,-1.15,4.8),kL='fist',kR='fist',_arms=1))},mood='gold',livefx=[cars(3)])),
 ('And you get',lane(K('mcu','boy',az=8,h=.1,move='push',amt=.45),{'boy':P((1.4,2.0),(0,-7),'angry',look=(0,-8,7),k=[(.6,.2,'f:furious')])},mood='gold')),post=.40)
SK=(-13.4,8.2); sk=lambda f='tired',**k: P(SK,PI_,f,**{**dict(look=(-13.4,12,4.6),p=dict(cp=.20,aL=(-.45,-1.75,4.3),aR=(.45,-1.75,4.3),kL='grip',kR='grip',_arms=1)),**k}); N1=dict(mood='lamp',clock=(21,45))
bk=lambda f='angry',at=(-9.6,4.9),**k: P(at,SK,f,**{**dict(look='mother'),**k})
B('f07',('',home(K('ms','boy',az=22,h=.1,move='push',lens=34),dict(boy=bk('furious',p=dict(aL=(-1.3,-1.4,5.2),aR=(1.3,-1.4,5.2),kL='open',kR='open',_arms=1),yak=(0,1)),mother=sk()),**N1)) if 0 else ('',home(KA((-9.4,.0,7.0),(-9.7,.8,7.0),(-11.6,7.2,6.9),None,29),dict(boy=P((-10.4,6.6),(-13,8),'furious',look='mother',yak=(0,1),p=dict(aL=(-1.3,-1.4,5.2),aR=(1.3,-1.4,5.2),kL='open',kR='open',_arms=1)),mother=sk()),**N1)),
 ("Say I'm the best",home(KA((-6.6,8.6,7.6),(-7.0,8.5,7.6),(-12.2,7.3,7.0),None,25),dict(boy=P((-10.2,5.8),(-13,8),'furious',look='mother',yak=(0,1),p=dict(mo=.6,mw=.26,aR=(.7,-1.9,5.8),kR='point',aL=(-1.2,-.5,4.2),kL='fist',_arms=1)),mother=sk('sad')),**N1)),
 ('Come on',home(K('cu','boy',az=-4,h=-.1,move='push',amt=.5),dict(boy=P((-10.4,6.6),(-9,-2),'furious',look=(-10,0,8),p=dict(mo=.75,mw=.27),yak=(0,1),k=[(.3,.2,dict(cp=.12))])),**N1)),post=.60)
B('f08',('',home(K('ws',(-12.8,7.4,4.8),az=24,h=1.6,move='push',lens=26,amt=.3),dict(mother=sk(),boy=P((-8.8,4.8),(-12,8),'annoyed',look='mother')),**N1)),
 ('Her hands',home(KA((-11.0,11.2,7.2),(-11.3,11.1,7.0),(-13.3,9.8,4.5),None,36),dict(mother=sk(p=dict(cp=.24,aL=(-.40,-1.95,3.95),aR=(.40,-1.95,3.95),kL='relax',kR='relax',dL=(.3,-.6,-.7),dR=(-.3,-.6,-.7),_arms=1))),livefx=[lambda T,sh_,u,q,t:[fx.puff(T,(-13.4+.5*math.sin(i*2.1),10.3+.3*math.cos(i*1.7),4.35),.26,'#F4FAFF',.85,i) for i in range(9)],lambda T,sh_,u,q,t:[T.P.t.put('drop_',M_((-13.4,10.5,4.3+((t*3+k/3)%1)*.8)),.6) for k in range(3)]],**N1)),
 ("And she's so",home(KA((-9.8,11.3,6.2) if 0 else (-10.2,10.6,7.5),(-10.5,10.5,7.5),(-13.4,8.3,7.5),None,28),dict(mother=sk('tired',steady=1,k=[(.4,.3,'f:closed')])),**N1)),post=.70)
B('f09',('',home(KA((-9.9,10.6,7.4),(-10.3,10.5,7.4),(-13.0,7.8,7.3),None,27),dict(mother=sk('sad',steady=1,look=(-13.0,10.6,4.4)),boy=P((-9.0,3.6),(-12,8),'confused',look='mother')),**N1)),
 ('She says',home(K('mcu','boy',az=-6,h=.0,move='push',amt=.35),dict(boy=P((-9.4,5.0),(-11.4,0),'worried',look='mother')),**N1)),post=.55)
B('f10',('',home(K('cu','mother',az=-32,h=.0,move='push',amt=.55,lens=46),dict(mother=P((-12.3,7.2),1.9,'sad',look=(-8,6,6.4),k=[(.45,.4,'f:tearful')])),**N1)),post=1.35)
B('f11',('',home(K('ms',(17.0,11.6,11.4),az=-8,h=-1.2,move='push',lens=40,k=.6,amt=.5),{},livefx=[lambda T,sh_,u,q,t:T.P.clock(T.W,9,46,20)],dof=0,alone=1,mood='lamp',clock=(21,46))),
 ('And then',home(K('ms',(17.0,11.6,11.5),az=12,h=-.8,move='push',lens=44,k=.42,amt=.4),{},livefx=[backclock(21,46,-60000.,.12)],dof=0,alone=1,mood='lamp',clock=(21,46))),post=.70)
B('f12',('',home(K('cu','boy',az=0,h=.1,move='push',amt=.6),dict(boy=P((-9.4,5.0),(-9,-6),'shocked',look=(-6,-6,8),k=[(.35,.2,'f:scared')])),**N1)),
 ("That's twenty",home(KA((-6.0,-8.5,8.0),(-4.6,-13.0,10.6),(-11.0,5,5.4),(-10.4,5,5.2),23),dict(boy=P((-9.4,4.9),(-6,-8),'terror',look=(17,11,11)),mother=sk()),**N1)),post=.95)
# ================================================================ g: twenty four hours
MN=dict(clock=(8,10))
def gh(a,w=.12): return dict(ghost=dict(mother=a),glow=w)
B('g01',('',home(K('ms',('boy','mother'),az=-8,h=.4,move='push',lens=32,rel=0),dict(boy=P((-9,3.9),0,'laughing',seat=2.65,p=TBL,look='mother'),mother=P((-5.8,5.0),(-9,3.4),'gentle',look='boy',hold=[('plate','R','rim',(0,0,0),1.)],p=dict(aR=(.7,-1.5,5.0),_arms=1))),livefx=[put('platefood',(-9,2.1),3.98,(0,0,0),1.2)],**MN)),
 ("It's just",home(K('mcu','boy',az=6,h=.1,move='push'),dict(boy=P((-9,3.9),0,'embarrassed',seat=2.65,p=TBL,look='mother',k=[(.5,.3,'f:nervous')]),mother=P((-5.8,5.0),(-9,3.4),'smile',look='boy')),livefx=[put('platefood',(-9,2.1),3.98,(0,0,0),1.2)],**MN)),post=.40)
CX=(-7.7,9.0)
def cupfall(T,sh_,u,q,t):
    p=T.C['mother'].grip(1).translation; g=max(0,q-.46); z=p.z-.35-60*g*g
    z>.3 and T.P.t.put('cup',M_((p.x+.05,p.y-.12,z),(g*260,0,90+g*80)),1.)
B('g02',('',home(K('ms',(-7.4,7.1,6.4),az=-26,h=.4,move='push',lens=38),dict(mother=P((-8.4,7.3),(-7.0,6.0),'gentle',look=(-7.7,8.4,5.8),p=dict(aR=(.75,-1.65,5.35),kR='grip',_arms=1),k=[(.42,.15,'f:confused')])),livefx=[cupfall],ghost=dict(mother=lambda q,t:1. if q<.36 else 1-.35*min(1,(q-.36)/.2)),glow=.05,**MN)),
 ('right through',home(KA((-2.4,2.6,3.4),(-2.9,3.2,3.0),(-5.4,6.8,.8),None,38),{},livefx=[lambda T,sh_,u,q,t:T.P.t.put('cup',M_((-5.4,6.8,2.6*(1-(q/.22)**2)),(q*200,0,90)),1.) if q<.22 else T.P.t.put('cupbroken',M_((-5.4,6.8,.05),(0,0,60)),1.15)],alone=1,**MN)),post=.45)
WN=(-13.0,7.9)
B('g03',('',home(K('mcu',(WN[0],WN[1],7.3),az=-2,h=.2,move='push',lens=40,amt=.4),dict(mother=P(WN,.15,'worried',look=(-12,3,6),p=dict(aL=(-.55,-1.6,5.3),aR=(.55,-1.6,5.3),kL='open',kR='open',dL=(.2,-.7,.6),dR=(-.2,-.7,.6),_arms=1))),**gh(lambda q,t:1-.42*min(1,q*2)),**MN)),post=.85)
B('g04',('',home(K('mcu','boy',az=10,h=.1,move='hand'),dict(boy=P((-9.2,5.4),(-12,7),'panicked',look='mother',p=dict(aL=(-.8,-1.8,5.2),aR=(.8,-1.8,5.2),kL='open',kR='open',_arms=1),yak=(0,1)) if 0 else P((-9.2,5.4),(-10.6,0),'panicked',look='mother',yak=(0,1))),**MN)),
 ("I'm staying",home(K('ms',('mother','boy'),az=8,h=.3,move='push',lens=34,rel=0),dict(mother=P((-12.4,6.0),(-9,5.4),'gentle',look='boy',talk='warm',yak=(0,.5)),boy=P((-9.0,5.4),(-12,6),'scared',look='mother')),**gh(.58),**MN)),post=.50)
B('g05',('',home(K('mcu','boy',az=-12,h=.0,move='push',amt=.4),dict(boy=P((-9.2,5.4),(-9.6,0),'crying',look='mother',yak=(0,.6))),**MN)),
 ("I'm right",home(K('mcu','mother',az=6,h=.1,move='push',rel=0),dict(mother=P((-12.4,6.0),(-10,2),'worried',look='boy',k=[(.5,.3,'f:sad')])),**gh(.46),**MN)),
 ('And now you',home(K('ws',(-11.4,6.2,5.0),az=-14,h=.8,move='pull',lens=25,amt=.4),dict(mother=P((-13.4,6.4),(-10,5.8),'sad',look='boy'),boy=P((-9.4,5.4),(-12,6),'crying',look='mother')),**gh(lambda q,t:.46-.16*q),**MN)),post=.65)
PEOPLE['doc']=dict(PEOPLE['uncle1'],top='#F6F8FA',jacket='zip',jc='#F6F8FA',gap=(.30,.30,.30),slc='#F6F8FA',collar='flap',glass='round') if 'doc' not in PEOPLE else PEOPLE['doc']
B('g14',('',home(K('ws',(-10.6,6.0,5.2),az=-20,h=1.2,move='push',lens=25),dict(mother=P((-12.6,6.2),(-9,5),'sad',look='doc'),doc=P((-8.6,5.6),(-12,6),'confused',look='mother',p=dict(aR=(.55,-1.7,5.6),kR='claw',_arms=1)),father=P((-5.6,4.6),(-9,5),'worried',look='doc'),boy=P((-16.2,6.6),(-12,6),'worried',look='mother')),**gh(.34),**MN)),
 ('for a long time',home(K('mcu','doc',az=14,h=.1,move='push',rel=0),dict(doc=P((-8.6,5.6),(-10,1),'thinking',look=(-11.6,4.4,6.6),k=[(.4,.2,'f:confused')]),father=P((-5.6,4.6),(-9,2),'worried',look='doc')),**MN)),
 ('at the place',home(KA((-6.6,2.4,6.6),(-7.2,3.0,6.6),(-12.6,6.4,6.4),None,32),dict(mother=P((-12.6,6.2),(-9,3),'sad',look=(-8,2,7),k=[(.5,.3,'f:tender')])),**gh(lambda q,t:.46-.14*q,.2),**MN)),post=.60)
EV2=dict(mood='lamp',clock=(19,30))
CKC=(17.2,11.9,11.7)
B('g06',('',home(KA((15.2,1.6,9.0),(15.6,3.0,9.8),(16.3,11,10.0),None,28),dict(boy=P((15.0,10.0),PI_+.25,'determined',z=2.6,look=CKC,p=dict(aL=(-1.05,-1.1,8.6),kL='point',dL=(-.35,-.5,.8),aR=(1.2,-.4,5.4),_arms=1))),livefx=[backclock(19,30,-30000.,.0),still('stool',(15.0,10.0),0,0,1.)],alone=1,**EV2)),
 ('You lock',home(KA((17.6,-14.4,6.6),(17.9,-13.6,6.9),(18.3,-8.2,6.7),None,28),dict(boy=P((17.6,-8.0),PI_/2,'panicked',look=(19.8,-9.6,5),p=dict(aR=(.45,-1.9,4.9),kR='grip',aL=(-.7,-1.9,6.4),kL='flat',_arms=1))),alone=1,**EV2)),
 ('You hold on',home(K('ms',(9.6,7.6,5.6),az=-10,h=.4,move='push',lens=32),dict(mother=P((10.9,7.9),0,'gentle',seat=2.55,look='boy'),boy=P((8.0,7.9),.2,'worried',seat=2.55,look='mother',touch=[dict(hand='L',who='mother',at='arm',side=-1,on=(0,1))])),**gh(.40),**EV2)),post=.45)
things.BUILD['stool']=lambda:[things.box((2.3,2.0,.24),(0,0,2.48),'wood2',b=.06)]+[things.rod([(x*.75,y*.65,2.4),(x*1.0,y*.9,0)],.13,'wood',.8,8) for x in(-1,1) for y in(-1,1)]
SOF=dict(mood='lamp',clock=(23,50))
B('g07',('',home(K('ms',(9.6,7.4,5.2),az=12,h=.8,move='push',lens=34,amt=.3),dict(mother=P((10.9,7.9),-.1,'loving',seat=2.55,look='boy'),boy=P((7.8,7.9),.1,'asleep',seat=2.55,p=dict(cl=.26,hl=.34),touch=[dict(hand='L',who='mother',at='arm',side=-1,on=(0,1))])),**gh(lambda q,t:.40-.10*q),**SOF)),
 ('Holding on',home(KA((8.6,3.2,6.6),(9.0,3.8,6.4),(9.6,7.4,5.4),None,36),dict(mother=P((10.9,7.9),-.1,'loving',seat=2.55,look='boy'),boy=P((7.8,7.9),.1,'asleep',seat=2.55,p=dict(cl=.26,hl=.34),touch=[dict(hand='L',who='mother',at='arm',side=-1,on=(0,1))])),**gh(lambda q,t:.32-.16*q),**SOF)),post=1.0)
NG=dict(mood='night',clock=(3,0)); SWH=dict(hold=[('sweater','LR',('main','other'),(0,0,0),1.)])
hs=lambda f,**k: P((9.4,7.9),0,f,seat=2.55,**{**SWH,**dict(p=dict(aL=(-.5,-1.55,4.0),aR=(.5,-1.55,4.0),_arms=1)),**k})
B('g08',('',home(K('ws',(9.6,7.4,4.6),az=-20,h=1.6,move='push',lens=25),dict(boy=hs('sleepy',look=(9.4,3,4),k=[(.55,.15,'f:confused')])),alone=1,**NG)),
 ("And you're holding",home(K('mcu','boy',az=8,h=.3,move='push',amt=.4,drop=1.6),dict(boy=hs('shocked',look=(9.4,6.0,4.2),k=[(.5,.3,'f:tearful')])),**NG)),post=.95)
NTE=put('note1',(-9.8,.9),3.99,(0,0,14),1.5); PLT=[put('platefood',(-8.6,1.8),3.98,(0,0,0),1.2),put('cloche',(-8.6,1.8),4.05,(0,0,0),1.0)] if 0 else [put('platefood',(-8.5,1.7),3.98,(0,0,0),1.25)]
from PIL import Image as PI2,ImageDraw as ID2
def notepic():
    im=PI2.new('RGB',(560,420),(252,246,226)); d=ID2.Draw(im); r=random.Random(4)
    for i in range(4):
        x=50; y=70+i*78
        while x<[470,500,440,260][i]: w=r.randrange(26,74); pts=[(x+k*5,y+r.uniform(-11,11)) for k in range(w//5+1)]; d.line(pts,fill=(60,70,120),width=6,joint='curve'); x+=w+18
    d.polygon([(330,318),(352,296),(372,318),(352,346)],fill=(240,84,84)) if 0 else None; d.ellipse((316,296,344,324),fill=(240,84,84)); d.ellipse((338,296,366,324),fill=(240,84,84)); d.polygon([(318,316),(364,316),(341,346)],fill=(240,84,84)); return things._pil(im)
things.TEX['nte']=notepic; things.COL['nte']='#FBF4E0'; things.BUILD['note1']=lambda:[things.page(1.12,.84,'nte','paper',.03,(0,0,.02),things.rot(-PI_/2,0,0),th=.012)]
B('g09',('',home(K('ws',(-9.0,1.4,4.6),az=30,h=2.2,move='push',lens=25),dict(boy=W((-2.4,-1.0),(-6.4,-.2),'worried',stop=1,walk='tired',look=(-9.6,1,4.2))),livefx=[NTE]+PLT,alone=1,**NG)),
 ('Four lines',home(KA((-9.4,-1.6,7.4),(-9.6,-1.0,7.0),(-9.7,.9,4.0),None,46),{},livefx=[NTE]+PLT,alone=1,**NG)),post=.55)
rd=lambda f='sad',**k: P((-9.4,-2.4),(-8.6,-9),f,**{**dict(look=(-9.3,-4.0,5.4),hold=[('note1b','R','main',(0,0,0),1.25)],p=dict(aR=(.50,-1.70,5.2),aL=(-.62,-1.55,5.0),kL='relax',_arms=1)),**k})
things.BUILD['note1b']=lambda:[things.page(1.12,.84,'nte','paper',.03,th=.012)]
B('g10',('',home(K('mcu','boy',az=-12,h=.1,move='push',amt=.4),dict(boy=rd('worried')),**NG)),
 ('I noticed',lane(KA((4.2,.4,7.6),(3.4,1.0,7.5),(-1.4,8.0,7.2),None,30),{'mother':mp('thoughtful',(0,6),look='boy',k=[(.4,.3,'f:surprised')]),'chef':P((-6.6,4.0),(-4,8),'confused',look='mother',**BUN),'boy':boyph('closed',p=dict(ms=.8,mw=.3))},**MG)),post=.40)
B('g11',('',lane(KA((-13,-14,5.6),(-11,-13,5.4),(-3.6,2,5.0),(-3.8,0,5.0),26),{'motherb':W((-4,6.0) if 0 else (-4,3.8),(-4.0,-3.4),'sad',walk='tired')},mood='night',ghost=dict(motherb=.58),glow=.26,alone=1)),
 ('That way',home(K('cu','boy',az=10,h=.0,move='push',amt=.45),dict(boy=rd('tearful',k=[(.4,.3,'f:crying')])),**NG)),post=.55)
B('g12',('',lane(KA((-6.4,3.6,7.4),(-5.8,2.6,7.4),(-3.5,-4,7.2),None,34),{'motherb':P((-3.4,-3.9),(2,-5),'sad',z=PV,look='l' if 0 else (-6,3,10),k=[(.5,.4,'f:tender')])},mood='night',ghost=dict(motherb=.58),glow=.26,alone=1)),
 ('And eat',home(K('mcu',(-8.5,1.3,4.6),az=16,h=1.4,move='push',lens=42),{},livefx=PLT,alone=1,**NG)),post=.75)
B('g13',('',home(K('ms',(17.0,11.6,11.4),az=-10,h=-1.2,move='push',lens=40,k=.62,amt=.4),{},dof=0,alone=1,**NG)),
 ('You have four',home(K('mcu','boy',az=-6,h=-.2,move='push',amt=.5),dict(boy=P((-9.4,-2.4),(-6,-9),'tearful',look=(-4,-12,7),k=[(.35,.25,'f:resolve')],**{**SWH,'p':dict(aL=(-.5,-1.45,4.6),aR=(.5,-1.45,4.6),_arms=1)})),**NG)),post=.55)
# ================================================================ h: the only place
CITY=[v.beacon(LH,lambda q,t:1.,-.42,ph=2.95,a=.040,i=2.4)]
B('h01',('',den(KA((-9.9,-5.4,7.0),(-9.7,-4.4,7.0),(-8.2,.8,6.9),None,32),dict(boy=P((-8.4,.6),-PI_/2+.55,'determined',look=(-20,-7,8))),mood='night',clock=(3,5))),
 ('You can see',cape(KA((-15,-1,5.2),(-11,-.4,6.4),(62,26,27),(66,27,28),25),{'boy':P((-4.4,6.4),(20,26),'resolve',look=(60,26,30))},livefx=CITY+moored(),alone=1,**NIGHT)),
 ('It blinks',cape(KA((62,-6,24),(64,-4,25),LH,(LH[0],LH[1],LH[2]-1),46),{},livefx=[v.beacon(LH,lambda q,t:1. if (t*1.4)%1<.6 else .15,-.5,ph=2.9,a=.05,i=2.6),fx.mist((70,130,30,50),40,18,9,'#33426E',.4)],alone=1,**NIGHT)),post=.45)
hb0=v.afloat('trawler',0,18.7,0.)
SWB=dict(hold=[('sweater','LR',('main','other'),(0,0,0),1.)])
B('h02',('',cape(KA((-1.0,-.6,7.2),(-1.2,.2,7.2),(-1.5,7.8,6.9),None,30),{'boy':P((-3.0,7.4),(0,16),'crying',look='sailor',**{**SWB,'p':dict(aL=(-.5,-1.45,4.7),aR=(.5,-1.45,4.7),_arms=1)}),'sailor':P((.2,8.2),(-3,7.4),'surprised',look='boy',k=[(.55,.3,'f:gentle')])},livefx=moored()+[hb0],**NIGHT)),
 ('He just',cape(KA((14,-2,6),(13,-1.4,6.4),(2,18,5),(4,19,5.4),27),{'sailor':{**P((0,0),0,'resolve'),'in':(hb0,(1.6,-1.7,2.74)),'rot':1.2,'look':(40,30,10)},'boy':{**P((0,0),0,'resolve'),'in':(hb0,(4.6,-1.4,2.74)),'rot':.9,'look':(60,28,20),**SWB,'p':dict(aL=(-.5,-1.45,4.7),aR=(.5,-1.45,4.7),_arms=1)}},livefx=moored()+[hb0,fx.smoke((-3.2,18.7,8.6),1.1,'#7A7E92',14,7,.4,.5,(.6,.1))]+CITY,**NIGHT)),post=.45)
B('h07',('',cape(K('mcu','sailor',az=-24,h=.1,move='push',rel=0),{'boy':P((-3.0,7.4),(0,8),'crying',look='sailor',**{**SWB,'p':dict(aL=(-.5,-1.45,4.7),aR=(.5,-1.45,4.7),_arms=1)}),'sailor':P((.2,8.2),(-2.6,5.4),'worried',look=(-2.2,6.6,5.0),k=[(.6,.3,'f:sad')])},livefx=moored()+[hb0],**NIGHT)),
 ('And he',cape(KA((-1.4,1.0,7.2),(-1.6,1.6,7.1),(-1.5,7.8,6.6),None,30),{'boy':P((-3.0,7.4),(0,8),'tearful',look='sailor',**{**SWB,'p':dict(aL=(-.5,-1.68,4.7),aR=(.5,-1.68,4.7),_arms=1)}),'sailor':P((.35,8.2),(-3,7.2),'gentle',look='boy',touch=[dict(hand='L',who='boy',at='shoulder',side=1,on=(.1,1),t=.4)])},livefx=moored()+[hb0],**NIGHT)),post=.50)
b1=boat(0,0,.35); b2=boat(0,0,(2.35,1.85)); b3=boat(0,0,.7)
hold_=lambda f,**k: {**SWB,**dict(p=dict(cp=.12,aL=(-.42,-1.25,5.0),aR=(.42,-1.25,5.0),_arms=1)),**k}
B('h03',('',brine(KA((-30,-34,15),(-26,-30,13),(0,2,4.5),None,26),{'sailor':deck(b2,rot=PI_/2,f='resolve',look=(60,30,20)),'boy':deck(b2,(3.4,-1.5,2.74),rot=.9,f='scared',**hold_(''))},livefx=[b2],**STORM,**SEAS)),
 ('And you hold',brine(K('ms','boy',az=-16,h=.0,move='follow',lens=36),{'boy':deck(b1,(2.2,-1.55,2.74),rot=.2,f='scared',look=(20,-30,14),k=[(.4,.2,'f:resolve')],**hold_(''))},livefx=[b1],**STORM,**SEAS)),post=.45)
B('h04',('',brine(KA((24,-26,8),(22,-24,7.4),(0,2,5.5),None,27),{'sailor':deck(b3,rot=PI_/2,f='worried',look=(60,24,20)),'boy':deck(b3,(3.4,-1.5,2.74),rot=.6,f='worried',look=(60,24,16),**hold_(''))},livefx=[b3],mood='dawn',fog=dict(c='#E8B9A8',d=.006,z0=14.,h=24.),wind=.8,seamod=dict(amp=1.0))),
 ("You've never",brine(K('cu','boy',az=-20,h=.0,move='follow',lens=48),{'boy':deck(b1,(2.2,-1.55,2.74),rot=.3,f='tearful',look=(40,-10,12),k=[(.4,.3,'f:sad')],**hold_(''))},livefx=[b1],mood='dawn',fog=dict(c='#E8B9A8',d=.006,z0=14.,h=24.),wind=.8,seamod=dict(amp=1.0))),post=.40)
DW2=dict(mood='dawn',fog=dict(c='#E8B9A8',d=.006,z0=14.,h=24.),wind=.6,seamod=dict(amp=1.0))
B('h08',('',brine(K('ms','boy',az=24,h=.2,move='follow',lens=36),{'boy':deck(b1,(2.2,-1.55,2.74),rot=.1,f='thinking',look=(6,-20,3),**hold_(''))},livefx=[b1],**DW2)),
 ('And you do',brine(K('cu','boy',az=-10,h=.0,move='follow'),{'boy':deck(b1,(2.2,-1.55,2.74),rot=.2,f='worried',look=(8,-20,4),k=[(.5,.3,'f:tearful')],**hold_(''))},livefx=[b1],**DW2)),
 ('You said, just',home(K('cu','boy',az=-4,h=-.1,move='push',amt=.5),dict(boy=P((-10.4,6.6),(-9,-2),'furious',look=(-10,0,8),p=dict(mo=.75,mw=.27),yak=(0,1))),**N1,**MG)),
 (.86,brine(K('cu','boy',az=-10,h=.0,move='follow',k=.9),{'boy':deck(b1,(2.2,-1.55,2.74),rot=.2,f='crying',look=(8,-20,3),**hold_(''))},livefx=[b1],**DW2)),post=1.15)
upk=lambda k0,k1,mv='run',f='determined',r=6.1,**k: dict(P((0,0),0,f),rot=None,mv=mv,stair=dict(k0=k0,k1=k1,r=r),**k)
B('h05',('',spire(KA((.9,.4,62.5),(.3,.9,59),(-.2,-.3,18),(.1,.2,18),15.5,roll=0),{'boy':upk(66,72)})),
 (.45,spire(KA(pol(35.5,5.0,1.5),pol(37.0,5.0,1.7),pol(37.6,6.3,1.0),pol(39.6,6.3,1.1),26),{'boy':upk(36,40.5)})),
 (.70,spire(KA(pol(49.6,5.4,5.4),pol(50.4,5.3,5.4),pol(43.5,6.3,4.6),pol(45.3,6.3,4.8),22),{'boy':upk(40.5,45.5,'run','tired',pant=1)})),post=.35)
GL=dict(ghost=dict(motherb=.66),glow=.42)
B('h06',('',lantern(KA((-6.6,-5.0,7.0),(-5.6,-5.6,6.8),(3.4,-4.4,5.6),(3.0,-5.6,5.6),20),{'boy':W((6.8,-.8),(4.6,-3.4),'panicked',stop=1,pant=1,k=[(.55,.2,'f:shocked')]),'motherb':P(MD,(8,-14),'sad',look=(8,-20,9))},livefx=LAMPF,**GL)),
 ("What's left",lantern(K('mcu','motherb',az=26,h=.1,move='push',amt=.5,rel=0),{'motherb':P(MD,(3.0,-14),'sad',look=(5,-20,8.4),k=[(.5,.4,dict(ht=.1))])},livefx=[],**GL)) if 0 else ("What's left",lantern(KA((-4.6,-6.7,7.3),(-3.4,-6.9,7.2),(1.7,-7.8,7.0),None,34),{'motherb':P(MD,(-6,-14),'sad',look=(-8,-16,8),k=[(.5,.4,dict(ht=.1))])},livefx=LAMPF,**GL)),post=.90)
# ================================================================ i: whose power it was
TWO=KA((-6.4,-4.2,6.4),(-5.4,-4.7,6.3),(2.0,-6.2,5.8),None,27)
def two(b_,m_,cam=None,a=.66,w=.42,mood='night',fire=True,**k): return lantern(cam or TWO,{'boy':b_,'motherb':m_},ghost=dict(motherb=a),glow=w,mood=mood,livefx=LAMPF if fire else [],**k)
CB=KA((-1.9,-7.0,7.2),(-1.4,-6.7,7.2),(2.3,-4.6,7.45),None,36); CM=KA((-.6,-4.6,7.4),(-.1,-5.0,7.3),(1.8,-7.9,7.6),None,32)
B('i01',('',two(bl('amazed'),ml('sad',look='boy'))),('You can see',two(bl('tearful'),ml('sad',look='boy',k=[(.5,.3,'f:tender')]),CM)),post=.45)
B('i02',('',two(bl('worried'),ml('sad',look='boy',yak=(0,1),talk='warm'),CM)),("But you can't",two(bl('confused',k=[(.4,.3,'f:tearful')]),ml('sad'),CB)),post=.50)
B('i03',('',two(bl('thinking',look=(-2,-7,9),k=[(.55,.2,'f:surprised')]),ml('sad'),CB)),
 ('The baker',lane(K('mcu','chef',az=8,h=.2,move='push'),{'chef':P((-3.6,3.0),-.3,'confused',look=(-6,-4,10),**BUN)},**MG)),('The mayor',lane(K('mcu','mayor',az=-8,h=.1,move='push'),{'mayor':P((-3.6,3.0),(-7,-6),'confused',look=(-6,-6,9))},**MG)),
 ('The man',lane(K('mcu','baldy',az=6,h=.1,move='push'),{'baldy':P((-3.6,3.0),(-5,-6),'sad',look=(-5,-6,9),p=dict(aR=(.50,-.52,8.95),kR='flat',dR=(-.9,.05,-.10),eR=(1,-.2,-.4),_arms=1))},**MG)),
 ('It never',lane(KA((-5.6,-2.0,5.6),(-4.0,.4,5.8),(1.2,7.4,6.2),None,38),{'boy':boyph('closed',p=dict(ms=.8,mw=.3))},livefx=[still('kitten',(3.6,7.8),-1.9,2.3,.9)],**MG)),post=.45)
B('i04',('',two(bl('shocked'),ml('sad'),CB)),('It was you',lantern(KA((-1.8,-7.0,7.3),(-.9,-6.6,7.3),(2.3,-4.6,7.5),None,34),{'boy':bl('amazed',look=(-.8,-7.3,7.3),k=[(.4,.3,'f:tearful')])},livefx=LAMPF)),post=.85)
B('i05',('',two(bl('tearful'),ml('surprised',k=[(.4,.3,'f:tender')]))),('You always',two(bl('tender'),ml('tearful'),CM)),post=.55)
TB=dict(lie=1,noblob=1)
NM=dict(mood='lamp',clock=(20,45),**MG)
B('i06',('',den(KA((-3.6,-1.6,3.4),(-3.0,-.8,3.0),(3.6,6.4,2.6),(3.6,6.2,2.0),28),dict(tot=P((3.8,6.9),-PI_/2,'scared',z=2.42,seat=.0,legs='bed',look=(1,3,1),p=dict(aL=(-.5,-1.0,3.6),aR=(.5,-1.0,3.6),kL='claw',kR='claw',_arms=1)) if 0 else P((4.6,6.4),.1,'terror',z=2.42,seat=.25,legs='tuck',look=(1.5,3,0),p=dict(aL=(-.6,-1.1,3.4),aR=(.6,-1.1,3.4),kL='claw',kR='claw',_arms=1))),livefx=[lambda T,sh_,u,q,t:T.P.t.put('eyes_',M_((2.2,4.6,.75),(0,0,4*math.sin(t*2))),.8*(0.08+.92*min(1,abs(math.sin(t*1.7))*6)))],**NM)),
 ('She looked',den(KA((7.4,-3.6,4.4),(6.6,-3.0,4.2),(3.5,4.8,3.0),None,28),dict(mother=P((2.6,2.6),PI_-.2,'curious',seat=1.0,legs='tuck',knee=.5,p=dict(cp=.75),look=(2.4,5.2,.6)),tot=P((4.8,6.4),.1,'worried',z=2.42,seat=.25,legs='tuck',look='mother')),**NM)),
 ("it's gone",den(KA((7.4,-2.6,5.4),(6.8,-2.0,5.3),(3.7,4.8,4.4),None,33),dict(mother=P((2.6,3.2),(4,6),'gentle',seat=1.0,legs='tuck',knee=.5,look='tot'),tot=P((4.8,5.6),.05,'worried',z=2.42,seat=.25,legs='tuck',look='mother',k=[(.55,.2,'f:happy')])),**NM)),post=.45)
B('i07',('',yard(K('ms',('mother','tot'),az=-10,h=.4,move='push',lens=34,rel=0),{**pupils(5,av=[(-2,2),(1,2),(-4,4)],n=7),'mother':P((-2.2,2.0),(.6,2.0),'gentle',look='tot',seat=1.15,legs='tuck',knee=.55,touch=[dict(hand='R',who='tot',at='shoulder',side=1,on=(0,1))]),'tot':P((.9,2.0),(-2,1.8),'worried',look='mother')},**MG)),
 ("you're going",yard(K('mcu','mother',az=22,h=.1,move='push',rel=0),{**pupils(5,av=[(-2,2),(1,2),(-4,4)],n=6),'mother':P((-2.2,2.0),(.2,.6),'loving',look='tot',seat=1.15,legs='tuck',knee=.55),'tot':P((.9,2.0),(-2,1.8),'neutral',look='mother',k=[(.4,.3,'f:smile')])},**MG)),
 ('And you were',yard(KA((-6,-9,6.5),(-5,-7.5,6.0),(1,14,4.5),(1,16,4.5),25),{**pupils(6,av=[(0,x) for x in range(2,16,2)],n=9),'tot':W((0,6),(1.4,16),'happy'),'mother':P((5.0,2.6),(1,10),'loving',look='tot',loop='wave',p=dict(aR=(1.5,-.6,7.6),kR='open',_arms=1))},**MG)),post=.40)
BKZ=.30; BS=.74
def bikef(A,B_): 
    d=moving.drive('cycle',A,B_,z=BKZ,s=BS); return d
kid=lambda A,B_,f='nervous',**k: {**P(A,PI_/2 if B_[0]>A[0] else -PI_/2,f,z=BKZ+.98,**{**dict(loop='pedal',p=dict(cp=.22,aL=(-.62,-1.42,3.0),aR=(.62,-1.42,3.0),kL='grip',kR='grip',_arms=1)),**k}),'slide':1,'vto':B_}
def riding(A,B_,f,**k):
    D_=1.; return {**P(A,PI_/2,f,z=BKZ+1.0,noblob=1,**{**dict(loop='pedal',p=dict(cp=.22,aL=(-.62,-1.42,3.0),aR=(.62,-1.42,3.0),kL='grip',kR='grip',_arms=1)),**k}),'to_':B_}
def bikeshot(cam,A,B_,f,others,**k):
    """a small rider: the person is carried by the bicycle"""
    car=v.Jeep(A,B_,0.,s=1.) if 0 else Slide(A,B_); return lane(cam,{'tot':{**P((0,0),0,f),'in':(car,(0,0,1.02)),'rot':PI_/2,'loop':'pedal','noblob':1,'stiff':0,'p':dict(cp=.22,aL=(-.62,-1.42,3.0),aR=(.62,-1.42,3.0),kL='grip',kR='grip',_arms=1),**k},**others},livefx=[moving.drive('cycle',A,B_,z=BKZ,s=BS)],**MG)
class Slide:
    def __init__(s,A,B_): s.A,s.B=A,B_
    def mat(s,q,D): return (Matrix.Translation((s.A[0]+(s.B[0]-s.A[0])*q,s.A[1]+(s.B[1]-s.A[1])*q,BKZ)),0)
    seat=0
B('i08',('',bikeshot(KA((-18,-13.5,5.4),(-12,-13.5,5.4),(-14,-5,3.8),(-8,-5,3.8),27,e='l'),(-14.6,-4.9),(-7.6,-4.9),'nervous',{'mother':W((-17.2,-4.2),(-10.2,-4.2),'laughing','run',look='tot',p=dict(aR=(.4,-1.9,4.6),kR='grip',_arms=1))})),
 ("She said",bikeshot(KA((-1.0,-13.0,5.8),(3.0,-12.8,5.8),(-4.2,-5,5.0),(0,-5,5.0),30,e='l'),(-4.6,-4.9),(-.2,-4.9),'worried',{'mother':W((-7.4,-4.2),(-3.0,-4.2),'gentle','run',look='tot',p=dict(aR=(.4,-1.9,4.6),kR='grip',_arms=1))},k=[(.5,.2,'f:happy')])),
 ("And she'd",bikeshot(KA((13.0,-7.6,4.4),(15.4,-7.8,4.6),(4,-4.6,4.2),(5.4,-4.6,4.4),32,e='l'),(3.0,-4.9),(9.4,-4.9),'giddy',{'mother':P((-6.0,-4.4),(4,-4.6),'loving',z=PV,look='tot',p=dict(aL=(-.22,-1.2,5.4),aR=(.22,-1.2,5.4),kL='flat',kR='flat',dL=(.4,-.5,.7),dR=(-.4,-.5,.7),_arms=1))})),post=.75)
B('i09',('',home(K('mcu',(-8.9,1.4,6.0),az=-20,h=.6,move='push',lens=50,amt=.4),{'boy':bday('happy',look='mother'),'father':FAM()['father']},livefx=party(lambda i,q,t:max(0.,min(1.25,(q-.10-.03*i)*5))),**EVE,**MG)),
 ('It was there',lane(KA((3.5,-12.5,5.6),(7.0,-12.0,5.6),(-6.4,-4.4,4.8),(-1.6,-4.4,4.8),30,e='l'),{'mother':W((-9,-4.0),(-4,-4.0),'loving',z=PV,look='tot'),'tot':W((-6.8,-5.0),(-1.8,-5.0),'happy',z=PV,look='mother')},mood='gold',grade='memory')),post=.60)
HM=dict(aL=(-.60,-1.62,4.55),aR=(.60,-1.62,4.55),kL='cup',kR='cup',dL=(.1,-1,.05),dR=(-.1,-1,.05),_arms=1)
HB=dict(aL=(-.60,-1.50,4.85),aR=(.60,-1.50,4.85),kL='flat',kR='flat',dL=(.05,-1,.05),dR=(-.05,-1,.05),rL=PI_,rR=PI_,_arms=1)
TH=lambda a=1: [dict(hand='R',who='motherb',at='hand',side=-1,off=(0,0,.13),on=(a and .25,1),t=.5),dict(hand='L',who='motherb',at='hand',side=1,off=(0,0,.13),on=(a and .30,1),t=.5)]
HND=KA((-.3,-6.0,8.9),(.1,-6.0,8.5),(2.1,-6.2,4.8),None,38)
hb_=lambda f,**k: bl(f,**{**dict(touch=TH(0),p=HB),**k}); hm_=lambda f,**k: ml(f,**{**dict(p=HM),**k})
B('i10',('',two(bl('tearful',touch=TH()),hm_('sad'),HND)),("You take them",two(hb_('resolve'),hm_('tearful'))),post=.55)
B('i11',('',two(hb_('crying',yak=(.2,1)),hm_('sad'),CB)),('And the day',two(hb_('crying'),hm_('tearful'),CM)),("You're going to be here when",two(hb_('tearful',yak=(0,1),k=[(.5,.3,'f:laughing'),(.8,.15,'f:tearful')]),hm_('tender'),KA((-1.9,-6.6,7.2),(-1.0,-6.3,7.2),(2.35,-4.6,7.4),None,42))),post=.45)
B('i12',('',two(hb_('worried'),hm_('sad',k=[(.4,.4,'f:closed')]),KA((-7.4,-2.4,7.6),(-7.6,-1.6,8.0),(2.0,-6.2,5.4),None,21),a=lambda q,t:.62-.20*q)),post=1.15)
B('i13',('',two(hb_('thinking',look='motherb',k=[(.5,.2,'f:amazed')]),hm_('sad'),CB,a=.56)),('She has to',two(hb_('tearful'),hm_('sad',look=(0,-5,4)),CM,a=.56)),post=.60)
SLC=put('slice',(-8.9,1.6),3.98,(0,0,20),1.25)
things.BUILD['slice']=lambda:things.plate()+[(things.sweep(np.array([[0,0,.10],[0,0,.62]]),[.50,.46],[.30,.28],4,cap=(.05,.05)),'cakeb',None,.6),(things.bx3((0,0,.68),(.70,.44,.14),.05),'icing',None,.5),(things.blob((0,0,.82),(.12,.12,.12),None,8,12),'balr',None,.4)]
B('i19',('',two(hb_('tearful'),hm_('sad'),CM,a=.56)),
 ('They give you',home(K('ms',('mother','boy'),az=8,h=.4,move='push',lens=34,rel=0),dict(boy=P((-9,3.9),0,'happy',seat=2.65,p=TBL,look=(-9,1.4,4.4)),mother=P((-5.9,5.0),(-8.6,3.0),'loving',look='boy',p=dict(aR=(.7,-1.9,4.5),kR='open',dR=(-.2,-.9,-.1),_arms=1))),livefx=[SLC],mood='lamp',clock=(20,40),**MG)),
 ("I'm not hungry",home(K('mcu','mother',az=2,h=.1,move='push',rel=0),dict(mother=P((-5.9,5.0),(-8.6,2.0),'gentle',look='boy',k=[(.5,.2,dict(hl=.14)),(.7,.2,dict(hl=-.14))]),boy=P((-9,3.9),0,'happy',seat=2.65,p=TBL,look='mother')),mood='lamp',clock=(20,40),**MG)),
 ('They sit',den(KA((-3.6,1.4,7.0),(-2.4,1.8,6.8),(5.4,5.8,4.2),None,25),dict(tot=P((3.6,6.9),-PI_/2,'asleep',z=2.42,lie=1,noblob=1,front=-.5),mother=P((4.4,3.0),(6.4,7),'tired',seat=2.4,look='tot',hold=[('cup','R','main',(0,0,90),1.)] if 0 else [])),livefx=[covers(-.6),still('stool',(4.4,3.0),0,0,1.)],mood='lamp',clock=(3,40),**MG)),
 ('it was nothing',den(KA((.4,8.9,6.9),(1.2,8.7,6.8),(5.8,4.8,5.0),None,34),dict(tot=P((3.6,6.9),-PI_/2,'asleep',z=2.42,lie=1,noblob=1,front=-.5),mother=P((4.4,3.0),(5.4,7),'sleepy',seat=2.4,look='tot',k=[(.5,.3,'f:gentle')])),livefx=[covers(-.6),still('stool',(4.4,3.0),0,0,1.)],mood='lamp',clock=(3,40),**MG)),post=.45)
B('i20',('',two(hb_('tender'),hm_('sad',k=[(.5,.4,'f:closed')]),TWO,a=.56)),post=.80)
B('i14',('',cape(KA((-26,-12,9),(-20,-11,12),(40,24,20),(50,25,24),24),{'salt':P((-60,-8),0,'neutral',bg=1)},livefx=moored()+[moving.birds((14,34),8,16,18)],alone=1,**DAWNS)),('One minute',two(hb_('scared'),hm_('sad'),KA((-7.4,-3.4,7.4),(-6.6,-3.9,7.2),(2.0,-6.2,5.6),None,23),a=lambda q,t:.46-.10*q,mood='dawn')),post=.45)
B('i15',('',lantern(KA((-1.9,-7.0,7.3),(-1.0,-6.6,7.3),(2.3,-4.6,7.5),None,38),{'boy':bl('tearful',look=(-.6,-7.4,7.3),yak=(0,1))},mood='dawn')),("That's the",lantern(KA((-1.3,-7.1,7.3),(-.4,-6.6,7.3),(2.3,-4.6,7.5),None,34),{'boy':bl('crying',look=(-.2,-7.3,7.3),yak=(0,.8),k=[(.7,.25,'f:tender')])},mood='dawn')),post=1.05)
B('i16',('',two(hb_('tearful'),hm_('tearful',look='boy'),CM,a=.42,mood='dawn')),('And for the',two(hb_('tearful'),hm_('tearful',look='boy',k=[(.35,.4,'f:loving'),(.4,.3,dict(tears=1.))]),KA((-.7,-4.9,7.5),(-.2,-5.3,7.4),(1.8,-7.9,7.8),None,38),a=lambda q,t:.42+.36*max(0,q-.25),w=lambda q,t:.42+.18*q,mood='dawn')),post=.85)
B('i17',('',two(hb_('tearful'),hm_('loving',k=[(.45,.25,dict(kL='wrap',kR='wrap'))]),KA((-.3,-6.0,8.7),(.4,-6.0,8.0),(2.1,-6.2,4.8),None,42),a=lambda q,t:.60+.40*min(1,max(0,q-.3)/.5),w=lambda q,t:.42*(1-min(1,max(0,q-.45)/.4)),mood='dawn')),post=1.0)
HUGB=dict(cp=.12,aL=(-.95,-2.1,5.0),aR=(.95,-2.1,5.0),kL='relax',kR='relax',_arms=1); HUGM=dict(cp=.12,aL=(-1.0,-2.0,6.3),aR=(1.0,-2.0,6.3),kL='relax',kR='relax',dL=(.8,-.4,0),dR=(-.8,-.4,0),_arms=1)
B('i18',('',lantern(KA((-6.0,-3.6,6.8),(-7.2,-2.6,7.4),(2.0,-6.4,5.6),None,29),{'boy':bl('loving',(2.2,-5.55),(1.9,-7.4),p=HUGB,look=None,k=[(0,.1,'f:closed'),(0,.1,dict(ms=.7))]),'motherb':ml('loving',(1.9,-7.35),(2.2,-5.2),p=HUGM,look=None,k=[(0,.1,'f:closed'),(0,.1,dict(ms=.8))])},mood='dawn',glows=[((3.6,-8.6,7.5),(1.,.76,.48),1.6)])),post=2.3)
# ================================================================ j: the best nothing
B('j01',('',cape(KA((40,-10,16),(48,-8,20),(98,26,34),None,30),{'salt':P((-60,-8),0,'neutral',bg=1)},livefx=[moving.birds((90,20),9,16,34)],alone=1,**DAWNS)),
 ('And nothing',lantern(KA((-6.2,-4.6,5.6),(-5.6,-5.0,5.6),(2.0,-6.6,4.6),None,27),{'boy':P((2.9,-5.2),(-4,-6),'laughing',seat=1.1,legs='tuck',knee=.6,look='motherb',p=dict(aL=(-.9,-1.4,2.7),aR=(.9,-1.4,2.7),_arms=1)),'motherb':P((2.2,-7.9),(-4,-6),'laughing',seat=1.1,legs='tuck',knee=.6,look='boy')},mood='dawn')),
 ("It's the best",lantern(KA((-3.6,-5.7,5.8),(-2.8,-6.0,5.8),(2.4,-6.6,5.3),None,34),{'boy':P((2.9,-5.2),(-4,-6),'content',seat=1.1,legs='tuck',knee=.6,look='motherb',p=dict(aL=(-.9,-1.4,2.7),aR=(.9,-1.4,2.7),_arms=1)),'motherb':P((2.2,-7.9),(-4,-6),'loving',seat=1.1,legs='tuck',knee=.6,look='boy')},mood='dawn')),post=.55)
bh=boat(0,0,.5,amp=.35); DAYS=dict(mood='day',fog=dict(c='#CFE6F2',d=.002,z0=30.,h=20.),seamod=dict(amp=.45))
B('j02',('',brine(KA((14,-22,7.5),(12,-21,7.0),(1.5,0,5.6),None,28),{'sailor':deck(bh,(-1.5,-1.65,2.74),rot=1.0,f='content',look=(40,-6,8)),'mother':deck(bh,(2.6,-1.6,2.74),rot=.0,f='content',look=(12,-24,8)),'boy':deck(bh,(5.4,-1.3,2.74),rot=.1,f='content',look='mother')},livefx=[bh,KT],**DAYS)),
 ("She's wearing",brine(K('mcu','mother',az=-6,h=.1,move='push',drop=.4,k=1.18),{'mother':deck(bh,(2.6,-1.6,2.74),rot=-.1,f='content',look=(8,-24,8)),'boy':deck(bh,(5.4,-1.3,2.74),rot=-.1,f='content',look='mother')},livefx=[bh,KT],**DAYS)),
 ("You're wearing",brine(K('mcu','boy',az=6,h=.4,move='push',drop=-.4,k=1.1),{'boy':deck(bh,(4.6,-1.4,2.74),rot=-.1,f='unimpressed',look=(4,-24,8),k=[(.5,.25,'f:happy')])},livefx=[bh,KT],**DAYS)),post=.45)
B('j03',('',lane(KA((-11,-13,7),(-9,-12,7.6),(6,2,8.4),(8,2,9.4),23),{'mother':W((-10,-4.6),(-5.6,-4.0),'happy',z=PV),'boy':W((-7.6,-5.2),(-3.4,-4.6),'happy',z=PV,look='mother'),'grandpa':P((3.3,-.2),(1,-8),'grumpy',z=8.2,seat=.2,legs='tuck',noblob=1,look=(-3,-4,5))},livefx=[KT,(lambda T,sh_,u,q,t:T.P.t.put('ladder2',M_((3.3,-1.4,0),(-11,0,0)),1.))])),
 ('Grandpa is',lane(K('ms','grandpa',az=-6,h=-.4,move='push',lens=34,drop=1.5,k=1.12),{'grandpa':P((3.3,-.2),(2.4,-6),'grumpy',z=8.2,seat=.2,legs='tuck',noblob=1,look=(2,-8,10),k=[(.55,.2,'f:confused')],hold=[('note4','R','main',(0,0,0),1.5)] if 0 else [],p=dict(aL=(-.8,-1.3,1.9),aR=(.8,-1.3,1.9),kL='relax',kR='relax',_arms=1))},livefx=[lambda T,sh_,u,q,t:T.P.t.put('ladder2',M_((3.3,-1.4,0),(-11,0,0)),1.)])),post=.65)
B('j04',('',home(KA((-4.4,-3.2,6.4),(-4.6,-2.2,6.3),(-5.2,5.4,5.4),None,30),dict(mother=P((-6.6,6.0),(-4,3),'annoyed',look='sister',k=[(.35,.12,'f:shocked')]),sister=P((-3.8,4.2),(-6.4,6),'giggling',look='mother',hold=[('jar','LR',('main','other'),(0,0,-90),.8)] if 0 else [])),clock=(10,15))),
 ('She thinks',home(K('mcu','mother',az=6,h=.1,move='push',rel=0),dict(mother=P((-8.6,6.4),(-9.6,1),'thinking',look=(-7,0,10),p=dict(aR=(.42,-1.28,7.25),kR='flat',dR=(-.8,.0,.40),eR=(1,-.4,-.7),aL=(-1.1,-.4,4.4),_arms=1),k=[(.55,.2,'f:mischievous')])),clock=(10,15))),post=.60)
BN=dict(mood='lamp',clock=(21,30))
B('j05',('',den(KA((-.2,8.4,7.4),(.8,8.2,7.0),(6.8,5.4,4.4),None,30),dict(boyk=bedk('content',look=(6,4,8)),mother=P((5.2,3.3),(7.4,7.0),'loving',look='boyk',**TUCK)),livefx=[covers()],**BN)),
 ('She looks',den(K('cu','mother',az=-26,h=-.1,move='push',amt=.35),dict(mother=P((5.0,3.2),(3.6,-2),'loving',look=(3,-3,7))),**BN)),
 ('And she says',den(KA((-.6,8.9,7.2),(.2,8.7,7.1),(6.0,5.0,6.2),None,30),dict(boyk=bedk('content',look=(6,4,8)),mother=P((5.0,3.2),(7.4,7.0),'loving',look='boyk',p=dict(cp=.2))),livefx=[covers()],**BN)),
 ("You'll always",den(K('cu','mother',az=-20,h=-.1,move='push',amt=.45,k=.9),dict(mother=P((5.0,3.2),(3.6,-2),'loving',look=(3,-3,7))),**BN)),post=.25)
B('j06',('',den(K('mcu',(7.0,6.8,4.0),az=-6,h=1.5,move='push',lens=40,amt=.4),dict(babe=P((6.4,6.6),.0,'shocked',z=2.55,seat=.2,legs='tuck',look=(6,0,6),k=[(.5,.12,'f:unimpressed')])),livefx=[covers(-1.2),onhead('dummy','babe',(0,-1.0,-.42),(0,0,0),.78)],**BN)),post=1.45)
HL=dict(mood='lamp',clock=(20,0))
B('j07',('',den(K('ws',(5.4,5.8,4.2),az=-20,h=1.6,move='pull',lens=25),dict(babe=P((6.4,6.6),.0,'unimpressed',z=2.55,seat=.2,legs='tuck',look='mother'),mother=P((3.2,3.8),(6,6.6),'laughing',look='babe')),livefx=[covers(-1.2),onhead('dummy','babe',(0,-1.0,-.42),(0,0,0),.78)],**BN)),
 ('What does',home(K('mcu','boy',az=4,h=.1,move='push',amt=.4),dict(boy=P((2.2,-1.0),(2,-9),'curious',look=(2.0,-9,7.4),talk='warm',yak=(0,1))),**HL)),
 ('And if she',home(KA((3.4,-3.4,6.6),(1.4,-1.8,6.8),(-9,7.4,5.6),(-10,7.8,5.6),26),dict(mother=sk('content',look=(-13.4,12,5.2)),boy=W((1.4,.6),(-6.8,6.0),'gentle',stop=1,look='mother')),**HL)),
 ('tell her',home(KA((-11.2,.2,6.8),(-11.4,1.0,6.8),(-11.6,7.1,6.5),None,30),dict(mother=P((-12.9,7.7),(-10.4,6.6),'surprised',look='boy',k=[(.55,.3,'f:loving')]),boy=P((-10.2,6.5),(-12.9,7.7),'shy',look='mother',talk='warm',yak=(0,1))),**HL)),
 ('She might',lane(KA((-8,-15,9.5),(-13,-23,20),(1,12,9.5),(-2,14,16),26,22),{'mother':P((-4.4,8.3),(-2,8.2),'loving',z=PORCH,look=None,p=HUGM,k=[(0,.1,'f:closed'),(0,.1,dict(ms=.8))]),'boy':P((-2.55,8.2),(-4.6,8.3),'loving',z=PORCH,look=None,p=HUGB,k=[(0,.1,'f:closed'),(0,.1,dict(ms=.7))])},mood='night',livefx=[still('kitten',(1.6,7.9),-1.8,2.3,.9)],alone=1)),post=3.4)
