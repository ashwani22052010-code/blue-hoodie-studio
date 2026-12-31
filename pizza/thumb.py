"""the picture for YouTube: python pizza/thumb.py <still 1920x1080> out.jpg   (still: lookdev d17)"""
import sys; from PIL import Image as PI,ImageDraw,ImageFont,ImageEnhance
W,H=1920,1080; ink=(24,16,52); a=PI.open(sys.argv[1]).convert('RGB').resize((W,H),PI.LANCZOS); a=ImageEnhance.Contrast(ImageEnhance.Color(a).enhance(1.18)).enhance(1.05)
F=lambda n:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-BlackItalic.otf',n); d=ImageDraw.Draw(a); t=lambda x,y,s,n,c,an='ls': d.text((x,y),s,font=F(n),fill=c,anchor=an,stroke_width=18,stroke_fill=ink)
t(46,208,'MY FIRST DAY',118,(255,255,255)); t(40,398,'PERFECT!',190,(255,222,50)); a.resize((1280,720),PI.LANCZOS).save(sys.argv[2],quality=93)
