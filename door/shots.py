"""What if one door could take you anywhere? One minute. A red door stands in the desert, in the snow, above the clouds; it only opens where somebody needs him. The last time it opens into his own home."""
from cine import *
import things,wonder,fx,doorway,farland
from wonder import onhead,M_
from doorway import door,camel_,snowfall,onback,paint,ramp_
dune,snow,tea,toys,study,den=[sh(n) for n in('dune','snowstop','teahill','toyshop','study','den')]
A_=lambda **k:dict(k,_arms=1)
put=lambda n,at,z,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*at,z),e),s))
# ---- where the door stands in every place
DD=(12.,11.5); SD=(6.6,8.6); TD=(0.,-1.4); GD=(-12.9,-4.6); BD=(10.35,-7.0)
DUN=dict(mood='day'); SNO=dict(mood='night'); TEA=dict(mood='dawn'); LMP=dict(mood='lamp')
flk=lambda c,n=260:snowfall(c,n)
TST=lambda h='L':[('toast',h,'main',(0,0,0),1.0)]
far_cam=[moving.still('camst',(-34,30),.4,farland.duz(-34,30),1.1),moving.still('camst2',(-23,36),.2,farland.duz(-23,36),1.05)]
CA=(-1.0,5.4)      # the camel; it looks east
halter=lambda q=0:(CA[0]+7.2,CA[1],6.2)
def rope(k,hand,at,sag=.0):
    """the leading rope, from the camel's halter to somebody's hand"""
    def f(T,sh_,u,q,t):
        a=Vector(at(q) if callable(at) else at); b=T.C[k].grip(hand).translation; n=7; P=[a.lerp(b,i/n)-Vector((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]
        for p,r in zip(P[:-1],P[1:]): d=r-p; T.P.t.put('ropeu',Matrix.Translation(p)@d.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Diagonal((d.length*1.04,1,1,1)),1.)
    return f
OP=lambda a=.05,b=.55:ramp_(a,b)
# ================================================================ a: three worlds, one rule
B('a01',
 ('',dune(KA((9.6,-4.6,4.4),(10.4,-1.6,4.9),(12.,11.5,5.4),(12.,11.5,5.8),30),dict(boy=P((12.2,13.2),0,'curious',hold=TST(),p=A_(aL=(-.62,-1.15,5.3),aR=(1.0,-.45,4.3)),look=(9,0,6),k=[(.62,.18,'f:amazed')])),livefx=[door(DD,a=ramp_(.04,.62),deep=1),*far_cam],**DUN)),
 ("there's a desert",dune(KA((27,-25,8.5),(24.5,-23.5,10.5),(5,12,6.0),(4,14,7.0),24),dict(boy=P((11.4,9.6),(4,-8),'shocked',hold=TST(),p=A_(aL=(-.80,-1.35,5.2)),look=(0,-10,8))),livefx=[door(DD,a=1.),*far_cam],**DUN,alone=1)),pre=.10,post=.30)
B('a02',
 ('',dune(K('ms','boy',az=-16,h=.2,move='push',lens=34,q=.4),dict(boy=P((12.2,13.2),0,'startled',hold=TST(),p=A_(aL=(-.62,-1.15,5.3),aR=(1.0,-.45,4.3)),look=(9,0,7))),livefx=[door(DD,a=ramp_(.22,.85,1.,.0),deep=1)],**DUN,alone=1)),
 ('open it again',snow(KA((3.6,-6.4,4.8),(4.4,-3.6,5.0),(6.6,8.6,5.6),(6.6,8.6,5.9),30),dict(boy=P((6.8,10.3),0,'curious',hold=TST(),p=A_(aL=(-.62,-1.15,5.3),aR=(1.0,-.45,4.3)),look=(3,-4,7),k=[(.55,.14,'f:shocked')],shake=0)),livefx=[door(SD,a=ramp_(.0,.5),deep=1),flk((5,0))],**SNO,alone=1)),
 ('Snow',snow(K('mcu','boy',az=-12,h=.0,move='push',lens=40),dict(boy=P((6.7,9.9),0,'panicked',shake=1,p=A_(aL=(.42,-1.30,5.1),aR=(-.42,-1.42,5.0),kL='grip',kR='grip',dL=(.9,.1,.2),dR=(-.9,.1,.2)),look=(4,-4,7))),livefx=[door(SD,a=1.,deep=1),flk((6,2),200)],**SNO,alone=1)),
 ('Again. A',tea(KA((-3.6,10.8,7.6),(-2.4,10.0,7.2),(0,-1.4,5.2),(0,-1.4,5.4),30),dict(boy=P((-.2,-3.0),PI_,'curious',p=A_(aL=(-1.0,-.45,4.3),aR=(1.0,-.45,4.3)),look=(2,8,7),k=[(.55,.2,'f:amazed')])),livefx=[door(TD,r=PI_,a=ramp_(.0,.5),deep=1)],**TEA,alone=1)),
 ('above the clouds',tea(KA((9.5,12.4,7.6),(12.5,14.4,9.8),(-7,-12,3.4),(-8,-18,4.2),23),dict(boy=P((-4.6,1.4),(-3,-14),'amazed',look=(-2,-60,8),p=A_(aL=(-1.5,-.5,4.9),aR=(1.5,-.5,4.9),kL='open',kR='open')),picker=P((-12.6,2.2),(-6,-2),'warm',look='boy',p=A_(aL=(-1.45,-.8,7.2),kL='open',dL=(-.15,-.2,1),aR=(1.0,-.4,4.0)))),livefx=[door(TD,r=PI_,a=1.),onback('basketb','picker',s=.95),moving.birds((-8,-40),6,16,12)],**TEA,alone=1)),pre=.08,post=.45)
B('a03',
 ('',dune(KA((21.,-6.0,2.6),(17.4,-8.6,3.6),(12.,11.5,6.6),(12.,11.5,7.4),25),dict(boy=P((10.6,3.4),(12,11.5),'amazed',look=(12,11.5,7),p=A_(aL=(-1.1,-.2,4.0),aR=(1.1,-.2,4.0)))),livefx=[door(DD,a=ramp_(.1,.9,.0,.55))],glows=[((12,10.6,5.5),(1.,.66,.30),1.6)],mood='night',alone=1)),
 ('anywhere',snow(KA((26,-23,13.),(22,-22,10.5),(2,9,5.4),(2,9,6.4),23),dict(boy=P((5.4,4.6),(6.6,8.6),'curious',look=(6.6,8.6,7))),livefx=[door(SD,a=.8),flk((8,-8),320)],glows=[((6.6,7.6,5.5),(1.,.66,.30),1.2)],**SNO,alone=1)),post=.50)
B('a04',
 ('',den(KA((4.6,-12.0,6.0),(5.4,-11.7,5.8),(9.4,-8.4,5.0),(9.5,-8.5,5.0),40),dict(boyk=P((6.9,-7.5),PI_/2,'curious',look=(9.6,-9,5),p=A_(aL=(-1.15,-1.72,5.0),kL='pre',dL=(-.1,-1,.02),aR=(1.0,-.5,4.0),k=[]) if 0 else A_(aL=(-1.15,-1.72,5.0),kL='pre',dL=(-.1,-1,.02),aR=(1.0,-.5,4.0)))),livefx=[door(BD,r=-PI_/2,a=0.)],clock=(7,40),alone=1)),
 ('It never opens',snow(K('mws','boy',az=-20,h=.2,move='push',lens=30),dict(boy=P((6.7,9.6),0,'grumpy',on=['shades'],shake=1,p=A_(aL=(.30,-1.35,5.1),aR=(1.05,-.9,4.7),kL='fist',dL=(.9,-.1,.25)),look=(5,-4,6),hold=[('football','R','main',(0,0,0),.95)])),livefx=[door(SD,a=1.,deep=1),flk((6,0),220)],**SNO,alone=1)),
 ('It opens, where',snow(KA((7.4,1.8,7.4),(5.6,2.4,7.2),(-8,8.4,4.4),(-10,8.6,4.2),30),dict(boy=P((-.4,7.4),(-17,9),'worried',look=(-15,9,4)),snowkid=P((-17.0,9.1),0,'sad',seat=2.62,look=(-15,-6,4),legs='tuck')),livefx=[flk((-4,0),260)],**SNO,alone=1)),
 ('somebody needs',snow(K('ms','snowkid',az=-24,h=.6,move='push',lens=38,amt=.4),dict(snowkid=P((-17.0,9.1),0,'worried',seat=2.62,look=(-14,-6,4.5),legs='tuck',k=[(.45,.4,dict(cp=.12))])),livefx=[flk((-15,2),200)],**SNO,alone=1)),post=.55)
# ================================================================ b: she only wanted the toast
RO=[camel_(CA)]; PUSH=A_(aL=(-1.15,.55,4.0),aR=(1.15,.55,4.0),kL='flat',kR='flat',pz=-1.35,cp=-.34,hp=.22,fL=(-.55,-1.75,0),fR=(.55,-1.35,0),nL=(-.2,-1,.6),nR=(.2,-1,.6))
B('b01',
 ('',dune(KA((6.5,-17.5,4.2),(5.2,-14.5,4.6),(5.6,5,4.6),(5.8,5,4.8),24),dict(trader=P((9.4,5.4),-PI_/2,'shout',look=(5,5.4,6.5),talk='lively',p=A_(aL=(-1.2,-1.4,6.4),aR=(.9,-1.4,5.2),kL='open',kR='grip')),boy=W((18.5,1.0),(14.2,2.4),'curious',look=(5,5,6),hold=TST('L'),stop=1,p=A_(aL=(-.55,-1.3,5.1),aR=(1.05,-.3,4.2)))),livefx=RO+[rope('trader',1,halter,.35)],**DUN,alone=1)),
 ('You push',dune(KA((-13.2,-7.0,3.4),(-12.4,-6.2,3.6),(-4.6,5,3.6),(-4.2,5,3.8),32),dict(boy=P((-6.35,5.4),-PI_/2,'gnash' if 0 else 'determined',p=PUSH,shake=1.5,look=(-16,1,5)),trader=P((9.4,5.4),-PI_/2,'nervous',look=(-6,5,4))),livefx=RO+[fx.dustcloud((-8.6,4.6,.2),.25,.8)],**DUN,alone=1)),
 ('You pull',dune(KA((9.6,-9.6,3.2),(10.6,-8.6,3.4),(8.4,5,4.4),(9.0,5,4.4),30),dict(boy=P((11.0,5.2),-PI_/2,'furious',shake=1,p=A_(aL=(-.30,-1.95,5.15),aR=(.32,-1.60,4.55),kL='grip',kR='grip',dL=(.5,-.8,0),dR=(-.5,-.8,0),cp=-.30,py=.35,fL=(-.45,-1.25,0),fR=(.45,.35,0)),look=(5,5.4,6)),trader=P((7.4,10.4),(9,5),'worried',look='boy',p=A_(aL=(-.55,-1.2,5.2),aR=(.55,-1.2,5.2),kL='fist',kR='fist'))),livefx=RO+[rope('boy',1,halter,.0),fx.dustcloud((10.,4.4,.2),.2,.7)],**DUN,alone=1)),
 ('Turns out',dune(KA((9.2,-1.6,6.6),(8.8,-1.0,6.7),(7.7,5.2,6.5),(8.0,5.2,6.6),28),dict(boy=P((10.9,4.9),-PI_/2,'confused',look=(6.6,5.4,6.6),hold=[('toast','L','main',(0,0,-62),1.)],p=A_(aL=(-.35,-1.55,6.0),dL=(.2,-.5,.8),aR=(1.1,-.4,4.2)))),livefx=RO,**DUN,alone=1)),
 ('she just wanted',dune(KA((2.0,-19.5,4.6),(1.0,-21.5,6.6),(3.4,5,5.2),(3.2,5,8.0),25),dict(boy=P((13.4,3.4),-PI_/2,'shocked',look=(6,5.4,10),p=A_(aL=(-1.5,-.9,5.7),aR=(1.5,-.9,5.7),kL='open',kR='open',dL=(-.2,-.2,1),dR=(.2,-.2,1),cp=-.14)),trader=P((9.6,10.6),(6,-2),'cheering',g='up',loop='laugh')),livefx=[camel_(CA,up=(.08,.66)),(lambda T,sh_,u,q,t:(lambda h:T.P.t.put('toast',M_((CA[0]+7.45,CA[1]-.05,(1.55+3.95*(lambda x:x*x*(3-2*x))(max(0,min(1,(h-.4)/.6)))+.35+4.0-.42)*1.15),(20,0,96)),1.0))(max(0,min(1,(q-.08)/.58)))),fx.dustcloud((-3.4,4.2,.3),.25,1.5),fx.dustcloud((2.6,4.0,.3),.7,1.4)],**DUN,alone=1)),post=.55)
# ================================================================ c: somebody to wait with
KID=lambda f='worried',**k:P((-17.9,9.1),0,f,seat=2.62,legs='tuck',**k)
CUPS=dict(hold=[('cup','L','main',(0,0,0),.95)])
B('c01',
 ('',snow(KA((-2.,-20,7.5),(-5.,-17.5,6.6),(-9,10,6.6),(-12,10,5.6),25),dict(snowkid=KID(look=(-30,-6,5))),livefx=[flk((-9,-6),340),fx.smoke((-3,17,19.8),1.,'#AEB9D2')],**SNO,alone=1)),
 ('missed',snow(K('mcu','snowkid',az=-18,h=.2,move='push',lens=44),dict(snowkid=KID('worried',look=(-28,-8,5),k=[(.4,.4,dict(cp=.12,hp=.10))])),livefx=[flk((-16,2),200)],**SNO,alone=1)),
 ("She doesn't",snow(KA((-15.0,-6.6,5.4),(-15.4,-4.6,5.2),(-15.7,9,4.8),(-15.7,9,4.7),32),dict(snowkid=KID('surprised',look='boy'),boy=P((-14.1,9.1),0,'warm',seat=2.62,sit=(.05,.55),look='snowkid',p=A_(aR=(1.0,-1.2,4.4),aL=(-.8,-1.3,4.4),kL='relax',kR='relax'))),livefx=[flk((-14,0),240)],**SNO,alone=1)),
 ('She just needs',snow(KA((-14.6,-5.6,5.4),(-15.2,-3.4,5.2),(-15.7,9,4.9),(-15.7,9,4.8),36),dict(snowkid=KID('happy',look=(-16,-6,11),hold=[('cup','LR',('main','main'),(0,0,0),.95)],p=A_(aL=(-.35,-1.35,4.9),aR=(.35,-1.35,4.9))),boy=P((-14.1,9.1),0,'warm',seat=2.62,look=(-15,-6,10),p=A_(aL=(-.6,-1.35,4.3),aR=(.7,-1.35,4.3),kL='relax',kR='relax'))),livefx=[flk((-14,1),220)],glows=[((-9,10,6),(1.,.55,.22),1.2)],**SNO,alone=1)),post=.75)
# ================================================================ d: the last smile (the doll looks to the west, away from the old man's chair, so that no head is in front of it)
OM=(1.7,5.7); DP=(.9,3.75); PZ=4.18; DS=.74
def lip(a):
    """a point of the doll's mouth in the world (it looks to the west)"""
    x=.34*math.sin(a); z=1.82-.24*math.cos(a); y=-math.sqrt(max(.01,1-(x/.74)**2-((z-1.95)/.72)**2))*.70-.05; return Vector((DP[0]+y*DS,DP[1]-x*DS,PZ+z*DS))
HD=Vector((-.80,.35,-.10)).normalized(); HE=tuple(math.degrees(v) for v in HD.to_track_quat('Z','Y').to_euler()); BT=.27*1.1
bk=lambda q,p:(q,tuple(p+HD*BT),HE)
def shk(n=9,amp=.07,base=None): b=base or lip(-.5)+Vector((-.16,.05,-.02)); return [bk(i/(n-1),b+Vector((.05*math.sin(i*2.3),amp*math.sin(i*2.9+1),amp*math.cos(i*3.7)))) for i in range(n)]
DRAW=[bk(.0,lip(-1.02)+Vector((-.10,0,0)))]+[bk(.08+.62*i/7,lip(-1.02+2.04*i/7)) for i in range(8)]+[bk(1.,lip(1.02)+Vector((-.75,.3,.0)))]
BR=lambda K:[dict(th='brush',hand='L',grip='main',world=1,s=1.1,own=0,yaw=0,keys=K,on=(0,1))]
old=lambda f='sad',K=None,**k:P(OM,(.7,3.6),f,seat=2.65,take=BR(K or shk()),**{'look':(DP[0]-.6,DP[1],5.9),'p':A_(aR=(1.0,-1.75,4.95),kR='flat',cp=.0),**k})
PUP=lambda a=0.:paint(DP,PZ,-PI_/2,DS,a)
helper=lambda f='gentle':P((-2.1,5.6),(-.2,3.9),f,look=(DP[0]-.6,DP[1],5.9),p=dict(cp=.12),touch=[dict(hand='R',who='toyman',at='hand',side=-1,n=(-.15,.1,1),off=(0,0,.10),k='flat',on=(0,1),t=.4)])
B('d01',
 ('',toys(KA((9.6,-8.6,8.2),(8.6,-7.2,7.6),(-1.2,5.0,4.9),(-.8,5.0,5.1),23),dict(toyman=old('concentrating'),boy=W((-10.8,2.2),(-7.0,4.4),'curious',look='toyman',stop=1)),livefx=[PUP(),door((-13.0,2.6),r=PI_/2,a=1.)],**LMP,clock=(20,10),alone=1)),
 ('hands shake',toys(KA((-4.6,.7,6.3),(-3.9,1.0,6.2),(.7,4.1,5.7),(.7,4.1,5.7),40),dict(toyman=old('worried',shk(14,.13))),livefx=[PUP()],**LMP,clock=(20,10),alone=1)),
 ('to paint',toys(K('mcu','toyman',az=-34,h=.1,move='push',lens=40),dict(toyman=old('sad',shk(8,.08,lip(-.6)+Vector((-.45,.1,-.35))),look=(DP[0]-.8,DP[1],6.6),k=[(.4,.4,dict(cp=.16))])),livefx=[PUP()],**LMP,clock=(20,11),alone=1)),
 ('So you hold',toys(KA((-5.6,-4.0,7.0),(-4.8,-3.2,6.8),(.5,4.8,5.9),(.5,4.6,5.8),32),dict(toyman=old('surprised',shk(5,.03),k=[(.45,.3,'f:gentle')]),boy=helper()),livefx=[PUP()],**LMP,clock=(20,12),alone=1)),
 ('steady',toys(KA((-3.6,-.6,6.4),(-3.0,.2,6.3),(.6,4.1,5.7),(.6,3.9,5.7),36),dict(toyman=old('gentle',DRAW),boy=helper()),livefx=[PUP(ramp_(.08,.70))],**LMP,clock=(20,13),alone=1)),post=1.15)
# ================================================================ e: every day somebody new
B('e01',
 ('',tea(KA((5.0,12.8,8.8),(3.6,12.0,8.2),(-3.8,-.6,4.9),(-4.4,-.6,4.9),27),dict(boy=P((-1.8,.9),(-7,2),'excited',look='picker',p=A_(aR=(1.35,-.9,7.4),kR='open',aL=(-1.0,-.4,4.1)),loop='wave'),picker=P((-7.6,1.6),(-1.2,1.6),'laughing',look='boy',p=A_(aL=(-1.2,-1.2,6.0),aR=(1.0,-1.3,5.2),kL='open',kR='open')),picker2=P((-13.5,2.4),(-4,2),'happy',look='boy')),livefx=[door(TD,r=PI_,a=1.),onback('basketb','picker',s=.95),onback('basketb','picker2',s=.95)],**TEA)),
 ('Every night',dune(KA((-4.0,-16.5,4.0),(-5.0,-14.5,4.2),(-7.8,0,4.2),(-7.8,0,4.4),27),dict(boy=P((-11.6,-.6),(-7.5,-3),'laughing',b='stand',look='trader',seat=1.35,legs='cross',loop='laugh',p=A_(aL=(-.6,-1.4,4.6),aR=(.6,-1.4,4.6),kL='relax',kR='relax')),trader=P((-3.2,-.4),(-7.5,-3),'chuckling',seat=1.35,look='boy',legs='cross',talk='lively')),livefx=[fx.fire((-7.5,-2.4,.3),1.15),camel_((-8.6,7.6),0,0,1.05),put('log2',(-11.6,.1),0) if 0 else fx.smoke((-7.5,-2.4,2.),.5,'#6E6A78',6,7.)],mood='night',alone=1)),post=.45)
# ================================================================ f: the last door
GEAR=[onhead('goggles','boy',(0,0,.02),(0,0,0),1.285),onback('ropecoil','boy',(.0,0.,4.9),(0,28,0),.86)]
GUP=[onhead('goggles','boy',(0,.04,.52),(-20,0,0),1.20),GEAR[1]]
NGT=dict(mood='lamp',clock=(21,15),alone=1); BR_=PI_/2; DN=door(BD,r=-PI_/2,a=0.)
B('f01',
 ('',den(KA((1.4,-11.6,2.4),(2.0,-11.0,2.6),(6.8,-6.4,6.3),(7.0,-6.4,6.6),24),dict(boy=P((6.2,-6.4),-.35,'determined',g='hips',look=(3,-11,6))),livefx=[DN,GUP[0],GEAR[1]],**NGT)),
 ('Goggles',den(K('mcu','boy',az=-6,h=.0,move='push',lens=42),dict(boy=P((6.2,-6.4),-.35,'confident',look=(4,-12,8),p=A_(aL=(-1.12,-.75,7.9),aR=(1.12,-.75,7.9),kL='grip',kR='grip',dL=(.4,-.2,.8),dR=(-.4,-.2,.8)))),livefx=[DN,GEAR[0],GEAR[1]],**NGT)),
 ('Rope',den(KA((4.2,-12.0,6.2),(4.6,-11.6,6.2),(6.4,-6.4,6.0),(6.5,-6.4,6.1),30),dict(boy=P((6.2,-6.4),-.2,'smirk',hold=[('ropecoil','R','main',(0,0,0),.50)],p=A_(aL=(-1.15,-.38,4.30),kL='fist',aR=(1.45,-1.0,5.3)),look=(7,-12,6))),livefx=[DN,GEAR[0]],**NGT)),
 ('Maybe a',den(KA((-.6,-11.2,6.2),(.6,-10.8,6.0),(8.6,-7.4,5.4),(9.0,-7.4,5.4),30),dict(boy=P((6.9,-7.5),PI_/2,'excited',look=(10.4,-8,6.4),p=A_(aL=(-1.15,-1.72,5.0),kL='pre',dL=(-.1,-1,.02),aR=(1.0,.3,4.6),kR='fist',cp=.12,fL=(-.4,-.6,0),fR=(.4,.7,0)))),livefx=[DN,*GEAR],glows=[((9.6,-7,1.),(1.,.45,.12),1.1)],**NGT)),post=.55)
da=lambda f='smile',**k:P((-3.75,1.4),PI_/2,f,**{**dict(seat=2.9,look=(0,1.4,3.9)),**k})
CB=put('chessm',(0,1.4),3.6,(0,0,0),.98); FI=[fx.fire((12.6,1.1,.55),.95,smoke=0)]
ST=dict(mood='lamp',alone=1)
B('f02',
 ('',study(KA((-3.6,-9.0,4.4),(-4.4,-8.4,4.4),(-12.6,-4.8,5.4),(-12.2,-4.8,5.4),30),dict(boy=P((-12.3,-4.6),PI_/2,'hyped',p=A_(aL=(-1.6,-.9,6.6),aR=(1.7,-.6,5.6),kL='fist',kR='open',fL=(-.6,-.8,0),fR=(.6,.6,0)),look=(-3,-6,6),k=[(.62,.2,'f:confused')])),livefx=[door(GD,r=BR_,a=ramp_(.0,.34)),*GEAR]+FI,clock=(21,16),**ST)),
 ('your own',study(KA((11.6,-10.4,8.2),(12.2,-10.8,8.6),(-3,0,4.2),(-3,0,4.0),20),dict(boy=P((-10.4,-4.6),PI_/2,'unimpressed',look=(0,-2,5),p=A_(aL=(-1.0,-.3,3.9),aR=(1.0,-.3,3.9))),dada=da('neutral')),livefx=[door(GD,r=BR_,a=1.),CB,GUP[0],GEAR[1]]+FI,clock=(21,16),**ST)),pre=.12,post=.75)
B('f03',
 ('',study(KA((-5.9,3.0,7.0),(-6.4,2.2,7.0),(-10.8,-4.4,6.4),(-10.8,-4.4,6.5),30),dict(boy=P((-10.9,-4.3),(-7.4,.6),'annoyed',look=(-7,-1,8),p=A_(aL=(-1.45,-.9,4.9),aR=(1.45,-.9,4.9),kL='open',kR='open',dL=(-.7,-.6,.1),dR=(.7,-.6,.1),eL=(-1,.4,-.6),eR=(1,.4,-.6)),k=[(.5,.2,dict(ht=.16))])),livefx=[door(GD,r=BR_,a=.85),*GUP]+FI,clock=(21,17),**ST)),
 ('Until you',study(KA((2.6,-10.0,5.8),(1.4,-8.0,5.5),(-1.6,1.3,4.8),(-2.0,1.3,4.8),32),dict(dada=da('thoughtful')),livefx=[CB]+FI,clock=(21,17),**ST)),
 ('Alone',study(K('mcu','dada',az=-56,h=.1,move='push',lens=42,amt=.35),dict(dada=da('nostalgic',look=(0,1.4,4.2),p=dict(cp=.10))),livefx=[CB]+FI,clock=(21,17),**ST)),
 ('With a chess',study(KA((-4.4,-3.0,8.0),(-3.4,-2.4,7.5),(1.2,1.6,3.7),(1.8,1.6,3.6),30),dict(dada=da('thoughtful')),livefx=[CB]+FI,clock=(21,17),**ST)),post=.65)
B('f04',
 ('',study(KA((5.2,-1.6,6.2),(4.6,-1.2,6.0),(-.9,1.4,4.9),(-.8,1.4,4.9),34),dict(dada=da('gentle',take=[dict(th='kingw',hand='L',grip='main',world=1,s=.8,own=0,keys=[(0,(-1.3,.5,5.3),(0,0,0)),(.62,(-.995,1.54,3.79),(0,0,0))],on=(0,.74))])),livefx=[CB]+FI,clock=(21,18),**ST)),
 ('every single',study(K('mcu','boy',az=-14,h=.0,move='push',lens=44,amt=.4),dict(boy=P((-7.2,-3.6),(-2,2),'worried',look='dada',k=[(.5,.4,'f:tender')])),livefx=GUP+FI,clock=(21,18),**ST)),post=1.0)
bs=lambda f='warm',**k:P((3.75,1.4),-PI_/2,f,**{**dict(seat=2.8,look='dada'),**k})
CB2=put('chess',(0,1.4),3.6,(0,0,0),.98)
B('g01',
 ('',study(KA((-2.2,-9.2,5.8),(-1.6,-8.2,5.6),(0,1.4,4.9),(0,1.4,5.0),27),dict(dada=da('surprised',look='boy',k=[(.45,.3,'f:loving')]),boy=bs('warm',sit=(.0,.42),p=A_(aL=(-.8,-1.4,4.4),aR=(.8,-1.4,4.4),kL='relax',kR='relax'))),livefx=[CB2,GUP[0]]+FI,clock=(21,20),**ST)),
 ('It just took',study(K('mcu','dada',az=-38,h=.1,move='push',lens=42),dict(dada=da('loving',look='boy',k=[(.25,.35,dict(cp=.05,ht=.07))]),boy=bs('happy')),livefx=[CB2,GUP[0]]+FI,clock=(21,21),**ST)),
 ('the long way',study(KA((-10.0,-6.4,5.8),(-11.6,-7.6,6.2),(0,1.6,4.4),(0,1.6,4.6),25),dict(dada=da('laughing',look='boy',loop='laugh'),boy=bs('laughing',p=A_(aL=(-.8,-1.7,4.6),aR=(.45,-2.1,4.6),kR='pre',kL='relax'))),livefx=[CB2,GUP[0]]+FI,clock=(21,24),**ST)),pre=.35,post=.35)
B(None,('',study(KA((-13.1,-4.9,6.0),(-13.75,-4.95,6.0),(0,1.0,4.9),(0,.6,5.0),23),dict(dada=da('chuckling',look=(0,1.4,4.)),boy=bs('happy',look=(0,1.4,4.),p=A_(aL=(-.8,-1.7,4.6),aR=(.45,-2.1,4.6),kR='pre',kL='relax'))),livefx=[door(GD,r=BR_,a=ramp_(.18,.86,1.,.0),deep=2),CB2,GUP[0]]+FI,clock=(21,40),**ST)),d=3.4)
START=0; END=T[0]; KEY=set(); HITS=[]
