import sys
from PIL import Image,ImageDraw
F=sys.argv[3:];n=int(sys.argv[2]);w=1920//n;h=w*9//16;W=Image.new('RGB',(1920,h*((len(F)+n-1)//n)))
for i,f in enumerate(F):
    im=Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS);ImageDraw.Draw(im).text((5,5),f.split('/')[-1],fill=(255,0,90));W.paste(im,(i%n*w,i//n*h))
W.save(sys.argv[1])
