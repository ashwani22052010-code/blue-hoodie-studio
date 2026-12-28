"""the picture for YouTube: FILM=hear python hear/thumb.py out.jpg"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../studio']
from shots import *; from ep import *; import fast; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W_,H_=1920,1080; cam=((.3,-11.6,4.9),(.3,2.,5.15),27)
s=dict(set='foyer',mood='lamp',cam=('abs',),lib=1,life=1,line=None,i=0,t0=0.,t1=2.,su='th',dof=.05,clock=(21,0),
 cast=dict(boy=P((-2.7,-2.2),.35,'shocked',look=(1.4,-6.4,4.4),p=A_(aL=(-1.5,-1.0,5.2),aR=(1.35,-1.1,5.4),kL='open',kR='open',dL=(-.2,-.5,.9),dR=(.2,-.5,.9)))),
 livefx=[hdoor_(0.),bis((2.6,-3.4),S__-.22,look='cam',jaw=.62,f='angry',s=1.22)])
E=Ep([s],{},''); E.C={0:dict(p=[cam[0]]*3,t=[cam[1]]*2,l=[cam[2]]*2,fs=8.,roll=0)}; Stage.qs=lambda T,s:[.5]; T=Stage(E,'foyer'); q=f'/tmp/th_{os.getpid()}.png'
T.plate(s,q,res=(W_*11//10,H_*11//10),spp=int(os.environ.get('SPP','10')),q=.5); PI.open(q).convert('RGB').save(q[:-3]+'jpg',quality=95); R=fast.Fast(T,W_,H_); R.shot(s,[q[:-3]+'jpg']); im=PI.fromarray(R.frame(s,1.3)); im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.08)).enhance(1.06)).enhance(1.15)
F_=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); d=ImageDraw.Draw(im); ink=(24,16,52)
d.polygon([(1290,322),(1430,322),(1310,420)],fill=(255,255,255),outline=ink); d.rounded_rectangle((900,28,1890,334),70,fill=(255,255,255),outline=ink,width=13); d.polygon([(1296,318),(1424,318),(1314,408)],fill=(255,255,255)); d.line([(1290,330),(1308,420),(1432,330)],fill=ink,width=13,joint='curve')
d.text((1395,112),'YOU ARE NOT',font=F_(112),fill=ink,anchor='mm'); d.text((1395,238),'MY BOY!',font=F_(156),fill=(226,40,46),anchor='mm')
im.resize((1280,720),PI.LANCZOS).save(sys.argv[1],quality=93); print('THUMB',flush=True)
sys.stdout.flush(); os._exit(0)
