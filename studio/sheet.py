"""python studio/sheet.py out.png cols width files...: contact sheet with names"""
import sys; from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; h=w*9//16; W=Image.new('RGB',(c*w,h*((len(F)+c-1)//c)))
for i,f in enumerate(F): im=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((3,3),f.split('/')[-1][:-4],fill=(255,0,90)); W.paste(im,(i%c*w,i//c*h))
W.save(o)
