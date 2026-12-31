"""Places, cameras and habits that come again and again in 'pizza'."""
from cine import *
import numpy as np
import things,wonder,fx,moving,hearkit,blinkkit,darkkit,darkland,toastkit,pizzakit,pizzaland,toon,vehicles,animals,hands
from animals import *; from hearkit import *; from blinkkit import *; from darkkit import *
from speedkit import sbus_,wind_; from pizzakit import *; from wonder import M_
from toastkit import busm_,bolt_l,rainfall_,moon_,beamsearch_
import cine
for n,b in dict(pizzeria=(-15.3,15.3,-12.4,10.3,.7,12.7),gallery=(-19.4,19.4,-14.4,8.4,.7,15.4)).items(): cine.INSIDE[n]=b
cine.INSIDE['homeb']=cine.INSIDE['home']
import dragonland
piz,gal,home,town,square,sky,above,abovn,incl,arena,zoo,elm,den,skyt=[sh(n) for n in('pizzeria','gallery','home','town','square','skytown','above','abovn','incloud','arena','zoo','elm','den','skytown')]; home=sh('homeb')
abovn=sh("abovn","night"); H2=PI_/2; TAU_=2*PI_; A_=lambda **k:dict(k,_arms=1); AL=dict(alone=1); live=toastkit.live
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*(at(q) if callable(at) else at),z(q) if callable(z) else z),e(q) if callable(e) else e),s(q) if callable(s) else s))
ramp=lambda a,b,x0=0.,x1=1.:(lambda q:x0+(x1-x0)*(lambda k:k*k*(3-2*k))(max(0.,min(1.,(q-a)/(b-a)))))
CM=lambda p0,p1,t0,t1=None,l=30,l1=None,**k:KA(p0,p1,t0,t1,l,l1,**k)
BR=-H2; OP=dict(kL='open',kR='open'); UPA=A_(aL=(-1.5,-.7,8.0),aR=(1.5,-.7,8.0),**OP); XA=A_(aL=(.35,-1.35,5.0),aR=(-.35,-1.25,4.7),kL='fist',kR='fist')
AH=A_(aL=(-1.7,-.3,3.9),aR=(1.7,-.3,3.9),kL='fist',kR='fist'); FACEP=A_(aL=(-.95,-1.3,6.9),aR=(.95,-1.3,6.9),**OP)
PT=lambda x=.7,z=6.6,**k:A_(aR=(x,-1.75,z),kR='point',aL=(-1.1,-.4,4.0),**k)
JP=lambda ph=0.:[(.08+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.40+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6))),(.72+ph,.2,dict(pz=.55,fL=(-.45,0,.6),fR=(.45,0,.6)))]
def jump(at,rot,f='joy.9 loud',ph=0.,**k): return P(at,rot,f,**{**dict(p=UPA,k=JP(ph)),**k})
# ---- the restaurant: oven (-7,8.2), counter (3.4,6.4) top 4.2, table four (11.2,3.2), the front door in the west wall (-16,-5.5)
OV=pizzaland.OVEN; T4=pizzaland.T4
def PZ(mood='day',h=(10,0),*m,**k): return dict(dict(mood=mood,clock=h,alone=1,livefx=list(m)),**k)
CPL=lambda fa='happy',fb='love.8',**k:{'arth':P((T4[0]-2.9,T4[1]),H2,fa,seat=2.4,look='marg',**k),'marg':P((T4[0]+2.9,T4[1]),-H2,fb,seat=2.4,look='arth',**k)}
CNDL=lambda T,s,u,q,t:fx.flame(T,(T4[0],T4[1]+.3,6.7),.26,seed=t*.4,a=.95)
# ---- the kitchen at home, evening
KT=dict(clock=(19,0),mood='lamp',alone=1); TB=(-11.,1.2)
MOM=lambda at,r,f,**k:{'mother':P(at,r,f,**k)}
CAPH=lambda who='boyc':(lambda T,s,u,q,t:T.P.t.put('capx',darkkit.headm(T.C[who])@Matrix.Translation((0,-.02,.62))@Matrix.Rotation(-H2,4,'Z'),1.06))
PARK=lambda n,x,y,r=0.,z=0.,s=1.:(lambda T,sh_,u,q,t:moving.put(T,n,x,y,r,0.,z,0,s))
hill=sh("hill"); river=sh('river')
def cape_(who,wind=1.,c='awr'):
    """a tablecloth as a cape"""
    def f(T,s,u,q,t):
        M=T.C[who].root.matrix_world; g=[]; S_=[[(x*(1+.35*k),.62+.5*k+wind*(1.5*k*k+.35*k*math.sin(t*6+k*4+x)),6.15-4.6*k+wind*2.4*k*k) for x in np.linspace(-.95,.95,9)] for k in np.linspace(0,1,10)]; live(T,'tapecape',[(pizzakit.sheet(np.array(S_),.07),c,None,.9)],M,1.)
    return f
def FORKS(**k): return dict(hold=[('forkb','L','main',(0,0,0),1.2),('forkb','R','main',(0,0,0),1.2)],**k)
DM0=(0.,22.,6.); DMR=24.
DMP=lambda th,x=0.,o=0.:(x,DM0[1]-(DMR+o)*math.cos(th)*math.cos(math.asin(min(1,abs(x)/DMR))),DM0[2]+(DMR+o)*.94*math.sin(th))
DOME=dough_((DM0[0],DM0[1]),DMR,DM0[2],0.,1.,seed=3,bulge=12,amp=.035,flat_=.94,key='dgh_dome')
from things import COL,BUILD,rod,blob,box,sweep
BUILD['stoolr']=lambda:[box((2.3,2.1,.25),(0,0,2.45),'wood',b=.08),box((2.3,.2,2.6),(0,1.0,3.9),'wood',b=.08)]+[rod([(sx*.95,sy*.85,0),(sx*.85,sy*.75,2.4)],.11,'wood2') for sx in(-1,1) for sy in(-1,1)]
things.TEX['phbs']=lambda:things._pil(_phb()); COL['phbs']='#20242E'
def _phb():
    from PIL import Image as I,ImageDraw as D; F=toastkit.FN; im=I.new('RGB',(420,840),(28,32,48)); d=D.Draw(im); d.ellipse((130,120,290,280),fill=(250,246,240)); d.ellipse((170,170,190,196),fill=(30,20,60)); d.ellipse((230,170,250,196),fill=(30,20,60)); d.rounded_rectangle((160,206,260,240),16,fill=(40,30,40)); d.text((210,360),'BOSS',font=F('inter',92),fill=(255,255,255),anchor='mm'); d.text((210,440),'47 missed calls',font=F('inter',38),fill=(255,150,140),anchor='mm'); d.ellipse((60,640,170,750),fill=(220,50,50)); d.ellipse((250,640,360,750),fill=(60,180,90)); return im
BUILD['phonek']=lambda:[box((1.02,.14,2.02),(0,0,0),'black',b=.12),things.page(.92,1.84,'phbs','black',0,(0,-.085,0),th=.01)]
COL.setdefault('crsg','#D9963F'); COL.setdefault('crsd','#B8742C')
BUILD['dghd']=lambda:[blob((0,0,0),(1.55,1.55,.13),None,12,40)+('dgh',None,1.) if False else (blob((0,0,0),(1.55,1.55,.13),None,12,40),'dgh',None,1.),(blob((0,0,.02),(1.2,1.2,.13),None,12,40),'dgh',None,.0)]
BUILD['crstp']=lambda:[(blob((0,0,0),(.62,.42,.30),None,14,22),'crsg',None,.9),(blob((-.12,-.1,.10),(.36,.26,.24),None,12,18),'crsd',None,0.)]
BUILD['soupp']=lambda:[(blob((0,0,.12),(1.05,1.05,.20),None,14,36),'white',None,.9),(blob((0,0,.24),(.78,.78,.10),None,10,32),'red',None,.6)]
def _fan():
    out=[]
    for i in range(5):
        a=(i-2)*.24; M=Matrix.Rotation(a,4,'Y')@Matrix.Translation((0,0,.75)); g,*r=box((.62,.05,.96),(0,0,0),'white',b=.05); g=np.asarray(g); h=np.asarray((M@Matrix.Translation((0,.03*i,0))).to_3x3()); out.append((g@h.T+np.array((M@Matrix.Translation((0,.03*i,0))).translation),*r))
    return out
BUILD['fanc']=_fan

DTOP=dough_((DM0[0],DM0[1]),DMR,DM0[2],0.,0.,seed=3,bulge=0,amp=.012,flat_=.94,key='dgh_dtop')
def CRUSTS(T,s,u,q,t):
    """brown spots on the smooth top"""
    live(T,'tapecs',[(blob((DM0[0]+DMR*math.sin(a)*math.sin(b),DM0[1]+DMR*math.cos(a)*math.sin(b),DM0[2]+DMR*.94*math.cos(b)-.42*k),(2.3*k,1.9*k,.9*k),None,12,24),'crsg',None,.5) for a,b,k in((.75,.34,1.1),(.1,.42,1.3),(-.55,.38,1.0),(1.25,.52,1.4),(-1.0,.60,1.6))],Matrix.Identity(4),1.)
def _feat(c): return [(pizzakit.sheet(np.array([[(w*.30*math.sin(PI_*min(1,k*1.05))**.7,-.06*math.sin(k*3),1.7*k-.1) for w in(-1,-.5,0,.5,1)] for k in np.linspace(0,1,11)]),.04),c,None,.9),rod([(0,-.05,-.5),(0,-.07,1.45)],.035,c,.3)]
BUILD['featp']=lambda:_feat('ftb'); BUILD['featw']=lambda:_feat('white')
COL['ftb']='#8FA6C8'
hands.G('peel','front',p=(0,-.15,-1.6),n=(0,1,0),th=(0,0,1),z=-.33)
