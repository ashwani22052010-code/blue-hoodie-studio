"""things and people of the newest films, alone and large (materials, see engine/mats.py)"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cine import *
import numpy as np,things,fx,moving,hearkit,darkkit,darkland,toastkit,pizzakit,vehicles,animals
from things import *; from wonder import M_; from toastkit import *; from pizzakit import *
town,elm,square,home=[sh(n) for n in('town','elm','square','home')]; H2=PI_/2
put=lambda n,at,z=0.,e=(0,0,0),s=1.:(lambda T,sh_,u,q,t:T.P.t.put(n,M_((*(at(q) if callable(at) else at),z(q) if callable(z) else z),e(q) if callable(e) else e),s(q) if callable(s) else s))
CM=lambda p0,t0,l=30:KA(p0,p0,t0,None,l)
from mats import *
from rex import *
from dinokit import *
import dinoland,cine
cine.INSIDE.update(licence=(-16.3,16.3,-12.3,9.3,.7,13.4),musea=(-35,35,-19,21,.7,35))
lic,mus,front,ring_=[sh(n) for n in('licence','musea','musfront','ring')]
A=lambda *a,**k:B(None,('',town(*a,alone=1,**k)),d=1.)
S1=lambda pl,cam,d=1.,**k:B(None,('',pl(cam,{},alone=1,**k)),d=d)
# ---- pictures
def MARKS(T,s,u,q,t):
    for x in range(-20,24,4):
        for y in range(-20,12,4): T.P.t.put('ballx',M_((x,y,.5),(0,0,0)),1.2 if x%20==0 or y%20==0 else .6)
S1(elm,CM((0,-30,26.),(0,0,2.),24),mood='day',livefx=[MARKS])
S1(elm,CM((0,-24,6.),(0,6,7.),24),mood='day',livefx=[put('doghouse',(6,2),0,(0,0,-70)),rex_('rex',(-6,2),-.6,s=2.6,key='r1')])
S1(home,CM((0,-14,10.),(0,2,5.),18),livefx=[MARKS])
S1(town,CM((0,-20,16.),(0,4,2.),22),livefx=[MARKS])
S1(sh('cape'),CM((0,-34,16.),(0,0,2.),22),livefx=[MARKS])
S1(sh('den','star'),CM((-7,-11.5,8.),(3,2,4.),20),livefx=[MARKS])
START=0; END=T[0]; KEY=set(); HITS=[]
