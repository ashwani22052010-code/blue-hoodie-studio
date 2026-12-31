"""Logo and banner of the Hindi channel "It's Sakha": python channel/sakha/make.py (the hero comes from studio/cutout.py: waving.png)"""
import os; from PIL import Image as I,ImageDraw as D,ImageFont as F,ImageFilter as X,features; H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H); FD=H+'/../../engine/fonts/'; INK=(30,14,92); assert features.check('raqm')
boy=I.open('waving.png').convert('RGBA'); boy=boy.crop(boy.getbbox())
def scale(im,h): return im.resize((round(im.width*h/im.height),h),I.LANCZOS)
def sticker(im,w):      # a white edge round the figure, as on the thumbnails
    c=I.new('RGBA',(im.width+4*w,im.height+4*w)); c.alpha_composite(im,(2*w,2*w)); a=c.split()[3].filter(X.GaussianBlur(w*.55)).point(lambda v:255 if v>20 else 0).filter(X.GaussianBlur(1.5)); o=I.new('RGBA',c.size); o.paste((255,255,255,255),(0,0),a); o.alpha_composite(c); return o
def sky(w,h,cx,cy,r,a=(255,196,40),b=(255,150,30),g=(255,226,110)):
    im=I.new('RGB',(w,h),a); d=D.Draw(im)
    for y in range(h): q=y/h; d.line((0,y,w,y),fill=tuple(round(a[i]+(b[i]-a[i])*q) for i in range(3)))
    m=I.new('L',(w,h)); D.Draw(m).ellipse((cx-r,cy-r,cx+r,cy+r),fill=255); im.paste(g,(0,0),m.filter(X.GaussianBlur(2))); return im
def text(d,xy,t,f,size,fill,sw,an): d.text((xy[0]+6,xy[1]+9),t,font=F.truetype(FD+f,size),fill=INK,anchor=an,stroke_width=sw,stroke_fill=INK); d.text(xy,t,font=F.truetype(FD+f,size),fill=fill,anchor=an,stroke_width=sw,stroke_fill=INK)
N=1600; im=sky(N,N,800,800,640); b=sticker(scale(boy,2350),22); im.paste(b,(150,215),b); im.resize((800,800),I.LANCZOS).save('logo.png')
W,Hh=2560,1440; im=sky(W,Hh,1745,745,430); b=sticker(scale(boy,1010),12); im.paste(b,(1425,496),b); d=D.Draw(im)
text(d,(548,760),"It's Sakha",'latin.ttf',200,(255,255,255),14,'ls')
P=[('सोचो','deva.ttf'),('...  ','latin.ttf'),('अगर ऐसा हो जाए तो','deva.ttf'),('?','latin.ttf')]; x=554      # the Hindi font has no dots and no question mark
R=[]
for s,f in P: R.append((s,f,x)); x+=F.truetype(FD+f,78).getlength(s)
for s,f,x in R: d.text((x+6,871+8),s,font=F.truetype(FD+f,78),fill=INK,anchor='ls',stroke_width=9,stroke_fill=INK)
for s,f,x in R: d.text((x,871),s,font=F.truetype(FD+f,78),fill=INK,anchor='ls',stroke_width=9,stroke_fill=INK)
for s,f,x in R: d.text((x,871),s,font=F.truetype(FD+f,78),fill=(255,240,130),anchor='ls')
im.save('banner.jpg',quality=93)
# how it looks: round logo in three sizes, the strip a computer shows, the strip a phone shows
p=I.new('RGB',(1600,1500),(24,24,24)); l=I.open('logo.png'); x=20
for s in(420,160,98,48): k=l.resize((s,s),I.LANCZOS); m=I.new('L',(s*4,s*4)); D.Draw(m).ellipse((0,0,s*4-1,s*4-1),fill=255); p.paste(k,(x,20),m.resize((s,s),I.LANCZOS)); x+=s+30
p.paste(im.crop((0,508,W,931)).resize((1560,258)),(20,470)); p.paste(im.crop((507,508,2053,931)).resize((900,246)),(20,750)); p.paste(im.resize((800,450)),(20,1020)); p.save('/tmp/sakha_prev.png')
