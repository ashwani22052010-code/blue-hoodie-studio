"""the picture for YouTube: python dino/thumb.py <still 1920x1080> out.jpg   (still: lookx 0)"""
import sys; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W,H=1920,1080; ink=(24,16,52); a=PI.open(sys.argv[1]).convert('RGB').resize((W,H),PI.LANCZOS); a=ImageEnhance.Contrast(ImageEnhance.Color(a).enhance(1.16)).enhance(1.05)
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); d=ImageDraw.Draw(a); d.text((W//2,H-30),'GOOD DOG!',font=F(250),fill=(255,222,50),anchor='ms',stroke_width=24,stroke_fill=ink); a.resize((1280,720),PI.LANCZOS).save(sys.argv[2],quality=93)
