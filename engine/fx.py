"""Everything that is never still: sea, fog, beams of light, fire, smoke, spray. Drawn by the graphics card into every frame, on top of the photographs.
In a shot: sea=dict(z=0.,amp=.3,deep='#0E5C86',top='#2FB6C4',sky='#BFE6F2',foam=1.)   fog=dict(c='#B8C4D6',d=.02,z0=8.,h=9.)   beams=[dict(o=(x,y,z),d=(dx,dy,dz)|function(t),a=.10,c=(1,.9,.6),i=1.)]
glows=[(pos,colour,size)]; living effects (livefx) add to T.fx: puff(pos,r,colour,alpha,seed), flame(pos,size,seed), ember(pos,r,colour)"""
import math,numpy as np,moderngl
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in(1,3,5)) if isinstance(s,str) else tuple(s)
lin=lambda c:tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in hx(c))
NOISE='''float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 h2(vec2 p){float n=h1(p);return vec2(n,h1(p+n));}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return vn(p)*.5+vn(p*2.03+7.)*.27+vn(p*4.1+3.)*.15+vn(p*8.3)*.08;}
'''
WAVES='''uniform float t,amp,lev;uniform vec2 wdir;
vec3 wave(vec2 p,out vec3 n){float z=0.;vec2 g=vec2(0);const float L[6]=float[6](34.,21.,13.,7.9,4.7,2.9);const float A[6]=float[6](1.,.62,.36,.20,.10,.05);const float D[6]=float[6](0.,.55,-.6,1.1,-1.3,.3);
for(int i=0;i<6;i++){float a=atan(wdir.y,wdir.x)+D[i],k=6.2832/L[i],w=sqrt(9.8*k)*.62;vec2 d=vec2(cos(a),sin(a));float A_=A[i]*amp*(i<2?1.:mix(1.,.8,amp));float s=k*dot(d,p)-w*t+float(i)*1.7;float q=sin(s);z+=A_*(q+.25*(1.-cos(2.*s))*step(1.,amp+float(i>1)*0.));g+=A_*k*cos(s)*d;}
n=normalize(vec3(-g,1));return vec3(p,lev+z);}
'''
WVS='''#version 330
uniform mat4 VP;uniform vec2 c0;in vec2 g;out vec3 W,N;out float zv;
'''+WAVES+'''void main(){float r=1.5*(exp(g.x*6.0)-1.);vec2 p=c0+r*vec2(cos(g.y),sin(g.y));vec3 n;W=wave(p,n);float f=clamp(1.-r/260.,0.,1.);W.z=mix(lev,W.z,f);N=mix(vec3(0,0,1),n,f);gl_Position=VP*vec4(W,1);zv=gl_Position.w;}'''
WFS='''#version 330
in vec3 W,N;in float zv;out vec4 o;uniform vec3 cam,deep,top,sky,L,sunc,foamc;uniform float t,amp,lev,foam,lines;uniform sampler2D D;uniform vec2 px;
'''+NOISE+'''vec2 vor(vec2 p){vec2 i=floor(p),f=fract(p);float a=8.,b=8.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),q=h2(i+g);q=.5+.42*sin(t*.9+6.28*q);float d=length(g+q-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return vec2(a,b);}
void main(){vec3 v=normalize(cam-W);float dist=length(cam-W);vec2 q=W.xy;vec3 n=normalize(N+vec3((vn(q*.9+t*.7)-.5)*.35,(vn(q*.9-t*.6+9.)-.5)*.35,0)*clamp(30./dist,.15,1.));
float F=pow(1.-max(dot(n,v),0.),3.);float lit=smoothstep(-.1,.75,dot(n,L));float h=clamp((W.z-lev)/max(amp*1.6,.2)*.5+.5,0.,1.);
vec3 c=mix(deep,top,clamp(h*.75+lit*.35-.12,0.,1.));c=mix(c,sky,clamp(F*.85,0.,.8));
float nr=clamp(1.-dist/70.,0.,1.);vec2 vr=vor(q*.36+vec2(vn(q*.5+t*.2),vn(q*.5+4.))*.8);float ln=1.-smoothstep(.03,.10,vr.y-vr.x);c=mix(c,mix(c,foamc,.62),ln*lines*nr*nr);
float sp=pow(max(dot(reflect(-L,n),v),0.),90.);c+=sunc*sp*step(.35,vn(q*1.7+t));
float cr=smoothstep(.70,.92,h+(fb(q*.55+t*.15)-.5)*.55)*foam;float st=step(.44,fb(q*vec2(1.3,.55)-t*.25));c=mix(c,foamc,cr*st*.92);
float zs=texture(D,gl_FragCoord.xy*px).r;zs=zs<.02?900.:zs;float dz=(zs-zv);float w=.55+.35*sin(t*1.6+fb(q*.4)*9.);float sh=dz>-.15&&zs<150.&&dz<w*1.6?smoothstep(w*1.6,w*1.2,dz+.5*(fb(q*1.6+t*.3)-.4)):0.;float s2=zs<150.&&dz>w*2.1&&dz<w*2.5?.45*step(.45,vn(q*1.2+t*.4)):0.;c=mix(c,foamc,clamp(sh+s2,0.,1.)*min(1.,foam+.35));
o=vec4(c,1);}'''
WDF='#version 330\nin vec3 W,N;in float zv;out float o;void main(){o=zv;}'
QVS='#version 330\nin vec2 p;out vec2 u;void main(){u=p*.5+.5;gl_Position=vec4(p,0,1);}'
FFS='''#version 330
in vec2 u;out vec4 o;uniform sampler2D D;uniform mat4 IV;uniform vec3 cam,fc;uniform float dens,z0,hh,h0,t,wind;
'''+NOISE+'''void main(){float z=texture(D,u).r;z=z<.02?700.:z;vec4 a=IV*vec4(u*2.-1.,1.,1.);vec3 d=normalize(a.xyz/a.w-cam);float L=min(z,700.);vec3 P=cam+d*L;
float hm=mix(cam.z,P.z,.55);float hf=exp(-max(0.,hm-h0)/hh);vec2 q=mix(cam.xy,P.xy,min(1.,30./L))*.045+d.xy*1.2+vec2(t*wind,0);float n=.55+.9*fb(q*1.7+d.z*2.);float f=1.-exp(-dens*max(0.,L-z0)*hf*n);o=vec4(fc,clamp(f,0.,.985));}'''
BFS_='''#version 330
in vec2 u;out vec4 o;uniform sampler2D D;uniform mat4 IV;uniform vec3 cam;uniform int nb,ng;uniform vec3 bo[4],bd[4],bc[4];uniform vec2 ba[4];uniform vec4 gp[12];uniform vec3 gc[12];uniform float t;
'''+NOISE+'''void main(){float z=texture(D,u).r;z=z<.02?700.:z;vec4 a=IV*vec4(u*2.-1.,1.,1.);vec3 d=normalize(a.xyz/a.w-cam);vec3 s=vec3(0);
for(int b=0;b<nb;b++){vec3 w=cam-bo[b];float A=dot(d,bd[b]),B=dot(w,bd[b]),C=dot(d,w);float ta=clamp((A*B-C)/max(1.-A*A,1e-3),0.,min(z,400.));vec3 P=cam+d*ta-bo[b];float ax=dot(P,bd[b]);float acc=0.;if(ax>.05){float r=ba[b].x*ax+.32;float dm=length(P-bd[b]*ax);float q=dm/r;if(q<1.){float ch=min(2.*r*sqrt(1.-q*q)/sqrt(max(1.-A*A,.02)),46.);float vis=clamp((z-ta)/r*.5+.5,0.,1.);acc=ch*(1.-q*q)*(1.-q*.4)/(1.+ax*ba[b].y)*(.78+.44*vn(vec2(ax*.16-t*.7,q*3.)))*vis;}}s+=bc[b]*acc*.055;}
for(int g=0;g<ng;g++){vec3 w=gp[g].xyz-cam;float ta=dot(w,d);float x=clamp(ta,0.,z);float r=length(cam+d*x-gp[g].xyz)/gp[g].w;s+=gc[g]*(.55*exp(-r*r*3.)+.20/(1.+r*r*9.)*smoothstep(3.,.6,r));}
o=vec4(1.-exp(-s),1);}'''
PVS_='''#version 330
uniform mat4 VP;uniform vec3 X,Y;in vec2 p;in vec4 a;in vec4 c;in vec3 k;out vec2 u;out vec4 C;out vec3 K;out float zv;void main(){float s=sin(k.z),co=cos(k.z);vec2 q=k.x<.5?vec2(p.x*co-p.y*s,p.x*s+p.y*co):p*vec2(.62,1.);u=p;C=c;K=k;vec3 w=a.xyz+(X*q.x+Y*q.y)*a.w;gl_Position=VP*vec4(w,1);zv=gl_Position.w;}'''
PFS_='''#version 330
in vec2 u;in vec4 C;in vec3 K;in float zv;out vec4 o;uniform sampler2D D;uniform vec2 px;uniform float t;
'''+NOISE+'''void main(){float zs=texture(D,gl_FragCoord.xy*px).r;zs=zs<.02?900.:zs;float sf=clamp((zs-zv)/.7+.35,0.,1.);if(sf<=0.)discard;
if(K.x<.5){float r=length(u);float b=.20*(fb(u*1.9+K.y*17.+t*.22)-.5)*2.;float e=r+b;float a=smoothstep(.92,.55,e);if(a<=.004)discard;float l=smoothstep(-.55,.75,dot(u,normalize(vec2(-.35,.9)))+(fb(u*2.7+K.y*5.)-.5)*.9);o=vec4(C.rgb*mix(.80,1.10,l),C.a*a*sf);}
else if(K.x<1.5){float y=u.y*.5+.5;float x=u.x+(.42*(vn(vec2(u.x*1.2+K.y*9.,y*2.2-t*2.6))-.5)+.16*(vn(vec2(y*5.-t*4.3,K.y*3.))-.5))*y*1.5;float tip=1.-.28*vn(vec2(t*3.1,K.y*7.));float yy=y/tip;if(yy>1.)discard;float w=1.95*pow(yy,.60)*(1.-yy)*(1.-.18*yy);float e=abs(x)/max(w,.001);if(e>1.)discard;float in_=max(e,yy*yy*.98);vec3 c=in_>.80?vec3(.98,.30,.05):in_>.56?vec3(1.,.56,.08):in_>.32?vec3(1.,.82,.22):vec3(1.,.97,.72);o=vec4(c,sf*C.a);}
else{float r=length(u);o=vec4(C.rgb,C.a*smoothstep(1.,.3,r)*sf);}}'''
class FX:
    def __init__(s,R):
        c=s.c=R.c; s.R=R; s.wp=c.program(vertex_shader=WVS,fragment_shader=WFS); s.wd=c.program(vertex_shader=WVS,fragment_shader=WDF); s.wg=c.program(vertex_shader=WVS,fragment_shader=WDF.replace('out float o;','out vec4 o;').replace('o=zv;','o=vec4(0,zv,0,0);')); s.fp=c.program(vertex_shader=QVS,fragment_shader=FFS); s.bp=c.program(vertex_shader=QVS,fragment_shader=BFS_); s.pp=c.program(vertex_shader=PVS_,fragment_shader=PFS_)
        nr,na=190,300; g=np.stack(np.meshgrid(np.linspace(0,1,nr),np.linspace(0,2*math.pi,na),indexing='ij'),-1).astype('f4').reshape(-1,2); i,j=np.meshgrid(np.arange(nr-1),np.arange(na-1),indexing='ij'); a=i*na+j; ix=np.stack([a,a+na,a+na+1,a,a+na+1,a+1],-1).astype('i4'); vb,ib=c.buffer(g.tobytes()),c.buffer(ix.tobytes()); s.wa=c.vertex_array(s.wp,[(vb,'2f','g')],ib); s.wda=c.vertex_array(s.wd,[(vb,'2f','g')],ib); s.wga=c.vertex_array(s.wg,[(vb,'2f','g')],ib)
        q=c.buffer(np.array([-1,-1,3,-1,-1,3],'f4').tobytes()); s.fa=c.vertex_array(s.fp,[(q,'2f','p')]); s.ba=c.vertex_array(s.bp,[(q,'2f','p')]); s.qb=c.buffer(np.array([-1,-1,1,-1,1,1,-1,-1,1,1,-1,1],'f4').tobytes()); s.pb=c.buffer(reserve=4000*44,dynamic=True); s.pa=c.vertex_array(s.pp,[(s.qb,'2f','p'),(s.pb,'4f 4f 3f/i','a','c','k')])
    @staticmethod
    def put(p,**k):
        for n,v in k.items():
            if n in p:
                if isinstance(v,(bytes,)): p[n].write(v)
                else: p[n]=v
    def water(s,w,vp,cam,t,depth=False):
        """depth=True: how far the water is, into the depth picture"""
        c=s.c; p=s.wg if depth=='line' else s.wd if depth else s.wp; L=np.array(w.get('L',(-.35,-.30,.70)),float); L/=np.linalg.norm(L); a=w.get('dir',-.6)
        s.put(p,VP=vp,c0=(float(cam[0]),float(cam[1])),t=float(t),amp=float(w.get('amp',.3)),lev=float(w.get('z',0.)),wdir=(math.cos(a),math.sin(a)),cam=tuple(map(float,cam)),deep=lin(w.get('deep','#0E5C86')),top=lin(w.get('top','#2FB6C4')),sky=lin(w.get('sky','#BFE6F2')),foamc=lin(w.get('foamc','#F4FBFF')),L=tuple(L),sunc=tuple(w.get('sun',(1.,.95,.8))),foam=float(w.get('foam',1.)),lines=float(w.get('lines',.8)),px=(1/(s.R.w*s.R.K),1/(s.R.h*s.R.K)))
        if not depth: s.R.dt.use(1); p['D']=1
        (s.wga if depth=='line' else s.wda if depth else s.wa).render()
    def fog(s,f,iv,cam,t):
        c=s.c; s.R.dt.use(1); p=s.fp; s.put(p,D=1,IV=iv,cam=tuple(map(float,cam)),fc=hx(f.get('c','#B8C4D6')),dens=float(f.get('d',.02)),z0=float(f.get('z0',8.)),hh=float(f.get('h',14.)),h0=float(f.get('h0',2.)),t=float(t),wind=float(f.get('wind',.035))); c.enable(moderngl.BLEND); c.blend_func=(moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA); s.fa.render(moderngl.TRIANGLES,vertices=3); c.disable(moderngl.BLEND)
    def light(s,B,G,iv,cam,t):
        c=s.c; s.R.dt.use(1); p=s.bp; B=B[:4]; G=G[:12]; z3=(0.,0.,0.); bo,bd,bc,ba=[],[],[],[]
        for b in B: d=np.array(b['d'](t) if callable(b['d']) else b['d'],float); d/=np.linalg.norm(d); bo.append(tuple(map(float,b['o']))); bd.append(tuple(d)); k=b.get('i',1.); bc.append(tuple(k*x for x in b.get('c',(1.,.9,.62)))); ba.append((b.get('a',.10),b.get('fall',.012)))
        n=4-len(B); m=12-len(G); s.put(p,D=1,IV=iv,cam=tuple(map(float,cam)),nb=len(B),ng=len(G),bo=bo+[z3]*n,bd=bd+[(0.,0.,1.)]*n,bc=bc+[z3]*n,ba=ba+[(.1,.1)]*n,gp=[(*map(float,g[0]),float(g[2])) for g in G]+[(0.,0.,0.,1.)]*m,gc=[tuple(map(float,g[1])) for g in G]+[z3]*m,t=float(t)); c.enable(moderngl.BLEND); c.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_COLOR); s.ba.render(moderngl.TRIANGLES,vertices=3); c.disable(moderngl.BLEND)
    def sprites(s,L,vp,cam,Mc,t):
        """soft puffs and flames, far ones first. L: (kind,pos,size,(r,g,b,a),seed,turn)"""
        if not L: return
        c=s.c; P=np.array([x[1] for x in L],float); o=np.argsort(-np.linalg.norm(P-np.asarray(cam,float),axis=1))[-4000:]; A=np.array([(*L[i][1],L[i][2],*L[i][3],L[i][0],L[i][4],L[i][5]) for i in o],'f4'); s.pb.write(A.tobytes()); s.R.dt.use(1); s.put(s.pp,D=1,VP=vp,X=tuple(map(float,Mc[:3,0])),Y=tuple(map(float,Mc[:3,1])),px=(1/s.R.w,1/s.R.h),t=float(t)); c.enable(moderngl.BLEND); c.blend_func=(moderngl.SRC_ALPHA,moderngl.ONE_MINUS_SRC_ALPHA); s.pa.render(moderngl.TRIANGLES,vertices=6,instances=len(A)); c.disable(moderngl.BLEND)
# ------------------------------------------------------------------ what a shot can say (livefx)
def puff(T,p,r,c='#E8E4DC',a=.8,seed=0.,turn=0.): T.fx.append((0.,tuple(p),r,(*hx(c),a),seed%7.3,turn))
def flame(T,p,s,seed=0.,a=1.): T.fx.append((1.,tuple(p),s,(1,1,1,a),seed%7.3,0.))
def ember(T,p,r,c='#FFC860',a=1.): T.fx.append((2.,tuple(p),r,(*hx(c),a),0.,0.))
def H(i,k=0): return (math.sin(i*127.1+k*311.7)*43758.5453)%1
def fire(at,s=1.,n=5,smoke=.35,glow=True,on=None):
    """a real little fire: tongues, sparks, a bit of smoke and its light"""
    def f(T,sh,u,q,t):
        k=1. if on is None else on(q,t)
        if k<=0: return
        x,y,z=at(q,t) if callable(at) else at
        for i in range(n): a=i/n*6.28; w=s*k*(.75+.25*math.sin(t*7+i*2.1))*(1.15 if i==0 else .72); flame(T,(x+(.0 if i==0 else .34*s*math.cos(a)),y+(-.05 if i==0 else .22*s*math.sin(a)),z+w*.95),w,i*1.37+1)
        for i in range(int(7*s) if s>.5 else 0): p=(t*.55+H(i))%1; ember(T,(x+(H(i,1)-.5)*s+.5*math.sin(t*2+i)*p,y+(H(i,2)-.5)*s*.6,z+s*(1.+3.2*p)),.05*s*(1-p)+.012,'#FFB648',1-p)
        if smoke>0:
            for i in range(6): p=(t*.32+i/6)%1; puff(T,(x+.5*s*math.sin(t*.8+i)*p,y,z+s*(1.7+4.2*p)),s*(.35+1.2*p),'#6E6A70',smoke*min(1,p*5)*(1-p),i,t*.2+i)
        if glow: T.glows.append(((x,y,z+s*.8),(.95*k,.42*k,.10*k),3.2*s))
    return f
def smoke(at,s=1.,c='#8E8A90',n=12,h=9.,v=.22,a=.55,wind=(.5,0)):
    """a chimney"""
    def f(T,sh,u,q,t):
        for i in range(n): p=(t*v+i/n)%1; puff(T,(at[0]+wind[0]*h*p*p*.8+.25*s*math.sin(t+i),at[1]+wind[1]*h*p*p*.8,at[2]+h*p),s*(.35+1.3*p),c,a*min(1,p*8)*(1-p)**1.2,i,t*.15+i)
    return f
def mist(area,z=1.,n=26,r=7.,c='#C9D3E2',a=.30,v=1.6,seed=1):
    """banks of fog that drift by"""
    x0,x1,y0,y1=area
    def f(T,sh,u,q,t):
        for i in range(n): x=x0+(H(i,seed)*(x1-x0)+t*v*(.6+.8*H(i,3)))%(x1-x0); e=min(1,(x-x0)/8,(x1-x)/8); puff(T,(x,y0+H(i,2)*(y1-y0),z+H(i,4)*3.),r*(.6+.8*H(i,5)),c,a*max(0,e),i,i+t*.03)
    return f
def splash(at,t0=.5,s=1.,n=26,c='#EAF7FB'):
    """a wave breaks: drops fly, spray hangs. t0: seconds after the start of the shot, or a period (t0,every)"""
    def f(T,sh,u,q,t):
        a,ev=t0 if isinstance(t0,tuple) else (t0,None); v=u-a
        if ev: v=v%ev if v>=0 else -1
        if not 0<=v<1.6: return
        for i in range(n): b=H(i)*6.28; sp=s*(2.+4.*H(i,1)); up=s*(5.+6.*H(i,2)); p=(at[0]+math.cos(b)*sp*v,at[1]+math.sin(b)*sp*v*.5,at[2]+up*v-6.2*v*v); (p[2]>at[2]-.3) and ember(T,p,s*(.10+.10*H(i,3))*(1-v*.4),c,.95)
        for i in range(9): b=i*.7; puff(T,(at[0]+math.cos(b)*s*(.6+2.2*v),at[1]+math.sin(b)*s*.8,at[2]+s*(.6+2.6*v*math.exp(-v)*1.4+.5*H(i,4))),s*(.7+1.3*v),c,.75*max(0,1-v/1.5),i,i)
    return f
def dustcloud(at,t0=.0,s=1.,c='#D9C4A0',n=14,d=1.3):
    """dust under a foot, a wheel, somebody who falls"""
    def f(T,sh,u,q,t):
        v=u-t0
        if not 0<=v<d: return
        x,y,z=at(q,t) if callable(at) else at; k=v/d
        for i in range(n): b=i/n*6.28; r=s*(.5+1.9*(1-(1-k)**3))*(.15+1.05*H(i,7)**.6); puff(T,(x+math.cos(b)*r,y+math.sin(b)*r*.5,z+s*(.15+.7*k*H(i,1))),s*(.35+.75*k),c,.75*(1-k)**1.3,i,i)
    return f
