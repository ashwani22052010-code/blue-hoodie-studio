"""Places, cameras and habits that come again and again in 'speed'."""
from cine import *
import numpy as np
import things,wonder,fx,moving,hearkit,dropkit,speedkit,waitkit
from animals import *; from hearkit import *; from dropkit import *; from speedkit import *
from waitkit import pengu; from wonder import M_
SEAD=dict(z=0.,amp=.55,deep='#0C5F94',top='#2FA8CC',sky='#BFE6F6',foam=1.)
fld_,rail,home,den,lane,dune,ocean,floe,town=[sh(n) for n in('sportday','rails','home','den','lane','dune','brine','floe','town')]
H2=PI_/2; A_=lambda **k:dict(k,_arms=1); N_,S__,E_,W__=PI_/2,-PI_/2,0.001,PI_
# the wrist in front of the chest, the watch to the camera; the other hand at the crown
SHOW=A_(aL=(.25,-1.30,5.35),dL=(1,-.12,.10),rL=-1.75,eL=(-1,-.1,-.5),aR=(1.2,-.35,4.1))
WATCH=lambda v,**k:dict(on=['watch'],spd=v,**k)
from speedland import SX1 as SX1_,STX as STX_
def fx_bal(n=9,seed=2):
    """balloons that somebody has let go"""
    r=random.Random(seed); L=[(r.uniform(-60,40),r.uniform(18,34),r.uniform(6,22),r.choice(('balr','balb','baly','balg')),r.random()) for _ in range(n)]
    return lambda T,s,u,q,t:[T.P.t.put(k,M_((x+.8*math.sin(t+i),y,z+t*1.1%8)),1.3) for i,(x,y,z,k,_) in enumerate(L)] and None
def glow_(who,c=(.05,.12,.25),r=5.): return lambda T,s,u,q,t:T.glows.append((tuple(T.C[who].root.matrix_world.translation+Vector((0,-1,3.5))),tuple(v*(.55+.25*math.sin(t*23)) for v in c),r))
redglow_=lambda who:glow_(who,(.22,.05,.03),3.4)
def wake_(who,c,k=1.):
    """sand, water or snow that flies up behind somebody at full speed"""
    def f(T,s,u,q,t):
        p=T.C[who].root.matrix_world.translation
        for i in range(34):
            v=(t*2.2+i/34)%1; h=lambda a:fx.H(i,a); sd=(1 if i%2 else -1); fx.puff(T,(p.x-1.2-15*v,p.y+sd*(.8+3.6*v*h(1)),p.z+.3+(4.6*h(2)+1.)*math.sin(math.pi*min(1,v*1.25))),(.5+1.8*v)*k,c,.80*(1-v)**.8,i,t+i)
        for i in range(40): v=(t*2.6+fx.H(i,5))%1; h=lambda a:fx.H(i,a); fx.ember(T,(p.x-.6-12*v,p.y+(h(1)-.5)*8*v,p.z+.3+(6*h(2)+1.)*math.sin(math.pi*min(1,v*1.2))),.10+.12*h(3),c,.9*(1-v))
    return f

def nolegs_(who):
    """somebody who leans out of a window: what is behind the wall is not drawn"""
    def f(T,s,u,q,t):
        c=T.C[who]; c.legs.o.hide_render=True
        for x in c.shoes: x.o.hide_render=True
    return f
