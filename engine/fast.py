"""The fast renderer. In the live picture every colour is already decided: people are flat paint with one soft shadow edge, the room shows
its own photographs. No light has to be followed, so a rasteriser (OpenGL, in software, on any machine) draws the same picture as Cycles
many times faster: 16 samples on every edge, 4 on every surface. The rules below are the node trees of toon.py and Stage.go_live, word for word.
R=Fast(stage,w,h); R.shot(s,photos); R.frame(s,t) -> array (h,w,3). Stage.go_live and Stage.use are not needed. R.studio(True) gives the
room back to Cycles, for more photographs."""
import os; os.environ.setdefault('LIBGL_ALWAYS_SOFTWARE','1')
import math,numpy as np,bpy,moderngl,toon
from PIL import Image
from mathutils import Matrix,Vector,Euler
from scipy.ndimage import minimum_filter,gaussian_filter
SRGB8=0x8C43
VS='''#version 330
uniform mat4 VP,M;uniform mat3 NM;in vec3 p;in vec3 n;in vec2 uv;out vec3 W,N,O,B;out vec2 U;
void main(){vec4 w=M*vec4(p,1);W=w.xyz;N=NM*n;O=p;U=uv;B=n;gl_Position=VP*w;}'''
LIN='vec3 lin(vec3 c){return mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(vec3(.04045),c));}\n'
SUNF='''uniform sampler2D SW,SP;uniform mat4 LW,LP;uniform float sun;
float pcf(sampler2D m,vec3 q,float r,float b){if(any(lessThan(q.xy,vec2(.002)))||any(greaterThan(q.xy,vec2(.998)))||q.z>.999)return 1.;float s=0.;vec2 px=r/vec2(textureSize(m,0));
for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++)s+=step(q.z-b,texture(m,q.xy+vec2(i,j)*px*.5).r);return s/25.;}
float soft(sampler2D m,vec3 q,float b){if(any(lessThan(q.xy,vec2(.01)))||any(greaterThan(q.xy,vec2(.99)))||q.z>.999)return 1.;float s=0.;vec2 px=9./vec2(textureSize(m,0));
for(int i=0;i<32;i++){float a=float(i)*2.39996,r=sqrt((float(i)+.5)/32.);s+=step(q.z-b,texture(m,q.xy+vec2(cos(a),sin(a))*r*px).r);}return s/32.;}
vec3 inl(mat4 L,vec3 w){vec4 q=L*vec4(w,1);return q.xyz*.5+.5;}
'''
FS_='''#version 330
in vec3 W,N,O,B;in vec2 U;out vec4 o;uniform vec3 base,shade,hi,tint,L,cam;uniform sampler2D mt;uniform vec4 mp;uniform vec3 mq;uniform vec2 ts;uniform float streak,skin,neg,clean;uniform sampler2D tex;uniform vec3 sunv;const float FS=1.35;
'''+LIN+SUNF+'''uniform vec3 dim;
#ifdef MAP
vec4 tile(vec3 b){b=abs(b);b=pow(b/max(max(b.x,b.y),b.z),vec3(8));b/=b.x+b.y+b.z;vec3 P=O*mp.x;vec2 a=P.yz,c=P.xz,d=P.xy;if(mq.z>.5){a=a.yx;c=c.yx;d=d.yx;}
return texture(mt,a)*b.x+texture(mt,c+.37)*b.y+texture(mt,d+.71)*b.z;}
#endif
void main(){vec3 n=normalize(N);if(gl_FrontFacing==(neg>.5))n=-n;vec3 v=normalize(cam-W);
#ifdef MAP
vec4 mm=tile(normalize(B));vec3 n0=n;
if(clean<.5){vec3 px=dFdx(W),py=dFdy(W),r1=cross(py,n),r2=cross(n,px);float h=mm.a*mp.y,det=dot(px,r1);vec3 g=sign(det)*(dFdx(h)*r1+dFdy(h)*r2);n=normalize(abs(det)*n-clamp(g,-abs(det)*.9,abs(det)*.9));}
float cu=length(fwidth(n0))/max(length(fwidth(W)),1e-5);
#endif
// the light people are drawn with: from the side of the lamp, but always a little from the camera, so that every face is bright and the shadow is a clean crescent
vec3 sd=L-v*dot(L,v);sd=normalize(sd+v*1e-3);vec3 K=normalize(v*.80+sd*.62);float d=dot(n,K),aa=max(fwidth(d)*1.2,.006);
vec3 c;

#ifdef MAP
vec3 bm=base*2.*pow(mm.rgb,vec3(1.35))*1.27;      // half grey leaves the colour as it is
if(clean>.5)c=bm;
else{float q=smoothstep(-.10,.80,d);float up=n.z*.5+.5;c=bm*mix(vec3(.40,.38,.50),vec3(1.06,1.04,1.0),q);c*=mix(vec3(.84,.80,.82),vec3(1.06,1.07,1.10),up);
c*=mix(.70,1.04,smoothstep(.10,.60,mm.a));                                                   // dirt in the hollows
float ed=smoothstep(2.2,9.,cu)*mq.y*smoothstep(.25,.75,mm.a+.15);c=mix(c,min(c*1.45+.05,vec3(1)),ed*.75*q);      // worn, lit edges
vec3 H=normalize(K+v);float e=mix(10.,140.,mp.z);float sp=pow(max(dot(n,H),0.),e)*mp.w*(.35+.65*smoothstep(.3,.7,mm.a));c+=sp*mix(vec3(1),base*1.6,step(.75,mp.w)*.5);
float fr=pow(1.-max(dot(n,v),0.),4.);c+=fr*mp.w*.22*mix(vec3(.55,.50,.46),vec3(.75,.86,1.),up);}
#else
if(clean>.5)c=base;      // the pure colour of the cloth, the skin, the fur: no shadow, no band of light
else if(skin>.5){float ws=max(aa,ts.y-.05),m0=ts.y>.3?.40:.10;c=mix(shade,base,smoothstep(m0-ws,m0+ws*(ts.y>.3?.95:1.15),d));      // a hand from close: soft, as if painted
c=mix(c,c*vec3(.93,.80,.95),smoothstep(.15,-.95,dot(n,normalize(sd+vec3(0,0,.6))))*.55*step(.10,d));}
else{float q=smoothstep(.30-aa-ts.y*.25,.30+aa+ts.y*.25,d);c=mix(shade,base,q);c*=mix(.86,1.05,smoothstep(-.2,1.,d));
#ifdef RIM
vec3 S=normalize(v*.86+sd*.50);float b=dot(n,S);float w=smoothstep(.945-aa,.945+aa,b);c=mix(c,hi,w*streak*q);
#endif
}
#endif
#ifdef TEX
vec4 t;
#ifdef FACE
vec3 q3=normalize(O);float k=acos(clamp(-q3.y,-1.,1.))/max(sqrt(q3.x*q3.x+q3.z*q3.z),1e-5);vec2 u=q3.xz*k/(2.*FS)+.5;t=(any(lessThan(u,vec2(0)))||any(greaterThan(u,vec2(1))))?vec4(0):textureGrad(tex,u,clamp(dFdx(u),-.05,.05)*.7,clamp(dFdy(u),-.05,.05)*.7);
#else
t=texture(tex,U,-.25);
#endif
if(t.a>0.)c=mix(c,lin(clamp(t.rgb/t.a,0.,1.)),t.a);
#endif
if(sun>0.&&clean<.5){float a=pcf(SW,inl(LW,W),2.2,.0035),b=mix(1.,soft(SP,inl(LP,W+n*.16),.010),smoothstep(.02,.40,-dot(n,sunv)));b=mix(1.,b,skin>.5?.0:.42);c*=mix(dim,vec3(1),min(a,.35+.65*b));}
vec3 tt=skin>.5?mix(tint,vec3(1),.55):tint;if(clean>.5)tt=mix(tt,vec3(max(max(tt.r,tt.g),tt.b)),.25)*1.02+vec3(.10)*(1.-min(1.,max(max(tt.r,tt.g),tt.b)));o=vec4(c*tt,1);}'''      # the living shine a little in every light
IVS='''#version 330
uniform mat4 VP,M;uniform mat3 NM;uniform float thin;in vec3 p;in vec3 n;in vec2 uv;out vec3 W,N,O;out vec2 U;
void main(){vec4 w=M*vec4(p+n*thin,1);W=w.xyz;N=NM*n;O=p;U=uv;gl_Position=VP*w;}'''
SVS='#version 330\nuniform mat4 VP,M;in vec3 p;void main(){gl_Position=VP*M*vec4(p,1);}'
SFS='#version 330\nvoid main(){}'
DVS='#version 330\nuniform mat4 VP,M;in vec3 p;out float z;void main(){gl_Position=VP*M*vec4(p,1);z=gl_Position.w;}'
BFS='''#version 330
uniform sampler2D t,d;uniform float zf,K,mx,dead;uniform vec2 px;out vec4 o;float coc(float z){float c=(z-zf)/max(z,.05);return clamp(abs(c)-(c<0.?.38:dead),0.,1.)*K*(c<0.?.55:1.);}
void main(){vec2 u=gl_FragCoord.xy*px;float z=texture(d,u).r;z=z<.02?900.:z;float c=min(coc(z),mx);vec3 s=texture(t,u).rgb;float w=1.;
for(int i=1;i<=40;i++){float a=float(i)*2.39996,r=sqrt(float(i)/40.)*mx;vec2 q=u+vec2(cos(a),sin(a))*r*px;float zs=texture(d,q).r;zs=zs<.02?900.:zs;float cs=min(coc(zs),mx);float need=zs<z-.4?cs:min(cs,c);float k=smoothstep(r-1.,r+1.,need);vec3 v=texture(t,q).rgb;s+=v*v*k;w+=k;}
vec3 c0=texture(t,u).rgb;s=s-c0+c0*c0;o=vec4(sqrt(s/w),1);}'''
INKF='#version 330\nin vec3 W,N,O;in vec2 U;out vec4 o;uniform vec3 base;void main(){o=vec4(base,1);}'
SHF='''#version 330
in vec3 W,N,O;in vec2 U;out vec4 o;void main(){float g=max(1.-length(O),0.);vec3 a=vec3(1),b=vec3(.52,.50,.60),c=vec3(.38,.36,.48);o=vec4(g<.55?mix(a,b,g/.55):mix(b,c,(g-.55)/.45),1);}'''
PVS='''#version 330
uniform mat4 VP,P0,P1,P2;in vec3 p;out vec3 a,b,c,G;void main(){G=p;vec4 w=vec4(p,1);a=(P0*w).xyz;b=(P1*w).xyz;c=(P2*w).xyz;gl_Position=VP*w;}'''
PFS='''#version 330
in vec3 a,b,c,G;out vec4 o;uniform sampler2D A,B,C,Da,Db,Dc;uniform vec2 w;uniform float avg;uniform vec3 amb,sd;
'''+LIN+SUNF+'''void main(){float ia=1./a.z,ib=1./b.z;vec2 ua=a.xy*ia,ub=b.xy*ib;float sa=ia>texture(Da,ua).r?w.x:0.,sb=ib>texture(Db,ub).r?w.y:0.,s=sa+sb;vec3 r;
if(s>1e-6){float k=sb/s;r=k<=0.?lin(texture(A,ua).rgb):k>=1.?lin(texture(B,ub).rgb):mix(lin(texture(A,ua).rgb),lin(texture(B,ub).rgb),k);}
else{float ic=1./c.z;vec2 uc=c.xy*ic;r=ic>texture(Dc,uc).r?lin(texture(C,uc).rgb):mix(lin(texture(A,ua).rgb),lin(texture(B,ub).rgb),avg);}
if(sun>0.){vec3 q=inl(LP,G);float k=1.-pcf(SP,q,2.6,.0012);if(k>.004){vec3 n=normalize(cross(dFdx(G),dFdy(G)));float f=smoothstep(.04,.16,abs(dot(n,sd)));k*=f*pcf(SW,inl(LW,G),2.2,.0022);r*=mix(vec3(1),amb,k);}}
o=vec4(r,1);}'''
ZVS='#version 330\nuniform mat4 VP;in vec3 p;out float z;void main(){gl_Position=VP*vec4(p,1);z=gl_Position.w;}'
ZFS='#version 330\nin float z;out float o;void main(){o=z;}'
RVS='#version 330\nin vec2 p;void main(){gl_Position=vec4(p,0,1);}'
RFS='''#version 330
uniform sampler2DMS t;uniform int K,S;out vec4 o;void main(){ivec2 q=ivec2(gl_FragCoord.xy)*K;vec3 s=vec3(0);for(int y=0;y<K;y++)for(int x=0;x<K;x++)for(int i=0;i<S;i++)s+=texelFetch(t,q+ivec2(x,y),i).rgb;
s/=float(K*K*S);o=vec4(mix(s*12.92,1.055*pow(max(s,vec3(1e-6)),vec3(1./2.4))-.055,step(vec3(.0031308),s)),1);}'''
f4=lambda M: np.array(M,'f4').T.tobytes()
airy_=lambda o:'light_' if o.data.name.startswith('anwisp') else o.data.name.rstrip('0123456789')      # 'light_': bands of light (speedkit.streak): no line, no shadow
import re
LIVE=re.compile(r'^(peng|pflap|pblink|plook|tig|kitten|cat\d|pup\d|parrot|gull|dogw|cow|bird|momhand|pilothand|finger|fish|moth|chum|whale|drg_|fsh|bhat)'); DEAD=('wisp','tape','skid','scarf','belt')
def alive_(o):
    """people and animals: clean paint, no shadow on them (owner, 2026-12-29). Things keep their shadows"""
    n=o.parent.name if o.parent else ''
    if n.startswith('th_'): return bool(LIVE.match(n[3:]))
    if n.startswith('an_'): return not n[3:].startswith(DEAD)
    return bool(n)
class Fast:
    def __init__(R,T,w=2560,h=1440,K=2,S=4):
        R.T=T; R.w,R.h,R.K,R.S=w,h,K,S; c=R.c=moderngl.create_context(standalone=True,backend='egl'); toon.FAST[0]=True; R.pg={}; R.tx={}; R.me={}; R.wd={}
        R.col=c.texture((w*K,h*K),4,samples=S,internal_format=SRGB8); R.fb=c.framebuffer([R.col],c.depth_renderbuffer((w*K,h*K),samples=S)); R.out=c.framebuffer([c.texture((w,h),3)])
        R.rp=c.program(vertex_shader=RVS,fragment_shader=RFS); R.rp['K'],R.rp['S']=K,S; R.rv=c.vertex_array(R.rp,[(c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()),'2f','p')])
        R.pp=c.program(vertex_shader=PVS,fragment_shader=PFS); [R.pp.__setitem__(k,i) for i,k in enumerate(('A','B','C','Da','Db','Dc'))]
        R.zp=c.program(vertex_shader=ZVS,fragment_shader=ZFS); L_=__import__('lines'); R.wz=c.program(vertex_shader=L_.WVS,fragment_shader=L_.WFS); R.zf=c.framebuffer([c.texture((1920,1080),1,dtype='f4')],c.depth_renderbuffer((1920,1080))); R.ZD=1920,1080; R.heavy=None
        R.ink=c.program(vertex_shader=IVS,fragment_shader=INKF); R.ink['base']=toon.INK; R.ink['thin']=0.; R.sp=c.program(vertex_shader=SVS,fragment_shader=SFS); R.dp=c.program(vertex_shader=DVS,fragment_shader=ZFS); R.bp=c.program(vertex_shader=RVS,fragment_shader=BFS); R.bv=c.vertex_array(R.bp,[(c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()),'2f','p')]); mk=lambda n:(lambda t:(t,c.framebuffer([],t)))(c.depth_texture((n,n))); R.sw,R.swf=mk(3072); R.ps,R.psf=mk(2048); R.sun=0.; [setattr(x,'compare_func','') or setattr(x,'repeat_x',False) or setattr(x,'repeat_y',False) for x in(R.sw,R.ps)]; R.dt=c.texture((w,h),1,dtype='f4'); R.dt.repeat_x=R.dt.repeat_y=False; R.df=c.framebuffer([R.dt],c.depth_renderbuffer((w,h))); R.bt=c.framebuffer([c.texture((w,h),3)]); R.shp=c.program(vertex_shader=VS,fragment_shader=SHF)
    AIRY={'wisp','drop_','ring_','mote_','leafl','tear','spark','smoke','splash','foam','fog','flame','snow','quilt','flake_'}
    def pieces(R,VO,vp,cam,VP,dof=False,sea=None,t=0.):
        """the ink: see lines.py"""
        import lines; c=R.c
        if not hasattr(R,'gb'):
            W2,H2=R.w*2,R.h*2; R.gt=c.texture((W2,H2),4,dtype='f4'); R.gt.filter=(moderngl.NEAREST,)*2; R.gb=c.framebuffer([R.gt],c.depth_renderbuffer((W2,H2))); R.gp=c.program(vertex_shader=lines.GVS,fragment_shader=lines.GFS); R.ep=c.program(vertex_shader=RVS,fragment_shader=lines.EDGE); tri=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()); R.ev=c.vertex_array(R.ep,[(tri,'2f','p')])
            R.et=c.texture((W2,H2),1); R.ef=c.framebuffer([R.et]); R.it=c.texture((R.w,R.h),1,alignment=1); R.it.filter=(moderngl.NEAREST,)*2; R.ip=c.program(vertex_shader=RVS,fragment_shader='#version 330\nuniform sampler2D t;uniform vec3 ink;out vec4 o;void main(){float a=texelFetch(t,ivec2(gl_FragCoord.xy),0).r;if(a<=0.)discard;o=vec4(ink,a);}'); R.iv=c.vertex_array(R.ip,[(tri,'2f','p')]); R.sh2=c.program(vertex_shader=RVS,fragment_shader=lines.SHADE); R.sv2=c.vertex_array(R.sh2,[(tri,'2f','p')]); R.nr=c.program(vertex_shader=RVS,fragment_shader=lines.NEAR); R.nv=c.vertex_array(R.nr,[(tri,'2f','p')])
        R.gb.use(); c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND|moderngl.CULL_FACE); R.gb.clear(); g_=R.gp; g_['VP'].write(vp); who={}; R.wz['VP'].write(vp)
        for o in VO:
            nm=o.name; pre,_,rest=nm.partition('_'); kind={'head':1,'hair':1,'pony':1,'glass':9,'shades':9,'phones':1,'neckphones':2,'torso':2,'arms':3,'legs':4,'hand0':5,'hand1':6,'shoe0':7,'shoe1':7}.get(pre) if o.parent and not o.parent.name.startswith('th_') else None; key=rest.split('.')[0] if kind else nm; i=who.setdefault(key,len(who)+1); g=R.mesh(o); Mw=R.where(o)
            if id(g_) not in g['va']: pid=g.get('pid') if 'pid' in g else toon.PIDS.get(o.data.name); pid=np.ones(g['n'],'f4') if pid is None else pid; g['pb']=c.buffer(pid[g['lv']].astype('f4').tobytes()); g['va'][id(g_)]=c.vertex_array(g_,[(g['vb'],'3f 3f','p','n'),(g['pb'],'1f','g')],g['ib'],skip_errors=True)
            g_['M'].write(f4(np.array(Mw))); g_['NM'].write(np.array(Mw.to_3x3().inverted_safe(),'f4').tobytes()); g_['id']=i*4096.+(kind or (10 if alive_(o) else 8))*256.+(100. if pre in('hair','pony') else 0.)
            for name,a,k in g['rg']:
                if name!='ink': g['va'][id(g_)].render(vertices=k,first=a)
        for x in R.seen(R.wo['B'],VP,cam): R.wo['vg'].render(vertices=int(x[5]),first=int(x[4]))      # the room hides people, but gets no line itself
        if sea: R.fx.water(sea,vp,cam,t,'line')      # no line round legs that stand under water
        R.who=who
        c.disable(moderngl.DEPTH_TEST); R.ef.use(); R.gt.use(0); e=R.ep; e['t']=0; e['fp']=R.T.W['cam'].data.lens/36*R.w*2; e['H']=R.h*2.; 
        if 'wide' in e: e['wide']=0.
        R.ev.render(moderngl.TRIANGLES,vertices=3); E=np.frombuffer(R.ef.read(components=1,alignment=1),'u1').reshape(R.h*2,R.w*2); A=lines.ink(E,R.h); R.it.write(A.tobytes())
        Cw=np.array(R.T.W['cam'].matrix_world.to_3x3()); l_=np.array(toon.NOWL[0]); d2=np.array([l_@Cw[:,0],max(.55,l_@Cw[:,1])]); d2/=np.linalg.norm(d2)
        if not getattr(R,'close',False): R.out.use(); R.gt.use(0); p=R.sh2; p['t'],p['fp'],p['dir']=0,R.T.W['cam'].data.lens/36*R.w*2,tuple(d2); c.enable(moderngl.BLEND); c.blend_func=(moderngl.ZERO,moderngl.SRC_COLOR); R.sv2.render(moderngl.TRIANGLES,vertices=3); c.disable(moderngl.BLEND)
        if dof: R.df.use(); R.gt.use(0); R.it.use(1); p=R.nr; p['t'],p['a'],p['r']=0,1,lines.WIDE*R.h*1.3; R.nv.render(moderngl.TRIANGLES,vertices=3)
        ik=np.array(toon.INK[:3]); R.out.use(); R.it.use(0); R.ip['t']=0; R.ip['ink']=tuple(np.where(ik<=.0031308,ik*12.92,1.055*np.maximum(ik,1e-6)**(1/2.4)-.055)); c.enable(moderngl.BLEND); c.blend_func=(moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA); R.iv.render(moderngl.TRIANGLES,vertices=3); c.disable(moderngl.BLEND)
    def prog(R,p):
        k=(p['rim']>0,p['img'] is not None,p['face'],p.get('map') is not None)
        if k not in R.pg: d=''.join(f'#define {n}\n' for n,on in zip(('RIM','TEX','FACE','MAP'),k) if on); R.pg[k]=R.c.program(vertex_shader=VS,fragment_shader=FS_.replace('#version 330\n','#version 330\n'+d))
        return R.pg[k]
    def pic(R,key):
        a,v=toon.RAW[key]; o=R.tx.get(key)
        if o is None or o[1]!=v:
            h,w=a.shape[:2]
            L=max(1,int(math.log2(min(w,h)))-3)
            if o is None or o[0].size!=(w,h): t=R.c.texture((w,h),4); t.build_mipmaps(0,L); t.swizzle='BGRA'; t.filter=(moderngl.LINEAR_MIPMAP_LINEAR,moderngl.LINEAR); t.anisotropy=8.; o and o[0].release()
            else: t=o[0]
            t.write(a.tobytes())
            for l in range(1,L+1): h2,w2=a.shape[0]//2*2,a.shape[1]//2*2; b=a[:h2,:w2].astype('u2'); b=b[::2]+b[1::2]; a=((b[:,::2]+b[:,1::2]+2)>>2).astype('u1'); t.write(a.tobytes(),level=l)
            o=R.tx[key]=(t,v)
        return o[0]
    def tile(R,k):
        """a material (tiles.py) as a texture that repeats"""
        if ('tile',k) not in R.tx:
            import tiles; key='tile_'+k; toon.RAW[key]=(tiles.get(k),1); t=R.pic(key); t.repeat_x=t.repeat_y=True; R.tx[('tile',k)]=t
        return R.tx[('tile',k)]
    def mesh(R,o):
        """vertices once, pictures' coordinates split only where they differ, triangles sorted by paint"""
        m=o.data; g=R.me.get(m.name)
        if m.name in toon.GRD and m.name.rstrip('0123456789') not in R.AIRY: return R.fine(m,g)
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
    def fine(R,m,g):
        """people and things: drawn from their own grids, twice as fine and smooth (toon.finer); no corners in a round sleeve, no steps in the line"""
        v=toon.VER.get(m.name,0)
        if g is not None and g['ver']==v: return g
        W=[]; L=toon.GRD[m.name]
        for G,mi,uv,sg,ol in L:
            li=getattr(G,'nrm',None); G=toon.finer(np.asarray(G)); N=toon.normals(G,sg); N=N if li is None else li(G,N); W.append(np.concatenate([np.concatenate([G,G[:,:1]],1),np.concatenate([N,N[:,:1]],1)],2).reshape(-1,6))
        W=np.concatenate(W).astype('f4')
        if g is None:
            U=[];I=[];P=[];K=[]; off=0
            for k,(G,mi,uv,sg,ol) in enumerate(L):
                n,q=G.shape[:2]; a=2*n-1 if n>=5 else n; b=2*q if q>=8 else q; uv=np.zeros((n,q,2)) if uv is None else np.asarray(uv,float); e=uv[:,:1].copy(); d=uv[:,-1:,0]-e[...,0]; e[...,0]+=np.where(abs(d)>.5,np.sign(d),0); uv=np.concatenate([uv,e],1)
                if b>q: x=np.empty((n,b+1,2)); x[:,::2]=uv; x[:,1::2]=(uv[:,1:]+uv[:,:-1])/2; uv=x
                if a>n: x=np.empty((a,b+1,2)); x[::2]=uv; x[1::2]=(uv[1:]+uv[:-1])/2; uv=x
                i,j=np.meshgrid(np.arange(a-1),np.arange(b),indexing='ij'); A=i*(b+1)+j+off; B=A+b+1; t=np.stack([A,B,B+1,A,B+1,A+1],-1).reshape(-1,3); t=t[:,::-1] if sg<0 else t
                U.append(uv.reshape(-1,2)); I.append(t); K+=[mi]*len(t); P.append(np.full(a*(b+1),min(255,(toon.NUMS.get(m.name) or range(1,999))[k]),'f4')); off+=a*(b+1)
            K=np.array(K); od=np.argsort(K,kind='stable'); T=np.concatenate(I)[od]; K=K[od]; rg=[]
            for k in np.unique(K): a,b=np.searchsorted(K,[k,k+1]); rg.append((m.materials[int(k)].name,int(a)*3,int(b-a)*3))
            c=R.c; g=R.me[m.name]=dict(lv=np.arange(off),n=off,pid=np.concatenate(P),rg=rg,vb=c.buffer(reserve=off*24,dynamic=True),ub=c.buffer(np.concatenate(U).astype('f4').tobytes()),ib=c.buffer(T.astype('u4').tobytes()),va={},ver=-1)
        g['vb'].write(W.tobytes()); g['ver']=v; return g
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
            ix=np.empty(n*3,'i4'); m.loop_triangles.foreach_get('vertices',ix); co=np.empty(len(m.vertices)*3,'f4'); m.vertices.foreach_get('co',co); M=np.array(i.matrix_world); co=(co.reshape(-1,3)@M[:3,:3].T+M[:3,3]).astype('f4'); V.append(co); I.append(ix+nv); lo,hi=co.min(0),co.max(0); B.append((*((lo+hi)/2),np.linalg.norm(hi-lo)/2,ni,n*3,float(o.original.visible_shadow and 'sky' not in o.name.lower() and o.original.name[:2] not in('gl','bg','sg')))); nv+=len(co); ni+=n*3
        c=R.c; vb=c.buffer(np.concatenate(V).tobytes()); ib=c.buffer(np.concatenate(I).astype('u4').tobytes()); return dict(va=c.vertex_array(R.pp,[(vb,'3f','p')],ib),vz=c.vertex_array(R.zp,[(vb,'3f','p')],ib),vs=c.vertex_array(R.sp,[(vb,'3f','p')],ib),vd=c.vertex_array(R.dp,[(vb,'3f','p')],ib),vg=c.vertex_array(R.wz,[(vb,'3f','p')],ib),B=np.array(B))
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
    def lens(R,C,l,w,h,n=.025,f=1200.): l=l/18; return np.array([[l,0,0,0],[0,l*w/h,0,0],[0,0,-(f+n)/(f-n),-2*f*n/(f-n)],[0,0,-1,0]])@np.array(C.inverted())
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
        R.sunlight(s)
        bg=bpy.context.scene.world.node_tree.nodes['Background']; R.bg=tuple(x*bg.inputs[1].default_value for x in bg.inputs[0].default_value[:3])
    def ortho(R,c,r,D=170.):
        """the sun looks at a circle of the world"""
        z=-np.array(R.sd); z/=np.linalg.norm(z); x=np.cross([0,0,1.],z); x/=np.linalg.norm(x); y=np.cross(z,x); c=np.asarray(c,float); A=np.eye(4); A[0,:3],A[1,:3],A[2,:3]=x/r,y/r,-z/D; A[:3,3]=-(A[:3,:3]@c); return A
    def sunlight(R,s):
        """what the sun reaches in this room: once for the shot"""
        T=R.T; c=R.c; L=[o for k,o in T.W.items() if hasattr(o,'type') and o.type=='LIGHT' and o.data.type=='SUN' and o.data.energy>.4]; R.sun=0.
        if not L or s.get('nosun'): return
        o=max(L,key=lambda o:o.data.energy); R.sd=tuple((o.matrix_world.to_3x3()@Vector((0,0,-1))).normalized()); k=o.data.energy; m=s.get('mood','day'); R.sun=1.; night='night' in m or 'dark' in m or 'moon' in o.name
        R.amb=s.get('amb',(.40,.44,.62) if night else (.43,.40,.55) if T.set in getattr(__import__('ep'),'OUTDOOR',()) else (.55,.47,.50)); R.dim=s.get('dim',((.74,.73,.87) if T.set in getattr(__import__('ep'),'OUTDOOR',()) else (.88,.86,.93)) if not night else (.80,.82,.95)); R.fc=np.array(T.pcam(s,.5)[1],float); loc=np.array(T.pcam(s,.5)[0],float); d=R.fc-loc; R.fc=loc+d*min(1.,45/np.linalg.norm(d)); R.lw=R.ortho(R.fc,s.get('sunr',52.)); R.swf.use(); c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND|moderngl.CULL_FACE); R.swf.clear(depth=1.); R.sp['VP'].write(f4(R.lw)); R.sp['M'].write(f4(np.eye(4)))
        for x in R.wo['B']:
            if x[6]: R.wo['vs'].render(vertices=int(x[5]),first=int(x[4]))
    def cast(R,D):
        """the shadows of people and things: every frame"""
        c=R.c; P=[]
        for o in D: M=R.where(o); P+=[M@Vector(v) for v in (o.bound_box[0],o.bound_box[6])]
        P=np.array(P) if P else np.zeros((1,3)); P=P[np.linalg.norm(P-R.fc,axis=1)<48]
        if not len(P): P=R.fc[None]
        lo,hi=P.min(0),P.max(0); mid=(lo+hi)/2; r=min(46.,np.linalg.norm(hi-lo)/2+1.5); R.lp=R.ortho(mid,r); R.psf.use(); c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND|moderngl.CULL_FACE); R.psf.clear(depth=1.); R.sp['VP'].write(f4(R.lp))
        for o in D:
            g=R.mesh(o); R.sp['M'].write(f4(R.where(o)))
            for name,a,k in g['rg']:
                if name!='ink': R.va(g,R.sp).render(vertices=k,first=a)
    def lit(R,p):
        if 'sun' not in p: return
        p['sun']=R.sun if 'LP' in p else 0.
        if not R.sun: return
        R.sw.use(8); R.ps.use(9)
        for k,v in(('SW',8),('SP',9)):
            if k in p: p[k]=v
        for k,v in(('LW',R.lw),('LP',R.lp)):
            if k in p: p[k].write(f4(v))
        for k,v in(('amb',R.amb),('dim',R.dim),('sd',R.sd),('sunv',R.sd)):
            if k in p: p[k]=tuple(v)
    def weigh(R,q):
        Q=R.T.qq; n=len(Q); k=0 if n<3 or q<Q[1] else 1; ro=(k,k+1,2 if k==0 else 0) if n==3 else (0,0,0)
        return ro,([.02+max(0.,1-abs(q-Q[j])/(Q[1]-Q[0]))**1.5 if Q[0]<=q<=Q[-1] else .02+(1. if (j==0 and q<Q[0]) or (j==n-1 and q>Q[-1]) else 0) for j in ro[:2]] if n==3 else [1.,0.])
    skip=()
    def frame(R,s,t):
        """lid=(a,b): eyelids that open for a seconds and close for b seconds (whoever teleports blinks, and we blink with him)"""
        A=R.frame0(s,t); L=s.get('lid')
        if not L: return A
        a,b=L; k=1.
        if a and t-s['t0']<a: k=min(k,((t-s['t0'])/a)**1.4)
        if b and s['t1']-t<b+.045: k=min(k,max(0.,(s['t1']-t-.045)/b)**1.4)
        if k>=1.: return A
        h,w=A.shape[:2]; y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; o=k*1.75*np.maximum(0,1-(x/1.42)**2)-np.abs(y+.05); m=np.clip(o/.07+.5,0,1)[...,None]; return np.clip(A.astype('f4')*m*(.55+.45*k)+np.array([10,8,26.])*(1-m),0,255).astype('u1')
    def frame0(R,s,t):
        """ghost={'mother':how much of her is still here, 0..1 or f(q,t)}: people (and things) one can see through; glow= how much light is in them"""
        g=s.get('ghost')
        if not g: return R.frame1(s,t)
        q=(t-s['t0'])/(s['t1']-s['t0']); A=R.frame1(s,t).astype('f4'); out=None; R.skip=tuple(g)
        try: B=R.frame1(s,t).astype('f4')
        finally: R.skip=()
        a=[v(q,t) if callable(v) else v for v in g.values()]; a=sum(a)/len(a); m=np.clip(np.abs(A-B).max(2,keepdims=True)/18.,0,1); w=s.get('glow',0.); w=w(q,t) if callable(w) else w; A=A*(1-w)+np.array([255,236,196],'f4')*w; o=B+(A-B)*a*m
        if w>.3 and s.get('mood')=='dawn':      # against a bright sky: warm glass with a shining edge
            A=A*.86+np.array([255,226,170],'f4')*.14; s8=m[::8,::8,0]; H=gaussian_filter(s8,R.w/8*.020); H=np.asarray(Image.fromarray((np.clip(H,0,1)*255).astype('u1')).resize((R.w,R.h),Image.BILINEAR),'f4')[...,None]/255; a=min(1.,a*1.25); return np.clip(B+(A-B)*a*m+H*(1-m)*np.array([60,44,14],'f4')*(w/.42)*(1.2-a)*1.6,0,255).astype('u1')
        if w>.3:      # made of light: the lines stay dark, the rest shines, and there is a halo round her
            l=np.clip(1.25-A.mean(2,keepdims=True)/255*1.9,0,1); f_=A*.60+np.array([255,232,186],'f4')*.40; o=B*(1-m*a*(.30+.70*l))+f_*m*a*(1-l)*1.02
            s8=m[::8,::8,0]*(a if a<.8 else .8*(1-(a-.8)*5)); H=gaussian_filter(s8,R.w/8*.030)+.6*gaussian_filter(s8,R.w/8*.075); H=np.asarray(Image.fromarray((np.clip(H,0,1)*255).astype('u1')).resize((R.w,R.h),Image.BILINEAR),'f4')[...,None]/255; o+=H*np.array([92,74,44],'f4')*(1-.5*m)*min(1.,w/.42)
            return np.clip(o,0,255).astype('u1')
        return np.clip(o+m*w*10,0,255).astype('u1')
    def frame1(R,s,t):
        T=R.T; c=R.c
        if not R.skip: T.apply(s,t)
        for k in R.skip:
            if k in T.C: T.C[k].vis(False)
            for key,x in T.P.t.o.items():
                if key[0]==k: x.o.hide_render=True
        R.close=any(getattr(k_,'near',False) for n_,k_ in T.C.items() if n_ in s['cast'])
        ro,wt=R.weigh((t-s['t0'])/(s['t1']-s['t0'])); bpy.context.view_layer.update(); co=T.W['cam']; cam=np.array(co.matrix_world.translation,'f4')
        VP=R.lens(co.matrix_world.normalized(),co.data.lens,R.w,R.h); vp=f4(VP)
        VO=[x for k in T.C.values() for x in k.objs()]+T.P.all(); VO=[o for o in VO if not o.hide_render and not (o.name.startswith('bs') and o.data.materials[0].name=='shadowm')]
        if R.sun: R.cast(VO)
        co_=T.W['cam']; tg=getattr(T,'tgt',None); zf=(Vector(tg)-co_.matrix_world.translation).length if tg is not None else 14.; wide=zf*36/co_.data.lens; f_=max(.42,min(1.,wide/11.5)); R.thin=.055*(1-f_)*.62
        sea=s.get('sea') or T.W.get('sea'); fog=s.get('fog'); beams=list(s.get('beams',[]))+list(getattr(T,'beams',[])); live=bool(sea or fog or beams or T.fx or T.glows); K_=s.get('dof'); K_=max(0.,min(1.,13.5/max(zf,1.)-.62)) if K_ is None else K_
        if live:
            if not hasattr(R,'fx'): R.fx=__import__('fx').FX(R)
            if isinstance(sea,dict): sea={**sea,**sea.get(s.get('mood','day'),{}),**(s.get('seamod') or {})}
        if live or K_>.02:
            R.df.use(); c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND|moderngl.CULL_FACE); R.df.clear(); R.dp['VP'].write(vp)
            for o in VO:
                g=R.mesh(o); R.dp['M'].write(f4(R.where(o))); airy=airy_(o) in R.AIRY; va=R.va(g,R.dp)
                for name,a,k in g['rg']:
                    if name!='ink' or airy: va.render(vertices=k,first=a)
            R.dp['M'].write(f4(np.eye(4)))
            for x in R.seen(R.wo['B'],VP,cam): R.wo['vd'].render(vertices=int(x[5]),first=int(x[4]))
        R.fb.use(); c.enable_direct(0x8DB9); c.enable(moderngl.DEPTH_TEST); c.disable(moderngl.BLEND|moderngl.CULL_FACE); R.fb.clear(*R.bg,1.); 
        # people and things first: what they hide of the room is then never painted
        D=[]; Sh=[]
        for o in [x for k in T.C.values() for x in k.objs()]+T.P.all():
            if o.hide_render: continue
            (Sh if o.name.startswith('bs') and o.data.materials[0].name=='shadowm' else D).append(o)
        for p in (*R.pg.values(),R.ink,R.shp): R.view(p,vp,cam); R.lit(p)
        R.ink['thin']=R.thin
        for ip in(0,1):
            for o in D:
                al=alive_(o); g=R.mesh(o); Mw=R.where(o); M=np.array(Mw); neg=Mw.determinant()<0; m=f4(M); nm=np.array(Mw.to_3x3().inverted_safe(),'f4').tobytes()
                for name,a,k in g['rg']:
                    if (name=='ink')!=(ip==1) or ip and airy_(o) not in R.AIRY: continue      # only airy things keep the old hull line
                    if ip: p=R.ink; c.enable(moderngl.CULL_FACE); c.front_face='cw' if neg else 'ccw'
                    else:
                        q=toon.PAR[name]; p=R.prog(q)
                        if 'VPset' not in p.extra if p.extra else True: R.view(p,vp,cam); R.lit(p); p.extra={'VPset':1}
                        [p.__setitem__(k_,v_) for k_,v_ in (('base',q['base']),('shade',q['shade']),('tint',toon.NOWL[1]),('L',toon.NOWL[0]),('skin',float(q['skin']))) if k_ in p]; 'ts' in p and p.__setitem__('ts',(q['thr'],q['soft'])); p['neg']=float(neg); 'clean' in p and p.__setitem__('clean',float(al))
                        if q['rim']>0: [p.__setitem__(k_,v_) for k_,v_ in (('streak',q['rim']),('hi',q['rimc'])) if k_ in p]
                        if q['img']: R.pic(q['img']).use(0); p['tex']=0
                        if q.get('map'): R.tile(q['map'][0]).use(6); p['mt']=6; p['mp']=(1/q['map'][1],q['map'][2],q['map'][3],q['map'][4]); 'mq' in p and p.__setitem__('mq',(0.,q['map'][5],q['map'][6]))
                        p['NM'].write(nm)
                    p['M'].write(m); R.va(g,p).render(vertices=k,first=a)
            c.disable(moderngl.CULL_FACE); c.front_face='ccw'
        # the room
        p=R.pp; p['VP'].write(vp); R.lit(p)
        for j in range(3): Q,a,b=R.vw[ro[j]]; p['P%d'%j].write(f4(Q)); a.use(j); b.use(3+j)
        p['w']=tuple(wt); p['avg']=wt[1]/sum(wt)
        for x in R.seen(R.wo['B'],VP,cam): R.wo['va'].render(vertices=int(x[5]),first=int(x[4]))
        if sea: R.fx.water(sea,vp,cam,t); R.fb.use()
        if Sh:      # soft contact shadows darken what is under them
            c.enable(moderngl.BLEND); c.blend_func=(moderngl.ZERO,moderngl.SRC_COLOR); R.fb.depth_mask=False
            for o in Sh: g=R.mesh(o); R.shp['M'].write(f4(R.where(o))); [R.va(g,R.shp).render(vertices=k,first=a) for _,a,k in g['rg']]
            R.fb.depth_mask=True; c.disable(moderngl.BLEND)
        c.disable_direct(0x8DB9); c.disable(moderngl.DEPTH_TEST); R.out.use(); R.col.use(0); R.rp['t']=0; R.rv.render(moderngl.TRIANGLES,vertices=3)
        R.pieces([o for o in VO if airy_(o) not in R.AIRY and airy_(o)!='light_'],vp,cam,VP,live or K_>.02,sea,t)
        if live:
            if sea: R.df.use(); c.enable(moderngl.DEPTH_TEST); R.fx.water(sea,vp,cam,t,True); c.disable(moderngl.DEPTH_TEST)
            R.out.use(); iv=f4(np.linalg.inv(VP)); Mc=np.array(co.matrix_world)
            if fog: R.fx.fog(fog,iv,cam,t)
            if beams or T.glows: R.fx.light(beams,T.glows,iv,cam,t)
            R.fx.sprites(T.fx,vp,cam,Mc,t)
        out=R.out; K=s.get('dof'); K=max(0.,min(1.,13.5/max(zf,1.)-.62)) if K is None else K; near_=R.close; R.bp['dead']=.30 if near_ else .10      # a hand that fills the picture stands before a room that is only colour
        if K>.02:
            c.disable(moderngl.DEPTH_TEST); R.bt.use(); R.out.color_attachments[0].use(0); R.dt.use(1); b=R.bp; b['t'],b['d'],b['zf'],b['K'],b['mx'],b['px']=0,1,zf*(1+s.get('dofz',0.)),K*(.011 if not near_ else .045)*R.w,K*(.0042 if not near_ else .020)*R.w,(1/R.w,1/R.h); R.bv.render(moderngl.TRIANGLES,vertices=3); out=R.bt
        return np.frombuffer(out.read(components=3,alignment=1),'u1').reshape(R.h,R.w,3)[::-1]
    def where(R,o): return (o.parent.matrix_world if o.parent else Matrix())@o.matrix_parent_inverse@o.matrix_basis
    def view(R,p,vp,cam):
        p['VP'].write(vp)
        if 'cam' in p: p['cam'].write(cam.tobytes())
