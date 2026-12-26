"""grade, glow, shake, flash; one clip per shot with identical encoder settings so they join without re-encoding"""
import sys,numpy as np,subprocess,math,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image,ImageFilter,ImageDraw,ImageFont
import film; from shots import HITS; FD=film.R_+'/engine/fonts/'
W=int(os.environ.get('WIDTH','2560')); H=W*9//16; PX=W/1920; yy,xx=np.mgrid[0:H,0:W]; R2=(xx/W-.5)**2*1.5+(yy/H-.5)**2*1.9; vg=lambda k:(1-k*np.clip(R2*2-.18,0,1)).astype('f4')[...,None]
g_=np.random.default_rng(1); GR=[np.asarray(Image.fromarray(g_.normal(0,1,(540,960)).astype('f4')).resize((W,H),Image.BICUBIC))[...,None]*1.4 for _ in range(6)]
DIM=('dim','black','dark','door','sad'); VG={}
def shake(t):
    s=sum(a*math.exp(-(t-c)*k) for c,a,k in HITS if t>=c); s*=PX; return s*math.sin(t*73),s*math.cos(t*89)
def grade(im,s,t):
    ox,oy=shake(t)
    if abs(ox)+abs(oy)>.4: z=1.03; cw,ch=W/z,H/z; cx=min(W-cw/2,max(cw/2,W/2+ox)); cy=min(H-ch/2,max(ch/2,H/2+oy)); im=im.resize((W,H),Image.BICUBIC,box=(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2))
    m=s.get('mood','day'); dim=m in DIM; mem=s.get('grade')=='memory'; x=np.asarray(im,'f4')/255; g=np.clip(np.asarray(im.resize((480,270),Image.BILINEAR),'f4')/255-.80,0,1)*2.2; g=np.asarray(Image.fromarray((np.clip(g,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BICUBIC),'f4')/255
    x=1-(1-x)*(1-g*(.30 if s.get('glow') else .22 if mem else .05 if dim else .10)); lum=x.mean(2,keepdims=True); x=lum+(x-lum)*(.62 if mem else .94 if dim else 1.10); x=x+.10*(x*x*(3-2*np.clip(x,0,1))-x)
    if mem: x=x*np.array([1.06,1.0,.90],'f4')+.03
    elif not dim: x=x*np.array([1.015,1.0,.975],'f4')
    x=np.clip(x,0,1.2)**(.97 if dim and m!='dark' else .90); k=.48 if mem else .34 if m=='sad' else .52 if dim else .24
    if k not in VG: VG[k]=vg(k)
    x=x*VG[k]; u=t-s['t0']
    if mem: x=x+(1-x)*.55*math.exp(-u*11)      # a memory arrives with a soft flash
    if s.get('i')==0: x*=min(1,u/.4)
    return x*255
def card(s,t):
    """a page of a school copy on which words write themselves"""
    u=t-s['t0']; D=s['t1']-s['t0']; im=Image.new('RGB',(W,H),(250,246,232)); d=ImageDraw.Draw(im)
    for y in range(120,1080,104): d.line((0,y*PX,W,y*PX),fill=(176,200,226),width=round(4*PX))
    d.line((250*PX,0,250*PX,H),fill=(232,140,140),width=round(5*PX))
    for tx,yc,sz,col,t0,dd in s['card']:
        dv=any(0x900<=ord(c)<0x980 for c in tx); f=ImageFont.truetype(FD+('kalam-devanagari-700' if dv else 'kalam-latin-700')+'.ttf',round(sz*PX)); w=d.textlength(tx,font=f); L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text(((W-w)/2,yc*H-sz*PX*.55),tx,font=f,fill=255); p=max(0,min(1,(u-t0)/dd)); L.paste(0,(int((W-w)/2-20*PX+(w+44*PX)*p),0,W,H)); im=Image.composite(Image.new('RGB',(W,H),col),im,L)
    z=1+.012*u; cw,ch=W/z,H/z; im=im.resize((W,H),Image.BICUBIC,box=((W-cw)/2,(H-ch)/2,(W+cw)/2,(H+ch)/2)); return np.asarray(im,'f4')*vg(.24)*min(1,u/.12)*max(0,min(1,(D-u)/.25))
HF={}
def tape(v,flash=0):
    """a tailor's tape that shows how tall he is now, v inches"""
    k=(round(v*4),); 
    if k in HF: return HF[k]
    S=PX*1.0; w,h=round(330*S),round(118*S); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); L=lambda n: round(n*S)
    d.rounded_rectangle((L(4),L(4),w-L(4),h-L(4)),L(26),fill=(255,205,64,255),outline=(20,20,30,255),width=L(7))
    for i in range(-2,24):
        x=L(20)+ (i-(v%1))*L(14); big=(int(v)+i)%4==0
        if L(18)<x<w-L(18): d.line((x,h-L(12),x,h-L(38 if big else 26)),fill=(20,20,30,255),width=max(1,L(4)))
    n=int(round(v)); t=f'{n//12} ft {n%12} in' if n>=12 else f'{n} inch'; f=ImageFont.truetype(FD+'kalam-latin-700.ttf',L(56)); tw=d.textlength(t,font=f); d.text(((w-tw)/2,L(4)),t,font=f,fill=(20,20,30,255)); HF[k]=im
    if len(HF)>400: HF.pop(next(iter(HF)))
    return im
def hud(x,s,t):
    v0,v1,*o=s['hud']; D=s['t1']-s['t0']; u=t-s['t0']; w=(o[0] if o else .15)*D; dr=o[1] if len(o)>1 else .30; e=max(0,min(1,(u-w)/dr)); e=e*e*(3-2*e); v=v0+(v1-v0)*e; im=tape(v); c=1.70; q=min(1,u/.22); y=1+(c+1)*(q-1)**3+c*(q-1)**2; q2=max(0,min(1,(D-u)/.14)); y*=q2
    z=1+.16*math.exp(-max(0,u-w)*6)*(u>=w and v0!=v1); 
    if z>1.01: im=im.resize((round(im.size[0]*z),round(im.size[1]*z)),Image.BILINEAR)
    X=W-round(56*PX)-im.size[0]+round((z-1)*150*PX); Y=round(-170*PX+(170+46)*PX*y)
    def paste(im,X,Y):
        a=np.asarray(im,'f4'); h,w_=a.shape[:2]; y0,y1=max(0,Y),min(H,Y+h); x0,x1=max(0,X),min(W,X+w_)
        if y1<=y0 or x1<=x0: return
        a=a[y0-Y:y1-Y,x0-X:x1-X]; al=a[...,3:4]/255; x[y0:y1,x0:x1]=x[y0:y1,x0:x1]*(1-al)+a[...,:3]*al
    paste(im,X,Y); dv=round(v1-v0)
    if dv and w<=u<w+1.1:
        r=(u-w)/1.1; txt=f'{dv:+d}'.replace('-','\u2212'); f=ImageFont.truetype(FD+'kalam-latin-700.ttf',round(104*PX)); g=Image.new('RGBA',(round(330*PX),round(170*PX)),(0,0,0,0)); d=ImageDraw.Draw(g); a=int(255*min(1,(1-r)*2.5)); d.text((round(150*PX)-d.textlength(txt.replace('\u2212','-'),font=f)/2,round(8*PX)),txt.replace('\u2212','-'),font=f,fill=(230,40,48,a) if dv<0 else (30,160,70,a),stroke_width=round(9*PX),stroke_fill=(255,255,255,a)); paste(g,W-round(56*PX)-round(330*PX),round((176-46*(1-(1-r)**3))*PX))
    return x
def encode(s,a,b,d,out,src=None):
    """src: a function that gives the picture of frame f; without it the pictures are files in d"""
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','15','-preset','medium','-bf','0','-g','48','-pix_fmt','yuv420p','-video_track_timescale','12288','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
    for f in range(a,b):
        t=f/24
        if s.get('card'): x=card(s,t)
        elif s.get('white'):
            q=(f-a)/max(1,b-a-1); x=np.full((H,W,3),252.*(1-.0*q),'f4'); 
        else: x=grade(Image.fromarray(src(f)) if src else Image.open(f'{d}/f{f:05d}.png').convert('RGB'),s,t)
        if s.get('hud'): x=hud(np.array(x),s,t)
        p.stdin.write(np.clip(x+GR[(f//2)%6],0,255).astype('u1').tobytes())
    p.stdin.close(); assert p.wait()==0
