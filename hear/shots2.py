# ================================================================ e: the silence
CK=dict(clock=(9,40)); HOLD=lambda **k:A_(**k)
B('e01',('',klas(K('ws',(-1,4,5.6),az=16,h=3.4,move='push',lens=25),{**lesson(3,skip=[(1,0)]),**pupil('boy',1,0,'neutral'),'teach':T8('stern',talk='lively',yak=(0,1),p={})},**CK)),
 ('And it sounds',klas(K('cu','teach',az=-6,h=-.2,move='push',lens=42,amt=.6),dict(teach=T8('shout',look=(-3,-4,5),shake=.8)),**CK,alone=1)),post=.6)
B('e02',('',klas(K('mcu','boy',az=-10,h=.1,move='push',lens=42),{**pupil('boy',1,0,'laughing',loop='laugh')},**CK,alone=1)),
 ('Nobody else',klas(KA((-1.6,9.6,7.2),(-2.6,8.4,6.8),(-3,-4,4.6),None,24),{**{k:{**v,'look':'boy','f':'unimpressed'} for k,v in lesson(3,skip=[(1,0)]).items()},**pupil('boy',1,0,'nervous',look=(2,-6,5))},**CK)),post=.65)
B('e03',('',town(K('ms',('boy','best'),az=0,h=.1,move='push',lens=34,rel=0),dict(best=P((3.2,-10.4),-H2+.5,'happy',z=G,look='boy',talk='lively',yak=(0,1)),boy=P((-1.4,-10.4),H2-.5,'smile',z=G,look='best')),alone=1)),
 ('And all you hear',town(K('cu','boy',az=-16,h=.0,move='push',lens=48,amt=.5),dict(boy=P((-1.4,-10.4),H2-.7,'confused',z=G,look='best'),best=P((3.2,-10.4),-H2+.5,'happy',z=G,bg=1)),livefx=[moving.rain((-14,14,-24,0),200,16)],mood='rain',alone=1)),post=.6)
B('e04',('',coach(K('ms',(9.6,0,5.6),az=-90,h=.4,move='push',rel=0,lens=32),{'uncle0':P((8.0,-1.2),-H2+.2,'shout',look='boy',talk='lively',yak=(0,1)),'boy':P((4.4,-.4),H2,'confused',look='uncle0'),**ride(2,skip=[(3.1,1.55),(3.1,-1.55),(7.5,1.55),(7.5,3.35)],n=6)},ok='AWAY HIDE CUT')),
 ('Then your dad',home(K('mcu','father',az=10,h=.1,move='push',lens=40),dict(father=P((1.0,2.4),.05,'happy',look=(-1,-8,6),talk='lively',yak=(0,1))),clock=(18,20),mood='lamp',alone=1)),
 ('One after',town(KA((-1,-11.6,7.0),(-1,-13.8,13.0),(-1,-1,5),(-1,0,3),24),{'boy':P((-1,-3),0,'scared',look=(3,-12,7)),**{k:P((-1+7.2*math.sin(a),-1.5+5.*math.cos(a)),(-1,-3),'happy',look='boy',talk='lively',yak=(0,1),bg=1) for k,a in zip(('aunty0','uncle1','stu2','lass','uncle2','aunty1','worker'),np.linspace(-1.9,1.9,7))}},grade='memory',alone=1)),
 ('turning the people',town(K('mcu','boy',az=6,h=.2,move='pull',lens=40,amt=.7),{'boy':P((-1,-3),0,'worried',look=(3,-12,7))},grade='memory',alone=1)),post=.6)
B('e05',('',town(KA((-15.6,-6.4,4.6),(-14.6,-7.6,5.0),(-9.0,-14,6.4),None,28),dict(boy=P((-6.4,-11.2),-2.5,'desperate' if 0 else 'worried',z=G,look=(-9.4,-14,8),p=OPEN)),livefx=[WALL,cw(look=(-9,-4,8),lid=1.,talk=(.35,1))],mood='gold',alone=1)),
 ('Every time you',town(K(3.3,(-9.4,-14.1,8.3),az=170,h=.0,move='push',rel=0,lens=50),{},livefx=[WALL,cw(look='cam',lid=[(0,1.),(.62,.35)],talk=1)],mood='gold',alone=1)),
 ('And on the seventh',town(K('cu','boy',az=-16,h=.1,move='push',lens=46),dict(boy=P((-6.4,-11.2),-2.7,'scared',z=G,look=(-9.4,-14,8))),mood='gold',alone=1)),
 ('Us, or them',town(K(2.5,(-9.4,-14.1,8.4),az=176,h=.0,move='push',rel=0,lens=56,amt=.5),{},livefx=[WALL,cw(look='cam',lid=.12,talk=(0,.75))],mood='gold',alone=1)),post=.65)
WS=(-9.2,0.); 
B('e06',('',den(K('ms','boy',az=14,h=.0,move='push',lens=34),dict(boy=P((-7.6,1.4),1.0,'pouting',look=(-10,-4,5),p=A_(aL=(-.45,-1.1,5.2),aR=(.45,-1.15,5.1),kL='flat',kR='flat',dL=(.9,-.2,.2),dR=(-.9,-.2,.2)))),mood='dawn',clock=(18,40),alone=1)),
 ('But then a sparrow',den(KA((-4.4,-2.6,5.2),(-5.6,-1.8,5.2),(-10.4,.6,4.9),None,40),{},livefx=[bird_('sparrow',(-10.3,.6),E_,z=4.28,s=1.35,look='cam',talk=(.55,1),f='shy')],mood='dawn',clock=(18,41),alone=1)),
 ('And nobody else',den(KA((-5.6,-4.8,5.0),(-6.2,-3.9,5.1),(-9.2,1.0,5.3),None,38),dict(boy=P((-7.6,1.4),-H2+.35,'tearful',look=(-10.3,.6,5.4))),livefx=[bird_('sparrow',(-10.3,.6),E_,z=4.28,s=1.35,look='boy')],mood='dawn',clock=(18,41),alone=1,ok='AWAY')),post=.7)
BMOM=lambda f='tearful',**k:P((4.1,3.5),-.45,f,seat=2.55,**{**dict(look='boy'),**k}); BBOY=lambda f='confused',**k:P((1.1,3.5),.45,f,seat=2.55,**{**dict(look='mother'),**k}); LM=dict(mood='lamp',clock=(20,30),alone=1)
B('e07',('',den(KA((-3.0,-5.4,5.0),(-1.6,-4.6,5.0),(2.6,3.6,4.7),None,30),dict(mother=BMOM('worried'),boy=BBOY('tired')),**LM)),
 ('She says something',den(K('mcu','mother',az=-18,h=.0,move='push',lens=46,amt=.4),dict(mother=BMOM(yak=(.05,.55))),**LM)),
 ('And you can see',den(K('cu','mother',az=-10,h=.0,move='push',lens=50,amt=.3),dict(mother=BMOM('loving',tears=1) if 0 else BMOM('tearful')),**LM)),
 ('And all you hear',den(K('cu','boy',az=14,h=.0,move='push',lens=48,amt=.5),dict(boy=BBOY('sad')),**LM)),post=.9)
B('e08',('',den(K('ms',('boy','mother'),az=0,h=.2,move='pull',lens=36,rel=0),dict(mother=BMOM('sad',beat=[(.55,dict(f='sad',hp=.25))]),boy=BBOY('nervous',k=[(.10,.15,dict(hp=.28)),(.30,.15,dict(hp=-.05)),(.45,.15,dict(hp=.25))])),**LM)),post=.9)
B('e09',('',tn(KA((-14,-13,4),(-12,-11.4,5),(-3,3.6,5.2),None,26),{},livefx=[dog_('stray1',(-3.5,3.4),-H2-.6,look=(2,-4,40),talk=(.5,.9)),dog_('stray3',(4,3.0),2.6,look=(0,4,44),talk=(.55,.9))],**T3)),post=.7)
# ================================================================ f: who are you waiting for
F9=dict(h=(21,0))
B('f01',('',FO(KA((4.9,8.3,8.4),(4.7,8.3,8.4),(4.45,8.95,8.3),None,60) if 0 else KA((3.0,3.4,8.0),(3.3,3.8,8.1),(4.45,8.9,8.3),None,46),{},**F9)),
 ('Biscuit gets up',FO(KA((-5.4,-7.4,2.2),(-4.4,-6.6,2.0),(3.2,-1.6,2.2),None,30),{},bis((3.6,-3.4),N_+.4,pose=[(0,'lie'),(.35,'sit'),(.62,'stand')],look=(0,9,3)),**F9)),
 ('And he walks',FO(KA((-3.6,1.6,1.4),(-3.2,2.6,1.6),(1.6,2.6,2.2),(.6,5.2,2.6),27),{},bis((3.2,-3.2),0.,to=(.2,5.4),pose='walk',look=(0,9,3),f='tired'),**F9)),
 ('Like every night',FO(F_BACK(),{},bis(DP,N_,look=(0,9,3.5)),**F9)),post=.6)
B('f02',('',FO(F_WIDE(),SIT('thoughtful',(-6.0,-2.6),2.5,seat=None,legs=None,look=(.2,6,3)) if 0 else dict(boy=P((-4.6,-3.4),2.6,'thoughtful',look=(.2,6,3))),bis(DP,N_,look=(0,9,3.5)),**F9,ok='AWAY')),
 ('You never asked',FO(K('mcu','boy',az=10,h=.0,move='push',lens=44),dict(boy=P((-4.6,-3.4),2.2,'sad',look=(.2,6,3))),**F9)),
 ("But now he",FO(KA((2.4,-4.8,3.0),(2.0,-3.6,3.0),(-.8,6,3.0),None,29),{'boy':dict(P((-2.3,3.4),PI_,'gentle',to=(-2.3,5.4),mv='walk',b='stand',look=(.2,6,3)),rot=None)},bis(DP,N_,look=(0,9,3.5)),**F9,ok='AWAY')),post=.6)
BI=lambda look=(0,9,3.4),f='calm',**k:bis(DP,N_,look=look,f=f,**k)
SB=lambda f,**k:SIT(f,**{**dict(look=(.3,6.9,3.6)),**k})
B('f03',('',FO(F_TWO(),SB('gentle'),BI(),**F9)),post=.75)
B('f04',('',FO(F_FACE(46,1.6),{},BI((0,9.4,3.4),talk=(.05,.45),f='sad'),**F9)),post=.95)
B('f05',('',FO(KA((3.6,8.2,3.7),(2.8,8.2,3.5),(-2.3,5.3,3.7),None,40),SB('laughing'),**F9)),
 ("I'm right here",FO(F_TWO(32),SB('happy',p=A_(aL=(-.35,-1.0,4.4),kL='flat',aR=(1.1,-.6,3.4))),BI([(0,(0,9,3.4)),(.5,'boy')]),**F9)),post=.75)
B('f06',('',FO(KA((-3.4,7.9,3.7),(-3.0,7.6,3.6),(.5,6.0,3.5),None,48),{},BI([(0,'cam')],f='calm'),**F9)),
 ('No, he says',FO(KA((-2.7,8.1,3.7),(-2.3,7.9,3.6),(.4,6.2,3.6),None,54),{},BI('cam',talk=(0,.2),f='sad'),**F9)),
 ('You only look',FO(KA((3.4,8.2,3.7),(2.2,8.2,3.6),(-2.3,5.3,3.8),None,46),SB('surprised',beat=[(.45,dict(f='sad'))]),**F9)),post=1.0)
ME=dict(grade='memory'); BALL=lambda z=5.0:dict(hold=[('rball','R','main',(0,0,0),1.)],p=A_(aR=(1.1,-1.3,z),aL=(-1.1,-.6,4.6)))
B('f07',('',FO(KA((-3.0,-3.8,2.4),(-2.6,-2.6,2.4),(.4,8,3.6),None,26),dict(boy=dict(W((0,13.0),(.3,7.6),'laughing',mv='run',look=(1,4,3),**BALL(6.0)),sc=.86)),bis((1.8,3.4),N_,look='boy',f='happy',hop=.35,pose='stand'),door=1.,m='day',h=(21,0),**ME)),
 ('He had a red ball',FO(KA((2.6,3.4,1.6),(2.2,4.2,1.8),(.3,8,4.4),None,30),dict(boy=P((.3,8.0),0,'excited',sc=.86,look=(1,3,3),hold=[('rball','R','main',(0,0,0),1.15)],p=A_(aR=(.7,-1.7,5.8),aL=(-1.2,-.7,5.0)))),door=1.,m='day',**ME,ok='CUT')),
 ('He ran, as if',riv(K('mws','boy',az=46,h=-1.6,move='follow',lens=26),dict(boy=dict(W((-12,.4),(4,.4),'laughing',mv='run',look=(12,-1,4)),sc=.86)),livefx=[bis((-13,-2.2),0.,to=(3.4,-2.2),pose='run',f='happy'),put('rball',(0,0),-9)],mood='gold',alone=1,**ME)),
 ('And he told',riv(KA((1.4,-6.6,4.6),(2.2,-5.4,4.4),(5.4,7,3.6),None,29),dict(boy=P((4.2,5.9),0,'happy',sc=.86,seat=2.5,look=(6.6,4.0,3.4),talk='lively',yak=(0,1))),livefx=[bis((7.0,4.4),S__-.7,look='boy',f='love')],mood='gold',alone=1,**ME)),post=.65)
GLOW=lambda p,k=1.1:[(p,(.60,.78,1.),k)]
B('f08',('',FO(KA((3.4,-2.8,3.4),(2.8,-1.8,3.6),(-.6,6,3.6),None,30),dict(boy=P((-1.6,4.0),.5,'neutral',sc=.92,look=(-1.2,2.6,4.6),**PH(5.2))),bis((1.4,4.6),W__+.3,look='boy',f='happy'),m='night',h=(21,0),glows=GLOW((-1.3,2.4,4.6)),**ME)),
 ('And he said',FO(KA((-3.8,1.4,2.6),(-3.0,2.0,2.8),(1.4,4.8,3.4),None,34),{},bis((1.4,4.6),W__+.3,look=[(0,(-1.6,4,6)),(.62,(0,9,3))],f='sad'),put('rball',(-.2,3.4),.55),m='night',h=(21,0),glows=GLOW((-1.3,2.4,4.6),.8),**ME)),post=.8)
B('f09',('',FO(F_FACE(48,1.5),{},BI((0,9.4,3.4),talk=(.05,.55),f='sad'),**F9)),
 ("It's only",FO(KA((.4,-2.4,3.4),(.4,-4.6,3.8),(.1,8,4.0),None,32),SB('sad'),BI(),**F9,ok='AWAY')),post=1.15)
B('f10',('',FO(KA((1.8,8.3,3.4),(1.4,8.3,3.3),(-2.3,5.4,3.9),None,48),SB('sad',look=(-2.0,7.6,1.8)),**F9)),
 ('And the little light',FO(KA((-1.0,4.0,5.8),(-1.2,4.6,5.2),(-2.1,7.0,2.6),None,40),SB('sad',look=(-2.0,7.6,1.8),hold=[('phone1','R','main',(0,0,0),.62)],p=A_(aR=(.30,-1.35,3.5),aL=(-.8,-1.0,3.0),hp=.3)),glows=GLOW((-2.,7.2,2.9),1.0),**F9,ok='CUT AWAY HIDE NONE')),post=1.3)
# ================================================================ g: the count
B('g01',('',den(K('mcu','boy',az=-12,h=.0,move='push',lens=42),dict(boy=P((0,-2),.1,'nervous',look=(-.6,-4,6),p=A_(aL=(-.62,-1.45,6.0),kL=(0,0,1.5,1.5,1.5,1.5,1.5,1.5,1.5,1.5,1.5,1.5,0,0,0,0) if 0 else 'two' if 0 else 'point',dL=(.1,-.1,1),aR=(.45,-1.5,5.5),kR='point',dR=(-.5,-.2,.8)))),clock=(8,10),alone=1)),
 ('Zero is Sunday',den(K('cu','boy',az=8,h=.0,move='push',lens=48),dict(boy=P((0,-2),.1,'scared',look=(1,-6,6))),clock=(8,10),alone=1)),
 ('And you see',town(KA((-9.6,-6.6,1.6),(-6.6,-6.4,1.8),(-4,-11,3.0),(1.0,-11,3.0),26),dict(boy=dict(W((-8,-11.8),(1.,-11.8),'worried',z=G,look=(2,-9,3)))),livefx=[bis((-6.6,-10.2),0.,z=G,to=(2.8,-10.2),pose='walk',f='tired'),dog_('stray3',(5.6,-13.0),2.4,z=G,look=[(0,(0,-10,3)),(.62,(12,-16,3))],f='sad'),dog_('stray1',(-12,-13.0),.4,z=G,look=[(0,(0,-10,3)),(.62,(-18,-16,3))],f='sad')],mood='rain',alone=1)),post=.55)
B('g02',('',town(KA((-6.4,-13.6,15.8),(-5.8,-12.4,15.8),(-4.2,-3,15.8),None,38),{},livefx=[WIR,pig(0,-5.1,-H2+.4,look=[(0,(-3,-4,16)),(.4,(0,-10,2))],talk=(0,.35),f='sad'),pig(1,-3.2,-H2-.3,look=[(0,(-5,-4,16)),(.45,(0,-10,2))],f='sad')],mood='rain',alone=1)),
 ('The cat gives',town(KA((-3.6,-7.2,2.6),(-4.6,-8.0,2.8),(-8.6,-12.4,3.0),None,32),{},livefx=[WALL,bis((-8.2,-12.4),N_-.3,z=G,pose='lie',f='tired',lid=.7),cat((-10.9,-11.6),0.,z=G,to=(-14.0,-11.0),pose='walk',look=(-20,-10,3))],mood='gold',alone=1)),
 ('The cat!',town(K('cu','boy',az=-10,h=.0,move='still',lens=44),dict(boy=P((-5.0,-10.4),-2.2,'shocked',z=G,look=(-12,-11.6,3))),mood='gold',alone=1)),
 ('And he needs',FO(KA((3.4,-8.6,4.0),(2.6,-7.6,4.2),(-9.0,-3.6,4.0),None,28),dict(boy=P((-3.4,-6.6),-2.2,'sad',look=(-9.4,-3,4))),bis((-9.4,-4.6),N_,z=2.7,pose='stand',look=(-9.4,4,8),f='tired',lid=.6),m='lamp',h=(20,10),ok='AWAY')),post=.6)
B('g03',('',FO(K(4.4,(1.6,-1.0,1.3),az=-20,h=1.2,move='push',rel=0,lens=46),{},bis((0,-.6),0.001,pose='sleep',lid=1.,f='tired'),m='lamp',h=(20,40))),
 ('And animals always',FO(K('cu','boy',az=6,h=.1,move='push',lens=48),dict(boy=P((1.4,-4.6),2.9,'tearful',seat=.62,legs='tuck',look=(1.6,-1,1.4))),m='lamp',h=(20,40))),post=.9)
B('g04',('',FO(KA((-5.8,-6.0,3.8),(-5.0,-5.2,3.6),(.6,-1.4,2.4),None,30),dict(boy=P((2.6,-2.0),-.9,'worried',seat=.62,legs='cross',look=(.2,-1,2.4),yak=(0,.5))),bis((-1.6,-.8),.1,pose='lie',look='boy',f='calm'),m='lamp',h=(20,45))),
 ('And he puts',FO(KA((-2.8,-6.4,1.9),(-2.2,-5.8,1.7),(.9,-1.6,1.1),None,36),dict(boy=P((2.7,-2.0),-1.1,'sad',seat=.62,legs='cross',look=(.6,-1.4,1.0))),bis((-1.5,-1.3),-.05,pose='sleep',lid=[(0,.4),(.5,.3)],f='sad'),m='lamp',h=(20,45),ok='CUT')),
 ('Everything changes',FO(K(3.4,(.4,-1.5,1.4),az=-16,h=.5,move='push',rel=0,lens=50),{},bis((-1.5,-1.3),-.25,pose='sleep',lid=.3,talk=(0,.7),f='sad'),m='lamp',h=(20,45))),post=.9)
B('g05',('',den(KA((-5.2,-3.4,6.6),(-6.0,-2.4,6.4),(-6.9,7.6,4.6),None,34),dict(boy=P((-6.8,5.0),PI_,'determined',look=(-6.8,8,4.2),hold=[('phone1','R','main',(0,0,0),.62)],p=A_(aR=(.5,-1.8,4.6),aL=(-.9,-1.2,4.4)))),clock=(7,30),alone=1,ok='AWAY')),
 ('And you look',home(KA((-13.6,-3.2,1.6),(-13.0,-3.0,1.4),(-7.4,1.8,1.4),None,28),dict(boy=P((-6.4,2.2),-1.2,'determined',seat=.62,legs='tuck',look=(-9,0,.6),p=A_(cp=.6,aL=(-.7,-2.0,2.2),aR=(.7,-1.9,2.2),kL='open',kR='open'))),clock=(7,40),alone=1,ok='CUT AWAY HIDE')),
 ("It's behind",home(K(2.6,(-9.4,.4,.5),az=20,h=.8,move='push',rel=0,lens=50),{},livefx=[put('rball',(-9.4,.4),.44,(20,30,0),1.05),fx.dustcloud((-9.4,.2,.3),.15,.7,'#C8C2B8')],clock=(7,41),alone=1)),post=.55)
B('g06',('',FO(KA((-3.8,-5.2,2.4),(-3.2,-4.6,2.3),(1.2,1.2,2.2),None,29),dict(boy=P((-1.2,1.4),1.1,'happy',seat=.62,legs='cross',look=(1.8,1.2,2))),bis((2.8,1.2),W__,look=(.8,1.2,.4),talk=1,f='happy'),put('dbowle',(1.0,1.2),.12),m='day',h=(8,0))),
 ('The river. The whole',riv(KA((-34,-8,10),(-26,-10,8),(-4,3,4),(2,4,4),23),dict(boy=W((-16,-.4),(-4,-.4),'laughing',mv='run')),livefx=[bis((-18,-2.6),0.,to=(-6,-2.6),pose='run',f='happy'),moving.birds((10,40),7,16,24)],alone=1)),
 ('You run, as',riv(K('mws','boy',az=52,h=-1.9,move='follow',lens=24),dict(boy=W((-6,.4),(8,.4),'laughing',mv='run',look=(20,-2,5),hold=[('rball','R','main',(0,0,0),1.)])),livefx=[bis((-6.4,-2.2),0.,to=(8.0,-2.2),pose='run',f='happy')],alone=1)),
 ('And for ten',riv(KA((13,-5.2,1.3),(16,-5.2,1.3),(6,-1.4,2.8),(9,-1.4,2.8),34),{},livefx=[bis((-4,-1.4),0.,to=(9,-1.4),pose='run',f='happy'),lambda T,s,u,q,t:T.P.t.put('rball',M_((0+13*q,-1.0,.5+2.4*abs(math.sin(q*9))),(t*400,0,0)),1.)],alone=1)),post=.6)
GD=dict(mood='gold',alone=1); BM=(-14.2,1.4); BB_=(-17.8,.6); BL=(-16.0,-.8)
bmia=lambda f='shy',**k:{'mia':P(BM,-H2+.55,f,**{**dict(look='boy'),**k})}; bboy=lambda f='confused',**k:{'boy':P(BB_,H2-.55,f,**{**dict(look='mia'),**k})}
B('g07',('',riv(KA((-27,-11,5.6),(-24.6,-10.2,5.4),(-15.6,3,5),None,29),{**bmia('nervous'),**bboy('happy')},livefx=[lun(BL,S__+.3,look='mia'),bis((-20.8,-1.0),S__+.4,look=(-16,0,3),f='love')],**GD)),
 ('She takes',riv(K('mcu','mia',az=20,h=.0,move='push',lens=44),bmia('shy',talk='shy',yak=(.2,1),p={}),**GD)),
 ('Her ears',riv(K('cu','mia',az=12,h=.0,move='push',lens=50,amt=.4),bmia('blushing',yak=(0,1)),**GD)),
 ('And all you hear',riv(K('cu','boy',az=-14,h=.0,move='push',lens=48,amt=.5),bboy('worried'),wind=1.2,livefx=[moving.leaves((-17,-2),16,7.)],**GD)),post=.9)
B('g08',('',riv(KA((-13.6,-7.8,2.2),(-13.8,-6.8,2.4),(-17.0,.2,3.8),None,31),{**bboy('worried',look=(-16,-.8,3.4))},livefx=[lun(BL,S__+.1,look='boy')],**GD)),
 ('And Luna, for',riv(K(3.0,(-16,-1.3,3.6),az=6,h=.0,move='push',rel=0,lens=50),{},livefx=[lun(BL,S__,look=[(0,(-14,1,7)),(.5,'cam')],f='shy')],**GD)),
 ('She says she likes',riv(K(2.7,(-16,-1.4,3.6),az=-6,h=.0,move='push',rel=0,lens=54),{},livefx=[lun(BL,S__,look='cam',talk=(0,.75),f='love')],**GD)),
 ("She's been",riv(K('mcu','mia',az=24,h=-.2,move='push',lens=44),bmia('tearful'),**GD)),
 ("And you're looking",riv(KA((-21.4,-7.4,4.4),(-20.6,-6.4,4.4),(-15.6,1,4.6),None,32),{**bmia('sad'),**bboy('gentle',look=(-16,-.8,3))},livefx=[lun(BL,S__+.1,look=[(0,'boy'),(.6,'mia')],f='sad')],**GD)),post=.8)
B('g09',('',riv(K('cu','boy',az=-10,h=.0,move='push',lens=46),bboy('shocked',look=(-14,2,6)),**GD)),
 ('But Mia',riv(KA((-21.6,-4.8,5.2),(-22.6,-6.0,5.8),(-14,3,4.4),None,28),{'mia':W((-11.6,-.6),(-3.0,-.6),'sad',look=(8,-1,3)),'boy':P(BB_,H2,'sad',look='mia')},livefx=[dog_('luna',(-13.6,-2.4),0.,to=(-5.4,-2.4),pose='walk',look=(-17,0,5),f='sad')],**GD,ok='AWAY')),post=.9)
B('g10',('',tn(KA((-24,-15,16),(-20,-14,13),(0,4,6),None,24),{},livefx=HOWL,**T3)),post=.8)
# ================================================================ h: zero
SU=dict(m='storm',h=(20,58)); QL=put('dquilt',(3.4,-.6),0.,(0,0,10),.0) if 0 else None; TIS=[put('tissue',(x,y),.12,(0,0,a),1.) for x,y,a in((-3.6,-.8,20),(-4.4,.6,-30),(-2.4,-1.8,70),(4.6,-1.6,10),(5.4,.2,50))]
B('h01',('',riv(KA((-22,-14,3.2),(-19,-14.6,3.8),(6,20,13),None,22),{},mood='gold',alone=1,grade='memory') if 0 else town(KA((-20,-14,3),(-16,-14.6,3.6),(4,14,17),None,22),{},livefx=[moving.leaves((-6,4),20,16.)],mood='rain',alone=1)),
 ("You don't leave",FO(KA((-6.4,-9.0,5.0),(-5.4,-8.0,4.6),(.4,-1.2,2.4),None,28),dict(boy=P((-1.6,-1.4),.9,'worried',seat=.62,legs='cross',look=(1.6,-1,2))),bis((1.4,-1.2),S__-.5,pose='lie',look='cam',f='calm'),*TIS,m='storm',h=(16,0))),
 ('You have a blanket',FO(K('ms','boy',az=8,h=.4,move='push',lens=36),dict(boy=P((-1.6,-1.4),.6,'crying',seat=.62,legs='cross',look=(1.4,-2.6,2),hold=[('tissue','LR',('main','other'),(0,0,0),1.) ] if 0 else [])),bis((1.6,-1.2),S__-.3,pose='lie',look='boy',f='sly'),put('dquilt',(1.45,-.15),.35,(0,0,95),1.),*TIS,m='storm',h=(18,0))),post=.55)
B('h02',('',FO(KA((3.0,3.4,8.0),(3.3,3.8,8.1),(4.45,8.9,8.3),None,46),{},**{**SU,'h':(21,0)})),
 ('He gets up',FO(KA((-3.6,1.6,1.4),(-3.2,2.6,1.6),(1.6,2.6,2.2),(.6,5.2,2.6),27),{},bis((3.2,-3.2),0.,to=(.2,5.4),pose='walk',look=(0,9,3),f='tired',v=.7),m='storm',h=(21,0))),
 ('And this time',FO(F_BACK(1),{'boy':P((-2.3,4.6),PI_,'sad',seat=.62,legs='cross',look=(0,9,4))},BI(),m='storm',h=(21,0),ok='AWAY')),post=.7)
B('h03',('',FO(KA((3.6,4.6,8.2),(3.8,5.2,8.3),(4.45,8.9,8.3),None,60),{},m='storm',h=(21,0))),
 ('His eyes close',FO(F_FACE(50,1.4),{},BI((0,9.4,3.2),lid=[(0,.35),(.4,1.)],f='tired'),m='storm',h=(21,0))),
 ('You hold his paw',FO(F_TWO(34),SB('crying',at=(-1.9,5.9),p=A_(aL=(-.55,-1.55,1.9),kL='flat',dL=(.8,-.4,-.3),aR=(1.0,-.9,3.0),kR='relax')),BI((0,9.4,3.0),lid=1.,f='tired'),m='storm',h=(21,0))),
 ("And you can't",FO(KA((2.6,8.2,3.7),(1.8,8.2,3.7),(-2.2,5.4,3.9),None,54),SB('closed',tears=1) if 0 else SB('crying'),m='storm',h=(21,0))),post=1.2)
B('h04',('',FO(K(2.6,(.5,7.2,3.6),az=172,h=.0,move='still',rel=0,lens=50),{},BI('cam',lid=[(0,1.),(.35,.0)]),m='storm',h=(21,1),free=1)),
 ('Why are you',FO(KA((-2.8,8.1,3.8),(-2.4,8.0,3.7),(.4,6.2,3.5),None,46),{},BI('boy' if 0 else 'cam',talk=(0,.6),f='sly',tilt=.2),m='storm',h=(21,1))),post=.7)
B('h05',('',FO(KA((3.0,8.2,3.8),(2.0,8.2,3.8),(-2.2,5.4,3.9),None,44),SB('crying',shake=1.,p=A_(aL=(-1.4,-1.1,4.6),aR=(1.4,-1.1,4.6),kL='open',kR='open',dL=(-.3,-.6,.7),dR=(.3,-.6,.7)),yak=(0,1)),m='storm',h=(21,1))),
 ('and he looks',FO(KA((-2.6,8.1,3.8),(-2.2,8.0,3.7),(.4,6.2,3.5),None,48),{},BI('cam',lid=.35),m='storm',h=(21,1))),
 ("I'm not dying",FO(KA((-2.2,8.0,3.8),(-1.8,7.9,3.7),(.4,6.2,3.5),None,54),{},BI('cam',talk=(0,.85),f='angry'),m='storm',h=(21,1))),
 ("I'm going to be",FO(KA((-1.6,8.2,3.9),(-1.2,8.0,3.8),(.3,6.2,3.6),None,50),{},BI('cam',talk=(0,.8),f='proud'),m='storm',h=(21,1),free=1)),post=.8)
B('h06',('',town(KA((-1.6,-14.6,14.6),(-2.4,-13.6,14.6),(-3.4,-3,14.9),None,34),{},livefx=[WIR,pig(0,-5.4,-H2+.3,look=(-3,-6,12)),lambda T,s,u,q,t:bird_('pigeon1',(-3.0,-3.),-H2,z=PZ_(-3.0)-max(0,q-.35)**2*34,pose='stand' if q<.35 else 'fly',jaw=.9,f='happy',shake=2,lean=1.5*max(0,q-.25))(T,s,u,q,t),pig(2,-.4,-H2-.3,look=(-3,-6,12))],mood='rain',alone=1)),post=.45)
B('h07',('',FO(KA((3.0,8.2,3.8),(2.2,8.2,3.8),(-2.2,5.4,3.9),None,46),SB('amazed'),m='storm',h=(21,2))),
 ('Luna, he says',FO(F_TWO(30),SB('amazed',look='biscuit' if 0 else (.3,6.9,3.6)),BI([(0,'boy'),(.3,(3,9,1.6))],talk=(0,.3),f='shy'),m='storm',h=(21,2))),
 ('your dog is',FO(KA((3.2,8.1,3.4),(2.8,8.0,3.3),(.5,6.0,3.3),None,50),{},BI((3.4,8.4,.8),f='shy',tilt=.12),m='storm',h=(21,2))),post=.5)
MW=lambda f='panicked',**k:{'mia':P((.2,9.5),0,f,**{**dict(look='boy',p=A_(aL=(-1.2,-1.1,5.6),aR=(1.2,-1.1,5.6),kL='open',kR='open'),pant=1),**k})}
B('h08',('',FO(KA((.6,-1.6,4.6),(.4,.6,4.8),(0,9,5.2),None,30),SIT('shocked',at=(-3.4,4.4),rot=2.6,look=(0,9,6)),bis((3.2,4.2),N_+.4,look=(0,9,6),f='shocked'),flash_([.35]),m='storm',h=(21,3),ok='AWAY')),
 ("It's Mia",FO(KA((3.4,-.6,3.4),(2.8,.4,3.6),(0,9.4,5.0),None,29),MW(),drops_((.2,9.2,6),0.,12,1.5,.7,1.4),flash_([.2]),door=lambda q:min(1,q*5),m='storm',h=(21,3))),
 ("She's screaming",FO(K('mcu','mia',az=-8,h=.0,move='push',lens=42,amt=.5),MW('terror',yak=(0,1),shake=.7),door=1.,m='storm',h=(21,3),free=1)),
 ("And you don't",FO(K('cu','boy',az=-10,h=.0,move='push',lens=46,amt=.5),dict(boy=P((-2.0,4.4),2.6,'panicked',look=(0,9.4,6))),door=1.,m='storm',h=(21,3))),post=.5)
B('h09',('',FO(K(3.4,(1.9,3.8,3.6),az=-30,h=.0,move='push',rel=0,lens=48),{},bis((2.2,4.2),S__-.3,look=[(0,(0,-2,5)),(.3,'cam')],f='shocked'),door=1.,m='storm',h=(21,4))),
 ("Luna's gone",FO(K(2.7,(1.9,3.6,3.6),az=-20,h=.0,move='push',rel=0,lens=52,amt=.5),{},bis((2.2,4.2),S__-.3,look='cam',talk=(0,1),f='sad'),flash_([.5]),door=1.,m='storm',h=(21,4))),
 ("And it's zero",FO(KA((3.4,-6.6,1.6),(2.6,-5.2,1.8),(0,9,4.6),None,24),{**MW('terror'),'boy':P((-2.0,3.0),PI_,'shocked',look=(0,9,5))},bis((2.2,4.2),N_,look=(0,9,5)),flash_([.15]),door=1.,m='storm',h=(21,4),ok='AWAY')),post=.45)
# ================================================================ i: the mill
SR=dict(mood='storm',alone=1); RT=lambda x=0,y=-4,n=240:moving.rain((x-22,x+22,y-20,y+20),n,18)
TW=lambda A,B,**k:W(A,B,'determined',mv='run',**k)
B('i01',('',tn(K('mws','boy',az=30,h=-1.6,move='follow',lens=24),dict(boy=TW((-12,-2),(2,-2),look=(14,-4,6)),mia=W((-15,.6),(-1,.6),'panicked',mv='run')),livefx=[bis((-10,-4.6),0.,to=(5,-4.6),pose='run'),RT(-4,-6),flash_([.5],(-30,40,18))],**SR)),
 ('The street is',tn(KA((15,-6,1.5),(13,-6.4,1.7),(-6,-1,3.4),None,28),dict(boy=TW((-8,-2),(6,-2)),mia=W((-11,.8),(3,.8),'panicked',mv='run')),livefx=[bis((-7,-4.6),0.,to=(8.0,-4.4),pose='run'),RT(2,-4),*[drops_((x,-3,.2),k*.25,14,4.,1.,2.,k) for k,x in enumerate((-4,-1,2,5))]],**SR)),post=.25)
B('i02',('',tn(KA((-9,-11,7),(-7,-10,6.4),(0,-2,5),None,28),dict(boy=P((1,-2),-.6,'panicked',look=(-8,-8,6),p=OPEN),**{k:P(a,(1,-2),'worried',look='boy',talk='lively',yak=(0,1),bg=1) for k,a in(('uncle1',(6.5,2.2)),('aunty0',(-4.4,3.4)))},mia=P((4.2,-4.4),-H2,'crying',look='boy')),livefx=[RT(0,-4)],**SR)),
 ('So you ask',tn(K('cu','boy',az=6,h=-.4,move='push',lens=44,amt=.5),dict(boy=P((1,-2),-.1,'determined',look=(3,-16,14))),livefx=[RT(1,-6)],**SR)),post=.4)
B('i03',('',tn(KA((1.2,-12,1.3),(1.1,-9.6,1.3),(1,-2,5.4),None,24),dict(boy=P((1,-2),0,'determined',look=(1,-16,13),beat=[(.40,dict(f='shout',cp=-.16,aL=(-1.8,-.4,4.6),aR=(1.8,-.4,4.6),kL='fist',kR='fist'))])),livefx=[RT(1,-3)],**SR)),
 ('has anybody',tn(KA((5,-10,8),(9,-16,21),(1,-2,5),(1,-1,3),24),dict(boy=P((1,-2),0,'shout',look=(1,-16,13),p=A_(aL=(-1.8,-.4,4.6),aR=(1.8,-.4,4.6),kL='fist',kR='fist',cp=-.16))),livefx=[RT(1,-3,300)],**SR)),post=.35)
B('i04',('',tn(KA((-3,-11,3.5),(-2.4,-10.6,3.3),(1,-2,5.6),None,34),dict(boy=P((1,-2),-.2,'nervous',look=(1,-10,14))),livefx=[RT(1,-3,300)],**SR)),
 ('And then the roofs',tn(KA((8,-15,8),(10,-16,10),(-2,14,19),None,24),{},livefx=[flock((-2,6),22,'pigeon',13,20,.8,1.2),flock((2,2),10,'crow',9,24,-.7,1.1),RT(0,0,200),flash_([.3],(10,60,18))],**SR)),
 ('North! scream',tn(KA((-6,-9,8),(-4,-10,10),(-2,0,14),None,28),{},livefx=[flock((-2,0),16,'pigeon',6,13,1.3,1.3),RT(0,0,160)],**SR)),
 ('The old mill! scream',tn(KA((2,-12,10),(1.0,-11,11),(1,-1,13),None,32),{},livefx=[flock((1,-1),12,'crow',4.6,12.4,1.4,1.2),RT(0,0,160),flash_([.2])],**SR)),
 ('And a small voice',tn(K(3.0,(6.0,-8.0,1.1),az=-14,h=.4,move='push',rel=0,lens=46),{},livefx=[rat_('rat',(6.0,-8.0),S__+.2,s=1.15,look='cam',talk=(.4,1),f='sad'),moving.rain((2,10,-11,-5),60,9)],**SR)),post=.4)
B('i05',('',tn(KA((10.6,-13.4,2.8),(9.6,-12.6,2.8),(4.6,-9.2,2.6),None,32),{},livefx=[cat((8.0,-7.8),0.,z=0.,to=(3.6,-9.2),pose='walk',look=(0,-12,3),f='angry',shake=.6),RT(5,-8,170)],**SR)),
 ('For a dog',tn(K(2.8,(3.4,-9.4,3.4),az=4,h=.0,move='push',rel=0,lens=48),{},livefx=[cat((3.4,-9.0),S__,pose='sit',look=(9,-14,4),lid=.8,f='angry'),moving.rain((0,7,-13,-6),60,9)],**SR)),
 ('We will never',tn(K(2.4,(3.4,-9.4,3.4),az=-4,h=.0,move='push',rel=0,lens=54),{},livefx=[cat((3.4,-9.0),S__,pose='sit',look='cam',talk=(0,.85),f='angry'),moving.rain((0,7,-13,-6),60,9)],**SR)),post=.45)
LIT=dict(livefx=0)
B('i06',('',fld(KA((-20,-12,16),(-10,-10,9),(18,30,9),None,24),dict(boy=P((8.0,-1.6),PI_,'shocked',look=(20,31,12)),mia=P((11.4,-2.2),PI_,'terror',look=(20,31,12))),livefx=[bis((5.2,-.6),N_,look=(20,31,12)),RAIN(4,2,300),flash_([.6],(40,80,24))],**ST,ok='AWAY')),
 ('The bridge is gone',fld(KA((-26,2,7),(-24,3,6),(-14,24,2.4),None,27),{},livefx=[RAIN(-18,12,220),fx.splash((-15,19,1.0),.2,2.2,30)],**ST)),
 ('Luna! you scream',fld(K('mcu','boy',az=-10,h=-.2,move='push',lens=40,amt=.5),dict(boy=P((8.0,-1.6),2.5,'shout',look=(20,31,16),p=A_(aL=(-.75,-1.0,7.0),aR=(.75,-1.0,7.0),kL='flat',kR='flat',dL=(.3,-.6,.7),dR=(-.3,-.6,.7)))),livefx=[RAIN(6,-4,220)],**ST,free=1)),
 ('And from the top',fld(KA((13,4,14),(15.6,10,16.4),(20,25,18.2),None,40),{},livefx=[RAIN(18,14,150),flash_([.4])],**ST)),
 ("not now",lof(KA((-3.6,-3.4,3.6),(-3.0,-2.8,3.5),(.4,2.6,2.4),None,36),{},livefx=[lun((-1.0,3.0),-.75,pose='lie',look=[(0,(6,-6,8)),(.4,(1,2,1))],talk=(0,.8),f='angry')],**SR)),post=.5)
WZ=1.05; SPL=lambda x,y,t0=.0,s=1.6:fx.splash((x,y,WZ),t0,s,30)
B('i07',('',fld(KA((3,-9,2.2),(5,-7.6,2.0),(15,3,2.6),None,27),dict(boy=W((10,-3.6),(16.6,2.6),'determined',mv='run',z=-.5)),livefx=[SPL(12,-1,.1,1.4),SPL(14.4,1,.55,1.6),RAIN(12,-2,220)],**ST)),
 ("It's at your chest",fld(KA((10,1.6,2.4),(11,2.4,2.4),(17,8,2.2),None,32),dict(boy=P((16.4,6.4),2.2,'panicked',z=-3.4,zto=-4.0,look=(20,28,8),shake=.8,p=A_(aL=(-1.7,-.8,6.4),aR=(1.7,-.8,6.4),kL='open',kR='open'))),livefx=[SPL(16,6,.0,1.2),SPL(17,6.6,.5,1.2),RAIN(16,4,200)],**ST,ok='AWAY CUT')),
 ('And then there',fld(KA((12.6,3.6,2.1),(13.4,5.6,1.8),(17.4,12,1.6),None,36),dict(boy=P((17.2,11.4),.8,'terror',z=-5.0,zto=-6.4,to=(18.6,12.0),roll=22 if 0 else 0,look=(12,4,6),shake=1.4,p=A_(aL=(-1.0,-.3,8.6),aR=(1.0,-.3,8.6),kL='open',kR='open'))),livefx=[SPL(17.2,11.,.1,1.8),SPL(18.,11.4,.6,1.6),RAIN(16,8,200)],**ST,ok='CUT HIDE AWAY')),post=.25)
HO=lambda f='shocked',**k:{'boy':P((17.4,11.6),H2-.5,f,z=-5.3,**{**dict(look=(20,2,6),p=A_(aL=(-1.5,-.8,6.2),aR=(1.5,-.8,6.2),kL='open',kR='open')),**k})}
BD_=lambda **k:bis((13.9,12.0),0.02,z=lambda q:-1.75+.18*math.sin(q*14),pose='swim',jaw=.12,f='angry',look=(18,11.8,2.2),**k)
B('i08',('',fld(KA((16.0,2.6,2.6),(15.6,3.6,2.6),(16.2,11.8,1.9),None,40),HO(),livefx=[BD_(),SPL(17,11,.0,1.4),RAIN(16,8,160)],**ST,ok='CUT HIDE AWAY')),
 ('Eleven years',fld(KA((13.6,4.0,2.6),(14.0,5.0,2.5),(15.4,12.0,2.0),None,50),HO('amazed'),livefx=[BD_(),SPL(14,11,.3,1.0),RAIN(16,8,140),flash_([.4])],**ST,ok='CUT HIDE AWAY')),
 ("But he doesn't",fld(KA((10.4,5.0,3.4),(11.4,6.2,3.0),(16,11.9,1.9),None,38),HO('determined',look=(13,10,4)),livefx=[BD_(),SPL(16,11,.0,1.4),RAIN(16,8,160)],**ST,ok='CUT HIDE AWAY')),post=.55)
B('i09',('',fld(KA((13.0,5.4,2.2),(12.2,6.2,3.0),(17.4,9.4,2.6),(17.4,10.,4.6),30),{},livefx=[*herd(look='cam',f='calm'),RAIN(14,8,140),SPL(14.4,9,.0,1.)],**ST)),
 ('Six cows',fld(KA((-6,2,3.2),(-2,3.2,3.8),(18,14,3.4),None,26),{},livefx=[*herd(look=(-2,4,5)),RAIN(10,8,260),flash_([.35],(60,60,20)),SPL(14,14,.2,1.8),SPL(14,8,.5,1.8)],**ST)),
 ("We're still",fld(K(4.6,(13.6,5.4,3.2),az=-78,h=.2,move='push',rel=0,lens=46),{},livefx=[*herd(talk=(0,.8),look='cam',f='angry')[:3],moving.rain((8,20,0,12),90,12)],**ST)),post=.5)
RUNZ=3.22
B('i10',('',fld(KA((4.0,6,5.4),(5.4,10,6.0),(17.8,9,5.4),(17.8,16,5.6),26),dict(boy=W((17.7,5.0),(17.8,18.5),'nervous',mv='run',z=RUNZ,look=(18,28,6))),livefx=[*herd(look=(6,10,5),f='shocked'),RAIN(14,10,220)],**ST,ok='AWAY')),
 ('Sorry. Sorry!' if 0 else 'Mind my hip',fld(KA((8.4,13.0,3.4),(9.2,14.0,3.4),(14.4,15.7,3.0),None,40),dict(boy=P((17.8,20.6),2.6,'embarrassed',z=RUNZ,look=(14,15,4),p=OPEN)),livefx=[*herd()[:3],*herd()[4:],cow_('cow3',COWS[3],PI_,z=CZ,look='cam',talk=(0,.8),f='angry'),RAIN(14,12,160)],**ST)),post=.35)
LUN=lambda **k:lun((-1.2,3.0),-.55,pose='lie',**{**dict(look=(1.2,1.8,.8),f='love'),**k})
PUPS=[dog_('pup%d'%i,p,r,pose='sleep' if i%2==0 else 'lie',z=.12,f='happy',shake=.4) for i,(p,r) in enumerate((((1.7,2.9),2.6),((2.3,2.0),2.9),((1.9,1.0),2.5),((.9,.7),2.0),((3.2,1.3),2.8)))]
LF=dict(mood='storm',alone=1)
B('i11',('',lof(KA((5.6,-8.8,6.8),(4.4,-7.4,6.0),(-1.6,2,3.0),None,24),dict(boy=P((-3.8,-3.0),2.5,'amazed',look=(.6,2.4,1.6),p=OPEN)),livefx=[LUN(),*PUPS],**LF,ok='AWAY')),
 ('is Luna',lof(K(4.4,(-.1,2.5,2.0),az=-10,h=.5,move='push',rel=0,lens=46),{},livefx=[LUN(look='cam',f='tired'),PUPS[0]],**LF)),
 ('And one',lof(KA((1.4,-3.6,3.0),(2.0,-3.0,2.8),(1.6,2.0,1.0),(2.3,1.7,1.0),40),{},livefx=[LUN(),*PUPS],**LF)),
 ('Five',lof(K('cu','boy',az=-8,h=-.3,move='push',lens=46),dict(boy=P((-2.2,-3.2),2.5,'tearful',seat=.62,legs='tuck',look=(1,2,1))),**LF)),
 ('The pigeons had',lof(KA((0,1.4,7.0),(0,3.0,7.1),(0,9,7.3),None,48),{},livefx=[bird_('pigeon0',(-.75,8.6),S__,z=5.55,look=[(0,(1,2,1)),(.4,(1.2,8.6,7))],talk=(.2,1),f='shocked'),bird_('pigeon1',(.85,8.6),S__-.2,z=5.55,look=(1,2,1),f='shocked',jaw=.5)],**LF)),post=.55)
LEAN=lambda k:dict(K('ms','boy',az=6,h=.1,move='push',lens=34),roll=k)
B('i12',('',lof(K('ms','boy',az=10,h=.1,move='push',lens=34),dict(boy=P((1.4,-3.0),.0,'happy',look=(1.4,-5,3),p=A_(aL=(-.95,-1.45,3.9),aR=(.95,-1.45,3.9),kL='flat',kR='flat',dL=(.7,-.4,-.2),dR=(-.7,-.4,-.2)))),livefx=[pups_(),LUN(look='boy')],**LF)),
 ('It has never',lof(K('cu','boy',az=-4,h=-1.2,move='push',lens=42),dict(boy=P((1.4,-3.0),.0,'laughing',look=(1.4,-5,3))),livefx=[pups_()],**LF)),
 ('And then the floor',lof(dict(KA((3.0,-9.4,5.4),(3.6,-9.0,4.6),(0,1,4.2),None,23),roll=-11),dict(boy=P((1.0,-2.4),.2,'shocked',look=(-4,-6,8),p=dict(OPEN,cl=.18))),livefx=[pups_(),bis((-3.4,-1.2),S__,look=(3,-6,8),f='shocked'),lun((3.6,.4),S__-.4,pose='stand',look=(-4,-6,8),f='shocked'),fx.dustcloud((2,3,9),.1,1.4,'#C9A878'),broken_((3,5,9.5),.25,5,1.)],**LF)),post=.3)
B('i13',('',lof(dict(KA((-2.2,-11.0,4.6),(-3.2,-10.8,4.0),(-7.0,-5.6,3.6),None,28),roll=10),dict(boy=dict(W((-1.8,-4.4),(-6.8,-6.0),'panicked',mv='run'))),livefx=[pups_(),bis((-3.4,-6.6),0.,to=(-8.4,-6.8),pose='run'),fx.dustcloud((-5,-3,8),.0,1.4,'#C9A878'),broken_((-5,-2,9),.0,8,1.)],**LF)),
 ('Over the cows',fld(KA((4,10,4.4),(5.4,8,4.8),(18,18,4.6),(18,11,4.6),26),dict(boy=W((17.8,22.0),(17.8,10.0),'panicked',mv='run',z=RUNZ)),livefx=[pups_(),bis((17.7,16),0.,z=RUNZ+.1,to=(17.7,4.6),pose='run'),lun((17.7,19),0.,z=RUNZ+.1,to=(17.7,7.4),pose='run'),*herd(look=(6,10,5)),RAIN(14,10,220)],**ST)),
 ('And behind',fld(KA((14.0,14.6,4.0),(14.6,16.4,3.6),(18.6,24.4,3.4),None,30),dict(boy=P((18.2,22.6),.2,'terror',z=3.0,zto=4.0,to=(17.9,18.6),noblob=1,p=dict(FLY,pitch=.35))),livefx=[pups_(),broken_((18.4,24.6,2.2),.05,12,9.),SPL(18.4,24.4,.05,2.2),*herd()[3:5],RAIN(16,18,160)],**ST,ok='CUT HIDE AWAY')),post=.25)
B('i14',('',flx(KA((-14,-8,7),(-10,-7,6),(20,30,8),(23,30,5),25),{},livefx=[millfall_(),SPL(26,28,1.0,3.),fx.splash((30,28,1.),1.7,5.,40),fx.splash((36,28,1.),2.0,5.,40),fx.splash((24,24,1.),2.2,4.,40),RAIN(4,4,280),flash_([.2,1.5],(50,90,24))],**ST)),
 ('Like somebody',flx(KA((-7,-9,5.4),(-8,-10,5.6),(4,2,5.0),None,30),dict(boy=P((2,-1.6),PI_-.4,'amazed',look=(26,30,4)),mia=P((6,-2.0),PI_-.2,'amazed',look=(26,30,4))),livefx=[bis((-1.2,-.8),N_-.4,look=(26,30,4)),lun((9.4,-1.0),N_-.3,look=(26,30,4)),millfall_(q0=-2.,q1=-.2),fx.mist((14,38,22,36),2.,22,6.,'#9AAAC8',.35),RAIN(4,2,200)],**ST,ok='AWAY SMALL')),post=.9)
# ================================================================ j: us, or them
DK=lambda y:1.2+2.6*math.sin(PI_*(y-9.6)/45.4)+.02; BX=lambda x,y:dict(z=DK(y))
JM=lambda f,**k:{'mia':P((-13.3,14.6),-.9,f,z=DK(14.6),**{**dict(seat=.62,legs='tuck',look=(-15,12.8,2.6)),**k})}
JB_=lambda f,at=(-16.6,14.8),**k:{'boy':P(at,.7,f,z=DK(at[1]),**{**dict(seat=.62,legs='cross',look='mia'),**k})}
JP=[dog_('pup%d'%i,(-15.6+.62*i-(.8 if i>2 else 0),12.6-.5*(i%2)),-H2+.9*math.sin(i*2),z=DK(12.4),pose=('sit','stand','lie')[i%3],f='happy',talk=(1 if i%2 else 0)) for i in range(5)]
JL=lun((-14.4,16.0),S__-.1,z=DK(16.)+.0,pose='lie',look=(-15,12,2.4),f='love')
B('j01',('',flx(KA((-15.6,1.8,7.4),(-15.4,3.2,6.6),(-15.0,14.4,3.6),None,30),{**JM('happy'),**JB_('smile')},livefx=[*JP,JL,RAIN(-15,10,170)],**ST)),
 ('She laughs',flx(K('mcu','mia',az=20,h=.1,move='push',lens=42),JM('laughing',loop='laugh',look='boy'),livefx=[RAIN(-14,8,110)],**ST,free=1)),
 ('She talks',flx(KA((-19.6,5.6,5.6),(-18.4,6.4,5.4),(-14.4,14.4,4.6),None,34),{**JM('happy',look='boy',talk='lively',yak=(0,1)),**JB_('sad')},livefx=[*JP,RAIN(-15,8,140)],**ST)),
 ('And all you hear',flx(K('cu','boy',az=-10,h=.0,move='push',lens=46,amt=.5),JB_('sad'),livefx=[RAIN(-15,8,130)],**ST)),post=.9)
B('j02',('',flx(KA((-19.4,5.0,4.8),(-18.6,6.2,4.6),(-16.8,14,4.0),None,36),JB_('tired',look=(-18.0,13,4)),livefx=[cat((-18.0,12.6),S__+.4,z=DK(12.6),pose='sit',look='cam',talk=(.3,.9),f='tired'),RAIN(-17,8,130)],**ST)),
 ('The seventh',flx(K(2.6,(-18.0,12.2,DK(12.6)+3.3),az=6,h=.0,move='push',rel=0,lens=52,amt=.5),{},livefx=[cat((-18.0,12.6),S__+.1,z=DK(12.6),pose='sit',look='cam',talk=1,lid=.2),RAIN(-17,7,110)],**ST)),
 ('Us, or them',flx(K('cu','boy',az=8,h=.0,move='push',lens=48,amt=.4),JB_('worried',look=(-15,8,6)),livefx=[RAIN(-15,8,130)],**ST)),post=.7)
NM=dict(m='storm',h=(23,56)); BW2=(.1,2.6); BWF=put('dbowl',BW2,.12,(0,0,0),1.05)
B('j03',('',FO(KA((4.6,-7.6,5.6),(3.6,-6.2,4.6),(0,3.4,1.6),None,26),{},BWF,door=1.,**NM)),
 ('The same way',FO(K(3.4,(BW2[0],BW2[1],.5),az=-10,h=2.2,move='push',rel=0,lens=44),{},BWF,door=1.,**NM)),post=.65)
JK=lambda f,**k:{'boy':P((-1.6,3.6),.95,f,**{**dict(seat=.62,legs='cross',look=(2.2,3.4,3.4)),**k})}
BK_=lambda look='boy',f='calm',**k:bis((3.4,3.2),W__,look=look,f=f,**k)
B('j04',('',FO(KA((-3.0,-6.0,3.8),(-2.4,-5.0,3.6),(.8,3.2,2.8),None,30),JK('tearful'),BK_(),BWF,door=1.,**NM)),
 ("I'll never hear" if 0 else 'hear you again',FO(K('cu','boy',az=-24,h=.0,move='push',lens=46),JK('tearful'),door=1.,**NM)),post=.75)
B('j05',('',FO(K(3.8,(2.5,2.9,3.3),az=-46,h=.1,move='push',rel=0,lens=46),{},BK_((-1.6,3.4,4),talk=1,f='calm'),door=1.,**NM)),
 ("You don't need",FO(KA((-3.0,-5.0,3.6),(-2.6,-4.4,3.5),(.9,3.3,2.8),None,32),JK('sad'),BK_(talk=1,f='love'),BWF,door=1.,**NM)),
 ('You need a ball',FO(K(3.0,(2.4,2.8,3.3),az=-40,h=.0,move='push',rel=0,lens=50),{},BK_('cam',talk=(0,.9),f='sly'),door=1.,**NM)),post=.75)
B('j06',('',FO(K('mcu','boy',az=-20,h=.0,move='push',lens=44,amt=.4),JK('crying'),door=1.,**NM)),post=.9)
HK=dict(at=(1.95,2.55)); KNE=lambda **k:bis((2.05,2.3),W__-.16,pose='sleep',z=.42,**k); PET=A_(aL=(-.72,-1.62,3.0),kL='flat',dL=(.6,-.6,-.5),aR=(.9,-.9,2.6),cp=.16,hp=.2)
B('j07',('',FO(KA((-2.4,-4.6,3.2),(-2.0,-4.0,3.1),(1.6,3.2,2.9),None,36),JK('crying'),BK_([(0,(4,8,3)),(.6,'boy')],f='love'),door=1.,**NM)),
 ('Then he puts',FO(KA((1.8,-4.8,3.0),(1.4,-4.0,2.8),(-.4,3.0,2.3),None,36),JK('crying',look=(-.4,2.2,1.6),p=PET),KNE(lid=.4,f='love'),door=1.,**NM)),
 ('there he is',FO(K(3.0,(.0,2.3,1.6),az=-6,h=.5,move='push',rel=0,lens=50,amt=.35),JK('crying',look=(-.4,2.2,1.6),p=PET),KNE(lid=[(0,.35),(.75,.75)],talk=(.02,.7),f='love'),door=1.,**NM,ok='CUT HIDE AWAY')),post=2.0)
B('j08',('',FO(KA((3.2,-4.6,2.4),(2.8,-3.8,2.2),(-.2,2.8,1.8),None,34),{'boy':P((-.9,4.9),.38,'crying',seat=.62,legs='tuck',look=(.2,2.6,.4),p=A_(cp=.95,hp=.35,aL=(-.75,-2.2,1.3),aR=(.75,-2.2,1.3),kL='flat',kR='flat'))},BWF,door=1.,**NM,ok='CUT AWAY HIDE')),
 ('It still',FO(K('cu','boy',az=-6,h=.0,move='push',lens=46),JK('tasting',look=(1,-4,5)),drops_((-1,2.4,4),.0,10,1.5,.7,1.),door=1.,**NM)),post=.7)
B('j09',('',FO(KA((-3.0,-5.0,3.6),(-2.6,-4.4,3.5),(.9,3.3,2.8),None,34),JK('hopeful' if 0 else 'worried'),BK_(f='love'),BWF,door=1.,**NM)),
 ('He opens',FO(K(3.0,(2.4,2.8,3.3),az=-40,h=.0,move='push',rel=0,lens=50),{},BK_('cam',talk=(.05,.35),f='happy'),door=1.,**NM)),
 ('And you know',FO(K('mcu','boy',az=-16,h=.0,move='push',lens=46,amt=.4),JK('loving'),door=1.,**NM)),post=1.1)
# ================================================================ k: nine o'clock
KM=lambda f,**k:{'mia':P((.6,9.3),0,f,**{**dict(look='boy',p=A_(aL=(-.95,-1.2,4.6),aR=(.95,-1.2,4.6),kL='flat',kR='flat')),**k})}
B('k01',('',FO(KA((-4.4,-3.6,4.2),(-3.6,-2.6,4.2),(.4,8,4.6),None,30),{**KM('confused'),**JK('surprised',look='mia')},BWF,bis((3.4,3.2),W__-.6,look='mia',f='happy'),door=1.,**NM,ok='AWAY')),
 ("It's Mia",FO(K('mcu','mia',az=8,h=.0,move='push',lens=42),KM('confused'),door=1.,**NM,free=1)),
 ('And you understand',FO(K('cu','boy',az=-14,h=.0,move='push',lens=44,amt=.5),{'boy':P((-1.6,4.4),2.5,'excited',look='mia' if 0 else (.6,9.3,7))},door=1.,**NM)),post=.4)
KB=lambda f,**k:{'boy':P((-1.8,6.0),2.5,f,**{**dict(look='mia'),**k})}
B('k02',('',FO(KA((3.8,2.2,5.0),(3.2,2.8,5.0),(-.4,8.0,5.0),None,30),{**KM('surprised'),**KB('excited',talk='lively',yak=(0,1))},door=1.,**NM)),
 ('And Mia turns',FO(K('cu','mia',az=-10,h=.0,move='push',lens=48,amt=.4),KM('blushing'),door=1.,**NM,free=1)),
 ('Weather',FO(K('mcu',('boy','mia'),az=36,h=.1,move='push',lens=36,rel=0),{**KM('shy'),**KB('laughing')},hearts_((-.4,7.4,7.4),7,.55),door=1.,**NM,free=1)),post=.85)
HB=dict(mood='lamp',clock=(0,20),alone=1); HG=lambda fb='crying',fm='loving':{'boy':P((-.75,-1.0),H2,fb,look=(4,-6,7),p=A_(cp=.10,aL=(-1.2,-1.75,5.9),aR=(1.2,-1.75,5.9),kL='flat',kR='flat',dL=(.7,-.7,0),dR=(-.7,-.7,0))),'mother':P((1.45,-1.2),-H2,fm,z=.25,noblob=1,look=(-4,-8,7),p=A_(cp=.05,aL=(-1.15,-1.7,5.6),aR=(1.15,-1.7,5.6),kL='flat',kR='flat',dL=(.7,-.7,0),dR=(-.7,-.7,0)))}
SLP=[put('slipr',(2.0,-2.6),.12,(0,0,30),1.1),put('slipr',(3.0,-1.4),.35,(30,70,-40),1.1)]
B('k03',('',den(KA((-2.6,-10.2,5.0),(-1.6,-9.4,5.0),(.5,-1.2,4.4),None,30),HG(),livefx=SLP,**HB,ok='HIDE AWAY')),
 ('What did you say',den(K('mcu','boy',az=10,h=.0,move='push',lens=42),dict(boy=P((-1.5,-1.4),H2-.75,'hopeful' if 0 else 'gentle',look=(2.2,-2,7.4),yak=(0,1))),**HB)),
 ('She says it again',den(K('cu','mother',az=-8,h=.0,move='push',lens=48,amt=.4),dict(mother=P((2.0,-1.2),-H2+.75,'loving',look=(-1.8,-1.8,6),yak=(.05,.8))),**HB)),
 ('And this time',den(KA((-1.6,-9.6,5.2),(-1.8,-10.4,5.6),(.4,-1.2,4.8),None,32),HG('loving','happy'),livefx=SLP,**HB,ok='HIDE AWAY')),post=.9)
B('k04',('',town(KA((-15,-3.4,4.6),(-10,-3.8,4.4),(-6,-11,3.4),(2,-11,3.4),27),{'grandma':P((-11.6,-11.2),.2,'happy',z=G,look=(-10,-9,1)),'kidA':P((-6.6,-11.0),.2,'excited',z=G,look=(-5.6,-9,1),beat=[(.3,dict(aL=(-1.4,-.3,7.4),aR=(1.4,-.3,7.4)))]),'uncle2':P((-1.8,-11.2),.0,'gentle',z=G,look=(-1,-9,1)),'mia':P((3.4,-11.0),-.2,'happy',z=G,look=(3,-9,1))},livefx=[dog_('pup%d'%i,(x,-9.2),-H2+.5*math.sin(i*3)+(PI_ if i==1 else 0),z=G,pose=('sit','stand','sit','stand')[i],f='happy',hop=.2*(i%2),wag=1.) for i,x in enumerate((-10.2,-5.4,-.6,4.2))]+[lun((6.6,-11.6),S__-.5,z=G,f='proud')],alone=1)),
 ('The fifth one',den(KA((1.8,-1.4,7.2),(2.6,-.4,6.9),(6.4,6.6,3.6),None,33),{'boyk':P((.9,6.9),-H2,'asleep',lie=1,z=2.42,front=-.5,noblob=1,p=A_(aL=(-1.1,-.75,4.4),aR=(1.1,-.75,4.4),kL='relax',kR='relax',dL=(.2,-.3,-1),dR=(-.2,-.3,-1),ht=.35))},livefx=[dog_('pup4',(5.3,5.4),PI_-.9,z=3.3,pose='sleep',lid=1.,s=1.),put('cover',(2.7,6.9),3.35),bis((-2.6,2.4),S__+.4,pose='sleep',lid=1.)],mood='dawn',clock=(6,30),alone=1,ok='AWAY')),post=.7)
B('k05',('',FO(KA((3.0,3.4,8.0),(3.3,3.8,8.1),(4.45,8.9,8.3),None,46),{},m='lamp',h=(21,0))),
 ('an old dog',FO(KA((-3.6,1.6,1.4),(-3.2,2.6,1.6),(1.6,2.6,2.2),(.6,5.2,2.6),27),{},bis((3.2,-3.4),0.,to=(.2,5.4),pose='walk',look=(0,9,3),f='happy'),m='lamp',h=(21,0))),
 ("But he doesn't",FO(KA((3.2,-5.4,2.6),(2.6,-4.2,2.8),(-.6,7,4.2),None,28),{'boy':P((-2.0,6.4),2.4,'excited',look=(.4,6,3),**BALL(5.8))},bis((1.0,5.2),N_+.5,look='boy',pose='stand',f='happy',hop=.25),m='lamp',h=(21,0),ok='AWAY')),
 ('There’s no' if 0 else 'His boy has',riv(KA((-30,-10,6),(-20,-9,3.4),(-4,2,4),(2,2,4),24),dict(boy=dict(W((-13,-.2),(1,-.2),'laughing',mv='run',**BALL(6.)))),livefx=[bis((-14.4,-2.4),0.,to=(0,-2.4),pose='run',f='happy'),dog_('pup4',(-17,-1.6),0.,to=(-3.4,-1.6),pose='run',f='happy')],mood='gold',alone=1)),post=.9)
B('k06',('',FO(KA((-4.8,-8.8,7.0),(-3.4,-7.0,5.4),(.2,3,1.2),None,25),{},put('dbowle',BW,.12,(0,0,0),1.05),m='day',h=(15,20))),
 ('Where it had',FO(K(3.6,(BW[0],BW[1],.5),az=-12,h=2.4,move='push',rel=0,lens=42),{},put('dbowle',BW,.12,(0,0,0),1.05),m='day',h=(15,20))),post=.75)
PU=lambda q:max(0.,min(1.,(q-.10)/.80)); BXQ=lambda q:5.4-5.3*(lambda x:x*x*(3-2*x))(PU(q)); BWM=lambda T,s,u,q,t:T.P.t.put('dbowl',M_((BXQ(q),BW[1],.12),(0,0,0)),1.05)
MO=dict(m='day',h=(15,44),grade='memory')
B('k07',('',FO(K(4.0,(7.4,2.6,3.2),az=-28,h=.2,move='push',rel=0,lens=42),{},bis((7.0,2.6),W__+.4,look=[(0,(4,1,1)),(.4,(0,9,5))],f='calm',tilt=.1),**MO)),
 ('He looked at',FO(KA((1.6,-4.0,3.0),(2.0,-3.4,2.8),(6.4,2.6,2.2),None,34),{},put('dbowl',(5.4,BW[1]),.12,(0,0,0),1.05),bis((8.0,2.6),W__,look=(5.4,2.6,.5),f='sly'),**MO)),
 ('And very slowly',FO(KA((-2.4,-4.4,2.0),(-3.0,-4.0,1.8),(4.0,2.7,1.5),(1.4,2.7,1.5),28),{},BWM,bis(lambda q:(BXQ(q)+3.25,BW[1]),W__,pose='walk',ph=lambda q:BXQ(q)*.42,pitch=-.62,f='calm',turn=.1),**MO)),
 ('Exactly there',FO(KA((-.6,-1.6,1.0),(-.8,-1.9,1.0),(.4,6,2.6),None,30),{},put('dbowl',BW,.12,(0,0,0),1.05),bis((3.6,3.2),W__-.5,look=(0,9,4),f='shy'),**MO)),post=.7)
B('k08',('',FO(K(4.2,(3.2,3.0,3.4),az=-24,h=.0,move='push',rel=0,lens=48),{},bis((3.6,3.2),S__-.7,look=(0,9,4.4),f='sad'),**MO)),
 ('He just wanted',FO(KA((3.2,-5.6,2.2),(2.8,-5.0,2.4),(.4,8,3.8),None,28),dict(boy=dict(W((0,14.),(0,9.8),'smile',look=(0,3,4),**PHW))),put('dbowl',BW,.12,(0,0,0),1.05),bis((3.6,4.2),N_+.6,look='boy',f='love',wag=1.),door=1.,**MO)),post=1.6)
SIS=lambda f='neutral',**k:{'sister':P((-1.5,3.0),.75,f,**{**dict(seat=.42,legs='cross',look=(.2,2.4,.6)),**k})}
B('k09',('',FO(KA((4.6,-7.2,4.6),(3.8,-6.0,4.0),(-.2,3,1.8),None,27),{**SIS()},put('dbowl',BW,.12,(0,0,0),1.05),put('bigstraw',(BW[0]-.3,BW[1]-.1),.5,(0,-14,190),1.15),fish_((2.6,2.0),.12,.8),m='day',h=(10,10))),post=.5)
B('k10',('',FO(K('ms','sister',az=6,h=.1,move='push',lens=40),SIS('unimpressed',look='cam' if 0 else (1.8,-9,4.4)),put('dbowl',BW,.12,(0,0,0),1.05),put('bigstraw',(BW[0]-.3,BW[1]-.1),.5,(0,-14,190),1.15),m='day',h=(10,10))),
 ('Again',FO(K(3.0,(2.5,1.9,1.2),az=-6,h=.2,move='push',rel=0,lens=48,amt=.5),{},fish_((2.6,2.0),.12,.8,talk=(.0,.35),swim=0),m='day',h=(10,10))),pre=.3,post=1.9)
