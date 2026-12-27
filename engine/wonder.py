"""Things and creatures of the film where words come true: tiger (walks, roars), cats and dogs that fall, kitten, parrot, cake with fourteen candles, ice, plane with a pilot, camera on three legs, balloons, a bed that can be dragged, roots, mother's sweater, dummy.
Live helpers: onhead(thing, person), candles, falling, billrain, meltice, backclock."""
import math,numpy as np
from things import *
import things,moving,fx
from things import bx3
from mathutils import Matrix,Euler,Vector
S,C=math.sin,math.cos
COL.update(tig='#F08C28',tigl='#FFF0D6',tigs='#2B1B1C',teye='#F7D84A',mouthr='#8E2436',cgrey='#A6A8B4',cor='#F0A04A',cbk='#4A4654',cwh='#FBF8F4',pinkn='#F08FA0',dgw='#F4EADB',dgb='#7A4E34',icing='#FF9FBE',cream2='#FFF4DE',cakeb='#C98A4E',cand='#FFFFFF',cand2='#4FA0E0',icec='#BFE8F8',icew='#EAF8FF',planew='#F6F8FC',planeb='#2F6FC8',planeg='#9CC8E4',balr='#F2506A',baly='#F8C63C',balb='#4FA0E8',balg='#5DBE78',camb='#2A2A36',rootb='#7A5636',rootg='#5E9A3C',swe='#F05454',swe2='#D93F44',dum='#4FA0E8',dum2='#FFF4D0',eyew='#FFFFFF',ladw='#C08A4E',sashg='#F0C040',par1='#E8402F',par2='#2F8FE0',par3='#F7C63C',trash='#C8CCD6')
def bandr(P,r0,r1,a0,a1,k,w=.05,n=12,g=.015):
    """a stripe that lies on a round body: P centre line point (x,z), radii"""
    a=np.linspace(a0,a1,n); x,z=P; Q=np.stack([x+.10*np.sin(a*3),(r0+g)*np.sin(a),z+(r1+g)*np.cos(a)],1); w_=w*np.sin(np.linspace(.12,math.pi-.12,n))+.012; return (sweep(Q,w_,np.full(n,.03),8,side=(1,0,0)),k,None,.12)
def tiger(ph=0.,walk=1,roar=0.,low=0.):
    """about 7 long, looks to +x"""
    w=ph*TAU; b=.10*abs(S(w))*walk; z=3.3+b-low; g=[(sweep(np.array([[-2.9,0,z],[-2.2,0,z+.18],[-.6,0,z+.02],[1.2,0,z+.20],[2.2,0,z+.42]]),[.75,1.0,1.05,1.12,.85],[.78,1.0,1.02,1.12,.86],28),'tig',None,1.3),(blob((-.2,0,z-.55),(2.1,.72,.56),None,14,24),'tigl',None,.2)]
    for i,x in enumerate((-2.3,-1.65,-1.0,-.3,.4,1.1,1.7)): r0=1.02 if x<1 else 1.05; [g.append(bandr((x,z+.10+.05*x*.5),r0,1.0+.04*(x>0),s*.10,s*(1.5+.25*(i%2)),'tigs',.13)) for s in(-1,1)]
    hx_,hz=3.05,z+1.35+.06*S(w+.5)-.3*low; H=lambda x,y,q:(hx_+x,y,hz+q)
    g+=[(blob(H(0,0,0),(1.18,1.22,1.10),None,22,34),'tig',None,1.2),(blob(H(.78,0,-.36),(.62,.80,.50),None,16,26),'tigl',None,.8),(blob(H(1.36,0,-.10),(.20,.28,.17),None,10,16),'pinkn',None,.6)]
    mo=.16+.62*roar; g.append((blob(H(.98,0,-.72-.25*roar),(.44,.52,mo),None,14,22),'mouthr',None,.8)); g.append((blob(H(.80,0,-.95-.62*roar),(.52,.58,.24),None,12,20),'tigl',None,.8))
    for s in(-1,1):
        g+=[(blob(H(.86,s*.46,.22),(.26,.30,.30),None,12,20),'teye',None,.6),(blob(H(1.07,s*.46,.21),(.08,.09,.17),None,8,12),'black',None,.05),(sweep(np.array([H(.96,s*.16,.42),H(1.02,s*.46,.56),H(.84,s*.82,.72)]),[.05,.11,.05],m=8),'tigs',None,.2)]
        g+=[(blob(H(-.10,s*.90,.92),(.24,.42,.42),None,12,18),'tig',None,.9),(blob(H(.03,s*.90,.90),(.18,.26,.26),None,10,14),'tigl',None,.2)]
        for j,(a,q) in enumerate(((.62,.55),(.9,.15),(1.02,-.25))): g.append((sweep(np.array([H(.66-.2*j,s*(.86+.06*j),q+.02),H(.40-.2*j,s*(1.06+.04*j),q+.05),H(.05-.2*j,s*1.16,q+.12)]),[.03,.09,.02],m=8),'tigs',None,.1))
        g+=[(sweep(np.array([H(1.30,s*.30,-.44),H(1.44,s*.30,-.92-.06*roar)]),[.11,.015],m=8),'white',None,.3),(sweep(np.array([H(1.24,s*.27,-.98-.55*roar),H(1.38,s*.27,-.66-.50*roar)]),[.10,.014],m=8),'white',None,.3)] if roar>.2 else []
        for j in range(3): g.append((sweep(np.array([H(1.05,s*.50,-.34-.09*j),H(1.0,s*1.05,-.28-.17*j),H(.85,s*1.5,-.30-.26*j)]),[.02,.016,.008],m=5),'white',None,.05))
    for q in(-.24,0,.24): g.append((sweep(np.array([H(.70,q,.86),H(.42,q*1.3,1.05),H(.05,q*1.5,1.10)]),[.03,.09,.03],m=8),'tigs',None,.1))
    for i,(x,s) in enumerate(((1.75,-1),(1.75,1),(-2.2,-1),(-2.2,1))):
        f=w+(0 if i in(0,3) else math.pi); a=.95*S(f)*walk; l=max(0,C(f))*.45*walk; fr=x>0; zz=z-.2; g+=[(sweep(np.array([[x,s*.58,zz],[x+.18+a*.45,s*.64,zz*.52+l*.6],[x+a,s*.64,.38+l]]),[.52,.40,.33],m=16),'tig',None,1.),(blob((x+a+.18,s*.64,.24+l),(.46,.36,.26),None,12,18),'tigl',None,.8)]
        [g.append(bandr((x+.10*(1-k)+a*k,zz*(1-k)+.4*k),.42,.05,-1.2,1.2,'tigs',.06)) for k in()]
    g.append((sweep(spl([(-2.9,0,z+.2),(-4.0,.3*S(w),z+.1),(-4.9,.6*S(w),z+.9),(-5.0,.7*S(w),z+1.8)],14),np.linspace(.26,.17,14),m=12),'tig',None,.9)); g.append((blob((-5.0,.7*S(w),z+1.9),(.24,.24,.34),None,10,14),'tigs',None,.6)); return g
def cat(k='cgrey',k2='cwh',pose='sit',eye='startled'):
    g=[]
    if pose=='sit': g+=[(sweep(np.array([[-.45,0,.42],[-.30,0,.75],[.02,0,1.15],[.18,0,1.45]]),[.52,.55,.42,.30],[.50,.50,.40,.30],18),k,None,.9),(blob((.22,0,.85),(.26,.28,.42),None,12,18),k2,None,.3)]; hx_,hz=.32,2.02; L=[((.42,s*.20,.80),(.50,s*.20,.12)) for s in(-1,1)]; T=[(-.75,0,.35),(-1.25,.35,.25),(-1.15,.75,.45)]
    else: g+=[(sweep(np.array([[-.95,0,0],[-.6,0,.05],[.3,0,.05],[.7,0,.1]]),[.34,.44,.42,.30],[.32,.40,.40,.30],18),k,None,.9),(blob((-.1,0,-.24),(.66,.30,.20),None,12,18),k2,None,.2)]; hx_,hz=1.10,.35; L=[((x,s*.30,-.05),(x+(.55 if x>0 else -.45),s*1.05,-.05+.15*s)) for x in(.45,-.6) for s in(-1,1)]; T=[(-.95,0,.1),(-1.4,.1,.7),(-1.2,.15,1.4)]
    g+=[(blob((hx_,0,hz),(.60,.64,.56),None,18,28),k,None,1.),(blob((hx_+.42,0,hz-.17),(.24,.32,.20),None,12,18),k2,None,.3),(blob((hx_+.66,0,hz-.08),(.06,.09,.06),None,8,12),'pinkn',None,.2)]
    for s in(-1,1):
        g+=[(sweep(np.array([[hx_-.05,s*.40,hz+.30],[hx_-.02,s*.46,hz+.62],[hx_-.02,s*.48,hz+.86]]),[.24,.15,.02],[.10,.08,.02],10),k,None,.7),(sweep(np.array([[hx_+.07,s*.40,hz+.34],[hx_+.07,s*.45,hz+.58],[hx_+.05,s*.47,hz+.74]]),[.14,.09,.015],[.05,.04,.01],8),'pinkn',None,.05)]
        g+=[(blob((hx_+.45,s*.25,hz+.10),(.13,.17,.20),None,12,18),'eyew',None,.5),(blob((hx_+.57,s*.25,hz+.10),(.05,.09,.13),None,8,12),'black',None,.05),(blob((hx_+.61,s*.25+.03,hz+.16),(.02,.03,.04),None,6,8),'white',None,.0)]
        for j in range(2): g.append((sweep(np.array([[hx_+.52,s*.22,hz-.14-.05*j],[hx_+.45,s*.62,hz-.10-.12*j],[hx_+.32,s*.95,hz-.12-.2*j]]),[.014,.012,.006],m=5),'white' if k!='cwh' else 'black',None,.03))
    for a,b in L: a,b=np.array(a,float),np.array(b,float); g+=[(sweep(np.array([a,(a+b)/2,b]),[.17,.14,.12],m=12),k,None,.7),(blob(b+[.05,0,0],(.17,.15,.11),None,8,12),k2,None,.5)]
    g.append((sweep(spl(T,10),np.linspace(.13,.10,10),m=10),k,None,.7)); return g
def pup(k='dogc',k2='dogl',ear='cowb'):
    """a dog with its legs in the air, as it falls"""
    G=moving.dog(.12,1,0); return [(x[0],{'dogc':k,'dogl':k2,'cowb':ear}.get(x[1],x[1]),*x[2:]) for x in G]
CN=[(.50*S(a),.50*C(a)) for a in np.arange(6)*TAU/6]+[(.86*S(a+.2),.86*C(a+.2)) for a in np.arange(8)*TAU/8]      # fourteen
CTOP=1.62
def cake():
    g=[lathe([(.02,0),(1.45,0),(1.50,.06),(1.42,.10),(.02,.10)],'cream2',m=40),lathe([(.02,.10),(1.12,.10),(1.14,.72),(.02,.74)],'cakeb',m=40),lathe([(.02,.60),(1.18,.60),(1.20,1.10),(1.10,1.18),(.02,1.18)],'icing',m=40)]
    for i in range(16): a=i*TAU/16; g.append((blob((1.17*S(a),1.17*C(a),.62-.10*(i%3)),(.13,.13,.24+.07*(i%3)),None,8,12),'icing',None,.4)); g.append((blob((1.12*S(a),1.12*C(a),1.20),(.13,.13,.10),None,8,12),'cream2',None,.5))
    for i in range(12): a=i*TAU/12+.13; g.append((blob((1.16*S(a),1.16*C(a),.36),(.06,.06,.06),None,6,8),('balr','baly','balb')[i%3],None,.2))
    for i,(x,y) in enumerate(CN): g.append(rod([(x,y,1.16),(x,y,1.56)],.052,'cand' if i%2 else 'cand2',.4,8)); g.append(rod([(x,y,1.56),(x,y,1.62)],.012,'black',.1,5))
    return g
def block():
    """a lump of ice that holds a boy"""
    g=[(bx3((0,0,4.7),(4.4,3.8,9.6),.7),'icec',None,1.1)]
    for x,y,z,s in((-2.0,-1.9,.5,.9),(1.9,-1.8,.4,1.1),(2.1,1.2,.5,.8),(-2.1,1.,.4,.9),(.2,-2.0,.3,.7)): g.append((blob((x,y,z),(s,s*.8,s*.8),None,10,14),'icew',None,.7))
    return g
def cicle(): return [(sweep(np.array([[0,0,0],[.02,0,-.6],[0,0,-1.3]]),[.17,.10,.01],m=9),'icew',None,.5)]
def plane():
    """an airliner, nose to +x, thirty long, its pilot at the window"""
    x=np.array([-17,-15.5,-12,-6,6,10,12.6,14.2,15.]); r=np.array([.35,.9,1.75,2.35,2.4,2.25,1.75,1.0,.15]); zc=np.array([1.1,.9,.45,.05,0,-.05,-.2,-.45,-.6]); g=[(sweep(np.stack([x,x*0,zc],1),r,r,34,side=(0,1,0)),'planew',None,1.8)]
    for s in(-1,1):
        g.append((sheet(np.stack([np.stack([np.linspace(3.4,-1.2,6),np.full(6,s*2.0),np.full(6,-.9)],1),np.stack([np.linspace(.4,-2.2,6),np.full(6,s*8.0),np.full(6,-.35)],1),np.stack([np.linspace(-3.0,-4.6,6),np.full(6,s*14.5),np.full(6,.5)],1)]),.28),'planew',None,1.2)); g.append((sheet(np.stack([np.stack([np.linspace(-13.2,-15.8,5),np.full(5,s*.6),np.full(5,1.3)],1),np.stack([np.linspace(-15.2,-16.6,5),np.full(5,s*5.2),np.full(5,1.7)],1)]),.18),'planew',None,1.))
        g+=[(sweep(np.array([[2.6,s*6.0,-1.9],[1.9,s*6.0,-1.9],[.2,s*6.0,-1.8],[-1.0,s*6.0,-1.7]]),[.95,1.1,1.0,.6],m=24,side=(0,1,0)),'planeb',None,1.),(blob((2.62,s*6.0,-1.9),(.10,.80,.80),None,10,18),'black',None,.3)]
        for i in range(13): X=-10.4+i*1.45; rr=float(np.interp(X,x,r)); zz=float(np.interp(X,x,zc)); a=1.18; g.append((blob((X,s*(rr*S(a)+.0),zz+rr*C(a)),(.33,.10,.44),None,8,14),'planeg',None,.6)); (i*7+3)%4 and g.append((blob((X,s*(rr*S(a)+.08),zz+rr*C(a)-.08),(.20,.07,.24),None,8,12),'white',None,.3))
        g.append((sheet(np.stack([np.stack([np.linspace(11.0,13.1,6),s*np.interp(np.linspace(11.0,13.1,6),x,r)*.80,np.interp(np.linspace(11.,13.1,6),x,zc)+np.interp(np.linspace(11.,13.1,6),x,r)*.62],1),np.stack([np.linspace(11.0,12.5,6),s*np.interp(np.linspace(11.0,12.5,6),x,r)*.46,np.interp(np.linspace(11.,12.5,6),x,zc)+np.interp(np.linspace(11.,12.5,6),x,r)*.91],1)]),.10),'planeg',None,.8))
        g.append((sweep(np.array([[X,s*(float(np.interp(X,x,r))*.985+.03),float(np.interp(X,x,zc))-.28] for X in np.linspace(-14.5,12.4,15)]),np.interp(np.linspace(0,1,15),[0,.1,.9,1],[.06,.17,.17,.05]),np.full(15,.05),8,side=(0,0,1)),'planeb',None,.2))
    g.append((sheet(np.stack([np.stack([np.linspace(-12.4,-15.6,6),np.zeros(6),np.full(6,2.0)],1),np.stack([np.linspace(-15.4,-17.4,6),np.zeros(6),np.full(6,6.4)],1)]),.24),'planeb',None,1.2))
    # the pilot, big enough to be seen, leans out of the side window (he is there on both sides: we only ever see one)
    for y in(-1,1):
        g+=[(blob((11.2,y*1.95,1.0),(.86,.80,.84),None,18,26),'skinw',None,1.),(sweep(np.array([[11.2,y*1.95,1.45],[11.2,y*1.95,1.75],[11.2,y*1.95,2.02]]),[.92,.98,.62],m=20),'planeb',None,.8),(blob((11.4,y*2.35,1.55),(.80,.55,.08),None,8,16),'black',None,.4)]+[(blob((11.2+q*.28+.12,y*2.70,1.05),(.09,.05,.15),None,8,12),'black',None,.05) for q in(-1,1)]+[(sweep(np.array([[10.95,y*2.68,.70],[11.3,y*2.76,.60],[11.62,y*2.66,.72]]),.035,m=6),'black',None,.05)]
    return g
def pilothand(): return [rod([(0,0,0),(.05,-.35,.9),(.1,-.5,1.7)],.20,'planew'),(blob((.1,-.52,2.0),(.34,.16,.36),None,12,18),'white',None,.8)]+[(blob((.1+(j-1.5)*.18,-.52,2.42),(.085,.085,.24),None,8,10),'white',None,.5) for j in range(4)]
def photocam():
    g=[box((1.5,1.0,1.05),(0,0,6.3),'camb',b=.12),(sweep(np.array([[0,-.5,6.3],[0,-.9,6.3],[0,-1.15,6.3]]),[.42,.44,.50],m=24,side=(1,0,0)),'camb',None,.8),(blob((0,-1.16,6.3),(.36,.06,.36),None,10,18),'planeg',None,.4),box((.6,.5,.4),(0,.1,7.0),'camb',b=.08),(blob((.0,-.18,7.05),(.24,.06,.14),None,8,12),'cream2',None,.3),box((.5,.5,.3),(0,0,5.6),'steel',b=.05)]
    return g+[rod([(0,0,5.6),(1.7*S(a),1.7*C(a),.05)],.10,'steel',.7,8) for a in(.5,2.6,4.7)]
def balloon(c): return [(sweep(np.array([[0,0,-1.0],[0,0,-.72],[0,0,-.1],[0,0,.55],[0,0,.86],[0,0,.98]]),[.06,.42,.80,.72,.42,.03],m=26),c,None,1.),(blob((-.3,-.52,.42),(.13,.05,.22),rot(0,.4,0),8,12),'white',None,.0),(blob((0,0,-1.06),(.11,.11,.09),None,8,10),c,None,.5),rod([(0,0,-1.1),(.10,0,-2.2),(-.06,0,-3.4),(.05,0,-4.6)],.018,'white',.1,5)]
def bedp():
    """his bed, free to be dragged; the head end at +x"""
    g=[box((9.4,4.9,1.2),(0,0,1.35),'wood2',b=.12),box((.5,5.2,4.7),(4.8,0,2.5),'wood',b=.15),box((.45,5.2,2.9),(-4.8,0,1.5),'wood',b=.15),(bx3((0,0,2.35),(8.9,4.6,.95),.3),'cream2',None,1.),(blob((3.4,0,3.1),(1.05,1.75,.48),None,14,22),'white',None,.9),(bx3((-1.6,0,2.72),(5.9,4.95,.55),.22),'blue',None,1.)]
    return g+[(bx3((-1.6,-1.5+q*1.5,2.745),(5.95,.5,.56),.2),'baly',None,.2) for q in range(3)]+[box((.45,.45,1.1),(x,y,.5),'wood',b=.05) for x in(-4.6,4.6) for y in(-2.2,2.2)]
def roots(seed=1,up=1.):
    """roots that wind round a leg: the leg goes up the z axis, radius .45"""
    r=np.random.default_rng(seed); g=[]
    for j in range(4):
        a0=j*TAU/4+r.random(); n=22; t=np.linspace(0,1,n); a=a0+t*(4.2+r.random()*1.4)*(1 if j%2 else -1); R_=np.interp(t,[0,.25,1],[1.5,.62,.50]); z=np.interp(t,[0,.18,1],[-.25,.10,(1.5+.35*j)*up]); g.append((sweep(np.stack([R_*np.cos(a),R_*np.sin(a),z],1),np.interp(t,[0,.7,1],[.19,.12,.03]),m=10),'rootb',None,.7))
        for k in(9,14,19): p=np.array([R_[k]*math.cos(a[k]),R_[k]*math.sin(a[k]),z[k]]); o=p/np.linalg.norm(p[:2])*np.array([1,1,0]); g.append((sweep(np.array([p,p+o*.18+[0,0,.12],p+o*.42+[0,0,.20],p+o*.62+[0,0,.12]]),[.02,.13,.11,.01],[.015,.02,.02,.01],8,side=(0,0,1)),'rootg',None,.35))
    return g
def sweater():
    """mother's red sweater, held in a bundle; two sleeves hang"""
    return [(blob((0,0,0),(.98,.52,.62),None,20,30),'swe',None,1.),(blob((-.30,-.36,.18),(.56,.28,.34),rot(0,.3,.3),14,20),'swe',None,.7),(blob((.38,-.32,.06),(.50,.28,.36),rot(0,-.3,-.2),14,20),'swe',None,.7),(sweep(spl([(-.62,-.24,-.2),(-.80,-.34,-.9),(-.70,-.36,-1.6)],8),np.interp(np.linspace(0,1,8),[0,1],[.26,.20]),m=14),'swe',None,.8),(sweep(np.array([[-.70,-.36,-1.55],[-.69,-.36,-1.82]]),.21,m=14),'swe2',None,.6),(sweep(spl([(.60,-.2,-.25),(.72,-.3,-.8),(.86,-.28,-1.3)],8),np.interp(np.linspace(0,1,8),[0,1],[.26,.20]),m=14),'swe',None,.8),(sweep(np.array([[.85,-.28,-1.26],[.90,-.27,-1.52]]),.21,m=14),'swe2',None,.6),(sweep(np.array([[-.42,-.30,.52],[0,-.44,.60],[.42,-.30,.54]]),[.10,.13,.10],m=10),'swe2',None,.6)]
def dummy(): return [(blob((0,0,0),(.24,.06,.16),None,10,18),'dum',None,.6),(blob((0,-.07,0),(.09,.07,.09),None,8,12),'dum2',None,.4),(sweep(np.stack([.13*np.cos(np.linspace(0,TAU,17)),np.full(17,-.15),.13*np.sin(np.linspace(0,TAU,17))-.06],1),.026,m=6,side=(0,1,0),cap=(0,0)),'dum2',None,.35)]
def eyes_(): return [(blob((s*.42,0,0),(.24,.10,.30),None,12,18),'teye',None,.0) for s in(-1,1)]+[(blob((s*.42,-.09,-.02),(.07,.04,.17),None,8,12),'black',None,.0) for s in(-1,1)]
def parrot(): return [(sweep(np.array([[-.55,0,-.7],[-.2,0,-.15],[.05,0,.35],[.12,0,.7]]),[.12,.30,.33,.24],m=16),'par1',None,.8),(blob((.16,0,.92),(.33,.31,.31),None,14,20),'par1',None,.8),(blob((.33,0,.90),(.20,.22,.20),None,10,14),'white',None,.3),(sweep(np.array([[.42,0,.98],[.62,0,.92],[.64,0,.70]]),[.12,.10,.02],m=10),'black',None,.5),(sweep(np.array([[-.45,0,-.6],[-.75,0,-1.3],[-.95,0,-2.1]]),[.12,.10,.03],[.05,.04,.02],10),'par2',None,.6)]+[(blob((-.12,s*.28,.05),(.34,.10,.52),rot(0,.45,0),12,16),'par2',None,.6) for s in(-1,1)]+[(blob((.40,s*.17,1.0),(.05,.05,.07),None,8,10),'black',None,.0) for s in(-1,1)]
def bun(): return [box((1.7,.72,.68),(0,0,.36),'loaf',b=.28,ex=3.2)]+[(blob((x,-.02,.68),(.12,.30,.05),rot(0,0,.5),8,12),'loaf2',None,.2) for x in(-.45,0,.45)]
COL.update(loaf='#D9924A',loaf2='#F4CE92')
BUILD.update(tigroar=lambda:tiger(.12,.25,1.),tigpeek=lambda:tiger(.0,0,.35),kitten=lambda:cat('cor','cwh','sit'),cat1=lambda:cat('cgrey','cwh','fall'),cat2=lambda:cat('cor','cwh','fall'),cat3=lambda:cat('cbk','cwh','fall'),cat1s=lambda:cat('cgrey','cwh','sit'),cat3s=lambda:cat('cbk','cwh','sit'),pup1=lambda:pup(),pup2=lambda:pup('dgw','cwh','dgb'),pup3=lambda:pup('dgb','dogl','cbk'),cake=cake,iceb=block,cicle=cicle,plane=plane,pilothand=pilothand,photocam=photocam,bedp=bedp,root1=lambda:roots(1),root2=lambda:roots(5,1.3),sweater=sweater,dummy=dummy,eyes_=eyes_,parrot=parrot,bun=bun,bill_=lambda:[page(1.15,.55,'billg','paper',.12,th=.012)],**{'bal'+c:(lambda c:lambda:balloon('bal'+c))(c) for c in 'rybg'})
for i in range(12): BUILD['tigw%d'%i]=(lambda i:lambda:tiger(i/12,1,.45))(i)
from PIL import Image as PI_,ImageDraw as ID_
def _bill():
    im=PI_.new('RGB',(400,190),(150,196,120)); d=ID_.Draw(im); d.rectangle((10,10,390,180),outline=(48,96,56),width=8); d.rectangle((28,28,372,162),outline=(84,136,84),width=3); d.ellipse((140,34,260,156),fill=(206,226,178),outline=(48,96,56),width=6); d.ellipse((172,56,228,116),fill=(250,250,246),outline=(48,80,56),width=5); [d.ellipse((x,78,x+8,92),fill=(30,40,40)) for x in(188,206)]; [d.ellipse((x,y,x+34,y+30),outline=(48,96,56),width=5) for x in(38,328) for y in(36,124)]; return things._pil(im)
TEX['billg']=_bill; COL['billg']='#96C478'
def blade(n=8,L=3.4,w=.62,up=1.8):
    t=np.linspace(0,1,n); x=L*t; z=up*np.sin(t*2.3); b=w*np.sin(np.pi*np.minimum(1,t*.93+.07))**.7; return [(sheet(np.stack([np.stack([x,-b,z-.12*b],1),np.stack([x,b*0,z+.10],1),np.stack([x,b,z-.12*b],1)],1),.05),'leaf2',None,.8),(sweep(np.stack([x,x*0,z+.13],1),np.linspace(.05,.015,n),m=6),'leafg',None,.1)]
COL['leafg']='#3F8A3A'
BUILD['blade']=blade; COL['starl']='#FFEFB0'; BUILD['star1']=lambda:[(blob((0,0,0),(1.,.2,1.),None,8,14),'starl',None,.0),(blob((0,0,0),(2.6,.12,.22),None,6,12),'starl',None,.0),(blob((0,0,0),(.22,.12,2.6),None,6,12),'starl',None,.0)]; BUILD['note4g']=lambda:[(x[0],'billg' if x[1]=='money' else x[1],*x[2:]) for x in note4()]
import hands
hands.GRIPS['note4g']=hands.GRIPS.get('note4',{}); hands.G('sweater',p=(-.80,-.10,.05),n=(1,0,0),th=(0,0,1),z=-.34); hands.G('sweater','other',p=(.80,-.10,.05),n=(-1,0,0),th=(0,0,1),z=-.34); hands.G('kitten',p=(-.30,-.50,.75),n=(0,1,0),th=(0,0,1),z=-.34); hands.G('kitten','other',p=(-.30,.50,.75),n=(0,-1,0),th=(0,0,1),z=-.34); hands.G('bun',p=(-.80,0,.36),n=(1,0,0),th=(0,0,1),z=-.34); hands.G('bun','other',p=(.80,0,.36),n=(-1,0,0),th=(0,0,1),z=-.34)
# ------------------------------------------------------------------ live helpers
def M_(p,e=(0,0,0)): return Matrix.Translation(p)@Euler([math.radians(x) for x in e]).to_matrix().to_4x4()
def onhead(n,k,off=(0,0,1.02),e=(0,0,-90),s=.62):
    """a thing that sits on somebody's head, or hangs on the face (off is measured in heads: right, front(-y), up)"""
    def f(T,sh,u,q,t): c=T.C[k]; T.P.t.put(n,(c.root.matrix_world@c.head.o.matrix_basis).normalized()@Matrix.Translation(Vector(off)*c.sc*c.P.sc)@Euler([math.radians(x) for x in e]).to_matrix().to_4x4(),s)
    return f
def candles(at,z,on=lambda i,q,t:1.,s=1.,size=.20):
    """the flames of the fourteen candles"""
    def f(T,sh,u,q,t):
        for i,(x,y) in enumerate(CN):
            a=on(i,q,t); p=(at[0]+x*s,at[1]+y*s,z+CTOP*s)
            if a>.02: fx.flame(T,p,size*s*(.6+.4*a),i*.7,min(1.,a)); T.glows.append(((p[0],p[1],p[2]+.1),(1.,.72,.34),.035*a))
            elif a<0: fx.puff(T,(p[0]+.05*math.sin(t*3+i),p[1],p[2]+.25+.9*(-a)),.10+.25*(-a),'#DADCE6',.35*(1+a),i)
    return f
def falling(L,area,n=22,v=17.,h=34.,seed=1,g=0.,s=1.15,land_=True,t0=0.,keep=()):
    """L names; they come down turning, land with a hop and stay for a moment"""
    import random; r=random.Random(seed); D=[(r.choice(L),r.uniform(*area[:2]),r.uniform(*area[2:]),r.random(),r.uniform(-1,1),r.random()*6.28) for _ in range(n)]; D=[d for d in D if all((d[1]-a[0])**2+(d[2]-a[1])**2>a[2]**2 for a in keep)]
    def f(T,sh,u,q,t):
        for k,x,y,p,w,a in D:
            c=((t-t0)*.42+p)%1; z=h*(1-c/.62)
            if c<.62: T.P.t.put(k,Matrix.Translation((x,y,g+z+.9))@Euler((w*3*(1-c),w*2.2*math.sin(c*9),a+w*6*c)).to_matrix().to_4x4(),s)
            elif land_: q_=(c-.62)/.38; T.P.t.put(k,Matrix.Translation((x,y,g+.65*s+1.5*abs(math.sin(q_*9))*(1-q_)**2))@Euler((0,0,a+w*6*.62)).to_matrix().to_4x4(),s)
    return f
def billrain(c,n=26,r=9.,h=12.,seed=1,v=.13):
    """banknotes flutter down"""
    import random; R_=random.Random(seed); D=[(R_.uniform(-r,r),R_.uniform(-r*.7,r*.7),R_.random(),R_.random()*6.28) for _ in range(n)]
    def f(T,sh,u,q,t):
        for x,y,p,a in D: k=(t*v+p)%1; T.P.t.put('bill_',Matrix.Translation((c[0]+x+1.5*math.sin(t*1.5+a),c[1]+y+.9*math.cos(t*1.2+a),h*(1-k)+.12))@Euler((t*2+a,.9*math.sin(t*2.1+a),t*1.3+a)).to_matrix().to_4x4(),1.05)
    return f
def drops(at,w=1.3,h=9.4,n=26,seed=1):
    """drops and foam of the waterfall in his room"""
    import random; R_=random.Random(seed); D=[(R_.uniform(-w,w),R_.random(),R_.uniform(-.3,.4)) for _ in range(n)]
    def f(T,sh,u,q,t):
        for y,p,x in D: k=(t*1.35+p)%1; T.P.t.put('drop_',M_((at[0]+x,at[1]+y,h*(1-k*k)+.2)),1.1)
        for i in range(7): k=(t*.8+i/7)%1; fx.puff(T,(at[0]-.2+.5*math.sin(i*2.1),at[1]+w*math.sin(i*1.7),.3+1.3*k),.5+.9*k,'#F2FBFF',.34*(1-k),i)
    return f
def backclock(h,mi,rate=-900.,q0=.35):
    """the hands stand still, then run backwards"""
    def f(T,sh,u,q,t):
        a=max(0.,q-q0)*(sh['t1']-sh['t0']); m=h*60+mi+rate/60.*a*min(1.,a*1.2); T.P.clock(T.W,int(m//60)%12,m%60,(-a*300)%60 if a>0 else 20)
    return f
def tigerrun(A,B,s=1.,q0=0.,q1=1.):
    def f(T,sh,u,q,t):
        g=max(0,min(1,(q-q0)/(q1-q0))); d=math.dist(A,B)*g; T.P.t.put('tigw%d'%(int(d/6.2/s*12)%12),Matrix.Translation((A[0]+(B[0]-A[0])*g,A[1]+(B[1]-A[1])*g,.25*abs(math.sin(d*.5/s))))@Matrix.Rotation(math.atan2(B[1]-A[1],B[0]-A[0]),4,'Z'),s)
    return f
