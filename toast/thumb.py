"""the picture for YouTube: python toast/thumb.py <still 1920x1080> out.jpg   (still: lookdev d16)"""
import sys; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W,H=1920,1080; ink=(24,16,52); a=PI.open(sys.argv[1]).convert('RGB').resize((W,H),PI.LANCZOS); a=ImageEnhance.Contrast(ImageEnhance.Color(a).enhance(1.18)).enhance(1.05)
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); l=PI.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l)
d.text((W//2,H-26),'WHAT DRAGON?',font=F(188),fill=(255,222,50),anchor='ms',stroke_width=20,stroke_fill=ink); a.paste(l,(0,0),l); a.resize((1280,720),PI.LANCZOS).save(sys.argv[2],quality=93)
