"""Hands with real fingers. A hand is 4 fingers of 3 joints and a thumb of 3 joints. A thing is taken like this: the palm goes to the place
written in GRIPS, then every finger bends joint after joint until it touches the real surface of the thing, and the thumb looks for the best
place to press from the other side. Nothing is drawn by hand, so any new thing only needs one line in GRIPS (or none: grip='auto').
Hand space: wrist at z=0, fingers towards -z, the palm looks to -y, the thumb is at +x (the left hand is the mirror image)."""
import math,numpy as np
from mathutils import Matrix,Vector
from mathutils.bvhtree import BVHTree
from toon import sweep,blob
from scipy.interpolate import PchipInterpolator
# The owner's hand (2026-12-28): a palm, three round fingers and a thumb. Palm and fingers are small beside the arm, the wrist keeps its strength. He did not want a ball or a circle instead of the palm.
N=3; R_=.0655; RT=.0705                              # how thick a finger and the thumb are
BASE=np.array([(.147,-.004,-.272),(.0,.0,-.297),(-.146,-.004,-.264),(-.146,-.004,-.264)]); LEN=np.array([.335,.372,.312,.312]); SEG=np.array([.42,.32,.26]); TB=np.array([.150,-.026,-.075]); TL=np.array([.158,.134,.112])
PALM=.098                                          # how far the skin of the palm stands before the middle of the hand
zmap=lambda z:-float(np.interp(-z,[0,.15,.34,.72],[0,.12,.275,.585]))      # GRIPS were written for a bigger hand: the same place on this one
nz=lambda v: v/np.linalg.norm(v)
def F_(c,s=(.10,.03,-.03,-.10),th=((.62,-.42,-.66),(.45,-.42,-.79),(.30,-.45,-.84))):
    """c: bend of each finger, one number (it bends at the knuckle and in the middle, the last joint stays nearly straight) or three joints"""
    A=np.array([x if hasattr(x,'__len__') else (x*.95,x*.95,x*.42) for x in c],float); return np.concatenate([A.ravel(),np.array(s,float),np.array([nz(np.array(t,float)) for t in th]).ravel()])
OPP=((.45,-.80,-.40),(-.10,-.75,-.65),(-.60,-.35,-.72)); OUT=((.86,-.20,-.47),(.80,-.18,-.57),(.74,-.16,-.65)); UP=((.80,-.10,.05),(.85,.05,.30),(.80,.12,.45))
SHAPE=dict(chin=F_(((.35,.55,.35),(1.20,1.45,.9),(1.28,1.50,.95),(1.25,1.55,.95)),(.10,0,0,0),((.70,-.62,-.35),(.45,-.62,-.64),(.30,-.55,-.78))),relax=F_((.12,.22,.34,.34),(.17,.02,-.02,-.17),((.80,-.34,-.50),(.62,-.40,-.68),(.45,-.42,-.79))),relax2=F_((.26,.38,.50,.50),(.13,.0,.0,-.13),((.70,-.45,-.55),(.45,-.55,-.70),(.25,-.55,-.80))),loose=F_((.05,.14,.24,.24),(.24,.03,-.01,-.20),((.84,-.24,-.48),(.72,-.28,-.63),(.58,-.32,-.75))),open=F_((.0,.0,.0,.0),(.24,.07,-.08,-.26),OUT),fist=F_(((1.25,1.55,.95),(1.30,1.55,.95),(1.30,1.55,.95),(1.25,1.55,.95)),(0,0,0,0),((.30,-.90,-.32),(-.30,-.72,-.62),(-.86,-.10,-.50))),
 point=F_((.02,(1.30,1.55,.95),(1.30,1.55,.95),(1.25,1.55,.95)),(0,0,0,0),((.30,-.90,-.32),(-.30,-.72,-.62),(-.86,-.10,-.50))),cross=F_((.05,.24,(1.30,1.55,.95),(1.25,1.55,.95)),(-.17,.19,0,0),((.30,-.90,-.32),(-.30,-.72,-.62),(-.86,-.10,-.50))),grip=F_((.75,.75,.78,.80),(.03,.01,-.01,-.03),OPP),flat=F_((.03,.02,.03,.04),(.05,.015,-.015,-.05),((.80,-.18,-.57),(.62,-.16,-.77),(.45,-.14,-.88))),claw=F_((.55,.55,.55,.55),(.26,.08,-.08,-.26),((.80,-.45,-.40),(.55,-.60,-.58),(.30,-.62,-.72))),
 thumb=F_(((1.25,1.55,.95),(1.30,1.55,.95),(1.30,1.55,.95),(1.25,1.55,.95)),(0,0,0,0),UP),ok=F_(((.85,.95,.35),.12,.06,.04),(.0,.05,-.08,-.24),((.55,-.70,-.46),(.10,-.62,-.78),(-.05,-.30,-.95))),pinch=F_(((.80,.85,.35),(.95,1.0,.45),(1.20,1.40,.80),(1.25,1.5,.9)),(0,0,0,0),((.55,-.70,-.46),(.05,-.66,-.75),(-.05,-.35,-.93))),
 wrap=F_((1.05,1.05,1.08,1.10),(.02,.0,-.0,-.02),OPP),peace=F_((.03,.02,(1.30,1.55,.95),(1.25,1.55,.95)),(.22,-.10,0,0),((.30,-.90,-.32),(-.30,-.72,-.62),(-.86,-.10,-.50))),cup=F_((.42,.45,.45,.48),(.03,.01,-.01,-.03),((.80,-.35,-.48),(.62,-.45,-.64),(.45,-.45,-.77))),pre=F_((.28,.26,.27,.32),(.15,.05,-.05,-.16),((.62,-.62,-.48),(.42,-.66,-.62),(.22,-.62,-.75))))
_mix={}
def shape(k):
    """a name, numbers, or ('mix',a,b,f)"""
    if isinstance(k,str): return SHAPE.get(k,SHAPE['relax'])
    if isinstance(k,tuple) and len(k)==4 and k[0]=='mix':
        a,b=shape(k[1]),shape(k[2]); f=k[3]; u=np.empty(25); e=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x))); cl=b[:12].sum()>a[:12].sum()      # closing begins with the little finger, opening with the first one
        for i in range(4): o=min(i,2)/2; o=1-o if cl else o; g=e(f*1.45-.45*o); u[i*3:i*3+3]=[e(f*1.45-.45*o+.10),g,e(f*1.45-.45*o-.08)] if cl else g; u[12+i]=g
        u[16:]=e(f*1.35-.35) if cl else e(f*1.35); r=a+(b-a)*u; r[12:16]+=np.array([.09,.02,-.03,-.09])*math.sin(math.pi*min(1.,max(0.,f))); return r
    return np.asarray(k,float)
def mixed(a,b,f): return b if f>=1 else a if f<=0 or a is b else ('mix',a,b,round(float(f),3))
def finger(F,i):
    """the joints and the tip of finger i"""
    if i==3: i=2      # three fingers; the fourth number of a shape is not used
    a=F[i*3:i*3+3]; sp=(F[12]*1.15,(F[13]+F[14])/2,F[15]*1.15)[i]; p=BASE[i].copy(); P=[p]; ang=0; sd=np.array([math.sin(sp),0,-math.cos(sp)])
    for j in range(3): ang+=a[j]; v=sd*math.cos(ang)+np.array([0,-math.sin(ang),0]); p=p+v*LEN[i]*SEG[j]; P.append(p)
    return np.array(P)
def thumb(F):
    D=F[16:25].reshape(3,3); P=[TB.copy()]
    for j in range(3): P.append(P[-1]+nz(D[j])*TL[j])
    return np.array(P)
def round_(P,n=8):
    """a finger bends round, it does not break"""
    Q=[P[0]]
    for a,b in zip(P[:-1],P[1:]): Q+= [a+(b-a)*t for t in np.linspace(0,1,n+1)[1:]]
    Q=np.array(Q)
    for _ in range(8): Q[1:-1]=.5*Q[1:-1]+.25*(Q[:-2]+Q[2:])
    return Q
PZ,PX,PY=[np.array(x) for x in ([.115,.03,-.065,-.160,-.235,-.285,-.312],[.132,.140,.180,.214,.224,.219,.190],[.104,.106,.112,.112,.100,.080,.054])]      # the palm: along, half its width, half its thickness
def palm(m=40): t=np.linspace(0,1,27); Z=PchipInterpolator(np.linspace(0,1,len(PZ)),PZ)(t); up=lambda V: PchipInterpolator(PZ[::-1],V[::-1])(Z)[::-1]; return sweep(np.stack([Z*0,Z*0,Z],1)[::-1],up(PX),up(PY),m,ex=2.35)
def way(P,n=7):
    """the middle of a finger: straight bones, round corners"""
    P=np.asarray(P,float); Q=[P[0]]
    for a,b,c in zip(P[:-2],P[1:-1],P[2:]):
        u,v=b-a,c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); w=min(.49*lu,.49*lv,.030+.060*math.acos(max(-1.,min(1.,float(u@v)/(lu*lv+1e-9))))); p0,p2=b-u/lu*w,b+v/lv*w; t=np.linspace(0,1,n)[:,None]; Q.append(p0*0+(Q[-1]+p0)/2); Q+=list((1-t)**2*p0+2*t*(1-t)*b+t*t*p2)
    Q+=[(Q[-1]+P[-1])/2,P[-1]]; return np.array(Q)
def digit(P,r0,r1,m,back=.10,nose=1.30,knuckle=True):
    """one finger as one skin: from inside the palm to the tip, a little thinner all the way, the tip round and slender; no rings, no swelling"""
    P=np.asarray(P,float).copy(); e=nz(P[-1]-P[-2]); P[-1]=P[-1]-e*r1*(nose-.62); C=way(np.concatenate([[P[0]+nz(np.array([-P[0][0]*.5,-P[0][1]*.6,1.])-0*P[0])*back if knuckle else P[0]-nz(P[1]-P[0])*back],P]))      # the root lies along the palm, so a bent finger never comes out of the back of the hand; C=np.delete(C,1,0) if np.linalg.norm(C[1]-C[0])<1e-6 else C
    l=np.append(0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))); u=np.linspace(0,l[-1],30); C=np.stack([np.interp(u,l,C[:,k]) for k in range(3)],1); r=r0+(r1-r0)*np.clip((u-back)/(l[-1]-back),0,1)
    a=np.linspace(0,math.pi/2,9)[1:]; C=np.concatenate([C,C[-1]+e*(np.sin(a)*r1*nose)[:,None]]); r=np.append(r,np.maximum(.002,r1*np.cos(a)**.92)); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; sd=np.array([1.,0,0]); G=[]; th=np.arange(m)/m*math.tau
    for c,t,q in zip(C,T,r): sd=sd-t*(sd@t); sd/=np.linalg.norm(sd)+1e-9; n=np.cross(t,sd); G.append(c+q*(np.cos(th)[:,None]*sd+np.sin(th)[:,None]*n))
    c0=C[0]; return np.concatenate([(c0+(G[0]-c0)*.02)[None],np.array(G)])
_pz=np.linspace(-.40,.16,240); _px=np.interp(_pz,PZ[::-1],PX[::-1]); _py=np.interp(_pz,PZ[::-1],PY[::-1])
def _dpalm(X):
    z=X[...,2]; a=np.interp(z,_pz,_px); b=np.interp(z,_pz,_py); f=((np.abs(X[...,0])/a)**2.35+(np.abs(X[...,1])/b)**2.35)**(1/2.35); d=(f-1)*np.minimum(a,b); return np.maximum(d,np.maximum(z-.115,-.312-z))
def _dcap(X,A,B,r0,r1): v=B-A; t=np.clip(((X-A)@v)/(v@v),0,1); return np.linalg.norm(X-A-t[...,None]*v,axis=-1)-(r0+(r1-r0)*t)
def _smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
class Skin(np.ndarray):
    """a grid that knows how the light lies on it: nrm(points, normals) -> normals (fast.fine asks)"""
    nrm=None
    def __array_finalize__(s,o): s.nrm=None
def skin(L,F_P,T,flip,k=.075):
    """palm, ball of the thumb and fingers stay clean pieces, but the light runs over them as over one skin: near a joint every piece takes the normal of the smooth hollow between them.
    So no edge, no ball and no ring can be seen where a finger grows out of the hand"""
    C=[(P[0]+np.array([-P[0][0]*.05,0,.10]),P[0],R_*.96,R_) for P in F_P]+[(P[0],P[0]+(P[1]-P[0])*.70,R_,R_*.98) for P in F_P]+[(TB*[.62,.6,1]+[0,-.004,-.006],T[0]*.5+T[1]*.5,.080,RT*.97)]
    def field(X):
        d=_dpalm(X)
        for c in C: d=_smin(d,_dcap(X,*c),k)
        return d
    V4=np.array([(1,-1,-1),(-1,-1,1),(-1,1,-1),(1,1,1)],float)
    def light(own):
        def f(X,N):
            X=np.asarray(X,float)*([-1,1,1] if flip else [1,1,1]); N=np.asarray(N,float)*([-1,1,1] if flip else [1,1,1])
            o=_dpalm(X) if own is not None else np.minimum.reduce([_dcap(X,*c) for c in C]); w=np.clip(1-np.maximum(o,0)/.080,0,1); w=w*w*(3-2*w); q=w>.004
            if q.any():
                Y=X[q]; g=sum(v*field(Y+v*.006)[:,None] for v in V4); g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9; n=N[q]*(1-w[q])[:,None]+g*w[q][:,None]; N[q]=n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
            if own is not None: e=N[-3].mean(0); N[-2:]=e/(np.linalg.norm(e)+1e-9)      # the very tip
            return N*([-1,1,1] if flip else [1,1,1])
        return f
    o=[]
    for G,own in L: G=(G*np.array([-1,1,1]) if flip else G).view(Skin); G.nrm=light(own); o.append(G)
    return o
def build(k,flip,m):
    F=shape(k); T=thumb(F); FP=[finger(F,i) for i in range(3)]; b=sweep(np.array([[.045,-.012,.02],TB*[.62,.6,1]+[0,-.004,-.006],T[0]*.5+T[1]*.5]),[.070,.080,RT*.96],[.074,.082,RT*.96],m)
    L=[(palm(m+8),None),(b,3)]+[(digit(P,R_,R_*.86,m),i) for i,P in enumerate(FP)]+[(digit(T,RT,RT*.84,m,.05,knuckle=False),3)]; return [(a,0,None,.5) for a in skin(L,FP,T,flip)]
def grids(k,flip,fine=1):
    """from far: the same hand with fewer points"""
    g=build(k,flip,20); nothing=(g[0][0]*.02+np.array([0,0,-.15]),0,None,.5); return g[:5]+[nothing,g[5]]
def near(k,flip):
    """from close by: one smooth clean skin, not a single line on it"""
    return build(k,flip,34)
NUM=[1,2,3,4,5,7]
# ------------------------------------------------------------------ touching
class Body:
    """the true surface of a thing: how far is a point from it (negative: inside)"""
    def __init__(s,gr):
        V=[];Fc=[];n=0; s.T=[]
        for g in gr:
            G=np.asarray(g[0],float); a,b=G.shape[:2]; i,j=np.meshgrid(np.arange(a-1),np.arange(b),indexing='ij'); q=np.stack([i*b+j,(i+1)*b+j,(i+1)*b+(j+1)%b,i*b+(j+1)%b],-1).reshape(-1,4)
            du=np.gradient(G,axis=0); dv=np.roll(G,-1,1)-np.roll(G,1,1); nr=np.cross(du,dv); s_=(nr*(G-G.mean(1,keepdims=True))).sum(); q=q if s_>=0 else q[:,::-1]; s.T.append(BVHTree.FromPolygons([tuple(v) for v in G.reshape(-1,3)],[tuple(map(int,f)) for f in q]))
            V.append(G.reshape(-1,3))
        s.V=np.concatenate(V); s.lo,s.hi=s.V.min(0),s.V.max(0)
    def hit(s,p,q):
        """does the way from p to q go through the skin of the thing? (a thumb must not go through a phone)"""
        p,q=Vector(p),Vector(q); d=q-p; l=d.length
        return l>1e-6 and any(t.ray_cast(p,d/l,l)[0] is not None for t in s.T)
    def dist(s,p):
        best=9.
        for t in s.T:
            h=t.find_nearest(Vector(p),1.2)
            if h[0] is None: continue
            d=h[3]; v=Vector(p)-h[0]
            if v.dot(h[1])<0 and d<.6: d=-d
            best=min(best,d)
        return best
def hold(body,M,sc,use=(1,1,1,1),flip=False,stop=(1.55,1.75,1.35),thumb_on=True,spread=None,start=0.,ty=None):
    """M: thing -> hand (thing already scaled by sc). Returns the bend of all fingers when they lie on the thing"""
    I=np.array(M.inverted()) ; f=np.array([-1.,1,1]) if flip else np.ones(3)
    TT=lambda p:((I[:3,:3]@(p*f))+I[:3,3])/sc; D=lambda p: body.dist(TT(p))*sc; HIT=lambda *P: any(body.hit(TT(a),TT(b)) for a,b in zip(P,P[1:]))
    F=SHAPE['wrap'].copy(); rest=SHAPE['relax']; F[12:16]=spread if spread is not None else (.05,.015,-.015,-.05)
    near=0
    for i in range(4):
        if i==3: F[9:12]=F[6:9]; continue
        if not use[i]: F[i*3:i*3+3]=(1.20,1.40,.85) if use[i]==0 else rest[i*3:i*3+3]; continue
        F[i*3:i*3+3]=(start,0,0); a=[start,.04,.03]
        def free(a,j):
            F[i*3:i*3+3]=a; P=finger(F,i); return min(D(P[k]+(P[k+1]-P[k])*t) for k in range(j,3) for t in ((.35,.7,1.) if k else (.55,1.)))-R_*.93
        w=free(a,0)
        while w<0 and a[0]>-.28: a[0]-=.06; w=free(a,0)      # the thing pushes the finger open
        for j in range(3):
            st=.05 
            while a[j]<stop[j]:
                a[j]+=st
                if j<2 and a[j]>.35*(j+1): a[j+1]=max(a[j+1],.18 if j==0 else .10)
                if free(a,j)<0: a[j]-=st; break
            else: a[j]=(.95,1.1,.7)[j]                        # nothing there: a loose bend
        F[i*3:i*3+3]=a; near+=1
    if thumb_on:
        best=None; tip=np.mean([finger(F,i)[-1] for i in range(4) if use[i]==1] or [[0,-.3,-.5]],0); c=[]
        for az in np.linspace(-1.0,1.15,9):                       # across the palm ... away from it
            for el in np.linspace(-.15,1.35,7):                 # along the fingers ... straight up from the palm
                d1=np.array([math.sin(az)*math.cos(el),-math.sin(el),-math.cos(az)*math.cos(el)])
                p1=TB+d1*TL[0]
                if min(D(TB+d1*TL[0]*t) for t in(.6,1.))<RT*.85 or HIT(TB,p1): continue
                c.append((d1,p1))
        for d1,p1 in c:
            for b in (0,.35,.7,1.05):
                for tw in (-.5,0,.5):
                    ax=nz(np.cross(d1,[math.cos(tw)*.2-1.,0,math.sin(tw)])+1e-9); rotv=lambda v,a:v*math.cos(a)+np.cross(ax,v)*math.sin(a)+ax*np.dot(ax,v)*(1-math.cos(a))
                    for sg in(-1,1):
                        d2=rotv(d1,sg*b); p2=p1+d2*TL[1]; e2=min(D(p1+d2*TL[1]*t) for t in(.5,1.))-RT*.95
                        if e2<-.012: continue
                        d3=rotv(d2,sg*b*.7); p3=p2+d3*TL[2]; e3=D(p3)-RT*.9
                        if e3<-.014: continue
                        if HIT(p1,p2,p3): continue
                        cost=abs(e3)*7+abs(e2)*1.2+b*.05+(.25 if sg<0 else 0)+np.linalg.norm(p3-tip)*.28+max(0,.10-np.min(np.linalg.norm(np.concatenate([finger(F,i) for i in range(4)])-p3,axis=1)))*8+.10*abs(d1[0]-.45)+(0 if ty is None else 4*max(0,p3[1]-ty))
                        if best is None or cost<best[0]: best=(cost,d1,d2,d3)
        if best: F[16:25]=np.concatenate(best[1:])
        else:      # nowhere to press: the thumb lies along the side, clear of the thing
            w=None
            for az in np.linspace(-.6,2.4,13):
                for el in np.linspace(-.5,.9,8):
                    d=np.array([math.sin(az)*math.cos(el),-math.sin(el),-math.cos(az)*math.cos(el)]); P=[TB+d*l for l in(TL[0],TL[0]+TL[1],TL.sum())]
                    if HIT(TB,P[-1]): continue
                    v=min(0.,min(D(x) for x in P)-RT)*6-.12*abs(az-.9)-.10*abs(el)
                    if w is None or v>w[0]: w=(v,d)
            if w: F[16:25]=np.concatenate([w[1]]*3)
    return F
# ------------------------------------------------------------------ where a thing is taken
# p: a point on its skin; n: from the palm into the thing; th: to which side the thumb is; z: which part of the hand lies there (-.15 middle of the palm, -.34 root of the fingers, -.7 finger tips); d: extra room
GRIPS={}
def G(name,grip='main',**k): GRIPS.setdefault(name,{})[grip]=dict(dict(z=-.32,d=.0,use=(1,1,1,1),thumb=True),**k)
def frame(g,flip):
    """thing -> hand, both in the size of the hand"""
    n=nz(np.array(g['n'],float)); x=np.array(g['th'],float)*(-1 if flip else 1); x=nz(x-n*(x@n)); y=-n; z=np.cross(x,y); A=np.stack([x,y,z],1); o=np.array(g['p'],float)*g['sc']+nz(np.array(g['th'],float))*g.get('sh',0.); org=o-A@np.array([g.get('x',0.)*(-1 if flip else 1),-PALM-g['d'],zmap(g['z'])]); H=np.eye(4); H[:3,:3]=A; H[:3,3]=org; return Matrix(H)   # hand -> thing (thing scaled)
_done={}
def taken(name,grip,ratio,flip,build):
    """(matrix hand -> scaled thing, bend of the fingers). ratio: size of the thing measured in hands"""
    key=(name,grip,round(ratio,3),flip)
    if key not in _done:
        body=_done.get(('b',name)) or _done.setdefault(('b',name),Body(build())); g=GRIPS.get(name,{}).get(grip) or auto(body); g=dict(g,sc=ratio); H=frame(g,flip); _done[key]=(H,hold(body,H.inverted(),ratio,g['use'],flip,thumb_on=g['thumb'],spread=g.get('spread'),start=g.get('start',0.),ty=g.get('ty')))
    return _done[key]
def auto(b):
    """no line in GRIPS: from the side, round the longest way"""
    s=b.hi-b.lo; c=(b.lo+b.hi)/2; ax=int(np.argmax(s)); u=np.eye(3)[ax]; k=0 if ax!=0 else 1; n=np.zeros(3); n[k]=-1; p=c.copy(); p[k]=b.hi[k]; return dict(p=p,n=n,th=u,z=-.32,d=0.,use=(1,1,1,1),thumb=True)

X_,Y_,Z_=(1,0,0),(0,1,0),(0,0,1)
G('cup',p=(-.315,0,.26),n=X_,th=Z_,z=-.33); G('cup','handle',p=(.53,0,.34),n=(-1,0,0),th=Z_,z=-.40,use=(1,1,1,1)); G('cup','under',p=(0,0,0),n=Z_,th=X_,z=-.26,d=.0)
G('glass',p=(-.185,0,.26),n=X_,th=Z_,z=-.33); G('milk',p=(-.225,0,.33),n=X_,th=Z_,z=-.34); G('bottle',p=(0,.26,.05),n=(0,-1,0),th=Z_,z=-.33)
G('rope',p=(0,.085,0),n=(0,-1,0),th=X_,z=-.35); G('rope','back',p=(0,.085,0),n=(0,-1,0),th=(-1,0,0),z=-.35); G('rope','pulll',p=(0,0,.085),n=(0,0,-1),th=(-1,0,0),z=-.35,sh=-.27); G('rope','pullr',p=(0,.085,0),n=(0,-1,0),th=X_,z=-.35,sh=-.27)      # two hands one behind the other, the left one from above, the right one from the side: hold=[('rope','LR',('pulll','pullr'),(0,-8,-120),1.15)] pulls a rope that comes from the front and leaves beside the right hip
G('bat',p=(0,.09,1.22),n=(0,-1,0),th=(0,0,-1),z=-.35); G('bat','low',p=(0,.09,.82),n=(0,-1,0),th=(0,0,-1),z=-.35)
G('cricketball',p=(0,.235,0),n=(0,-1,0),th=X_,z=-.36,spread=(.16,.05,-.06,-.18)); GRIPS['tennisball']=GRIPS['cricketball']; G('football',p=(-.68,0,0),n=X_,th=(0,1,0),z=-.30,spread=(.24,.07,-.08,-.26))
G('plate',p=(0,.60,.045),n=Z_,th=X_,z=-.60,d=.05,ty=-.30); G('plate','under',p=(.0,.30,.0),n=Z_,th=X_,z=-.26); G('plate','rim',p=(0,.60,.045),n=Z_,th=X_,z=-.60,d=.05,ty=-.30)
GRIPS['platefood']=GRIPS['plate']
G('pen',p=(0,.040,.24),n=(0,-1,-.15),th=(0,.25,-1),z=-.56,d=.15,use=(1,1,1,1),start=.55); GRIPS['pencil']={'main':dict(GRIPS['pen']['main'],p=(0,.08,.55))}
G('book',p=(-.20,.17,-.42),n=(0,-1,0),th=(-1,0,0),z=-.40); G('book','side',p=(0,0,-.66),n=(0,0,1),th=(0,-1,0),z=-.42); G('book','edge',p=(-.47,0,-.1),n=X_,th=(0,-1,0),z=-.30); G('book','under',p=(0,.17,0),n=(0,-1,0),th=Z_,z=-.34); G('openbook',p=(-.45,.08,-.58),n=(.0,-.5,.85),th=(-1,0,0),z=-.45); G('openbook','other',p=(.45,.08,-.58),n=(.0,-.5,.85),th=X_,z=-.45)
G('phone1',p=(0,.06,-.25),n=(0,-1,0),th=(0,0,1),z=-.26); GRIPS['phone2']=GRIPS['phone4']=GRIPS['phonev']=GRIPS['phone1']
G('paperbag',p=(0,0,.0),n=(0,0,-1),th=(0,-1,0),z=-.42,d=.0); G('umbrella',p=(0,.085,-.2),n=(0,-1,0),th=Z_,z=-.35); GRIPS['umbrellac']=GRIPS['umbrella']; G('umbrellac','mid',p=(0,.12,1.),n=(0,-1,0),th=Z_,z=-.35)
G('tiffin',p=(-.5,0,.27),n=X_,th=(0,0,1),z=-.26); G('spoon',p=(0,.06,-.05),n=(0,-1,0),th=Z_,z=-.50,d=.10,start=.3); G('money',p=(-.34,.0,0),n=(0,-1,0),th=(0,0,1),z=-.72,d=.20,use=(1,1,1,1),start=.4); G('key',p=(0,.03,.12),n=(0,-1,0),th=(0,0,1),z=-.70,d=.20,use=(1,.5,0,0),start=.4)

G('remote',p=(0,.13,-.12),n=(0,-1,0),th=Z_,z=-.30); G('jar',p=(-.62,0,.62),n=X_,th=Z_,z=-.30,spread=(.24,.07,-.08,-.26)); G('jar','lid',p=(0,0,1.36),n=(0,0,-1),th=X_,z=-.42,spread=(.20,.06,-.07,-.20)); G('jar','other',p=(.62,0,.62),n=(-1,0,0),th=Z_,z=-.30,spread=(.24,.07,-.08,-.26)); G('cookie',p=(-.23,0,0),n=X_,th=(0,-1,0),z=-.58,d=.10,start=.3); G('shoe1',p=(0,.36,.62),n=(0,-1,-.1),th=X_,z=-.36); G('chalk',p=(0,.05,.1),n=(0,-1,0),th=(0,.2,1),z=-.66,d=.16,start=.35)
G('satchel',p=(0,0,1.62),n=(0,0,-1),th=(0,-1,0),z=-.38); G('satchel','hug',p=(-.86,.1,.5),n=X_,th=Z_,z=-.30); G('satchel','hug2',p=(.86,.1,.5),n=(-1,0,0),th=Z_,z=-.30); G('briefbag',p=(0,0,1.75),n=(0,0,-1),th=(0,-1,0),z=-.38); G('tiffinc',p=(-.5,0,.27),n=X_,th=Z_,z=-.30); G('tiffinc','other',p=(.5,0,.27),n=(-1,0,0),th=Z_,z=-.30); G('tiffin','other',p=(.5,0,.27),n=(-1,0,0),th=Z_,z=-.26)
G('brick',p=(0,.0,-.24),n=Z_,th=(0,1,0),z=-.30); G('brick','other',p=(0,0,-.24),n=Z_,th=(0,-1,0),z=-.30); G('kite',p=(0,.05,-.1),n=(0,-1,0),th=X_,z=-.60,d=.1,start=.3); G('spool',p=(0,.16,0),n=(0,-1,0),th=X_,z=-.33); G('ticket',p=(-.30,0,0),n=(0,-1,0),th=(0,0,1),z=-.68,d=.18,start=.4); G('nib',p=(0,.03,.2),n=(0,-1,0),th=(0,.2,-1),z=-.68,d=.18,use=(1,1,.6,.5),start=.4)
G('momhand',p=(-.068*0+.0,.0,.0),n=X_,th=Z_,z=-.34); G('pillbox',p=(-.2,0,.2),n=X_,th=Z_,z=-.4); G('kettle',p=(0,0,1.62),n=(0,0,-1),th=(0,-1,0),z=-.36); G('polep',p=(0,.115,0),n=(0,-1,0),th=Z_,z=-.35); G('note4',p=(-.2,0,0),n=(0,-1,0),th=Z_,z=-.62,d=.14,start=.4); G('shirtx',p=(-.7,0,0),n=X_,th=(0,-1,0),z=-.34); G('glove',p=(0,.1,0),n=(0,-1,0),th=X_,z=-.4)
GRIPS['cricketball']['tips']=dict(GRIPS['cricketball']['main'],z=-.50); G('stack',p=(0,0,-.26),n=Z_,th=(0,1,0),z=-.24); G('stack','other',p=(0,0,-.26),n=Z_,th=(0,-1,0),z=-.24)
G('quilt','a',p=(1.0,-.30,.10),n=(0,.25,-1),th=(-1,0,0),z=-.42,spread=(.05,0,0,-.05)); G('quilt','b',p=(-.6,-.30,.10),n=(0,.25,-1),th=X_,z=-.42)
GRIPS['satchel2']=GRIPS['satchel']; GRIPS['tiffine']=GRIPS['tiffin']; GRIPS['umbrella']['low']=dict(GRIPS['umbrella']['main'],p=(0,.085,-.42))
G('guitar','neck',p=(0,-.065,1.75),n=(0,-1,0),th=Z_,z=-.36); G('guitar','low',p=(0,-.065,.75),n=(0,-1,0),th=Z_,z=-.36); G('teddy',p=(-.42,0,-.05),n=X_,th=Z_,z=-.30); G('teddy','other',p=(.42,0,-.05),n=(-1,0,0),th=Z_,z=-.30); G('fish',p=(0,.16,.5),n=(0,-1,0),th=Z_,z=-.34)

ROUND={'cup','glass','jar','plate','cricketball','football','kettle','cookie','bowl','bucket','pot','lantern','torch','ball','candle','mug'}   # may stand turned any way: nobody sees a difference
def pair(name,gr):
    """two hands on one round thing never take the same spot: one from the left, one from the right. Returns the names of the two grips (left hand, right hand)"""
    if isinstance(gr,(tuple,list)) and gr[0]!=gr[1]: return tuple(gr)
    g0=gr[0] if isinstance(gr,(tuple,list)) else gr; g=GRIPS.get(name,{}).get(g0)
    if g is None: return (g0,g0)
    if name not in ROUND:      # a handle, a bat, a box: beside each other
        for q,sx in(('_l',-1),('_r',1)): GRIPS[name].setdefault(g0+q,dict(g,sh=sx*.29))
        return (g0+'_l',g0+'_r')
    if abs(g['n'][2])>.7:      # from above or below: beside each other
        for q,sx in(('_l',-1),('_r',1)): GRIPS[name].setdefault(g0+q,dict(g,p=(g['p'][0]+sx*.0,g['p'][1],g['p'][2]),th=(sx*-1.,0,0) if abs(g['th'][0])>.5 else g['th']))
        return (g0+'_l',g0+'_r') if g0+'_l' in GRIPS[name] else (g0,g0)
    r=math.hypot(g['p'][0],g['p'][1]); long_=abs(g['p'][2])<1e-6 and name in('rope','polep')
    for q,sx in(('_l',-1),('_r',1)): GRIPS[name].setdefault(g0+q,dict(g,p=(sx*r,0,g['p'][2]),n=(-sx,0,0)) if name!='cup' else dict(g,p=(0,sx*r,g['p'][2]),n=(0,-sx,0)))
    return (g0+'_l',g0+'_r')
