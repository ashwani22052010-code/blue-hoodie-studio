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
A=lambda *a,**k:B(None,('',town(*a,alone=1,**k)),d=1.)
A(CM((5,-13,6.4),(0,-1.,3.0),34),{},livefx=[put('doghouse',(-1.5,-1.4),0,(0,0,-50)),put('bowlx',(2.6,-5.)),put('ballx',(4.6,-4.6),.42)])
B(None,('',sh('gallery')(CM((1,-14.4,7.4),(0,2,6.2),22),{},livefx=[put('mbase',(0,1)),put('mother',(0,1),.48)],alone=1)),d=1.)
A(CM((6.,-7,6.),(5.6,-1.4,4.2),40),{},livefx=[put('mbase',(-1.2,0),-6),put('mother',(-1.2,0),-6.)])
A(CM((0,-7,3.4),(0,-2.,.9),40),{},livefx=[put('stampx',(-1.6,-2.6),.9,(0,0,20)),put('padx',(-.0,-2.)),put('bellx',(1.8,-2.6)),put('toothx',(2.9,-.9),.2,(0,0,30)),put('eggx',(-3.3,-1.)),put('eggc',(-5.6,-1.4))])
A(CM((4.6,-8.5,5.4),(1.8,-2.4,4.7),44),{},livefx=[rex_('rex',(-.6,-1.4),-.75,s=1.,key='rexh',jaw=.25,tong=1,f='happy')])
A(CM((8,-13,5.4),(0,-1.4,2.6),30),{},livefx=[rex_('rex',(1.2,-1.4),-.8,s=1.,pose='sit',f='happy',tong=1),lambda T,s,u,q,t:moving.put(T,'car5',-6.5,3.4,-.25,0,0.,0,1.)])
A(CM((2.4,-19,6.4),(.2,-1.2,3.1),30),{},livefx=[put('doghouse',(-6.2,-.6),0,(0,0,-62)),put("bowlx",(-2.2,-4.0)),put("ballx",(5.0,-4.0),.42),rex_('rex',(1.6,-1.2),-.95,s=1.12,pose='sit',f='happy',tong=1,key='rexA'),rex_('rex',(7.6,-2.2),-2.2,s=.62,age=0,f='happy',key='rexB')])
START=0; END=T[0]; KEY=set(); HITS=[]
