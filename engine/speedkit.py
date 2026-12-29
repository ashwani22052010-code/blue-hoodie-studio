"""Things of 'speed', free for every later film.
express_(x or f(q,t), y, n=5)  a fast red train, nose to +x: engine 30 long, coaches 27 with people behind the glass; sbus_(…) a detailed yellow school bus with children at the windows
bolt_(who, path, q0, dur, hide=)   somebody becomes a streak of blue light: points of a path, from q0 for dur seconds; he is not seen before the end / after the start as told by hide
orbit_(…)  laps round something that moves     wind_(…)  lines of wind beside somebody who runs     sparks_ at the shoes
the speed watch: on=['watch'] and spd=(number,share of the dial) or [(q,(number,share)),…] in the cast
things: giftb giftl (box and lid) sflag (starter's flag) medalc medalb (chocolate medal, bitten) tapel taper"""
import math,numpy as np,cairo
from things import *
import things,toon,people,fx,animals,hands
from things import bx3,_pil
from mathutils import Matrix,Euler,Vector
from PIL import Image as PI_M,ImageDraw as ID
import moving
S,C,PI=math.sin,math.cos,math.pi
from sets import FT
from animals import live

COL.update(exr='#D8323C',exr2='#A81F30',exw='#F7F4EC',exg='#E8B03A',exd='#2A3142',exk='#23232E',exs='#6B7488',exl='#FFF3C8',exb='#26344E',bsy='#FFBE1E',bsy2='#E89E10',bsk='#23232E',bsw='#BFE0EC',bsr='#D9352C',bsl='#FFF3C8',bss='#AEB6C6',gfb='#8E5AC8',gfb2='#7446AE',gfr='#FFC93B',flw='#FBFBFD',flk='#20202A',cho='#6A3A22',cho2='#8A5232',gld='#F2B632',gld2='#D9921E',rbr='#D8303A',rbb='#2F6FB0',tap='#E2453C',tapw='#FFFFFF')
# ---------------------------------------------------------------- the express
def _sec(xs,hw,zt,zb,ex=3.6):
    """a body along x: half width, roof, floor at the places xs -> f(x,a,g): a=0 roof, +-pi/2 sides"""
    def f(x,a,g=0.):
        x,a=np.broadcast_arrays(np.asarray(x,float),np.asarray(a,float)); w=np.interp(x,xs,hw)+g; t=np.interp(x,xs,zt)+g; b=np.interp(x,xs,zb)-g; s,c=np.sin(a),np.cos(a); k=2/ex; return np.stack([x,w*np.sign(s)*np.abs(s)**k,(t+b)/2+(t-b)/2*np.sign(c)*np.abs(c)**k],-1)
    return f
def smx(x): x=np.asarray(x,float); return x
_nx=np.linspace(0,1,13)
LX=np.concatenate([[-14.8,-14.6],np.linspace(-14,4,10),4+11*_nx[1:]]); LW=np.concatenate([[3.55,3.8],np.full(10,3.85),3.85*np.sqrt(np.clip(1-(_nx[1:]*.985)**2.6,0,1))+.12]); LT=np.concatenate([[10.4,10.7],np.full(10,10.8),3.1+7.7*np.sqrt(np.clip(1-(_nx[1:]*.99)**1.9,0,1))]); LB=np.concatenate([[1.5,1.3],np.full(10,1.3),1.3+.5*_nx[1:]**3])
LOC=_sec(LX,LW,LT,LB); CX=np.array([-13.4,-13.2,-12.8,12.8,13.2,13.4]); COA=_sec(CX,[3.5,3.8,3.85,3.85,3.8,3.5],[10.4,10.7,10.8,10.8,10.7,10.4],[1.5,1.35,1.3,1.3,1.35,1.5])
def strip(f,x0,x1,a0,a1,k,g=.03,n=26,m=7,ol=0.,th=.02):
    """a painted band on the body"""
    X,A=np.meshgrid(np.linspace(x0,x1,n),np.linspace(a0,a1,m),indexing='ij'); return (sheet(f(X,A,g),th),k,None,ol)
def az(z,zt=10.8,zb=1.3,ex=3.6):
    """the angle on the straight part of the body where the side is z high"""
    c=(z-(zt+zb)/2)/((zt-zb)/2); return math.acos(np.sign(c)*abs(c)**(ex/2))
def bogie(x): 
    g=[box((5.4,4.6,.8),(x,0,1.15),'exk',b=.1)]
    for dx in(-1.7,1.7):
        for s in(-1,1): g+=[(sweep(np.array([[x+dx,s*2.0,1.12],[x+dx,s*2.45,1.12]]),1.08,m=28,side=(1,0,0),cap=(.12,.12)),'exs',None,.8),(sweep(np.array([[x+dx,s*2.45,1.12],[x+dx,s*2.6,1.12]]),.42,m=16,side=(1,0,0),cap=(.12,.12)),'exk',None,.5)]
    return g
def exloco():
    a=np.linspace(-PI,PI,57)[:-1]; xs=np.concatenate([np.linspace(-14.8,4,12),4+11*np.linspace(0,1,20)[1:]]); G=LOC(xs[:,None],a[None]); c0=G[0].mean(0); c1=G[-1].mean(0); G=np.concatenate([(c0+(G[0]-c0)*.02)[None],G,(c1+(G[-1]-c1)*.02)[None]]); g=[(G,'exr',None,1.5)]
    for s in(-1,1):
        hi,lo=az(5.0),az(3.6); g+=[strip(LOC,-14.4,12.6,s*lo,s*hi,'exw',.05,34),strip(LOC,-14.4,13.4,s*az(3.35),s*az(3.05),'exg',.06,34)]
        g+=[strip(LOC,2.2,5.4,s*az(9.2),s*az(6.0),'exd',.07,9,ol=.7),strip(LOC,-1.6,1.2,s*az(9.2),s*az(6.0),'exd',.07,9,ol=.7)]      # the driver's windows
        g+=[strip(LOC,-9.6-i*1.,-9.1-i*1.,s*az(8.6),s*az(6.4),'exr2',.05,4,ol=.4) for i in range(5)]; g.append((blob((14.35,s*1.55,4.1),(.42,.52,.40),None,14,20),'exl',None,.8)); g.append((blob((14.7,s*.55,3.1),(.22,.30,.24),None,10,16),'exl',None,.6))
    g+=[strip(LOC,8.2,11.9,-1.02,1.02,'exd',.07,16,21,.9),strip(LOC,8.0,12.1,-.03,.03,'exr2',.10,16,3,.3)]
    g+=[box((2.4,5.4,1.3),(13.0,0,1.0),'exk',b=.2,ex=6),box((26,5.6,.6),(-1.5,0,1.5),'exk',b=.1),box((6,2.6,.5),(-6,0,11.0),'exs',b=.12,ol=.8)]+bogie(8)+bogie(-9)
    for q in(-1,1): g+=[rod([(-8,q*1.0,11.2),(-5.2,q*1.0,12.7),(-7.6,q*1.0,14.0)],.09,'exk',.6)]
    return g+[rod([(-7.6,-1.7,14.05),(-7.6,1.7,14.05)],.10,'exk',.6)]
def _facesrow(n,w=300,h=330,seed=1,bg=(250,226,170),wild=False):
    """windows with people behind the glass"""
    import random; r=random.Random(seed); im=PI_M.new('RGB',(n*w,h),bg); d=ID.Draw(im); ink=(34,22,66)
    for i in range(n):
        x=i*w+w//2; k=r.random(); d.rectangle((i*w,h-70,i*w+w,h),fill=r.choice([(120,84,150),(70,120,150),(190,90,80)]))
        for j in range(1 if k<.45 else 2):
            hx_=x+(0 if k<.45 else (-62,62)[j])+r.randrange(-10,10); y=h-150+r.randrange(-12,12); R_=64; col=r.choice([(36,34,46),(74,46,34),(150,120,60),(36,34,46),(190,190,198)]); top=r.choice([(214,72,64),(64,120,184),(240,178,60),(84,160,96),(140,96,170)]); d.rounded_rectangle((hx_-52,y+44,hx_+52,h+40),30,fill=top,outline=ink,width=6); d.ellipse((hx_-R_,y-R_,hx_+R_,y+R_),fill=(253,250,255),outline=ink,width=6); d.chord((hx_-R_-3,y-R_-8,hx_+R_+3,y+R_-4),182,358,fill=col,outline=ink,width=5)
            if wild: [ (d.ellipse((hx_+q*24-15,y-8,hx_+q*24+15,y+24),fill=(255,255,255),outline=ink,width=4),d.ellipse((hx_+q*24-5,y+2,hx_+q*24+5,y+14),fill=ink)) for q in(-1,1)]; d.ellipse((hx_-13,y+28,hx_+13,y+54),fill=(96,30,40),outline=ink,width=4)
            else: [d.ellipse((hx_+q*20-6,y,hx_+q*20+6,y+20),fill=ink) for q in(-1,1)]; d.arc((hx_-18,y+12,hx_+18,y+42),20,160,fill=ink,width=5)
        d.polygon([(i*w+20,0),(i*w+80,0),(i*w+10,h),(i*w-40,h)],fill=tuple(min(255,v+14) for v in bg)) if 0 else None
    return im
TEX.update(exwin=lambda:_pil(_facesrow(7,330,300,4)),exwin2=lambda:_pil(_facesrow(7,330,300,9)),buswin=lambda:_pil(_facesrow(6,300,330,12,(196,226,238),True)),stops=lambda:_pil(_sign('STOP',(217,53,44),(255,255,255),420,170,150)),busign=lambda:_pil(_sign('SCHOOL BUS',(255,190,30),(30,28,40)))); COL.update(exwin='#F7E2AA',exwin2='#F7E2AA',buswin='#C4E2EE',busign='#FFBE1E',stops='#D9352C')
def _sign(t,bg,fg,w=900,h=170,s=140): im=PI_M.new('RGB',(w,h),bg); ID.Draw(im).text((w//2,h//2),t,font=FT('latin',s),fill=fg,anchor='mm'); return im
def excoach(v=0):
    a=np.linspace(-PI,PI,57)[:-1]; xs=np.array([-13.4,-13.2,-12.8,-8,-3,3,8,12.8,13.2,13.4]); G=COA(xs[:,None],a[None]); G=np.concatenate([(G[0].mean(0)+(G[0]-G[0].mean(0))*.02)[None],G,(G[-1].mean(0)+(G[-1]-G[-1].mean(0))*.02)[None]]); g=[(G,'exr',None,1.5)]
    for s in(-1,1):
        g+=[strip(COA,-13.1,13.1,s*az(5.0),s*az(3.6),'exw',.05,12),strip(COA,-13.1,13.1,s*az(3.35),s*az(3.05),'exg',.06,12),box((20.6,.16,2.9),(0,s*3.84,7.4),'exk',b=.05,ex=9,ol=.6)]; p=page(19.8,2.55,'exwin2' if (v+(s>0))%2 else 'exwin','exk',0,(0,-3.95,7.4),th=.02); g.append((p[0]@(I3 if s<0 else rot(0,0,PI)).T,*p[1:])); g+=[box((.34,.10,2.6),(-9.9+i*2.829,s*3.98,7.4),'exr',b=.03,ol=.35) for i in range(8)]
        g+=[box((1.9,.14,6.2),(q*11.7,s*3.86,5.2),'exw',b=.05,ex=9,ol=.6) for q in(-1,1)]+[box((1.1,.16,2.2),(q*11.7,s*3.90,6.8),'exd',b=.05,ol=.4) for q in(-1,1)]
    return g+[box((25,5.6,.6),(0,0,1.5),'exk',b=.1),box((7,3.0,.55),(-3,0,11.0),'exs',b=.12,ol=.7),box((.9,3.0,7.2),(13.7,0,5.6),'exk',b=.1,ol=.5)]+bogie(8.6)+bogie(-8.6)
BUILD.update(exloco=exloco,excoach0=lambda:excoach(0),excoach1=lambda:excoach(1))
EXZ=.62
def express_(at,y=0.,n=5,z=EXZ,s=1.):
    """at: where the middle of the engine is, a number or f(q,t)"""
    def f(T,sh,u,q,t):
        x=at(q,t) if callable(at) else at; j=.035*S(t*31)*(1 if callable(at) else 0)
        for i in range(n+1): X=x-(0 if i==0 else 14.9+13.9+(i-1)*27.6)*s; T.P.t.put('exloco' if i==0 else 'excoach%d'%(i%2),Matrix.Translation((X,y,z+j*S(i*2.+t*9))),s)
    return f
# ---------------------------------------------------------------- the school bus
def sbusg():
    B=_sec([-12.2,-12.0,-11.5,7.6,8.1,8.4],[3.3,3.6,3.72,3.72,3.6,3.3],[10.9,11.4,11.6,11.6,11.4,10.9],[1.8,1.7,1.6,1.6,1.7,1.8],5.); a=np.linspace(-PI,PI,57)[:-1]; xs=np.array([-12.2,-12.0,-11.5,-6,0,5,7.6,8.1,8.4]); G=B(xs[:,None],a[None]); cl=lambda H:np.concatenate([(H[0].mean(0)+(H[0]-H[0].mean(0))*.02)[None],H,(H[-1].mean(0)+(H[-1]-H[-1].mean(0))*.02)[None]]); g=[(cl(G),'bsy',None,1.5)]
    H=_sec([8.0,8.6,11.6,12.6,12.9],[3.3,3.35,3.15,2.9,2.4],[6.4,6.35,5.9,5.2,4.4],[1.8,1.7,1.7,1.9,2.3],4.); xh=np.array([8.0,8.6,9.6,10.6,11.6,12.2,12.6,12.9]); g.append((cl(H(xh[:,None],a[None])),'bsy',None,1.4))
    for s in(-1,1):
        g+=[box((17.6,.14,3.1),(-2.2,s*3.70,8.3),'bsk',b=.06,ex=9,ol=.6)]; p=page(17.0,2.7,'buswin','bsk',0,(-2.2,-3.80,8.3),th=.02); g.append((p[0]@np.diag([1,1,1]).T if s<0 else (p[0]*[1,1,1]-[-2.2,0,0])@rot(0,0,PI).T+[-2.2,0,0],*p[1:])); g+=[box((.30,.10,2.8),(-10.7+i*2.833,s*3.84,8.3),'bsy',b=.03,ol=.35) for i in range(7)]
        g+=[box((19.4,.16,.34),(-2.0,s*3.74,z),'bsk',b=.05,ol=.4) for z in(5.9,4.7,3.0)]; g.append((blob((12.55,s*1.95,3.9),(.36,.56,.56),None,14,22),'bsl',None,.8)); g.append((blob((-12.1,s*2.6,4.6),(.2,.42,.42),None,12,18),'bsr',None,.7)); g+=[(blob((8.3,s*q,10.9),(.26,.34,.30),None,10,16),k,None,.6) for q,k in((2.5,'bsr'),(1.6,'exg'))]
        g+=[rod([(9.0,s*3.2,6.4),(9.8,s*4.4,7.2),(9.8,s*4.5,8.6)],.09,'bsk',.6),box((.3,.9,1.5),(9.8,s*4.6,8.4),'bsk',b=.12,ol=.7)]
        for x in(9.8,-7.6): g+=[(sweep(np.array([[x,s*2.6,1.65],[x,s*3.62,1.65]]),2.0,m=34,side=(1,0,0),cap=(.1,.1)),'bsk',None,.5)]
    q=page(5.6,1.0,'busign','bsy',0,(0,0,0),th=.02); g.append((q[0]@rot(0,0,PI/2).T+[8.52,0,10.6],*q[1:])); g+=[box((.16,5.9,2.7),(8.42,0,8.2),'bsw',b=.06,ex=8,ol=.8),box((.2,.22,2.7),(8.50,0,8.2),'bsk',b=.04,ol=.3),box((.5,6.6,.9),(13.0,0,1.9),'bsk',b=.16),box((.5,6.9,.9),(-12.3,0,2.0),'bsk',b=.16),box((.16,2.3,1.7),(12.86,0,3.9),'bsk',b=.05)]+[box((.08,2.1,.14),(12.96,0,3.3+i*.4),'bss',b=.03,ol=.2) for i in range(4)]
    g+=[(blob((8.36,-1.5,7.6),(.10,.78,.80),None,14,22),'exw',None,.7)]
    # the arm with the stop sign
    a8=np.arange(9)/8*TAU+TAU/16; P8=lambda k,y:np.stack([4.9+k*np.cos(a8[:-1]),a8[:-1]*0+y,6.9+k*np.sin(a8[:-1])],1); g.append((np.stack([P8(.02,-3.98),P8(.95,-3.98),P8(.95,-3.84),P8(.02,-3.84)]),'bsr',None,.6)); q=page(1.35,.55,'stops','bsr',0,(4.9,-4.02,6.9),th=.01); g.append((*q[:3],0)); return g
def bwheel(): return [(sweep(np.array([[0,-.5,0],[0,.5,0]]),1.62,m=34,side=(1,0,0),cap=(.22,.22)),'bsk',None,.9)]+[(sweep(np.array([[0,s*.45,0],[0,s*.62,0]]),.92,m=26,side=(1,0,0),cap=(.15,.15)),'bss',None,.6) for s in(-1,1)]+[(blob((.52*C(b),s*.64,.52*S(b)),(.12,.06,.12),None,8,10),'bsk',None,.2) for b in np.arange(5)*TAU/5 for s in(-1,1)]
BUILD.update(sbus=sbusg,bwheel=bwheel)
def sbus_(at,y=-19.6,r=0.,z=0.):
    """at: x of the middle, a number or f(q,t)"""
    def f(T,sh,u,q,t):
        x=at(q,t) if callable(at) else at; M=Matrix.Translation((x,y,z+.05*abs(S(t*9))))@Matrix.Rotation(r,4,'Z'); T.P.t.put('sbus',M@Matrix.Rotation(.010*S(t*7),4,'X'),1.)
        for wx in(9.8,-7.6):
            for s in(-1,1): T.P.t.put('bwheel',M@Matrix.Translation((wx,s*3.25,1.62))@Matrix.Rotation((x if r==0 else -x)/1.62,4,'Y'),1.)
    return f
# ---------------------------------------------------------------- small things
def giftb(lid=0): 
    if lid: return [box((2.3,2.3,.62),(0,0,.0),'gfb2',b=.07),box((.42,2.34,.66),(0,0,0),'gfr',b=.03,ol=.4),box((2.34,.42,.66),(0,0,0),'gfr',b=.03,ol=.4)]+[(sweep(spl([(0,0,.30),(s*.45,-.05,.85),(s*1.0,0,.80),(s*.75,.05,.42),(0,0,.32)],22),.10,.22,10,side=(0,1,0)),'gfr',None,.7) for s in(-1,1)]+[(blob((0,0,.42),(.20,.20,.18),None,12,16),'gfr',None,.6)]
    return [box((2.1,2.1,1.5),(0,0,0),'gfb',b=.06),box((.42,2.13,1.52),(0,0,0),'gfr',b=.03,ol=.4),box((2.13,.42,1.52),(0,0,0),'gfr',b=.03,ol=.4)]
def giftw(): return giftb()+[(g[0]+[0,0,.92],*g[1:]) for g in giftb(1)]
def sflag():
    """a flag of black and white squares on a stick"""
    g=[rod([(0,0,-.75),(0,0,2.9)],.07,'wood2',.8,10)]; nx,nz=8,5; f=lambda u,v:np.array([.08+2.5*u,.22*np.sin(u*5.2)*u,2.85-1.65*v-.12*u*u])
    for i in range(nx):
        for j in range(nz): U,V=np.meshgrid(np.linspace(i/nx,(i+1)/nx,3),np.linspace(j/nz,(j+1)/nz,3)); g.append((sheet(np.stack([.08+2.5*U,.22*np.sin(U*5.2)*U,2.85-1.65*V-.12*U*U],-1),.03),'flk' if (i+j)%2 else 'flw',None,.35))
    return g
def medalc(bite=0):
    a=np.linspace(0,TAU,57)[:-1]; R_=np.full(56,.80)
    if bite: d=np.abs((a-.85+PI)%TAU-PI); R_=np.where(d<.62,.80-.42*np.sqrt(np.clip(1-(d/.62)**2,0,1))+.05*np.abs(np.sin(a*17)),R_)
    P=lambda k,y:np.stack([R_*k*np.cos(a),a*0+y,R_*k*np.sin(a)],1); g=[(np.stack([P(.02,-.11),P(.96,-.11),P(1.,-.07),P(1.,.07),P(.96,.11),P(.02,.11)]),'cho' if bite else 'gld',None,1.)]
    g+=[(np.stack([P(.02,s*.115),P(.80,s*.115),P(.82,s*.14),P(.02,s*.14)][::s]),'gld' if not bite else 'cho2',None,.3) for s in(-1,1)]
    if bite: g+=[(np.stack([P(.02,s*.15),P(.55,s*.15),P(.55,s*.16),P(.02,s*.16)][::s])*[.9,1,.9]-[.12,0,.12],'gld',None,.3) for s in(-1,1)]
    return g+[(sheet(np.array([[[q*.02-.10,-.02,.78],[q*.02+.10,-.02,.78]],[[q*.42-.13,.03,1.9],[q*.42+.13,.03,1.9]],[[q*.60-.13,.06,2.6],[q*.60+.13,.06,2.6]]],float),.04),'rbr' if q<0 else 'rbb',None,.7) for q in(-1,1)]+[ring_((0,0,.86),.12,.03,'gld2')]
def ring_(c,r,w,k): a=np.linspace(0,TAU,25); return (sweep(np.stack([c[0]+r*np.cos(a),a*0+c[1],c[2]+r*np.sin(a)],1),w,m=8,side=(0,1,0),cap=(0,0)),k,None,.4)
BUILD.update(giftb=giftb,giftl=lambda:giftb(1),giftw=giftw,sflag=sflag,medalc=medalc,medalb=lambda:medalc(1))
_G=hands.G; X_,Y_,Z_=(1,0,0),(0,1,0),(0,0,1)
_G('sflag',p=(0,.075,-.2),n=(0,-1,0),th=Z_,z=-.35); _G('giftw',p=(-1.05,0,-.1),n=X_,th=Z_,z=-.34); _G('giftw','other',p=(1.05,0,-.1),n=(-1,0,0),th=Z_,z=-.34); _G('giftb',p=(-1.05,0,-.1),n=X_,th=Z_,z=-.34); _G('giftb','other',p=(1.05,0,-.1),n=(-1,0,0),th=Z_,z=-.34); _G('newspaper',p=(-1.21,-.385,-.12),n=(.95,.32,0),th=(-.32,.95,0),z=-.30); _G('newspaper','other',p=(1.21,-.385,-.12),n=(-.95,.32,0),th=(.32,.95,0),z=-.30); _G('medalb',p=(-.55,.05,-.50),n=(.75,0,.66),th=(0,-1,0),z=-.42); _G('medalc',p=(-.55,.05,-.50),n=(.75,0,.66),th=(0,-1,0),z=-.42)
def tape_(x,y0=-9.,y1=9.,z=4.6,cut=None,t0=0.):
    """the ribbon at the finish; cut=y: torn there, both ends fly off since t0 seconds of the shot"""
    def f(T,sh,u,q,t):
        for s,(a,b) in ((0,(y0,y1)),) if cut is None else ((-1,(y0,cut)),(1,(y1,cut))):
            n=26; w=np.linspace(0,1,n); v=max(0.,u-t0) if s else 0.; fl_=math.exp(-v*.9); Y=a+(b-a)*w; X=x+(w*(1.2+2.6*fl_)+.35*np.sin(w*9-t*13)*w*(fl_+.25) if s else .25*np.sin(w*7+t*3)*np.sin(w*PI)); Z=z-(3.4*(1-fl_)*w**1.5 if s else .25*np.sin(w*PI))+(.30*np.sin(w*11-t*11)*w if s else 0)
            live(T,'tape%d'%s,[(sheet(np.stack([np.stack([X,Y,Z+dz],-1) for dz in(-.24,.24)]),.03),'tap',None,.8)],Matrix.Identity(4))
    return f
# ---------------------------------------------------------------- speed that can be seen
BL=('#2E7BFF','#58C8FF','#E8FBFF'); COL.update(wa='#1F6BFF',wb='#4FC4FF',wc='#EAFBFF')
def ribbon(P,r,k,flat=1.): return (sweep(P,r,r*flat,m=10),k,None,0)
def streak(T,P,w=1.,a=1.,z=3.6,t=0.,ground=None,key='wisp'):
    """a tail of light along the points P (the last one is the head): solid bands of colour, a glow round them, dust below"""
    P=np.asarray(P,float); n=len(P)
    if n<4: return
    k=np.linspace(0,1,n); sh_=np.sin(np.clip(k*1.02,0,1)*PI*.5)**1.1*np.where(k>.94,np.sqrt(np.clip((1-k)/.06,0,1)),1)+.004; d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; sd=np.cross(d,[0,0,1.]); sd/=np.linalg.norm(sd,axis=1,keepdims=True)+1e-9; g=[]
    for j,(dz,ds,r_,k_) in enumerate(((0,0,1.15,'wa'),(1.5,.35,.42,'wb'),(-1.6,-.3,.36,'wb'),(.7,-.5,.30,'wc'),(-.7,.5,.26,'wc'),(2.6,0,.20,'wa'),(-2.7,0,.18,'wa'))):
        w_=np.array([0,0,1.])*(dz+.16*np.sin(k*17+j*2-t*40)[:,None])+sd*(ds*np.ones(n)+.18*np.sin(k*13+j-t*31))[:,None]; g.append(ribbon(P+w_*w,r_*w*sh_*.62,k_))
    live(T,key,g,Matrix.Identity(4))
    for i in range(0,n,max(1,n//34)): fx.ember(T,tuple(P[i]),(.9+1.5*k[i])*w,BL[1],.15*a*k[i])
    fx.ember(T,tuple(P[-1]),2.2*w,BL[2],.60*a); T.glows.append((tuple(P[-1]),(.12,.28,.55),4.5*w))
    if ground:
        for i in range(0,n,max(1,n//22)): fx.puff(T,(P[i][0]+.8*S(i*7.),P[i][1]+.9*S(i*3.7),P[i][2]-z+.5+1.0*(1-k[i])),(.9+1.9*(1-k[i]))*w,ground,.62*k[i]**.5*a,i,i)
def pathp(L,n=160): return np.asarray(spl([tuple(p) for p in L],n)) if len(L)>2 else np.linspace(L[0],L[1],n)
def bolt_(L,q0=0.,dur=.35,tail=.55,who=None,hide='after',w=1.,ground='#D8B48A',z=3.6,fade=.45,key='wisp'):
    """L: points (x,y,ground height); the head is there from q0 (seconds of the shot) for dur seconds; who is not drawn after ('after') or before ('before') or while it flies ('while')"""
    P=pathp([(p[0],p[1],(p[2] if len(p)>2 else 0.)+z*w) for p in L]); N=len(P)
    def f(T,sh,u,q,t):
        v=(u-q0)/dur
        if who and ((hide=='after' and v>=0) or (hide=='before' and v<1) or (hide=='while' and 0<=v<1) or hide=='always'): T.C[who].vis(False)
        if v<0: return
        if v<1.+fade/dur:
            h=min(1.,v); a=1.-max(0.,(v-1.)*dur/fade); b=max(0.,h-tail+ (max(0.,v-1.)*dur/fade)*tail); i0,i1=int(b*(N-1)),int(h*(N-1)); 
            if i1-i0>4: streak(T,P[i0:i1+1][::max(1,(i1-i0)//60)],w*(.35+.65*a),a,z*w,t,ground,key)
    return f
def orbit_(at,a=22.,b=8.,laps=1.,z=3.2,q0=0.,q1=1.,ph=-PI/2,w=1.,tail=.8,y=0.,ground='#D8C49A',key='wisp',e=2.6):
    """laps round something that moves: at(q,t)=x of its middle; an oval with half axes a, b"""
    def f(T,sh,u,q,t):
        v=(q-q0)/(q1-q0)
        if not 0<=v<=1: return
        x=at(q,t) if callable(at) else at; h=v*laps; b0=max(0.,h-tail*min(1.,h*2+.2)); U=np.linspace(b0,h,90)*TAU+ph; P=np.stack([x+a*np.sign(np.cos(U))*np.abs(np.cos(U))**(2/e),y+b*np.sign(np.sin(U))*np.abs(np.sin(U))**(2/e),U*0+z*w],1); streak(T,P,w,1.,z*w,t,ground,key)
    return f
def wind_(who,n=26,L=9.,back=(-1,0),r=4.2,c='wc',z=(1.,9.5),seed=0.):
    """lines of air that rush past somebody"""
    def f(T,sh,u,q,t):
        p=T.C[who].root.matrix_world.translation; g=[]; d=np.array([*back,0.]); sd=np.array([-d[1],d[0],0.])
        for i in range(n):
            h=lambda k:fx.H(i+seed,k); v=(t*(3.4+2.2*h(1))+h(2))%1; x=9.-26.*(1-v) if 0 else 14.-30.*v; s=(h(3)-.5)*2*r; s=s+(1.6 if s>0 else -1.6); l=L*(.5+.8*h(4)); c0=np.array([p.x,p.y,p.z])-d*x+sd*s+[0,0,z[0]+(z[1]-z[0])*h(5)]; g.append((sweep(np.linspace(c0,c0+d*l,6),np.array([.004,.045,.06,.05,.03,.004])*(1+.6*h(6)),m=6),c if i%3 else 'wb',None,0))
        live(T,'wispw',g,Matrix.Identity(4))
    return f
def shoesat(T,who): return [(x.o.parent.matrix_world@x.o.matrix_basis).translation for x in T.C[who].shoes]
def sparks_(who,k=1.,c='#6FD0FF',z=0.,n=26,q0=0.):
    """electricity at the shoes"""
    def f(T,sh,u,q,t):
        if q<q0: return
        kk=k*min(1.,(q-q0)*4+.3)
        for i,p in enumerate(shoesat(T,who)):
            f_=int(t*24)
            for j in range(n//2): h=lambda a:fx.H(j*3+i*50+f_*7,a); fx.ember(T,(p.x+(h(1)-.5)*3.2,p.y+(h(2)-.5)*2.6,p.z+.1+h(3)**2*2.6*kk),(.05+.12*h(4))*kk,c if j%3 else '#FFFFFF',.95)
            g=[]
            for j in range(3): h=lambda a:fx.H(j*5+i*31+(f_//2)*11,a); q_=np.array([[p.x+(h(1+l)-.5)*1.3*(1+l*.5),p.y+(h(9+l)-.5)*1.1*(1+l*.5),p.z+.1+l*.42*kk] for l in range(5)]); g.append((sweep(q_,np.array([.05,.06,.045,.03,.005])*kk,m=5),'wc' if j else 'wb',None,0))
            live(T,'wispz%d'%i,g,Matrix.Identity(4)); fx.ember(T,(p.x,p.y,p.z+.4),1.6*kk,c,.12); T.glows.append(((p.x,p.y,p.z+.5),(.06,.15,.30),2.4*kk))
    return f
def footfire_(who,s=1.,q0=0.):
    def f(T,sh,u,q,t):
        if q<q0: return
        for i,p in enumerate(shoesat(T,who)): [fx.fire((p.x+dx,p.y+dy,p.z+.05),k*s*(1+.14*S(t*9+i+dx*5)),4,.40 if dy>0 else 0.,False)(T,sh,u,q,t+i*1.7+dx) for dx,dy,k in((0,.5,1.25),(-.42,-1.15,.62),(.40,-1.05,.70),(0,-1.5,.50))]; T.glows.append(((p.x,p.y-.4,p.z+.6),(.30,.12,.03),2.2))
    return f
def skid_(A,B,n=26,c='#3A3238',t0=0.,w=.34):
    """two dark lines that somebody's shoes burnt into the ground"""
    def f(T,sh,u,q,t):
        d=np.array([B[0]-A[0],B[1]-A[1],0.]); d/=np.linalg.norm(d); sd=np.array([-d[1],d[0],0.]); live(T,'skidm',[(sweep(np.linspace(np.array([A[0],A[1],A[2]+.03])+sd*s*.55,np.array([B[0],B[1],B[2]+.03])+sd*s*.55,14),np.linspace(.05,w,14),np.full(14,.02),8,side=tuple(sd)),'skm',None,0) for s in(-1,1)],Matrix.Identity(4))
        for i in range(12): v=(t*.5+i/12)%1; k=fx.H(i,3); fx.puff(T,(A[0]+(B[0]-A[0])*k,A[1]+(B[1]-A[1])*k,A[2]+.3+3.2*v),.35+1.*v,'#B8B2B8',.35*(1-v),i,t*.3)
    return f
COL.update(skm='#2A242C')
# ---------------------------------------------------------------- the watch
SPD=dict(z=('0','#6FE08A',0.),s4=('4','#6FE08A',.03),s500=('500','#58C8FF',.36),s20k=('20,000','#FFC93B',.66),s100k=('100,000','#FF4A3C',.97))
def dialpic(num,share,R=768):
    """a speedometer: green to red, a needle, the number below"""
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,R,R); c=cairo.Context(s); c.scale(R/2,R/2); c.translate(1,1); c.set_source_rgb(.055,.065,.13); c.paint(); g=cairo.RadialGradient(0,0,.1,0,0,1.05); g.add_color_stop_rgba(0,.16,.22,.42,1); g.add_color_stop_rgba(1,.05,.06,.12,1); c.set_source(g); c.arc(0,0,1.2,0,7); c.fill(); a0,a1=math.radians(140),math.radians(400); n=52; hot=(share-.36)/.6
    for i in range(n):
        u=i/(n-1); a=a0+(a1-a0)*u; on=u<=share+.001; col=(.36,.92,.52) if u<.25 else (.30,.76,1.) if u<.50 else (1.,.78,.20) if u<.80 else (1.,.27,.22); c.set_source_rgba(*col,1. if on else .20); c.set_line_width(.055); r0=.70 if i%13==0 or i==n-1 else .76; c.move_to(r0*math.cos(a),r0*math.sin(a)); c.line_to(.90*math.cos(a),.90*math.sin(a)); c.stroke()
    a=a0+(a1-a0)*share; col=(.36,.92,.52) if share<.25 else (.45,.84,1.) if share<.50 else (1.,.80,.26) if share<.80 else (1.,.30,.25)
    g=cairo.RadialGradient(.66*math.cos(a),.66*math.sin(a),0,.66*math.cos(a),.66*math.sin(a),.45); g.add_color_stop_rgba(0,*col,.55); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(0,0,1,0,7); c.fill(); c.set_source_rgb(1,1,1); c.set_source_rgb(1,1,1); c.move_to(.72*math.cos(a),.72*math.sin(a)); [c.line_to(.36*math.cos(a)+q*.055*math.cos(a+1.57),.36*math.sin(a)+q*.055*math.sin(a+1.57)) for q in(1,-1)]; c.close_path(); c.fill()
    c.select_font_face('Fredoka' if 0 else 'sans-serif',0,1); sz=.50 if len(num)<5 else .34 if len(num)<7 else .285; c.set_font_size(sz); e=c.text_extents(num); c.move_to(-e.width/2-e.x_bearing,.16 if len(num)<5 else .11); c.set_source_rgb(*col); c.text_path(num); c.fill(); c.set_font_size(.15); e=c.text_extents('km/h'); c.move_to(-e.width/2-e.x_bearing,.42); c.set_source_rgba(1,1,1,.85); c.show_text('km/h'); return s
def spwatch():
    """the watch she gave him: black strap, orange ring with notches, a big dial, a crown to turn. Arm along z, the face looks to +y"""
    r=.165; g=[]; A=np.linspace(.40,TAU-.40,44); Sx=np.stack([np.stack([r*np.sin(A),r*np.cos(A),z*(1-.10*np.cos(A)**2)],1) for z in(-.095,-.05,0,.05,.095)],1); g.append((sheet(Sx,.026),'strap',None,.8)); Y=.165
    D=lambda rad,y0,y1,e=.014,m=56: np.stack([np.stack([k*np.sin(np.arange(m)/m*TAU),np.full(m,y),k*np.cos(np.arange(m)/m*TAU)],1) for k,y in((.001,y0),(rad-e,y0),(rad,y0+e),(rad,y1-e),(rad-e,y1),(.001,y1))])
    g.append((D(.262,Y-.05,Y+.030,.02),'case',None,.9)); a=np.linspace(0,TAU,57); g.append((sweep(np.stack([.232*np.cos(a),a*0+Y+.036,.232*np.sin(a)],1),.030,.022,12,side=(0,1,0),cap=(0,0)),'ringo',None,.7))
    for k in range(24): q=k/24*TAU; u=np.array([math.sin(q),0,math.cos(q)]); g.append((blob(u*.258+[0,Y+.022,0],(.014,.022,.014),None,6,8),'ringo',None,.2))
    b=np.arange(56)/56*TAU; L_=[(.001,-.010),(.19,-.010),(.206,.0),(.206,.036)]+[(v,.040+.012*(1-(v/.206)**2)) for v in(.204,.17,.12,.06,.001)]; G=np.stack([np.stack([v*np.cos(b),b*0+Y+h,v*np.sin(b)],1) for v,h in L_]); g.append((G,'dialx',np.stack([np.clip(.5+G[...,0]/.412,.004,.996),np.clip(.5+G[...,2]/.412,.004,.996)],-1),.1))
    g+=[(sweep(np.array([[.255,Y-.008,0],[.285,Y-.008,0],[.322,Y-.008,0]]),[.034,.046,.042],m=16,side=(0,1,0)),'ringo',None,.6)]
    for sz in(-1,1):
        for sx in(-1,1): g.append((sweep(np.array([[sx*.10,Y-.012,sz*.205],[sx*.095,Y-.022,sz*.255],[sx*.085,Y-.07,sz*.265]]),[.034,.032,.022],m=12),'case',None,.6))
    return [(np.asarray(x[0])[...,[2,1,0]] if x[1]!='strap' else x[0],*x[1:]) for x in g]
SPM=dict(strap='#23232E',case='#3A4256',ringo='#FF7A2E',dialx='#FFFFFF')

def spdat(v,q):
    """what the dial shows at q: spd=('500',.36) or [(q,('500',.36)),...] or names of SPD"""
    f=lambda x:SPD[x][::2] if isinstance(x,str) else x
    if not isinstance(v,list): n,s=f(v); return ('spd',n,s)
    n,s=f(v[0][1])
    for q0,x in v[1:]:
        if q>q0: m,s1=f(x); k=min(1.,(q-q0)/.16); k=1+2.4*(k-1)**3+1.4*(k-1)**2; s=s+(s1-s)*k; n=m if q>q0+.05 else n
    return ('spd',n,round(max(0.,min(1.,s)),3))

from people import PEOPLE
for i,(c_,d_,h_) in enumerate((('#E2453C','#2E3350','stu0'),('#F2B23C','#2F5F6A','stu2'),('#4FA05A','#33343F','stu4'),('#8E5AA8','#2E3350','stu6'),('#F0803C','#3A4256','stu8'))):
    o=dict(PEOPLE[h_]); [o.pop(k,None) for k in('pack','jacket','jc','gap','collar','shirt','slc','scarf')]; o.update(top=c_,cloth='tee',sleeve='short',slv='band',slc=c_,pants=d_,legs='straight',shoe='#F4F5F8',sc=o['sc']*1.13); PEOPLE['run%d'%i]=o
