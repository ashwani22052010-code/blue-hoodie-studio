"""the picture for YouTube: python dark/thumb.py <sunny.jpg> <frozen.jpg> out.jpg"""
import sys,math; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance,ImageFilter
W,H=1920,1080; ink=(24,16,52); a=PI.open(sys.argv[1]).convert('RGB'); b=PI.open(sys.argv[2]).convert('RGB')
a=ImageEnhance.Color(ImageEnhance.Brightness(a).enhance(1.08)).enhance(1.22); b=ImageEnhance.Contrast(ImageEnhance.Color(b).enhance(1.2)).enhance(1.10)
g=PI.new('L',(W,H),0); d=ImageDraw.Draw(g); [d.ellipse((60-q,40-q,60+q,40+q),fill=int(255*(1-q/760)**1.5)) for q in range(760,0,-8)]; a.paste(PI.new('RGB',(W,H),(255,236,150)),(0,0),g)
a=a.transform((W,H),PI.AFFINE,(1,0,455,0,1,0),PI.BICUBIC); b=b.transform((W,H),PI.AFFINE,(1,0,-490,0,1,0),PI.BICUBIC)
m=PI.new('L',(W*2,H*2),0); ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in((1060,0),(W,0),(W,H),(880,H))],fill=255); im=a.copy(); im.paste(b,(0,0),m.resize((W,H),PI.LANCZOS)); d=ImageDraw.Draw(im); L=[(1060,-10),(880,H+10)]; d.line(L,fill=ink,width=36); d.line(L,fill=(255,255,255),width=18)
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); t=lambda x,y,s,n,c,an: d.text((x,y),s,font=F(n),fill=c,anchor=an,stroke_width=17,stroke_fill=ink)
t(36,1030,'TODAY',190,(255,222,50),'ls'); t(1888,1030,'DAY 7',210,(120,214,255),'rs'); im.resize((1280,720),PI.LANCZOS).save(sys.argv[3],quality=93)
