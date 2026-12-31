"""What if the sun didn't rise tomorrow? a hook, b yesterday, c days 1-4, d the old man, e the gym and the choice, f the night on the bicycle, g his daughter, h eight minutes."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
NI=dict(mood='star',alone=1); WX=(-8.0,0.); two=lambda *a:list(a)
# ================================================================ a
B('a01',('',dend(KA((10.4,-3.6,4.9),(10.0,-2.4,4.7),(8.9,3.4,4.0),None,36),BEDB('asleep'),livefx=[alarm_((8.9,1.7),2.9,-.25,.82),COV],clock=(7,0),**NI)),
 ('Your alarm',dend(KA((5.4,-1.8,8.0),(6.0,-.6,7.6),(7.6,6.9,4.0),None,38),BEDB('asleep',beat=[(.3,dict(f='pain.6 tired.5')),(.7,dict(f='tired'))]),livefx=[COV],clock=(7,0),**NI)),
 ('You open the curtains',dend(KA((1.6,-3.2,7.6),(-.4,-2.4,7.3),(-10.8,.1,7.6),None,27),dict(boyk=P(WX,-H2,'sleepy',look=(-14,0,9),p=A_(aL=(-.55,-1.75,6.3),aR=(.55,-1.75,6.3),kL='fist',kR='fist'),beat=[(.34,dict(aL=(-1.75,-1.1,6.4),aR=(1.75,-1.1,6.4),cp=-.06))])),livefx=[curtain_(ramp(.30,.46))],clock=(7,0),**NI)),
 ("And it's still",dend(KA((-10.2,-1.9,8.3),(-10.1,-1.5,8.2),(-4.6,.1,7.7),None,31),dict(boyk=P((-4.4,.1),-H2+.12,'tired',look=(-14,-1,9.4),beat=[(.3,dict(f='surprise.9 fear.4'))])),clock=(7,1),**NI)),post=.5)
B('a02',('',home(KA((-3.4,-10.4,6.6),(-4.4,-9.0,6.5),(-11.2,2.2,5.6),None,29),dict(sister=P((-13.,4.),0,'worry.7',seat=3.5,look=(-15,14,9)),boy=P((-9.,4.),0,'worry.6 doubt.4',seat=2.4,look=(-12,14,9)),mother=P((-16.9,1.2),H2-.5,'worry.8',look=(-13,14,9))),mood='lamp',clock=(8,0),alone=1)),
 ("Nine o'clock",elm(KA((9.5,-6.4,2.6),(8.4,-6.6,2.8),(-3.4,-22,8.6),None,23),dict(father=P((-1.4,-15.4),PI_-.35,'worry.8 awe.3',look=(-20,-60,34)),mother=P((1.8,-16.2),PI_+.1,'fear.5 worry.5',look=(-10,-60,34)),uncle0=P((-6.4,-20.4),PI_+.3,'worry.8',look=(-20,-60,34),bg=1),aunty1=P((-9.6,-18.6),PI_-.2,'surprise.7 fear.4',look=(-20,-60,34),bg=1),boy=P((5.2,-15.6),PI_-.2,'awe.5 fear.5',look=(-6,-60,34))),mood='night',alone=1)),
 ('Ten.',elm(K('cu',('boy','sister'),az=-24,h=-.9,move='push',lens=36,rel=0,k=2.1,dz=.2),dict(boy=P((-4.4,-4.6),-.35,'fear.6 awe.5',look=(-14,-40,30)),sister=P((-6.9,-5.0),-.2,'worry.8',look=(-14,-40,30))),mood='night',alone=1)),post=.55)
B('a03',('',elm(KA((-22,-13,2.2),(-19,-13,2.4),(6,-20,17),None,19),{k:P(p,PI_*.5+a,f,look=(40,-60,40),bg=1) for k,p,a,f in(('coat1',(2,-15),.4,'worry.8'),('aunty2',(6,-11.6),.1,'fear.6'),('uncle1',(-3,-11.4),.2,'surprise.8'),('kidA',(-1,-16.4),.3,'awe.8'),('stu4',(9,-17),.3,'worry.7'))},mood='night',alone=1)),
 ("It's not an eclipse",obs(K('ms',('sci0','sci1'),az=10,h=.2,move='push',lens=30,rel=0),dict(sci0=P((-2.2,-3.6),.5,'surprise.8 fear.5',look='sci1',p=A_(aL=(-1.4,-1.1,6.6),aR=(1.4,-1.1,6.6),kL='open',kR='open')),sci1=P((2.0,-3.8),-.5,'think.6 worry.6',look='sci0',p=A_(aR=(.42,-1.42,5.9),kR='fist',aL=(-.9,-1.2,4.6)))),alone=1)),
 ('The sun just',sunsp(KA((-30,0,0),(-52,60,4),(-92,298,14),None,34),{},mood='off',alone=1)),post=.45)
B('a04',('',hill(KA((2,-14,13),(1,-6,12),(-6,140,-30),None,25),{},mood='lit',alone=1)),
 ('One. And',hill(KA((1,-6,12),(-1,14,8),(-6,140,-30),None,28),{},mood='dark',livefx=[lampstar_()],alone=1)),
 ('it will be up',lampr(K('cu','boyw',az=12,h=.0,move='push',lens=44,k=1.35,dz=.35),RI('boyw','effort.6 fear.5'),mood='orange',livefx=LV(1.1,0.,hatb(),breath_('boyw')),clock=(6,40),**WD)),post=.6)
# ================================================================ b: yesterday
DY=dict(clock=(7,0),alone=1)
def UNDER(f,y=.45,z=3.3): d=BEDB(f); d['boyk']['p']={**d['boyk']['p'],'aL':(-.95,y,z),'aR':(.95,y,z),'dL':(0,0,-1),'dR':(0,0,-1),'kL':'fist','kR':'fist'}; return d      # both arms under the blanket, so that it can be pulled over his head
B('b01',('',dend(KA((-7.2,-5.8,9.4),(-5.8,-5.0,8.6),(3.4,6.8,3.6),None,25),BEDB('asleep'),livefx=[COV,curtain_(1.)],**DY)),
 ('Yesterday, the sun',dend(KA((5.4,-1.8,8.0),(6.0,-.6,7.6),(7.6,6.9,4.0),None,40),BEDB('pain.6 tired.5',beat=[(.5,dict(f='anger.5 tired.6'))]),livefx=[COV,curtain_(1.)],**DY)),
 ('Five more',dend(K('ms',(4.6,6.9,4.),az=-14,h=2.6,move='push',lens=34),UNDER('tired.8 anger.3'),livefx=[COVUP(.30,.62),curtain_(1.)],**DY)),post=.35)
SW=W((-14,-12.6),(-4,-12.8),'tired.8 anger.3',look=(6,-14,8),p=A_(aR=(1.0,-1.1,8.0),kR='flat',aL=(-1.2,-.3,4.0)))
B('b02',('',elm(KA((4.6,-14.6,5.0),(5.4,-14.4,5.0),(-6,-12.7,6.2),None,34),dict(boy=dict(SW),coat4=None) if 0 else dict(boy=dict(SW)),mood='day',livefx=[sundisc_((-96,-20,62),9.)],alone=1)),
 ('Too bright',elm(K('mcu','boy',az=8,h=-.3,move='push',lens=42),dict(boy=P((-4,-5),.1,'pain.5 anger.4',look=(-2,-30,14),p=A_(aR=(.55,-1.35,8.3),kR='flat',dR=(-1,-.2,.1),aL=(-1.2,-.3,4.0)))),mood='day',alone=1)),
 ('Close the curtain',dend(KA((1.6,-3.2,7.6),(.2,-2.6,7.4),(-10.8,.1,7.4),None,27),dict(boy=P(WX,-H2,'anger.5 tired.4',look=(-14,0,8),p=A_(aL=(-1.75,-1.1,6.4),aR=(1.75,-1.1,6.4),kL='fist',kR='fist'),beat=[(.2,dict(aL=(-.45,-1.75,6.2),aR=(.45,-1.75,6.2)))])),livefx=[curtain_(ramp(.2,.4,1.,0.))],clock=(15,0),alone=1)),
 ('Only your little',elm(KA((13,-9.6,4.6),(11,-9.8,4.8),(-14,-13.4,7.6),None,27),dict(sister=P((2.2,-10.4),-H2,'happy',look=(-60,-20,12),p=A_(aR=(.9,-.9,7.4),kR='open',aL=(-1.0,-.4,3.9)),beat=[(.3,dict(aR=(1.5,-.7,7.2))),(.5,dict(aR=(.8,-.9,7.5))),(.7,dict(aR=(1.5,-.7,7.2)))])),mood='gold',livefx=[sundisc_((-120,-26,19),15.)],alone=1)),
 ('Good night',elm(K('mcu','sister',az=-14,h=.1,move='push',lens=42,k=1.15,dz=.45),dict(sister=P((2.2,-10.4),-H2,'love.9 joy.4',look=(-60,-16,11),p=A_(aR=(1.3,-1.0,7.0),kR='open',aL=(-1.0,-.4,3.9)),beat=[(.4,dict(aR=(.8,-1.1,7.2),f='joy.9'))])),mood='gold',alone=1)),post=.4)
VO=lambda d=0.:KA((-6.4+d,-13.4,5.4),(-5.4+d,-15.6,5.6),(-2.2,-34,7.0),None,29)
B('b03',('',elm(KA((-13,-9,4.0),(-11,-10,4.4),(2,-34,8.4),None,25),dict(ned=P((1.4,-30.6),PI_,'calm',look=(-6,-20,5),p=A_(aL=(-.6,-1.2,5.0),aR=(.6,-1.2,5.0),kL='flat',kR='flat'))),mood='day',alone=1)),
 ('He has a lamp',elm(KA((-5.6,-22,6.4),(-4.8,-24,6.7),(-3.6,-34,7.2),None,34),{},mood='day',alone=1)),
 ('At night',elm(VO(),{},mood='night',alone=1)),
 ('In the morning',elm(VO(.1),{},mood='gold',alone=1)),
 ('At noon',elm(VO(.2),dict(boy=P((2.6,-28.4),PI_+.75,'doubt.8',look=(-3.6,-34,7)),best=P((5.4,-27.8),PI_+.7,'doubt.7 joy.3',look=(-3.6,-34,7))),mood='day',alone=1)),post=.55)
B('b04',('',elm(KA((-9.6,-29.6,5.6),(-9.0,-29.0,5.6),(-1.2,-20.6,5.4),None,27),dict(boy=P((-3.2,-21.4),-.5,'laughing',look=(-8,-31,7),p=A_(aR=(.7,-1.8,6.5),kR='point',aL=(-.4,-1.2,4.6))),best=P((.2,-21.0),-.6,'laughing',look=(-6,-31,7),k=[(.2,.3,dict(cp=.3))]),stu2=P((3.4,-20.4),-.7,'laughing',look=(-4,-31,7)),kidA=P((-5.9,-20.6),-.3,'laughing',look=(-8,-31,7))),mood='day',alone=1)),
 ('Who needs',elm(KA((3.0,-24.4,5.4),(3.2,-25.2,5.6),(4.9,-32.4,6.1),None,40),dict(ned=P((4.2,-30.9),PI_+.1,'sad.7 love.3',look=(-1,-20,6),z=.0,beat=[(.5,dict(cp=.14,hp=.12,f='sad.8 quiet'))])),mood='day',alone=1)),post=.6)
# ================================================================ c: day one to day four
JP=lambda q,h=1.1:[(a,.22,dict(pz=h)) for a in q]
def jump(at,rot,f,ph=0.,**k): return P(at,rot,f,**{**dict(p=A_(aL=(-1.5,-.7,8.0),aR=(1.5,-.7,8.0),kL='open',kR='open'),k=[(.08+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.40+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.72+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6)))]),**k})
B('c01',('',elm(KA((-16,-13,3.0),(-13,-13,3.4),(2,-14,7.6),None,24),{**{k:W((8+i*2.6,-15.4+1.9*(i%3)),(-3+i*2.6,-15.2+1.9*(i%3)),'laughing','run') for i,k in enumerate(('best','stu1','boy','stu4','kidA','stu7'))}},mood='night',alone=1)),
 ('Best day',elm(K('ms',('boy','best'),az=-8,h=-.5,move='push',lens=28,rel=0,k=1.15,dz=1.1),dict(boy=jump((-3.4,-10.4),.15,'joy.9 loud'),best=jump((.6,-10.6),-.15,'joy.9 loud',.1),kidB=jump((3.8,-9.6),-.3,'laughing',.05)),mood='night',alone=1)),post=.3)
B('c02',('',elm(KA((3.6,-12.6,2.2),(2.6,-12.0,2.4),(-4.4,-5.2,6.4),None,26),dict(boy=P((-2.6,-5.0),-.1,'awe.8 joy.3',look=(20,-40,40),hold=[('slice','R','main',(0,0,0),1.2)] if 0 else [],p=A_(aR=(1.2,-1.4,7.6),kR='point')),sister=P((-5.4,-5.4),.1,'awe.9',look=(20,-40,40)),grandpa=P((-8.6,-4.6),.25,'surprise.8',look=(20,-40,40))),mood='night',alone=1)),
 ('The rooster',elm(K(6.6,(-6.0,-3.3,4.6),az=14,h=.3,move='push',lens=40,rel=0),{},mood='night',livefx=[rooster_((-6.1,-1.9),3.42 if 0 else 2.45,-1.2,1.0)],alone=1)),
 ('And the man',townn(K('mws','sunman',az=-12,h=.4,move='push',lens=30),dict(sunman=P((-12.4,-11.2),.1,'proud',on=['shades'],hold=[],p=A_(aL=(-1.2,-1.0,5.0),aR=(1.2,-1.0,5.0),kL='open',kR='open'),beat=[(.34,dict(f='doubt.6 sad.3')),(.6,dict(f='sad.7 tired.6',cp=.22,hp=.25,aL=(-1.1,-.4,3.8),aR=(1.1,-.4,3.8)))])),mood='night',alone=1)),post=.4)
B('c03',('',elm(KA((-9.6,-13.4,2.6),(-8.8,-12.8,2.8),(-2.6,-6.0,7.0),None,30),dict(boy=P((-2.8,-6.2),-.75,'doubt.6 worry.4',look=(-30,-60,46),p=A_(aR=(.55,-1.35,8.3),kR='flat',dR=(-1,-.2,.1),aL=(-1.2,-.3,4.0)),beat=[(.5,dict(hl=.16))])),mood='night',alone=1)),
 ('It never',elm(KA((-9,-12,3.4),(-8.4,-11.6,3.6),(14,-60,42),None,30),{},mood='night',livefx=[DMOON],alone=1)),post=.4)
B('c04',('',elm(K('mcu','boy',az=10,h=.0,move='push',lens=40),dict(boy=P((-4,-5),.1,'think.8',look=(4,-24,16))),mood='night',alone=1)),
 ('Light needs',sunsp(KA((-14,20,24),(6,34,16),(4,264,4),None,24),{},mood='on',livefx=[ray_(.0,.95)],alone=1)),
 ('So when it went',sunsp(KA((-10,30,14),(-24,60,10),(-78,300,12),None,30),{},mood='off',livefx=[ray_(.55,1.5,60)] if 0 else [],alone=1)),
 ('for eight whole',elm(KA((3.4,-23.0,5.2),(2.4,-22.2,5.2),(-1.6,-9.6,5.4),None,25),dict(boy=P((-1.4,-9.4),H2-.3,'laughing',look='best',talk='lively',yak=(0,1)),best=P((1.9,-9.2),-H2+.3,'laughing',look='boy'),sister=W((-13,-14),(-5,-13.6),'laughing','run'),mother=P((-6.4,-6.0),.2,'happy',look=(-10,-14,4)),ned=P((4.2,-30.9),PI_,'calm',look=(0,-10,6))),mood='day',livefx=[sundisc_((-110,10,70),9.)],alone=1)),
 ('nobody knew',elm(K('cu','boy',az=6,h=.0,move='push',lens=46),dict(boy=P((-1.4,-9.4),0,'content',look=(-1,-20,9),beat=[(.55,dict(f='doubt.4 joy.3'))])),mood='day',alone=1)),post=.5)
SNF=lambda c=(-3,-12),**k:FLK(c,320,**k)
B('c05',('',elm(K('mcu','boy',az=-10,h=.2,move='push',lens=42),dict(boy=P((-4,-5),0,'neutral',look=(-3,-20,8),beat=[(.4,dict(f='surprise.8',hp=-.12))])),mood='snow',livefx=[SNF((-4,-8)),breath_('boy')],alone=1)),
 ('In July',elm(KA((4.6,-16.4,4.0),(4.0,-15.6,4.2),(-2.4,-8.2,5.2),None,27),dict(sunman=P((-4.4,-9.0),.4,'cold.9',on=['shades'],k=[(.1,.8,dict(ct=.06))],p=A_(aL=(.55,-1.25,5.5),aR=(-.55,-1.1,5.2),kL='flat',kR='flat',cp=.16)),kidA=P((-.8,-9.8),.2,'joy.9 loud',look=(2,-16,12),p=A_(aL=(-1.3,-1.0,6.4),aR=(1.3,-1.0,6.4),kL='open',kR='open')),kidB=P((-8.4,-9.4),.5,'awe.8',look=(-4,-16,12))),mood='snow',livefx=[SNF()],alone=1)),post=.5)
BF=[(-1.0+.0*i,0,0,1) for i in range(0)]
FLW=[(6.2+.62*(i%7)+.2*(i%2),9.4-.8*(i//7),.35,1.15+.12*(i%3)) for i in range(14)] if 0 else [(-9.4+.95*i+.15*(i%3),-4.0-.55*(i%2),.36,1.25+.15*(i%3)) for i in range(6)]
B('c06',('',elm(KA((-7.6,-9.4,2.0),(-7.2,-8.6,1.9),(-7.0,-4.2,1.5),None,38),{},mood='snow',livefx=[bflowers_(FLW),SNF((-7,-6),n=200) if 0 else FLK((-7,-6),160)],alone=1)),
 ('The lake',pond(KA((-2,-15,4.2),(-1,-13,4.0),(3.2,2.6,3.6),None,26),dict(boyw=P((2.4,-.6),.1,'doubt.6',look=(2,-3,0),k=[(.15,.18,dict(uR=-.9)),(.42,.18,dict(uR=-.9))],beat=[(.72,dict(f='pain.7 surprise.4',ct=.12))]),sisw=P((-1.4,.4),.35,'worry.6',look='boyw')),livefx=[hats(),breath_('boyw','sisw')],alone=1)),
 ('A flashlight',townn(K('ms',('shop','coat0'),az=6,h=.2,move='push',lens=30,rel=0,k=1.1),dict(shop=P((-21.6,11.0),.55,'sly.9',look='coat0',hold=[('lantern','R','main',(0,0,0),1.)],p=A_(aR=(1.1,-1.3,6.4),aL=(-1.1,-.6,4.0))),coat0=P((-16.4,10.0),-.7,'surprise.8 worry.4',look='shop',p=A_(aL=(-1.2,-1.2,5.6),aR=(1.2,-1.2,5.6),kL='open',kR='open')),coat3=P((-14.2,10.9),-.8,'worry.7',look='shop')),mood='night',livefx=[breath_('coat0','shop')],alone=1)),
 ('And a bicycle',elm(KA((14,-8.4,5.2),(12.6,-8.6,5.2),(-3.0,-13.4,3.9),None,31),dict(coat6=P((-1.6,-9.3),H2-.2,'pride.9 joy.4',look=(9,-11,7),p=A_(aL=(-.9,-1.0,4.9),aR=(.9,-1.0,4.9),kL='fist',kR='fist',cp=-.1)),coat4=P((-5.8,-19.4),H2+.5,'jealous' if 0 else 'sad.6 anger.3',look=(-2,-13,3))),mood='snow',livefx=[PARK('cycle',1.2,-12.3,1.35,.05,1.08),PARK('car2',-7.6,-15.9,.04,-.1),put('snh_',(-7.6,-15.9),3.0),breath_('coat6','coat4'),SNF((-2,-12))],alone=1)),post=.4)
PW=lambda m,t=0:elm(KA((-26,-2,18.5),(-24.6,-3.2,17.6),(6,-27,4.),None,23),{},mood=m,livefx=[FLK((-14,-12),200)],alone=1)
B('c07',('',elm(KA((-12.4,-9.0,3.4),(-12.8,-9.2,4.0),(-17.8,-7.6,12.2),None,30),{},mood='snow',livefx=[FLK((-15,-9),160)],alone=1)),
 ('And one by one',PW('snow')),('Click.',PW('out1')),(.822,PW('out2')),(.925,PW('dark')),post=.25)
B('c08',('',elm(KA((16,-9,9.),(13,-10,8.2),(-4,-32,6.),None,25),{},mood='dark',livefx=[FLK((6,-18),220)],alone=1)),
 ('Except',elm(KA((-5.4,-13,6.0),(-4.8,-18,6.4),(-3.6,-34,7.),None,34),{},mood='dark',livefx=[FLK((-4,-26),160)],alone=1)),post=.7)
# ================================================================ d: the old man
B('d01',('',elm(KA((-10.6,3.4,7.8),(-9.8,2.4,7.6),(-2.4,-33,6.2),None,27),dict(boyw=P((-4.6,-4.4),PI_,'doubt.8',look=(-3.6,-34,7)),sisw=P((-7.4,-4.6),PI_-.1,'worry.6',look=(-3.6,-34,7))),mood='dark',livefx=[FLK(),hats()],alone=1)),
 ("There's no power",elm(K('cu','boyw',az=14,h=.0,move='push',lens=46),dict(boyw=P((-4.6,-10.),0,'doubt.8 think.4',look=(-3,-34,7))),mood='dark',livefx=[FLK((-4,-14)),breath_('boyw')],alone=1)),post=.4)
B('d02',('',elm(KA((12,-22,4.4),(12,-23,4.4),(2.4,-22.6,5.0),None,27),dict(boyw=W((-2.6,-13.4),(5.2,-26.6),'worry.5 brave.4','walk',look=(6,-34,6))),mood='dark',livefx=[FLK((4,-20)),breath_('boyw')],alone=1)),
 ('You push',lampr(KA((-2.0,-6.4,5.8),(-.8,-5.6,5.9),(9.8,2.6,5.6),None,31),dict(boyw=W((13.4,2.6),(9.0,2.4),'worry.5 think.4','walk',look=(1,1,5),stop=1)),mood='white',livefx=LV(),clock=(20,10),**WD)),
 ('And you hear',lampr(K('cu','boyw',az=-16,h=.0,move='push',lens=46),dict(boyw=P((8.6,2.2),-H2+.3,'doubt.5 surprise.4',look=(3,-3,4),beat=[(.5,dict(hl=.14))])),mood='white',livefx=LV(),clock=(20,10),**WD)),
 ('Whirr',lampr(SIDE_(),RI(),mood='white',livefx=LV(),clock=(20,10),**WD)),post=.35)
B('d03',('',lampr(KA((-6.6,-8.6,6.4),(-5.4,-7.6,6.2),(1.2,1.6,5.3),None,24),RI('ned','brave.6 effort.4',look=(-6,-9,5)),mood='white',livefx=LV(),clock=(20,10),**WD)),
 ('It has no wheels',lampr(SIDE_(1.2,21,2.8),RI(),mood='white',livefx=LV(),clock=(20,10),**WD)),
 ('Just a wire',lampr(KA((3.4,-6.4,3.4),(-1.0,-5.4,6.0),(-.6,1.,1.4),(-4.0,7.2,6.6),30),RI(),mood='white',livefx=LV(),clock=(20,10),**WD)),
 ("He's eighty",lampr(K('cu','ned',az=-14,h=.0,move='push',lens=46),RI('ned','effort.7 tired.4'),mood='white',livefx=LV(),clock=(20,10),**WD)),
 ("And he's",lampr(KA((-4.4,-8.2,3.0),(-3.8,-7.8,3.2),(1.,1.2,6.0),None,26),RI('ned','brave.7 effort.4'),mood='white',livefx=LV(),clock=(20,10),**WD)),post=.45)
QB=(-3.9,-2.2)
B('d04',('',lampr(KA((-1.0,-10.2,6.6),(-1.0,-9.6,6.5),(-1.0,.2,5.5),None,27),dict(**RI('ned','effort.5',look='boyw'),boyw=P(QB,2.0,'doubt.6 worry.5',look='ned',talk='shy',yak=(0,.7))),mood='white',livefx=LV(),clock=(20,12),**WD)),
 ('It must',lampr(K('cu','ned',az=-20,h=.0,move='push',lens=48),RI('ned','brave.8 sad.4',look=(-3.4,-4.6,7.6)),mood='white',livefx=LV(),clock=(20,12),**WD)),
 ("That's all",lampr(K('mcu','boyw',az=6,h=.1,move='push',lens=40,rel=0),dict(boyw=P(QB,.15,'think.6 doubt.5',look=(1.4,-6,7))),mood='white',livefx=LV(),clock=(20,12),**WD)),post=.45)
B('d05',('',lampr(KA((-2.6,-.4,8.0),(-1.2,1.6,8.1),(1.35,8.8,8.2),None,34),{},mood='white',livefx=LV(),clock=(20,14),**WD)),
 ("But it's",lampr(KA((-1.6,.6,8.2),(-.4,2.4,8.2),(1.35,8.8,8.2),None,44),{},mood='white',livefx=LV(),clock=(20,14),**WD)),post=.7)
# ================================================================ e: the gym
GM=dict(mood='stove',alone=1); FA=dict(mumw=P((-7.4,-3.2),2.4,'worry.6 love.4',look=(0,1,4)),dadw=P((-10.6,-2.4),2.2,'worry.7 brave.3',look=(0,1,4)),sisw=P((-4.6,-4.0),2.7,'cold.8',look=(0,1,4)),boyw=P((-1.8,-4.8),PI_,'cold.6 worry.4',look=(0,1,4)))
B('e01',('',gymn(KA((20,-19,13.5),(16,-17,11.5),(-2,3,4.2),None,22),J_({**FA},folk(1)),livefx=[hats(),steam_((0,2.5,5.5),.7,.12)],**GM)),
 ('Ten degrees',gymn(K('mcu',('sisw','boyw'),az=0,h=.0,move='push',lens=34,rel=0,k=1.45,dz=.75),dict(sisw=P((-3.4,-7.4),.25,'cold.9',look=(-2,-14,6),p=A_(aL=(-.45,-1.1,4.9),aR=(.45,-1.1,4.9),kL='fist',kR='fist')),boyw=P((-.4,-7.4),-.2,'cold.8',look=(-2,-14,7),k=[(.1,.85,dict(ct=.05))])),livefx=[hats(),breath_('sisw','boyw')],**GM)),
 ('Everybody',gymn(KA((-22,-9,6.6),(-16,-10,6.8),(4,5,4.6),None,25),folk(4),livefx=[],**GM)),
 ('One stove',gymn(KA((-1.2,-7.2,3.6),(-.8,-6.0,3.5),(0,2.5,3.2),None,34),{},livefx=[],**GM)),
 ('Two hundred',gymn(KA((-15,12.6,10.6),(-13,13.6,11.2),(2,-5,2.8),None,20),J_({**{k:P((-15+i*4.6,-8.6-1.4*(i%2)),PI_,f,look=(0,2,4),bg=1) for i,(k,f) in enumerate((('uncle0','cold.8'),('aunty0','worry.8'),('chai','tired.8'),('teach','worry.6'),('uncle2','sad.6 tired.5'),('nerd','cold.8'),('aunty2','sad.7')))}},folk(6,14)),livefx=[],**GM)),
 ('And the truck',gymn(KA((6.8,-3.2,3.2),(6.4,-2.6,3.0),(3.4,1.4,1.2),None,33),dict(grump=P((5.4,3.2),-.9,'worry.8',look=(3.4,1,0),p=dict(cp=.3))),livefx=[],**GM)),post=.45)
B('e02',('',hill(KA((-5,-24,9.6),(-6,-23,9.2),(8,4,3.2),None,26),{},mood='dark',livefx=[lorry_(8.6,1.,-2.0 if 0 else 1.75,.45,.5),FLK((4,-8),420,wind=5.)],fog=dict(c='#3A4E8A',d=.012,z0=10.,h=22.),alone=1)),
 ('Lost.',hill(KA((-13,-17,5.4),(-12,-16,5.2),(-2.4,-9,4.8),None,26),dict(pilota=W((-2.4,-9.8),(-5.4,-11.8),'cold.7 worry.5','walk',look=(-12,-16,6))),mood='dark',livefx=[chute_('pilota'),breath_('pilota'),FLK((-6,-12),360,wind=5.)],alone=1)),
 ('Like everybody',hill(KA((18,-22,5.6),(17,-21,5.6),(7.4,-7,5.0),None,28),{},mood='dark',livefx=[sbus_(3.,-6.,-.5,.35),FLK((10,-12),360,wind=5.)],alone=1)),post=.35)
CRW=lambda **k:dict(folk(9,12,area=(-22,22,2,15)),**k)
B('e03',('',gymn(KA((-3,-15.6,6.2),(-2,-15.0,6.2),(0,-4,5.6),None,27),J_(dict(coat2=P((-5.2,-5.4),H2-.95,'think.6 worry.5',look='coat5',talk='lively',yak=(0,1)),coat5=P((-2.0,-5.2),-H2+.4,'doubt.7',look='coat2'),coat8=P((2.0,-5.0),H2-.95,'worry.8',look='coat7'),coat7=P((5.2,-5.4),-H2+.5,'surprise.5 worry.5',look='coat8',talk='lively',yak=(0,1))),folk(3,14,kids=4,area=(-22,22,3,15))),livefx=[breath_('coat2','coat7')],**GM)),
 ('The bicycle',gymn(K('mcu','grump',az=8,h=.0,move='push',lens=40),J_({**dict(grump=P((1.2,-6.4),0,'surprise.6 hope.6',look=(0,-16,8),p=A_(aR=(1.35,-1.1,8.4),kR='point',aL=(-1.2,-.4,4.2))))},folk(7,12,area=(-22,22,2,15))),livefx=[breath_('grump')],**GM)),
 ('One warm hour',gymn(KA((-4.6,-15.6,5.4),(-3.8,-15.2,5.4),(.2,-4.6,5.1),None,27),J_({**{k:P((-5.6+i*2.7,-4.4-.8*(i%2)),.1*(2-i),'hope.9',look=(-6,-14,7)) for i,k in enumerate(('wee1','coat3','wee4','coat9','wee7'))}},folk(8,14,kids=0,area=(-22,22,3,15))),livefx=[breath_('wee1','coat9')],**GM)),post=.3)
B('e04',('',gymn(KA((1.6,-17.4,6.4),(1.2,-16.8,6.4),(-.6,-6.4,5.8),None,30),J_({**dict(grump=P((1.4,-6.2),-.35,'anger.9 loud',look='boyw',p=A_(aR=(1.7,-1.1,7.4),kR='open',aL=(-1.5,-.8,5.4),kL='open'),k=[(.2,.2,dict(cp=.14)),(.6,.2,dict(cp=.16))]),boyw=P((-3.6,-9.0),2.2,'worry.6',look='grump'))},folk(2,12,kids=4,area=(-22,22,1,15))),livefx=[breath_('grump')],**GM)),
 ('For nobody',gymn(K('cu','grump',az=6,h=.0,move='push',lens=48,amt=.4),dict(grump=P((1.4,-6.2),0,'anger.9 loud',look=(1,-14,7))),livefx=[],**GM)),post=.4)
B('e05',('',gymn(KA((8.4,7.6,9.0),(7.2,6.4,8.4),(-.6,-8.4,4.6),None,24),{**dict(boyw=P((0,-9.6),PI_,'worry.8',look=(0,0,6))),**{k:P((-8.4+i*3.4,-1.6-.9*(i%2)),.0+.1*(2-i),'neutral',look='boyw') for i,k in enumerate(('coat0','coat3','grump','coat7','coat10','coat5'))}} if 0 else {**dict(boyw=P((0,-9.6),PI_,'worry.8',look=(0,0,6))),**{k:P((x,y),r_,'neutral',look='boyw') for k,x,y,r_ in(('coat0',-8.6,-4.2,.6),('coat3',-5.2,-3.2,.35),('coat7',5.4,-3.2,-.35),('grump',8.8,-4.2,-.6))}},livefx=[],**GM)),
 ('Get the bike',gymn(K('cu','boyw',az=0,h=.1,move='push',lens=46,rel=0),dict(boyw=P((0,-9.6),0,'worry.7 sad.3',look=(0,-18,8),beat=[(.45,dict(f='gulp')),(.75,dict(f='sad.6 brave.4'))])),livefx=[breath_('boyw')],**GM)),post=.5)
OR=dict(mood='orange',clock=(21,30),alone=1); NEDF=lambda f='pain.4 tired.7',**k:{'ned':P((2.2,-4.6),H2,f,lie=1,z=-.32,front=.55,noblob=1,p=A_(aL=(-1.2,-.5,4.2),aR=(1.0,-.8,4.4),kL='relax',kR='relax',ht=.3),**k)}      # his head at (-6.3,-4.6)
KN=dict(pz=-1.55,cp=.34,fL=(-.45,-.55,0),fR=(.45,1.15,.25))
B('e06',('',lampr(KA((-8.6,-8.8,7.4),(-7.6,-8.0,7.0),(3.4,1.6,4.0),None,24),dict(boyw=W((13.0,2.6),(8.2,2.2),'worry.6','walk',look=(0,0,3),stop=1)),livefx=LV(0.,0.,breath_('boyw')),**OR)),
 ('there',lampr(K('cu','boyw',az=-14,h=.0,move='push',lens=46),dict(boyw=P((8.2,2.2),-H2+.3,'doubt.5 worry.5',look=(1,0,4),beat=[(.55,dict(f='fear.9 surprise.6',look=(-4,-4,0)))])),livefx=LV(0.),**OR)) if 0 else (.205,lampr(K('cu','boyw',az=-14,h=.0,move='push',lens=46),dict(boyw=P((8.2,2.2),-H2+.3,'worry.6',look=(1,0,4),beat=[(.35,dict(f='fear.9 surprise.6',look=(-3,-3,1)))])),livefx=LV(0.),**OR)),
 ('The old man is',lampr(KA((-1.8,-10.2,10.2),(-2.0,-9.8,9.4),(-2.4,-4.4,1.0),None,24),NEDF(),livefx=LV(0.),**OR)),
 ('His hands',lampr(KA((-3.6,-10.4,5.6),(-3.6,-10.1,5.4),(-3.4,-3.4,3.5),None,24),dict(**NEDF(),boyw=P((-2.6,-2.3),-.25,'sad.6 fear.6',look=(-5.6,-5,1),p=A_(**KN,aL=(-.6,-1.6,3.4),aR=(.6,-1.6,3.4),kL='flat',kR='flat'))),livefx=LV(0.,0.,breath_('boyw')),**OR)),
 ('And the lamp',lampr(KA((-1.6,-.4,6.9),(-2.2,1.0,6.8),(-4.2,7.4,6.3),None,34),{},livefx=LV(0.),**OR)),post=.55)
B('e07',('',lampr(KA((-5.0,-4.9,10.6),(-5.1,-4.8,9.8),(-5.5,-4.6,1.2),None,33,roll=90),NEDF('sad.7 hope.5',look=(-7,-10,5)),livefx=LV(0.,0.),**OR)),
 ('And he looks',lampr(KA((-4.4,-3.6,4.6),(-3.6,-2.4,5.2),(1.35,8.8,8.2),None,32),{},livefx=LV(0.),**OR)),post=.55)
B('e08',('',gymn(KA((-8.6,-9.8,4.6),(-7.4,-9.4,4.6),(0,1.0,4.2),None,28),J_({**{k:P(p,r_,f,look=(0,2,3.6)) for k,p,r_,f in(('wee1',(-4.2,-2.6),2.6,'cold.9'),('mumw',(-7.0,-.6),2.1,'worry.7 love.3'),('sisw',(-1.4,-3.4),PI_-.1,'cold.8'),('wee4',(4.6,-1.4),-2.4,'cold.8'),('coat5',(7.2,.6),-2.0,'worry.7'))}},folk(11,12,kids=3,area=(-22,22,5,15))),livefx=[hats(),breath_('wee1','sisw')],**GM)),
 ('Or one little',lampr(KA((-6.4,-1.0,7.4),(-6.0,.6,7.2),(-4.2,7.4,6.4),None,36),{},livefx=LV(0.),**OR)),
 ('for somebody',elm(KA((5,-15,7),(3.6,-17,7),(-3.6,-34,6.8),None,30),{},mood='dim',livefx=[FLK((0,-24),260)],alone=1)),
 ('What would',lampr(K('xcu','boyw',az=0,h=.0,move='push',lens=60,rel=0),dict(boyw=P((2.0,-3.6),0,'sad.4 brave.4 quiet',look=(2.0,-12,8.3))),livefx=LV(0.),**OR)),post=1.7)
# ================================================================ f: the night
FN=lambda m='white',h=0,mi=0:dict(mood=m,clock=(h,mi),alone=1)
def RB_(f='effort.7 brave.4',rps=1.1,**k): return RI('boyw',f,rps,**k)
ARM=(-8.1,-1.3); NA=lambda f='tired.7 sad.3',**k:{'ned':P(ARM,H2-.3,f,seat=2.5,**{**dict(look=(0,-2,6),p=A_(aL=(-.6,-1.3,4.6),aR=(.6,-1.3,4.6),kL='relax',kR='relax',hp=.1)),**k})}; BLK=put('quiltn',(-6.85,-1.7),3.2,(0,0,-17),1.)
B('f01',('',lampr(KA((-5.4,-6.6,4.6),(-5.0,-6.2,4.6),(1.2,1.2,5.7),None,25),RB_('brave.9 anger.3',lambda q:1.6*q*q),livefx=LV(lambda q:1.6*q*q),**FN('orange',21,40))),post=.2)
B('f02',('',lampr(SIDE_(),RB_(),livefx=LV(),**FN('orange',21,41))),
 ('The lamp turns yellow',lampr(KA((-1.6,-.4,6.9),(-2.2,1.0,6.8),(-4.2,7.4,6.3),None,34),{},livefx=LV(),**FN('yellow',21,44))),
 (.255,lampr(K('mcu','boyw',az=-14,h=.0,move='push',lens=40),RB_('effort.9'),livefx=LV(),**FN('yellow',21,46))),
 ('The lamp turns white',lampr(KA((-8.0,-7.6,6.0),(-7.4,-7.0,6.0),(-.6,3.0,5.6),None,26),RB_('effort.5 joy.4',look=(-5,3,7)),livefx=LV(),**FN('white',21,50))),
 ('Your sister puts',lampr(KA((-1.0,-8.6,5.6),(-1.6,-8.2,5.5),(-6.8,-.6,4.4),None,28),dict(**NA('tired.5 love.5',look='sisw'),sisw=P((-5.6,1.0),-.75,'love.7 worry.3',look='ned',p=A_(aL=(-.55,-1.5,5.0),aR=(.55,-1.5,5.0),kL='flat',kR='flat'))),livefx=LV(1.1,0.,hats(),BLK),**FN('white',21,55))),
 ('And then she',lampr(KA((-3.6,-6.0,7.4),(-3.2,-5.6,7.4),(1.2,1.0,8.0),None,36),dict(**RB_('surprise.4 love.5',look=(-3,-6,8)),sisw=P((-1.7,1.6),1.9 if 0 else H2,'love.8 joy.4',z=2.6,look='boyw',p=A_(aL=(-.7,-1.5,6.2),aR=(.7,-1.5,6.2),kL='open',kR='open'),beat=[(.55,dict(aL=(-1.0,-.9,4.6),aR=(1.0,-.9,4.6),f='joy.8'))])),livefx=LV(1.1,0.,hatb(fall=(.12,.42)),put('stoolb',(-1.7,1.6),0.)),**FN('white',21,58))),post=.5)
CK=lambda h,l=40:lampr(KA((-7.4,.6,10.4),(-8.0,2.2,10.6),(-9.0,8.9,10.8),None,l),{},livefx=LV(),**FN('white',h,0))
B('f03',('',CK(0)),('One o',lampr(K('ms','boyw',az=-22,h=.3,move='push',lens=32),RB_('tired.7 effort.4'),livefx=LV(1.,0.,hatb(),breath_('boyw')),**FN('white',1,0))),('Three',CK(3,50)),
 ("You can't",lampr(SIDE_(1.,29,2.4,-.3),RB_(rps=.8),livefx=LV(.8,0.),**FN('white',3,5))),
 ("Nobody's coming. Of",lampr(KA((-3.4,.4,8.0),(-4.6,2.6,8.4),(-4.4,9.4,8.0),None,34),{},livefx=LV(.8),**FN('white',3,10))),
 ('Of course',lampr(K('cu','boyw',az=-10,h=.0,move='push',lens=46),RB_('sad.7 tired.7',.7,look=(-2,-8,4)),livefx=LV(.7,0.,hatb(),breath_('boyw')),**FN('white',3,12))),post=.9)
B('f04',('',lampr(K('cu','boyw',az=-6,h=.0,move='still',lens=46),RB_('sad.6 tired.7',.5,look=(-2,-8,4),beat=[(.3,dict(f='surprise.9',look=(9,-2,7))),(.6,dict(f='surprise.7 hope.6'))]),livefx=LV(.5,0.,hatb()),**FN('white',3,15))),post=.5)
KT={k:P((9.2-.3*(i%2)+2.3*(i//3),.9+1.5*(i%3)),-H2,'cold.4 hope.7' ,look=(-4,7,7)) for i,k in enumerate(('wee0','wee1','wee2'))}
B('f05',('',lampr(KA((-3.6,-7.4,5.4),(-2.8,-6.8,5.4),(9.4,2.6,5.4),None,30),dict(busman=P((9.6,3.0),-H2-.1,'hope.7 cold.4',look=(1,1,7),p=A_(aL=(-1.1,-.6,4.4),aR=(1.35,-.9,5.4),kR='open')),wee0=P((6.8,1.0),-H2-.2,'cold.8',look=(-4,7,7)),wee1=P((7.4,5.0),-H2+.4,'cold.7',look=(-4,7,7))),livefx=LV(1.1,0.,breath_('busman','wee0','wee1')),**FN('white',3,20))),
 ('We were lost',lampr(K('mcu','busman',az=-12,h=.0,move='push',lens=40),dict(busman=P((9.0,2.6),-H2,'sad.5 worry.5',look=(1,0,7),talk='warm',yak=(0,.8))),livefx=LV(1.1,0.,breath_('busman')),**FN('white',3,20))),
 ('And then we',elm(KA((-9.4,-31.2,5.2),(-8.8,-30.4,5.0),(1.0,-22.6,4.4),None,26),{k:P((-6.6+1.62*(i%8)+.7*(i//8),-23.6+2.7*(i//8)),-.25,('awe.9','hope.9','joy.7 awe.4')[i%3],look=(-3.6,-33.6,7.0)) for i,k in enumerate(('wee3','wee4','wee5','wee6','wee7','wee8','wee9','busman')) if 1} if 0 else {k:P((-6.2+2.35*i,-23.4+1.2*(i%2)),-.05*i,('awe.9','hope.9','joy.7 awe.4')[i%3],look=(-3.6,-33.6,7.0)) for i,k in enumerate(('wee3','wee4','wee5','wee6','wee7','wee8'))}|{'busman':P((-2.6,-19.4),-.1,'relief.8',look=(-3.6,-33.6,7)),'wee9':P((2.2,-19.6),-.2,'awe.8',look=(-3.6,-33.6,7))},mood='dark',livefx=[sbus_(-4.,-14.2,0.,.0),FLK((-1,-26),160),breath_('wee3','wee5','wee7','busman')],alone=1)),post=.4)
DOOR=lambda sd=1:KA((-2.2 if sd>0 else 15.4,-23.4,4.8),(-1.6 if sd>0 else 14.6,-24.0,4.9),(6.6,-29.6,5.2),None,31)
B('f06',('',lampr(K('ms','nurse',az=-14,h=.1,move='push',lens=32),dict(nurse=P((9.0,2.6),-H2,'relief.8 cold.4',look=(1,0,7),beat=[(.4,dict(f='joy.7 relief.5',aR=(1.2,-1.0,7.0),kR='open'))])),livefx=LV(1.1,0.,breath_('nurse')),**FN('white',4,0))),
 ('Four fishermen',elm(KA((-3.6,-31.4,5.6),(-3.2,-31.0,5.6),(6.8,-25.8,5.9),None,25),{k:P(p,yaw(p,(-4.,-32.)),f,look=(-3.6,-33.6,7.)) for k,p,f in(('fisha',(9.1,-28.5),'joy.6 hope.5'),('fishb',(8.0,-26.2),'hope.8 cold.4'),('fishc',(6.9,-23.8),'joy.7'),('fishd',(5.7,-21.5),'hope.7 cold.4'))},mood='dark',livefx=[put('dogsit',(5.5,-26.1),0.,(0,0,-150),1.05),breath_('fisha','fishb','fishc'),FLK((4,-26),160)],alone=1)),
 ('A pilot',elm(DOOR(-1) if 0 else KA((-4.6,-26.4,5.2),(-4.0,-26.4,5.3),(5.2,-28.0,6.0),None,26),dict(pilota=P((5.4,-28.4),-.9,'relief.6 joy.4',look=(-4,-29,6),p=A_(aR=(1.35,-.8,7.9),kR='open',aL=(-1.2,-.4,4.2)))),mood='dark',livefx=[chute_('pilota'),breath_('pilota'),FLK((3,-26),160)],alone=1)),
 ('Still wearing',elm(KA((14.6,-22.0,5.6),(14.0,-22.4,5.6),(5.0,-26.4,5.0),None,27),dict(pilota=P((5.4,-28.4),.9,'surprise.6 shy.5' if 0 else 'surprise.5 joy.5',look=(8,-22,3),beat=[(.4,dict(f='laughing'))])),mood='dark',livefx=[chute_('pilota'),breath_('pilota'),FLK((5,-26),160)],alone=1)),post=.35)
CH=lambda f='joy.9 loud':dict(P((0,0),0,f,p=A_(aL=(-1.3,-.8,7.9),aR=(1.3,-.8,7.9),kL='open',kR='open'),k=[(.1,.2,dict(pz=.35)),(.45,.2,dict(pz=.35)),(.75,.2,dict(pz=.35))]))
def cheer(L,to,f='joy.9 loud'): return {k:{**CH(f),'at':p,'rot':yaw(p,to),'look':(*to,6.)} for k,p in L}
B('f07',('',hill(KA((-8,-34,6.0),(-7,-34.6,6.0),(7.4,-6,4.4),None,28),{},mood='dark',livefx=[lorry_(lambda q,t:(roadxy(2-24*q)[0],2-24*q,roadxy(2-24*q)[1],-H2-.1),beam=1.),FLK((2,-16),260)],alone=1)),
 ('The truck',elm(KA((22,-13.6,3.6),(20,-13.4,3.8),(4,-17,4.6),None,25),cheer((('fisha',(-4.6,-25.0)),('coat3',(3.2,-26.4)),('nurse',(-.8,-26.2)),('wee4',(6.6,-24.6))),(4,-16)),mood='dark',livefx=[lorry_(lambda q,t:(-14+17*ramp(0,.7)(q),-15.6,.0,.0)),FLK((4,-18),220)],alone=1)),
 ('The firewood',elm(KA((-14.5,-18.6,5.0),(-13.6,-18.8,5.2),(3,-21.6,5.6),None,25),cheer((('grump',(-1.6,-21.4)),('coat1',(-3.6,-25.4)),('wee1',(-4.8,-19.5)),('busman',(1.8,-24.6)),('wee6',(-5.8,-24.0)),('coat6',(2.4,-20.6)),('wee3',(-1.6,-24.2))),(-14,-19)),mood='dark',livefx=[lorry_(12.6,-15.6,PI_),FLK((0,-18),220)],alone=1)),post=.4)
B('f08',('',hill(KA((-3,-30,8),(-2,-26,11),(-6,140,-28),None,24),dict(boyw=None) if 0 else {},mood='dark',livefx=[lampstar_(s=1.15),FLK((0,-6),160)],alone=1)),
 ('you can see one',hill(KA((-3,-4,11),(-5,26,-1),(-6,146,-30),None,34),{},mood='dark',livefx=[lampstar_(s=1.15)],alone=1)),post=.6)
# ================================================================ g: the last knock
G5=lambda **k:dict(mood='white',alone=1,**{**dict(clock=(6,35)),**k})
B('g01',('',lampr(KA((-7.8,-8.8,6.2),(-7.0,-8.2,6.2),(1.0,1.6,5.2),None,27),dict(**RB_('tired.8 effort.4',.7),**{'sisw':P((-4.6,.2),1.2,'tired.7',look='boyw')}),livefx=LV(.7,0.,hatb(),breath_('boyw')),**G5())),
 ('A very quiet',lampr(K('mcu','sisw',az=0,h=.1,move='push',lens=40,rel=0),dict(sisw=P((-1.6,-4.6),.5,'tired.6',look=(-3,-12,5),beat=[(.4,dict(f='surprise.7',look=(9,-6,6)))])),livefx=LV(.7),**G5())),post=.5)
AD=lambda f='sad.6 hope.5',at=(8.8,2.6),r=-H2,**k:{'ada':P(at,r,f,**{**dict(hold=[('valise','R','main',(0,0,90),1.)]),**k})}
B('g02',('',lampr(KA((-1.8,-6.4,5.6),(-1.0,-5.8,5.6),(8.8,2.6,5.4),None,33),AD('sad.3 hope.6',look=(-1,-5,7.6)),livefx=LV(.6,0.,breath_('ada')),**G5())),
 ("She doesn't",lampr(K('cu','ada',az=-18,h=.0,move='push',lens=46),AD('awe.5 sad.5',look=(-4,3,7.6),beat=[(.5,dict(f='awe.6 love.5'))]),livefx=LV(.6),**G5())),
 ('She looks at the',lampr(KA((11.0,-3.0,8.6),(10.8,-2.4,8.5),(-2.0,6.4,6.8),None,28),dict(**AD('awe.6 sad.4',look=(-4,7,7)),**RB_('tired.6 surprise.4',.6,look='ada')),livefx=LV(.6,0.,hatb()),**G5())),post=.55)
B('g03',('',lampr(KA((-5.6,-4.4,7.6),(-4.8,-3.6,7.8),(1.35,8.4,7.4),None,31),dict(sisw=P((1.2,6.2),PI_,'think.6',z=2.6,look=(1.35,8.8,8.2),p=A_(aL=(-1.0,-1.7,6.6),aR=(1.0,-1.7,6.6),kL='flat',kR='flat'))),livefx=[bike_(BIKE,BROT,STILL),photo_(ramp(.35,.75)),WIRE,put('stoolb',(1.2,6.2),0.)],**G5())),
 ("It's her",lampr(KA((.2,2.6,8.1),(.6,4.2,8.2),(1.35,8.8,8.25),None,42),{},livefx=[photo_(1.),WIRE],**G5())),
 ('With the same',lampr(K('xcu','ada',az=-6,h=.0,move='push',lens=52,amt=.35),AD('sad.6 love.5 tears',look=(1,7,8),hold=[]),livefx=LV(0.,1.),**G5())),post=.55)
MM=dict(grade='memory',alone=1)
B('g04',('',lampr(KA((-7.6,-8.6,5.8),(-7.0,-8.0,5.8),(1.4,-.8,5.6),None,29),dict(ned=P((-1.6,-1.4),H2-.2,'anger.8 loud',look='adag'),adag=P((3.8,-1.0),-H2+.2,'anger.6 sad.5 loud',look='ned')),mood='dawn',clock=(19,0),**MM)),
 ('Go, he said',lampr(K('mcu','ned',az=0,h=.0,move='push',lens=40,rel=0),dict(ned=P((-1.6,-1.4),.35,'anger.9 loud',look=(3,-9,7),p=A_(aR=(1.8,-1.2,7.0),kR='point',dR=(1,-.2,.1),aL=(-1.2,-.4,4.2)))),mood='dawn',clock=(19,1),**MM)),
 ('She went',elm(KA((-15,-25.6,4.6),(-14,-25.2,4.6),(1,-26,5.0),None,29),dict(adag=W((4.6,-27.2),(-3.2,-25.4),'sad.8 tears','walk',look=(-12,-24,5),hold=[('valise','R','main',(0,0,90),1.)])),mood='night',**MM)),
 ('And that same',elm(KA((-7.4,-21,5.6),(-6.6,-23,6.0),(-3.4,-34,7.0),None,30),dict(ned=P((.6,-31.0),PI_+.4,'sad.8 guilt.4',look=(-14,-14,5))),mood='night',**MM)),post=.6)
B('g05',('',lampr(K('mcu','ada',az=-10,h=.0,move='push',lens=42),AD('sad.6 quiet',look=(0,-1,6.6),talk='shy',yak=(0,1),hold=[]),livefx=LV(.5,1.),**G5())),
 ('I looked for',hill(KA((-9.6,-21,8.8),(-8.8,-20,8.8),(-2,60,-9),None,28),dict(ada=P((-3.6,-9.6),PI_,'sad.7',look=(-6,140,-30))),mood='lit',alone=1)),
 ('I could never',hill(K('cu','ada',az=10,h=.0,move='push',lens=44),dict(ada=P((-3.6,-9.6),0,'sad.8 hope.2',look=(-6,-30,2),beat=[(.4,dict(hl=.1)),(.7,dict(hl=-.1))])),mood='lit',alone=1)),
 ('There were so',hill(KA((0,-6,12),(-1,4,9),(-4,140,-32),None,30),{},mood='lit',alone=1)),post=.6)
B('g06',('',elm(VO(.3),dict(coat8=None) if 0 else dict(uncle1=W((-13,-28.2),(-5,-28.2),'calm','walk',look=(4,-27,6)),aunty0=W((11,-29),(3,-28.8),'calm','walk',look=(-9,-27,6))),mood='day',alone=1)),
 ('And nobody',elm(KA((-5.0,-25,6.9),(-4.6,-26,7.0),(-3.6,-34,7.2),None,40),{},mood='day',alone=1)),
 ('It had to',hill(KA((-1,2,10),(-3,30,-2),(-6,146,-30),None,33),{},mood='dark',livefx=[lampstar_(s=1.25)],alone=1)),post=.9)
HC=(1.0,-3.4)
B('g07',('',lampr(K('cu','ned',az=14,h=.0,move='push',lens=46),dict(ned=P((-2.2,-3.0),.5,'through_tears',look=(5,-7,7.4))),livefx=LV(.5,1.),**G5(clock=(6,45)))),
 ('And he holds',lampr(KA((-3.4,-10.0,6.2),(-2.6,-9.6,6.2),(1.0,-3.2,5.9),None,31),dict(ned=P((HC[0]-.66,HC[1]+.75),H2,'love.8 relief.5 tears',look=(5,-9,6),p=A_(cp=.14,aL=(-1.0,-1.8,5.8),aR=(.75,-2.0,5.3),kL='flat',kR='flat',dL=(.8,-.5,0),dR=(-.45,-.9,.1))),ada=P((HC[0]+.66,HC[1]),-H2,'through_tears',look=(-5,-9,6),p=A_(cp=.08,aL=(-.70,-2.0,6.3),aR=(1.0,-1.8,5.6),kL='flat',kR='flat',dL=(.4,-.9,.15),dR=(-.7,-.7,0)))),livefx=LV(.5,1.),ok='HIDE AWAY',**G5(clock=(6,46)))),post=.9)
# ================================================================ h: eight minutes
B('h01',('',lampr(KA((-6.8,-7.8,3.4),(-6.0,-7.4,3.8),(1.0,1.4,6.1),None,25),RB_('tired.9 effort.4',.6),livefx=LV(.6,1.,hatb(),breath_('boyw')),**G5(clock=(6,51)))),
 ('Six fifty',lampr(KA((-5.6,-.6,9.6),(-6.6,1.4,10.0),(-9.2,8.9,11.0),None,48),{},livefx=LV(.6,1.),**G5(clock=(6,52)))),
 ('Your legs',lampr(SIDE_(1.1,25,2.8),RB_(rps=.5),livefx=LV(.5,1.),**G5(clock=(6,52)))),
 ("You think",lampr(K('cu','boyw',az=-10,h=.0,move='push',lens=46),RB_('sad.8 tired.7 tears',.5,look=(-2,-9,5)),livefx=LV(.5,1.,hatb(),breath_('boyw')),**G5(clock=(6,52)))),post=.8)
B('h02',('',lampr(KA((-3.0,.6,8.2),(-4.0,2.8,8.6),(-4.3,9.4,8.6),None,30),{},livefx=LV(.5,1.),**G5(clock=(6,52)))),
 ("It's already",sunsp(KA((-60,60,8),(-46,40,8),(-88,298,14),None,30),{},mood='on',alone=1)),post=.5)
B('h03',('',sunsp(KA((-30,30,16),(-14,34,16),(-20,280,8),None,24),{},mood='on',livefx=[ray_(-.2,1.6)],alone=1)),
 ("It's crossing",sunsp(KA((60,40,14),(74,56,10),(66,250,0),None,30),{},mood='on',livefx=[ray_(-1.6,1.15)],alone=1)),
 ('And it needs',elm(KA((-26,-2,18.5),(-24.6,-3.2,18.8),(6,-27,7.),None,23),{},mood='dark',livefx=[FLK((-14,-12),160)],alone=1)),post=.7)
B('h04',('',lampr(K('cu','boyw',az=-4,h=.0,move='push',lens=48,amt=.3),RB_('effort.8 brave.7',.9,look=(-2,-9,8)),livefx=LV(.9,1.,hatb(),breath_('boyw')),**G5(clock=(6,58)))),post=.9)
B('h05',('',lampr(KA((-1.8,-1.0,7.8),(-2.8,1.4,7.9),(-4.4,8.8,7.8),None,28),{},mood='dawn',livefx=[bike_(BIKE,BROT,.9),photo_(1.),WIRE],clock=(7,0),alone=1)),post=1.5)
FC=('content','relief.9 shut','joy.6 love.5 shut'); SUNL=(-90,-24,24)
CRD=[('coat%d'%i,(-13+4.1*(i%7)+.7*(i//7),-15.2-3.6*(i//7))) for i in range(14)]+[('wee%d'%i,(-11.4+4.3*(i%6),-12.4)) for i in range(6)]
B('h06',('',elm(KA((-24.4,-10.4,3.4),(-21.6,-10.6,4.4),(2,-17.4,6.4),None,24),{k:P(p,-H2+.12*((i*7)%5-2),FC[i%3],look=SUNL,bg=1,p=dict(hp=-.22)) for i,(k,p) in enumerate(CRD)},mood='dawn',livefx=[],alone=1)),
 ('with their eyes',elm(KA((-15.5,-19.6,6.2),(-15.0,-15.4,6.2),(-6.0,-18.4,6.2),(-6.0,-14.2,6.2),32),{k:P((-6.2+.9*(i%2),-21.4+2.7*i),-H2+.05*(i%3-1),('relief.8 shut','content','love.6 relief.6 shut')[i%3],look=SUNL,p=dict(hp=-.2)) for i,k in enumerate(('grump','nurse','wee1','busman','pilota','wee4'))},mood='dawn',alone=1)),
 ('and their faces',hill(KA((1,-22,11),(1,-16,10.4),(4,140,-12),None,24),{},mood='dawn',alone=1)),
 ('And nobody',elm(KA((-13.6,-9.6,5.6),(-13.0,-9.8,5.7),(-3.6,-10.2,5.4),None,27),dict(boyw=P((-3.6,-9.0),-H2,'relief.8 love.4 shut',look=SUNL,p=dict(hp=-.2)),sisw=P((-4.4,-12.0),-H2+.05,'joy.7 love.5',look=SUNL)),mood='dawn',livefx=[hatb()],alone=1)),post=.7)
B('h07',('',obs(KA((1.6,-11.4,6.4),(1.2,-10.8,6.3),(0,-3.0,5.8),None,27),dict(sci0=P((-3.6,-3.4),H2-.5,'anger.5 think.5 loud',look='sci1',talk='lively',yak=(0,1),p=A_(aR=(1.2,-1.4,7.2),kR='point',aL=(-1.2,-.5,4.4))),sci1=P((0.,-2.6),0,'effort.4 anger.5',look='sci2'),sci2=P((3.6,-3.4),-H2+.5,'pride.6 think.4 loud',look='sci0',talk='lively',yak=(0,1))),alone=1)),
 ('Your sister has',elm(K('mcu','sisw',az=10,h=.1,move='push',lens=42),dict(sisw=P((-6.0,-8.6),-.3,'brave.4 think.3',look=(-7,-18,6),beat=[(.5,dict(f='sad.4 love.5'))])),mood='dawn',livefx=[],alone=1)),
 ('And nobody ever',elm(KA((13,-9.6,4.6),(11,-9.8,4.8),(-14,-13.4,7.6),None,27),dict(sisw=P((2.2,-10.4),-H2,'love.9',look=SUNL,p=A_(aR=(.9,-.9,7.4),kR='open',aL=(-1.0,-.4,3.9)),beat=[(.35,dict(aR=(1.5,-.7,7.2))),(.6,dict(aR=(.8,-.9,7.5)))]),boyw=P((4.6,-13.0),-H2-.2,'love.6 guilt.4',look='sisw')),mood='dawn',livefx=[sundisc_((-120,-26,19),17.),hatb()],alone=1)),post=.6)
B('h08',('',hill(KA((-1,-16,12),(-2,-2,9),(-6,146,-30),None,30),{},mood='dark',livefx=[lampstar_(s=1.25)],alone=1)),
 ('Somebody might',elm(KA((-11.4,-29.6,5.6),(-10.8,-29.0,5.6),(-2.2,-22.6,5.8),None,31),dict(boy=P((-5.4,-19.6),yaw((-5.4,-19.6),(-11,-29)),'joy.7',look=(-10,-30,6)),ned=P((-3.6,-21.9),yaw((-3.6,-21.9),(-11,-29)),'love.8 joy.4',look='ada'),ada=P((-1.5,-24.2),yaw((-1.5,-24.2),(-11,-29)),'love.7 joy.5',look='ned'),sister=P((.2,-26.4),yaw((.2,-26.4),(-11,-29)),'happy',look=(-10,-30,6))),mood='gold',alone=1)),
 ('And who would',elm(K('cu','boy',az=0,h=.0,move='push',lens=48),dict(boy=P((-3.0,-12.6),PI_,'love.5 hope.5',look=(-3,-2,8.2),beat=[(.5,dict(f='joy.6 love.4',hl=.12))])),mood='gold',alone=1)),post=.6)
B('h09',('',dend(KA((-7.2,-5.8,9.4),(-5.8,-5.0,8.6),(3.4,6.8,3.6),None,25),BEDB('asleep'),livefx=[COV,curtain_(1.)],**DY)),
 ('The sun is in',dend(KA((5.4,-1.8,8.0),(6.0,-.6,7.6),(7.6,6.9,4.0),None,40),BEDB('pain.5 tired.4',beat=[(.5,dict(f='content'))]),livefx=[COV,curtain_(1.)],**DY)),
 ('And you smile',dend(KA((6.4,.2,8.4),(6.7,1.0,8.0),(7.75,6.9,4.1),None,44),BEDB('love.7 joy.5',look=(-6,2,9)),livefx=[COV,curtain_(1.)],**DY)),post=.5)
B('h10',('',dend(K('ms',(4.6,6.9,4.),az=-14,h=2.6,move='push',lens=34),UNDER('sleepy'),livefx=[COVUP(.22,.5),curtain_(1.)],**DY)),post=1.3)
START=0; END=T[0]; KEY=set(); HITS=[]
