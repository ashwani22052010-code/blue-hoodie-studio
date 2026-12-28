"""The long film about the red door: 100 lines. First half here, second half in shots2.py. Places, cameras and habits: kit.py"""
from kit import *
# ================================================================ a: the hook
def three(q): return ('sand','ice','walter')[min(2,int(q*3))]
def swing3(q,t): x=(q*3)%1; return max(0.,min(1.,x*3.2 if x<.32 else 1. if x<.72 else (1-x)*3.6))
B('a01',('',den(D_THRU(),near('boy','amazed',(4.2,-4.6)),livefx=[bdoor(three,swing3),GUP()],**NIG(),ok='AWAY')))
B('a02',('',dune(KA((9.6,-4.6,4.4),(10.4,-1.6,4.9),(12.,11.5,5.4),(12.,11.5,5.8),30),dict(boy=P((12.2,13.2),0,'amazed',p=A_(aL=(-1.0,-.45,4.2),aR=(1.0,-.45,4.2)),look=(6,0,7))),livefx=[ddoor(ramp_(-.2,.35),1),*farc],**DU)),
 ('Tuesday',tea(KA((9.5,12.4,7.6),(12.5,14.4,9.8),(-7,-12,3.4),(-8,-18,4.2),23),dict(boy=P((-4.6,1.4),(3,-12),'amazed',look=(6,-40,9),p=A_(aL=(-1.5,-.5,4.9),aR=(1.5,-.5,4.9),kL='open',kR='open'))),livefx=[tdoor(1.),moving.birds((-8,-40),6,16,12)],**TEA,wide=1,ok='AWAY')),
 ('Wednesday',ice(KA((-1.6,-7.4,4.4),(-2.0,-6.4,4.4),(-3.4,2,4.6),None,30),dict(boy=P((-4.4,4.9),0,'surprised',look=(.4,-1.4,4),p=A_(aL=(-1.0,-.45,4.2),aR=(1.35,-.9,6.6),kR='open'))),livefx=[fdoor(1.,1),pengu((.2,-1.4),-1.0,.05,1.05,do='flap')],**IC)),pre=.10,post=.35)
B('a03',('',den(D_KNOB(),at_door('boy'),livefx=[bdoor(),GUP()],**NIG(),ok='AWAY CUT HIDE NONE WALL SMALL')),
 ('It never',ice(K('ms','boy',az=-14,h=.2,move='push',lens=32),dict(boy=P((-4.4,4.9),0,'grumpy',on=['shades'],shake=1,look=(-8,-8,6),p=A_(aL=(-.15,-1.45,5.2),aR=(.15,-1.55,5.0),kL='grip',kR='grip',dL=(.9,.1,.2),dR=(-.9,.1,.2)))),livefx=[fdoor(1.,1),lambda T,s,u,q,t:T.P.t.put('flamingo',T.C['boy'].root.matrix_world.normalized()@Matrix.Translation((0,0,3.55)),1.1),flk((-4,0),150)],**IC)),
 ('It opens, where',snow(KA((7.4,1.8,7.4),(5.6,2.4,7.2),(-8,8.4,4.4),(-10,8.6,4.2),30),dict(boy=P((-.4,7.4),(-17,9),'worried',look=(-15,9,4)),**girl(look=(-15,-6,4))),livefx=[flk((-4,0),260)],**SN,ok='AWAY HIDE SMALL')),post=.45)
B('a04',('',snow(N_WIDE(),{**girl(look='boy'),**bench(look='rosie',p=LAP)},livefx=[flk((-9,-6),320),fx.smoke((-3,17,19.8),1.,'#AEB9D2')],**SN,wide=1)),
 ('Four words',snow(N_GIRL(),girl('worried',look=(-12,2,7)),livefx=[flk((-16,2),180)],**SN)),
 ("I'll be",snow(KA((-3.6,-7.6,5.6),(-2.4,-7.0,5.6),(1.4,7.4,5.4),None,30),dict(boy=P((1.2,6.0),-.55,'happy',look=(-12,2,6),p=A_(aR=(1.45,-.8,7.4),kR='open',dR=(.1,-.2,1),aL=(-1.0,-.4,4.1)),loop='wave')),livefx=[sdoor(1.),flk((0,0),240)],**SN)),post=.55)
def MITF(q0=.2):
    """the mitten slides off the pillow and falls between bed and wall"""
    def f(T,s,u,q,t):
        w=max(0.,q-q0)/(1-q0); y=7.8+1.75*min(1.,w/.55)**2; z=3.62-.25*min(1.,w/.55)-7.*max(0.,w-.55)**1.5
        T.P.t.put('mitten',M_((7.6,y,z),(-90-70*max(0.,w-.4),0,40+25*w)),1.3)
    return f
MCAM=lambda:KA((6.4,.6,5.4),(6.9,1.8,5.2),(7.6,8.4,3.0),None,38)
BEDB=lambda **k:{'boyk':P((.9,6.9),-H2,'asleep',lie=1,z=2.42,front=-.5,noblob=1,p=A_(aL=(-1.1,-.75,4.4),aR=(1.1,-.75,4.4),kL='relax',kR='relax',dL=(.2,-.3,-1),dR=(-.2,-.3,-1),ht=.35),**k)}
B('a05',('',den(MCAM(),{},livefx=[MITF()],**NIG(23,10))),
 ('And in the morning',study(S_WIDE(),dict(grandpa=da('laughing',look='grandma'),grandma=ma('happy',look='grandpa')),livefx=HOMEY,**WARM())),
 ('will be gone',study(S_WIDE(),dict(grandpa=da('sad')),livefx=GONE,**COLD())),
 ('And nobody',study(S_PIC(),{},livefx=[when_(0,.42,GP),when_(.42,1.1,NL)],**COLD())),post=.75)
# ================================================================ b: the new door
HD_=put('holedoor',BD,0.,(0,0,-90)); UP2=A_(aL=(-1.45,-.35,8.3),aR=(1.45,-.35,8.3),kL='open',kR='open',dL=(-.1,-.1,1),dR=(.1,-.1,1),fL=(-.55,0,0),fR=(.55,0,0))
B('b01',('',den(KA((-4.4,-6.4,5.8),(-3.4,-6.2,5.8),(5.6,-5.6,5.6),None,25),dict(boyk=P((4.4,-6.0),-1.0,'happy',look=(-3,-7,6),p=A_(aL=(-1.4,-.7,7.6),aR=(1.4,-.7,7.6),kL='fist',kR='fist'))),livefx=[HD_],clock=(8,0),alone=1)),
 ('Your old',den(KA((-1.2,-7.2,6.0),(.2,-7.1,5.8),(10,-7,5.0),None,31),dict(boyk=P((6.4,-10.0),(9.6,-7.5),'unimpressed',look=(10,-7,5))),livefx=[HD_],clock=(8,1),alone=1)),
 ('The hole has',den(KA((-.4,-7.0,5.2),(.6,-7.0,5.0),(10,-7,4.6),None,34),dict(sister=P((8.3,-7.0),-H2,'proud',look=(0,-7,5),p=UP2)),livefx=[HD_],clock=(8,1),alone=1)),post=.65)
CAR=A_(cp=.62,hp=-.35,aL=(-1.05,-.2,7.0),aR=(1.05,-.2,7.0),kL='grip',kR='grip',dL=(.2,.2,1),dR=(-.2,.2,1))
def dadleaf(T,s,u,q,t): c=T.C['father']; T.P.t.put('dleaf',c.root.matrix_world.normalized()@M_((-2.4,-1.2,6.9),(-66,0,0)),1.)
B('b02',('',home(K('ms','grandma',az=-12,h=.2,move='push',lens=34),dict(grandma=P((1.6,2.2),.1,'happy',hold=[('phone1','R','main',(0,0,0),1.)],p=A_(aR=(.86,-.62,7.5),dR=(-.1,-.1,1),aL=(-.9,-.7,4.6),kL='fist'),look=(-2,-8,6),yak=(0,1),talk=None)),**HM(10,0),alone=1)),
 ('Nobody knows',home(K('ms',('mother','father'),az=4,h=.3,move='push',lens=32,rel=0),dict(father=P((1.0,2.4),.05,'confused',look=(0,-8,6),p=A_(aL=(-1.35,-.8,5.0),aR=(1.35,-.8,5.0),kL='open',kR='open',dL=(-.7,-.6,.2),dR=(.7,-.6,.2))),mother=P((-3.0,2.6),.05,'confused',look='father',p=A_(aL=(-1.25,-.8,5.2),aR=(1.25,-.8,5.2),kL='open',kR='open',dL=(-.7,-.6,.2),dR=(.7,-.6,.2)))),**HM(10,1),alone=1)),
 ("It's red",den(KA((1.2,-9.8,5.4),(2.6,-9.4,5.8),(10,-7.2,5.4),(10,-7.0,6.2),30),{},livefx=[bdoor()],clock=(15,0),alone=1)),
 ('And it weighs',home(KA((-1.2,-9.2,3.6),(-2.4,-8.8,3.6),(9.0,-3.0,4.9),(6.2,-3.0,4.9),26),dict(father=dict(W((11.5,-3.0),(6.2,-3.0),'determined',walk=None,p=CAR),shake=.6)),livefx=[dadleaf],**HM(14,30),alone=1)),post=.45)
LAD=put('screwbox',(8.4,-8.2),0.); 
B('b03',('',den(KA((1.0,-12.0,7.4),(1.9,-11.6,7.4),(8.6,-7.4,7.0),None,30),dict(grandpa=P((8.35,-8.2),H2,'concentrating',z=1.5,look=(10,-8.6,9),hold=[('driver_','L','main',(-75,0,0),1.)],p=A_(aL=(-.55,-1.55,7.0),aR=(.65,-1.35,6.6),kR='flat',dR=(-.1,-.7,.7)))),livefx=[LAD,bdoor()],clock=(15,20),alone=1,ok='AWAY')),
 ('Grandma holds',den(KA((4.4,-12.4,6.4),(5.0,-12.2,6.4),(7.2,-7.8,6.0),None,20),dict(grandpa=P((8.35,-8.2),H2,'nervous',z=1.5,look=(10,-8.6,9),hold=[('driver_','L','main',(-75,0,0),1.)],p=A_(aL=(-.55,-1.55,7.0),aR=(.65,-1.35,6.6),kR='flat',dR=(-.1,-.7,.7))),grandma=P((5.9,-8.2),H2,'worried',look='grandpa',p=A_(aL=(-.75,-1.7,5.0),aR=(.75,-1.7,5.0),kL='open',kR='open',dL=(.1,-1,.3),dR=(-.1,-1,.3)))),livefx=[LAD,bdoor()],clock=(15,21),alone=1,ok='AWAY')),
 ('And when',den(KA((4.4,-12.4,6.2),(4.8,-12.2,6.2),(5.2,-7.2,5.6),None,21),dict(grandma=P((6.45,-7.2),-H2,'gentle',look='boy',p=A_(aL=(-.80,-1.9,6.6),aR=(.80,-1.9,6.6),kL='flat',kR='flat',dL=(.1,-.5,.9),dR=(-.1,-.5,.9),cp=.0)),boy=P((3.95,-7.2),H2,'happy',look='grandma')),livefx=[bdoor()],clock=(15,40),alone=1)),
 ('and looks at you',den(K('mcu','grandma',az=-30,h=.0,move='push',lens=46,amt=.4),dict(grandma=P((6.6,-7.2),-H2,'nostalgic',look=(3.6,-8.2,6.8))),livefx=[bdoor()],clock=(15,40),alone=1)),post=.85)
B('b04',('',den(KA((2.0,-12.2,6.4),(2.5,-12.0,6.4),(5.7,-7.2,5.9),None,25),dict(grandma=P((6.6,-7.2),-H2,'loving',look='boy',talk='warm',yak=(0,1)),boy=P((3.9,-7.2),H2,'smile',look='grandma')),livefx=[bdoor()],clock=(15,41),alone=1)),
 ('Late for',den(K('mcu','boy',az=-26,h=.0,move='push',lens=42),dict(boy=P((3.9,-7.2),.5,'confused',look=(7,-9.6,6.4),k=[(.2,.3,dict(ht=.16))])),livefx=[bdoor()],clock=(15,41),alone=1)),
 ('But she',home(H_STOVE(),dict(grandma=P(STV,2.55,'singing',look=(-8,2,6),hold=[],p=A_(aL=(-.7,-1.4,5.2),aR=(.8,-1.3,5.0),kL='grip',kR='relax'))),livefx=[POT,steam()],**HM(16,0),alone=1)),post=.55)
B('b05',('',den(D_WIDE(),dict(boyk=W((3.0,-1.0),(6.6,-6.6),'sleepy',look=(10,-7,5),stop=1)),livefx=[bdoor()],**NIG(22,10))),
 ('So you open',den(D_KNOB(),at_door('boyk','sleepy'),livefx=[bdoor('sand',ramp_(.55,1.4,0,.5))],**NIG(22,10),ok='AWAY CUT HIDE NONE WALL SMALL')),pre=.2,post=.25)
B('b06',('',den(D_THRU(),near('boyk','shocked',(4.4,-5.0),p=A_(aL=(-1.2,-.7,5.2),aR=(1.2,-.7,5.2),kL='open',kR='open')),livefx=[bdoor('sand',ramp_(-.1,.30)),put('sandp',(8.9,-7.6),0.,(0,0,0),1.5),fx.dustcloud((8.6,-7.2,.3),.25,1.6,'#EFBE78')],**NIG(22,10),ok='AWAY')),pre=.5,post=1.0)
# ================================================================ c: the desert
RO=[camel_(CA)]; TR=(9.4,5.4)
B('c01',('',dune(KA((27,-25,8.5),(24.5,-23.5,10.5),(5,12,6.0),(4,14,7.0),24),dict(boyk=P((11.4,9.2),(4,-8),'shocked',look=(0,-10,8))),livefx=[ddoor(1.),*farc],**DU,wide=1)),
 ('And in the middle',dune(KA((4.6,-16.0,4.0),(4.2,-13.6,4.2),(4.2,5,4.6),(4.4,5,4.6),27),dict(trader=P(TR,-H2,'worried',look=(6,5.4,6.4),p=A_(pz=-1.72,fL=(-.45,.9,.0),fR=(.45,.9,0),nL=(-.1,-1,-.9),nR=(.1,-1,-.9),aL=(-.35,-1.5,5.6),aR=(.35,-1.5,5.6),kL='flat',kR='flat',dL=(.25,-.4,1),dR=(-.25,-.4,1)))),livefx=RO,**DU)),post=.45)
PUSH=A_(aL=(-1.15,.55,4.0),aR=(1.15,.55,4.0),kL='flat',kR='flat',pz=-1.35,cp=-.34,hp=.22,fL=(-.55,-1.75,0),fR=(.55,-1.35,0),nL=(-.2,-1,.6),nR=(.2,-1,.6))
SING=lambda s=1:A_(aL=(-1.5,-.7,6.2),aR=(.15,-1.35,5.6),kL='open',kR='flat',dL=(-.5,-.5,.7),dR=(-.8,.2,.4))
B('c02',('',dune(KA((-13.2,-7.0,3.4),(-12.4,-6.2,3.6),(-4.6,5,3.6),(-4.2,5,3.8),32),dict(boyk=P((-6.35,5.4),-H2,'determined',p=PUSH,shake=1.5,look=(-16,1,5)),trader=P(TR,-H2,'nervous',look=(-6,5,4))),livefx=RO+[fx.dustcloud((-8.6,4.6,.2),.25,.8)],**DU)),
 ('You pull',dune(KA((9.6,-9.6,3.2),(10.6,-8.6,3.4),(8.4,5,4.4),(9.0,5,4.4),30),dict(boyk=P((11.0,5.2),-H2,'furious',shake=1,p=A_(aL=(-.30,-1.95,5.15),aR=(.32,-1.60,4.55),kL='grip',kR='grip',dL=(.5,-.8,0),dR=(-.5,-.8,0),cp=-.30,py=.35,fL=(-.45,-1.25,0),fR=(.45,.35,0)),look=(5,5.4,6)),trader=P((7.4,10.4),(9,5),'worried',look='boyk',p=A_(aL=(-.55,-1.2,5.2),aR=(.55,-1.2,5.2),kL='fist',kR='fist'))),livefx=RO+[rope('boyk',1,halter)],**DU,ok='AWAY')),
 ('He sings',dune(K('ms','trader',az=-24,h=.1,move='push',lens=34),dict(trader=P((8.2,2.8),-.35,'singing',look=(5,3,9),p=SING())),livefx=RO,**DU)),
 ("You don't",dune(KA((9.4,-10.2,4.8),(8.8,-9.2,4.8),(7.4,4,5.2),None,29),dict(trader=P((10.4,3.6),-.35,'singing',look=(6,4,9),p=SING()),boyk=P((5.0,1.8),.35,'confused',look='trader')),livefx=RO,**DU)),
 ('So you sing',dune(KA((8.6,-7.8,5.4),(8.0,-6.8,5.4),(6.8,4,5.9),None,30),dict(trader=P((10.2,3.4),-.45,'singing',look=(5,2,9),p=SING()),boyk=P((4.0,1.6),.45,'singing',look=(9,0,9),p=A_(aL=(-.15,-1.35,5.6),aR=(1.5,-.7,6.2),kL='flat',kR='open',dL=(.8,.2,.4),dR=(.5,-.5,.7)))),livefx=RO,**DU)),post=.4)
APL=lambda z=5.4,x=-.6,y=-1.6:dict(hold=[('apple','L','main',(0,0,0),.92)],p=A_(aL=(x,y,z),aR=(1.0,-.4,4.2)))
B('c03',('',dune(KA((9.4,-2.6,6.9),(8.9,-2.0,6.9),(5.0,5.4,6.3),None,42),{},livefx=RO,**DU)),
 ('Then she looks',dune(KA((8.0,-8.4,5.8),(7.6,-7.0,5.9),(7.6,5.0,5.7),None,30),dict(boyk=P((10.4,3.6),-H2+.35,'surprised',look=(6.6,5.4,6.4),**APL(5.6,-.35,-1.3))),livefx=RO,**DU)),post=.6)
B('c04',('',dune(KA((8.4,-7.4,5.6),(8.0,-6.4,5.8),(7.6,5.0,5.9),None,32),dict(boyk=P((10.6,3.6),-H2+.35,'smile',look=(6.6,5.4,6.4),**APL(6.1,-.40,-2.1))),livefx=RO,**DU)),
 ('And she stands',dune(KA((2.0,-19.5,4.6),(1.0,-21.5,6.6),(3.4,5,5.2),(3.2,5,8.0),25),dict(boyk=P((13.4,3.4),-H2+.3,'shocked',look=(6,5.4,10),p=A_(aL=(-1.5,-.9,5.7),aR=(1.5,-.9,5.7),kL='open',kR='open',dL=(-.2,-.2,1),dR=(.2,-.2,1),cp=-.14)),trader=P((-1.2,5.2),H2*.6,'surprised',z=4.6,zto=11.5,noblob=1,look=(9,-6,6),p=A_(aL=(-1.7,-.5,6.0),aR=(1.7,-.5,6.0),kL='open',kR='open',fL=(-1.1,-.9,1.2),fR=(1.1,-.9,1.2)))),livefx=[camel_(CA,up=(.02,.50)),fx.dustcloud((-3.4,4.2,.3),.2,1.5)],**DU)),
 ('stays in the air',dune(K('ms','trader',az=16,h=-.6,move='still',lens=32),dict(trader=P((-1.2,5.2),.2,'confused',z=11.4,zto=10.6,noblob=1,look=(2,-6,4),p=A_(aL=(-1.6,-.6,5.6),aR=(1.6,-.6,5.6),kL='open',kR='open',fL=(-1.1,-.9,1.2),fR=(1.1,-.9,1.2)))),livefx=[camel_(CA,up=(-1,-.5))],**DU)),post=.75)
CS=camel_((-3.4,7.4),-.2,up=(-1,-.5))
B('c05',('',dune(KA((9.0,-10.6,5.0),(8.4,-9.6,5.0),(7.4,2,5.0),None,30),dict(trader=P((9.4,2.0),-.9,'laughing',loop='laugh',look='boyk'),boyk=P((5.6,1.6),.9,'laughing',look='trader')),livefx=[CS],**DU)),
 ('Then he unties',dune(K('ms','trader',az=-16,h=.2,move='push',lens=36),dict(trader=P((8.6,1.6),-.35,'gentle',look=(6.6,-1,5),hold=[('bell','L','main',(0,0,0),1.1)],p=A_(aL=(-.62,-1.5,5.9),aR=(.55,-1.4,4.8),kR='cup'))),livefx=[CS],**DU)),
 ('and puts it',dune(K('ms','boyk',az=14,h=.2,move='push',lens=36),dict(boyk=P((5.4,1.4),.3,'amazed',look=(4.8,-.6,5.6),hold=[('bell','L','main',(0,0,0),1.1)],p=A_(aL=(-.55,-1.55,5.6),aR=(.5,-1.4,4.7),kR='cup'))),livefx=[CS],**DU)),
 ('If you ever',dune(K('mcu','trader',az=-14,h=.0,move='push',lens=42),dict(trader=P((8.6,1.6),-.45,'wise',look=(5.8,-2,6.4),talk='warm',yak=(0,1))),livefx=[CS],**DU)),post=.55)
B('c06',('',dune(KA((3.0,-9.0,5.0),(3.8,-7.6,5.2),(10.2,9,5.4),None,29),dict(boyk=P((8.0,4.6),.4,'surprised',look=(12,11,6),k=[(.1,.3,dict(ht=.1))])),livefx=[ddoor(ramp_(.12,.60))],**DU)),
 ('Your room',den(D_OPEN(6.4,-6.8,25),dict(boyk=W((8.6,-7.2),(5.6,-7.6),'amazed',look=(0,-9,6),stop=1)),livefx=[bdoor('sand',.9)],**NIG(22,21))),
 ('Eleven',den(KA((-1.6,1.0,9.4),(-1.9,2.2,9.8),(-2.6,9.9,10.6),None,40),{},**NIG(22,21))),
 ('And your socks',den(KA((-2.8,-4.6,3.6),(-2.0,-3.6,3.4),(1.6,4.0,2.9),None,32),dict(boyk=P((1.9,3.5),-.35,'unimpressed',seat=2.55,look=(1.6,1.4,1.0),p=A_(aL=(-.5,-1.6,3.9),aR=(.55,-1.5,4.0),kL='relax',kR='relax'))),livefx=[put('sandp',(1.2,1.5),.05,(0,0,0),1.35),put('sandp',(3.0,1.9),.05,(0,0,40),.8),fx.dustcloud((1.2,1.6,.8),.2,.5,'#EFBE78')],**NIG(22,22),ok='CUT')),post=.7)
# ================================================================ d: who needs you
FLM=lambda T,s,u,q,t:T.P.t.put('flamingo',T.C['boy'].root.matrix_world.normalized()@Matrix.Translation((0,0,3.55)),1.1)
FLP=onfeet('flipper','boy',1.2); BEA=A_(aL=(-1.75,-.4,5.2),aR=(1.75,-.4,5.2),kL='fist',kR='fist')
D2=dict(clock=(11,0),alone=1)
B('d01',('',den(D_HERO(),dict(boy=P((6.4,-6.6),-.45,'confident',on=['shades'],look=(2,-12,6),p=BEA)),livefx=[bdoor(),FLM,FLP],**D2)),
 ('Sunglasses',den(K('cu','boy',az=6,h=.0,move='push',lens=46),dict(boy=P((6.4,-6.6),-.45,'cool',on=['shades'],look=(3,-14,7))),livefx=[bdoor()],**D2)),
 ('Flippers',den(KA((7.6,-12.2,2.4),(7.4,-11.8,2.3),(6.3,-7.0,1.1),None,31),dict(boy=P((6.4,-6.6),-.45,'confident',on=['shades'],p=BEA)),livefx=[bdoor(),FLP],**D2,ok='CUT NONE HIDE SMALL AWAY')),
 ('A rubber',den(K('ms','boy',az=-26,h=.2,move='orbit',lens=32),dict(boy=P((6.4,-6.6),-.45,'grin',on=['shades'],look=(3,-14,7),p=BEA)),livefx=[bdoor(),FLM],**D2)),
 ('You think of',den(K('mcu','boy',az=14,h=.1,move='push',lens=44,amt=.4),dict(boy=P((6.4,-6.6),-.45,'concentrating',shake=.5,look=(4,-12,10),p=A_(aL=(-.95,-.75,7.9),aR=(.95,-.75,7.9),kL='point',kR='point',dL=(.7,.2,.3),dR=(-.7,.2,.3)))),livefx=[bdoor(),FLM],**D2)),post=.45)
B('d02',('',den(D_THRU(),dict(boy=P((4.6,-5.4),(10,-7),'excited',on=['shades'],look=(10,-7,5.5),p=BEA)),livefx=[bdoor('walter',ramp_(.10,.60)),FLM],**D2,ok='AWAY')),
 ('A kitchen',pick(P_DOOR(),dict(boy=P((-9.5,-5.4),H2,'unimpressed',on=['shades'],look=(0,-5,6),p=A_(aL=(-1.15,-.5,4.5),aR=(1.15,-.5,4.5)))),livefx=[pdoor(1.,1),FLM],**PK)),post=.75)
B('d03',('',pick(KA((4.8,-9.8,6.2),(4.0,-9.4,6.0),(-1.0,-2.6,5.0),None,28),walt('sad',(-.8,-3.4),.25,look=(5,-10,6),**JH),**PK)),
 ('He has tried hot',pick(KA((-1.8,-3.6,6.8),(-2.2,-2.8,6.6),(-5.4,5.4,5.4),None,30),walt('determined',(-5.6,3.3),2.75,look=(-5.2,5.4,5),**JH),livefx=[fx.smoke((-5.8,5.0,4.6),.7,'#F6F8FC',12,4.,.3,.6,(.1,0))],**PK,ok='AWAY')),
 ('He has tried a hammer',pick(K('ms','walter',az=-14,h=.3,move='push',lens=32),walt('furious',(-2.0,-3.6),.2,look=(-2,-6,4),hold=[('hammer','R','main',(0,0,0),1.)],p=A_(aR=(1.35,-.6,7.6),aL=(-.7,-1.4,4.6),kL='open'),k=[(.45,.10,dict(aR=(.55,-1.9,5.2))),(.75,.15,dict(aR=(1.35,-.6,7.6)))],shake=.4),livefx=[fx.dustcloud((-2,-5.6,3.5),.6,.3)],**PK)),
 ('He has tried crying',pick(KA((3.6,-7.4,5.6),(3.0,-6.8,5.5),(-1.4,-.6,4.8),None,32),walt('crying',(-2.0,3.0),.15,seat=2.3,look=(-1.4,.6,4.2),p=A_(cp=.34,aL=(-.75,-1.75,4.6),aR=(.75,-1.75,4.6),kL='open',kR='open',dL=(.6,-.8,.1),dR=(-.6,-.8,.1))),livefx=[put('pjar',(-1.7,.7),4.0,(0,0,0),1.05)],**PK)),post=.5)
BV=(1.9,-4.6)
B('d04',('',pick(K('ms','boy',az=10,h=.2,move='push',lens=36),dict(boy=P(BV,.1,'determined',look=(1.6,-6.4,4.6),**JB)),livefx=[],**PK)),
 ('Pop',pick(K('mcu','boy',az=10,h=.2,move='still',lens=36),dict(boy=P(BV,.1,'surprised',look=(2,-6,9),hold=[('pjaro','L','main',(0,0,0),1.05)],p=A_(aL=(-.45,-1.45,4.9),aR=(1.35,-1.0,6.4),kR='open'))),livefx=[lidfly((1.6,-6.2,6.3),.02,10.)],**PK)),
 ('He hugs you',pick(KA((4.4,-10.6,5.6),(3.4,-10.4,5.6),(.3,-4.1,5.3),None,22),dict(boy=P((1.5,-4.2),-H2,'shocked',on=['shades'],look=(4,-10,6),p=A_(aL=(-1.5,-.3,5.0),aR=(1.5,-.3,5.0),kL='open',kR='open')),walter=P((-1.0,-3.8),H2,'loving',look=(3,-8,7),p=A_(cp=.12,aL=(-1.35,-1.7,5.6),aR=(1.35,-1.7,5.6),kL='flat',kR='flat',dL=(.7,-.7,0),dR=(-.7,-.7,0)))),livefx=[FLM],**PK,ok='HIDE AWAY')),
 ('His name',pick(K('mcu','walter',az=-12,h=.0,move='push',lens=42),walt('happy',(-1.0,-3.8),.2,look=(1.4,-10,6.6),hold=[('pjaro','R','main',(0,0,0),1.05)],p=A_(aR=(.65,-1.35,5.5),aL=(-1.0,-.5,4.4))),**PK)),
 ('The door really',pick(KA((-.5,-5.6,7.0),(.6,-3.8,7.6),(-5.4,7,7.0),(-4.6,7,8.6),30),{},**PK)),post=.45)
B('d05',('',pick(K('mcu','boy',az=4,h=.0,move='push',lens=42),dict(boy=P((2.4,-5.4),.0,'mischievous',look=(2.5,-14,6.6),p=A_(aR=(.62,-1.15,6.6),kR='flat',dR=(-.35,-.1,1),aL=(-1.0,-.4,4.2)))),**PK)),
 ('Every time',pick(KA((1.6,-10.6,5.6),(1.2,-10.5,5.8),(3.2,-3.0,5.1),(3.2,-3.0,5.3),23),walt('happy',(1.4,-2.8),.35,look=(5,-3,7),hold=[('pjar','LR',('main','other'),(0,0,0),1.05)],p=A_(aL=(-.42,-1.5,5.6),aR=(.42,-1.5,5.6))),livefx=[tower(6,24)],**PK)),
 ('Walter buys',pick(KA((1.0,-10.4,3.0),(.6,-10.6,3.2),(3.6,-3.0,5.6),(3.6,-3.0,6.2),20),walt('proud',(1.2,-2.8),.75,look=(5,-6,10),g='hips'),livefx=[tower(24,41)],**PK)),post=.5)
B('d06',('',den(K('ms','boy',az=18,h=.2,move='push',lens=34),dict(boy=P((5.6,-6.8),-.5,'thoughtful',look=(4.6,-9,5.4),hold=[('bell','L','main',(0,0,0),1.1)],p=A_(aL=(-.6,-1.5,5.6),aR=(1.0,-.5,4.2)))),livefx=[bdoor()],**NIG(20,0))),
 ('It takes you',den(D_THRU(),{},livefx=[bdoor(lambda q:('tea','space','snow')[min(2,int(q*3))],swing3)],**NIG(20,0))),
 ('And it only',pick(KA((4.6,-9.6,6.4),(4.0,-9.4,6.4),(-5.2,-4.6,5.0),None,24),dict(boy=P((-5.4,-5.6),-H2+.9,'happy',look='walter',p=A_(aR=(1.4,-.7,7.2),kR='open',dR=(.1,-.2,1),aL=(-1,-.4,4.1))),walter=P((-.4,-3.8),-H2+.5,'happy',look='boy',p=A_(aL=(-1.4,-.7,7.4),kL='open',dL=(-.1,-.2,1),aR=(1.0,-.5,4.2)))),livefx=[pdoor(ramp_(.05,.55))],**PK)),post=.4)
B('d07',('',den(K('mcu','boy',az=-6,h=.0,move='push',lens=42),dict(boy=P((6.2,-6.4),-.35,'confident',look=(4,-12,8),p=A_(aL=(-1.12,-.75,7.9),aR=(1.12,-.75,7.9),kL='grip',kR='grip',dL=(.4,-.2,.8),dR=(-.4,-.2,.8)))),livefx=[bdoor(),GON()],**NIG(21,0))),
 ('You check',den(K('ms','boy',az=16,h=.1,move='push',lens=36),dict(boy=P((6.2,-6.4),-.35,'smile',look=(5.6,-8.4,4),p=A_(aL=(-.5,-1.05,4.35),aR=(.5,-1.05,4.35),kL='flat',kR='flat',dL=(.6,.2,-.7),dR=(-.6,.2,-.7)))),livefx=[bdoor(),GUP()],**NIG(21,0))),
 ('And you hope',den(D_SIDE(),dict(boy=P((6.9,-7.5),H2-.55,'excited',look=(9,-3,8),p=KNOB)),livefx=[bdoor(),GUP()],glows=[((9.4,-7,1.),(1.,.45,.12),1.1)],**NIG(21,1),ok='CUT')),post=.45)
BK=lambda k,s=1.9,z=4.6:onback('basketb',k,(0,1.25,z),(0,0,0),s)
B('d08',('',tea(KA((6.8,11.8,7.6),(5.6,11.2,7.0),(.6,1.0,4.2),None,29),dict(picker=dict(W((3.4,1.6),(-.6,1.6),'tired',p=A_(cp=.5,hp=-.2,aL=(-.7,-.9,6.2),aR=(.7,-.9,6.2),kL='fist',kR='fist')))),livefx=[BK('picker',1.75,4.4)],**TEA)),
 ('You carry it',tea(KA((-11.0,12.6,6.4),(-13.4,12.4,6.4),(-6.4,1.2,4.9),(-9.4,1.2,4.9),27),dict(boy=dict(W((-3.0,1.2),(-7.4,1.2),'determined',p=A_(cp=.34,aL=(-.7,-.9,6.0),aR=(.7,-.9,6.0),kL='fist',kR='fist')),pant=1),picker=W((-8.4,1.9),(-12.6,1.9),'happy')),livefx=[BK('boy',1.75,4.6),GUP()],**TEA)),
 ('At the top',tea(K('ms',('picker','boy'),az=172,h=.3,move='push',lens=34,rel=0),dict(picker=P((2.0,1.6),PI_-.55,'warm',look='boy',hold=[('tin','LR',('main','other'),(0,0,0),1.05)],p=A_(aL=(-.45,-1.55,5.1),aR=(.45,-1.55,5.1))),boy=P((-1.6,1.6),PI_+.55,'happy',look='picker',pant=1)),livefx=[GUP()],**TEA)),
 ("For somebody",tea(K('mcu','boy',az=-10,h=.1,move='push',lens=40),dict(boy=P((-1.6,1.6),PI_+.2,'warm',look=(-1.2,4,5.6),hold=[('tin','L','main',(0,0,0),1.05)],p=A_(aL=(-.42,-1.35,5.4),aR=(.35,-1.4,5.1),kR='cup'))),livefx=[GUP()],**TEA)),post=.5)
AS=(3.0,2.2); FLT=A_(aL=(-1.6,-.9,5.6),aR=(1.6,-.9,5.6),kL='grip',kR='grip')
CBL=[('driver_','L','main',(20,0,0),1.),('driver_','R','main',(20,0,0),1.)]
B('d09',('',orb(KA((-1.0,-12.6,6.8),(0,-12.0,6.8),(-.4,1,6.2),None,23),dict(astro=P(AS,-.5,'nervous',z=1.5,zto=1.9,noblob=1,look='boy',p=FLT,hold=CBL),boy=P((-6.6,1.4),.8,'amazed',z=1.2,zto=1.7,noblob=1,look='astro',p=A_(aL=(-1.5,-.6,5.4),aR=(1.5,-.6,5.4),kL='open',kR='open',fL=(-.5,-.4,.5),fR=(.5,.3,.7)))),livefx=[odoor(.9),GUP()],**OB)),
 ("He's been alone",orb(KA((-5.4,-5.0,7.6),(-5.0,-4.2,7.5),(-1.3,6,7.0),None,30),dict(astro=P((.6,3.2),PI_-.5,'nostalgic',z=1.6,noblob=1,look=(-1.5,8,7),p=A_(aL=(-1.0,-.6,4.9),aR=(.6,-1.4,6.4),kR='flat'))),**OB,ok='AWAY')),
 ('Both his hands',orb(K('ms','astro',az=8,h=.1,move='push',lens=34),dict(astro=P(AS,-.1,'worried',z=1.6,zto=1.9,noblob=1,look=(3,-8,8),p=FLT,hold=CBL)),**OB)),
 ('And his nose',orb(K('cu','astro',az=4,h=.0,move='push',lens=48),dict(astro=P(AS,-.1,'panicked',z=1.6,zto=1.8,noblob=1,shake=1,look=(3.0,.2,7.2),p=FLT)),**OB)),post=.45)
B('d10',('',orb(KA((-1.6,-8.8,7.0),(-1.0,-8.4,7.0),(1.4,1.6,6.9),None,27),dict(astro=P(AS,-H2+.45,'content',z=1.6,noblob=1,look=(0,-2,7),p=FLT,hold=CBL),boy=P((-.55,1.5),H2-.35,'smile',z=1.45,noblob=1,look='astro',p=A_(aR=(.42,-1.72,7.15),kR='point',dR=(.05,-1,.05),aL=(-1.2,-.5,4.6)))),livefx=[GUP()],**OB)),
 ('A tear floats',orb(KA((-1.2,-7.4,7.4),(-.8,-7.0,7.4),(.4,1,7.6),None,40),dict(astro=P((3.4,3.4),-.7,'tearful',z=1.4,noblob=1,look=(.4,-1,7.6),p=A_(aL=(-1.2,-.6,4.6),aR=(1.2,-.6,4.6)))),livefx=[lambda T,s,u,q,t:T.P.t.put('tearb',M_((-1.6+2.4*q,-1.6,7.4+.3*math.sin(t*2)),(20*math.sin(t*3),0,30*t)),1.15+.08*math.sin(t*9))],**OB)),
 ("It isn't",orb(K('mcu','boy',az=8,h=.0,move='push',lens=42),dict(boy=P((-3.4,1.4),.3,'gentle',z=1.6,zto=1.75,noblob=1,look=(1,-3,7.6))),livefx=[GUP()],**OB)),post=.6)
POPS=[lambda:K('ms',('boy','walter'),az=6,h=.2,move='still',lens=32,rel=0),lambda:K('ms','boy',az=-24,h=-.6,move='still',lens=30),lambda:K('ms',('boy','walter'),az=-8,h=.4,move='still',lens=34,rel=0)]
def pop_(n,f0='smile',f1='happy',at=BV,m0='',word='Pop',wf='hopeful'):
    """he opens one more jar, Walter looks on"""
    wa=[(at[0]-3.1,at[1]+1.0),(at[0]-3.4,at[1]+2.2),(at[0]+3.0,at[1]+1.6)][n%3]; w=dict(walter=P(wa,(at[0]+(.4 if n%3<2 else -.2),at[1]-2.4),'worried',look='boy')); g=[GUP()]
    return [(m0,pick(POPS[n%3](),{**dict(boy=P(at,.1,f0,look=(at[0],at[1]-2,4.6),**JB)),**w},livefx=g,**PK)),(word,pick(POPS[n%3](),{**dict(boy=P(at,.1,f1,look=(at[0],-9,8),hold=[('pjaro','L','main',(0,0,0),1.05)],p=A_(aL=(-.45,-1.45,4.9),aR=(1.35,-1.0,6.2),kR='open'))),**dict(walter=P(w['walter']['at'],w['walter']['rot'],'cheering',look='boy',g='up'))},livefx=g+[lidfly((at[0]-.3,at[1]-1.7,6.3),.02,10.)],**PK))]
B('d11',*pop_(1),post=.55)
OM=(1.7,5.7); DP=(.9,3.75); PZ=4.18; DS=.74
def lip(a): x=.34*math.sin(a); z=1.82-.24*math.cos(a); y=-math.sqrt(max(.01,1-(x/.74)**2-((z-1.95)/.72)**2))*.70-.05; return Vector((DP[0]+y*DS,DP[1]-x*DS,PZ+z*DS))
HD=Vector((-.80,.35,-.10)).normalized(); HE=tuple(math.degrees(v) for v in HD.to_track_quat('Z','Y').to_euler()); BT=.27*1.1; bk=lambda q,p:(q,tuple(p+HD*BT),HE)
def shk(n=9,amp=.07,base=None): b=base or lip(-.5)+Vector((-.16,.05,-.02)); return [bk(i/(n-1),b+Vector((.05*math.sin(i*2.3),amp*math.sin(i*2.9+1),amp*math.cos(i*3.7)))) for i in range(n)]
DRAW=[bk(.0,lip(-1.02)+Vector((-.10,0,0)))]+[bk(.08+.62*i/7,lip(-1.02+2.04*i/7)) for i in range(8)]+[bk(1.,lip(1.02)+Vector((-.75,.3,.0)))]
BRU=lambda K_:[dict(th='brush',hand='L',grip='main',world=1,s=1.1,own=0,yaw=0,keys=K_,on=(0,1))]
old=lambda f='sad',K_=None,**k:P(OM,(.7,3.6),f,seat=2.65,take=BRU(K_ or shk()),**{'look':(DP[0]-.6,DP[1],5.9),'p':A_(aR=(1.0,-1.75,4.95),kR='flat',cp=.0),**k})
PUP=lambda a=0.:paint(DP,PZ,-H2,DS,a)
helper=lambda f='gentle':P((-2.1,5.6),(-.2,3.9),f,look=(DP[0]-.6,DP[1],5.9),p=dict(cp=.12),touch=[dict(hand='R',who='toyman',at='hand',side=-1,n=(-.15,.1,1),off=(0,0,.10),k='flat',on=(0,1),t=.4)])
B('d12',('',toys(KA((9.6,-8.6,8.2),(8.6,-7.2,7.6),(-1.2,5.0,4.9),(-.8,5.0,5.1),23),dict(toyman=old('concentrating'),boy=W((-10.8,2.2),(-7.0,4.4),'curious',look='toyman',stop=1)),livefx=[PUP(),door((-13.0,2.6),r=H2,a=1.),GUP()],**LMP(10))),
 ('hands shake',toys(KA((-4.6,.7,6.3),(-3.9,1.0,6.2),(.7,4.1,5.7),(.7,4.1,5.7),40),dict(toyman=old('worried',shk(14,.13))),livefx=[PUP()],**LMP(10))),
 ('So you hold',toys(KA((-5.0,-2.6,6.6),(-4.6,-2.0,6.5),(.0,4.4,5.9),None,30),dict(toyman=old('gentle',DRAW),boy=helper()),livefx=[PUP(ramp_(.08,.70)),GUP()],**LMP(13),ok='CUT HIDE')),
 ('He gives you',toys(KA((-1.0,-9.6,5.8),(-1.4,-9.0,5.7),(-2.0,-1.0,5.2),None,26),dict(toyman=P((.1,-1.2),-.75,'gentle',look='boy',p=A_(aL=(-1.1,-1.3,5.2),kL='open',dL=(-.4,-.8,.1),aR=(1.0,-.5,4.2))),boy=P((-3.9,-1.4),.6,'happy',look='toyman',hold=[('pup10','LR',('main','other'),(0,0,0),.60)],p=A_(aL=(-.42,-1.45,4.7),aR=(.42,-1.45,4.7)))),livefx=[GUP()],**LMP(20))),
 ('For somebody',toys(K('mcu','toyman',az=10,h=.0,move='push',lens=42),dict(toyman=P((-.2,-1.2),-.35,'gentle',look=(-2.6,-4,6.2),talk='warm',yak=(0,1))),**LMP(20))),post=.5)
B('d13',('',ice(KA((-.6,-12.4,4.4),(-.6,-11.4,4.4),(-.6,-1,4.6),None,26),dict(boy=P((-3.3,-1.6),H2-.12,'confused',look=(2,-1.6,4.4))),livefx=[pengu((2.3,-1.6),-H2+.25,.05,1.05),GUP()],**IC)),
 ('Nobody ever',ice(KA((2.4,-15.0,8.6),(2.0,-16.4,9.6),(-.4,1,2.6),None,25),dict(boy=P((-1.6,-1.6),0,'nervous',look=(4,-4,4))),livefx=[GUP()]+[pengu((x,y),math.atan2(-1.6-x,-(-1.6-y)),.05,1.+.06*(i%3),do='flap' if i%4==1 else None) for i,(x,y) in enumerate(((2.8,-1.4),(-5.8,-2.6),(1.4,3.0),(-4.4,2.6),(5.8,1.4),(-8.8,1.0),(4.6,-5.2),(-3.4,-6.2),(-7.6,-5.8),(8.4,-2.4),(-1.2,6.2),(6.6,5.6)))],**IC)),post=.75)
B('d14',*pop_(2,'unimpressed','smile',m0=''),*[(w,c) for w,c in [('And Walter',pop_(3,'tired','smile',(3.0,-5.6))[0][1])]],(.86,pop_(3,'tired','smile',(3.0,-5.6))[1][1]),post=.55)
SHF=[put('bell',(-5.6,7.6),3.98,(0,0,0),1.6),put('tin',(-7.6,7.4),4.5,(0,0,14),1.25),put('pup10',(-6.7,7.5),3.95,(0,0,0),.85)]
B('d15',('',den(K('ms','boy',az=12,h=.1,move='push',lens=34),dict(boy=P((-4.6,2.4),.1,'proud',look=(-4,-2,5),hold=[('bell','L','main',(0,0,0),1.1),('tin','R','main',(0,0,0),.95)],p=A_(aL=(-.95,-1.3,6.0),aR=(.95,-1.3,5.6)))),livefx=[GUP()],**NIG(20,30))),
 ('Your shelf',den(KA((-4.2,.2,6.4),(-5.0,1.6,6.1),(-6.6,8,4.9),None,34),{},livefx=SHF,**NIG(20,30))),
 ("You're the most",den(D_HERO(),dict(boy=P((6.4,-6.4),-.4,'proud',g='hips',look=(2,-12,9))),livefx=[bdoor(),GUP()],**NIG(20,31))),
 ('You feel',den(KA((-3.4,-11.0,1.6),(-3.0,-10.4,1.5),(3.0,-4.4,7.6),None,20),dict(boy=P((2.6,-4.6),-.4,'smug',sc=1.42,g='hips',look=(-2,-12,6))),livefx=[bdoor()],**NIG(20,31))),post=.7)
from shots2 import *
START=0; END=T[0]; KEY=set(); HITS=[]
