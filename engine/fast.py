"""The fast renderer. In the live picture every colour is already decided: people are flat paint with one soft shadow edge, the room shows
its own photographs. No light has to be followed, so a rasteriser (OpenGL, in software, on any machine) draws the same picture as Cycles
many times faster: 16 samples on every edge, 4 on every surface. The rules below are the node trees of toon.py and Stage.go_live, word for word.
R=Fast(stage,w,h); R.shot(s,photos); R.frame(s,t) -> array (h,w,3). Stage.go_live and Stage.use are not needed. R.studio(True) gives the
room back to Cycles, for more photographs."""
import os; os.environ.setdefault('LIBGL_ALWAYS_SOFTWARE','1')
import math,numpy as np,bpy,moderngl,toon
from PIL import Image
from mathutils import Matrix,Vector,Euler
from scipy.ndimage import minimum_filter
SRGB8=0x8C43
VS='''#version 330
uniform mat4 VP,M;uniform mat3 NM;in vec3 p;in vec3 n;in vec2 uv;out vec3 W,N,O;out vec2 U;
void main(){vec4 w=M*vec4(p,1);W=w.xyz;N=NM*n;O=p;U=uv;gl_Position=VP*w;}'''
LIN='vec3 lin(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(vec3(.04045),c));}\n'
FS_='''#version 330
in vec3 W,N,O;in vec2 U;out vec4 o;uniform vec3 base,shade,rimc,tint,L,cam;uniform vec2 ts;uniform float rim,neg;uniform sampler2D tex;const float FS=1.35;
'''+LIN+'''void main(){vec3 n=normalize(N);if(gl_FrontFacing==(neg>.5))n=-n;float d=dot(n,L);vec3 c=mix(shade,base,smoothstep(ts.x-ts.y,ts.x+ts.y,d));
c*=mix(.90,1.04,clamp((d+.3)/1.3,0.,1.));
#ifdef RIM
float f=1.-abs(dot(n,normalize(cam-W)));c=mix(c,rimc,smoothstep(.62,.70,f)*smoothstep(.38,.50,d)*rim);
#endif
#ifdef TEX
vec4 t;
#ifdef FACE
vec3 q=normalize(O);float k=acos(clamp(-q.y,-1.,1.))/max(sqrt(q.x*q.x+q.z*q.z),1e-5);vec2 u=q.xz*k/(2.*FS)+.5;t=(any(lessThan(u,vec2(0)))||any(greaterThan(u,vec2(1))))?vec4(0):textureGrad(tex,u,clamp(dFdx(u),-.05,.05)*.7,clamp(dFdy(u),-.05,.05)*.7);
#else
t=texture(tex,U,-.5);
#endif
if(t.a>0.)c=mix(c,lin(clamp(t.rgb/t.a,0.,1.)),t.a);
#endif
o=vec4(c*tint,1);}'''
INKF='#version 330\nin vec3 W,N,O;in vec2 U;out vec4 o;uniform vec3 base;void main(){o=vec4(base,1);}'
SHF='''#version 330
in vec3 W,N,O;in vec2 U;out vec4 o;void main(){float g=max(1.-length(O),0.);vec3 a=vec3(1),b=vec3(.52,.50,.60),c=vec3(.38,.36,.48);o=vec4(g<.55?mix(a,b,g/.55):mix(b,c,(g-.55)/.45),1);}'''
PVS='''#version 330
uniform mat4 VP,P0,P1,P2;in vec3 p;out vec3 a,b,c;void main(){vec4 w=vec4(p,1);a=(P0*w).xyz;b=(P1*w).xyz;c=(P2*w).xyz;gl_Position=VP*w;}'''
PFS='''#version 330
in vec3 a,b,c;out vec4 o;uniform sampler2D A,B,C,Da,Db,Dc;uniform vec2 w;uniform float avg;
'''+LIN+'''void main(){float ia=1./a.z,ib=1./b.z;vec2 ua=a.xy*ia,ub=b.xy*ib;float sa=ia>texture(Da,ua).r?w.x:0.,sb=ib>texture(Db,ub).r?w.y:0.,s=sa+sb;vec3 r;
if(s>1e-6){float k=sb/s;r=k<=0.?lin(texture(A,ua).rgb):k>=1.?lin(texture(B,ub).rgb):mix(lin(texture(A,ua).rgb),lin(texture(B,ub).rgb),k);}
else{float ic=1./c.z;vec2 uc=c.xy*ic;r=ic>texture(Dc,uc).r?lin(texture(C,uc).rgb):mix(lin(texture(A,ua).rgb),lin(texture(B,ub).rgb),avg);}
o=vec4(r,1);}'''
ZVS='#version 330\nuniform mat4 VP;in vec3 p;out float z;void main(){gl_Position=VP*vec4(p,1);z=gl_Position.w;}'
ZFS='#version 330\nin float z;out float o;void main(){o=z;}'
RVS='#version 330\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}'
RFS='''#version 330
uniform sampler2DMS t;uniform int K,S;out vec4 o;void main(){ivec2 q=ivec2(gl_FragCoord.xy)*K;vec3 s=vec3(0);for(int y=0;y<K;y++)for(int x=0;x<K;x++)for(int i=0;i<S;i++)s+=texelFetch(t,q+ivec2(x,y),i).rgb;
s/=float(K*K*S);o=vec4(mix(s*12.92,1.055*pow(max(s,vec3(1e-6)),vec3(1./2.4))-.055,step(vec3(.0031308),s)),1);}'''
f4=lambda M: np.array(M,'f4').T.tobytes()
class Fast:
    def __init__(R,T,w=2560,h=1440,K=2,S=4):
        R.T=T; R.w,R.h,R.K,R.S=w,h,K,S; c=R.c=moderngl.create_context(standalone=True,backend='egl'); toon.FAST[0]=True; R.pg={}; R.tx={}; R.me={}; R.wd={}
        R.col=c.texture((w*K,h*K),4,samples=S,internal_format=SRGB8); R.fb=c.framebuffer([R.col],c.depth_renderbuffer((w*K,h*K),samples=S)); R.out=c.framebuffer([c.texture((w,h),3)])
        R.rp=c.program(vertex_shader=RVS,fragment_shader=RFS); R.rp['K'],R.rp['S']=K,S; R.rv=c.vertex_array(R.rp,[(c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()),'2f','p')])
        R.pp=c.program(vertex_shader=PVS,fragment_shader=PFS); [R.pp.__setitem__(k,i) for i,k in enumerate(('A','B','C','Da','Db','Dc'))]
        R.zp=c.program(vertex_shader=ZVS,fragment_shader=ZFS); R.zf=c.framebuffer([c.texture((1920,1080),1,dtype='f4')],c.depth_renderbuffer((1920,1080))); R.ZD=1920,1080; R.heavy=None
        R.ink=c.program(vertex_shader=VS,fragment_shader=INKF); R.ink['base']=toon.INK; R.shp=c.program(vertex_shader=VS,fragment_shader=SHF)
    def prog(R,p):
        k=(p['rim']>0,p['img'] is not None,p['face'])
        if k not in R.pg: d=''.join(f'#define {n}\n' for n,on in zip(('RIM','TEX','FACE'),k) if on); R.pg[k]=R.c.program(vertex_shader=VS,fragment_shader=FS_.replace('#version 330\n','#version 330\n'+d))
        return R.pg[k]
    def pic(R,key):
        a,v=toon.RAW[key]; o=R.tx.get(key)
        if o is None or o[1]!=v:
            h,w=a.shape[:2]
            L=max(1,int(math.log2(min(w,h)))-3)
            if o is None or o[0].size!=(w,h): t=R.c.texture((w,h),4); t.build_mipmaps(0,L); t.swizzle='BGRA'; t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); o and o[0].release()
            else: t=o[0]
            t.write(a.tobytes())
            for l in range(1,L+1): h2,w2=a.shape[0]//2*2,a.shape[1]//2*2; b=a[:h2,:w2].astype('u2'); b=b[::2]+b[1::2]; a=((b[:,::2]+b[:,1::2]+2)>>2).astype('u1'); t.write(a.tobytes(),level=l)
            o=R.tx[key]=(t,v)
        return o[0]
    def mesh(R,o):
        """vertices once, pictures' coordinates split only where they differ, triangles sorted by paint"""
        m=o.data; g=R.me.get(m.name)
        if g is None:
            m.calc_loop_triangles(); nl,nt=len(m.loops),len(m.loop_triangles); lv=np.empty(nl,'i4'); m.loops.foreach_get('vertex_index',lv); tl=np.empty(nt*3,'i4'); m.loop_triangles.foreach_get('loops',tl); mi=np.empty(nt,'i4'); m.loop_triangles.foreach_get('material_index',mi)
            uv=np.zeros(nl*2,'f4'); m.uv_layers and m.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); key=np.empty(nl,'i8'); q=np.round(uv*8192).astype('i8')+40000; key=(lv.astype('i8')<<36)|(q[:,0]<<18)|q[:,1]; _,first,inv=np.unique(key,return_index=True,return_inverse=True); inv=inv.reshape(-1)
            od=np.argsort(mi,kind='stable'); tri=inv[tl].reshape(-1,3)[od]; mi=mi[od]; rg=[]
            for k in np.unique(mi): a,b=np.searchsorted(mi,[k,k+1]); rg.append((m.materials[int(k)].name,int(a)*3,int(b-a)*3))
            c=R.c; n=len(first); g=R.me[m.name]=dict(lv=lv[first],n=len(m.vertices),rg=rg,vb=c.buffer(reserve=n*24,dynamic=True),ub=c.buffer(uv[first].astype('f4').tobytes()),ib=c.buffer(tri.astype('u4').tobytes()),va={},ver=-1)
        v=toon.VER.get(m.name,0)
        if g['ver']!=v:
            co=np.empty(g['n']*3,'f4'); m.vertices.foreach_get('co',co); no=np.empty(g['n']*3,'f4'); m.vertex_normals.foreach_get('vector',no); g['vb'].write(np.concatenate([co.reshape(-1,3),no.reshape(-1,3)],1)[g['lv']].tobytes()); g['ver']=v
        return g
    def va(R,g,p):
        if id(p) not in g['va']: g['va'][id(p)]=R.c.vertex_array(p,[(g['vb'],'3f 3f','p','n'),(g['ub'],'2f','uv')],g['ib'],skip_errors=True)
        return g['va'][id(p)]
    def world(R):
        """the whole room as one list of triangles, taken once"""
        names={o.name for o in R.T.W['world_objs']}; V=[];I=[];B=[];nv=ni=0; bpy.context.view_layer.update()
        for i in bpy.context.evaluated_depsgraph_get().object_instances:
            o=i.object
            if o.type not in('MESH','CURVE') or (i.parent.original if i.is_instance and i.parent else o.original).name not in names or o.hide_render or not o.visible_camera: continue
            m=o.to_mesh(); m.calc_loop_triangles(); n=len(m.loop_triangles)
            if not n: continue
            ix=np.empty(n*3,'i4'); m.loop_triangles.foreach_get('vertices',ix); co=np.empty(len(m.vertices)*3,'f4'); m.vertices.foreach_get('co',co); M=np.array(i.matrix_world); co=(co.reshape(-1,3)@M[:3,:3].T+M[:3,3]).astype('f4'); V.append(co); I.append(ix+nv); lo,hi=co.min(0),co.max(0); B.append((*((lo+hi)/2),np.linalg.norm(hi-lo)/2,ni,n*3)); nv+=len(co); ni+=n*3
        c=R.c; vb=c.buffer(np.concatenate(V).tobytes()); ib=c.buffer(np.concatenate(I).astype('u4').tobytes()); return dict(va=c.vertex_array(R.pp,[(vb,'3f','p')],ib),vz=c.vertex_array(R.zp,[(vb,'3f','p')],ib),B=np.array(B))
    def studio(R,on):
        """Blender only has to know where the skeletons are; everything heavy is taken out of its sight while the fast renderer works"""
        sc=bpy.context.scene
        if R.heavy is None:
            R.heavy=bpy.data.collections.new('heavy'); sc.collection.children.link(R.heavy)
            for o in list(sc.collection.objects):
                if o.type in('MESH','CURVE','LIGHT'): R.heavy.objects.link(o); sc.collection.objects.unlink(o)
        bpy.context.view_layer.layer_collection.children[R.heavy.name].exclude=not on; toon.FAST[0]=not on
    def seen(R,B,VP,cam):
        pl=np.array([VP[3]+VP[0],VP[3]-VP[0],VP[3]+VP[1],VP[3]-VP[1],VP[3]+VP[2]]); pl=pl/np.linalg.norm(pl[:,:3],axis=1,keepdims=True); B=B[((B[:,:3]@pl[:,:3].T+pl[:,3])>-B[:,3:4]).all(1)]; return B[np.argsort(np.linalg.norm(B[:,:3]-cam,axis=1)-B[:,3])]
    def lens(R,C,l,w,h,n=.025,f=600.): l=l/18; return np.array([[l,0,0,0],[0,l*w/h,0,0],[0,0,-(f+n)/(f-n),-2*f*n/(f-n)],[0,0,-1,0]])@np.array(C.inverted())
    def shot(R,s,paths,OV=1.3):
        """the photographs of this shot, how far each of them saw, and from where"""
        T=R.T; c=R.c
        if not hasattr(R,'wo'): R.wo=R.world()
        R.studio(False); T.qq=T.qs(s) if len(paths)>1 else [T.qs(s)[0]]; [x.release() for v in getattr(R,'vw',[]) for x in v[1:]]; R.vw=[]; w,h=R.ZD
        for q,p in zip(T.qq,paths):
            loc,tgt,l,o=T.pcam(s,q); l/=OV; C=Matrix.Translation(loc)@((Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y')@Euler((0,0,o.get('roll',0))).to_quaternion()).to_matrix().to_4x4()
            R.zf.use(); c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND|moderngl.CULL_FACE); R.zf.clear(); VP=R.lens(C,l,w,h); R.zp['VP'].write(f4(VP))
            for x in R.seen(R.wo['B'],VP,np.array(loc)): R.wo['vz'].render(vertices=int(x[5]),first=int(x[4]))
            d=np.frombuffer(R.zf.read(components=1,dtype='f4'),'f4').reshape(h,w); d=np.where(d<.02,1e4,d); m=minimum_filter(d,9); d=np.where(d-m>.05*d+.12,m,d); v=np.where(d>9e3,1e-7,1/(d*1.015+.10)).astype('f4'); v[:4]=v[-4:]=1e6; v[:,:4]=v[:,-4:]=1e6   # as in ep.grow
            t2=c.texture((w,h),1,v.tobytes(),dtype='f4'); t2.filter=(moderngl.NEAREST,)*2; a=np.asarray(Image.open(p).convert('RGB'))[::-1]; t=c.texture((a.shape[1],a.shape[0]),3,a.tobytes(),alignment=1); t.repeat_x=t.repeat_y=t2.repeat_x=t2.repeat_y=False
            R.vw.append((np.array(Matrix(((l/36,0,-.5,0),(0,l/36*16/9,-.5,0),(0,0,-1,0),(0,0,0,1)))@C.inverted()),t,t2))
        bg=bpy.context.scene.world.node_tree.nodes['Background']; R.bg=tuple(x*bg.inputs[1].default_value for x in bg.inputs[0].default_value[:3])
    def weigh(R,q):
        Q=R.T.qq; n=len(Q); k=0 if n<3 or q<Q[1] else 1; ro=(k,k+1,2 if k==0 else 0) if n==3 else (0,0,0)
        return ro,([.02+max(0.,1-abs(q-Q[j])/(Q[1]-Q[0]))**1.5 if Q[0]<=q<=Q[-1] else .02+(1. if (j==0 and q<Q[0]) or (j==n-1 and q>Q[-1]) else 0) for j in ro[:2]] if n==3 else [1.,0.])
    def frame(R,s,t):
        T=R.T; c=R.c; T.apply(s,t); ro,wt=R.weigh((t-s['t0'])/(s['t1']-s['t0'])); bpy.context.view_layer.update(); co=T.W['cam']; cam=np.array(co.matrix_world.translation,'f4')
        VP=R.lens(co.matrix_world.normalized(),co.data.lens,R.w,R.h); vp=f4(VP)
        R.fb.use(); c.enable_direct(0x8DB9); c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND|moderngl.CULL_FACE); R.fb.clear(*R.bg,1.); 
        # people and things first: what they hide of the room is then never painted
        D=[]; Sh=[]
        for o in [x for k in T.C.values() for x in k.objs()]+T.P.all():
            if o.hide_render: continue
            (Sh if o.name.startswith('bs') and o.data.materials[0].name=='shadowm' else D).append(o)
        for p in (*R.pg.values(),R.ink,R.shp): R.view(p,vp,cam)
        for ip in(0,1):
            for o in D:
                g=R.mesh(o); Mw=R.where(o); M=np.array(Mw); neg=Mw.determinant()<0; m=f4(M); nm=np.array(Mw.to_3x3().inverted_safe(),'f4').tobytes()
                for name,a,k in g['rg']:
                    if (name=='ink')!=(ip==1): continue
                    if ip: p=R.ink; c.enable(moderngl.CULL_FACE); c.front_face='cw' if neg else 'ccw'
                    else:
                        q=toon.PAR[name]; p=R.prog(q)
                        if 'VPset' not in p.extra if p.extra else True: R.view(p,vp,cam); p.extra={'VPset':1}
                        p['base'],p['shade'],p['tint'],p['L'],p['ts']=q['base'],q['shade'],toon.NOWL[1],toon.NOWL[0],(q['thr'],q['soft']); p['neg']=float(neg)
                        if q['rim']>0: p['rim'],p['rimc']=q['rim'],q['rimc']
                        if q['img']: R.pic(q['img']).use(0); p['tex']=0
                        p['NM'].write(nm)
                    p['M'].write(m); R.va(g,p).render(vertices=k,first=a)
            c.disable(moderngl.CULL_FACE); c.front_face='ccw'
        # the room
        p=R.pp; p['VP'].write(vp)
        for j in range(3): Q,a,b=R.vw[ro[j]]; p['P%d'%j].write(f4(Q)); a.use(j); b.use(3+j)
        p['w']=tuple(wt); p['avg']=wt[1]/sum(wt)
        for x in R.seen(R.wo['B'],VP,cam): R.wo['va'].render(vertices=int(x[5]),first=int(x[4]))
        if Sh:      # soft contact shadows darken what is under them
            c.enable(moderngl.BLEND); c.blend_func=(moderngl.ZERO,moderngl.SRC_COLOR); R.fb.depth_mask=False
            for o in Sh: g=R.mesh(o); R.shp['M'].write(f4(R.where(o))); [R.va(g,R.shp).render(vertices=k,first=a) for _,a,k in g['rg']]
            R.fb.depth_mask=True; c.disable(moderngl.BLEND)
        c.disable_direct(0x8DB9); c.disable(moderngl.DEPTH_TEST); R.out.use(); R.col.use(0); R.rp['t']=0; R.rv.render(moderngl.TRIANGLES,vertices=3); return np.frombuffer(R.out.read(components=3,alignment=1),'u1').reshape(R.h,R.w,3)[::-1]
    def where(R,o): return (o.parent.matrix_world if o.parent else Matrix())@o.matrix_parent_inverse@o.matrix_basis
    def view(R,p,vp,cam):
        p['VP'].write(vp)
        if 'cam' in p: p['cam'].write(cam.tobytes())
