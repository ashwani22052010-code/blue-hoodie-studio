"""the picture for YouTube: python mom/thumb.py out.jpg [1|2]   (FILM=mom)"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../studio']
from people_here import *; from ep import *; import fast,post; from PIL import Image as PI,ImageDraw,ImageFont,ImageFilter,ImageEnhance
n=int(sys.argv[2]) if len(sys.argv)>2 else 1; W_,H_=1920,1080
if n==1:
    st,mood='jungle','day'; cam=((.2,-12.4,5.4),(.6,-3.0,6.9),22.5)
    cast={'mother':P((-4.7,-3.9),.62,'furious',look=(-.2,-6.0,6.8),p=dict(mo=.95,mw=.30,cp=.10,aL=(-1.12,-.35,4.25),kL='fist',dL=(.8,.2,-.4),eL=(-1,.5,.2),aR=(1.35,-1.75,5.9),kR='point',dR=(.35,-1,.02),_arms=1)),'boyk':P((.9,-4.6),-.12,'terror',look=(.3,-12,5.6),p=dict(aL=(-1.45,-.9,5.7),aR=(1.45,-.9,5.7),kL='open',kR='open',dL=(-.2,-.3,1),dR=(.2,-.3,1),_arms=1))}
    fx_=[drops((8.3,-1.5)),still('tigroar',(8.0,1.6),-2.25,.6,1.42),still('parrot',(-.8,6.0),-1.9,4.0,1.6)]
else:
    st,mood='lantern','night'; cam=((-6.0,-4.6,6.5),(2.0,-6.2,6.5),36)
    cast={'motherb':ml('sad',p=HM_ if 0 else {}),'boy':bl('crying')}; fx_=LAMPF
s=dict(set=st,mood=mood,cam=('abs',),lib=1,life=1,cast=cast,line=None,i=0,t0=0.,t1=2.,su='th',livefx=fx_,dof=.25,**(dict(ghost=dict(motherb=.72),glow=.45) if n==2 else {})); E=Ep([s],{},''); E.C={0:dict(p=[cam[0]]*3,t=[cam[1]]*2,l=[cam[2]]*2,fs=8.,roll=0)}; Stage.qs=lambda T,s:[.5]; T=Stage(E,st); q=f'/tmp/th_{os.getpid()}.png'
T.plate(s,q,res=(W_*11//10,H_*11//10),spp=int(os.environ.get('SPP','12')),q=.5); PI.open(q).convert('RGB').save(q[:-3]+'jpg',quality=95); R=fast.Fast(T,W_,H_); R.shot(s,[q[:-3]+'jpg']); im=PI.fromarray(R.frame(s,1.3)); im=ImageEnhance.Color(im).enhance(1.32); im=ImageEnhance.Contrast(im).enhance(1.08); im=ImageEnhance.Brightness(im).enhance(1.10); im.save(sys.argv[1]+'.raw.png')
F_=lambda z:ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/../engine/fonts/LuckiestGuy.ttf',z)

def bubble(im,box,tail,lines,sizes,cols):
    """a speech bubble with fat letters"""
    S_=2; L=PI.new('RGBA',(W_*S_,H_*S_),(0,0,0,0)); d=ImageDraw.Draw(L); x0,y0,x1,y1=[v*S_ for v in box]; ink=(24,16,52); t=[(a*S_,b*S_) for a,b in tail]
    d.polygon(t,fill=ink); d.line(t+[t[0]],fill=ink,width=34,joint='curve'); d.rounded_rectangle((x0-12,y0-12,x1+12,y1+12),150,fill=ink); d.polygon(t,fill=(255,255,255)); d.rounded_rectangle((x0,y0,x1,y1),140,fill=(255,255,255)); y=y0+34
    for tx,z,c in zip(lines,sizes,cols):
        f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',z*S_); w=d.textlength(tx,font=f); d.text(((x0+x1)/2-w/2,y),tx,font=f,fill=c,stroke_width=(16 if c!=(24,16,52) else 0),stroke_fill=ink); y+=z*S_*1.02
    return PI.alpha_composite(im.convert('RGBA'),L.resize((W_,H_),PI.LANCZOS))
if n==1: im=bubble(im,(300,22,1000,306),[(500,290),(620,296),(452,452)],['YOUR ROOM IS A','JUNGLE!'],[64,158],[(24,16,52),(255,214,40)])
v=PI.new('L',(W_//8,H_//8),0); ImageDraw.Draw(v).ellipse((-30,-20,W_//8+30,H_//8+20),fill=255); v=v.filter(ImageFilter.GaussianBlur(22)).resize((W_,H_)); im=PI.composite(im.convert('RGB'),ImageEnhance.Brightness(im.convert('RGB')).enhance(.62),v); im.resize((1280,720),PI.LANCZOS).save(sys.argv[1],quality=94)
