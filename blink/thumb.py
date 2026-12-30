"""the picture for YouTube: python blink/thumb.py <left.jpg> <right.jpg> out.jpg (left: he on the far planet, right: his sister, eight years older)"""
import sys; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W,H=1920,1080; ink=(24,16,52); en=lambda im: ImageEnhance.Color(ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(1.05)).enhance(1.08)).enhance(1.18)
a=en(PI.open(sys.argv[1]).convert('RGB').crop((250,230,1558,966))).resize((W,H),PI.LANCZOS); a=a.transform((W,H),PI.AFFINE,(1,0,330,0,1,0),PI.BICUBIC); b=en(PI.open(sys.argv[2]).convert('RGB')); b=b.transform((W,H),PI.AFFINE,(1,0,-470,0,1,0),PI.BICUBIC)
m=PI.new('L',(W*2,H*2),0); P=[(1150,0),(W,0),(W,H),(930,H)]; ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in P],fill=255); im=a.copy(); im.paste(b,(0,0),m.resize((W,H),PI.LANCZOS)); d=ImageDraw.Draw(im); d.line([(1150,-10),(930,H+10)],fill=ink,width=34); d.line([(1150,-10),(930,H+10)],fill=(255,255,255),width=18)
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); t=lambda x,y,s,n,c,an: d.text((x,y),s,font=F(n),fill=c,anchor=an,stroke_width=16,stroke_fill=ink)
t(40,170,'5 SECONDS',150,(255,226,60),'ls'); t(1885,1035,'8 YEARS',190,(255,82,70),'rs')
im.resize((1280,720),PI.LANCZOS).save(sys.argv[3],quality=93)
