"""Places, cameras and habits that come again and again in 'hear'."""
from cine import *
import numpy as np
import things,wonder,fx,doorway,waitkit,farland,moving,hearkit,hearland
from animals import *; from hearkit import *
from wonder import onhead,M_
from doorway import camel_
from waitkit import pengu
INSIDE.update(foyer=(-11.2,12.4,-12.4,8.4,.5,12.4),loft=(-9.6,9.6,-11.6,8.4,.5,9.6))
PRO=dict(dog=1.35,cat=.6,bird=.45,cow=1.7,rat=.5)
def sh_(n):
    """a place; a camera that looks at a point near an animal's head looks at the head itself, from in front of the nose"""
    g=sh(n)
    def f(c,cast=None,**k):
        w=c.get('who')
        if c.get('fix') is None and isinstance(w,tuple) and not isinstance(w[0],str) and not isinstance(c['size'],str):
            B_=[x for x in k.get('livefx',[]) if hasattr(x,'head') and math.dist(x.head,w)<4.2]
            if B_: x=min(B_,key=lambda x:math.dist(x.head,w)); c=dict(c,who=x.head,size=c['size']+PRO[x.kind]*x.k*36/(c['lens'] or 34))
        return g(c,cast,**k)
    return f
foy,riv,fld,flx,lof,zo,tn,den,town,home,klas,coach=[sh_(n) for n in('foyer','river','flood','floodx','loft','zoo','townn','den','town','home','klas','coach')]
H2=PI_/2; A_=lambda **k:dict(k,_arms=1); G=.30
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*at,z),e),s))
bis=lambda at,r=0.,**k:dog_('biscuit',at,r,**k); lun=lambda at,r=0.,**k:dog_('luna',at,r,**k); cat=lambda at,r=0.,**k:cat_('madam',at,r,**k)
N_,S__,E_,W__=PI_/2,-PI_/2,0.001,PI_      # where an animal looks
# ---- the class and the bus
def desk(i,j): return (-10.2+i*6.0,3.2-j*5.0-2.4)
def pupil(k,i,j,f='neutral',**kw): return {k:P(desk(i,j),PI_,f,seat=2.35,**{**dict(look=(-1.5,12.6,8.4)),**kw})}
def lesson(seed=1,skip=(),fs=('neutral','focused','bored','curious','smile'),**kw):
    N=['stu0','stu1','stu2','stu3','stu4','stu5','stu6','stu7','stu8','stu9','stu10','stu11','nerd','sporty']; C={}; r=random.Random(seed); cells=[(i,j) for j in range(4) for i in range(4) if (i,j) not in skip]
    for k,(i,j) in zip(N,cells): C.update(pupil(k,i,j,r.choice(fs),bg=1,**kw))
    return C
SEATS=[(-14.5+i*4.4,s*q) for i in range(6) for s in(-1,1) for q in(1.55,3.35) if not (i>=5 and s<0)]
def ride(seed=1,skip=(),n=12):
    N=['aunty0','uncle1','stu3','stu6','worker','aunty1','uncle2','stiff','rider','stu9','uncle0','aunty2','lass','sporty']; r=random.Random(seed); C={}; S_=[s for s in SEATS if s not in skip]; r.shuffle(S_)
    for k,(x,y) in zip(N[:n],S_): C[k]=P((x+.1,y),H2,r.choice(('neutral','smile','happy')),seat=2.55,bg=1,look=(x+9,y*(1.6 if abs(y)>2 else .4),5.4))
    return C
def street(seed=1,av=(),D=3.,z0=(-30,30),n=8,south=4,walk=.62):
    N=['aunty0','uncle0','stu2','stu5','worker','aunty1','uncle1','stu8','aunty2','uncle2','rider','lover','stiff','late','stu7','kidA']; r=random.Random(seed); r.shuffle(N); C=crowd(N[:n],(z0[0],z0[1],9.7,12.6),seed,G,walk,D=D,avoid=[*av,*[(x,11.0) for x in(-42,-9.6,24,57)],(-17.5,12),(-22.5,11.4),(20.5,13),(12,13),(3.6,12.4),*[(x,10.) for x in(-58,-26,8,40)]],gap=2.5); C.update(crowd(N[n:n+south],(z0[0],z0[1],-12.4,-9.6),seed+9,G,.8,D=D,avoid=[*av,(18.6,-10.6)],gap=2.6)); return C
def visitors(seed=1,av=(),area=(-34,34,-9,0),n=8,D=3.):
    N=['aunty0','kidA','uncle0','stu5','lass','aunty1','kidB','uncle1','rider','oldie','late','tiny','gopi']; r=random.Random(seed); r.shuffle(N); return crowd(N[:n],area,seed,.05,.55,D=D,avoid=av,gap=2.8)
# ---- the hall. DP: where he sits at the door
DP=(.2,3.6)
def FO(c,cast=None,*fx_,m='lamp',h=(21,0),door=0,**k): return foy(c,cast or {},livefx=[hdoor_(door),*fx_],**{**dict(mood=m,clock=h,alone=1),**k})
F_BACK=lambda k=0:KA((.3,-9.6+k,4.6),(.3,-6.2+k,4.0),(.2,8.0,4.4),(.2,8.0,4.0),27)            # behind him, the door in front
F_LOW=lambda:KA((3.6,-6.0,1.3),(2.4,-4.4,1.5),(-.2,7,3.6),None,24)
F_FACE=lambda l=38,x=1.2:KA((x+.5,8.3,3.9),(x,8.2,3.6),(.1,4.6,3.2),(.1,4.7,3.3),l*.84)           # from the door: the faces of those who wait
F_TWO=lambda l=26:KA((-.2,8.4,5.0),(-.7,8.35,4.7),(-1.1,3.0,4.0),None,l*.80)
F_WIDE=lambda:KA((6.8,-10.6,8.4),(4.8,-9.4,7.0),(-1.6,5.4,4.4),None,21)
SIT=lambda f='gentle',at=(-2.3,3.4),rot=PI_,**k:{'boy':P(at,rot,f,**{**dict(seat=.62,legs='cross'),**k})}
# ---- his room at night
BED=(1.9,3.5); D_BED=lambda l=32:KA((-3.6,-5.2,5.6),(-2.6,-4.2,5.4),(1.8,3.8,4.9),None,l)
NIG=lambda h=3,m=0:dict(mood='night',clock=(h,m),alone=1)
# ---- the river. WL: the stream of cows in the flood, from the path to the mill
COWS=[(17.6+.5*math.sin(i*2.),5.6+i*3.35) for i in range(6)]; CZ=-2.55
def herd(talk=None,look=None,f='calm',z=CZ,**k): return [cow_('cow%d'%i,p,PI_+.10*math.sin(i*3),z=z+.12*math.sin(i*1.7),look=look,f=f,talk=(talk if i==0 else 0) or 0,**k) for i,p in enumerate(COWS)]
RAIN=lambda x=0,y=0,n=260:moving.rain((x-24,x+24,y-22,y+22),n,20)
ST=dict(mood='storm',alone=1); FOG=dict(c='#4A5A7E',d=.006,z0=4.,h=26.)
MEAD=[('cow0',(-1.6,-9.6),N_-.15),('cow1',(3.6,-9.9),N_+.1),('cow2',(8.8,-10.6),N_+.35),('cow3',(-7.0,-11.4),N_-.3)]
def meadow(talk=None,look=None,f='calm',jaw=None): return [cow_(w,a,r,look=look if i<3 else None,f=f,talk=talk if (i==0 and talk) else 0,jaw=(jaw(i) if jaw else None)) for i,(w,a,r) in enumerate(MEAD)]
WALLAT=(-10.,-14.4); TOPZ=5.42
WALL=put('cwall',WALLAT,G,(0,0,180)); cw=lambda x=-9.4,r=N_,**k:cat((x,-14.4),r,z=TOPZ+G,**k)
RUNP=A_(cp=.22)
OPEN=A_(aL=(-1.5,-.8,5.6),aR=(1.5,-.8,5.6),kL='open',kR='open',dL=(-.3,-.5,.8),dR=(.3,-.5,.8))
PH=lambda z=5.4:dict(hold=[('phone1','R','main',(0,0,0),.62)],p=A_(aR=(.42,-1.45,z),aL=(-1.25,-.35,4.1),hp=.25))
