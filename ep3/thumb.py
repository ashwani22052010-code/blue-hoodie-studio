"""The thumbnail: python ep3/thumb.py out.png"""
import os,sys,math; os.environ['FILM']=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ['FILM']+'/../studio'); OUT_=sys.argv[1]; import film; from film import P
from ep import *; import fast; from PIL import Image,ImageDraw,ImageFont,ImageEnhance
PI_=math.pi; C=dict(p=[(-1.15,-3.05,4.62)]*3,t=[(.75,3.2,5.75)]*2,l=[21,21],fs=44.)
s=dict(set='kit',mood='day',cam=('abs',),lib=1,i=0,line=None,t0=0.,t1=1.,cast=dict(mother=P((3.75,4.6),-.55,'shocked',z=-1.0,gaze=0,sc=1.06,p=dict(hp=.34,cp=.16,gy=-.8,gx=-.5,aL=(-1.75,-1.2,6.6),aR=(1.75,-1.2,6.6),kL='open',kR='open',dL=(.2,-.2,1),dR=(-.2,-.2,1))),boy=P((-.60,-1.62),.25,'scared',z=4.2,sc=4.4/60,gaze=0,p=dict(aL=(-1.35,-1.1,6.6),aR=(1.35,-1.1,6.6),kL='open',kR='open',hp=-.10))))
E=Ep([s],{},''); E.C={0:C}; T=Stage(E,'kit'); s0={**s,'cast':{}}; T.plate(s0,'/tmp/thp.png',res=(2112,1188),spp=24,q=.5); R=fast.Fast(T,1920,1080,2,4); R.shot(s,['/tmp/thp.png']); im=Image.fromarray(R.frame(s,.5)).convert('RGB'); im.save('/tmp/thraw.png')
im=ImageEnhance.Color(im).enhance(1.35); im=ImageEnhance.Contrast(im).enhance(1.08); FD=os.environ['FILM']+'/../engine/fonts/'
def word(t,font,size,fill,stroke=(16,16,24),sw=16,ang=0,glow=None):
    f=ImageFont.truetype(FD+font,size); b=ImageDraw.Draw(Image.new('RGB',(4,4))).textbbox((0,0),t,font=f,stroke_width=sw); g=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40),(0,0,0,0)); d=ImageDraw.Draw(g); d.text((20-b[0]+8,20-b[1]+10),t,font=f,fill=(0,0,0,150),stroke_width=sw,stroke_fill=(0,0,0,150)); d.text((20-b[0],20-b[1]),t,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke); return g.rotate(ang,expand=True,resample=Image.BICUBIC)
def put_(g,x,y): im.paste(g,(int(x),int(y)),g)
put_(word('1','kalam-latin-700.ttf',250,(255,255,255),sw=20,ang=4),60,30); put_(word('झूठ','kalam-devanagari-700.ttf',250,(255,255,255),sw=20,ang=4),190,0); put_(word('= -1 INCH','kalam-latin-700.ttf',190,(255,214,40),sw=20,ang=4),40,265)
put_(word('1 INCH','kalam-latin-700.ttf',130,(255,60,56),(255,255,255),14,-5),215,600)
d=ImageDraw.Draw(im)
def arrow(p0,p1,p2,col,w):
    P_=[((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in np.linspace(0,1,40)]; a=math.atan2(P_[-1][1]-P_[-4][1],P_[-1][0]-P_[-4][0]); h=[(p2[0]+w*2.6*math.cos(a+q),p2[1]+w*2.6*math.sin(a+q)) for q in(0,2.35,-2.35)]
    for c,ww,k in(((16,16,24),w+16,1.35),(col,w,1.)): d.line(P_,fill=c,width=int(ww),joint='curve'); m=(sum(x for x,_ in h)/3,sum(y for _,y in h)/3); d.polygon([(m[0]+(x-m[0])*k,m[1]+(y-m[1])*k) for x,y in h],fill=c)
arrow((470,790),(560,890),(700,850),(255,60,56),26); im.resize((1280,720),Image.LANCZOS).save(OUT_,quality=95); im.save(OUT_[:-4]+'_1080.png')
