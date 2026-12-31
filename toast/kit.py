"""Places, cameras and habits that come again and again in 'toast'."""
from cine import *
import numpy as np
import things,wonder,fx,moving,hearkit,blinkkit,darkkit,darkland,toastkit,dragon,dragonland,toon,vehicles
from animals import *; from hearkit import *; from blinkkit import *; from darkkit import *
from toastkit import *; from speedkit import sbus_,wind_; from waitkit import onfeet; from wonder import M_
from dream import moonz
import cine
for n,b in dict(ruin=(-13.2,13.2,-11.9,8.4,.7,12.1),flat=(-8.4,8.4,-9.1,6.4,.7,10.8)).items(): cine.INSIDE[n]=b
ruin,bath,gorge,flat,abovn,elm,den,dend,home,town,townn,klas,yard,ward,hill,brine,incl,orbit,foyer=[sh(n) for n in('ruin','bath','gorge','flat','abovn','elm','den','dend','home','town','townn','klas','yard','ward','hill','brine','incloud','orbit','foyer')]
cine.INSIDE['dend']=cine.INSIDE['den']; abovn=sh('abovn','night')
sunsp=sh('sunsp'); H2=PI_/2; A_=lambda **k:dict(k,_arms=1); AL=dict(alone=1); live=toastkit.live
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*(at(q) if callable(at) else at),z(q) if callable(z) else z),e(q) if callable(e) else e),s))
ramp=lambda a,b,x0=0.,x1=1.:(lambda q:x0+(x1-x0)*(lambda k:k*k*(3-2*k))(max(0.,min(1.,(q-a)/(b-a)))))
C2=lambda p,t,l=30,**k:KA(p,p,t,None,l,**k)                       # a camera that stands
CM=lambda p0,p1,t0,t1=None,l=30,l1=None,**k:KA(p0,p1,t0,t1,l,l1,**k)      # a camera that goes
BR=-H2                                                             # the dragon looks to the camera
def TO(at=(0,0),r=BR,s=.9,age=0.,**k): return drg_('toast',at,r,s=s,age=age,**k)
OP=dict(kL='open',kR='open'); HUG=dict(aL=(-.55,-1.7,5.2),aR=(.55,-1.7,5.2),kL='flat',kR='flat')
UPA=A_(aL=(-1.5,-.7,8.0),aR=(1.5,-.7,8.0),**OP); XA=A_(aL=(.35,-1.35,5.0),aR=(-.35,-1.25,4.7),kL='fist',kR='fist')      # arms up; arms crossed
FACEP=A_(aL=(-.95,-1.3,6.9),aR=(.95,-1.3,6.9),**OP)
AH=A_(aL=(-1.7,-.3,3.9),aR=(1.7,-.3,3.9),kL='fist',kR='fist')      # hands on the hips
PT=lambda x=.7,z=6.6,**k:A_(aR=(x,-1.75,z),kR='point',aL=(-1.1,-.4,4.0),**k)
# ---- the burnt living room: the two on the sofa, the inspector on a chair
SO=(0.,-1.4); SB=lambda f,w='boy',**k:{w:P((-1.9,-1.75),0,f,seat=2.72,**{**dict(look=(-7,-6,5.5)),**k})}; SS=lambda f,w='sister',**k:{w:P((1.7,-1.75),-.05,f,seat=2.72,**{**dict(look=(-7,-6,5.5)),**k})}
IN=(-8.2,-6.6); IR=2.35; IP=lambda f,w='insp',**k:{w:P(IN,IR,f,seat=2.5,**{**dict(look='boy'),**k})}
SOF=put('sofabn',SO); CHR=put('stoolr',IN,0.,(0,0,0)); SMK=fx.smoke((3.2,8.6,.6),.8,'#5A5662',9,7.,.16,.34); SMK2=fx.smoke((-3.9,-2.6,2.9),.42,'#6A6672',7,4.5,.2,.35)
RU=lambda *m,**k:dict(dict(alone=1,livefx=[SOF,CHR,SMK,SMK2,*m]),**k)
from things import COL,BUILD,rod,blob,box,sweep
BUILD['stoolr']=lambda:[box((2.3,2.1,.25),(0,0,2.45),'wood',b=.08)]+[rod([(sx*.95,sy*.85,0),(sx*.85,sy*.75,2.4)],.11,'wood2') for sx in(-1,1) for sy in(-1,1)]+[rod([(-.9,sy*.8,1.1),(.9,sy*.8,1.1)],.07,'wood2') for sy in(-1,1)]
FP=dragonland.FOOT; RING=lambda at,z=-.62:(lambda T,s,u,q,t:live(T,'tape',[(sweep(np.stack([1.25*np.cos(a),1.25*np.sin(a),a*0],1),.42,m=16,side=(0,0,1),cap=(0,0)),k,None,.9) for a,k in((np.linspace(0,2*PI_,41),'red'),)],Matrix.Translation((at[0],at[1],z+.10*math.sin(t*2))),1.) and None)
# ---- the street
GD=(3.0,4.0)          # the garden before the house (elm): x -12..12, y 0..10; the porch roof x -11..3, y 7..12, z 12.9..14.7
PRZ=lambda y:12.95+(y-7.)*.35
WLK=lambda k,at,to,f,**kw:{k:W(at,to,f,**kw)}
PARK=lambda n,x,y,r=0.,z=0.,s=1.:(lambda T,sh_,u,q,t:moving.put(T,n,x,y,r,0.,z,0,s))
JP=lambda ph=0.:[(.08+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.40+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.72+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6)))]
def jump(at,rot,f='joy.9 loud',ph=0.,**k): return P(at,rot,f,**{**dict(p=UPA,k=JP(ph)),**k})
DUCK=lambda at,r=0.,z=0.,**k:bird_('duck',at,r,z=z,**{**dict(s=1.),**k})
animals_=toastkit.animals; animals_.PAL['duck']=dict(c='scl',l='lun2',w='scl',n='grn2_' if 0 else 'scl',f='orr',b='orr',ey='scl',s=1.45,bk=1.5)
# ---- his room
BEDT=lambda at,z=0.,r=0.:put('bedp',at,z,(0,0,r)); BRD=lambda n,at,z,e=(0,0,0),s=1.:put(n,at,z,e,s)
SHDW=lambda q:0
SPIN=lambda q:0
def steam2(at,s=.6): return steam_(at,s,.26)
RAIN=lambda c,n=360,**k:rainfall_(c,n=n,**k)
LAMPS=lambda L,**k:beamsearch_(L,**k)
BW=dict(tint=(1.02,.93,.76))      # old pictures
# ---- the nights
NT=dict(mood='night',alone=1); MN=moon_((70,170,66),17.); MN2=moon_((-40,150,52),15.)
def bedon_(D,k=1.):
    """his bed on the dragon's back, tied with washing lines"""
    def f(T,sh_,u,q,t):
        M=D.mat(q,t); kk=D.k; Z=(2.42 if D.pose=='fly' else 2.45)*kk; T.P.t.put('bedp',M@Matrix.Translation((-.15*kk,0,Z)),k)
        g=[(np.concatenate([sweep(np.array([[x,2.45*k*C_(a)*1.03 if 0 else y,z] for y,z in L]),.07,m=6) for _ in(0,)]),'white',None,.4) for x in(-.15*kk-2.6*k,-.15*kk+2.4*k) for L in ([(-2.5*k,Z+3.1*k),(-2.75*k,Z+1.2*k),(-1.02*kk*.86,Z-.35*kk),(-.62*kk,Z-1.25*kk),(0,Z-1.55*kk),(.62*kk,Z-1.25*kk),(1.02*kk*.86,Z-.35*kk),(2.75*k,Z+1.2*k),(2.5*k,Z+3.1*k),(0,Z+3.2*k),(-2.5*k,Z+3.1*k)],)]
        live(T,'tapebl',g,M,1.)
    return f
def ONB(D,dx,dy,f,k=1.,**kw):
    """sits on the bed: dx along it (+ = towards his head)"""
    kk=D.k; Z=(2.42 if D.pose=='fly' else 2.45)*kk; return dict(dict(at=(0,0),rot=H2,b='stand',k=[],f=f,noblob=1,seat=.25,legs='cross',stiff=1.),**{**kw,'in':(D,(-.15*kk+dx*k,dy*k,Z+2.75*k))})
C_=math.cos
def gust_(n=26,sp=60.,area=(-26,26,-10,30,2,22),d=(-1,0,0),seed=1):
    """threads of air that race past"""
    R=random.Random(seed); D=[(R.uniform(area[0],area[1]),R.uniform(area[2],area[3]),R.uniform(area[4],area[5]),R.random(),R.uniform(2.5,6.)) for _ in range(n)]
    def f(T,s,u,q,t):
        L=area[1]-area[0]
        for i,(x,y,z,p,l) in enumerate(D):
            k=((t*sp/L)+p)%1; X=area[1]-L*k if d[0]<0 else area[0]+L*k; live(T,'wispg',[(sweep(np.array([[X,y,z],[X+l*.5,y,z+.1],[X+l,y,z]]),[.01,.05,.01],m=5),'white',None,0.)],Matrix.Identity(4),1.)
    return f
def cloudsby_(n=9,sp=40.,area=(-60,60,6,40,-8,16),c='#C8D2F0',a=.5,seed=2,r=6.):
    R=random.Random(seed); D=[(R.uniform(area[0],area[1]),R.uniform(area[2],area[3]),R.uniform(area[4],area[5]),R.random()) for _ in range(n)]
    def f(T,s,u,q,t):
        L=area[1]-area[0]
        for i,(x,y,z,p) in enumerate(D):
            X=area[1]-L*(((t*sp/L)+p)%1); [fx.puff(T,(X+j*r*.7,y+.6*math.sin(j*2.),z+.5*math.cos(j*1.7)),r*(.8+.3*math.sin(i+j)),c,a,i*7+j,t*.05+j) for j in range(4)]
    return f
