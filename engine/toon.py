"""Boy in Blue Hoodie, built from the model sheet. Units: head radius = 1, height = 8.75."""
import bpy, math, cairo, numpy as np
from mathutils import Vector, Matrix, Euler, Quaternion
from rigbase import link, empty, N, U_
D=bpy.data; INK=(.0160,.0030,.1500)      # deep violet, as in the owner's references (34,10,108)
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def mul(c,k): return tuple(a*b for a,b in zip(c,k if hasattr(k,'__len__') else (k,)*3))
LN=[];TN=[]          # light-direction and tint nodes, set per shot
def set_light(v): 
    v=Vector(v).normalized(); NOWL[0]=tuple(v)
    for n in LN:
        for i in range(3): n.inputs[i].default_value=v[i]
def set_tint(c):
    NOWL[1]=tuple(c)
    for n in TN: n.outputs[0].default_value=(*c,1)
IMG={}; USERS={}; OLD=[]
PAR={}; RAW={}; VER={}; NOWL=[(0,0,1),(1,1,1)]; FAST=[False]   # for the fast renderer (fast.py): what every paint is made of, the pictures as bytes, how often a mesh was changed
def image(name,w,h):
    im=D.images.new(name,8,8,alpha=True); im['key']=name; IMG[name]=im; return im
def put_image(im,surf):
    w,h=surf.get_width(),surf.get_height()
    kk=im.get('key',im.name); RAW[kk]=(np.ndarray((h,w,4),np.uint8,surf.get_data())[::-1].copy(),RAW.get(kk,(0,0))[1]+1)
    if FAST[0]: return im
    a=np.ndarray((h,w,4),np.uint8,surf.get_data()).astype('f4')[::-1]/255
    al=a[...,3:4]; rgb=np.where(al>1e-4,a[...,2::-1]/np.maximum(al,1e-4),0)
    nodes=USERS.get(im['key'],[]) if 'key' in im else []; px=np.concatenate([rgb,al],2).ravel(); key=im.get('key',im.name)
    nw=D.images.new(key,w,h,alpha=True); nw['key']=key; nw.pixels.foreach_set(px); nw.update()
    for nd in nodes: nd.image=nw
    IMG[key]=nw; OLD.append(im)
    while len(OLD)>48: D.images.remove(OLD.pop(0))   # freed late: a reused address would show somebody else's face
    return nw
def out(m,col,base=None):
    """emission to the camera, honest diffuse to everything else (so it casts bounce light and shadow)"""
    t=m.t.nodes.new('ShaderNodeOutputMaterial'); 
    for n in list(m.t.nodes):
        if n.bl_idname=='ShaderNodeOutputMaterial' and n!=t: m.t.nodes.remove(n)
    ti=m.n('RGB'); TN.append(ti); ti.outputs[0].default_value=(1,1,1,1)
    mt=m.n('MixRGB',blend_type='MULTIPLY'); mt.inputs[0].default_value=1; m.l(col,mt.inputs[1]); m.l(ti.outputs[0],mt.inputs[2])
    e=m.n('Emission'); m.l(mt.outputs[0],e.inputs[0]); d=m.n('BsdfDiffuse'); d.inputs[0].default_value=(*(base or (.5,.5,.5)),1)
    lp=m.n('LightPath'); mx=m.n('MixShader'); m.l(lp.outputs['Is Camera Ray'],mx.inputs[0]); m.l(d.outputs[0],mx.inputs[1]); m.l(e.outputs[0],mx.inputs[2]); m.l(mx.outputs[0],t.inputs[0])
def new(name):
    m=N(name); m.t.nodes.remove(m.p); return m
def toon(name,base,shade=None,thr=.0,soft=.05,img=None,face=False,rim=.0,rimc=None):
    if name in D.materials: return D.materials[name]
    m=new(name); shade=shade or mul(base,(.42,.45,.60)); PAR[m.m.name]=dict(base=base,shade=shade,thr=thr,soft=soft,img=img['key'] if img else None,face=face,rim=rim,rimc=rimc or (.3,.6,1.),skin=name.startswith(('skin_','head_','glv_'))); g=m.n('NewGeometry'); L=m.n('CombineXYZ'); LN.append(L)
    d=m.n('VectorMath',operation='DOT_PRODUCT'); m.l(g.outputs['Normal'],d.inputs[0]); m.l(L.outputs[0],d.inputs[1])
    r=m.n('MapRange',interpolation_type='SMOOTHSTEP'); m.l(d.outputs['Value'],r.inputs[0]); r.inputs[1].default_value=thr-soft; r.inputs[2].default_value=thr+soft
    c=m.n('MixRGB'); m.l(r.outputs[0],c.inputs[0]); c.inputs[1].default_value=(*shade,1); c.inputs[2].default_value=(*base,1); col=c.outputs[0]
    # airbrushed roll-off towards the light, like the painted reference
    g2=m.n('MapRange'); m.l(d.outputs['Value'],g2.inputs[0]); g2.inputs[1].default_value=-.3; g2.inputs[2].default_value=1.; g2.inputs[3].default_value=.90; g2.inputs[4].default_value=1.04
    gm=m.n('VectorMath',operation='SCALE'); m.l(col,gm.inputs[0]); m.l(g2.outputs[0],gm.inputs['Scale']); col=gm.outputs[0]
    if rim:
        lw=m.n('LayerWeight'); lw.inputs[0].default_value=.5; a=m.n('MapRange',interpolation_type='SMOOTHSTEP'); m.l(lw.outputs['Facing'],a.inputs[0]); a.inputs[1].default_value=.62; a.inputs[2].default_value=.70
        b=m.n('MapRange',interpolation_type='SMOOTHSTEP'); m.l(d.outputs['Value'],b.inputs[0]); b.inputs[1].default_value=.38; b.inputs[2].default_value=.50
        k=m.n('Math',operation='MULTIPLY'); m.l(a.outputs[0],k.inputs[0]); m.l(b.outputs[0],k.inputs[1]); k2=m.n('Math',operation='MULTIPLY'); m.l(k.outputs[0],k2.inputs[0]); k2.inputs[1].default_value=rim
        x=m.n('MixRGB'); m.l(k2.outputs[0],x.inputs[0]); m.l(col,x.inputs[1]); x.inputs[2].default_value=(*(rimc or (.3,.6,1.)),1); col=x.outputs[0]
    if img:
        im=m.n('TexImage',extension='CLIP' if face else 'REPEAT'); im.image=img; USERS.setdefault(img['key'],[]).append(im)
        if face:
            tc=m.n('TexCoord'); nz=m.n('VectorMath',operation='NORMALIZE'); m.l(tc.outputs['Object'],nz.inputs[0]); s=m.n('SeparateXYZ'); m.l(nz.outputs[0],s.inputs[0])
            def ma(op,a,b=None):
                q=m.n('Math',operation=op)
                for i,v in enumerate((a,b)):
                    if v is None: continue
                    if isinstance(v,(int,float)): q.inputs[i].default_value=v
                    else: m.l(v,q.inputs[i])
                return q.outputs[0]
            X,Y,Z=s.outputs; th=ma('ARCCOSINE',ma('MULTIPLY',Y,-1.)); rho=ma('MAXIMUM',ma('SQRT',ma('ADD',ma('MULTIPLY',X,X),ma('MULTIPLY',Z,Z))),1e-5); k=ma('DIVIDE',th,rho)
            u=ma('ADD',ma('DIVIDE',ma('MULTIPLY',X,k),2*FS),.5); v=ma('ADD',ma('DIVIDE',ma('MULTIPLY',Z,k),2*FS),.5); cb=m.n('CombineXYZ'); m.l(u,cb.inputs[0]); m.l(v,cb.inputs[1]); m.l(cb.outputs[0],im.inputs[0])
        else: uv=m.n('UVMap'); m.l(uv.outputs[0],im.inputs[0])
        x=m.n('MixRGB'); m.l(im.outputs['Alpha'],x.inputs[0]); m.l(col,x.inputs[1]); m.l(im.outputs['Color'],x.inputs[2]); col=x.outputs[0]
    out(m,col,base); return m.m
def ink():
    if 'ink' in D.materials: return D.materials['ink']
    m=new('ink'); t=[n for n in m.t.nodes if n.bl_idname=='ShaderNodeOutputMaterial'][0]
    e=m.n('Emission'); e.inputs[0].default_value=(*INK,1); tr=m.n('BsdfTransparent'); g=m.n('NewGeometry'); lp=m.n('LightPath')
    inv=m.n('Math',operation='SUBTRACT'); inv.inputs[0].default_value=1; m.l(g.outputs['Backfacing'],inv.inputs[1]); mu=m.n('Math',operation='MULTIPLY'); m.l(inv.outputs[0],mu.inputs[0]); m.l(lp.outputs['Is Camera Ray'],mu.inputs[1])
    mx=m.n('MixShader'); m.l(mu.outputs[0],mx.inputs[0]); m.l(tr.outputs[0],mx.inputs[1]); m.l(e.outputs[0],mx.inputs[2]); m.l(mx.outputs[0],t.inputs[0]); return m.m
FS=1.35      # half-extent of the face texture, radians
LW=[.055]    # outline width
CAM=[None]   # camera position, world

# ---------- geometry ----------
def unfold(G):
    """a tube that bends sharper than it is thick folds into itself; here its inner side stops at the crease instead"""
    c=G.mean(1); T=np.gradient(c,axis=0); L=np.linalg.norm(T,axis=1,keepdims=True)
    if L.min()<1e-4: return G
    T/=L; k=np.gradient(T,axis=0)/L; k[0]=k[-1]=0; k=np.apply_along_axis(lambda v:np.convolve(np.pad(v,1,mode='edge'),(.25,.5,.25),'valid'),0,k); K=np.linalg.norm(k,axis=1)
    o=G-c[:,None]; d=(o*k[:,None]).sum(2); ex=np.maximum(0,d-.80); return G-k[:,None]*(ex/np.maximum(K,1e-6)[:,None]**2)[...,None] if ex.any() else G
PIDS={}
NUMS={}; GRD={}      # mesh name -> its grids, twice as fine: fast.py draws these
def finer(G):
    """twice as many points both ways, on a smooth curve through the old ones; a real corner (a box, a hem) stays a corner"""
    def mid(z,a,b,c,ok):
        e0,e1,e2=a-z,b-a,c-b; n=lambda x:np.linalg.norm(x,axis=-1,keepdims=True); l0,l1,l2=n(e0),n(e1),n(e2); k=.72
        s=((e0*e1).sum(-1,keepdims=True)>k*l0*l1)&((e1*e2).sum(-1,keepdims=True)>k*l1*l2)&(l0>.25*l1)&(l2>.25*l1)&(l0<4*l1)&(l2<4*l1)&ok
        return np.where(s,(9*(a+b)-z-c)/16,(a+b)/2)
    if G.shape[1]>=8: b=np.roll(G,-1,1); M=mid(np.roll(G,1,1),G,b,np.roll(G,-2,1),True); H=np.empty((G.shape[0],G.shape[1]*2,G.shape[2])); H[:,::2]=G; H[:,1::2]=M; G=H
    n=len(G)
    if n>=5: z=np.concatenate([G[:1],G[:-2]]); c=np.concatenate([G[2:],G[-1:]]); ok=np.ones((n-1,1,1),bool); ok[0]=ok[-1]=False; M=mid(z,G[:-1],G[1:],c,ok); H=np.empty((2*n-1,)+G.shape[1:]); H[::2]=G; H[1::2]=M; G=H
    return G
def normals(G,sg):
    """every corner looks where its four faces look together"""
    n,m,_=G.shape; R=np.roll(G,-1,1); f=np.cross(G[1:]-R[:-1],R[1:]-G[:-1])*sg; f=f+np.roll(f,1,1); N=np.zeros_like(G); N[:-1]+=f; N[1:]+=f
    for e in(0,n-1):
        if np.ptp(G[e],axis=0).max()<2e-2: N[e]=N[e].sum(0)
    return N/np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-12)
class Part:
    """One mesh object made of closed (n rings x m) grids; carries its own inverted-hull outline."""
    plain=False      # arms of two straight pieces need no unfolding
    num=None      # own numbers for the grids (lines.py), else 1,2,3...
    def __init__(s,name,parent,mats): s.name=name; s.par=parent; s.mats=mats; s.o=None
    def set(s,grids,lw=1.,bias=0.):
        C=None; GR=[]
        if bias and CAM[0] is not None: C=np.array(s.par.matrix_world.inverted()@Vector(CAM[0]))   # grids: list of (G[n,m,3], material index, UV[n,m,2] or None, outline?)
        V=[];off=0; first=s.o is None; F=[];MI=[];UV=[]; PG=[]
        for g in grids:
            G,mi,uv=g[0],g[1],g[2] if len(g)>2 else None; ol=(g[3] or -.2) if len(g)>3 else 1.
            if s.name.startswith('arms_') and G.shape[0]>6 and not s.plain: G=unfold(G)
            n,m,_=G.shape; du=np.gradient(G,axis=0); dv=np.roll(G,-1,1)-np.roll(G,1,1); nr=np.cross(du,dv); ln=np.linalg.norm(nr,axis=2,keepdims=True); 
            c=G.mean(1,keepdims=True); ax=np.gradient(c,axis=0); bad=ln[...,0]<1e-9; nr=nr/np.maximum(ln,1e-9)
            sg=np.sign((nr*(G-c)).sum()) or 1.; nr*=sg; GR.append((G,mi,uv,sg,ol))
            # pole rings: use the axis direction
            for e,d in((0,-1),(n-1,1)):
                if np.ptp(G[e],axis=0).max()<2e-2:
                    a=c[e]-c[max(0,min(n-1,e-d))]; nr[e]=a/(np.linalg.norm(a)+1e-9)
            V.append(G.reshape(-1,3)); hw=ol
            if s.name.startswith('arms_') and n>6:      # inside a bent elbow the rings run into each other: there the ink would come through the sleeve as black rags
                al=np.linalg.norm(ax,axis=2,keepdims=True); f=(du*ax/np.maximum(al,1e-9)).sum(2,keepdims=True)/np.maximum(al,1e-9); w_=np.where(al>1e-3,np.clip((f-.12)/.30,0,1),1.); w_[:2]=1; w_[-2:]=1
                for _ in(0,1): w_=np.minimum(w_,np.minimum(np.minimum(np.roll(w_,1,1),np.roll(w_,-1,1)),np.minimum(np.concatenate([w_[:1],w_[:-1]]),np.concatenate([w_[1:],w_[-1:]]))))
                hw=ol*w_-.35*(1-w_)
            H=G+nr*LW[0]*lw*hw
            if C is not None: dd=C-H; H=H+dd*(bias/np.linalg.norm(dd,axis=2,keepdims=True))
            V.append(H.reshape(-1,3))
            if first:
                i,j=np.meshgrid(np.arange(n-1),np.arange(m),indexing='ij'); a=i*m+j; b=(i+1)*m+j; c2=(i+1)*m+(j+1)%m; d=i*m+(j+1)%m
                q=np.stack([a,b,c2,d],-1).reshape(-1,4)
                if sg<0: q=q[:,::-1]
                F.append(q+off); F.append(q[:,::-1]+off+n*m); MI+= [mi]*len(q)+[len(s.mats)]*len(q)
                if uv is None: uv=np.zeros((n,m,2))
                U=uv.reshape(-1,2); 
                uvq=U[q].copy()
                # seam: make u continuous inside each quad
                w=uvq[...,0].max(1)-uvq[...,0].min(1)>.5; t=uvq[w]; t[...,0]=np.where(t[...,0]<.5,t[...,0]+1,t[...,0]); uvq[w]=t
                UV.append(uvq.reshape(-1,2)); UV.append(np.zeros((len(q)*4,2)))
            off+=2*n*m
            if first: PG.append(np.full(2*n*m,min(255,len(PG)+1),'f4'))
        V=np.concatenate(V).astype('f4')
        if first:
            me=D.meshes.new(s.name); Fq=np.concatenate(F); me.vertices.add(len(V)); me.loops.add(Fq.size); me.polygons.add(len(Fq))
            me.vertices.foreach_set('co',V.ravel()); me.loops.foreach_set('vertex_index',Fq.ravel().astype('i')); me.polygons.foreach_set('loop_start',np.arange(0,Fq.size,4,dtype='i'))
            me.polygons.foreach_set('material_index',np.array(MI,dtype='i')); me.update(calc_edges=True); me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.concatenate(UV).astype('f4').ravel()); me.shade_smooth()
            for x in s.mats: me.materials.append(x)
            me.materials.append(ink()); s.o=link(D.objects.new(s.name,me),s.par); PIDS[me.name]=np.concatenate(PG)
        else: s.o.data.vertices.foreach_set('co',V.ravel()); s.o.data.update()
        GRD[s.o.data.name]=GR; NUMS[s.o.data.name]=s.num
        VER[s.o.data.name]=VER.get(s.o.data.name,0)+1
        return s
def frames(P,side):
    """parallel-transported (tangent, side, normal) along polyline P"""
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; S=np.zeros_like(P); s=np.asarray(side,float)
    for i in range(len(P)): s=s-T[i]*(s@T[i]); s/=np.linalg.norm(s)+1e-9; S[i]=s
    return T,S,np.cross(T,S)
def sweep(P,rx,ry=None,m=20,side=(1,0,0),cap=(1,1),ex=2.):
    P=np.asarray(P,float); n=len(P); rx=np.broadcast_to(np.asarray(rx,float),(n,)).copy(); ry=rx.copy() if ry is None else np.broadcast_to(np.asarray(ry,float),(n,)).copy()
    T,S,Q=frames(P,side)
    def ext(e,d):
        k=np.sin(np.linspace(0,math.pi/2,6)[1:]); w=np.cos(np.linspace(0,math.pi/2,6)[1:]); w[-1]=.002; h=min(rx[e],ry[e])*cap_s
        return P[e]+d*T[e]*(k*h)[:,None],w
    A=[];
    for e,d,on in((0,-1,cap[0]),(n-1,1,cap[1])):
        if on: cap_s=on if on is not True else 1; p,w=ext(e,d); A.append((e,p,w))
        else: A.append(None)
    PP,RX,RY,SS,QQ=[P],[rx],[ry],[S],[Q]
    if A[0]: e,p,w=A[0]; PP.insert(0,p[::-1]); RX.insert(0,rx[0]*w[::-1]); RY.insert(0,ry[0]*w[::-1]); SS.insert(0,np.repeat(S[:1],len(w),0)); QQ.insert(0,np.repeat(Q[:1],len(w),0))
    if A[1]: e,p,w=A[1]; PP.append(p); RX.append(rx[-1]*w); RY.append(ry[-1]*w); SS.append(np.repeat(S[-1:],len(w),0)); QQ.append(np.repeat(Q[-1:],len(w),0))
    P,rx,ry,S,Q=map(np.concatenate,(PP,RX,RY,SS,QQ)); a=np.arange(m)/m*math.tau-math.pi
    # a=0 -> front (-Q for a vertical +Z path with side +X)
    sx=np.sign(np.sin(a))*np.abs(np.sin(a))**(2/ex); cx=np.sign(np.cos(a))*np.abs(np.cos(a))**(2/ex)
    G=P[:,None]+S[:,None]*(rx[:,None]*sx)[...,None]-Q[:,None]*(ry[:,None]*cx)[...,None]
    return G
def uvgrid(G,v0=0,v1=1): n,m,_=G.shape; u=np.arange(m)/m; v=np.linspace(v0,v1,n); return np.stack(np.meshgrid(v,u,indexing='ij')[::-1],-1)
def blob(c,r,M=None,n=12,m=18):
    t=np.linspace(0.001,math.pi-.001,n); a=np.arange(m)/m*math.tau-math.pi; r=np.asarray(r,float)*np.ones(3)
    G=np.stack([np.outer(np.sin(t),np.sin(a))*r[0],-np.outer(np.sin(t),np.cos(a))*r[1],np.outer(-np.cos(t),np.ones(m))*r[2]],-1)
    if M is not None: G=G@np.asarray(M).T
    return G+np.asarray(c,float)
def rot(p=0,l=0,t=0): return np.array(Euler((p,l,t),'XYZ').to_matrix())
def ik(A,B,l1,l2,pole):
    A,B=np.asarray(A,float),np.asarray(B,float); d=B-A; L=np.linalg.norm(d)+1e-9
    if L>(l1+l2)*.998: B=A+d/L*(l1+l2)*.998; d=B-A; L=(l1+l2)*.998
    x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-x*x)); d/=L; p=np.asarray(pole,float); p=p-d*(p@d); p/=np.linalg.norm(p)+1e-9
    return A+d*x+p*h,B
def limb(A,E,B,n=22,soft=6):
    a=int(n*np.linalg.norm(E-A)/(np.linalg.norm(E-A)+np.linalg.norm(B-E))); P=np.concatenate([np.linspace(A,E,a,endpoint=False),np.linspace(E,B,n-a)])
    for _ in range(soft): P[1:-1]=.5*P[1:-1]+.25*(P[:-2]+P[2:])
    return P

# ---------- drawn cloth details ----------
def cloth_tex(kind,w=2048,h=1024,line=(.01,.012,.03),shade=(.055,.20,.52,.55)):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # torso coordinates: x in head radii across the front (or back), z height above the hem 0..2.6
    def X(x,back=0): a=math.asin(max(-1,min(1,x/.97))); return (a+(math.pi if back else 0)+math.pi)/math.tau%1*w
    Y=lambda z:h-z/2.62*h
    def stroke(p,wd=12,col=None,back=0):
        c.set_source_rgba(*(col or (*line,1))); c.set_line_width(wd*1.45); (x0,y0),*r=p; c.move_to(X(x0,back),Y(y0))
        for i in range(0,len(r),3): c.curve_to(*[k for q in r[i:i+3] for k in(X(q[0],back),Y(q[1]))])
        c.stroke()
    if kind in('hoodie','torn'):
        c.set_source_rgba(*shade); c.rectangle(0,Y(.30),w,Y(.25)-Y(.30)); c.fill()
        c.set_source_rgba(*line,1); c.set_line_width(13); c.move_to(0,Y(.25)); c.line_to(w,Y(.25)); c.stroke()
        c.set_line_width(3.5)
        for i in range(90): x=i/90*w; c.move_to(x,Y(.20)); c.line_to(x,Y(.03)); 
        c.set_source_rgba(*line,.35); c.stroke()
        c.set_source_rgba(*line,1); c.rectangle(0,h-17,w,17); c.fill()
        # kangaroo pocket
        stroke([(-.50,1.08),(-.2,1.10),(.2,1.10),(.50,1.08)],8)
        for q in(-1,1):
            stroke([(q*.50,1.08),(q*.55,.80),(q*.68,.66),(q*.745,.56)],9); stroke([(q*.745,.56),(q*.75,.45),(q*.72,.35),(q*.71,.26)],9)
            stroke([(q*.43,1.03),(q*.47,.80),(q*.58,.62),(q*.655,.52)],4,(*line,.6))
            stroke([(q*.93,1.75),(q*.86,1.5),(q*.85,1.3),(q*.86,1.05)],6)
            stroke([(q*.30,1.42),(q*.40,1.36),(q*.5,1.35),(q*.56,1.38)],5,(*shade[:3],.7))
        stroke([(-.05,1.55),(-.2,1.3),(-.4,1.1),(-.6,1.05)],6,(*line,.5),1); stroke([(.10,.75),(.3,.8),(.45,.9),(.55,1.05)],7,(*line,.8),1)
    if kind=='torn':
        r=np.random.default_rng(3)
        for _ in range(26):
            x,z,q=r.uniform(-.85,.85),r.uniform(.2,2.4),r.uniform(30,95); g=cairo.RadialGradient(X(x),Y(z),0,X(x),Y(z),q); g.add_color_stop_rgba(0,.13,.10,.10,.55); g.add_color_stop_rgba(1,.13,.10,.10,0); c.set_source(g); c.arc(X(x),Y(z),q,0,7); c.fill()
        for x,z,a in((-.45,1.75,.6),(.52,1.62,-.5),(.10,.62,.3)):
            c.save(); c.translate(X(x),Y(z)); c.rotate(a); c.move_to(-60,0); c.curve_to(-20,-26,20,-22,60,0); c.curve_to(20,16,-20,14,-60,0); c.close_path(); c.set_source_rgb(.93,.93,.96); c.fill_preserve(); c.set_source_rgba(*line,1); c.set_line_width(9); c.stroke(); c.restore()
    if kind=='shirt':
        c.set_source_rgba(*line,1); c.set_line_width(7); c.move_to(X(0),Y(2.5)); c.line_to(X(0),Y(0)); c.stroke()
        for i in range(5): c.arc(X(.07),Y(.35+i*.45),9,0,7); c.fill()
        c.set_line_width(7); c.rectangle(X(.28),Y(1.95),X(.72)-X(.28),Y(1.45)-Y(1.95)); c.stroke()
        for q in(-1,1): stroke([(q*.93,1.6),(q*.80,1.45),(q*.72,1.3),(q*.7,1.1)],6)
    if kind=='plain':
        for q in(-1,1): stroke([(q*.93,1.6),(q*.80,1.45),(q*.72,1.3),(q*.7,1.1)],6)
        stroke([(-.4,.5),(-.2,.42),(.1,.42),(.3,.5)],6)
    return s
def sleeve_tex(cuff=True,line=(.01,.012,.03)):
    w,h=512,1024; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*line,1)
    if cuff: c.set_line_width(15); y=h*(1-.888); c.move_to(0,y); c.line_to(w,y); c.stroke()
    c.rectangle(0,0,w,34); c.fill(); c.set_line_width(11)
    for x0 in(.12,.62):  # creases at the elbow
        for dx,dy,l in((0,0,.13),(.03,.035,.10)): c.move_to((x0+dx)*w,h*(1-.52-dy)); c.curve_to((x0+dx+l*.4)*w,h*(1-.50-dy),(x0+dx+l*.8)*w,h*(1-.51-dy),(x0+dx+l)*w,h*(1-.535-dy)); c.stroke()
    return s

# ---------- drawn face ----------
FACE=dict(gx=0,gy=0,oL=1.,oR=1.,lid=0,low=0,es=1.,ps=1.,eye='open',bh=0,ba=0,bc=.5,bl=0,br=0,ms=.55,mw=.30,mo=0,mx=0,my=0,teeth=1,tong=1,wob=0,blush=1.,gloom=0,sweat=0,t=0,hurt=0,fx=0,fy=0,jag=0,freckle=0,lash=0,glass=0)
def face(p,res=1024,ink_=(.008,.008,.014)):
    q=dict(FACE); q.update({k:v for k,v in p.items() if k in FACE}); P=type('P',(),q)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,res,res); c=cairo.Context(s); c.scale(res/(2*FS),-res/(2*FS)); c.translate(FS+P.fx,-FS+P.fy); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    K=lambda a=1: c.set_source_rgba(*ink_,a)
    if P.gloom>0:
        g=cairo.LinearGradient(0,1.1,0,.05); g.add_color_stop_rgba(0,.36,.38,.66,.75*P.gloom); g.add_color_stop_rgba(1,.36,.38,.66,0); c.set_source(g); c.arc(0,0,1.33,0,7); c.fill()
    if P.blush>0:
        for x in(-.60,.60):
            c.save(); c.translate(x,-.30); c.scale(1,.66); g=cairo.RadialGradient(0,0,0,0,0,.21); g.add_color_stop_rgba(0,.97,.62,.60,.62*P.blush); g.add_color_stop_rgba(.55,.97,.66,.64,.45*P.blush); g.add_color_stop_rgba(1,.97,.7,.7,0); c.set_source(g); c.arc(0,0,.21,0,7); c.fill(); c.restore()
    if P.freckle:
        c.set_source_rgba(.75,.42,.30,.8)
        for x in(-1,1):
            for i,(a,b) in enumerate(((.50,-.22),(.60,-.27),(.69,-.21),(.56,-.33))): c.arc(x*a,b,.017,0,7); c.fill()
    if P.hurt>0:
        c.set_line_width(.026)
        for x,y,a,l in((-.66,.02,.5,.20),(-.60,-.05,.5,.16),(.52,-.52,-.7,.17),(.60,-.50,-.7,.12)): c.set_source_rgba(.78,.12,.12,P.hurt); c.move_to(x-l/2*math.cos(a),y-l/2*math.sin(a)); c.line_to(x+l/2*math.cos(a),y+l/2*math.sin(a)); c.stroke()
        for x,y,r in((.70,.22,.17),(-.35,-.72,.15),(.05,.86,.16)):
            g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,.25,.20,.18,.55*P.hurt); g.add_color_stop_rgba(1,.25,.2,.18,0); c.set_source(g); c.arc(x,y,r,0,7); c.fill()
        # sticking plaster
        c.save(); c.translate(.34,.80); c.rotate(-.5); c.rectangle(-.20,-.065,.40,.13); c.set_source_rgba(.93,.74,.55,1); c.fill_preserve(); K(); c.set_line_width(.022); c.stroke(); c.rectangle(-.06,-.065,.12,.13); c.set_source_rgba(.84,.62,.44,1); c.fill(); c.restore()
    for sd,o in((-1,P.oL),(1,P.oR)):
        x,y=sd*.37,.075; rx,ry=.252*P.es,.312*P.es*(1+.06*max(0,o-1))
        if P.eye=='happy' or (P.eye=='closed') or o<=.04:
            K(); c.set_line_width(.046); 
            if P.eye=='happy': c.move_to(x-.20,y-.05); c.curve_to(x-.13,y+.15,x+.13,y+.15,x+.20,y-.05)
            else: c.move_to(x-.21,y-.02); c.curve_to(x-.12,y-.13,x+.12,y-.13,x+.21,y-.02)
            c.stroke()
        elif P.eye=='squeeze':
            K(); c.set_line_width(.050); c.move_to(x-sd*-.17,y+.13); c.line_to(x+sd*-.13,y); c.line_to(x-sd*-.17,y-.13); c.stroke()
        else:
            lidy=ry*(2*min(1,o)-1)*1.02; sl=P.lid*sd*.9; c.save()
            if o<1 or abs(P.lid)>.01: c.move_to(x-1,y+lidy-sl); c.line_to(x+1,y+lidy+sl); c.line_to(x+1,y-1); c.line_to(x-1,y-1); c.close_path(); c.clip()
            if P.low>0: b=-ry+2*ry*P.low*.5; c.move_to(x-1,y+b); c.curve_to(x-.3,y+b+.07,x+.3,y+b+.07,x+1,y+b); c.line_to(x+1,y+1); c.line_to(x-1,y+1); c.close_path(); c.clip()
            def ell(): c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,math.tau); c.restore()
            c.new_path(); ell(); c.set_source_rgb(1,1,1); c.fill_preserve(); c.save(); c.clip()
            # soft lid shadow, pupil, glints
            g=cairo.LinearGradient(0,y+ry,0,y+ry*.35); g.add_color_stop_rgba(0,.55,.58,.80,.55); g.add_color_stop_rgba(1,.55,.58,.8,0); c.set_source(g); c.paint()
            px=x-sd*.055*(1-min(1,abs(P.gx)))+P.gx*.135; py=y+P.gy*.15-.005; r1,r2=.092*P.ps,.148*P.ps
            c.save(); c.translate(px,py); c.scale(r1,r2); c.arc(0,0,1,0,math.tau); c.restore(); K(); c.fill()
            c.save(); c.translate(px-.028*P.ps,py+.068*P.ps); c.scale(.030*P.ps,.044*P.ps); c.arc(0,0,1,0,math.tau); c.restore(); c.set_source_rgb(1,1,1); c.fill(); c.arc(px+.030*P.ps,py-.075*P.ps,.014*P.ps,0,7); c.fill(); c.restore()
            K(); c.set_line_width(.030); c.new_path(); ell(); c.stroke(); c.restore()
            K()
            if o<1 or abs(P.lid)>.01:
                pts=[]; 
                for i in range(41):
                    u=-1+i/20; yy=lidy+sl*u*rx
                    if (u**2+(yy/ry)**2)<=1.02: pts.append((x+u*rx,y+yy))
                if len(pts)>1: c.set_line_width(.046); c.move_to(*pts[0]); [c.line_to(*v) for v in pts[1:]]; c.stroke()
            if P.low>0:
                b=-ry+ry*P.low; hw=rx*math.sqrt(max(0,1-(b/ry)**2)); c.set_line_width(.03); c.move_to(x-hw,y+b); c.curve_to(x-hw*.4,y+b+.05,x+hw*.4,y+b+.05,x+hw,y+b); c.stroke()
            if P.lash:
                c.set_line_width(.04)
                for a in(.5,.85): c.move_to(x+sd*rx*math.cos(a),y+ry*math.sin(a)); c.line_to(x+sd*rx*1.32*math.cos(a),y+ry*1.28*math.sin(a)); c.stroke()
        if P.glass: K(); c.set_line_width(.045); c.save(); c.translate(x,y-.01); c.scale(.33,.36); c.arc(0,0,1,0,math.tau); c.restore(); c.stroke()
        # brow: tapered brush stroke
        h=P.bh+(P.bl if sd<0 else P.br); bx=sd*.40; by=.545+.15*h; pts=[]
        for i in range(17):
            u=i/16; xx=bx+sd*(u-.5)*.38; yy=by+P.ba*(u-.5)*.34+P.bc*.075*(1-(2*u-1.0)**2)-P.bc*.055*u*u*1.6; pts.append((xx,yy,.010+.042*math.sin(math.pi*min(1,.18+u*.80))**.8))
        K(); 
        up=[(a,b+w) for a,b,w in pts]; dn=[(a,b-w) for a,b,w in pts][::-1]; c.move_to(*up[0]); [c.line_to(*v) for v in up[1:]+dn]; c.close_path(); c.fill_preserve(); c.set_line_width(.012); c.stroke()
    if P.glass: K(); c.set_line_width(.045); c.move_to(-.05,.09); c.curve_to(-.02,.13,.02,.13,.05,.09); c.stroke()
    # mouth
    mx,my=P.mx,-.47+P.my; w=P.mw; n=33; U=np.linspace(-1,1,n); jag=P.jag*.02*np.sin(np.arange(n)*2.2)
    cen=my+P.ms*.16*(U**2-.55)+P.wob*.035*np.sin(U*8+P.t*9)
    if P.mo<.06: K(); c.set_line_width(.036); c.move_to(mx-w,cen[0]); [c.line_to(mx+u*w,v) for u,v in zip(U[1:],cen[1:])]; c.stroke()
    else:
        ar=np.sqrt(np.clip(1-U**2,0,1))**.75; top=cen+ar*(.10*P.mo)*(1-.6*max(0,P.ms))+jag; bot=cen-ar*(.52*P.mo)+jag
        poly=[(mx+u*w,v) for u,v in zip(U,top)]+[(mx+u*w,v) for u,v in zip(U[::-1],bot[::-1])]
        c.move_to(*poly[0]); [c.line_to(*v) for v in poly[1:]]; c.close_path(); c.set_source_rgb(.40,.10,.12); c.fill_preserve(); c.save(); c.clip()
        lo=bot.min(); hi=top.max()
        if P.tong: c.save(); c.translate(mx,lo+.02*P.mo); c.scale(w*.66,(hi-lo)*.42); c.arc(0,0,1,0,math.tau); c.restore(); c.set_source_rgb(.90,.36,.38); c.fill()
        if P.teeth: tpts=[(mx+u*w,v+.05) for u,v in zip(U,top)]+[(mx+u*w,v-.085*min(1,P.mo*1.6)*(1-.25*u*u)) for u,v in zip(U[::-1],top[::-1])]; c.move_to(*tpts[0]); [c.line_to(*v) for v in tpts[1:]]; c.close_path(); c.set_source_rgb(1,1,1); c.fill_preserve(); K(); c.set_line_width(.018); c.stroke()
        c.restore(); c.move_to(*poly[0]); [c.line_to(*v) for v in poly[1:]]; c.close_path(); K(); c.set_line_width(.036); c.stroke()
    if P.sweat>0:
        for i,(x,y,r) in enumerate(((.80,.42,.075),(-.86,.30,.06),(.92,.05,.05),(-.70,.72,.05))):
            f=min(1,max(0,P.sweat*4-i)); 
            if f<=0: continue
            y-=.10*((P.t*.45+i*.31)%1); r*=f; c.move_to(x,y+r*1.9); c.curve_to(x+r*.5,y+r*.9,x+r,y+r*.4,x+r,y-r*.1); c.arc_negative(x,y-r*.1,r,0,math.pi); c.curve_to(x-r,y+r*.4,x-r*.5,y+r*.9,x,y+r*1.9); c.close_path(); c.set_source_rgb(.62,.83,.98); c.fill_preserve(); c.set_source_rgb(.16,.36,.62); c.set_line_width(.018); c.stroke(); c.arc(x-r*.3,y,r*.25,0,7); c.set_source_rgb(1,1,1); c.fill()
    return s

HANDS=dict(relax=dict(c=(.30,.34,.38,.42),s=.10,th=.25),open=dict(c=(.03,.0,.0,.05),s=.42,th=-.15),fist=dict(c=(1.35,1.38,1.38,1.35),s=.0,th=1.05),point=dict(c=(.02,1.35,1.38,1.38),s=.0,th=1.0),grip=dict(c=(.72,.72,.74,.76),s=.05,th=.55),flat=dict(c=(.12,.10,.10,.12),s=.10,th=.10),claw=dict(c=(.45,.45,.45,.45),s=.38,th=.2),thumb=dict(c=(1.35,1.38,1.38,1.35),s=.0,th=-.75),ok=dict(c=(1.0,.10,.03,.02),s=.40,th=.95),pinch=dict(c=(.80,1.2,1.3,1.35),s=.05,th=.80),wrap=dict(c=(1.12,1.12,1.12,1.10),s=.02,th=.95))
def hand_grids(kind,flip):
    k=HANDS[kind] if isinstance(kind,str) else kind; g=[]
    z=np.array([.10,.0,-.12,-.25,-.36,-.42]); P=np.stack([z*0,z*0,z],1)[::-1]; g.append((sweep(P,np.array([.21,.245,.255,.235,.18,.14]),np.array([.10,.115,.13,.13,.125,.12]),16,ex=2.4),0))
    for i,(x,L) in enumerate(((.205,.35),(.068,.42),(-.069,.40),(-.200,.32))):
        cu=k['c'][i]; sp=(1.5-i)/1.5*k['s']*.62; p=np.array([x,0,-.36]); d=np.array([math.sin(sp),0,-math.cos(sp)]); pts=[p.copy()]
        for j,q in enumerate((.36,.34,.30)):
            a=cu*(.55+.45*j)*(1 if j else .8); ang=cu*(.8+.95*j) ; v=np.array([d[0]*math.cos(ang),-math.sin(ang),d[2]*math.cos(ang)]); 
            for _ in range(3): p=p+v*L*q/3; pts.append(p.copy())
        pts=np.array(pts); pts[1:-1]=.5*pts[1:-1]+.25*(pts[:-2]+pts[2:]); g.append((sweep(pts,np.linspace(.0575,.053,len(pts)),m=12),0))
    t=k['th']; p=np.array([.20,-.03,-.06]); pts=[p.copy()]; 
    for j,L in enumerate((.17,.15,.14)):
        a=.85-1.0*t*(.5+.5*j); v=np.array([math.sin(a),-.25-.75*max(0,t)*(.4+.4*j),-math.cos(a)]); v/=np.linalg.norm(v)
        for _ in range(2): p=p+v*L/2; pts.append(p.copy())
    g.append((sweep(np.array(pts),np.linspace(.080,.066,len(pts)),m=12),0))
    if flip: g=[(a*np.array([-1,1,1]),b) for a,b in g]
    return g
def chappal_grids():
    y=np.linspace(.40,-.98,14); w=np.interp(y,[-.98,-.7,-.3,.1,.40],[.24,.33,.30,.27,.24]); g=[(sweep(np.stack([y*0,y,y*0+z],1),w+.03,np.full(14,.055),22,side=(1,0,0),cap=(1.4,1.8),ex=3.),m) for z,m in((.06,1),(.15,2))]
    y=np.linspace(.32,-.80,12); w=np.interp(y,[-.8,-.5,0,.32],[.24,.27,.22,.20]); h=np.interp(y,[-.8,-.5,-.1,.32],[.10,.15,.26,.24]); g.append((sweep(np.stack([y*0,y,.20+h],1),w,h,18,side=(1,0,0)),0))
    for s in(-1,1): g.append((sweep(np.array([[0,-.66,.44],[s*.16,-.42,.53],[s*.27,-.10,.42],[s*.27,.04,.24]]),.045,m=8),1,None,.6))
    return g
def shoe_grids():
    y=np.linspace(.42,-1.02,15); w=np.interp(y,[-1.02,-.8,-.4,0,.42],[.27,.35,.355,.31,.27]); h=np.interp(y,[-1.02,-.85,-.55,-.2,.05,.42],[.17,.25,.34,.50,.60,.56])
    g=[]; P=np.stack([y*0,y,y*0+.105],1); g.append((sweep(P,w+.035,np.full(15,.105),24,side=(1,0,0),cap=(1.6,2.2),ex=3.),0))   # sole
    a=np.arange(24)/24*math.tau-math.pi
    def upper(ys,grow=0,cap=(1,1)):
        ww=np.interp(ys,y[::-1],w[::-1])+grow; hh=np.interp(ys,y[::-1],h[::-1])+grow; G=np.zeros((len(ys)+6,24,3)); 
        yy=np.concatenate([[ys[0]+.10+grow,ys[0]+.075,ys[0]+.04],ys,[ys[-1]-.05,ys[-1]-.09,ys[-1]-.115-grow]]); s=np.concatenate([[.01,.6,.88],np.ones(len(ys)),[.85,.55,.01]]); ww=np.concatenate([[ww[0]]*3,ww,[ww[-1]]*3])*s; hh=np.concatenate([[hh[0]]*3,hh,[hh[-1]]*3])*s
        cx=np.cos(a); up=np.where(cx>0,cx**.8 if False else np.abs(cx)**.75,-np.abs(cx)**.6*.12)
        G[...,0]=ww[:,None]*np.sign(np.sin(a))*np.abs(np.sin(a))**.8; G[...,1]=yy[:,None]; G[...,2]=.17+hh[:,None]*up; return G
    g.append((upper(np.linspace(.36,-.72,12)),1)); g.append((upper(np.linspace(-.70,-.93,5),.014),0))
    for i in range(3):
        yy=-.26-.145*i; hh=np.interp(yy,y[::-1],h[::-1])+.105; x=np.linspace(-.20,.20,7); g.append((sweep(np.stack([x,yy-.05*x/.2,hh+.075-.45*x**2],1),.034,m=8),0,None,.6))
    # tongue
    g.append((blob((0,-.05,.76),(.17,.10,.17),rot(-.5,0,0),8,14),1)); return g

POSE=dict(pitch=0,roll=0,sc=1,x=0,y=0,z=0,rot=0,sq=0,px=0,py=0,pz=0,pp=0,pl=0,pt=0,cp=0,cl=0,ct=0,hp=0,hl=0,ht=0,hz=0,hx=0,hy=0,hsq=0,
  aL=(-1.27,-.26,3.87),aR=(1.27,-.26,3.87),eL=(-.6,.9,-.35),eR=(.6,.9,-.35),kL='relax',kR='relax',rL=0,rR=0,bL=0,bR=0,dL=None,dR=None,
  fL=(-.60,0,0),fR=(.60,0,0),tL=-.28,tR=.28,uL=0,uR=0,nL=(-.25,-1,0),nR=(.25,-1,0),sw=0,swy=0)
PAL=dict(skin='#FFFFFF',skins='#C9CAE4',top='#1C66DF',pants='#222A42',shoe='#3579E6',string='#86C8F2',cloth='hoodie',hood=True,hair=None,hairc='#3A2418',hurt=0)
class Char:
    def __init__(c,name,**pal):
        c.name=name; p=dict(PAL); p.update(pal); c.pal=p; c.root=empty(name); r=c.root; h=lin
        c.img=image('face_'+name,1024,1024); ti=image('cloth_'+name,2048,1024); ti=put_image(ti,cloth_tex(p['cloth'],shade=(*[x*.55 for x in _s(p['top'])],.55)))
        si=image('sleeve_'+name,512,1024); si=put_image(si,sleeve_tex(p['cloth']!='shirt'))
        skin=toon('skin_'+name,h(p['skin']),h(p['skins']),-.30,.05); head=toon('head_'+name,h(p['skin']),h(p['skins']),-.34,.05,img=c.img,face=True)
        T=h(p['top']); ts=mul(T,(.42,.47,.55)); rc=tuple(min(1,x*1.5+.10) for x in T); top=toon('top_'+name,T,ts,.06,.05,img=ti,rim=.7,rimc=rc); top2=toon('top2_'+name,T,ts,.02,.06,rim=.7,rimc=rc); slv=toon('slv_'+name,T,ts,.04,.05,img=si,rim=.7,rimc=rc)
        Pn=h(p['pants']); pants=toon('pants_'+name,Pn,mul(Pn,(.45,.45,.5)),.04,.06,rim=.5,rimc=tuple(x*2.2+.01 for x in Pn))
        Sh=h(p['shoe']); shoe=toon('shoe_'+name,Sh,mul(Sh,(.5,.5,.6)),-.1,.05); wh=toon('white_'+name,(.93,.93,.95),(.60,.61,.76),-.1,.05); st=toon('str_'+name,h(p['string']),mul(h(p['string']),.6),-.2,.05)
        me=[]; c.head=Part('head_'+name,r,[head]); c.head.set([(blob((0,0,0),1.,n=40,m=64),0)]); c.torso=Part('torso_'+name,r,[top,top2,skin,st,pants]); c.arms=Part('arms_'+name,r,[slv]); c.legs=Part('legs_'+name,r,[pants,wh])
        c.hand=[Part('hand%d_%s'%(i,name),r,[skin]) for i in(0,1)]; c.shoes=[Part('shoe%d_%s'%(i,name),r,[wh if not p.get('chappal') else skin,shoe if not p.get('chappal') else toon('chp_'+name,h('#2456A8'),h('#143468'),-.1,.05),wh]) for i in(0,1)]; c.kh=[None,None]
        sg=shoe_grids() if not p.get('chappal') else chappal_grids(); c.sock=1 if p.get('chappal') else 0
        for s in c.shoes: s.set(sg)
        for i in(0,1): c.hand[i].set(hand_grids('relax',i==0),.72)
        c.hairp=None
        if p['hair']: c.hairp=Part('hair_'+name,r,[toon('hair_'+name,h(p['hairc']),mul(h(p['hairc']),.5),.05,.08,rim=.6,rimc=tuple(min(1,x*2+.05) for x in h(p['hairc'])))]); c.hairp.set(hair_grids(p['hair']))
        c.res=1024; c.last=None; c.pose()
    def objs(c): return [x.o for x in [c.head,c.torso,c.arms,c.legs,*c.hand,*c.shoes]+([c.hairp] if c.hairp else [])]
    def vis(c,on,head=True):
        for o in c.objs(): o.hide_render=not on
        if on and not head:
            c.head.o.hide_render=True
            if c.hairp: c.hairp.o.hide_render=True
    def pose(c,**kw):
        p=dict(POSE); p.update({k:v for k,v in kw.items() if k in POSE}); P=type('P',(),p); r=c.root; c.P=P
        r.location=(P.x,P.y,P.z); r.rotation_euler=(0,0,P.rot); r.scale=(P.sc*(1+P.sq*.45),P.sc*(1+P.sq*.45),P.sc*(1-P.sq)); bpy.context.view_layer.update()
        # spine
        n=19; v=np.linspace(0,1,n); Rp=rot(P.pp,P.pl,P.pt); pos=np.array([P.px,P.py,3.82+P.pz]); Q=[];F=[]
        for i in range(n):
            w=v[i]*v[i]*(3-2*v[i]); R=Rp@rot(P.cp*w,P.cl*w,P.ct*w); F.append(R); Q.append(pos.copy()); pos=pos+R@np.array([0,0,2.62/(n-1)])
        Q=np.array(Q); F=np.array(F); c.Q,c.F=Q,F
        rx=np.interp(v*2.62,[0,.16,.26,.5,1.4,2.05,2.28,2.45,2.62],[.86,.90,.93,.96,.955,.96,.86,.62,.34]); ry=np.interp(v*2.62,[0,.16,.26,.5,1.4,2.1,2.35,2.62],[.62,.64,.66,.69,.66,.60,.50,.30]); m=48; a=np.arange(m)/m*math.tau-math.pi
        sx=np.sign(np.sin(a))*np.abs(np.sin(a))**.88; cx=np.sign(np.cos(a))*np.abs(np.cos(a))**.88
        loc=np.stack([rx[:,None]*sx,-ry[:,None]*cx,np.zeros((n,m))],-1); G=np.einsum('nij,nmj->nmi',F,loc)+Q[:,None]
        bot=Q[0]+(G[0]-Q[0])*.02; G=np.concatenate([bot[None],G]); uv=np.zeros((n+1,m,2)); uv[...,0]=np.arange(m)/m; uv[1:,:,1]=v[:,None]*.999; T=[(G,0,uv)]
        def at(z,x,y): # point fixed to the chest frame at height z above hem
            f=np.clip(z/2.62,0,1)*(n-1); i=min(n-2,int(f)); k=f-i; q=Q[i]*(1-k)+Q[i+1]*k; return q+F[i]@np.array([x,y,max(0,z-2.62)])
        c.at=at; Rc=F[-1]
        # neck, hood, strings
        NB=at(2.45,0,-.02); hc=NB+Rc@np.array([P.hx,P.hy,1.48+P.hz])+rot(P.hp*.6,P.hl*.6,0)@np.array([0,0,.0])+np.array([math.sin(P.hl)*.35,-math.sin(P.hp)*-.30,0])
        T.append((sweep(np.linspace(NB-Rc@np.array([0,0,.25]),NB*.45+hc*.55,6),.25,m=16),2))
        if c.pal['hood']:
            b=np.linspace(-math.pi*.84,math.pi*.84,30); ab=np.minimum(1,np.abs(b)/math.pi)
            hx=.70*np.sin(b)*(1+.10*np.sin(ab*math.pi)); hy=-.50*np.cos(b)*np.where(ab<.5,1,1.05)+.03; hz=np.interp(ab,[0,.12,.3,.5,.75,1],[2.40,2.52,2.68,2.80,2.82,2.80]); hr=np.interp(ab,[0,.10,.25,.5,.8,1],[.075,.13,.19,.235,.23,.21])
            pts=np.array([at(z,x,y) for x,y,z in zip(hx,hy,hz)]); T.append((sweep(pts,hr*1.12,hr*.95,16,side=Rc@np.array([0,0,1.]),cap=(0,0)),1))
            c1=at(2.42,0,.56); B=blob((0,0,0),(.90,.40,.68),None,18,30); zz=B[...,2]/.68; B[...,0]*=np.where(zz<0,1-.30*zz*zz,1.); B=B@(Rc@rot(-.12,0,0)).T+c1; T.append((B,1))
        else: T.append((sweep(np.array([at(z,0,-.02) for z in(2.42,2.52,2.62)]),[.36,.35,.33],m=22),1))
        if c.pal['cloth'] in('hoodie','torn'):
            for q in(-1,1):
                L=[]
                for i in range(9):
                    u=i/8; z=2.36-1.02*u; x=q*(.255+.015*u)+P.sw*u*u*.30; f=float(np.interp(z,[1.2,1.4,2.1,2.35],[.665,.66,.60,.50])); L.append(at(z,x,-f*(1-.25*(x/.95)**2)-.055-abs(P.sw)*.10*u-P.swy*u*u*.4))
                L=np.array(L); T.append((sweep(L[:7],.052,m=10),3,None,.62)); T.append((sweep(L[6:],.036,m=8),3,None,.62)); T.append((blob(L[0],.075,n=8,m=10),3,None,.6))
        # pelvis
        pv=np.array([Q[0]+Rp@np.array([0,0,z]) for z in(-.50,-.36,-.18,.05,.22)]); T.append((sweep(pv,[.62,.80,.85,.84,.80],[.42,.54,.58,.57,.54],24,side=Rp@np.array([1.,0,0]),ex=2.3),4)); c.torso.set(T)
        # head
        o=c.head.o; o.location=hc; o.rotation_euler=(P.hp,P.hl,P.ht); o.scale=(1+P.hsq*.5,1+P.hsq*.5,1-P.hsq); c.hc=hc
        if c.hairp: c.hairp.o.location=hc; c.hairp.o.rotation_euler=o.rotation_euler; c.hairp.o.scale=o.scale
        # arms
        A=[]
        for i,sd in enumerate((-1,1)):
            S=at(2.10,sd*.72,-.02); W=np.array(P.aL if sd<0 else P.aR,float); E,W=ik(S,W,1.09,1.07,np.array(P.eL if sd<0 else P.eR,float)); pts=limb(S,E,W); u=np.linspace(0,1,len(pts))
            rr=np.interp(u,[0,.1,.45,.72,.84,.875,.90,1],[.30,.345,.325,.315,.325,.285,.262,.265]); G=sweep(pts,rr,m=22,side=(1,0,0),cap=(1,.35)); G2=G; A.append((G,0,np.clip(uvgrid(G,-.12,1.03),0.,.996)))
            d=pts[-1]-pts[-4]; d/=np.linalg.norm(d); hd=P.dL if sd<0 else P.dR
            if hd is not None: d=np.array(hd,float); d/=np.linalg.norm(d)
            ro,be=(P.rL,P.bL) if sd<0 else (P.rR,P.bR); q=Vector(d).to_track_quat('-Z','Y')@Euler((be,0,ro)).to_quaternion(); H=c.hand[i]; kd=P.kL if sd<0 else P.kR
            if kd!=c.kh[i]: H.set(hand_grids(kd,sd<0),.72); c.kh[i]=kd
            H.o.location=pts[-1]+(pts[-1]-pts[-3])/np.linalg.norm(pts[-1]-pts[-3])*.05; H.o.rotation_mode='QUATERNION'; H.o.rotation_quaternion=q; H.o.scale=(1.08,)*3
        c.arms.set(A,bias=.24)
        # legs
        Lg=[]
        for i,sd in enumerate((-1,1)):
            Hp=Q[0]+Rp@np.array([sd*.43,0,-.12]); f=np.array(P.fL if sd<0 else P.fR,float); an=f+np.array([0,.10,.62]); toe=P.tL if sd<0 else P.tR; up=P.uL if sd<0 else P.uR
            Kn,an=ik(Hp,an,1.60,1.55,np.array(P.nL if sd<0 else P.nR,float)); pts=limb(Hp,Kn,an,26,5); u=np.linspace(0,1,len(pts)); rr=np.interp(u,[0,.4,.7,.86,.90,.925,1],[.44,.41,.385,.385,.34,.275,.27])
            Lg.append((sweep(pts,rr,m=22,cap=(1,.3)),0)); Lg.append((sweep(np.linspace(pts[-1]+[0,0,.05],an+np.array([0,0,-.16]),4),.19,m=14),1)); s=c.shoes[i].o; s.location=an-np.array([0,.10,.62])*1.; s.rotation_euler=(up,0,toe)
        c.legs.set(Lg,bias=.26)
    def face(c,**kw):
        kw.setdefault('hurt',c.pal['hurt']); key=(c.res,repr(sorted(kw.items())))
        if key!=c.last: c.img=put_image(c.img,face(kw,c.res)); c.last=key
def _s(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def hair_grids(kind):
    m=72; a=np.arange(m)/m*math.tau-math.pi; ab=np.abs(a); tri=lambda x:np.abs((x%1)*2-1); D2=math.radians
    if kind=='messy': H=np.interp(ab,[0,.5,1.0,1.4,2.0,math.pi],[D2(44),D2(40),D2(70),D2(98),D2(112),D2(122)])+.15*tri(a*1.6+.2)*np.interp(ab,[0,1,1.4,3.2],[1,.6,.3,.8]); th=.11; 
    elif kind=='neat': H=np.interp(ab,[0,.55,.9,1.35,1.5,2.2,math.pi],[D2(36),D2(38),D2(48),D2(88),D2(104),D2(108),D2(114)])+.10*np.where((a>-.6)&(a<.9),(a+.6)*.35,0); th=.08
    elif kind in('bob','bun','pony'): H=np.interp(ab,[0,.35,.9,1.25,1.7,math.pi],[D2(34),D2(48),D2(72),D2(120),D2(128),D2(125)] if kind=='bob' else [D2(36),D2(44),D2(62),D2(92),D2(108),D2(118)]); th=.09 if kind!='bob' else .13
    n=20; G=np.zeros((n+3,m,3))
    for i in range(n+3):
        u=min(1,i/(n-1)); t=.003+u*H; r=1+th*np.sin(min(1,u*3+.25)*math.pi/2)*(1 if i<n else (.62,.30,-.03)[i-n])
        if kind=='messy': r=r+.05*np.sin(a*9+u*5)*u*(i<n)+.07*np.maximum(0,np.sin(a*4+1))*(1-u)*(i<n)
        else: r=r+.018*np.sin(a*14)*u*(i<n)
        G[i,:,0]=r*np.sin(t)*np.sin(a); G[i,:,1]=-r*np.sin(t)*np.cos(a); G[i,:,2]=r*np.cos(t)
    g=[(G,0)]
    if kind=='messy':
        for x,y,z,l,dx in((.0,-.25,1.02,.30,.22),(-.25,.05,1.0,.26,-.25),(.28,.1,.98,.24,.30)): P=np.array([[x,y,z],[x+dx*.4,y-.05,z+l*.6],[x+dx,y-.08,z+l*.85]]); g.append((sweep(P,[.16,.10,.02],m=10),0))
    if kind=='bun': g.append((blob((0,.55,1.02),(.42,.40,.38),n=12,m=20),0))
    if kind=='pony':
        for s in(-1,1): P=np.array([[s*.95,.25,.35],[s*1.30,.32,.25],[s*1.42,.34,-.25],[s*1.32,.30,-.75],[s*1.2,.28,-1.0]]); g.append((sweep(P,[.14,.25,.27,.19,.05],m=14),0))
    return g
