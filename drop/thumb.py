"""the picture for YouTube: FILM=drop python drop/thumb.py out.jpg"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../studio']
from shots import *; from ep import *; import fast; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W_,H_=1920,1080; cam=((0,-25.4,4.6),(0,2.,9.0),27)
s=dict(set='square',mood='day',cam=('abs',),lib=1,life=1,line=None,i=0,t0=0.,t1=2.,su='th',dof=.05,clock=(16,44),
 cast=dict(boy=F0((-4.5,-11),3.7,.35,'terror',dz=0,k=2,roll=-.25,look=(1.4,-22,4.),p=dict(aL=(-1.8,-.8,7.0),aR=(1.8,-.9,6.6),kL='open',kR='open',dL=(-.3,-.4,.9),dR=(.3,-.4,.9))),
  grandma=P((3.6,-11.5),-.75,'determined',look=(-4,-14,9),p=A_(cp=-.14,aL=(-.45,-1.75,5.6),aR=(.45,-1.75,4.9),kL='grip',kR='grip'))),
 livefx=[belt_('boy'),scarf_([('boy',(.5,-.6,3.05)),(-1.6,-12.4,4.9),(1.0,-12.9,4.6),(2.35,-12.95,4.75),(3.2,-12.9,4.3),(3.6,-12.6,2.4),(5.2,-11.6,.5),(9,-10,.4)],.40,.0,46,side=(0,.4,1)),cow_('cow0',(9.4,-1.),2.7,z=4.0,look='cam',f='shocked',lean=.25),put('umb4',(-12.5,-4),11,(10,20,0),1.2),put('hat0',(-10.4,-9),4.,(20,30,10),1.4),put('sock1',(-.6,-8),2.6,(20,40,60),1.5),put('sofab',(-15,0),5.4,(20,30,20),1.)])
E=Ep([s],{},''); E.C={0:dict(p=[cam[0]]*3,t=[cam[1]]*2,l=[cam[2]]*2,fs=8.,roll=0)}; Stage.qs=lambda T,s:[.5]; T=Stage(E,'square'); q=f'/tmp/th_{os.getpid()}.png'
T.plate(s,q,res=(W_*11//10,H_*11//10),spp=int(os.environ.get('SPP','10')),q=.5); PI.open(q).convert('RGB').save(q[:-3]+'jpg',quality=95); R=fast.Fast(T,W_,H_); R.shot(s,[q[:-3]+'jpg']); im=PI.fromarray(R.frame(s,1.0)); im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.08)).enhance(1.06)).enhance(1.15)
F_=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); d=ImageDraw.Draw(im); ink=(24,16,52)
d.rounded_rectangle((960,28,1890,344),70,fill=(255,255,255),outline=ink,width=13); d.polygon([(1290,330),(1420,330),(1330,425)],fill=(255,255,255)); d.line([(1284,340),(1326,436),(1428,340)],fill=ink,width=13,joint='curve')
d.text((1425,112),"DON'T",font=F_(130),fill=ink,anchor='mm'); d.text((1425,246),'LET GO!',font=F_(160),fill=(226,40,46),anchor='mm')
im.resize((1280,720),PI.LANCZOS).save(sys.argv[1],quality=93); print('THUMB',flush=True)
sys.stdout.flush(); os._exit(0)
