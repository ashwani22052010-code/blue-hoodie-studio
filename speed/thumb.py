"""the picture for YouTube: FILM=speed python speed/thumb.py out.jpg"""
import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../studio']
from shots import *; from ep import *; import fast,speedkit; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W_,H_=1920,1080; cam=((25,-21.5,2.9),(7.,-13.4,6.5),26)
s=dict(set='rails',mood='day',cam=('abs',),lib=1,life=1,line=None,i=0,t0=0.,t1=2.,su='th',dof=.0,
 cast=dict(boy=dict(W((10.2,-15.6),(14.2,-15.9),'joy.7 fear.5 loud',mv='run',look=(26,-22,5),p=dict(cp=.12),**WATCH('s100k')))),
 livefx=[express_(-4.5,n=4),bolt_([(-90,-15),(-30,-15.2),(9.,-15.6)],-.5,1.45,tail=.9,w=1.35,z=4.4),wind_('boy',n=26,L=13.,seed=2.),sparks_('boy',1.7),wake_('boy','#E8DCC4',1.)])
E_=Ep([s],{},''); E_.C={0:dict(p=[cam[0]]*3,t=[cam[1]]*2,l=[cam[2]]*2,fs=8.,roll=.07)}; Stage.qs=lambda T,s:[.5]; T=Stage(E_,'rails'); q=f'/tmp/th_{os.getpid()}.png'
T.plate(s,q,res=(W_*11//10,H_*11//10),spp=int(os.environ.get('SPP','8')),q=.5); PI.open(q).convert('RGB').save(q[:-3]+'jpg',quality=95); R=fast.Fast(T,W_,H_); R.shot(s,[q[:-3]+'jpg']); im=PI.fromarray(R.frame(s,float(os.environ.get('AT','.92')))); im=ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.06)).enhance(1.06)).enhance(1.16)
# the dial of his watch, as big as a wheel
sf_=speedkit.dialpic('100,000','%s'%0 and .97,900); a=np.ndarray((900,900,4),'u1',sf_.get_data())[...,[2,1,0]].copy(); r=250; X_0,Y_0=305,300; d=ImageDraw.Draw(im); ink=(24,16,52)
for k in range(24): b=k/24*6.283; d.ellipse((X_0+(r+44)*math.cos(b)-20,Y_0+(r+44)*math.sin(b)-20,X_0+(r+44)*math.cos(b)+20,Y_0+(r+44)*math.sin(b)+20),fill=(255,122,46),outline=ink,width=9)
d.ellipse((X_0-r-46,Y_0-r-46,X_0+r+46,Y_0+r+46),fill=ink); d.ellipse((X_0-r-35,Y_0-r-35,X_0+r+35,Y_0+r+35),fill=(255,122,46)); d.ellipse((X_0-r-6,Y_0-r-6,X_0+r+6,Y_0+r+6),fill=ink); m=PI.new('L',(4*r,4*r),0); ImageDraw.Draw(m).ellipse((0,0,4*r-1,4*r-1),fill=255); im.paste(PI.fromarray(a).resize((2*r,2*r),PI.LANCZOS),(X_0-r,Y_0-r),m.resize((2*r,2*r),PI.LANCZOS))
F_=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); d.text((1905,1010),"DON'T PRESS IT!",font=F_(150),fill=(255,226,60),anchor='rs',stroke_width=14,stroke_fill=ink)
im.resize((1280,720),PI.LANCZOS).save(sys.argv[1],quality=93); print('THUMB',flush=True)
sys.stdout.flush(); os._exit(0)
