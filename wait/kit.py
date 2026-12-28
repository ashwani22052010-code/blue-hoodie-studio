"""Places, cameras and habits that come again and again in 'wait'."""
from cine import *
import things,wonder,fx,doorway,waitkit,farland,moving
from wonder import onhead,M_
from doorway import door,camel_,snowfall,onback,paint,ramp_
from waitkit import lookout,jars,pengu,train,prints,onfeet,Line,blow
dune,snow,tea,toys,study,den,home,orb,pick,ice,vol,cinema=[sh(n) for n in('dune','snowstop','teahill','toyshop','study','den','home','orbit','pickles','floe','crater','cinema')]
A_=lambda **k:dict(k,_arms=1)
put=lambda n,at,z,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*at,z),e),s))
when_=lambda q0,q1,f:(lambda T,sh_,u,q,t:f(T,sh_,u,q,t) if q0<=q<q1 else None)
H2=PI_/2
# ---- the red door in every place: where it stands, how it is turned
BD=(10.35,-7.0); DD=(12.,11.5); SD=(6.6,8.6); TD=(0.,-1.4); GD=(-12.9,-4.6); PD=(-9.2,-5.4); OD=(-11.6,.6); FD=(-4.5,3.6); CD=(0.,-5.6)
def bdoor(k='sand',a=0.,hot=0.): return lookout(BD,k,r=-H2,a=a,hot=hot)
ddoor=lambda a=0.,deep=0:door(DD,a=a,deep=deep); sdoor=lambda a=0.,deep=0:door(SD,a=a,deep=deep); tdoor=lambda a=0.,deep=0:door(TD,r=PI_,a=a,deep=deep); gdoor=lambda a=0.,deep=0:door(GD,r=H2,a=a,deep=deep); pdoor=lambda a=0.,deep=0:door(PD,r=H2,a=a,deep=deep); odoor=lambda a=0.,deep=0:door(OD,z=.5,r=H2,a=a,deep=deep); fdoor=lambda a=0.,deep=0:door(FD,a=a,deep=deep); cdoor=lambda a=0.,deep=0:door(CD,r=PI_,a=a,deep=deep)
# ---- moods of the day
DAY=dict(clock=(9,30),alone=1); NIG=lambda h=21,m=40:dict(mood='lamp',clock=(h,m),alone=1); SN=dict(mood='night',alone=1); ST=dict(mood='storm',alone=1,fog=dict(c='#5E719C',d=.012,z0=9.,h=30.)); LMP=lambda m=10:dict(mood='lamp',clock=(20,m),alone=1); TEA=dict(mood='dawn',alone=1); DU=dict(alone=1); PK=dict(clock=(10,40),alone=1); IC=dict(alone=1); OB=dict(alone=1)
HM=lambda h=8,m=0,mood='day':dict(clock=(h,m),mood=mood)
WARM=lambda h=20,m=30:dict(mood='lamp',clock=(h,m),alone=1); DULL=lambda h=8,m=10:dict(mood='dull',clock=(h,m),alone=1); COLD=lambda h=21,m=17:dict(mood='cold',clock=(h,m),alone=1)
# ---- his room
D_THRU=lambda:KA((-5.4,-9.6,6.2),(-4.2,-9.2,6.1),(9.4,-6.9,5.3),None,27)      # past him, at the door
D_SIDE=lambda:KA((9.0,-1.0,6.5),(8.6,-1.8,6.4),(6.7,-7.4,5.9),None,30)         # his face, the door at the right
# the open leaf stands to the north of the frame, so a face at an open door is looked at from the south-west
D_OPEN=lambda x=5.4,y=-6.4,l=27:KA((x-6.2,-11.6,5.9),(x-5.4,-11.2,5.8),(x,y,5.3),None,l)
D_KNOB=lambda:KA((5.2,-11.9,5.9),(5.8,-11.6,5.8),(9.5,-8.7,5.0),None,42)
D_WIDE=lambda:KA((-8.6,-3.4,7.4),(-7.4,-4.0,7.0),(6.0,-6.6,5.0),None,23)
D_HERO=lambda:KA((1.4,-11.6,2.6),(2.0,-11.0,2.8),(6.6,-6.6,6.2),(6.8,-6.6,6.5),24)
KNOB=A_(aL=(-1.15,-1.72,5.0),kL='pre',dL=(-.1,-1,.02),aR=(1.0,-.4,4.1))
BP=(6.9,-7.5)
at_door=lambda k='boy',f='curious',**a:{k:P(BP,H2,f,**{**dict(look=(10.2,-8,6.2),p=KNOB),**a})}
near=lambda k='boy',f='amazed',at=(4.4,-5.2),**a:{k:P(at,(10,-7),f,**{**dict(look=(10,-7,5.5)),**a})}
GON=lambda k='boy':onhead('goggles',k,(0,0,.02),(0,0,0),1.285)
GUP=lambda k='boy':onhead('goggles',k,(0,.04,.52),(-20,0,0),1.20)
ROPE=onback('ropecoil','boy',(.0,0.,4.9),(0,28,0),.86)
# ---- the sitting room
da=lambda f='smile',**k:P((-3.75,1.4),H2,f,**{**dict(seat=2.9,look=(0,1.4,3.9)),**k})
ma=lambda f='smile',**k:P((3.75,1.4),-H2,f,**{**dict(seat=2.85,look=(0,1.4,3.9)),**k})
bs=lambda f='warm',**k:P((3.75,1.4),-H2,f,**{**dict(seat=2.8,look='grandpa'),**k})
CB=put('chess',(0,1.4),3.6,(0,0,0),.98); FI=fx.fire((12.6,1.1,.55),.95,smoke=0); GP=put('gframe',(-1.3,9.86),8.7,(0,0,0),.95); NL=put('nail',(-1.3,9.94),9.6); CO=put('coats',(4.2,1.4),0.,(0,0,-90))
HOMEY=[CB,FI,GP]; GONE=[CB,NL,CO]
S_WIDE=lambda:KA((-2.4,-9.6,6.0),(-1.8,-8.6,5.8),(0,1.4,5.0),(0,1.4,5.1),26)
S_DOOR=lambda:KA((11.6,-10.4,8.2),(12.2,-10.8,8.6),(-3,0,4.2),(-3,0,4.0),20)
S_PIC=lambda:KA((-1.6,.6,8.3),(-1.45,1.6,8.5),(-1.3,9.9,8.7),None,30)
S_CHAIR=lambda:KA((-2.8,-3.6,6.6),(-2.2,-3.0,6.3),(4.0,1.5,4.4),None,30)
S_BOARD=lambda:KA((-4.4,-3.0,8.0),(-3.4,-2.4,7.5),(1.2,1.6,3.7),(1.8,1.6,3.6),30)
S_THREE=lambda:KA((2.6,-10.0,5.8),(1.4,-8.0,5.5),(-1.6,1.3,4.8),(-2.0,1.3,4.8),32)
GPA=lambda sz='mcu',az=-56,**k:K(sz,'grandpa',az=az,h=.1,**{**dict(move='push',lens=42),**k})
GMA=lambda sz='mcu',az=52,**k:K(sz,'grandma',az=az,h=.1,**{**dict(move='push',lens=42),**k})
# ---- the kitchen
STV=(-9.4,7.7); POT=put('souppot',(-10.7,9.85),4.32,(0,0,20),.80)
def steam(at=(-10.9,9.9,5.3),a=.5):
    return fx.smoke(at,.34,'#F4F6FA',9,3.4,.28,a,(.1,0))
H_STOVE=lambda:KA((-3.4,3.9,7.2),(-4.0,4.5,7.0),(-9.7,9.2,5.7),None,30)
H_TABLE=lambda:KA((-9.4,-11.6,7.0),(-9.8,-10.0,6.6),(-10.6,2.6,5.0),None,26)
sis=lambda f='neutral',**k:P((-13,3.9),.1,f,**{**dict(seat=2.65,sc=1.16),**k}); mum=lambda f='neutral',**k:P((-9,3.9),0,f,**{**dict(seat=2.65),**k})
# ---- the desert, the station, Walter, the others
CA=(-1.0,5.4); halter=lambda q=0:(CA[0]+7.2,CA[1],6.2)
def rope(k,hand,at,sag=.0):
    def f(T,sh_,u,q,t):
        a=Vector(at(q) if callable(at) else at); b=T.C[k].grip(hand).translation; n=7; P_=[a.lerp(b,i/n)-Vector((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]
        for p,r in zip(P_[:-1],P_[1:]): d=r-p; T.P.t.put('ropeu',Matrix.Translation(p)@d.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Diagonal((d.length*1.04,1,1,1)),1.)
    return f
farc=[moving.still('camst',(-34,30),.4,farland.duz(-34,30),1.1),moving.still('camst2',(-23,36),.2,farland.duz(-23,36),1.05)]
flk=lambda c,n=240:snowfall(c,n)
GB=(-17.9,9.1); BB=(-14.1,9.1)
girl=lambda f='worried',k='rosie',at=GB,**a:{k:P(at,0,f,**{**dict(seat=2.62,legs='tuck'),**a})}
bench=lambda f='warm',**a:{'boy':P(BB,0,f,**{**dict(seat=2.62),**a})}
LAP=A_(aL=(-.6,-1.35,4.3),aR=(.7,-1.35,4.3),kL='relax',kR='relax')
N_BENCH=lambda:KA((-14.6,-6.4,5.6),(-15.2,-4.2,5.4),(-15.7,9,4.9),(-15.7,9,4.8),33)
N_WIDE=lambda:KA((-2.,-20,7.5),(-5.,-17.5,6.6),(-9,10,6.6),(-12,10,5.6),25)
N_DOOR=lambda:KA((1.6,-7.4,5.2),(2.6,-5.2,5.4),(6.5,8.4,5.7),None,28)
N_GIRL=lambda sz='mcu',k='rosie',az=-18,**a:K(sz,k,az=az,h=.2,**{**dict(move='push',lens=44),**a})
W_=(-1.4,-4.4)
walt=lambda f='sad',at=W_,r=.0,**a:{'walter':P(at,r,f,**a)}
JH=dict(hold=[('pjar','LR',('main','other'),(0,0,0),1.05)],p=A_(aL=(-.42,-1.5,5.0),aR=(.42,-1.5,5.0)))
JB=dict(hold=[('pjar','LR',('main','lid'),(0,0,0),1.05)],p=A_(aL=(-.65,-1.35,5.6),aR=(.45,-1.5,6.3)))
P_WIDE=lambda:KA((3.4,-10.2,6.8),(2.6,-10.0,6.6),(-2.4,-1.0,4.9),None,21)
P_DOOR=lambda:KA((3.0,-7.4,5.8),(2.0,-7.1,5.8),(-8.6,-5.3,5.5),None,27)
def lidfly(at,q0=.12,v=9.):
    def f(T,sh_,u,q,t):
        w=max(0.,u-q0); 
        if w<1.1: T.P.t.put('plid',M_((at[0]+.8*w,at[1]-.6*w,at[2]+v*w-9.*w*w),(w*500,w*220,0)),1.25)
    return f
def tower(n0,n1,at=(5.4,-3.2),s=1.15):
    """jars that are put on each other, more and more"""
    def f(T,sh_,u,q,t):
        n=n0+(n1-n0)*q; 
        for i in range(int(n)+1):
            g=min(1.,n-i); k=i%6; z=(i//6)*1.36*s+(1-g)*2.4; x=at[0]+(k%3)*.98*s-.98*s; y=at[1]+(k//3)*.98*s; T.P.t.put('pjar',M_((x+.03*math.sin(i*7),y,z),(0,0,i*50)),s) if g>.02 else None
    return f
OP=(-9.,1.2)
TX_=-61.0; TY=-7.4; TZ=-2.06      # where they sit beside the rails
TRK=lambda a=0:KA((TX_+5.0,TY-13.5,1.6),(TX_+4.2,TY-12.0,1.4),(TX_-.4,TY,.9),None,32)
BZ=lambda c=(TX_,TY-4,-2.),n=380:blow(n,c)
kid=lambda f='worried',k='rosie1',at=(TX_-1.5,TY-.2),**a:{k:P(at,.0,f,**{**dict(z=TZ,seat=.62,legs='tuck'),**a})}
kboy=lambda f='sad',at=(TX_+1.7,TY-.2),**a:{'boy':P(at,.0,f,**{**dict(z=TZ,seat=.62,legs='tuck'),**a})}
DRF=put('drift',(TX_-.6,TY+3.4),-2.5,(0,0,0),1.15)
