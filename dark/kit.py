"""Places, cameras and habits that come again and again in 'dark'."""
from cine import *
import numpy as np
import things,wonder,fx,moving,hearkit,blinkkit,darkkit,darkland,toon
from animals import *; from hearkit import *; from blinkkit import *; from darkkit import *
from waitkit import pengu; from doorway import snowfall
from wonder import M_
import cine
for n,b in dict(lampr=(-11,11,-10.6,8.4,.7,11.6),gymn=(-26,26,-21,17,.7,19.5)).items(): cine.INSIDE[n]=b
elm,lampr,gymn,hill,pond,sunsp,den,home,town,yard,klas,obs=[sh(n) for n in('elm','lampr','gymn','hill','pond','sunsp','den','home','town','yard','klas','observatory')]
H2=PI_/2; A_=lambda **k:dict(k,_arms=1)
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*at,z),e),s))
SP=dict(alone=1)
dend=sh('dend'); townn=sh('townn'); moon=sh('moon'); cine.INSIDE['dend']=cine.INSIDE['den']; cine.INSIDE['observatory']=cine.INSIDE.get('observatory',(-13,13,-13,13,.7,14))
# ---- the old man's room: the bicycle, the photograph, the wire
BIKE=(1.4,1.4); BROT=-.5; RB=dict(aL=(-.62,-1.6,6.0),aR=(.62,-1.6,6.0),kL='fist',kR='fist',cp=.24,hp=-.10)
WIRE=wire_([(.9,-.9,.4),(.2,-1.5,.08),(-1.6,1.6,.08),(-2.7,5.4,.08),(-2.75,6.4,1.),(-2.9,6.5,3.2),(-3.8,6.9,3.85)])
def RI(who='ned',f='determined',rps=1.1,p=None,**k): return {who:P(BIKE,BROT,f,seat=SEATH,pedal=rps,p=A_(**{**RB,**(p or {})}),**k)}
LV=lambda rps=1.1,photo=0.,*more:[bike_(BIKE,BROT,rps),photo_(photo),WIRE,*more]
STILL=0.
hatb=lambda who='boyw',**k:hat_(who,**{**dict(s=.98,z=.52,y=.06,tilt=.14),**k})      # her hat on his head
hats=lambda who='sisw',**k:hat_(who,**{**dict(s=1.0,z=.40,y=.12,tilt=.22),**k})
WD=dict(alone=1); LQ=(-4.2,7.4,7.35)
door_in=lambda:(10.4,2.6)
# ---- the street
OW=(-3.6,-33.6,7.0); ODR=(6.,-31.2)
EX=lambda p0,p1,t,l=26:KA(p0,p1,t,None,l)
FLK=lambda c=(0,-14),n=300,**k:snowfall(c,n=n,**k)
COATS=['coat%d'%i for i in range(14)]; WEES=['wee%d'%i for i in range(10)]
# ---- the gym
def folk(seed=1,n=14,skip=(),faces=('worry.6 cold.5','sad.4 tired.6','cold.8','worry.8','tired.8'),area=(-22,22,-1,15),R=6.6,kids=6,at=(0.,2.5)):
    """people who sit and stand round the stove and look into the fire"""
    r=random.Random(seed); C={}; U=[tuple(p) for p in skip]
    for k in COATS[:n]+WEES[:kids]:
        for _ in range(80):
            a=r.uniform(-.35,PI_+.35); q=r.uniform(R,R+11.); x,y=at[0]+q*1.25*math.cos(a),at[1]+q*.72*math.sin(a)
            if area[0]<x<area[1] and area[2]<y<area[3] and all(math.dist((x,y),p)>3.1 for p in U): U.append((x,y)); C[k]=P((x,y),yaw((x,y),at),r.choice(faces),bg=1,look=(at[0]+r.uniform(-3,3),at[1]-2,4.5),p=A_(aL=(-.55,-1.35,5.4),aR=(.55,-1.30,5.1),kL='flat',kR='flat',cp=.10) if r.random()<.45 else {}); break
    return C
# ---- his room
D0=(1.2,-3.2); BEDB=lambda f='tired',**k:{'boyk':P((.9,6.9),-H2,f,lie=1,z=2.42,front=-.5,noblob=1,p=A_(aL=(-1.1,-.75,4.4),aR=(1.1,-.75,4.4),kL='relax',kR='relax',dL=(.2,-.3,-1),dR=(-.2,-.3,-1),ht=.25,uL=1.1,uR=1.1),**k)}; COV=put('cover',(2.7,6.9),3.35,(0,0,0),1.)
from things import COL,BUILD,TEX,rod,blob,box,lathe,sweep,spl
COL.update(alr='#E8453C',alf='#FBF8F0',crt='#F0A23C',crt2='#D98A2A',chs='#F6F4EE')
def curtain_(k):
    """two halves of a curtain before the west window; k 0 shut .. 1 open (or a function of q)"""
    def f(T,sh_,u,q,t):
        a=k(q) if callable(k) else k; g=[]
        for sd in(-1,1):
            w=3.9*(1-a)+.75*a; n=30; y=[sd*(4.1-w*i/n) for i in range(n+1)]; amp=.10+.22*a; g.append((np.array([[(.04+amp*math.sin(i*1.35+sd+(1-a)*.6*math.sin(t*3+i*.2)),y[i],z) for i in range(n+1)] for z in(12.0,9.,6.,3.4)]),'crt',None,.9))
        from animals import live; live(T,'tape',[(np.concatenate([G,G[::-1]+np.array([-.08,0,0])],0),*r_) for G,*r_ in g],Matrix.Translation((-10.45,0,0)),1.)
    return f
def alarm_(at,z=0.,r=0.,s=1.,ring=1.,hm=(7,0)):
    """a small red alarm clock that jumps"""
    def f(T,sh_,u,q,t):
        from animals import live; w=ring*math.sin(t*52); g=[(sweep(np.array([[0,-.30,0],[0,.30,0]]),1.0,m=40,side=(1,0,0),cap=(.06,.06)),'alr',None,1.),(sweep(np.array([[0,-.36,0],[0,-.31,0]]),.84,m=40,side=(1,0,0),cap=(.01,.01)),'alf',None,.6)]
        for i in range(12): a=i*math.pi/6; g.append((blob((.70*math.sin(a),-.375,.70*math.cos(a)),(.05,.015,.05) if i%3 else (.075,.015,.075),None,6,10),'black',None,.0))
        for l,w_,a in((.40,.055,(hm[0]%12+hm[1]/60)*math.pi/6),(.62,.038,hm[1]*math.pi/30)): g.append((sweep(np.array([[0,-.39,0],[l*math.sin(a),-.39,l*math.cos(a)]]),w_,m=8,side=(0,1,0)),'black',None,.0))
        for sd in(-1,1): g+=[(blob((sd*.62,0,1.02),(.38,.34,.30),rot_(0,sd*.6),14,22),'alr',None,.8),(sweep(np.array([[sd*.5,0,-.8],[sd*.78,0,-1.12]]),.09,m=10),'black',None,.6)]
        g.append((blob((.22*(1 if w>0 else -1)*ring,0,1.22),(.11,.11,.14),None,10,14),'black',None,.5)); live(T,'alarmc',g,Matrix.Translation((at[0]+.05*w,at[1],z+1.12*s+.05*abs(w)))@Matrix.Rotation(r,4,'Z')@Matrix.Rotation(.07*w,4,'Y'),s)
    return f
def rot_(a,b): return np.array((Matrix.Rotation(b,3,'Y')@Matrix.Rotation(a,3,'X')))
def sundisc_(P,r=14.,c='#FFE9A8'): return lambda T,s,u,q,t:(fx.ember(T,P,r,'#FFF8DC',1.),fx.ember(T,P,r*2.6,c,.45),T.glows.append((P,(1.,.75,.4),r*2.2))) and None
ramp=lambda a,b,x0=0.,x1=1.:(lambda q:x0+(x1-x0)*(lambda k:k*k*(3-2*k))(max(0.,min(1.,(q-a)/(b-a)))))
import darkland
def roadxy(y): return darkland.roadx(y),darkland.hz(darkland.roadx(y),y)+.12
from speedkit import sbus_
BUILD['snh_']=lambda:[(blob((-.6,0,2.25),(2.6,2.0,.45),None,14,24),'snh',None,.8),(blob((4.2,0,.35),(1.4,1.9,.28),None,12,20),'snh',None,.6)]
BUILD['stoolb']=lambda:[box((2.1,1.7,.24),(0,0,2.48),'sbw2',b=.06)]+[rod([(sx*.92,sy*.70,0),(sx*.74,sy*.55,2.4)],.11,'sbw') for sx in(-1,1) for sy in(-1,1)]+[rod([(-.84,sy*.6,1.1),(.84,sy*.6,1.1)],.07,'sbw') for sy in(-1,1)]
COL.update(qln='#C8573A'); BUILD['quiltn']=lambda:[(blob((-.1,0,.05),(1.5,1.35,.34),None,20,30),'qln',None,1.),(blob((1.05,0,-.95),(.42,1.28,1.25),None,18,26),'qln',None,1.)]
def J_(main,crowd_):
    """the people of the shot and a crowd behind them: nobody twice, nobody too near"""
    M=[(v['at'][0],v['at'][1]) for v in main.values()]; return {**{k:v for k,v in crowd_.items() if k not in main and all(math.dist(v['at'][:2],p)>3.3 for p in M)},**main}
COVUP=lambda a,b:(lambda T,s,u,q,t:T.P.t.put('cover',M_((2.7+ramp(a,b,0.,3.9)(q),6.9,3.35+ramp(a,b,0.,.55)(q)),(0,0,0)),1.))      # the blanket over his head
SIDE_=lambda k=1.,l=27,z=2.2,d=0.:KA((5.8+d,-2.6,z+.5),(5.4+d,-2.3,z+.3),(.8,.2,1.9*k),None,l)      # the pedals and the wheel, seen from the side
COL.update(dmn='#1E2750'); DMOON=lambda T,s,u,q,t:live(T,'tape',[(blob((0,0,0),(1.,1.,1.),None,30,44),'dmn',None,.35)],Matrix.Translation((45,-122,90)),11.) and None      # the moon without the sun: a dark ball before the stars
PARK=lambda n,x,y,r=0.,z=0.,s=1.:(lambda T,sh_,u,q,t:moving.put(T,n,x,y,r,0.,z,0,s)) # a vehicle that stands, with its wheels
