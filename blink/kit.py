"""Places, cameras and habits that come again and again in 'blink'."""
from cine import *
import numpy as np
import things,wonder,fx,moving,hearkit,dropkit,speedkit,waitkit,blinkkit
from animals import *; from hearkit import *; from dropkit import *; from speedkit import *; from blinkkit import *
from waitkit import pengu,onfeet; from wonder import M_
INSIDE['homef']=INSIDE['home']
home,homef,den,klas,town,yard,lane,moon,seab,vol,dune,floe,mars,rng,ast,arena,above,rail,brine=[sh(n) for n in('home','homef','den','klas','town','yard','lane','moon','seabed','crater','dune','floe','mars','rings','astra','arena','above','rails','brine')]
H2=PI_/2; A_=lambda **k:dict(k,_arms=1); N_,S__,E_,W__=PI_/2,-PI_/2,0.001,PI_
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*at,z),e),s))
SP=dict(alone=1)

from doorway import camel_
import vehicles as v
from dream import moonz
from speedkit import express_
desk=lambda i,j:(-10.2+i*6.0,3.2-j*5.0-2.4)
MZ=moonz(0,0); UPZ=-6.15; RF=(-7.4,9.6); RZ=13.85      # the ground of the moon, of the clouds; the roof before the window (lane)
def pupil(who_,i,j,f='neutral',**kw): return {who_:P(desk(i,j),PI_,f,seat=2.35,**{**dict(look=(-1.5,12.6,8.4)),**kw})}
def lesson(seed=1,skip=(),teacher=True,**kw):
    N=['stu0','stu1','stu2','stu3','stu4','stu5','stu6','stu7','stu8','stu9','stu10','stu11','nerd','sporty']; C={}; r=random.Random(seed); cells=[(i,j) for j in range(4) for i in range(4) if (i,j) not in skip]
    for k,(i,j) in zip(N,cells): C.update(pupil(k,i,j,r.choice(('neutral','focused','bored','curious','smile')),bg=1))
    return C
def flashes(n=60,seed=1):
    """cameras flash in the stands"""
    r=random.Random(seed); D=[(r.uniform(-85,85),r.choice((56,60,66,72,80,90)),r.random()*9) for _ in range(n)]
    def f(T,sh_,u,q,t):
        for x,y,p in D:
            k=(t*1.1+p)%3.
            if k<.12: fx.ember(T,(x,y,4+(y-52)*.72),1.5*(1-k/.12),'#FFFFFF',.95)
    return f
def team(av=(),seed=1):
    D=dict(ply0=(50,-7),ply1=(41,9),ply2=(55,6),ply3=(30,-16),ply4=(26,14)); r=random.Random(seed); return {k:W((x,y),(x+r.uniform(-7,3),y+r.uniform(-4,4)),r.choice(('determined','surprised','competitive')),'run',bg=1) for k,(x,y) in D.items() if all(math.dist((x,y),a)>5 for a in av)}
keeper=lambda f='nervous',at=(63.4,0),**k: P(at,-PI_/2,f,**{**dict(p=dict(cp=.35,aL=(-1.5,-1.4,4.8),aR=(1.5,-1.4,4.8),kL='open',kR='open',fL=(-1.0,0,0),fR=(1.0,0,0),_arms=1)),**k})
def boat(x=0,y=0,r=0.,amp=1.25,**k): return v.afloat('trawler',x,y,r,lev=0.,amp=amp,wd=-.5,spray=1,**k)
deck=lambda b,w=(-1.5,-1.65,2.74),rot=0,f='worried',**k: {**P((0,0),rot,f),**{'in':(b,w),'rot':rot},**k}
STORM=dict(mood='night',fog=dict(c='#1E2C58',d=.010,z0=16.,h=30.),wind=1.,seamod=dict(amp=1.25))
# ---- eyelids: I opens at the start of the shot, O closes at its end
def lid(s,a,b): s[4]['lid']=(a,b); return s
I=lambda s,a=.24: lid(s,a,(s[4].get('lid') or (0,0))[1]); O=lambda s,b=.17: lid(s,(s[4].get('lid') or (0,0))[0],b)
# ---- the kitchen table. sister left, he right, both look into the camera; lamp over it, window behind
SS=(-13.,4.0); SB=(-9.,4.0); TB=(-11.,1.2); LAMP=(-11.,1.2,8.7); EV=dict(mood='lamp',alone=1,clock=(19,42)); EL=(-2.,-4.)
SI=lambda f='happy',**k:{'sister':P(SS,.0,f,seat=3.5,**{**dict(look='boy'),**k})}
BO=lambda f='smile',**k:{'boy':P(SB,.0,f,seat=2.4,**{**dict(look='sister'),**k})}
MU=lambda f='warm',**k:{'mother':P((-16.9,1.2),H2,f,**{**dict(look=(-11,1.2,6)),**k})}
DA=lambda f='warm',**k:{'father':P((-16.4,6.4),H2-.55,f,**{**dict(look=(-11,1.2,6)),**k})}
def table_(hot=1,bread=1,moth=1,his=1,draw=0):
    L=[put('soupb',(-13,2.0),4.02,(0,0,0),1.),put('ycup',(-11.75,2.35),4.45,(0,0,200))]+([put('soupb',(-9,2.0),4.02)] if his else [])+([put('slice',(-7.95,1.75),4.32,(-80,0,20),.85)] if bread else [])
    return L+([steam_((-13,2.0,4.6)),steam_((-9,2.0,4.6))] if hot else [])+([moth_(LAMP)] if moth else [])+([put('draw0',(-12.4,.65),4.12,(-88,0,0),.62)] if draw else [])
TW=lambda l=26:KA((-6,-11,8),(-6.6,-9.8,7.7),(-11.4,3,5.7),None,l)      # the whole table
# ---- his left wrist before his chest; who stands at A
NL=dict(mood='lamp',alone=1,clock=(1,20))
WR=A_(aL=(.25,-1.30,5.35),dL=(1,-.12,.10),rL=-1.75,eL=(-1,-.1,-.5),kL='relax',aR=(1.2,-.35,4.1))
WC=lambda A,z=0.,l=62:KA((A[0]+.10,A[1]-6.3,5.95+z),(A[0]+.12,A[1]-5.7,5.85+z),(A[0]+.26,A[1]-1.7,5.12+z),None,l)
CR=dict(hold=[('crayon','R','main',(0,0,0),1.1)])
CL=dict(f='closed',p=dict(cp=-.03,hp=-.06))
def boyat(A,rot=0,f='smile',**k): return {'boy':P(A,rot,f,**k)}
