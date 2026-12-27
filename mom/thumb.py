"""the picture for YouTube: python mom/thumb.py out.jpg [1|2]   (FILM=mom)"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../studio']
from people_here import *; from ep import *; import fast,post; from PIL import Image as PI,ImageDraw,ImageFont,ImageFilter,ImageEnhance
n=int(sys.argv[2]) if len(sys.argv)>2 else 1; W_,H_=1920,1080
if n==1:
    st,mood='jungle','day'; cam=((-.2,-12.2,5.6),(.7,-3.0,5.7),25)
    cast={'mother':P((-4.3,-5.6),.55,'furious',look=(-.5,-6.4,6.2),p=dict(mo=.95,mw=.30,cp=.10,aL=(-1.12,-.35,4.25),kL='fist',dL=(.8,.2,-.4),eL=(-1,.5,.2),aR=(1.35,-1.75,5.9),kR='point',dR=(.35,-1,.02),_arms=1)),'boyk':P((1.6,-6.2),-.25,'terror',look=(.4,-12,5.4),p=dict(aL=(-1.35,-1.0,6.6),aR=(1.35,-1.0,6.6),kL='open',kR='open',dL=(-.2,-.3,1),dR=(.2,-.3,1),_arms=1))}
    fx_=[drops((8.3,-1.5)),still('tigroar',(7.6,.6),-2.15,.2,1.5),still('parrot',(-.8,6.0),-1.9,4.0,1.6)]
else:
    st,mood='lantern','night'; cam=((-6.0,-4.6,6.5),(2.0,-6.2,6.5),36)
    cast={'motherb':ml('sad',p=HM_ if 0 else {}),'boy':bl('crying')}; fx_=LAMPF
s=dict(set=st,mood=mood,cam=('abs',),lib=1,life=1,cast=cast,line=None,i=0,t0=0.,t1=2.,su='th',livefx=fx_,dof=.25,**(dict(ghost=dict(motherb=.72),glow=.45) if n==2 else {})); E=Ep([s],{},''); E.C={0:dict(p=[cam[0]]*3,t=[cam[1]]*2,l=[cam[2]]*2,fs=8.,roll=0)}; Stage.qs=lambda T,s:[.5]; T=Stage(E,st); q=f'/tmp/th_{os.getpid()}.png'
T.plate(s,q,res=(W_*11//10,H_*11//10),spp=int(os.environ.get('SPP','12')),q=.5); PI.open(q).convert('RGB').save(q[:-3]+'jpg',quality=95); R=fast.Fast(T,W_,H_); R.shot(s,[q[:-3]+'jpg']); im=PI.fromarray(R.frame(s,1.3)); im=ImageEnhance.Color(im).enhance(1.32); im=ImageEnhance.Contrast(im).enhance(1.08); im=ImageEnhance.Brightness(im).enhance(1.10); im.save(sys.argv[1]+'.raw.png')
F_=lambda z:ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../engine/fonts/LuckiestGuy.ttf',z)
