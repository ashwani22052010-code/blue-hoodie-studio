"""Everything on wheels and on four legs. A vehicle looks to +x, its wheels stand on z=0 and really turn: car auto bike cycle scooter van bus2 cart train.
In a shot: livefx=[moving.drive('car1',(x0,y),(x1,y),q0,q1)]  or  moving.flow([...])  ; animals: dog cow bird kite with their own life."""
import math,numpy as np
from things import *
import things
from things import bx3,_pil
from mathutils import Matrix,Euler,Vector
COL.update(glassb='#9FD3E6',glassd='#3E6A86',tyre='#23232B',rim='#C9CED8',lampf='#FFF3C8',lampr='#D9352C',skinw='#FBFAFC',hairk='#24222E',seatk='#3A3036',autog='#2F8F5F',autoy='#F6C62F',cowc='#F4EFE6',cowb='#8A5A3A',dogc='#C98A4B',dogl='#F2DDB8',nosep='#E8A0A0',pol='#2F4A7A')
def wheel_(x,y,r,w=.42,spokes=0):
    g=[(sweep(np.array([[x,y-w/2,r],[x,y+w/2,r]]),r,m=30,side=(1,0,0),cap=(.18,.18)),'tyre',None,.8)]
    for s in(-1,1): g.append((sweep(np.array([[x,y+s*w*.42,r],[x,y+s*(w/2+.20),r]]),r*.58,m=20,side=(1,0,0),cap=(.15,.15)),'rim',None,.5)); g+=[(bx3((x,y+s*(w/2+.23),r),(r*.95,.05,.12),.02)@I3,'tyre',None,.1)]
    return g
def driver(x,y,z,hair='hairk',top='blue',s=1.):
    """somebody sits at the wheel"""
    return [(blob((x,y,z+1.55*s),(.92*s,.92*s,.92*s),None,20,30),'skinw',None,1.),(blob((x-.10*s,y,z+1.86*s),(.95*s,.97*s,.74*s),rot(0,-.28,0),16,28),hair,None,.8),(blob((x-.05,y,z-.10),(.72*s,.95*s,1.05*s),None,14,22),top,None,.9)]+[(blob((x+.86*s,y+q*.33*s,z+1.52*s),(.05,.10*s,.15*s),None,8,12),'black',None,.05) for q in(-1,1)]
COL.update(blue='#2F6FB0')
def car(body='red',L=11.):
    x=np.array([-5.5,-5.35,-4.6,-3.2,3.4,4.7,5.35,5.5]); zt=np.array([1.9,2.6,3.0,3.15,3.05,2.75,2.3,1.8]); zb=np.array([1.3,.95,.75,.70,.70,.75,.95,1.3]); g=[(sweep(np.stack([x,x*0,(zt+zb)/2],1),(zt-zb)/2+.05,np.interp(x,[-5.5,-5.2,5.2,5.5],[1.9,2.42,2.42,1.9]),30,side=(0,0,1),ex=5.),body,None,1.3)]
    x=np.array([-3.9,-3.0,-1.9,.9,2.6,3.2]); zt=np.array([3.2,4.6,5.15,5.15,3.9,3.1]); g.append((sweep(np.stack([x,x*0,(zt+2.7)/2],1),(zt-2.7)/2+.03,np.interp(x,[-3.9,-1.9,.9,3.2],[2.05,1.9,1.9,2.1]),30,side=(0,0,1),ex=4.5),body,None,1.2))
    for s in(-1,1):
        for a,b in((-2.75,-.75),(-.45,1.75)): P=np.array([[a+.25,s*2.02,3.25],[b,s*2.02,3.25],[b-.55 if b>1 else b,s*1.97,4.75],[a+.45 if a<-1 else a+.05,s*1.97,4.75]]); g.append((sheet(np.array([[P[0],P[1]],[P[3],P[2]]])if 0 else np.stack([np.linspace(P[0],P[1],5),np.linspace(P[3],P[2],5)]),.06),'glassb',None,.6))
        g+=[(blob((5.42,s*1.55,2.35),(.16,.42,.30),None,10,16),'lampf',None,.6),(blob((-5.42,s*1.6,2.45),(.14,.36,.26),None,10,16),'lampr',None,.6),box((.5,.16,.12),(-.7,s*2.46,2.95),'rim',b=.04,ol=.4),box((.35,.5,.35),(1.9,s*2.45,3.35),body,b=.12,ol=.7)]
    g+=[(sheet(np.stack([np.stack([np.full(5,2.62),np.linspace(-1.6,1.6,5),np.full(5,3.35)],1),np.stack([np.full(5,1.35),np.linspace(-1.45,1.45,5),np.full(5,4.85)],1)]),.06),'glassb',None,.6),(sheet(np.stack([np.stack([np.full(5,-3.72),np.linspace(-1.6,1.6,5),np.full(5,3.5)],1),np.stack([np.full(5,-2.9),np.linspace(-1.45,1.45,5),np.full(5,4.75)],1)]),.06),'glassb',None,.6),box((.4,4.9,.55),(5.35,0,1.15),'iron',b=.14,ol=.8),box((.4,4.9,.55),(-5.35,0,1.15),'iron',b=.14,ol=.8),box((.12,1.9,.45),(5.56,0,1.75),'black',b=.04,ol=.4),box((.06,1.3,.36),(5.60,0,1.15),'white',b=.02,ol=.3),box((.06,1.3,.36),(-5.60,0,1.15),'white',b=.02,ol=.3)]
    return g
def auto_():
    """the green and yellow three-wheeler, open at the sides, with its driver"""
    g=[(sweep(np.array([[-3.4,0,1.7],[-3.2,0,1.75],[1.2,0,1.7],[2.6,0,1.9],[3.1,0,2.1]]),[1.0,1.15,1.05,1.1,.9],[1.9,2.15,2.15,1.5,1.0],28,side=(0,0,1),ex=4.5),'autog',None,1.2),(sweep(np.array([[-3.3,0,6.0],[-3.0,0,6.15],[1.4,0,6.15],[1.9,0,5.95]]),[.30,.42,.42,.3],[1.9,2.15,2.05,1.8],26,side=(0,0,1),ex=4.),'autoy',None,1.1),box((.35,4.1,3.6),(-3.2,0,4.2),'autoy',b=.14)]
    for s in(-1,1): g+=[rod([(1.9,s*1.75,5.9),(2.75,s*1.25,2.9)],.10,'autog'),rod([(-.6,s*2.05,5.9),(-.6,s*2.1,2.6)],.09,'autog'),box((1.7,.16,1.5),(-2.3,s*2.05,3.3),'autoy',b=.06)]
    g+=[(sheet(np.stack([np.stack([np.full(5,2.65),np.linspace(-1.15,1.15,5),np.full(5,3.3)],1),np.stack([np.full(5,1.95),np.linspace(-1.6,1.6,5),np.full(5,5.7)],1)]),.05),'glassb',None,.5),box((1.6,3.7,.5),(-2.0,0,2.9),'seatk',b=.15),box((.4,3.7,1.9),(-2.8,0,3.9),'seatk',b=.15),box((.9,1.6,.5),(.4,0,2.9),'seatk',b=.15),(blob((3.25,0,2.55),(.18,.42,.42),None,12,18),'lampf',None,.7),rod([(2.0,-.8,3.7),(2.0,.8,3.7)],.08,'black'),rod([(2.0,0,3.7),(2.7,0,2.2)],.08,'black')]
    return g+driver(.45,0,3.9,'hairk','cream',.92)+[rod([(.6,q*.85,4.1),(1.3,q*.9,3.6),(2.0,q*.7,3.75)],.15,'cream') for q in(-1,1)]
def bike(rider=True,c='red',helmet='orange'):
    g=[(sweep(np.array([[1.5,0,3.0],[.9,0,3.35],[.1,0,3.3],[-.3,0,2.95]]),[.3,.55,.5,.2],[.35,.5,.42,.25],20,side=(0,0,1)),c,None,1),(sweep(np.array([[-.2,0,3.0],[-.8,0,3.05],[-1.9,0,3.2],[-2.4,0,3.35]]),[.18,.24,.24,.12],[.4,.48,.45,.25],16,side=(0,0,1)),'seatk',None,.9),box((1.5,.9,1.2),(.1,0,1.75),'iron',b=.2),rod([(1.3,0,3.3),(2.25,0,.95)],.11,'rim'),rod([(-.4,0,1.6),(-2.1,0,.95)],.10,'iron'),rod([(1.15,-1.05,3.95),(1.3,-.5,3.75),(1.3,.5,3.75),(1.15,1.05,3.95)],.07,'black'),(blob((1.75,0,3.35),(.24,.34,.34),None,12,18),'lampf',None,.7),(sweep(np.array([[1.75,0,1.95],[2.3,0,2.05],[2.8,0,1.75]]),.05,.32,12,side=(0,0,1)),c,None,.7),(sweep(np.array([[-1.5,0,2.1],[-2.2,0,2.15],[-2.9,0,1.7]]),.05,.32,12,side=(0,0,1)),c,None,.7),rod([(-.2,.5,1.1),(-2.6,.55,1.3)],.13,'rim')]
    if rider: g+=[(sweep(np.array([[-.7,0,3.2],[-.55,0,4.1],[-.25,0,5.0],[-.1,0,5.5]]),[.62,.70,.66,.4],[.72,.82,.82,.45],20),'teal2',None,1),(blob((0,0,6.55),1.02,None,20,32),'skinw',None,1),(blob((-.08,0,6.80),(1.12,1.12,.95),rot(0,-.12,0),16,28),helmet,None,1)]+[(blob((.98,q*.36,6.5),(.05,.11,.17),None,8,12),'black',None,.05) for q in(-1,1)]+[rod([(-.2,q*.8,5.1),(.35,q*1.15,4.4),(1.15,q*.98,4.0)],.20,'teal2') for q in(-1,1)]+[(blob((1.2,q*1.0,4.0),(.20,.24,.20),None,10,14),'skinw',None,.6) for q in(-1,1)]+[rod([(-.55,q*.35,3.35),(.65,q*.72,2.9),(.25,q*.75,1.2)],.25,'pol') for q in(-1,1)]+[box((.8,.38,.28),(.42,q*.75,.98),'black',b=.1,ol=.7) for q in(-1,1)]
    return g
def cycle_():
    g=[rod([(-1.7,0,1.15),(-.9,0,2.75)],.07,'teal'),rod([(-1.7,0,1.15),(.05,0,1.0)],.06,'teal'),rod([(.05,0,1.0),(-.75,0,2.9)],.08,'teal'),rod([(.05,0,1.0),(1.35,0,2.75)],.08,'teal'),rod([(-.7,0,2.7),(1.3,0,2.85)],.08,'teal'),rod([(1.25,0,3.4),(1.45,0,2.5),(1.85,0,1.15)],.08,'teal'),rod([(.95,-.75,3.7),(1.25,-.35,3.5),(1.25,.35,3.5),(.95,.75,3.7)],.06,'black'),(blob((-.8,0,3.0),(.48,.30,.14),None,10,16),'seatk',None,.8),box((.7,.95,.55),(1.95,0,3.1),'wood',b=.08,ol=.7),rod([(-1.9,0,2.35),(-1.0,0,2.35)],.06,'black')]
    return g
def cart(): 
    g=[box((6.2,3.2,.25),(0,0,3.0),'wood',b=.06),box((6.2,.14,.5),(0,-1.6,3.3),'wood2',b=.04),box((6.2,.14,.5),(0,1.6,3.3),'wood2',b=.04),rod([(-3.0,-1.1,3.0),(-4.3,-1.1,3.5)],.09,'wood2'),rod([(-3.0,1.1,3.0),(-4.3,1.1,3.5)],.09,'wood2'),rod([(-4.3,-1.2,3.5),(-4.3,1.2,3.5)],.09,'wood2')]+[rod([(x,y,3.1),(x,y,7.4)],.07,'wood2') for x in(-2.9,2.9) for y in(-1.5,1.5)]
    n=10
    for i in range(n): x0,x1=-3.6+i*7.2/n,-3.6+(i+1)*7.2/n; g.append((sheet(np.stack([np.array([[x0,-2.2,7.1],[x0,0,8.3],[x0,2.2,7.1]]),np.array([[x1,-2.2,7.1],[x1,0,8.3],[x1,2.2,7.1]])]),.05),('red','cream')[i%2],None,.5))
    r=np.random.default_rng(3)
    for k,(x,c) in enumerate(((-2.3,'orange'),(-.8,'red'),(.8,'leaf2'),(2.3,'autoy'))): g+=[(blob((x+.36*(q%4)-.54,-1.0+.5*(q//4)%2.4,3.45+.22*((q//8)%2)+.1*r.random()),(.24,.24,.23),None,8,12),c,None,.35) for q in range(16)]
    return g
def busn(): return things.bus()
def train(): 
    """one blue coach, 34 long; put several behind each other"""
    g=[(bx3((0,0,6.2),(34,7.6,8.2),.5),'coachb',None,1.4),(bx3((0,0,10.6),(33.6,7.0,1.2),.5),'grey',None,1.2),(bx3((0,0,1.7),(32,6.4,1.0),.2),'iron',None,.8)]
    for s in(-1,1): p=page(33,5.4,'coachside','coachb',0,(0,-3.86,6.7),th=.01); g.append((p[0]@(I3 if s<0 else rot(0,0,math.pi)).T,*p[1:]))
    for x in(-12.6,-9.8,9.8,12.6): g+=[(sweep(np.array([[x,q*2.2-.2,1.1],[x,q*2.2+.2,1.1]]),1.05,m=26,side=(1,0,0),cap=(.15,.15)),'iron',None,.7) for q in(-1,1)]
    return g
def _coachside():
    from PIL import Image as PI,ImageDraw; import random
    im=PI.new('RGB',(3300,540),(47,96,160)); d=ImageDraw.Draw(im); d.rectangle((0,372,3300,404),fill=(246,238,220)); d.rectangle((0,30,3300,46),fill=(246,238,220)); r=random.Random(5); ink=(34,22,66)
    for i in range(12):
        x=190+i*245
        if i in(0,11): d.rounded_rectangle((x-30,70,x+130,520),16,fill=(38,76,130),outline=ink,width=7); d.rounded_rectangle((x,100,x+100,250),12,fill=(168,214,232),outline=ink,width=6); continue
        d.rounded_rectangle((x,96,x+190,300),16,fill=(250,222,160),outline=ink,width=8); [d.line((x+8,96+k*40,x+182,96+k*40),fill=(90,96,120),width=6) for k in(1,2,3,4)]
        if r.random()<.75: hx=x+95+r.randrange(-24,24); hc=r.choice([(36,34,46),(74,46,34),(150,150,156)]); d.ellipse((hx-54,176,hx+54,284),fill=(252,248,250),outline=ink,width=6); d.chord((hx-58,166,hx+58,280),180,360,fill=hc,outline=ink,width=5); [d.ellipse((hx+q-5,226,hx+q+5,244),fill=ink) for q in(-18,18)]; d.arc((hx-16,236,hx+16,264),20,160,fill=ink,width=5); [d.line((x+8,96+k*40,x+182,96+k*40),fill=(90,96,120),width=6) for k in(1,2,3,4)]
        d.rounded_rectangle((x,96,x+190,300),16,outline=ink,width=8)
    return im
TEX.update(coachside=lambda:_pil(_coachside())); COL.update(coachside='#2F60A0',coachb='#2F60A0')
def dog(ph=0,walk=1,sit=0):
    """ph: phase of the step"""
    S,C=math.sin,math.cos; w=ph*2*math.pi; b=.06*abs(S(w))*walk; tl=.5*S(ph*22); z=1.75+b; g=[]
    if not sit: g+=[(sweep(np.array([[-1.35,0,z],[-.6,0,z+.05],[.4,0,z+.08],[1.0,0,z+.18]]),[.42,.52,.58,.44],[.40,.46,.50,.42],20),'dogc',None,1),(blob((.35,0,z-.25),(.55,.38,.32),None,12,18),'dogl',None,.3)]
    else: g+=[(sweep(np.array([[-1.0,0,.75],[-.7,0,1.3],[.1,0,2.0],[.6,0,2.4]]),[.62,.66,.55,.42],[.58,.60,.50,.40],20),'dogc',None,1),(blob((.35,0,1.75),(.36,.36,.55),rot(0,.5,0),12,18),'dogl',None,.3)]
    hx,hz=(1.55,z+1.05) if not sit else (.95,3.15); hz+=.05*S(w+.6)
    g+=[(blob((hx,0,hz),(.66,.62,.60),None,18,26),'dogc',None,1),(blob((hx+.55,0,hz-.16),(.42,.36,.30),None,14,20),'dogl',None,.7),(blob((hx+.95,0,hz-.02),(.13,.17,.12),None,10,14),'black',None,.4),(sweep(np.array([[hx+.42,-.2,hz-.38],[hx+.72,0,hz-.42],[hx+.42,.2,hz-.38]]),.03,m=6),'black',None,.05)]
    for q in(-1,1): g+=[(blob((hx+.50,q*.30,hz+.20),(.06,.10,.14),None,8,12),'black',None,.05),(sweep(np.array([[hx-.1,q*.45,hz+.42],[hx-.15,q*.72,hz+.18+.04*S(w)],[hx-.05,q*.70,hz-.35]]),[.13,.22,.10],[.10,.12,.06],12),'cowb',None,.8)]
    if walk: g.append((sweep(np.array([[hx+.72,.05,hz-.40],[hx+.80,.06,hz-.58],[hx+.76,.06,hz-.74]]),[.10,.12,.08],[.04,.04,.03],10),'nosep',None,.4))
    for i,(x,q) in enumerate(((.85,-1),(.85,1),(-1.05,-1),(-1.05,1))):
        a=.55*S(w+(0 if i in(0,3) else math.pi))*walk; l=max(0,C(w+(0 if i in(0,3) else math.pi)))*.22*walk; g.append((sweep(np.array([[x,q*.30,z-.2],[x+.10+a*.5,q*.32,(z-.2)*.52+l*.5],[x+a,q*.32,.18+l],[x+a+.18,q*.32,.12+l]]),[.24,.17,.13,.14],m=12),'dogc' if i<4 else 'dogl',None,.8) if not (sit and i>1) else (blob((-.55,q*.55,.35),(.62,.24,.32),None,12,16),'dogc',None,.8))
    tx=-1.35 if not sit else -1.3; tz=z+.15 if not sit else .7; g.append((sweep(spl([(tx,0,tz),(tx-.45,tl*.3,tz+.55),(tx-.42,tl*.75,tz+1.15)],10),np.linspace(.17,.08,10),m=12),'dogc',None,.8)); return g
def cow():
    g=[(sweep(np.array([[-2.8,0,4.2],[-2.3,0,4.3],[0,0,4.15],[1.8,0,4.4],[2.4,0,4.5]]),[.8,1.25,1.35,1.2,.7],[.75,1.15,1.25,1.05,.6],26),'cowc',None,1.2),(blob((-1.0,-1.05,4.7),(.9,.25,.6),None,12,18),'cowb',None,.1),(blob((1.0,1.0,4.4),(.7,.25,.7),None,12,18),'cowb',None,.1),(blob((3.4,0,5.5),(1.05,.72,.78),rot(0,.45,0),18,26),'cowc',None,1.1),(blob((4.15,0,5.05),(.5,.55,.42),None,14,20),'nosep',None,.7),(sweep(np.array([[2.2,0,4.6],[3.0,0,5.3]]),.72,m=20),'cowc',None,1)]
    for q in(-1,1): g+=[(blob((3.65,q*.58,5.75),(.10,.10,.18),None,8,12),'black',None,.05),(sweep(np.array([[3.0,q*.6,6.0],[2.9,q*1.1,6.0],[2.85,q*1.35,5.8]]),[.16,.24,.08],[.08,.10,.05],10),'cowb',None,.7),(sweep(spl([(3.0,q*.35,6.15),(3.0,q*.75,6.6),(3.15,q*.70,7.05)],8),np.linspace(.13,.03,8),m=10),'cream',None,.6)]
    for x,y in((-2.1,-.7),(-2.1,.7),(1.7,-.7),(1.7,.7)): g+=[(sweep(np.array([[x,y,3.6],[x+.1,y,1.9],[x,y,.4]]),[.42,.27,.24],m=14),'cowc',None,.9),(sweep(np.array([[x,y,.42],[x,y,.05]]),.27,m=14),'black',None,.6)]
    return g+[(sweep(spl([(-2.8,0,5.0),(-3.3,.1,4.0),(-3.2,.1,2.6)],10),np.linspace(.12,.07,10),m=8),'cowc',None,.6),(blob((-3.2,.1,2.3),(.2,.2,.4),None,10,12),'cowb',None,.6)]
def bird(f=0.,c='white'):
    a=.75*math.sin(f*2*math.pi); g=[(sweep(np.array([[-.5,0,.02],[-.1,0,0],[.3,0,.05],[.5,0,.10]]),[.05,.15,.14,.08],m=12),c,None,.4)]
    for q in(-1,1): S=np.stack([np.array([[-.18,0,.05],[.05,0,.05],[.22,0,.05]]),np.array([[-.25,q*.45,.05+.42*a],[-.02,q*.45,.05+.42*a],[.14,q*.45,.05+.42*a]]),np.array([[-.30,q*.95,.05+.62*a],[-.22,q*.95,.05+.62*a],[-.14,q*.95,.05+.62*a]])]); g.append((sheet(S,.03),c,None,.35))
    return g
def kitething(): return [(sheet(np.stack([np.array([[-.9,0,0],[0,0,-1.1]]),np.array([[0,0,1.0],[.9,0,0]])]),.03),'red',None,.7),(sheet(np.stack([np.array([[-.45,-.03,.0],[0,-.03,-.55]]),np.array([[0,-.03,.5],[.45,-.03,0]])]),.03),'autoy',None,.1),rod([(0,.03,-1.1),(0,.03,1.0)],.03,'wood',.3,6),rod([(-.9,.03,0),(0,.10,.25),(.9,.03,0)],.025,'wood',.3,6)]+[(blob((.12*math.sin(i*1.3),0,-1.3-.34*i),(.14,.05,.12),None,8,10),('teal','orange','red')[i%3],None,.4) for i in range(6)]
WH=dict(car=((3.3,-2.18,1.02,.55),(3.3,2.18,1.02,.55),(-3.3,-2.18,1.02,.55),(-3.3,2.18,1.02,.55)),auto=((2.9,0,.80,.42),(-2.3,-1.9,.80,.42),(-2.3,1.9,.80,.42)),bike=((2.3,0,1.0,.34),(-2.2,0,1.0,.36)),cycle=((1.85,0,1.12,.14),(-1.7,0,1.12,.14)),cart=((-1.6,-1.75,1.25,.2),(1.6,-1.75,1.25,.2),(-1.6,1.75,1.25,.2),(1.6,1.75,1.25,.2)))
BUILD.update(auto=auto_,bike1=bike,bike2=lambda:bike(True,'teal','white'),cycle=cycle_,cart=cart,train=train if 0 else BUILD['train'],railcoach=train,cow=cow,kite=kitething,birdu=lambda:bird(.25),birdd=lambda:bird(-.25),birdm=lambda:bird(0),dogsit=lambda:dog(0,0,1))
for i,c in enumerate(('red','teal','autoy','cream','lav2')): BUILD['car%d'%(i+1)]=(lambda c:(lambda:car(c)+driver(.1,-.75,3.0,'hairk','blue',.72)))(c)
for i in range(12): BUILD['dogw%d'%i]=(lambda i:(lambda:dog(i/12)))(i)
def _wh(k): return lambda:[(q[0]-np.array([0,0,WH_R[k][0]]),*q[1:]) for q in wheel_(0,0,WH_R[k][0],WH_R[k][1])]
WH_R={k:(v[0][2],v[0][3]) for k,v in WH.items()}
for k in WH: BUILD['wheel_'+k]=_wh(k)
def kind(n): return 'car' if n[:3]=='car' and n!='cart' else 'bike' if n[:4]=='bike' else n
def put(T,n,x,y,r,dist,z=0.,t=0.,s=1.,bump=1):
    """a vehicle at a place, its wheels turned by the way it has gone"""
    k=kind(n); b=.035*math.sin(t*17+x)*bump; M=Matrix.Translation((x,y,z+b))@Matrix.Rotation(r,4,'Z'); T.P.t.put(n,M@Matrix.Rotation(.006*math.sin(t*9),4,'Y'),s)
    for (wx,wy,wr,ww) in WH.get(k,()): T.P.t.put('wheel_'+k,Matrix.Translation((x,y,z))@Matrix.Rotation(r,4,'Z')@Matrix.Translation((wx*s,wy*s,wr*s))@Matrix.Rotation(dist/(wr*s),4,'Y'),s)
def ez2(q,a,b): return q if not(a or b) else (q*q*(3-2*q) if a and b else 1-(1-q)**2 if b else q*q)
def drive(n,A,B,q0=0.,q1=1.,z=0.,s=1.,start=0,stop=0,rot=None):
    def f(T,sh,u,q,t):
        g=ez2(max(0,min(1,(q-q0)/(q1-q0))),start,stop); x=A[0]+(B[0]-A[0])*g; y=A[1]+(B[1]-A[1])*g; put(T,n,x,y,math.atan2(B[1]-A[1],B[0]-A[0]) if rot is None else rot,math.dist(A,B)*g,z,t if 0<g<1 else 0,s)
    f.path=lambda q:(A[0]+(B[0]-A[0])*ez2(max(0,min(1,(q-q0)/(q1-q0))),start,stop),A[1]+(B[1]-A[1])*ez2(max(0,min(1,(q-q0)/(q1-q0))),start,stop)); f.size={'car':(11.4,5.2),'auto':(7,4.6),'bike':(6,2),'cycle':(5,1.6),'cart':(7,4)}.get(kind(n),(23,7.6) if n=='bus' else (34,8)); return f
def traffic(y1=-4.2,y2=4.2,seed=1,v=13.,x0=-75,x1=75,names=('car1','auto','bike1','car2','bus','car3','bike2','auto','car4','car5'),n=5,z=0.):
    """both lanes busy; the pace is the same in every shot"""
    import random; r=random.Random(seed); L=[]
    for lane,(y,d) in enumerate(((y1,1),(y2,-1))):
        x=x0+r.uniform(0,10)
        while x<x1: k=r.choice(names); L.append((k,x,y+r.uniform(-.5,.5),d,v*(1 if k!='bike1' else 1.0))); x+=(26 if k=='bus' else 15)+r.uniform(3,18)
    W_=x1-x0; ok={}
    def f(T,sh,u,q,t):
        if sh['i'] not in ok:      # nothing drives between the camera and the people we look at
            bad=set(); D=sh['t1']-sh['t0']
            for j in range(9):
                g=j/8; loc,tg,_,_=T.ep.cam(sh,g); a=np.array(loc[:2]); b=np.array(tg[:2]); ab=b-a
                for n_,(k,x,y,d,vv) in enumerate(L):
                    X=(x-x0+d*vv*(sh['t0']+g*D))%W_+x0; r=12.5 if k=='bus' else 7.; e=np.clip((X-a[0])/(ab[0]+1e-6),0,1) if abs(ab[0])>abs(ab[1]) else np.clip((y-a[1])/(ab[1]+1e-6),0,1); p=a+ab*e
                    if (abs(p[1]-y)<3.4 and abs(p[0]-X)<r and e<.96) or (abs(a[1]-y)<5.2 and abs(a[0]-X)<r+4): bad.add(n_)
            ok[sh['i']]=[v for n_,v in enumerate(L) if n_ not in bad]
        for k,x,y,d,vv in ok[sh['i']]: X=(x-x0+d*vv*t)%W_+x0; put(T,k,X,y,0 if d>0 else math.pi,vv*t,z,t)
    return f
def dogrun(A,B,sp=1.,q0=0,q1=1,z=0.):
    def f(T,sh,u,q,t):
        g=max(0,min(1,(q-q0)/(q1-q0))); x=A[0]+(B[0]-A[0])*g; y=A[1]+(B[1]-A[1])*g; d=math.dist(A,B)*g; T.P.t.put('dogw%d'%(int(d/2.1*12)%12) if 0<g<1 else 'dogw0',Matrix.Translation((x,y,z+.12*abs(math.sin(d*1.5))))@Matrix.Rotation(math.atan2(B[1]-A[1],B[0]-A[0]),4,'Z'),1.05)
    return f
def still(n,at,r=0.,z=0.,s=1.): return lambda T,sh,u,q,t:T.P.t.put(n,Matrix.Translation((*at,z))@Matrix.Rotation(r,4,'Z'),s)
def birds(c,n=7,rad=14,h=20,v=.35,seed=1,s=1.6):
    def f(T,sh,u,q,t):
        for i in range(n): a=t*v+i*.32+seed; k=(t*3.2+i*.37)%1; T.P.t.put('birdu' if k<.33 else 'birdm' if k<.5 or k>.83 else 'birdd',Matrix.Translation((c[0]+rad*math.cos(a)*(1+.12*(i%3)),c[1]+rad*math.sin(a),h+1.2*math.sin(t*.7+i)+(i%4)*.9))@Matrix.Rotation(a+math.pi/2,4,'Z')@Matrix.Rotation(-.3,4,'X'),s)
    return f
def rain(area=(-22,22,-26,16),n=230,h=17,seed=1):
    """streaks that fall, rings on the ground"""
    import random; r=random.Random(seed); D=[(r.uniform(*area[:2]),r.uniform(*area[2:]),r.random()) for _ in range(n)]
    def f(T,sh,u,q,t):
        for x,y,p in D:
            k=(t*2.3+p)%1; z=h*(1-k/.86)
            if toon.CAM[0] is not None and (toon.CAM[0][0]-x)**2+(toon.CAM[0][1]-y)**2<36: continue      # no giant drop on the lens
            if k<.86: T.P.t.put('drop_',Matrix.Translation((x+.10*z,y,z))@Matrix.Rotation(.10,4,'Y'),1.)
            else: g=(k-.86)/.14; T.P.t.put('ring_',Matrix.Translation((x,y,.34 if abs(y)>8.6 else .03)),.3+1.1*g)
    return f
COL.update(raind='#D4E6F6'); BUILD.update(drop_=lambda:[(sweep(np.array([[0,0,0],[0,0,1.5]]),[.028,.012],m=5),'raind',None,.02)],ring_=lambda:[(sweep(np.stack([np.sin(np.linspace(0,TAU,17))*.42,np.cos(np.linspace(0,TAU,17))*.42,np.zeros(17)+.03],1),.022,m=4,cap=(0,0)),'raind',None,.02)])
COL.update(mote='#FFF3D0'); BUILD.update(mote_=lambda:[(blob((0,0,0),(.030,.030,.030),None,5,8),'mote',None,.0)],leafl=lambda:[(blob((0,0,0),(.20,.10,.02),None,6,10),'leaf2',None,.25)])
def dust(c,n=16,r=5.,eye=None):
    """motes in the light of a room; eye = the camera: none of them between it and the people (a speck on a face looks like dirt)"""
    import random; R_=random.Random(int(c[0]*7+c[1]*3)); D=[(R_.uniform(-r,r),R_.uniform(-r*.7,r*.4),R_.uniform(-2.4,3.4),R_.random()*6.28,R_.uniform(.5,1.2)) for _ in range(n)]; ax=None
    if eye is not None: dx,dy=c[0]-eye[0],c[1]-eye[1]; l_=math.hypot(dx,dy) or 1; ax=(dx/l_,dy/l_)
    def f(T,sh,u,q,t):
        for x,y,z,p,s in D: k=math.sin(t*.9+p*3); k>-.4 and (ax is None or x*ax[0]+y*ax[1]>1.9) and T.P.t.put('mote_',Matrix.Translation((c[0]+x+.5*math.sin(t*.23+p),c[1]+y+.4*math.cos(t*.19+p),c[2]+z+.35*math.sin(t*.31+p*2))),s*(.55+.45*k))
    return f
def leaves(c,n=7,r=12.,h=11.):
    """a few leaves come down"""
    import random; R_=random.Random(int(c[0]*5+c[1])); D=[(R_.uniform(-r,r),R_.uniform(-r*.8,r*.8),R_.random(),R_.random()*6.28) for _ in range(n)]
    def f(T,sh,u,q,t):
        for x,y,p,a in D: k=(t*.11+p)%1; T.P.t.put('leafl',Matrix.Translation((c[0]+x+1.3*math.sin(t*1.7+a),c[1]+y+.8*math.cos(t*1.3+a),h*(1-k)+.1))@Euler((t*2+a,.8*math.sin(t*2.3+a),t*1.1+a)).to_matrix().to_4x4(),1.3)
    return f
'''kept for the engine: a driver sits in the school bus'''
_bus0=BUILD['bus']; BUILD['bus']=lambda:_bus0()+driver(9.75,-1.5,5.3,'hairk','blue',.82)+driver(9.6,1.5,5.0,'hairk','cream',.62)[:0]
