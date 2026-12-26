"""grade, glow, shake, flash; one clip per shot with identical encoder settings so they join without re-encoding"""
import numpy as np,subprocess,math,os
from PIL import Image,ImageFilter
from shots import MARK,V,dur
W=int(os.environ.get('WIDTH','2560')); H=W*9//16; PX=W/1920; yy,xx=np.mgrid[0:H,0:W]; R2=(xx/W-.5)**2*1.5+(yy/H-.5)**2*1.9; vg=lambda k:(1-k*np.clip(R2*2-.18,0,1)).astype('f4')[...,None]
g_=np.random.default_rng(1); GR=[np.asarray(Image.fromarray(g_.normal(0,1,(540,960)).astype('f4')).resize((W,H),Image.BICUBIC))[...,None]*1.4 for _ in range(6)]
DIM=('dim','black','dark','door'); VG={}
HITS=[(MARK.get('BHAG',0)+.5,16,5),(MARK.get('SCREAM',0),10,6),(MARK.get('PUSH',0)+2.3,16,3)]
def shake(t):
    s=sum(a*math.exp(-(t-c)*k) for c,a,k in HITS if t>=c); s*=PX; return s*math.sin(t*73),s*math.cos(t*89)
def grade(im,s,t):
    ox,oy=shake(t)
    if abs(ox)+abs(oy)>.4: z=1.03; cw,ch=W/z,H/z; cx=min(W-cw/2,max(cw/2,W/2+ox)); cy=min(H-ch/2,max(ch/2,H/2+oy)); im=im.resize((W,H),Image.BICUBIC,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))
    m=s.get('mood','day'); dim=m in DIM; mem=s.get('grade')=='memory'; x=np.asarray(im,'f4')/255; g=np.clip(np.asarray(im.resize((480,270),Image.BILINEAR),'f4')/255-.80,0,1)*2.2; g=np.asarray(Image.fromarray((np.clip(g,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BICUBIC),'f4')/255
    x=1-(1-x)*(1-g*(.30 if s.get('glow') else .22 if mem else .05 if dim else .10)); lum=x.mean(2,keepdims=True); x=lum+(x-lum)*(.55 if mem else .94 if dim else 1.10); x=x+.10*(x*x*(3-2*np.clip(x,0,1))-x)
    if mem: x=x*np.array([1.06,1.0,.90],'f4')+.03
    elif not dim: x=x*np.array([1.015,1.0,.975],'f4')
    x=np.clip(x,0,1.2)**(.97 if dim and m!='dark' else .90); k=.48 if mem else .52 if dim else .20
    if k not in VG: VG[k]=vg(k)
    x=x*VG[k]; u=t-s['t0']
    if mem: x=x+(1-x)*.55*math.exp(-u*11)      # a memory arrives with a soft flash
    if s.get('i')==0: x*=min(1,u/.2)
    return x*255
def encode(s,a,b,d,out):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','medium','-bf','0','-g','48','-pix_fmt','yuv420p','-video_track_timescale','12288','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b):
        t=f/24
        if s.get('white'):
            q=(f-a)/max(1,b-a-1); x=np.full((H,W,3),252.*(1-.0*q),'f4'); 
        else: x=grade(Image.open(f'{d}/f{f:05d}.png').convert('RGB'),s,t)
        if not s.get('white') and s.get('after_white') : x=x+(252-x)*math.exp(-(t-s['t0'])*3.2)
        p.stdin.write(np.clip(x+GR[(f//2)%6],0,255).astype('u1').tobytes())
    p.stdin.close(); assert p.wait()==0
