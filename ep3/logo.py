"""Keshu Parthu, the channel's picture: python ep3/logo2.py out.png"""
import os,sys,math; os.environ['FILM']=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ['FILM']+'/../studio'); OUT_=sys.argv[1]; import film; from film import P
from ep import *; import fast; from PIL import Image,ImageDraw,ImageFont,ImageFilter
C=dict(p=[(0,-13.5,7.0)]*3,t=[(0,0,6.9)]*2,l=[50,50],fs=8.); Q=1800
s=dict(set='roof',mood='day',cam=('abs',),lib=1,i=0,line=None,t0=0.,t1=1.,tint=(1,1,1),cast=dict(
 boy=P((-1.22,0),.16,'happy',gaze=0,noblob=1,p=dict(hl=.13,cl=.05,gx=.10,aL=(-1.45,-1.15,6.9),kL='open',dL=(.05,-.1,1),aR=(1.55,.55,5.7),kR='relax')),
 close=P((1.30,.10),-.16,'laughing',gaze=0,noblob=1,p=dict(hl=-.13,cl=-.05,aL=(-1.5,.45,5.6),kL='relax',aR=(1.55,-1.15,7.0),kR='open',dR=(-.05,-.1,1)))))
E=Ep([s],{},''); E.C={0:C}; T=Stage(E,'roof'); R=fast.Fast(T,Q,Q,2,4); Image.new('RGB',(64,36)).save('/tmp/blk.png'); R.shot(s,['/tmp/blk.png']); R.wo['B']=R.wo['B'][:0]; A=[]
for b in((0,0,0),(1,1,1)): R.bg=b; A.append(np.asarray(R.frame(s,.5)).astype('f4')/255)
al=np.clip(1-(A[1]-A[0]).mean(2),0,1); rgb=np.where(al[...,None]>.01,A[0]/np.maximum(al[...,None],.01),0); cut=Image.fromarray((np.dstack([np.clip(rgb,0,1),al])*255).astype('u1'),'RGBA'); cut.save('/tmp/two_cut.png'); print('BOX',cut.getbbox())
N=1600; FD=os.environ['FILM']+'/../engine/fonts/'; INK=(20,20,30,255); bg=Image.new('RGB',(N,N),(255,104,72)); d=ImageDraw.Draw(bg); cx,cy=N/2,N*.52
for i in range(18): a=i/18*math.tau+.087; d.polygon([(cx,cy)]+[(cx+1500*math.cos(a+q),cy+1500*math.sin(a+q)) for q in(-.087,.087)],fill=(255,134,92))
g=Image.new('L',(N,N),0); ImageDraw.Draw(g).ellipse((N*.10,N*.08,N*.90,N*.88),fill=170); g=g.filter(ImageFilter.GaussianBlur(150)); bg=Image.composite(Image.new('RGB',(N,N),(255,206,120)),bg,g).convert('RGBA')
sq=(246,420,1614,1788); b=cut.crop(sq).resize((N,N),Image.LANCZOS); f_=N/(sq[2]-sq[0])
def letter(t,x,y,size,fill,ang):   # x,y = place in the full picture
    f=ImageFont.truetype(FD+'kalam-latin-700.ttf',size); sw=16; q=ImageDraw.Draw(Image.new('L',(4,4))).textbbox((0,0),t,font=f,stroke_width=sw); im=Image.new('RGBA',(q[2]-q[0]+20,q[3]-q[1]+20),(0,0,0,0)); ImageDraw.Draw(im).text((10-q[0],10-q[1]),t,font=f,fill=fill,stroke_width=sw,stroke_fill=INK); im=im.rotate(ang,expand=True,resample=Image.BICUBIC); b.alpha_composite(im,(int((x-sq[0])*f_-im.size[0]/2),int((y-sq[1])*f_-im.size[1]/2)))
letter('K',702,1402,210,(255,214,60,255),4); letter('P',1128,1478,190,(60,130,240,255),-4)
m=b.split()[3].filter(ImageFilter.MaxFilter(23)); bg.paste(Image.new('RGBA',(N,N),(255,255,255,255)),(0,0),m); bg.alpha_composite(b); bg=bg.convert('RGB'); bg.resize((800,800),Image.LANCZOS).save(OUT_)
c=Image.new('RGB',(1000,820),(15,15,15)); mk=Image.new('L',(800,800),0); ImageDraw.Draw(mk).ellipse((0,0,799,799),fill=255); c.paste(bg.resize((800,800)),(0,10),mk); [c.paste(bg.resize((z,z),Image.LANCZOS),(850,yy),mk.resize((z,z))) for z,yy in((120,60),(72,240),(40,380))]; c.save('/tmp/logo_prev.png')
