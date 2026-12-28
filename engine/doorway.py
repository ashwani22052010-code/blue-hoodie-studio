"""Things and creatures of the film 'door': the red door (frame, leaf that swings, his bedroom behind it), a camel that kneels and gets up, saddle, toast, goggles, rope over the shoulder, wooden doll with a smile that is painted,
paint brush, chess set and single pieces, tea basket for the back, sledge lantern. Live helpers: door(), camel_(), snowfall(), onhead via wonder, onback(), sandwind()."""
import math,numpy as np,os
from things import *
import things,fx,hands
from things import bx3,_pil
from wonder import M_
from mathutils import Matrix,Euler,Vector
from PIL import Image as PI_,ImageDraw as ID_
S,C=math.sin,math.cos
COL.update(wallq='#79A6A2',floorq='#A8703F',dred='#D2332F',dred2='#A92228',dfr='#F2E3C2',brass='#E0AA3E',dstep='#A8764A',roomq='#8FB8B4',camel='#D9A05C',camel2='#EBC184',camel3='#A8703C',cnose='#8A5A40',sad1='#B8343A',sad2='#2F6F8A',sad3='#F2C23C',tst1='#E8B568',tst2='#B8722E',btr='#FFE27A',gogl='#7A4A2A',goglg='#8FD4E8',doll1='#E2B47A',doll2='#D8432F',doll3='#3F7FC4',dollh='#6A3E22',lipr='#C8283A',brh='#E2B23C',brt='#C8283A',chw='#F4E6C8',chb='#6A3A26',ropeb='#D8B274',bask='#C8924E',bask2='#9A6630',teal_='#6DB84E')
def _room():
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pics','bedroom.jpg'); im=PI_.open(p).convert('RGB') if os.path.exists(p) else PI_.new('RGB',(480,990),(143,184,180)); return _pil(im)
TEX['roomq']=_room
def _squares():
    im=PI_.new('RGB',(512,512),(244,230,200)); d=ID_.Draw(im); [d.rectangle((i*64,j*64,i*64+63,j*64+63),fill=(122,70,44)) for i in range(8) for j in range(8) if (i+j)%2==0]; return _pil(im)
TEX['chsq']=_squares; COL['chsq']='#C8A070'
DW,DH=2.45,10.0      # half the width and the height of the opening
def dframe(deep=0):
    """deep: a real little room behind it, for somebody who stands in the door; else the picture hangs close behind the frame and is not seen from the side"""
    g=[box((.62,.95,DH+.75),(q*(DW+.31),0,(DH+.75)/2),'dfr',b=.07) for q in(-1,1)]+[box((2*DW+1.9,1.15,.62),(0,0,DH+.40),'dfr',b=.08),box((2*DW+2.3,1.35,.24),(0,0,DH+.82),'dfr',b=.06),box((2*DW+1.5,1.7,.24),(0,-.1,.12),'dstep',b=.06)]
    g+=[box((.9,1.05,.9),(q*(DW+.31),0,DH+.40),'dred',b=.08) for q in(-1,1)]+[(blob((q*(DW+.31),-.58,DH+.40),(.24,.08,.24),None,10,16),'brass',None,.5) for q in(-1,1)]
    if deep==2: return g
    if not deep: g.append(page(2*DW+1.0,DH+.3,'roomq','dfr',0,(0,.60,DH/2+.15),th=.02)); return g
    g.append(page(6.6,11.2,'roomq','dfr',0,(0,3.1,5.4),th=.02)); return g+[box((.12,2.8,DH+.6),(q*(DW+.60),1.80,DH/2+.2),'wallq',b=.02,ol=.0) for q in(-1,1)]+[box((2*DW+1.2,2.9,.12),(0,1.75,.12),'floorq',b=.02,ol=0),box((2*DW+1.2,2.9,.12),(0,1.75,DH+.55),'dfr',b=.02,ol=0)]
def dleaf():
    """the hinge is at (0,0,0), the leaf goes to +x"""
    w,h=2*DW-.06,DH-.34; g=[box((w,.30,h),(w/2,0,h/2),'dred',b=.05)]
    for z,hh in((h*.24,h*.34),(h*.70,h*.42)):
        for x in(w*.28,w*.72):
            for y in(-1,1): g.append(box((w*.34,.08,hh),(x,y*.17,z),'dred2',b=.04,ol=.6))
    for y in(-1,1): g+=[(blob((w-.42,y*.42,h*.46),(.21,.19,.21),None,14,22),'brass',None,.8),(blob((w-.42,y*.20,h*.46),(.28,.06,.42),None,10,18),'brass',None,.5)]
    st=lambda r0,r1,n=5: [( (r0 if i%2==0 else r1)*S(i*math.pi/n),(r0 if i%2==0 else r1)*C(i*math.pi/n)) for i in range(2*n)]
    for y in(-1,1): g.append((np.stack([np.stack([w/2+np.array([p[0] for p in st(.52,.24)])*f,np.full(10,y*(.17+t)),h*.70+np.array([p[1] for p in st(.52,.24)])*f],1) for f,t in((.01,.09),(.94,.09),(1.,.05),(1.,-.02))][::y]),'brass',None,.6))
    return g+[(sweep(np.array([[-.02,0,z-.3],[-.02,0,z+.3]]),.10,m=10),'brass',None,.5) for z in(1.2,h/2,h-1.2)]
def bone2(H,F,L,back):
    """a leg of two bones in the plane of the body: hip, knee, foot"""
    H,F=np.array(H,float),np.array(F,float); d=F-H; l=min(np.linalg.norm(d),2*L*.995); u=d/(np.linalg.norm(d)+1e-9); n=np.array([u[2],0,-u[0]])*back; k=H+u*l/2+n*math.sqrt(max(0,L*L-l*l/4)); return H,k,H+u*l
def camelg(h=1.,jaw=0.,look=0.,blink=.35):
    """looks to +x. h: 0 kneels .. 1 stands (the hind legs rise first, then the front: everybody on it is thrown forward, then back)"""
    s_=lambda a,b:(lambda x:x*x*(3-2*x))(max(0,min(1,(h-a)/(b-a)))); zr=1.55+3.95*s_(0,.62); zf=1.55+3.95*s_(.40,1.); X=np.array([-3.1,-2.5,-1.3,0,1.3,2.3,2.9]); Z=lambda x:zr+(zf-zr)*(x+2.4)/4.6; zz=np.array([Z(x) for x in X]); P=np.stack([X,X*0,zz+np.array([.10,.10,.18,.24,.12,.05,.20])],1)
    g=[(sweep(P,[.35,.95,1.22,1.28,1.24,1.05,.62],[.40,1.0,1.18,1.25,1.30,1.12,.66],28),'camel',None,1.2)]; T=lambda x,y,z:(x,y,Z(x)+z)
    g+=[(sweep(np.array([T(-1.35,0,.9),T(-.9,0,1.7),T(-.25,0,2.45),T(.45,0,1.75),T(.95,0,.9)]),[.55,.72,.42,.70,.55],[.8,.78,.36,.76,.8],22,side=(0,1,0)),'camel',None,1.),(blob(T(-.22,0,2.42),(.52,.42,.40),None,12,18),'camel3',None,.7)]
    # neck and head: an S, a proud small head, heavy lids
    b=np.array(T(2.5,0,.35)); hx,hz=5.0+.10*S(look),b[2]+4.0+.12*C(look); n_=spl([b,b+[1.1,0,-.42],b+[1.95,0,.65],b+[2.05,.10*S(look),2.3],(hx-.35,.25*S(look),hz-.15)],22); g.append((sweep(n_,np.interp(np.linspace(0,1,22),[0,.2,.6,1],[.86,.66,.46,.42]),m=22),'camel',None,1.)); g.append((sweep(n_[2:14]+np.array([.18,0,-.36]),np.interp(np.linspace(0,1,12),[0,.4,1],[.30,.38,.12]),m=12),'camel3',None,.5))
    y0=.25*S(look); H=lambda x,y,z:(hx+x,y0+y,hz+z); g+=[(blob(H(0,0,0),(.74,.58,.58),None,20,28),'camel',None,1.),(sweep(np.array([H(.2,0,-.02),H(.8,0,-.16),H(1.28,0,-.26),H(1.52,0,-.28)]),[.50,.44,.46,.24],[.46,.36,.34,.20],22,side=(0,1,0)),'camel2',None,.9),(sweep(np.array([H(.35,0,-.36),H(.85,.12*S(jaw*6.28),-.60-.10*abs(S(jaw*3.14))),H(1.34,.20*S(jaw*6.28),-.62-.12*abs(S(jaw*3.14)))]),[.34,.33,.26],[.20,.18,.15],16,side=(0,1,0)),'camel2',None,.8)]
    for q in(-1,1):
        g+=[(blob(H(1.46,q*.16,-.12),(.07,.045,.05),None,6,10),'cnose',None,.1),(blob(H(.22,q*.46,.16),(.25,.17,.25),None,14,20),'white',None,.6),(blob(H(.31,q*.59,.10),(.12,.06,.15),None,10,14),'black',None,.0),(blob(H(.34,q*.64,.15),(.035,.02,.04),None,6,8),'white',None,.0),(blob(H(.21,q*.48,.16+.26*(1-blink)*.6+.05),(.28,.19,.26*blink+.05),None,12,20),'camel',None,.6)]
        g+=[(sweep(np.array([H(.40+.05*j,q*.62,.22),H(.52+.08*j,q*.76,.24)]),[.030,.006],m=5),'black',None,.05) for j in(-1,0,1)]; g.append((sweep(np.array([H(-.42,q*.34,.42),H(-.60,q*.66,.72),H(-.72,q*.82,.80)]),[.10,.18,.03],[.07,.09,.02],10),'camel',None,.7))
    g+=[(blob(H(-.12,0,.56),(.36,.34,.22),None,12,18),'camel3',None,.7),(sweep(np.array([H(1.50,-.20,-.36),H(1.60,0,-.40),H(1.50,.20,-.36)]),.022,m=6),'cnose',None,.05)]
    # halter with tassels
    a=np.linspace(0,TAU,21); g.append((sweep(np.stack([np.full(21,hx+.92),y0+.47*np.sin(a),hz-.24+.46*np.cos(a)],1),.045,m=8,side=(1,0,0),cap=(0,0)),'sad1',None,.4)); [g.append((sweep(np.array([H(.92,q*.47,-.2),H(.45,q*.56,.02),H(-.25,q*.52,.12)]),.04,m=8),'sad1',None,.4)) for q in(-1,1)]; [g.append((sweep(np.array([H(.92,q*.50,-.28),H(.92,q*.52,-.55),H(.92,q*.52,-.72)]),[.04,.10,.07],m=8),'sad3',None,.4)) for q in(-1,1)]
    # legs
    kn=1-s_(0,.62); kf=1-s_(.40,1.)
    for y in(-1,1):
        for x,k,zh,bk in((1.95,kf,zf,-1),(-2.15,kn,zr,1)):
            fx_=x+(-1.35*k if bk<0 else 1.5*k); A,K_,F_=bone2((x,0,zh-.15),(fx_,0,.32),2.62,bk if bk<0 else 1); 
            if k>.5: K_[2]=max(.42,K_[2])
            q=np.array([0,y*.74,0]); g.append((sweep(spl([A+q*.9,(A+K_)/2+q,K_+q],9),np.interp(np.linspace(0,1,9),[0,.5,1],[.62,.42,.30]),m=16),'camel',None,1.)); g+=[(blob(K_+q,(.34,.31,.36),None,12,18),'camel3',None,.8),(sweep(np.array([K_+q,(K_+F_)/2+q,F_+q]),[.29,.21,.22],m=14),'camel',None,.9),(blob(F_+q+[.12,0,-.14],(.50,.42,.20),None,12,20),'camel3',None,.8)]
    t=S(look*2)*.3; g.append((sweep(np.array([T(-3.0,0,.35),T(-3.45,t*.5,-.2),T(-3.40,t,-1.1*min(1,zr/3))]),[.16,.10,.06],m=10),'camel',None,.7)); g.append((blob(T(-3.40,t,-1.25*min(1,zr/3)),(.14,.14,.30),None,10,12),'camel3',None,.6))
    # blanket and saddle over the hump
    sad=lambda x0,x1,g0,k,d: (sheet(np.array([[ (x,(1.36+g0)*S(a),Z(x)+.30+(1.18+g0+1.15*max(0,1-abs(x+.2)/1.5)*max(0,C(a))**3)*C(a)-(.0 if abs(a)<1.5 else .5*(abs(a)-1.5))) for a in np.linspace(-d,d,27)] for x in np.linspace(x0,x1,9)]),.10),k,None,.8)
    g+=[sad(-1.95,1.55,.05,'sad1',1.95),sad(-1.5,1.1,.13,'sad2',1.70),sad(-1.15,.75,.20,'sad3',1.20)]
    for q in(-1,1): g+=[(sweep(np.array([(x,q*1.40,Z(x)-.28),(x,q*1.44,Z(x)-.62),(x,q*1.42,Z(x)-.80)]),[.04,.11,.07],m=8),('sad3','sad2')[i%2],None,.4) for i,x in enumerate(np.linspace(-1.85,1.45,8))]
    return g
def seat_(h): s_=lambda a,b:(lambda x:x*x*(3-2*x))(max(0,min(1,(h-a)/(b-a)))); zr=1.55+3.95*s_(0,.62); zf=1.55+3.95*s_(.40,1.); return (zr+zf)/2,math.atan2(zr-zf,4.6)
def saddle(): return [(blob((0,0,.55),(1.5,.9,.55),None,16,26),'sad1',None,1.),(blob((0,0,.85),(1.0,.75,.42),None,14,22),'sad3',None,.8),box((.3,1.2,1.1),(-1.3,0,1.2),'camel3',b=.12),box((.3,1.0,.9),(1.3,0,1.1),'camel3',b=.12)]
def toast(bite=0):
    p=[(-.42,-.46),(.42,-.46),(.46,.16),(.50,.40),(.28,.56),(0,.50),(-.28,.56),(-.50,.40),(-.46,.16)]; q=[(x*.86,z*.86) for x,z in p]; g=[flat(p,.17,'tst2',.7),flat(q,.20,'tst1',.2)]; g.append((blob((-.02,-.12,.06),(.24,.07,.20),None,10,20),'btr',None,.3)); g.append((blob((-.02,.12,.06),(.24,.07,.20),None,10,20),'btr',None,.3)); return g
def goggles():
    g=[]; a=np.linspace(0,TAU,29)
    for s in(-1,1): cx=s*.40; g+=[(sweep(np.stack([cx+.32*np.cos(a),-.98+.30*(cx+.32*np.cos(a))**2*1.0,.27*np.sin(a)],1),.075,.11,10,side=(0,1,0),cap=(0,0)),'gogl',None,.8),(blob((cx,-.96+.05,0),(.27,.08,.23),None,12,20),'goglg',None,.2),(blob((cx-.08,-1.03,.08),(.07,.02,.045),rot(0,.5,0),6,10),'white',None,.0)]
    b=np.linspace(.62,TAU-.62,34); g.append((sweep(np.stack([1.035*np.sin(b),-1.035*np.cos(b),b*0],1),.045,.15,10,side=(0,0,1)),'black',None,.7)); g.append(rod([(-.10,-1.0,0),(.10,-1.0,0)],.06,'gogl',.5,8)); return g
def ropecoil():
    g=[]
    for j in range(4): a=np.linspace(0,TAU,41); r=1+.035*j; g.append((sweep(np.stack([1.42*r*np.sin(a)*.86,np.full(41,-.10+.10*(j%2))-.0,1.95*r*np.cos(a)],1),.105,m=10,side=(0,1,0),cap=(0,0)),'ropeb',None,.7))
    return g
def puppet(smile=0.):
    """a wooden doll that sits; without a mouth until somebody paints it"""
    g=[(sweep(np.array([[0,0,.0],[0,0,.5],[0,0,1.05],[0,0,1.25]]),[.46,.52,.42,.2],m=22),'doll2',None,.9),(blob((0,-.02,1.95),(.74,.70,.72),None,24,34),'doll1',None,1.),(sweep(np.array([[0,0,2.30],[0,.02,2.62],[0,.05,3.0]]),[.72,.50,.04],m=44),'doll3',None,.8),(blob((0,.05,3.02),(.12,.12,.12),None,8,12),'sad3',None,.5),(blob((0,-.72,1.88),(.10,.12,.10),None,8,12),'doll2',None,.4)]
    for q in(-1,1): g+=[(blob((q*.26,-.64,2.06),(.085,.05,.12),None,8,12),'black',None,.0),(blob((q*.42,-.55,1.76),(.12,.05,.09),None,8,12),'pinkn' if 'pinkn' in COL else 'pink',None,.0),(sweep(np.array([[q*.44,0,1.0],[q*.72,-.10,.62],[q*.66,-.36,.28]]),[.13,.12,.11],m=10),'doll2',None,.7),(blob((q*.66,-.42,.22),(.13,.13,.12),None,8,12),'doll1',None,.6),(sweep(np.array([[q*.26,-.1,.12],[q*.34,-.66,.16],[q*.36,-1.05,.16]]),[.19,.17,.15],m=12),'doll3',None,.8),(blob((q*.36,-1.18,.26),(.18,.18,.27),None,10,14),'dollh',None,.7)]
    if smile>.03: a=np.linspace(-1.05,-1.05+2.1*smile,max(4,int(18*smile))); x=.34*np.sin(a); z=1.80-.24*np.cos(a)+.02; g.append((sweep(np.stack([x,-np.sqrt(np.maximum(.01,1-(x/.74)**2-((z-1.95)/.72)**2))*.70-.035,z],1),.040,m=8),'lipr',None,.0))
    return g
def brush(): return [rod([(0,0,.18),(0,0,.95),(0,0,1.55)],.042,'brh',.6,12),rod([(0,0,.02),(0,0,.22)],.052,'steel',.4,12),(sweep(np.array([[0,0,.05],[0,0,-.10],[0,0,-.24]]),[.05,.062,.006],m=10),'brt',None,.4)]
def piece(k='P',c='chw',s=1.):
    base=[(.02,0),(.20,0),(.205,.05),(.17,.09),(.12,.13)]; P=dict(P=base+[(.075,.22),(.075,.32),(.11,.34),(.06,.36)],R=base+[(.10,.24),(.10,.42),(.14,.45),(.14,.56),(.02,.56)],B=base+[(.08,.26),(.07,.46),(.12,.48),(.06,.50)],Q=base+[(.09,.28),(.075,.56),(.13,.58),(.10,.62),(.15,.74),(.02,.74)],K=base+[(.095,.28),(.08,.60),(.135,.62),(.11,.66),(.14,.78),(.02,.80)],N=base+[(.11,.18),(.02,.19)])[k]; g=[lathe([(r*s,z*s) for r,z in P],c,m=22,ol=.4)]
    if k=='P': g.append((blob((0,0,.42*s),(.095*s,)*3,None,10,16),c,None,.4))
    if k=='B': g.append((blob((0,0,.60*s),(.085*s,.085*s,.13*s),None,10,16),c,None,.4))
    if k=='K': g+=[box((.05*s,.05*s,.18*s),(0,0,.88*s),c,b=.01,ol=.3),box((.14*s,.05*s,.05*s),(0,0,.89*s),c,b=.01,ol=.3)]
    if k=='Q': g.append((blob((0,0,.78*s),(.05*s,)*3,None,8,12),c,None,.3))
    if k=='N': g+=[(sweep(np.array([[0,.05,.16],[0,.05,.34],[0,.0,.50],[0,-.06,.56]])*s,np.array([.09,.10,.085,.05])*s,m=12),c,None,.4),(sweep(np.array([[0,.02,.52],[0,-.12,.47],[0,-.22,.40]])*s,np.array([.08,.075,.05])*s,m=12),c,None,.4)]+[(sweep(np.array([[q*.04,.04,.55],[q*.05,.05,.64]])*s,np.array([.03,.005])*s,m=6),c,None,.2) for q in(-1,1)]
    return g
def chess(miss=()):
    """the board (2.5 wide) with everything on it; miss: (file, rank) squares left empty"""
    q=.29; g=[box((2.62,2.62,.16),(0,0,.08),'chb',b=.04),page(2.34,2.34,'chsq','chb',0,(0,0,.20),rot(math.radians(-90),0,0),th=.02)]
    for i in range(8):
        for r,c,k in((0,'chw','RNBQKBNR'[i]),(1,'chw','P'),(6,'chb','P'),(7,'chb','RNBQKBNR'[i])):
            if (i,r) in miss: continue
            M=rot(0,0,math.pi/2*(1 if r<4 else -1)+math.pi); g+=[(x[0]@M.T+np.array([(r-3.5)*q,(i-3.5)*q,.185]),*x[1:]) for x in piece(k,c,.78)]
    return g
def basketb(full=1):
    """a tea picker's basket, open above"""
    g=[lathe([(.02,0),(.62,0),(.78,.6),(.98,1.7),(1.04,2.2),(.94,2.2),(.86,1.6),(.02,1.55)],'bask',m=36)]+[(ring(z,r,r,.05,36,8),'bask2',None,.4) for z,r in((.35,.74),(.95,.86),(1.55,.97),(2.2,1.02))]+[rod([(.63*S(a),.63*C(a),.05),(.86*S(a),.86*C(a),1.0),(1.03*S(a),1.03*C(a),2.15)],.032,'bask2',.3,6) for a in np.arange(12)*TAU/12]
    r=np.random.default_rng(2); return g+([(blob((0,0,2.05),(.88,.88,.42),None,14,24),'teal_',None,.7)]+[(sweep(np.array([[x,y,2.3],[x*1.1,y*1.1,2.62],[x*1.25,y*1.25,2.78]]),[.03,.13,.01],[.02,.03,.01],8),'teal_' if i%2 else 'green',None,.3) for i,(x,y) in enumerate(r.uniform(-.7,.7,(26,2)))] if full else [])
BUILD.update(dframe=dframe,dframed=lambda:dframe(1),dleaf=dleaf,saddle=saddle,toast=toast,goggles=goggles,ropecoil=ropecoil,brush=brush,chess=chess,chessm=lambda:chess(((4,0),)),dframee=lambda:dframe(2),basketb=basketb,kingw=lambda:piece('K','chw',1.15),kingb=lambda:piece('K','chb',1.15),knightw=lambda:piece('N','chw',1.15),pawnw=lambda:piece('P','chw',1.15),flake_=lambda:[(blob((0,0,0),(.075,.075,.075),None,6,8),'white',None,.0)])
for i in range(8): BUILD['camk%d'%i]=(lambda i:lambda:camelg(0.,i/8,S(i/8*TAU)*.6,.55 if i<7 else .9))(i)
for i in range(17): BUILD['camu%d'%i]=(lambda i:lambda:camelg(i/16,.2,.3,.25))(i)
for i in range(11): BUILD['pup%02d'%i]=(lambda i:lambda:puppet(i/10))(i)
BUILD['ropeu']=lambda:[rod([(0,0,0),(1.,0,0)],.075,'ropeb',.5,8,(0,1,0))]
BUILD['camst']=lambda:camelg(1.,.0,.8,.6); BUILD['camst2']=lambda:camelg(1.,.4,-.9,.4)
G=hands.G; X_,Y_,Z_=(1,0,0),(0,1,0),(0,0,1)
G('toast',p=(.06,.10,-.34),n=(0,-1,0),th=(-1,0,0),z=-.52,d=.04,start=.12); G('toast','side',p=(.50,0,-.1),n=(-1,0,0),th=(0,-1,0),z=-.52,start=.25)
G('brush',p=(0,.045,.42),n=(0,-1,-.15),th=(0,.25,-1),z=-.56,d=.15,start=.55); G('ropecoil',p=(1.2,.1,0),n=(-1,0,0),th=Z_,z=-.34)
for k in('kingw','kingb','knightw','pawnw'): G(k,p=(0,.10,.34),n=(0,-1,0),th=Z_,z=-.66,d=.18,use=(1,1,.7,.5),start=.45)
hands.ROUND|={'kingw','kingb','pawnw'}
# ------------------------------------------------------------------ live
def door(at,z=0.,r=0.,a=lambda q,t:0.,s=1.,deep=0):
    """the red door. a: how far it is open, 0..1 (it opens towards us, hinge on the left)"""
    def f(T,sh,u,q,t):
        M=Matrix.Translation((*at,z))@Matrix.Rotation(r,4,'Z'); T.P.t.put(('dframe','dframed','dframee')[deep],M,s); k=a(q,t) if callable(a) else a; T.P.t.put('dleaf',M@Matrix.Translation(((-DW+.03)*s,-.36*s,.26*s))@Matrix.Rotation(-k*1.95,4,'Z'),s)
    return f
def ramp_(q0,q1,a=0.,b=1.): return lambda q,t:a+(b-a)*(lambda x:x*x*(3-2*x))(max(0,min(1,(q-q0)/(q1-q0))))
def camel_(at,r=0.,z=0.,s=1.15,up=None):
    """kneels and chews; up=(q0,q1): gets up in that time. f.seat(q) = where a rider sits (matrix)"""
    def lev(q): return 0. if up is None else max(0,min(1,(q-up[0])/(up[1]-up[0])))
    def f(T,sh,u,q,t): h=lev(q); T.P.t.put('camk%d'%int(t*7%8) if h<=0 else 'camu%d'%int(round(h*16)),Matrix.Translation((*at,z))@Matrix.Rotation(r,4,'Z'),s)
    f.level=lev; f.mat=lambda q,t=0:(lambda zz,p:Matrix.Translation((*at,z))@Matrix.Rotation(r,4,'Z')@Matrix.Translation((0,0,zz*s))@Matrix.Rotation(p,4,'Y'))(*seat_(lev(q))); f.afloat=1; return f
def snowfall(c=(0,0),n=300,r=26.,h=20.,v=.16,seed=1,wind=.8):
    import random; R_=random.Random(seed); D=[(R_.uniform(-r,r),R_.uniform(-r,r),R_.random(),R_.random()*6.28,R_.uniform(.7,1.9)) for _ in range(n)]
    def f(T,sh,u,q,t):
        cam=toon.CAM[0]
        for x,y,p,a,s in D:
            k=(t*v*(.8+.2*s)+p)%1; P=(c[0]+x+wind*4*k+.5*S(t*1.1+a),c[1]+y+.4*C(t*.9+a),h*(1-k))
            if cam and (cam[0]-P[0])**2+(cam[1]-P[1])**2+(cam[2]-P[2])**2<16: continue
            T.P.t.put('flake_',Matrix.Translation(P),s)
    return f
def onback(n,k,off=(0,.95,4.4),e=(0,0,0),s=1.):
    """a thing on somebody's back or shoulder, moves with the trunk (off in the person's own measure)"""
    def f(T,sh,u,q,t): c=T.C[k]; p=c.at(max(0,min(1.2,(off[2]-c.H)/c.TL)),off[0],off[1]); R_=Matrix(c.F[9]).to_4x4(); T.P.t.put(n,c.root.matrix_world.normalized()@Matrix.Translation(Vector(p)*c.sc*c.P.sc)@R_@Euler([math.radians(x) for x in e]).to_matrix().to_4x4(),s*c.sc/1.1)
    return f
def paint(at,z,r=0.,s=1.,a=lambda q,t:0.):
    def f(T,sh,u,q,t): T.P.t.put('pup%02d'%int(round(10*max(0,min(1,a(q,t) if callable(a) else a)))),Matrix.Translation((*at,z))@Matrix.Rotation(r,4,'Z'),s)
    return f
