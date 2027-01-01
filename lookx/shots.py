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
# the picture for YouTube (dino/thumb.py)
from cine import P
A2=lambda **k:dict(k,_arms=1)
S1(elm,CM((0,-24.6,6.4),(.3,0,8.4),27),mood='day',livefx=[rex_('rex',(7.6,5.4),-H2-.34,s=4.0,pose='lie',look=(-7.5,-24,8.4),f='happy',tong=.62,jaw=.42,wear=[earsw],key='rt1',wagbig=1)])
SHOTS[-1]['cast']=dict(boy=P((-5.3,-12.8),.22,'nervous_laugh',look='cam',noblob=1,p=A2(aR=(1.65,-.9,6.2),kR='open',aL=(-1.5,-.9,6.2),kL='open')))
START=0; END=T[0]; KEY=set(); HITS=[]
