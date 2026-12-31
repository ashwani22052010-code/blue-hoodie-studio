"""Toast, the dragon that nobody ever had (film 'toast'), and his kind. He grows: age 0 (kitten: head as big as the body, wings like a bat's ears) ... 3 (a hill with a neck).
In a shot: livefx=[drg_('toast',(x,y),r,s=.8,age=0,pose='sit',look='boy',f='happy',talk=0)]    r: 0 looks to +x, -pi/2 to the camera
 pose: sit stand walk lie fly      who: toast biscuit (blue, the old man's) tiny0..2 (the three little ones)      wing: 0 folded .. 1 open (alone: fly flaps)
 flame_ a small neat flame from the mouth (toast) or a roar of fire; everything else as with the animals (look, talk, f, to, path, vis, lid, wag)."""
import math,numpy as np
from things import *
from animals import *
import animals
from animals import sweep,Hd,Rm,S,C,PI,PAL,act,legs4,live,keyed
from mathutils import Matrix,Vector
COL.update(dro='#F0803A',dro2='#FFE9BE',dro3='#2F9F98',drk='#FF9E86',drw='#FFC24A',drh='#FFF3DC',drt='#3FA7A0',bcu='#4E8FD8',bcu2='#E6F1FF',bcu3='#2F5FA8',bcw='#9FD0F5',tn0='#F2A03C',tn1='#58B87A',tn2='#9A78D8',tnw='#FFE07A',drn='#7A2E22')
PAL.update(toast=dict(c='dro',l='dro2',e='dro3',w='drw',h='drh',s=1.,lid=.04),biscuit_=dict(c='bcu',l='bcu2',e='bcu3',w='bcw',h='drh',s=1.,lid=.04),tiny0=dict(c='tn0',l='dro2',e='dro3',w='tnw',h='drh',s=1.,lid=.02),tiny1=dict(c='tn1',l='dro2',e='drt',w='tnw',h='drh',s=1.,lid=.02),tiny2=dict(c='tn2',l='dro2',e='bcu3',w='tnw',h='drh',s=1.,lid=.02))
def _mix(age,*v): x=np.linspace(0,3,len(v)); return float(np.interp(age,x,v))
def wingg(P,at,q,op,fl,k,ol=.9):
    """one wing: arm, three fingers, skin between them that hangs like cloth. op 0 folded .. 1 open, fl the beat (-1..1)"""
    a=np.array(at,float); up=.25+.75*op; el=a+np.array([-.10-.35*(1-op),q*(.30+1.05*op),.95-.15*op+.75*fl*op])*k; hd=a+np.array([.25*op-.55*(1-op),q*(.42+2.35*op),1.05+.25*op+1.45*fl*op-.35*(1-op)])*k; g=[]
    T=[hd+np.array([x,q*y,z])*k for x,y,z in ((.10*op-.30*(1-op),.95*op+.05,.20*fl*op-.85*(1-op)),(-.95*op-.45*(1-op),.75*op+.03,-.25*op+.05*fl*op-.95*(1-op)),(-1.55*op-.55*(1-op),.05,-.55*op-.10*fl*op-.90*(1-op)))]; rt=a+np.array([-.95,q*.08,-.20])*k
    g+=[(sweep(np.array([a,el,hd]),np.array([.15,.12,.09])*k,m=12),P['c'],None,ol)]; g+=[(sweep(np.array([hd,(hd+t)/2+np.array([0,0,.08])*k,t]),np.array([.07,.055,.02])*k,m=8),P['c'],None,.5) for t in T]; g.append((sweep(np.array([hd,hd+np.array([.22,q*.02,.26])*k]),np.array([.075,.01])*k,m=8),P['h'],None,.5))
    E_=[T[0],T[1],T[2],rt]; n=7
    for i in range(3):
        A_,B_=E_[i],E_[i+1]; O=hd if i<2 else None; R_=[]
        for u in np.linspace(0,1,n):
            top=hd*(1-u)+A_*u if i<2 else (hd*(1-u)+T[2]*u); bot=hd*(1-u)+B_*u if i<2 else (el*(1-u)*.5+a*(1-u)*.5+rt*u)
            R_.append([top*(1-v)+bot*v+(np.array([.30*(1-abs(2*v-1)),0,.10*(1-abs(2*v-1))])*k*u if i<2 else np.array([0,0,-.10*S(PI*v)])*k*u) for v in np.linspace(0,1,n)])
        g.append((sheet(np.array(R_),.05*k),P['w'],None,.6))
    return g
def drag(P,pose='sit',ph=0.,A=None):
    A={**dict(jaw=0,yaw=0,pit=0,tilt=0,lid=.05,gy=0,gz=0,brow=0,slope=0,wag=0,br=0,flap=0),**(A or {})}; c,l,e,hn=P['c'],P['l'],P['e'],P['h']; ag=P.get('age',0.); g=[]; br=.02*A['br']; tw=A['wag']; w=ph*TAU
    hs=_mix(ag,1.42,1.20,1.0,.92); nk=_mix(ag,0.,.35,.85,1.25); wk=_mix(ag,.48,.75,1.10,1.40); ft=_mix(ag,1.12,1.10,1.12,1.16); op=P.get('wing',None); fl=0.
    if pose=='sit':
        B=np.array([[-.95,0,.62],[-.62,0,1.15],[.02,0,1.90],[.44,0,2.42]]); rr=np.array([.66*ft,.76*ft,.62*ft,.42]); g.append((sweep(B,rr+br,rr*.94+br,28),c,None,1)); by=np.array([[.02,0,.42],[.34,0,1.05],[.54,0,1.80],[.62,0,2.62]]); bw=np.array([.36,.50,.44,.34])*ft
        for q in(-1,1): g+=[(sweep(np.array([[.44,q*.40,1.80],[.66,q*.46,1.20],[.78,q*.40,.92]]),[.22,.17,.15],m=14),c,None,.8),(blob((.86,q*.38,.84),(.19,.17,.16),None,12,16),c,None,.6),(blob((-.34,q*.62*ft,.62),(.68,.32,.56),Rm(0,.25),16,22),c,None,.9),(blob((.36,q*.66*ft,.17),(.42,.22,.17),None,12,18),c,None,.7)]+[(blob((.74,q*(.66*ft+.13*j),.12),(.10,.06,.08),None,8,10),hn,None,.35) for j in(-1,0,1)]
        N0=np.array([.40,0,2.30]); sh=np.array([-.18,.42*ft,1.95]); tl=[(-1.15,0,.42),(-1.85,.25,.22),(-2.45,.85,.20),(-2.55,1.45,.34)]
    elif pose in('stand','walk','fly','swim'):
        f_=pose=='fly'; bob=.05*abs(S(w)) if pose=='walk' else (.20*S(w) if f_ else 0.); z=1.75+bob; B=np.array([[-1.35,0,z-.05],[-.65,0,z+.02],[.30,0,z+.08],[1.0,0,z+.30]]); rr=np.array([.44,.70*ft,.72*ft,.44]); g.append((sweep(B,rr+br,rr*.94+br,28),c,None,1)); by=np.array([[-1.0,0,z-.42],[-.4,0,z-.42*ft],[.4,0,z-.36*ft],[1.12,0,z+.02]]); bw=np.array([.28,.48,.50,.30])*ft
        if f_:
            for x,q in((.75,-1),(.75,1),(-.95,-1),(-.95,1)): g+=[(sweep(np.array([[x,q*.42,z-.22],[x-.25,q*.48,z-.75],[x-.62,q*.46,z-.98]]),[.27,.20,.15],m=14),c,None,.8),(blob((x-.76,q*.46,z-1.04),(.25,.18,.15),None,10,16),c,None,.6)]
            fl=S(w); op=1. if op is None else op
        else:
            g+=legs4(((.78,-1),(.78,1),(-1.02,-1),(-1.02,1)),z,ph,.50 if pose=='walk' else 0,.18 if pose=='walk' else 0,c,c,1.22,0,.42); g+=[(blob((x+.20+(.50*S(w+(0 if i in(0,3) else PI)) if pose=='walk' else 0),q*.45+d*.13,.13),(.09,.06,.08),None,8,10),hn,None,.35) for i,(x,q) in enumerate(((.78,-1),(.78,1),(-1.02,-1),(-1.02,1))) for d in(-1,0,1)]
        N0=np.array([.95,0,z+.32]); sh=np.array([.35,.44*ft,z+.42]); s_=S(tw)*.35; tl=[(-1.55,0,z-.05),(-2.35,.10+s_*.4,z-.32),(-3.10,.10+s_,z-.30),(-3.75,.05+s_*1.6,z+.10)]
    else:
        B=np.array([[-1.25,0,.66],[-.60,0,.80],[.35,0,.78],[1.0,0,.74]]); rr=np.array([.52,.80*ft,.74*ft,.46]); g.append((sweep(B,rr+br*1.6,rr*.88+br*2.4,28),c,None,1)); by=None
        for q in(-1,1): g+=[(sweep(np.array([[.75,q*.56,.50],[1.30,q*.62,.26],[1.75,q*.56,.18]]),[.28,.21,.17],m=14),c,None,.8),(blob((1.90,q*.56,.16),(.27,.21,.16),None,10,16),c,None,.6),(blob((-.70,q*.70*ft,.50),(.70,.30,.48),None,14,20),c,None,.9)]
        N0=np.array([1.0,0,.86]); sh=np.array([.10,.52*ft,1.25]); tl=[(-1.55,0,.50),(-2.25,.5,.30),(-2.35,1.3,.22),(-1.7,1.9,.20)]
    # belly plates
    if by is not None:
        bp=np.array(spl([tuple(p) for p in by],13)); bw_=np.interp(np.linspace(0,1,13),np.linspace(0,1,len(bw)),bw); d0=np.array([1,0,0.]) if pose=='sit' else np.array([0,0,-1.])
        g.append((sweep(bp,bw_*.42,bw_,24),l,None,.35))
        for i in range(2,12,2): t_=bp[min(12,i+1)]-bp[i-1]; t_/=np.linalg.norm(t_); n_=np.cross(t_,[0,1,0]); n_=n_ if n_@d0>0 else -n_; g.append((sweep(np.array([bp[i]+n_*bw_[i]*.42*math.sqrt(max(0,1-u*u))*1.02+np.array([0,u*bw_[i],0]) for u in np.linspace(-.86,.86,9)]),.014,m=5),e,None,0.))
    # neck and head
    yw,pt,ti=A['yaw'],A['pit'],A['tilt']; base={'sit':(.50,.92),'lie':(.62,.40)}.get(pose,(.62,.98)); hc=N0+np.array([base[0]+nk*(.30 if pose!='lie' else 1.25),0,base[1]+nk*(1.05 if pose!='lie' else .05)]); hc=hc+np.array([-.12*abs(S(yw))*(1+nk),(.30+.45*nk)*S(yw),.12*S(pt)]); hc=np.array(P['hc'],float) if P.get('hc') is not None else hc; hc=hc if P.get('hc') is None else hc+np.array([0,.25*S(yw),.06*S(pt)]); NP=np.array(spl([tuple(N0-[.10,0,.20]),tuple(N0+(hc-N0)*.45+np.array([.18*nk-.02,0,-.02])),tuple(hc-[.10,0,.12])],11)); nr=np.interp(np.linspace(0,1,11),[0,.5,1],[.46,.36+.03*nk,.40]); g.append((sweep(NP,nr,m=24),c,None,.9))
    g.append((sweep(NP[(4 if pose=='sit' and nk<.2 else 0):10]+np.array([.13,0,-.03])+(np.array([.16,0,-.10])*np.linspace(1,0,10 if not(pose=='sit' and nk<.2) else 6)[:,None]),nr[(4 if pose=='sit' and nk<.2 else 0):10]*.78,m=22),l,None,0.)) if pose!='lie' else None
    if P.get('col'):      # the knitted collar with the round tag
        i=4 if nk<.5 else 3; m_=NP[i]; d_=NP[i+1]-NP[i-1]; d_/=np.linalg.norm(d_); w_=.115 if nk<.5 else .16; g.append((sweep(np.array([m_-d_*w_,m_,m_+d_*w_]),nr[i]*1.13,m=28,cap=(.2,.2)),'colr',None,.8)); fr=np.array([1,0,0.])-d_*d_[0]; fr/=np.linalg.norm(fr); g.append((blob(m_+fr*(nr[i]*1.20)-np.array([0,0,.20]),(.06,.19,.20),None,14,20),'tagg',None,.7))
    inf=dict(NP=NP,nr=nr,TP=TP if 0 else None,B=B,rr=rr,hc=hc,sh=sh,pose=pose)
    # tail with a leaf at its end
    ty=.45*S(tw) if pose in('sit','lie') else 0; TP=np.array(spl([(-.62 if pose=='sit' else -.95,0,tl[0][2]+.15)]+[(x,y+ty*i/3,z_) for i,(x,y,z_) in enumerate(tl)],18)); g.append((sweep(TP,np.interp(np.linspace(0,1,18),[0,.3,1],[.50,.32,.08]),m=18),c,None,.9)); d=TP[-1]-TP[-3]; d/=np.linalg.norm(d); sd=np.array([0,0,1.])-d*d[2]; sd/=np.linalg.norm(sd)+1e-9; LE=[(0,.05),(.18,.24),(.42,.27),(.72,.02)]; g.append((sheet(np.array([[TP[-1]+d*x+sd*y*v for v in(-1,-.5,0,.5,1)] for x,y in LE]),.09),e,None,.7))
    # spikes along the back
    sp=[]
    def spike(p,n,k): t0=np.array(p); g.append((sweep(np.array([t0-n*.05,t0+n*.16*k,t0+n*.34*k+np.array([-.08*k,0,0])]),np.array([.15,.10,.012])*k,np.array([.06,.045,.01])*k,m=10,side=(1,0,0)),e,None,.6))
    for u in(.2,.5,.8): i=int(u*10); t_=NP[i+1]-NP[i-1]; t_/=np.linalg.norm(t_); n_=np.cross([0,1,0],t_); n_=-n_ if n_[0]>0 or (abs(n_[0])<.3 and n_[2]<0) else n_; nk>.2 and spike(NP[i]+n_*nr[i]*.96,n_,.9)
    bp=np.array(spl([tuple(p) for p in B],13)); br_=np.interp(np.linspace(0,1,13),np.linspace(0,1,4),rr*.94)
    for i in(3,5,7,9,11): t_=bp[min(12,i+1)]-bp[i-1]; t_/=np.linalg.norm(t_); n_=np.cross([0,1,0],t_); n_=-n_ if n_[2]<0 else n_; n_=np.array([-abs(n_[0]),0,n_[2]]) if pose=='sit' else n_; spike(bp[i]+n_*br_[i]*.97,n_,1.25-.10*abs(i-7))
    for i in(4,7,10): spike(TP[i]+np.array([0,0,1])*np.interp(i/17,[0,.3,1],[.50,.32,.08])*.95,np.array([-.2,0,.98]),.85-.05*i)
    # wings
    o_=(.42 if ag<1 else .22 if ag<2 else .10) if op is None else op; o_=max(0.,min(1.,o_+.10*S(tw)*(op is None and ag<1)))
    for q in(-1,1): g+=wingg(P,(sh[0],q*sh[1]*.80,sh[2]),q,o_,fl if pose=='fly' else A['flap'],wk*(1. if pose!='fly' else 1.15))
    # ---- the head: round, a short soft snout, big shining eyes
    h=Hd(hc,hs,yw,pt,ti); j=A['jaw']; h.b((0,0,.04),(.74,.76,.70),c,1.,n=24,m=34)
    h.w([(.30,0,-.12),(.66,0,-.18),(.92,0,-.17)],[.46,.35,.23],c,.7,[.27,.205,.155],24); a=.08+.60*j; J=lambda x,z:(.30+x*C(a)+z*S(a),-.30-x*S(a)+z*C(a))
    if j>.05: h.b((.66,0,-.36-.12*j),(.40,.30,.06+.18*j),'mou',.3); h.b((J(.50,.08)[0],0,J(.50,.08)[1]),(.30,.18,.06),'tong',.4,Rm(0,-a)); [h.w([(.86-.18*i,q*(.20+.09*i),-.30),(.87-.18*i,q*(.20+.09*i),-.42)],[.045,.006],'scl',.3,m=8) for q in(-1,1) for i in(0,1)]
    h.w([(x,0,z_) for x,z_ in (J(.0,-.04),J(.38,-.06),J(.66,-.02))],[.38,.31,.17],l,.6,[.13,.12,.08],20)
    if j<=.05: h.w([(.50,-.44,-.22),(.80,-.28,-.31),(.94,0,-.33),(.80,.28,-.31),(.50,.44,-.22)],.014,'nos',0.,m=6)
    for q in(-1,1):
        h.b((1.03,q*.105,-.075),(.04,.026,.034),'drn',0.,None,8,10)
        h.eye(.53,q*.335,.20,(.18,.25,.325),A,c); A['lid']<.27 and h.g.pop(-2)      # wide open: no lid, else it looks like an angry brow
        s_=A['slope']; h.b((.33,q*.34,.62+.12*A['brow']),(.04,.13,.020),e,.15,Rm(0,0,-q*s_))
        h.b((.545,q*.545,-.14),(.06,.10,.065),'drk',0.)      # a warm cheek
        h.w([(-.10,q*.34,.60),(-.26,q*.44,.94),(-.24,q*.48,1.24)],[.15,.105,.012],hn,.8,m=12)      # horns
        f=A['flap']; dr=1.15*max(0,s_)-.5*f; rt=np.array([-.12,q*.60,.02]); F_=[]      # fins like small wings instead of ears: three ribs, skin between; they hang when he is sad
        for v in np.linspace(0,1,13):
            an=1.05-1.45*v-dr; rad=(.70+.10*S(PI*v))*(1-.24*abs(S(PI*2*v))); o=rt+np.array([-.05,0,.30*(1-2*v)*.8]); F_.append([o+np.array([-.22*k_,q*C(an)*k_,S(an)*k_])*rad for k_ in np.linspace(0,1,5)])
        h.g.append((sheet(np.array([[h.q(x)[0] for x in rw] for rw in F_]),.045*hs),e,None,.8))
        for v in(0.,.5,1.): an=1.05-1.45*v-dr; rad=.70+.10*S(PI*v); o=rt+np.array([-.05,0,.30*(1-2*v)*.8]); h.w([o,o+np.array([-.22,q*C(an),S(an)])*rad*1.04],[.065,.018],c,.35,m=8)
    for f_ in P.get('wear',()): f_(h,g,P,inf)
    h.w([(-.30,0,.66),(-.40,0,.86),(-.48,0,.98)],[.14,.09,.01],e,.6,[.06,.04,.01],10)
    return g+h.g
DNK={'sit':(.95,3.35),'stand':(1.65,3.1),'walk':(1.65,3.1),'fly':(1.65,3.1),'lie':(1.75,1.35),'*':(1.2,3.2)}
_mk=act('dragon',drag,DNK)
def drg_(who='toast',at=(0,0),r=0.,age=0.,wing=None,key=None,col=0,wear=(),hc=None,**kw):
    """age may be 0..3; two of the same kind in one shot need different key="""
    k=key or f'drg_{who}{int(age*10)}'; PAL[k]=dict(PAL[who],age=age,wing=wing,col=col,wear=tuple(wear),hc=hc); hc is not None and kw.setdefault('neck_',None); kw.pop('neck_',None); return _mk(k,at,r,**kw)
def flame_(at,to,q=(0,1),s=.3,n=5,c='#FFC860'):
    """a small neat flame from A to B; points or functions of q"""
    import fx
    def f(T,sh,u,q_,t):
        if not q[0]<=q_<=q[1]: return
        a=np.array(at(q_) if callable(at) else at,float); b=np.array(to(q_) if callable(to) else to,float)
        for i in range(n): v=(i+.5)/n; p=a+(b-a)*v; fx.flame(T,tuple(p),s*(.55+.75*v)*(1+.12*S(t*31+i)),seed=i+t*.3,a=.95)
        fx.ember(T,tuple(a+(b-a)*.7),s*3.2,c,.45)
    return f
class Flier:
    """a dragon that flies (or stands) on a way, with people on his back:  D=Flier([(x,y,z),...],s=2.4,age=2); livefx=[D.fx]; cast: boy=D.rider(.2,0,.0,'joy.9')
    path: a list of points, or f(q)->(x,y,z); yaw: fixed direction (else he looks where he flies); bank, pitch: numbers or f(q)"""
    afloat=1
    def __init__(s,path,s_=2.4,age=2.,who='toast',yaw=None,bank=0.,pitch=None,rps=1.1,bob=.30,pose='fly',look=None,f='happy',talk=0,jaw=0.,lid=None,wing=None,wear=(),col=1,hc=None,key=None,tw=1.,ph=0.,head=(0.,0.)):
        s.path,s.k,s.yaw,s.bank,s.pitch,s.rps,s.bob,s.pose,s.look,s.f,s.talk,s.jaw,s.lid,s.tw,s.ph,s.hd=path,s_,yaw,bank,pitch,rps,bob,pose,look,f,talk,jaw,lid,tw,ph,head; s.key=key or 'drg_f%s%d'%(who,int(age*10)); s.P=dict(PAL[who],age=age,wing=wing,col=col,wear=tuple(wear),hc=hc)
    def at(s,q):
        if callable(s.path): return np.array(s.path(q),float)
        P=[np.array(p,float) for p in s.path]
        if len(P)==1: return P[0]
        if len(P)==2: return P[0]+(P[1]-P[0])*q
        L=spl([tuple(p) for p in P],41); x=max(0,min(1,q))*40; i=min(39,int(x)); return np.array(L[i])+(np.array(L[i+1])-np.array(L[i]))*(x-i)
    def mat(s,q,t=0.):
        v=lambda a:a(q) if callable(a) else a; p=s.at(q); d=s.at(min(1.,q+.02))-s.at(max(0.,q-.02)); yaw=v(s.yaw) if s.yaw is not None else (math.atan2(d[1],d[0]) if np.linalg.norm(d[:2])>1e-6 else 0.); pt=v(s.pitch) if s.pitch is not None else (math.atan2(d[2],np.linalg.norm(d[:2]))*.8 if np.linalg.norm(d)>1e-6 else 0.)
        return Matrix.Translation((p[0],p[1],p[2]+s.bob*s.k*.4*S((t*s.rps+s.ph)*TAU-1.2)))@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(-pt,4,'Y')@Matrix.Rotation(v(s.bank),4,'X')
    def on(s,x,y,z): return (s,(x*s.k,y*s.k,z*s.k))
    def rider(s,x=0.,y=0.,z=0.,f='joy.8',rot=math.pi/2,seat=.30,legs='cross',**k): return dict(dict(at=(0,0),rot=rot,b='stand',k=[],f=f,noblob=1,seat=seat,legs=legs,stiff=1.),**{**k,'in':s.on(x,y,z+(2.52 if s.pose=='fly' else 2.40))})
    def fx(s,T,sh,u,q,t):
        v=lambda a:a(q) if callable(a) else a; M=s.mat(q,t); fb=keyed(s.f,q,lambda k:np.array(animals.FACE[k],float)); A=dict(brow=fb[0],slope=fb[1],br=S(t*2.1),yaw=v(s.hd[0]),pit=v(s.hd[1]),tilt=0.,gy=.10*S(t*.7),gz=.08*S(t*.9),wag=(t*7*s.tw),flap=.05*S(t*5))
        if s.look is not None:
            L=M.inverted()@Vector([float(x) for x in animals._tgt(T,sh,s.look)]); hx,hz=DNK.get(s.pose,DNK['*']); L=L/s.k-Vector((hx,0,hz)); yw=math.atan2(L.y,L.x); pt=math.atan2(L.z,math.hypot(L.x,L.y)); A['yaw']=max(-1.3,min(1.3,yw)); A['gy']=max(-1,min(1,(yw-A['yaw'])*1.4)); A['pit']=max(-.7,min(.7,pt))*.9; A['gz']=max(-1,min(1,(pt-A['pit'])*1.6))
        A['jaw']=max(v(s.jaw),animals._talk(s.talk,q,t)); bl=1. if (t*.31+.4)%1<.03 else 0.; A['lid']=max(bl,v(s.lid) if s.lid is not None else max(0.,.04+fb[2])); live(T,s.key,drag(s.P,s.pose,t*s.rps+s.ph,A),M@Matrix.Identity(4),s.k)
__all__=['drg_','flame_','Flier']
