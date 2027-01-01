"""Rex, a perfectly normal dog (film 'dino'). Fourteen teeth on each side, two tiny arms, one red collar.
In a shot: livefx=[rex_('rex',(x,y),r,s=3,age=1,pose='walk',look='boy',f='happy',tong=1)]    r: 0 looks to +x, -pi/2 to the camera
 age 0 puppy .. 1 grown      pose: stand walk run sit lie sleep bow leg (lifts one) beg      tong 0..1 the tongue hangs out like a dog's      bite=[(thing,scale,(dx,dy,dz),(rx,ry,rz))] what he carries in his mouth
 col=1 collar with the bone; wear=() functions(h,g,P,inf); everything else as with the animals (look, talk, f, to, path, vis, lid, wag, jaw).
One skin from the tip of the tail to the head, painted (scales, stripes, belly plates) in the texture rexb; u=.5 is the belly."""
import math,numpy as np
from things import *
import things,animals,tiles
from things import _pil
from animals import Hd,Rm,S,C,PI,PAL,act,live,keyed
from animals import sweep
from toon import sweep as sw0
from mathutils import Matrix,Vector
from PIL import Image,ImageDraw,ImageFilter
COL.update(rxs='#7DB24A',rxs2='#6BA043',rxd='#3F7D3C',rxb='#F3E6B8',rxe='#4B8A3E',rxc='#4A4038',rxt='#FFF8E6',rxm='#8E2A33',rxk='#4A1420',rxg='#E8707A',rxn='#2A3A22',rxl='#FFFFFF',rxh='#FFFFFF',rxj='#FFFFFF',rxf='#6A9A44',rexb='#FFFFFF',
 colx='#D8322C',coly='#F4EEDF',colz='#FFFFFF',mxs='#B88A4A')
PAL.update(rex=dict(s=1.,lid=.02))
_h=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)])
def _cells(W,H_,nu,nv,seed,jit=.55):
    """plates that close around the body (u), nu around, nv along"""
    r=np.random.default_rng(seed); P=np.stack(np.meshgrid(np.arange(nu),np.arange(nv)),-1).astype(float); P[1::2,:,0]+=.5; P+=.5+(r.random((nv,nu,2))-.5)*jit; y,x=np.mgrid[0:H_,0:W]; x=(x+.5)/W*nu; y=(y+.5)/H_*nv; ix,iy=np.floor(x).astype(int),np.floor(y).astype(int); a=np.full((H_,W),9.); b=a.copy(); w=np.zeros((H_,W),int)
    for dy in(-1,0,1):
        for dx in(-2,-1,0,1,2):
            j=np.clip(iy+dy,0,nv-1); i=(ix+dx)%nu; q=P[j,i]; d=np.hypot(x-(q[...,0]+ix+dx-i),y-q[...,1]); d=np.where((iy+dy<0)|(iy+dy>=nv),9,d); n=d<a; b=np.where(n,a,np.minimum(b,d)); w=np.where(n,j*nu+i,w); a=np.minimum(a,d)
    return b-a,w,r.random(nu*nv)
ss=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def _skin(W=1024,H_=2048,nu=34,nv=70,seed=3,belly=(.150,.185),stripes=15,v0=.0,v1=1.,top=None,c=('rxs','rxd','rxb'),dark=1.,fade=None):
    """the painted hide. v runs along the animal"""
    base,dk_,be=[_h(COL[k]) for k in c]; y,x=np.mgrid[0:H_,0:W]; u=(x+.5)/W; v=v0+(v1-v0)*(y+.5)/H_; e,w,t=_cells(W,H_,nu,nv,seed); k=ss(.03,.30,e); r=np.random.default_rng(seed); n1=np.interp(np.arange(H_),np.linspace(0,H_,40),r.normal(0,1,40)); du=np.abs(u-.5); up=np.abs(np.where(u>.5,1-u,u))      # up 0 on the back
    im=np.broadcast_to(base,(H_,W,3)).copy(); im*=(1.10-.42*ss(.28,.0,up))[...,None]; im=im*(1+.10*(t[w]-.5))[...,None]                         # darker to the back
    if stripes:
        ph=v*stripes+.18*np.sin(u*TAU*2)+.10*n1[:,None]; f=np.abs(ph-np.floor(ph)-.5)*2; i=np.floor(ph).astype(int); ln=np.array([r.uniform(.17,.33) for _ in range(stripes+6)])[np.clip(i,0,stripes+5)]; wd=.46*np.clip(1-up/ln,0,1)**.7; st=ss(wd+.05,wd-.05,f)*(up<ln)*(wd>.02); im=im*(1-st[...,None]*dark*.95)+dk_*st[...,None]*dark*.95
        sp=(t[w]>.90)&(up>.14)&(up<.33); im=np.where((sp&(e>.10))[...,None],im*.30+dk_*.70,im)
    im*=(.80+.24*k)[...,None]; hl=ss(.30,.62,e)*.05; im+=hl[...,None]
    if belly:
        b=ss(belly[1],belly[0],du+.006*np.sin(v*TAU*nv*.5)); pl=v*nv*.52; pf=np.abs(pl-np.round(pl)); bl=.80+.22*ss(.02,.13,pf); bb=be*(1.02-.35*(du/.19)**2)[...,None]*bl[...,None]; im=im*(1-b[...,None])+bb*b[...,None]
    if fade: im=fade(im,u,v,e,t[w])
    return Image.fromarray((np.clip(im,0,1)*255).astype('u1'))
def _nose():
    e,w,t=_cells(1024,512,30,15,12,.5); y,x=np.mgrid[0:512,0:1024]; u,v=x/1024,y/512; d=np.hypot((np.abs(u-.75+(u<.25))*2.6),(v-.50)*1.5); k=ss(.03,.30,e); a=ss(.16,.50,d); b=_h(COL['rxs'])*(1.03-.16*ss(.62,.95,v))[...,None]; im=b*(1-a[...,None]*(1-(.80+.24*k)[...,None])); p=(t[w]>.72)&(e>.34)&(d<.5); im=np.where(p[...,None],im*.86,im); return Image.fromarray((np.clip(im,0,1)*255).astype('u1'))
_up=lambda im:_pil(im.transpose(Image.FLIP_TOP_BOTTOM))      # v=0 is the lower edge of a picture
def _tag():
    im=Image.new('RGB',(512,512),(228,178,74)); d=ImageDraw.Draw(im); r=np.random.default_rng(1)
    for _ in range(260): x,y=r.uniform(0,512,2); l=r.uniform(8,60); a=r.normal(0,.3); c=int(r.uniform(-16,18)); d.line((x,y,x+l*math.cos(a),y+l*math.sin(a)),fill=(228+c,178+c,74+c),width=1)
    import sets; f=sets.FT('latin',170); w=d.textlength('REX',font=f); d.text((256-w/2,164),'REX',font=f,fill=(255,224,140)); d.text((256-w/2,160),'REX',font=f,fill=(92,56,20)); return im
def _coll():
    """red leather, two rows of stitches, holes"""
    a=tiles.get('leather')[:256,:,2::-1].astype(float)/255; im=Image.fromarray((np.clip(a*2*_h(COL['colx']),0,1)*255).astype('u1')); im=im.resize((2048,256)); d=ImageDraw.Draw(im)
    for y in(34,222):
        for x in range(0,2048,36): d.line((x,y+2,x+22,y+2),fill=(110,18,18),width=9); d.line((x,y,x+22,y),fill=(250,226,178),width=6)
    d.rectangle((0,0,2048,10),fill=(128,22,20)); d.rectangle((0,246,2048,256),fill=(128,22,20)); return im
COL['rxp']='#FFFFFF'; TEX.update(rxp=lambda:_up(_nose()),rexb=lambda:_pil(_skin()),rxl=lambda:_up(_skin(512,1024,22,30,5,None,6,.1,.9,dark=.75,fade=lambda im,u,v,e,t:im*(1-.0*v)[...,None]*(1-ss(.62,1.,v)*.34)[...,None])),rxh=lambda:_up(_skin(1024,1024,38,34,7,None,0,fade=_face)),rxj=lambda:_pil(_skin(768,768,28,22,8,(.20,.27),0)),colz=lambda:_pil(_tag()),colx2=lambda:_pil(_coll()))
def _face(im,u,v,e,t):
    """the head: two dark bands over the skull, a light cheek, freckles on the muzzle; v 0 back of the head .. 1 snout"""
    up=np.where(u>.5,1-u,u); d=_h(COL['rxd']); b=_h(COL['rxb'])
    for a,w,l in((.10,.030,.30),(.23,.026,.25),(.36,.016,.10),(.60,.018,.13),(.69,.014,.10)): k=ss(w,w*.55,np.abs(v-a+.25*up*up))*ss(l,l-.05,up); im=im*(1-.8*k[...,None])+d*.8*k[...,None]
    k=ss(.27,.34,up)*ss(.30,.45,v); im=im*(1-.62*k[...,None])+b*(.90+.1*ss(0,.3,e))[...,None]*.62*k[...,None]; k=((t>.86)&(v>.62)&(up>.10)&(up<.28)&(e>.08))[...,None]; im=np.where(k,im*.45+d*.55,im); k=ss(.70,.80,v)[...,None]; return im*(1-k)+_h(COL['rxs'])*k
COL['colx2']='#FFFFFF'; things.MATS.update({})
def path_(P,n):
    """smooth way with the length along it"""
    Q=np.asarray(spl([tuple(p) for p in P],n)); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); return Q,s/s[-1]
def hide(P,r,r2,k,n=46,m=36,ol=1.,side=(0,1,0),cap=(1,1),v=(0,1),ex=2.,rev=False):
    """a sweep with painted skin: points P, half widths r, half heights r2 at the points"""
    Q,s=path_(P,n); x=np.linspace(0,1,len(P)); t=np.linspace(0,1,n); pc=lambda a:np.maximum(.012,np.asarray(spl([(b,0,0) for b in a],n))[:,0]); G=sw0(Q,pc(r),pc(r2),m=m,side=side,cap=cap,ex=ex) if not rev else sw0(Q[::-1],pc(r)[::-1],pc(r2)[::-1],m=m,side=side,cap=cap[::-1],ex=ex)[::-1]; s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(G,axis=0),axis=2).mean(1))]); s=s/s[-1]; uv=np.stack([np.broadcast_to(np.arange(m)/m+(.5 if rev else 0),(len(s),m)),np.broadcast_to((v[0]+(v[1]-v[0])*np.clip(s,.004,.996))[:,None],(len(s),m))],-1); return (G,k,uv,ol),Q,s
def ik2(a,b,l1,l2,sg=1.):
    """knee between a and b in the plane of the leg; sg 1: bends forward"""
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=min(np.linalg.norm(d),(l1+l2)*.995); u=d/(np.linalg.norm(d)+1e-9); x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-x*x)); n=np.array([-u[2],0,u[0]]); n=n if n[0]*sg>0 else -n; return a+u*x+n*h
def foot(g,T,q,pit=0.,sp=1.,k=1.):
    """three toes with claws and the small one behind; T the ball of the foot, pit: heel up"""
    M=Rm(0,0) ; g.append((blob(T+np.array([-.02,0,.02]),(.30*k,.25*k,.17*k),None,14,20),'rxf',None,.7)); cp,sn=C(pit),S(pit)
    for j,(a,l) in enumerate(((-.48,.40),(0.,.50),(.48,.40))):
        a*=sp; d=np.array([C(a)*cp,S(a),-S(pit)*.3]); A_=T+d*.12*k; B_=A_+d*l*k+np.array([0,0,-.02]); g.append((sweep(np.array([A_,(A_+B_)/2+np.array([0,0,.055*k]),B_-np.array([0,0,.05*k])]),np.array([.155,.140,.112])*k,m=14,side=(0,1,0)),'rxf',None,.6))
        for i in(.38,.62,.84): c=A_+(B_-A_)*i; n=np.array([-d[1],d[0],0]); n/=np.linalg.norm(n); rr=(.155-.045*i)*k; g.append((sweep(np.array([c+n*rr*u+np.array([0,0,.045*k*(1-abs(2*i-1))-.01+rr*1.0*math.sqrt(max(0,1-u*u))]) for u in np.linspace(-.8,.8,7)]),.011*k,m=5),'rxe',None,0.))
        c=B_+np.array([0,0,-.01]); g.append((sweep(np.array([c+d*.02,c+d*.17*k+np.array([0,0,.03*k]),c+d*.33*k-np.array([0,0,.085*k])]),np.array([.082,.062,.008])*k,m=10,side=(0,1,0)),'rxc',None,.5))
    b=T+np.array([-.26,-q*.10,.16])*k; g.append((sweep(np.array([b,b+np.array([-.14,-q*.02,-.06])*k,b+np.array([-.22,-q*.02,-.15])*k]),np.array([.07,.05,.008])*k,m=8),'rxc',None,.4))
INF={}
def reye(h,c,r,q,A,psi):
    """his eye sits at the side of the head: the iris stands between straight ahead and the camera (psi: where the camera is, seen from the head), so that it is never empty"""
    dx,ry,rz=r; x,y,z=c; gy,gz=A['gy'],A['gz']; l=min(1.,max(.02,A['lid'])); ps=max(0.,min(1.9,(psi-A['yaw'])*q)); f=q*(.55*.60+.50*ps)+gy*.38; f=max(-.5,min(1.45,f*q))*q; u=np.array([C(f)*dx,S(f)*ry]); zz=gz*rz*.30
    h.b(c,r,'scl',.6); h.b((x+u[0]*.42,y+u[1]*.42,z+zz),(dx*.69,ry*.69,rz*.74),'iri',.05,None,16,26); e=.80-2.02*l
    for k,(a,o,s) in enumerate(((.20,.32,.21),(-.30,-.26,.11))):
        b=f+a*(1 if ps>.5 else -1)*q*.9; vis=gz*.30+o<e; v=1.07 if vis else .5; h.b((x+C(b)*dx*v,y+S(b)*ry*v,z+zz+o*rz),(dx*s*1.1,ry*s,rz*s),'scl',0.,None,8,12)
    if l>=.27: h.b((x+dx*.10,y,z+rz*(1.02-.98*l)),(dx*1.22,ry*1.16,rz*(.16+1.04*l)),'rxs',.55)
    if l>.8: cx=x+dx*1.34; h.w([(cx-dx*.35,y-ry*.95,z+rz*.02),(cx,y-ry*.45,z-rz*.30),(cx+dx*.03,y,z-rz*.40),(cx,y+ry*.45,z-rz*.30),(cx-dx*.35,y+ry*.95,z+rz*.02)],.022,'nos',.0,m=6); h.w([(x+dx*.9,y+q*ry*.9,z-rz*.06),(x+dx*.1,y+q*ry*1.20,z-rz*.16),(x-dx*.8,y+q*ry*1.0,z-rz*.02)],.022,'nos',.0,m=6)
def rexg(P,pose='stand',ph=0.,A=None):
    A={**dict(jaw=0,yaw=0,pit=0,tilt=0,lid=.05,gy=0,gz=0,brow=0,slope=0,wag=0,br=0,flap=0,bob=0),**(A or {})}; ag=P.get('age',1.); mx=lambda a,b:a+(b-a)*ag; g=[]; w=ph*TAU; br=.022*A['br']; fat=mx(1.16,1.); lg=mx(.60,1.); tl=mx(.50,1.); nk=mx(.55,1.); hs=mx(1.42,1.16)
    def skel(pose,br):
        mv=pose in('walk','run'); z0=2.72*lg+.06; bob=(.07*abs(C(w)) if pose=='walk' else .30*max(0,S(2*w+.6)) if pose=='run' else .02*A['br']); lean=.12 if pose=='run' else 0.
        if pose in('sit','beg'):
            k=mx(.86,1.); T_=[(-3.6*tl,.95,.20),(-2.75*tl,.55,.26),(-1.85*tl,.12,.46)]; B=[(-1.0,0,.92*k),(-.36,0,1.34*k),(.16,0,2.16*k),(.48,0,3.02*k)]; N=[(.72,0,(3.02+.62*nk)*k),(.92,0,(3.02+1.20*nk)*k)]; r=[.05,.17,.34,.66,.98*fat,1.0*fat,.76*fat,.54,.47]; sh=(.66,.62,2.72*k); hc=np.array([1.24,0,(3.02+1.55*nk)*k+.10])
            F=[dict(h=(-.28,q*.66,1.14*k),k=(.86,q*.98,1.34*k),a=(.34,q*1.00,.60*k),t=(.80,q*1.00,.20)) for q in(-1,1)]
        elif pose in('lie','sleep'):
            up=pose=='lie'; T_=[(-4.2*tl,1.7,.14),(-3.5*tl,.95,.20),(-2.5*tl,.25,.34)] if up else [(-1.5*tl,2.9,.14),(-2.9*tl,2.2,.20),(-2.9*tl,.8,.34)]; B=[(-1.35,0,.66),(-.40,0,.98),(.55,0,1.0),(1.35,0,1.02 if up else .84)]; N=[(1.85,0,1.02+.60*nk),(2.10,0,1.02+1.15*nk)] if up else [(1.95,0,.66),(2.45,.05,.60)]; r=[.05,.17,.34,.62,.94*fat,.96*fat,.76*fat,.54,.47]; sh=(1.50,.62,.72); hc=np.array([2.45,0,1.02+1.50*nk]) if up else np.array([2.95,.05,.64]); br*=2.4 if not up else 1
            F=[dict(h=(-.25,q*.72,.92),k=(.86,q*1.10,.92),a=(-.10,q*1.16,.36),t=(.52,q*1.16,.18)) for q in(-1,1)]
        elif pose=='bow':
            T_=[(-2.6*tl,0,z0+2.3),(-2.5*tl,0,z0+1.35),(-1.95*tl,0,z0+.55)]; B=[(-1.05,0,z0+.10),(-.25,0,z0-.06),(.65,0,z0-.62*lg),(1.5,0,z0-1.25*lg)]; N=[(2.15,0,z0-1.22*lg),(2.55,0,z0-.92*lg)]; r=[.05,.17,.34,.62,.94*fat,.94*fat,.74*fat,.53,.47]; sh=(1.65,.60,z0-1.55*lg); hc=np.array([2.95,0,z0-.62*lg])
            F=[dict(h=(-.15,q*.58,z0-.16),t=(.05,q*.74,.20)) for q in(-1,1)]
        else:
            z=z0+bob; T_=[(-4.9*tl,0,z+.62),(-3.85*tl,0,z+.22),(-2.75*tl,0,z-.02)]; B=[(-1.55*mx(.78,1),0,z-.06),(-.35,0,z+.02),(.58,0,z+.20),(1.28,0,z+.66)]; hb=.10*S(2*w+.8) if mv else 0.; N=[(1.72+.10*nk+lean*2,0,z+.66+.62*nk),(1.98+.16*nk+lean*4+hb,0,z+.66+1.22*nk-lean*2)]; r=[.05,.18,.36,.60,.93*fat,.97*fat,.76*fat,.54,.47]; sh=(1.34,.60,z+.34); hc=np.array([2.40+.18*nk+lean*5+hb,0,z+.66+1.60*nk-lean*2.5]); F=[]
            for i,q in enumerate((-1,1)):
                p=w+(0 if i==0 else PI); hp=(-.12,q*.56,z-.10); pit=0.
                if mv:
                    st=.58 if pose=='walk' else .40; cyc=2.3 if pose=='walk' else 4.6; L=cyc*st; u=(p/TAU)%1.
                    if u<st: x=L/2-L*u/st; zf=0.; pit=ss(.65,1.,u/st)*.9
                    else: v=(u-st)/(1-st); x=-L/2+L*v; zf=(.55 if pose=='walk' else .95)*S(PI*v)*lg; pit=.9*(1-v)**2-.35*S(PI*v)
                    t=(.10+x,q*(.60 if pose=='walk' else .52),.20+zf+.10*pit)
                elif pose=='leg' and q==1: t=(-.55,q*1.75,z-.85); pit=.3
                else: t=(.14+(.10 if q>0 else -.10),q*.66,.20)
                F.append(dict(h=hp,t=t,pit=pit))
        return pose in('walk','run'),z0,lean,T_,B,N,r,sh,hc,F,br
    mv,z0,lean,T_,B,N,r,sh,hc,F,br=skel(pose,br)
    if P.get('mix') and P['mix'][0]!=pose:      # on the way from one pose to the next: every joint in between (without it he lay down within one picture)
        m0=skel(P['mix'][0],.022*A['br']); v=P['mix'][1]; v=v*v*(3-2*v); mm=lambda a,b:np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*v
        def full(f): h_,t=np.array(f['h'],float),np.array(f['t'],float); pt_=f.get('pit',0.); a=np.array(f['a'],float) if 'a' in f else t+np.array([-.42*C(pt_*.7)-.05,0,.60*lg+.34*S(max(0,pt_))*lg]); k=np.array(f['k'],float) if 'k' in f else ik2(h_,a,1.22*lg,1.10*lg); return dict(h=h_,k=k,a=a,t=t,pit=pt_)
        T_=[tuple(mm(a,b)) for a,b in zip(m0[3],T_)]; B=[tuple(mm(a,b)) for a,b in zip(m0[4],B)]; N=[tuple(mm(a,b)) for a,b in zip(m0[5],N)]; r=list(mm(m0[6],r)); sh=tuple(mm(m0[7],sh)); hc=mm(m0[8],hc); z0=m0[1]+(z0-m0[1])*v
        F=[dict(h=mm(a['h'],b['h']),k=mm(a['k'],b['k']),a=mm(a['a'],b['a']),t=mm(a['t'],b['t']),pit=a['pit']+(b['pit']-a['pit'])*v) for a,b in zip(map(full,m0[9]),map(full,F))]
    tw=A['wag']; am=.20 if not P.get('wagbig') else .34
    for i,p in enumerate(T_): f=(1,.62,.26)[i]; T_[i]=(p[0],p[1]+(S(tw-(2-i)*.0-f*1.1)*am*3.0*f if pose not in('sleep',) else .05*f*S(tw)),p[2]+.05*f*S(tw*.5+1))
    hc=hc+np.array([0,.16*nk*S(A['yaw']),.10*S(A['pit'])]); N[1]=(N[1][0],.10*S(A['yaw']),N[1][2]); pts=T_+B+N+[tuple(np.array([hc[0]-.20,hc[1],hc[2]-.05]))]; r=[*r,.40]; rb=np.array(r)+np.array([0,0,0,.3,1,1.2,1,.2,0,0])*br; r2=rb*np.array([1,1,1.04,1.08,1.05,1.05,1.05,1.02,1.,1.])
    sk,BP,sv=hide(pts,rb,r2,'rexb',64,40,rev=True); g.append(sk); r_=np.maximum(.012,np.asarray(spl([(b,0,0) for b in rb],64))[:,0]); tan=np.gradient(BP,axis=0); tan/=np.linalg.norm(tan,axis=1,keepdims=True)
    nrm=np.zeros_like(tan); s_=np.array([0,1.,0])
    for i in range(len(tan)-1,-1,-1): s_=s_-tan[i]*(s_@tan[i]); s_/=np.linalg.norm(s_); nrm[i]=np.cross(tan[i],s_)
    for i in range(5,60,2):      # keels along the back
        h_=.045+.075*S(PI*min(1,(i-3)/56))**.8; p=BP[i]+nrm[i]*(r_[i]*1.03); g.append((sweep(np.array([p-nrm[i]*.05-tan[i]*.02,p+nrm[i]*h_*.9-tan[i]*.05,p+nrm[i]*h_*1.9-tan[i]*.12]),np.array([.115,.075,.012])*(h_/.11),np.array([.05,.035,.01])*(h_/.11),m=10,side=tuple(tan[i])),'rxd',None,.45))
    # legs
    for f,q in zip(F,(-1,1)):
        h_,t=np.array(f['h'],float),np.array(f['t'],float); pit=f.get('pit',0.); a=np.array(f['a'],float) if 'a' in f else t+np.array([-.42*C(pit*.7)-.05,0,.60*lg+.34*S(max(0,pit))*lg]); k=np.array(f['k'],float) if 'k' in f else ik2(h_,a,1.22*lg,1.10*lg); k[1]=(h_[1]+a[1])/2+q*.10 if 'k' not in f else k[1]; u0=h_+(k-h_)*-.34
        L_=[u0,h_+(k-h_)*-.02,h_+(k-h_)*.45+np.array([-.05,q*.10,0]),k+(h_-k)*.06,k+(a-k)*.45+np.array([-.06,0,0]),a,(a+t)/2+np.array([.02,0,0]),t+np.array([-.05,0,.05])]; lf=mx(1.12,1.); rr=np.array([.24,.62,.62,.40,.29,.205,.175,.20])*lf; g.append(hide(L_,np.array([.16,.40,.44,.32,.26,.19,.165,.20])*lf,rr,'rxl',40,26,.9)[0]); foot(g,t,q,max(0,pit)*.5,1.,mx(1.02,1.))
        for j in range(3): c=k+(h_-k)*.03+np.array([.30-.02*j,0,.10-.10*j]); 
    # arms, far too small
    wv=.10*S(tw*.7); ar=mx(1.12,1.)
    for q in(-1,1):
        s_=np.array([sh[0],q*sh[1]*mx(1.08,1),sh[2]]); el=s_+np.array([-.02,q*.20,-.40])*ar; hd_=el+np.array([.44,-q*.06,.02+wv*q+(.34 if pose=='beg' else 0)])*ar; g.append(hide([s_-np.array([.10,q*.12,-.12]),s_,el,(el+hd_)/2,hd_],np.array([.20,.19,.135,.12,.105])*ar,np.array([.22,.20,.145,.125,.105])*ar,'rxl',20,16,.7)[0]); g.append((blob(hd_+np.array([.04,0,-.01]),(.12*ar,.10*ar,.11*ar),None,10,14),'rxf',None,.5))
        for d in(-1,1): c=hd_+np.array([.10,d*.055,-.02])*ar; e=c+np.array([.15,d*.05,-.05])*ar; g+=[(sweep(np.array([c,(c+e)/2+np.array([0,0,.02]),e]),np.array([.052,.048,.042])*ar,m=10),'rxf',None,.45),(sweep(np.array([e,e+np.array([.08,d*.01,-.02])*ar,e+np.array([.13,d*.01,-.10])*ar]),np.array([.036,.027,.005])*ar,m=8),'rxc',None,.35)]
    # collar: leather with stitches, buckle, ring, the bone
    if P.get('col',1):
        i=int(64*(.805 if pose not in('sit','beg') else .80)) if ag>.5 else 53; i=min(58,i); m_=BP[i]; d_=tan[i]; wd=mx(.15,.17); rr=r_[i]*1.10; G=sw0(np.array([m_-d_*wd,m_-d_*wd*.8,m_,m_+d_*wd*.8,m_+d_*wd]),np.array([.95,1.,1.02,1.,.95])*rr,m=44,side=(0,1,0),cap=(.05,.05)); n=len(G); uv=np.stack([np.broadcast_to(np.arange(44)/44,(n,44)),np.broadcast_to(np.concatenate([np.zeros(5),[.02,.1,.5,.9,.98],np.ones(5)])[:,None],(n,44))],-1); g.append((G,'colx2',uv,.8))
        fr=np.cross([0,1,0],d_); fr=-fr if fr[2]>0 and abs(fr[2])>abs(fr[0]) else fr; fr=fr if fr[0]>0 or fr[2]<0 else -fr; fr/=np.linalg.norm(fr); sd=np.array([0,1.,0]); an=.95; bk=m_+fr*rr*C(an)*1.03-sd*rr*S(an)*1.03; tg=fr*S(an)*1.+sd*C(an); tg/=np.linalg.norm(tg); Q_=[bk+tg*a*.15+d_*b*wd*1.25 for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1),(1,-1))]; g+=[(sweep(np.array(Q_),.030,m=8),'brass',None,.35),(sweep(np.array([bk-tg*.15,bk+tg*.16]),.022,m=6),'brass',None,.2)]
        for a_ in np.linspace(-2.6,2.6,11):
            if abs(a_+an)>.35 and abs(a_)>.3: c=m_+(fr*C(a_)+sd*S(a_))*rr*1.03; g.append((blob(c,(.045,.045,.045),None,6,10),'brass',None,.15))
        c=m_+fr*rr*1.06; sw=.10*S(tw*.6+.4); dn=np.array([0,sw,-1.]); dn/=np.linalg.norm(dn); t=np.linspace(0,TAU,15); g.append((sweep(np.array([c+dn*.10+np.array([fr[0]*.4*0,1,0])*np.sin(a)*.085+dn*np.cos(a)*.085 for a in t]),.020,m=6),'brass',None,.25)); k=mx(.34,.30); ct=c+dn*(.20+k*.55)+fr*.05; sz=np.cross(dn,fr); sz=sz/np.linalg.norm(sz); R_=[]
        bo=lambda a:(.58+.42*abs(C(a))**.7,.34+.30*(abs(C(a))>.62)*abs(S(2*a))**.5)      # outline of a bone
        out=[]; 
        for a in np.linspace(0,TAU,40,endpoint=False): x,y=C(a),S(a); X=(.62+.30*abs(y)**.6)*np.sign(x)*abs(x)**.55 if abs(x)>1e-6 else 0.; Y=.30*np.sign(y)*abs(y)**.6*(1+.62*ss(.42,.95,abs(X))); out.append((X,Y))
        out=np.array(out); L2=[(.002,-.5),(.92,-.5),(1.,-.25),(1.,.25),(.92,.5),(.002,.5)]; G=np.stack([np.array([ct+sz*o[0]*f*k*1.25+dn*o[1]*f*k*1.25+fr*y*.07 for o in out]) for f,y in L2]); uv=np.stack([np.stack([.5-(out[:,0]*f)*.50,.5-out[:,1]*f*.50],-1) for f,y in L2]); g.append((G,'colz',uv,.6))
    # ------------------------------------------------ the head
    h=Hd(hc,hs,A['yaw'],A['pit'],A['tilt']); j=A['jaw']; to=P.get('tong',0.); j=max(j,.20*to); mz=mx(.62,1.)      # the muzzle of a puppy is short
    X=lambda x:x if x<.3 else .3+(x-.3)*mz
    st=[(-.66,.10,.36,.34),(-.34,.18,.57,.58),(.08,.20,.62,.66),(.44,.11,.55,.56),(.80,.055,.475,.470),(1.10,.040,.455,.430),(1.36,.015,.40,.375),(1.52,-.02,.25,.25)]; sx=[s[0] for s in st]; wd_=lambda x:float(np.interp(x,sx,[s[2] for s in st])); hl=lambda x:float(np.interp(x,sx,[s[1]-.80*s[3] for s in st])); tp=lambda x:float(np.interp(x,sx,[s[1]+s[3] for s in st]))
    Hg,_,_=hide([(X(a),0,b) for a,b,_,_ in st],[c for *_,c,_ in st],[d for *_,d in st],'rxh',40,40,1.,ex=2.35,cap=(1,.35)); G=h.q(Hg[0].reshape(-1,3)).reshape(Hg[0].shape); g.append((G,'rxh',Hg[2],1.))
    a=.03+.60*j; hx,hz=-.22,-.36; J=lambda x,z,y=0.:(hx+x*C(a)+z*S(a),y,hz-x*S(a)+z*C(a))
    # inside of the mouth, tongue, lower jaw
    if j>.04:
        h.w([J(.20,.12),(.30,0,-.30-.12*j),(X(.9),0,-.30-.22*j)],[.34,.36,.30],'rxm',.2,[.12+.10*j,.12+.26*j,.06+.10*j],20); h.b((.12,0,-.34-.10*j),(.16,.22,.05+.20*j),'rxk',0.)
        if to>.05: y_=.20*to; sg=.10*S(tw*.9); e=J(1.10*mz+.30,.13); h.w([J(.45,.06),J(.90*mz+.1,.13,y_*.6),(e[0]+.08,y_+.10,e[2]),(e[0]+.09,y_+.20+sg*.3,e[2]-.30*to),(e[0]+.02,y_+.22+sg,e[2]-.66*to)],[.22,.24,.23,.22,.14],'rxg',.6,[.05,.045,.045,.045,.035],18); h.w([J(.6,.125,.05),J(.90*mz+.1,.18,y_*.6),(e[0]+.13,y_+.11,e[2]+.03),(e[0]+.14,y_+.20+sg*.3,e[2]-.28*to)],[.012,.014,.014,.006],'rxm',0.,m=5)
        else: h.w([J(.45,.05),J(.90*mz+.05,.10),J(1.25*mz+.10,.08)],[.22,.23,.14],'rxg',.45,[.05,.05,.04],18)
    lj=[J(-.14,.06),J(.24,-.10),J(.70*mz+.1,-.13),J(1.15*mz+.12,-.09),J(1.50*mz+.13,-.02)]; Jg,_,_=hide(lj,[.30,.50,.43,.375,.21],[.24,.27,.205,.160,.10],'rxj',26,30,.9); g.append((h.q(Jg[0].reshape(-1,3)).reshape(Jg[0].shape),'rxj',Jg[2],.9))
    # teeth: above always a few to be seen, below when the mouth opens
    for q in(-1,1):
        for i in range(7):
            x=.50+i*.150; yy=wd_(x)*.74; zz=hl(x)+.04; L=(.13 if i%2 else .19)*(1.25 if i in(4,) else 1.)*mx(.8,1.); h.w([(X(x),q*yy,zz+.03),(X(x)-.005,q*(yy+.012),zz-L*.5),(X(x)-.03,q*(yy-.005),zz-L)],[.052,.040,.006],'rxt',.45,[.046,.034,.006],10)
        if j>.10:
            for i in range(6): x=(.42+i*.17)*mz+.08; yy=np.interp(x/max(mz,.01),[.4,.9,1.3,1.5],[.42,.37,.32,.18]); b=J(x,.06,q*yy); t_=J(x-.01,.06+.14,q*yy*1.0); h.w([b,t_],[.042,.006],'rxt',.35,m=8)
    # lips, nose, brows, eyes
    xs=[.16,.50,.85,1.15,1.38]; lp=[(X(x),wd_(x)*.755,hl(x)+.015+(.05 if x<.3 else 0)) for x in xs]; h.w([(x,-y,z) for x,y,z in lp]+[(X(1.545),0,hl(1.52)-.0)]+[(x,y,z) for x,y,z in lp[::-1]],.030,'rxe',.0,m=6)
    h.b((X(1.34),0,.045),(.40*mz**.5,.395,.345),'rxp',.0,None,24,36); h.g[-1]=(h.g[-1][0],'rxp',np.stack([np.broadcast_to(np.arange(36)/36,(24,36)),np.broadcast_to(np.linspace(.01,.99,24)[:,None],(24,36))],-1),.0)      # the soft end of the nose
    for q in(-1,1):
        h.b((X(1.34)+.285*mz**.5,q*.175,.225),(.085,.095,.075),'rxs2',.5); h.b((X(1.34)+.345*mz**.5,q*.185,.235),(.045,.052,.038),'rxn',0.,None,8,12)
        for i in range(3): h.b((X(.74+.17*i),q*(.19+.02*i),tp(.74+.17*i)-.025),(.060,.055,.040),'rxd',.25,None,8,12)
        ez=mx(.44,.46); er=mx(1.20,1.); reye(h,(.36,q*mx(.395,.40),ez),(.20*er,.245*er,.315*er),q,A,P.get('psi',0.))
        s_=A['slope']; zb=ez+.345*er+.08*A['brow']; h.w([(.06,q*.56,zb-.13+.10*s_),(.30,q*.47,zb+.02+.02*s_),(.56,q*.27,zb-.03-.16*min(s_,0)*-1+.10*max(s_,0))],[.07,.095,.045],'rxd',.55,[.05,.070,.035],12)
        h.b((.62,q*wd_(.62)*.97,-.02),(.10,.04,.065),'drk',0.)
        h.b((-.30,q*.565,.06),(.06,.03,.10),'rxe',.2,None,10,14); h.b((-.30,q*.585,.06),(.03,.02,.055),'rxn',0.,None,8,12)      # the ear of a lizard: a small hole
        for i in range(3): h.b((-.46-.06*i,q*(.38-.06*i),.42-.18*i),(.055,.05,.045),'rxd',.25,None,8,12)
    for f_ in P.get('wear',()): f_(h,g,P,dict(BP=BP,r=r_,hc=hc,pose=pose))
    ro=P.get('roll',0.)
    if ro:
        zc=z0+.1 if pose not in('sit','beg','lie','sleep') else 1.0; lf=1.05-zc+.25*abs(S(ro)); M_=np.array([[1,0,0],[0,C(ro),-S(ro)],[0,S(ro),C(ro)]]); f_=lambda G:(np.asarray(G)-[0,0,zc])@M_.T+[0,0,zc+lf*min(1,abs(S(ro/2))*1.5)]; g=[(f_(a[0]),*a[1:]) for a in g]; h.g=[(f_(a[0]),*a[1:]) for a in h.g]
    INF[P.get('key_','rex')]=(h,J(.95*mz+.20,.14),j); INF[P.get('key_','rex'),'b']=(BP,r_)
    return g+h.g
RNK={'sit':(1.5,4.9),'beg':(1.5,4.9),'lie':(2.5,2.6),'sleep':(3.,.7),'bow':(3.,2.2),'*':(2.7,5.0)}; RNP={'sit':(1.3,3.8),'beg':(1.3,3.8),'lie':(2.5,1.9),'sleep':(3.,.7),'bow':(3.,1.2),'*':(2.5,3.2)}
_mk,_mp=act('rex',rexg,RNK),act('rex',rexg,RNP)
def jaws(key):
    """matrix of the middle of his bite"""
    return INF.get(key)
def rex_(who='rex',at=(0,0),r=0.,age=1.,key=None,col=1,tong=0.,bite=(),wear=(),wagbig=0,roll=0.,**kw):
    k=key or f'rex_{int(age*10)}'; D_=PAL[k]=dict(PAL['rex'],age=age,col=col,wear=tuple(wear),tong=0.,key_=k,wagbig=wagbig); f=(_mk if age>.5 else _mp)(k,at,r,**kw)
    def psi_(q,t):
        import toon
        cam=toon.CAM[0]
        if cam is None: return 0.
        p=at(q) if callable(at) else at; rr=r(q) if callable(r) else r; to=kw.get('to')
        if to: a=p; p=(p[0]+(to[0]-p[0])*q,p[1]+(to[1]-p[1])*q); rr=math.atan2(to[1]-a[1],to[0]-a[0]) if rr in(0.,0,None) else rr
        k_=kw.get('s',1.)*2.; x,y=p[0]+k_*C(rr or 0.),p[1]+k_*S(rr or 0.); return ((math.atan2(float(cam[1])-y,float(cam[0])-x)-(rr or 0.)+PI)%(2*PI))-PI
    def g(T,sh,u,q,t):
        D_['psi']=psi_(q,t)
        ps=kw.get('pose'); D_['mix']=None
        if isinstance(ps,list):
            dq=.36/max(.4,sh['t1']-sh['t0']); w=[i for i in range(1,len(ps)) if ps[i][0]-dq/2<=q<ps[i][0]+dq/2]
            if w: i=w[-1]; v=(q-ps[i][0])/dq+.5; D_['mix']=(ps[i-1][1],v) if q>=ps[i][0] else (ps[i][1],1-v)
        D_['tong']=tong(q) if callable(tong) else tong; D_['roll']=roll(q) if callable(roll) else roll; f(T,sh,u,q,t)
        if k in T.P.t.at and bite:
            M,s=T.P.t.at[k]; h,m,j=INF[k]
            for b in (bite(q) if callable(bite) else bite): n,sc,d,e=(*b,(0,0,0),(0,0,0))[:4] if len(b)<4 else b; p=h.q([(m[0]+d[0],d[1],m[2]+d[2])])[0]; W=M@Matrix.Diagonal((s,s,s,1))@Matrix.Translation(Vector(p))@Matrix([[*r_,0] for r_ in h.R]+[[0,0,0,1]]); l_=W.to_translation(); T.P.t.put(n,Matrix.Translation(l_)@M.to_3x3().to_4x4()@Matrix([[*r_,0] for r_ in h.R]+[[0,0,0,1]])@Matrix.Rotation(e[2],4,'Z')@Matrix.Rotation(e[1],4,'Y')@Matrix.Rotation(e[0],4,'X'),sc)
    for a in('afloat','kind','head','k'): setattr(g,a,getattr(f,a))
    return g
__all__=['rex_','rexg','INF']
