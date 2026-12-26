import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler, noise
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def link(o,parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent=parent
    return o
def empty(n,parent=None):
    return link(D.objects.new(n,None),parent)
def mesh(n,v,f,mat=None,parent=None,smooth=True):
    m=D.meshes.new(n); m.from_pydata([tuple(p) for p in v],[],f); m.update()
    if smooth: m.shade_smooth()
    o=link(D.objects.new(n,m),parent)
    if mat: m.materials.append(mat)
    return o
def grid_faces(nu,nv,wrap=False):
    F=[]
    for i in range(nu-(0 if wrap else 1)):
        for j in range(nv-1):
            a=i*nv+j; b=((i+1)%nu)*nv+j; F.append((a,b,b+1,a+1))
    return F
def tube(n,pts,rad,mat,parent=None,cyclic=False):
    c=D.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=5; c.use_fill_caps=True; c.resolution_u=6
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u=cyclic
    o=link(D.objects.new(n,c),parent); c.materials.append(mat); set_tube(o,pts,rad); return o
def set_tube(o,pts,rad):
    bp=o.data.splines[0].bezier_points
    if not hasattr(rad,'__len__'): rad=[rad]*len(pts)
    for b,p,r in zip(bp,pts,rad):
        b.co=p; b.radius=r; b.handle_left_type=b.handle_right_type='AUTO'
def sphere(n,r,mat,parent=None,loc=(0,0,0),scale=(1,1,1),seg=40):
    import bmesh
    m=D.meshes.new(n); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r); bm.to_mesh(m); bm.free(); m.shade_smooth()
    m.materials.append(mat); o=link(D.objects.new(n,m),parent); o.location=loc; o.scale=scale; return o
def box(n,size,mat,loc=(0,0,0),parent=None,bev=.02):
    x,y,z=[s/2 for s in size]
    v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    o=mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,parent,False); o.location=loc
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
def revolve(n,prof,mat,parent=None,seg=96,jit=0,seed=0):
    prof=np.array(prof); V=[]
    for i in range(seg):
        a=i/seg*math.tau
        for r,z in prof:
            k=1+jit*noise.noise(Vector((math.cos(a)*1.3+seed,math.sin(a)*1.3,z*1.5)))
            V.append((math.sin(a)*r*k,-math.cos(a)*r*k,z))
    return mesh(n,V,[f[::-1] for f in grid_faces(seg,len(prof),True)],mat,parent)

# ---------- materials ----------
class N:
    def __init__(s,name):
        s.m=D.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.p=s.t.nodes.get('Principled BSDF')
        if s.p is None:
            s.p=s.t.nodes.new('ShaderNodeBsdfPrincipled'); o=s.t.nodes.new('ShaderNodeOutputMaterial'); s.t.links.new(s.p.outputs[0],o.inputs[0])
    def n(s,t,**k):
        x=s.t.nodes.new('ShaderNode'+t)
        for a,b in k.items():
            if a[0]=='_': x.inputs[a[1:].replace('_',' ')].default_value=b
            else: setattr(x,a,b)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def set(s,**k):
        for a,b in k.items(): s.p.inputs[a.replace('_',' ')].default_value=b
        return s
    def ramp(s,fac,stops):
        r=s.n('ValToRGB'); s.l(fac,r.inputs[0]); e=r.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for x,(p,c) in zip(e,stops): x.position=p; x.color=(*c,1)
        return r.outputs[0]
BOIL=[]   # noise nodes whose W moves a hair every pose: thumbprints of the animator
def clay(name,c1,c2,rough=.72,scale=1.,rings=0,soot=False,bump=.5,coat=0):
    m=N(name); tc=m.n('TexCoord').outputs['Object']
    big=m.n('TexNoise',noise_dimensions='4D',_Scale=2.6*scale,_Detail=6.,_Roughness=.65); m.l(tc,big.inputs[0])
    col=m.ramp(big.outputs[0],[(.32,c1),(.68,c2)])
    fine=m.n('TexNoise',noise_dimensions='4D',_Scale=38.*scale,_Detail=5.,_Roughness=.7); m.l(tc,fine.inputs[0])
    dents=m.n('TexNoise',noise_dimensions='4D',_Scale=7.*scale,_Detail=1.5); m.l(tc,dents.inputs[0]); BOIL.append(dents.inputs['W'])
    # specks of grit
    v=m.n('TexVoronoi',_Scale=46.*scale); m.l(tc,v.inputs[0])
    speck=m.ramp(v.outputs['Distance'],[(.10,(.45,.45,.45)),(.2,(1,1,1))])
    mx=m.n('MixRGB',blend_type='MULTIPLY'); mx.inputs[0].default_value=.55; m.l(col,mx.inputs[1]); m.l(speck,mx.inputs[2]); out=mx.outputs[0]
    if soot:
        sp=m.n('SeparateXYZ'); m.l(tc,sp.inputs[0]); ad=m.n('Math',operation='ADD'); m.l(sp.outputs[2],ad.inputs[0])
        k=m.n('Math',operation='MULTIPLY'); m.l(big.outputs[0],k.inputs[0]); k.inputs[1].default_value=.9; m.l(k.outputs[0],ad.inputs[1])
        s=m.ramp(ad.outputs[0],[(.40,(.30,.22,.2)),(.85,(1,1,1))])
        m2=m.n('MixRGB',blend_type='MULTIPLY'); m2.inputs[0].default_value=.8; m.l(out,m2.inputs[1]); m.l(s,m2.inputs[2]); out=m2.outputs[0]
    m.l(out,m.p.inputs['Base Color'])
    b=m.n('Bump',_Strength=bump,_Distance=.03); m.l(dents.outputs[0],b.inputs['Height'])
    b2=m.n('Bump',_Strength=bump*.7,_Distance=.008); m.l(fine.outputs[0],b2.inputs['Height']); m.l(b.outputs[0],b2.inputs['Normal']); last=b2
    if rings:
        w=m.n('TexWave',bands_direction='Z',_Scale=rings,_Distortion=5.,_Detail=3.,_Detail_Scale=.6); m.l(tc,w.inputs[0])
        b3=m.n('Bump',_Strength=.22,_Distance=.02); m.l(w.outputs['Fac'],b3.inputs['Height']); m.l(b2.outputs[0],b3.inputs['Normal']); last=b3
    m.l(last.outputs[0],m.p.inputs['Normal'])
    m.set(Roughness=rough,Coat_Weight=coat,Coat_Roughness=.25); return m.m
def plain(name,c,rough=.5,metal=0,coat=0,emit=0,sss=0,trans=0):
    m=N(name); m.set(Base_Color=(*c,1),Roughness=rough,Metallic=metal,Coat_Weight=coat,Transmission_Weight=trans)
    if emit: m.set(Emission_Color=(*c,1),Emission_Strength=emit)
    if sss: m.set(Subsurface_Weight=sss,Subsurface_Scale=.08)
    return m.m
def wood(name,c1,c2,axis='X',rough=.55):
    m=N(name); tc=m.n('TexCoord').outputs['Object']; mp=m.n('Mapping'); m.l(tc,mp.inputs[0])
    mp.inputs['Scale'].default_value=(.35,5,5) if axis=='X' else (5,5,.35)
    oi=m.n('ObjectInfo'); cb=m.n('CombineXYZ'); mu=m.n('Math',operation='MULTIPLY'); m.l(oi.outputs['Random'],mu.inputs[0]); mu.inputs[1].default_value=40
    m.l(mu.outputs[0],cb.inputs[0]); m.l(mu.outputs[0],cb.inputs[1]); m.l(cb.outputs[0],mp.inputs['Location'])
    a=m.n('TexNoise',_Scale=2.2,_Detail=9.,_Roughness=.68,_Distortion=.8); m.l(mp.outputs[0],a.inputs[0])
    m.l(m.ramp(a.outputs[0],[(.3,c1),(.7,c2)]),m.p.inputs['Base Color'])
    st=m.n('TexNoise',_Scale=1.1,_Detail=4.); m.l(tc,st.inputs[0]); m.l(m.ramp(st.outputs[0],[(.42,(.16,)*3),(.62,(rough+.2,)*3)]),m.p.inputs['Roughness'])
    b=m.n('Bump',_Strength=.6,_Distance=.02); m.l(a.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); return m.m
def eye_mat(name,iris1,iris2,pupil=.95):
    m=N(name); tc=m.n('TexCoord').outputs['Object']; nz=m.n('VectorMath',operation='NORMALIZE'); m.l(tc,nz.inputs[0])
    d=m.n('VectorMath',operation='DOT_PRODUCT'); m.l(nz.outputs[0],d.inputs[0]); d.inputs[1].default_value=(0,-1,0)
    # value 0 at centre -> 1 far
    ac=m.n('Math',operation='ARCCOSINE'); m.l(d.outputs['Value'],ac.inputs[0])
    c=m.ramp(ac.outputs[0],[(.0,(.004,.003,.003)),(.27,(.004,.003,.003)),(.30,iris1),(.50,iris2),(.56,(.03,.012,.006)),(.60,(.86,.83,.77))])
    m.l(c,m.p.inputs['Base Color']); m.set(Roughness=.22,Coat_Weight=1.,Coat_Roughness=.02); return m.m

# ---------- KADAK ----------
PROF=[(0,.50),(.06,.555),(.2,.615),(.5,.71),(.9,.80),(1.25,.845),(1.45,.86),(1.58,.895),(1.70,.95),(1.78,.965),(1.82,.94)]
PZ=np.array([p[0] for p in PROF]); PR=np.array([p[1] for p in PROF])
from scipy.interpolate import PchipInterpolator
_R=PchipInterpolator(PZ,PR)
def R(z): return float(_R(max(0,min(1.82,z))))
def S(a,z,off=0): r=R(z)+off; return Vector((math.sin(a)*r,-math.cos(a)*r,z))
def cup_profile():
    z=np.linspace(0,1.82,60); out=[(0.001,0),(.3,0)]+[(R(q),q) for q in z]
    out+=[(.90,1.825),(.87,1.80),(.855,1.72),(.82,1.5),(.7,.6),(.5,.2),(0.001,.15)]
    return out
def notch(o,a0=.95,w=.17,d=.16):
    for v in o.data.vertices:
        a=math.atan2(v.co.x,-v.co.y)
        if v.co.z>1.5:
            k=max(0,1-abs(a-a0)/w); k=min(1,k*1.6)
            j=.03*math.sin(a*60)
            v.co.z-=(d+j)*k*max(0,min(1,(v.co.z-1.5)/.2))
SHARED={}
def shared():
    if SHARED: return SHARED
    s=SHARED
    s['clay']=clay('terracotta',(.33,.095,.038),(.56,.20,.085),rings=3.1,soot=True)
    s['clay2']=clay('terracotta limbs',(.36,.105,.042),(.56,.20,.085),scale=1.6,bump=.4)
    s['lip']=clay('lip',(.24,.06,.03),(.34,.10,.05),scale=2)
    s['brow']=clay('brow',(.035,.014,.008),(.07,.03,.016),scale=2.4,bump=.8)
    s['eye']=eye_mat('eye',(.42,.16,.03),(.20,.06,.012))
    s['mouth']=plain('mouth',(.035,.006,.006),.35)
    s['teeth']=clay('teeth',(.78,.72,.58),(.86,.81,.69),scale=1.5,bump=.15,rough=.35,coat=.4)
    s['tongue']=clay('tongue',(.55,.10,.09),(.66,.17,.14),scale=2,rough=.35,bump=.3,coat=.5)
    s['gold']=plain('gold',(1.,.62,.18),.24,1.)
    s['white']=clay('sole',(.75,.72,.66),(.83,.80,.74),scale=2,bump=.2,rough=.6)
    s['blue']=clay('strap',(.02,.10,.38),(.03,.15,.48),scale=2,bump=.2,rough=.45)
    # chai
    m=N('chai'); tc=m.n('TexCoord').outputs['Object']; n=m.n('TexNoise',noise_dimensions='4D',_Scale=4.,_Detail=6.,_Distortion=1.2); m.l(tc,n.inputs[0]); BOIL.append(n.inputs['W'])
    m.l(m.ramp(n.outputs[0],[(.35,(.30,.115,.035)),(.68,(.52,.26,.105))]),m.p.inputs['Base Color']); m.set(Roughness=.12,Coat_Weight=.6,Subsurface_Weight=.2,Subsurface_Scale=.05); s['chai']=m.m
    # gamcha
    m=N('gamcha'); uv=m.n('UVMap').outputs[0]; sp=m.n('SeparateXYZ'); m.l(uv,sp.inputs[0])
    def stripe(sock,fr,w):
        a=m.n('Math',operation='MULTIPLY'); m.l(sock,a.inputs[0]); a.inputs[1].default_value=fr
        f=m.n('Math',operation='FRACT'); m.l(a.outputs[0],f.inputs[0]); g=m.n('Math',operation='LESS_THAN'); m.l(f.outputs[0],g.inputs[0]); g.inputs[1].default_value=w; return g.outputs[0]
    a=stripe(sp.outputs[0],1.,.28); b=stripe(sp.outputs[1],1.,.28); ad=m.n('Math',operation='ADD'); m.l(a,ad.inputs[0]); m.l(b,ad.inputs[1])
    hf=m.n('Math',operation='MULTIPLY'); m.l(ad.outputs[0],hf.inputs[0]); hf.inputs[1].default_value=.5
    m.l(m.ramp(hf.outputs[0],[(0,(.50,.018,.02)),(.5,(.62,.20,.16)),(1,(.80,.70,.58))]),m.p.inputs['Base Color'])
    wv=m.n('TexVoronoi',_Scale=26.); m.l(uv,wv.inputs[0]); bp=m.n('Bump',_Strength=.8,_Distance=.01); m.l(wv.outputs[0],bp.inputs['Height']); m.l(bp.outputs[0],m.p.inputs['Normal'])
    m.set(Roughness=.95,Sheen_Weight=.6); s['cloth']=m.m
    # cotton steam
    m=N('cotton'); m.set(Base_Color=(.93,.91,.88,1),Roughness=1.,Subsurface_Weight=.7,Subsurface_Scale=.12,Sheen_Weight=.5,Emission_Color=(1,.95,.88,1),Emission_Strength=.05)
    tc=m.n('TexCoord').outputs['Object']; n=m.n('TexNoise',_Scale=9.,_Detail=8.,_Roughness=.8,_Distortion=1.5); m.l(tc,n.inputs[0]); b=m.n('Bump',_Strength=1.,_Distance=.09); m.l(n.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); s['cotton']=m.m
    return s
def cloth_strip(n,nu,nv,mat,parent):
    o=mesh(n,[(i*.01,j*.01,0) for i in range(nu) for j in range(nv)],grid_faces(nu,nv),mat,parent)
    uv=o.data.uv_layers.new(name='UVMap'); return o
def set_strip(o,P,U):
    me=o.data; me.vertices.foreach_set('co',np.asarray(P,dtype='f').ravel())
    U=np.asarray(U); idx=np.empty(len(me.loops),dtype='i'); me.loops.foreach_get('vertex_index',idx)
    me.uv_layers[0].data.foreach_set('uv',U[idx].astype('f').ravel()); me.update()
def make_hand(n,kind,mat):
    """fingers along -Z from the wrist, thumb toward +X; fused like one lump of clay"""
    import bmesh
    bm=bmesh.new()
    def blob(c,r,s=(1,1,1)):
        M=Matrix.Translation(c)@Matrix.Diagonal((*s,1)); bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=r,matrix=M)
    def finger(p,d,L,r):
        for i in range(9): q=i/8; blob(Vector(p)+Vector(d)*L*q,r*(1-.12*q))
    blob((0,0,-.10),.125,(1.05,.72,1.1)); blob((0,0,-.02),.085)
    if kind=='open':
        for x,L in((-.085,.15),(0,.18),(.08,.15)): finger((x,0,-.17),(x*2.6,-.1,-1),L,.043)
        finger((.10,0,-.08),(.85,-.1,-.5),.13,.045)
    elif kind=='fist':
        for x in(-.08,0,.08): finger((x,-.03,-.20),(0,-1,.35),.09,.05)
        finger((.09,-.03,-.09),(-.2,-1,-.35),.12,.045)
    elif kind=='point':
        finger((-.01,0,-.18),(0,0,-1),.21,.043)
        for x in(-.08,.07): finger((x,-.03,-.18),(0,-1,.4),.07,.047)
        finger((.10,0,-.08),(.2,-.9,-.3),.10,.044)
    m=D.meshes.new(n); bm.to_mesh(m); bm.free(); m.materials.append(mat); o=link(D.objects.new(n,m))
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.014; r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.iterations=6; s.factor=.5
    dg=bpy.context.evaluated_depsgraph_get(); me=D.meshes.new_from_object(o.evaluated_get(dg)); D.objects.remove(o); me.shade_smooth()
    if not me.materials: me.materials.append(mat)
    return me

NEUTRAL=dict(x=0,y=0,z=0,rot=0,lean=0,pitch=0,squash=0,twist=0,
  gx=0,gz=0,lidU=.18,lidL=.0,wide=0, blink=0, lidTilt=0,
  bh=0,ba=0,bc=.3,bhL=0,bhR=0,
  mw=.34,mo=0,ms=.5,mx=0,mz=.62,teeth=1,
  hL=(-1.05,-.15,.50),hR=(1.05,-.15,.50),hkL='open',hkR='open',hrL=0,hrR=0,
  fL=(0,0,0),fR=(0,0,0),
  steam=1,steamw=1,steamlean=0,boil=0,steammode=0,chaitilt=0,swing=0,t=0)
class Kadak:
    def __init__(k,name='Kadak'):
        s=shared(); k.s=s; k.root=empty(name); k.body=empty(name+'_b',k.root)
        k.cup=revolve('cup',cup_profile(),s['clay'],k.body,160,.022); notch(k.cup)
        # gold-mended crack
        def crack(pts,r): return tube('crack',[S(a,z,.004) for a,z in pts],r,s['gold'],k.body)
        crack([(.93,1.655),(.86,1.57),(.93,1.47),(.80,1.36),(.88,1.22),(.76,1.06),(.82,.92),(.70,.78),(.74,.68)],[.030,.026,.030,.024,.027,.021,.018,.013,.004])
        crack([(.80,1.36),(.97,1.28),(1.02,1.14),(1.16,1.05)],[.024,.019,.016,.003]); crack([(.76,1.06),(.62,.99),(.60,.92)],[.018,.012,.003]); crack([(.93,1.47),(1.08,1.50),(1.16,1.44)],[.019,.013,.003])
        k.chai=revolve('chai',[(0.001,1.60),(.2,1.60),(.4,1.60),(.6,1.603),(.76,1.612),(.835,1.63)],s['chai'],k.body)
        k.bub=[sphere('bub',1,s['chai'],k.body,seg=20) for _ in range(16)]
        k.eyes=[];k.lids=[]
        for sd in(-1,1):
            e=empty('eye',k.body); a=sd*.36; e.location=S(a,1.10,-.075); e.rotation_euler=(0,0,a*.55)
            b=sphere('ball',.245,s['eye'],e)
            up=k._lid(.262,s['clay2'],e); lo=k._lid(.260,s['clay2'],e)
            k.eyes.append((e,b)); k.lids.append((up,lo))
        k.brows=[tube('brow',[(i,0,0) for i in range(5)],.05,s['brow'],k.body) for _ in(0,1)]
        k.nose=sphere('nose',.085,s['clay2'],k.body,S(0,.90,.03),(1.15,.9,.85))
        k.NU,k.NV=41,9
        def patch(n,mat): return mesh(n,[(i*.01,j*.01,0) for i in range(k.NU) for j in range(k.NV)],[f for f in grid_faces(k.NU,k.NV)],mat,k.body)
        k.mouth=patch('mouth',s['mouth']); k.teeth=patch('teeth',s['teeth']); k.tongue=patch('tongue',s['tongue'])
        k.lip=tube('lip',[(math.cos(i),math.sin(i),0) for i in range(28)],.03,s['lip'],k.body,True)
        k.SU,k.SV=121,9
        k.scarf=cloth_strip('scarf',k.SU,k.SV,s['cloth'],k.body); so=k.scarf.modifiers.new('s','SOLIDIFY'); so.thickness=.025
        k.knot=sphere('knot',.11,s['cloth'],k.body,S(-.75,.27,.10),(1,.8,1.1)); k.knot.data.uv_layers.new(name='UVMap') if not k.knot.data.uv_layers else None
        for l,v in zip(k.knot.data.uv_layers[0].data,k.knot.data.loops):
            c=k.knot.data.vertices[v.vertex_index].co; l.uv=(c.x*9,c.z*9)
        k.tails=[]
        for _ in(0,1):
            q=cloth_strip('tail',21,9,s['cloth'],k.body); m=q.modifiers.new('s','SOLIDIFY'); m.thickness=.02; k.tails.append(q)
        k.arms=[tube('arm',[(0,0,-i*.1) for i in range(5)],.07,s['clay2'],k.body) for _ in(0,1)]
        k.hm={q:make_hand('h_'+q,q,s['clay2']) for q in('open','fist','point')}
        k.hands=[link(D.objects.new('hand',k.hm['open']),k.body) for _ in(0,1)]
        k.legs=[tube('leg',[(0,0,-i*.1) for i in range(3)],.10,s['clay2'],k.root) for _ in(0,1)]
        k.feet=[]
        for sd in(-1,1):
            f=empty('foot',k.root); sphere('sole',.2,s['white'],f,(0,-.06,.035),(.78,1.3,.17)); sphere('sole2',.2,s['blue'],f,(0,-.06,.015),(.80,1.32,.12))
            sphere('ft',.15,s['clay2'],f,(0,-.05,.105),(.85,1.35,.62))
            for x in(-1,1): tube('strap',[(0,-.225,.13),(x*.07,-.13,.205),(x*.145,.01,.085)],[.02,.026,.022],s['blue'],f)
            k.feet.append(f)
        k.puffs=[]
        rr=random.Random(4)
        for i in range(26):
            o=sphere('puff',1,s['cotton'],k.body,seg=48); se=rr.random()*50
            for v in o.data.vertices:
                n=v.co.normalized(); q=n*1.7+Vector((se,0,0)); v.co=n*(1+.42*noise.fractal(q,1,2,4)+.10*noise.noise(n*7+Vector((se,0,0))))
            k.puffs.append(o)
        k.pose()
    def _lid(k,r,mat,par):
        V=[];nu,nv=33,14
        for i in range(nu):
            a=-math.pi/2+math.pi*i/(nu-1)      # around X axis span
            for j in range(nv):
                b=math.pi*j/(nv-1)
                # half shell: covers +Z half
                V.append((r*math.cos(b),r*math.sin(b)*math.sin(a),r*math.sin(b)*math.cos(a)))
        o=mesh('lid',V,grid_faces(nu,nv),mat,par); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.03; m.offset=1; return o
    def pose(k,**kw):
        p=dict(NEUTRAL); p.update(kw); P=type('P',(),p); t=P.t
        k.root.location=(P.x,P.y,P.z); k.root.rotation_euler=(0,0,P.rot)
        q=P.squash; k.body.location=(0,0,.30); k.body.rotation_euler=(P.pitch,P.lean,P.twist); k.body.scale=(1+q*.45,1+q*.45,1-q)
        # eyes
        for i,sd in enumerate((-1,1)):
            e,b=k.eyes[i]; up,lo=k.lids[i]; w=1+.10*P.wide; e.scale=(w,w,w*(1+.08*P.wide))
            b.rotation_euler=(-P.gz*.55,0,P.gx*.6-e.rotation_euler.z*.6)
            # lid rotation: shell covers top half when rotated 0 ; opening tilts back
            u=max(P.lidU-P.wide*.2,P.blink); l=max(P.lidL,P.blink*.55)
            up.rotation_euler=(math.radians(-62+95*u),sd*P.lidTilt,0)
            lo.rotation_euler=(math.radians(180+62-62*l-(33*l if P.blink>.5 else 0)*0),0,0)
        for i,sd in enumerate((-1,1)):
            h=P.bh+(P.bhL if sd<0 else P.bhR); pts=[]
            for j in range(5):
                u=j/4; a=sd*(.12+.50*u); z=1.40+.10*P.wide+.17*h+P.ba*(u-.5)*.30+P.bc*.10*(1-(2*u-1)**2)-.02
                pts.append(S(a,min(1.72,z),.055))
            set_tube(k.brows[i],pts,[.040,.058,.060,.050,.026])
        # mouth
        U=np.linspace(-1,1,k.NU); o=P.mo
        cl=P.mz+P.ms*.16*(U**2-.35)
        arch=np.sqrt(np.clip(1-U**2,0,1))**.8
        top=cl+arch*(.012+.13*o); bot=cl-arch*(.012+.27*o)
        A=P.mx*.2+U*P.mw
        def put(ob,hi,lo,off):
            V=[]
            for i in range(k.NU):
                for j in range(k.NV):
                    f=j/(k.NV-1); z=lo[i]*(1-f)+hi[i]*f; V.append(S(A[i],z,off+0*f))
            ob.data.vertices.foreach_set('co',np.array(V,dtype='f').ravel()); ob.data.update()
        put(k.mouth,top,bot,.016)
        th=np.maximum(top-np.minimum(.085,(.4*(top-bot))),bot); put(k.teeth,top,th,.026); k.teeth.hide_render=P.mo<.12 or not P.teeth
        tb=bot+(top-bot)*.38*np.sqrt(np.clip(1-(U/.8)**2,0,1)); put(k.tongue,tb,bot,.028); k.tongue.hide_render=P.mo<.3
        ii=np.linspace(0,k.NU-1,15).round().astype(int); L=[S(A[i],top[i],.018) for i in ii]+[S(A[i],bot[i],.018) for i in ii[::-1][1:-1]]
        set_tube(k.lip,L,.028)
        # scarf wrap
        V=[];UV=[]
        for i in range(k.SU):
            a=i/(k.SU-1)*math.tau-.75
            for j in range(k.SV):
                v=j/(k.SV-1); f=.02*math.sin(a*7+v*5)+.016*math.sin(a*13-v*9)
                z=.10+.27*v+.035*math.sin(a+1.2)+.02*math.sin(a*5); V.append(S(a,z,.035+.055*math.sin(v*math.pi)+f)); UV.append((i/(k.SU-1)*26,v*3.0))
        set_strip(k.scarf,V,UV)
        for m,tl in enumerate(k.tails):
            V=[];UV=[]; ba=-.75+(.10 if m else -.12); L=.50 if m else .40
            for i in range(21):
                u=i/20; sw=P.swing*u*u*.45+.03*math.sin(t*2.1+m+u*3)*u
                for j in range(9):
                    v=j/8-.5; a=ba+v*(.10+.22*u)+sw+(.15 if m else -.18)*u
                    z=.27-L*u; V.append(S(a,max(z,0),.11+.035*math.sin(v*11+u*3+m)+.05*u+abs(P.swing)*.12*u)+Vector((0,0,min(z,0)))); UV.append((u*L*11,v*2.6*(.6+u*.6)))
            set_strip(tl,V,UV)
        # arms
        for i,sd in enumerate((-1,1)):
            h=Vector(P.hL if sd<0 else P.hR); s0=S(sd*1.42,.80,-.03); mid=(s0+h)/2; d=h-s0; L=1.02
            sag=math.sqrt(max(.0,(L*L-d.length_squared)))*.5
            elb=mid+Vector((sd*.75,.25,-.55)).normalized()*sag
            pts=[s0, s0.lerp(elb,.55)+(elb-mid)*.12, elb, elb.lerp(h,.55)+(elb-mid)*.10, h]
            set_tube(k.arms[i],pts,[.088,.076,.070,.066,.066])
            ho=k.hands[i]; kd=P.hkL if sd<0 else P.hkR; ho.data=k.hm[kd]; dr=(h-elb).normalized()
            Q=dr.to_track_quat('-Z','Y'); ho.location=h; ho.rotation_mode='QUATERNION'; ho.rotation_quaternion=Q@Euler((0,0,(P.hrL if sd<0 else P.hrR))).to_quaternion(); ho.scale=(-1.1*sd,1.1,1.1)
        # legs
        bm=Matrix.Translation(k.body.location)@Euler(k.body.rotation_euler).to_matrix().to_4x4()@Matrix.Diagonal((*k.body.scale,1))
        for i,sd in enumerate((-1,1)):
            f=Vector(P.fL if sd<0 else P.fR); g=Vector((sd*.27,-.02,0))+f; k.feet[i].location=g; k.feet[i].rotation_euler=(f.z*-.6,0,sd*.18)
            hp=bm@Vector((sd*.25,0,.08)); an=g+Vector((0,.03,.12)); set_tube(k.legs[i],[hp,(hp+an)/2+Vector((0,-.05,0)),an],[.115,.10,.095])
        # chai + bubbles
        k.chai.rotation_euler=(0,0,t*.3); k.chai.scale=(1,1,1); k.chai.location=(0,0,0)
        for i,b in enumerate(k.bub):
            ph=(t*1.9+U_(i,1))%1; a=U_(i+int(t*1.9+U_(i,1))*31,2)*math.tau; r=.72*math.sqrt(U_(i+int(t*1.9+U_(i,1))*17,3)); s=P.boil*(.07+.13*U_(i,4))*math.sin(ph*math.pi)
            b.location=(math.cos(a)*r,math.sin(a)*r,1.60+s*.35+P.boil*.08); b.scale=(max(s,.0001),)*3; b.hide_render=s<.01
        k.chai.location.z=P.boil*.10
        # steam hair: mode 0 soft curl, 1 angry mushroom, 2 scared spikes, 3 limp/thin
        N_=len(k.puffs)
        for i,o in enumerate(k.puffs):
            u=i/(N_-1); st=P.steam; ro=U_(i,5)*6
            curl=1.0
            z=1.66+1.02*u*st; x=.26*P.steamw*math.sin(u*4.6+t*1.1)*(.35+u); y=.12*math.cos(u*5+t*.9)*u; r=.235*(1-u)**.62*(.8+.35*U_(i,6))+.035
            if u>.72: # curled tip
                c=(u-.72)/.28*4.4; bx=.26*P.steamw*math.sin(.72*4.6+t*1.1)*(1.07); z=1.66+(.73+.16*math.sin(c))*st; x=bx+.17*(1-math.cos(c))
            if i<9 : # tuft base sits on the tea
                a=i*2.4; x=.40*math.cos(a)*P.steamw*(.55+.45*U_(i,8)); y=.36*math.sin(a); z=1.69+.10*U_(i,9)*st; r=.17+.07*U_(i,7)
            m1=max(0,min(1,P.steammode)) if P.steammode<=1 else 0
            if P.steammode==1:
                if u<.4: z=1.68+u*1.5*st; x=.13*math.sin(i*2.1); y=.13*math.cos(i*2.1); r=.23
                else:
                    a=i*2.4+t*1.4; rr=.46*math.sqrt((u-.4)/.6); x=rr*math.cos(a)*P.steamw; y=rr*.8*math.sin(a); z=1.66+(.80+.20*(1-rr/.46)+.05*math.sin(t*9+i))*st; r=.26
            if P.steammode==2:
                a=(i%6)/5*2.5-1.25; w=(i//6)/4; z=1.70+w*.62*st*math.cos(a*.75); x=a*.38+w*.38*math.sin(a); y=.05*math.sin(i); r=.155*(1-w*.72)+.02
            if P.steammode==3:
                z=1.66+.10*U_(i,2); a=i*2.4; x=.45*math.cos(a); y=.45*math.sin(a); r=.10
            if P.steammode==1: x+=.02*math.sin(t*37+i*3)
            o.location=(x+P.steamlean*(z-1.66)*.6,y,z); r*=min(1,st*1.6); o.scale=(max(r,.0001),)*3; o.rotation_euler=(ro,ro*2+t*.25,ro); o.hide_render=st<.03
def U_(i,s):
    v=math.sin(i*127.1+s*311.7)*43758.5453; return v-math.floor(v)
def fast():
    c=bpy.context.scene.cycles; c.max_bounces=4; c.diffuse_bounces=1; c.use_light_tree=False; c.denoising_quality='BALANCED'; c.denoising_prefilter='FAST'
