"""Things of the film 'dino' (Our Dog Is Definitely NOT a Dinosaur): every board, nail, bone and screw is a part of its own, every part has a material (mats.py)."""
import math,random,numpy as np
from things import *
import things,tiles
from things import _pil,bx3
from vehicles import ring3,bolt,panel
from toon import sweep as sw0
from mats import *
from PIL import Image as PI_,ImageDraw,ImageFilter
import sets
S,C,PI=math.sin,math.cos,math.pi
F_=lambda s:sets.FT('latin',s)
R_=lambda p=0,l=0,t=0:np.array(rot(p,l,t))
def bb(c,s,k,b=.04,ol=.5,M=None): G=np.asarray(bx3((0,0,0),s,b)); return ((G@np.asarray(M).T if M is not None else G)+np.array(c,float),k,None,ol)
def tb(P,r,k,ol=.5,m=10,side=(0,1,0),**k_): return (sweep(np.asarray(spl(P,max(7,len(P)*5))) if len(P)>2 else np.linspace(P[0],P[1],4),r if np.ndim(r)==0 else np.interp(np.linspace(0,1,max(7,len(P)*5)) if len(P)>2 else np.linspace(0,1,4),np.linspace(0,1,len(r)),r),m=m,side=side,**k_),k,None,ol)
def bl(c,r,k,ol=.4,n=12,m=18,M=None): return (blob(c,r,M,n,m),k,None,ol)
def nail(p,ax='y',k='iron'): return bl(p,(.035,.035,.035),k,0.,6,8)
def move(g,M=None,o=(0,0,0),s=1.): M=I3 if M is None else np.asarray(M); return [((np.asarray(a[0])*s)@M.T+np.array(o,float),*a[1:]) for a in g]
def lpic(w,h,k,c=(0,0,0),M=None,th=.03,two=False): G=page(w,h,k,k if two else 'paperw',0,(0,0,0),th=th); A=np.asarray(G[0]); return ((A@np.asarray(M).T if M is not None else A)+np.array(c,float),*G[1:])
for a in (('dhr','#C43A30','worn'),('dhr2','#B43229','worn'),('dhw','#F2E8D2','paint'),('dhs','#5C6B7A','stone',.22),('dhs2','#6E7D8C','stone',.22),('dhs3','#4E5C6B','stone',.22),('dwd','#B8854E','wood'),('dwd2','#8E6236','wood'),('dwd3','#D2A066','wood'),('bwl','#2F7FB8','paint'),('bwl2','#F4F1E6','paint'),('kib','#8A5530','plaster',.5),('tbl','#C9DC3A','velvet',.35),('tbl2','#F6F8EC','velvet',.3),('ivo','#F3E8CC','bone',.6),('ivo2','#C9A878','bone',.6),('egs','#B9C7B0','concrete',.5),('mbn','#D9C49C','bone',1.5),('mbn2','#C8B085','bone',1.5),('mst','#2E3038','cast'),('mbz','#5A3A24','plank'),('mbr','#C9983E','gold'),('mrb','#E9E3D8','marble'),('sth','#7A3F22','wood'),('stm','#B88A3A','gold'),('strb','#2A2A32','rubber'),('spd','#3A3F4A','steel'),('spi','#2F49A8','velvet'),('paperw','#F6F1E2','paper')):
    new(a[0],a[1],a[2],a[3] if len(a)>3 else 1.)
# ------------------------------------------------ for a dog
def doghouse(sign=True):
    """4.4 wide (y), 5 deep (x), front at +x; boards, posts, 84 slates, a lamp over the door"""
    r=random.Random(4); g=[]; W,D,H=4.4,5.0,3.1; rz=H+2.25
    g+=[bb((0,s*(W/2-.2),.14),(D+.3,.34,.28),'dwd2',.04,.6) for s in(-1,1)]+[bb((x,0,.20),(.30,W-.3,.24),'dwd2',.04,.5) for x in(-2.1,0,2.1)]+[bb((0,y,.38),(D-.2,.60,.12),'dwd',.03,.3) for y in np.linspace(-1.7,1.7,6)]
    n=6; h=(H-.44)/n
    for s in(-1,1):
        for i in range(n): z=.44+h*(i+.5); g.append(bb((r.uniform(-.03,.03),s*W/2,z),(D-.1,.14+r.uniform(0,.03),h-.035),('dhr','dhr2')[r.random()<.4],.03,.45)); g+=[nail((x,s*(W/2+.085),z+dz)) for x in(-2.28,2.28) for dz in(-.10,.10)]
    for i in range(n):
        z=.44+h*(i+.5); g.append(bb((-D/2,0,z),(.14,W-.1,h-.035),('dhr','dhr2')[i%2],.03,.45)); a=1.02 if z<2.0 else max(0,1.02*math.sqrt(max(0,1-((z-2.0)/1.05)**2)))
        if a>.1: L=(W-.1)/2-a-.08; [g.append(bb((D/2,s*(a+.08+L/2),z),(.14,L,h-.035),('dhr','dhr2')[(i+(s>0))%2],.03,.45)) for s in(-1,1)]
        else: g.append(bb((D/2,0,z),(.14,W-.1,h-.035),'dhr',.03,.45))
    for x in(-1,1):      # gables
        for j in range(5): z=H+.03+.42*(j+.5); w=max(.2,(W-.1)*(1-(z-H+.21)/2.35)); g.append(bb((x*D/2,0,z),(.14,w,.40),('dhr','dhr2')[j%2],.03,.4))
        g+=[bb((x*(D/2+.02),s*(W/2),(H+.4)/2+.1),(.26,.26,H-.1),'dhw',.03,.55) for s in(-1,1)]
    a_=np.linspace(0,PI,13); P=[(D/2+.10,-1.10,.46),(D/2+.10,-1.10,1.3)]+[(D/2+.10,-1.10*C(a),2.0+1.10*S(a)) for a in a_]+[(D/2+.10,1.10,1.3),(D/2+.10,1.10,.46)]; g.append((sweep(np.array(P),.115,.10,m=10,side=(1,0,0)),'dhw',None,.6)); g.append(bb((D/2-.16,0,1.5),(.04,2.3,2.6),'black',.02,.0)); g+=[nail((D/2+.20,-1.10*C(a),2.0+1.10*S(a))) for a in a_[::2]]
    th=math.atan2(rz-H+.25,W/2+.35); L=math.hypot(rz-H+.25,W/2+.35)+.10; M={s:R_(-s*th,0,0) for s in(-1,1)}
    for s in(-1,1):
        u=np.array([0,s*C(th),-S(th)]); nn=np.array([0,s*S(th),C(th)]); top=np.array([0,0,rz+.16]); g.append(bb(top+u*L/2+nn*.02,(D+.75,L,.10),'dwd2',.03,.6,M[s]))
        for i in range(6):
            for j in range(8):
                w=(D+.85)/8; x=-(D+.85)/2+w*(j+.5)+(w*.5 if i%2 else 0)*.0+(r.uniform(-.015,.015)); q=(i+.55)*L/6; off=(i%2)*w*.5-(w*.25); xx=min((D+.85)/2-w*.35,max(-(D+.85)/2+w*.35,x+off)); g.append(bb(top+u*(L-q+.06)*1.+nn*(.13+r.uniform(0,.02))+np.array([xx,0,0]),(w*.95,L/6*1.32,.085),('dhs','dhs2','dhs3')[r.randrange(3)],.03,.35,M[s]@R_(s*.10,0,r.uniform(-.02,.02))))
        g+=[bb(np.array([x*(D/2+.36),0,0])+top+u*L/2-nn*.07,(.14,L,.34),'dhw',.03,.5,M[s]) for x in(-1,1)]
    g.append((sweep(np.array([(-D/2-.45,0,rz+.27),(0,0,rz+.27),(D/2+.45,0,rz+.27)]),.16,m=12,side=(0,1,0),cap=(.3,.3)),'dhs3',None,.5))
    if sign: g+=[bb((D/2+.16,0,3.62),(.12,1.70,.66),'dwd3',.05,.6),lpic(1.52,.52,'dhn',(D/2+.235,0,3.62),R_(0,0,PI/2),.01)]+[bl((D/2+.235,s*.74,3.62),(.03,.045,.045),'stm',.1,6,10) for s in(-1,1)]
    return g
def _dhn():
    a=tiles.get('wood')[:360,:1024,2::-1].astype(float)/255; im=PI_.fromarray((np.clip(a*2*np.array([.82,.63,.40]),0,1)*255).astype('u1')); d=ImageDraw.Draw(im); f=F_(300); w=d.textlength('REX',font=f); d.text((512-w/2+6,-2),'REX',font=f,fill=(250,214,150)); d.text((512-w/2,-10),'REX',font=f,fill=(84,42,18)); return im
def bowlx(food=True):
    g=[lathe([(.02,0),(1.12,0),(1.20,.05),(1.12,.20),(.98,.58),(.96,.66),(.90,.68),(.86,.62),(.84,.30),(.02,.24)],'bwl',m=48,ol=.9),ring3((0,0,.66),.93,.055,'z',44,'bwl2',.4,8),ring3((0,0,.05),1.17,.05,'z',44,'rubber',.4,8)]
    for q in(0,): g.append((np.stack([np.stack([-np.cos(a_)*rr,-np.sin(a_)*0-np.sqrt(np.maximum(0,rr**2-(np.cos(a_)*rr)**2)),np.full(15,z)],1) for z,rr in((.16,1.155),(.56,1.005)) for a_ in(np.linspace(1.15,PI-1.15,15),)]),'bwl',None,0.)) if 0 else None
    M=None; g+=[z for z in move(_bone(.30),R_(.35,0,0),(0,-1.095,.36))]
    if food: r=random.Random(3); g.append(bl((0,0,.50),(.84,.84,.22),'kib',0.,10,26)); g+=[bl((.72*math.sqrt(q)*C(a),.72*math.sqrt(q)*S(a),.62+.15*(1-q)+r.uniform(-.02,.05)),(.12,.12,.07),('kib','dwd2')[r.random()<.3],.28,7,10,R_(r.uniform(-.6,.6),r.uniform(-.6,.6),0)) for q,a in [(r.random(),r.uniform(0,TAU)) for _ in range(46)]]
    return [x for x in g if x]
def _bone(k=1.,c='bwl2'): return [tb([(-.62*k,0,0),(0,0,0),(.62*k,0,0)],np.array([.20,.15,.20])*k,c,.3)]+[bl((s*.66*k,0,q*.19*k),(.24*k,.13*k,.22*k),c,.35,10,16) for s in(-1,1) for q in(-1,1)]
def ballx(r=.42,bite=True):
    """tennis ball: felt, the white seam, marks of teeth"""
    t=np.linspace(0,TAU,61); a=.44; P=np.stack([(1-a)*np.cos(t)*0+np.cos(t)*(1-.25)+.25*np.cos(3*t),np.sin(t)*.75-.25*np.sin(3*t),.866*np.sin(2*t)],1); P/=np.linalg.norm(P,axis=1,keepdims=True); g=[bl((0,0,0),(r,)*3,'tbl',.9,26,40),(sweep(P*r*.992,.040*r/.42,.020*r/.42,8,cap=(0,0)),'tbl2',None,.12)]
    if bite: g+=[bl(np.array([C(a)*C(b),S(a)*C(b),S(b)])*r*.985,(.045*r/.42,)*3,'dwd2',0.,8,10) for a,b in((-1.9,.25),(-1.6,.32),(-1.3,.28),(-1.9,-.28),(-1.6,-.34),(-1.3,-.3))]
    return g
def toothx():
    """a tooth as long as an arm: enamel, growth rings, a saw on the edge, broken root"""
    P=np.array(spl([(0,0,0),(.04,0,.9),(.18,0,1.8),(.50,0,2.7),(.86,0,3.25)],26)); rr=np.interp(np.linspace(0,1,26),[0,.25,.55,.85,1],[.40,.44,.34,.16,.02]); g=[(sweep(P,rr,rr*.72,26,side=(1,0,0),cap=(.3,.2)),'ivo',None,1.)]
    for i in(2,3,5,7): g.append((sweep(np.stack([P[i][0]+np.cos(np.linspace(0,TAU,25))*rr[i]*1.005,np.sin(np.linspace(0,TAU,25))*rr[i]*.725,np.full(25,P[i][2])],1),.018,m=6,cap=(0,0)),'ivo2',None,0.))
    g+=[bl((P[i][0]-rr[i]*1.0,0,P[i][2]),(.03,.03,.045),'ivo2',.0,6,8) for i in range(8,24)]; g.append((lathe([(.02,-.12),(.30,-.10),(.41,.02),(.42,.16),(.02,.16)],'ivo2',m=22,ol=.7))); return g
def eggx(crack=0):
    z=np.linspace(-1,1,30); rr=np.sqrt(np.maximum(0,1-z**2))*(1-.16*z)*1.02; r=random.Random(5); g=[(sweep(np.stack([z*0,z*0,z*1.34+1.34],1),np.maximum(rr,.01),m=40,cap=(0,0)),'egs',None,1.)]
    for _ in range(44): a,b=r.uniform(0,TAU),r.uniform(-.85,.85); i=int((b+1)/2*29); q=rr[i]*.985; s=r.uniform(.05,.15); g.append(bl((q*C(a),q*S(a),b*1.34+1.34),(s,s,s),('dwd2','dhs2','ivo2')[r.randrange(3)],0.,8,12))
    if crack: a=-1.6; P=[(0,0)]; [P.append((P[-1][0]+r.uniform(-.28,.28),P[-1][1]+.14)) for _ in range(9)]; g.append((sweep(np.array([(rr[int((.0+p[1]*.5+.9)/2*29)]*1.0*C(a+p[0]),rr[int((.0+p[1]*.5+.9)/2*29)]*1.0*S(a+p[0]),(p[1]*.5-.1)*1.34+1.34) for p in P]),.022,m=6),'black',None,0.))
    return g
# ------------------------------------------------ the office
def stampx():
    """rubber stamp, held by its turned wooden handle (grip in the origin)"""
    return [lathe([(.02,.62),(.16,.60),(.24,.48),(.25,.34),(.17,.20),(.11,.06),(.10,-.16),(.15,-.34),(.20,-.42),(.02,-.44)],'sth',m=30,ol=.8),ring3((0,0,-.36),.18,.035,'z',26,'stm',.3),lathe([(.02,-.44),(.15,-.44),(.15,-.58),(.02,-.58)],'stm',m=24,ol=.5),bb((0,0,-.70),(1.16,.62,.20),'sth',.06,.8),bb((0,0,-.84),(1.10,.56,.10),'strb',.03,.5),bb((0,-.315,-.70),(.50,.02,.12),'paperw',.01,.2)]+[bl((s*.44,0,-.59),(.05,.05,.03),'stm',.1,6,10) for s in(-1,1)]
def padx(): return [bb((0,0,.10),(1.9,1.25,.20),'spd',.06,.8),bb((0,0,.215),(1.66,1.02,.06),'spi',.03,.4),bb((0,.70,.56),(1.9,.16,1.15),'spd',.05,.7,R_(-.25,0,0)),tb([(-.9,.64,.22),(.9,.64,.22)],.07,'steel',.4),bb((0,-.64,.11),(.34,.05,.10),'stm',.02,.3)]
def bellx():
    return [lathe([(.02,0),(.66,0),(.70,.05),(.64,.13),(.30,.16),(.02,.16)],'mst',m=40,ol=.8),lathe([(.56,.20),(.60,.22),(.56,.48),(.40,.72),(.16,.84),(.02,.86)],'stm',m=44,ol=.9),ring3((0,0,.22),.585,.03,'z',40,'stm',.3),lathe([(.02,.84),(.07,.84),(.07,1.0),(.02,1.0)],'steel',m=14,ol=.3),lathe([(.02,1.0),(.14,1.0),(.16,1.05),(.12,1.10),(.02,1.12)],'stm',m=22,ol=.5)]
TEX.update(dhn=lambda:_pil(_dhn())); COL['dhn']='#FFFFFF'
# ------------------------------------------------ the mother
def mother(stand=True):
    """a grown T-Rex of bones, 20 long and 13 high: 190 bones, steel, a base of planks with a brass plate. Head to +x; she looks down to where a child would lie"""
    g=[]; B='mbn'; r=random.Random(6); sp=lambda P,n:np.array(spl([tuple(p) for p in P],n)); ln=lambda P,rr,k=B,ol=.7,m=12,side=(0,1,0):(sweep(np.array(P,float),np.array(rr,float) if np.ndim(rr) else rr,m=m,side=side),k,None,ol)
    way=sp([(-10.5,1.2,5.9),(-7.6,.5,5.7),(-4.6,0,6.1),(-1.6,0,6.7),(.6,0,7.1),(2.6,0,7.9),(4.1,0,9.3),(5.2,0,10.9),(6.5,0,11.75)],66); tn=np.gradient(way,axis=0); tn/=np.linalg.norm(tn,axis=1,keepdims=True); up=np.array([np.cross(t,[0,1,0])*-1 for t in tn]); up=np.array([u if u[2]>0 else -u for u in up]); up/=np.linalg.norm(up,axis=1,keepdims=True)
    for i in range(1,65):      # vertebrae with their thorns
        f=i/65; w=.10+.34*S(PI*min(1,f*1.25))**.8 if f<.8 else .34; c=way[i]; t=tn[i]; M=np.stack([t,np.cross(up[i],t),up[i]],1); g.append((blob(c,(.135,w,w*.95),M,10,14),B,None,.5)); h=(.30+.75*S(PI*min(1,max(0,(f-.05)/.85))))*(1 if f<.86 else .7)
        g.append(ln([c+up[i]*w*.7,c+up[i]*(w*.7+h*.5)-t*.10,c+up[i]*(w*.7+h)-t*.24],[w*.34,w*.26,w*.20],B,.45,8))
        if f<.38: g.append(ln([c-up[i]*w*.7,c-up[i]*(w+.45*S(PI*min(1,(f+.1)/.5)))-t*.16],[w*.24,w*.14],'mbn2',.35,8))
        for q in(-1,1): g.append(ln([c+M[:,1]*q*w*.8,c+M[:,1]*q*(w*1.5)+up[i]*.05],[w*.26,w*.14],'mbn2',.3,8)) if i%1==0 and f>.1 else None
    # ribs: eleven pairs, they get longer and shorter again; belly ribs
    for j in range(11):
        i=27+int(j*2.05); c=way[i]; t=tn[i]; L=1.55+1.35*S(PI*(j+1.2)/12.5)
        for q in(-1,1): P=[c+np.array([0,q*.20,-.05]),c+np.array([-.05,q*.95*L*.42,-.15*L*.4]),c+np.array([-.18,q*.52*L,-.75*L]),c+np.array([-.05,q*.42*L,-1.20*L]),c+np.array([.18,q*.16*L,-1.50*L])]; g.append(ln(sp(P,15),np.interp(np.linspace(0,1,15),[0,.2,.8,1],[.16,.135,.115,.07]),B,.6,10,(1,0,0)))
    # hips
    for q in(-1,1): h=np.array([-2.1,q*.62,6.4]); g+=[(sheet(np.array([[h+np.array([x,q*.10*S(x),z*(1 if abs(x)<1.1 else .6)]) for z in(-.35,.1,.55,.95)] for x in np.linspace(-1.5,1.6,8)]),.22),B,None,.8),ln([h+[.35,q*.10,-.3],h+[1.05,0,-1.5],h+[1.35,-q*.3,-2.25],h+[1.75,-q*.34,-2.35]],[.26,.20,.22,.16],B,.7),ln([h+[-.35,q*.1,-.3],h+[-1.1,-q*.05,-1.35],h+[-1.75,-q*.3,-2.05]],[.24,.17,.15],B,.7),bl(h+[0,q*.18,-.28],(.36,.16,.36),'mbn2',.5)]
    # legs: thigh, shin with the thin bone beside it, the long foot, toes of several bones, claws
    def leg(q,K,A_,T):
        h=np.array([-2.1,q*.95,6.05]); K,A_,T=[np.array(x,float) for x in(K,A_,T)]; lb=lambda a,b,w,e1=1.6,e2=1.5:[ln(sp([a,a+(b-a)*.12,a+(b-a)*.5+np.array([.08,0,0]),a+(b-a)*.88,b],17),np.interp(np.linspace(0,1,17),[0,.1,.25,.75,.9,1],[w*e1*.8,w*e1,w,w*.9,w*e2,w*e2*.8]),B,.8,16)]
        o=lb(h,K,.30)+[bl(h+[0,-q*.16,.10],(.34,.34,.34),B,.5),bl(K+[.10,0,.02],(.36,.30,.34),B,.6)]+lb(K+[-.05,0,-.1],A_,.24)+[ln([K+[-.22,q*.26,-.25],(K+A_)/2+[-.10,q*.28,0],A_+[-.02,q*.20,.1]],[.13,.075,.10],'mbn2',.45)]+[bl(A_,(.28,.28,.24),B,.5)]
        for s in(-1,0,1):
            a=s*.42; d=np.array([C(a),S(a),0]); m0=A_+np.array([.02,s*.16,-.10]); m1=T+np.array([0,s*.30,.22]); o+=[ln([m0,(m0+m1)/2,m1],[.16,.115,.17],B,.6)]; p=m1.copy()
            for u,(l,w) in enumerate(((.62,.17),(.50,.145),(.40,.125))): e=p+d*l+np.array([0,0,(-.02,-.05,-.04)[u]]); o+=[ln([p+d*.03,(p+e)/2,e-d*.03],[w,w*.74,w*.95],B,.5)]; p=e
            o.append(ln([p,p+d*.30+[0,0,.04],p+d*.62-np.array([0,0,.16])],[.14,.10,.015],'mbn2',.5))
        p=A_+[-.10,-q*.22,-.75]; o+=[ln([p,p+[-.30,-q*.06,-.22]],[.10,.07],B,.4),ln([p+[-.30,-q*.06,-.22],p+[-.52,-q*.06,-.46]],[.07,.012],'mbn2',.3)]; return o
    g+=leg(1,(-.55,1.25,3.95),(-1.75,1.35,1.85),(-.95,1.40,.16))+leg(-1,(-.10,-1.25,4.05),(-2.35,-1.35,2.05),(-2.15,-1.40,.16))
    # shoulder and the two small arms
    for q in(-1,1): s_=np.array([3.35,q*.85,6.95]); g+=[ln(sp([(1.9,q*1.05,8.35),(2.6,q*1.10,7.75),(3.35,q*.85,6.95)],9),np.linspace(.16,.24,9),B,.6),ln([s_,s_+[-.05,q*.15,-.55],s_+[.02,q*.18,-1.05]],[.19,.12,.16],B,.5),ln([s_+[.02,q*.18,-1.05],s_+[.72,q*.05,-1.22]],[.11,.10],B,.45),ln([s_+[.02,q*.26,-1.10],s_+[.70,q*.13,-1.30]],[.07,.07],'mbn2',.35)]+[x for d in(-1,1) for x in(ln([s_+[.72,q*.06+d*.06,-1.25],s_+[1.05,q*.06+d*.13,-1.36]],[.08,.07],B,.4),ln([s_+[1.05,q*.06+d*.13,-1.36],s_+[1.20,q*.06+d*.14,-1.44],s_+[1.26,q*.06+d*.14,-1.62]],[.065,.05,.01],'mbn2',.35))]
    g.append(ln(sp([(2.3,0,5.35),(3.2,0,6.0),(3.75,0,6.9)],9),[.10,.12,.14,.15,.16,.16,.16,.15,.12],'mbn2',.5))
    # the skull: beams with windows between them, sockets, fifteen teeth a side; she bends her head down
    O=np.array([7.05,0,11.75]); Hm=R_(0,.42,0); q3=lambda P:np.atleast_2d(np.array(P,float))@Hm.T+O; sk=lambda P,rr,k=B,ol=.75,m=12,n=13:(sweep(np.asarray(spl([tuple(x) for x in q3(P)],n)),np.interp(np.linspace(0,1,n),np.linspace(0,1,len(rr)),rr),m=m,side=(0,1,0)),k,None,ol)
    for q in(-1,1):
        g+=[sk([(-.75,q*.62,.72),(.2,q*.66,.86),(1.1,q*.50,.80),(2.2,q*.30,.55),(3.25,q*.20,.22),(3.62,q*.10,-.15)],[.22,.24,.20,.19,.20,.16]),sk([(-.72,q*.70,.66),(-.86,q*.80,-.1),(-.80,q*.78,-.95)],[.22,.18,.24]),sk([(-.70,q*.80,-.55),(.1,q*.84,-.52),(.95,q*.76,-.50)],[.17,.13,.17]),sk([(1.0,q*.72,-.52),(1.9,q*.62,-.50),(2.9,q*.46,-.46),(3.60,q*.16,-.30)],[.21,.25,.25,.20]),sk([(.72,q*.74,.74),(.88,q*.80,.1),(.96,q*.78,-.48)],[.15,.12,.17]),sk([(1.45,q*.56,.66),(1.75,q*.64,.1),(2.1,q*.62,-.45)],[.15,.12,.16]),sk([(-.15,q*.76,.72),(-.05,q*.84,.15),(.25,q*.84,-.46)],[.12,.10,.12])]
        g+=[bl(q3((.34,q*.66,.98))[0],(.34,.16,.13),B,.5,10,16,Hm),bl(q3((-.02,q*.30,.05))[0],(.55,.30,.55),'mbn2',.4,14,20,Hm)]
        for i in range(13):
            x=1.0+i*.205; y=np.interp(x,[1,1.9,2.9,3.6],[.74,.66,.50,.20]); L=(.34,.46)[i%2]*(1 if i<10 else .8); a,b=q3((x,q*y,-.62))[0],q3((x-.07,q*(y+.02),-.62-L))[0]; g.append((sweep(np.array([a,(a+b)/2+np.array([.02,0,0]),b]),[.085,.065,.008],[.07,.05,.008],10,side=(0,1,0)),'ivo',None,.4))
            if i<11: x=1.0+i*.215; y=np.interp(x,[1,1.9,2.9,3.4],[.62,.54,.38,.12]); z0=-1.45-.13*(x-1); a,b=q3((x,q*y,z0+.12))[0],q3((x-.05,q*y,z0+.12+L*.8))[0]; g.append((sweep(np.array([a,(a+b)/2,b]),[.075,.055,.008],[.06,.045,.008],10,side=(0,1,0)),'ivo',None,.35))
        g+=[sk([(-.84,q*.74,-1.0),(-.1,q*.72,-1.42),(.9,q*.64,-1.50),(2.0,q*.50,-1.64),(3.0,q*.32,-1.78),(3.42,q*.06,-1.74)],[.20,.30,.25,.20,.20,.20]),sk([(-.55,q*.72,-1.0),(.1,q*.70,-1.12),(.8,q*.64,-1.34)],[.12,.13,.10],'mbn2')]
    # steel that carries her
    if stand:
        st=lambda P,w:(sweep(np.array(P,float),w,m=12),'mst',None,.6)
        for i in(14,30,50): c=way[i]; g+=[st([(c[0],c[1],.62),(c[0],c[1],c[2]-.42)],.11),ring3((c[0],c[1],c[2]-.02),.50,.06,'x',26,'mst',.4),lathe([(.02,.58),(.50,.58),(.46,.72),(.16,.80),(.12,1.0),(.02,1.0)],'mst',(c[0],c[1],0),24,.5)]+[bolt((c[0]+.34*C(a),c[1]+.34*S(a),.74),.06,'steel') for a in(0,1.57,3.14,4.71)]
        g+=[st([(x,y,.6),(x,y,z)],.07) for x,y,z in((7.9,.0,9.95),)]+[lathe([(.02,.58),(.40,.58),(.36,.70),(.10,.78),(.02,.78)],'mst',(7.9,0,0),22,.5)]
    return g
def mbase():
    """the platform: planks, a brass edge, screws, the plate"""
    g=[bb((-.9,0,.24),(21.5,8.2,.48),'mbz',.06,.9)]+[bb((-.9,s*4.14,.30),(21.7,.10,.36),'mbr',.03,.4) for s in(-1,1)]+[bb((-.9+s*10.8,0,.30),(.10,8.3,.36),'mbr',.03,.4) for s in(-1,1)]+[bolt((x,-4.21,.30),.06,'steel') for x in np.arange(-11,10.,1.6)]
    return g
BUILD.update(doghouse=doghouse,doghouse0=lambda:doghouse(False),bowlx=bowlx,bowle=lambda:bowlx(False),ballx=ballx,toothx=toothx,eggx=eggx,eggc=lambda:eggx(1),stampx=stampx,padx=padx,bellx=bellx,mother=mother,mbase=mbase)
