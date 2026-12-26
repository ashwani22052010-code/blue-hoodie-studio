"""grade, glow, flash, shake, title, encode"""
import numpy as np,os,subprocess,sys,math,score
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from score import S,V,dur,HIT,TICK,INK,FLICK,END
W=int(os.environ.get('WIDTH','2560')); H=W*9//16; K=W/1920; HERE=os.path.dirname(os.path.abspath(__file__)); T0=S['title'][0]; FT=lambda f,s:ImageFont.truetype(f'{HERE}/../engine/fonts/{f}.ttf',round(s*K))
yy,xx=np.mgrid[0:H,0:W]; R2=(xx/W-.5)**2*1.5+(yy/H-.5)**2*1.9; vg=lambda k:(1-k*np.clip(R2*2-.18,0,1)).astype('f4')[...,None]
rg=np.random.default_rng(1); GR=[np.asarray(Image.fromarray(rg.normal(0,1,(540,960)).astype('f4')).resize((W,H),Image.BICUBIC))[...,None]*1.5 for _ in range(6)]
DIM=('eyes2','behind','door','last','newline')
def shake(t):
    s=0
    for c,a,k in((TICK,5,9),(HIT,22,6),(S['class'][0],8,7),(FLICK+.42,14,6),(V['b1'],16,5),(V['b1']+.32,12,6)):
        if t>=c: s+=a*math.exp(-(t-c)*k)
    if S['last'][0]<=t<S['last'][1]: s+=6
    s*=K; return s*math.sin(t*73),s*math.cos(t*89)
def title(t):
    u=t-T0; im=Image.new('RGB',(W,H),(250,246,232)); d=ImageDraw.Draw(im)
    for y in range(120,1080,104): d.line((0,y*K,W,y*K),fill=(176,200,226),width=round(4*K))
    d.line((250*K,0,250*K,H),fill=(232,140,140),width=round(5*K))
    f=FT('kalam-latin-700',210); s='Kal ki Chitthi'; w=d.textlength(s,font=f); p=min(1,max(0,(u-.28)/.85)); L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text(((W-w)/2,340*K),s,font=f,fill=255); L.paste(0,(int((W-w)/2+w*p),0,W,H)); im=Image.composite(Image.new('RGB',(W,H),(150,14,20)),im,L); d=ImageDraw.Draw(im)
    if u>1.25: g=FT('kalam-latin-700',84); q='What if... kal tumhe pehle se pata ho?'; d.text(((W-d.textlength(q,font=g))/2,640*K),q,font=g,fill=(28,48,140))
    z=1+.03*u; cw,ch=W/z,H/z; im=im.resize((W,H),Image.BICUBIC,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2)); a=np.asarray(im,'f4')*vg(.24); return a*min(1,u/.10)*(1 if END-t>.35 else max(0,(END-t)/.35))
def frame(i,d='frames'):
    t=i/24
    if t>=T0: a=title(t)
    else:
        n=[k for k,s in S.items() if s[0]-1e-6<=t<s[1]-1e-6][0]; im=Image.open(f'{d}/f{i:05d}.png').convert('RGB'); ox,oy=shake(t)
        if abs(ox)+abs(oy)>.4: z=1.03; cw,ch=W/z,H/z; cx=min(W-cw/2,max(cw/2,W/2+ox)); cy=min(H-ch/2,max(ch/2,H/2+oy)); im=im.resize((W,H),Image.BICUBIC,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))
        dim=n in DIM; x=np.asarray(im,'f4')/255; sm=im.resize((480,270),Image.BILINEAR); g=np.asarray(sm,'f4')/255; g=np.clip(g-.80,0,1)*2.2; g=np.asarray(Image.fromarray((np.clip(g,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BICUBIC),'f4')/255
        x=1-(1-x)*(1-g*(.10 if not dim else .05)); lum=x.mean(2,keepdims=True); x=lum+(x-lum)*(1.10 if not dim else .92); x=x+.10*(x*x*(3-2*np.clip(x,0,1))-x)
        if not dim: x*=np.array([1.015,1.0,.975],'f4')
        if n=='slow': x=x*np.array([.98,1.0,1.04],'f4')
        x=np.clip(x,0,1.2)**(.90 if not dim else .97); x=x*vg(.20 if not dim else .60)
        fl=0
        if t>=HIT-1e-6: fl=max(fl,.75*math.exp(-(t-HIT)*22))
        if n=='slow': fl=max(fl,.35*math.exp(-(t-S['slow'][0])*9))
        x=x+(1-x)*fl
        if n=='last': x*=max(0,1-max(0,(t-S['last'][1]+.12)/.12))
        if t<.25: x*=t/.25*.7+.3
        a=x*255
    return Image.fromarray(np.clip(a+GR[(i//2)%6],0,255).astype('u1'))
def encode(a,b,d,o):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','medium','-bf','0','-g','48','-pix_fmt','yuv420p','-video_track_timescale','12288','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i,d).tobytes())
    p.stdin.close(); assert p.wait()==0
