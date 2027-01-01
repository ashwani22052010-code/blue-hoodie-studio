"""The cast, built in 3D from the owner's model sheets (sheets/*.webp). What each one looks like and does: CHARACTERS.md.
Person is a Char: same poses, same gestures (written for the hero's size and fitted to every body), other bodies, clothes, hair and faces.
Measures are in head radii, taken from the sheets."""
import math,cairo,numpy as np,bpy
import faces,hands
from toon import *
from toon import _s
import toon   # the star import above brought a function of the same name
from faces import pface,EXPR,LAY
TAU=math.tau; R=math.radians; GR=(.60,.60,.63)
# ================================================================== shapes
def sheet(S,th=.05):
    """a surface (n,k,3) with a thickness: cloth, collars, brims, straps, hair. One closed grid, so it gets its own ink line"""
    S=np.asarray(S,float); N_=np.cross(np.gradient(S,axis=0),np.gradient(S,axis=1)); N_/=np.linalg.norm(N_,axis=2,keepdims=True)+1e-9; t=np.asarray(th)/2; A,B=S+N_*t,S-N_*t
    return np.concatenate([np.concatenate([S[:1],S[:1,::-1]],1),np.concatenate([A,B[:,::-1]],1),np.concatenate([S[-1:],S[-1:,::-1]],1)])
def suv(U,V,flip=False,inner=(.5,.985)):
    """texture coordinates for a sheet: picture outside, lining inside"""
    O=np.stack([U,V],-1); I=np.broadcast_to(np.array(inner),O.shape); G=np.concatenate([I,O[:,::-1]] if flip else [O,I],1); return np.concatenate([G[:1],G,G[-1:]])
def smooth(P,k=3):
    P=np.array(P,float)
    for _ in range(k): P[1:-1]=.5*P[1:-1]+.25*(P[:-2]+P[2:])
    return P
def spl(P,n):
    """a smooth curve through the points"""
    P=np.asarray(P,float); m=len(P); t=np.linspace(0,m-1,n); i=np.clip(t.astype(int),0,m-2); f=(t-i)[:,None]; Q=np.concatenate([2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]]); a,b,c,d=Q[i],Q[i+1],Q[i+2],Q[i+3]; return .5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f**2+(-a+3*b-3*c+d)*f**3)
def tip(P,r,m=12,n=18,ry=None,side=(1,0,0),pw=1.): # a lock of hair: thick, then pointed
    P=spl(P,n); t=np.linspace(0,1,n); k=np.interp(t,np.linspace(0,1,len(r)),r); return sweep(P,k,None if ry is None else k*ry,m,side=side,cap=(1,1))
def ring(z,rx,ry,r,m=48,k=12,y=0,tilt=0,ex=2.):
    """a hoop: headbands, cuffs, collars"""
    a=np.linspace(0,TAU,m+1); P=np.stack([rx*np.sin(a),-ry*np.cos(a),a*0],1)@rot(tilt,0,0).T+[0,y,z]; return sweep(P,r if not hasattr(r,'__len__') else r[0],None if not hasattr(r,'__len__') else r[1],k,side=rot(tilt,0,0)@np.array([0,0,1.]),cap=(0,0),ex=ex)
def on_head(x,z,r=1.): y=-np.sqrt(np.maximum(0,1-x*x-z*z)); return np.stack([x*r,y*r,z*r],-1)
def flower(c,n,r,up=(0,0,1)):
    c=np.asarray(c,float); n=np.asarray(n,float)/np.linalg.norm(n); s=np.cross(up,n); s/=np.linalg.norm(s); u=np.cross(n,s); M=np.stack([s,n,u],1); return [blob(c+M@np.array([math.cos(b)*r*.62,0,math.sin(b)*r*.62]),(r*.40,r*.22,r*.40),M,8,12) for b in(np.arange(5)/5*TAU+math.pi/2)],blob(c+n*r*.16,(r*.26,r*.2,r*.26),M,8,12)
# ================================================================== drawn cloth
INKC=(.135,.045,.42)
class Cloth:
    """flat drawing wrapped round the body: x across the front (or back) in head radii, z up from the hem, 0..2.62"""
    W,H=2048,1024
    def __init__(k,w=None,h=None): k.W,k.H=w or k.W,h or k.H; k.s=cairo.ImageSurface(cairo.FORMAT_ARGB32,k.W,k.H); k.c=cairo.Context(k.s); k.c.set_line_cap(1); k.c.set_line_join(1); k.lin=INKC
    def X(k,x,b=0): a=math.asin(max(-1,min(1,x/.97))); return (a+(math.pi if b else 0)+math.pi)/TAU*k.W
    def Y(k,z): return k.H*(1-z/2.62*.955)
    def path(k,P,b=0,close=False,n=8):
        P=[P[0]]+[(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n) for p,q in zip(P,P[1:]+(P[:1] if close else [])) for i in range(1,n+1)]; k.c.new_path(); [(k.c.new_sub_path(),[k.c.line_to(k.X(x,b)-o,k.Y(z)) for x,z in P],close and k.c.close_path()) for o in((0,k.W) if b else (0,))]
    def poly(k,P,fill=None,wd=9,col=None,b=0,a=1.):
        k.path(P,b,True)
        if fill is not None: k.c.set_source_rgba(*fill,a) if len(fill)==3 else k.c.set_source_rgba(*fill); k.c.fill_preserve()
        if wd: k.c.set_source_rgba(*(col or (*INKC,1))); k.c.set_line_width(wd); k.c.stroke()
        k.c.new_path()
    def line(k,P,wd=9,col=None,b=0,curve=True):
        if curve and len(P)>2: P=[tuple(p) for p in spl(np.array(P,float),24)]
        k.path(P,b,n=6 if len(P)<8 else 1); k.c.set_source_rgba(*(col or (*INKC,1))); k.c.set_line_width(wd); k.c.stroke()
    def band(k,z0,z1,col): k.c.set_source_rgba(*col) if len(col)==4 else k.c.set_source_rgb(*col); k.c.rectangle(0,k.Y(z1),k.W,k.Y(z0)-k.Y(z1)); k.c.fill()
    def hoop(k,z,wd=11,col=None): k.c.set_source_rgba(*(col or (*INKC,1))); k.c.set_line_width(wd); k.c.move_to(0,k.Y(z)); k.c.line_to(k.W,k.Y(z)); k.c.stroke()
    def ticks(k,z0,z1,n=72,col=None,wd=4): 
        k.c.set_source_rgba(*(col or (*INKC,.55))); k.c.set_line_width(wd)
        for i in range(n): x=(i+.5)/n*k.W; k.c.move_to(x,k.Y(z1)); k.c.line_to(x,k.Y(z0)); k.c.stroke()
    def dot(k,x,z,r,col,wd=6,b=0): k.c.new_path(); k.c.arc(k.X(x,b),k.Y(z),r,0,7); k.c.set_source_rgb(*col); k.c.fill_preserve(); k.c.set_source_rgb(*INKC); k.c.set_line_width(wd); k.c.stroke()
    def lining(k,col): k.c.set_source_rgb(*col); k.c.rectangle(0,0,k.W,k.H*.036); k.c.fill()
def dk(c,k=.55): return tuple(x*k for x in c)
def lt(c,k=.4): return tuple(x+(1-x)*k for x in c)
BP=[(0,1),(.58,1),(.74,.86),(.74,.63),(.64,.51),(.76,.40),(.76,.14),(.60,0),(0,0),(0,.16),(.10,.16),(.10,.84),(0,.84)]; BH=([(.32,.80),(.50,.80),(.50,.62),(.32,.62)],[(.32,.40),(.52,.40),(.52,.20),(.32,.20)])
def letterB(k,cx,cz,h,fill,b=0,edge=None):
    f=lambda P,g=0:[(cx+((x-.38)*(1+g))*h,cz+((z-.5)*(1+g))*h) for x,z in P]
    if edge: k.poly(f(BP,.26),edge,9,b=b)
    k.poly(f(BP),fill,10,b=b); [k.poly(f(q),edge or k.base,8,b=b) for q in BH]
def mark_(k,ch,cx,cz,h,fill):
    """K for Keshu, P for Parthu, on the pocket"""
    P=dict(K=[(.0,0),(.0,1),(.24,1),(.24,.62),(.56,1),(.86,1),(.46,.54),(.90,0),(.58,0),(.24,.42),(.24,0)],P=[(.10,0),(.10,1),(.52,1),(.74,.94),(.84,.76),(.80,.56),(.62,.42),(.35,.40),(.35,0)])[ch]; q=lambda L:[(cx+(x-.45)*h,cz+(z-.5)*h) for x,z in L]; k.poly(q(P),fill,13)
    if ch=='P': k.poly(q([(.35,.60),(.35,.82),(.50,.82),(.60,.71),(.50,.60)]),k.base,8)
def folds(k,base,bust=False):
    return      # clean cloth, nothing on it that is not needed (owner, 2026-12-28)
    s=(*dk(base,.50),.75)
    for q in(-1,1): k.line([(q*.90,1.62),(q*.80,1.42),(q*.74,1.18)],8); k.line([(q*.34,.62),(q*.46,.52),(q*.60,.50)],6,s)
    if bust: k.line([(-.52,1.30),(-.25,1.18),(0,1.20)],8,s); k.line([(.02,1.20),(.28,1.18),(.52,1.30)],8,s)
    k.line([(-.35,.75),(-.05,.85),(.25,1.05)],8,s,1)
def vneck(k,shirt,z0,wd=.44,edge=None,band=.0,bcol=None):
    """shirt front showing in a V"""
    if band: k.poly([(-wd-band,2.7),(0,z0-band*1.7),(wd+band,2.7)],bcol,9)
    k.poly([(-wd,2.7),(0,z0),(wd,2.7)],shirt,10); k.line([(0,2.62),(0,z0+.02)],6,(*INKC,.7)); [k.dot(.035,z,6,lt(shirt,.3),3) for z in(2.30,2.05) if z>z0+.12]
def weave(c,w,h,base,step=9):
    """the knit of the cloth: only seen from close"""
    return      # off since 2026-12-28: the owner wants clean, smooth cloth; from afar the knit shimmered
    c.save(); c.set_line_width(2.2); c.set_line_cap(1)
    for col,o_ in(((*dk(base,.72),.055),0),((*lt(base,.30),.03),step/2)):
        c.set_source_rgba(*col)
        for j in range(int(h/step/1.3)+1):
            for i in range(int(w/step)+1): x=i*step+(j%2)*step/2+o_; y=j*step*1.3; c.move_to(x,y); c.line_to(x+step*.30,y+step*.55)
        c.stroke()
    c.restore()
def crease(k,P,wd,col,b=0,n=26):
    """a fold: a soft wedge of shadow that is thick in the middle and runs out at both ends"""
    p=spl(np.array(P,float),n); t=np.gradient(p,axis=0); s=np.stack([-t[:,1],t[:,0]],1); s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9; q=np.sin(np.linspace(0,math.pi,n))**.8*wd; k.poly([tuple(x) for x in p]+[tuple(x) for x in (p-s*q[:,None])[::-1]],col[:3],0,b=b,a=col[3])
def hoodie_tex(base,o):
    k=Cloth(3072,1536); k.base=base; c=k.c; D=dk(base,.62); deep=(*D,.62); sew=(*lt(base,.34),.85); f=k.W/2048
    weave(c,k.W,k.H,base)
    # the hem: ribs between two seams
    k.hoop(.235,8.5*f)
    # the pocket, with its opening on both sides
    E=[(-.47,1.06),(.47,1.06),(.53,.88),(.70,.60),(.72,.26),(-.72,.26),(-.70,.60),(-.53,.88)]; k.poly([(x,z) for x,z in E],None,9*f)
    # no stitches, no tint: the cloth has one colour only (owner, 2026-12-29)
    if o.get('mark'): mark_(k,o['mark'],.0,.62,.50,_s(o.get('markc','#FFD23C')))
    return k.s
def body_tex(kind,base,o):
    k=Cloth(); k.base=base; L=lin; D=dk(base); s=lambda h:_s(h); hem=.24
    if kind=='hoodie':
        return hoodie_tex(base,o)
    if kind=='track':
        folds(k,base,True); k.hoop(hem); w=(.86,.90,.91); k.line([(0,0),(0,2.62)],26,curve=False); k.line([(0,0),(0,2.62)],13,(*w,1),curve=False); k.c.set_dash([9,9]); k.line([(0,0),(0,2.62)],4,(.35,.40,.42,1),curve=False); k.c.set_dash([]); k.poly([(-.05,2.18),(.05,2.18),(.07,1.98),(-.07,1.98)],w,8)
        for q in(-1,1): k.line([(q*.72,.52),(q*.52,.92)],28,curve=False); k.line([(q*.72,.52),(q*.52,.92)],15,(.93,.96,.96,1),curve=False)
    elif kind in('tee','undertee'):
        g=(*dk(base,.80),1); k.line([(-.40,2.30),(0,2.14),(.40,2.30)],9); k.line([(-.38,2.22),(0,2.05),(.38,2.22)],5,(*dk(base,.65),.9)); k.line([(-.22,.62),(.02,.85),(.22,1.15)],7,g); k.line([(-.12,.36),(.08,.48),(.24,.70)],6,g); k.line([(-.25,.8),(0,.7),(.3,.75)],7,g,1); folds(k,base)
    elif kind=='sweater':
        folds(k,base); k.hoop(.21)
    elif kind=='cardigan':
        folds(k,base); sh=s(o.get('shirt','#E7DDC4')); vneck(k,sh,1.60,.42,band=.10,bcol=base); k.hoop(.27); [k.line([(q*.095,0),(q*.095,1.44)],9,curve=False) for q in(-1,1)]; [k.dot(0,z,13,lt(base,.12),6) for z in(.13,.45,.78,1.10,1.40)]
        for q in(-1,1): k.line([(q*.50,2.62),(q*.30,2.05),(q*.10,1.46)],5,(*INKC,.6))
    elif kind=='vest':
        folds(k,base); sh=s(o.get('shirt','#EFE6CF')); vneck(k,sh,1.50,.40); k.line([(-.02,1.50),(-.02,.16)],8,curve=False); [k.dot(.07,z,12,lt(base,.15),6) for z in(.45,.85,1.25)]; pc=s(o['pants']); k.poly([(-.30,-.1),(-.24,.03),(-.12,.0),(0,.20),(.12,.0),(.24,.03),(.30,-.1)],pc,8)
    elif kind=='sweatervest':
        folds(k,base); vneck(k,s(o.get('shirt','#C8B8DB')),1.86,.44,band=.12,bcol=base); k.hoop(.23)
        for q in(-1,1): [k.line([(q*(.54-.054*i),2.56-.105*i),(q*(.455-.054*i),2.50-.105*i)],5,(*INKC,.6),curve=False) for i in range(8)]
    elif kind=='shirt':
        folds(k,base); k.line([(0,0),(0,2.6)],7,(*INKC,.7),curve=False); [k.dot(q*.16,z,9,(.97,.97,.98),5) for q in(-1,1) for z in(1.95,1.55)]
    elif kind=='blouse': folds(k,base,True); k.line([(-.40,2.36),(0,2.22),(.40,2.36)],9); k.line([(-.36,2.27),(0,2.13),(.36,2.27)],5,(*D,.9))
    return k.s
def jacket_tex(kind,base,o):
    k=Cloth(); k.base=base; D=dk(base); k.lining(dk(base,.62) if kind!='leather' else (.17,.16,.20)); y=_s('#F2D489'); cr=(.93,.90,.68)
    if kind=='zip':        # the orange jacket
        k.hoop(.25); k.line([(-.85,1.95),(0,1.92),(.85,1.95)],7,(*D,1),1); k.line([(-.25,.75),(.05,.62),(.35,.78)],8,(*D,1),1)
        for q in(-1,1):
            k.poly([(q*.52,1.92),(q*.80,1.92),(q*.80,1.52),(q*.66,1.44),(q*.52,1.52)],None,8); k.line([(q*.52,1.80),(q*.66,1.70),(q*.80,1.80)],7,curve=False); k.line([(q*.84,.36),(q*.66,.86)],24,curve=False); k.line([(q*.84,.36),(q*.66,.86)],12,(*lt(base,.10),1),curve=False); k.line([(q*.92,1.6),(q*.86,1.4),(q*.84,1.15)],7)
    if kind=='varsity':
        for z,c in((0,base),(.07,cr),(.12,D),(.17,cr),(.22,D)): k.band(z,z+.05,c)
        k.hoop(.30); k.hoop(.02,8)
        for q in(-1,1): k.poly([(q*.32,0),(q*.50,0),(q*.50,.30),(q*.32,.30)],base,8); k.line([(q*.86,.46),(q*.62,.98)],34,curve=False); k.line([(q*.86,.46),(q*.62,.98)],19,(*cr,1),curve=False); [k.dot(q*.41,z,12,cr,6) for z in(.15,.55,1.0,1.45,1.90)]
        letterB(k,.64,1.62,.50,y); letterB(k,0,1.50,1.15,y,1,(.90,.92,.62)); k.line([(-.30,.62),(0,.70),(.28,.86)],7,(*D,1),1)
    if kind=='leather':
        g=(.36,.37,.43,1); k.hoop(.22,9); [k.poly([(q*.52,.03),(q*.60,.03),(q*.60,.20),(q*.52,.20)],base,6,(.4,.4,.46,1)) for q in(-1,1)]
        for q in(-1,1):
            k.line([(q*.88,.55),(q*.62,1.02)],22,curve=False); k.line([(q*.88,.55),(q*.62,1.02)],10,(.72,.73,.78,1),curve=False); k.line([(q*.80,1.75),(q*.62,1.42),(q*.58,1.15)],9,g); k.line([(q*.90,1.3),(q*.86,1.05),(q*.88,.8)],7,g); k.line([(q*.70,2.12),(q*.86,1.95)],7,g)
        k.line([(-.85,1.98),(0,1.92),(.85,1.98)],8,g,1); k.line([(-.55,.45),(-.55,1.92)],7,g,1); k.line([(.55,.45),(.55,1.92)],7,g,1); k.line([(-.3,.9),(0,1.0),(.25,1.2)],8,g,1)
    if kind=='brown':      # grandpa's
        k.hoop(.25)
        for q in(-1,1): k.poly([(q*.62,.62),(q*.88,.66),(q*.88,.50),(q*.62,.46)],lt(base,.05),7); [k.line([(q*x,.50),(q*x,.62)],4,(*INKC,.6),curve=False) for x in(.68,.75,.82)]; k.line([(q*.56,2.4),(q*.66,1.8),(q*.62,1.2)],8,(*D,1)); k.line([(q*.92,1.6),(q*.86,1.4),(q*.84,1.15)],7)
        k.line([(-.25,.75),(.05,.65),(.35,.8)],8,(*D,1),1)
    return k.s
def sleeve(kind,base,o):
    """u: round the arm, .75 = outside; v: shoulder 0 .. wrist 1"""
    w,h=512,1024; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(1); D=dk(base); K=lambda a=1:c.set_source_rgba(*INKC,a); y=lambda v:h*(1-v)
    def hoop(v,wd=15): K(); c.set_line_width(wd); c.move_to(0,y(v)); c.line_to(w,y(v)); c.stroke()
    def band(v0,v1,col): c.set_source_rgb(*col) if len(col)==3 else c.set_source_rgba(*col); c.rectangle(0,y(v1),w,y(v0)-y(v1)); c.fill()
    if kind=='track': [ (c.set_source_rgb(.95,.98,.98),c.rectangle(w*u,0,w*.045,h),c.fill()) for u in(.665,.765)]; band(.89,1.03,base)
    if kind=='varsity': [band(.885+.026*i,.911+.026*i,b) for i,b in enumerate((_s('#1BB16B'),(.93,.90,.68),D if 0 else dk(_s('#1BB16B')),(.93,.90,.68),_s('#1BB16B')))]
    if 0: K(.55); c.set_line_width(5); [(c.move_to(w*i/22,y(.89)),c.line_to(w*i/22,y(.985)),c.stroke()) for i in range(22)]
    if kind=='armhole': band(0,.075,_s(o['top'])); hoop(.08,12)
    if kind!='plain': hoop(.885 if kind!='armhole' else .87,13)
    K(); c.rectangle(0,0,w,14); c.fill(); c.set_line_width(7)
    if kind=='leather': c.set_source_rgba(.36,.37,.43,1); c.set_line_width(9); [(c.move_to(w*a,y(b)),c.curve_to(w*(a+.02),y(b+.05),w*(a+.02),y(b+.1),w*(a-.01),y(b+.15)),c.stroke()) for a,b in((.7,.12),(.4,.30),(.8,.62),(.3,.66))]
    for x0 in():      # no folds drawn at the elbow: it bends by itself now
        for dx,dy,l in((0,0,.13),(.03,.035,.10)): c.move_to((x0+dx)*w,y(.52+dy)); c.curve_to((x0+dx+l*.4)*w,y(.50+dy),(x0+dx+l*.8)*w,y(.51+dy),(x0+dx+l)*w,y(.535+dy)); c.stroke()
    return s
def leg_tex(kind,base,o):
    w,h=512,1024; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(1); weave(c,w,h,base,7); D=dk(base,.62); y=lambda v:h*(1-v); K=lambda a=1:c.set_source_rgba(*INKC,a)
    if kind=='track': [(c.set_source_rgb(.95,.98,.98),c.rectangle(w*u,0,w*.040,h),c.fill()) for u in(.675,.765)]
    if kind=='trouser': c.set_source_rgba(*D,1); c.set_line_width(6); c.move_to(w*.5,y(.10)); c.line_to(w*.5,y(.95)); c.stroke()
    if kind=='rips':
        for x,v in((.44,.52),(.46,.55),(.43,.58)): c.set_source_rgba(.62,.66,.70,1); c.set_line_width(7); c.move_to(w*x,y(v)); c.line_to(w*(x+.12),y(v+.008)); c.stroke()
    c.set_source_rgba(*D,1); c.set_line_width(8)
    for a,b,q in((.30,.49,.16),(.33,.53,.10),(.60,.86,.18),(.26,.90,.2)): c.move_to(w*a,y(b)); c.curve_to(w*(a+q*.4),y(b-.012),w*(a+q*.7),y(b-.01),w*(a+q),y(b+.008)); c.stroke()
    K(); c.set_line_width(7); c.move_to(w*.60,y(.0)); c.curve_to(w*.66,y(.06),w*.74,y(.09),w*.80,y(.09)); c.stroke()
    return s
def knit(base,w=1024,h=512):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(1); c.set_source_rgba(*dk(base,.66),.95); c.set_line_width(5); n=30
    for i in range(n):
        x=w*(i+.5)/n; 
        if i%3==1: [(c.move_to(x-9,h*j/15),c.curve_to(x+10,h*(j+.35)/15,x-10,h*(j+.65)/15,x+9,h*(j+1)/15),c.stroke()) for j in range(15)]
        else: [(c.move_to(x-13,h*(j+.1)/13),c.line_to(x,h*(j+.65)/13),c.line_to(x+13,h*(j+.1)/13),c.stroke()) for j in range(13)]
    return s
def hair_tex(col,n=26,seed=1):
    w,h=1024,512; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(1); r=np.random.default_rng(seed)
    for i in range(n): x=r.uniform(0,w); a,b=sorted(r.uniform(.30,.95,2)); d=r.uniform(-25,25); dark=i%2; c.set_source_rgba(*(dk(col,.74) if dark else lt(col,.65)),.9); c.set_line_width(4.5); c.move_to(x,h*(1-a)); c.curve_to(x+d,h*(1-a-(b-a)*.3),x+d,h*(1-a-(b-a)*.6),x+d*.3,h*(1-b)); c.stroke()
    return s
# ================================================================== heads: hair, hats, glasses (head space, radius 1)
def hairline(front,back,n=300):
    """front: points (x,z) seen from the front, left to right; back: (degrees round, degrees down from the crown)"""
    F=np.concatenate([np.linspace(p,q,24) for p,q in zip(front[:-1],front[1:])]); x,z=F[:,0],F[:,1]; y=-np.sqrt(np.maximum(1e-6,1-x*x-z*z)); A=np.arctan2(x,-y); T=np.arccos(np.clip(z,-1,1)); B=np.array([(R(a),R(t)) for a,t in back]+[(-R(a),R(t)) for a,t in back if a<179.9]+[(-math.pi,R(back[-1][1]))]); A=np.concatenate([A,B[:,0]]); T=np.concatenate([T,B[:,1]]); i=np.argsort(A,kind='stable'); a=np.linspace(-math.pi,math.pi,n,endpoint=False); return a,np.interp(a,A[i],T[i],period=TAU)
def cap(a,H,th,n=24,lift=None):
    """a shell of hair or cloth from the crown down to the line H"""
    m=len(a); G=np.zeros((n+3,m,3)); UV=np.zeros((n+3,m,2)); UV[...,0]=np.arange(m)/m
    for i in range(n+3):
        u=min(1,i/(n-1)); t=.003+u*H; k=th(a,t,u) if callable(th) else th*np.sin(min(1,u*3+.25)*math.pi/2); k=k*(1 if i<n else (.62,.28,-.05)[i-n]); r=1+k; G[i]=np.stack([r*np.sin(t)*np.sin(a),-r*np.sin(t)*np.cos(a),r*np.cos(t)],-1); UV[i,:,1]=min(.99,u)
    return G,UV
def frame3d(sd,cx,cz,w,h,rad,r,off=.10,n=40,wrap=.30):
    """one glasses rim, standing a little in front of the face"""
    e=2/rad; a=np.linspace(0,TAU,n+1); x=cx*sd+w*np.sign(np.cos(a))*np.abs(np.cos(a))**e; z=cz+h*np.sign(np.sin(a))*np.abs(np.sin(a))**e; return np.stack([x,-(1.0+off-wrap*x*x),z],1),r
def glasses(kind,L):
    ey=L['ey']; ex=L['ex']+.03; g=[]; T=dict(thin=(.30,.24,3.6,.021),round=(.285,.285,2.,.021),thick=(.375,.285,4.2,.044),shades=(.385,.27,3.4,.050))[kind]; w,h,rad,r=T; ex=max(ex,w+.075); cz=ey-(.0 if kind!='thin' else .02); key='frame'; ol=.45 if r>.03 else .12; Yf=lambda x:-(1.10-.30*x*x)
    for sd in(-1,1):
        P,_=frame3d(sd,ex,cz,w,h,rad,r); g.append((sweep(P,r,r*1.15,10,side=(0,1,0),cap=(0,0)),key,None,ol))
        x0=ex+w; z1=cz+h*(.55 if r>.03 else .25); g.append((sweep(spl([(sd*(x0-.02),Yf(x0),z1),(sd*(x0+.10),Yf(x0)+.06,z1),(sd*1.035,-.40,z1-.01),(sd*1.06,.02,z1-.03),(sd*1.03,.17,z1-.14)],14),r*.95,r*1.1,8,side=(0,0,1)),key,None,ol))
        if kind=='shades':
            a=np.linspace(0,TAU,29)[:-1]; e=2/rad; S=np.stack([np.stack([ex*sd+k*w*np.sign(np.cos(a))*np.abs(np.cos(a))**e,-(1.09-.30*(ex*sd+k*w*np.cos(a))**2),cz+k*h*np.sign(np.sin(a))*np.abs(np.sin(a))**e],1) for k in(.001,.5,.98)]); B=S.copy(); B[:,:,1]+=.03; U=np.stack([.5+(S[...,0]-ex*sd)/w*.49,.5+(S[...,2]-cz)/h*.49],-1); G=np.concatenate([S,B[::-1]]); g.append((G,'lens',np.concatenate([U,U[::-1]]),None))
    b=ex-w; g.append((sweep(spl([(-b-.01,Yf(b),cz+h*.35),(0,-1.125,cz+h*.52),(b+.01,Yf(b),cz+h*.35)],9),r,m=8,side=(0,0,1)),key,None,ol)); return g
def lens_tex():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,256,256); c=cairo.Context(s); g=cairo.LinearGradient(0,0,0,256); g.add_color_stop_rgb(0,.10,.10,.12); g.add_color_stop_rgb(1,.30,.31,.35); c.set_source(g); c.paint(); c.set_source_rgba(.62,.64,.70,.9)
    for x,w in((95,30),(150,14)): c.move_to(x+70,20); c.line_to(x+70+w,20); c.line_to(x-30+w,225); c.line_to(x-30,225); c.close_path(); c.fill()
    return s
def tache(kind,z):
    """a moustache: two brushed halves"""
    g=[]
    for sd in(-1,1):
        P=dict(walrus=[(sd*.015,-.99,z+.10),(sd*.17,-1.03,z+.085),(sd*.33,-.99,z-.01),(sd*.47,-.92,z-.125)],handle=[(sd*.015,-1.0,z+.05),(sd*.18,-1.04,z+.045),(sd*.36,-1.0,z-.045),(sd*.53,-.91,z-.02),(sd*.60,-.86,z+.085)])[kind]; g.append((tip(P,(.085,.125,.105,.018) if kind=='walrus' else (.06,.105,.085,.055,.010),14,20,.62,side=(0,0,1)),'tache',None,.62))
    return g
def head_parts(o,L):
    """returns {'fix': grids that move with the head, 'pony': grids that swing, 'pivot': where they swing}"""
    h=o.get('hair'); f=[]; pony=[]; piv=(0,.6,.7); add=lambda *x:f.append(x)
    w='hair'
    def edge(a,H,k): pass      # lines.py draws the line where the hair begins; the old tube came through the head in dashes
    if h=='flick':          # rocker: bald ball with three flicks in front
        for P,r in(([(.10,-.42,.90),(.20,-.50,1.10),(.42,-.52,1.22)],(.15,.13,.02)),([(.26,-.50,.82),(.42,-.58,1.0),(.66,-.56,1.06)],(.15,.12,.02)),([(.36,-.58,.72),(.56,-.64,.80),(.74,-.60,.84)],(.12,.09,.015))): add(tip(P,r,12,14),w,None,1)
    if h in('short','side','curly'):      # everybody else in town
        F=dict(short=[(-.97,-.02),(-.95,.20),(-.84,.44),(-.55,.66),(-.25,.74),(0,.72),(.25,.75),(.55,.66),(.84,.44),(.95,.20),(.97,-.02)],side=[(-.97,-.02),(-.95,.22),(-.86,.42),(-.62,.52),(-.20,.60),(.22,.72),(.34,.82),(.52,.70),(.84,.44),(.95,.20),(.97,-.02)],curly=[(-.97,.02),(-.95,.24),(-.82,.48),(-.50,.66),(0,.72),(.50,.66),(.82,.48),(.95,.24),(.97,.02)])[h]; a,H=hairline(F,[(84,96),(100,106),(140,116),(180,120)],300)
        G,UV=cap(a,H,lambda a,t,u:(.07+.11*np.clip(np.cos(t),0,1)**.8)*np.sin(min(1,u*3+.25)*math.pi/2)+.008*np.sin(a*13)*u); add(G,w,UV,1); [add(blob((sd*1.0,.04,-.08),(.10,.13,.17),rot(0,0,sd*.35),10,16),'skin',None,.8) for sd in(-1,1)]
        if h=='short': [add(tip([(x,-.55,.86),(x+.06,-.74,1.02),(x+.20,-.80,1.10)],(.15,.13,.02),12,14),w,None,1) for x in(-.36,-.12,.12)]
        if h=='side': add(tip([(.34,-.52,.90),(.0,-.78,.92),(-.40,-.80,.76),(-.72,-.66,.56)],(.10,.20,.19,.02),14,18),w,None,1)
        if h=='curly': r_=np.random.default_rng(3); [add(blob((1.02*math.sin(q)*math.sin(t),-1.02*math.sin(q)*math.cos(t),1.02*math.cos(q)),(.23,.23,.20),None,10,14),w,None,1) for q,t in [(.15,0)]+[(.55,j*1.05) for j in range(6)]+[(.95,j*.63+.3) for j in range(10) if abs(((j*.63+.3+math.pi)%(2*math.pi))-math.pi)>.0]]
    if h=='sporty':
        a=np.linspace(-math.pi,math.pi,96,endpoint=False); T=rot(R(-17),0,0)
        S=np.stack([np.stack([k*np.sin(t)*np.sin(np.append(a,math.pi)),-k*np.sin(t)*np.cos(np.append(a,math.pi)),k*np.cos(t)*np.ones(97)],1) for t,k in((R(60),1.035),(R(66),1.065),(R(76),1.065),(R(83),1.035))]).transpose(1,0,2)@T.T; add(sheet(S,.05),'band',None,1)
        c=np.array([0,.60,.80]); piv=tuple(c); pony=[(ring(0,.17,.17,.075,24,10)@rot(R(-38),0,0).T+c*1.03,'tie',None,1),(tip([c*1.0,(.05,.92,1.22),(.16,1.42,1.14),(.26,1.60,.62),(.30,1.50,.08),(.44,1.52,-.34)],(.15,.30,.33,.29,.19,.012),16,26),w,None,1),(tip([(.12,1.36,.70),(.40,1.52,.30),(.52,1.46,-.05),(.66,1.46,-.22)],(.12,.18,.11,.01),12,16),w,None,1)]
    if h in('mother','sister','close'):
        F=dict(mother=[(-.93,-.20),(-.90,.05),(-.80,.34),(-.62,.60),(-.40,.80),(-.27,.62),(-.10,.48),(.10,.37),(.11,.62),(.28,.48),(.50,.36),(.72,.27),(.86,.18),(.93,-.10)],sister=[(-.95,-.22),(-.92,-.02),(-.82,.17),(-.66,.32),(-.48,.53),(-.34,.70),(-.22,.55),(-.06,.42),(.10,.31),(.11,.55),(.26,.42),(.46,.31),(.66,.23),(.86,.15),(.92,.0),(.95,-.22)],close=[(-.93,-.25),(-.86,-.05),(-.78,.20),(-.60,.42),(-.33,.68),(-.22,.45),(-.08,.24),(-.07,.52),(.10,.32),(.28,.12),(.29,.36),(.46,.20),(.66,.06),(.84,.0),(.93,-.25)])[h]
        bk=dict(mother=[(82,116),(100,128),(130,134),(180,134)],sister=[(84,104),(96,112),(120,140),(180,152)],close=[(84,104),(100,112),(130,128),(180,132)])[h]; a,H=hairline(F,bk,360); top=dict(mother=.20,sister=.055,close=.115)[h]; sid=dict(mother=.10,sister=.045,close=.085)[h]
        def th(a,t,u): k=sid+(top-sid)*np.clip(np.cos(t),0,1)**1.3; return k*np.sin(min(1,u*3+.25)*math.pi/2)+.010*np.sin(a*11)*u
        G,UV=cap(a,H,th); add(G,w,UV,1); edge(a,H,1.0+.6*sid)
        if h!='sister' or 1:
            for sd in(-1,1): add(blob((sd*1.0,.04,-.08),(.10,.13,.17),rot(0,0,sd*.35),10,16),'skin',None,.8)
    if h=='mother':          # wavy ends that turn out, a bow behind, a flower
        for sd in(-1,1):
            for P,r in(([(sd*.90,.22,-.30),(sd*1.02,.18,-.62),(sd*1.03,.10,-.90),(sd*1.28,.04,-1.06)],(.20,.25,.20,.015)),([(sd*.74,.52,-.42),(sd*.84,.52,-.80),(sd*.82,.44,-1.02),(sd*1.0,.40,-1.18)],(.24,.28,.21,.015)),([(sd*.42,.74,-.45),(sd*.44,.78,-.84),(sd*.34,.72,-1.10),(sd*.44,.72,-1.24)],(.25,.29,.22,.02))): add(tip(P,r,14,18),w,None,1)
        add(tip([(0,.84,-.40),(0,.92,-.80),(0,.84,-1.08),(.05,.84,-1.24)],(.25,.30,.24,.02),14,18),w,None,1)
        if o.get('plain'): pt,md=[],None
        else: pt,md=flower(on_head(np.array(.70),np.array(.50))*1.17,on_head(np.array(.62),np.array(.40)),.235); [add(x,'petal',None,.7) for x in pt]; md is not None and add(md,'pin',None,.6)
        for sd in(-1,1): add(tip([(0,1.10,-.16),(sd*.15,1.17,-.12),(sd*.30,1.12,-.16)],(.03,.13,.105),12,12,.5,side=(0,0,1)),'bow',None,.8)
        add(blob((0,1.15,-.16),(.07,.07,.08),None,8,12),'bow',None,.8)
    if h=='sister':
        for sd in(-1,1):
            for j,q in enumerate((-.09,.09)): add(blob((sd*(.77+q*.55),-.10,.70-q*.9),(.125,.125,.125),None,10,14),'tie',None,1)
            for P,r in(([(sd*.82,-.04,.70),(sd*1.05,.0,.94),(sd*1.30,.02,.98),(sd*1.52,.0,.86)],(.10,.22,.20,.01)),([(sd*.84,0,.68),(sd*1.10,.04,.76),(sd*1.36,.05,.70),(sd*1.54,.02,.52)],(.10,.21,.18,.01)),([(sd*.84,0,.66),(sd*1.06,.02,.62),(sd*1.24,.03,.52),(sd*1.40,.0,.32)],(.09,.18,.14,.01))): add(tip(P,r,12,16),w,None,1)
        n=on_head(np.array(.50),np.array(.47)); add(blob(n*1.10,(.075,.06,.175),rot(0,.42,.55),10,14),'clip',None,.7)
    if h=='close':
        for sd in(-1,1): add(tip([(sd*.80,-.50,.18),(sd*.92,-.44,-.18),(sd*.90,-.44,-.62),(sd*.74,-.48,-1.10)],(.09,.135,.125,.010),12,20,.55,side=(0,1,0)),w,None,1)
        c=np.array([.40,.52,.76]); c/=np.linalg.norm(c); piv=tuple(c); q=c*1.08; pony=[(ring(0,.155,.155,.075,24,10)@rot(R(-34),R(24),0).T+q*1.02,'tie',None,1),(tip([q,(.70,.88,1.18),(1.05,1.02,1.12),(1.26,1.02,.66),(1.26,.98,.10),(1.20,.94,-.26),(1.44,.90,-.46)],(.14,.29,.33,.31,.24,.17,.012),16,28),w,None,1),(tip([(1.05,1.0,1.05),(1.32,1.04,.95),(1.46,1.0,.62)],(.14,.14,.01),12,14),w,None,1)]
    if h=='grandma':
        a,H=hairline([(-.96,-.30),(-.90,-.05),(-.78,.18),(-.56,.42),(-.28,.60),(0,.76),(.28,.60),(.56,.42),(.78,.18),(.90,-.05),(.96,-.30)],[(84,122),(100,132),(130,140),(180,142)]); G,UV=cap(a,H,lambda a,t,u:(.10+.045*np.clip(np.cos(t),0,1)-.05*np.exp(-(a/.10)**2)*(1-u*.3))*np.sin(min(1,u*3+.25)*math.pi/2)+.012*np.sin(a*9)*u); add(G,w,UV,1); edge(a,H,1.05)
        for sd in(-1,1): add(blob((sd*1.0,.0,-.20),(.09,.12,.15),rot(0,0,sd*.35),10,16),'skin',None,.7)
        add(ring(1.10,.30,.28,.085,28,10,y=.30,tilt=R(-14)),'band',None,.9); add(blob((0,.36,1.36),(.46,.42,.36),rot(-.2,0,0),16,28),w,uvgrid(blob((0,0,0),1,None,16,28)),1)
        for P in([(-.10,.28,1.34),(-.74,.10,1.20)],[(.02,.30,1.40),(.50,.18,1.80)]): add(sweep(np.linspace(*P,5),.026,m=8),'pin',None,.55)
        pt,md=flower((-.86,.05,1.18),(-.35,-1,.1),.20); [add(x,'petal',None,.6) for x in pt]; add(md,'pin',None,.5); add(blob((.52,.17,1.83),(.06,.06,.06),None,8,10),'pin',None,.6)
    if h in('dad','grandpa'):    # a horseshoe of hair, bald on top
        a=np.linspace(R(74),R(286),46); u=np.linspace(0,1,9); fl=h=='grandpa'; ab=np.abs(a-math.pi); t0=np.interp(ab,[0,.9,1.5,1.85],[R(70),R(62),R(56),R(60)]); t1=np.interp(ab,[0,.8,1.25,1.5,1.72,1.85],[R(122),R(120),R(112),R(96),R(92),R(84)]); sm_=lambda v:[v:=np.convolve(np.pad(v,2,mode='edge'),(.1,.2,.4,.2,.1),'valid') for _ in range(4)][-1]; t0,t1=sm_(t0),sm_(t1); t=t0[:,None]+(t1-t0)[:,None]*u; k=1.0+(.115+(.04*np.abs(np.sin(a*7))[:,None] if fl else 0))*np.sin(u*math.pi)**.45*np.sin(np.clip((1.85-ab)/.25,0,1)*math.pi/2)[:,None]**.6+.012; S=np.stack([k*np.sin(t)*np.sin(a)[:,None],-k*np.sin(t)*np.cos(a)[:,None],k*np.cos(t)],-1); add(sheet(S,.05),w,suv(np.broadcast_to(np.linspace(0,1,46)[:,None],t.shape),np.broadcast_to(u,t.shape)),1)
        add(blob((0,-1.0,L['ey']-.235),(.105,.13,.10),None,12,18),'skin',None,.42)
        for sd in(-1,1): add(blob((sd*1.0,.10,-.12),(.075,.11,.15),rot(0,0,sd*.3),10,16),'skin',None,.7)
    if h=='beanie':
        T=rot(R(-21),0,0); a=np.linspace(-math.pi,math.pi,120,endpoint=False); G,UV=cap(a,np.full(120,R(74)),lambda a,t,u:.11+.42*np.clip(np.cos(t),0,1)**1.6+.012*np.cos(a*20)*u*(u<.99),18); P=G@T.T; P[...,1]+=.12*np.clip(G[...,2]-.5,0,1); add(P,w,UV,1)
        A=np.append(a,math.pi); rr=lambda t,k:np.stack([(k+.014*np.cos(A*20))*np.sin(t)*np.sin(A),-(k+.014*np.cos(A*20))*np.sin(t)*np.cos(A),k*np.cos(t)*np.ones(121)],1); S=np.stack([rr(t,k) for t,k in((R(60),1.16),(R(64),1.215),(R(72),1.205),(R(80),1.18),(R(84),1.09))]).transpose(1,0,2)@T.T; add(sheet(S,.05),'cuff',suv(np.broadcast_to(np.linspace(0,1,121)[:,None],S.shape[:2]),np.broadcast_to(np.linspace(0,1,5),S.shape[:2])),1)
    if h=='cap':                 # worn back to front
        T=rot(R(-13),0,0); a=np.linspace(-math.pi,math.pi,240,endpoint=False); H=np.full(240,R(77)); aw=.42; q=np.abs(a)<aw; H=np.where(q,R(77)-R(39)*np.sqrt(np.clip(1-(a/aw)**2,0,1)),H); G,UV=cap(a,H,lambda a,t,u:.085+.03*np.cos(t)**2,22); add(G@T.T,w,UV,1)
        A=np.linspace(-aw*1.12,aw*1.12,15); S=np.stack([np.stack([1.075*np.sin(t)*np.sin(A),-1.075*np.sin(t)*np.cos(A),1.075*np.cos(t)*np.ones(15)],1) for t in(R(66),R(77))]).transpose(1,0,2)@T.T; add(sheet(S,.05),'strap',None,.8); [add(blob(1.105*np.array([math.sin(R(71.5))*math.sin(b),-math.sin(R(71.5))*math.cos(b),math.cos(R(71.5))])@T.T,(.018,.018,.018),None,6,8),'ink2',None,.1) for b in(-.2,0,.2)]
        add(blob((0,.24,1.09),(.13,.13,.07),rot(.2,0,0),8,16),w,None,.9)
        b=np.linspace(-1.02,1.02,25); L_=np.linspace(0,1,6); B0=np.stack([1.06*np.sin(R(77))*np.sin(math.pi-b),-1.06*np.sin(R(77))*np.cos(math.pi-b),1.06*np.cos(R(77))*np.ones(25)],1)@T.T; out=np.stack([np.sin(b)*.10,np.cos(b)*.86*np.cos(b*.8)**.6,-.56*np.cos(b*.9)**.7-.05*b*b],1); S=B0[:,None]+out[:,None]*L_[None,:,None]+np.array([0,0,.10])[None,None]*(np.sin(L_*math.pi)[None,:,None]); add(sheet(S,.06),'bill',None,1)
    if h=='turban':              # wound cloth, layer over layer, one end hangs down
        add(blob((0,.06,.50),(.98,.98,.62),rot(-.10,0,0),20,40),w,None,1)
        for i,(z,r_,k,tl) in enumerate(((.40,1.00,.21,.16),(.60,.97,.22,-.20),(.82,.82,.22,.24),(1.02,.60,.21,-.14))): add(ring(z,r_*.98,r_,(k,k*.78),44,14,y=.06,tilt=tl-.10),w if i%2==0 else 'band',None,1)
        add(blob((.10,-.02,1.20),(.34,.36,.20),None,12,20),w,None,.8); add(blob((0,-.98,.62),(.10,.07,.13),None,10,14),'pin',None,.6)
        add(sheet(np.array([[(x+.30+.05*np.sin(j*1.3),1.00+.10*np.sin(j*.8),.30-.24*j) for x in(-.20,-.07,.07,.20)] for j in range(7)]),.06),w,None,.8)
    if h=='sprout':              # the hero as a child: two little hairs that stand up
        add(tip([(.0,-.06,.96),(-.03,-.10,1.12),(-.13,-.14,1.25),(-.27,-.15,1.29)],(.050,.060,.052,.008),10,16),w,None,.8); add(tip([(.05,-.04,.96),(.09,-.07,1.09),(.19,-.09,1.17),(.31,-.09,1.17)],(.042,.050,.042,.007),10,16),w,None,.8)
    if h=='bobble':              # a child's knitted hat with ear flaps and a big bobble
        T=rot(R(-12),0,0); a=np.linspace(-math.pi,math.pi,120,endpoint=False); ear=np.exp(-((np.abs(a)-1.72)/.30)**2); G,UV=cap(a,R(66)+R(38)*ear,lambda a,t,u:.09+.34*np.clip(np.cos(t),0,1)**1.7+.014*np.cos(a*18)*u,20); add(G@T.T,w,UV,1)
        A=np.append(a,math.pi); H_=np.append(R(66)+R(38)*ear,R(66)+R(38)*ear[0]); rr=lambda d,k:np.stack([k*np.sin(H_+d)*np.sin(A),-k*np.sin(H_+d)*np.cos(A),k*np.cos(H_+d)],1); add(sheet(np.stack([rr(d,k) for d,k in((R(-8),1.09),(R(-6),1.15),(R(0),1.15),(R(3),1.07))]).transpose(1,0,2)@T.T,.05),'cuff',None,1)
        add(blob((0,.30,1.52),(.30,.30,.29),None,14,20),'band',None,1); r_=np.random.default_rng(4); [add(tip([np.array([0,.30,1.52])+.20*v,np.array([0,.30,1.52])+.31*v,np.array([0,.30,1.52])+.36*v],(.07,.06,.01),6,8),'band',None,.4) for v in [(lambda q:q/np.linalg.norm(q))(r_.normal(size=3)) for _ in range(26)]]
        for sd in(-1,1): add(sweep(spl([(sd*.98,-.10,-.42),(sd*1.0,-.20,-.72),(sd*.90,-.34,-1.02)],8),.035,m=8),'band',None,.5); add(blob((sd*.89,-.35,-1.10),(.09,.09,.10),None,8,12),'band',None,.6); [add(blob((sd*(.86+.05*math.sin(j)),-.30+.02*j,-.62-.19*j),(.13,.13,.13),None,12,16),'lock',None,.7) for j in range(4)]; add(blob((sd*.88,-.22,-1.36),(.07,.07,.06),None,8,12),'tie',None,.6); add(tip([(sd*.88,-.22,-1.38),(sd*.90,-.22,-1.52),(sd*.92,-.22,-1.66)],(.06,.11,.01),8,12),'lock',None,.6)
    if h in('flatcap','flatcap2'):             # flatcap2: the hair reaches from under the cap down to the neck, seen from behind it is hair and no visor
                                 # Grandpa's cap: soft, a little over one ear, white hair under it
        T=rot(R(9),R(4),0); prof=[(.02,1.02),(.42,1.00),(.86,.88),(1.14,.66),(1.18,.48),(1.08,.36),(.96,.36)]; A=np.linspace(-math.pi,math.pi,64,endpoint=False); add(np.stack([np.stack([rr*np.sin(A),-rr*np.cos(A)*1.04+.02,(z+.10*np.cos(A)*(-1)*(rr>.5))*np.ones(64)],1) for rr,z in prof])@T.T+[0,0,.12],w,None,1); add(blob((0,.02,1.15),(.10,.10,.05),None,8,14),w,None,.6)
        b=np.linspace(-.95,.95,21); L_=np.linspace(0,1,6); B0=np.stack([1.05*np.sin(b),-1.05*np.cos(b),.47+0*b],1); out=np.stack([np.sin(b)*.14,-np.cos(b)*.46*np.cos(b*.8)**.5,-.12*np.cos(b*.9)],1); add(sheet(B0[:,None]+out[:,None]*L_[None,:,None],.07),'bill',None,1)
        a=np.linspace(R(72),R(288),40); u=np.linspace(0,1,8); ab=np.abs(a-math.pi); t0=R(58 if h=='flatcap' else 30); t1=np.interp(ab,[0,1.2,1.6,1.9],[R(116),R(108),R(92),R(74)] if h=='flatcap' else [R(134),R(126),R(100),R(74)]); t=t0+(t1-t0)[:,None]*u; k=1.0+(.10+.03*np.abs(np.sin(a*7))[:,None])*np.sin(u*math.pi)**.45+.01; add(sheet(np.stack([k*np.sin(t)*np.sin(a)[:,None],-k*np.sin(t)*np.cos(a)[:,None],k*np.cos(t)],-1),.05),'lock',None,1); [add(blob((sd*1.0,.06,-.10),(.08,.11,.15),rot(0,0,sd*.3),10,16),'skin',None,.7) for sd in(-1,1)]
    if h=='kerchief':            # a scarf tied behind, dark hair parted in front
        a,H=hairline([(-.96,-.10),(-.92,.12),(-.80,.36),(-.50,.62),(0,.80),(.50,.62),(.80,.36),(.92,.12),(.96,-.10)],[(84,100),(110,112),(140,124),(180,130)]); G,UV=cap(a,H,lambda a,t,u:.05*np.sin(min(1,u*3+.25)*math.pi/2)); add(G,'lock',UV,1); T=rot(R(-20),0,0)
        a2,H2=hairline([(-.97,.16),(-.90,.42),(-.66,.70),(-.30,.90),(0,.95),(.30,.90),(.66,.70),(.90,.42),(.97,.16)],[(82,86),(100,108),(130,132),(180,142)]); G,UV=cap(a2,H2,lambda a,t,u:(.10+.05*np.clip(np.cos(t),0,1)+.014*np.sin(a*8)*u)*np.sin(min(1,u*3+.25)*math.pi/2)); add(G,w,UV,1); q=np.append(np.arange(len(a2)),0); P=np.stack([1.10*np.sin(H2)*np.sin(a2),-1.10*np.sin(H2)*np.cos(a2),1.10*np.cos(H2)],1)[q]; add(sweep(P,.045,m=8),'band',None,.5)
        for sd in(-1,1): add(tip([(0,1.02,-.45),(sd*.18,1.20,-.62),(sd*.30,1.26,-.98)],(.08,.17,.05),10,14,.5),w,None,.9); add(blob((sd*1.0,-.02,-.16),(.08,.11,.14),rot(0,0,sd*.3),10,16),'skin',None,.7); add(ring(-.36,.10,.10,.022,18,8,y=0)@rot(R(80),0,0).T+[sd*1.03,-.06,-.02],'pin',None,.3)
    if h=='boycap':              # a railway boy: soft cap, brown hair under it, very big ears
        T=rot(R(-8),R(-3),0); prof=[(.02,1.10),(.45,1.08),(.90,.95),(1.16,.72),(1.17,.52),(1.08,.40),(.97,.40)]; A=np.linspace(-math.pi,math.pi,64,endpoint=False); add(np.stack([np.stack([rr*np.sin(A),-rr*np.cos(A)*1.03+.02,z*np.ones(64)],1) for rr,z in prof])@T.T+[0,0,.04],w,None,1); add(blob((0,0,1.16),(.09,.09,.05),None,8,14),w,None,.6)
        b=np.linspace(-.92,.92,21); L_=np.linspace(0,1,6); B0=np.stack([1.06*np.sin(b),-1.06*np.cos(b),.42+0*b],1)@T.T; out=np.stack([np.sin(b)*.12,-np.cos(b)*.44*np.cos(b*.8)**.5,-.10*np.cos(b*.9)],1); add(sheet(B0[:,None]+out[:,None]*L_[None,:,None],.07),'bill',None,1)
        a,H=hairline([(-.97,-.02),(-.95,.20),(-.86,.40),(-.40,.52),(0,.56),(.40,.52),(.86,.40),(.95,.20),(.97,-.02)],[(84,96),(100,108),(140,118),(180,122)],300); G,UV=cap(a,H,lambda a,t,u:(.05+.02*np.abs(np.sin(a*9))*u)*np.sin(min(1,u*3+.25)*math.pi/2)); add(G,'lock',UV,1); [add(tip([(x,-.86,.52),(x*1.3,-.98,.34),(x*1.5+.05,-.97,.16)],(.09,.12,.01),10,12),'lock',None,.7) for x in(-.42,-.12,.22)]
        for sd in(-1,1): add(blob((sd*1.10,-.02,-.06),(.13,.25,.30),rot(0,0,sd*.5),14,22),'skin',None,1.); add(blob((sd*1.17,-.10,-.06),(.07,.14,.18),rot(0,0,sd*.5),10,16),'skin',None,.4)
    if h=='helmet':              # space helmet, the golden visor pushed up
        a,H=hairline([(-.80,-.62),(-.92,-.2),(-.90,.20),(-.72,.52),(-.38,.70),(0,.75),(.38,.70),(.72,.52),(.90,.20),(.92,-.2),(.80,-.62)],[(62,140),(80,150),(110,156),(180,158)],300); G,UV=cap(a,H,lambda a,t,u:.24+.02*np.cos(t),26); add(G,w,UV,1); q=np.append(np.arange(len(a)),0); P=np.stack([1.22*np.sin(H)*np.sin(a),-1.22*np.sin(H)*np.cos(a),1.22*np.cos(H)],1)[q]; m_=np.abs(np.append(a,math.pi))<1.35; add(sweep(P[m_],.085,m=10),'band',None,.9)
        A=np.linspace(-1.05,1.05,21); add(sheet(np.stack([np.stack([1.32*np.sin(t)*np.sin(A),-1.32*np.sin(t)*np.cos(A),1.32*np.cos(t)*np.ones(21)],1) for t in np.linspace(R(18),R(52),7)]),.05),'lock',None,1)
        for sd in(-1,1): add(sweep(np.array([[sd*1.12,-.02,.02],[sd*1.34,-.02,.02]]),[.24,.20],m=20,side=(0,1,0)),'band',None,.9)
    if h=='tufts':               # the toymaker: bald, wild white hair at the sides
        r_=np.random.default_rng(7)
        for sd in(-1,1):
            for i in range(15): p=r_.uniform(-.9,1.3); q=r_.uniform(-.38,.36); c0=np.array([sd*np.cos(p)*.96,np.sin(p)*.96,q]); c0/=np.linalg.norm(c0); add(tip([c0*.98,c0*1.17+[0,0,.05],c0*1.34+[0,.02,r_.uniform(-.02,.16)]],(.17,.20,.03),14,20),w,None,.8)
            add(blob((sd*1.0,-.16,-.08),(.09,.13,.17),rot(0,0,sd*.35),10,16),'skin',None,.8)
        add(tip([(.0,-.20,.98),(.10,-.12,1.16),(.30,-.02,1.24)],(.05,.08,.01),8,10),w,None,.5)
    if o.get('beard'):           # from ear to ear under the mouth, combed into points
        kd=o['beard']; n_=33; A=np.linspace(-1.50,1.50,n_); u=np.linspace(0,1,8); ab=np.abs(A); t0=np.interp(ab,[0,.30,.50,.8,1.2,1.5],[R(134),R(132),R(127),R(124),R(116),R(92)]); t1=np.interp(ab,[0,.5,.9,1.3,1.5],[R(166),R(160),R(147),R(126),R(104)]); t=t0[:,None]+(t1-t0)[:,None]*u; long_=dict(short=.16,full=.34,trim=.015)[kd]; k=1.0+(.05+long_*np.sin(np.clip(u,0,1)*math.pi*.62)*np.clip(1.25-ab*.62,.25,1)[:,None])*(1+.10*np.abs(np.sin(A*7))[:,None]); S=np.stack([k*np.sin(t)*np.sin(A)[:,None],-k*np.sin(t)*np.cos(A)[:,None],k*np.cos(t)-.05*u*(kd=='full')],-1); kd=='full' and [add(blob(np.array([1.03*math.sin(q)*math.sin(p),-1.03*math.sin(q)*math.cos(p),1.03*math.cos(q)]),(r_,r_*.8,r_*.95),rot(0,0,p),14,20),'beard',None,.9) for p,q,r_ in [(p_,R(148-20*abs(p_)**1.2),.24-.05*abs(p_)) for p_ in np.linspace(-1.3,1.3,9)]+[(p_,R(162),.22) for p_ in(-.6,-.2,.2,.6)]]; add(sheet(S,.06),'beard',suv(np.broadcast_to(np.linspace(0,1,n_)[:,None],t.shape),np.broadcast_to(u,t.shape)),1)
    if h=='chef':
        prof=[(.80,.52),(.85,.62),(.86,.95),(.86,1.20)]; A=np.linspace(-math.pi,math.pi,48,endpoint=False); G=np.stack([np.stack([rr*np.sin(A),-rr*np.cos(A),z*np.ones(48)+(-.05*np.cos(A) if i<2 else 0)],1) for i,(rr,z) in enumerate([(.02,.52)]+prof+[(.02,1.22)])]); T=rot(R(-3),0,0); add(G@T.T,'hat',None,1)
        for i in range(6): b=i/6*TAU+.5; add(blob((math.sin(b)*.66,-math.cos(b)*.62,1.42),(.50,.48,.40),None,14,22),'hat',None,1)
        add(blob((0,0,1.60),(.78,.74,.50),None,16,28),'hat',None,1)
    if o.get('tache'): [add(*x) for x in tache(o['tache'],L['tz'])]
    return dict(fix=f,pony=pony,pivot=piv)
def neckphones():
    g=[]; a=np.linspace(R(38),R(322),34); P=np.stack([.60*np.sin(a),-.56*np.cos(a),.10*np.cos(a)*0+.06*np.sin(a/2)],1); g.append((sweep(P,.06,.10,12,side=(0,0,1)),'dark',None,.9))
    for s in(-1,1): M=rot(-.30,0,s*.55); c=np.array([s*.41,-.56,-.05]); g+=[(blob(c,(.235,.115,.27),M,14,22),'dark',None,1),(blob(c+M@np.array([0,-.09,0]),(.17,.07,.195),M,12,20),'metal',None,.8)]
    return g
def phones(on='head'):
    """headphones, over the ears or round the neck"""
    g=[]; a=np.linspace(-1.42,1.42,28); r=1.13; P=np.stack([r*np.sin(a),a*0+.02,r*np.cos(a)],1); g.append((sweep(P,.055,.12,12,side=(0,1,0)),'dark',None,.9))
    b=np.linspace(-1.2,1.2,3)
    for sd in(-1,1): M=rot(0,sd*math.pi/2,0); g+= [(blob((sd*1.10,.02,.0),(.115,.27,.31),None,14,22),'dark',None,1),(blob((sd*1.19,.02,.0),(.085,.20,.235),None,12,20),'metal',None,.8),(sweep(np.array([[sd*1.12,.02,.42],[sd*1.14,.02,.22]]),.07,.10,10,side=(0,1,0)),'metal',None,.7)]
    return g
# ================================================================== feet
def small_grids(kind='sneaker'):
    """a small clean shoe: white sole with a bumper at the toe, one smooth upper, two laces. 0 rubber, 1 cloth, 2 sole, 3 ink, 4 lace"""
    y=np.array([.44,.30,.10,-.12,-.34,-.56,-.74,-.88]); W=np.array([.285,.315,.325,.335,.350,.345,.300,.215]); Hh=np.array([.56,.60,.58,.50,.39,.30,.245,.19]); z0=.17
    ip=lambda q,V:np.interp(-np.asarray(q,float),-y,V); sm=lambda q,V:sum(ip(np.asarray(q,float)+d,V)*k for d,k in((-.10,.25),(0,.5),(.10,.25)))
    def on(q,a,gr=0.):
        q=np.asarray(q,float); a=np.asarray(a,float); s,c=np.sin(a),np.cos(a); return np.stack([(sm(q,W)+gr)*np.sign(s)*abs(s)**.88,q,z0+(sm(q,Hh)+gr)*np.sign(c)*abs(c)**.88],-1)
    A=np.arange(28)/28*math.tau-math.pi; q=np.linspace(.36,-.78,20); G=np.stack([on(np.full(28,v),A) for v in q]); G[...,2]=np.where(G[...,2]<z0,z0+(G[...,2]-z0)*.10,G[...,2])
    def end(R,d,cap):
        c=np.array([0,R[0,1],z0+.10]); o=[]
        for t in(.35,.7,1.05,1.35,1.56): X=c+(R-c)*math.cos(t); X[:,1]=R[0,1]+d*cap*math.sin(t); o.append(X)
        return np.stack(o)
    up=np.concatenate([end(G[0],1,.10)[::-1],G,end(G[-1],-1,.13)]); ys=np.linspace(.38,-.80,18); low=kind!='sneaker'; h=.105 if not low else .070; ws=sm(ys,W)
    sole=sweep(np.stack([ys*0,ys,ys*0+h],1),ws+(.045 if not low else .030),np.full(18,h),32,side=(1,0,0),cap=(1.25,1.6),ex=3.4)
    if not low: f=np.clip((-.36-sole[...,1])/.46,0,1); f=f*f*(3-2*f); sole[...,2]+=f*np.clip(sole[...,2]/h,0,1)*.085      # the bumper climbs over the toes
    g=[(sole,0 if not low else 2),(up,1)]
    for i,q0 in enumerate((-.22,-.37)): t=np.linspace(-1,1,11); g.append((sweep(on(q0+0*t,t*.60,.022-.010*abs(t)),.028,m=10,cap=(.9,.9)),4 if not low else 3,None,.5))
    return g
def leather_grids(): return small_grids('leather')
def flat_grids(low=True):
    y=np.linspace(.34,-.92,14); w=np.interp(y,[-.92,-.7,-.35,0,.34],[.20,.27,.27,.21,.20]); hh=np.interp(y,[-.92,-.7,-.4,-.1,.34],[.07,.12,.10,.13,.20]) if low else np.interp(y,[-.92,-.7,-.4,-.1,.34],[.10,.17,.21,.20,.24]); g=[(sweep(np.stack([y*0,y,y*0+.05],1),w+.015,np.full(14,.05),20,side=(1,0,0),cap=(1.4,1.6),ex=3.),2),(sweep(np.stack([y*0,y,.06+hh*.6],1),w,hh+.04,20,side=(1,0,0),cap=(1.1,1.5)),1)]
    q=np.linspace(.20,-.52,10); g.append((sweep(np.stack([q*0,q,np.interp(q,[-.52,-.2,.2],[.16,.27,.42])],1),np.interp(q,[-.52,-.2,.2],[.15,.175,.17]),np.interp(q,[-.52,-.2,.2],[.07,.15,.22]),16,side=(1,0,0)),0)); return g
# ================================================================== the person
BODY=dict(leg=.80,tor=.90,arm=None,w=.92,d=.94,hand=.95,shoe=.92,aw=.96,lw=.92,neck=1.30,bust=0.,belly=0.,seat=0.,hipw=1.,cp=0.,form='boy',slw=1.,nk=.25)
VV=np.array([0,.061,.099,.19,.36,.534,.70,.78,.87,.935,1.])
FORM=dict(boy=([.79,.785,.78,.765,.735,.70,.665,.635,.57,.45,.30],[.60,.60,.60,.595,.58,.555,.525,.495,.435,.36,.28]),girl=([.775,.76,.75,.72,.665,.64,.635,.61,.54,.42,.28],[.57,.565,.56,.55,.52,.505,.50,.475,.42,.34,.27]),kid=([.83,.825,.82,.80,.765,.72,.665,.625,.54,.42,.30],[.68,.68,.68,.675,.66,.62,.56,.52,.45,.37,.29]),stout=([.90,.90,.90,.895,.875,.825,.745,.69,.60,.46,.32],[.70,.705,.71,.715,.71,.67,.60,.55,.47,.38,.30]))      # 2026-12-28: clothes lie on the body, straight down to a clean hem
def P_(**k): return k
def close_fit(PEOPLE):
    """everybody: a short neck, small shoes, arms and legs like tubes, nothing that blows up round the body (owner, 2026-12-28)"""
    for o in PEOPLE.values():
        if o.get('fit'): continue
        o['fit']=1; b=o['b']=dict(o['b']); b['neck']=min(b.get('neck',1.30),1.05); b['shoe']=b.get('shoe',.92)*.80; b['belly']=b.get('belly',0.)*.45; b['bust']=b.get('bust',0.)*.7; b['seat']=0.
        o.pop('shawl',None)
        if o.get('skirt'): k=o.pop('skirt'); o['pants']=o.get('pants') or k['col']; o['legs']='straight' if o.get('tache') else 'slim'      # nobody wears a wide skirt any more: trousers in the same colour (owner, 2026-12-29); 2026-12-30: on every woman, Grandma too, they lie close on the leg
# legs='slim': trousers that lie on the leg down to the ankle (all women)
PEOPLE=dict(
 boy=P_(b=dict(neck=1.05,leg=.665,tor=.78,w=.95,d=.98,hand=1.08,shoe=1.04,aw=1.0,lw=1.0),sc=1.33,top='#1159F0',cloth='hoodie',pants='#2B3A66',legs='straight',shoe='#2E74F2',string='#5CCBF5',lay=dict(er=1.42,ex=.37,ey=.0,by=.47,my=-.48,brow=1.12)),
 sporty=P_(b=dict(leg=.895,tor=.79,w=.80,d=.86,form='girl',bust=.07,aw=.86,lw=.86,hipw=.94,hand=.90,shoe=.90),sc=1.09,top='#128A8A',cloth='track',slv='track',pants='#128A8A',legs='jogger',legt='track',shoe='#F4F5F8',lace='#C9CCD6',hair='sporty',hairc='#FFFFFF',cols=dict(band='#00C2C2',tie='#0E9C9C'),collar='stand',under='#FFFFFF',lay=dict(ey=-.07,by=.18,my=-.53,bl=1.,cy=-.32,lash=0)),
 rocker=P_(b=dict(leg=.785,tor=.95,w=.90,d=.92),sc=1.14,top='#5E5168',cloth='undertee',jacket='leather',jc='#1E1E24',gap=(.44,.42,.46),slv='leather',slc='#1E1E24',pants='#33343F',legs='roll',roll='#6E717C',shoe='#26262C',hair='flick',hairc='#FFFFFF',collar='lapel',lay=dict(ey=.0,by=.36,my=-.46,er=.92),wear=['neckphones']),
 grandma=P_(b=dict(leg=.68,tor=.62,w=.96,d=1.0,form='stout',arm=.72,aw=.92,lw=.94,hand=.92,shoe=.92,cp=.05),sc=1.21,top='#8C5AA6',cloth='cardigan',shirt='#F3E8F4',slv='rib',pants='#4F5B86',legs='slim',shoe='#8A4A33',feet='leather',hair='grandma',hairc='#C9C9CC',cols=dict(band='#6C5B7B',pin='#B9A184',petal='#F0C9B4'),glass='round',lay=dict(ey=-.14,by=.14,my=-.62,cx=.66,cy=-.44,bl=1.,er=.98,wr=2,brow=.72)),
 chef=P_(b=dict(leg=.74,tor=.70,w=1.08,d=1.08,form='stout',arm=.80,belly=.10,shoe=1.),sc=1.29,top='#F7F7FA',cloth='shirt',sleeve='rolled',pants='#5A6B7C',legs='straight',shoe='#7A4A2C',feet='leather',hair='chef',hairc='#FFFFFF',tache='handle',tachec='#BDBEC3',scarf='#E23E57',apron=dict(col='#FFFFFF',drop=1.42),lay=dict(ey=.10,by=.42,my=-.58,tz=-.27,er=.92)),
 cool=P_(b=dict(leg=.81,tor=.96,w=.89,d=.92),sc=1.12,top='#FBFBFD',cloth='tee',jacket='zip',jc='#D2691E',gap=(.40,.39,.36),slv='band',slc='#D2691E',pants='#343A40',legs='straight',legt='rips',shoe='#D2691E',hair='beanie',hairc='#D2691E',collar='flap',lay=dict(ey=-.05,by=.24,my=-.50)),
 mother=P_(b=dict(leg=.80,tor=.80,w=.84,d=.92,form='girl',bust=.10,aw=.92,lw=.92,hand=.92,shoe=.98),sc=1.21,top='#F05454',cloth='sweater',slv='rib',pants='#2F5F94',legs='slim',shoe='#F4F5F8',hair='mother',hairc='#FFFFFF',cols=dict(bow='#FFC83B',petal='#F9A06B',pin='#FFD65C'),collar='crew',lay=dict(ey=-.10,by=.23,my=-.52,cx=.55,cy=-.33,bl=1.,brow=.85,ex=.34,er=1.12)),
 father=P_(b=dict(leg=.78,tor=.84,w=.96,d=.98,form='boy',aw=1.0,lw=.98,shoe=1.02,hand=1.02),sc=1.27,top='#5E9A57',cloth='sweater',slv='rib',pants='#38465A',legs='straight',shoe='#7A4A2C',feet='leather',hair='side',hairc='#4A3024',collar='crew',lay=dict(ey=-.03,by=.33,my=-.50,er=1.06,ex=.36,brow=1.15)),      # 2026-12-29: young (about 38), dark hair; 2026-12-30: no beard, a smooth face (owner)
 grandpa=P_(b=dict(leg=.62,tor=.80,w=.94,d=.96,form='stout',aw=.98,lw=.98,cp=.09,shoe=.98,hand=1.0),sc=1.29,top='#B0713A',cloth='cardigan',shirt='#F4EAD2',slv='rib',pants='#4A4038',legs='straight',shoe='#6E4226',feet='leather',hair='grandpa',hairc='#D3D3D5',tache='walrus',tachec='#B9B9BC',glass='round',lay=dict(ey=-.04,by=.33,my=-.65,tz=-.45,bg=(.70,.70,.72),wr=2,er=.98,brow=.92)),
 sister=P_(b=dict(leg=.46,tor=.40,w=.70,d=.72,form='kid',arm=.62,aw=.62,lw=.72,hand=.60,shoe=.64,neck=1.10,nk=.22,hipw=.86),sc=1.115,top='#FBFBFD',cloth='tee',sleeve='short',overall='#FFC83B',pants='#FFC83B',legs='roll',roll='#FFDB82',shoe='#F05454',hair='sister',hairc='#FFFFFF',cols=dict(tie='#EE5A66',clip='#EE5A66'),lay=dict(ey=-.13,by=.17,my=-.50,cy=-.38,cx=.60,bl=1.,lash=1,brow=.72,ex=.385,er=1.02)),
 best=P_(b=dict(leg=.745,tor=.88,w=.94,d=.94),sc=1.17,top='#FBFBFD',cloth='tee',jacket='varsity',jc='#1BB16B',gap=(.27,.30,.37),slv='varsity',slc='#F2D48E',pants='#2F537A',legs='jogger',shoe='#1BB16B',lace='#F4C54A',hair='cap',hairc='#1BB16B',cols=dict(strap='#F4B93A',bill='#17995C'),collar='rib',lay=dict(ey=-.07,by=.25,my=-.52)),
 close=P_(b=dict(leg=.79,tor=.80,w=.80,d=.86,aw=.90,lw=.80,hipw=.92,hand=.90,shoe=.90),sc=1.12,top='#FFC83B',cloth='hoodie',pants='#4B749F',legs='roll',roll='#8FB2D6',shoe='#D8433E',string='#FFFFFF',hair='close',hairc='#FFFFFF',cols=dict(tie='#C9404E'),bag='#8A5A34',lay=dict(ey=-.12,by=.21,my=-.55,cx=.52,cy=-.36,bl=1.,lash=1,brow=.82)),
 nerd=P_(b=dict(leg=.765,tor=.86,w=.89,d=.92,aw=.88),sc=1.15,top='#5B3A7E',cloth='sweatervest',slv='armhole',slc='#C8B8DB',pants='#3D4352',legs='straight',shoe='#8A4B22',feet='leather',glass='thick',collar='shirt',shirt='#C8B8DB',pack='#3A3450',lay=dict(ey=-.06,by=.40,my=-.56,er=.86,ex=.42)))
ALIAS={}
STREAK=dict(top=0,jkt=0,slv=1.,pants=.8,top2=.8,pants2=0,skirt=.5,hair=.6,string=0,shirt=0)      # how strong the band of light on a piece is
def watch_grids(h=10,mi=10,s=36):
    """a wrist watch: arm along z, the face looks to +y. Leather strap with stitches, steel case with a ring of studs, cream dial, twelve marks, three hands, crown"""
    r=.158; g=[]; a=np.linspace(0,TAU,49); A=np.linspace(.34,TAU-.34,44)
    S=np.stack([np.stack([r*np.sin(A),r*np.cos(A),z*(1-.12*np.cos(A)**2)],1) for z in(-.062,-.03,0,.03,.062)],1); g.append((sheet(S,.020),'strap',None,.8))
    for z in(-.048,.048):
        for k in np.linspace(.42,TAU-.42,22): t=np.linspace(k-.045,k+.045,4); g.append((sweep(np.stack([(r+.0125)*np.sin(t),(r+.0125)*np.cos(t),t*0+z],1),.0042,m=5),'stitch',None,.01))
    Y=.150; D=lambda rad,y0,y1,e=.012,m=44: np.stack([np.stack([k*np.sin(np.arange(m)/m*TAU),np.full(m,y),k*np.cos(np.arange(m)/m*TAU)],1) for k,y in((.001,y0),(rad-e,y0),(rad,y0+e),(rad,y1-e),(rad-e,y1),(.001,y1))])
    g.append((D(.170,Y-.035,Y+.032),'steel',None,.9)); g.append((ring(0,.148,.148,.017,48,10)[...,[0,2,1]]+[0,Y+.034,0],'steelb',None,.6)); g.append((D(.134,Y+.020,Y+.036,.002),'dial',None,.2))
    for k in range(12):
        q=k/12*TAU; u=np.array([math.sin(q),0,math.cos(q)]); L=(.098,.122) if k%3 else (.088,.122); g.append((sweep(np.linspace(u*L[0],u*L[1],3)+[0,Y+.038,0],.0050 if k%3 else .0078,m=6),'hand_',None,.01))
    for k in range(60):
        if k%5: q=k/60*TAU; u=np.array([math.sin(q),0,math.cos(q)]); g.append((sweep(np.linspace(u*.114,u*.122,2)+[0,Y+.0375,0],.0020,m=4),'hand_',None,.01))
    for q,L,w,y,k_ in(((h%12+mi/60)/12,.066,.0095,.041,'hand_'),(mi/60,.104,.0072,.044,'hand_'),(s/60,.112,.0030,.048,'second')): q*=TAU; u=np.array([math.sin(q),0,math.cos(q)]); g.append((sweep(np.linspace(-u*.020,u*L,4)+[0,Y+y,0],w,.003,m=8,side=(math.cos(q),0,-math.sin(q))),k_,None,.01))
    g.append((blob((0,Y+.046,0),(.011,.007,.011),None,8,14),'second',None,.01)); g.append((sweep(np.array([[.165,Y,0],[.185,Y,0],[.202,Y,0]]),[.020,.024,.022],m=14,side=(0,1,0)),'steelb',None,.6))
    for sz in(-1,1):
        for sx in(-1,1): g.append((sweep(np.array([[sx*.070,Y-.004,sz*.140],[sx*.070,Y-.012,sz*.178],[sx*.066,Y-.045,sz*.186]]),[.022,.020,.016],m=12),'steel',None,.6))
    return [(np.asarray(x[0])[...,[2,1,0]] if x[1]!='strap' and x[1]!='stitch' else x[0],*x[1:]) for x in g]      # twelve o'clock looks along the strap
WMAT=dict(strap='#8A5426',stitch='#E9C99A',steel='#AEB6C6',steelb='#C9D0DC',dial='#FBF5E4',hand_='#1B2140',second='#E2543F')
class Person(Char):
    def __init__(c,name,who=None,wear=None):
        o=PEOPLE[who or name]; c.name=name; c.who=who or name; c.o=o; c.b=type('B',(),{**BODY,**o['b']})(); b=c.b; b.arm=b.arm or b.tor; c.pal=dict(PAL,hurt=0,**{k:o[k] for k in('top','pants','shoe') if k in o}); c.sc=o.get('sc',1); c.root=empty(name); c.lay={**LAY,**o.get('lay',{})}; c.on=set(o.get('wear',[]) if wear is None else wear); n=name; h=lin; cols=o.get('cols',{})
        fx,fy=FORM[b.form]; c.rx=lambda v:np.interp(v,VV,fx)*b.w; c.ry=lambda v:np.interp(v,VV,fy)*b.d; c.fb=lambda v:b.bust*np.exp(-((v-.63)/.13)**2)+b.belly*np.exp(-((v-.36)/.26)**2); c.bb=lambda v:b.seat*np.exp(-((v+.05)/.2)**2)
        def tn(k,col,sh=None,thr=.02,img=None,rim=None):
            b_=h(col); wt=min(_s(col))>.85; sd_=(.74,.66,.88) if wt else mul(b_,(.56,.56,.70)); hi=tuple(min(1,x*1.45+.022) for x in b_); rim=STREAK.get(k,.35) if rim is None else rim; M[k]=toon.toon(f'{k}_{n}',b_,sd_,thr,.05,img=img,rim=0 if wt else rim,rimc=hi)
        M=c.M={}
        def tex(k,surf): im=image(f'{k}_{n}',8,8); return put_image(im,surf)
        c.img=image('face_'+n,1024,1024); M['skin']=toon.toon('skin_'+n,h('#FCFAFF'),h('#D8CEEC'),-.30,.05); c.headm=toon.toon('head_'+n,h('#FFFDFF'),h('#E2D3F2'),-.34,.05,img=c.img,face=True)
        T=o['top']; tn('top',T,img=tex('body',body_tex(o['cloth'],_s(T),o)),thr=.04); tn('top2',T); sl=o.get('slc',T); tn('slv',sl,img=tex('slv',sleeve(o.get('slv','hood' if o['cloth']=='hoodie' else 'band'),_s(sl),o)),thr=.03); tn('string',o.get('string','#FFFFFF'),.6,-.2); pc=o.get('pants',T); tn('pants',pc,img=tex('leg',leg_tex(o.get('legt','plain'),_s(pc),o)),sh=.50,thr=.03); tn('pants2',pc,sh=.50); tn('white','#F1F1F5',.6,-.1); tn('roll',o.get('roll',pc))
        if o.get('jacket'): tn('jkt',o['jc'],img=tex('jkt',jacket_tex(o['jacket'],_s(o['jc']),o)),thr=.04); tn('jkt2',o['jc']); tn('zip','#B9BCC4',.6)
        if o.get('collar')=='rib': tn('ribc','#1BB16B',img=tex('ribc',_ribs(_s('#1BB16B'))))
        if o.get('shirt'): tn('shirt',o['shirt'])
        if o.get('under'): tn('under',o['under'])
        if o.get('skirt'): k=o['skirt']; tn('skirt',k['col'],img=tex('skirt',_skirt(_s(k['col'])))); 
        if o.get('shawl'): tn('shawl',o['shawl'],img=tex('shawl',knit(_s(o['shawl']))),sh=.62); tn('fringe',o['shawl'],.75)
        if o.get('scarf'): tn('scarf',o['scarf'])
        if o.get('apron'): tn('apron',o['apron']['col'],.6,img=tex('apron',_apron(o['apron']))); tn('apron2',o['apron']['col'],.6)
        if o.get('overall'): tn('ovr',o['overall'],img=tex('ovr',_overall(_s(o['overall'])))); tn('ovr2',o['overall']); tn('btn','#F7D46B',.7)
        if o.get('bag'): tn('bag',o['bag']); tn('bag2','#75492A'); tn('bagl','#B98A5A')
        if o.get('pack'): tn('pack',o['pack']); tn('pack2','#4C4468'); tn('pack3','#2A2638')
        hc=o.get('hairc','#FFFFFF'); wt=hc=='#FFFFFF'; tn('hair',hc,.72,-.05 if wt else .02,img=tex('hair',hair_tex((.86,.86,.93) if wt else _s(hc),14 if wt else 26)) if o.get('hair') in('mother','close','grandma','dad','grandpa') else tex('hair',_cloth_hat(_s(hc),'beanie' if o['hair']=='bobble' else o['hair'])) if o.get('hair') in('beanie','cap','bobble') else None)
        for k,v in {'band':'#888888','tie':'#888888',**cols}.items(): tn(k,v)
        if o.get('hair')=='bobble': tn('cuff',cols.get('cuff','#F6F0E2'))
        tn('lock',cols.get('lock','#5A3A28')); tn('beard',o.get('beardc','#E8E6EA'),.72,img=tex('beard',hair_tex(_s(o.get('beardc','#E8E6EA')),34,3)))
        if o.get('hair')=='beanie': tn('cuff',hc,img=tex('cuff',_cuff(_s(hc))))
        tn('hat','#FFFFFF'); tn('ink2','#14141A'); o.get('paci') and (tn('paci','#FFC83B'),tn('paci2','#5CCBF5')); tn('tache',o.get('tachec','#999999'),.72,img=tex('tache',hair_tex(_s(o.get('tachec','#999999')),20,5))); tn('frame','#3A3648' if o.get('glass')=='thick' else '#15151B'); tn('dark','#2B2B32'); tn('metal','#9A9CA6',.6); tn('lens','#26262C',img=tex('lens',lens_tex()))
        sh=o['shoe']; tn('shoe',sh,.55,-.1); tn('sole',o['sole'] if o.get('sole') else '#EFEFF3' if not o.get('feet') else '#4A2E1E' if o['feet']!='flat' else sh,.6,-.1); tn('lace',o.get('lace','#F4F4F7'),.7,-.1)
        gl_=toon.toon('glv_'+n,h(o['glove']),toon.mul(h(o['glove']),(.62,.60,.74)) if hasattr(toon,'mul') else h('#8A2A4A'),.0,.05) if o.get('glove') else None; c.K=list(M); ms=list(M.values()); r=c.root; c.head=Part('head_'+n,r,[c.headm]); c.head.set([(blob((0,0,0),1.,n=40,m=64),0)]); c.torso=Part('torso_'+n,r,ms); c.arms=Part('arms_'+n,r,ms); c.legs=Part('legs_'+n,r,ms); c.arms.plain=True; c.hand=[Part('hand%d_%s'%(i,n),r,[M['skin'] if not o.get('glove') or i not in o.get('gloved',(0,1)) else gl_]) for i in(0,1)]; [c.hand[i].set(hands.grids('relax',i==0),.55) for i in(0,1)]; c.kh=['relax','relax']; c.handn=[Part('hand%d_%s'%(i,n),r,[toon.toon('skin_near_'+n,h('#FEFCFF'),h('#CBBEEC'),-.30,.62) if not o.get('glove') or i not in o.get('gloved',(0,1)) else c.hand[i].mats[0]]) for i in(0,1)]; [setattr(x,'num',hands.NUM) for x in c.handn]; [c.handn[i].set(hands.near('relax',i==0),.55) for i in(0,1)]; c.khn=['relax','relax']; c.near=False; c.aim={}; c.push={0:np.zeros(3),1:np.zeros(3)}; c.elb={0:np.zeros(3),1:np.zeros(3)}; c.sew=[None,None]; c.wrist=[0,0]; c.slip={0:np.zeros(3),1:np.zeros(3)}; c.short=[np.zeros(3)]*2
        ft=o.get('feet','sneaker'); sg=dict(sneaker=small_grids,leather=leather_grids,flat=flat_grids,low=lambda:flat_grids(False))[ft](); c.shoes=[Part('shoe%d_%s'%(i,n),r,[M['sole'] if ft=='sneaker' else M['skin'],M['shoe'],M['sole'],M['ink2'],M['lace']]) for i in(0,1)]
        [s.set(sg,.9) for s in c.shoes]
        hp=head_parts(o,c.lay); c.hairp=None; c.pony=None; q=lambda L:[(g[0],c.K.index(g[1]),*g[2:]) for g in L]
        if hp['fix']: c.hairp=Part('hair_'+n,r,ms); c.hairp.set(q(hp['fix']))
        if hp['pony']: c.pony=Part('pony_'+n,r,ms); pv=np.array(hp['pivot']); c.piv=pv; c.pony.set([(g[0]-pv,*g[1:]) for g in q(hp['pony'])])
        c.watch=None      # on=['watch'] in the cast: a watch on the left wrist
        c.spec={}    # things worn on the head that can be put on and taken off
        def opt(k,L): c.spec[k]=Part(f'{k}_{n}',r,ms); c.spec[k].set(q(L))
        if o.get('glass'): opt('glass',glasses(o['glass'],c.lay)); c.on.add('glass')
        if o.get('paci'):      # a dummy in the mouth: on=['paci'] in the cast
            z_=c.lay['my']-.02; y_=-math.sqrt(1-z_*z_)-.03; opt('paci',[(blob((0,y_,z_),(.225,.055,.155),rot(-.42,0,0),16,28),'paci',None,.8),(blob((0,y_-.075,z_-.02),(.085,.07,.075),None,12,18),'paci2',None,.7),(ring(0,.125,.125,.030,28,10)@rot(R(90)-.42,0,0).T+[0,y_-.115,z_-.115],'paci2',None,.7)])
        opt('shades',glasses('shades',c.lay)); opt('phones',phones()); opt('neckphones',neckphones()) if o.get('jacket')=='leather' else None; c.res=1024; c.last=None; c.pose()
    def wear_watch(c,hm):
        if hm[0]=='spd':      # the watch that sets how fast he runs (speedkit.py)
            import speedkit as K_
            if getattr(c,'wkind',None)!='spd':
                if c.watch: c.watch.o.hide_render=True
                n=c.name; c.spimg=image('spd_'+n,512,512); W_=[toon.toon(f'{k}_sp_{n}',lin(v),mul(lin(v),(.62,.60,.76)) if k!='dialx' else lin(v),.05,.12,img=c.spimg if k=='dialx' else None) for k,v in K_.SPM.items()]; c.watch=Part('watch_'+n+'sp',c.root,W_); k=list(K_.SPM); G_=K_.spwatch(); c.watch.num=[{'strap':1,'dialx':4}.get(x[1],2 if x[1]=='case' else 3) for x in G_]; c.watch.set([(x[0],k.index(x[1]),*x[2:]) for x in G_],.6); c.wkind='spd'; c.wt=None
            if hm!=c.wt: c.spimg=put_image(c.spimg,K_.dialpic(hm[1],hm[2],512)); c.wt=hm
            return
        if c.watch is None: W_=[toon.toon(f'{k}_w_{c.name}',lin(v),mul(lin(v),(.60,.58,.74)),.05,.12) for k,v in WMAT.items()]; c.watch=Part('watch_'+c.name,c.root,W_); c.wt=None
        if hm!=c.wt: K=list(WMAT); G_=watch_grids(*hm); c.watch.num=[{'strap':1,'stitch':1,'dial':4,'hand_':4,'second':4}.get(x[1],2 if x[1]=='steel' else 3) for x in G_]; c.watch.set([(x[0],K.index(x[1]),*x[2:]) for x in G_],.6); c.wt=hm
    def objs(c): return [x.o for x in [c.head,c.torso,c.arms,c.legs,*c.hand,*c.handn,*c.shoes,*c.spec.values()]+[x for x in(c.hairp,c.pony,c.watch) if x]]
    def vis(c,on,head=True):
        for x in(c.head,c.torso,c.arms,c.legs,*c.hand,*c.shoes,c.hairp,c.pony):
            if x: x.o.hide_render=not on
        if c.watch: c.watch.o.hide_render=not(on and 'watch' in c.on)
        for i in(0,1): c.hand[i].o.hide_render=not on or c.near; c.handn[i].o.hide_render=not on or not c.near     # from far and from close it is another drawing
        for k,x in c.spec.items(): x.o.hide_render=not(on and c.worn(k))
        if on and not head:
            for x in(c.head,c.hairp,c.pony,*c.spec.values()):
                if x: x.o.hide_render=True
    def worn(c,k): return k in c.on
    def fit(c,t):
        """a hand position written for the hero, moved to this body"""
        b=c.b; t=np.array(t,float); s=1 if t[0]>=0 else -1; x=abs(t[0]); z=t[2]; near=np.clip((z-5.9)/.9,0,1); H=c.H; z1=float(np.interp(z,[0,3.82,5.92,6.75,7.75,8.75,9.75],[0,H,H+2.10*b.tor,c.hz0-1,c.hz0,c.hz0+1,c.hz0+1+b.arm])); xb=x*b.w if x<.72 else .72*b.w+(x-.72)*b.arm; belly=(b.d-1)*.66+max(b.belly,b.bust*.8); yb=t[1]*b.arm-belly*(1 if t[1]<-.3 else 0); return np.array([s*(xb*(1-near)+x*near),yb*(1-near)+t[1]*near,z1])
    def pose(c,**kw):
        p=dict(POSE); p.update({k:v for k,v in kw.items() if k in POSE}); P=type('P',(),p); r=c.root; c.P=P; b=c.b; o=c.o; K=c.K.index; sc=P.sc*c.sc; c.lk=lk=1.06/c.sc*(.82 if b.form=='kid' else 1)
        if not kw.get('raw'):      # an arm never moves alone: who reaches forward with one hand turns that shoulder to the front, who lifts one arm lifts that side
            cl_=lambda v:max(0.,min(1.,v)); fw=[cl_((-a_[1]-.7)/1.3) for a_ in(P.aL,P.aR)]; hi=[cl_((a_[2]-5.7)/1.9) for a_ in(P.aL,P.aR)]; P.ct=P.ct-.20*(fw[1]-fw[0]); P.cl=P.cl-.09*(hi[1]-hi[0]); P.cp=P.cp-.05*min(hi)
        r.location=(P.x,P.y,P.z); r.rotation_euler=(P.pitch,P.roll,P.rot); r.scale=(sc*(1+P.sq*.45),sc*(1+P.sq*.45),sc*(1-P.sq)); bpy.context.view_layer.update()
        H=c.H=3.82*b.leg; TL=2.62*b.tor; c.hz0=H+2.45*b.tor+b.neck; n=19; v=np.linspace(0,1,n); Rp=rot(P.pp,P.pl,P.pt); pos=np.array([P.px,P.py,H+P.pz*b.leg]); Q=[];F=[]
        for i in range(n): w=v[i]*v[i]*(3-2*v[i]); M=Rp@rot((P.cp+b.cp)*w,P.cl*w,P.ct*w); F.append(M); Q.append(pos.copy()); pos=pos+M@np.array([0,0,TL/(n-1)])
        Q=np.array(Q); F=np.array(F); c.Q,c.F,c.TL=Q,F,TL
        def at(v,x=0.,y=0.):
            v,x,y=np.broadcast_arrays(np.asarray(v,float),np.asarray(x,float),np.asarray(y,float)); f=np.clip(v,0,1)*(n-1); i=np.minimum(n-2,f.astype(int)); k=(f-i)[...,None]; q=Q[i]*(1-k)+Q[i+1]*k; return q+np.einsum('...ij,...j->...i',F[i],np.stack([x,y,np.where(v>1,(v-1)*TL,np.where(v<0,v*TL,0))],-1))
        def surf(v,a,g=0.):
            v,a,g=np.broadcast_arrays(np.asarray(v,float),np.asarray(a,float),np.asarray(g,float)); s,q=np.sin(a),np.cos(a); return at(v,(c.rx(v)+g)*np.sign(s)*np.abs(s)**.88,-(c.ry(v)+g)*np.sign(q)*np.abs(q)**.88-np.maximum(0,q)**1.4*c.fb(v)+np.maximum(0,-q)**1.4*c.bb(v))
        c.at,c.surf=at,surf; Rc=F[-1]; T=[]; add=lambda G,k,uv=None,ol=1.: T.append((G,K(k),uv,ol*lk))
        # the hem lies over the hips and hides where the legs begin; whoever sits has it on the lap
        hw=b.w*b.hipw; ss=b.shoe; J=[]; st=o.get('legs','jogger'); skirt=o.get('skirt')
        for i,sd in enumerate((-1,1)):
            Hp=Q[0]+Rp@np.array([sd*(.325*b.lw+.004),0,-.12*b.leg]); f=np.array(P.fL if sd<0 else P.fR,float)*np.array([.42+.42*hw,b.leg,b.leg]); an=f+np.array([0,.10,.62])*ss; l=(3.70*b.leg-.62*ss)*1.007; Kn,an=ik(Hp,an,l*.508,l*.492,np.array(P.nL if sd<0 else P.nR,float)); J.append((Hp,Kn,an))
        c.J=J; up_=max(0.,min(1.,max(((Kn-Hp)@Rp[:,2])/np.linalg.norm(Kn-Hp)+.80 for Hp,Kn,an in J)/.62)); vb=c.vb=-(.20 if not (skirt or o.get('overall')) else .0)*(1-up_)
        m=96; a=np.arange(m)/m*TAU-math.pi; vv_=np.concatenate([np.linspace(vb,0,5)[:-1],v]); VG=np.broadcast_to(vv_[:,None],(n+4,m)); G=surf(VG,a[None]); g0_=at(vb,0,0); G=np.concatenate([(g0_+(G[0]-g0_)*.02)[None],G]); uv=np.zeros((n+5,m,2)); uv[...,0]=np.arange(m)/m; uv[1:,:,1]=((vv_-vb)/(1-vb))[:,None]*.955; add(G,'top',uv)
        NB=at(2.45/2.62,0,-.02); hc=NB+Rc@np.array([P.hx,P.hy,b.neck+P.hz])+rot(P.hp*.6,P.hl*.6,0)@np.zeros(3)+np.array([math.sin(P.hl)*.35,math.sin(P.hp)*.30,0])
        nf=.55 if P.hz<1 else 1-.62/(b.neck+P.hz); add(sweep(np.linspace(NB-Rc@np.array([0,0,.25]),NB*(1-nf)+hc*nf,8),b.nk,m=16),'skin')
        c._clothes(P,at,surf,Rc,add,NB,hc)
        # hips
        k_='ovr2' if o.get('overall') else 'pants2'; seat_=c._seat(J,Q,Rp,hw)
        # legs first: a skirt needs to know where the knees are
        Lg=[]; lad=lambda G,k,uv=None,ol=1.: Lg.append((G,K(k),uv,ol*lk)); lad(seat_,k_)      # always the first piece: lines.py draws no line round it
        for i,sd in enumerate((-1,1)):
            Hp,Kn,an=J[i]; toe=P.tL if sd<0 else P.tR; up=P.uL if sd<0 else P.uR; l=(3.70*b.leg-.62*ss)*1.007; pts=limb(Hp,Kn,an,40,5); u=np.linspace(0,1,len(pts)); lw=b.lw
            fl=(lambda q:q) if sd>0 else (lambda q:np.stack([1-q[...,0],q[...,1]],-1))
            if skirt:
                rr=np.interp(u,[0,.45,.62,.8,1],[.36,.30,.27,.225,.175])*lw*1.08*np.interp(u,[.508+skirt['drop']/l*.30,.508+skirt['drop']/l*.62],[.10,1]); lad(sweep(np.concatenate([pts,[an+np.array([0,0,-.20*ss])]]),np.append(rr,.17*lw),m=18),'skin')
            elif st!='roll':      # a straight leg: comes out under the hem, ends over the shoe
                dn=pts[-1]-pts[-5]; dn/=np.linalg.norm(dn); fd=np.array(Euler((up,0,toe)).to_matrix())@np.array([0,0,-1.]); dn=dn*.5+fd*.5; dn/=np.linalg.norm(dn); e=an+dn*(.36*ss)+np.array(Euler((up,0,toe)).to_matrix())@np.array([0,-.06*ss,0]); q=np.concatenate([pts[:-2],np.linspace(pts[-2],e,5)]); u=np.linspace(0,1,len(q)); rr=np.interp(u,*(([0,.45,.8,1],[.345,.335,.335,.352]) if st!='slim' else ([0,.16,.34,.50,.62,.88,1],[.335,.318,.285,.250,.248,.205,.212])))*lw; G=sweep(q,rr,m=36,cap=(1,.03)); lad(G,'pants',fl(np.clip(uvgrid(G,-.1,1.03),.004,.996)))
            elif st=='jogger_old':
                rr=np.interp(u,[0,.4,.7,.84,.885,.905,1],[.45,.415,.40,.405,.36,.295,.30])*lw; G=sweep(pts,rr,m=36,cap=(1,.3)); lad(G,'pants',fl(np.clip(uvgrid(G,-.1,1.03),.004,.996))); lad(sweep(np.linspace(pts[-1]+[0,0,.05],an+np.array([0,0,-.16*ss]),4),.19*lw,m=14),'white')
            else:
                dn=pts[-1]-pts[-5]; dn/=np.linalg.norm(dn); e=an+dn*(.24*ss if st=='straight' else .02); q=np.concatenate([pts[:-1],[pts[-1],e]]); u=np.linspace(0,1,len(q)); rr=np.interp(u,[0,.4,.7,1],[.44,.41,.385,.365])*lw; G=sweep(q,rr,m=22,cap=(1,.06)); lad(G,'pants',fl(np.clip(uvgrid(G,-.1,1.03),.004,.996)))
                if st=='roll': q2=np.array([e-dn*.30*max(.8,b.leg),e+dn*.02]); lad(sweep(np.linspace(*q2,5),(.365*lw+.055),m=22,cap=(.12,.12),ex=2.2),'roll'); lad(sweep(np.linspace(e-dn*.05,an+np.array([0,0,-.18*ss]),4),.20*lw,m=14),'white')
                else: lad(sweep(np.linspace(e-dn*.12,e+dn*.03,4),.365*lw+.028,m=22,cap=(.1,.1),ex=2.2),'pants2',None,.8)
            s=c.shoes[i].o; s.location=an-np.array(Euler((up,0,toe)).to_matrix())@np.array([0,.10,.62])*ss; s.rotation_euler=(up,0,toe); s.scale=(ss,)*3
        c.legs.set(Lg,bias=.22*b.lw)
        if skirt or o.get('apron'): c._skirt(P,skirt,J,Q,Rp,add)
        c.torso.set(T)
        # head
        for x in(c.head,c.hairp,c.pony,*c.spec.values()):
            if x: x.o.location=hc; x.o.rotation_euler=(P.hp,P.hl,P.ht); x.o.scale=(1+P.hsq*.5,1+P.hsq*.5,1-P.hsq)
        c.hc=hc; Rh=np.array(Euler((P.hp,P.hl,P.ht)).to_matrix())
        if c.pony: x=c.pony.o; x.location=hc+Rh@c.piv; x.rotation_euler=(Euler((P.hp,P.hl,P.ht)).to_matrix()@Euler((-P.swy*.5+P.sw*.10,P.sw*.55,0)).to_matrix()).to_euler()
        if 'neckphones' in c.spec: x=c.spec['neckphones'].o; x.location=at(1.0,0,-.04)+Rc@np.array([0,0,.03]); x.rotation_euler=Matrix(Rc@rot(.22,0,0)).to_euler(); x.scale=(1,1,1)
        # arms
        A=[]; aad=lambda G,k,uv=None,ol=1.: A.append((G,K(k),uv,ol*lk)); c.wr=[]; sty=o.get('sleeve','long')
        for i,sd in enumerate((-1,1)):
            W=c.fit(np.array(P.aL if sd<0 else P.aR)-[0,0,P.pz])+[0,0,P.pz*b.leg] if not kw.get('raw') else np.array(P.aL if sd<0 else P.aR,float); W=W+(at(.80,0,0)-np.array([0,0,H+.80*TL]))*(kw.get('ride',0))
            if c.aim.get(i) and c.aim[i]['P'] is not None: W=W+(c.aim[i]['P']-W)*c.aim[i]['w']
            W=W+c.push[i]+c.slip[i]
            S0=at(.835,sd*(c.rx(.80)+.070*b.w),-.10*b.d); v_=Rc.T@(W-S0)/(2.16*b.arm); l_=np.linalg.norm(v_); cl_=lambda x:max(0.,min(1.,x)); v1=v_/max(l_,1e-6); ox=v1[0]*sd      # where the hand wants to go, seen from the chest
            # the shoulder is no nail in the body: it rises with the arm, comes forward, gives way to the middle, and helps a hand that has far to go
            sh_=np.array([sd*(.05*cl_(ox)-.15*cl_(-ox*1.2)-.05*cl_(v1[2])),-.15*cl_(-v1[1])+.07*cl_(v1[1]),.19*cl_(v1[2]*1.1)*cl_(l_*1.6)])*min(1.,l_*1.3)+v1*.16*cl_((l_-.84)/.25); S=S0+Rc@(sh_*b.arm)
            W0=W; e_=np.array(P.eL if sd<0 else P.eR,float); am=c.aim.get(i)
            if tuple(np.round(e_,3))==tuple(np.round(POSE['eL' if sd<0 else 'eR'],3)):      # nobody said where the elbow goes: down and out in front of the body, out and low under a raised arm, back beside a hanging one
                up_a=cl_(v1[2]/.55); fr_a=cl_((-v1[1]-.25)/.45)*(1-up_a); cr_a=cl_(-ox/.45)*(1-up_a); e_=Rc@(np.array([sd*.42,.92,-.22])*(1-up_a)*(1-max(fr_a,cr_a))+np.array([sd*.60,.18,-.85])*fr_a+np.array([sd*.95,-.05,-.55])*cr_a+np.array([sd*.90,.30,-.45])*up_a)
            e_=e_/(np.linalg.norm(e_)+1e-9)
            if am and am['w']>.02:      # the elbow goes where the wrist does not have to break
                f_=-am['R'][:,2]; ax=W-S; ax=ax/(np.linalg.norm(ax)+1e-9); q_=W-f_*1.07*b.arm-S; q_=q_-ax*(q_@ax); l_=np.linalg.norm(q_)
                if l_>.05: q_=q_/l_; q_=q_*np.array([1,1,1. if q_[2]<.2 else .45]); q_[0]=q_[0] if q_[0]*sd>-.25 else -.25*sd; e_=e_*(1-.80*am['w'])+q_*(.80*am['w']*min(1,l_*1.6))
            E,W=ik(S,W,1.09*b.arm,1.07*b.arm,e_+c.elb[i]); own_=tuple(np.round(np.array(P.eL if sd<0 else P.eR,float),3))==tuple(np.round(POSE['eL' if sd<0 else 'eR'],3))
            E=c._turn(i,sd,S,E,W,P,am,own_); c.short[i]=np.array(W0)-W; c.sew[i]=(S,E,W); pts=limb(S,E,W,44,9); u=np.linspace(0,1,len(pts)); fl=(lambda q:q) if sd>0 else (lambda q:np.stack([1-q[...,0],q[...,1]],-1)); aw=b.aw
            # the wrist: a round joint. The hand looks along dL/dR, or along the forearm; how it is rolled comes from nature when nobody says it: palms to the thighs when the arms hang,
            # to the ground in front, to the people when they are raised
            fo=W-E; fo=fo/(np.linalg.norm(fo)+1e-9); hd=P.dL if sd<0 else P.dR; d=fo.copy() if hd is None else np.array(hd,float); d/=np.linalg.norm(d); am=c.aim.get(i); ro,be=(P.rL,P.bL) if sd<0 else (P.rR,P.bR)
            q=Vector(d).to_track_quat('-Z','Y'); wn=1. if hd is None else cl_((-d[2]-.50)/.35) if abs(ro)<1e-3 else 0.
            if wn>0:
                u_=cl_((d[2]-.05)/.45); n_=np.array([-sd,.18,0.])*max(.22,-d[2])*(1-u_)+np.array([0,0,-1.])*(1-abs(d[2]))*1.1*(1-u_)+np.array([0,-1.,0])*u_; n_=n_-d*(n_@d); n_/=np.linalg.norm(n_)+1e-9; q=q.slerp(Matrix(np.stack([np.cross(-n_,-d),-n_,-d],1)).to_quaternion(),wn)
            q=q@Euler((be,0,ro)).to_quaternion(); Hd=c.hand[i]; kd=P.kL if sd<0 else P.kR; pk=isinstance(kd,str) and kd=='pocket'; kd='flat' if pk else kd
            if am: q=q.slerp(Matrix(am['R']).to_quaternion(),am['w']) if am['w']<1 else Matrix(am['R']).to_quaternion(); kd=am['F']()
            po=np.array(q.to_matrix())@np.array([0,0,-1.]); an=math.acos(max(-1,min(1,float(fo@po)))); lim=1.20; c.wrist[i]=an
            if an>lim and not(am and am['P'] is not None and am['w']>.5): x_=np.cross(po,fo); x_=x_/(np.linalg.norm(x_)+1e-9); q=Matrix.Rotation(an-lim,3,Vector(x_)).to_quaternion()@q; c.wrist[i]=lim       # no wrist bends further
            yh=np.array(q.to_matrix())[:,1]*sd; yh=yh-fo*(yh@fo); tw=np.array([1.,0,0])*.40+yh*.60; tw=tw if np.linalg.norm(tw-fo*(tw@fo))>.12 else np.array([1.,0,0]); hq=q      # the forearm turns more than half of the way with the hand
            wat=i==0 and 'watch' in c.on; c0=E+(W-E)*(1-(.45 if (getattr(c,'clockt',None) or ('',))[0]=='spd' else .31)/max(.6,np.linalg.norm(W-E))); cu=c0 if wat else W      # the sleeve leaves room for the watch
            if i==0: aad(sweep(np.linspace(c0-(W-E)*.10,W-(W-E)*(0 if wat else .08),5),.128*b.hand,m=20,cap=(.2,.2)),'skin')      # the wrist itself; without a watch it stays inside the sleeve
            if sty=='long':
                G,uv_=c._sleeve(S,E,cu,tw,aw); aad(G,'slv',np.stack([uv_[...,0] if sd>0 else 1-uv_[...,0],np.clip(uv_[...,1],0.,.996)],-1))
            else:
                cut=.46 if sty=='short' else .60; aad(sweep(pts,np.interp(u,[0,.5,1],[.24,.215,.18])*aw*(1.05 if sty=='rolled' else 1),m=16),'skin'); j=max(4,int(len(pts)*cut)); q=pts[:j]; t=np.linspace(0,1,j); G=sweep(q,np.interp(t,[0,.2,1],[.30,.35,.37 if sty=='short' else .33])*aw*(1.05 if sty=='short' else 1),m=22,cap=(1,.05)); aad(G,'top2')
                if sty=='rolled': d=q[-1]-q[-3]; d/=np.linalg.norm(d); aad(sweep(np.linspace(q[-1]-d*.16,q[-1]+d*.05,4),.375*aw,m=22,cap=(.3,.3)),'top2')
            q=hq; kd=('relax','relax2','loose')[(sum(map(ord,c.name))+i*2+int(P.rot*3))%3] if isinstance(kd,str) and kd=='relax' and hands.N==3 else kd; ky=kd if isinstance(kd,(str,tuple)) else tuple(np.round(kd,3))
            if ky!=c.kh[i]: Hd.set(hands.grids(kd,sd<0),.55); c.kh[i]=ky
            Hd.o.location=W+(fo*.075*b.hand if not (am and am['P'] is not None) else 0); Hd.o.rotation_mode='QUATERNION'; Hd.o.rotation_quaternion=q; Hd.o.scale=(1.08*b.hand if not pk else .02,)*3; c.wr.append((np.array(Hd.o.location),np.array(q.to_matrix())))
            if wat:
                c.wear_watch(getattr(c,'clockt',(10,10,36))); z_=(W-E)/np.linalg.norm(W-E); y_=np.array(q.to_matrix())[:,1]; y_=y_-z_*(y_@z_); y_/=np.linalg.norm(y_)+1e-9; w_=c.watch.o; w_.location=W-z_*.115; w_.rotation_mode='QUATERNION'; w_.rotation_quaternion=Matrix(np.stack([np.cross(y_,z_),y_,z_],1)).to_quaternion(); w_.scale=(.94*b.hand,)*3
            if c.near:
                N_=c.handn[i]
                if ky!=c.khn[i]: N_.set(hands.near(kd,sd<0),.55); c.khn[i]=ky
                N_.o.location=Hd.o.location; N_.o.rotation_mode='QUATERNION'; N_.o.rotation_quaternion=q; N_.o.scale=Hd.o.scale
        c.arms.set(A,bias=.24*min(1,b.aw)**2)
    def _turn(c,i,sd,S,E,W,P,am,own):
        """the forearm turns about 75 degrees to each side; when the hand is turned further, the whole arm turns in the shoulder and the elbow swings with it"""
        if am and am.get('R') is not None: R=np.array(am['R'],float); w=am['w']
        else:
            hd=P.dL if sd<0 else P.dR; ro=P.rL if sd<0 else P.rR
            if hd is None or not own: return E
            d=np.array(hd,float); d/=np.linalg.norm(d)+1e-9; R=np.array((Vector(d).to_track_quat('-Z','Y')@Euler((0,0,ro)).to_quaternion()).to_matrix()); w=.8
        ax=W-S; L=np.linalg.norm(ax); ax=ax/(L+1e-9); m=S+ax*((E-S)@ax); el=E-m; h=np.linalg.norm(el)
        if h<.10 or w<.02: return E
        el/=h; fo=W-E; fo/=np.linalg.norm(fo)+1e-9; th=R[:,0]*(1 if sd>0 else -1)      # where the thumb looks (the left hand is the mirror image)
        th=th-fo*(th@fo); n=np.linalg.norm(th); r=-el+fo*(el@fo); r/=np.linalg.norm(r)+1e-9
        if n<.25: return E
        th/=n; an=math.atan2(np.cross(r,th)@fo,r@th); ex=max(0.,abs(an)-1.30); t=math.copysign(min(.95,.62*ex*(1. if abs(an)<2.6 else max(0.,(math.pi-abs(an))/.54))),an)*w*min(1.,(n-.25)/.35)
        if abs(t)<.01: return E
        rt=lambda v,a:v*math.cos(a)+np.cross(ax,v)*math.sin(a)+ax*(ax@v)*(1-math.cos(a)); e2=rt(el,t); Rc=c.F[-1]; bk=(Rc.T@e2)
        if bk[0]*sd<-.35: e2=rt(el,t*.4)      # never through the chest
        return m+e2*h
    def _sleeve(c,S,E,W,tw,aw,n=46,m=40):
        """one sleeve: straight upper arm, a real elbow (a point outside, one soft hollow inside), straight forearm; the cloth turns with the hand"""
        u,v=E-S,W-E; lu,lv=np.linalg.norm(u),np.linalg.norm(v); u,v=u/(lu+1e-9),v/(lv+1e-9); bn=math.acos(max(-1.,min(1.,float(u@v)))); d=min(.46*lu,.46*lv,(.10+.17*bn)*aw); t=np.linspace(0,1,15)[:,None]; p0,p2=E-u*d,E+v*d; C=np.concatenate([np.linspace(S,p0,14)[:-1],(1-t)**2*p0+2*t*(1-t)*E+t*t*p2,np.linspace(p2,W,19)[1:]])
        l=np.append(0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))); k=l/l[-1]; ke=float(np.interp(20,np.arange(len(k)),k)); r=np.interp(k,[0,ke*.45,ke,ke+(1-ke)*.45,ke+(1-ke)*.80,ke+(1-ke)*.85,ke+(1-ke)*.88,1],[.296,.292,.268,.262,.256,.256,.236,.240])*aw
        T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; s_=np.array([1.,0,0]); A=[]
        for q in T: s_=s_-q*(s_@q); s_/=np.linalg.norm(s_)+1e-9; A.append(s_)
        A=np.array(A); B=np.cross(T,A); w_=tw-T[-1]*(tw@T[-1]); w_/=np.linalg.norm(w_)+1e-9; ph=math.atan2(w_@B[-1],w_@A[-1]); x=np.clip((k-ke*.75)/(1-ke*.75),0,1); ph=ph*(x*x*(3-2*x))
        o=u-v; on=np.linalg.norm(o); o=o/on if on>1e-4 else o*0; a=np.arange(m)/m*math.tau-math.pi; g=np.exp(-((k-ke)/.055)**2)*min(1.,bn/1.2); G=[]; V=np.where(k<ke,k/ke*.47,.47+(k-ke)/(1-ke)*.51)
        kap=np.gradient(T,axis=0)/np.maximum(np.gradient(l),1e-6)[:,None]; kn=np.linalg.norm(kap,axis=1)
        for i in range(len(C)):
            D=np.sin(a+ph[i])[:,None]*A[i]-np.cos(a+ph[i])[:,None]*B[i]; R=np.full(m,r[i]); z=D@o; R=R+g[i]*aw*(.052*np.clip(z,0,1)**3-.030*np.clip(-z,0,1)**2)
            if kn[i]>1e-3: z=D@(kap[i]/kn[i]); lim=.86/kn[i]; R=np.where(z*R>lim,np.minimum(R,lim/np.maximum(z,1e-3)),R)      # the inner side stops where the elbow folds
            G.append(C[i]+D*R[:,None])
        G=np.array(G); f=np.linspace(0,math.pi/2,7)[1:]; cp=lambda c0,R0,ax,h,x:[c0+(R0-c0)*max(.003,math.cos(q))+ax*h*math.sin(q) for q in x]
        a0=cp(C[0],G[0],-T[0],r[0],f)[::-1]; a1=cp(C[-1],G[-1],T[-1],r[-1]*.16,f); G=np.concatenate([np.array(a0),G,np.array(a1)]); V=np.concatenate([np.full(6,.012),np.maximum(V,.012),np.full(6,.965)]); U=np.arange(m)/m; return G,np.stack(np.broadcast_arrays(U[None],V[:,None]),-1)
    # ------------------------------------------------------------ clothes
    def _clothes(c,P,at,surf,Rc,add,NB,hc):
        o=c.o; b=c.b; w,d=b.w,b.d; lk=c.lk
        z=lambda h:h/2.62
        if o['cloth']=='hoodie':
            q=np.linspace(-math.pi*.84,math.pi*.84,64); ab=np.minimum(1,np.abs(q)/math.pi); hx=.70*np.sin(q)*(1+.10*np.sin(ab*math.pi))*w; hy=(-.50*np.cos(q)*np.where(ab<.5,1,1.05)+.03)*d; hz=np.interp(ab,[0,.12,.3,.5,.75,1],[2.40,2.52,2.68,2.80,2.82,2.80]); hr=np.interp(ab,[0,.10,.25,.5,.8,1],[.075,.13,.19,.235,.23,.21])*(.5+.5*w)
            add(sweep(at(z(hz),hx,hy),hr*1.12,hr*.95,30,side=Rc@np.array([0,0,1.]),cap=(0,0)),'top2'); B=blob((0,0,0),(.90*w,.40*d,.68*b.tor),None,26,48); zz=B[...,2]/(.68*b.tor); B[...,0]*=np.where(zz<0,1-.30*zz*zz,1.); add(B@(Rc@rot(-.12,0,0)).T+at(z(2.42),0,.56*d),'top2')
            for s in(-1,1):
                t=np.linspace(0,1,9); zt=2.36-1.02*t; x=s*(.255+.015*t)*w+P.sw*t*t*.30; f=-c.ry(z(zt))*(1-.25*(x/.95/w)**2)-c.fb(z(zt))-.055-abs(P.sw)*.10*t-P.swy*t*t*.4; L=at(z(zt),x,f); add(sweep(L[:7],.050,m=10),'string',None,.62); add(sweep(L[6:],.036,m=8),'string',None,.62); add(blob(L[0],.072,n=8,m=10),'string',None,.6)
        elif not o.get('jacket') and o.get('collar') not in('shirt','stand','crew'): add(sweep(at(np.array([z(2.40),z(2.52),z(2.62)]),0,-.02),np.array([.37,.36,.335])*(.6+.4*w),m=22),'top2' if o.get('collar')!='crew' else 'top2')
        g0=o.get('gap')
        if g0:
            n,k=22,46; v=np.linspace(-.045,.985,n); gp=np.interp(v,[0,.55,1],[g0[2],g0[1],g0[0]]); u=np.linspace(0,1,k); A=gp[:,None]+(TAU-2*gp[:,None])*u; g=np.interp(v,[-.05,.0,.10,.9,1],[.050,.050,.055,.050,.050]); S=surf(v[:,None],A,g[:,None]); add(sheet(S[:,::-1],.065),'jkt',suv(((A/TAU+.5)%1)[:,::-1],np.clip(np.broadcast_to(v[:,None],A.shape),.004,.99)*.955))
            if o['jacket'] in('zip','leather'):
                for s in(-1,1): add(sweep(surf(v,s*(gp-.012),g+.035),.024,m=8),'zip',None,.7)
        co=o.get('collar')
        if co in('flap','shirt'):
            g_=g0[0]-.06 if g0 and co=='flap' else .10; n=34; A=np.linspace(g_,TAU-g_,n); af=np.minimum(A,TAU-A); dr=np.interp(af,[g_,g_+.28,g_+.70,2.2,math.pi],[.10,.25,.17,.13,.13] if co=='flap' else [.10,.185,.11,.10,.10]); sp=np.interp(af,[g_,g_+.4,math.pi],[.08,.11,.11] if co=='flap' else [.03,.055,.08]); top=np.interp(af,[g_,1.2,math.pi],[.965,1.045,1.09]) if co=='shirt' else np.interp(af,[g_,1.2,math.pi],[.97,1.05,1.09]); base=.42 if co=='flap' else .36
            S=[]
            for t in np.linspace(0,1,5): vv=top-dr*t; Rr=np.maximum(base*(.7+.3*w)+.05*t,0); so=surf(np.minimum(vv,1.),A,sp*t+(.12 if co=='flap' else .225 if g0 else .125)); ne=at(np.maximum(vv,.9),Rr*np.sin(A),-Rr*.95*np.cos(A)); m_=np.clip((t-.12)/.5,0,1); S.append(ne*(1-m_)+so*m_ if t<1 else so)
            add(sheet(np.array(S).transpose(1,0,2),.05),'jkt2' if co=='flap' else 'shirt')
        if co=='stand':
            n=30; A=np.linspace(.42,TAU-.42,n); af=np.minimum(A,TAU-A); S=np.array([at(t0+np.interp(af,[.4,1.2,math.pi],[-.05,0,.02]),(.44+x_)*np.sin(A)*(.6+.4*w),-(.42+x_)*np.cos(A)*(.6+.4*w)) for t0,x_ in((.88,.04),(.96,.05),(1.03,.09),(1.09,.15))]).transpose(1,0,2); add(sheet(S,.055),'top2'); add(sweep(at(np.array([.84,.93,1.0]),0,-.03),.33,m=20),'under')
        if co=='crew': add(ring(0,.36,.34,.075,40,12)@Rc.T+at(z(2.55),0,-.02),'top2')
        if co=='rib':
            n=34; A=np.linspace(g0[0]-.02,TAU-g0[0]+.02,n); af=np.minimum(A,TAU-A); S=np.array([at(t0+np.interp(af,[.25,1.2,math.pi],[-.10,.0,.02]),(.45+x_)*np.sin(A)*(.6+.4*w),-(.44+x_)*np.cos(A)*(.6+.4*w)) for t0,x_ in((.96,.08),(1.02,.09),(1.09,.05))]).transpose(1,0,2); add(sheet(S,.07),'ribc',suv(np.broadcast_to(np.linspace(0,1,n)[:,None],(n,3)),np.broadcast_to(np.linspace(0,1,3),(n,3)),inner=(.5,.08)))
        if co=='lapel':
            for s in(-1,1):
                v=np.linspace(.985,.40,16); gp=np.interp(v,[0,.55,1],[g0[2],g0[1],g0[0]]); wd=np.interp(v,[.40,.60,.76,.80,.86,.985],[.0,.30,.56,.62,.40,.34]); t=np.linspace(0,1,5); AA=gp[:,None]-.02+wd[:,None]*t; S=surf(v[:,None],s*AA,.16+.03*np.sin(t*math.pi)); add(sheet(S,.05),'jkt2',None,1); add(blob(surf(.80,s*(gp[5]+.44),.215),.028,n=6,m=8),'zip',None,.4)
            n=26; A=np.linspace(.62,TAU-.62,n); S=np.array([surf(np.minimum(1,1.06-.16*t),A,.02+.19*t)+Rc@np.array([0,0,.12*(1-t)]) for t in np.linspace(0,1,4)]).transpose(1,0,2); add(sheet(S,.05),'jkt2')
        if o.get('scarf'):
            add(ring(0,.44,.42,(.13,.085),40,12,tilt=.10)@Rc.T+at(z(2.60),0,-.03),'scarf'); K0=at(z(2.38),0,-c.ry(.9)-.12); add(blob(K0,(.11,.09,.10),Rc,10,14),'scarf')
            for s in(-1,1): add(sweep(np.array([K0,K0+Rc@np.array([s*.12,-.05,-.18]),K0+Rc@np.array([s*(.22+.1*P.sw*s),-.03,-.46])]),[.05,.13,.05],[.04,.05,.03],12,side=Rc@np.array([1.,0,0])),'scarf')
        if o.get('overall'):
            n,k=11,48; v=np.linspace(-.42,.46,n); A=np.linspace(-math.pi,math.pi,k,endpoint=False); S=surf(v[:,None],A[None],np.interp(v,[-.42,-.1,.46],[.02,.05,.05])[:,None]); G=np.concatenate([S,(surf(.46,A,.0))[None]]); uv=np.zeros((n+1,k,2)); uv[...,0]=np.arange(k)/k; uv[:n,:,1]=v[:,None].clip(0)*.955; uv[n:,:,1]=.44; add(G,'ovr',uv)
            v=np.linspace(.42,.80,9); hw=np.interp(v,[.42,.55,.80],[1.0,.70,.56]); t=np.linspace(-1,1,17); add(sheet(surf(v[:,None],hw[:,None]*t[None],.055)[:,::-1],.05),'ovr',suv(((hw[:,None]*t[None]/TAU+.5)%1)[:,::-1],np.broadcast_to(v[:,None],(9,17))*.955))
            for s in(-1,1):
                path=[(.76,s*.47),(.90,s*.52),(1.0,s*1.0),(.97,s*2.2),(.80,s*2.75),(.60,s*3.10),(.44,s*3.45)]; c._strap(path,.17,.075,surf,add,'ovr2'); add(blob(surf(.745,s*.47,.10),(.075,.045,.075),Rc,8,14),'btn',None,.8)
        if o.get('shawl'): c._shawl(P,at,surf,add)
        if o.get('bag'):
            c._strap([(-.02,1.75),(.30,1.0),(.62,.18),(.90,-.42),(1.02,-1.1),(.96,-2.3),(.62,-2.75),(.25,-3.5),(-.02,-4.2)],.13,.09,surf,add,'bag2'); q=surf(-.20,1.95,.26); M=c.F[0]@rot(0,.10,.0)@rot(0,0,math.pi/2+.35); add(_box((.74,.34,.72),M,q),'bag'); add(_box((.78,.08,.42),M,q+M@np.array([0,-.19,.17])),'bag'); add(_box((.13,.06,.20),M,q+M@np.array([0,-.25,-.02])),'bagl',None,.8)
        if o.get('pack'):
            add0=add; z0=at(.5,0,0); off='nopack' in c.on; add=(lambda G,k,uv=None,ol=1.: add0(np.asarray(G)*1e-4+z0,k,uv,.01)) if off else add0   # taken off = shrunk to nothing, the mesh stays the same
            M=c.F[9]; q=at(.50,0,c.ry(.5)+.40); add(_box((1.36,.66,2.05*b.tor),M,q,.30,3.4),'pack'); add(_box((1.05,.26,.80*b.tor),M,q+M@np.array([0,.40,-.48*b.tor]),.14,3.4),'pack2'); add(_box((.40,.05,.16),M,q+M@np.array([0,.34,.52*b.tor]),.03,4),'pack3',None,.7); [add(_box((.22,.42,.62*b.tor),M,q+M@np.array([s*.74,0,-.52*b.tor]),.1,3),'pack3') for s in(-1,1)]; add(sweep(np.array([q+M@np.array([x,y,z_]) for x,y,z_ in((-.60*.62,.385+.14,-.36*b.tor),(.60*.62,.385+.14,-.36*b.tor))]),.028,m=6),'pack3',None,.3)
            add(sweep(spl([q+M@np.array([x,-.05,z_]) for x,z_ in((-.16,1.0*b.tor),(-.14,1.20*b.tor),(.14,1.20*b.tor),(.16,1.0*b.tor))],12),.045,m=8),'pack3')
            for s in(-1,1): c._strap([(1.0,s*2.55),(1.0,s*1.6),(.94,s*.78),(.70,s*.72),(.46,s*.95),(.32,s*1.55),(.26,s*2.3)],.20,.075,surf,add,'pack3')
    def _strap(c,path,wd,g,surf,add,key):
        p=spl(np.array(path,float),40); C=surf(p[:,0],p[:,1],g); N_=surf(p[:,0],p[:,1],g+.2)-C; t=np.gradient(C,axis=0); s=np.cross(t,N_); s/=np.linalg.norm(s,axis=1,keepdims=True)+1e-9; add(sheet(np.stack([C-s*wd/2,C,C+s*wd/2],1),.045),key,None,.85)
    def _shawl(c,P,at,surf,add):
        b=c.b; n,k=10,52; s=np.linspace(0,1,n); gp=np.interp(s,[0,.4,1],[.42,.55,.62]); u=np.linspace(0,1,k); A=gp[:,None]+(TAU-2*gp[:,None])*u; af=np.minimum(A,TAU-A); low=np.interp(af,[.5,1.2,2.2,math.pi],[.30,.40,.32,.12]); up=np.interp(s,[0,.12,.3,.55,.8,1],[0,.03,.10,.34,.68,1.])[:,None]; v=1.06-(1.06-low)*up; X=np.interp(s,[0,.15,.3,.55,.8,1],[.42,.66,.92,1.14,1.24,1.28])[:,None]*b.w; Yr=np.interp(s,[0,.15,.3,.55,.8,1],[.38,.52,.64,.80,.90,.94])[:,None]*b.d
        S=at(v,X*np.sin(A),-Yr*np.cos(A)*np.where(np.cos(A)>0,1.02,.98)-np.maximum(0,np.cos(A))**2*b.bust); add(sheet(S,.07),'shawl',suv(u[None]*np.ones((n,1)),(1-s)[:,None]*np.ones((1,k))*.98+.01))
        E=S[-1]; ds=S[-1]-S[-2]; ds/=np.linalg.norm(ds,axis=1,keepdims=True)
        for i in range(1,k-1): add(sweep(np.linspace(E[i]-ds[i]*.03,E[i]+ds[i]*.17+[0,0,-.03],3),[.040,.036,.022],m=6),'fringe',None,.55)
        for sd in(-1,1):
            t=np.linspace(0,1,12); vv=np.interp(t,[0,.25,1],[1.03,.86,-.36]); xx=np.interp(t,[0,.25,1],[.33,.42,.46])*sd*b.w; f=c.ry(vv.clip(0,1))+c.fb(vv)+np.interp(t,[0,.25,.6,1],[.14,.20,.34,.36]); C=at(vv,xx,-f); W=np.interp(t,[0,.2,1],[.14,.24,.27]); sx=c.F[9]@np.array([1.,-.0,0]); S=np.stack([C+sx*(q*W)[:,None]+c.F[9]@np.array([0,.10*abs(q),0]) for q in(-1,-.5,0,.5,1)],1); add(sheet(S,.07),'shawl',suv(np.broadcast_to(np.linspace(.2,.42,5),(12,5)),(1-t)[:,None]*np.ones((1,5))*.98+.01)); e=S[-1]
            for j in range(7): q=e[0]+(e[-1]-e[0])*(j+.5)/7; add(sweep(np.linspace(q+[0,0,.02],q+np.array([.03*P.sw,-.0,-.24]),3),[.040,.036,.022],m=6),'fringe',None,.55)
    def _seat(c,J,Q,Rp,hw):
        """the trousers between the belt and the legs: never thicker than a leg, closed between the legs, flat below"""
        b=c.b; r=.335*b.lw; m=(J[0][0]+J[1][0])/2; pv=np.array([m+Rp@np.array([0,0,z]) for z in(-.17*b.lw,-.10*b.lw,.02,.12*b.leg,.32*b.leg)]); return sweep(pv,np.array([.30,.52,.615,.640,.640])*b.lw+np.array([0,0,0,0,.02]),np.array([.60,.86,.95,.98,1.])*r,30,side=Rp@np.array([1.,0,0]),cap=(.10,.05),ex=2.3)
    def _skirt(c,P,k,J,Q,Rp,add):
        """cloth over both legs: follows the thighs when sitting, the stride when walking"""
        b=c.b; o=c.o; kn=(J[0][1]+J[1][1])/2; an=(J[0][2]+J[1][2])/2; sh=an-kn; sh/=np.linalg.norm(sh); hp=(J[0][0]+J[1][0])/2; side=Rp@np.array([1.,0,0]); gapk=abs((J[0][1]-J[1][1])@side)/2; fw=Rp@np.array([0,-1.,0]); yk=abs((J[0][1]-J[1][1])@fw)/2; bend=1-abs((kn-hp)@Rp[:,2])/(np.linalg.norm(kn-hp)+1e-9)
        e_=min(1,bend*3.5); ml=hp+(an-hp)*(np.linalg.norm(kn-hp)/(np.linalg.norm(kn-hp)+np.linalg.norm(an-kn))); kn=ml*(1-e_)+kn*e_; sh=an-kn; sh/=np.linalg.norm(sh)
        def tube_(drop,x0,x1,y0,y1,top,n=20):
            L=np.array([Q[0]+Rp@np.array([0,0,top]),Q[0]+Rp@np.array([0,0,-.28*b.leg]),hp*.35+kn*.65,kn+fw*.02,kn+sh*drop*.6,kn+sh*drop]); p=smooth(spl(L,n),2); t=np.linspace(0,1,n); rx=np.interp(t,[0,.25,1],[x0*.96,x0*1.03,max(x1,gapk+.36*b.lw)]); ry=np.interp(t,[0,.25,1],[y0,y0*1.06,max(y1,yk+.32*b.lw)]); rx,ry=rx*b.w,ry*b.d; T3,S3,N3=frames(p,side); s0=np.append(0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)))
            for Hp,Kn,An in J:   # wide enough for the stride: no knee comes through the cloth
                l1,l2=np.linalg.norm(Kn-Hp),np.linalg.norm(An-Kn); top0=.28*b.leg+top-.10; f=(s0-top0)/(l1+l2); q=np.where(f[:,None]<l1/(l1+l2),Hp+(Kn-Hp)*(np.clip(f*(l1+l2)/l1,0,1))[:,None],Kn+(An-Kn)*(np.clip((f*(l1+l2)-l1)/l2,0,1))[:,None])-p; r_=.42*b.lw*np.clip(f*6,0,1); kk=np.clip(1.03*np.hypot((np.abs((q*S3).sum(1))+r_)/rx,(np.abs((q*N3).sum(1))+r_)/ry),1,1.45); rx,ry=rx*kk**.6,ry*kk**1.25
            k3=lambda z_:np.convolve(np.pad(z_,2,mode='edge'),np.ones(5)/5,'valid'); return p,np.maximum(rx,k3(rx)),np.maximum(ry,k3(ry))
        if k:
            p,rx,ry=tube_(k['drop']*(1 if sh@fw>-.45 else .12),k['top'],k['hem']*1.18,.60,.66-.10*min(1,bend*1.4),.10); G=sweep(p,rx,ry,44,side=side,cap=(0,.03)); add(G,'skirt',np.clip(uvgrid(G,1,0),.004,.996))
        ap=o.get('apron')
        if ap:
            t=np.linspace(-1,1,23); v=np.linspace(.02,.80,12); hw=np.interp(v,[.02,.30,.52,.80],[1.45,1.25,.78,.52]); add(sheet(c.surf(v[:,None],hw[:,None]*t[None],.06)[:,::-1],.05),'apron2'); 
            for s in(-1,1): c._strap([(.78,s*.48),(.92,s*.52),(1.0,s*.80)],.10,.075,c.surf,add,'apron2')
            p,rx,ry=tube_(.22,.84,.82,.66+b.belly,.68,.16,14); T_,S_,N_=frames(p,side); A=np.linspace(-1.85,1.85,31); Sg=p[:,None]+S_[:,None]*((rx+.10)[:,None]*np.sin(A))[...,None]+N_[:,None]*((ry+.10)[:,None]*np.cos(A))[...,None]; add(sheet(Sg,.05),'apron',suv(np.broadcast_to(np.linspace(0,1,31),(14,31)),np.broadcast_to(np.linspace(1,0,14)[:,None],(14,31))))
            a=np.linspace(0,TAU,41); add(sweep(c.surf(np.full(41,.035),a,.125),.05,.075,10,side=(0,0,1),cap=(0,0)),'apron2'); q=c.surf(.03,math.pi*.86,.17); M=c.F[0]
            for s in(-1,1): add(sweep(spl([q,q+M@np.array([s*.18,.10,.10]),q+M@np.array([s*.32,.08,-.02]),q+M@np.array([s*.14,.06,-.08]),q],14),.035,.075,8,side=(0,1,0)),'apron2',None,.8); add(sweep(np.array([q,q+M@np.array([s*.10,.10,-.22]),q+M@np.array([s*(.17+.05*P.sw),.07,-.48])]),[.035,.07,.085],[.03,.03,.02],8,side=M@np.array([1.,0,0])),'apron2',None,.8)
    def face(c,**kw):
        kw['shd']=1. if 'shades' in c.on else 0.
        key=(c.res,repr(sorted((k,v) for k,v in kw.items() if k in FACE)),repr(c.lay.get('hide')))
        if key!=c.last: c.img=put_image(c.img,pface(kw,c.res,c.lay)); c.last=key
    # ------------------------------------------------------------ places to hang things
    def grip(c,i): p,M=c.wr[i]; r=c.root.matrix_world; return r@(Matrix.Translation(Vector(p+M@(np.array([0,-.10,-.42])*c.b.hand)))@Matrix(M).to_4x4())
    def top(c,i,x,y,r=.20):
        """height of the skin of a hand at a place: what stands there touches it"""
        me=c.hand[i].o.data; V=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',V); M=np.array(c.root.matrix_world@c.hand[i].o.matrix_basis); V=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; d=np.hypot(V[:,0]-x,V[:,1]-y); V=V[d<max(r,np.sort(d)[12])]; return float(V[:,2].max())-toon.LW[0]*.72*c.lk*c.sc
    def mount(c,v,x=0,y=0): return c.root.matrix_world@(Matrix.Translation(Vector(c.at(v,x,y)))@Matrix(c.F[int(np.clip(v,0,1)*18)]).to_4x4())
def _box(s,M,c,b=.10,ex=4.5): z=s[2]/2; f=np.linspace(0,math.pi/2,6); h=np.concatenate([-z+b*(1-np.cos(f)),[0],(z-b*(1-np.cos(f)))[::-1]]); q=np.concatenate([np.sin(f),[1],np.sin(f)[::-1]]); P=np.stack([h*0,h*0,h],1); k=1-(1-q)*min(.9,2*b/s[0]); k2=1-(1-q)*min(.9,2*b/s[1]); return sweep(P,s[0]/2*k,s[1]/2*k2,48,cap=(.04,.04),ex=ex)@np.asarray(M).T+np.asarray(c)
def _ribs(base):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,256,128); c=cairo.Context(s); 
    for y,col in((.22,(.93,.90,.68)),(.50,(.93,.90,.68)),(.36,dk(base)),(.64,dk(base))): c.set_source_rgb(*col); c.rectangle(0,128*y,256,128*.13); c.fill()
    return s
def _skirt(col):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1024,512); c=cairo.Context(s); c.set_line_cap(1); c.set_source_rgba(*dk(col,.55),1)
    for x,a,b,d in((.46,.30,.62,.05),(.60,.45,.80,-.03),(.36,.55,.85,.02),(.95,.3,.7,.04),(.12,.4,.75,-.04),(.78,.35,.6,.03)): c.set_line_width(6); c.move_to(1024*x,512*a); c.curve_to(1024*(x+d*.3),512*(a+(b-a)*.4),1024*(x+d*.6),512*(a+(b-a)*.7),1024*(x+d),512*b); c.stroke()
    return s
def _apron(a):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1024,512); c=cairo.Context(s); c.set_line_cap(1); g=(.70,.71,.80,1); c.set_source_rgba(*g); c.set_line_width(6)
    for x,y,X,Y_ in((.42,.35,.52,.75),(.62,.25,.56,.55),(.30,.5,.36,.8)): c.move_to(1024*x,512*y); c.curve_to(1024*(x+.02),512*(y+.1),1024*X,512*(Y_-.15),1024*X,512*Y_); c.stroke()
    if a.get('pocket'): c.set_source_rgba(*INKC,1); c.set_line_width(7); c.move_to(1024*.40,512*.28); c.line_to(1024*.60,512*.28); c.line_to(1024*.59,512*.55); c.curve_to(1024*.58,512*.68,1024*.42,512*.68,1024*.41,512*.55); c.close_path(); c.stroke()
    return s
def _overall(base):
    k=Cloth(); k.base=base; k.line([(-.34,1.78),(.34,1.78)],8,curve=False); k.line([(-.33,1.78),(-.33,1.42),(-.20,1.20),(0,1.13),(.20,1.20),(.33,1.42),(.33,1.78)],8); k.c.set_dash([14,10]); k.line([(-.31,1.68),(.31,1.68)],5,(*INKC,.7),curve=False); k.c.set_dash([])
    for q in(-1,1): k.line([(q*.90,.78),(q*.76,.62),(q*.70,.36)],8); k.line([(q*.80,.84),(q*.66,.66),(q*.62,.40)],6,(*INKC,.6)); k.poly([(q*.25,.62),(q*.66,.62),(q*.66,.22),(q*.45,.12),(q*.25,.22)],None,7,b=1)
    return k.s
def _cloth_hat(base,kind):
    w,h=1024,512; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(1); c.set_source_rgba(*dk(base,.62),1); c.set_line_width(5 if kind=='cap' else 4)
    if kind=='cap': [(c.move_to(w*x,0),c.line_to(w*x,h),c.stroke()) for x in(.02,.18,.34,.66,.82,.98)]
    else: [(c.move_to(w*(i+.5)/20,h),c.line_to(w*(i+.5)/20,h*.30),c.stroke()) for i in range(20)]
    return s
def _cuff(base):
    w,h=1024,128; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_source_rgba(*dk(base,.40),1); c.set_line_width(5); [(c.move_to(w*(i+.5)/20,8),c.line_to(w*(i+.5)/20,h-8),c.stroke()) for i in range(20)]; return s
