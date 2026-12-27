"""the people and things of this film"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cine import *; import cine,fx,coast,vehicles as v,things,moving
from coast import capez,stz,STEP,RISE
from touch_ import put
cape,cliff,spire,lantern,cottage,brine=[sh(n,m) for n,m in(('cape','day'),('cliff','day'),('spire','night'),('lantern','night'),('cottage','day'),('brine','night'))]
LH=(98.,26.,capez(98,26)-.5+42.5*.92)
DUSK=dict(mood='dusk',fog=dict(c='#C3A6B6',d=.013,z0=12.,h=13.,wind=.05)); NIGHT=dict(mood='night',fog=dict(c='#22305E',d=.008,z0=20.,h=26.)); DAWN=dict(mood='dawn',fog=dict(c='#FFE0C4',d=.0035,z0=30.,h=16.)); STORM=dict(mood='night',fog=dict(c='#1E2C58',d=.010,z0=16.,h=30.),wind=1.)
def quay(seed,av=(),z0=(-26,26),n=7,y=(-8,5.2),keep=(),walk=.55):
    N=['salt','netta','mason','aunty0','uncle0','lass','worker','uncle1','oldie','kidA','gopi','aunty2']; r=random.Random(seed); r.shuffle(N); N=[k for k in N if k not in keep]; return crowd(N[:n],(*z0,*y),seed,0.,walk,avoid=list(av))
def moored(day=True,mine=False):
    L=[v.afloat('trawler2',-36,18.6,0.),v.afloat('skiff',-15,16.3,.12),v.afloat('trawler3',33,18.8,math.pi),v.afloat('skiff',15.5,15.9,3.0)]; mine and L.append(mine if mine is not True else v.afloat('trawler',0,18.6,0.)); return L
FLAGS=[v.flag((-3.2,9.9,11.8),1.5,3.2,('hullr','hullw'),1.1,.35),v.flag((22,10.,11.4),1.5,3.0,('hullb','hully'),1.,.35,2.)]
WASH=[v.cloth('w%d'%i,(x,-14.4,z),(x+w_,-14.4,z),h,c,.8,seed=i) for i,(x,w_,z,h,c) in enumerate(((-34,2.2,12.2,2.6,'hullw'),(-30.6,1.8,11.7,1.9,'flo'),(-27.6,2.4,11.5,3.0,'hullb'),(-24,1.6,11.4,1.8,'hully'),(6.4,2.2,11.5,2.7,'hullw'),(10,1.8,11.3,2.0,'lav2'),(13.2,2.4,11.2,2.9,'teal2')))]
def pol(k,r=6.2,dz=0.): a=k*STEP*math.pi/180; return (r*math.cos(a),r*math.sin(a),(k-.5)*RISE+dz)
