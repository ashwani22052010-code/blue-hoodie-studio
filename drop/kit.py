"""Places, cameras and habits that come again and again in 'drop'."""
from cine import *
import numpy as np
import things,wonder,fx,doorway,waitkit,moving,hearkit,dropkit
from animals import *; from hearkit import *; from dropkit import *
from wonder import onhead,M_
from waitkit import onfeet
INSIDE.update(foyer=(-11.2,12.4,-12.4,8.4,.5,12.4),lostroom=(-12.2,12.2,-12.4,6.4,.6,12.2))
PRO=dict(dog=1.35,cat=.6,bird=.45,cow=1.7,rat=.5)
def sh_(n):
    g=sh(n)
    def f(c,cast=None,**k):
        w=c.get('who')
        if c.get('fix') is None and isinstance(w,tuple) and not isinstance(w[0],str) and not isinstance(c['size'],str):
            B_=[x for x in k.get('livefx',[]) if hasattr(x,'head') and math.dist(x.head,w)<4.2]
            if B_: x=min(B_,key=lambda x:math.dist(x.head,w)); c=dict(c,who=x.head,size=c['size']+PRO[x.kind]*x.k*36/(c['lens'] or 34))
        return g(c,cast,**k)
    return f
sq,los,sky,inc,up,lane,home,den,town,klas,yard,foy=[sh_(n) for n in('square','lostroom','skytown','incloud','above','lane','home','den','town','klas','yard','foyer')]
H2=PI_/2; A_=lambda **k:dict(k,_arms=1); G=.30
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*at,z),e),s))
N_,S__,E_,W__=PI_/2,-PI_/2,0.001,PI_
OPEN=A_(aL=(-1.5,-.8,5.6),aR=(1.5,-.8,5.6),kL='open',kR='open',dL=(-.3,-.5,.8),dR=(.3,-.5,.8))
UPA=A_(aL=(-1.3,-.4,7.9),aR=(1.3,-.4,7.9),kL='open',kR='open',dL=(-.1,-.1,1),dR=(.1,-.1,1))
Q4=dict(clock=(16,44),alone=1); Q3=dict(clock=(16,43),alone=1); Q5=dict(clock=(16,54),alone=1)
def desk(i,j): return (-10.2+i*6.0,3.2-j*5.0-2.4)
UMB=lambda n='umb1',z=5.0,x=.75:dict(hold=[(n,'R','main',(0,0,0),1.)],p=A_(aR=(x,-1.35,z),aL=(-1.2,-.4,4.1)))
KNIT=dict(pose='needles')
# the square
CLOCK=lambda l=30:KA((-3,2,17),(-2,4,18.4),(0,29.6,24.6),None,l)
SQW=lambda:KA((-9,-29,5),(-7,-27.5,6),(0,14,12.5),None,20)
SQH=lambda:KA((26,-26,26),(20,-24,20),(-2,8,8),None,21)
NAMES=('aunty0','uncle0','stu2','worker','aunty1','uncle1','lover','rider','late','stiff','lass','uncle2','kidA','stu5')
def floaters(seed=1,n=8,z=(5,17),box_=(-20,20,-12,16),names=NAMES,dz=.8,look=None,fs=('laughing','happy','excited','amazed','cheering')):
    r=random.Random(seed); N=list(names); r.shuffle(N); C={}; U=[]
    for k in N[:n]:
        for _ in range(60):
            x,y,zz=r.uniform(*box_[:2]),r.uniform(*box_[2:]),r.uniform(*z)
            if all(math.dist((x,y,zz),u)>7.4 for u in U): break
        U.append((x,y,zz)); C[k]=F0((x,y),zz,r.uniform(-.8,.8),r.choice(fs),dz=dz*r.uniform(.5,1.5),pitch=r.uniform(-.7,.7),roll=r.uniform(-.8,.8),k=r.randrange(3),bg=1)
    return C
STUFF=[('hat0',-7,-2,9,1.1),('hat2',9,3,12,1.1),('sofab',-19,2,9,1.),('matt',21,8,8,1.),('hat4',3,-8,7,1.1),('sock1',-3,-9,9,1.2),('sock3',14,-9,6,1.2),('umb4',-13,9,17,1.),('football',6,-4,16,1.1),('hat3',-25,10,14,1.1)]
PIANO=(20.,-3.6); BELL=lambda T,s,u,q,t:T.P.t.put('towbell',M_((0,34.4,41.4),(0,38*math.sin(t*6.2),0)),1.25)
# the first day: town in the rain. LP: the lamp post
LP=(8.,10.); RAINF=lambda x=6,y=8,n=230:moving.rain((x-18,x+18,y-14,y+8),n,16)
RD=dict(mood='rain',alone=1)
# his roof before the window
RF=(-7.4,9.6); RZ=13.85
# the garden: here the planes land
GP=(-8.6,3.0)
CORE=dict(mood='gold',alone=1); STO=dict(mood='storm',alone=1)
RAINS=lambda n=170:moving.rain((-22,22,-24,14),n,18)
SEA_=[('hat%d'%(i%6),-22+i*4.6,14+7*math.sin(i*2.),3+9*abs(math.sin(i*1.3)),1.3) for i in range(9)]+[('sock%d'%(i%6),-26+i*2.5,4+11*math.sin(i*1.9+1),1.5+15*abs(math.sin(i*.9+.4)),1.35) for i in range(20)]+[('kite',-15,18,14,1.6),('kite',17,20,17,1.6),('balr',-9,12,17,1.4),('balb',12,9,14,1.4),('baly',21,16,8,1.4),('matt',-23,16,5,1.),('football',7,4,9,1.2)]
SOFA=(3.6,4.4); FLW=(1.0,8.0,19.)
