"""The channel's picture: python ep3/logo.py out.png"""
import os,sys,math; os.environ['FILM']=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ['FILM']+'/../studio'); OUT_=sys.argv[1]; import film; from film import P
from ep import *; import fast; from PIL import Image,ImageDraw,ImageFont,ImageFilter
C=dict(p=[(0,-9.2,7.0)]*3,t=[(0,0,6.75)]*2,l=[44,44],fs=8.)
s=dict(set='roof',mood='day',cam=('abs',),lib=1,i=0,line=None,t0=0.,t1=1.,tint=(1,1,1),cast=dict(boy=P((0,0),.10,'smirk',gaze=0,noblob=1,p=dict(ht=-.05,hl=.10,gx=.25,gy=.35,ms=1.,aR=(.62,-1.25,5.9),kR='point',dR=(-.15,-.1,1),eR=(1,-.2,-.6)))))
E=Ep([s],{},''); E.C={0:C}; T=Stage(E,'roof'); R=fast.Fast(T,1600,900,2,4); Image.new('RGB',(64,36)).save('/tmp/blk.png'); R.shot(s,['/tmp/blk.png']); R.wo['B']=R.wo['B'][:0]; A=[]
for b in((0,0,0),(1,1,1)): R.bg=b; A.append(np.asarray(R.frame(s,.5)).astype('f4')/255)
al=np.clip(1-(A[1]-A[0]).mean(2),0,1); rgb=np.where(al[...,None]>.01,A[0]/np.maximum(al[...,None],.01),0); boy=Image.fromarray((np.dstack([np.clip(rgb,0,1),al])*255).astype('u1'),'RGBA'); boy=boy.crop(boy.getbbox()); boy.save('/tmp/boy_cut.png'); print('BOY',boy.size)
# ---------------------------------------------------------------- the round picture: sun yellow, rays, a big question mark that belongs to him
N=1600; FD=os.environ['FILM']+'/../engine/fonts/'; INK=(20,20,30,255)
bg=Image.new('RGB',(N,N),(255,196,30)); d=ImageDraw.Draw(bg); cx,cy=N/2,N*.50
for i in range(18): a=i/18*math.tau; d.polygon([(cx,cy)]+[(cx+1500*math.cos(a+q),cy+1500*math.sin(a+q)) for q in(-.087,.087)],fill=(255,216,74))
g=Image.new('L',(N,N),0); ImageDraw.Draw(g).ellipse((N*.08,N*.06,N*.92,N*.90),fill=190); g=g.filter(ImageFilter.GaussianBlur(150)); bg=Image.composite(Image.new('RGB',(N,N),(255,240,170)),bg,g).convert('RGBA')
def glyph(t,size,fill,sw,ang,stroke=INK):
    f=ImageFont.truetype(FD+'kalam-latin-700.ttf',size); b=ImageDraw.Draw(Image.new('L',(4,4))).textbbox((0,0),t,font=f,stroke_width=sw); im=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+20),(0,0,0,0)); ImageDraw.Draw(im).text((10-b[0],10-b[1]),t,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke); return im.rotate(ang,expand=True,resample=Image.BICUBIC)
q=glyph('?',560,(255,84,48,255),30,4); bg.alpha_composite(q,(int(N*.665),int(N*.15)))
k=1.45; b=boy.resize((int(boy.size[0]*k),int(boy.size[1]*k)),Image.LANCZOS); white=Image.new('RGBA',b.size,(255,255,255,255)); m=b.split()[3].filter(ImageFilter.MaxFilter(25)); x,y=int(N*.425-b.size[0]/2),int(N*.985-b.size[1]*.93); bg.paste(white,(x,y),m); bg.alpha_composite(b,(x,y))
# his own mark on the chest
e=glyph('?',215,(255,205,50,255),18,6); bg.alpha_composite(e,(x+int(b.size[0]*.205),y+int(b.size[1]*.675)))
bg=bg.convert('RGB'); bg.resize((800,800),Image.LANCZOS).save(OUT_); c=Image.new('RGB',(1000,820),(15,15,15)); mk=Image.new('L',(800,800),0); ImageDraw.Draw(mk).ellipse((0,0,799,799),fill=255); c.paste(bg.resize((800,800)),(0,10),mk); [c.paste(bg.resize((z,z),Image.LANCZOS),(850,yy),mk.resize((z,z))) for z,yy in((120,60),(72,240),(40,380))]; c.save('/tmp/logo_prev.png')
