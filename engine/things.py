"""Things from the owner's sheets. thing(name) builds it once; put(name, matrix) places it. Sizes are in world units (the hero is 8.75 tall).
Hand things have their grip at (0,0,0) and point along +z."""
import math,cairo,numpy as np,bpy
from people import *
from people import _box
from toon import _s
import toon
R=math.radians; I3=np.eye(3)
def T_(name,col,sh=.55,thr=.0,img=None,rim=.5): h=lin(col); return toon.toon('th_'+name,h,mul(h,(sh*.88,sh*.92,sh*1.08)),thr,.05,img=img,rim=rim,rimc=tuple(min(1,x*1.5+.1) for x in h))
# materials (tiles.py): key -> (tile, size of a tile, relief, gloss 0..1, strength of the shine, wear of the edges, 1 = grain upwards)
MATS={}
def mats(s,**k):
    """mats('wood',wood=(3.,.05,.3,.15,.5),…) or mats('steel',*keys): gives colours their material"""
    for a,v in k.items(): MATS[a]=(s,*v)
COL=dict(wood='#C98B4E',wood2='#9A5F2E',steel='#A9ACB5',iron='#55565E',black='#26262C',white='#F4F4F7',cream='#F1E7CF',red='#D9383A',teal='#128A8A',teal2='#4FA9A6',orange='#C9773A',lav='#B19CD9',lav2='#8E77BC',pie='#E0A458',crust='#C98238',soup='#D8803C',egg='#F0C060',glass='#BFE3F2',blue='#6FB4DC',paper='#E9E9EC',book='#8A4B22',pages='#F6EFDC',tan='#D9BD94',pink='#F0A9A9',brown='#A9713F',brown2='#E0B98C',green='#5FA557',green2='#3F9C92',chair='#C27A46',chair2='#A5602F',purple='#8D70A3',grip='#3A3A42',tomato='#D9482E',kraft='#CDA36C',lens='#2B2B31',gold='#E0B24A',grey='#8C8E97',cane='#8C532B',yellow='#F6CF5A')
rod=lambda P,r,k,ol=.8,m=10,side=(1,0,0): (sweep(spl(P,max(4,len(P)*5)) if len(P)>2 else np.linspace(P[0],P[1],4),r,m=m,side=side),k,None,ol)
box=lambda s,c,k,M=I3,b=.08,ex=6.,ol=1.: (_box(s,M,np.array(c,float),b,ex),k,None,ol)
disc=lambda c,r,h,k,ol=1.,m=36,cap=(.06,.06): (sweep(np.array([[c[0],c[1],c[2]-h/2],[c[0],c[1],c[2]],[c[0],c[1],c[2]+h/2]]),r,m=m,cap=cap),k,None,ol)
def lathe(prof,k,c=(0,0,0),m=40,ol=1.): p=np.array(prof,float); return (sweep(np.stack([p[:,0]*0+c[0],p[:,0]*0+c[1],p[:,1]+c[2]],1),np.maximum(p[:,0],.004),m=m,cap=(0,0)),k,None,ol)
def flat(poly,th,k,ol=1.,n=0):
    """a flat cut-out in the xz plane, rounded polygon (guitar body, blades)"""
    P=np.array(poly,float); P=spl(np.concatenate([P[-2:],P,P[:3]]),(len(P)+4)*8+1); q=len(poly); a=2*8; P=P[a:a+q*8]; c=P.mean(0); L=[(.002,-.5),(.90,-.5),(1.,-.32),(1.,.32),(.90,.5),(.002,.5)]; return (np.stack([np.stack([c[0]+(P[:,0]-c[0])*f,np.full(len(P),y*th),c[1]+(P[:,1]-c[1])*f],1) for f,y in L]),k,None,ol)
def ballgrid(r,n=30,m=60): G=blob((0,0,0),r,None,n,m); uv=np.zeros((n,m,2)); uv[...,0]=np.arange(m)/m; uv[...,1]=np.linspace(.002,.998,n)[:,None]; return G,uv
def ball_tex(w=1024,h=512):
    p=(1+5**.5)/2; V=np.array([(0,a,b*p) for a in(-1,1) for b in(-1,1)]+[(a,b*p,0) for a in(-1,1) for b in(-1,1)]+[(b*p,0,a) for a in(-1,1) for b in(-1,1)],float); V/=np.linalg.norm(V[0]); E=1.05146; F=[]
    for i in range(12):
        for j in range(i+1,12):
            for k in range(j+1,12):
                if all(abs(np.linalg.norm(V[a]-V[b])-E)<.01 for a,b in((i,j),(j,k),(i,k))): F.append((V[i]+V[j]+V[k])/np.linalg.norm(V[i]+V[j]+V[k]))
    F=np.array(F); u=(np.arange(w)/w)*TAU-math.pi; v=np.linspace(0,math.pi,h); X=np.stack([np.outer(np.sin(v),np.sin(u)),-np.outer(np.sin(v),np.cos(u)),np.outer(np.cos(v),np.ones(w))],-1); dp=np.sort(X@V.T,-1); a5=np.arccos(np.clip(dp[...,-1],-1,1))*1.42; C=np.concatenate([V,F]); D_=np.concatenate([np.arccos(np.clip(X@V.T,-1,1))*1.13,np.arccos(np.clip(X@F.T,-1,1))],-1); o=np.argsort(D_,-1); d=np.take_along_axis(D_,o,-1); pent=o[...,0]<12; edge=(d[...,1]-d[...,0])<.045; im=np.where(edge[...,None],.03,np.where(pent[...,None],(.15,.15,.17),(.97,.97,.98))); a=np.ones((h,w,4),np.uint8)*255; a[...,:3]=(im[...,::-1]*255).astype('u1'); return cairo.ImageSurface.create_for_data(bytearray(a.tobytes()),cairo.FORMAT_ARGB32,w,h)
def surf_(w,h,f): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s); c.set_line_cap(1); c.set_line_join(1); f(c,w,h); return s
def news(c,w,h):
    c.set_source_rgb(.91,.91,.92); c.paint(); g=(.55,.56,.60)
    for x0 in(.03,.53):
        c.set_source_rgb(*g); c.rectangle(w*(x0+(.22 if x0>.5 else 0)),h*.06,w*.20,h*.09); c.fill(); [(c.rectangle(w*x,h*y,w*.17,h*.20),c.set_source_rgb(.70,.71,.74),c.fill()) for x,y in((x0,.20),(x0+.24,.62))]; c.set_source_rgb(*g); c.set_line_width(5); [(c.move_to(w*x,h*y),c.line_to(w*(x+.17),h*y),c.stroke()) for x,ys in((x0,np.arange(.47,.95,.045)),(x0+.24,np.arange(.22,.58,.045))) for y in ys]
    c.set_source_rgb(.2,.2,.24); c.set_line_width(4); c.move_to(w/2,0); c.line_to(w/2,h); c.stroke()
def note(c,w,h): c.set_source_rgb(.97,.95,.88); c.paint(); c.set_source_rgb(.45,.45,.50); c.set_line_width(7); [(c.move_to(w*.15,h*y),c.line_to(w*(.85-.2*(i%3==2)),h*y),c.stroke()) for i,y in enumerate(np.arange(.18,.92,.11))]
def graf(c,w,h):
    r=np.random.default_rng(4)
    for col in((.96,.72,.25),(.93,.38,.25),(.30,.75,.78),(.95,.55,.30)):
        for _ in range(2): x,y=r.uniform(.3,.6)*w,r.uniform(.15,.85)*h; c.set_source_rgb(*col); c.set_line_width(13); c.move_to(x,y); c.curve_to(x+90,y-50,x+20,y+60,x+130,y+r.uniform(-40,40)); c.stroke()
def grill(c,w,h): c.set_source_rgb(.23,.23,.27); c.paint(); c.set_source_rgb(.42,.43,.48); c.set_line_width(3); [(c.move_to(x,0),c.line_to(x+h,h),c.move_to(x+h,0),c.line_to(x,h),c.stroke()) for x in range(-h,w,20)]
def weave(c,w,h): c.set_source_rgb(.55,.33,.15); c.set_line_width(5); [(c.move_to(0,h*(i+.5)/8),c.line_to(w,h*(i+.5)/8),c.stroke()) for i in range(8)]; [(c.move_to(w*(i+.5*(j%2))/40,h*j/8),c.line_to(w*(i+.5*(j%2))/40,h*(j+1)/8),c.stroke()) for j in range(8) for i in range(41)]
def yarn(c,w,h): r=np.random.default_rng(2); c.set_source_rgb(.45,.36,.62); c.set_line_width(4); [(c.move_to(x,y),c.curve_to(x+60,y-50+q,x+120,y+50+q,x+190,y+q*2),c.stroke()) for x,y,q in zip(r.uniform(-60,w,46),r.uniform(0,h,46),r.uniform(-60,60,46))]
TEX=dict(ball=ball_tex,news=lambda:surf_(1024,700,news),note=lambda:surf_(400,512,note),graf=lambda:surf_(512,1024,graf),grill=lambda:surf_(512,512,grill),weave=lambda:surf_(1024,256,weave),yarn=lambda:surf_(1024,512,yarn),knit=lambda:knit(_s('#B19CD9')))
def uvs(G,flip=False): n,m,_=G.shape; u=np.arange(m)/m; return np.stack([np.broadcast_to(u,(n,m)),np.broadcast_to(np.linspace(.01,.99,n)[:,None],(n,m))],-1)
def page(w,h,k,back,bend=.10,c=(0,0,0),M=I3,th=.03,two=False):
    """a sheet with a picture on the side that faces -y"""
    x=np.linspace(-w/2,w/2,17); z=np.linspace(-h/2,h/2,9); X,Z=np.meshgrid(x,z); Y=bend*(np.abs(X)/(w/2)*-1 if two else (X/(w/2))**2)*1.; S=np.stack([X,Y,Z],-1)@np.asarray(M).T+np.asarray(c); return (sheet(S[:,::-1],th),k,suv(np.clip(X/w+.5,.004,.996)[:,::-1],np.clip(Z/h+.5,.004,.996),flip=False,inner=(.02,.02)),1)
def spatula(): return [rod([(0,0,-.30),(0,0,.42)],.075,'wood2'),rod([(0,0,.40),(0,0,1.02)],.035,'steel',.6),flat([(-.20,1.02),(.20,1.02),(.27,1.60),(.24,1.72),(-.24,1.72),(-.27,1.60)],.06,'steel')]+[box((.045,.09,.36),(x,0,1.40),'iron',b=.02,ol=.2) for x in(-.12,0,.12)]
def pan(food='soup'): return [rod([(0,0,-.30),(0,0,.62)],.075,'black'),]+[(g[0]@rot(R(90),0,0).T+np.array([0,0,1.42]),*g[1:]) for g in(lathe([(.02,-.02),(.62,-.02),(.80,.22),(.84,.25),(.76,.22),(.60,.05),(.02,.05)],'iron'),disc((0,0,.10),.60,.06,food,.5),(blob((.10,.05,.15),(.36,.22,.09),None,10,18),'egg',None,.6))]
def bear(rabbit=False):
    c,l=('tan','cream') if rabbit else('brown','brown2'); g=[(blob((0,0,0),(.42,.36,.46),None,14,22),c,None,1),(blob((0,-.16,-.02),(.28,.24,.31),None,12,18),l,None,.3),(blob((0,-.03,.72),(.40,.36,.36),None,14,22),c,None,1),(blob((0,-.32,.63),(.17,.13,.12),None,10,16),l,None,.5),(blob((0,-.45,.68),(.055,.04,.04),None,8,10),'black',None,.1)]
    for s in(-1,1): g+=[(blob((s*.15,-.345,.80),(.045,.03,.055),None,8,10),'black',None,.1),(blob((s*.46,-.12,.12),(.15,.15,.30),rot(0,s*-.7,0),10,16),c,None,1),(blob((s*.28,-.26,-.44),(.18,.20,.32),rot(.8,s*-.2,0),10,16),c,None,1),(blob((s*.31,-.47,-.62),(.13,.07,.13),None,8,14),l,None,.4)]+([(blob((s*.17,.02,1.32),(.115,.07,.40),rot(0,s*.16,0),12,16),c,None,1),(blob((s*.175,-.045,1.32),(.055,.04,.30),rot(0,s*.16,0),10,12),'pink',None,.1)] if rabbit else [(blob((s*.31,.0,1.02),(.15,.09,.15),None,10,16),c,None,1),(blob((s*.31,-.07,1.02),(.085,.05,.085),None,8,12),l,None,.1)])
    return g
def board(deck='grip',under='purple'):
    x=np.linspace(-1.9,1.9,27); w=.47*np.clip(1-np.abs(x/1.93)**9,0,1)**.5; z=.42+.30*np.clip((np.abs(x)-1.25)/.65,0,1)**1.6; t=np.linspace(-1,1,9); f=lambda dz,k:np.stack([np.stack([x,w*q*k,z+dz],1) for q in t],1); S=f(0,1); U=np.clip(x/3.8+.5,.01,.99)[:,None]*np.ones((1,9)); V=np.ones((27,1))*(t/2+.5)
    g=[(sheet(f(.035,.985),.03),deck,None,.7),(sheet(f(0,1.02),.05),'wood',None,1),(sheet(f(-.035,.97),.03)[:,::-1],under,suv(V[:,::-1],U),.5)]
    for s in(-1,1): g+=[box((.28,.24,.14),(s*1.15,0,.30),'steel',b=.03,ol=.6),rod([(s*1.15,-.42,.19),(s*1.15,.42,.19)],.045,'steel',.6)]+[(sweep(np.array([[s*1.15,q*.34,.19],[s*1.15,q*.43,.19],[s*1.15,q*.52,.19]]),.19,m=24,side=(1,0,0),cap=(.2,.2)),'orange',None,1) for q in(-1,1)]
    return g
def guitar():
    B=[(-.62,-1.02),(-.18,-1.18),(.40,-1.10),(.72,-.72),(.60,-.28),(.50,.02),(.70,.36),(.62,.62),(.40,.60),(.20,.34),(-.05,.30),(-.26,.46),(-.38,.86),(-.60,.84),(-.70,.50),(-.56,.10),(-.66,-.25),(-.88,-.62)]; Gd=[(-.30,-.62),(.16,-.86),(.40,-.62),(.34,-.22),(.36,.10),(.50,.34),(.22,.24),(-.05,.20),(-.24,.32),(-.44,.52),(-.40,.12),(-.34,-.20)]
    f=lambda g,y:(g[0]+[0,y,0],*g[1:]); g=[flat(B,.24,'red'),f(flat(Gd,.03,'cream',.35),-.135),box((.23,.13,2.35),(0,-.13,1.32),'wood2',b=.03),box((.20,.03,2.2),(0,-.215,1.30),'brown3',b=.01,ol=.1),f(flat([(-.13,2.44),(.13,2.44),(.19,2.62),(.17,3.05),(.02,3.22),(-.16,3.10),(-.13,2.80)],.12,'wood'),-.10)]
    g+=[box((.21,.02,.018),(0,-.235,.50+i*.165),'steel',b=.004,ol=.05) for i in range(12)]+[rod([(-.075+.03*i,-.255,-.60),(-.075+.03*i,-.235,2.5)],.0065,'white',.05,5) for i in range(6)]+[box((.36,.06,.09),(0,-.18,z),'white',b=.02,ol=.5) for z in(-.02,-.22,-.42)]+[box((.36,.09,.15),(0,-.18,-.64),'steel',b=.03,ol=.6)]+[disc((0,0,0),.05,.05,'cream',.6) for _ in range(0)]
    for i in range(3): g.append((blob((.24+.05*i,-.17,-.36-.17*i),(.055,.04,.055),None,8,12),'white',None,.6))
    for i in range(6): g.append((blob((-.21,-.08,2.55+.095*i),(.055,.035,.035),None,8,10),'steel',None,.5))
    return g
def case(): return [flat([(-.70,-1.30),(0,-1.48),(.70,-1.30),(.86,-.80),(.62,-.10),(.66,.42),(.42,.80),(.27,1.10),(.25,2.55),(.30,3.0),(0,3.20),(-.30,3.0),(-.25,2.55),(-.27,1.10),(-.42,.80),(-.66,.42),(-.62,-.10),(-.86,-.80)],.52,'black'),box((.50,.12,.12),(0,.30,.2),'iron',b=.04),box((.05,.05,.4),(.55,-.28,-.7),'steel',b=.01,ol=.3)]
def drums():
    g=[]; ax=rot(R(90),0,0); D=lambda c,r,h,M=I3: [(sweep(np.array([[0,0,-h/2],[0,0,0],[0,0,h/2]]),r,m=44,cap=(.04,.04))@M.T+c,'grey',None,1),(sweep(np.array([[0,0,h/2-.02],[0,0,h/2+.05]]),r*1.04,m=44,cap=(.04,.04))@M.T+c,'steel',None,.8),(sweep(np.array([[0,0,h/2+.03],[0,0,h/2+.07]]),r*.94,m=44,cap=(.04,.04))@M.T+c,'white',None,.3)]
    g+=D(np.array([0,0,1.25]),1.25,1.3,rot(R(90),0,0))+D(np.array([-.75,.15,2.85]),.62,.62,rot(R(14),0,0))+D(np.array([.72,.15,2.95]),.68,.72,rot(R(14),0,0)); G,uv=ballgrid(1.); d=np.sqrt(G[...,0]**2+G[...,2]**2)
    g+=[rod([(1.9,.3,0),(1.9,.3,4.0)],.045,'steel'),lathe([(.02,.05),(.12,.07),(.80,-.02),(.82,-.05),(.10,.02),(.02,.02)],'gold',(1.9,.3,4.05)),rod([(-1.1,-.2,0),(-1.0,-.2,.9)],.05,'steel'),rod([(1.1,-.2,0),(1.0,-.2,.9)],.05,'steel')]; return g
def rocking():
    g=[]; w='wood2'
    for s in(-1,1):
        g+=[rod([(s*1.05,-2.0,.42),(s*1.05,-1.0,.16),(s*1.05,.2,.12),(s*1.05,1.4,.34),(s*1.05,2.1,.72)],.11,w),rod([(s*1.0,-1.05,.2),(s*1.0,-1.05,3.0)],.10,w),rod([(s*1.0,.85,.2),(s*1.02,1.0,2.1),(s*1.0,1.55,5.1)],.11,w),box((.30,2.3,.14),(s*1.05,-.10,3.05),w,b=.06)]
    g+=[box((2.3,2.2,.24),(0,-.05,1.95),'wood',b=.10),box((1.95,.18,.80),(0,1.50,4.75),'wood',rot(R(-10),0,0),b=.08),rod([(-1,-1.05,1.0),(1,-1.05,1.0)],.07,w)]+[rod([(x,1.02,2.0),(x,1.44,4.5)],.065,w) for x in(-.6,-.2,.2,.6)]; return g
def armchair():
    c='chair'; g=[box((3.1,2.7,1.1),(0,.15,1.05),c,b=.25),box((1.9,2.3,.55),(0,-.15,1.80),c,b=.24,ex=4),box((2.6,.85,3.4),(0,1.45,2.95),c,rot(R(-9),0,0),b=.40,ex=4)]
    for s in(-1,1): g+=[box((.72,2.7,1.5),(s*1.35,-.05,1.75),c,b=.2),(sweep(np.array([[s*1.38,-1.45,2.55],[s*1.38,0,2.55],[s*1.38,1.3,2.55]]),.45,m=28,side=(1,0,0),cap=(.25,.25)),c,None,1),disc((s*1.25,-1.0,.25),.14,.5,'wood2'),disc((s*1.25,1.2,.25),.14,.5,'wood2')]
    return g
def train():
    g=[box((1.7,.62,.16),(0,0,.34),'wood',b=.04),(sweep(np.array([[-.05,0,.72],[.45,0,.72],[.86,0,.72]]),.29,m=26,side=(0,1,0),cap=(.15,.25)),'wood',None,1),box((.62,.60,.72),(-.48,0,.76),'wood',b=.04),box((.78,.74,.10),(-.48,0,1.16),'red',b=.03),lathe([(.10,0),(.10,.22),(.17,.30),(.17,.38),(.02,.38)],'wood2',(.52,0,.98)),flat([(.84,.18),(1.10,.10),(.88,.44)],.5,'red')]
    return g+[(sweep(np.array([[x,s*.30,.22],[x,s*.36,.22],[x,s*.42,.22]]),.21,m=22,side=(1,0,0),cap=(.2,.2)),'wood2',None,1) for x in(-.55,.05,.58) for s in(-1,1)]
def basket():
    P=[(.02,0),(.55,0),(.72,.35),(.80,.72),(.84,.76),(.74,.72),(.66,.36),(.02,.10)]; g=[lathe(P,'weave',m=44),(ring(.76,.80,.80,.06,40,10),'wood2',None,.8),(sweep(spl([(-.78,0,.78),(-.60,0,1.45),(0,0,1.75),(.60,0,1.45),(.78,0,.78)],22),.055,m=10,side=(0,1,0)),'wood2',None,.8)]; g[0]=(g[0][0],'weave',uvs(g[0][0]),1)
    for x,y,z,r,k in((-.34,-.2,.78,.32,'lav2'),(.30,-.22,.80,.30,'pinky'),(.0,.24,.84,.33,'green2'),(.05,-.36,.72,.26,'lav')): g.append((blob((x,y,z),r,None,12,20),k,None,1))
    return g+[rod([(-.3,.1,.8),(-.55,.0,1.55)],.022,'cream',.5,6),rod([(-.15,.1,.8),(-.25,.0,1.65)],.022,'cream',.5,6),(blob((-.55,0,1.57),.06,None,8,10),'wood2',None,.5),(blob((-.25,0,1.67),.06,None,8,10),'wood2',None,.5)]
def knitted(h=1.5): x=np.linspace(-.42,.42,9); z=np.linspace(0,-h,13); X,Z=np.meshgrid(x,z); S=np.stack([X,-.10*np.sin(-Z*1.2)-.0*X,Z],-1); return [(sheet(S,.07),'knit',suv((X/.84+.5)*.30+.02,np.clip(1+Z/h*.9,.01,.99)),1)]+[(sweep(np.linspace((a,S[-1,0,1],-h),(a,S[-1,0,1]-.02,-h-.2),3),[.035,.03,.02],m=6),'lav',None,.5) for a in np.linspace(-.38,.38,8)]
def book(open_=False):
    if not open_: return [box((.86,.26,1.16),(0,0,0),'pages',b=.02,ol=.4),box((.94,.05,1.24),(0,-.15,0),'book',b=.02),box((.94,.05,1.24),(0,.15,0),'book',b=.02),box((.07,.34,1.24),(-.45,0,0),'book',b=.03),box((.34,.02,.20),(.02,-.185,.22),'tan',b=.01,ol=.4)]
    g=[]
    for s in(-1,1): M=rot(0,0,s*-.35); g+=[box((.92,.05,1.2),M@np.array([s*.47,.10,0]),'book',M,b=.02),box((.84,.14,1.1),M@np.array([s*.44,.02,0]),'pages',M,b=.03,ol=.5)]
    return g
def bag(): 
    g=[box((1.05,.62,1.25),(0,0,-1.05),'kraft',b=.03,ex=9)]+[rod([(s*.22,-.28 if s<0 else -.28,-.45),(s*.16,-.12,-.05),(-s*.0,-.0,.0)],.03,'wood2',.6) for s in(-1,1)]
    for x,y,k,r in((-.25,-.1,'tomato',.22),(.02,-.12,'orange',.22),(.26,-.05,'tomato',.20)): g.append((blob((x,y,-.40),r,None,10,16),k,None,.9))
    for x in(-.42,.42):
        for i in range(3): g.append((tip([(x,.1,-.5),(x*1.05+.08*(i-1),.08,-.2),(x*1.25+.2*(i-1),.05,.10)],(.08,.15,.02),10,10,.4),'green',None,.8))
    return g
def toffee(c=0): k=('candy','candy2','candy3')[c]; return [(blob((0,0,0),(.24,.15,.15),None,12,18),k,None,.8)]+[(sweep(np.array([[s*.20,0,0],[s*.32,0,0],[s*.44,0,0]]),[.05,.12,.17],[.04,.05,.05],12,side=(0,1,0)),k,None,.8) for s in(-1,1)]
def toffee_close():
    """the same red toffee for close-ups: pleated wrapper ends, a shine, twisted stripes"""
    g=[(blob((0,0,0),(.24,.16,.16),None,18,28),'candy',None,.8)]
    for q in(-.10,.0,.10): b=np.linspace(0,TAU,25)[:-1]; x=q+.035*np.sin(b); r=.162*np.sqrt(np.clip(1-(x/.24)**2,.05,1)); g.append((sweep(np.stack([x,r*np.cos(b),r*np.sin(b)],1)[list(range(24))+[0]],.012,m=6,side=(1,0,0),cap=(0,0)),'candyl',None,.0))
    for s in(-1,1):
        g.append((sweep(np.array([[s*.20,0,0],[s*.27,0,0],[s*.36,0,.0],[s*.47,0,.0]]),[.05,.07,.15,.21],[.04,.035,.035,.03],14,side=(0,0,1)),'candy',None,.8))
        g+=[(sweep(np.array([[s*.26,-.040,.02*k],[s*.36,-.046,.065*k],[s*.455,-.042,.11*k]]),.008,m=6,side=(0,0,1)),'candyd',None,.0) for k in(-1,0,1)]
    return g+[(blob((-.07,-.125,.075),(.05,.02,.022),None,8,12),'white_',None,.0)]
def heap():
    r=np.random.default_rng(3); g=[]
    for i in range(16): M=rot(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,6)); g+=[(q[0]*.82@M.T+np.array([r.uniform(-.34,.34),r.uniform(-.26,.26),.10+.026*i]),*q[1:]) for q in toffee(i%3)]
    return g
def wheel():
    "a big fair wheel standing in the xz plane; cabins are put on separately so that they hang straight"
    g=[]; a=np.linspace(0,TAU,65)
    for y in(-.9,.9): g+=[(sweep(np.stack([q*np.cos(a),a*0+y,q*np.sin(a)],1),.20,m=8,side=(0,1,0),cap=(0,0)),k,None,1.6) for q,k in((11,'red'),(6.5,'gold'))]+[rod([(0,y,0),(11*math.cos(b),y,11*math.sin(b))],.12,'cream',1.4,8,(0,1,0)) for b in np.arange(12)/12*TAU]
    return g+[(sweep(np.array([[0,-1.6,0],[0,0,0],[0,1.6,0]]),1.0,m=24,side=(1,0,0),cap=(.2,.2)),'gold',None,1.4)]+[(blob((11*math.cos(b),s*1.0,11*math.sin(b)),.32,None,8,12),'lit',None,.4) for b in np.arange(24)/24*TAU for s in(-1,1)]
def stand(): return [rod([(s*7,y*2.4,-14),(0,y*1.7,0)],.38,'teal',1.5,12,(0,1,0)) for s in(-1,1) for y in(-1,1)]+[box((16,6,.8),(0,0,-14.2),'wood2',b=.1)]
def cabin(c='blue'): return [box((2.3,1.9,.9),(0,0,-1.9),c,b=.2),box((2.5,2.1,.2),(0,0,0.0),c,b=.06)]+[rod([(x,y,-1.6),(x,y,0)],.07,'cream') for x in(-.95,.95) for y in(-.75,.75)]
BUILD=dict(
 toffee=lambda:toffee(0),toffeeC=toffee_close,toffee2=lambda:toffee(1),toffee3=lambda:toffee(2),toffees=heap,wheel=wheel,wheelstand=stand,cabin=lambda:cabin('blue'),cabin2=lambda:cabin('yellow'),cabin3=lambda:cabin('red'),
 dholak=lambda:[(sweep(np.array([[-1.0,0,0],[-.5,0,0],[0,0,0],[.5,0,0],[1.0,0,0]]),[.52,.62,.68,.62,.50],m=30,side=(0,1,0),cap=(.05,.05)),'wood2',None,1)]+[(sweep(np.array([[s*.98,0,0],[s*1.04,0,0]]),.54,m=30,side=(0,1,0),cap=(.05,.05)),'cream',None,.8) for s in(-1,1)]+[rod([(-.98,.56*math.cos(b),.56*math.sin(b)),(0,.70*math.cos(b+.2),.70*math.sin(b+.2)),(.98,.56*math.cos(b),.56*math.sin(b))],.03,'cream',.3,6,(0,0,1)) for b in np.arange(8)/8*TAU],
 lights=lambda:[(ring(0,.62,.50,.06,40,8),'black',None,.6),(ring(.12,.55,.56,.06,40,8),'black',None,.6)]+[(blob((.60*math.cos(b),.52*math.sin(b),.06),(.13,.13,.17),None,8,12),'lit',None,.8) for b in np.arange(12)/12*TAU],
 ladder=lambda:[rod([(s*.8,0,0),(s*.62,0,11)],.13,'wood2') for s in(-1,1)]+[rod([(-.76+.015*i,0,1+i*1.1),(.76-.015*i,0,1+i*1.1)],.09,'wood') for i in range(9)],
 football=lambda:[(ballgrid(.68)[0],'ball',ballgrid(.68)[1],1)],
 duffel=lambda:[(sweep(np.array([[-1.35,0,.68],[-1.2,0,.70],[0,0,.72],[1.2,0,.70],[1.35,0,.68]]),[.52,.66,.68,.66,.52],[.56,.64,.66,.64,.56],36,side=(0,1,0),cap=(.15,.15)),'teal',None,1)]+[(sweep(spl([(x,-.68,.30),(x,-.70,.9),(x*.55,-.45,1.65),(x*.4,-.30,1.95),(-x*.4,-.30,1.95),(-x*.55,-.45,1.65),(-x,-.70,.9),(-x,-.68,.30)],40),.05,.09,10,side=(1,0,0)),'teal2',None,.8) for x in(.62,)]+[(sweep(spl([(x,.68,.30),(x,.70,.9),(x*.55,.45,1.65),(x*.4,.30,1.95),(-x*.4,.30,1.95),(-x*.55,.45,1.65),(-x,.70,.9),(-x,.68,.30)],40),.05,.09,10,side=(1,0,0)),'teal2',None,.8) for x in(.62,)]+[rod([(-.45,-.70,.92),(.45,-.70,.92)],.03,'cream',.6),box((.62,.62,.16),(0,0,2.0),'teal2',b=.05)],
 guitar=guitar,guitarcase=case,amp=lambda:[box((1.7,1.0,1.75),(0,0,.90),'black',b=.10),page(1.45,1.05,'grill','iron',0,(0,-.535,.70)),box((1.45,.06,.30),(0,-.52,1.50),'grey',b=.02,ol=.6),box((.6,.2,.10),(0,0,1.83),'iron',b=.04),box((.10,.06,.16),(.60,-.56,1.50),'red',b=.01,ol=.4)]+[(blob((-.55+.22*i,-.58,1.50),(.06,.05,.06),None,8,12),'black',None,.4) for i in range(4)]+[(blob((sx*.80,-.46*sy,z),(.13,.13,.13),None,8,12),'steel',None,.8) for sx in(-1,1) for sy in(-1,1) for z in(.12,1.68)],
 drums=drums,drumstick=lambda:[rod([(0,0,-.35),(0,0,1.15)],.035,'wood'),(blob((0,0,1.2),(.055,.055,.09),None,8,10),'wood',None,.7)],
 bottle=lambda:[lathe([(.02,-.62),(.24,-.62),(.26,-.55),(.25,-.1),(.26,.32),(.12,.55),(.12,.62),(.02,.62)],'glass'),lathe([(.255,-.30),(.268,-.28),(.268,.10),(.255,.12)],'blue',ol=.4),lathe([(.02,.60),(.14,.60),(.14,.76),(.02,.76)],'blue')],
 needle=lambda:[rod([(0,0,-.5),(0,0,1.0)],.026,'cream',.6,6),(blob((0,0,-.52),.065,None,8,10),'wood2',None,.6)],basket=basket,rockingchair=rocking,knitting=lambda:knitted(1.3),scarf=lambda:knitted(2.1),
 yarn=lambda:[(ballgrid(.42)[0],'yarn',ballgrid(.42)[1],1)],
 spatula=spatula,pan=pan,cloche=lambda:[disc((0,0,.16),.98,.07,'steel'),lathe([(.80,.20),(.78,.36),(.66,.62),(.40,.82),(.05,.90),(.02,.90)],'steel'),(blob((0,0,.98),(.10,.10,.09),None,8,12),'steel',None,1)],
 spoon=lambda:[rod([(0,0,-.35),(0,0,.85)],.05,'wood2'),(blob((0,-.02,1.08),(.17,.08,.26),None,10,16),'wood2',None,1),(blob((0,-.075,1.09),(.12,.05,.20),None,8,14),'soup',None,.2)],
 pie=lambda:[disc((0,0,.05),1.0,.06,'white'),lathe([(.55,.08),(.62,.08),(.76,.42),(.70,.42)],'steel'),lathe([(.02,.40),(.80,.40),(.84,.50),(.74,.60),(.55,.74),(.30,.82),(.02,.84)],'pie')]+[(blob((.80*math.sin(a),.80*math.cos(a),.49),(.13,.13,.09),None,8,12),'crust',None,.8) for a in np.arange(18)/18*TAU]+[(blob((.26*math.sin(a),.26*math.cos(a),.82),(.04,.13,.03),rot(0,0,-a),6,10),'wood2',None,.2) for a in(.4,1.65,2.9,4.15,5.4)],
 whisk=lambda:[rod([(0,0,-.30),(0,0,.38)],.075,'wood2')]+[(sweep(spl([(0,0,.38),(.26*math.cos(a),.26*math.sin(a),.80),(.20*math.cos(a),.20*math.sin(a),1.22),(0,0,1.36),(-.20*math.cos(a),-.20*math.sin(a),1.22),(-.26*math.cos(a),-.26*math.sin(a),.80),(0,0,.38)],30),.016,m=6),'steel',None,.35) for a in(0,1.05,2.1)],
 ladle=lambda:[rod([(0,.1,1.0),(0,0,.85),(0,0,-.35)],.04,'steel'),lathe([(.02,-.72),(.20,-.68),(.30,-.48),(.27,-.48),(.02,-.62)],'steel',(0,-.28,0))],
 bowl=lambda:[lathe([(.02,-.05),(.30,-.05),(.55,.20),(.64,.42),(.58,.42),(.50,.22),(.02,.10)],'white'),disc((0,0,.33),.57,.04,'soup',.2)],pot=lambda:[rod([(0,0,-.30),(0,0,.55)],.075,'wood2')]+[(g[0]@rot(R(90),0,0).T+np.array([0,0,1.22]),*g[1:]) for g in(lathe([(.02,-.35),(.64,-.35),(.68,-.28),(.68,.42),(.72,.45),(.62,.42),(.62,-.2),(.02,-.2)],'steel'),disc((0,0,.28),.62,.04,'soup',.2))],
 skateboard=lambda:board(),skateboard2=lambda:board(under='graf'),groceries=bag,newspaper=lambda:[page(2.5,1.55,'news','paper',.42,two=True)],
 cane=lambda:[(sweep(spl([(0,0,-3.2),(0,0,-1.5),(0,0,-.10),(0,-.08,.10),(0,-.28,.16),(0,-.46,.05),(0,-.50,-.16)],40),.075,m=12,side=(1,0,0)),'cane',None,.9),rod([(0,0,-3.3),(0,0,-3.05)],.09,'black')],
 armchair=armchair,teddy=bear,bunny=lambda:bear(True),train=train,blocks=lambda:[box((.42,.42,.42),(0,0,.21),'green2',b=.04),box((.42,.42,.42),(.50,-.12,.21),'yellow',rot(0,0,.3),b=.04),box((.40,.40,.40),(.22,.0,.63),'red',rot(0,0,.5),b=.04)],
 book=book,openbook=lambda:book(True),notepad=lambda:[page(.82,1.08,'note','paper',.0),box((.86,.06,1.12),(0,.05,0),'cream',b=.02,ol=.6)]+[(ring(0,.045,.045,.014,14,6)@rot(0,R(90),0).T+[x,0,.55],'black',None,.1) for x in np.linspace(-.32,.32,7)],
 paper=lambda:[page(.86,1.10,'note','paper',.12)],bench=lambda:[box((5.6,1.7,.35),(0,0,1.60),'stone',b=.06),box((5.2,1.5,1.45),(0,.05,.72),'stone2',b=.03)])
COL.update(candy='#E0336A',candyl='#F78CAE',candyd='#A81B48',white_='#FFF3F6',candy2='#F0A21E',candy3='#2F86C8',lit='#FFE39A',brown3='#6B4326',pinky='#C77FA0',stone='#BFC4CC',stone2='#A3A8B2',ball='#F7F7FA',news='#E9E9EC',note='#F6F1E0',graf='#8D70A3',grill='#3B3B45',weave='#CF9148',yarn='#A48CCB',knit='#B19CD9')
def _chat(L):
    """a telephone screen: [(right side?, text)]"""
    from PIL import Image as PI,ImageDraw,ImageFont; import os
    im=PI.new('RGB',(640,1240),(228,238,232)); d=ImageDraw.Draw(im); F=lambda s: ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/fonts/deva.ttf',s); d.rectangle((0,0,640,150),fill=(20,120,104)); d.ellipse((30,34,112,116),fill=(250,250,250)); d.text((140,44),'मेरा भाई',font=F(52),fill=(255,255,255)); y={1:640,2:480,4:200}[len(L)]
    for r,t in L:
        f=F(46); W=[]; l=''
        for w in t.split():
            if d.textlength(l+' '+w,font=f)>420: W.append(l); l=w
            else: l=(l+' '+w).strip()
        W.append(l); h=len(W)*62+44; x0=140 if r else 30; d.rounded_rectangle((x0,y,x0+470,y+h),30,fill=(206,244,198) if r else (255,255,255)); [d.text((x0+26,y+16+i*62),q,font=f,fill=(24,30,40)) for i,q in enumerate(W)]; y+=h+36
    return im
def _pil(im): a=np.asarray(im.convert('RGBA'))[...,[2,1,0,3]].copy(); return cairo.ImageSurface.create_for_data(bytearray(a.tobytes()),cairo.FORMAT_ARGB32,*im.size)
CH=['आज शाम मेरा शो है। तू आएगा ना','सॉरी भाई मैं बीमार हूँ','कोई बात नहीं भाई। तू ठीक हो जा।','शो मैं तेरे लिए दोबारा कर दूँगा।']
def _sheet(n):
    """the letter, written by somebody one inch tall who runs: n words are there"""
    from PIL import Image as PI,ImageDraw,ImageFont; import os
    im=PI.new('RGB',(1200,860),(252,248,236)); d=ImageDraw.Draw(im); [d.line((0,y,1200,y),fill=(196,214,232),width=4) for y in range(130,860,110)]; f=ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/fonts/kalam-devanagari-700.ttf',190); P=[('मम्मी,',90,60),('मैंने',90,300),('झूठ',440,310),('बोला',800,290),('था।',420,560)]; [d.text((x,y),t,font=f,fill=(40,42,60)) for t,x,y in P[:n]]; return im
def _memory():
    """an old photograph: mother with a small boy on her shoulders"""
    from PIL import Image as PI,ImageDraw
    im=PI.new('RGB',(680,520),(250,244,230)); d=ImageDraw.Draw(im); d.rectangle((28,28,652,492),fill=(176,208,214)); d.rectangle((28,360,652,492),fill=(140,176,104)); ink=(60,44,40); d.ellipse((520,50,600,130),fill=(250,220,130))
    d.rounded_rectangle((265,300,415,492),40,fill=(226,86,84),outline=ink,width=7); d.ellipse((262,170,418,326),fill=(255,252,246),outline=ink,width=7); d.arc((300,235,380,295),15,165,fill=ink,width=7); [d.ellipse((340+q-8,222,340+q+8,246),fill=ink) for q in(-32,32)]; d.chord((256,164,424,300),180,360,fill=(246,244,240),outline=ink,width=6)
    d.rounded_rectangle((292,110,388,190),26,fill=(40,104,222),outline=ink,width=6); d.ellipse((290,34,390,134),fill=(255,255,255),outline=ink,width=7); d.arc((318,76,362,116),10,170,fill=ink,width=6); [d.ellipse((340+q-6,68,340+q+6,86),fill=ink) for q in(-20,20)]; [d.line((340+s*46,140,340+s*96,96),fill=(40,104,222),width=22) for s in(-1,1)]; [d.line((340+s*70,340,340+s*50,190),fill=(226,86,84),width=26) for s in(-1,1)]; return im
def phone(k): M=rot(0,0,0); return [box((1.10,.12,2.20),(0,0,0),'black',b=.10,ol=.7),page(1.0,1.94,k,'black',0,(0,-.075,0),th=.004)]
TEX.update({f'chat{i}':(lambda i:lambda:_pil(_chat([(j==1,CH[j]) for j in range(i)])))(i) for i in(1,2,4)}); TEX.update({f'let{i}':(lambda i:lambda:_pil(_sheet(i)))(i) for i in range(6)})
TEX.update(photo1=lambda:_pil(__import__('places').photo(0) if 0 else _memory())); COL.update({k:'#FFFFFF' for k in TEX if k[:4]=='chat' or k[:3]=='let' or k=='photo1'}); BUILD.update(photo=lambda:[page(1.7,1.3,'photo1','paper',.04,th=.012)]); COL.update(rubber='#2F7FD0',strap='#F2C230',sockm='#F0685A',sockw='#F6F0E4',penc='#F2B21E',penw='#EBC79A',pink='#F08AA0',coinm='#D9A93A',leaf='#3E9A3A',leaf2='#57B84A',terra='#B8542B',milk='#FBFBF6',glassy='#CFE6EE')
def bigplant():
    r=np.random.default_rng(8); g=[lathe([(.02,0),(1.0,0),(1.35,2.0),(1.5,2.1),(1.5,2.4),(1.2,2.4),(.02,2.1)],'terra')]; P=np.array([[.25*math.sin(i*.8),.2*math.cos(i*.6),2.0+i*.92] for i in range(12)]); g.append((sweep(P,np.linspace(.30,.12,12),m=12),'leaf',None,1))
    for i in range(26): a=i*2.4; z=3.4+i*.36; L=3.1-.045*i; c=np.array([.25*math.sin((z-2)/.92*.8),.2*math.cos((z-2)/.92*.6),z]); q=np.array([math.cos(a),math.sin(a),.35]); g.append((sweep(np.stack([c+q*t*L-np.array([0,0,1])*(t*t*.9) for t in np.linspace(0,1,7)]),[.06,.40,.66,.72,.56,.28,.04],[.05,.06,.07,.07,.06,.05,.02],12,side=(-math.sin(a),math.cos(a),0)),'leaf2' if i%3 else 'leaf',None,.9))
    return g
BUILD.update(phone1=lambda:phone('chat1'),phone2=lambda:phone('chat2'),phone4=lambda:phone('chat4'),bigplant=bigplant,
 chappal=lambda:[(sweep(np.array([[0,-1.5,.12],[0,-.9,.12],[0,0,.12],[0,.9,.12],[0,1.5,.12]]),[.42,.62,.52,.50,.36],[.12]*5,28,side=(1,0,0),cap=(.5,.5)),'rubber',None,1)]+[(sweep(np.array([(0,-.95,.24),(s*.18,-.75,.44),(s*.34,-.35,.50),(s*.52,.25,.24)]),.075,m=10,side=(0,1,0)),'strap',None,.7) for s in(-1,1)],
 sock=lambda:[(sweep(spl([(0,1.3,.34),(0,.6,.30),(0,-.1,.30),(.15,-.7,.32),(.55,-1.1,.30),(.95,-1.2,.26)],24),np.interp(np.linspace(0,1,24),[0,.1,.6,1],[.36,.34,.36,.24]),np.interp(np.linspace(0,1,24),[0,.6,1],[.28,.26,.20]),20,side=(1,0,0),cap=(.4,.8)),'sockm',None,1),(ring(0,.38,.30,.07,28,8)@rot(R(90),0,0).T+[0,1.26,.34],'sockw',None,.8)],
 pencil=lambda:[rod([(0,0,.35),(0,0,2.6)],.075,'penc',.6,8),(sweep(np.array([[0,0,0],[0,0,.36]]),[.012,.075],m=10,cap=(0,0)),'penw',None,.6),(sweep(np.array([[0,0,-.02],[0,0,.10]]),[.008,.024],m=8),'black',None,.3),rod([(0,0,2.6),(0,0,2.8)],.085,'pink',.6)],
 coin=lambda:[disc((0,0,.03),.18,.05,'coinm',.7)],milk=lambda:[lathe([(.02,0),(.20,0),(.25,.62),(.23,.62),(.02,.50)],'glassy',ol=.6),lathe([(.02,.02),(.19,.02),(.236,.50),(.02,.51)],'milk',ol=.1)],
 kheer=lambda:[lathe([(.02,0),(.9,0),(1.6,.75),(1.72,.80),(1.60,.86),(1.45,.76),(.02,.70)],'blue',ol=.8),disc((0,0,.72),1.50,.05,'milk',.1)]+[(blob((1.0*math.cos(i*2.4)*(.4+.6*(i%3)/2),1.0*math.sin(i*2.4)*(.4+.6*(i%3)/2),.78),(.14,.09,.05),None,8,12),'penc' if i%2 else 'leaf2',None,.4) for i in range(9)],
 **{f'letter{i}':(lambda i:lambda:[page(2.4,1.72,f'let{i}','paper',0,th=.004)])(i) for i in range(6)})
BUSNAME=['आदर्श विद्यालय']
def _busside():
    from PIL import Image as PI,ImageDraw,ImageFont; import os
    im=PI.new('RGB',(2048,640),(247,190,38)); d=ImageDraw.Draw(im); d.rectangle((0,392,2048,424),fill=(30,30,38)); d.rectangle((0,470,2048,484),fill=(30,30,38)); f=ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/fonts/deva.ttf',96); t=BUSNAME[0]; f=f if ord(t[0])>200 else ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/fonts/latin.ttf',92); w=d.textlength(t,font=f); d.text(((2048-w)/2,492),t,font=f,fill=(120,24,24))
    for i in range(6):
        x=70+i*322; d.rounded_rectangle((x,70,x+270,340),26,fill=(30,30,38)); d.rounded_rectangle((x+16,86,x+254,324),18,fill=(168,214,232)); d.polygon([(x+30,324),(x+110,86),(x+150,86),(x+70,324)],fill=(205,234,244)); d.line((x+16,205,x+254,205),fill=(30,30,38),width=8)
        if i in(0,1,3,4):  # children look out
            hx=x+135+(i%2)*24-12; hc=((36,34,46),(74,46,34))[i%2]; d.ellipse((hx-62,196,hx+62,320),fill=(255,253,248),outline=(30,30,38),width=8); d.chord((hx-66,184,hx+66,310),182,358,fill=hc,outline=(30,30,38),width=6); [d.ellipse((hx+q-6,256,hx+q+6,276),fill=(30,30,38)) for q in(-20,20)]; d.arc((hx-22,262,hx+22,296),15,165,fill=(30,30,38),width=6); d.rectangle((x+16,312,x+254,324),fill=(168,214,232))
    return im
TEX.update(busside=lambda:_pil(_busside())); COL.update(busside='#F7BE26',bus='#F7BE26',busd='#1E1E26',busw='#A8D6E8',buslt='#FFF2C0',red2='#D23B2E',cupw='#FBF7EE',cupb='#3E7CB8')
def bus():
    """a yellow school bus, +x is forward, 21 long"""
    g=[(bx3((0,0,5.2),(20,7.2,7.0),.55),'bus',None,1.4),(bx3((0,0,8.95),(19.2,6.6,.7),.3),'cream',None,1.),(bx3((11.0,0,3.9),(3.6,6.8,3.8),.7),'bus',None,1.4),(bx3((9.98,0,6.9),(.25,6.0,2.7),.1),'busw',None,.8),(bx3((12.9,0,2.2),(.5,7.2,.9),.2),'busd',None,.8),(bx3((-10.2,0,2.2),(.5,7.2,.9),.2),'busd',None,.8),(bx3((12.85,0,3.9),(.2,3.2,1.6),.1),'busd',None,.6)]
    for y in(-2.6,2.6): g.append((blob((12.9,y,4.0),(.25,.55,.55),None,12,20),'buslt',None,.7)); g.append((blob((-10.1,y,4.6),(.2,.35,.35),None,10,16),'red2',None,.6))
    for x in(8.6,-6.6):
        for s in(-1,1): g+=[(sweep(np.array([[x,s*3.0,1.35],[x,s*3.75,1.35]]),1.35,m=36,side=(1,0,0),cap=(.15,.15)),'busd',None,1.),(sweep(np.array([[x,s*3.6,1.35],[x,s*4.02,1.35]]),.62,m=24,side=(1,0,0),cap=(.15,.15)),'grey',None,.6)]
    for s in(-1,1): p=page(19.2,5.9,'busside','bus',0,(0,-3.66,5.35),th=.01); g.append((p[0]@(I3 if s<0 else rot(0,0,math.pi)).T,*p[1:]))
    return g
def bx3(c,s,b): x,y,z=c; a,b_,h=s; P=np.array([[x,y,z-h/2],[x,y,z-h/2+b],[x,y,z+h/2-b],[x,y,z+h/2]]); k=np.array([1-b/max(a,.01),1,1,1-b/max(a,.01)]); return sweep(P,a/2*k,b_/2*k,32,side=(1,0,0),cap=(.02,.02),ex=9.)
def cup(broken=False):
    prof=[(.02,0),(.20,0),(.27,.10),(.31,.42),(.32,.62),(.285,.62),(.27,.42),(.02,.10)]; g=lathe(prof,'cupw',m=36,ol=.7); band=lathe([(.312,.40),(.322,.42),(.327,.50),(.318,.52)],'cupb',m=36,ol=.1); h=(sweep(spl([(.30,0,.52),(.52,0,.52),(.55,0,.26),(.30,0,.16)],14),.045,m=10,side=(0,1,0)),'cupw',None,.6)
    if not broken: return [g,band,h]
    G=g[0]; m=G.shape[1]; a=np.arange(m)/m*TAU; out=[]
    for k,(sg,off,ang) in enumerate(((1,(.16,0,.02),.5),(-1,(-.17,.02,0),-.45))):   # two halves, a jagged edge between them
        H=G.copy(); x=H[...,0]*sg; cut=.03*np.sign(np.sin(H[...,2]*26)); x=np.maximum(x,cut); H[...,0]=x*sg; out.append((H@rot(0,ang,0).T+np.array(off),'cupw',None,.7))
    out.append((sweep(np.array([[.36,-.18,.02],[.44,-.10,.02],[.40,-.02,.03]]),[.03,.07,.02],[.02,.03,.02],8,side=(0,0,1)),'cupb',None,.4)); return out
BUILD.update(bus=bus,cup=cup,cupbroken=lambda:cup(True))
COL.update(ropek='#C9A263',batw='#D9A866',batg='#2F6FB5',cball='#B3262B',tball='#D7E04A',plate='#F4F6FA',plateb='#4F86C6',umb='#D23B4E',umb2='#F2F0E8',pena='#2C5FC4',tea='#A85A24',bagc='#C98A4B',bagp='#E9E2D2',ink3='#26262C',keyc='#D9A93A',steel2='#C9CED8')
def ropeline(L=6.,r=.085,k='ropek'):
    """a twisted rope along x, its middle at 0"""
    x=np.linspace(-L/2,L/2,int(L*14)); g=[]
    for q in range(3): a=x*5.2+q*TAU/3; g.append((sweep(np.stack([x,np.cos(a)*r*.52,np.sin(a)*r*.52],1),r*.62,m=9,side=(0,1,0)),k,None,.45))
    return g
def bat():
    z=np.linspace(-1.55,.62,16); w=np.interp(z,[-1.55,-1.45,.2,.45,.62],[.24,.27,.27,.17,.085]); d=np.interp(z,[-1.55,-1.2,-.6,.3,.62],[.10,.17,.17,.10,.08]); return [(sweep(np.stack([z*0,z*0,z],1),w,d,24,ex=3.2,cap=(.5,.2)),'batw',None,1),(sweep(np.array([[0,0,z_] for z_ in np.linspace(.58,1.42,9)]),[.085,.084,.09,.084,.09,.084,.09,.084,.10],m=16),'batg',None,.8)]
def seamball(k): a=np.linspace(0,TAU,41); return [(blob((0,0,0),.235,None,20,32),k,None,.8),(sweep(np.stack([np.sin(a)*.232,np.cos(a)*.232,a*0],1),.014,.026,6,side=(0,0,1),cap=(0,0)),'white',None,.05)]
def plate(food=False):
    g=[lathe([(.02,0),(.42,0),(.46,.03),(.78,.12),(.80,.15),(.77,.16),(.46,.075),(.02,.06)],'plate',m=44,ol=.7),lathe([(.60,.115),(.68,.140),(.69,.142),(.61,.119)],'plateb',m=44,ol=.02)]
    if food: g+=[(blob((x,y,.13+.05*q),(.27,.27,.035),rot(.05*q,.04,q),8,22),'crust' if q%2 else 'cream',None,.5) for q,(x,y) in enumerate(((-.10,.05),(-.06,.02),(-.09,.03)))]+[(blob((.27,-.02,.13),(.17,.20,.08),None,10,18),'orange',None,.5)]
    return g
def pen(): return [rod([(0,0,.09),(0,0,.80)],.040,'pena',.55,12),(sweep(np.array([[0,0,0],[0,0,.05],[0,0,.11]]),[.008,.022,.038],m=12),'steel2',None,.4),rod([(0,0,.74),(0,0,.88)],.045,'pena',.5,12),box((.018,.03,.26),(0,-.055,.68),'steel2',b=.006,ol=.3)]
def glass_tea(): return [lathe([(.02,0),(.15,0),(.165,.05),(.205,.46),(.185,.46),(.150,.08),(.02,.06)],'glassy',m=30,ol=.7),lathe([(.02,.07),(.155,.07),(.187,.36),(.02,.37)],'tea',m=28,ol=.05)]
def paperbag():
    g=[box((.95,.52,1.15),(0,0,-1.02),'bagp',b=.05,ex=8),box((.955,.525,.16),(0,0,-1.02),'red',b=.02,ex=8,ol=.05)]
    return g+[rod([(-.24,y,-.46),(-.20,y*.35,-.16),(0,y*.12,-.02),(.20,y*.35,-.16),(.24,y,-.46)],.028,'bagc',.5,8) for y in(-.20,.20)]
def umbrella(open_=True):
    g=[rod([(0,0,-.2),(0,0,3.1)],.035,'steel2',.5,8),(sweep(spl([(0,0,-.62),(0,0,-.2),(0,0,.16)],12),.085,m=14),'ink3',None,.8),rod([(0,0,-.55),(0,-.04,-.78),(0,-.20,-.88),(0,-.34,-.74)],.065,'ink3',.8,12)]
    if open_:
        n=8
        for i in range(n):
            a0=i/n*TAU; t=np.linspace(0,1,9); w=np.linspace(0,1,7); S=np.array([[((1-abs(2*v-1)**2*.0)*math.sin(a0+v*TAU/n)*2.05*math.sin(u*1.35)/math.sin(1.35),-math.cos(a0+v*TAU/n)*2.05*math.sin(u*1.35)/math.sin(1.35),3.02-1.02*(1-math.cos(u*1.35))/(1-math.cos(1.35))-.16*u*u*(math.sin(v*math.pi)*-1+1)) for v in w] for u in t]); g.append((sheet(S,.03),'umb' if i%2 else 'umb2',None,.6))
        g.append(rod([(0,0,3.0),(0,0,3.28)],.04,'steel2',.5,8))
    else: g.append((sweep(np.array([[0,0,.55],[0,0,.9],[0,0,2.7],[0,0,3.05]]),[.10,.21,.10,.03],m=16),'umb',None,.8))
    return g
def tiffin(): return [box((1.0,.62,.50),(0,0,.27),'teal2',b=.12,ex=5),box((1.02,.64,.09),(0,0,.44),'cream',b=.04,ex=5,ol=.4)]
def note_(): return [page(.92,.46,'money','paper',.03,th=.012)]
def key(): a=np.linspace(0,TAU,25); return [(sweep(np.stack([np.sin(a)*.12,a*0,np.cos(a)*.12+.12],1),.032,m=8,side=(0,1,0),cap=(0,0)),'keyc',None,.5),rod([(0,0,0),(0,0,-.42)],.032,'keyc',.5,8),box((.12,.045,.06),(.06,0,-.38),'keyc',b=.01,ol=.4),box((.09,.045,.06),(.05,0,-.27),'keyc',b=.01,ol=.4)]
def _money():
    from PIL import Image as PI,ImageDraw
    im=PI.new('RGB',(560,280),(214,170,196)); d=ImageDraw.Draw(im); d.rectangle((10,10,549,269),outline=(120,70,110),width=6); d.ellipse((210,50,350,230),fill=(232,204,220),outline=(120,70,110),width=5); [d.line((30+i*18,30,30+i*18,90),fill=(150,96,136),width=5) for i in range(8)]; [d.rectangle((x,y,x+90,y+44),fill=(150,96,136)) for x,y in((30,200),(440,30))]; return im
TEX.update(money=lambda:_pil(_money())); COL['money']='#FFFFFF'
BUILD.update(rope=ropeline,bat=bat,cricketball=lambda:seamball('cball'),tennisball=lambda:seamball('tball'),plate=plate,platefood=lambda:plate(True),pen=pen,glass=glass_tea,paperbag=paperbag,umbrella=umbrella,umbrellac=lambda:umbrella(False),tiffin=tiffin,money=note_,key=key)
COL.update(jarg='#D9E8EC',cook='#C98238',choc='#5A3320',chalkw='#FBFBF6',bagb='#8A5A34',bagb2='#6B4426',satch='#3A3A48',satch2='#8E939F',brick='#B8583A',brick2='#C96A46',foil='#D8DCE4',ricew='#FBF7EA',veg='#6FAE4A',tick='#F2E6C4',thr='#D9383A',shirtb='#3F86C4',ktl='#D9483A',mskin='#FBFAFC',msl='#F05454')
def cookie(): return [(blob((0,0,0),(.24,.24,.07),None,10,24),'cook',None,.6)]+[(blob((.12*math.cos(a),.12*math.sin(a),.06),(.035,.035,.025),None,6,8),'choc',None,.05) for a in(0,1.3,2.5,3.9,5.1)]
def jar(lid=True):
    g=[lathe([(.02,0),(.56,0),(.62,.08),(.62,.95),(.50,1.12),(.50,1.20),(.46,1.20),(.46,1.10),(.57,.93),(.57,.10),(.02,.06)],'jarg',m=36,ol=.8)]+[(q[0]@rot(.5*math.sin(i*2.1),.4*math.cos(i*1.7),0).T+np.array([.26*math.cos(i*2.4),.26*math.sin(i*2.4),.16+.11*i]),*q[1:]) for i in range(7) for q in cookie()[:1]]
    return g+([lathe([(.02,1.36),(.10,1.36),(.12,1.26),(.54,1.26),(.56,1.20),(.02,1.18)],'red',m=30)] if lid else [])
def remote(): return [box((.42,.20,1.5),(0,0,0),'black',b=.07,ex=5)]+[(blob((x,-.105,z),(.055,.03,.055),None,6,10),c,None,.1) for z,row in((.52,('red','white','green2')),(.25,('grey','grey','grey')),(.02,('grey','grey','grey')),(-.22,('grey','grey','grey'))) for x,c in zip((-.12,0,.12),row)]
def shoe1(): 
    import people; ks=['white','blue','blue','white','white','white']; g=[]
    from toon import shoe_grids
    for q in shoe_grids(): g.append((q[0],('white','blue')[1 if q[1] in(1,2) else 0] if q[1] is not None else 'white',None,.8))
    return g
def chalk(): return [rod([(0,0,-.10),(0,0,.24)],.05,'chalkw',.6,12)]
def satchel(open_=False):
    g=[(blob((0,0,.72),(.92,.46,.86),None,22,34),'satch',None,1.),box((1.2,.22,.62),(0,-.42,.46),'satch',b=.12),rod([(-.5,-.55,.62),(.5,-.55,.62)],.03,'satch2',.3),rod([(-.32,0,1.42),(-.26,0,1.62),(.26,0,1.62),(.32,0,1.42)],.065,'satch2',.7),rod([(-.62,-.30,1.18),(0,-.42,1.42),(.62,-.30,1.18)],.03,'satch2',.3)]
    return g+[rod([(q*.5,.36,1.25),(q*.62,.72,.80),(q*.5,.40,.16)],.075,'satch2',.7) for q in(-1,1)]
def briefbag(): return [box((2.5,.62,1.55),(0,0,.80),'bagb',b=.14,ex=6),box((2.52,.66,.62),(0,-.02,1.26),'bagb2',b=.12,ex=6),rod([(-.42,0,1.55),(-.36,0,1.76),(.36,0,1.76),(.42,0,1.55)],.07,'bagb2',.8)]+[box((.18,.10,.30),(q*.7,-.36,.98),'gold' if 'gold' in COL else 'keyc',b=.03,ol=.5) for q in(-1,1)]
def tiffinopen(): return [box((1.0,.62,.42),(0,0,.21),'teal2',b=.12,ex=5),(blob((-.24,0,.40),(.22,.24,.13),None,10,16),'ricew',None,.4),(blob((.20,.08,.40),(.20,.18,.11),None,10,16),'veg',None,.4),(blob((.22,-.14,.41),(.18,.12,.10),None,10,16),'orange',None,.4)]
def tiffinempty(): return [lathe([(.02,.05),(.40,.05),(.44,.40),(.50,.42),(.50,.36),(.48,0),(.02,0)],'foil',m=4,ol=.8)] if 0 else [box((1.0,.62,.42),(0,0,.21),'steel2',b=.12,ex=5),box((.86,.48,.05),(0,0,.41),'iron',b=.10,ex=5,ol=.05)]
def brickt(): return [box((.98,.50,.46),(0,0,0),'brick',b=.05,ex=9)]
def bricks4(): return [box((.98,.50,.44),(q*.5*0+.03*((i%2)*2-1),((i%2)-.5)*.0,-.02+.46*i),('brick','brick2')[i%2],b=.05,ex=9) for i in range(4) for q in(0,)]+[box((.98,.50,.44),(.02,.52,-.02+.46*i),('brick2','brick')[i%2],b=.05,ex=9) for i in range(3)]
def ticket_(): return [page(.80,.40,'tick','paper',.02,th=.012)]
def note4(): return [box((.42,.05,.34),(0,0,0),'money',b=.02,ex=8,ol=.7)]
def spool(): return [rod([(-.42,0,0),(.42,0,0)],.05,'wood',.6,10),(sweep(np.array([[-.24,0,0],[.24,0,0]]),.15,m=20,side=(0,0,1),cap=(.1,.1)),'thr',None,.7)]
def kettle(): return [lathe([(.02,0),(.60,0),(.74,.35),(.62,.85),(.30,1.05),(.08,1.12),(.02,1.22)],'ktl',m=34),rod([(.6,0,.35),(.95,0,.6),(1.12,0,.98)],.10,'ktl'),rod([(-.42,0,.95),(-.34,0,1.50),(0,0,1.64),(.34,0,1.50),(.42,0,.95)],.065,'black',.8)]
def momhand():
    import hands; F=hands.shape('point').copy(); g=[(a[0]*1.25-np.array([.068*1.25,0,-.62*1.25]),'mskin',None,(a[3] if len(a)>3 else 1.)*.8) for a in hands.grids(F,False)]; return g+[(sweep(np.array([[-.06,0,.80],[-.06,.02,1.6],[-.06,.06,3.0]]),[.30,.36,.42],[.27,.33,.38],22),'msl',None,.9),(sweep(np.array([[-.06,0,.76],[-.06,0,1.06]]),[.29,.31],[.26,.28],20),'msl',None,.8)]
def shirtx(): return [(blob((0,0,0),(.74,.44,.17),None,16,26),'shirtb',None,.9),(blob((-.42,-.30,.05),(.42,.24,.13),rot(0,.2,.4),12,20),'shirtb',None,.8),(blob((.45,-.26,.03),(.40,.22,.12),rot(0,-.2,-.5),12,20),'shirtb',None,.8),box((.26,.16,.03),(.05,-.05,.17),'white',b=.02,ol=.4)]
def nib(): return [rod([(0,0,0),(0,0,.42)],.018,'steel2',.4,6),rod([(0,0,.40),(.10,-.10,.50),(.30,-.16,.36),(.5,-.1,.05)],.012,'white',.2,5)]
def quilt():
    x=np.linspace(-1.9,1.9,21); y=np.linspace(-.4,3.6,17); X,Y=np.meshgrid(x,y); Z=.10*np.sin(X*3.1+.6*np.sin(Y*2))*np.exp(-((Y+.2)/1.8)**2)+.05*np.cos(X*5+Y)-.55*np.clip(-(Y+.0)/.4,0,1)**1.5; return [(sheet(np.stack([X,Y,Z],-1),.16),'quiltb',None,.9),(sheet(np.stack([X[:,2:5],Y[:,2:5],Z[:,2:5]+.03],-1),.17),'quilty',None,.2),(sheet(np.stack([X[:,9:12],Y[:,9:12],Z[:,9:12]+.03],-1),.17),'quilty',None,.2),(sheet(np.stack([X[:,16:19],Y[:,16:19],Z[:,16:19]+.03],-1),.17),'quilty',None,.2)]
def wisp(f):
    z=np.linspace(0,1.7,22); k=np.clip(z/.5,0,1)*np.clip((1.7-z)/.8,0,1); g=[]
    for j,x0 in enumerate((-.13,.02,.15)): x=x0+(.05+.10*z)*np.sin(z*4.2-f*2*math.pi+j*2.1); g.append((sweep(np.stack([x,.06*np.cos(z*3-f*2*math.pi+j),z+.05*j],1),.004+.030*k,m=6),'steamw',None,.0))
    return g
def cover():
    """a quilt over somebody who lies along x: feet at -3.6, chest at 2.4"""
    x=np.linspace(-3.7,2.5,30); y=np.linspace(-2.75,2.75,27); X,Y=np.meshgrid(x,y); b=np.interp(X,[-3.7,-3.2,-2.6,-1,1,2.2,2.5],[.6,1.85,1.62,1.36,1.48,1.62,1.45]); Z=b*np.exp(-(np.abs(Y)/1.22)**2.8)+.07*np.sin(X*2.3+Y*1.4)+.05*np.sin(Y*4-X); Z=np.where(np.abs(Y)>2.35,Z-(np.abs(Y)-2.35)*2.6,Z); S_=lambda a,c,d,t,k,o:(sheet(np.stack([X[:,a:c],Y[:,a:c],Z[:,a:c]+d],-1),t),k,None,o)
    return [S_(0,30,0,.18,'quiltb',.9),S_(4,7,.03,.19,'quilty',.15),S_(13,16,.03,.19,'quilty',.15),S_(22,25,.03,.19,'quilty',.15)]
COL.update(steamw='#FFFFFF')
def _vid():
    from PIL import Image as PI,ImageDraw
    im=PI.new('RGB',(512,1024),(120,190,240)); d=ImageDraw.Draw(im); ink=(34,22,66); d.rectangle((0,560,512,1024),fill=(226,188,136)); d.rectangle((0,360,512,570),fill=(240,216,164)); [d.rectangle((x,400,x+60,480),fill=(140,196,220),outline=ink,width=5) for x in(40,150,300,410)]; d.rounded_rectangle((180,560,330,790),40,fill=(28,102,223),outline=ink,width=9); d.rounded_rectangle((190,770,245,930),14,fill=(34,42,66),outline=ink,width=8); d.rounded_rectangle((265,770,320,930),14,fill=(34,42,66),outline=ink,width=8); d.ellipse((160,360,350,570),fill=(255,255,255),outline=ink,width=9); [d.ellipse((x,440,x+22,480),fill=ink) for x in(215,275)]; d.chord((215,480,300,540),0,180,fill=(150,40,50),outline=ink,width=6); d.line((320,640,470,470),fill=(217,168,102),width=40); d.ellipse((400,250,450,300),fill=(180,40,44),outline=ink,width=6); d.polygon([(236,960),(236,1006),(280,983)],fill=(255,255,255)); return im
TEX['vid1']=lambda:_pil(_vid()); COL['vid1']='#FFFFFF'
COL.update(quiltb='#3F6FB5',quilty='#F0B13C'); BUILD['fish']=lambda:[(sweep(np.array([[0,0,-1.1],[0,0,-.7],[0,0,0],[0,0,.55],[0,0,.75]]),[.10,.30,.36,.16,.08],[.06,.15,.18,.09,.05],20),'steel2',None,.8),flat([(-.08,.7),(.08,.7),(.34,1.12),(0,.98),(-.34,1.12)],.05,'grey'),(blob((.20,-.13,-.78),(.06,.03,.06),None,8,12),'black',None,.1)]
BUILD['redshoe']=lambda:[(q[0],'red' if q[1]=='blue' else q[1],*q[2:]) for q in shoe1()]
BUILD['swad']=lambda:[(sweep(np.array([[-.55,0,0],[-.2,0,.06],[.5,0,.10],[1.15,0,.12]]),[.22,.42,.52,.40],[.20,.36,.42,.34],24),'blue' if 'blue' in COL else 'teal',None,.8),(blob((1.45,-.04,.22),(.42,.42,.42),None,18,26),'white',None,.8),(sweep(np.stack([1.32+0*np.linspace(0,TAU,25),np.sin(np.linspace(0,TAU,25))*.44,.18+np.cos(np.linspace(0,TAU,25))*.44],1),.10,m=8,cap=(0,0)),'blue' if 'blue' in COL else 'teal',None,.6)]+[(sweep(np.array([[1.52+.0,-.14+q*.17-.06,.62],[1.54,-.14+q*.17,.60],[1.52,-.14+q*.17+.06,.62]]),.016,m=5),'black',None,.05) for q in(0,1)];
BUILD['quilt']=quilt; BUILD.update(polep=lambda:[rod([(0,0,-1.1),(0,0,1.1)],.118,'autoy' if 'autoy' in COL else 'orange',.5,16)],satchel2=lambda:[(q[0],{'satch':'pink','satch2':'cream'}.get(q[1],q[1]),*q[2:]) for q in satchel()],phonev=lambda:phone('vid1'),glassw=glass_tea)
BUILD.update(remote=remote,jar=jar,jaropen=lambda:jar(False),cookie=cookie,shoe1=shoe1,chalk=chalk,satchel=satchel,briefbag=briefbag,tiffinc=tiffinopen,tiffine=tiffinempty,brick=brickt,stack=bricks4,ticket=ticket_,note4=note4,spool=spool,kettle=kettle,momhand=momhand,shirtx=shirtx,nib=nib,steam_=lambda:[(blob((0,0,0),(.16,.16,.20),None,8,12),'white',None,.02)],cover=cover,**{'wisp%d'%i:(lambda i=i:wisp(i/10)) for i in range(10)},heart_=lambda:[(blob((q*.11,0,.06),(.16,.08,.17),rot(0,q*.5,0),10,14),'red',None,.5) for q in(-1,1)])
class Things:
    """builds a thing the first time it is asked for"""
    def __init__(t): t.at={}; t.o={}; t.mk={}; t.i={}
    def mat(t,k):
        if k not in t.mk: im=put_image(image('thx_'+k,8,8),TEX[k]()) if k in TEX else None; t.mk[k]=T_(k,COL[k],img=im); k in MATS and toon.PAR['th_'+k].__setitem__('map',MATS[k] if len(MATS[k])==7 else (*MATS[k],*(.6,.5,.25,.5,0)[len(MATS[k])-2:]))
        return t.mk[k]
    def get(t,name,copy=0):
        key=(name,copy)
        if key not in t.o: g=BUILD[name](); ks=list(dict.fromkeys(x[1] for x in g)); e=empty('th_%s%d'%key); p=Part('%s%d'%key,e,[t.mat(k) for k in ks]); p.set([(x[0],ks.index(x[1]),*x[2:]) for x in g]); p.root=e; t.o[key]=p
        return t.o[key]
    def hide(t):
        for p in t.o.values(): p.o.hide_render=True
        t.i={}
    def put(t,name,M,s=1.):
        i=t.i.get(name,0); t.i[name]=i+1; p=t.get(name,i); p.o.hide_render=False; p.root.matrix_world=M@Matrix.Diagonal((s,s,s,1)); t.at[name]=(M,s); return p
    def all(t): return [p.o for p in t.o.values()]
def MX(loc=(0,0,0),e=(0,0,0)): return Matrix.Translation(Vector(loc))@Euler(tuple(R(x) for x in e)).to_matrix().to_4x4()
import acting
def place(T,A,th,q=None):
    """things of a pose: in the hands, on the body, on the floor"""
    bpy.context.view_layer.update(); r=A.root.matrix_world.copy(); r0=r.to_3x3().normalized().to_4x4(); base=Matrix.Translation(r.translation)@r0; k=r.to_scale()[0]
    for n,w,loc,e,s,*win in th:
        if win and q is not None and not win[0][0]<=q<win[0][1]: continue
        E_=Euler(tuple(R(x) for x in e)).to_matrix().to_4x4()
        if w=='T': loc=(loc[0],loc[1],loc[2]+acting.tossz(acting.NOW[0])[1]*k); e=(acting.NOW[0]*140,0,20); E_=Euler(tuple(R(x) for x in e)).to_matrix().to_4x4()   # a ball thrown and caught by the right hand
        if w in 'LRT': M=Matrix.Translation(A.grip(0 if w=='L' else 1).translation)@r0@Matrix.Translation(Vector(loc))@E_
        elif w=='B': m=A.mount(.45); M=Matrix.Translation(m.translation)@m.to_3x3().normalized().to_4x4()@Matrix.Translation(Vector(loc)*k)@E_
        else: M=base@Matrix.Translation(Vector(loc)*(k if n not in('rockingchair','armchair','bench','amp') else 1))@E_
        T.put(n,M,s*k/1.1)
BUILD['finger']=lambda:[(sweep(np.array([[-1.2,0,0],[0,0,0],[1.2,0,0]]),.10,.10,18,side=(0,1,0)),'white',None,.1)]      # stands for a finger that somebody else holds: th='finger', size = width of that finger in the world / .20
import hands as _h; _h.G('finger',p=(0,.10,0),n=(0,-1,0),th=(1,0,0),z=-.34); _h.G('finger','front',p=(0,-.10,0),n=(0,1,0),th=(1,0,0),z=-.34); _h.G('finger','right',p=(0,0,-.10),n=(0,0,1),th=(1,0,0),z=-.34); _h.G('finger','left',p=(0,0,.10),n=(0,0,-1),th=(1,0,0),z=-.34)      # a pole or a rope that stands upright, turned (0,-90,where the person looks): the palm from the side, the fingers round the front
