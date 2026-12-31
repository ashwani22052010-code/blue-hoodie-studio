"""Animals that act and talk (built for 'hear', to be used again). Every one is drawn anew in every picture, so heads turn, jaws speak, eyes and brows feel.
In a shot:  livefx=[dog_('biscuit',(x,y),r,pose='sit',look='boy',talk=(.2,.9),f='sad')]     r: 0 looks to +x (east), -pi/2 looks to the south (the camera), z= height, s= size
 dog_   who: biscuit (old, brown, one and a half ears) luna (white, round) pup0..pup4 stray0..stray5   pose: stand sit lie sleep walk run swim
 cat_   who: madam (grey, bored, green eyes) ginger    pose: sit lie walk
 bird_  who: pigeon0..3 crow sparrow                   pose: stand fly
 cow_   who: cow0..cow5    fish_ (a bowl with Gerald)   rat_   pose for all: to=(x,y) walks there
 look:  a point, a person of the shot, 'cam', or [(q,target),...]     talk: 1, (q0,q1) or [(q0,q1),...]     f: calm sad happy proud sly shocked tired angry shy love"""
import math,numpy as np
from things import *
import things
from mathutils import Matrix,Euler,Vector
S,C,PI=math.sin,math.cos,math.pi
COL.update(bis='#CF8E4E',bis2='#F1E6D6',bis3='#7C4A2C',bisg='#D8D2CC',lun='#FCFBFF',lun2='#FFF6F2',lun3='#4A4466',ros='#F2A4AE',tong='#F07C8C',mou='#7E2038',nos='#2A2434',iri='#3A2A5A',scl='#FFFFFF',colr='#D9383A',coll='#8E6AD8',tagg='#F0B93A',grn='#9BD05A',cag='#5A5672',cag2='#F4F1FA',cag3='#474260',gin='#EE9A48',gin2='#FFF0DC',gin3='#D67E30',
 pgn='#A9B2C6',pgn2='#6E7896',pgn3='#4FA58A',pgn4='#C8CFDD',pgf='#E8705A',pgb='#4A4458',orr='#F28A2E',crw='#3A3852',crw2='#2C2A42',crb='#55506A',spa='#B07A4C',spa2='#F0DFC4',spa3='#6E4528',cowm='#FBF7F0',cowp='#5A4038',cowp2='#B8693A',cown='#F3B0B0',cowh='#E8D9B8',hoof='#4A3C40',ger='#FF8A2B',ger2='#FFC46B',ratc='#9A94A8',ratp='#F2A4AE',bwl='#BFE6F2',bwl2='#EAF8FC',grv='#E8709A',grv2='#5FB0D8',cst='#B9A8D8',weed='#4FAE62',tab='#8E5A34')
PAL=dict(biscuit=dict(c='bis',l='bis2',e='bis3',m='bisg',col='colr',ear='half',lid=.24,s=1.14,tail=1.),luna=dict(c='lun',l='lun2',e='lun3',m='lun2',col='coll',ear='flop',lid=.06,s=1.04,fat=1.22,lash=1,patch=1,tail=1.5))
for i,(c,l,e) in enumerate((('bis','bis2','bis3'),('lun','lun2','lun3'),('lun','lun2','bis3'),('bis','lun','lun3'),('lun','bis2','bis'))): PAL['pup%d'%i]=dict(c=c,l=l,e=e,m=l,col=None,ear='flop',lid=.05,s=.56,hs=1.42,leg=.62,fat=1.12,tail=.8,patch=i in(1,4))
for i,(c,l,e,er) in enumerate((('cag','cag2','cag3','point'),('spa','spa2','spa3','flop'),('gin','gin2','gin3','point'),('crw','bis2','crw2','flop'),('bisg','lun','cag','flop'),('bis3','bis2','crw','point'))): PAL['stray%d'%i]=dict(c=c,l=l,e=e,m=l,col=('colr','coll','grn')[i%3],ear=er,lid=.1,s=(1.2,1.0,1.35,1.5,.85,1.1)[i],tail=1.)
PAL.update(madam=dict(c='cag',l='cag2',e='cag3',lid=.46,s=1.35,i='grn'),ginger=dict(c='gin',l='gin2',e='gin3',lid=.1,s=1.25,i='grn'))
for i in range(4): PAL['pigeon%d'%i]=dict(c=('pgn','pgn4','pgn2','pgn')[i],l='pgn4',w=('pgn2','pgn2','pgb','pgn4')[i],n='pgn3',f='pgf',b='pgb',ey='orr',s=1.12)
PAL.update(crow=dict(c='crw',l='crb',w='crw2',n='crw2',f='crb',b='crw2',ey='scl',s=1.35,bk=1.6),sparrow=dict(c='spa',l='spa2',w='spa3',n='spa2',f='pgf',b='pgb',ey='scl',s=.72))
for i in range(6): PAL['cow%d'%i]=dict(p=('cowp','cowp2')[i%2],bell=i in(0,3),s=(1.12,1.,1.05,1.08,.96,1.02)[i],seed=i)
FACE=dict(calm=(0,0,0),sad=(.12,.55,.10),happy=(.14,.05,-.05),proud=(.05,-.1,.18),sly=(-.02,-.25,.28),shocked=(.30,.1,-.3),tired=(-.02,.25,.32),angry=(-.12,-.6,.08),shy=(.10,.45,.22),love=(.12,.25,.05))      # brow up, brow slope (+ = sad), lid
from scipy.interpolate import PchipInterpolator as _pc
_sw=things.sweep
def sweep(P,r,r2=None,m=16,side=(1,0,0),cap=None,**k):
    """like the old one, but the way and the thickness are rounded between the points"""
    P=np.asarray(P,float); n=len(P)
    if 3<=n<=6:
        s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); 
        if s[-1]>1e-6 and (np.diff(s)>1e-6).all(): x=np.linspace(0,s[-1],4*n+1); f=lambda v:_pc(s,np.broadcast_to(np.asarray(v,float),(n,)))(x); r=f(r); r2=None if r2 is None else f(r2); P=np.asarray(spl([tuple(a) for a in P],4*n+1)) if n>2 else P;
    a=dict(m=m,side=side,**k); cap is not None and a.__setitem__('cap',cap); return _sw(P,r,r2,**a) if r2 is not None else _sw(P,r,**a)
def Rm(yaw=0.,pit=0.,tilt=0.):
    cy,sy,cp,sp,ct,st=C(yaw),S(yaw),C(pit),S(pit),C(tilt),S(tilt); return np.array([[cy,-sy,0],[sy,cy,0],[0,0,1.]])@np.array([[cp,0,-sp],[0,1.,0],[sp,0,cp]])@np.array([[1.,0,0],[0,ct,-st],[0,st,ct]])
class Hd:
    """a frame for a head: q = points, b = a ball, w = a tube, all given as if the head looked straight along +x"""
    def __init__(h,c,k,yaw,pit,tilt): h.c=np.array(c,float); h.k=k; h.R=Rm(yaw,pit,tilt); h.g=[]
    def q(h,P): return h.c+(np.atleast_2d(np.array(P,float))*h.k)@h.R.T
    def b(h,c,r,col,ol=.6,R=None,n=14,m=22): h.g.append((blob(h.q(c)[0],tuple(np.array(r)*h.k),h.R if R is None else h.R@R,n,m),col,None,ol))
    def w(h,P,r,col,ol=.6,r2=None,m=14,side=(0,1,0)): a=np.array(r,float)*h.k; h.g.append((sweep(h.q(P),a,a if r2 is None else np.array(r2,float)*h.k,m,side=tuple(h.R@np.array(side,float))),col,None,ol))
    def eye(h,x,y,z,r,A,skin,ic='iri',lash=0,big=1.):
        """r (depth, width, height); A: gaze (side, up), lid 0..1"""
        gy,gz=A['gy'],A['gz']; dx,ry,rz=r; l=min(1.,max(.02,A['lid']))
        h.b((x,y,z),r,'scl',.6); h.b((x+dx*.62,y+gy*ry*.42,z+gz*rz*.35),(dx*.62,ry*.70*big,rz*.74*big),ic,.05); edge=.80-2.02*l; hi=lambda o:dx*(1.08 if gz*.35+o<edge else -.6); h.b((x+hi(.32),y+gy*ry*.42+ry*.20,z+gz*rz*.35+rz*.30),(dx*.24,ry*.20,rz*.20),'scl',0,None,8,10); h.b((x+hi(-.20),y+gy*ry*.42-ry*.18,z+gz*rz*.35-rz*.28),(dx*.16,ry*.10,rz*.10),'scl',0,None,6,8)
        h.b((x+dx*.10,y,z+rz*(1.02-.98*l)),(dx*1.22,ry*1.16,rz*(.16+1.04*l)),skin,.55)
        cx=x+dx*1.34 if l>.8 else x-dx; h.w([(cx-dx*.35,y-ry*.95,z+rz*.02),(cx,y-ry*.45,z-rz*.30),(cx+dx*.03,y,z-rz*.40),(cx,y+ry*.45,z-rz*.30),(cx-dx*.35,y+ry*.95,z+rz*.02)],.022,'nos',.0,m=6)      # shut: one soft line
        if lash: s=1 if y>0 else -1; [h.w([(x+dx*.6,y+s*ry*(.7+.15*j),z+rz*(.55-.30*j)),(x+dx*.5,y+s*ry*(1.5+.1*j),z+rz*(.95-.35*j))],[.028,.006],'nos',.05,m=6) for j in range(2)]
def legs4(F,z,ph,amp,lf,col,paw,k,gal=0,wide=.30):
    """F: (x,side) of the four hips; walking or galloping"""
    g=[]; w=ph*TAU
    for i,(x,q) in enumerate(F):
        f=w+((0 if i in(0,3) else PI) if not gal else (0,.5,2.6,3.1)[i]); a=amp*S(f); l=max(0,C(f))*lf; y=q*wide; T=np.array([x+a,y+q*.03,.16+l]); K=np.array([x+(.12 if x>0 else -.14)+a*.45,y+q*.03,(z-.2)*.52+l*.55])
        g+=[(sweep(np.array([[x,y,z-.15],K,T]),np.array([.25,.18,.14])*k,m=14),col,None,.8),(blob(T+[.09,0,-.02],(.24*k,.19*k,.14),None,10,16),paw,None,.7)]
    return g
def dogg(P,pose='sit',ph=0.,A=None):
    """the pieces of a dog; A: jaw yaw pit tilt lid gy gz brow slope wag br(eath) flap"""
    A={**dict(jaw=0,yaw=0,pit=0,tilt=0,lid=.1,gy=0,gz=0,brow=0,slope=0,wag=0,br=0,flap=0),**(A or {})}; c,l,e=P['c'],P['l'],P['e']; ft=P.get('fat',1.); lg=P.get('leg',1.); hs=P.get('hs',1.)*1.08; g=[]; br=.02*A['br']; tw=A['wag']
    if pose in('stand','walk','run','swim'):
        gal=pose=='run'; w=ph*TAU; bob=(.20*abs(S(w)) if gal else .05*abs(S(w)) if pose=='walk' else 0); z=.25+1.55*lg+bob; pi_=.12*S(w) if gal else 0
        B=np.array([[-1.40,0,z-pi_],[-.7,0,z+.04-pi_*.4],[.3,0,z+.08+pi_*.4],[1.0,0,z+.22+pi_]]); g+=[(sweep(B,np.array([.42,.54*ft,.60*ft,.46])+br,np.array([.42,.50*ft,.54*ft,.46])+br,26),c,None,1),(blob((.10,0,z-.28*ft),(.80,.40*ft,.34*ft),None,14,20),l,None,.3)]
        N0,hc=np.array([.95,0,z+.30+pi_]),np.array([1.55,0,z+1.22+pi_]); g+=legs4(((.82,-1),(.82,1),(-1.12,-1),(-1.12,1)),z,ph,1.05 if gal or pose=='swim' else .55 if pose=='walk' else 0,.34 if gal else .20 if pose=='walk' else 0,c,l,1.,gal)
        tl=np.array([-1.40,0,z+.12-pi_]); D=[(0,0),(-.45,.50),(-.50,1.10)] if not gal else [(0,0),(-.6,.25),(-1.15,.45)]
    elif pose=='sit':
        g+=[(sweep(np.array([[-.95,0,.70],[-.62,0,1.25],[.12,0,2.0],[.58,0,2.45]]),np.array([.62*ft,.70*ft,.58*ft,.44])+br,np.array([.58,.62*ft,.54*ft,.44])+br,26),c,None,1),(blob((.42,0,1.72),(.34,.38*ft,.62),Rm(0,.5),14,20),l,None,.3)]
        if ft>1.1 and lg==1.: g.append((blob((-.05,0,1.05),(.72,.80,.66),None,16,24),l,None,.7))
        for q in(-1,1): g+=[(sweep(np.array([[.52,q*.34,1.75],[.66,q*.36,.95],[.72,q*.36,.18]]),[.26,.18,.15],m=14),c,None,.8),(blob((.84,q*.36,.13),(.25,.19,.14),None,10,16),l,None,.7),(blob((-.42,q*.56*ft,.62),(.66,.28,.52),Rm(0,.25),14,20),c,None,.9),(blob((.22,q*.60*ft,.14),(.34,.18,.14),None,10,16),l,None,.7)]
        N0,hc=np.array([.50,0,2.40]),np.array([.98,0,3.30]); tl=np.array([-1.30,0,.42]); D=[(0,0),(-.55,.02),(-1.05,.30)]
    elif pose=='held':      # carried in somebody's arms: upright, belly to the front, front paws over the arm, hind legs hang down
        g+=[(sweep(np.array([[-.10,0,.05],[-.06,0,.45],[.0,0,1.05],[.10,0,1.65],[.22,0,2.05]]),np.array([.46*ft,.60*ft,.56*ft,.48,.40])+br,np.array([.44,.54*ft,.50*ft,.44,.38])+br,26),c,None,1),(blob((.30,0,.92),(.30,.40*ft,.70),None,14,22),l,None,.3)]; sw_=.10*S(tw*.5)
        for q in(-1,1): g+=[(sweep(np.array([[.22,q*.34,1.62],[.62,q*.40,1.46],[.86,q*.40,1.12]]),[.21,.18,.15],m=14),c,None,.8),(blob((.90,q*.40,.99),(.18,.19,.20),None,10,16),l,None,.7),(sweep(np.array([[.02,q*.40*ft,.34],[.42,q*.50*ft,.14],[.60,q*.52*ft,-.24+q*sw_]]),[.32,.24,.16],m=16),c,None,.9),(blob((.68,q*.52*ft,-.38+q*sw_),(.20,.19,.22),None,10,16),l,None,.7)]
        N0,hc=np.array([.20,0,1.92]),np.array([.52,0,2.66]); tl=np.array([-.40,0,.10]); D=[(0,0),(-.20,-.30),(-.10,-.70)]
    else:
        g+=[(sweep(np.array([[-1.25,0,.62],[-.65,0,.70],[.3,0,.72],[.95,0,.78]]),np.array([.50,.64*ft,.62*ft,.46])+br,np.array([.52,.60*ft,.58*ft,.46])+br*1.6,26),c,None,1)]
        if ft>1.1 and lg==1.: g.append((blob((-.25,-.42,.50),(.85,.55,.46),None,16,24),l,None,.7))
        for q in(-1,1): g+=[(sweep(np.array([[.75,q*.40,.52],[1.35,q*.44,.24],[1.85,q*.40,.18]]),[.24,.17,.14],m=14),c,None,.8),(blob((2.0,q*.40,.15),(.25,.19,.14),None,10,16),l,None,.7),(blob((-.75,q*.56*ft,.48),(.62,.26,.44),None,14,20),c,None,.9),(blob((-.15,q*.70*ft,.14),(.34,.17,.13),None,10,16),l,None,.7)]
        N0,hc=np.array([.95,0,.92]),(np.array([1.52,0,1.72]) if pose=='lie' else np.array([1.72,0,.80])); tl=np.array([-1.65,0,.55]); D=[(0,0),(-.5,-.12),(-1.0,-.30)]
    yw,pt,ti=A['yaw'],A['pit'],A['tilt']; hc=hc+np.array([-.10*abs(S(yw)),.30*S(yw),.10*S(pt)]); g.append((sweep(np.array([N0,(N0+hc)/2+[.04,0,-.02],hc-[.06,0,.10]]),[.46,.43,.42],m=22),c,None,.9))
    if P.get('col'):
        d=hc-N0; d/=np.linalg.norm(d); m_=N0+d*.40; g.append((sweep(np.array([m_-d*.09,m_+d*.09]),.485,m=26,cap=(.12,.12)),P['col'],None,.7)); g.append((blob(m_+np.array([.46,0,-.24]),(.06,.15,.16),None,12,16),'tagg',None,.6))
    k=P.get('tail',1.); ts=.55*S(tw); g.append((sweep(spl([tuple(tl+[x,ts*abs(x)*1.5+.0,z_]) for x,z_ in D],12),np.interp(np.linspace(0,1,12),[0,.55,1],[.17,.17*k,.07*k]),m=14),c if k<1.3 else l,None,.8))
    if A.get('only'): g=[]; hc=np.zeros(3)      # a puppy that looks out of a pocket
    # ---- the head
    h=Hd(hc,hs,yw,pt,ti); j=A['jaw']; h.b((0,0,0),(.72,.70,.66),c,1.,n=22,m=32)
    if P.get('patch'): h.b((.24,.27,.17),(.44,.36,.40),e,.15)
    h.w([(.28,0,-.14),(.78,0,-.18),(1.10,0,-.18)],[.45,.37,.25],P['m'],.7,[.33,.27,.20],22); [h.b((.62,q*.19,-.25),(.42,.23,.21),P['m'],.35) for q in(-1,1)]
    a=.10+.62*j; J=lambda x,z:(.34+(x)*C(a)+z*S(a),-.34-x*S(a)+z*C(a)); jp=[J(.0,-.04),J(.40,-.05),J(.70,-.02)]
    if j>.06: h.b((.70,0,-.36-.10*j),(.36,.235,.06+.16*j),'mou',.3); h.b((J(.52,.07)[0],0,J(.52,.07)[1]),(.27,.16,.055),'tong',.4,Rm(0,-a))
    h.w([(x,0,z) for x,z in jp],[.29,.26,.15],P['m'],.7,[.12,.12,.09],18)
    h.b((1.27,0,-.05),(.16,.215,.15),'nos',.5); h.b((1.38,.07,.03),(.03,.05,.03),'scl',0,None,6,8); h.w([(1.30,0,-.18),(1.29,0,-.33)],.016,'nos',.0,m=6)
    A2=dict(A)
    for q in(-1,1):
        h.eye(.60,q*.275,.19,(.13,.165,.215),A2,e if P.get('patch') and q>0 else c,lash=P.get('lash',0))
        s_=A['slope']; h.b((.53,q*.28,.47+.30*A['brow']),(.05,.15,.034),e,.3,Rm(0,0,-q*s_))
        f=A['flap']; ear=P['ear']
        if ear=='point': h.w([(-.12,q*.40,.42),(-.12,q*.52,.86),(-.06,q*.56,1.18)],[.26,.18,.03],e,.8,[.11,.08,.02],14); h.w([(-.02,q*.42,.48),(-.03,q*.52,.84),(.0,q*.55,1.06)],[.16,.10,.02],'ros',.1,[.06,.04,.01],10)
        elif ear=='half' and q>0: h.w([(-.10,q*.50,.44),(-.16,q*.80,.36+.3*f),(-.14,q*.98,.16+.5*f)],[.18,.24,.15],e,.8,[.11,.11,.07],14); h.b((-.14,q*1.02,.10+.5*f),(.10,.08,.05),'ros',.4)
        else: h.w(spl([(-.10,q*.50,.44),(-.18,q*.84,.22+.5*f),(-.12,q*.90,-.18+.9*f),(-.02,q*.84,-.50+1.2*f)],9),np.interp(np.linspace(0,1,9),[0,.35,.75,1],[.17,.25,.24,.08]),e,.8,np.interp(np.linspace(0,1,9),[0,.5,1],[.11,.12,.06]),14)
    return g+h.g
def catg(P,pose='sit',ph=0.,A=None):
    A={**dict(jaw=0,yaw=0,pit=0,tilt=0,lid=.1,gy=0,gz=0,brow=0,slope=0,wag=0,br=0),**(A or {})}; c,l,e=P['c'],P['l'],P['e']; g=[]; w=ph*TAU; b=.02*A['br']; t=A['wag']
    if pose=='sit': g+=[(sweep(np.array([[-.55,0,.42],[-.40,0,.80],[.02,0,1.45],[.22,0,1.92]]),np.array([.56,.60,.44,.30])+b,np.array([.54,.56,.42,.30])+b,24),c,None,1),(blob((.26,0,1.16),(.24,.27,.60),Rm(0,.12),14,20),l,None,.3)]+[x for q in(-1,1) for x in((sweep(np.array([[.28,q*.17,1.25],[.38,q*.18,.62],[.40,q*.17,.14]]),[.16,.115,.10],m=12),c,None,.7),(blob((.50,q*.17,.09),(.17,.125,.10),None,10,14),l,None,.6),(blob((-.18,q*.46,.42),(.44,.20,.38),None,12,18),c,None,.8))]; hc=np.array([.42,0,2.48]); T=[(-.95,0,.22),(-1.35,.45,.14),(-.9,.95,.14),(-.2,1.0+.08*S(t),.16+.06*S(t))]
    elif pose=='lie': g+=[(sweep(np.array([[-1.1,0,.42],[-.5,0,.50],[.3,0,.48],[.8,0,.62]]),np.array([.42,.52,.48,.32])+b,np.array([.40,.46,.44,.32])+b,24),c,None,1)]+[x for q in(-1,1) for x in((sweep(np.array([[.65,q*.24,.32],[1.05,q*.25,.14],[1.38,q*.22,.10]]),[.15,.12,.10],m=12),c,None,.7),(blob((1.46,q*.22,.10),(.16,.12,.10),None,10,14),l,None,.6))]; hc=np.array([1.15,0,1.16]); T=[(-1.4,0,.35),(-1.9,.2,.15),(-2.1,.6+.1*S(t),-.15),(-2.05,.8+.2*S(t),-.65)]
    else:
        z=1.45; g+=[(sweep(np.array([[-1.1,0,z],[-.5,0,z+.05],[.4,0,z],[.95,0,z+.10]]),[.36,.44,.42,.32],[.34,.40,.40,.32],24),c,None,1)]+[x for x in legs4(((.72,-1),(.72,1),(-.92,-1),(-.92,1)),z,ph,.50,.18,c,l,.72,0,.22)]; hc=np.array([1.35,0,z+.75]); g.append((sweep(np.array([[.85,0,z+.15],[1.25,0,z+.62]]),[.32,.30],m=18),c,None,.8)); T=[(-1.4,0,z+.1),(-1.9,.1*S(w),z+.5),(-2.0,.2*S(w),z+1.2),(-1.75,.25*S(w),z+1.7)]
    hc=hc+np.array([-.05*abs(S(A['yaw'])),.12*S(A['yaw']),0]); g.append((sweep(spl(T,14),np.linspace(.15,.10,14),m=12),c,None,.8)); h=Hd(hc,1.,A['yaw'],A['pit'],A['tilt']); j=A['jaw']; h.b((0,0,0),(.62,.68,.56),c,1.,n=20,m=30); [h.b((.44,q*.15,-.18),(.22,.20,.15),l,.4) for q in(-1,1)]; h.b((.30,0,-.34),(.30,.30,.16),l,.3); h.b((.66,0,-.07),(.06,.10,.065),'ros',.4)
    if j>.06: h.b((.56,0,-.33-.06*j),(.13,.12,.03+.12*j),'mou',.4); h.b((.60,0,-.38-.12*j),(.09,.08,.03),'tong',.1)
    h.b((.46,0,-.40-.16*j),(.20,.17,.08),l,.45)
    for q in(-1,1):
        h.eye(.47,q*.27,.12,(.12,.175,.185),A,c,'nos'); h.b((.525,q*.27+A['gy']*.05,.12),(.072,.138,.150),P['i'],.05); sh=0. if A['lid']<.8 else -.2; h.b((.590+sh,q*.27+A['gy']*.06,.12),(.035,.055,.125),'nos',.0); h.b((.625+sh,q*.27+.05,.18),(.015,.032,.035),'scl',0,None,6,8); l_=min(1.,max(.02,A['lid'])); h.b((.51,q*.27,.12+.185*(1.02-.98*l_)),(.158,.21,.185*(.16+1.04*l_)),c,.55)
        h.w([(-.08,q*.40,.34),(-.06,q*.48,.70),(-.04,q*.50,.98)],[.25,.16,.02],c,.8,[.11,.08,.02],12); h.w([(.03,q*.41,.38),(.03,q*.48,.68),(.02,q*.50,.86)],[.15,.09,.015],'ros',.1,[.05,.04,.01],10); h.b((.44,q*.29,.40+.4*A['brow']),(.03,.12,.020),e,.12,Rm(0,0,-q*A['slope']))
        [h.w([(.54,q*.24,-.15-.05*i),(.48,q*.70,-.10-.13*i),(.34,q*1.05,-.12-.22*i)],[.014,.012,.005],'scl' if c!='lun' else 'nos',.03,m=5) for i in range(3)]
    return g+h.g
def birdg(P,pose='stand',ph=0.,A=None):
    A={**dict(jaw=0,yaw=0,pit=0,tilt=0,lid=.1,gy=0,gz=0,wag=0,br=0,bob=0),**(A or {})}; c=P['c']; g=[]; fl=pose=='fly'; f=S(ph*TAU); z=.72 if not fl else 0.
    g+=[(sweep(np.array([[-1.15,0,z-.02],[-.75,0,z+.02],[-.25,0,z+.08],[.28,0,z+.22],[.50,0,z+.52]]),[.16,.26,.46,.47,.26],[.05,.18,.42,.46,.26],24),c,None,1),(blob((.12,0,z-.05),(.50,.36,.32),None,14,20),P['l'],None,.2)]
    if not fl:
        for q in(-1,1): g+=[(blob((-.28,q*.38,z+.12),(.72,.15,.30),Rm(0,.10),14,22),P['c'] if P['c']!=P['w'] else P['w'],None,.7),(blob((-.62,q*.40,z+.04),(.42,.12,.17),Rm(0,.12),12,16),P['w'],None,.4),(sweep(np.array([[-.30,q*.525,z+.24],[-.40,q*.53,z-.02]]),.045,m=8),P['w'],None,.05),(sweep(np.array([[.02,q*.20,.42],[.04,q*.20,.06]]),.05,m=8),P['f'],None,.4)]; g+=[(sweep(np.array([[.02,q*.20,.05],[.02+.26*C(a),q*.20+.26*S(a),.035]]),[.045,.02],m=6),P['f'],None,.3) for a in(-.5,0,.5,PI)]
        hc=np.array([.62+.16*A['bob'],0,z+1.02])
    else:
        for q in(-1,1): W_=lambda u:np.array([[.32-.25*u,q*(.28+1.55*u),z+.20+f*1.05*u-.25*u*u],[-.55-.30*u,q*(.28+1.50*u),z+.12+f*.95*u-.25*u*u]]); g.append((sheet(np.stack([W_(u) for u in np.linspace(0,1,7)]),.07),c,None,.7)); g.append((sheet(np.stack([W_(u)+[[-.42,0,-.035],[-.10,0,-.035]] for u in np.linspace(.15,1,6)]),.08),P['w'],None,.3))
        g+=[(sweep(np.array([[-.3,q*.16,z-.30],[-.75,q*.16,z-.34]]),.04,m=6),P['f'],None,.2) for q in(-1,1)]; hc=np.array([.86,0,z+.72])
    g.append((sweep(np.array([[.40,0,z+.42],[(hc[0]+.42)/2+.05,0,(hc[2]+z+.42)/2],hc-[.02,0,.06]]),[.33,.28,.25],m=18),P['n'],None,.6)); h=Hd(hc,1.,A['yaw'],A['pit'],A['tilt']); j=A['jaw']; k=P.get('bk',1.); h.b((0,0,0),(.33,.31,.31),c,.9,n=18,m=26)
    h.w([(.24,0,.0),(.24+.24*k,0,-.02),(.24+.40*k,0,-.10)],[.12,.085,.015],P['b'],.5,[.085,.06,.015],12); h.w([(.22,0,-.08),(.22+.30*k*C(.7*j),0,-.10-.30*k*S(.7*j))],[.085,.015],P['b'],.4,[.045,.012],10); j>.1 and h.b((.27,0,-.075),(.09,.06,.04),'mou',0); P['f']=='pgf' and h.b((.30,0,.055),(.08,.085,.045),'scl',.3)
    for q in(-1,1): h.eye(.13,q*.215,.075,(.105,.095,.125),A,c,'nos',big=.92)
    return g+h.g
def cowg(P,ph=0.,walk=0,A=None,pose='stand'):
    A={**dict(jaw=0,yaw=0,pit=0,tilt=0,lid=.25,gy=0,gz=0,brow=0,slope=0,wag=0,br=0),**(A or {})}; p=P['p']; w=ph*TAU; b=.06*abs(S(w))*walk; z=4.2+b; sd=P.get('seed',0)
    g=[(sweep(np.array([[-2.9,0,z],[-2.3,0,z+.12],[0,0,z-.02],[1.8,0,z+.18],[2.5,0,z+.35]]),[.85,1.30,1.42,1.25,.80],[.80,1.18,1.32,1.12,.72],34),'cowm',None,1.2),(blob((-1.3,0,z-1.15),(.72,.55,.42),None,14,22),'cown',None,.7)]
    for i,(x,zz,rx,rz) in enumerate(((-1.5,.45,.85,.62),(.6,.10,.72,.70),(1.7,.75,.55,.42),(-.5,.95,.60,.34),(-2.35,-.1,.40,.50))):
        for q in(-1,1):
            if (i+sd+(q>0))%3==0: continue
            x_=x+.25*((sd*7+i*3)%3-1); yy=1.38*math.sqrt(max(.1,1-(zz/1.42)**2)); g.append((blob((x_,q*(yy-.16),z+zz),(rx,.24,rz),Rm(0,0,-q*zz*.55),14,22),p,None,.1))
    for i,(x,q) in enumerate(((1.7,-1),(1.7,1),(-2.1,-1),(-2.1,1))): f=w+(0 if i in(0,3) else PI); a=.75*S(f)*walk; l=max(0,C(f))*.35*walk; g+=[(sweep(np.array([[x,q*.72,z-.5],[x+.10+a*.4,q*.74,1.95+l*.5],[x+a,q*.74,.45+l]]),[.48,.30,.25],m=16),'cowm' if (i+sd)%2 else p,None,.9),(sweep(np.array([[x+a,q*.74,.50+l],[x+a+.03,q*.74,.05+l]]),[.27,.33],m=16),'hoof',None,.7)]
    tw=.35*S(A['wag']*.35); g+=[(sweep(spl([(-2.95,0,z+.75),(-3.5,.2+tw,z-.2),(-3.4,.2+tw*2,z-1.7)],12),np.linspace(.13,.08,12),m=10),'cowm',None,.7),(blob((-3.4,.2+tw*2.1,z-2.0),(.20,.20,.42),None,12,14),p,None,.6)]
    hc=np.array([3.55,.35*S(A['yaw']),z+1.45]); g.append((sweep(np.array([[2.0,0,z+.35],[2.8,0,z+.80],hc-[.2,0,.1]]),[1.0,.82,.68],[.92,.80,.66],26),'cowm',None,1.)); h=Hd(hc,1.,A['yaw'],A['pit']-.10,A['tilt']); j=A['jaw']
    h.b((0,0,.05),(.88,.78,.82),'cowm',1.1,n=22,m=32); h.b((.12,.42*(1 if sd%2 else -1),.22),(.66,.42,.60),p,.1); h.w([(.35,0,-.22),(.95,0,-.42),(1.28,0,-.48)],[.66,.68,.52],'cown',.9,[.52,.44,.34],26); [h.b((1.62,q*.30,-.36),(.10,.10,.13),'mou',.2) for q in(-1,1)]
    if j>.06: h.b((1.05,0,-.80-.08*j),(.50,.44,.07+.18*j),'mou',.4); h.b((1.12,0,-.86-.22*j),(.36,.28,.06),'tong',.3)
    h.w([(.30,.0,-.74-.10*j),(.85,.10*S(j*7),-.88-.34*j),(1.22,.12*S(j*7),-.88-.40*j)],[.42,.46,.30],'cown',.8,[.20,.17,.13],20)
    for q in(-1,1):
        h.eye(.66,q*.42,.26,(.20,.22,.28),A,p if (q>0)==bool(sd%2) else 'cowm',lash=1); h.w([(-.10,q*.66,.38),(-.18,q*1.18,.42+.06*S(A['wag'])),(-.20,q*1.55,.20)],[.18,.30,.06],p,.8,[.12,.13,.04],14); h.w(spl([(-.10,q*.36,.72),(-.10,q*.72,1.02),(.04,q*.78,1.42)],8),np.linspace(.15,.035,8),'cowh',.7,m=12)
    h.b((.25,0,.80),(.40,.36,.24),p,.6)
    if P.get('bell'): g+=[(sweep(np.array([[2.55,0,z+.62],[2.75,0,z+.74]]),.90,m=30,cap=(.1,.1)),'colr',None,.8),(blob((3.05,0,z-.25),(.30,.30,.36),None,14,20),'tagg',None,.8)]
    return g+h.g
def fishg(ph=0.,A=None):
    """a goldfish, about 1.1 long, looks to +x"""
    A={**dict(jaw=0,lid=.02,gy=0,gz=0),**(A or {})}; w=S(ph*TAU); h=Hd((0,0,0),1.,0,0,0); h.w([(-.42,.10*w,0),(-.15,.03*w,0),(.18,0,.0),(.42,0,-.01)],[.08,.24,.27,.12],'ger',.8,[.13,.32,.33,.14],20); h.b((.05,0,-.17),(.34,.18,.15),'ger2',.1); h.w([(-.40,.10*w,0),(-.72,.26*w,.16),(-.92,.36*w,.28)],[.05,.05,.02],'ger',.6,[.10,.20,.10],12); h.w([(-.40,.10*w,0),(-.72,.26*w,-.14),(-.90,.36*w,-.26)],[.05,.05,.02],'ger',.6,[.10,.18,.09],12); h.w([(-.18,0,.26),(-.06,0,.46),(.12,0,.32)],[.03,.05,.02],'ger',.5,[.06,.12,.05],10)
    for q in(-1,1): h.eye(.27,q*.17,.09,(.075,.08,.10),A,'ger','nos'); h.w([(.02,q*.24,-.06),(-.12,q*(.46+.05*w),-.16)],[.05,.10],'ger2',.4,[.03,.03],10)
    j=A['jaw']; h.b((.50,0,-.05),(.05,.075,.03+.06*j),'mou',.5); return h.g
def bowlg():
    """the back half of a glass bowl (seen from the south), the rim, gravel, a castle, weed, water; inside height .3 .. 2.0"""
    a=np.linspace(-.02,PI+.02,29); Z=[(.72,.02),(1.05,.18),(1.36,.62),(1.46,1.10),(1.36,1.62),(1.10,2.02)]; g=[(sheet(np.stack([np.stack([r*np.cos(a),r*np.sin(a),a*0+z],1) for r,z in Z]),.03),'bwl',None,.5)]; b=np.linspace(0,TAU,41)
    g+=[(sweep(np.stack([1.10*np.cos(b),1.10*np.sin(b),b*0+2.05],1),.055,m=10,side=(0,0,1),cap=(0,0)),'bwl2',None,.7),(sweep(np.stack([1.24*np.cos(b),1.24*np.sin(b),b*0+1.80],1),.018,m=6,side=(0,0,1),cap=(0,0)),'scl',None,.2),lathe([(.02,.0),(.80,.0),(.84,.10),(.02,.10)],'bwl2',ol=.6)]
    for q in(-1,1): P=[(q*r,-.0,z) for r,z in Z]; g.append((sweep(spl(P,16),.030,m=8),'bwl2',None,.5))
    g.append((sweep(spl([(-1.05,-.72,1.55),(-1.18,-.72,1.15),(-1.05,-.72,.72)],8),np.array([.02,.05,.06,.06,.06,.05,.04,.02]),m=8),'scl',None,.0)); r=np.random.default_rng(3)
    for i in range(70): t,q=r.uniform(0,TAU),r.uniform(0,.95)**.5; g.append((blob((.80*q*C(t),.80*q*S(t),.20+r.uniform(0,.10)),(.12,.11,.09),None,8,10),('grv','grv2','scl')[i%3],None,.25))
    for x,h_ in((.42,.95),(.86,.70)): g+=[(sweep(np.array([[x,.35,.2],[x,.35,.2+h_]]),.17,m=16,cap=(.05,.05)),'cst',None,.6),(sweep(np.array([[x,.35,.2+h_],[x,.35,.55+h_]]),[.21,.01],m=16),'grv',None,.6),(blob((x,.18,.1+h_*.75),(.05,.03,.09),None,8,10),'nos',None,.05)]
    g+=[box((.34,.22,.46),(.64,.38,.42),'cst',ol=.5),(blob((.64,.25,.34),(.10,.04,.16),None,10,12),'nos',None,.1)]
    for x,y,s in((-.62,.45,0),(-.80,.30,1.3),(-.46,.55,2.4)): g.append((sweep(spl([(x,y,.2),(x+.10*S(s),y,.7),(x-.08*S(s+1),y,1.1),(x+.10*S(s+2),y,1.45)],10),np.linspace(.07,.02,10),np.linspace(.035,.01,10),8),'weed',None,.4))
    return g
def ratg(A=None):
    A={**dict(jaw=0,yaw=0,pit=0,tilt=0,lid=.05,gy=0,gz=0,wag=0),**(A or {})}; g=[(sweep(np.array([[-.45,0,.28],[-.10,0,.40],[.25,0,.72]]),[.32,.38,.24],m=20),'ratc',None,.8),(sweep(spl([(-.7,0,.15),(-1.2,.2*S(A['wag']),.10),(-1.7,.3,.22)],10),np.linspace(.06,.02,10),m=8),'ratp',None,.4)]; h=Hd((.42,0,1.0),1.,A['yaw'],A['pit'],0); h.b((0,0,0),(.32,.30,.28),'ratc',.8); h.w([(.15,0,-.05),(.45,0,-.10),(.58,0,-.10)],[.21,.13,.05],'ratc',.5); h.b((.62,0,-.08),(.06,.07,.06),'ratp',.4); A['jaw']>.1 and h.b((.42,0,-.22),(.09,.07,.03+.06*A['jaw']),'mou',.3)
    for q in(-1,1): h.eye(.20,q*.16,.08,(.07,.085,.11),A,'ratc'); h.b((-.10,q*.32,.28),(.07,.22,.24),'ratc',.7); h.b((-.04,q*.32,.28),(.05,.15,.17),'ratp',.1); g+=[(sweep(np.array([[.28,q*.15,.62],[.50,q*.12,.52],[.58,q*.07,.60]]),[.07,.05,.05],m=8),'ratp',None,.4),(blob((.10,q*.22,.08),(.22,.10,.08),None,8,12),'ratp',None,.4)]
    return g+h.g
# ------------------------------------------------------------------ in a shot
def live(T,key,g,M,s=1.):
    """a thing whose shape is new in every picture"""
    t=T.P.t; i=t.i.get(key,0); t.i[key]=i+1; k=(key,i); ks=list(dict.fromkeys(x[1] for x in g)); k=(key,i,tuple(x[0].shape for x in g))
    p=t.o.get(k)
    if p is None or any(c not in p.kk for c in ks):
        old=p.kk if p else []; kk=old+[c for c in ks if c not in old]; e=empty('an_%s%d'%(key,i))
        if p: p.o.hide_render=True; t.o[('old',key,i,len(kk))]=p
        p=Part('an%s%d_%d'%(key,i,len(kk)),e,[t.mat(c) for c in kk]); p.kk=kk; p.root=e; t.o[k]=p
    p.set([(x[0],p.kk.index(x[1]),*x[2:]) for x in g]); p.o.hide_render=False; p.root.matrix_world=M@Matrix.Diagonal((s,s,s,1)); t.at[key]=(M,s); return p
def ezz(x): x=max(0.,min(1.,x)); return x*x*(3-2*x)
def keyed(v,q,f,w=.10):
    """a value or [(q,value),...] that changes quickly at these moments; f makes numbers of it"""
    if not isinstance(v,list): return f(v)
    o=f(v[0][1])
    for q0,x in v[1:]: o=o+(f(x)-o)*ezz((q-q0)/w)
    return o
def _tgt(T,sh,v):
    if v=='cam': c=toon.CAM[0]; return np.array(c if c is not None else (0,-20,6),float)
    if isinstance(v,str):
        if v in T.C and v in sh['cast']: c=T.C[v]; return np.array(c.root.matrix_world@Vector(c.hc) if hasattr(c,'hc') else c.root.matrix_world.translation+Vector((0,0,6)))
        return np.array(T.P.t.at[v][0].translation,float) if v in T.P.t.at else np.array((0,-10,3.))
    return np.array(v,float)
def _talk(v,q,t,sp=1.):
    if not v: return 0.
    W=[(0,1)] if v==1 else [v] if isinstance(v,tuple) else v
    return max((min(1,(q-a)*30)*min(1,(b-q)*30) if a<q<b else 0) for a,b in W)*(.18+.82*abs(.62*S(t*11.3*sp)+.38*S(t*17.9*sp+1)))
def act(kind,fn,neck):
    """neck: where the head is (x,z) at size 1 for every pose"""
    def make(who=None,at=(0,0),r=0.,z=0.,s=1.,pose=None,look=None,talk=0,f='calm',to=None,q01=(0.,1.),wag=None,v=1.,tilt=0.,lid=None,jaw=None,shake=0.,turn=1.05,pitch=0.,path=None,bob=0.,vis=None,ph=None,hop=0.,lean=0.):
        P=PAL.get(who,{}); sd=sum(map(ord,who or kind))+int(abs(at[0]*7+at[1]*3)) if not callable(at) else 3
        def fx(T,sh,u,q,t):
            if vis and not vis[0]<=q<vis[1]: return
            K=s*P.get('s',1.); x,y=at(q) if callable(at) else at; zz=z(q) if callable(z) else z; rr=r(q) if callable(r) else r; ps=pose or 'sit'; ps=keyed_pose(ps,q); d=0.; mv=0
            pts=path or ([at,to] if to else None)
            if pts:
                g=max(0,min(1,(q-q01[0])/(q01[1]-q01[0]))); L=[math.dist(a[:2],b[:2]) for a,b in zip(pts[:-1],pts[1:])]; D=sum(L)*g; tot=sum(L); i=0
                while i<len(L)-1 and D>L[i]: D-=L[i]; i+=1
                a,b=pts[i],pts[i+1]; w=D/max(L[i],1e-6); x,y=a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w; zz+=(a[2]+(b[2]-a[2])*w) if len(a)>2 else 0; rr=math.atan2(b[1]-a[1],b[0]-a[0]) if r==0. or r is None else rr; d=tot*g; mv=0<g<1
                if not mv: ps=dict(run='stand',walk='stand',fly='fly',swim='swim').get(ps,ps)
            elif ps in('run','walk','swim'): d=t*(9. if ps=='run' else 3.4)*v*K/1.2
            hx,hz=neck.get(ps,neck['*']); hz*=P.get('leg',1.)**.8 if kind=='dog' else 1; w0=np.array([x+hx*K*C(rr),y+hx*K*S(rr),zz+hz*K]); F=FACE; fb=keyed(f,q,lambda k:np.array(F[k],float)); A=dict(brow=fb[0],slope=fb[1],br=S(t*2.1+sd)*(3.2 if ps=='run' else 1.),bob=bob*S(t*7+sd))
            if look is None: yw,pt=.10*S(t*.6+sd),pitch+.04*S(t*.9+sd)
            else:
                def ang(v_): p=_tgt(T,sh,v_)-w0; return np.array([((math.atan2(p[1],p[0])-rr+PI)%TAU)-PI,math.atan2(p[2],math.hypot(p[0],p[1]))])
                a_=keyed(look,q,ang); yw,pt=a_[0],a_[1]+pitch
            y0=max(-turn,min(turn,yw)); A['gy']=max(-1,min(1,(yw-y0)*1.4+.10*S(t*.7+sd))); A['yaw']=y0; p0=max(-.55,min(.60,pt)); A['pit']=p0*.85; A['gz']=max(-1,min(1,(pt-p0*.85)*1.6)); A['tilt']=tilt+(.05*S(t*3.1+sd) if talk else 0)
            j=_talk(talk,q,t) if jaw is None else jaw(q) if callable(jaw) else jaw; A['jaw']=max(j,.42+.12*S(t*13) if ps=='run' and kind=='dog' else 0); shk=shake(q) if callable(shake) else shake; A['yaw']+=.02*S(t*23)*shk; bl=1. if (t*.31+sd*.137)%1<.030 else 0.; A['lid']=max(bl,min(1.,(P.get('lid',.15) if lid is None else 0)+(fb[2] if lid is None else lid(q) if callable(lid) else keyed(lid,q,float)))); wg=dict(happy=1.,love=.8,proud=.5,run=.5).get(f if isinstance(f,str) else 'calm',.12) if wag is None else wag; A['wag']=(t*15+sd) if wg>.4 else S(t*2+sd)*wg*3; A['flap']=(.32+.22*S(d*3.1/K)) if ps=='run' else .02*S(t*5)
            H=hop*abs(S(t*9)); k_=ph(q) if callable(ph) else (d/((4.6 if ps=='run' else 2.3)*K) if ps in('run','walk','swim') else t*(3.6 if v==1. else 3.6*v)+sd*.17); g=fn(P,ps,k_,A)
            live(T,who or kind,g,Matrix.Translation((x+shk*.03*S(t*41),y,zz+H))@Matrix.Rotation(rr,4,'Z')@Matrix.Rotation(-lean,4,'Y'),K)
        p0=pose if isinstance(pose,str) else (pose[-1][1] if pose else 'sit'); at0=(to if to else at(.5) if callable(at) else at); K=s*P.get('s',1.); hx,hz=neck.get(p0,neck['*']); r0=(r(.5) if callable(r) else r) if not to else math.atan2(to[1]-at[1],to[0]-at[0]); fx.afloat=1; fx.kind=kind; fx.head=(at0[0]+hx*K*C(r0),at0[1]+hx*K*S(r0),(z(.5) if callable(z) else z)+hz*K); fx.k=K; return fx
    return make
def keyed_pose(p,q):
    if isinstance(p,str): return p
    o=p[0][1]
    for a,b in p: o=b if q>=a else o
    return o
dog_=act('dog',dogg,{'sit':(.98,3.3),'lie':(1.5,1.7),'sleep':(1.7,.8),'*':(1.55,3.0)})
cat_=act('cat',catg,{'sit':(.42,2.48),'lie':(1.15,1.16),'*':(1.35,2.2)})
bird_=act('bird',birdg,{'fly':(.86,.72),'*':(.62,1.74)})
cow_=act('cow',lambda P,ps,k,A:cowg(P,k,1 if ps=='walk' else 0,A),{'*':(3.55,5.65)})
rat_=act('rat',lambda P,ps,k,A:ratg(A),{'*':(.42,1.0)})
BUILD['fbowl']=bowlg
def fish_(at,z=0.,s=1.,talk=0,swim=1,face=-PI*.30,r0=.62):
    """Gerald in his bowl; swim=1 round the castle, 0 stands and talks to the south"""
    def f(T,sh,u,q,t):
        M=Matrix.Translation((*at,z)); T.P.t.put('fbowl',M,s); j=_talk(talk,q,t); a=t*1.9 if swim==1 else swim*TAU
        if swim: p=(r0*C(a),.10+.42*S(a),1.10+.12*S(t*1.7)); r=math.atan2(.42*C(a),-r0*S(a))
        else: p=(-.15,-.35,1.12+.06*S(t*2.2)); r=face
        live(T,'gerald',fishg(t*(2.6 if swim else 1.6),dict(jaw=j)),M@Matrix.Translation(Vector(p)*s)@Matrix.Rotation(r,4,'Z'),s*.80)
        for i in range(3): k=(t*.45+i/3)%1; T.P.t.put('bubl',M@Matrix.Translation(Vector((p[0]*.6+.25+.05*S(t*3+i),-.3,1.2+.75*k))*s),s*(.5+.5*k))
    f.afloat=1; return f
BUILD['bubl']=lambda:[(blob((0,0,0),(.055,.055,.055),None,8,10),'bwl2',None,.4)]
def flock(c,n=9,who='pigeon',rad=10.,h=10.,v=.6,s=1.,seed=1):
    """many of them round a place"""
    L=[bird_(who+('%d'%(i%4) if who=='pigeon' else ''),(lambda i:(lambda q:(0,0)))(i)) for i in range(0)]
    def f(T,sh,u,q,t):
        for i in range(n):
            a=t*v*(1+.13*(i%3))+i*TAU/n+seed; R_=rad*(1+.22*S(i*2.3)); p=(c[0]+R_*C(a),c[1]+R_*S(a),h+1.6*S(i*1.7+t*.8)); w=who+('%d'%(i%4) if who=='pigeon' else ''); live(T,w,birdg(PAL[w],'fly',t*4.2+i*.29,dict(jaw=.5+.5*S(t*9+i))),Matrix.Translation(p)@Matrix.Rotation(a+PI/2,4,'Z')@Matrix.Rotation(.25,4,'X'),s*PAL[w]['s'])
    f.afloat=1; return f
__all__=['dog_','cat_','bird_','cow_','rat_','fish_','flock','live','PAL']
