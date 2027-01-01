"""Materials for everything that is drawn live: a tile (1024 x 1024, closes on all sides) that the renderer lays on a thing from three sides, in the thing's own measure.
RGB multiplies the thing's colour (128 = unchanged), A is the height (relief). Made once, kept in engine/tex/.
things.MATS[key]=(tile,size of one tile in units,relief,gloss 0..1,strength of the shine,wear of the edges,turn)   turn=1: the grain runs upwards"""
import os,math,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/tex/'; N=1024
def noise(beta=2.,seed=1,ax=1.,ay=1.,lo=1,hi=400):
    """cloudy noise that closes; beta: the higher the softer; ax ay stretch it"""
    r=np.random.default_rng(seed); f=np.fft.fftfreq(N)*N; X,Y=np.meshgrid(f,f); k=np.hypot(X*ax,Y*ay); k[0,0]=1; A=np.where((k>=lo)&(k<=hi),k**(-beta/2),0); z=np.real(np.fft.ifft2(A*np.exp(2j*np.pi*r.random((N,N))))); z-=z.mean(); return z/(z.std()+1e-9)
def cells(n,seed=1,jit=.9,ax=1.,warp=0.):
    """n x n cells: distance to the nearest and the second nearest middle, number of the cell"""
    r=np.random.default_rng(seed); g=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).astype(float); g[1::2,:,0]+=.5; P=g+.5+(r.random((n,n,2))-.5)*jit; y,x=np.mgrid[0:N,0:N]/N*n
    if warp: x=x+warp*noise(3.,seed+5); y=y+warp*noise(3.,seed+6)
    ix,iy=np.floor(x).astype(int),np.floor(y).astype(int); D=np.full((N,N,2),9.); W=np.zeros((N,N),int)
    for dy in range(-2,3):
        for dx in range(-2,3):
            j,i=(iy+dy)%n,(ix+dx)%n; q=P[j,i]; d=np.hypot((x-(q[...,0]+(ix+dx-i)))*ax,y-(q[...,1]+(iy+dy-j))); new=d<D[...,0]; D[...,1]=np.where(new,D[...,0],np.minimum(D[...,1],d)); W=np.where(new,j*n+i,W); D[...,0]=np.minimum(D[...,0],d)
    return D[...,0],D[...,1],W
S=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def scratches(n,seed,L=(.02,.16),w=1.2):
    import cv2
    r=np.random.default_rng(seed); im=np.zeros((N*3,N*3),np.uint8)
    for _ in range(n):
        x,y=r.uniform(N,2*N,2); a=r.normal(0,.5)+(0 if r.random()<.6 else 1.5); l=r.uniform(*L)*N; q=[(int(x+dx),int(y+dy),int(x+l*math.cos(a)+dx),int(y+l*math.sin(a)+dy)) for dx in(-N,0,N) for dy in(-N,0,N)]; v=int(r.uniform(90,255)); [cv2.line(im,(a_,b),(c,d),v,1,cv2.LINE_AA) for a_,b,c,d in q]
    return im[N:2*N,N:2*N]/255.
def put(rgb,h): rgb=np.clip(rgb,0,1); h=np.clip(h,0,1); a=np.zeros((N,N,4),'u1'); a[...,0]=rgb[...,2]*255; a[...,1]=rgb[...,1]*255; a[...,2]=rgb[...,0]*255; a[...,3]=h*255; return a
g3=lambda z:np.repeat(np.asarray(z)[...,None],3,2); tint=lambda z,c:g3(z)*np.array(c)
def paint():
    """painted metal or wood: nearly even, a few clouds, small chips, thin scratches"""
    a,b=noise(2.6,1,lo=2),noise(1.,2,lo=60); s=scratches(70,3); chip=S(2.2,2.7,noise(2.2,4,lo=14)); z=.50+.016*a+.010*b+.10*s; c=g3(z); c=c*(1-chip[...,None])+np.array([.36,.33,.31])*chip[...,None]; return put(c,.5+.05*b-.25*s-.35*chip)
def gloss():
    """lacquer: smooth, only the faintest clouds"""
    a=noise(2.8,301,lo=1,hi=12); return put(g3(.50+.010*a),np.full((N,N),.5)+.02*noise(2.,302,lo=3,hi=40))
def worn():
    """old paint: clouds, drops of rust, many scratches"""
    a=noise(2.4,11,lo=2); s=scratches(190,13,(.01,.10)); r=S(1.35,2.0,noise(2.3,14,lo=6)); d=S(.9,1.35,noise(2.3,14,lo=6))*(1-r); c=g3(.49+.035*a+.11*s-.06*d); rc=tint(.40+.05*noise(1.6,15,lo=20),(1.15,.66,.38)); c=c*(1-r[...,None])+rc*r[...,None]; return put(c,.55-.22*s-.30*r+.04*noise(1.2,16,lo=40))
def rust(): a,b=noise(2.2,21,lo=3),noise(1.3,22,lo=30); return put(tint(.44+.07*a,(1.16,.80,.56))+g3(.03*b),.5+.14*b+.06*a)
def steel():
    """brushed"""
    a=noise(1.6,31,ax=.05,ay=1.,lo=3,hi=600); s=scratches(50,33,(.05,.3)); return put(g3(.50+.030*a+.07*s+.015*noise(2.6,34,lo=2)),.5+.07*a-.15*s)
def cast(): b=noise(1.2,41,lo=40); return put(g3(.50+.02*noise(2.4,42,lo=3)+.02*b),.5+.16*b)
def wood():
    """grain along x"""
    y,x=np.mgrid[0:N,0:N]/N; w=noise(3.2,51,ax=1.6,ay=.5,lo=1,hi=30); g=np.sin(2*np.pi*(y*9+.55*w)); f=noise(1.5,52,ax=.045,ay=1.,lo=6,hi=700); z=.50+.055*g+.045*f+.03*noise(2.6,53,ax=.3,lo=2); return put(np.stack([z*1.04,z*.985,z*.93],-1),.5+.14*g+.13*f)
def plank(n=5):
    """boards with joints, nails and a tone of their own"""
    b=wood().astype(float)/255; y,x=np.mgrid[0:N,0:N]/N; r=np.random.default_rng(6); i=np.floor(y*n).astype(int); u=y*n-i; off=r.random(n)[i]; X=(x+off)%1; gap=np.minimum(u,1-u); e=np.minimum(X,1-X); j=np.maximum(1-S(.012,.035,gap),1-S(.002,.006,e)); t=r.uniform(.86,1.12,n)[i]; c=b[...,[2,1,0]]; sh=(np.arange(n)*197)[i]; c=np.take_along_axis(c,((np.arange(N)[None]+sh)%N)[...,None].repeat(3,2),1)*t[...,None]; nail=np.zeros((N,N))
    for q in(.22,.78): nail=np.maximum(nail,1-S(.006,.009,np.hypot(e-.022,(u-q)/n)))
    c=c*(1-.62*j[...,None])*(1-.55*nail[...,None]); return put(c,b[...,3]*.5+.35-.55*j-.25*nail)
def brick(nx=5,ny=12):
    y,x=np.mgrid[0:N,0:N]/N; w=.0016*noise(2.2,61,lo=6); y2=y*ny+w*ny; i=np.floor(y2).astype(int)%ny; X=x*nx+.5*(i%2)+w*nx; k=np.floor(X).astype(int)%nx; u,v=X-np.floor(X),y2-np.floor(y2); d=np.minimum(np.minimum(u,1-u)*ny/nx,np.minimum(v,1-v)); m=1-S(.05,.11,d); r=np.random.default_rng(7); t=r.uniform(.80,1.16,(ny,nx))[i,k]; h_=r.uniform(-.04,.05,(ny,nx))[i,k]; a=noise(1.7,62,lo=12); c=np.stack([(.50+h_)*t,.49*t,(.48-h_)*t],-1)+g3(.035*a); mo=tint(.74+.04*a,(1.02,1.0,.96)); return put(c*(1-m[...,None])+mo*m[...,None],.62+.10*a-.42*m)
def stone(n=6):
    d1,d2,w=cells(n,71,.95,warp=.06); m=1-S(.03,.10,d2-d1); r=np.random.default_rng(8); t=r.uniform(.82,1.14,n*n)[w]; a=noise(1.9,72,lo=5); return put(g3((.5*t+.045*a)*(1-.45*m)),.62+.12*a-.5*m)
def plaster(): a,b=noise(2.4,81,lo=3),noise(1.3,82,lo=30); return put(g3(.50+.016*a+.012*b),.5+.12*b+.05*a)
def concrete(): a,b=noise(2.1,91,lo=3),noise(.9,92,lo=50); p=S(2.3,2.7,noise(1.4,93,lo=40)); return put(g3(.50+.035*a+.025*b-.14*p),.55+.10*b-.4*p)
def cloth(n=92):
    y,x=np.mgrid[0:N,0:N]/N*n; a=np.sin(np.pi*x)**2; b=np.sin(np.pi*y)**2; o=((np.floor(x)+np.floor(y))%2); h=np.where(o>0,a*.55+.45*b**.5*.6,b*.55+.45*a**.5*.6); return put(g3(.46+.085*h+.018*noise(2.3,101,lo=3)),h)
def leather(): d1,d2,w=cells(46,111,.9); m=S(.0,.22,d2-d1); a=noise(2.3,112,lo=2); return put(g3(.44+.07*m+.03*a),.25+.6*m)
def rubber(): b=noise(.8,121,lo=90); return put(g3(.50+.018*b+.02*noise(2.4,122,lo=3)),.5+.10*b)
def plastic(): b=noise(1.4,131,lo=26,hi=160); return put(g3(.50+.006*b+.05*scratches(26,132)),.5+.06*b)
def card():
    """corrugated cardboard"""
    y,x=np.mgrid[0:N,0:N]/N; f=noise(1.3,141,ax=.10,lo=10); c=np.sin(2*np.pi*x*40); return put(np.stack([.50+.022*f+.014*c,.495+.022*f+.014*c,.485+.022*f+.014*c],-1)+g3(.018*noise(2.4,142,lo=3)),.5+.10*c+.05*f)
def bone():
    """old bone: brown in the hollows, pores, fine cracks"""
    a,b=noise(2.5,151,lo=2),noise(1.5,152,lo=14); d1,d2,_=cells(9,153,1.,warp=.10); cr=(1-S(.0,.016,d2-d1))*S(-.3,.9,noise(2.4,154,lo=3)); p=S(1.9,2.4,noise(1.1,155,lo=45)); z=.52+.035*a+.02*b; st=S(.2,1.8,a)[...,None]; c=np.stack([z,z*.985,z*.955],-1); c=c*(1-.20*st)+np.array([.47,.40,.31])*.20*st; return put(c*(1-.50*cr[...,None])*(1-.28*p[...,None]),.6+.10*b-.45*cr-.35*p)
def scale(n=26):
    """the skin of a big lizard: round plates, small ones between them"""
    d1,d2,w=cells(n,161,.55); e=d2-d1; h=S(.0,.34,e); r=np.random.default_rng(9); t=r.uniform(.955,1.045,n*n)[w]; return put(g3((.455+.055*h)*t),.15+.75*h**.7)
def scale2(n=15):
    """bigger plates for the back and the tail"""
    d1,d2,w=cells(n,171,.5,ax=.8); e=d2-d1; h=S(.0,.30,e); t=np.random.default_rng(10).uniform(.94,1.05,n*n)[w]; return put(g3((.445+.065*h)*t),.15+.75*h**.7)
def grain(): a=noise(1.1,181,lo=70); return put(g3(.5+.05*a),.5+.12*a)
def marble():
    a=noise(2.6,191,lo=2); v=np.abs(noise(2.4,192,lo=2)+.5*a); k=1-S(.0,.10,v); return put(g3(.505+.012*a)*(1-.16*k[...,None]),np.full((N,N),.5))
def velvet(): a=noise(1.2,201,lo=40); return put(g3(.49+.03*a+.02*noise(2.5,202,lo=2)),.5+.05*a)
def terr():
    """tiles on a roof, rows of half rounds"""
    ny,nx=8,8; y,x=np.mgrid[0:N,0:N]/N; i=np.floor(y*ny).astype(int); v=y*ny-i; X=x*nx+.5*(i%2); k=np.floor(X).astype(int)%nx; u=X-np.floor(X)-.5; edge=.30+.55*np.sqrt(np.clip(1-(2*u)**2,0,1)); r=np.random.default_rng(11); t=r.uniform(.84,1.12,(ny,nx))[i%ny,k]; d=np.abs(v-edge); ln=1-S(.02,.07,d); lo=v>edge; return put(g3((.5*t-.06*lo+.03*noise(1.8,212,lo=10))*(1-.5*ln)),np.where(lo,.35,.75)-.3*ln)
def get(k):
    os.makedirs(H,exist_ok=True); p=H+f'tile_{k}.npy'
    if not os.path.exists(p): a=globals()[k](); np.save(p+f'.{os.getpid()}.npy',a); os.replace(p+f'.{os.getpid()}.npy',p)
    return np.load(p)
ALL='paint worn rust steel cast wood plank brick stone plaster concrete cloth leather rubber plastic card bone scale scale2 grain marble velvet terr'.split()
if __name__=='__main__':
    import sys,time; from PIL import Image
    W=Image.new('RGB',(6*256,4*256*2//2*1)); t0=time.time()
    for i,k in enumerate(ALL): a=get(k); W.paste(Image.fromarray(np.concatenate([a[::4,::4,[2,1,0]][:, :128],np.repeat(a[::4,::4,3:],3,2)[:,128:]],1)),(i%6*256,i//6*256))
    W.save(sys.argv[1]); print('tiles',round(time.time()-t0),'s')
