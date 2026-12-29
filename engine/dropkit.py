"""Things and movement without weight (built for 'drop'): umbrellas in all colours (umb0-8, umbd with a duck, umbr big and red), flowerbig (411 umbrellas sewn together), pplane, onemore / lastone (the notes), pianog, matt, sofab, sock0-5, hat0-5, bflynet, rodf, boot, ladle, plateso;
live: tumble_(...) things that hang, turn, rise and fall, scarf_(...) the endless scarf, belt_ (the knot), rainstop_ (rain that stands in the air), umbrellas_ (many), F0(...) a person who floats."""
import math,numpy as np
from things import *
import things,fx,hands,animals
from things import _pil,bx3
from wonder import M_
from extras import PEOPLE
from people import P_
from mathutils import Matrix,Euler,Vector
from PIL import Image as PIMG,ImageDraw as ID_
S,C=math.sin,math.cos
PEOPLE['dadup']=dict(PEOPLE['father'],beard='full',beardc='#A9A6B4')
UC=[('#D9483A','#F6EFE0'),('#2F6FB0','#8FC0E8'),('#F2B23C','#FBE8B8'),('#3F8F78','#A8DCC8'),('#8E5AA8','#D8B8E8'),('#E8743A','#FBD0A8'),('#2E3350','#5A628A'),('#D9568A','#F8C0D8'),('#4FA8C0','#E8F6FA')]
COL.update(**{'uc%da'%i:a for i,(a,b) in enumerate(UC)},**{'uc%db'%i:b for i,(a,b) in enumerate(UC)},umr='#D8262E',umr2='#C01C26',umy='#FFC928',umy2='#FFD95A',dck='#FFB000',dkb='#F07A1E',ppw='#FBFBFF',ppl='#D8DCEC',piab='#2C2636',piaw='#FBF8F0',piag='#C9963A',mtw='#F1ECE0',mts='#6FA0D0',sfa='#C8503C',sfb='#E8806A',sfl='#6A4428',sc1='#D8303A',sc2='#B42430',sc3='#F2E3C8',boo='#6A4428',boo2='#3E2818',stn='#9A948C',nety='#F2B23C',flg='#5FAE4E')
SK=['#E2553F','#4F8FD0','#F2C23C','#6FB05A','#B07AC8','#F4F0E8']; COL.update(**{'sk%d'%i:c for i,c in enumerate(SK)},**{'skb%d'%i:SK[(i+2)%6] for i in range(6)})
def umb(a,b,r=2.05,h=1.,n=8,stick=1,duck=0):
    g=[]; k=r/2.05
    if stick: g=[rod([(0,0,-.2),(0,0,3.1)],.035,'steel2',.5,8),(sweep(spl([(0,0,-.62),(0,0,-.2),(0,0,.16)],10),.085,m=12),'ink3',None,.8),rod([(0,0,-.55),(0,-.04,-.78),(0,-.20,-.88),(0,-.34,-.74)],.065,'ink3',.8,10)]
    for i in range(n):
        a0=i/n*TAU; t=np.linspace(0,1,7); w=np.linspace(0,1,5); G=np.array([[(math.sin(a0+v*TAU/n)*r*math.sin(u*1.35)/math.sin(1.35),-math.cos(a0+v*TAU/n)*r*math.sin(u*1.35)/math.sin(1.35),3.02-1.02*k*h*(1-math.cos(u*1.35))/(1-math.cos(1.35))-.16*u*u*(1-math.sin(v*math.pi))) for v in w] for u in t]); g.append((sheet(G,.03),a if i%2 else b,None,.6))
    if stick: g.append(rod([(0,0,3.0),(0,0,3.28)],.04,'steel2',.5,8))
    if duck:      # a duck on the front
        q=np.array([0,-1.42*k,2.72]); R_=rot(-.62,0,0); f=lambda p:q+R_@np.array(p,float); g+=[(blob(f((0,-.02,-.05)),(.42,.07,.30),R_,12,20),'dck',None,.5),(blob(f((.26,-.05,.30)),(.22,.08,.20),R_,12,18),'dck',None,.5),(blob(f((.50,-.07,.28)),(.13,.05,.06),R_,8,12),'dkb',None,.4),(blob(f((.31,-.13,.35)),(.035,.03,.045),R_,6,8),'black',None,0),(blob(f((-.12,-.08,.0)),(.20,.05,.13),R_,8,14),'umy2',None,.4)]
    return g
def fib(n): i=np.arange(n)+.5; ph=np.arccos(1-i/n); th=math.pi*(1+5**.5)*i; return np.stack([np.sin(ph)*np.cos(th),np.sin(ph)*np.sin(th),np.cos(ph)],1)
def flowerbig(hole=1,flat=0.):
    """a dome of umbrellas, radius 13, open below; one hole in front until the last one is sewn in"""
    g=[]; P=fib(150); r=np.random.default_rng(4); h_=int(np.argmin(np.linalg.norm(P-np.array([.10,-.80,.58]),axis=1)))
    for i,p in enumerate(P):
        z=np.array(p)/np.linalg.norm(p); x=np.cross([0,1.,.01],z); x/=np.linalg.norm(x); y=np.cross(z,x); R_=np.stack([x,y,z],1); c=np.array(p)*np.array([13,13,9.5]); k=int(r.integers(0,9)); s=.86; hc=P[h_]*np.array([13,13,9.5]); dv=c-hc; ln=np.linalg.norm(dv)
        if i!=h_ and ln<4.4: c=hc+dv/ln*(ln*.45+2.75); s=.74
        if i==h_: s=1.22
        if i==h_:
            if hole: continue
            A,B='umy','umy2'
        else: A,B='uc%da'%k,'uc%db'%k
        f=lambda u,v:(-.0+math.sin(v)*2.05*u*s,-math.cos(v)*2.05*u*s,(.62*(1-u*u))*s); w=np.linspace(0,TAU,17); G=np.array([[f(u,v) for v in w] for u in np.linspace(.02,1,5)]); g.append((sheet(G@R_.T+c,.05),A,None,.45))
        for j in range(4): G=np.array([[f(u,j*TAU/4+v) for v in np.linspace(0,TAU/8,3)] for u in np.linspace(.03,1.015,4)])+[0,0,.045]; g.append((sheet(G@R_.T+c,.03),B,None,.12))
    for a in np.arange(8)*TAU/8: g.append(rod([(12.4*C(a),12.4*S(a),.6),(7*C(a),7*S(a),-6),(1.6*C(a),1.6*S(a),-12.6)],.05,'sc3',.4,6))
    return g
def pplane(): return [(sheet(np.array([[[0,0,.06],[-.55,.62,.16]],[[0,-1.1,.03],[-.03,-1.0,.04]]],float),.012),'ppw',None,.5),(sheet(np.array([[[0,0,.06],[.55,.62,.16]],[[0,-1.1,.03],[.03,-1.0,.04]]],float)[:,::-1],.012),'ppw',None,.5),(sheet(np.array([[[-.55,.62,.16],[0,.62,.02]],[[-.02,-1.1,.03],[0,-1.1,.02]]],float),.012),'ppw',None,.5),(sheet(np.array([[[0,.62,.02],[.55,.62,.16]],[[0,-1.1,.02],[.02,-1.1,.03]]],float),.012),'ppw',None,.5),(sheet(np.array([[[0,.62,.05],[0,.55,-.30]],[[0,-1.1,.02],[0,-.8,-.10]]],float),.014),'ppl',None,.5)]
def _note(txt):
    from places import FT
    im=PIMG.new('RGB',(1000,700),(251,249,240)); d=ID_.Draw(im); [d.line(q,fill=(214,216,228),width=5) for q in((500,0,500,700),(0,0,500,350),(1000,0,500,350),(0,350,1000,350))]; d.text((500,330),txt,font=FT('kalam-latin-700',158),fill=(40,48,96),anchor='mm')
    # the drawing in the corner: a flower? an umbrella from above
    c=(872,590); R_=62
    for i in range(8): a=i*TAU/8; p=[c]+[(c[0]+R_*C(a+u),c[1]+R_*S(a+u)*.96) for u in np.linspace(0,TAU/8,5)]; d.polygon(p,fill=(226,64,60) if i%2 else (250,214,206),outline=(120,30,40))
    d.line((c[0]+4,c[1]+R_-4,c[0]+4,c[1]+R_+34),fill=(120,30,40),width=6); return im
TEX.update(onem=lambda:_pil(_note('One more.')),lastm=lambda:_pil(_note('Last one.'))); COL.update(onem='#FBF9F0',lastm='#FBF9F0')
notep=lambda k:lambda:[page(2.0,1.4,k,'ppl',.04,th=.014)]
def pianog():
    """a grand piano, about 6 wide"""
    P=np.array([(-3,-2.2),(3,-2.2),(3,-1.2),(2.9,.4),(1.6,1.6),(.6,3.2),(-1.2,3.9),(-2.7,3.2),(-3,1.6)],float); n=len(P); Q=spl([tuple(p)+(0,) for p in np.concatenate([P[-1:],P,P[:2]])],80); Q=np.asarray(Q)[7:-7,:2]; m=len(Q); G=lambda z0,z1,k:np.stack([np.concatenate([Q*f,np.full((m,1),z)],1) for f,z in((.02,z0),(k*.985,z0),(k,z0+.04),(k,z1-.04),(k*.985,z1),(.02,z1))])
    g=[(G(2.5,3.5,1.),'piab',None,1.),box((5.6,1.0,.18),(0,-2.55,2.75),'piab',b=.05),box((5.2,.72,.10),(0,-2.60,2.88),'piaw',b=.02,ol=.4)]+[box((.11,.42,.12),(-2.45+i*.29,-2.42,2.97),'piab',b=.02,ol=.2) for i in range(18) if i%7 not in(2,6)]
    L=G(3.5,3.62,1.).copy(); a=.62; x0=-3.; V=L.copy(); V[...,0]=x0+(L[...,0]-x0)*C(a); V[...,2]=3.55+(L[...,0]-x0)*S(a)+(L[...,2]-3.5); g.append((V,'piab',None,.9)); g+=[rod([(2.0,.2,3.5),(1.3,.2,6.0)],.06,'piag',.5,8),box((3.4,.12,1.2),(0,-1.5,4.1),'piab',M=rot(-.3,0,0),b=.04,ol=.6)]
    return g+[(sweep(np.array([[x,y,2.5],[x,y,1.2],[x,y,.2]]),[.30,.22,.16],m=14),'piab',None,.8) for x,y in((-2.5,-1.6),(2.5,-1.6),(-1.2,2.9))]+[(blob((x,y,.16),(.2,.2,.16),None,8,12),'piag',None,.5) for x,y in((-2.5,-1.6),(2.5,-1.6),(-1.2,2.9))]
def matt(): return [box((6.4,4.0,1.1),(0,0,.6),'mtw',b=.35,ex=5)]+[box((6.44,.16,1.0),(0,y,.6),'mts',b=.05,ol=.2) for y in(-1.2,0,1.2)]
def sofab():
    g=[box((7.2,3.0,1.1),(0,0,1.5),'sfa',b=.3,ex=5),box((7.2,1.0,3.2),(0,1.2,2.7),'sfa',b=.4,ex=5)]+[box((1.1,3.2,2.4),(q*3.6,0,2.0),'sfa',b=.4,ex=5) for q in(-1,1)]+[box((3.0,2.3,.7),(q*1.55,-.3,2.25),'sfb',b=.28,ex=4) for q in(-1,1)]
    return g+[(sweep(np.array([[x,y,1.0],[x,y,.0]]),[.2,.13],m=10),'sfl',None,.6) for x in(-3.2,3.2) for y in(-1.1,1.1)]
def sock(i): return [(sweep(spl([(0,0,1.0),(0,0,.45),(0,-.02,.08),(0,-.36,-.10),(0,-.72,-.10)],14),np.interp(np.linspace(0,1,14),[0,.5,.8,1],[.24,.22,.23,.16]),m=16),'sk%d'%i,None,.8),(sweep(np.array([[0,0,.82],[0,0,1.04]]),.255,m=16,cap=(.1,.1)),'skb%d'%i,None,.5),(blob((0,-.66,-.10),(.19,.20,.18),None,10,14),'skb%d'%i,None,.4)]
def hat(i): return [lathe([(.02,.80),(.40,.78),(.50,.60),(.52,.14),(1.0,.08),(1.02,.0),(.02,.0)],'uc%da'%i,m=32),lathe([(.53,.16),(.54,.34),(.51,.36)],'uc%db'%i,m=28,ol=.3)]
def bflynet(): a=np.linspace(0,TAU,25); return [rod([(0,0,-1.6),(0,0,1.6)],.07,'wood2'),(sweep(np.stack([.62*np.sin(a),a*0,2.2+.62*np.cos(a)],1),.05,m=8,side=(0,1,0),cap=(0,0)),'steel2',None,.5),(sweep(np.array([[0,0,2.2],[0,.6,2.15],[0,1.3,1.9]]),[.60,.46,.05],m=20,side=(1,0,0),cap=(0,.5)),'ppw',None,.5)]
def rodf(): return [rod([(0,0,-1.0),(0,0,3.2),(0,-.5,6.0)],.05,'wood2',.6,8),(sweep(np.array([[0,0,-1.1],[0,0,-.2]]),.10,m=12),'ink3',None,.6),(blob((0,.18,-.1),(.10,.22,.22),None,10,14),'steel2',None,.5)]
def boot(): return [(sweep(np.array([[0,.10,.25],[0,.10,.9],[0,.12,1.7],[0,.10,2.1]]),[.52,.50,.56,.62],[.56,.54,.60,.66],22),'boo',None,1.),(sweep(np.array([[0,.35,.30],[0,-.2,.34],[0,-.85,.30],[0,-1.15,.26]]),[.46,.52,.52,.34],[.30,.36,.32,.20],20,side=(1,0,0)),'boo',None,.9),(sweep(np.array([[0,.62,.07],[0,-.2,.07],[0,-1.2,.07]]),[.50,.56,.38],[.09,.09,.08],18,side=(1,0,0)),'boo2',None,.7),(sweep(np.array([[0,.1,1.98],[0,.1,2.16]]),.66,m=22,cap=(.1,.1)),'boo2',None,.5)]+[(blob((.2*S(i*2.2),.1+.2*C(i*2.2),2.14+.05*(i%2)),(.24,.22,.18),None,10,14),'stn',None,.5) for i in range(4)]
def soupball(): return [(blob((0,0,0),(.34,.32,.30),None,16,24),'soup',None,.7),(blob((.12,-.24,.10),(.09,.07,.09),None,8,12),'orange',None,.3),(blob((-.10,-.26,-.08),(.08,.06,.07),None,8,12),'flg',None,.3)]
def knot(): return [(blob((0,0,0),(.22,.20,.20),None,12,18),'sc1',None,.8),(blob((.0,-.02,0),(.09,.21,.22),None,10,14),'sc2',None,.4)]+[(sweep(np.array([[s*.10,-.05,-.08],[s*.24,-.10,-.42],[s*.30,-.08,-.80]]),[.10,.15,.17],[.05,.05,.04],12),'sc1',None,.6) for s in(-1,1)]
BUILD.update(**{'umb%d'%i:(lambda i:(lambda:umb('uc%da'%i,'uc%db'%i)))(i) for i in range(9)},umbd=lambda:umb('umy','umy2',1.75,1.,8,1,1),umbr=lambda:umb('umr','umr2',2.7),flowerbig=flowerbig,flowerall=lambda:flowerbig(0),pplane=pplane,onemore=notep('onem'),lastone=notep('lastm'),pianog=pianog,matt=matt,sofab=sofab,bflynet=bflynet,rodf=rodf,boot=boot,soupball=soupball,knot=knot,sheetb=lambda:[(sheet(np.array([[[x,y,-.5*math.exp(-(x*x+y*y)/9)] for x in np.linspace(-4,4,13)] for y in np.linspace(-3,3,11)]),.05),'mtw',None,.7)],**{'sock%d'%i:(lambda i:(lambda:sock(i)))(i) for i in range(6)},**{'hat%d'%i:(lambda i:(lambda:hat(i)))(i) for i in range(6)})
G=hands.G; X_,Y_,Z_=(1,0,0),(0,1,0),(0,0,1); GR=hands.GRIPS
for k in ['umb%d'%i for i in range(9)]+['umbd','umbr']: GR[k]=GR['umbrella']
G('pplane',p=(0,.1,-.12),n=(-1,0,0),th=(0,-1,0),z=-.50,start=.3); G('onemore',p=(-1.0,.04,0),n=X_,th=(0,-1,0),z=-.42,start=.3); G('onemore','other',p=(1.0,.04,0),n=(-1,0,0),th=(0,-1,0),z=-.42,start=.3); GR['lastone']=GR['onemore']; G('bflynet',p=(0,.07,-.6),n=(0,-1,0),th=Z_,z=-.35); G('rodf',p=(0,.10,-.6),n=(0,-1,0),th=Z_,z=-.35)
for i in range(6): G('hat%d'%i,p=(.98,0,.04),n=(-1,0,0),th=Z_,z=-.42,start=.3)
# ------------------------------------------------------------------ without weight
def F0(at,z=4.,rot=0.,f='happy',dz=.7,pitch=0.,roll=0.,look=None,p=None,k=0,**kw):
    """somebody who floats: arms and legs drift, the body tips; dz = how far it rises in the shot. k: another pose"""
    A=[dict(aL=(-1.9,-.6,6.2),aR=(1.8,-.9,5.2),fL=(-.6,-1.0,1.4),fR=(.65,.5,.8),uL=-.3,uR=.5),dict(aL=(-1.4,-1.3,5.0),aR=(1.7,-.5,6.8),fL=(-.5,.6,1.0),fR=(.6,-1.2,1.6),uL=.5,uR=-.3),dict(aL=(-1.9,-.3,7.2),aR=(1.9,-.3,7.0),fL=(-.8,-.5,.5),fR=(.8,-.2,.4),uL=-.1,uR=.2)][k%3]
    q=dict(A,kL='open',kR='open',pitch=pitch,roll=roll,_arms=1); q.update(p or {}); a=dict(at=at,rot=rot,b='stand',k=[],f=f,z=z,zto=z+dz,zease='l',noblob=1,p=q); look is not None and a.__setitem__('look',look); a.update(kw); return a
def tumble_(L,up=.0,fall=None,spin=1.,g=16.,floor=0.,vis=None,drift=(0,0)):
    """L: (thing, x,y,z,size) ... they hang in the air, bob and turn; up = units a second they rise; fall = second in which weight comes back (they drop, jump once, lie)"""
    r=np.random.default_rng(len(L)*7+1); K=[(r.uniform(0,TAU),r.uniform(-1,1,3)*38*spin,r.uniform(0,360,3)*(spin>0)) for _ in L]
    def f(T,sh,u,q,t):
        for (n,x,y,z,s),(a,w,e0) in zip(L,K):
            t_=u if fall is None else min(u,fall); X,Y,Z=x+drift[0]*u,y+drift[1]*u,z+up*t_+.22*S(t*.9+a); E_=e0*.6+w*t_
            if fall is not None and u>fall:
                v=u-fall; h=Z-floor; tf=math.sqrt(max(.01,2*h/g)); Z=floor+(h-.5*g*v*v if v<tf else abs(1.3*math.exp(-3*(v-tf))*S(min(math.pi*3,7.*(v-tf))))); E_=E_+w*min(v,tf)*3 if v<tf else np.array([0,0,e0[2]])
            if vis is None or vis(u): T.P.t.put(n,M_((X,Y,Z),tuple(E_)),s)
    return f
def rainstop_(c,n=260,r=13.,h=11.,fall=None,seed=3,on=0.):
    """rain that stands still in the air (from second `on`; before that it falls), slowly drifting drops"""
    R_=np.random.default_rng(seed); D=[(R_.uniform(-r,r),R_.uniform(-r*.8,r*.8),R_.uniform(.3,h),R_.uniform(0,6.3),R_.uniform(.9,2.0)) for _ in range(n)]
    def f(T,sh,u,q,t):
        cam=toon.CAM[0]
        for x,y,z,a,s in D:
            w=u-on; Z=(z-14*w)%h if w<0 else z+.10*S(w*.8+a); P=(c[0]+x+.12*S(t*.5+a),c[1]+y,Z)
            if cam is not None and (cam[0]-P[0])**2+(cam[1]-P[1])**2+(cam[2]-P[2])**2<30: continue
            T.P.t.put('wdrop' if w>=0 else 'drop_',Matrix.Translation(P),s if w>=0 else .8)
    return f
def ribbon(P,w=.42,up=(0,0,1.)):
    P=np.asarray(P,float); return [(sweep(P,w,.07,8,side=up,cap=(.1,.1)),'sc1',None,.8)]
def scarf_(pts,w=.42,wave=.35,n=40,knots=0,side=None):
    """the endless scarf along points (each a point, a person's name + offset ('boy',(x,y,z)), or f(q)); it waves"""
    def f(T,sh,u,q,t):
        P=[]
        for p in pts:
            if callable(p): p=p(q)
            if isinstance(p[0],str): c=T.C[p[0]]; p=tuple((c.root.matrix_world.normalized()@Matrix.Translation(Vector(p[1])*c.sc)).translation)
            P.append(tuple(float(v) for v in p))
        Q=np.asarray(spl(P,n) if len(P)>2 else np.linspace(P[0],P[1],n),float); e=np.sin(np.linspace(0,math.pi,n))**.7; i=np.arange(n); Q[:,0]+=wave*e*np.sin(i*.55-t*2.6); Q[:,1]+=wave*.8*e*np.cos(i*.47-t*2.1); d=np.diff(Q,axis=0).mean(0); sd=side or ((1,0,0) if abs(d[2])>max(abs(d[0]),abs(d[1])) else (0,0,1.))
        g=[(sweep(Q,w,.085,8,side=sd,cap=(.1,.1)),'sc1',None,.8)]
        for j in range(1,n-3,4): g.append((sweep(Q[j:j+2]*np.array([1,1,1]),w*1.015,.098,8,side=sd,cap=(.05,.05)),'sc2' if j%8==1 else 'sc3',None,.12))
        animals.live(T,'scarf',g,Matrix.Identity(4),1.)
    return f
def belt_(who='boy',z=3.05,r=(.94,.76),knots=3,s=1.):
    """the scarf round somebody's belly, with its knots"""
    def f(T,sh,u,q,t):
        c=T.C[who]; M=c.root.matrix_world.normalized(); a=np.linspace(0,TAU,37); k=c.sc*s; k_=knots(q) if callable(knots) else knots
        if k_<0: return
        g=[(sweep(np.stack([r[0]*np.sin(a),-r[1]*np.cos(a),a*0],1),.30,.10,8,side=(0,0,1),cap=(0,0)),'sc1',None,.8)]+[(sweep(np.stack([r[0]*1.012*np.sin(a),-r[1]*1.012*np.cos(a),a*0+d],1),.035,.105,6,side=(0,0,1),cap=(0,0)),'sc3',None,.1) for d in(-.14,.14)]
        animals.live(T,'belt_'+who,g,M@Matrix.Translation((0,0,z*k)),k)
        for i in range(int(k_)): T.P.t.put('knot',M@Matrix.Translation(((-.02+.34*(i-(k_-1)/2))*k,-(r[1]+.12)*k,(z-.02)*k)),.52*k)
    return f
def umbrellas_(L,up=0.,sway=.25):
    """(thing,x,y,z,size): open umbrellas that sail through the air, upright"""
    def f(T,sh,u,q,t):
        for i,(n,x,y,z,s) in enumerate(L): T.P.t.put(n,Matrix.Translation((x+sway*1.4*S(t*.8+i*1.7),y+sway*C(t*.7+i),z+up*u+.2*S(t+i*2.1)))@Euler((sway*.5*S(t*.9+i),sway*.6*C(t*.8+i*1.3),i*1.1+t*.2)).to_matrix().to_4x4(),s)
    return f
def fly_(n,A,B,q0=0.,q1=1.,s=1.,e=(0,0,0),wob=.4,turn=None):
    """a thing on its way from A to B: a paper plane that sails down"""
    def f(T,sh,u,q,t):
        k=max(0.,min(1.,(q-q0)/(q1-q0))); p=Vector(A).lerp(Vector(B),k); d=Vector(B)-Vector(A); h=math.atan2(d.x,-d.y) if turn is None else turn; w=wob*(1-k**6); p+=Vector((w*S(k*11),0,w*.6*S(k*17))); T.P.t.put(n,Matrix.Translation(p)@Matrix.Rotation(h,4,'Z')@Euler((math.radians(e[0])+.25*w*S(k*17),math.radians(e[1])+.5*w*C(k*11),math.radians(e[2]))).to_matrix().to_4x4(),s)
    return f
def ktable():
    """a big kitchen table with a checked cloth: somebody can sit under it"""
    g=[box((9.4,6.0,.35),(0,0,6.3),'wood',b=.08),box((9.7,6.3,.10),(0,0,6.52),'mtw',b=.03)]+[box((.55,.55,6.1),(x,y,3.05),'wood2',b=.08) for x in(-4.2,4.2) for y in(-2.5,2.5)]
    for i in range(12): x=-4.45+i*.81; g.append(box((.80,.08,.75),(x,-3.16,6.18),'sc1' if i%2 else 'mtw',b=.03,ol=.35))
    return g+[box((.08,.80,.75),(q*4.86,-2.75+i*.79,6.18),'sc1' if i%2 else 'mtw',b=.03,ol=.35) for i in range(8) for q in(-1,1)]
def scarfpile():
    g=[]; r=np.random.default_rng(5)
    for j in range(5):
        R_=2.1-.32*j; a=np.linspace(0,TAU,30); e=r.uniform(-.12,.12,2); g.append((sweep(np.stack([R_*np.cos(a)+e[0],R_*.8*np.sin(a)+e[1],.22+.40*j+.10*np.sin(a*3+j)],1),.42,.24,12,side=(0,0,1),cap=(0,0)),'sc1',None,.9)); g+=[(sweep(np.stack([R_*np.cos(b)+e[0],R_*.8*np.sin(b)+e[1],.22+.40*j+.10*np.sin(b*3+j)],1),.435,.255,12,side=(0,0,1),cap=(.05,.05)),k,None,.1) for b,k in [(np.linspace(q,q+.16,4),('sc3','sc2')[i%2]) for i,q in enumerate(np.arange(6)*TAU/6+j)]]
    return g+[(blob((0,0,1.6),(.9,.7,.5),None,14,22),'sc2',None,.7)]
BUILD['towbell']=lambda:[lathe([(.02,.2),(.7,.1),(1.2,-.9),(1.5,-2.0),(2.1,-2.5),(1.8,-2.5),(.02,-1.9)],'piag',m=36,ol=1.),(blob((0,0,-2.6),(.4,.4,.4),None,12,18),'iron',None,.6),box((.5,.4,1.2),(0,0,.6),'iron',b=.08)]
BUILD.update(ktable=ktable,scarfpile=scarfpile,string1=lambda:[(sweep(np.array([[-1,0,0],[0,0,0],[1,0,0]]),.055,m=8,side=(0,1,0)),'sc3',None,.4)])
from extras import lady,man,BRN,DBR
lady('bride','#FBFAFF','#F6F2FF',None,'close','#8A4A2A',.86,None,1.15,'#F8C0D8'); man('groom','#2E3350','shirt','#23263A','side',DBR,collar='shirt',shirt='#FBFAFF',scarf='#D9486E',sc=1.18); man('bellm','#7A3E58','sweatervest','#4A4038','grandpa','#C8C4CC',sc=1.18,glass='round',tache='walrus',collar='shirt',shirt='#F2EFE6',slc='#F2EFE6')
from people import close_fit; close_fit(PEOPLE)
for v in PEOPLE.values():
    for k in [k for k,x in v.items() if x is None]: del v[k]
def string_(A,B,sag=.6,n=10):
    """a string from A to B (points or f(q))"""
    def f(T,sh,u,q,t):
        a=Vector(A(q) if callable(A) else A); b=Vector(B(q) if callable(B) else B); P=[a.lerp(b,i/n)-Vector((0,0,sag*4*(i/n)*(1-i/n)))+Vector((.12*S(i*.9+t*2),0,0)) for i in range(n+1)]
        for p,r in zip(P[:-1],P[1:]): d=r-p; T.P.t.put('string1',Matrix.Translation((p+r)/2)@d.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Diagonal((d.length*.51,1,1,1)),1.)
    return f
def flower_(at,hole=1,s=1.,open_=None,k='flowerbig'):
    """the flower of umbrellas; at and open_ (0 shut .. 1 open) may be f(q)"""
    def f(T,sh,u,q,t):
        a=at(q) if callable(at) else at; o=1. if open_ is None else open_(q); T.P.t.put('flowerbig' if hole else 'flowerall',Matrix.Translation(a)@Matrix.Rotation(.03*S(t*.9),4,'X')@Matrix.Rotation(.04*C(t*.7),4,'Y')@Matrix.Diagonal((.28+.72*o,.28+.72*o,1.55-.55*o,1)),s)
    return f
__all__=['string_','flower_','F0','tumble_','rainstop_','scarf_','belt_','umbrellas_','fly_']
