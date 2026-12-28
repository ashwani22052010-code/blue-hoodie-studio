"""Hands with real fingers. A hand is 4 fingers of 3 joints and a thumb of 3 joints. A thing is taken like this: the palm goes to the place
written in GRIPS, then every finger bends joint after joint until it touches the real surface of the thing, and the thumb looks for the best
place to press from the other side. Nothing is drawn by hand, so any new thing only needs one line in GRIPS (or none: grip='auto').
Hand space: wrist at z=0, fingers towards -z, the palm looks to -y, the thumb is at +x (the left hand is the mirror image)."""
import math,numpy as np
from mathutils import Matrix,Vector
from mathutils.bvhtree import BVHTree
from toon import sweep,blob
from scipy.interpolate import PchipInterpolator
R_=.077; RT=.088                              # how thick a finger and the thumb are
BASE=np.array([(.218,-.005,-.345),(.073,.0,-.37),(-.073,.0,-.362),(-.214,-.005,-.325)]); LEN=np.array([.335,.375,.355,.285]); SEG=np.array([.42,.32,.26]); TB=np.array([.195,-.03,-.09]); TL=np.array([.185,.155,.125])      # short, round fingers
nz=lambda v: v/np.linalg.norm(v)
def F_(c,s=(.10,.03,-.03,-.10),th=((.62,-.42,-.66),(.45,-.42,-.79),(.30,-.45,-.84))):
    """c: bend of each finger, one number or three joints"""
    A=np.array([x if hasattr(x,'__len__') else (x*.62,x*1.05,x*.80) for x in c],float); return np.concatenate([A.ravel(),np.array(s,float),np.array([nz(np.array(t,float)) for t in th]).ravel()])
OPP=((.45,-.80,-.40),(-.10,-.75,-.65),(-.60,-.35,-.72)); OUT=((.86,-.20,-.47),(.80,-.18,-.57),(.74,-.16,-.65)); UP=((.80,-.10,.05),(.85,.05,.30),(.80,.12,.45))
SHAPE=dict(chin=F_(((.35,.55,.35),(1.20,1.45,.9),(1.28,1.50,.95),(1.25,1.55,.95)),(.10,0,0,0),((.70,-.62,-.35),(.45,-.62,-.64),(.30,-.55,-.78))),relax=F_((.30,.36,.42,.50),(.08,.02,-.03,-.09)),open=F_((.02,.0,.0,.04),(.24,.07,-.08,-.26),OUT),fist=F_(((1.25,1.55,.95),(1.30,1.55,.95),(1.30,1.55,.95),(1.25,1.55,.95)),(0,0,0,0),((.30,-.90,-.32),(-.30,-.72,-.62),(-.86,-.10,-.50))),
 point=F_((.02,(1.30,1.55,.95),(1.30,1.55,.95),(1.25,1.55,.95)),(0,0,0,0),((.30,-.90,-.32),(-.30,-.72,-.62),(-.86,-.10,-.50))),grip=F_((.75,.75,.78,.80),(.03,.01,-.01,-.03),OPP),flat=F_((.10,.08,.08,.12),(.05,.015,-.015,-.05),((.80,-.18,-.57),(.62,-.16,-.77),(.45,-.14,-.88))),claw=F_((.55,.55,.55,.55),(.26,.08,-.08,-.26),((.80,-.45,-.40),(.55,-.60,-.58),(.30,-.62,-.72))),
 thumb=F_(((1.25,1.55,.95),(1.30,1.55,.95),(1.30,1.55,.95),(1.25,1.55,.95)),(0,0,0,0),UP),ok=F_(((.85,.95,.35),.12,.06,.04),(.0,.05,-.08,-.24),((.55,-.70,-.46),(.10,-.62,-.78),(-.05,-.30,-.95))),pinch=F_(((.80,.85,.35),(.95,1.0,.45),(1.20,1.40,.80),(1.25,1.5,.9)),(0,0,0,0),((.55,-.70,-.46),(.05,-.66,-.75),(-.05,-.35,-.93))),
 wrap=F_((1.05,1.05,1.08,1.10),(.02,.0,-.0,-.02),OPP),peace=F_((.03,.02,(1.30,1.55,.95),(1.25,1.55,.95)),(.22,-.10,0,0),((.30,-.90,-.32),(-.30,-.72,-.62),(-.86,-.10,-.50))),cup=F_((.42,.45,.45,.48),(.03,.01,-.01,-.03),((.80,-.35,-.48),(.62,-.45,-.64),(.45,-.45,-.77))),pre=F_((.28,.26,.27,.32),(.15,.05,-.05,-.16),((.62,-.62,-.48),(.42,-.66,-.62),(.22,-.62,-.75))))
_mix={}
def shape(k):
    """a name, numbers, or ('mix',a,b,f)"""
    if isinstance(k,str): return SHAPE.get(k,SHAPE['relax'])
    if isinstance(k,tuple) and len(k)==4 and k[0]=='mix': a,b=shape(k[1]),shape(k[2]); return a+(b-a)*k[3]
    return np.asarray(k,float)
def mixed(a,b,f): return b if f>=1 else a if f<=0 or a is b else ('mix',a,b,round(float(f),3))
def finger(F,i):
    """the joints and the tip of finger i"""
    a=F[i*3:i*3+3]; sp=F[12+i]; p=BASE[i].copy(); P=[p]; ang=0; sd=np.array([math.sin(sp),0,-math.cos(sp)])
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
def grids(k,flip,fine=1):
    F=shape(k); g=[]
    z=np.array([.12,.03,-.08,-.20,-.31,-.40,-.43]); P=np.stack([z*0+np.array([0,0,.004,.004,.002,0,0]),np.array([0,0,0,.0,.0,-.004,-.004]),z],1)[::-1]; q=np.linspace(0,1,7); t=np.linspace(0,1,25); f_=lambda y:PchipInterpolator(q,np.array(y))(t)      # many rings: round also in a close-up
    g.append((sweep(np.stack([f_(P[:,j]) for j in range(3)],1),f_([.140,.158,.222,.272,.288,.280,.262][::-1]),f_([.108,.114,.132,.138,.128,.104,.092][::-1]),40,ex=2.4),0))
    T=thumb(F); m0=(T[0]+T[1])/2; g.append((sweep(np.array([[.09,-.02,.0],TB*[.8,1,1]+[0,-.01,-.02],T[0]*.45+T[1]*.55]),[.095,.124,.100],[.10,.118,.100],28),0,None,.5))      # the ball of the thumb
    for i in range(4): Q=round_(finger(F,i)); Q=np.concatenate([[Q[0]+[0,.0,.07]],Q]); g.append((sweep(Q,np.interp(np.linspace(0,1,len(Q)),[0,.35,.62,.85,1],[.077,.079,.077,.077,.072]),m=22),0))
    Q=round_(T); g.append((sweep(Q,np.interp(np.linspace(0,1,len(Q)),[0,.5,.8,1],[.092,.087,.090,.079]),m=22),0))
    if flip: g=[(a[0]*np.array([-1,1,1]),*a[1:]) for a in g]
    return g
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
    def dist(s,p):
        best=9.
        for t in s.T:
            h=t.find_nearest(Vector(p),1.2)
            if h[0] is None: continue
            d=h[3]; v=Vector(p)-h[0]
            if v.dot(h[1])<0 and d<.6: d=-d
            best=min(best,d)
        return best
def hold(body,M,sc,use=(1,1,1,1),flip=False,stop=(1.55,1.75,1.25),thumb_on=True,spread=None,start=0.,ty=None):
    """M: thing -> hand (thing already scaled by sc). Returns the bend of all fingers when they lie on the thing"""
    I=np.array(M.inverted()) ; f=np.array([-1.,1,1]) if flip else np.ones(3)
    D=lambda p: body.dist(((I[:3,:3]@(p*f))+I[:3,3])/sc)*sc
    F=SHAPE['wrap'].copy(); rest=SHAPE['relax']; F[12:16]=spread if spread is not None else (.05,.015,-.015,-.05)
    near=0
    for i in range(4):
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
                if min(D(TB+d1*TL[0]*t) for t in(.6,1.))<RT*.85: continue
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
                        cost=abs(e3)*7+abs(e2)*1.2+b*.05+(.25 if sg<0 else 0)+np.linalg.norm(p3-tip)*.28+max(0,.10-np.min(np.linalg.norm(np.concatenate([finger(F,i) for i in range(4)])-p3,axis=1)))*8+.10*abs(d1[0]-.45)+(0 if ty is None else 4*max(0,p3[1]-ty))
                        if best is None or cost<best[0]: best=(cost,d1,d2,d3)
        if best: F[16:25]=np.concatenate(best[1:])
    return F
# ------------------------------------------------------------------ where a thing is taken
# p: a point on its skin; n: from the palm into the thing; th: to which side the thumb is; z: which part of the hand lies there (-.15 middle of the palm, -.34 root of the fingers, -.7 finger tips); d: extra room
GRIPS={}
def G(name,grip='main',**k): GRIPS.setdefault(name,{})[grip]=dict(dict(z=-.32,d=.0,use=(1,1,1,1),thumb=True),**k)
def frame(g,flip):
    """thing -> hand, both in the size of the hand"""
    n=nz(np.array(g['n'],float)); x=np.array(g['th'],float)*(-1 if flip else 1); x=nz(x-n*(x@n)); y=-n; z=np.cross(x,y); A=np.stack([x,y,z],1); o=np.array(g['p'],float)*g['sc']+nz(np.array(g['th'],float))*g.get('sh',0.); org=o-A@np.array([g.get('x',0.)*(-1 if flip else 1),-.112-g['d'],g['z']]); H=np.eye(4); H[:3,:3]=A; H[:3,3]=org; return Matrix(H)   # hand -> thing (thing scaled)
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
G('cup',p=(-.315,0,.33),n=X_,th=Z_,z=-.33); G('cup','handle',p=(.53,0,.34),n=(-1,0,0),th=Z_,z=-.40,use=(1,1,1,1)); G('cup','under',p=(0,0,0),n=Z_,th=X_,z=-.26,d=.0)
G('glass',p=(-.185,0,.26),n=X_,th=Z_,z=-.33); G('milk',p=(-.225,0,.33),n=X_,th=Z_,z=-.34); G('bottle',p=(0,.26,.05),n=(0,-1,0),th=Z_,z=-.33)
G('rope',p=(0,.085,0),n=(0,-1,0),th=X_,z=-.35); G('rope','back',p=(0,.085,0),n=(0,-1,0),th=(-1,0,0),z=-.35)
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
