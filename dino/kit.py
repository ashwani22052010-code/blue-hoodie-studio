"""Places, cameras and habits that come again and again in 'dino'."""
from cine import *
import numpy as np
import things,wonder,fx,moving,hearkit,blinkkit,darkkit,darkland,toastkit,rex,dinokit,dinoland,toon,vehicles,animals
from animals import *; from hearkit import *; from blinkkit import *; from darkkit import *
from toastkit import *; from wonder import M_
import cine
from rex import rex_,INF
from dinokit import *
from dinokit import move,bb,bl,tb,R_
from mats import *
from mathutils import Matrix,Vector
S,C,PI=math.sin,math.cos,math.pi
cine.INSIDE.update(licence=(-16.3,16.3,-12.3,9.3,.7,13.4),musea=(-35,35,-19,21,.7,35)); cine.INSIDE['dend']=cine.INSIDE['den']
lic,mus,musd,front,ring_,elm0,den,dend,home,town,townn,brine,dune,square,ward,hill,river=[sh(n,*m) for n,*m in(('licence',),('musea','night'),('musea','day'),('musfront','night'),('ring',),('elm',),('den',),('dend',),('home',),('town',),('townn',),('brine',),('dune',),('square',),('ward',),('hill',),('river',))]
def elm(c,*a,**k):
    """our street: on its south side, from y=-34 on, stand the other houses: the camera stays before them and takes a wider lens"""
    if c.get('fix'):
        p0,p1,t0,t1,l0,l1,m=c['fix']
        def g(p,t,l):
            if p[1]>=-32.6: return p,l
            f=(-32.6-t[1])/(p[1]-t[1]); return tuple(t[i]+(p[i]-t[i])*f for i in range(3)),max(15.,l*f)
        (p0,l0),(p1,l1)=g(p0,t0,l0),g(p1,t1,l1); w=lambda p:(max(-12.5,min(9.,p[0])),*p[1:]) if p[1]<-21.5 else p      # two big trees on the south side, x=-18.5 and 17
        p0,p1=w(p0),w(p1); c=dict(c,fix=(p0,p1,t0,t1,l0,l1,m))
    return elm0(c,*a,**k)
H2=PI_/2; A_=lambda **k:dict(k,_arms=1); AL=dict(alone=1); live=toastkit.live; BR=-H2
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*(at(q) if callable(at) else at),z(q) if callable(z) else z),e(q) if callable(e) else e),s(q) if callable(s) else s))
ramp=lambda a,b,x0=0.,x1=1.:(lambda q:x0+(x1-x0)*(lambda k:k*k*(3-2*k))(max(0.,min(1.,(q-a)/(b-a)))))
CM=lambda p0,p1,t0,t1=None,l=30,l1=None,**k:KA(p0,p1,t0,t1,l,l1,**k); C2=lambda p,t,l=30,**k:KA(p,p,t,None,l,**k)
OP=dict(kL='open',kR='open'); UPA=A_(aL=(-1.5,-.7,8.0),aR=(1.5,-.7,8.0),**OP); XA=A_(aL=(.35,-1.35,5.0),aR=(-.35,-1.25,4.7),kL='fist',kR='fist')
AH=A_(aL=(-1.7,-.3,3.9),aR=(1.7,-.3,3.9),kL='fist',kR='fist'); FACEP=A_(aL=(-.95,-1.3,6.9),aR=(.95,-1.3,6.9),**OP)
PT=lambda x=.7,z=6.6,**k:A_(aR=(x,-1.75,z),kR='point',aL=(-1.1,-.4,4.0),**k); CHST=A_(aL=(-.35,-1.2,5.3),aR=(.35,-1.2,5.3),kL='flat',kR='flat')
JP=lambda ph=0.:[(.08+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.40+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.72+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6)))]
def jump(at,rot,f='joy.9 loud',ph=0.,**k): return P(at,rot,f,**{**dict(p=UPA,k=JP(ph)),**k})
BS=2.5; BZ=.42*BS      # the ball: a football for a boy
MB=('ballx',BS,(.40,0,.03),(0,0,20))      # in his mouth
def RX(at=(0,0),r=BR,s=2.6,**k):
    b=k.get('bite')
    if b and 'jaw' not in k: k['jaw']=(lambda q:.40*any(x[0]=='ballx' for x in b(q))) if callable(b) else .40*(b[0][0]=='ballx')
    return rex_('rex',at,r,s=s,**k)
class Rig:
    """something that carries a person: mat(q,t) -> matrix; 'in':(Rig(...),(x,y,z))"""
    afloat=1
    def __init__(s,f): s.f=f
    def mat(s,q,t=0.): return s.f(q,t)
IN=lambda rig,o=(0,0,0),f='joy.8',rot=H2,**k:dict(dict(at=(0,0),rot=rot,b='stand',k=[],f=f,noblob=1,stiff=1.),**{**k,'in':(rig,o)})
T_=lambda *p:Matrix.Translation(p); RZ=lambda a:Matrix.Rotation(a,4,'Z'); RX_=lambda a:Matrix.Rotation(a,4,'X'); RY=lambda a:Matrix.Rotation(a,4,'Y')
PARK=lambda n,x,y,r=0.,z=0.,s=1.,b=0.:(lambda T,sh_,u,q,t:moving.put(T,n,x,y,r,0.,(z(q,t) if callable(z) else z),0,s))
# ---- the office: the boy west of the counter, the clerk east of it; the window in the north x -10..2, z 4.8..12.4; clock at (11,9.95,10.6); counter top 4.95
CX,CT=dinoland.CX,dinoland.CT+.03; BO=(.35,-1.5); CL=(7.9,-1.5); PRO=(-7.6,-3.6); WIN=(-4.2,13.)
CK=lambda m,s=0,h=16:clock_((11.0,9.93,10.6),h,m,s,1.25)
DESK=lambda n=0:[put('form%d'%n,(4.1,-1.5),CT+.03,(-90,0,14),.62),put('bellx',(4.9,-4.6),CT,(0,0,0),.72),put('padx',(5.0,.2),CT,(0,0,80),.72),put('stampx',(5.1,1.5),CT+.72*.9,(0,0,70),.72)]
EYE=lambda s=3.0,x=-4.2,y=12.6,look='boy',dz=-5.3,r=0.,**k:RX((x-2.58*s,y),r,s,key='rxw',z=8.4+dz*s+.0,look=look,**{**dict(turn=.22),**k})      # his head outside the window, seen from the side
FRE=lambda s=2.6,x=-4.2,y=17.,dz=-5.05,**k:RX((x,y+2.58*s*.0),BR,s,key='rxf',z=8.2+dz*s,**k)                              # his face outside the window, towards us
def OF(m=50,s=0,n=0,*fx_,**k): return dict(dict(alone=1,clock=(16,int(m)),livefx=[CK(m,s),*DESK(n),*fx_]),**k)
def BOY(f='joy.8 fear.3',w='boy',at=BO,rot=H2,**k): return {w:P(at,rot,f,**{**dict(look='clerk'),**k})}
def CLK(f='doubt.5 calm',at=CL,rot=-H2,**k): return {'clerk':P(at,rot,f,**{**dict(look='boy',p=A_(aL=(-.55,-1.5,5.0),aR=(.55,-1.55,5.0),kL='flat',kR='grip'),hold=[('pen','R','main',(0,0,0),.8)]),**k})}
def PRF(f='pride.7 sly.3',at=PRO,rot=.9,**k): return {'bone':P(at,rot,f,**{**dict(look='boy'),**k})}
TWO=lambda l=24,a=0.,z=6.9:CM((3.4-a,-11.9,z),(3.6-a,-11.3,z-.1),(3.6,-1.5,6.3),None,l)                                    # both at the counter from the south
CUB=lambda **k:K('mcu','boy',az=-26,h=.1,move='push',lens=42,**k); CUC=lambda **k:K('mcu','clerk',az=24,h=.1,move='push',lens=42,**k); CUL=lambda **k:K('cu','clerk',az=-16,h=-.5,move='push',lens=42,**k); FRMC=lambda:CM((3.2,-4.7,8.7),(3.5,-3.6,8.0),(4.1,-1.5,4.9),None,42); CLW=dict(p=A_(cp=.10,aL=(-.95,-2.3,5.1),aR=(.75,-2.2,5.3),kL='flat',kR='grip'),beat=[(.25,dict(aR=(.55,-2.25,5.25))),(.5,dict(aR=(.85,-2.15,5.3)))])
FRW=lambda s=6.2,z=8.4,**k:RX((-4.2,11.2+4.35*s),BR,s,**{**dict(key='rxf',pose='stand',z=z-5.05*s),**k})      # his face fills the window of the office
# ---- our house (elm): garden y -4..8, gate x -4..-1, door (-2.5,11), street y -12..-28, pavement y -12..-6
GAR=dict(mood='day',alone=1); NGT=dict(mood='night',alone=1); GLD=dict(mood='gold',alone=1)
HATK=.46
def hatw(h,g,P,inf):
    """wear: the dog house as a hat"""
    for a in _DH(): G=(np.asarray(a[0])*HATK+np.array([-.05,0,.78])); h.g.append((h.q(G.reshape(-1,3)).reshape(G.shape),*a[1:]))
_dh=[]
def _DH():
    if not _dh: _dh.extend(dinokit.doghouse())
    return _dh
def leash_(a,b,sag=.2,k='rbn',r=.07):
    """a tight lead from a(q,t) to b(q,t)"""
    def f(T,sh_,u,q,t): A_0,B_0=np.array(a(q,t),float),np.array(b(q,t),float); P_=[A_0+(B_0-A_0)*v-np.array([0,0,sag*4*v*(1-v)]) for v in np.linspace(0,1,9)]; live(T,'tapelsh',[(sweep(np.array(P_),r,m=7),k,None,.3)],Matrix.Identity(4),1.)
    return f
notes_=lambda at,n=7,c='#F2C23C',seed=1,v=2.2:_notes(at,n,c,seed,v)
COL.update(note1='#F0B429',note2='#E8506A',note3='#3F8FC8'); BUILD.update({'mnote%d'%i:(lambda k:lambda:[(blob((0,0,0),(.26,.12,.19),rot(0,.35,0),10,16),k,None,.6),rod([(.22,0,.05),(.22,0,.95)],.045,k,.4),(sweep(np.array([(.22,0,.95),(.50,0,.78),(.55,0,.50)]),[.07,.08,.03],m=8),k,None,.4)])('note%d'%(i+1)) for i in range(3)})
def _notes(at,n,c,seed,v):
    """the song of the ice cream truck, to be seen"""
    R=random.Random(seed); D=[(R.uniform(-1,1),R.random(),R.uniform(.8,1.3),R.uniform(-1,1)) for _ in range(n)]
    def f(T,sh_,u,q,t):
        p=at(q,t) if callable(at) else at
        for i,(x,ph,s,w) in enumerate(D):
            k=(u*.55*s+ph)%1.
            if u*.55*s+ph<1. and k>u*.55*s+.02: continue
            T.P.t.put('mnote%d'%(i%3),T_(p[0]+x*1.6+w*k*2.2+.3*S(t*4+i),p[1]-.3,p[2]+k*v*2.2)@RY(.35*S(t*5+i)),(.55+.5*k)*(1-max(0,k-.8)*4))
    return f
def flashes_(L,per=.16,seed=1):
    """cameras: short white lights at the points of L"""
    R=random.Random(seed)
    def f(T,sh_,u,q,t):
        for i,p in enumerate(L):
            if R and (math.sin(i*91.7+math.floor(t/per)*47.3)*43758.5)%1>.80: T.glows.append((tuple(p),(1,1,1),3.2))
    return f
TK=lambda at,r=0.,**k:dog_('tank',at,r,**k)
def shake_(T,a,t): return a*S(t*61),a*S(t*53+1)
TAPEM=dinokit.tapem_('bone')
MK={}; mk=lambda n:MK.__setitem__(n,len(SHOTS))      # names for the silent scenes (sound.py)
NTE=dict(clock=(23,0),alone=1)
from things import COL,BUILD,rod,blob,box,sweep

# ---- things that go with somebody
def BM(T,who): L_,Ro,_=T.C[who].root.matrix_world.decompose(); return Matrix.LocRotScale(L_,Ro,(1,1,1))      # where somebody stands, without his own size
def EGGH(who,shake=.25,s=.62):
    """the egg in front of his chest, in both hands; it kicks"""
    def f(T,sh_,u,q,t):
        M=BM(T,who); k=shake(q) if callable(shake) else shake; kk=k*(.5+.5*S(t*3.1)); T.P.t.put('eggx',M@T_(.10*kk*S(t*33),-1.85+.05*kk*S(t*27),4.05+.12*kk*abs(S(t*19)))@RY(.16*kk*S(t*23)),s*1.)
    return f
def GLOWEGG(p):
    def f(T,sh_,u,q,t): T.P.t.put('eggx',T_(p[0],p[1],p[2]-.62+.03*abs(S(t*9)))@RY(.05*S(t*17)),.66); T.glows.append(((p[0],p[1]-.5,p[2]+.3),(1.,.80,.42),2.6+.7*S(t*4)))
    return f
def EGGC(at,z,s=.66):
    def f(T,sh_,u,q,t): k=ramp(.3,.9)(q); T.P.t.put('eggc' if q>.35 else 'eggx',T_(at[0]+.05*k*S(t*47),at[1],z+.05*k*abs(S(t*31)))@RY(.10*k*S(t*39)),s); T.glows.append(((at[0],at[1]-.6,z+1.),(1.,.80,.42),2.4+1.6*k))
    return f
def _shells():
    r=random.Random(4); return [(sheet(np.array([[(x+.06*r.random(),y+.06*r.random(),.25*(x*x+y*y)) for y in np.linspace(-.36,.36,4)] for x in np.linspace(-.38,.38,4)])@rot(r.uniform(-.8,.8),r.uniform(-.8,.8),r.uniform(0,6)).T+np.array([dx,dy,dz]),.05),'egs',None,.6) for dx,dy,dz in((-1.3,-.2,.1),(1.2,-.3,.15),(-.9,-.75,.2),(.8,-.8,.1),(1.5,.2,.2))]
BUILD['shells']=_shells; SHELLS=lambda p:put('shells',(p[0],p[1]),p[2])
BUILD['egghb']=lambda:dinokit.eggx(0)
def INHOOD(who,s):
    """the puppy in his hood: nose and two claws over the shoulder"""
    def f(T,sh_,u,q,t):
        M=BM(T,who); k=s(q) if callable(s) else s; r0=math.atan2(M[1][0],M[0][0]); p=M@Vector((.95,.62,4.55)); RX((p.x,p.y),r0-H2+.35,k,age=0,pose='sit',z=p.z,look='cam',f='happy',tong=1,key='rxh',tilt=.15)(T,sh_,u,q,t)
    return f
def BAGH(who,s=1.):
    def f(T,sh_,u,q,t): g=T.C[who].grip(1).translation; T.P.t.put('dbag',T_(g.x,g.y,g.z-.05)@RY(.2*S(t*6)),s)
    return f
COL.update(dbagc='#4F9A5A'); BUILD['dbag']=lambda:[(sweep(np.array([(0,0,.10),(0,0,-.10),(0,0,-.45),(0,0,-.95),(0,0,-1.15)]),[.10,.09,.34,.44,.20],m=20),'dbagc',None,.7)]+[tb([(0,0,.05),(q*.20,0,.28),(q*.30,0,.12)],.045,'dbagc',.4) for q in(-1,1)]
new('pooh','#6E4A2C','clay',1.4); new('pooh2','#5E3E24','clay',1.4)
def _heap(n=5,w=3.4):
    """a neat brown heap, higher than a man, with a little flag"""
    g=[]; 
    for i in range(n): z=.55+1.05*i; r_=w*(1-i/(n+.3)); a=np.linspace(0,TAU,41); g.append((sweep(np.stack([r_*.62*np.cos(a+i),r_*.62*np.sin(a+i),np.full(41,z)+.18*np.sin(a*2+i)],1),.66+.10*(n-i)/n*2.,m=14,side=(0,0,1),cap=(0,0)),('pooh','pooh2')[i%2],None,.9)); g.append(bl((0,0,z),(r_*.8,r_*.8,.6),'pooh',.0))
    g.append((sweep(np.array([(.1,0,5.2),(.2,0,5.9),(.6,0,6.5)]),[.6,.4,.05],m=14),'pooh',None,.8)); return g
BUILD['heapx']=_heap
def _barrow():
    """a wheelbarrow with a load: tray of sheet steel, wooden handles, one wheel. Front to +x, the handles at x=-2.9, z=3.5"""
    g=[(sheet(np.array([[(x*(1+.16*(z-2.2)),y*(1+.14*(z-2.2)),z) for x,y in((-1.5,-1.),(-1.5,1.),(1.6,1.),(1.6,-1.),(-1.5,-1.))] for z in(2.2,2.8,3.5)]),.08),'grn3',None,.9),bb((.05,0,2.2),(3.2,2.1,.10),'grn3',.03,.6)]+[rod([(-3.2,q*.95,3.35),(-1.,q*.8,2.5),(2.4,q*.28,1.15)],.10,'dwd2',.6) for q in(-1,1)]+[rod([(-3.5,q*.97,3.48),(-3.0,q*.94,3.28)],.14,'blk2',.5) for q in(-1,1)]+[rod([(-1.,q*.8,2.3),(-1.2,q*.85,0)],.09,'iron2',.5) for q in(-1,1)]
    g+=move(dinokit.tyre2(.95,.42),None,(2.4,0,.95)); g+=move(_heap(3,1.9),None,(.0,0,2.4),.72); return g
BUILD['barrow']=_barrow
def _npap(): return [(sweep(np.array([(0,0,-1.1),(0,0,0),(0,0,1.1)]),.24,m=22,cap=(.05,.05)),'news','U',None)]
def _news():
    G=sweep(np.array([(0,0,-1.1),(0,0,0),(0,0,1.1)]),.24,m=22,cap=(.05,.05)); return [(G,'news',things.uvs(G),.8),ring3((0,0,0),.255,.03,'z',20,'mvr',.2)]
BUILD['npap']=_news
BUILD['fencex']=lambda:[bb((0,y,0.),(.14,.34,2.6),'dhw',.05,.6) for y in np.linspace(-2.6,2.6,9)]+[bb((.1,0,z),(.12,5.7,.26),'dhw',.03,.5) for z in(-.6,.55)]+[bb((0,y,1.42),(.14,.24,.24),'dhw',.04,.4,R_(PI/4,0,0)) for y in np.linspace(-2.6,2.6,9)]
# ---- c, d
import pizzakit
def WEARH(at,r,s=1.35,z=3.0,**k):
    """he wears the dog house round his middle: it got stuck in April"""
    f=RX(at,r,s,pose='stand',look='cam',f='shy',key='rxa3',lid=.1,**k)
    def g(T,sh_,u,q,t): f(T,sh_,u,q,t); T.P.t.put('doghouse0' if 0 else 'doghouse',T_(at[0]-.35*C(r)*s*0,at[1],z+.05*S(t*2.1))@RZ(r)@T_(.15,0,0)@RY(.03*S(t*2.1)),1.)
    g.afloat=1; return g
def BEDR(at,z,r=0.,br=.30): return Rig(lambda q,t:T_(at[0],at[1],z+br*S(t*1.5))@RZ(r)@RY(.05*S(t*1.5+.6))@RX_(.03*S(t*1.1)))
def BEDUP(at,z,r=0.,br=.30,s=1.):
    R_=BEDR(at,z,r,br)
    return lambda T,sh_,u,q,t:T.P.t.put('bedx',R_.mat(q,t),s)
ZZ=lambda p:fx.smoke(p,.5,'#E8ECF6',6,5.,.22,.5)
def BRSH(at,n='brush1',d=1,z=0.,s=1.): return lambda T,sh_,u,q,t:T.P.t.put(n,T_(at[0]+.15*S(t*3+d),at[1],z)@RZ(d*t*5.2)@RX_(.02*S(t*7)),s)
BUILD['bubb']=lambda:[bl((0,0,0),(.5,.5,.5),'glsx',.5,16,24),bl((-.16,-.40,.20),(.10,.05,.10),'white',0.,8,10)]
def FOAM(c,n=20,z=8.,seed=1):
    """clouds of soap and some bubbles"""
    R=random.Random(seed); D=[(R.uniform(-4.5,4.5),R.uniform(-3.,3.),R.random(),R.uniform(.7,1.7),R.random()) for _ in range(n)]
    def f(T,sh_,u,q,t):
        for i,(x,y,p,r_,w) in enumerate(D):
            k=(t*.16*(1+w)+p)%1; X,Y,Z=c[0]+x+.6*S(t*1.3+i),c[1]+y,.6+z*k
            if i%3==0: T.P.t.put('bubb',T_(X,Y,Z+1.5),.5*r_*min(1,k*6,(1-k)*8))
            else: fx.puff(T,(X,Y,.5+z*.55*k*k),r_*(.9+.5*k),'#FDFEFF',.85*(1-k)**.5,i*1.3)
    return f
def duckw(h,g,P,inf):
    for a in dinokit.duckx(): G=np.asarray(a[0])*.42+np.array([.0,0,.82]); h.g.append((h.q(G.reshape(-1,3)).reshape(G.shape),*a[1:]))
def foamw(h,g,P,inf):
    R=random.Random(5); BP,r_=inf['BP'],inf['r']
    for i in range(13): a=R.uniform(0,TAU); q=R.uniform(0,.5); s=R.uniform(.11,.20); h.b((-.1+q*C(a),q*S(a)*1.1,.74+.10*(.5-q)),(s,s,s),'brs3',.35,None,10,14)
    for i in range(26): j=R.randrange(20,52); q=R.uniform(-1,1); s=R.uniform(.12,.24); p=BP[j]; g.append(bl((p[0]-.15,p[1]+q*r_[j]*.9,p[2]+r_[j]*math.sqrt(max(0,1-q*q*.8))*1.02),(s,s,s*.8),'brs3',.35,10,14))
FLSH=lambda ts,p=14.:flash_(ts,None,p)
BUILD['hook']=lambda:[rod([(0,0,1.1),(0,0,30)],.07,'iron2',.4,8),bb((0,0,1.5),(.7,.5,1.0),'cgy',.08,.8),(sweep(np.array(spl([(0,0,1.0),(0,0,.6),(.34,0,.25),(.10,0,-.12),(-.30,0,.10)],17)),np.interp(np.linspace(0,1,17),[0,.6,1],[.12,.13,.04]),m=12),'steel',None,.6)]+[bolt((q*.2,-.27,1.5),.07,'steel') for q in(-1,1)]
def CANUP(at,s=2.6,z0=15.,q1=.62):
    """the crane brings his dinner"""
    def f(T,sh_,u,q,t):
        k=min(1.,q/q1); z=z0*(1-k*k); z=z if q<q1 else max(0,.5*S((q-q1)*26))*(1-q)*1.2; sw=.05*S(t*2.4)*(1-k); T.P.t.put('canx',T_(at[0]+sw*6,at[1],z)@RZ(-.62)@RY(sw),s); T.P.t.put('hook',T_(at[0]+sw*6,at[1],max(z,0)+4.15*s+(0 if q<q1 else 7*(q-q1))),1.5)
        for a in range(4): A0=np.array((at[0]+sw*6+1.45*s*C(a*PI/2+.6),at[1]+1.45*s*S(a*PI/2+.6),z+3.95*s)); B0=np.array((at[0]+sw*6,at[1],z+4.35*s)); q<q1 and live(T,'taperp',[(sweep(np.array([A0,(A0+B0)/2,B0]),.06,m=6),'iron2',None,.3)],Matrix.Identity(4),1.)
    return f
TB=(-11.,1.2)
def _dinner():
    g=[]; 
    for x,y in((-2.4,-.1),(2.4,.2)): g+=move(plate(True) if 0 else [lathe([(.02,.02),(.55,.02),(.92,.14),(.90,.18),(.52,.08),(.02,.08)],'white',m=40,ol=.7),ring3((0,0,.15),.86,.022,'z',40,'vsb',.1,6)],None,(x,y,.02))+[bl((x+.30*C(a*2.4)*math.sqrt(a/16),y+.30*S(a*2.4)*math.sqrt(a/16),.17),(.085,.085,.085),'green2',.25,8,12) for a in range(17)]+[bl((x-.38,y+.22,.18),(.26,.20,.13),'crust',.4),bl((x-.36,y-.18,.17),(.20,.16,.11),'white',.35)]
    g+=move(dinokit.mugx(),None,(-1.1,-.6,.05))+move(dinokit.mugx(),None,(1.2,.9,.05))+[lathe([(.02,.05),(.40,.05),(.78,.55),(.74,.58),(.36,.14),(.02,.14)],'vsb',(0,.5,.02),40,.8),bl((0,.5,.42),(.60,.60,.22),'green2',.4)]+[bl((.5*math.sqrt(a/20)*C(a*2.4),.5+.5*math.sqrt(a/20)*S(a*2.4),.60-.12*a/20),(.10,.10,.10),'green2',.25,8,12) for a in range(20)]; return g
BUILD['dinner']=_dinner
def PEA(who,d=(0,0,1.15),i=1):
    def f(T,sh_,u,q,t): g=T.C[who].grip(i).translation; T.P.t.put('peax',T_(g.x+d[0],g.y+d[1],g.z+d[2]),1.)
    return f
BUILD['peax']=lambda:[bl((0,0,0),(.15,.15,.15),'green2',.5,12,18),bl((-.05,-.11,.06),(.035,.03,.035),'white',0.,6,8)]
def _bit(name,*a,**k): return lambda:dinokit.bitten(BUILD[name](),*a,**k)
BUILD['shoeb']=_bit('shoe1',.25,.6,1.4,.5,teeth=.10) if 'shoe1' in BUILD else (lambda:dinokit.bitten(things.shoe1(),.25,.6,1.4,.5,teeth=.10))
def _car5b():
    g=dinokit.bitten(vehicles.sedan('teal2'),3.0,3.2,3.2,3.4,teeth=.45)
    for x,y in((-3.3,-1.95),(-3.3,1.95)): g+=move(vehicles.tyre2(1.05,.55),None,(x,y,1.05))
    return [(a[0]@R_(0,.0,0).T,*a[1:]) for a in g]
BUILD['car5b']=_car5b; BUILD['tyreb']=lambda:vehicles.tyre2(1.05,.60)
BUILD['bikeb']=_bit('sbike',.35,2.6,3.,1.0,teeth=.15)
BUILD['conex']=lambda:[lathe([(.02,-1.5),(.10,-1.45),(.62,.10),(.60,.16),(.02,.10)],'crd',m=30,ol=.9)]+[(sweep(np.array([((.10+.52*k)*C(a0+d*k*2.6),(.10+.52*k)*S(a0+d*k*2.6),-1.45+1.55*k) for k in np.linspace(0,1,13)]),.022,m=5),'dwd2',None,0.) for d in(-1,1) for a0 in np.arange(6)*TAU/6]+[bl((0,0,.55),(.74,.74,.66),'pink',.9,20,28),bl((.05,.0,1.30),(.58,.58,.52),'fom',.8,18,26),bl((.05,0,1.90),(.18,.18,.18),'mvr',.5)]+[bl((.72*C(a),.72*S(a),.14+.06*S(a*5)),(.18,.18,.12),'pink',.4) for a in np.arange(10)*TAU/10]
def NOTESF(at,n=8,t0=0.,seed=1,v=2.2):
    R=random.Random(seed); D=[(R.uniform(-1,1),i/n,R.uniform(.85,1.2),R.uniform(-1,1)) for i in range(n)]; st={}
    def f(T,sh_,u,q,t):
        if q<t0: return
        D_s=sh_['t1']-sh_['t0']; u0=(q-t0)*D_s
        for i,(x,ph,s,w) in enumerate(D):
            k=u0*.75*s-ph*1.1
            if 0<k<1: T.P.t.put('mnote%d'%(i%3),T_(at[0]+x*.9+w*k*3.2+.3*S(t*4+i),at[1]-.5*k,at[2]+k*v*2.6)@RY(.35*S(t*5+i)),(.75+.7*k)*min(1,k*7,(1-k)*6))
    return f
# ---- e, f
BUILD['stickx']=lambda:[tb([(-1.3,0,0),(-.4,.03,.05),(.5,-.02,-.03),(1.3,0,.04)],[.11,.13,.12,.09],'brk1',.7,10),tb([(.3,0,0),(.55,.1,.30),(.62,.12,.52)],[.07,.05,.02],'brk1',.4,8),bl((1.3,0,.04),(.05,.09,.09),'dwd3',.2)]
def HELD(who,n,i=1,M=None,s=1.,d=(0,0,0)):
    """a thing at somebody's hand, upright in the world unless M turns it"""
    def f(T,sh_,u,q,t): g=T.C[who].grip(i).translation; T.P.t.put(n,T_(g.x+d[0],g.y+d[1],g.z+d[2])@(M or Matrix.Identity(4)),s)
    return f
TR0=(-2.1,-15.6,10.3); TRS=1.35
def TREER():
    a=RX((7.1,-16.3),PI_-.10,2.3,pose='stand',look=None,f='happy',key='rx1t',wagbig=1,jaw=.55); b=put('thtree',TR0[:2],TR0[2],(0,0,0),TRS); c=dirt_((TR0[0],TR0[1],TR0[2]-5.4)); g=lambda *x:(a(*x),b(*x),c(*x)); g.afloat=1; return g
def dirt_(p,n=9):
    """earth falls from the roots"""
    R=random.Random(2); D=[(R.uniform(-1.6,1.6),R.uniform(-1,1),R.random(),R.uniform(.12,.28)) for _ in range(n)]
    def f(T,sh_,u,q,t):
        for x,y,ph,s in D: k=(t*.9+ph)%1; T.P.t.put('mudb',T_(p[0]+x,p[1]+y,p[2]-max(0,p[2])*k*k),s*5)
    return f
BUILD['mudb']=lambda:[bl((0,0,0),(.2,.17,.18),'mud',.5,8,12)]
def TEAM(f='calm joy.3',**k): return {'teaman':P((TR0[0]-.1,TR0[1]-.9*TRS),.0,f,**{**dict(z=TR0[2]+4.45*TRS,sc=.62,seat=1.2,noblob=1,look=(-6,-40,12),p=A_(aR=(.6,-1.3,5.2),kR='grip',aL=(-.6,-1.1,4.6),kL='flat')),**k})}
def FLAT(n,at,r=0.,k=.1,z=0.,s=1.):
    """something he rolled over: still itself, only thinner"""
    def f(T,sh_,u,q,t): v=k(q) if callable(k) else k; M=T_(at[0],at[1],z)@RZ(r)@Matrix.Diagonal((1+.14*(1-v),1+.14*(1-v),v,1)); T.P.t.put(n,M,s); [T.P.t.put('wheel_car',M@T_(wx,wy,wr),s) for (wx,wy,wr,ww) in moving.WH.get('car',())] if n[:3]=='car' else None
    return f
def FLATP(who,k=.16):
    def f(T,sh_,u,q,t):
        c=T.C[who]; M=c.root.matrix_world.copy(); c.root.matrix_world=Matrix.Diagonal((1.10,1.10,k,1))@M; 
        try: bpy_=__import__('bpy'); bpy_.context.view_layer.update()
        except Exception: pass
    return f
BUILD['hosex']=lambda:[(sweep(np.array(spl([(-2,0,.1),(-1,.9,.1),(.3,.2,.1),(1.1,-.9,.1),(2.3,-.3,.1),(3.4,.4,.12)],41)),.13,m=10),'grn3',None,.6),lathe([(.02,0),(.16,0),(.20,.2),(.10,.5),(.13,.7),(.02,.7)],'brass',m=16,ol=.5)]
def SWIM(at,r,s,z,**k):
    """only the neck and the head are above the sea; a ring of foam goes with him"""
    k.pop('q',None); w=lambda q:(at[0]+3.2*C(r)*q,at[1]+3.2*S(r)*q); a=RX(w,r,s,pose='stand',key='rxs7',**{**dict(z=lambda q:z+.35*S(q*6),look=None,f='calm'),**k})
    def f(T,sh_,u,q,t):
        a(T,sh_,u,q,t); x,y=w(q); cx,cy=x+1.75*s*C(r),y+1.75*s*S(r)
        for i in range(3): rr=(.75+.38*i+.10*S(t*2+i))*s; an=np.linspace(0,TAU,37); live(T,'wispw%d'%i,[(sweep(np.stack([rr*np.cos(an),rr*np.sin(an)*.9,.10*np.sin(an*5+t*3)+.05],1),.13-.03*i,.05,8,side=(0,0,1),cap=(0,0)),'white',None,0.)],T_(cx,cy,.35),1.)
    f.afloat=1; return f
DECKZ=3.15
def TOUR():
    D={}
    for i,(x,y) in enumerate(((-2.9,-1.0),(-.9,-1.6),(1.2,-1.3),(3.2,-.9))): D['tour%d'%i]={'in':(TRWB[0],(x,y,DECKZ)),'at':(0,0),'rot':-.1+.12*i,'b':'stand','k':[],'f':('surprise.9','joy.9 loud','awe.9','joy.8')[i],'noblob':1,'look':(9,5,8) if 0 else (4,-30,8),'p':A_(aL=(-.45,-1.25,6.9+.1*i),aR=(.45,-1.25,6.9+.1*i),kL='grip',kR='grip'),'stiff':.5}
    return D
TRWB=[vehicles.afloat('trawler',-15,-3,.35,lev=0.,amp=.35,wd=-.5)]
BUILD['photoc']=lambda:[bb((0,0,0),(1.05,.45,.66),'blk2',.08,.8),(sweep(np.array([(0,-.2,0),(0,-.55,0)]),[.26,.24],m=24,side=(1,0,0),cap=(.1,.05)),'steel',None,.5),(sweep(np.array([(0,-.56,0),(0,-.57,0)]),.19,m=20,side=(1,0,0),cap=(.05,.05)),'glsx',None,.2),bb((-.30,-.05,.42),(.34,.34,.20),'blk2',.05,.5),bl((-.30,-.24,.42),(.13,.03,.08),'white',.2),bl((.32,0,.36),(.09,.09,.05),'mvr',.3)]
def CAMS_(T,sh_,u,q,t):
    for i in range(4):
        w='tour%d'%i
        if w in T.C and w in sh_['cast']: a,b=T.C[w].grip(0).translation,T.C[w].grip(1).translation; m=(a+b)/2; d=(b-a); T.P.t.put('photoc',T_(m.x,m.y-.1,m.z+.1)@RZ(math.atan2(d.y,d.x)),.95)
def _cdino():
    """a costume out of boxes: a head over the head, teeth of paper, eyes painted with a thick brush"""
    g=[bb((0,-.35,1.25),(2.1,2.5,.75),'cgrn',.05,.9),bb((0,-1.75,1.12),(1.5,1.0,.50),'cgrn',.05,.8),bb((0,.55,.55),(2.15,.9,1.5),'cgrn',.05,.9)]+[(sweep(np.array([(x,-2.18 if abs(x)<.7 else -1.7+.0,.90),(x,-2.18 if abs(x)<.7 else -1.7,.52)]),[.15,.01],[.03,.01],4),'white',None,.5) for x in(-.55,-.18,.18,.55)]
    for q in(-1,1): g+=[bl((q*.55,-1.0,1.78),(.36,.14,.36),'white',.8,12,20),bl((q*.50,-1.14,1.76),(.15,.05,.18),'blk2',.2),bb((q*1.07,-.3,1.25),(.03,1.4,.14),'dwd3',.01,.1)]
    g+=[bb((0,-.4+.55*i,1.80-.06*i),(.10,.45,.45),'ylw',.02,.5,R_(.7,0,0)) for i in range(4)]; return g
BUILD['cdino']=_cdino; BUILD['cdtail']=lambda:[bb((0,.5+.62*i,-.35*i+.05*i*i),(1.5-.26*i,.72,1.1-.18*i),'cgrn',.05,.7) for i in range(5)]+[bb((0,.3+.62*i,.72-.43*i+.05*i*i),(.10,.4,.4),'ylw',.02,.4,R_(.7,0,0)) for i in range(5)]
def COST(who,s=1.):
    def f(T,sh_,u,q,t): c=T.C[who]; H_=darkkit.headm(c); T.P.t.put('cdino',H_@T_(0,.0,-.02),.95*s); M=c.root.matrix_world; L_,Ro,_=M.decompose(); T.P.t.put('cdtail',Matrix.LocRotScale(L_,Ro,(1,1,1))@T_(0,.55,2.2)@RZ(.10*S(t*6)),.72*s)
    return f
COL.update(cf0='#E8505A',cf1='#F2B93C',cf2='#3F8FC8',cf3='#4FA06A',cf4='#F4F1E8'); BUILD.update({'cft%d'%i:(lambda i:lambda:[bb((0,0,0),(.34,.02,.22),'cf%d'%i,.008,.15)])(i) for i in range(5)})
def CONF(n=60,c=(0,0),w=14.,h=16.,seed=3):
    R=random.Random(seed); D=[(R.uniform(-w,w),R.uniform(-6,6),R.random(),R.uniform(2,6),R.uniform(.7,1.2)) for _ in range(n)]
    def f(T,sh_,u,q,t):
        for i,(x,y,p,v,s) in enumerate(D): k=(t*.16*s+p)%1; T.P.t.put('cft%d'%(i%5),T_(c[0]+x+S(t*v*.5+i),c[1]+y,h*(1-k))@RZ(t*v)@RX_(t*v*1.3),1.)
    return [f]
def letterw(h,g,P,inf):
    for a in BUILD['lettr'](): G=np.asarray(a[0])@R_(0,0,1.57).T*.62+np.array([1.42,-.10,-.55]); h.g.append((h.q(G.reshape(-1,3)).reshape(G.shape),*a[1:]))
BUILD['lettr']=lambda:[bb((0,0,0),(1.25,.05,.80),'paperw',.02,.6),(sweep(np.array([(-.60,-.035,.38),(0,-.04,-.04),(.60,-.035,.38)]),.018,m=5),'vsb',None,0.),bb((.42,-.03,-.2),(.22,.02,.24),'mvr',.01,.1)]
def PAPERS(at,n=8,seed=2,w=4.):
    """letters in the air and on the ground"""
    R=random.Random(seed); D=[(R.uniform(-w,w),R.uniform(-2.6,2.6),R.random(),R.uniform(1,3)) for _ in range(n)]
    def f(T,sh_,u,q,t):
        for i,(x,y,p,v) in enumerate(D):
            if i%2: k=(t*.22+p)%1; T.P.t.put('lettr',T_(at[0]+x+1.2*S(t*1.6+i),at[1]+y,.1+at[2]*(1-k))@RZ(t*v)@RX_(.9*S(t*v+i)),.9)
            else: T.P.t.put('lettr',T_(at[0]+x,at[1]+y,.08)@RZ(i*1.3)@RX_(-PI/2),.9)
    return [f]
def KNWALK(a,b,rattle=0.):
    """the mailman comes in armour, with his bag and his cap on top"""
    r=math.atan2(b[1]-a[1],b[0]-a[0])+PI/2
    def f(T,sh_,u,q,t):
        w=t*7.; x,y=a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q; go=math.dist(a,b)>.5; k=rattle*.05; M=T_(x+k*S(t*47),y+k*S(t*41),(.22*abs(S(w)) if go else 0)-.35)@RZ(r)@RY((.06*S(w) if go else 0)+k*.6*S(t*53)); T.P.t.put('knightm',M,.92)
    return f
def _knm():
    g=[a for a in dinokit.knight()[1:]]; g=g[:-2]+[bb((-1.0,-.75,4.1),(1.25,.62,1.5),'bagb',.10,.9),bb((-1.0,-1.08,4.55),(1.3,.10,.7),'bagb2',.05,.5),lpic(.8,.5,'mailt',(-1.0,-1.15,4.05),None,.01),tb([(-1.5,-.5,4.8),(-.2,-.72,6.0),(.75,-.3,7.0)],.07,'bagb2',.4),bb((1.06,-1.15,5.2),(.95,.05,.62),'paperw',.02,.5)]; cap=[lathe([(.02,.42),(.50,.40),(.62,.25),(.56,0),(.02,0)],'mvb',m=30,ol=.8),(sheet(np.array([[(x,-.45-.45*C(x*1.9)*v,-.02-.10*v) for x in np.linspace(-.52,.52,7)] for v in(0,.5,1)]),.06),'blk2',None,.5)]; return g+move(cap,None,(0,-.05,8.34),1.1)
BUILD['knightm']=_knm
def RUNZ(x0,x1,q,s,t0=0.): d=abs(x1-x0)*q; w=d/(4.6*s)*TAU; return .30*max(0,S(2*w+.6))*s
def RIDM(x0,x1,f,y=-16.,s=2.2,w='mailm',**k): return {w:IN(Rig(lambda q,t:T_(x0+(x1-x0)*q+.55*s,y,3.78*s+RUNZ(x0,x1,q,s))),(0,0,0),f,rot=H2,**{**dict(seat=.35,legs='cross',look=(60,y,14),p=A_(aL=(-.9,-1.5,5.4),aR=(1.3,.4,7.6),kL='fist',kR='open'),beat=[(.25,dict(aR=(1.3,-1.6,6.0))),(.5,dict(aR=(1.3,.4,7.6))),(.75,dict(aR=(1.3,-1.6,6.0)))]),**k})}
def MAILS(x0,x1,y=-16.,n=9):
    def f(T,sh_,u,q,t):
        for i in range(n):
            p=(i+.3)/n; k=(q-p)*4.5
            if 0<k<1: X=x0+(x1-x0)*p; T.P.t.put('lettr',T_(X+3*k,y+(9*k)*(1 if i%2 else .8),13+5*k-15*k*k)@RZ(k*9)@RX_(k*7),1.)
    return [f]
def TORCHB(who,to=None):
    """his torch: the thing in his hand, its light"""
    def f(T,sh_,u,q,t):
        g=T.C[who].grip(1).translation; M=T.C[who].root.matrix_world; r=math.atan2(M[1][0],M[0][0])-PI/2; d=Vector((C(r),S(r),-.12)) if to is None else (Vector(to)-g).normalized(); T.P.t.put('torchx',T_(*g)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),1.25); p=g+d*1.2; T.glows.append((tuple(p),(1.,.92,.66),.8)); e=g+d*7.; T.glows.append((tuple(e),(1.,.90,.62),2.0+.15*S(t*9)))
    return f
def MUGH(who,i=1): return HELD(who,'mugx',i,None,1.05,(0,-.28,-.30))
# ---- g, h, i
BUILD['tree0']=lambda:dinokit.thtree(0)
def TREEDOGS(s=1.15):
    """every dog of the park, up in the tree at TR=(7,-11)"""
    L=[('luna',-5.6,-2.2,16.6,-.9),('stray0',-2.6,-3.4,19.6,-1.2),('stray1',5.4,-2.4,16.0,-2.0),('stray3',2.4,-3.6,18.9,-1.8),('biscuit',.2,-3.2,15.2,-1.57),('stray2',-.2,-2.4,22.8,-1.5),('stray4',7.3,-1.4,18.4,-2.3)]
    return [dog_(w,(7.0+x,-11.0+y),r,z=z,pose='sit' if i%2 else 'lie',look=(-6,-11,11),f='shocked' if i%3 else 'sad',s=s*.9) for i,(w,x,y,z,r) in enumerate(L)]
def _world(key,p):
    """a place on his head (in the measure of the head) in the world"""
    h,m,j=INF[key]; return h.q([p])[0]
def ONNOSE(key,angry=0,s=.62):
    """TANK asleep on the big nose"""
    def f(T,sh_,u,q,t):
        M,k=T.P.t.at[key]; p=M@Vector([float(x)*k for x in _world(key,(1.02,0,.50))]); r=math.atan2(M[1][0],M[0][0]); a=.10*S(t*1.6); TK((p.x,p.y),r+PI+.5,z=p.z+a-.05,pose='lie' if angry else 'sleep',s=s*1.9,lid=.0 if angry else 1.,f='angry' if angry else 'calm',look='cam' if angry else None,jaw=(.35+.1*S(t*30)) if angry else 0.,shake=.8*angry)(T,sh_,u,q,t)
    return f
def hoopw(h,g,P,inf):
    """the hoop is round his belly now"""
    BP=inf['BP']; i=30; c=BP[i]; t_=BP[i+1]-BP[i-1]; t_/=np.linalg.norm(t_); r=inf['r'][i]*1.25; u=np.array([0,1.,0]); v=np.cross(t_,u); a=np.linspace(0,TAU,41)
    for k in range(20): b=a[2*k:2*k+3]; g.append((sweep(np.array([c+u*r*C(x)+v*r*S(x) for x in b]),.13,m=10,side=tuple(t_)),('mvr','pdw')[k%2],None,.5))
def HOOPW(hx,y,r=4.5,z=8.4):
    """a striped hoop on a stand; when he comes through it goes with him"""
    def f(T,sh_,u,q,t):
        x=-.6; k=hx(q)+4.0; on=k>x
        if on: return
        a=np.linspace(0,TAU,41); g=[(sweep(np.array([(0,r*C(b),z+r*S(b)) for b in a[2*i:2*i+3]]),.22,m=12,side=(1,0,0)),('mvr','pdw')[i%2],None,.7) for i in range(20)]+[rod([(0,0,0),(0,0,z-r)],.18,'pdw',.6),bb((0,0,.15),(2.4,2.4,.3),'pdb',.06,.7)]; live(T,'tapehp',g,T_(x,y,0),1.)
    return f
def POLEB(who,to):
    """the ribbon on a very long pole"""
    def f(T,sh_,u,q,t):
        a,b=T.C[who].grip(0).translation,T.C[who].grip(1).translation; d=Vector(to)-a; n=d.normalized(); e=a-n*2.2; M=Matrix.Translation(e)@n.to_track_quat('Z','Y').to_matrix().to_4x4(); L=(Vector(to)-e).length+.12*S(t*9); live(T,'tapepl',[rod([(0,0,0),(0,0,L)],.085,'dwd2',.5,10)]+[ring3((0,0,z),.10,.03,'z',14,'mvr',.2,6) for z in(.4,L-.4)],M,1.); T.P.t.put('rosette',T_(to[0]+.1,to[1]-.1,to[2]-.3+.15*S(t*13)),.95)
    return f
def rosw(h,g,P,inf):
    for a in dinokit.rosette(): G=np.asarray(a[0])@R_(0,0,PI/2).T*.34+np.array([1.0,0,-.98]); 
    for a in dinokit.rosette(): G=np.asarray(a[0])*.42+np.array([.35,-.66,-.25]); h.g.append((h.q(G.reshape(-1,3)).reshape(G.shape),*a[1:]))
def plastw(h,g,P,inf):
    """a small plaster with flowers, for the brave"""
    for a in (-.5,.5): h.w([(.62-.24,-.475,.18-.20*a*2),(.62,-.50,.18),(.62+.24,-.475,.18+.20*a*2)],[.075,.08,.075],'pink',.35,[.02,.025,.02],10)
def TOOTHH(who,s=1.35):
    """the tooth, held like a baby"""
    def f(T,sh_,u,q,t): a,b=T.C[who].grip(0).translation,T.C[who].grip(1).translation; M=BM(T,who); m=(a+b)/2; T.P.t.put('toothx',T_(m.x,m.y,m.z)@M.to_3x3().to_4x4()@T_(.55,-.25,-.55)@RY(-.30+.03*S(t*5))@T_(-.1,0,-1.75*s),s)
    return f
def WINDP(n=18):
    """all the paper of the office flies to the window"""
    R=random.Random(4); D=[(R.uniform(2.,9.),R.uniform(-7,5),R.uniform(4.6,8.5),R.random(),R.uniform(2,5)) for _ in range(n)]
    def f(T,sh_,u,q,t):
        for i,(x,y,z,p,v) in enumerate(D):
            k=max(0.,min(1.,(q-.22-.25*p)/.5))**1.4; X=x+(-4.2-x)*k; Y=y+(9.2-y)*k; Z=z*(1-k)+8.4*k+1.6*S(k*PI)+.3*S(t*v); k<.985 and T.P.t.put('sheetp',T_(X,Y,Z)@RZ(t*v)@RX_(1.1*S(t*v*.7+i)),.8)
    return [f]
BUILD['sheetp']=lambda:[(sheet(np.array([[(x,.14*S(x*2.2+1),z) for z in(-.75,0,.75)] for x in np.linspace(-.55,.55,7)]),.02),'paperw',None,.5)]+[(sweep(np.array([(-.38,.14*S(-.38*2.2+1)-.03,z),(0,.14*S(1)-.03,z),(.36,.14*S(.36*2.2+1)-.03,z)]),.016,m=4),'vsb',None,0.) for z in(-.45,-.2,.05,.3)]
new('dstc','#F3F0EA','velvet',.5)
def dustw(h,g,P,inf):
    for i,(x,y,z,s) in enumerate(((1.66,.0,.10,.22),(1.60,.16,.02,.18),(1.60,-.17,.05,.19),(1.52,.02,.26,.15),(1.56,-.06,-.08,.16))): h.b((x,y,z),(s*.5,s,s*.8),'dstc',.0,None,12,18)
def DUSTF(who):
    def f(T,sh_,u,q,t):
        c=T.C[who]; me=c.hand[1].o.data; V=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',V); M=np.array(c.root.matrix_world@c.hand[1].o.matrix_basis); V=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; g=Vector(V[V[:,2]>V[:,2].max()-.05].mean(0))
        [fx.puff(T,(g.x+x,g.y-.12,g.z+z+.02*S(t*3+x*9)),r,'#F3EEE2',.95,20+i) for i,(x,z,r) in enumerate(((0,.06,.17),(-.13,.0,.12),(.13,.01,.13),(.03,.17,.11)))]; [fx.puff(T,(g.x+.25*S(i*2.1+t),g.y-.1,g.z+.1-.9*((t*.35+i*.23)%1)),.15,'#F6F3EC',.7*(1-((t*.35+i*.23)%1)),i) for i in range(5)]
    return f
BUILD['dustb']=lambda:[bl(p,(r,r*.9,r*.85),'dstc',.3,12,20) for p,r in(((0,0,.02),.15),((-.12,.02,-.02),.10),((.12,-.02,-.01),.11))]
def shadew(h,g,P,inf):
    h.w([(.60,-.62,.50),(.74,-.36,.50),(.78,0,.48),(.74,.36,.50),(.60,.62,.50)],.05,'blk2',.3,m=8)
    for q in(-1,1): h.b((.60,q*.40,.44),(.10,.31,.27),'blk2',.8,None,14,24); h.b((.69,q*.30,.52),(.03,.08,.06),'glsx',.0,None,8,12)
def ROPES(a,b,n=4):
    """brass posts and a red rope, as before a club"""
    P_=[(a[0]+(b[0]-a[0])*i/(n-1),a[1]+(b[1]-a[1])*i/(n-1)) for i in range(n)]
    L=[put('rpost',p) for p in P_]
    def f(T,sh_,u,q,t): live(T,'taperp',[(sweep(np.array([(p[0]+(r[0]-p[0])*k,p[1]+(r[1]-p[1])*k,3.3-.9*(1-(2*k-1)**2)) for k in np.linspace(0,1,9)]),.14,m=10),'mvr',None,.6) for p,r in zip(P_[:-1],P_[1:])],Matrix.Identity(4),1.)
    return [*L,f]
BUILD['rpost']=lambda:[lathe([(.02,0),(.72,0),(.76,.10),(.60,.24),(.15,.34),(.11,.5),(.11,3.3),(.20,3.36),(.20,3.5),(.08,3.6),(.17,3.74),(.02,3.95)],'gldm',m=30,ol=.8)]
def _bouq():
    g=[(sweep(np.array([(0,0,-.95),(0,0,-.2),(0,0,.35)]),[.10,.34,.62],m=18,cap=(.05,.05)),'pink',None,.7)]; r=random.Random(2)
    for i in range(13):
        a=i*2.4; q=.52*math.sqrt((i+.4)/13); c=np.array([q*C(a),q*S(a),.62+.34*(1-q)]); k=('mvr','ylw','white')[i%3]; g+=[tb([c-[0,0,.05],(c[0]*.5,c[1]*.5,-.1)],.03,'grn3',.1,5)]+[bl(c+np.array([.12*C(b),.12*S(b),0]),(.09,.09,.05),k,.25,7,10) for b in np.arange(5)*TAU/5]+[bl(c+[0,0,.05],(.06,.06,.05),'ylw' if k!='ylw' else 'dwd2',.1,7,10)]
    return g+dinokit.bowx_((0,-.34,-.25),.35,'mvr')
BUILD['bouq']=_bouq
# a real bicycle: the rider sits as on the one in the film 'dark' (front to -y)
BC_,BR_,SEATH_,BAR_=darkkit.BC,darkkit.BR,darkkit.SEATH,darkkit.BAR; YF,YR,WR=-3.85,1.75,1.52
def _bikex():
    """frame, fork, saddle with springs, handlebar with bell, lamp, mudguards, basket, rear light"""
    f='mvr'; rd=lambda a,b,r=.10,k=f:rod([a,b],r,k,.6,12); H_=(0,-2.72,4.35); S0=(0,.62,2.75); B0=(0,BC_[1],BC_[2])
    g=[rd(S0,H_,.10),rd(B0,(0,-2.90,3.65),.12),rd(S0,B0,.11),rd((0,-2.66,4.55),(0,-2.95,3.45),.14)]+[z for q in(-1,1) for z in(rd(B0,(q*.16,YR,WR),.07),rd(S0,(q*.16,YR,WR),.06),tb([(q*.12,-2.97,3.4),(q*.17,-3.3,2.5),(q*.16,YF,WR)],[.085,.075,.055],f,.5))]
    g+=[rd((0,.62,2.7),(0,.30,3.9),.07,'chrome'),bl((0,.28,SEATH_-.13),(.42,.62,.15),'blk2',.8,14,24),bl((0,-.42,SEATH_-.13),(.16,.44,.11),'blk2',.6,12,18)]+[tb([(q*.22,.45,3.75),(q*.25,.55,3.9),(q*.22,.5,4.0)],.03,'chrome',.1,5) for q in(-1,1)]
    g+=[rod([(0,-2.68,4.5),(0,-2.74,4.95)],.08,'chrome'),rod([(-BAR_[0]-.26,BAR_[1]+.05,BAR_[2]),(-.62,-2.58,BAR_[2]+.02),(-.2,-2.76,BAR_[2]),(.2,-2.76,BAR_[2]),(.62,-2.58,BAR_[2]+.02),(BAR_[0]+.26,BAR_[1]+.05,BAR_[2])],.07,'chrome')]+[rod([(q*(BAR_[0]-.30),BAR_[1]-.02,BAR_[2]),(q*(BAR_[0]+.34),BAR_[1]+.06,BAR_[2])],.10,'blk2') for q in(-1,1)]+[lathe([(.02,0),(.16,0),(.14,.10),(.02,.15)],'chrome',(-.30,-2.72,BAR_[2]+.06),18,.4)]
    g+=[(sweep(np.array([(0,-3.15,4.35),(0,-3.45,4.35)]),[.20,.28],m=22,side=(1,0,0),cap=(.5,.1)),'chrome',None,.6),bl((0,-3.47,4.35),(.24,.06,.24),'glow',.3)]
    for y,a0,a1 in((YF,-.2,1.9),(YR,.9,3.2)): a=np.linspace(a0,a1,15); g.append((sweep(np.stack([a*0,y+(WR+.17)*np.cos(a),WR+(WR+.17)*np.sin(a)],1),.17,.035,10,side=(1,0,0)),f,None,.6))
    g+=[bl((0,YR+WR*.62+.55,WR+1.05),(.09,.05,.09),'redl',.4),bb((0,YR-.1,3.34),(.62,1.6,.07),'chrome',.02,.4),(sweep(np.array([(.17,BC_[1],BC_[2]),(.19,BC_[1],BC_[2])]),.46,m=34,side=(0,1,0),cap=(.05,.05)),'chrome',None,.5)]; return g
def _bwheel():
    a=np.linspace(0,TAU,49); P_=np.stack([a*0,WR*.955*np.cos(a),WR*.955*np.sin(a)],1); g=[(sweep(P_,.095,m=12,side=(1,0,0),cap=(0,0)),'rubber',None,.7),(sweep(P_*.93,.06,.03,10,side=(1,0,0),cap=(0,0)),'chrome',None,.3),(sweep(np.array([(-.18,0,0),(.18,0,0)]),.11,m=16,side=(0,1,0),cap=(.2,.2)),'chrome',None,.4)]
    return g+[rod([(q*.13,.10*C(b+q*.5),.10*S(b+q*.5)),(0,WR*.88*C(b),WR*.88*S(b))],.013,'chrome',.0,4) for i,b in enumerate(np.arange(24)*TAU/24) for q in((-1,1)[i%2],)]
BUILD.update(bikex=_bikex,bwheel=_bwheel)
def BIKEM(M,dist,T):
    P_=T.P.t.put; P_('bikex',M,1.); [P_('bwheel',M@T_(0,y,WR)@RX_(dist/WR),1.) for y in(YF,YR)]
def BIKEF(x0,x1,y,rps=1.15):
    """the bicycle goes from x0 to x1 (to +x); feet and wheels turn"""
    def f(T,sh_,u,q,t):
        D=sh_['t1']-sh_['t0']; k=q; x=x0+(x1-x0)*k; M=T_(x,y,0)@RZ(PI/2)@RY(.025*S(t*6)); BIKEM(M,(x1-x0)*k,T); ph=darkkit.pedphase(rps,u,D); T.P.t.put('crank',M@T_(*BC_)@RX_(ph),1.); [T.P.t.put('pedal_',M@T_(sd*.42,BC_[1]+BR_*C(a),BC_[2]+BR_*S(a)),1.) for sd,a in((-1,ph+PI),(1,ph))]
        T.glows.append(((x+3.9,y,4.3),(1.,.93,.70),1.5)); T.glows.append(((x+7.5,y,1.6),(1.,.90,.62),3.2))
    return f
def BIKEP(at,r=.5): return lambda T,sh_,u,q,t:(BIKEM(T_(at[0],at[1],0)@RZ(r)@RY(.22),0,T),T.P.t.put('crank',T_(at[0],at[1],0)@RZ(r)@RY(.22)@T_(*BC_),1.))
def BIKER(x0,x1,y,f,rps=1.15,**k): return dict(P((x0,y),PI/2,f,seat=SEATH_,pedal=rps,noblob=1,to=(x1,y),ease='l',**{**dict(look=(60,y+3,8),p=A_(aL=(-BAR_[0]-.02,BAR_[1]+.14,BAR_[2]+.02),aR=(BAR_[0]+.02,BAR_[1]+.14,BAR_[2]+.02),kL='wrap',kR='wrap',dL=(0,-1,-.1),dR=(0,-1,-.1),cp=.10)),**k}))
def TAILG(x0,x1,y,s=2.3):
    """only the end of a tail goes round the corner"""
    return RX((x0,y),0.,s,pose='walk',to=(x1,y),look=(90,y,8),f='calm',key='rtl')
BUILD['boneb']=lambda:dinokit._bone(1.,'mbn')
def DOORS(a,z=4.92):
    """the two bronze doors of the museum: a 0 shut .. 1 open inwards"""
    def f(T,sh_,u,q,t): k=a(q) if callable(a) else a; T.P.t.put('mleaf',T_(-4.5,16.9,z)@RZ(1.45*k),1.); T.P.t.put('mleafr',T_(4.5,16.9,z)@RZ(-1.45*k),1.); k>.1 and T.glows.append(((0,15.5,z+6.),(1.,.72,.38),5.5*k))
    return f
def _mir(): return [(np.asarray(a[0])[:,::-1]*np.array([-1,1,1]),*a[1:]) for a in dinokit.mleaf()]
BUILD['mleafr']=_mir
COL.update(coir='#B9854A',coir2='#7A2E2A'); BUILD['matx']=lambda:[bb((0,0,.06),(6.0,3.3,.12),'coir2',.05,.8),bb((0,0,.14),(5.3,2.6,.10),'coir',.04,.6)]
# ---- j, k, l
import farland
BUILD['rampx']=lambda:[bb((0,y,0),(10.4,1.55,.22),'dwd',.05,.7,R_(0,-math.atan2(3.0,9.6),0)) for y in np.linspace(-3.2,3.2,5)]+[bb((-3.8+1.9*i,0,-1.15+.62*i+.17),(.22,7.6,.14),'dwd2',.03,.4,R_(0,-math.atan2(3.0,9.6),0)) for i in range(5)]
def CAGE_(at,a=0.,fly=None):
    """the truck with the cage; a: how far its back door is open (then there is a ramp); fly: the moment in which the door leaves for good"""
    def f(T,sh_,u,q,t):
        k=a(q) if callable(a) else a; x,y=at; T.P.t.put('cagetr',T_(x,y,0),1.)
        if fly is not None and q>fly: v=(q-fly)*3.2; T.P.t.put('cagedr',T_(x-14.6-22*v,y+2*v,3.1+9*v-9*v*v)@RZ(.5*v)@RY(-4.2*v),1.)
        else: T.P.t.put('cagedr',T_(x-14.5,y+4.45,3.1)@RZ(-1.75*k)@T_(0,-4.45,0),1.)
        k>.02 and T.P.t.put('rampx',T_(x-19.3,y,1.5),1.)
    return f
def CLIPH(who,n='clip9',i=0,s=.78):
    def f(T,sh_,u,q,t): g=T.C[who].grip(i).translation; M=BM(T,who); T.P.t.put(n,T_(*g)@M.to_3x3().to_4x4()@T_(.55,-.35,.55)@RX_(-.55)@RZ(.12),s)
    return f
def BALLH(who,s=BS):
    def f(T,sh_,u,q,t): a,b=T.C[who].grip(0).translation,T.C[who].grip(1).translation; m=(a+b)/2; M=BM(T,who); o=M.to_3x3()@Vector((0,-.25,.28)); T.P.t.put('ballx',T_(*(m+o))@RZ(.4),s)
    return f
def BALLUP(who,q0,p,s=BS):
    h=BALLH(who,s); return lambda T,sh_,u,q,t:T.P.t.put('ballx',T_(*p)@RZ(.35),s) if q<q0 else h(T,sh_,u,q,t)
def BALLFLY(a,b,q0,q1,s=BS,h=7.):
    """a throw: up in an arc, then two bounces"""
    def f(T,sh_,u,q,t):
        if q<q0: return
        k=(q-q0)/(q1-q0)*1.25; k1=min(1.,k); x=a[0]+(b[0]-a[0])*k1; y=a[1]+(b[1]-a[1])*k1; z=a[2]+(b[2]-a[2])*k1+4*h*k1*(1-k1)
        T.P.t.put('ballx',T_(x,y,max(BZ,z))@RY(-t*11)@RX_(t*7),s)
    return f
def ROLLB(a,b,s=BS):
    def f(T,sh_,u,q,t): d=math.dist(a,b)*q; r=math.atan2(b[1]-a[1],b[0]-a[0]); T.P.t.put('ballx',T_(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q,BZ+.8*abs(S(q*9))*(1-q))@RZ(r)@RY(d/BZ),s)
    return [f]
def VASE(at,q0,mode=0):
    """a vase on its pedestal: it rocks; at q0 it goes"""
    def f(T,sh_,u,q,t):
        T.P.t.put('pedst',T_(at[0],at[1],0),1.)
        if q<q0: T.P.t.put('vasey',T_(at[0],at[1],3.43)@RY(.16*S(t*9)*(q/q0))@RX_(.05*S(t*7)),1.); return
        k=(q-q0)*(sh_['t1']-sh_['t0'])/.55
        if k<1: T.P.t.put('vasey',T_(at[0]+2.2*k,at[1]-.6*k,3.43*(1-k*k))@RY(1.9*k),1.)
        else:
            for i in range(9): a=i*2.4; v=min(1.6,(k-1)*1.5); z=max(.12,2.6*v*(1.4+.3*(i%3)-v*1.5)); T.P.t.put('shard%d'%(i%7),T_(at[0]+2.2+(1.1+.5*(i%4))*v*C(a),at[1]-.6+(1.1+.5*(i%4))*v*S(a),z)@RZ(a)@RX_(5*v*(i%3+.5)),1.)
    return f
def _vaseb():
    """mended by two people who were in a hurry"""
    g=[]; 
    for i,a in enumerate(dinokit.vasey()):
        G=np.array(a[0],float); z=G[...,2]; k=(z>1.5).astype(float)+(z>2.6); G[...,0]+=.16*(k==1)-.12*(k==2); G[...,1]+=-.05*(k==1)+.10*(k==2); g.append((G,*a[1:]))
    for x,z,r in((-.55,1.5,.6),(.35,1.55,-.4),(.0,2.62,.9),(-.35,2.0,-.9),(.6,2.3,.5)): y=-math.sqrt(max(.05,1.02**2-x*x))*(.98 if z<2.5 else .82)-.03; g+=[bb((x+.16,y,z),(.62,.05,.17),'pink',.02,.35,R_(0,r,-x*.9)),bb((x+.16,y-.02,z),(.17,.05,.13),'white',.02,.1,R_(0,r,-x*.9))]
    return g
BUILD['vaseb']=_vaseb; BUILD['gluex']=lambda:[(sweep(np.array([(0,0,-.55),(0,0,-.1),(0,0,.45)]),[.20,.21,.16],[.03,.16,.15],20,side=(1,0,0)),'ylw',None,.6),lathe([(.02,.45),(.09,.45),(.05,.75),(.02,.80)],'mvr',m=14,ol=.4)]
def VASEB(at,glue=0):
    def f(T,sh_,u,q,t): T.P.t.put('pedst',T_(at[0],at[1],0),1.); T.P.t.put('vaseb',T_(at[0],at[1],3.43)@RY(.02*S(t*3)),1.); glue and T.P.t.put('gluex',T_(at[0]+.95,at[1]-.6,3.5)@RX_(1.45)@RZ(.4),.9)
    return f
def KNFALL(at,q0):
    def f(T,sh_,u,q,t):
        k=max(0.,(q-q0)*(sh_['t1']-sh_['t0'])/.7); a=1.5*min(1.,k)**2; M=T_(at[0],at[1],0)@RZ(.3)@RX_(a+(.05*S(t*9)*(q/q0) if q<q0 else .06*max(0,S((k-1)*12))*(k>1)*max(0,2-k))); T.P.t.put('knight',M,1.)
    return f
BUILD['lanth']=lambda:[lathe([(.02,-.62),(.34,-.62),(.36,-.50),(.28,-.42),(.02,-.42)],'iron2',m=22,ol=.7),lathe([(.26,-.42),(.33,-.12),(.27,.20)],'lampy',m=22,ol=.5),lathe([(.02,.20),(.30,.20),(.32,.27),(.14,.44),(.10,.52),(.02,.52)],'iron2',m=22,ol=.6),tb([(-.30,0,.24),(-.26,0,.66),(0,0,.86),(.26,0,.66),(.30,0,.24)],.03,'iron2',.3,6)]
def LANT(who,i=1):
    def f(T,sh_,u,q,t): g=T.C[who].grip(i).translation; T.P.t.put('lanth',T_(g.x,g.y-.1,g.z-.86)@RY(.08*S(t*3)),1.15); T.glows.append(((g.x,g.y-.4,g.z-.9),(1.,.76,.38),3.0+.15*S(t*13)))
    return f
def OUTB(p,q0,s=BS):
    """out of his mouth on the floor of the cage, rolls to the edge"""
    def f(T,sh_,u,q,t):
        if q<q0: return
        k=min(1.,(q-q0)/.22); k2=max(0.,(q-q0-.22)/(1-q0-.22)); z=p[2]+(3.1+BZ-p[2])*k*k; x=p[0]-1.2*k-3.4*k2*(2-k2)*.9; T.P.t.put('ballx',T_(x,p[1],max(3.1+BZ,z)+.5*abs(S(k2*7))*(1-k2)*(k>=1))@RY(-6*k2),s)
    return f
def DIG(at,n):
    """thirty years in the sand: 0 only the top of the head, 1 half of her, 2 all of her, between poles"""
    zz=farland.duz(*at) if hasattr(farland,'duz') else 0.
    def f(T,sh_,u,q,t):
        T.P.t.put('motherb_',T_(at[0]-(6 if n<2 else 3),at[1]+(1 if n<2 else 4),zz+(-9.2,-5.2,-.2)[n]),.95 if n<2 else .9)
        for x,y in(((-2,-1.6),(3,-2.0),(5,3.)) if n<2 else ()): T.P.t.put('pegx',T_(at[0]+x,at[1]+y,zz),1.)
        n==2 and T.P.t.put('scafx',T_(at[0]-1.,at[1]+7.5,zz),1.)
    return f
BUILD['motherb_']=lambda:dinokit.mother(False); BUILD['pegx']=lambda:[rod([(0,0,-.5),(0,0,1.5)],.07,'dwd2',.5),bb((0,-.08,1.25),(.5,.05,.34),'paperw',.02,.4)]
BUILD['scafx']=lambda:[rod([(x,y,0),(x,y,13)],.14,'dwd2',.6) for x in(-9,-3,3,9) for y in(-1.2,1.2)]+[bb((0,0,z),(19,2.6,.18),'dwd',.04,.6) for z in(4.5,9.)]+[rod([(a,-1.3,z),(a+6,-1.3,z+4.5)],.10,'dwd3',.5) for a in(-9,-3,3) for z in(0,4.5)]
def BRUSHH(who):
    def f(T,sh_,u,q,t): g=T.C[who].grip(1).translation; M=BM(T,who).to_3x3().to_4x4(); T.P.t.put('tbrush',T_(*g)@M@RX_(1.9)@T_(0,0,.5),.95); [fx.puff(T,(g.x+.3*S(i*3+t*3),g.y-.5,g.z-.6-.3*i),.22,'#EAD9AE',.5*(1-((t*1.3+i*.3)%1)),i) for i in range(3)]
    return f
def STAMPB(at,q0):
    """the stamp in her hand, and what it leaves"""
    def f(T,sh_,u,q,t): g=T.C['clerk'].grip(1).translation; T.P.t.put('stampx',T_(g.x,g.y,g.z)@RZ(PI/2),.95); T.P.t.put('formd' if q>q0+.03 else 'form10',T_(at[0],at[1],CT+.03)@RZ(.0)@RX_(-PI/2),.80); T.P.t.put('padx',T_(5.0,2.0,CT)@RZ(1.4),.72)
    return f
def _specx():
    g=[]
    for q in(-1,1): g+=[ring3((q*.40,0,0),.33,.035,'y',34,'blk2',.5,8),(sweep(np.array([(q*.40,.0,0),(q*.40,.01,0)]),.31,m=28,side=(1,0,0),cap=(.05,.05)),'glsx',None,.0),tb([(q*.73,0,.06),(q*.80,.3,.06),(q*.80,1.0,.04),(q*.78,1.2,-.14)],.03,'blk2',.3,6)]
    return g+[tb([(-.08,0,.08),(0,-.04,.13),(.08,0,.08)],.035,'blk2',.3,6)]
BUILD['specx']=_specx
def SPECFLY(a,b,q0):
    def f(T,sh_,u,q,t):
        if q<q0: return
        k=min(1.,(q-q0)/(1-q0)/.85); T.P.t.put('specx',T_(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k+4*3.2*k*(1-k))@RZ(1.2*k)@RX_(9*k*(1-k)*2),1.5)
    return f
def ROLLBACK_(a,b,q0,q1,s=BS):
    """nobody touches it. It trembles, then it rolls, all alone"""
    def f(T,sh_,u,q,t):
        k=ramp(q0,q1)(q); d=math.dist(a[:2],b[:2])*k; r=math.atan2(b[1]-a[1],b[0]-a[0]); z=a[2]+(b[2]-a[2])*(ramp(.35,.55)(k) if abs(a[2]-b[2])>.1 else k); tr=.03*S(t*23)*(q0*.45<q<q0); T.P.t.put('ballx',T_(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,z)@RZ(r)@RY(d/BZ+tr*2)@RZ(.35),s)
    return f

# ---- the sketches without words
def TREEUP(at,s=1.35):
    """he put the tree back. The other way up"""
    return lambda T,sh_,u,q,t:T.P.t.put('thtree',T_(at[0],at[1],9.2*s+.25*S(t*1.7)*0)@RZ(PI)@RX_(PI)@T_(0,0,0),s)
BUILD['sneakb']=lambda:[(sweep(np.array([(-.62,0,.10),(-.1,0,.16),(.35,0,.12),(.72,0,.06)]),[.24,.27,.27,.20],[.20,.24,.19,.13],20,side=(0,1,0)),'mvb',None,.8),bb((.05,0,-.10),(1.55,.56,.16),'white',.07,.6),(sweep(np.array([(-.45,0,.25),(-.42,0,.52)]),[.24,.25],m=20,side=(0,1,0),cap=(.05,.05)),'mvb',None,.6)]+[tb([(.0+.14*i,-.16,.36-.03*i),(.05+.14*i,0,.41-.03*i),(.0+.14*i,.16,.36-.03*i)],.03,'white',.2,6) for i in range(4)]
def SPRAY(c,q0,q1,n=70,seed=4):
    """water and soap in all directions"""
    R=random.Random(seed); D=[(R.uniform(0,TAU),R.uniform(-.3,1.1),R.random(),R.uniform(.5,1.3)) for _ in range(n)]
    def f(T,sh_,u,q,t):
        if not q0<q<q1+.12: return
        for i,(a,e,p,v) in enumerate(D):
            k=(t*2.6*v+p)%1; r=11*k*v; T.fx.append((3. if 0 else 0.,(c[0]+r*C(a)*C(e),c[1]+r*S(a)*C(e)*.8,c[2]+r*S(e)-6*k*k),.30+.40*v,(.82,.94,1.,.95*(1-k)),i*1.7,0.))
    return f
def DRIP(L):
    def f(T,sh_,u,q,t):
        for i in range(16): x,y=L[i%len(L)]; k=(t*1.5+i*.37)%1; fx.puff(T,(x+.9*S(i*4.1),y-.3,6.4*(1-k*k)),.10,'#CDEBFA',.9,i)
    return f
def FOAMHAT(who):
    def f(T,sh_,u,q,t): H_=darkkit.headm(T.C[who]); T.P.t.put('foamh',H_@T_(0,0,1.02),1.35)
    return f
BUILD['foamh']=lambda:[bl((.34*C(a)*q,.34*S(a)*q,.10+.20*(1-q)+.05*S(a*3)),(.30,.30,.26),'brs3',.5,12,18) for a,q in [(i*2.4,math.sqrt(i/9)*1.5) for i in range(10)]]
BUILD['wheelx']=lambda:dinokit.ring3 and [ring3((0,0,0),.95,.10,'y',40,'blk2',.8,10)]+[tb([(.86*C(a),0,.86*S(a)),(.3*C(a),.08,.3*S(a)),(0,.12,0)],.07,'chrome',.4,8) for a in(-PI/2,PI/6,5*PI/6)]+[bl((0,.10,0),(.24,.10,.24),'blk2',.5,12,20)]
def WHEELH(who):
    """all that is left of the truck"""
    def f(T,sh_,u,q,t): a,b=T.C[who].grip(0).translation,T.C[who].grip(1).translation; m=(a+b)/2; M=BM(T,who); T.P.t.put('wheelx',T_(m.x,m.y,m.z)@M.to_3x3().to_4x4()@RX_(-.5)@RY(.25*S(t*2.2)),.78)
    return f
from extras import man as _man
_man('icem','#F4F6F8','shirt','#E98AA8','cap','#F4F6F8',sc=1.21,w=.98,collar='shirt',shirt='#F4F6F8',tache='handle',cols=dict(strap='#E8607A',bill='#E8607A'),apron=dict(col='#F6A8C0',drop=1.1)); animals_pe=dinokit.PEOPLE; animals_pe['icem'].update({'tachec':'#4A3226'}); _ic={'icem':animals_pe['icem']}; dinokit.close_fit(_ic); animals_pe.update(_ic)
def LEASHT(x0,x1,y=-14.4):
    """TANK has the lead in his teeth"""
    return leash_(lambda q,t:(x0+(x1-x0)*q+1.5,y-.1,1.75),lambda q,t:(x0+(x1-x0)*q-6.3,-14.6,10.0),.10)
def SACKH(who):
    def f(T,sh_,u,q,t): g=T.C[who].grip(1).translation; M=BM(T,who); o=M.to_3x3()@Vector((.1,1.0,-.9)); T.P.t.put('sackx',T_(g.x+o.x,g.y+o.y,g.z-2.6+.06*S(t*7)),1.)
    return f
new('sckc','#B08A5A','canvas'); BUILD['sackx']=lambda:[(sweep(np.array([(0,0,.1),(0,0,.7),(.05,0,1.5),(.05,0,2.1),(0,0,2.45)]),[.85,1.10,.95,.42,.20],m=26),'sckc',None,1.),(sweep(np.array([(0,0,2.4),(.06,0,2.75),(.02,0,2.95)]),[.18,.36,.30],m=18,cap=(.05,.05)),'sckc',None,.6),ring3((0,0,2.42),.22,.05,'z',20,'dwd2',.3)]
def bushw(h,g,P,inf):
    """disguise: a tree. He thinks of nothing else"""
    R=random.Random(6)
    for c,r_ in(((-.05,0,1.05),.62),((.20,.45,.95),.45),((.10,-.48,.98),.46),((-.42,.10,.90),.44)):
        h.b(c,(r_,r_,r_*.85),('lfa','lfb')[R.random()<.5],.7,None,16,24)
        for i in range(12): a,z=R.uniform(0,TAU),R.uniform(-.2,1.); q=math.sqrt(1-min(1,z*z)); p=(c[0]+r_*q*C(a),c[1]+r_*q*S(a),c[2]+r_*.85*z); h.b(p,(.13,.09,.05),('lfb','lfc')[i%2],.25,Rm(a,z),7,10)
    BP,rr=inf['BP'],inf['r']
    for q in(-1,1):
        p=BP[45]; a=np.array([p[0]+.35,q*.95,p[2]-.55]); b=a+np.array([.35,q*.55,1.5]); g.append(tb([a+[-.05,0,-.5],a,(a+b)/2+[.1,0,0],b],[.10,.09,.07,.03],'brk1',.6,8)); [g.append(bl(b+np.array([.3*S(i*2.1),.3*C(i*2.1),.25*((i%3)-1)]),(.34,.34,.28),('lfa','lfb')[i%2],.6,12,18)) for i in range(5)]
from animals import Rm

BUILD['stoolr']=lambda:[bb((0,0,2.45),(2.3,2.1,.25),'dwd',.08,.9)]+[bb((0,-.84+.42*i,2.60),(2.2,.36,.08),'dwd3',.03,.3) for i in range(5)]+[rod([(sx*.95,sy*.85,0),(sx*.85,sy*.75,2.4)],.12,'dwd2',.6) for sx in(-1,1) for sy in(-1,1)]+[rod([(-.9,sy*.8,1.1),(.9,sy*.8,1.1)],.07,'dwd2',.5) for sy in(-1,1)]
