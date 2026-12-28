"""Bodies are hard. After every pose this file looks where a hand, a forearm or the thing in a hand has gone INTO something (own head, own body, the
other arm, the thighs, another person, a wall or a table) and moves it out again, the way a real arm would be stopped: the hand stays on the skin, the
elbow swings out, the body leans back. measure() gives the same numbers to studio/check.py. All lengths are in the space of the person."""
import math,numpy as np
from mathutils import Matrix,Vector,Euler
import hands
GAP=.035                                                                   # room for the ink line between two skins
def hom(M): return np.array(M,float)
def tf(M,P): return P@M[:3,:3].T+M[:3,3]
# ------------------------------------------------------------------ what a body is made of
def cloth(c):
    o=c.o; return .30 if o.get('shawl') else .16 if o.get('jacket') else .07
def torso_depth(c,P,g=None):
    """how deep are these points in the body: (depth>0 inside, the way out)"""
    g=cloth(c) if g is None else g; Q,F=c.Q,c.F; n=len(Q); d=np.linalg.norm(P[:,None]-Q[None],axis=2); i=d.argmin(1); L=np.einsum('nji,nj->ni',F[i],P-Q[i]); v=np.clip(i/(n-1)+L[:,2]/c.TL,-.12,1.03); over=np.maximum(0,(i/(n-1)+L[:,2]/c.TL)-1.0)*c.TL; under=np.maximum(0,-.12-(i/(n-1)+L[:,2]/c.TL))*c.TL
    top=np.clip((1.0-v)/.12,.30,1.); rx=(c.rx(v)+g)*np.sqrt(top); fr=c.ry(v)+g+c.fb(v); bk=c.ry(v)+g+c.bb(v); ry=np.where(L[:,1]<0,fr,bk)*np.sqrt(top); x,y=L[:,0]/rx,L[:,1]/ry; r=(np.abs(x)**2.25+np.abs(y)**2.25)**(1/2.25)+1e-6; ins=(r<1)&(over<=0)&(under<=0)
    # the nearest way out: along the ellipse's own normal
    N=np.stack([np.sign(x)*np.abs(x)**1.25/rx,np.sign(y)*np.abs(y)**1.25/ry],1); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; gr=np.abs(N[:,0]*x/ (r*rx)+N[:,1]*y/(r*ry))+1e-6; dep=np.where(ins,(1-r)/gr,0.); dep=np.minimum(dep,np.maximum(rx,ry)); W=np.einsum('nij,nj->ni',F[i],np.concatenate([N,np.zeros((len(P),1))],1)); return dep,W
def ball_depth(C,r,P):
    d=P-C; l=np.linalg.norm(d,axis=1)+1e-9; return np.maximum(0,r-l),d/l[:,None]
def seg_near(A,B,P):
    """nearest points on the line pieces A->B for every P: (m pieces, n points)"""
    D=B-A; t=np.clip(((P[None]-A[:,None])*D[:,None]).sum(2)/((D*D).sum(1)[:,None]+1e-9),0,1); X=A[:,None]+D[:,None]*t[...,None]; V=P[None]-X; return V,np.linalg.norm(V,axis=2)
def caps_depth(S,P,pr=0.):
    """S: (A,B,radius) pieces; P points with own radius pr"""
    if not len(S[0]) or not len(P): return np.zeros(len(P)),np.zeros((len(P),3))
    V,l=seg_near(S[0],S[1],P); dep=S[2][:,None]+pr-l; k=dep.argmax(0); j=np.arange(len(P)); d=np.maximum(0,dep[k,j]); return d,V[k,j]/(l[k,j][:,None]+1e-9)
_cap={}
def hand_caps(F,flip):
    """a hand as short round pieces, in hand space"""
    k=(tuple(np.round(F,2)),flip)
    if k not in _cap:
        if len(_cap)>4000: _cap.clear()
        A=[];B=[];R=[]
        if hands.VER==2: A.append(hands.BALL+[0,0,.004]); B.append(hands.BALL-[0,0,.004]); R.append(hands.BR*.98)
        for x in(-.13,0,.13) if hands.VER<2 else (): A.append((x,.0,-.02 if x else .10)); B.append((x*1.25,.0,-.36)); R.append(.098)
        for i in range(hands.N): P=hands.finger(F,i); A+=list(P[:-1]); B+=list(P[1:]); R+=[hands.R_]*3
        T=hands.thumb(F); A+=list(T[:-1]); B+=list(T[1:]); R+=[hands.RT]*3; A,B,R=np.array(A,float),np.array(B,float),np.array(R)
        if flip: A,B=A*[-1,1,1],B*[-1,1,1]
        _cap[k]=(A,B,R)
    return _cap[k]
def samples(S,n=3):
    """points along round pieces with their radius"""
    t=np.linspace(0,1,n); P=(S[0][:,None]*(1-t[None,:,None])+S[1][:,None]*t[None,:,None]).reshape(-1,3); return P,np.repeat(S[2],n)
class Body:
    """what is where, right after pose()"""
    def __init__(s,c):
        s.c=c; b=c.b; s.hc=np.array(c.hc,float); s.hr=1.0; s.hand=[];s.fore=[];s.up=[]
        for i in(0,1):
            o=c.hand[i].o; hs=o.scale[0]; Rm=np.array(o.rotation_quaternion.to_matrix()); L=np.array(o.location); A,B,R=hand_caps(hands.shape(c.kh[i]) if c.kh[i] is not None else hands.shape('relax'),i==0); s.hand.append((A@Rm.T*hs+L,B@Rm.T*hs+L,R*hs) if hs>.1 else (np.zeros((0,3)),)*2+(np.zeros(0),))
            S,E,W=c.sew[i]; q=np.array([S+(E-S)*t for t in(.35,.68,1.)]+[E+(W-E)*t for t in(.33,.66,1.)]); r=np.array([.30,.295,.285,.275,.235,.185])*b.aw*(1. if c.o.get('sleeve','long')=='long' else .72); s.up.append((q[:2],q[1:3],r[1:3])); s.fore.append((q[2:5],q[3:6],r[3:6]))
        s.leg=(np.array([x for H,K,A in c.J for x in(H,K)]),np.array([y for H,K,A in c.J for y in(K,A)]),np.array([.345,.335]*2)*b.lw)
        s.R=c.root.matrix_world; s.M=hom(s.R); s.I=np.linalg.inv(s.M); s.sc=np.linalg.norm(s.M[:3,0])
    def arm(s,i): return tuple(np.concatenate([a,b,d]) for a,b,d in zip(s.up[i],s.fore[i],s.hand[i]))
_pts={}
def thing_pts(n,build,m=90):
    """points on the skin of a thing"""
    if n not in _pts:
        V=[]
        for g in build(): G=np.asarray(g[0],float); V.append(G.reshape(-1,3))
        V=np.concatenate(V)
        if len(V)>m:      # farthest points: the shape stays, the number is small
            k=[int(np.linalg.norm(V-V.mean(0),axis=1).argmax())]; d=np.linalg.norm(V-V[k[0]],axis=1)
            for _ in range(m-1): j=int(d.argmax()); k.append(j); d=np.minimum(d,np.linalg.norm(V-V[j],axis=1))
            V=V[k]
        _pts[n]=V
    return _pts[n]
SOFT={'finger','wisp','quilt','cover','umbrella','umbrellac','kite','balloon'}       # things that may lie on a body
def held(c,TH):
    """[(name, points in the space of the person, hands that hold it, index in TH)] for the things of this person"""
    B=__import__('things').BUILD; I=np.linalg.inv(hom(c.root.matrix_world)); o=[]
    for j,h in enumerate(TH):
        if h[1] in SOFT: continue
        P=thing_pts(h[1],B[h[1]])
        if h[0]=='w': o.append((h[1],tf(I@hom(h[2]),P*h[3]),h[4] if len(h)>4 else '',j)); continue
        _,n,m,H,size,O,gr,w_=h; W=c.root.matrix_world@c.hand[m].o.matrix_basis; hs=W.to_scale()[0]; M=Matrix.Translation(W.translation)@W.to_3x3().normalized().to_4x4()@Matrix.Diagonal((hs,hs,hs,1))@H.inverted(); M=Matrix.Translation(M.translation)@M.to_3x3().normalized().to_4x4(); o.append((n,tf(I@hom(M),P*size),w_,j))
    return o
def worst(L):
    """the deepest place and the mean way out of everything that is about as deep"""
    m=0.; D=np.zeros(3)
    for d,N in L:
        if len(d) and d.max()>m: m=float(d.max())
    if m<=0: return 0.,D
    for d,N in L:
        if len(d): w=np.maximum(0,d-m*.55)[:,None]; D=D+(w*N).sum(0)
    l=np.linalg.norm(D); return m,D/l if l>1e-9 else np.array([0,-1.,0])
def room(T):
    """the walls and furniture as one surface"""
    if T.set=='above': return None      # clouds are soft
    from mathutils.bvhtree import BVHTree
    import bpy
    V=[];I=[];n=0; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    for o in T.W['world_objs']:
        if o.type!='MESH' or any(x in o.name.lower() for x in('sky','cloud','leaf','lf','grass')) or o.hide_render: continue
        e=o.evaluated_get(dg); m=e.to_mesh(); m.calc_loop_triangles(); k=len(m.loop_triangles)
        if not k or k>60000: e.to_mesh_clear(); continue
        co=np.empty(len(m.vertices)*3,'f4'); m.vertices.foreach_get('co',co); ix=np.empty(k*3,'i4'); m.loop_triangles.foreach_get('vertices',ix); M=np.array(o.matrix_world); V.append(co.reshape(-1,3)@M[:3,:3].T+M[:3,3]); I.append(ix.reshape(-1,3)+n); n+=len(co)//3; e.to_mesh_clear()
    return BVHTree.FromPolygons(np.concatenate(V).tolist(),np.concatenate(I).tolist(),all_triangles=True) if V else None
# ------------------------------------------------------------------ everything that touches one hand
def hits(T,s,k,c,b,i,TH_,others,near):
    """{what: (depth, way out)} for hand i with its thing; forearm apart"""
    P,r=samples(b.hand[i]) if len(b.hand[i][0]) else (np.zeros((0,3)),np.zeros(0)); Fp,Fr=samples(b.fore[i],3); Up,Ur=samples(b.up[i],3); mine=[t for t in TH_ if 'LR'[i] in t[2]]; TP=np.concatenate([t[1] for t in mine]) if mine else np.zeros((0,3)); o={}
    def test(name,f): 
        L=[]
        if len(P): d,N=f(P,r); L.append((d,N))
        if len(TP): d,N=f(TP,0.); L.append((d,N))
        m,D=worst(L); o[name]=(m,D)
    test('head',lambda X,r_:ball_depth(b.hc,b.hr+GAP+r_,X))
    def body(X,r_): 
        d,N=torso_depth(c,X-0); X2=X; dd=d
        if np.ndim(r_): # a round piece is inside as soon as its skin is: look a radius deeper
            d2,N2=torso_depth(c,X-N*0+0,cloth(c)); g=cloth(c)+GAP; dd,N=torso_depth(c,X,g+.085)
        else: dd,N=torso_depth(c,X,cloth(c)+GAP)
        return dd,N
    test('body',body)
    j=1-i; other=tuple(np.concatenate([x,y]) for x,y in zip(b.fore[j],b.hand[j])); same=bool(mine) and all('LR'[j] in t[2] for t in mine)
    L=[]
    if len(P): L.append(caps_depth(other,P,r+GAP*.6))
    if len(TP) and not same: L.append(caps_depth(other,TP,.0))
    o['hand']=worst(L)
    m,D=worst([caps_depth(other,Fp,Fr+GAP*.5)]); o['cross']=(m,D)
    test('leg',lambda X,r_:caps_depth(b.leg,X,(r_ if np.ndim(r_) else 0.)+GAP))
    m,D=worst([torso_depth(c,Fp[3:],cloth(c)*.5+Fr[3:].mean()*.80)]); o['elbow']=(m,D)
    m,D=worst([ball_depth(b.hc,b.hr+Fr.mean()+GAP,Fp)]); o['fhead']=(m,D)
    for n,q in others:
        A=b.I@q.M; hc=tf(A,q.hc[None])[0]; f=q.sc/b.sc; X=np.concatenate([P,TP]); rr=np.concatenate([r,np.zeros(len(TP))])
        if not len(X): continue
        d1,N1=ball_depth(hc,(q.hr+GAP)*f+rr,X); Y=tf(np.linalg.inv(A),X); d2,N2=torso_depth(q.c,Y,cloth(q.c)+GAP+.07*(rr>0).any()); d2=d2*f; N2=N2@A[:3,:3].T/f; m,D=worst([(d1,N1),(d2,N2)]); o[n]=(m,D)
        if any(a_.get('touch')==k for a_ in q.c.aim.values()): continue      # who is being touched keeps still
        if any(z_.get('of') and z_['of'][0]==y_ for x_,y_ in((k,n),(n,k)) for z_ in s['cast'][x_].get('take',[])): continue      # one holds the other's finger
        ca=[tuple((tf(A,a),tf(A,e),rd*f)) for a,e,rd in (q.arm(0),q.arm(1))]; cc=tuple(np.concatenate(x) for x in zip(*ca)); m,D=worst([caps_depth(cc,X,rr+GAP*.5)]); o[n+'_']=(m,D)
    return o
def wall(T,b,i,i_free=True):
    """a hand behind a wall or under a table: from the shoulder nothing may be in between"""
    w=getattr(T,'solidw',None)
    if w is None or not len(b.hand[i][0]): return 0.,np.zeros(3)
    S=b.up[i][0][0]; H=b.hand[i][1][:3].mean(0); a,e=Vector(tf(b.M,S[None])[0]),Vector(tf(b.M,H[None])[0]); d=e-a; L=d.length+.16*b.sc; h=w.ray_cast(a,d.normalized(),L)
    if h[0] is None: return 0.,np.zeros(3)
    n=h[1] if h[1].dot(d)<0 else -h[1]; dep=(e+d.normalized()*.16*b.sc-h[0]).dot(-n); return max(0.,dep/b.sc),np.array((b.I[:3,:3]@np.array(n))*b.sc)
# ------------------------------------------------------------------ and out again
ALLOW={}      # shot kw solidfree=1 switches the solver off for a shot
def solve(T,s,k,c,p,TH,pose,first=True,n=14):
    """push the hands out of everything; returns how deep the worst place still is"""
    if s.get('solidfree') or s['cast'][k].get('bg') or s['cast'][k].get('ride'): return 0.
    t=p.get('t',0); tr=getattr(T,'tracks',{}).get(s['i'])
    if tr is not None:      # the whole shot was worked out before: only follow the soft line
        if not first or k not in tr: return 0.
        ts,A=tr[k]; v=np.array([np.interp(t,ts,A[:,j]) for j in range(A.shape[1])]); c.push={0:v[0:3],1:v[3:6]}; c.elb={0:v[6:9],1:v[9:12]}; c.slip={0:v[12:15],1:v[15:18]}
        for j,n_ in enumerate(('cp','py','hp','hy')): p[n_]=p.get(n_,0)+v[18+j]
        pose(); carry(c,TH); turn_held(c,TH,pose); return 0.
    if first: c.base={n_:p.get(n_,0) for n_ in('cp','py','hp','hy')}
    mem=getattr(c,'smem',None); same=mem is not None and mem[0]==s['i'] and 0<=t-mem[1]<.09
    if first: c.push={i:(mem[2][i]*.965 if same else np.zeros(3)) for i in(0,1)}; c.elb={i:(mem[3][i]*.965 if same else np.zeros(3)) for i in(0,1)}; c.slip={i:(mem[4][i]*.965 if same else np.zeros(3)) for i in(0,1)}; c.tp=getattr(c,'tp',{}); pose() if same else None
    left=0.; base=dict(cp=p.get('cp',0),py=p.get('py',0),hp=p.get('hp',0))
    for it in range(n):
        b=Body(c); TH_=held(c,TH); oth=[(m,Body(q)) for m,q in T.C.items() if m!=k and m in s['cast'] and getattr(q,'sewn',None)==(s['i'],t) and not s['cast'][m].get('bg') and (q.root.matrix_world.translation-c.root.matrix_world.translation).length<9*c.sc]; mv=False; left=0.
        for i in(0,1):
            am=c.aim.get(i); H=hits(T,s,k,c,b,i,TH_,oth,None); fix=am is not None and am['P'] is not None and am['w']>.6; rest=fix and not am.get('own',0); touch=am.get('touch') if am else None
            m,D=wall(T,b,i) if not s['cast'][k].get('lie') else (0.,None)
            if m>.02 and not rest: H['wall']=(m,D)
            for name,(d,N) in H.items():
                if name in('elbow',) : 
                    if d>.03: left=max(left,d*.5); mv=True; side=(-1 if i==0 else 1); c.elb[i]=c.elb[i]+np.array([side*.55,.10,0])*min(1,d*4); c.push[i]=c.push[i]+(N*d*.35 if not rest else 0)
                    continue
                if name=='cross':
                    if d>.02:
                        left=max(left,d); mv=True; f=min(d,.30); side=np.array([-1. if i==0 else 1.,0,0]); both=any((h[0]=='h' and h[7]=='LR') or (h[0]=='w' and len(h[4])==2) for h in TH)
                        c.elb[i]=c.elb[i]+(N*1.6+side*1.8+np.array([0,0,-.4]))*f; c.push[i]=c.push[i]+(0 if rest or both else N*f*.55)
                    continue
                if name=='fhead':
                    if d>.02: left=max(left,d); mv=True; c.elb[i]=c.elb[i]+N*d*1.6; c.push[i]=c.push[i]+(0 if rest else N*d*.5); rest and back(p,d)
                    continue
                if touch and name in(touch,touch+'_'): d-=.05                     # a hand that lies on somebody may press a little
                if d<=.015: continue
                left=max(left,d); mv=True; step=N*min(d,.45)*1.02
                if name=='hand':
                    both=[h for h in TH if (h[0]=='h' and h[7]=='LR') or (h[0]=='w' and len(h[4])==2)]; second=(1-both[0][2] if both[0][0]=='h' else 0) if both else None
                    if both:      # a small thing in two hands: the second hand lies over the first
                        if i==second: c.slip[i]=c.slip[i]+step*.9; l=np.linalg.norm(c.slip[i]); c.slip[i]=c.slip[i]*(.42/l if l>.42 else 1)
                        continue
                    step=step*(.70 if not rest else 0)
                if rest: back(p,d) if name in('head','body') else None
                else: c.push[i]=c.push[i]+step; l=np.linalg.norm(c.push[i]); c.push[i]=c.push[i]*(1.6/l if l>1.6 else 1)
        # one thing in two hands: both hands and the thing go together
        for j,h in enumerate(TH):
            who=h[4] if h[0]=='w' and len(h)>4 else h[7] if h[0]=='h' else ''
            if len(who)==2:
                v=c.push[0] if np.linalg.norm(c.push[0])>np.linalg.norm(c.push[1]) else c.push[1]; c.push[0]=v.copy(); c.push[1]=v.copy()
                if h[0]=='h': c.push[1-h[2]]=np.zeros(3)      # the second hand follows the first by itself
        if not mv: break
        pose(); carry(c,TH)
    if first: c.prev=mem if same and t>mem[1]+1e-6 else None
    if c.prev:      # nothing jumps: from one picture to the next a hand gives way only a little
        ch=False
        for D_,j_,lm in((c.push,2,.085),(c.elb,3,.16),(c.slip,4,.07)):
            for i in(0,1):
                d=D_[i]-c.prev[j_][i]; l=np.linalg.norm(d)
                if l>lm: D_[i]=c.prev[j_][i]+d*lm/l; ch=True
        if ch: pose(); carry(c,TH)
    turn_held(c,TH,pose)
    c.bk=[p.get(n_,0)-c.base[n_] for n_ in('cp','py','hp','hy')]
    c.smem=(s['i'],t,{i:c.push[i].copy() for i in(0,1)},{i:c.elb[i].copy() for i in(0,1)},{i:c.slip[i].copy() for i in(0,1)}); return left
def turn_held(c,TH,pose):
    for i in(0,1):      # what is held turns with the hand before the wrist breaks
        am=c.aim.get(i); own=[h for h in TH if h[0]=='w' and len(h)>5 and h[4]=='LR'[i] and h[1]!='guitar']
        if am and am.get('own') and not am.get('touch') and own and c.wrist[i]>1.30:
            S,E,W=c.sew[i]; fo=(W-E)/(np.linalg.norm(W-E)+1e-9); po=-am['R'][:,2]; x_=np.cross(po,fo); x_/=np.linalg.norm(x_)+1e-9; Q=Matrix.Rotation(min(.9,c.wrist[i]-1.22)*own[0][6],3,Vector(x_)); am['R']=np.array(Q)@am['R']; Rr=c.root.matrix_world.to_3x3().normalized(); wp=c.root.matrix_world@Vector(W); Qw=(Rr@Q@Rr.inverted()).to_4x4()
            for h in own:
                for j_ in(2,5): h[j_]=Matrix.Translation(wp)@Qw@Matrix.Translation(-wp)@h[j_]
            pose()
def track(T,s,sg=1.9):
    """before a shot is rendered: work out every hand of the whole shot, then smooth the way, so that nothing trembles"""
    T.tracks=getattr(T,'tracks',{}); T.tracks.pop(s['i'],None)
    if s.get('solidfree') or not s.get('solid',1): return
    rec={}; n=max(3,int((s['t1']-s['t0'])*(24 if any(a_.get('mv') and not a_.get('bg') for a_ in s['cast'].values()) else 12))+2); ts=np.linspace(s['t0'],s['t1']-1e-4,n)
    for t in ts:
        T.apply(s,float(t))
        for k,c in T.C.items():
            if k in s['cast'] and not s['cast'][k].get('bg') and not s['cast'][k].get('ride') and getattr(c,'smem',None) and c.smem[0]==s['i'] and abs(c.smem[1]-t)<1e-6: rec.setdefault(k,[]).append((t,np.concatenate([c.push[0],c.push[1],c.elb[0],c.elb[1],c.slip[0],c.slip[1],c.bk])))
    out={}
    for k,L in rec.items():
        if len(L)<3: continue
        w=np.exp(-.5*(np.arange(-6,7)/(.60 if s['cast'][k].get('mv') else sg))**2); w/=w.sum()      # who runs swings the arms: follow closely
        A=np.array([x[1] for x in L]); B=np.pad(A,((6,6),(0,0)),mode='edge'); out[k]=(np.array([x[0] for x in L]),np.stack([np.convolve(B[:,j],w,'valid') for j in range(A.shape[1])],1))
    T.tracks[s['i']]=out
def back(p,d):
    """the hand cannot give way (the thing stands on a table): the body does"""
    d=min(d,.4); p['cp']=p.get('cp',0)-d*.30; p['py']=p.get('py',0)+d*.45; p['hp']=p.get('hp',0)-d*.35; p['hy']=p.get('hy',0)+d*.25
def carry(c,TH):
    """a thing in the hand goes where the hand was pushed"""
    R=c.root.matrix_world
    for h in TH:
        if h[0]=='w' and len(h)>5 and h[4]:
            i='LR'.index(h[4][0]); h[2]=Matrix.Translation(R.to_3x3()@Vector(c.push[i]*h[6]))@h[5]
def measure(T,s):
    """after everybody is posed: [(who, what, depth in body units)] of all that is still inside something"""
    o=[]; Bs={k:Body(c) for k,c in T.C.items() if k in s['cast'] and hasattr(c,'sew') and not s['cast'][k].get('ride')}
    for k,b in Bs.items():
        if s['cast'][k].get('bg'): continue
        c=b.c; TH=getattr(c,'TH',[]); TH_=held(c,TH); oth=[(m,q) for m,q in Bs.items() if m!=k]
        for i in(0,1):
            H=hits(T,s,k,c,b,i,TH_,oth,None); m,_=wall(T,b,i) if not s['cast'][k].get('lie') else (0.,0); H['wall']=(m*.7,0); c.wrist[i]>(1.45 if not (c.aim.get(i) and c.aim[i].get('touch')) else 1.85) and o.append((k,'LR'[i]+' wrist',round(c.wrist[i]*57.3)))
            for n,(d,N) in H.items():
                lim={'elbow':.20,'cross':.09,'fhead':.07}.get(n,.07); am=c.aim.get(i)
                if am and am.get('touch') and n.startswith(am['touch']): lim=.14
                if d>lim: o.append((k,'LR'[i]+' '+n,round(d,2)))
    return o
