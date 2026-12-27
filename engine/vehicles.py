"""Vehicles that bear a close look, and boats. A jeep: 200 parts, springs, dials, wipers, bolts. Its body rocks on the springs while the wheels follow the ground.
jeep(A,B,...) drives it; inside(j,seat) puts a person into it (cast entry  'in':j ,'at': ignored). Boats float on the living sea."""
import math,numpy as np
from things import *
import things,moving
from things import bx3,_pil
from mathutils import Matrix,Euler,Vector
S,C=math.sin,math.cos
COL.update(jeepg='#3F8578',jeepd='#2C6258',jeepc='#EFE3C6',chrome='#D9DEE6',rubber='#24242C',rubber2='#34343E',seatb='#9A5A34',seatd='#7A4426',amber='#F5A028',redl='#D8322C',glow='#FFF2C4',dial='#F4F0E2',rusty='#9A5230',canv='#D9C79A',hullr='#C8402F',hullw='#F4EEDF',hullb='#2F6F8F',hully='#F0B63C',deckw='#B98A56',deckd='#8E6338',tarp='#4F8FA0',netg='#3E7F6A',flo='#E8642E',iron2='#3E4756',lampy='#FFD36B',jerry='#5A6B3A',brass='#C9983E')
def ring3(c,r,w,ax='y',m=30,k='chrome',ol=.6,q=8): a=np.linspace(0,TAU,m+1); c=np.array(c,float); u,v={'y':((1,0,0),(0,0,1)),'x':((0,1,0),(0,0,1)),'z':((1,0,0),(0,1,0))}[ax]; P=c+np.outer(np.cos(a),u)*r+np.outer(np.sin(a),v)*r; return (sweep(P,w,m=q,side={'y':(0,1,0),'x':(1,0,0),'z':(0,0,1)}[ax],cap=(0,0)),k,None,ol)
def bolt(p,r=.05,k='chrome'): return (blob(p,(r,r,r),None,6,8),k,None,.15)
def panel(P,th,k,ol=.7): P=np.array(P,float); return (sheet(np.stack([np.linspace(P[0],P[1],7),np.linspace((P[0]+P[3])/2,(P[1]+P[2])/2,7),np.linspace(P[3],P[2],7)]),th),k,None,ol)
def jwheel(r=1.28,w=.78):
    """tyre with its blocks, rim, five bolts, hub (axis along y, centre in the origin)"""
    g=[(sweep(np.array([[0,-w/2,0],[0,-w/2+.12,0],[0,w/2-.12,0],[0,w/2,0]]),[r*.86,r*.97,r*.97,r*.86],m=40,side=(1,0,0),cap=(0,0)),'rubber',None,1.)]
    for i in range(22):
        a=i/22*TAU; ca,sa=C(a),S(a); M=np.array([[ca,0,-sa],[0,1,0],[sa,0,ca]]).T; B=np.asarray(bx3((r*.985,.17*(1 if i%2 else -1),0),(.13,.36,.25),.03)); g.append((B@M,'rubber2',None,.28))
    for s in(-1,1):
        g+=[(sweep(np.array([[0,s*(w/2-.02),0],[0,s*(w/2+.02),0]]),r*.62,m=30,side=(1,0,0),cap=(.1,.1)),'jeepc',None,.5),ring3((0,s*(w/2+.02),0),r*.60,.055,k='jeepc'),(sweep(np.array([[0,s*(w/2-.02),0],[0,s*(w/2+.10),0],[0,s*(w/2+.20),0]]),[r*.26,r*.24,r*.16],m=20,side=(1,0,0),cap=(.1,.1)),'chrome',None,.5)]
        g+=[bolt((r*.40*C(a),s*(w/2+.05),r*.40*S(a)),.065) for a in np.arange(5)*TAU/5]; g+=[(blob((r*.45*C(a),s*(w/2+.03),r*.45*S(a)),(.10,.03,.10),None,6,10),'rubber',None,.1) for a in (np.arange(5)+.5)*TAU/5]; g+=[(sweep(np.stack([r*.80*np.cos(np.linspace(a,a+.9,8)),np.full(8,s*(w/2+.012)),r*.80*np.sin(np.linspace(a,a+.9,8))],1),.022,m=5),'jeepc',None,.0) for a in(.3,3.4)]
    return g
def jeepb():
    """the body, front to +x"""
    G,D_,K_,O=('jeepg','jeepd','chrome','rubber'); g=[]
    B=lambda c,s,k,b=.06,ol=.7:(bx3(c,s,b),k,None,ol)
    g+=[B((0,s*1.15,1.35),(11.0,.32,.34),'iron2',.05,.6) for s in(-1,1)]+[B((x,0,1.35),(.34,2.6,.26),'iron2',.05,.5) for x in(-4.6,-1.4,1.8,4.6)]
    # bonnet: raised middle, seam, latches, slots
    g+=[B((3.45,0,3.02),(3.7,3.1,1.35),G,.18,1.1),B((3.40,0,3.74),(3.5,1.7,.16),G,.07,.6),B((3.4,0,3.835),(3.2,.05,.03),D_,.01,.1)]+[B((3.45,s*1.56,3.42),(3.5,.05,.05),D_,.015,.2) for s in(-1,1)]+[B((2.4+.42*i,s*1.565,2.95),(.10,.05,.62),D_,.02,.2) for i in range(6) for s in(-1,1)]+[B((4.7,s*1.60,3.35),(.16,.10,.34),K_,.03,.3) for s in(-1,1)]
    # grille with seven slots, lamps with glass and ring, indicators
    g+=[B((5.34,0,2.95),(.20,3.3,1.62),G,.08,1.)]+[B((5.445,-.72+.24*i,2.95),(.05,.12,1.10),'rubber',.02,.15) for i in range(7)]
    for s in(-1,1): g+=[(sweep(np.array([[5.38,s*1.20,3.02],[5.55,s*1.20,3.02]]),[.40,.38],m=26,side=(0,1,0),cap=(.2,.35)),'glow',None,.5),ring3((5.52,s*1.20,3.02),.40,.06,'x'),(blob((5.60,s*1.20+.10,3.14),(.03,.08,.10),None,6,8),'white',None,0.),(sweep(np.array([[5.42,s*1.36,2.32],[5.52,s*1.36,2.32]]),.14,m=14,side=(0,1,0),cap=(.3,.3)),'amber',None,.35)]
    # bumper, winch, hooks, plate
    g+=[B((5.72,0,1.75),(.34,4.7,.46),'iron2',.08,.9)]+[bolt((5.90,y,1.75),.07) for y in(-2.1,-1.4,1.4,2.1)]+[(sweep(np.array([[5.62,-.55,2.16],[5.62,.55,2.16]]),.20,m=16,side=(1,0,0),cap=(.1,.1)),'canv',None,.5)]+[B((5.62,s*.66,2.16),(.44,.12,.50),'iron2',.04,.5) for s in(-1,1)]+[ring3((5.98,s*1.75,1.60),.16,.05,'y',14,'redl') for s in(-1,1)]; p=page(1.35,.40,'jplate','white',0,(0,0,0),th=.02); g.append((p[0]@rot(0,0,math.pi/2).T+np.array([5.92,0,1.78]),*p[1:]))
    # front wings: flat, with a lip; wheel wells dark
    for s in(-1,1):
        x=np.array([1.75,2.0,2.5,3.1,4.6,5.2,5.45]); z=np.array([1.65,2.35,2.72,2.82,2.82,2.70,2.35]); a=np.stack([x,np.full(7,s*1.60),z],1); b=np.stack([x,np.full(7,s*2.42),z],1); g+=[(sheet(np.stack([a,(a+b)/2+np.array([0,0,.03]),b]),.10),G,None,.9),(sweep(b,.075,m=8,side=(0,1,0)),D_,None,.4)]; g.append(B((3.4,s*1.30,2.0),(3.2,.10,1.3),'rubber',.03,.1))
    # tub: sides with the cut for the door, rear wings, floor
    for s in(-1,1):
        P=np.array([[1.75,1.55],[1.75,3.75],[1.35,3.78],[1.15,2.35],[.9,2.10],[-.35,2.10],[-.62,2.40],[-.80,3.62],[-4.75,3.62],[-4.95,3.45],[-4.95,1.55]]); g.append((sheet(np.stack([np.stack([P[:,0],np.full(11,s*1.98),np.full(11,1.55)],1),np.stack([P[:,0],np.full(11,s*2.0),(P[:,1]+1.55)/2],1),np.stack([P[:,0],np.full(11,s*1.98),P[:,1]],1)]),.10),G,None,1.))
        Q=np.stack([P[1:9,0],np.full(8,s*1.99),P[1:9,1]+.03],1); g.append((sweep(Q,.07,m=8,side=(0,1,0)),D_,None,.35)); g+=[B((-2.9,s*2.27,3.05),(3.3,.62,.12),G,.05,.7),B((-4.45,s*2.27,2.35),(.12,.62,1.45),G,.04,.6),B((-1.35,s*2.27,2.6),(.12,.62,.95),G,.04,.6),B((-2.9,s*2.02,2.05),(3.0,.08,1.5),'rubber',.02,.1)]
        g+=[B((.28,s*2.28,1.62),(2.6,.55,.10),'iron2',.03,.6),B((.28,s*2.28,1.68),(2.3,.40,.03),'rubber2',.01,.1)]+[bolt((x,s*2.07,z),.04,D_) for x,z in((1.5,3.4),(1.5,1.8),(-1.0,3.3),(-1.0,1.8),(-4.7,3.2),(-4.7,1.8))]+[(blob((-3.6,s*2.05,2.55),(.42,.02,.22),None,8,14),'rusty',None,0.),(blob((.95,s*2.05,1.75),(.26,.02,.14),None,8,12),'rusty',None,0.)]
        g+=[(sweep(np.array([[1.55,s*1.95,4.0],[1.62,s*2.55,4.55]]),.045,m=8),K_,None,.35),B((1.66,s*2.72,4.75),(.12,.62,.86),'jeepd',.08,.7),B((1.585,s*2.72,4.75),(.03,.50,.72),'glassb',.02,.1)]
    g+=[B((-1.6,0,1.62),(6.6,3.9,.12),D_,.03,.4),B((-4.95,0,2.6),(.12,3.9,2.05),G,.05,.9),(blob((-5.03,.9,2.6),(.02,.5,.26),None,8,14),'rusty',None,0.)]
    # windscreen: frame, glass, wipers, dash with dials, wheel column
    g+=[rod([(1.55,s*1.86,3.70),(1.15,s*1.86,5.72)],.10,G) for s in(-1,1)]+[rod([(1.15,-1.86,5.72),(1.15,1.86,5.72)],.10,G),rod([(1.55,-1.86,3.74),(1.55,1.86,3.74)],.10,G),rod([(1.35,0,3.74),(1.15,0,5.72)],.06,G),panel([(1.53,-1.78,3.80),(1.53,1.78,3.80),(1.16,1.78,5.66),(1.16,-1.78,5.66)],.03,'glassb',.1)]+[rod([(1.62,y,3.80),(1.44,y+.75,4.75)],.028,'rubber') for y in(-1.5,.3)]+[rod([(1.60,y+.25,4.02),(1.36,y+.98,5.15)],.02,'rubber') for y in(-1.5,.3)]
    g+=[B((1.25,0,3.35),(.40,3.7,.80),D_,.08,.7)]+[z for y,r in((-.95,.24),(-.42,.17),(-1.42,.15),(.35,.17)) for z in((sweep(np.array([[1.06,y,3.42],[1.00,y,3.42]]),r,m=18,side=(0,1,0),cap=(.1,.1)),'dial',None,.35),ring3((1.02,y,3.42),r,.025,'x',16),rod([(.985,y,3.42),(.985,y+r*.55,3.42+r*.5)],.012,'redl',.05,5))]+[B((1.03,1.15,3.36),(.06,1.1,.42),G,.03,.4),(blob((.98,1.15,3.40),(.05,.08,.05),None,6,8),K_,None,.2)]
    # seats with piping, bench, gear stick, roll bar with canvas, spare wheel, can, rope, crate
    for y in(-.95,.95): g+=[B((-.35,y,2.35),(1.55,1.45,.42),'seatb',.14,.8),(sheet(np.stack([np.stack([np.full(5,-1.05),np.linspace(y-.68,y+.68,5),np.full(5,2.5)],1),np.stack([np.full(5,-1.28),np.linspace(y-.68,y+.68,5),np.full(5,3.6)],1),np.stack([np.full(5,-1.42),np.linspace(y-.58,y+.58,5),np.full(5,4.4)],1)]),.30),'seatb',None,.8)]+[rod([(-.98-.2*j*.0,y+q*.34,2.62),(-1.22,y+q*.34,4.25)],.022,'seatd',.05,6) for q in(-1,0,1) for j in(0,)]
    g+=[B((-3.3,0,2.45),(1.3,3.2,.40),'seatb',.12,.8),B((-4.0,0,3.2),(.30,3.2,1.2),'seatb',.12,.8),rod([(.35,0,1.7),(.15,.05,3.0)],.045,K_),(blob((.15,.05,3.08),(.13,.13,.13),None,10,14),'rubber',None,.4)]
    P=[(-1.75,-1.80,1.6),(-1.75,-1.80,5.4),(-1.75,-1.45,5.95),(-1.75,1.45,5.95),(-1.75,1.80,5.4),(-1.75,1.80,1.6)]; g+=[rod(P,.12,'iron2')]+[rod([(-1.75,s*1.5,5.85),(-4.7,s*1.6,3.6)],.10,'iron2') for s in(-1,1)]
    w=jwheel(1.12,.62); g+=[((np.asarray(a[0])@rot(0,0,math.pi/2).T)+np.array([-5.42,-.35,3.15]),*a[1:]) for a in w]; g+=[B((-5.28,1.45,2.75),(.42,.95,1.30),'jerry',.08,.8),B((-5.52,1.45,2.75),(.04,.62,.9),'jerry',.02,.3),rod([(-5.28,1.15,3.42),(-5.28,1.2,3.62),(-5.28,1.7,3.62),(-5.28,1.75,3.42)],.05,'jerry')]
    for s in(-1,1): g+=[B((-5.05,s*1.75,2.20),(.10,.34,.50),'redl',.03,.4),(blob((-5.11,s*1.75,2.10),(.03,.10,.10),None,6,8),'amber',None,.1),B((-4.75,s*2.27,1.15),(.05,.60,.85),'rubber2',.02,.3)]
    g+=[rod([(-3.2,-1.5,1.05),(-5.3,-1.55,1.0),(-5.7,-1.6,.92)],.12,'iron2'),rod([(1.7,1.9,3.8),(1.6,2.0,7.6)],.025,'rubber',.2,6),B((-5.0,0,1.55),(.30,4.4,.36),'iron2',.06,.7)]+[(sweep(np.stack([-3.2+.55*np.cos(np.linspace(0,TAU,17)),.95+.45*np.sin(np.linspace(0,TAU,17)),np.full(17,2.78+.13*i)],1),.075,m=7,cap=(0,0)),'canv',None,.35) for i in range(3)]
    return g
def _plate():
    from PIL import Image as PI,ImageDraw; import sets
    im=PI.new('RGB',(540,160),(244,240,226)); d=ImageDraw.Draw(im); d.rounded_rectangle((5,5,534,154),14,outline=(40,44,60),width=8); f=sets.FT('latin',104); t='SEA 41'; d.text((270-d.textlength(t,font=f)/2,22),t,font=f,fill=(40,44,60)); return im
TEX.update(jplate=lambda:_pil(_plate())); COL.update(jplate='#F4F0E2')
def swheel(): return [ring3((0,0,0),.62,.065,'z',30,'rubber',.6,10)]+[rod([(.10*C(a),.10*S(a),-.10),(.58*C(a),.58*S(a),0)],.035,'chrome',.3,6) for a in(.5,2.64,4.71)]+[(blob((0,0,-.10),(.17,.17,.09),None,10,16),'rubber',None,.4),rod([(0,0,-.12),(0,0,-1.1)],.06,'iron2')]
BUILD.update(jeep=jeepb,jwheel=jwheel,swheel=swheel)
import hands
hands.G('swheel','a',p=(-.62,0,.0),n=(1,0,0),th=(0,-1,0),z=-.34); hands.G('swheel','b',p=(.62,0,.0),n=(-1,0,0),th=(0,-1,0),z=-.34)
AX=((3.45,1.0),(-2.9,1.0))
class Jeep:
    """drives from A to B. rough: how bad the road is"""
    size=(11.8,5.4)
    def __init__(j,A,B,rough=1.,start=0,stop=0,z=0.,s=1.,seed=0): j.A,j.B,j.k,j.st,j.sp,j.z,j.s,j.seed=A,B,rough,start,stop,z,s,seed; j.D=math.dist(A,B) or 1e-6
    def g(j,q): return moving.ez2(max(0,min(1,q)),j.st,j.sp)
    def at(j,q): f=j.g(q); return j.A[0]+(j.B[0]-j.A[0])*f,j.A[1]+(j.B[1]-j.A[1])*f
    def bump(j,d,side=0): return j.k*(.13*S(d*.55+side*1.7+j.seed)+.09*S(d*1.31+side*2.9)+.14*max(0,S(d*.21+side*.8+1))**6)
    def mat(j,q,D):
        """the body on its springs"""
        x,y=j.at(q); d=j.g(q)*j.D; r=math.atan2(j.B[1]-j.A[1],j.B[0]-j.A[0]) if j.D>.01 else getattr(j,'rot',0.); e=.9; w=[(j.bump(d-e*.5+ax,sd)+j.bump(d-e*1.2+ax,sd))/2 for ax,_ in AX for sd in(-1,1)]; v=(j.g(min(1,q+.02))-j.g(max(0,q-.02)))*j.D/(.04*D+1e-6); a=(j.g(min(1,q+.05))-2*j.g(q)+j.g(max(0,q-.05)))*j.D/((.05*D)**2+1e-6); idle=.012*S(q*D*46)
        z=sum(w)/4*.85+.05*S(d*.9)*j.k+idle; pit=((w[2]+w[3])-(w[0]+w[1]))/2/6.3*1.3-.012*max(-3,min(3,a*.2)); rol=((w[1]+w[3])-(w[0]+w[2]))/2/4.2*1.4; return Matrix.Translation((x,y,j.z+z))@Matrix.Rotation(r,4,'Z')@Matrix.Rotation(pit,4,'Y')@Matrix.Rotation(rol,4,'X'),r,d
    def __call__(j,T,sh,u,q,t):
        D=sh['t1']-sh['t0']; M,r,d=j.mat(q,D); T.P.t.put('jeep',M,j.s); x,y=j.at(q)
        for ax,_ in AX:
            for sd in(-1,1): st=getattr(j,'steer',0.)*S(t*1.4) if ax>0 else 0; T.P.t.put('jwheel',Matrix.Translation((x,y,j.z))@Matrix.Rotation(r,4,'Z')@Matrix.Translation((ax*j.s,sd*2.12*j.s,(1.28+j.bump(d+ax,sd))*j.s))@Matrix.Rotation(st,4,'Z')@Matrix.Rotation(d/(1.28*j.s),4,'Y'),j.s)
        if getattr(j,'lights',0):
            f3=M.to_3x3().normalized()
            for sd in(-1,1): P=M@(Vector((5.7,sd*1.2,3.02))*j.s); T.beams.append(dict(o=tuple(P),d=tuple(f3@Vector((1,sd*.05,-.06))),a=.16,c=(1.,.92,.66),i=j.lights,fall=.05)); T.glows.append((tuple(P),(.75,.62,.36),1.3))
        if j.D>1 and getattr(j,'dust',1):
            import fx
            for i in range(14):
                p=(t*1.1+i/14)%1; back=p*.9; q2=q-back/D
                if q2<0: continue
                X,Y=j.at(q2); sd=1 if i%2 else -1; ca,sa=C(r),S(r); lx,ly=-3.4,sd*2.0; fx.puff(T,(X+ca*lx-sa*ly,Y+sa*lx+ca*ly,j.z+.4+1.6*p),.45+1.5*p,'#D9C4A0',.50*(1-p)**1.4*min(1,j.k+.2),i,i+t*.2)
    def seat(j,name,q,D):
        """where somebody sits: world matrix of the seat"""
        M,r,d=j.mat(q,D); o={'driver':(-.45,.95,0),'next':(-.45,-.95,0),'back':(-3.2,0,0),'bed':(-2.4,0,0)}[name]; return M@Matrix.Translation(Vector(o)*j.s),r
# ------------------------------------------------------------------ boats
def hull(L,W,H,kout,kin,kedge,n=17,sheer=.28,bow=1.,wl=None):
    """an open wooden boat, bow to +x: outside, inside and floor in one skin, planks, rubbing strake, keel"""
    x=np.linspace(-L/2,L/2,n); t=(x+L/2)/L; w=W/2*np.interp(t,[0,.12,.40,.70,.90,1.],[.66,.82,1.,.86,.42,.05]); top=H+sheer*H*(np.interp(t,[0,.45,1],[.35,0,1.])**1.3)*bow; bot=np.interp(t,[0,.10,.8,1.],[.18,0,.04,.62])*H*.8; G=[]
    for i in range(n):
        a=np.linspace(0,1,9); o=[(w[i]*np.interp(s,[0,.35,.7,1],[.0,.62,.92,1.]),bot[i]+(top[i]-bot[i])*np.interp(s,[0,.35,.7,1],[0,.10,.52,1.])) for s in a]; f=bot[i]+.26*H; w2=max(.0,w[i]-.16); ins=[(w2,top[i]),(w2*.95,top[i]*.7+f*.3),(w2*.80,f+.02),(0,f)]; P=o+ins; ring=[(q[0],q[1]) for q in P]+[(-q[0],q[1]) for q in P[::-1][1:-1]]; G.append([(x[i]+(.10*L*max(0,q[1]-bot[i])/H*.32 if i>n-4 else 0),q[0],q[1]) for q in ring])
    G=np.array(G); g=[(G,kout,None,1.2)]; 
    for s in(-1,1):
        E=G[:,8]*np.array([1,s,1]); g.append((sweep(E+np.array([0,0,.02]),.13,m=10,side=(0,1,0)),kedge,None,.8))
        for v in(3,5,6): A=G[:,v]*np.array([1,s,1])+np.array([0,s*.012,0]); g.append((sweep(A[1:-1],.022,m=5,side=(0,1,0)),'ink2' if 0 else 'deckd',None,0.))
    g.append((sweep(np.stack([x,x*0,bot-.02],1),.12,.16,8,side=(0,1,0)),kedge,None,.7)); g.append((sweep(np.array([[L/2-.1,0,bot[-1]],[L/2+.30,0,top[-1]*.7],[L/2+.42,0,top[-1]+.35]]),.16,.12,10,side=(0,1,0)),kedge,None,.8)); return g,(x,w,top,bot)
def skiff():
    """a rowing boat with its oars in it"""
    g,(x,w,top,bot)=hull(11.,4.0,1.9,'hullw','deckw','hullr'); g+=[(bx3((q,0,1.35),(.9,3.5 if q<2 else 2.7,.16),.04),'deckw',None,.7) for q in(-3.2,-.3,2.6)]+[rod([(-3.8,.5,1.55),(4.2,.9,1.75)],.08,'deckw'),(bx3((4.4,.92,1.78),(1.6,.36,.07),.02),'hullr',None,.5),rod([(-3.8,-.5,1.55),(4.0,-1.0,1.75)],.08,'deckw'),(bx3((4.2,-1.02,1.78),(1.6,.36,.07),.02),'hullr',None,.5)]+[rod([(-.9,s*1.85,2.0),(-.9,s*1.95,2.4)],.07,'iron2') for s in(-1,1)]+[ring3((-4.2+.0,0,.95+.16*i),.55,.08,'z',18,'canv',.4) for i in range(3)]; return g
def nameuv(u):
    """picture coordinates for a sheet of 3 rows: front side the picture, back side the same"""
    G=sheet(np.stack([np.stack([u,u*0+v,u*0],1) for v in(0.,.5,1.)],0),.001); return np.stack([np.clip(G[...,0],.004,.996),np.clip(G[...,1],.004,.996)],-1)
def trawler(c='hullr'):
    """Father's boat: wheelhouse with windows, mast with lamp, winch, nets, tyres along the side, its name on the bow"""
    g,(x,w,top,bot)=hull(22.,7.4,4.2,c,'deckw','hullw',n=21,sheer=.42); B=lambda c_,s,k,b=.08,ol=.9:(bx3(c_,s,b),k,None,ol)
    g+=[(sheet(np.stack([np.stack([x[1:-2],s*(w[1:-2]-.25),np.full(len(x)-3,2.62)+.35*np.interp(x[1:-2],[4,10],[0,1])],1) for s in(-1,-.33,.33,1)]),.10),'deckw',None,.3)]+[rod([(q,-2.9*np.interp(q,[-10,-2,6,9],[.8,1,.8,.4]),2.70+.35*np.interp(q,[4,10],[0,1])),(q,2.9*np.interp(q,[-10,-2,6,9],[.8,1,.8,.4]),2.70+.35*np.interp(q,[4,10],[0,1]))],.02,'deckd',0.,5) for q in np.arange(-9,9,1.0)]
    # wheelhouse
    g+=[B((-5.2,0,5.4),(4.6,4.2,5.4),'hullw',.16,1.2),B((-5.1,0,8.25),(5.6,5.0,.34),c,.12,1.),B((-5.2,0,3.2),(4.66,4.26,.5),'hullb',.04,.5)]
    for y in(-1.25,0,1.25): g+=[B((-2.87,y,6.55),(.10,1.02,1.45),'glassb',.05,.6),B((-2.80,y,5.74),(.14,1.16,.12),'hullb',.03,.4)]
    for s in(-1,1): g+=[B((-4.3,s*2.13,6.5),(1.3,.08,1.35),'glassb',.05,.6),B((-6.3,s*2.13,5.2),(1.35,.08,3.9),'hullb',.05,.7),(sweep(np.array([[-6.3,s*2.18,6.3],[-6.3,s*2.22,6.3]]),.30,m=16,side=(1,0,0),cap=(.1,.1)),'glassb',None,.4),bolt((-5.85,s*2.22,5.1),.09,'brass'),ring3((-7.0,s*2.24,4.6),.62,.16,'y',22,'flo',.6),ring3((-7.0,s*2.26,4.6),.62,.165,'y',5,'hullw',.0) if 0 else rod([(-7.62,s*2.3,4.6),(-7.38,s*2.3,4.6)],.17,'hullw',.1,8)]
    g+=[rod([(-3.0,.0,8.4),(-3.0,.0,14.8)],.16,'deckw'),rod([(-3.0,-1.7,12.4),(-3.0,1.7,12.4)],.08,'deckw'),rod([(-3.0,0,14.4),(9.8,0,6.4)],.03,'rubber',.1,5),rod([(-3.0,0,14.4),(-10.4,0,5.2)],.03,'rubber',.1,5),rod([(-3.0,0,9.2),(4.4,0,12.6)],.13,'deckw'),rod([(4.4,0,12.6),(-3.0,0,14.4)],.025,'rubber',.1,5),rod([(4.4,0,12.5),(4.4,0,8.0)],.03,'rubber',.1,5),(blob((4.4,0,7.8),(.22,.16,.34),None,10,14),'flo',None,.5)]
    g+=[(sweep(np.array([[-3.0,0,14.8],[-3.0,0,15.0],[-3.0,0,15.5],[-3.0,0,15.7]]),[.22,.30,.30,.16],m=18),'lampy',None,.5),(sweep(np.array([[-3.0,0,15.7],[-3.0,0,16.0]]),[.36,.06],m=18),'iron2',None,.5),rod([(-6.6,1.2,8.4),(-6.6,1.2,10.6)],.28,'iron2'),ring3((-6.6,1.2,10.6),.28,.06,'z',18,c,.4)]
    # winch, net on deck, crates, rail, tyres
    g+=[(sweep(np.array([[1.0,-1.1,3.5],[1.0,1.1,3.5]]),.62,m=24,side=(1,0,0),cap=(.1,.1)),'canv',None,.8)]+[(sweep(np.array([[1.0,s*1.15,3.5],[1.0,s*1.32,3.5]]),.95,m=24,side=(1,0,0),cap=(.1,.1)),'iron2',None,.8) for s in(-1,1)]+[rod([(1.0,-1.32,3.5),(1.0,-1.9,3.5),(1.6,-1.9,3.9)],.06,'iron2'),(blob((4.0,.6,3.25),(1.7,1.3,.62),None,14,24),'netg',None,.9)]+[(blob((4.0+1.45*C(a),.6+1.1*S(a),3.45+.2*S(a*3)),(.24,.24,.24),None,8,12),'flo' if i%2 else 'hully',None,.4) for i,a in enumerate(np.arange(8)*.785)]+[rod([(4.0+1.6*C(a)*.9,.6+1.25*S(a)*.9,3.4),(4.0+.8*C(a+.8),.6+.6*S(a+.8),3.92),(4.0-.9*C(a),.6-.7*S(a),3.6)],.03,'jeepd',.05,5) for a in np.arange(9)*.7]
    g+=[B((-1.0,1.9,3.15),(1.6,1.1,.75),'deckd',.05,.7),B((-1.0,1.9,3.95),(1.6,1.1,.75),'hullb',.05,.7)]
    for s in(-1,1):
        P=np.stack([x[11:-2],s*w[11:-2],top[11:-2]],1); g+=[rod(P+np.array([0,0,1.15]),.06,'iron2',.5,8)]+[rod([p,p+np.array([0,0,1.15])],.05,'iron2',.4,6) for p in P[::2]]
        for q in(-7.5,-3.0,1.5): i=int(np.argmin(abs(x-q))); g+=[ring3((q,s*(w[i]+.24),top[i]-1.35),.62,.24,'y',20,'rubber',.7),rod([(q,s*(w[i]+.2),top[i]-.7),(q,s*w[i],top[i])],.03,'canv',.1,5)]
        i0=[int(np.argmin(abs(x-q))) for q in(4.6,8.6)]; X=np.linspace(4.9,8.5,9); Wd=np.interp(X,x,w); Tp=np.interp(X,x,top); Bt=np.interp(X,x,bot); r2=lambda f:s*(Wd*np.interp(f,[0,.35,.7,1],[.0,.62,.92,1.])+.05); zz=lambda f:Bt+(Tp-Bt)*np.interp(f,[0,.35,.7,1],[0,.10,.52,1.]); bow_=.10*22*np.maximum(0,0)
        Gp=np.stack([np.stack([X,r2(f),zz(f)],1) for f in(.76,.83,.90)],0); u=np.linspace(0,1,9); u=u if s<0 else 1-u; q=page(3.6,.95,'bname',c,0,(0,0,0),th=.012); g.append((sheet(Gp,.02),'bname',nameuv(u),.0))
    return g
def _bname():
    from PIL import Image as PI,ImageDraw; import sets
    im=PI.new('RGBA',(900,236),(200,64,47,255)); d=ImageDraw.Draw(im); f=sets.FT('latin',170); t='HOPE'; d.text((450-d.textlength(t,font=f)/2,14),t,font=f,fill=(248,242,226,255)); return im
TEX.update(bname=lambda:_pil(_bname())); COL.update(bname='#C8402F'); BUILD.update(skiff=skiff,trawler=trawler,trawler2=lambda:[(a[0],'hullb' if a[1]=='hullr' else 'hullb' if a[1]=='bname' else a[1],*([None]+list(a[3:]) if a[1]=='bname' else a[2:])) for a in trawler()],trawler3=lambda:[(a[0],'hully' if a[1] in('hullr','bname') else a[1],*([None]+list(a[3:]) if a[1]=='bname' else a[2:])) for a in trawler()])
W_L=(34.,21.,13.,7.9,4.7,2.9); W_A=(1.,.62,.36,.20,.10,.05); W_D=(0.,.55,-.6,1.1,-1.3,.3)
def swell(x,y,t,amp,wd=-.6):
    """how high the living sea stands here (the same waves as fx.py)"""
    z=0.
    for i in range(6): a=wd+W_D[i]; k=6.2832/W_L[i]; w=math.sqrt(9.8*k)*.62; s=k*(C(a)*x+S(a)*y)-w*t+i*1.7; A=W_A[i]*amp*(1. if i<2 else .8*amp+(1-amp)); z+=A*(S(s)+.25*(1-C(2*s))*(1. if 1.<=amp+(i>1)*0 else 0.))
    return z
def afloat(n,x,y,r=0.,lev=-3.6,amp=.22,wd=-.5,s=1.,draft=1.1,to=None,wake=0,spray=0):
    """a boat on the water: rises, rolls and pitches with the waves"""
    r_=r if isinstance(r,tuple) else (r,r)
    def f(T,sh,u,q,t):
        M=f.mat(q,t); T.P.t.put(n,M,s)
        import fx
        if wake or spray:
            X=M.translation; L=11. if n!='skiff' else 5.5; fw=(M.to_3x3()@Vector((1,0,0))).normalized()
            for i in range(16): p=(t*.8+i/16)%1; sd=1 if i%2 else -1; side=Vector((-fw.y,fw.x,0))*sd; P=X+fw*(L*.72-p*L*1.5)+side*(1.2+3.4*p); P.z=lev+swell(P.x,P.y,t,amp,wd)+.25; fx.puff(T,P,.35+.9*p,'#F2FAFF',(.75 if wake else .4)*(1-p),i,i)
            if spray:
                for i in range(20): v=((t+i*.031)%1.9); (v<1.) and fx.ember(T,X+fw*(L*.9)+Vector((fx.H(i)*2-1,fx.H(i,1)*5-2.5,0))*1.0+Vector((-fw.x*4*v,-fw.y*4*v,2.+(9+4*fx.H(i,2))*v-9*v*v)),.13+.10*fx.H(i,3),'#EAF7FF',.9)
    def mat(q,t):
        r=r_[0]+(r_[1]-r_[0])*(q*q*(3-2*q))
        X,Y=(x+(to[0]-x)*q,y+(to[1]-y)*q) if to else (x,y); L=(8. if n!='skiff' else 4.)*s; W=(3. if n!='skiff' else 1.6)*s; h=lambda a,b:swell(X+a*C(r)-b*S(r),Y+a*S(r)+b*C(r),t,amp,wd); f0,b0,l0,r0=h(L,0),h(-L,0),h(0,W),h(0,-W); return Matrix.Translation((X,Y,lev-draft*s+(f0+b0+l0+r0)/4))@Matrix.Rotation(r,4,'Z')@Matrix.Rotation(-math.atan2(f0-b0,2*L)*.8,4,'Y')@Matrix.Rotation(math.atan2(l0-r0,2*W)*.55,4,'X')
    f.mat=mat; f.afloat=1; f.size=(22,8); return f
# ------------------------------------------------------------------ cloth that lives: flags, washing, curtains, a sail
def cloth(name,P,Q,h,c,wind=1.,n=13,m=9,free=1,seed=0.,th=.05,lift=.35,pin=False,dirn=None):
    """hangs from P to Q (world), h long. wind 0..2; lift: how far it flies up; pin: also held below"""
    P,Q=np.array(P,float),np.array(Q,float); w=Q-P; L=np.linalg.norm(w); nr=np.cross(w/L,[0,0,1.]) if dirn is None else np.array(dirn,float); nr/=np.linalg.norm(nr)+1e-9
    def f(T,sh,u,q,t):
        key=('cl_'+name,0)
        if key not in T.P.t.o:
            e=things.empty('th_cl_'+name); cs=c if isinstance(c,(tuple,list)) else (c,); p=Part('cl_'+name,e,[T.P.t.mat(k) for k in cs]); p.root=e; T.P.t.o[key]=p; p.cs=len(cs)
        p=T.P.t.o[key]; U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m)); gust=wind*(.75+.35*math.sin(t*1.3+seed)+.18*math.sin(t*3.1+seed*2)); a=V*(1-(V**4)*.9 if pin else 1); ph=7.*V+3.2*U*L/3.-t*5.2*(.6+.4*wind)+seed; out=gust*lift*h*a**1.5+.10*h*wind*a*np.sin(ph)+.05*h*a*np.sin(2.3*ph+U*5); drop=np.sqrt(np.maximum(.05,1-np.clip(gust*lift*a**.5*1.0,0,.93)**2)); fold=.05*L*np.sin(U*L*2.6+seed)*(.5+.5*V)
        G=P+U[...,None]*w+nr*(out+fold)[...,None]+np.array([0,0,-1.])*(V*h*drop)[...,None]
        k=p.cs; 
        if k==1: p.set([(sheet(G,th),0,None,.6)])
        else: s=np.linspace(0,m-1,k+1).round().astype(int); p.set([(sheet(G[s[i]:s[i+1]+1],th),i,None,.6) for i in range(k)])
        p.o.hide_render=False
    return f
def flag(p,h,l,c,wind=1.,ang=0.,seed=0.):
    """on a pole: p = top of the hoist"""
    d=np.array([C(ang),S(ang),0.])
    def f(T,sh,u,q,t):
        key=('cl_fl%s%.1f%.1f'%(c if isinstance(c,str) else c[0],*p[:2]),0); cs=c if isinstance(c,(tuple,list)) else (c,)
        if key not in T.P.t.o: e=things.empty('th_'+key[0]); a=Part(key[0],e,[T.P.t.mat(k) for k in cs]); a.root=e; T.P.t.o[key]=a
        a=T.P.t.o[key]; n,m=15,3*len(cs)+1; U,V=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m)); ph=U*7.5-t*6.*(.5+.5*wind)+seed; sag=(1-min(1,wind*.9))*l*U**1.5*.8; nr=np.array([-d[1],d[0],0.]); G=np.array(p,float)+U[...,None]*d*l*(.96-.05*np.sin(ph)[...,None])+nr*(.16*l*U*np.sin(ph+V*.8))[...,None]+np.array([0,0,-1.])*(V*h+sag+.05*l*U*np.sin(ph*.7))[...,None]
        s=np.linspace(0,m-1,len(cs)+1).round().astype(int); a.set([(sheet(G[s[i]:s[i+1]+1],.035),i,None,.5) for i in range(len(cs))]); a.o.hide_render=False
    return f

# ------------------------------------------------------------------ small things of this place
COL.update(mhead='#C8402F',mstick='#E8CFA0',mbox='#2F6FB0',mbox2='#F2C23C',gull='#FBFBFD',gullg='#AEB6C4',gullb='#F0A030')
def match_(): return [rod([(0,0,-.22),(0,0,.40)],.026,'mstick',.45,8),(blob((0,0,.42),(.05,.05,.075),None,10,12),'mhead',None,.4)]
def matchbox(): return [box((.62,.40,.17),(0,0,0),'mbox',b=.03,ex=8,ol=.7),box((.50,.415,.10),(0,0,0),'mbox2',b=.02,ex=8,ol=.2),box((.56,.02,.12),(0,-.205,0),'deckd',b=.01,ex=8,ol=.1)]
def lantern_(): return [lathe([(.02,0),(.42,0),(.44,.10),(.34,.18)],'iron2',m=26,ol=.8),lathe([(.30,.18),(.37,.55),(.30,.92)],'lampy',m=24,ol=.6),lathe([(.40,.92),(.42,1.0),(.20,1.22),(.10,1.30),(.02,1.31)],'iron2',m=26,ol=.8)]+[rod([(.38*C(a),.38*S(a),.12),(.41*C(a),.41*S(a),.98)],.022,'iron2',.3,6) for a in(.4,1.97,3.54,5.11)]+[rod([(-.40,0,.95),(-.36,0,1.55),(0,0,1.82),(.36,0,1.55),(.40,0,.95)],.028,'iron2',.4,7)]
def gull(up=0):
    """a gull that stands; up: wings a little open"""
    g=[(blob((0,0,1.05),(.62,.34,.36),rot(0,-.18,0),18,26),'gull',None,.8),(blob((.52,0,1.55),(.27,.24,.26),None,14,20),'gull',None,.8),(sweep(np.array([[.30,0,1.15],[.44,0,1.36],[.50,0,1.52]]),[.24,.19,.18],m=14),'gull',None,.5),(sweep(np.array([[.74,0,1.55],[.92,0,1.52],[1.02,0,1.44]]),[.075,.06,.02],m=10),'gullb',None,.5)]
    for s in(-1,1): g+=[(blob((-.12,s*(.30+.10*up),1.12+.12*up),(.62,.09,.26),rot(s*.12,-.12,s*.10*up),14,20),'gullg',None,.6),(blob((-.72,s*.20,1.02),(.24,.05,.09),None,8,12),'ink2' if 0 else 'black',None,.3),(blob((.66,s*.16,1.62),(.045,.03,.055),None,8,10),'black',None,.05),rod([(.02,s*.14,.78),(.04,s*.14,.10)],.035,'gullb',.4,7),(blob((.12,s*.14,.05),(.17,.10,.04),None,6,12),'gullb',None,.4)]
    return g
BUILD.update(match=match_,matchbox=matchbox,lantern=lantern_,gull0=gull,gull1=lambda:gull(1))
hands.G('match',p=(0,.03,-.06),n=(0,-1,0),th=(0,.25,1),z=-.68,d=.18,use=(1,1,.6,.5),start=.4); hands.G('matchbox',p=(0,.0,-.085),n=(0,0,1),th=(1,0,0),z=-.42,d=.02); hands.G('lantern',p=(0,0,1.80),n=(0,0,-1),th=(0,-1,0),z=-.38)
def gulls(L,seed=1):
    """standing gulls look about; L: [(x,y,z,direction)]"""
    def f(T,sh,u,q,t):
        for i,(x,y,z,r) in enumerate(L): h=math.sin(t*.9+i*2.1); T.P.t.put('gull1' if math.sin(t*1.7+i*3)>.86 else 'gull0',Matrix.Translation((x,y,z+.05*max(0,math.sin(t*2.3+i))))@Matrix.Rotation(r+.35*(1 if h>.3 else -1 if h<-.3 else 0),4,'Z'),1.)
    return f
def lit(n='match',s=1.,on=lambda q,t:1.,wind=0.,head=(0,0,.46),glow=1.,ember=1):
    """the fire of a match or a lantern in somebody's hand"""
    def f(T,sh,u,q,t):
        import fx
        if n not in T.P.t.at or n not in {k for k in T.P.t.i}: return
        M,sz=T.P.t.at[n]; k=on(q,t); P=M@(Vector(head)*sz)
        if k>0:
            fx.flame(T,(P.x+wind*.10*math.sin(t*19),P.y,P.z+.30*s*k),.34*s*k*(1+.12*math.sin(t*23)),2.); T.glows.append((tuple(P),(.95*k*glow,.50*k*glow,.16*k*glow),2.6*s))
        elif ember:
            q0=next((j/40 for j in range(int(q*40),-1,-1) if on(j/40,t)>0),None)
            if q0 is not None:
                a=(q-q0)*(sh['t1']-sh['t0'])
                for i in range(7): v=a-i*.10; (0<v<1.6) and fx.puff(T,(P.x+.18*math.sin(v*4+i),P.y,P.z+.1+1.1*v),.07+.28*v,'#B8B4BC',.55*(1-v/1.6),i,i)
    return f
def beacon(o,on=lambda q,t:1.,v=.55,n=2,ph=0.,a=.055,i=1.,c=(1.,.88,.58),tilt=-.02):
    """the great light turns over the sea"""
    def f(T,sh,u,q,t):
        k=on(q,t)
        if k<=.01: return
        for j in range(n): g=ph+u*v+j*6.2832/n; T.beams.append(dict(o=o,d=(math.cos(g),math.sin(g),tilt),a=a,c=c,i=i*k,fall=.004))
        T.glows.append((o,(1.*k,.80*k,.42*k),5.5))
    return f

# ------------------------------------------------------------------ the town's cars, seen close
def tyre2(r=1.05,w=.55,hub='chrome'):
    """road wheel: grooves, steel rim with slots, hub cap, nuts, valve"""
    g=[(sweep(np.array([[0,-w/2,0],[0,-w/2+.09,0],[0,w/2-.09,0],[0,w/2,0]]),[r*.90,r,r,r*.90],m=40,side=(1,0,0),cap=(0,0)),'rubber',None,.9)]+[ring3((0,y,0),r*.995,.022,'y',40,'rubber2',.0,5) for y in(-.10,.10)]
    for i in range(30): a=i/30*TAU; M=np.array([[C(a),0,-S(a)],[0,1,0],[S(a),0,C(a)]]).T; g.append((np.asarray(bx3((r*.99,0,0),(.05,w*.72,.05),.01))@M,'rubber2',None,.0))
    for s in(-1,1):
        y=s*w/2; g+=[ring3((0,y+s*.01,0),r*.72,.035,'y',36,'rubber2',.0,6),(sweep(np.array([[0,y-s*.04,0],[0,y+s*.03,0]]),r*.63,m=34,side=(1,0,0),cap=(.1,.1)),'grey',None,.5),ring3((0,y+s*.03,0),r*.61,.045,'y',34,hub,.4,8),(sweep(np.array([[0,y,0],[0,y+s*.10,0],[0,y+s*.15,0]]),[r*.33,r*.30,r*.16],m=24,side=(1,0,0),cap=(.1,.1)),hub,None,.5)]
        g+=[(blob((r*.475*C(a),y+s*.045,r*.475*S(a)),(.105,.02,.075),rot(0,-a,0),6,10),'rubber',None,.05) for a in np.arange(10)*TAU/10]+[bolt((r*.23*C(a),y+s*.10,r*.23*S(a)),.045) for a in np.arange(5)*TAU/5]
    return g
def loaf(P,w,k,bev=.2,ol=1.,lean=0.,z0=0.,sub=3):
    """a body from its side view: outline P (x,z), half as wide as 2w, edges rounded by bev, sides that lean in with the height"""
    P=np.array(P,float); Q=[]
    for a,b in zip(P,np.roll(P,-1,0)): Q+=[a+(b-a)*t for t in np.linspace(0,1,sub+1)[:-1]]
    Q=np.array(Q)
    for _ in range(1): Q=.5*Q+.25*(np.roll(Q,1,0)+np.roll(Q,-1,0))
    t=np.roll(Q,-1,0)-np.roll(Q,1,0); nr=np.stack([t[:,1],-t[:,0]],1); nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9; c=Q.mean(0); nr*=np.sign((nr*(Q-c)).sum()) or 1; G=[]
    for y,o in((-w,None),(-w,bev),(-w+bev*.3,bev*.3),(-w+bev,0.),(0,0.),(w-bev,0.),(w-bev*.3,bev*.3),(w,bev),(w,None)): R_=(c+(Q-c)*.02) if o is None else Q-nr*o; yy=y*(1-lean*np.clip(R_[:,1]-z0,0,9)); G.append(np.stack([R_[:,0],yy,R_[:,1]],1))
    return (np.array(G),k,None,ol)
def sedan(body='red',L=11.):
    """a small town car made of real panels: doors, chrome, grille, lamps, wipers, seats, a wheel to steer with"""
    D_='black'; B=lambda c_,s,k,b=.04,ol=.5:(bx3(c_,s,b),k,None,ol); ln=lambda P,w=.022,k='black',ol=0.:(sweep(np.array(P,float),w,m=6,side=(0,1,0)),k,None,ol)
    g=[loaf([(-5.15,1.05),(-5.48,1.35),(-5.50,2.55),(-5.15,3.02),(-3.7,3.22),(2.3,3.22),(4.5,2.98),(5.25,2.66),(5.50,2.20),(5.46,1.30),(5.15,1.05)],2.36,body,.24,1.25),loaf([(-3.42,4.80),(-3.25,5.02),(-2.70,5.20),(.40,5.27),(1.05,5.06),(1.24,4.86),(.9,4.92),(-3.0,4.90)],2.12,body,.12,1.0,.075,3.1),B((0,0,1.02),(8.6,3.9,.22),'black',.05,.3)]
    lean=lambda z:1-.075*max(0,z-3.1)
    for s in(-1,1):
        Y=s*2.375; W_=lambda z:s*(2.12*lean(z)+.015)
        for q in(((-3.62,3.40),(-2.98,4.72),(-2.55,4.86),(-1.45,4.90),(-1.45,3.40)),((-1.22,3.40),(-1.22,4.90),(.35,4.92),(.95,4.72),(2.02,3.40))):      # glass with a chrome frame
            n=7; a=np.array(q); top=a[1:-1]; T_=np.array([[np.interp(t,np.linspace(0,1,len(top)),top[:,0]),np.interp(t,np.linspace(0,1,len(top)),top[:,1])] for t in np.linspace(0,1,n)]); Bt=np.stack([np.linspace(a[0,0],a[-1,0],n),np.full(n,3.40)],1); x0_=a[0,0]*.62+a[-1,0]*.38; g+=[(sheet(np.stack([np.array([[x0_+o_,W_(3.5),3.5],[x0_+o_+w_,W_(3.5),3.5]]),np.array([[x0_+o_+.62,W_(4.75),4.75],[x0_+o_+w_+.62,W_(4.75),4.75]])]),.012),'glassl',None,.0) for o_,w_ in((-.05,.26),(.36,.09))]; R_=np.concatenate([a,a[:1]]); g.append(ln([(x,W_(z)+s*.02,z) for x,z in R_],.045,'chrome',.25))
        g+=[rod([(2.62,s*2.10,3.16),(1.22,s*1.84,5.0)],.11,body,.7),rod([(-1.33,s*2.10,3.16),(-1.33,s*1.86,5.05)],.12,body,.7),(sweep(np.array([[-4.02,s*2.06,3.16],[-3.62,s*1.98,4.1],[-3.22,s*1.85,4.95]]),[.20,.16,.14],[.10,.10,.10],10,side=(1,0,0)),body,None,.7)]
        for a,b in((-3.05,-1.36),(-1.30,2.12)): g+=[ln([(a,Y,3.16),(a,Y,1.62),(a+.22,Y,1.22),(b-.22,Y,1.22),(b,Y,1.62),(b,Y,3.16)])]
        for hx_ in(-2.62,-.72): g+=[(blob((hx_,Y,2.72),(.36,.02,.14),None,6,14),'black',None,.0),B((hx_,Y+s*.07,2.74),(.52,.09,.11),'chrome',.04,.4),(blob((hx_+.42,Y,2.60),(.045,.03,.045),None,6,8),'chrome',None,.0)]
        g+=[ln([(-5.05,Y,2.22),(5.05,Y,2.22)],.05,'chrome',.25),ln([(-2.1,Y,1.10),(2.1,Y,1.10)],.07,'chrome',.25)]
        for ax in(3.3,-3.3):
            A=np.linspace(-.05,math.pi+.05,17); g+=[(sweep(np.array([[ax,s*1.9,1.02],[ax,s*2.385,1.02]]),1.20,m=34,side=(1,0,0),cap=(.03,.03)),'rubber',None,.0),(sweep(np.stack([ax+1.25*np.cos(A),np.full(17,s*2.40),1.02+1.25*np.sin(A)],1),.09,m=8,side=(0,1,0)),body,None,.6)]
        g+=[(sweep(np.array([[1.80,s*2.10,3.38],[1.95,s*2.55,3.52]]),.05,m=8),'chrome',None,.3),(blob((1.98,s*2.78,3.62),(.16,.32,.25),None,12,18),body,None,.7),(blob((1.86,s*2.78,3.62),(.06,.25,.19),None,10,16),'glassb',None,.2)]
        g+=[(sweep(np.array([[5.34,s*1.62,2.12],[5.60,s*1.62,2.12]]),.47,m=28,side=(0,1,0),cap=(.15,.1)),body,None,.7),ring3((5.60,s*1.62,2.12),.43,.065,'x',28,'chrome',.4),(blob((5.58,s*1.62,2.12),(.13,.37,.37),None,12,22),'glow',None,.3),(blob((5.69,s*1.62+.12,2.25),(.03,.08,.10),None,6,8),'white',None,.0),ln([(5.71,s*1.62-.30,2.12),(5.71,s*1.62+.30,2.12)],.012,'grey'),(blob((5.46,s*2.14,1.62),(.12,.17,.13),None,8,12),'amber',None,.4)]
        g+=[B((-5.52,s*1.80,2.10),(.07,.52,.95),'chrome',.05,.4),B((-5.55,s*1.80,2.32),(.06,.42,.42),'redl',.04,.2),B((-5.55,s*1.80,1.88),(.06,.42,.18),'amber',.03,.1),B((-5.55,s*1.80,1.70),(.06,.42,.10),'white',.02,.1)]
        g+=[ln([(4.55,s*1.70,2.99),(3.1,s*1.85,3.17),(2.3,s*1.9,3.24)]),ln([(4.55,s*1.70,2.99),(5.0,s*1.55,2.80)])]
    # windscreens, wipers
    g+=[panel([(2.52,y_,3.42),(2.52,y_+w_,3.42),(1.40,y_+w_+.55,4.84),(1.40,y_+.55,4.84)],.012,'glassl',.0) for y_,w_ in((-1.35,.42),(-.72,.14),(.55,.30))]+[ln([(2.62,-1.95,3.27),(2.62,1.95,3.27),(1.26,1.75,5.0),(1.26,-1.75,5.0),(2.62,-1.95,3.27)],.055,'chrome',.25),panel([(-4.08,1.1,3.42),(-4.08,.65,3.42),(-3.44,.15,4.62),(-3.44,.60,4.62)],.012,'glassl',.0),ln([(-4.14,-1.9,3.29),(-4.14,1.9,3.29),(-3.36,1.72,4.76),(-3.36,-1.72,4.76),(-4.14,-1.9,3.29)],.055,'chrome',.25)]
    for y in(-1.15,.35): g+=[rod([(2.72,y,3.30),(2.10,y+.72,4.12)],.024,'rubber',.05,6),rod([(2.50,y+.10,3.60),(1.62,y+.92,4.66)],.020,'rubber',.05,5),bolt((2.74,y,3.31),.05)]
    # grille, badge, bumpers with horns, plates, boot
    g+=[loaf([(5.44,1.45),(5.44,2.52),(5.60,2.44),(5.60,1.50)],1.02,'chrome',.10,.6),B((5.605,0,1.98),(.04,1.82,.80),'black',.02,.0)]+[B((5.635,0,1.68+.12*i),(.03,1.80,.042),'chrome',.01,.0) for i in range(6)]+[B((5.64,0,1.98),(.035,.05,.80),'chrome',.01,.0),(blob((5.30,0,2.76),(.12,.09,.13),None,10,14),'chrome',None,.3),(blob((5.36,0,2.77),(.07,.05,.07),None,8,10),'redl',None,.0),ln([(3.0,0,3.235),(5.05,0,2.86)],.045,'chrome',.2)]
    for X,s in((5.78,1),(-5.72,-1)): g+=[(sweep(np.array([[X-.42*s,-2.45,1.22],[X-.08*s,-2.15,1.22],[X,-1.4,1.22],[X,1.4,1.22],[X-.08*s,2.15,1.22],[X-.42*s,2.45,1.22]]),.09,.17,10,side=(1,0,0)),'chrome',None,.7)]+[(blob((X+.07*s,y,1.30),(.11,.10,.28),None,10,12),'chrome',None,.4) for y in(-1.05,1.05)]; p=page(1.35,.38,'cplate','white',0,(0,0,0),th=.02); g.append((p[0]@rot(0,0,math.pi/2 if s>0 else -math.pi/2).T+np.array([X+.13*s,0,1.24]),*p[1:]))
    g+=[ln([(-5.0,-1.85,3.06),(-4.2,-1.85,3.20),(-4.2,1.85,3.20),(-5.0,1.85,3.06)]),ln([(-5.05,-1.9,3.02),(-5.53,-1.55,2.45),(-5.54,-1.40,1.60),(-5.54,1.40,1.60),(-5.53,1.55,2.45),(-5.05,1.9,3.02)]),B((-5.60,0,2.40),(.10,.60,.10),'chrome',.04,.3),rod([(-5.2,-1.45,.88),(-5.95,-1.45,.86)],.10,'chrome',.5),rod([(-2.6,0,5.2),(-3.0,.05,6.9)],.018,'rubber',.1,5)]
    # inside
    g+=[B((x,y,3.25),(.36,1.35,1.75),'seatb',.14,.6) for x in(-2.35,-.55) for y in(-.95,.95)]+[(blob((x,y,4.28),(.13,.38,.20),None,10,14),'seatd',None,.5) for x in(-2.35,-.55) for y in(-.95,.95)]+[B((1.95,0,3.22),(.55,3.5,.32),'black',.08,.3),(np.asarray(ring3((0,0,0),.44,.05,'x',22,'rubber',.4,8)[0])@rot(0,-.5,0).T+np.array([1.30,-.92,3.62]),'rubber',None,.4)]
    return g
def _cplate():
    from PIL import Image as PI,ImageDraw; import sets
    im=PI.new('RGB',(500,144),(250,248,240)); d=ImageDraw.Draw(im); d.rounded_rectangle((4,4,495,139),12,outline=(34,38,54),width=7); f=sets.FT('latin',92); t='KP 2041'; d.text((250-d.textlength(t,font=f)/2,20),t,font=f,fill=(34,38,54)); return im
TEX.update(cplate=lambda:_pil(_cplate())); COL.update(cplate='#FAF8F0',glassl='#DFF2F8')
for _i,_c in enumerate(('red','teal','autoy','cream','lav2')): BUILD['car%d'%(_i+1)]=(lambda c:(lambda:sedan(c)+moving.driver(-.35,-.92,3.05,('hairk','hairk','orange','hairk','hairk')[('red','teal','autoy','cream','lav2').index(c)],('blue','cream','teal2','redl','blue')[('red','teal','autoy','cream','lav2').index(c)],.72)))(_c)
BUILD['wheel_car']=lambda:tyre2(moving.WH_R['car'][0],moving.WH_R['car'][1]+.12)
def put(T,n,x,y,r,dist,z=0.,t=0.,s=1.,bump=1):
    """every vehicle rocks on its springs: the body rises, dips and leans; the wheels stay on the road"""
    k=moving.kind(n); a=dist*.42; b=(.05*S(a)+.035*S(a*2.7+1))*bump*(1 if k in('car','auto','bus') else .5); pit=(.010*S(a*1.3+.5)+.006*S(a*3.1))*bump; rol=.010*S(a*.9+2)*bump
    T.P.t.put(n,Matrix.Translation((x,y,z+b))@Matrix.Rotation(r,4,'Z')@Matrix.Rotation(pit+.004*S(t*31),4,'Y')@Matrix.Rotation(rol,4,'X'),s)
    for (wx,wy,wr,ww) in moving.WH.get(k,()): T.P.t.put('wheel_'+k,Matrix.Translation((x,y,z))@Matrix.Rotation(r,4,'Z')@Matrix.Translation((wx*s,wy*s,wr*s))@Matrix.Rotation(dist/(wr*s),4,'Y'),s)
moving.put=put
