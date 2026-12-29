"""The ink line, drawn the way a pen draws it: one soft, even line round every piece.
fast.py paints a second picture in which every pixel knows WHO is there (person, piece), how far away it is and where the skin looks. Where two
neighbours differ, a line starts (EDGE). Then the distance to the nearest start is measured for every pixel and everything closer than half the
width becomes ink. So corners are round, the width is the same everywhere and nothing is ragged, however close the camera is.
How wide: WIDE of the picture's height for a head that fills a quarter of it, thinner for people far away."""
import numpy as np
WIDE=.0080
GVS="""#version 330
uniform mat4 VP,M;uniform mat3 NM;in vec3 p;in vec3 n;in float g;out vec3 N;out float z;flat out float k;uniform float id;
void main(){N=NM*n;gl_Position=VP*(M*vec4(p,1));z=gl_Position.w;k=id+g;}"""
GFS="""#version 330
in vec3 N;in float z;flat in float k;out vec4 o;void main(){vec3 n=normalize(N);if(!gl_FrontFacing)n=n;n/=abs(n.x)+abs(n.y)+abs(n.z)+1e-9;vec2 e=n.z>=0.?n.xy:(1.-abs(n.yx))*vec2(n.x>=0.?1.:-1.,n.y>=0.?1.:-1.);o=vec4(k,z,e);}"""
WVS="#version 330\nuniform mat4 VP;in vec3 p;out float z;void main(){gl_Position=VP*vec4(p,1);z=gl_Position.w;}"
WFS="#version 330\nin float z;out vec4 o;void main(){o=vec4(0,z,0,0);}"
# id = person*4096 + kind*256 + grid (1..255). kinds: 1 head and hair, 2 body, 3 arms, 4 legs, 5 left hand, 6 right hand, 7 shoes, 8 a thing, 9 glasses
# hands: grid 1 palm, 2 ball of the thumb, 3-6 fingers, 7 thumb
EDGE="""#version 330
uniform sampler2D t;uniform float fp,H,wide;out vec4 o;
vec3 dec(vec2 e){vec3 n=vec3(e,1.-abs(e.x)-abs(e.y));if(n.z<0.)n.xy=(1.-abs(n.yx))*vec2(n.x>=0.?1.:-1.,n.y>=0.?1.:-1.);return normalize(n);}
float edge(vec4 a,vec4 b){
 if(a.x==0.&&b.x==0.)return 0.;
 if(a.x==0.||b.x==0.){vec4 p=a.x==0.?b:a,w=a.x==0.?a:b;return (w.y<=0.||p.y<w.y+.30)?1.:0.;}      // somebody in front of the room; not where a table hides him
 float dz=abs(a.y-b.y),near=min(a.y,b.y),px=near/fp;
 if(a.x==b.x)return dz>max(.20,px*14.)?.9:0.;                                                   // a piece in front of itself: a bent sleeve
 float pa=floor(a.x/4096.),pb=floor(b.x/4096.);if(pa!=pb)return 1.;
 float qa=mod(a.x,4096.),qb=mod(b.x,4096.),ka=floor(qa/256.),kb=floor(qb/256.),ga=mod(qa,256.),gb=mod(qb,256.);
 float lo=min(ka,kb),hi=max(ka,kb),c=dot(dec(a.zw),dec(b.zw)),st=max(.05,px*3.);
 if(ka==kb&&(ka==5.||ka==6.)){float fa=ga>=8.?ga-5.:ga,fb=gb>=8.?gb-5.:gb;if(fa==fb)return (dz>max(.06,px*4.)||c<.62)?.55:0.;float l=min(fa,fb),h=max(fa,fb);      // the two halves of a finger: a line only where it bends
  if(h==2.||(l==2.&&h==7.))return dz>max(.09,px*5.)?.85:0.;                                      // palm and ball of the thumb are one skin
  if(l==1.)return (dz>max(.08,px*6.)||c<-.25)?.85:0.;                                            // a finger grows out of the palm without a line
  return .85;}
 if(ka!=kb){
  if(lo==1.&&hi==9.)return .55;
  if(lo==2.&&hi==3.)return (c<.93||dz>st)?1.:0.;
  if(lo==2.&&hi==4.)return (c<.55||dz>max(.12,px*4.))?1.:0.;
  return 1.;}
 if(ka==3.)return (dz>max(.10,px*5.)||c<.66)?.85:0.;                                             // upper arm and forearm: a line only where the elbow bends
 if(ka==4.&&min(ga,gb)<1.5)return dz>max(.45,px*20.)?1.:0.;                                      // the seat of the trousers runs into the legs without a line
 if(ka==4.)return (dz>max(.07,px*4.)||c<.70)?1.:0.;
 if(ka==7.)return .62;
 if(ka==9.)return dz>.05?.5:0.;
 if(ka==1.&&(ga<100.)!=(gb<100.))return .8;                                                     // where the hair begins
 if(ka==1.)return (dz>st||c<.80)?.8:0.;
 return (dz>st||c<.88)?.85:0.;}
float width(vec4 a){float r=clamp(fp/max(a.y,.05)/(.25*H),.02,1.25);return pow(r,.55);}
void main(){ivec2 q=ivec2(gl_FragCoord.xy),S=textureSize(t,0)-1;vec4 a=texelFetch(t,q,0),b=texelFetch(t,min(q+ivec2(1,0),S),0),c=texelFetch(t,min(q+ivec2(0,1),S),0);
 float e=0.;float m=edge(a,b);if(m>0.){vec4 f=(b.x==0.||(a.x>0.&&a.y<=b.y))?a:b;e=max(e,m*width(f));}m=edge(a,c);if(m>0.){vec4 f=(c.x==0.||(a.x>0.&&a.y<=c.y))?a:c;e=max(e,m*width(f));}
 o=vec4(clamp(e/1.25,0.,1.));}"""
# a head throws a shadow on the shirt, an arm on the body: clean, like a second colour of paint
SHADE="""#version 330
uniform sampler2D t;uniform float fp;uniform vec2 dir;out vec4 o;
void main(){ivec2 q0=ivec2(gl_FragCoord.xy)*2,S=textureSize(t,0)-1;float s=0.,n=0.;
for(int y=0;y<2;y++)for(int x=0;x<2;x++){ivec2 q=q0+ivec2(x,y);vec4 a=texelFetch(t,min(q,S),0);if(a.x<=0.)continue;n+=1.;float u=fp/max(a.y,.05),pa=floor(a.x/4096.),ka=floor(mod(a.x,4096.)/256.);if(ka!=8.)continue;      // only things take a shadow, never somebody alive

for(int i=1;i<=44;i++){ivec2 r=clamp(q+ivec2(round(dir*u*.00753*float(i))),ivec2(0),S);vec4 b=texelFetch(t,r,0);if(b.x<=0.)continue;float dz=a.y-b.y,kb=floor(mod(b.x,4096.)/256.);if(kb==2.&&ka==3.&&floor(b.x/4096.)==pa)continue;if(floor(b.x/256.)!=floor(a.x/256.)&&dz>.07&&dz<1.7&&dz>.0041*float(i)){s+=1.;break;}}}
if(s<=0.)discard;o=vec4(mix(vec3(1),vec3(.70,.68,.82),s/4.),1);}"""
# the blur of the background has to know that the ink belongs to the person
NEAR="""#version 330
uniform sampler2D t,a;uniform float r;out float o;void main(){if(texelFetch(a,ivec2(gl_FragCoord.xy),0).r<=.02)discard;ivec2 q=ivec2(gl_FragCoord.xy)*2,S=textureSize(t,0)-1;float z=1e9;
for(int j=1;j<=2;j++)for(int i=0;i<12;i++){float k=float(i)*.5236;vec4 b=texelFetch(t,clamp(q+ivec2(round(vec2(cos(k),sin(k))*r*float(j)*.5)),ivec2(0),S),0);if(b.x>0.)z=min(z,b.y);}if(z>1e8)discard;o=z;}"""
def ink(E,h):
    """E: the starts (uint8, twice the size of the picture), h: height of the finished picture -> how much ink on every pixel (uint8, size of the picture)"""
    import cv2
    H,W=E.shape; out=np.zeros((H//2,W//2),np.uint8); ys=np.flatnonzero(E.max(1)); 
    if not len(ys): return out
    k,lb,st,_=cv2.connectedComponentsWithStats((E>0).astype(np.uint8),connectivity=8); small=np.maximum(st[:,2],st[:,3])<max(5,WIDE*h*3.2); small[0]=False      # a dot or a crumb is no line
    if small.any(): E=np.where(small[lb],0,E).astype(np.uint8)
    xs=np.flatnonzero(E.max(0))
    if not len(xs): return out      # nothing but crumbs: a picture without lines
    m=int(WIDE*h*2*1.25)+8; y0,y1,x0,x1=max(0,ys[0]-m)//2*2,min(H,ys[-1]+m+2)//2*2,max(0,xs[0]-m)//2*2,min(W,xs[-1]+m+2)//2*2; e=E[y0:y1,x0:x1]
    d,lab=cv2.distanceTransformWithLabels((e==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(lab.max()+1,np.float32); z=e>0; lut[lab[z]]=e[z]; w=lut[lab]*(1.25/255*WIDE*h*2/2)      # half the width there
    f=cv2.GaussianBlur(np.clip(w-d,-6,6),(0,0),max(1.2,h/1440*1.7)); a=np.clip(f*.62+.5,0,1); a=cv2.resize(a,((x1-x0)//2,(y1-y0)//2),interpolation=cv2.INTER_AREA); out[y0//2:y1//2,x0//2:x1//2]=(a*255+.5).astype(np.uint8); return out
