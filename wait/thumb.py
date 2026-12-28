"""the picture for YouTube: FILM=wait python wait/thumb.py out.jpg"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../studio']
from shots import *; from ep import *; import fast; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W_,H_=1920,1080; cam=((-3.0,-8.4,5.2),(8.0,-9.3,6.5),24)
s=dict(set='den',mood='lamp',cam=('abs',),lib=1,life=1,line=None,i=0,t0=0.,t1=2.,su='th',dof=.06,clock=(22,10),
 cast=dict(boy=P((3.2,-11.2),-H2+.30,'shocked',look=(-5,-9.4,5.9),hold=[('mitten','L','main',(0,0,0),1.25)],p=A_(aL=(-1.25,-1.15,6.0),aR=(1.2,-.4,4.4))),rosie1=P((8.3,-6.9),-H2,'worried',look=(-3,-8.4,5.2))),
 livefx=[bdoor('snow',1.),snowfall((7.4,-7.2),240,4.2,10.,.1,5,1.)],glows=[((8.6,-7,5.),(.62,.80,1.),1.1)])
E=Ep([s],{},''); E.C={0:dict(p=[cam[0]]*3,t=[cam[1]]*2,l=[cam[2]]*2,fs=8.,roll=0)}; Stage.qs=lambda T,s:[.5]; T=Stage(E,'den'); q=f'/tmp/th_{os.getpid()}.png'
T.plate(s,q,res=(W_*11//10,H_*11//10),spp=int(os.environ.get('SPP','10')),q=.5); PI.open(q).convert('RGB').save(q[:-3]+'jpg',quality=95); R=fast.Fast(T,W_,H_); R.shot(s,[q[:-3]+'jpg']); im=PI.fromarray(R.frame(s,1.3)); im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.10)).enhance(1.05)).enhance(1.14)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',168); d=ImageDraw.Draw(im); d.text((54,22),'11 MINUTES',font=f,fill=(255,214,40),stroke_width=17,stroke_fill=(24,16,52)); d.text((54,196),'LATE',font=f,fill=(255,255,255),stroke_width=17,stroke_fill=(24,16,52))
im.resize((1280,720),PI.LANCZOS).save(sys.argv[1],quality=93); print('THUMB',flush=True)
sys.stdout.flush(); os._exit(0)
