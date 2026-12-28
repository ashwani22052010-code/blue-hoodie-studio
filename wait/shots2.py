"""The second half of 'wait': the promise, the empty chair, the storm, home."""
from kit import *
from shots import pop_,POPS,shk,old,PUP,APL,BV,MITF,MCAM,BEDB
# ================================================================ e: the promise
CINB=dict(mood='night',clock=(19,50),alone=1)
B('e01',('',den(D_WIDE(),dict(boy=P((2.0,-3.4),-.5,'happy',look=(-2,-9,6),p=A_(aL=(-1.2,-.6,4.6),aR=(1.2,-.6,4.6)))),livefx=[bdoor()],**NIG(19,48))),
 ('Your best friend',cinema(KA((-5.4,4.0,6.4),(-4.4,4.6,6.2),(1.0,10.6,5.4),None,30),dict(best=P((.8,10.4),-.75,'nervous',look=(-6,3,6),hold=[('popc','LR',('main','other'),(0,0,0),1.05)],p=A_(aL=(-.5,-1.4,4.9),aR=(.5,-1.4,4.9)))),**CINB)),
 ('The film starts',den(K('ms','boy',az=-10,h=.2,move='push',lens=34),dict(boy=P((4.4,-4.4),.2,'nervous',look=(4,-9,6),p=A_(aL=(-.55,-1.35,5.6),aR=(.75,-1.3,4.9),kL='relax',kR='fist'))),livefx=[bdoor()],**NIG(19,50))),
 ('You open the door',den(D_THRU(),near('boy','surprised',(4.4,-5.0)),livefx=[bdoor('snow',ramp_(.05,.60))],**NIG(19,50),ok='AWAY')),post=.4)
B('e02',('',snow(N_DOOR(),dict(boy=P((6.8,10.3),0,'curious',look=(3,-4,6))),livefx=[sdoor(1.,1),flk((5,0))],**SN)),
 ('A little station',snow(KA((30,-25,14.),(27,-24,12.5),(-3,9,5.0),None,23),dict(boy=P((6.2,5.6),-1.0,'curious',look=(-10,2,5))),livefx=[sdoor(.9),flk((8,-8),320),fx.smoke((-3,17,19.8),1.,'#AEB9D2')],**SN,wide=1,ok='SMALL AWAY')),
 ('One bench',snow(KA((-3.0,-9.4,6.0),(-4.4,-7.8,5.8),(-13.6,9.0,4.4),None,30),girl(look=(-30,-6,5)),livefx=[flk((-10,0),260)],**SN)),
 ('And a girl',snow(N_GIRL(),girl(look=(-28,-8,5)),livefx=[flk((-16,2),200)],**SN)),post=.5)
BT_=(-13.2,5.0)      # where he stands before the bench
TWO=lambda:KA((-18.6,-5.4,6.2),(-18.0,-4.2,6.0),(-15.4,7.6,5.0),None,31)
B('e03',('',snow(TWO(),{**dict(boy=P(BT_,(-17.4,8.6),'worried',look='rosie',talk='warm',yak=(0,.3))),**girl(look='boy')},livefx=[flk((-14,0),220)],**SN,ok='AWAY HIDE')),
 ('Are you lost',snow(N_GIRL('mcu',az=24),girl('neutral',look=(-12.6,3,7)),livefx=[flk((-16,2),180)],**SN)),
 ('Then what',snow(K('mcu','boy',az=-20,h=.0,move='push',lens=42),dict(boy=P(BT_,-.2,'confused',look=(-15.6,1,5.4))),livefx=[flk((-13,2),180)],**SN)),
 ("She doesn't answer",snow(N_GIRL('ms',az=-10,lens=38),girl('shy',look=(-12.6,3,7)),livefx=[flk((-16,2),180)],**SN)),
 ('She just moves',snow(KA((-13.6,-5.6,4.8),(-13.9,-4.8,4.7),(-15.6,9,4.1),None,33),dict(rosie=P((-15.9,9.1),0,'shy',seat=2.62,legs='tuck',to=(-18.0,9.1),ease='s',look=(-14,-2,5))),livefx=[flk((-14,0),220)],**SN)),post=.7)
B('e04',('',snow(N_BENCH(),{**girl(look='boy'),'boy':P(BB,0,'gentle',seat=2.62,sit=(.02,.42),look='rosie',p=LAP)},livefx=[flk((-14,1),220)],**SN)),
 ('She just needs',snow(KA((-15.4,-9.0,7.4),(-15.8,-10.6,8.2),(-15.8,9,4.4),None,30),{**girl('smile',look=(-20,-8,4)),**bench('gentle',look=(-10,-8,4),p=LAP)},livefx=[flk((-14,-1),280)],**SN)),post=.6)
FID=lambda **k:A_(aL=(-.6,-1.35,4.3),aR=(.7,-1.35,4.3),kL='fist',kR='relax',**k)
B('e05',('',snow(N_BENCH(),{**girl('neutral',look=(-22,-8,5)),**bench('bored',look=(-8,-8,6),p=FID(),k=[(.35,.15,dict(ht=.18)),(.7,.15,dict(ht=-.10))])},livefx=[flk((-14,1),220)],**SN)),
 ('You last',snow(K('mcu','boy',az=16,h=.0,move='push',lens=42),{**bench('nervous',look=(6,5,6),p=FID())},livefx=[flk((-14,1),180)],**SN)),
 ('You think of the film',cinema(KA((0,-6,7.4),(0,-3.6,7.6),(0,19,9.4),None,27),{},mood='night',alone=1)),
 ('You think of the popcorn',cinema(K('ms','best',az=10,h=.0,move='push',lens=36),dict(best=P((.8,10.4),-.2,'sad',look=(-1,2,6),hold=[('popc','LR',('main','other'),(0,0,0),1.05)],p=A_(aL=(-.5,-1.4,5.0),aR=(.5,-1.4,5.0)))),**CINB)),post=.4)
B('e06',('',snow(KA((-10.0,-6.6,6.6),(-10.6,-5.4,6.4),(-15.2,8.2,5.4),None,32),{**girl('surprised',look='boy'),'boy':P((-13.0,6.6),(-9,-6),'happy',look='rosie',p=A_(aL=(-1.0,-.4,4.2),aR=(1.35,-.9,6.3),kR='open',dR=(.1,-.3,1)))},livefx=[flk((-14,0),220)],**SN)),post=.55)
MH=dict(hold=[('mitten','L','main',(0,0,0),1.)],p=A_(aL=(-.40,-1.6,5.3),aR=(.7,-1.0,4.4)))
B('e07',('',snow(N_GIRL('mcu',az=16,amt=.4),girl('neutral',look=(-12.4,1,7.4)),livefx=[flk((-16,2),170)],**SN)),
 ('Then she pulls',snow(K('ms','rosie1',az=16,h=.2,move='push',lens=40),girl('warm','rosie1',look=(-13.0,3,6.6),**MH),livefx=[flk((-16,2),170)],**SN)),
 ('So you don',snow(KA((-9.4,-4.6,6.4),(-10.0,-3.6,6.2),(-15.4,7.8,5.2),None,34),{**girl('gentle','rosie1',look='boy'),'boy':P((-13.0,6.4),(-16,1.8),'embarrassed',look='rosie1',**dict(hold=[('mitten','R','main',(0,0,0),1.)],p=A_(aR=(.40,-1.5,5.0),aL=(-1.0,-.4,4.2))))},livefx=[flk((-14,0),220)],**SN)),post=.9)
B('e08',('',snow(N_DOOR(),dict(boy=P((5.6,5.2),(5,-6),'nervous',look=(6.4,-2,6),k=[(.45,.3,dict(ht=-.12))])),livefx=[sdoor(ramp_(.05,.6)),flk((5,0))],**SN)),
 ('It has never',snow(KA((8.6,.6,6.6),(8.0,.9,6.6),(-7,7.6,4.6),(-9,7.8,4.6),29),{**girl('sad','rosie1',look=(-20,-6,3)),'boy':P((3.0,4.6),(-14,8.0),'worried',look=(-16,9,4.6))},livefx=[sdoor(1.),flk((0,0),260)],**SN,ok='AWAY SMALL HIDE')),post=.7)
SEAT=lambda x:dict(at=(x,1.9),rot=PI_)
def flash(T,s,u,q,t): T.glows.append(((0,16,9),(1.,.55,.18),2.6*max(0,math.sin(t*5.2))**3))
B('e09',('',cinema(KA((0,-11.5,8.2),(0,-10.0,8.0),(0,14,7.0),None,25),{'boy':P((-1.9,5.6),PI_,'amazed',look=(0,18,9)),'best':P((1.9,5.6),PI_,'amazed',look=(0,18,9))},livefx=[flash],mood='night',alone=1,ok='AWAY')),
 ('You laugh so',cinema(KA((.4,14.2,6.6),(.2,13.4,6.5),(0,6.6,5.8),None,32),{'boy':P((-1.8,6.4),PI_-.1,'laughing',look=(0,18,8),loop='laugh'),'best':P((1.8,6.4),PI_+.1,'laughing',look=(0,18,8),hold=[('popc','LR',('main','other'),(0,0,0),1.05)],p=A_(aL=(-.5,-1.4,4.9),aR=(.5,-1.4,4.9)))},livefx=[lambda T,s,u,q,t:[T.P.t.put('pkern_',M_((-1.7+.5*(i%3-1)*w*2,7.7+w*2.4,7.0+w*(2.6+i*.4)-6*w*w),(t*300+i*50,0,0)),1.) for i in range(7) for w in [max(0.,u-.55-i*.05)] if 0<w<1.0]],mood='night',alone=1)),
 ('And when you fall',den(KA((2.6,-1.2,7.4),(3.2,-.6,7.2),(6.4,6.6,3.2),None,33),BEDB(),livefx=[put('cover',(2.7,6.9),3.35)],**NIG(23,20))),
 ('the mitten slips',den(MCAM(),{},livefx=[MITF()],**NIG(23,20))),post=.6)
# ================================================================ f: something is missing
FB=(-5.0,2.2)
B('f01',('',home(H_TABLE(),dict(sister=sis('neutral',look=(-12,1,4)),mother=mum('tired',look=(-9.6,1,4)),boy=P(FB,H2*-1+.35,'confused',look=(-11,3,5))),**HM(8,0))),
 ("You can't say",home(K('mcu','boy',az=-18,h=.0,move='push',lens=42),dict(boy=P(FB,-.45,'confused',look=(-7.5,-3,6.6),k=[(.3,.4,dict(ht=.14))])),**HM(8,0),alone=1)),post=.7)
H_PAN=lambda:KA((-2.6,2.6,7.4),(-3.2,3.2,7.3),(-9.6,8.6,5.8),None,26)
PANS=[put('pan',(-8.9,9.7),4.46,(-90,0,180),1.2),put('pancake',(-8.9,8.2),4.50,(0,0,0),1.)]
def panfire(T,s,u,q,t):
    p=(-8.9,8.2,4.7); [fx.flame(T,(p[0]+dx,p[1]-.2,p[2]+.55*h),h,k) for dx,h,k in((0,.95+.12*math.sin(t*9),1.3),(.38,.62,4.1),(-.38,.58,2.2))]; T.glows.append(((p[0],p[1],p[2]+.6),(1.,.55,.2),1.2))
    for i in range(7): k=(t*.5+i/7)%1; fx.puff(T,(p[0]+.2*math.sin(i*2),p[1],p[2]+1.3+3.*k),.3+.7*k,'#6E6A70',.5*(1-k),i)
B('f02',('',home(KA((-7.6,4.2,7.4),(-7.9,5.0,7.2),(-9.6,10.4,5.0),None,32),{},**HM(8,1),alone=1)),
 ('Dad is making',home(H_PAN(),dict(father=P((-10.8,7.6),2.45,'proud',look=(-4,3,6.4),hold=[('spatula','R','main',(180,0,0),1.)],p=A_(aR=(.9,-1.45,5.8),aL=(-1.1,-.5,4.4),kL='fist'))),livefx=PANS,**HM(8,1),alone=1)),
 ('The pancakes are',home(H_PAN(),dict(father=P((-11.0,7.4),2.0,'shocked',look=(-8,9,6),p=A_(aL=(-1.3,-.9,6.2),aR=(1.3,-.9,6.2),kL='open',kR='open'))),livefx=PANS+[panfire],**HM(8,1),alone=1)),post=.6)
SCH=lambda h='L':dict(hold=[('scarfh',h,'main',(0,0,0),1.)])
B('f03',('',home(KA((-13.2,-8.4,6.0),(-13.0,-7.0,5.8),(-12.6,3,4.9),None,33),dict(sister=sis('curious',look=(-10,2,6),**SCH(),p=A_(aL=(-1.25,-1.1,8.1),aR=(.9,-1.4,4.4))),mother=mum('neutral',look='sister')),**HM(8,4))),
 ('Mom turns',home(K('ms','mother',az=8,h=.2,move='push',lens=36),dict(mother=mum('thinking',look=(-9.2,1.4,5.2),**SCH(),p=A_(aL=(-.55,-1.5,6.5),aR=(.6,-1.5,4.9)))),**HM(8,4),alone=1)),
 ("I don't know",home(K('mcu','mother',az=-12,h=.0,move='push',lens=42),dict(mother=mum('worried',look=(-10.6,-1,6.0))),**HM(8,4),alone=1)),post=.75)
B('f04',('',study(S_PIC(),{},livefx=[NL],mood='cold',clock=(8,30),alone=1)),
 ("There's a chair",study(S_CHAIR(),{},livefx=GONE,mood='cold',clock=(8,30),alone=1)),post=.8)
B('f05',('',study(KA((6.8,-8.8,6.6),(6.2,-7.6,6.5),(.4,-1.6,5.8),None,32),dict(boy=P((.4,-2.4),.55,'thoughtful',look=(3.4,1.4,4.8),p=A_(aL=(-.50,-1.42,6.02),kL='chin',dL=(.42,.02,.9),aR=(1.0,-.4,4.2)))),livefx=GONE,mood='cold',clock=(8,31),alone=1)),
 ('It smells',home(KA((-7.0,5.0,6.6),(-7.8,6.2,6.2),(-9.9,10.4,4.8),None,34),{},**HM(8,40),alone=1)),post=.7)
B('f06',('',den(K('ms','boy',az=10,h=.1,move='push',lens=34),dict(boy=P((6.2,-6.4),-.3,'confused',look=(3,-12,7),p=A_(aL=(-1.35,-.8,5.2),aR=(1.35,-.8,5.2),kL='open',kR='open',dL=(-.7,-.6,.2),dR=(.7,-.6,.2)),k=[])),livefx=[bdoor(),GUP()],**NIG(20,0))),
 ('You put on',den(K('mcu','boy',az=-10,h=.0,move='push',lens=42),dict(boy=P((6.2,-6.4),-.3,'determined',look=(4,-12,8),p=A_(aL=(-1.12,-.75,7.9),aR=(1.12,-.75,7.9),kL='grip',kR='grip',dL=(.4,-.2,.8),dR=(-.4,-.2,.8)))),livefx=[bdoor(),GON()],**NIG(20,0))),post=.35)
B('f07',('',dune(KA((8.6,-9.4,4.6),(8.2,-8.4,4.6),(5.4,5,5.0),None,29),dict(boy=P((10.6,4.4),-H2+.3,'tired',look=(6.6,5.4,6.4),**APL(5.8,-.4,-1.6)),trader=P((8.0,10.4),(10,4),'happy',look='boy')),livefx=[camel_(CA),camel_((-2.6,11.0),-.1,0,1.0),GUP()],**DU)),
 ('The astronaut',orb(KA((-1.6,-8.8,7.0),(-1.0,-8.4,7.0),(1.4,1.6,6.9),None,27),dict(astro=P((3.0,2.2),-H2+.45,'content',z=1.6,noblob=1,look=(0,-2,7),p=A_(aL=(-1.6,-.9,5.6),aR=(1.6,-.9,5.6),kL='grip',kR='grip'),hold=[('driver_','L','main',(20,0,0),1.),('driver_','R','main',(20,0,0),1.)]),boy=P((-.55,1.5),H2-.35,'tired',z=1.45,noblob=1,look='astro',p=A_(aR=(.42,-1.72,7.15),kR='point',dR=(.05,-1,.05),aL=(-1.2,-.5,4.6)))),livefx=[GUP()],**OB)),
 ('Walter',pop_(1,'tired','tired')[1][1]),(.80,pop_(2,'tired','tired')[1][1]),(.90,pop_(3,'tired','sleepy',(3.0,-5.6))[1][1]),post=.5)
B('f08',('',study(KA((8.4,-10.8,6.6),(7.4,-10.6,6.4),(-6.0,-2.6,5.0),None,24),dict(boy=W((-10.6,-4.6),(-6.6,-7.0),'tired',look=(-3,-8,5)),grandpa=da('sad')),livefx=GONE+[GUP()],**COLD(21,0))),
 ('And your grandpa',study(KA((4.4,-6.4,6.2),(3.4,-5.0,6.0),(-2.6,1.4,5.0),None,34),dict(grandpa=da('sad',look=(3.4,1.4,4.6))),livefx=GONE,**COLD(21,1))),post=.8)
# ================================================================ g: the last door
G_=lambda f,**k:dict(boy=P((6.4,-6.6),-.4,f,**k))
B('g01',('',den(D_HERO(),G_('determined',g='hips',look=(3,-11,8)),livefx=[bdoor(),GUP(),ROPE],**NIG(21,15))),
 ('Goggles',den(K('mcu','boy',az=-6,h=.0,move='push',lens=42),G_('confident',look=(4,-12,8),p=A_(aL=(-1.12,-.75,7.9),aR=(1.12,-.75,7.9),kL='grip',kR='grip',dL=(.4,-.2,.8),dR=(-.4,-.2,.8))),livefx=[bdoor(),GON(),ROPE],**NIG(21,15))),
 ('Rope',den(KA((4.2,-12.0,6.2),(4.6,-11.6,6.2),(6.4,-6.4,6.0),(6.5,-6.4,6.1),30),G_('smirk',hold=[('ropecoil','R','main',(0,0,0),.50)],p=A_(aL=(-1.15,-.38,4.30),kL='fist',aR=(1.45,-1.0,5.3)),look=(7,-12,6)),livefx=[bdoor(),GON()],**NIG(21,15),ok='CUT HIDE')),
 ('Maybe a',den(D_SIDE(),at_door('boy','excited',look=(9,-3,8)),livefx=[bdoor(),GON(),ROPE],glows=[((9.6,-7,1.),(1.,.45,.12),1.1)],**NIG(21,16),ok='AWAY CUT')),post=.55)
B('g02',('',study(KA((-3.6,-9.0,4.4),(-4.4,-8.4,4.4),(-12.6,-4.8,5.4),(-12.2,-4.8,5.4),30),dict(boy=P((-12.3,-4.6),H2,'hyped',p=A_(aL=(-1.6,-.9,6.6),aR=(1.7,-.6,5.6),kL='fist',kR='open',fL=(-.6,-.8,0),fR=(.6,.6,0)),look=(-3,-6,6),k=[(.62,.2,'f:confused')])),livefx=[gdoor(ramp_(.0,.34)),GON(),ROPE],**COLD(21,16))),
 ('your own',study(S_DOOR(),dict(boy=P((-10.4,-4.6),H2,'unimpressed',look=(0,-2,5),p=A_(aL=(-1.0,-.3,3.9),aR=(1.0,-.3,3.9)))),livefx=[gdoor(1.),*GONE,GUP(),ROPE],**COLD(21,16))),pre=.12,post=.8)
blink_=lambda q,t:max(0.,min(1.,1.6*abs(math.sin(q*math.pi*2))-.2))
B('g03',('',study(KA((-5.6,-9.4,5.8),(-5.9,-8.8,5.8),(-12.4,-4.8,5.8),None,31),dict(boy=P((-13.9,-4.7),H2,'annoyed',look=(-4,-7,6))),livefx=[gdoor(lambda q,t:max(0.,min(1.,1.5*abs(math.cos(q*math.pi))-.25)),1),GUP()],**COLD(21,17),ok='HIDE WALL')),
 ('Living room',study(KA((-5.6,-9.4,5.8),(-5.9,-8.8,5.8),(-12.4,-4.8,5.8),None,31),dict(boy=P((-12.6,-4.7),H2,'grumpy',look=(-4,-7,6),p=A_(aL=(-1.0,-.4,4.2),aR=(1.0,-.4,4.2)))),livefx=[gdoor(1.),GUP()],**COLD(21,17))),
 ('You kick',den(KA((1.6,-12.2,4.6),(2.2,-12.0,4.6),(8.0,-7.4,5.0),None,20),dict(boy=P((7.6,-8.0),H2-.2,'furious',look=(10,-7.6,3),p=A_(aL=(-1.35,-.4,5.4),aR=(1.35,-.2,5.4),kL='fist',kR='fist',fR=(.45,-1.6,1.5),uR=.6),k=[(.35,.12,dict(cp=-.12))])),livefx=[bdoor('living',0.),GUP()],**NIG(21,17),ok='AWAY')),
 (.80,study(KA((-5.9,3.0,7.0),(-6.4,2.2,7.0),(-10.8,-4.4,6.4),(-10.8,-4.4,6.5),30),dict(boy=P((-10.9,-4.3),(-7.4,.6),'annoyed',look=(-7,-1,8),p=A_(aL=(-1.45,-.9,4.9),aR=(1.45,-.9,4.9),kL='open',kR='open',dL=(-.7,-.6,.1),dR=(.7,-.6,.1),eL=(-1,.4,-.6),eR=(1,.4,-.6)))),livefx=[gdoor(.85),GUP(),ROPE],**COLD(21,17))),post=.5)
B('g04',('',study(K('mcu','boy',az=-14,h=.0,move='push',lens=44),dict(boy=P((-7.2,-3.6),(-2,2),'surprised',look=(-3,2,5.6))),livefx=[GUP()],**COLD(21,17))),
 ('Grandpa. Alone',study(S_THREE(),dict(grandpa=da('sad')),livefx=GONE,**COLD(21,17))),
 ('With a chess',study(KA((-1.0,-7.6,7.6),(-.8,-6.4,7.3),(-1.2,1.4,4.4),(-.6,1.4,4.2),30),dict(grandpa=da('sad')),livefx=GONE,**COLD(21,17),ok='CUT HIDE AWAY')),post=.9)
B('g05',('',study(KA((3.0,-9.4,6.2),(2.2,-8.6,6.0),(-3.6,-.6,5.4),None,29),dict(grandpa=da('neutral',look='boy'),boy=P((-4.6,-4.6),(-3.2,.4),'worried',look='grandpa',talk='warm',yak=(0,.9))),livefx=GONE+[GUP()],**COLD(21,18),ok='AWAY')),
 ('He looks at',study(GPA(amt=.4),dict(grandpa=da('sad',look=(3.4,1.4,5.0))),livefx=GONE,**COLD(21,18))),
 ("I don't know",study(S_CHAIR(),{},livefx=GONE,**COLD(21,18))),
 ('But I set',study(KA((5.4,-3.4,6.4),(4.8,-3.0,6.2),(-1.4,1.4,5.0),(-1.3,1.4,5.0),29),dict(grandpa=da('gentle',take=[dict(th='kingw',hand='L',grip='main',world=1,s=.8,own=0,keys=[(0,(-1.3,.5,5.3),(0,0,0)),(.62,(-.995,1.54,3.79),(0,0,0))],on=(0,.74))])),livefx=[put('chessm',(0,1.4),3.6,(0,0,0),.98)],**COLD(21,18))),
 ('Every single',study(K('mcu','boy',az=-14,h=.0,move='push',lens=44,amt=.4),dict(boy=P((-4.6,-4.6),(-3.2,.4),'worried',look=(-3,1,5.6))),livefx=[GUP()],**COLD(21,18))),post=1.1)
B('g06',('',study(S_WIDE(),dict(grandpa=da('surprised',look='boy',k=[(.5,.3,'f:gentle')]),boy=bs('gentle',sit=(.0,.40),p=A_(aL=(-.8,-1.4,4.4),aR=(.8,-1.4,4.4),kL='relax',kR='relax'))),livefx=[CB,NL,GUP()],**COLD(21,20))),
 ("It's the first",study(K('mcu','boy',az=36,h=.0,move='push',lens=42),dict(boy=bs('embarrassed',look=(0,.6,4.4))),livefx=[CB,GUP()],**COLD(21,20))),post=.7)
MT=lambda s=1.05:put('mitten',(-.1,1.2),4.02,(-90,0,30),s)
B('g07',('',study(GPA(az=-46),dict(grandpa=da('shy',look=(3,.4,5.6),talk='warm',yak=(0,1))),livefx=[CB],**COLD(21,24))),
 ('And he puts',study(KA((.8,-3.4,7.2),(.6,-2.7,6.8),(-.3,1.3,4.1),None,38),dict(grandpa=da('gentle',take=[dict(th='mitten',hand='L',grip='flat',world=1,s=1.05,own=0,yaw=0,keys=[(0,(-1.7,.6,5.0),(-90,0,30)),(.55,(-.25,1.15,4.02),(-90,0,30))],on=(0,.66))])),**COLD(21,24),ok='CUT HIDE AWAY')),
 ('A red one',study(KA((.5,-1.9,6.3),(.35,-1.3,5.9),(-.15,1.2,4.0),None,46),{},livefx=[MT()],**COLD(21,24))),post=1.0)
MEMK=dict(grade='memory',alone=1,mood='night',fog=dict(c='#8FA3C8',d=.010,z0=12.,h=30.))
B('g08',('',study(GPA('mcu',az=-50,amt=.4),dict(grandpa=da('nostalgic',look=(-.2,1.2,4.2))),livefx=[MT()],**COLD(21,25))),
 ('Next to the',snow(KA((-52.0,-17.6,2.6),(-51.6,-16.4,2.4),(-49.6,-7.0,1.4),None,31),dict(lampboy=P((-49.6,-7.4),.25,'curious',z=TZ,look=(-50,-9,1.6),hold=[('mitten','L','main',(0,0,0),1.),('lantern','R','main',(0,0,0),.8)],p=A_(aL=(-.40,-1.4,4.9),aR=(1.15,-.8,5.4)))),livefx=[flk((-49,-9),260)],glows=[((-48.2,-8.4,2.4),(1.,.7,.3),1.6)],**MEMK)),
 ('I looked for the girl',snow(KA((-50.0,-19.0,3.6),(-49.0,-20.0,4.6),(-47.0,-7.0,1.8),None,27),dict(lampboy=W((-52.0,-7.4),(-46.0,-7.4),'worried',z=TZ,look=(-40,-10,3),hold=[('lantern','R','main',(0,0,0),.8)],p=dict(aR=(1.1,-.9,6.2)))),livefx=[flk((-48,-10),300)],glows=[((-47.,-8.6,3.0),(1.,.7,.3),1.6)],**MEMK)),
 ('I looked for fifty',study(KA((1.2,-10.6,5.8),(.9,-9.6,5.6),(-.1,1.3,4.8),None,27),dict(grandpa=da('sad',look=(0,1.2,4.0)),boy=bs('worried',look=(0,1.2,4.0))),livefx=[MT(),GUP()],**COLD(21,26))),
 (.90,study(GPA('cu',az=-46),dict(grandpa=da('tearful',look=(1.2,.6,4.9))),**COLD(21,26))),post=1.2)
B('g09',('',study(K('cu','boy',az=20,h=.0,move='push',lens=50,amt=.5),dict(boy=bs('shocked',look=(-.2,1.2,4.1))),livefx=[GUP()],**COLD(21,26))),pre=.3,post=1.1)
MEM=lambda **k:dict(grade='memory',alone=1,**k)
B('g10',('',home(KA((-7.0,5.0,6.6),(-7.8,6.2,6.2),(-9.9,10.4,4.8),None,34),{},livefx=[POT,steam()],**MEM(clock=(16,0)))),
 ('The scarf',home(KA((-13.2,-8.4,6.0),(-13.0,-6.4,5.8),(-13.0,3,5.1),None,38),dict(sister=sis('happy',look=(-12.6,-2,6),**SCH(),p=A_(aL=(-1.25,-1.1,8.1),aR=(.9,-1.4,4.4)))),**MEM(clock=(8,4)))),
 ('The chair',study(S_CHAIR(),{},livefx=GONE,**COLD(21,26))),
 ('Grandma. The',den(K('mcu','grandma',az=-30,h=.0,move='push',lens=46,amt=.4),dict(grandma=P((6.6,-7.2),-H2,'loving',look=(3.6,-8.2,6.8))),livefx=[bdoor()],**MEM(clock=(15,40)))),
 ('The word is',study(K('mcu','boy',az=24,h=.0,move='push',lens=46,amt=.4),dict(boy=bs('tearful',look=(-1,-.6,6.0))),livefx=[GUP()],**COLD(21,27))),
 ('And you told',snow(N_GIRL('cu',k='rosie1',az=14,lens=48,amt=.4),girl('sad','rosie1',look=(-14.6,0,7)),livefx=[flk((-16,2),150)],mood='night',grade='memory',alone=1)),post=1.2)
# ================================================================ h: nobody can choose a door
B('h01',('',den(D_WIDE(),dict(boy=W((8.4,-6.6),(1.4,2.2),'panicked','run',look=(3,8,3))),livefx=[bdoor('living',.9)],**NIG(21,28),ok='AWAY')),
 ('And there it',den(KA((-1.9,4.0,5.0),(-1.9,4.8,4.2),(-1.8,8.8,.5),None,36),{},livefx=[put('mitten',(-1.9,8.6),.14,(-90,0,30),1.25)],**NIG(21,28))),
 ('The other',den(K('mcu','boy',az=10,h=.1,move='push',lens=42),dict(boy=P((5.2,.6),-.2,'tearful',look=(4.8,-1.4,5.6),hold=[('mitten','L','main',(0,0,0),1.05)],p=A_(aL=(-.45,-1.4,5.7),aR=(.45,-1.4,5.2),kR='cup'))),**NIG(21,28))),post=.5)
RUSH=lambda f='panicked':at_door('boy',f,look=(9,-3,7),shake=.6)
B('h02',('',den(D_KNOB(),at_door('boy','panicked'),livefx=[bdoor('walter')],**NIG(21,29),ok='AWAY CUT HIDE NONE WALL SMALL')),
 ('You think of snow',den(K('mcu','boy',az=-24,h=.0,move='push',lens=44,amt=.4),dict(boy=P((6.9,-7.5),.5,'concentrating',shake=.6,look=(8,-12,9),p=A_(aL=(-.95,-.75,7.9),aR=(.95,-.75,7.9),kL='flat',kR='flat',dL=(.2,.1,1),dR=(-.2,.1,1)))),livefx=[bdoor('walter')],**NIG(21,29))),
 ('You open the door',pick(KA((-1.0,-10.2,6.0),(-1.6,-9.9,6.0),(-7.4,-4.3,5.4),None,25),dict(boy=P((-9.9,-5.4),H2,'shocked',look=(0,-5,6)),walter=P((-5.0,-2.4),(-9.6,-5.6),'happy',look='boy',**JH)),livefx=[pdoor(ramp_(-.3,.35),1)],**PK)),post=.8)
B('h03',('',pick(KA((-1.0,-8.2,6.2),(-1.6,-7.9,6.2),(-8.6,-5.3,5.9),None,34),dict(boy=P((-9.7,-5.4),H2,'furious',look=(-1,-7,6),yak=(0,1),talk='lively')),livefx=[pdoor(ramp_(.6,1.,1.,.2),1)],**PK,ok='WALL')),
 ('You close it',den(D_THRU(),near('boy','panicked',(4.6,-5.0)),livefx=[bdoor('walter',ramp_(.0,.8,1.,0.))],**NIG(21,30),ok='AWAY')),
 ('You open it',den(D_THRU(),near('boy','panicked',(4.6,-5.0)),livefx=[bdoor('sand',ramp_(.0,.6))],**NIG(21,30),ok='AWAY')),
 ('The camel',dune(KA((9.4,-2.6,6.9),(9.2,-2.4,6.9),(5.0,5.4,6.3),None,42),{},livefx=[camel_(CA)],**DU)),
 ('The penguin. Close',ice(KA((-1.0,-6.6,4.4),(-1.0,-6.4,4.4),(.2,-1.4,4.5),None,32),{},livefx=[pengu((.2,-1.4),-.2,.05,1.05)],**IC)),
 (.80,den(D_THRU(),near('boy','furious',(4.6,-5.0)),livefx=[bdoor('ice',lambda q,t:max(0.,min(1.,1.6*abs(math.sin(q*math.pi*1.5))-.1)))],**NIG(21,30),ok='AWAY')),
 (.90,ice(KA((-1.0,-6.6,4.4),(-1.0,-6.2,4.4),(.2,-1.4,5.0),None,42),{},livefx=[pengu((.2,-1.4),-.2,.05,1.05,do='flap')],**IC)),post=.5)
FLR=(8.75,-7.1)
flo=lambda f='crying',**k:P(FLR,-H2,f,**{**dict(seat=.62,legs='tuck',look=(6,-7,1.6),p=A_(cp=.30,aL=(-.55,-1.55,3.6),aR=(.55,-1.55,3.6),kL='relax',kR='relax')),**k})
B('h04',('',den(KA((-2.6,-8.4,6.8),(-1.6,-8.2,6.4),(9.0,-7.1,4.4),None,30),dict(boy=P((8.6,-7.1),-H2,'sad',look=(4,-7.4,3),k=[(.4,.3,'f:tearful')])),livefx=[bdoor()],**NIG(21,40))),
 ('And you slide',den(KA((1.4,-9.6,4.4),(2.4,-9.2,4.0),(8.6,-7.1,3.4),None,26),dict(boy=flo('crying')),livefx=[bdoor()],**NIG(21,41))),post=1.1)
GH=(5.9,-6.1)
B('h05',('',den(KA((1.6,-11.6,5.6),(2.2,-11.4,5.4),(7.4,-6.8,4.8),None,22),dict(boy=flo('tearful',look='grandpa'),grandpa=P(GH,(8.6,-7.1),'gentle',look='boy',p=dict(cp=.42,aL=(-1.0,-.4,4.4)),touch=[dict(hand='R',who='boy',at='shoulder',on=(.0,1))])),livefx=[bdoor()],**NIG(21,42),ok='AWAY')),
 ('Grandpa has come',den(KA((8.2,-12.2,5.4),(7.8,-11.8,5.4),(6.0,-6.2,5.9),None,31),dict(grandpa=P(GH,.55,'warm',look=(7.8,-9.4,4.2),pant=1)),livefx=[bdoor()],**NIG(21,42))),post=.5)
B('h06',('',den(KA((8.0,-12.2,5.9),(7.8,-11.6,5.9),(5.9,-6.1,6.3),None,42),dict(grandpa=P(GH,.45,'gentle',look=(7.6,-9.8,4.9))),livefx=[bdoor()],**NIG(21,42))),
 ('Not even for',home(KA((-9.6,-10.2,6.6),(-9.8,-9.4,6.4),(-10.8,2.6,4.9),None,27),dict(grandpa=P((-13.2,3.9),.0,'determined',seat=2.65,look=(-9.0,1,4.4),p=A_(cp=.30,ct=-.3,aL=(-.9,-1.6,4.4),aR=(1.35,-2.3,4.9),kR='open')),father=P((-9,3.9),0,'confused',seat=2.65,look='grandpa')),livefx=[put('saltp',(-8.4,.6),3.98,(0,0,0),1.5),put('bowls',(-13.0,1.6),4.0,(0,0,0),1.3),put('bowls',(-9.4,1.7),4.0,(0,0,0),1.3)],mood='day',clock=(13,0),grade='memory')),post=.6)
HAND=(9.62,-6.3,6.6)
gp_door=lambda f='determined',**k:P((7.1,-5.5),H2+.15,f,**{**dict(look=(10,-6.6,7),p=A_(aL=(-.72,-1.95,6.35),kL='open',dL=(.1,-.45,1),aR=(1.0,-.4,4.2))),**k})
B('h07',('',den(KA((2.0,-12.2,6.0),(2.8,-12.0,6.0),(6.6,-5.6,5.6),None,25),dict(grandpa=gp_door(),boy=P((3.4,-4.4),(8,-6),'tearful',look='grandpa')),livefx=[bdoor()],**NIG(21,43),ok='AWAY')),
 ('And he says',den(KA((9.4,-.2,7.0),(9.1,-.8,6.9),(7.4,-5.6,6.4),None,31),dict(grandpa=gp_door('nostalgic',look=(9.2,-3.4,6.2))),livefx=[bdoor()],**NIG(21,43))),
 ('I need you',den(KA((9.3,-.8,7.0),(9.0,-1.3,6.9),(7.1,-5.6,6.7),None,42),dict(grandpa=gp_door('tearful',look=(8.6,-3.2,6.4))),livefx=[bdoor()],**NIG(21,43),ok='CUT')),
 ('Find her',den(K('mcu','boy',az=-22,h=.0,move='push',lens=44),dict(boy=P((3.4,-4.4),.6,'tearful',look=(8,-9,7.4),k=[(.3,.4,'f:determined')])),livefx=[bdoor()],**NIG(21,43))),post=1.0)
B('h08',('',den(KA((4.4,-9.6,6.6),(5.6,-9.0,6.8),(10,-7.0,7.0),None,38),{},livefx=[bdoor('storm',0.,ramp_(.05,.85))],**NIG(21,44),ok='WALL')),
 ('The handle',den(KA((5.4,-11.4,5.6),(5.8,-11.2,5.5),(9.5,-8.9,4.9),None,46),{},livefx=[bdoor('storm',ramp_(.7,1.5,0,.6),1.)],**NIG(21,44),ok='WALL')),
 ("And there's snow",den(KA((-5.4,-10.4,6.1),(-4.4,-10.0,6.0),(8.6,-6.6,5.2),None,24),{'boy':P((5.2,-8.6),(10,-7),'determined',look=(10,-7,5.5)),'grandpa':P((5.0,-3.4),(10,-7),'worried',look=(10,-7,5.5))},livefx=[bdoor('storm',ramp_(-.2,.35),1.),GUP(),snowfall((7.4,-7.4),130,3.4,9.,.4,5,.5)],**NIG(21,44),ok='AWAY')),post=.7)
# ================================================================ i: the storm
SW=dict(shake=.4)
COV=A_(cp=.20,aL=(-.35,-1.35,7.4),dL=(.9,-.2,.3),kL='flat',aR=(1.2,-.5,4.8),kR='fist')
B('i01',('',snow(KA((-14.6,-6.4,5.6),(-15.2,-4.8,5.4),(-15.7,9,4.6),None,30),{},livefx=[blow(420,(-14,2))],**ST)),pre=.6,post=1.0)
B('i02',('',snow(KA((-8.4,-6.4,5.8),(-9.0,-5.4,5.7),(-13.6,6.4,5.4),None,31),dict(boy=P((-13.2,4.8),.5,'panicked',look=(-6,-4,6),p=COV,**SW)),livefx=[blow(420,(-12,0)),GUP()],**ST)),
 ('But there are',snow(KA((-30.0,-3.6,4.6),(-31.4,-3.0,4.2),(-35.0,2.6,.2),None,33),{},livefx=[prints((-27.0,2.2),(-43.0,1.8),20,.12),blow(300,(-34,0))],**ST)),
 ('They follow',snow(KA((-34.0,-1.8,5.8),(-35.6,-2.0,5.6),(-64,-7.0,1.0),None,25),dict(boy=dict(W((-41.5,-2.0),(-46.0,-6.0),'worried',z=-1.0,look=(-70,-7,1)),**SW)),livefx=[blow(420,(-48,-6)),GUP()],**ST,ok='AWAY SMALL')),post=.6)
B('i03',('',snow(KA((-65.4,-15.0,2.6),(-65.8,-14.6,2.5),(-57.4,-7.2,1.2),None,30),dict(rosie1=dict(W((-55.6,-7.4),(-58.8,-7.4),'sad',z=TZ,look=(-64,-9,0),p=A_(cp=.24,aL=(-.45,-1.1,5.0),aR=(.45,-1.1,5.0),kL='fist',kR='fist')),**SW)),livefx=[blow(420,(-56,-10,-2))],**ST)),
 ('And nobody told',snow(KA((-96.,-24,3.4),(-94.,-23,3.2),(-118,-7,3.6),(-114,-7,3.6),30),{},livefx=[train(lambda q:-122+13*q),blow(300,(-104,-14,-2))],**ST)),post=.7)
BE=lambda z=6.6:dict(hold=[('bell','R','main',(0,0,0),1.1)],p=A_(aR=(1.1,-.9,z),aL=(-1.1,-.6,5.0),kL='fist'))
B('i04',('',snow(K('ms','boy',az=-14,h=.1,move='hand',lens=34),dict(boy=P((-51,-7.4),-1.0,'shout',z=TZ,look=(-60,-13,3),p=A_(aL=(-1.05,-.95,6.3),aR=(1.05,-.95,6.3),kL='open',kR='open',dL=(.15,-.75,.65),dR=(-.15,-.75,.65)),**SW)),livefx=[blow(420,(-50,-11,-2)),GUP()],**ST)),
 ('You reach into',snow(K('ms','boy',az=12,h=.1,move='push',lens=38),dict(boy=P((-51,-7.4),-.6,'determined',z=TZ,look=(-51.6,-9.4,3),hold=[('bell','R','main',(0,0,0),1.1)],p=A_(aR=(.55,-1.4,5.0),aL=(-.5,-1.4,4.8),kL='cup'),**SW)),livefx=[blow(380,(-50,-11,-2)),GUP()],**ST)),
 ('You ring it',snow(KA((-55.6,-17.0,2.0),(-55.0,-16.4,2.0),(-51,-7.4,3.4),None,28),dict(boy=P((-51,-7.4),-.7,'shout',z=TZ,look=(-62,-11,3),**{**BE(8.2),**dict(k=[(i/9+.02,.09,dict(aR=(1.1+.34*(-1)**i,-.9,8.2))) for i in range(8)])},**SW)),livefx=[blow(420,(-50,-11,-2)),GUP()],**ST)),post=.6)
B('i05',('',snow(K('mcu','boy',az=8,h=.0,move='push',lens=42),dict(boy=P((-51,-7.4),-.8,'surprised',z=TZ,look=(-60,-12,2.4),**SW)),livefx=[blow(380,(-50,-11,-2)),GUP()],**ST)),
 ('is that a',snow(KA((-57.0,-16.8,.9),(-57.4,-15.6,.9),(-62.0,-6.6,.8),None,34),kid('confused',at=(-62.4,-6.0),look=(-54,-12,2)),livefx=[put('drift',(-62.0,-8.2),-3.0,(0,0,0),1.0),blow(380,(-60,-11,-2))],**ST,ok='HIDE')),pre=.25,post=.9)
TWOK=lambda:KA((TX_+3.4,TY-12.6,1.9),(TX_+2.6,TY-11.2,1.8),(TX_+.1,TY,1.1),None,33)
B('i06',('',snow(KA((TX_+4.4,TY-13.0,2.2),(TX_+3.8,TY-12.4,2.2),(TX_+.9,TY,1.9),None,27),{**kid('surprised',look='boy'),'boy':P((TX_+3.2,TY-.4),-H2-.0,'worried',z=TZ,look='rosie1',p=A_(cp=.2,aL=(-1.2,-.9,4.6),aR=(1.2,-.9,4.6),kL='open',kR='open'))},livefx=[DRF,BZ(),GUP()],**ST)),
 ('You give her the tea',snow(K('ms','rosie1',az=14,h=.2,move='push',lens=38),kid('warm',look=(TX_-1,TY-3,.6),hold=[('cup','LR',('main','main'),(0,0,0),.95)],p=A_(aL=(-.35,-1.35,5.2),aR=(.35,-1.35,5.2))),livefx=[DRF,BZ(n=260),fx.smoke((TX_-1.5,TY-1.9,1.3),.3,'#F6F8FC',7,2.4,.35,.6,(.3,0))],**ST)),
 ('You give her the doll',snow(K('ms','rosie1',az=-10,h=.2,move='push',lens=38),kid('happy',look=(TX_-1.4,TY-3,1.0),hold=[('pup10','LR',('main','other'),(0,0,0),.60)],p=A_(aL=(-.42,-1.8,3.4),aR=(.42,-1.8,3.4))),livefx=[DRF,BZ(n=260)],**ST)),
 ('You give her the mitten',snow(TWOK(),{**kid('neutral','rosie',look='boy'),**kboy('embarrassed',look='rosie',p=A_(aL=(-1.0,-1.4,4.7),kL='open',dL=(-.5,-.8,.1),aR=(.9,-1.2,4.2)))},livefx=[DRF,BZ(),GUP()],**ST)),post=.6)
B('i07',('',snow(K('mcu','rosie',az=22,h=.1,move='push',lens=46,amt=.35),kid('worried','rosie',look=(TX_+1.6,TY-3.2,2.2)),livefx=[DRF,BZ(n=240)],**ST)),pre=.2,post=.7)
B('i08',('',snow(K('mcu','boy',az=-20,h=.0,move='push',lens=44,amt=.35),kboy('tearful',look=(TX_-1.4,TY-3.0,1.4)),livefx=[DRF,BZ(n=240),GUP()],**ST)),post=.9)
B('i09',('',snow(K('mcu','rosie',az=10,h=.1,move='push',lens=44),kid('thoughtful','rosie',look=(TX_+.6,TY-4,1.2)),livefx=[DRF,BZ(n=240)],**ST)),
 ('Then she moves',snow(KA((TX_+2.6,TY-13.4,2.2),(TX_+2.0,TY-12.8,2.2),(TX_+.7,TY,1.9),None,27),dict(rosie=P((TX_-.7,TY-.2),0,'shy',z=TZ,seat=.62,legs='tuck',to=(TX_-2.3,TY-.2),ease='s',look=(TX_+1,TY-4,1.4)),boy=P((TX_+3.7,TY-.6),-H2+.5,'surprised',z=TZ,look='rosie')),livefx=[DRF,BZ(),GUP()],**ST)),post=.9)
B('i10',('',snow(TWOK(),{**kid('smile','rosie',at=(TX_-2.0,TY-.2),look=(TX_-3,TY-6,1.6)),**kboy('gentle',look=(TX_+3,TY-6,1.4))},livefx=[DRF,BZ(),GUP()],**ST)),
 ("You don't count",snow(K('mcu','boy',az=6,h=.0,move='push',lens=42),kboy('content',look=(TX_+2,TY-6,2.2)),livefx=[DRF,BZ(n=260),GUP()],**ST)),
 ('You just wait',snow(KA((TX_+1.0,TY-17,4.6),(TX_+.4,TY-20,7.4),(TX_-.2,TY,1.2),(TX_-.2,TY,1.6),29),{**kid('smile','rosie',at=(TX_-1.7,TY-.2),look=(TX_-4,TY-8,1.6)),**kboy('gentle',at=(TX_+1.2,TY-.2),look=(TX_+4,TY-8,1.6))},livefx=[DRF,BZ(n=460),GUP()],**ST)),pre=.3,post=1.6)
RAILS=lambda:KA((TX_+3.0,TY-4.6,-.6),(TX_+2.2,TY-4.4,-.7),(TX_-4,TY+1.4,-1.7),None,34)
def hum(T,s,u,q,t): [T.P.t.put('flake_',M_((TX_-5+i*.8,-5.5+.10*math.sin(i*3),-1.62+.16*abs(math.sin(t*26+i*1.7)))),1.7) for i in range(12)]
B('i11',('',snow(RAILS(),{},livefx=[hum,BZ(n=240)],**ST)),(.62,snow(K('mcu',('rosie','boy'),az=2,h=.2,move='still',lens=36,rel=0,k=1.25),{**kid('surprised','rosie',at=(TX_-1.7,TY-.2),look=(TX_-14,TY-6,1.6)),**kboy('surprised',at=(TX_+1.2,TY-.2),look=(TX_-14,TY-6,1.6))},livefx=[DRF,BZ(),GUP()],**ST,ok='CUT')),pre=.2,post=.6)
RB=(TX_-1.6,-6.5)      # her boot is caught at the rail
def rboot(f='panicked',**a): return {'rosie':P(RB,-1.0,f,**{**dict(z=TZ,look=(-90,-8,3),p=A_(aL=(-1.2,-1.0,5.4),aR=(1.2,-.8,5.4),kL='open',kR='open',cp=.1),shake=.5),**a})}
FAR=lambda a,b,l=1.:train(lambda q:a+(b-a)*q,beam=l)
B('i12',('',snow(KA((TX_+5.0,-10.8,1.8),(TX_+4.2,-10.6,1.8),(-100,-7.4,3.2),None,30),{},livefx=[FAR(-122,-110,.30),BZ()],**ST)),
 ('It comes round',snow(KA((-86,-18.0,1.4),(-85,-17.4,1.4),(-100,-7,3.6),(-94,-7,3.6),27),{},livefx=[FAR(-108,-92),blow(380,(-90,-12,-2))],**ST)),
 ('You jump up',snow(KA((TX_-7.4,-18.0,2.8),(TX_-6.8,-17.4,2.8),(TX_+.4,TY,2.2),None,28),{**rboot('worried'),'boy':P((TX_+2.4,-8.0),-1.3,'shocked',z=TZ,look=(-90,-8,4),p=A_(aL=(-1.4,-.8,5.6),aR=(1.4,-.8,5.6),kL='open',kR='open'))},livefx=[BZ(),GUP()],**ST)),
 ('Her boot',snow(KA((TX_+1.6,-11.2,-.5),(TX_+1.0,-10.6,-.7),(TX_-1.7,-6.8,-1.5),None,38),rboot(),livefx=[BZ(n=240)],**ST,ok='CUT NONE HIDE SMALL AWAY')),post=.4)
BS=(TX_-4.6,-7.6)
B('i13',('',snow(K('ms','boy',az=20,h=.0,move='hand',lens=34),dict(boy=P(BS,-1.0,'shout',z=TZ,look=(-90,-9,4),**{**BE(8.2),**dict(k=[(.15,.1,dict(aR=(1.45,-.9,8.2))),(.4,.1,dict(aR=(.8,-.9,8.2))),(.65,.1,dict(aR=(1.45,-.9,8.2))),(.88,.1,dict(aR=(.8,-.9,8.2)))])},shake=.5)),livefx=[BZ((TX_-4,-11,-2)),GUP()],**ST)),
 ('You wave',snow(KA((TX_-10.4,-17.4,2.2),(TX_-9.8,-16.8,2.2),(TX_-4.6,-7.4,3.4),None,28),dict(boy=P(BS,-1.0,'shout',z=TZ,look=(-90,-9,4),p=A_(aL=(-1.7,-.5,8.0),aR=(1.7,-.5,8.0),kL='open',kR='open',dL=(-.4,-.2,1),dR=(.4,-.2,1)),k=[(i/6,.14,dict(aL=(-1.7+.5*(i%2),-.5,8.2),aR=(1.7-.5*(i%2),-.5,8.2))) for i in range(6)],shake=.5)),livefx=[BZ((TX_-4,-11,-2)),GUP()],**ST)),
 ('And then you',snow(K('mcu','boy',az=6,h=.0,move='push',lens=44,amt=.4),dict(boy=P(BS,-.7,'surprised',z=TZ,look=(-70,-14,5.6),k=[(.5,.2,dict(hp=-.18))])),livefx=[BZ((TX_-4,-11,-2),260),GUP()],**ST)),post=.35)
GOGH=dict(hold=[('goggleh','L','main',(10,0,0),1.1)],p=A_(aL=(-1.7,-.8,8.9),aR=(1.2,-.5,4.6),kR='fist'))
def flashg(T,s,u,q,t): 
    c=T.C['boy']; p=c.grip(0).translation+c.root.matrix_world.to_3x3().normalized()@Vector((-.9,-.1,.1)); k=min(1.,max(0.,(q-.12)*4)); T.glows.append(((p.x-.3,p.y-.3,p.z+.2),(1.,.92,.66),3.2*k)); [T.beams.append(dict(o=(p.x-.4,p.y-.3,p.z+.3),d=(-1.,-.16*j,.05*j),a=.16,c=(1.,.94,.72),i=.7*k,fall=.010)) for j in(-1,1)]
B('i14',('',snow(K('ms','boy',az=14,h=-.2,move='push',lens=25),dict(boy=P(BS,-1.2,'determined',z=TZ,look=(-90,-9,5),**GOGH)),livefx=[BZ((TX_-4,-11,-2))],glows=[((TX_-9,-9,4),(1.,.85,.5),1.2)],**ST,ok='HIDE')),
 ('And the glass',snow(KA((TX_-9.6,-17.6,2.4),(TX_-9.8,-18.2,2.6),(TX_-3.4,-7.2,3.2),None,27),{'boy':P(BS,-1.2,'determined',z=TZ,look=(-90,-9,5),**GOGH),**rboot()},livefx=[BZ((TX_-4,-11,-2)),flashg],**ST,ok='HIDE')),post=.45)
def eng(a,b): return Line(lambda q:a+(b-a)*q)
CAB=(-8.6,-1.7,3.05)
def lb(E_,f,off=(-6.9*1.18-1.6+.0,-2.55,2.35),**a): return dict(lampboy=P((0,0),0,f,**{'in':(E_,off),'stiff':.2,**a}))
LAN=lambda z=6.0:dict(hold=[('lantern','R','main',(0,0,0),.8)],p=A_(aR=(1.15,-.9,z),aL=(-1.1,-.4,5.4),kL='grip'))
e1=eng(-100,-90)
B('i15',('',snow(KA((-107.0,-18.6,5.6),(-97.4,-18.0,5.6),(-109.6,-8.6,4.6),(-99.6,-8.6,4.6),30),{**lb(e1,'curious',look=(-60,-12,3),**LAN())},livefx=[train(lambda q:-100+10*q),blow(380,(-100,-14,-2))],**ST)),
 ("He's the only",snow(KA((-85.0,-14.6,6.0),(-82.0,-14.6,6.0),(-89.4,-9.4,5.6),(-86.4,-9.4,5.6),36),{**lb(eng(-80,-77),'shocked',look=(-60,-9,4),**LAN(6.6))},livefx=[train(lambda q:-80+3*q),blow(300,(-84,-12,-2))],**ST)),
 ('And he pulls',snow(KA((-82.4,-14.0,6.4),(-79.6,-14.0,6.4),(-85.6,-9.4,5.4),(-82.8,-9.4,5.4),34),{**lb(eng(-76.4,-73.6),'determined',shake=1.2,look=(-70,-9,4),p=A_(aL=(-.25,-1.5,5.4),aR=(.25,-1.6,5.2),kL='grip',kR='grip',cp=-.28,fL=(-.5,-1.2,.2),fR=(.5,-.9,0)))},livefx=[train(lambda q:-76.4+2.8*q),lambda T,s,u,q,t:T.P.t.put('driver_',M_((-83.9+2.8*q,-10.3,5.0),(30,0,0)),1.8),blow(300,(-82,-12,-2))],**ST)),post=.4)
STOP=-63.6
def sparks(x):
    def f(T,s,u,q,t):
        X=x(q); k=1-q*.8
        for i in range(26): p=(t*3+fx.H(i))%1; fx.ember(T,(X-6-9*fx.H(i,1)-3*p,-9.2-.8*p,-1.8+1.6*p-1.6*p*p),.09*(1-p),'#FFC860',k)
        for i in range(12): p=(t*1.3+i/12)%1; fx.puff(T,(X-1-3*p*fx.H(i,2),-7.4+(-1)**i*(1.5+2.6*p),-1.6+1.6*p),.6+1.6*p,'#EAF2FF',.75*(1-p)*k,i)
    return f
x16=lambda q:-84+(STOP+84)*(1-(1-min(1,q/.9))**2)
B('i16',('',snow(KA((-64.4,-21.4,3.6),(-64.2,-20.8,3.4),(-68,-7.4,2.6),(-63.6,-7.4,2.4),25),{**rboot('scared'),'boy':P((TX_+.9,-7.7),-1.2,'scared',z=TZ,look=(-80,-8,4),touch=[dict(hand='R',who='rosie',at='shoulder',on=(0,1))])},livefx=[train(x16),sparks(x16),blow(380,(-64,-13,-2))],**ST)),
 ('And it stops',snow(KA((-64.4,-17.8,2.8),(-64.2,-17.2,2.7),(-62.4,-7.2,2.3),None,27),{**rboot('scared',look=(-66,-7.4,2.6),shake=.2),'boy':P((TX_+.9,-7.7),-1.2,'scared',z=TZ,look=(-66,-7.4,3))},livefx=[train(lambda q:STOP,steam=.8),BZ(n=260)],**ST)),
 ('So she does',snow(KA((-64.6,-15.0,2.2),(-64.4,-14.4,2.1),(-63.0,-6.8,2.0),None,32),{'rosie':P(RB,-H2,'curious',z=TZ,look=(-66,-7,1.6),p=A_(aL=(-1.0,-.5,4.6),aR=(.35,-1.35,6.0),kR='fist',dR=(-.05,-.9,.2)),k=[(.25,.1,dict(aR=(.35,-1.65,6.0))),(.45,.1,dict(aR=(.35,-1.3,6.0))),(.62,.1,dict(aR=(.35,-1.65,6.0)))])},livefx=[train(lambda q:STOP,steam=.8),BZ(n=240)],**ST)),post=.8)
LB=(TX_-2.0,-9.6)
B('i17',('',snow(KA((TX_+3.6,-17.6,2.6),(TX_+3.0,-16.8,2.4),(TX_-1.4,-7.6,1.6),None,31),{'rosie':P(RB,.4,'surprised',z=TZ,look='lampboy',p=A_(aL=(-1.0,-.6,4.8),aR=(1.0,-.6,4.8))),'lampboy':P((TX_-3.7,-8.4),H2+.5,'determined',z=TZ,look='rosie',p=A_(pz=-1.5,cp=.36,fL=(-.45,.5,0),fR=(.45,-.9,0),nL=(-.1,-1,-.6),aL=(-.35,-1.9,3.6),aR=(.35,-1.9,3.6),kL='grip',kR='grip'))},livefx=[train(lambda q:STOP,steam=.6),BZ(n=260)],glows=[((TX_-3,-9,1.6),(1.,.75,.4),1.)],**ST)),
 ("You're freezing",snow(K('ms',('rosie','lampboy'),az=6,h=.3,move='push',lens=34,rel=0),{'rosie':P((TX_+.6,-8.6),-.8,'neutral',z=TZ,look='lampboy'),'lampboy':P((TX_-2.2,-9.0),.8,'worried',z=TZ,look='rosie',talk='warm',yak=(0,.9),**dict(hold=[('lantern','L','main',(0,0,0),.8)]))},livefx=[train(lambda q:STOP,steam=.6),BZ(n=260)],glows=[((TX_-3.6,-10.4,2.),(1.,.72,.34),1.6)],**ST)),
 ("You're late",snow(K('mcu','rosie',az=-8,h=.1,move='push',lens=44),{'rosie':P((TX_+.6,-8.6),-.6,'pouting',z=TZ,look=(TX_-1.6,-11,2.6))},livefx=[BZ(n=240)],glows=[((TX_-1.6,-11,2.),(1.,.72,.34),1.2)],**ST)),
 ('And he laughs',snow(K('mcu','lampboy',az=10,h=.0,move='push',lens=44),{'lampboy':P((TX_-2.2,-9.0),.45,'laughing',z=TZ,loop='laugh',look=(TX_-.4,-12,2.6))},livefx=[BZ(n=240)],glows=[((TX_-3.0,-11,2.),(1.,.72,.34),1.2)],**ST)),
 ('You know that',snow(K('mcu','boy',az=-6,h=.0,move='push',lens=44),{'boy':P((TX_+3.6,-8.2),-.6,'surprised',z=TZ,look=(TX_+.8,-12,2.8),k=[(.4,.3,'f:tender')])},livefx=[BZ(n=240)],**ST)),
 ("You've known",study(GPA('mcu',az=-56),dict(grandpa=da('laughing',look=(3,.6,5),loop='laugh')),livefx=[CB,FI],mood='lamp',clock=(20,0),alone=1,grade='memory')),post=.8)
STEP_=(-74.6,-10.3)
B('i18',('',snow(KA((-66.6,-19.4,3.4),(-67.4,-18.6,3.6),(-73.6,-9.6,3.0),None,29),{'rosie':P((-72.6,-10.6),-1.9,'smile',z=TZ+.9,look='lampboy',p=A_(aL=(-1.0,-.6,4.6),aR=(.6,-1.5,6.0),kR='open')),'lampboy':P((-75.4,-9.6),1.4,'happy',z=.55,look='rosie',p=A_(cp=.3,aL=(-.4,-1.9,4.6),kL='open',aR=(1.2,-.4,5.4),kR='grip'))},livefx=[train(lambda q:STOP,steam=.6),put('screwbox',(-72.6,-10.6),-2.62),BZ((-70,-14,-2),300)],glows=[((-74,-11.6,4.),(1.,.8,.5),1.4)],**ST)),
 ("Aren't you",snow(K('mcu','rosie',az=-10,h=.1,move='push',lens=42),{'rosie':P((-74.0,-10.0),.9,'worried',z=.55,look=(-68,-14,3))},livefx=[train(lambda q:STOP,steam=.4),BZ((-70,-14,-2),220)],glows=[((-73,-12,4.),(1.,.8,.5),1.)],**ST)),
 ('You shake',snow(K('mcu','boy',az=8,h=.0,move='push',lens=42),{'boy':P((-66.0,-11.0),-1.1,'gentle',z=TZ,look=(-74,-13,4.6),k=[(.10,.12,dict(ht=.14)),(.24,.12,dict(ht=-.14)),(.38,.12,dict(ht=.0))])},livefx=[BZ((-66,-14,-2),240)],glows=[((-69,-13,3.),(1.,.8,.5),.9)],**ST)),post=.9)
def on_(E_,off): return {'in':(E_,off),'stiff':.2}
def ron2(f): return dict(rosie=P((0,0),.35,f,look=(-64,-17,3),**on_(Line(lambda q:STOP+3.4+3.4*q),(-10.4,-2.5,2.35))))
x19=lambda q:STOP+16*q*q*(1.2-.2*q)
e19=Line(x19)
def ronb(f,off,**a): return dict(rosie=P((0,0),0,f,**{**on_(e19,off),**a}))
B('i19',('',snow(KA((-60.6,-22.0,3.8),(-59.6,-23.0,4.2),(-68,-8,3.0),(-63,-8,3.0),24),{**ronb('nostalgic',(-10.4,-2.5,2.35),look=(-66,-16,2)),'boy':P((-59.8,-13.6),PI_+.5,'gentle',z=TZ,look=(-66,-7,5),p=A_(aR=(1.35,-.6,7.6),kR='open',aL=(-1.0,-.4,4.2)))},livefx=[train(x19),BZ((-64,-14,-2),320)],**ST,ok='AWAY')),
 ('She just looks',snow(KA((-65.0,-16.4,5.2),(-63.0,-16.4,5.2),(-70.6,-10.0,4.9),(-67.0,-10.0,4.9),40),{**ron2('nostalgic')},livefx=[train(lambda q:STOP+3.4+3.4*q),BZ((-66,-13,-2),200)],glows=[((-69,-12.6,5.),(1.,.85,.6),1.2)],**ST)),
 ('as if she',snow(KA((-55.0,-11.0,5.4),(-54.0,-11.2,5.8),(-65.4,-12.4,1.8),None,28),{'boy':P((-65.6,-12.8),H2-.4,'gentle',z=TZ,look=(-50,-12,4),p=A_(aR=(1.35,-.6,7.6),kR='open',aL=(-1.0,-.4,4.2)))},livefx=[BZ((-62,-13,-2),380)],glows=[((-62,-10.5,2.4),(1.,.8,.5),1.)],**ST)),post=1.2)
# ================================================================ j: home
B('j01',('',den(D_OPEN(6.6,-7.0,25),dict(boy=W((8.8,-7.2),(6.0,-7.6),'tired',look=(2,-10,5),stop=1)),livefx=[bdoor('storm',ramp_(.3,.8,1.,.0)),GUP(),snowfall((8.4,-7.2),70,2.4,8.,.3,6,.2)],**NIG(21,55))),
 ('The snow melts',den(KA((9.4,-12.2,2.4),(9.0,-11.8,2.1),(7.2,-7.4,.8),None,34),dict(boy=P((7.0,-7.2),-H2+1.1,'tired')),livefx=[bdoor(),lambda T,s,u,q,t:[T.P.t.put('snowbit',M_((x,y,.01),(0,0,r)),k*(1-.55*q)) for x,y,r,k in((8.4,-8.4,0,.55),(7.6,-9.0,40,.38),(8.9,-7.6,70,.42),(6.0,-8.7,10,.30),(5.6,-7.6,10,.5),(6.7,-9.3,10,.22))]],**NIG(21,55),ok='CUT NONE HIDE SMALL AWAY')),
 ("You don't dare",den(K('mcu','boy',az=12,h=.0,move='push',lens=42),dict(boy=P((5.2,-6.4),-.3,'scared',look=(3,-10,4.6))),livefx=[bdoor()],**NIG(21,56))),post=.9)
B('j02',('',den(K('cu','boy',az=6,h=.0,move='push',lens=48,amt=.4),dict(boy=P((5.2,-6.4),-.3,'sad',look=(3,-10,5),k=[(.45,.15,dict(hp=-.16)),(.5,.2,'f:surprised')])),livefx=[bdoor()],**NIG(21,56))),
 ('Onions',home(KA((-6.6,4.6,6.9),(-7.6,6.0,6.4),(-9.9,10.4,5.0),None,33),{},livefx=[POT,steam((-10.0,10.2,5.5),.8)],**HM(20,0,'lamp'),alone=1)),pre=.35,post=.8)
B('j03',('',den(D_WIDE(),dict(boy=dict(W((4.6,-5.6),(-3.0,-2.0),'happy','run',look=(-8,-2,5)))),livefx=[bdoor()],**NIG(21,57))),
 ('You take about',study(KA((-2.0,-11.2,5.0),(-3.0,-11.0,4.8),(-9.0,-4.4,6.0),(-7.6,-5.0,5.2),21),dict(boy=P((-11.6,-4.2),H2-.35,'shocked',z=3.4,zto=.5,zease='l',to=(-6.4,-5.6),noblob=1,look=(0,-7,3),p=A_(aL=(-1.7,-.6,7.0),aR=(1.7,-.6,7.0),kL='open',kR='open',fL=(-.7,-1.1,1.0),fR=(.7,.5,1.3),cp=.2))),livefx=[FI],**WARM(20,5))),post=.45)
B('j04',('',study(S_PIC(),{},livefx=[GP],**WARM(20,5))),
 ('The coats',study(S_CHAIR(),{},livefx=[CB,FI],**WARM(20,5))),
 ('And at the chess',study(S_WIDE(),dict(grandpa=da('laughing',look='grandma'),grandma=ma('proud',look='grandpa')),livefx=HOMEY,**WARM(20,5))),post=.8)
B('j05',('',study(GMA('mcu',az=40),dict(grandma=ma('stern',look=(-1.5,-3,5.6),p=dict(mo=.4))),livefx=[CB],**WARM(20,6))),
 ("You're bringing",study(KA((-3.4,-11.4,5.4),(-3.7,-10.8,5.4),(-6.0,-4.6,5.6),None,24),dict(boy=P((-6.0,-4.8),.55,'tearful',look=(3,-1.6,5.6),k=[(.4,.3,'f:happy')],p=A_(aL=(-1.0,-.4,4.1),aR=(1.0,-.4,4.1)))),livefx=[FI,GUP(),put('drift',(-6.0,-5.4),-.06,(0,0,0),.22)],**WARM(20,6))),post=.55)
HG=(1.6,-4.4)
hugB=lambda f='content',**k:P((HG[0]-.95,HG[1]),H2,f,**{**dict(p=dict(cp=.05),touch=[dict(hand='L',who='grandma',at='back',side=-1,on=(0,1)),dict(hand='R',who='grandma',at='back',side=1,on=(0,1))]),**k})
hugG=lambda f='content',**k:P((HG[0]+.95,HG[1]+.9),-H2,f,**{**dict(look=(-6,-8,6),p=A_(aL=(-1.1,-1.6,5.4),aR=(1.1,-1.6,5.4),kL='flat',kR='flat',dL=(.7,-.7,0),dR=(-.7,-.7,0))),**k})
B('j06',('',study(KA((1.4,-12.2,5.8),(1.5,-11.8,5.7),(1.7,-4.2,5.6),None,26),dict(boy=hugB('tearful'),grandma=hugG('surprised',k=[(.35,.3,'f:loving')])),livefx=[FI,GUP()],**WARM(20,7),ok='HIDE AWAY')),
 ('She smells',study(KA((9.6,-7.4,7.0),(9.0,-7.0,6.9),(2.8,-3.9,6.2),None,33),dict(boy=hugB('content'),grandma=hugG('content')),livefx=[FI,GUP()],**WARM(20,7),ok='HIDE AWAY CUT')),post=.8)
FACE=dict(grandma=P((HG[0]+1.4,HG[1]),-H2,'gentle',look='boy',p=A_(aL=(-.85,-1.9,8.3),aR=(.85,-1.9,8.3),kL='flat',kR='flat',dL=(.1,-.5,.9),dR=(-.1,-.5,.9),cp=.06)),boy=P((HG[0]-1.4,HG[1]),H2,'tearful',look='grandma',p=dict(cp=.12)))
B('j07',('',study(GPA('ms',az=-40,lens=36),dict(grandpa=da('confused',look=(2.4,-3.4,5.6),talk='warm',yak=(0,1))),livefx=[CB,FI],**WARM(20,8))),
 ('But Grandma',study(KA((1.8,-12.0,6.0),(1.7,-11.4,5.9),(1.6,-4.4,5.6),None,26),FACE,livefx=[FI,GUP()],**WARM(20,8),ok='AWAY')),post=.9)
B('j08',('',study(K('mcu','grandma',az=-34,h=.0,move='push',lens=44),dict(grandma=P((HG[0]+1.4,HG[1]),-H2+.2,'loving',look=(-1.4,-6.4,6.8))),livefx=[FI,GUP()],**WARM(20,8),ok='AWAY')),
 ('You were eleven',study(K('mcu','grandma',az=-24,h=.0,move='push',lens=46,amt=.35),dict(grandma=P((HG[0]+1.35,HG[1]),-H2+.4,'tearful',look=(-1.2,-7.4,6.4))),livefx=[FI],**WARM(20,9))),
 ("I've waited",snow(KA((-65.0,-16.4,5.2),(-63.0,-16.4,5.2),(-70.6,-10.0,4.9),(-67.0,-10.0,4.9),40),{**ron2('nostalgic')},livefx=[train(lambda q:STOP+3.4+3.4*q),BZ((-66,-13,-2),200)],glows=[((-69,-12.6,5.),(1.,.85,.6),1.2)],**ST,grade='memory')),
 ('to tell you',study(KA((5.6,-9.8,7.2),(5.3,-9.4,7.2),(1.2,-4.4,6.8),None,33),{**FACE},livefx=[FI,GUP()],**WARM(20,9),ok='AWAY')),post=1.6)
B('j09',('',den(KA((1.0,-10.6,5.6),(2.2,-10.0,5.8),(10,-7.0,5.4),None,28),{},livefx=[bdoor('sand',0.,.6)],**NIG(20,30),ok='WALL')),
 ('That she ordered',study(K('mcu','grandma',az=-16,h=.0,move='push',lens=44),dict(grandma=P((2.9,-4.4),-.4,'mischievous',look=(1.4,-10,6.2),k=[(.6,.2,'f:wink')])),livefx=[FI],**WARM(20,31))),post=1.1)
# ================================================================ k: one more door
B('k01',('',den(D_SIDE(),at_door('boy','happy',look=(9,-3,8)),livefx=[bdoor(),GUP()],**NIG(20,0),ok='AWAY CUT')),
 ('Last week',den(KA((-.4,-10.4,5.6),(.4,-10.0,5.6),(9.2,-7.1,5.8),None,26),dict(walter=P((8.4,-7.3),-H2-.2,'cheering',look=(2,-9,7),hold=[('pjaro','R','main',(0,0,0),1.05)],p=A_(aR=(1.25,-.9,7.6),aL=(-1.3,-.8,7.4),kL='fist'))),livefx=[bdoor('walter',1.)],**NIG(20,1))),
 ('He came all',den(KA((-3.4,-11.4,6.4),(-3.0,-10.6,6.3),(6.4,-6.6,5.2),None,27),dict(walter=P((7.8,-7.3),-H2,'laughing',look='boyk',hold=[('pjaro','R','main',(0,0,0),1.05)],p=A_(aR=(1.25,-.9,7.2),aL=(-1.3,-.8,7.0),kL='fist')),boyk=P((3.6,-5.0),1.1,'laughing',look='walter',g='up')),livefx=[bdoor('walter',1.)],**NIG(20,1))),post=.6)
BWL=[put('bowls',(x,y),4.0,(0,0,0),1.25) for x,y in((-13.0,1.8),(-9.2,1.9),(-13.2,.4),(-9.0,.4))]+[put('souppot',(-11.1,1.2),3.98,(0,0,0),.75),steam((-11.1,1.2,5.0),.5)]
B('k02',('',den(KA((2.4,-10.6,6.0),(3.2,-10.2,6.0),(10,-7.0,5.4),None,29),{},livefx=[bdoor()],clock=(12,30),alone=1)),
 ("On Sundays there",home(H_TABLE(),dict(sister=sis('happy',look=(-9,2,5)),mother=mum('happy',look='sister'),grandma=P((-16.4,1.6),H2-.1,'loving',look=(-11,1,5)),father=P((-5.2,2.2),-H2+.2,'laughing',look=(-11,2,5))),livefx=BWL,**HM(12,40))),
 ("And you're not",study(S_WIDE(),dict(grandpa=da('chuckling',look=(0,1.4,4.)),boy=bs('happy',look=(0,1.4,4.),p=A_(aL=(-.8,-1.7,4.6),aR=(.45,-2.1,4.6),kR='pre',kL='relax')),grandma=P((-.6,6.2),.0,'loving',look=(.6,1.4,4.6))),livefx=HOMEY,**WARM(18,0))),post=1.1)
B('k03',('',study(K('mcu','boy',az=24,h=.0,move='push',lens=44),dict(boy=bs('mischievous',look=(0,-6,6.4),k=[(.35,.2,'f:smirk')])),livefx=[CB,FI],**WARM(18,1))),pre=.2,post=.6)
B('k04',('',den(D_WIDE(),dict(sister=W((3.4,-1.6),(6.8,-7.0),'sleepy',look=(10,-7,4),stop=1)),livefx=[bdoor()],**NIG(22,40),ok='AWAY')),
 (.62,den(KA((9.0,-1.6,4.8),(8.8,-2.2,4.7),(7.2,-7.6,4.0),None,34),dict(sister=P((7.4,-8.2),H2,'sleepy',look=(10,-8,4),p=A_(aL=(-.6,-1.9,6.2),kL='pre',dL=(0,-1,.1),aR=(.9,-.4,4.2)))),livefx=[bdoor('fire',ramp_(.35,1.2,0,.35))],glows=[((9.6,-8.4,3.),(1.,.42,.10),1.6)],**NIG(22,40),ok='AWAY')),post=.3)
B('k05',('',vol(KA((3.4,9.0,7.4),(2.6,7.6,6.8),(0,-6,4.6),None,27),dict(sister=P((-.1,-6.9),PI_,'unimpressed',look=(1,8,4))),livefx=[cdoor(ramp_(-.4,.05),1),fx.fire((-9,16,-3),4.,n=9),fx.fire((11,14,-3),3.4,n=9)],alone=1)),
 ('she says',vol(KA((2.6,7.6,6.8),(2.4,7.2,6.6),(0,-6,4.6),None,31),dict(sister=P((-.1,-6.9),PI_,'unimpressed',look=(1,8,4))),livefx=[cdoor(ramp_(.25,.62,1.,.0),1),fx.fire((-9,16,-3),5.,n=9),fx.fire((11,14,-3),4.4,n=9)],alone=1,ok='HIDE WALL')),pre=1.3,post=1.9)
