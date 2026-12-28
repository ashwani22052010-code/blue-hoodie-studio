"""the picture for YouTube: FILM=door python door/thumb.py out.jpg"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../studio']
from shots import *; from ep import *; import fast; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W_,H_=1920,1080; cam=((6.4,-7.4,3.9),(8.9,9.0,6.3),25)
s=dict(set='dune',mood='day',cam=('abs',),lib=1,life=1,line=None,i=0,t0=0.,t1=2.,su='th',dof=.12,cast=dict(boy=P((12.0,10.2),-.35,'shocked',look=(5.4,-6,5.4),hold=[('toast','R','main',(0,0,0),1.0)],p=A_(aR=(1.35,-1.1,5.9),aL=(-1.5,-.8,6.3),kL='open',dL=(-.2,-.2,1)))),livefx=[door(DD,a=1.),camel_((-.6,9.0),-.35,0,1.2)])
E=Ep([s],{},''); E.C={0:dict(p=[cam[0]]*3,t=[cam[1]]*2,l=[cam[2]]*2,fs=8.,roll=0)}; Stage.qs=lambda T,s:[.5]; T=Stage(E,'dune'); q=f'/tmp/th_{os.getpid()}.png'
T.plate(s,q,res=(W_*11//10,H_*11//10),spp=int(os.environ.get('SPP','10')),q=.5); PI.open(q).convert('RGB').save(q[:-3]+'jpg',quality=95); R=fast.Fast(T,W_,H_); R.shot(s,[q[:-3]+'jpg']); im=PI.fromarray(R.frame(s,1.3)); im=ImageEnhance.Color(im).enhance(1.22); im=ImageEnhance.Contrast(im).enhance(1.06)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',190); d=ImageDraw.Draw(im); d.text((70,60),'1 DOOR',font=f,fill=(255,214,40),stroke_width=16,stroke_fill=(24,16,52)); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',108); d.text((76,262),'ANYWHERE',font=f,fill=(255,255,255),stroke_width=12,stroke_fill=(24,16,52)); im.convert('RGB').resize((1280,720),PI.LANCZOS).save(sys.argv[1],quality=94)
sys.stdout.flush(); os._exit(0)
