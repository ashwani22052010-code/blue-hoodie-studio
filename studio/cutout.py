"""People without a background, for thumbnails: FILM=blink python studio/cutout.py <out folder> [k/n]. Every pose is drawn once before white and once before black; what differs is air. PNG with alpha."""
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import film; from cine import *; from ep import *; import fast; from PIL import Image as PI; import numpy as np
A=lambda **k:dict(k,_arms=1); W_=int(os.environ.get('PX','2400')); Z=60.; O='open'
# name: (feeling, pose, turn, where he looks, camera: middle z, height of the picture)
POSES=dict(
 shocked=('shocked',A(aL=(-1.75,-1.0,7.0),aR=(1.75,-1.0,7.0),kL=O,kR=O,cp=-.06),.0,(0,-20,7.4),4.7,10.6),
 amazed=('amazed',A(aL=(-1.95,-.8,6.4),aR=(1.95,-.8,6.4),kL=O,kR=O,cp=-.08),.0,(0,-20,8.5),4.7,10.6),
 pointing=('joy.9 loud',A(aR=(2.1,-1.1,6.8),kR='point',dR=(1,-.35,.25),aL=(-1.2,-.35,4.3),kL='fist',ct=-.10),.12,(1,-20,7.2),4.7,10.6),
 pointup=('smirk',A(aR=(1.35,-1.1,7.3),kR='point',dR=(.05,-.15,1),aL=(-1.15,-.4,4.3),kL='fist'),-.10,(0,-20,7.4),4.7,10.6),
 scared=('panicked',A(aL=(-.95,-1.35,6.6),aR=(.95,-1.35,6.6),kL=O,kR=O,cp=.06),.0,(0,-20,7.2),4.7,10.6),
 confused=('confused',A(aL=(-1.75,-1.1,5.4),aR=(1.75,-1.1,5.4),kL=O,kR=O,dL=(-.7,-.6,.35),dR=(.7,-.6,.35),hl=.14),.0,(0,-20,7.4),4.7,10.6),
 crying=('sad.8 tears love.3',A(aL=(-1.2,-.3,3.9),aR=(1.2,-.3,3.9),cp=.06,hp=.04),.0,(0,-20,6.6),4.7,10.6),
 waving=('joy.9 love.3 loud',A(aR=(2.0,-1.0,7.2),kR=O,dR=(.10,-.1,1),aL=(-1.15,-.4,4.3),kL='fist',hl=-.08,cp=-.05),.05,(0,-20,7.4),4.7,10.6),
 friend=('joy.5 love.5',A(aR=(1.75,-1.15,6.9),kR=O,dR=(.10,-.1,1),aL=(-1.2,-.3,3.9),kL='relax',hl=.10,cp=-.04),.08,(0,-20,7.4),4.7,10.6),
 cool=('cocky',A(aL=(-.95,-.55,3.9),aR=(.95,-.55,3.9),kL='pocket',kR='pocket',cp=-.06,hl=.08),-.15,(1,-20,7.4),4.7,10.6),
 running=('joy.9 loud',A(aL=(-1.1,-1.5,5.6),aR=(1.2,.9,4.6),kL='fist',kR='fist',cp=.24,hp=-.18,fL=(-.4,1.3,1.0),fR=(.4,-1.4,.4),uL=.55,uR=-.3,pz=.1),.62,(6,-18,7.4),4.6,11.0))
WHO=os.environ.get('WHO','boy')      # WHO=ada FACE='smile' : one portrait of somebody else
if os.environ.get('FACE'): POSES={WHO:(os.environ['FACE'],A(cp=-.02,hl=.05),.12,(1,-20,7.0),6.9,5.4)}
out=sys.argv[1]; k,n=map(int,(sys.argv[2] if len(sys.argv)>2 else '0/1').split('/')); os.makedirs(out,exist_ok=True); L=[x for x in POSES.items() if x[0] in os.environ.get('ONLY',x[0]).split(',')][k::n]      # ONLY=waving,cool : just these poses
S_=[]
for i,(nm,(f,p,rot,look,cz,h)) in enumerate(L): S_.append(dict(set='dune',mood='day',cam=('abs',),lib=1,life=1,line=None,i=i,t0=0.,t1=2.,su='x%d'%i,alone=1,cast={WHO:dict(P((0,0),rot,f,z=Z,noblob=1,look=(look[0],look[1],look[2]+Z),p=p,steady=1))}))
E_=Ep(S_,{},''); D=34.; E_.C={i:dict(p=[(0,-D,Z+cz+.2)]*3,t=[(0,0,Z+cz)]*2,l=[36*D/h]*2,fs=8.,roll=0.) for i,(_,(_,_,_,_,cz,h)) in enumerate(L)}; Stage.qs=lambda T,s:[.5]; T=Stage(E_,'dune'); R=fast.Fast(T,W_,W_)
for c,v in(('w',255),('b',0)): PI.new('RGB',(W_,W_),(v,v,v)).save(f'/tmp/co{os.getpid()}{c}.png')
for s,(nm,_) in zip(S_,L):
    F=[]
    for c in 'wb': R.shot(s,[f'/tmp/co{os.getpid()}{c}.png']); F.append(R.frame(s,1.2).astype('f4'))
    a=1-np.clip((F[0]-F[1]).max(2),0,255)/255; lo,hi=float(np.percentile(a,1)),float(a.max()); a=np.clip((a-lo-.02)/max(1e-3,hi-lo-.04),0,1); rgb=np.where(a[...,None]>.004,F[1]/np.maximum(a[...,None],.004),0); I=PI.fromarray(np.dstack([np.clip(rgb,0,255),a*255]).astype('u1'),'RGBA'); b=PI.fromarray(((a>.05)*255).astype('u1')).getbbox(); print('CUT',nm,b,round(lo,3),round(hi,3),flush=True); m=40; I.crop((max(0,b[0]-m),max(0,b[1]-m),min(W_,b[2]+m),min(W_,b[3]+m))).save(f'{out}/{nm}.png')
sys.stdout.flush(); os._exit(0)
