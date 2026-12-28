"""Taking, holding, handing over, touching. In a person's cast entry:
 hold=[('cup','R','main',(0,0,0),1.)]        the thing stays in the hand; the numbers turn the THING (degrees, seen from its owner), the hand turns to fit
      a sixth value (q0,q1) = only then; 'LR' with grips ('left grip','right grip') = both hands
 take=[dict(th='cup',hand='R',grip='main',s=1.,keys=[(q,(x,y,z),(ex,ey,ez)),...],on=(q0,q1),t=.4,world=1)]
      the thing has its own way (keys; world=1: places of the set, else seen from its owner); the hand reaches out, the fingers open, close at q0, open again at q1
 touch=[dict(hand='R',who='boy',at='cheek|shoulder|back|head|hand|arm',on=(q0,q1),t=.4,off=(0,0,0))]     n=(x,y,z) in the world: from which side the palm lies on it, (0,0,1) = from above
The body leans by itself when the arm is too short, the eyes go to the thing first (life.py)."""
import math,numpy as np,bpy
from mathutils import Matrix,Vector,Euler
import hands
sm=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x))); R=math.radians
def is_new(h): return len(h)>2 and isinstance(h[2],(str,tuple)) and not (isinstance(h[2],tuple) and h[2] and isinstance(h[2][0],(int,float)))
def path(K,q,D):
    """where the thing is: eased from key to key, with a small overshoot at the end of quick moves"""
    if q<=K[0][0]: return Vector(K[0][1]),Euler([R(x) for x in K[0][2]]).to_quaternion()
    for a,b in zip(K[:-1],K[1:]):
        if q<b[0]:
            f=(q-a[0])/(b[0]-a[0]); f=sm(f); A,B=Vector(a[1]),Vector(b[1]); arc=b[3] if len(b)>3 else .10*(B-A).length; p=A.lerp(B,f); p.z+=arc*math.sin(math.pi*f); return p,Euler([R(x) for x in a[2]]).to_quaternion().slerp(Euler([R(x) for x in b[2]]).to_quaternion(),f)
    return Vector(K[-1][1]),Euler([R(x) for x in K[-1][2]]).to_quaternion()
def twist(c,i):
    """how far the forearm is wrung (degrees). 0: the thumb looks to the side to which the elbow bends, as when somebody holds a cup. A real arm goes about 90 either way; beyond 115 it looks broken"""
    if not c.sew[i] or i>=len(c.wr): return 0.
    S,E,W=(np.array(v,float) for v in c.sew[i]); f=W-E; f/=np.linalg.norm(f)+1e-9; t=S-E; t=t-f*(t@f); l=np.linalg.norm(t)
    if l<.30: return 0.      # a straight arm turns from the shoulder
    th=c.wr[i][1]@np.array([-1. if i==0 else 1.,0,0]); th=th-f*(th@f); n=np.linalg.norm(th)
    return 0. if n<.35 else math.degrees(math.acos(max(-1.,min(1.,float(t@th/l/n)))))
def rootm(x,y,z,r): return Matrix.Translation((x,y,z))@Matrix.Rotation(r,4,'Z')
def thing(e,s,k,d,q,D,sc):
    """world matrix (no scale) of a thing that is taken"""
    p,o=path(d['keys'],q,D); M=Matrix.Translation(p)@o.to_matrix().to_4x4()
    if d.get('world'): return M
    x,y,z,r=e.root(s,k,q*D,q); return rootm(x,y,z,r)@Matrix.Translation(p*sc)@o.to_matrix().to_4x4()
def focus(e,s,k,a,q,D,sc):
    """[(from, to, point)] what the eyes must look at, in seconds"""
    o=[]
    for d in a.get('take',[]):
        t0=d.get('on',(0,1))[0]
        if t0>0: p,_=path(d['keys'],t0,D); M=thing(e,s,k,dict(d,keys=[(0,tuple(p),(0,0,0))]),t0,D,sc); w=d.get('t',.45); o.append((t0*D-w-.22,t0*D+d.get('stare',.30),tuple(M.translation)))
    return o
def weight(d,q,D):
    """how far the hand is on its way, how far the fingers are closed"""
    q0,q1=d.get('on',(0,1)); t=d.get('t',.45); u=q*D; a=1. if q0<=0 else sm((u-(q0*D-t))/t); c=1. if q0<=0 else sm((u-(q0*D-.10))/d.get('ct',.16))      # ct: seconds in which the fingers close (longer in a close-up: one sees them wind round)
    if q1<1: a*=1-sm((u-q1*D-.10)/t); c*=1-sm((u-q1*D)/.16)
    return a,c
def spot(T,c,at,sd,off):
    """a place on somebody's body: point and the way out of the skin, in the world"""
    M=c.root.matrix_world; b=c.b; Rh=np.array(Euler((c.P.hp,c.P.hl,c.P.ht)).to_matrix())
    if at in('cheek','head','forehead'):
        n={'cheek':(sd*.80,-.52,-.28),'head':(sd*.25,.10,.95),'forehead':(0,-.75,.62)}[at]; n=np.array(n,float)+np.array(off,float); n/=np.linalg.norm(n); p=c.hc+Rh@n*(1.03 if at!='head' else 1.10); n=Rh@n
    elif at=='shoulder': p=c.at(.90,sd*.62*b.w,-.02)+np.array([0,0,.16*b.aw]); n=np.array([sd*.35,-.1,.92])
    elif at=='arm': p=c.at(.62,sd*.95*b.w,-.05); n=np.array([sd,-.15,.1])
    elif at=='back': n=np.array([sd*.1,1.,0.]); p=c.surf(.72,math.pi-sd*.30,.06)
    elif at=='hand':
        i=0 if sd<0 else 1; L,Rm=c.wr[i]; p=L+Rm@(np.array([0,.02,-.28])*b.hand); n=Rm@np.array([0,1.,0])
    else: p=np.array(at,float); n=np.array([0,-1.,0])
    p=np.array(p)+(0 if at in('cheek','head','forehead') else np.array(off,float)); return M@Vector(p),(M.to_3x3()@Vector(n)).normalized()
ROUND=hands.ROUND
FLAT={'openbook','phone1','phone2','phone4','phonev','ticket','money','note4','guitar','satchel','satchel2','paperbag','teddy','map'}      # must keep their face to the camera
_yaw={}
def turned(T,s,k,c,d,j,D,sc,hs,B):
    """how far the thing is turned round itself so that no wrist has to break: once for the whole shot"""
    if 'yaw' in d: return R(d['yaw'])
    if d['th']=='finger': return 0.      # a finger, a rope, a pole that stays where it is
    key=(id(T),s['i'],k,j)
    if key in _yaw: return _yaw[key]
    q0=d.get('on',(0,1))[0]; q1=min(1.,d.get('on',(0,1))[1]); Q=[q0+(q1-q0)*f for f in(.03,.35,.7,1.)]; H_=d.get('hand','R'); gr=d.get('grip','main'); gr=gr if isinstance(gr,(tuple,list)) else (gr,)*2; gr=hands.pair(d['th'],gr) if len(H_)==2 else gr; S_=d.get('s',1.); size=S_*(sc if d.get('own',1) else 1)/1.1; lim=180 if d['th'] in ROUND else 25 if d['th'] in FLAT else 60; best=None; b=c.b; Hh=3.82*b.leg
    for deg in range(-lim,lim+1,15 if lim>30 else 12):
        cost=.05*abs(deg)/60
        for q in Q:
            x,y,z,r=T.ep.root(s,k,q*D,q); Mi=rootm(x,y,z,r).inverted(); M=thing(T.ep,s,k,d,q,D,sc)@Matrix.Rotation(R(deg),4,'Z')
            for i in(0,1):
                if 'LR'[i] not in H_: continue
                sd=-1 if i==0 else 1; H,_=hands.taken(d['th'],gr[i],size/hs,i==0,B[d['th']]); W=M@Matrix.Diagonal((hs,hs,hs,1))@H; P=np.array((Mi@W).translation)/sc; Rh=np.array((Mi.to_3x3()@M.to_3x3()@H.to_3x3().normalized())); ps=s['cast'][k]; hz=(ps['seat']/sc-Hh*.55 if ps.get('seat') is not None else 0); S0=np.array([sd*.72*b.w,-.1,max(.2,Hh+hz)+2.0*b.tor]); f=P-S0; l=np.linalg.norm(f)+1e-6; f=f/l
                po=-Rh[:,2]; an=math.acos(max(-1,min(1,float(f@po)))); sw=math.acos(max(-1.,min(1.,l/(2.16*b.arm)))); cost+=max(0,an-sw-.75)**2*3+max(0,-po[1]*-1-.2)**2*.8*(1 if po[1]>.2 else 0)+(max(0,P[1]+.55)**2*2 if abs(P[0])<1 else 0)+max(0,-sd*P[0]-.35)*.35
        if best is None or cost<best[0]-1e-6: best=(cost,deg)
    if len(_yaw)>5000: _yaw.clear()
    _yaw[key]=R(best[1]); return _yaw[key]
def turnedh(c,p,n,m,gr,O,size,hs,B,both):
    """the same for a round thing that stays in the hand"""
    key=('h',id(c),n,gr,m,both,round(sum(p['aL'])+sum(p['aR']),1),round(p.get('pz',0),1),tuple(round(x,2) for v in O for x in v))
    if key in _yaw: return _yaw[key]
    b=c.b; best=None; Hh=3.82*b.leg
    for deg in range(-180,181,20):
        O2=O@Matrix.Rotation(R(deg),3,'Z'); cost=.05*abs(deg)/60
        for i in((0,1) if both else (m,)):
            sd=-1 if i==0 else 1; H,_=hands.taken(n,gr[i],size/hs,i==0,B[n]); Rh=np.array(O2@H.to_3x3().normalized()); W=c.fit(np.array(p['aL'] if m==0 else p['aR'])) if not hasattr(c,'H') is False else np.array(p['aL'] if m==0 else p['aR'],float); S0=np.array([sd*.72*b.w,-.1,Hh+2.0*b.tor]); f=W-S0; l=np.linalg.norm(f)+1e-6; f=f/l; po=-Rh[:,2]; an=math.acos(max(-1,min(1,float(f@po)))); sw=math.acos(max(-1.,min(1.,l/(2.16*b.arm)))); cost+=max(0,an-sw-.75)**2*3+max(0,po[1])**2*1.2+(max(0,Rh[:,1]@np.array([sd,0,0])*-1)*.0)+(.5*max(0,(-Rh[:,1])@np.array([sd,0,0])) if both else 0)
        if best is None or cost<best[0]-1e-6: best=(cost,deg)
    if len(_yaw)>5000: _yaw.clear()
    _yaw[key]=R(best[1]); return _yaw[key]
def finger_of(T,d):
    """the real finger of somebody else, as the thing that is taken: (matrix, size). d['of']=(who, 'L'|'R', which finger 0 1 2, where along it 0..1)"""
    who,h,j,u=(*d['of'],0,.55)[:4] if len(d['of'])<4 else d['of']; o=T.C[who]; i='LR'.index(h); R3=o.root.matrix_world; hd=o.hand[i].o; q=hands.finger(hands.shape(o.kh[i]),j)*(np.array([-1,1,1]) if i==0 else 1); W=R3@hd.matrix_basis; P=[W@Vector(x) for x in q]; X=(P[-1]-P[0]).normalized(); Z=Vector((0,0,1)); Z=(Z-X*Z.dot(X)).normalized(); Y=Z.cross(X); M=Matrix((X,Y,Z)).transposed().to_4x4(); M.translation=P[0]+(P[-1]-P[0])*u; return M,hands.R_*W.to_scale()[0]/.10
def plan(T,s,k,c,a,p,q,D):
    """what each hand has to do now: {0|1: dict(P,R,w,F)} in the space of the person, and the things to draw"""
    e=T.ep; x,y,z,r=p['x'],p['y'],p['z'],p['rot']; sc=p['sc']*c.sc; Mr=rootm(x,y,z,r); Mi=Mr.inverted(); hs=1.08*c.b.hand*sc; A={}; TH=[]; B=__import__('things').BUILD
    def fing(i,F,cl): kd=p['kL' if i==0 else 'kR']; return F if cl>=1 else hands.shape(hands.mixed(hands.shape(kd),hands.SHAPE['pre'],min(1,cl*2))) if cl<.5 else hands.shape('pre')+(F-hands.shape('pre'))*(cl*2-1)
    for j_,d in enumerate(a.get('take',[])):
        M=thing(e,s,k,d,q,D,sc)@Matrix.Rotation(turned(T,s,k,c,d,j_,D,sc,hs,B),4,'Z'); w,cl=weight(d,q,D); S_=d.get('s',1.); size=S_*(sc if d.get('own',1) else 1)/1.1
        if d.get('of') and d['of'][0] in s['cast']: M,size=finger_of(T,d)
        if q>=d.get('show',(0,1.01))[0] and q<d.get('show',(0,1.01))[1]: TH.append(['w',d['th'],M,size,(d.get('hand','R') if w>0 and cl>.02 and q>=d.get('on',(0,1))[0]-1e-6 else ''),M.copy(),min(1.,cl)])
        H_=d.get('hand','R'); gr=d.get('grip','main'); gr=gr if isinstance(gr,(tuple,list)) else (gr,)*2; gr=hands.pair(d['th'],gr) if len(H_)==2 else gr
        for i in(0,1):
            if 'LR'[i] not in H_ or w<=0: continue
            H,F=hands.taken(d['th'],gr[i],size/hs,i==0,B[d['th']]); W=M@Matrix.Diagonal((hs,hs,hs,1))@H; L=Mi@W; A[i]=dict(P=np.array(L.translation)/sc,R=np.array((M.to_3x3()@H.to_3x3()).normalized()) if 0 else np.array((Mi.to_3x3()@M.to_3x3()@H.to_3x3().normalized())),w=w,F=(lambda i=i,F=F,cl=cl:fing(i,F,min(1,cl))),must=w>=.999,own=q>d.get('on',(0,1))[0]+.02 or d.get('on',(0,1))[0]<=0)
    for h in a.get('hold',[]):
        if not is_new(h): continue
        n,w_,gr,eu=h[:4]; S_=h[4] if len(h)>4 else 1.; win=h[5] if len(h)>5 else None
        if win and not win[0]<=q<win[1]: continue
        size=S_*sc/1.1; gr=gr if isinstance(gr,(tuple,list)) else (gr,)*2; gr=hands.pair(n,gr) if w_=='LR' else gr; O=Euler([R(v) for v in eu]).to_matrix(); m=0 if w_=='L' else 1
        if n in ROUND: O=O@Matrix.Rotation(turnedh(c,p,n,m,gr,O,size,hs,B,w_=='LR'),3,'Z')
        H,F=hands.taken(n,gr[m],size/hs,m==0,B[n]); A[m]=dict(P=None,R=np.array(O@H.to_3x3().normalized()),w=1.,F=(lambda F=F:F),must=False); TH.append(('h',n,m,H,size,O,gr,w_))
    for d in a.get('touch',[]):
        o=T.C.get(d['who']); 
        if o is None or d['who'] not in s['cast'] or not hasattr(o,'hc'): continue
        w,cl=weight(d,q,D); i='LR'.index(d.get('hand','R'))
        if w<=0: continue
        me=Mr.translation; op=o.root.matrix_world.translation; sd=d.get('side'); 
        if sd is None: v=o.root.matrix_world.inverted()@me; sd=1 if v.x>=0 else -1
        P,n=spot(T,o,d['at'],sd,d.get('off',(0,0,0))); n=Vector(d['n']).normalized() if d.get('n') else n; f=Vector(d.get('fing',(0,0,1))) if d['at'] in('cheek',) else (P-me).to_3d(); f=f-n*f.dot(n); f=f.normalized() if f.length>1e-3 else Vector((0,0,1)); yy=n; zz=-f; xx=yy.cross(zz); Rw=Matrix((xx,yy,zz)).transposed()     # palm (-y) looks into the skin, fingers go along f
        rub=d.get('rub',0)*math.sin(q*D*5.5); org=P+n*((hands.PALM+.010)*hs)-Rw@Vector((0,0,hands.zmap(-.36)*hs))+Rw@Vector((rub*hs,0,0)); kind=d.get('k',{'cheek':'cup','shoulder':'cup','back':'flat','head':'cup','hand':'wrap','arm':'cup','forehead':'flat'}.get(d['at'],'flat')); L=Mi@org
        A[i]=dict(P=np.array(L)/sc,R=np.array(Mi.to_3x3()@Rw),w=w,F=(lambda i=i,kind=kind,w=w:hands.shape(hands.mixed(hands.shape(p['kL' if i==0 else 'kR']),hands.shape(kind),w))),must=w>=.999,own=1,touch=d['who'])
    return A,TH
def lean(c,p,A,pose):
    """the arm is too short: the body helps"""
    m=0.
    for _ in range(12):
        g=[c.short[i]*min(1.,d['w']*1.3)**1.5 for i,d in A.items() if d['P'] is not None and d['w']>.001]
        if not g: return 0.
        v=max(g,key=np.linalg.norm); m=float(np.linalg.norm(v))
        if m<.02: return m
        f=max(-1.2,min(1.2,-v[1])); h=max(-1.2,min(1.2,v[0])); dn=max(0,-v[2])
        p['cp']=max(-.25,min(1.25,p.get('cp',0)+f*.24+dn*.16)); p['ct']=max(-.8,min(.8,p.get('ct',0)+h*.18)); p['cl']=max(-.35,min(.35,p.get('cl',0)+h*.12)); p['py']=max(-1.1,min(.6,p.get('py',0)-f*.16)); p['px']=max(-.8,min(.8,p.get('px',0)+h*.22)); p['pz']=max(min(-2.0 if p.get('pz',0)>-1.9 else -2.75,p.get('pz',0)),p.get('pz',0)-max(0,dn-.15)*.35); pose()
    return m
def apart(T,s,k,c,p,pose):
    """heads never melt together: who comes later gives way, a little sideways and back"""
    for _ in range(4):
        me=c.root.matrix_world@Vector(c.hc); r=c.sc*p['sc']*1.06; bad=None
        for n,o in T.C.items():
            if n==k or n not in s['cast'] or not hasattr(o,'hc') or getattr(o,'when',None)!=(s['i'],p['t']) or s['cast'][n].get('ride') or s['cast'][k].get('ride'): continue
            w=o.root.matrix_world@Vector(o.hc); d=me-w; g=r+o.sc*o.P.sc*1.06-d.length
            if g>.01 and (bad is None or g>bad[0]): bad=(g,d)
        if bad is None: return
        g,d=bad; d.z=0; d=d.normalized() if d.length>1e-3 else Vector((1,0,0)); p['x']+=d.x*g*1.05; p['y']+=d.y*g*1.05; p['cp']=p.get('cp',0)*.9; pose()
def put(T,c,p,TH):
    for h in TH:
        if h[1]=='finger': continue      # somebody's finger: the hand closes round it, but it is drawn with its own hand
        if h[0]=='w': T.P.t.put(h[1],h[2],h[3]); continue
        _,n,m,H,size,O,gr,w_=h; o=c.hand[m].o; r=c.root.matrix_world; W=r@o.matrix_basis; hs=W.to_scale()[0]; Rw=W.to_3x3().normalized().to_4x4(); M=Matrix.Translation(W.translation)@Rw@Matrix.Diagonal((hs,hs,hs,1))@H.inverted(); M=Matrix.Translation(M.translation)@M.to_3x3().normalized().to_4x4(); T.P.t.put(n,M,size); c.last_thing=(n,M,size)
def second(T,c,p,A,TH,B):
    """the other hand of a thing held with both: it goes to its own grip"""
    ch=False; r=c.root.matrix_world
    for h in TH:
        if h[0]!='h' or h[7]!='LR': continue
        _,n,m,H,size,O,gr,w_=h; o=c.hand[m].o; W=r@o.matrix_basis; hs=W.to_scale()[0]; M=W.normalized().to_4x4() if 0 else Matrix.Translation(W.translation)@W.to_3x3().normalized().to_4x4()@Matrix.Diagonal((hs,hs,hs,1))@H.inverted(); M=Matrix.Translation(M.translation)@M.to_3x3().normalized().to_4x4(); i=1-m; H2,F2=hands.taken(n,gr[i],size/hs,i==0,B[n]); W2=M@Matrix.Diagonal((hs,hs,hs,1))@H2; L=r.inverted()@W2; A[i]=dict(P=np.array(L.translation),R=np.array((r.to_3x3().normalized().inverted()@M.to_3x3()@H2.to_3x3().normalized())),w=1.,F=(lambda F=F2:F),must=True); ch=True
    return ch
