"""The group photo: python engine/family.py -> library/family.jpg (family above, friends below)"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.argv=['x']; from ep import *; from PIL import Image as PI
HERE=os.path.dirname(os.path.abspath(__file__)); P=lambda x,y,r=0,**k:dict(dict(at=(x,y),rot=r,b='stand',k=[]),**k)
A=dict(grandpa=P(-8.7,0,pose='cane'),grandma=P(-5.3,-.3,pose='needles',f='laughing'),father=P(-1.9,.2,g='wave',f='chuckling'),mother=P(1.5,.1,f='loving'),sister=P(3.9,-.7,pose='teddy'),boy=P(6.3,-.2,pose='waving'),chef=P(9.6,.2,pose='ready'))
B_=dict(nerd=P(-9.2,0,.15,pose='raisinghand'),cool=P(-6.0,-.2,pose='thumbsup'),best=P(-2.8,0,g='hips',f='confident'),boy=P(.2,-.3,pose='pointing'),close=P(3.6,0,pose='board'),sporty=P(6.6,-.2,pose='ballfoot'),rocker=P(9.6,.2,pose='playing'))
c=('abs',(0,-17.2,5.6),(0,-17.2,5.6),(0,2,4.9),(0,2,4.9),27); S=[dict(set='str',mood='day',cam=c,cast=x,t0=i*2.,t1=i*2.+2,i=i,line=None) for i,x in enumerate((A,B_))]; T=Stage(Ep(S,{},''),'str'); W=PI.new('RGB',(1920,2160))
for i,s in enumerate(S): SETS['str'][1](T.W,'day'); plate_setup(1920,1080,20); bpy.context.scene.view_settings.exposure=-.10; p=f'/tmp/fam{i}.png'; T.frame(s,s['t0']+.8,p); W.paste(PI.open(p).convert('RGB'),(0,i*1080))
W.save(HERE+'/../library/family.jpg',quality=91); print('FAM')
