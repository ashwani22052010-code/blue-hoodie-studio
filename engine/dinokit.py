"""Things of the film 'dino' (Our Dog Is Definitely NOT a Dinosaur): every board, nail, bone and screw is a part of its own, every part has a material (mats.py)."""
import math,random,numpy as np
from things import *
import things,tiles
from things import _pil,bx3
from vehicles import ring3,bolt,panel,loaf
from toon import sweep as sw0
from mats import *
from PIL import Image as PImg,ImageDraw,ImageFilter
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
    a=tiles.get('wood')[:360,:1024,2::-1].astype(float)/255; im=PImg.fromarray((np.clip(a*2*np.array([.82,.63,.40]),0,1)*255).astype('u1')); d=ImageDraw.Draw(im); f=F_(300); w=d.textlength('REX',font=f); d.text((512-w/2+6,-2),'REX',font=f,fill=(250,214,150)); d.text((512-w/2,-10),'REX',font=f,fill=(84,42,18)); return im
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
# ================================================================ second box: the sketches
S_2=('grn2','#3F8A5A','car')
for a in (('mvb','#2F62B0','car'),('mvw','#F4F1E8','car'),('mvr','#D23B34','car'),('dig','#F2B12C','worn'),('dig2','#DB9A1C','worn'),('digb','#33363F','cast'),('digs','#B9BDC6','steel'),('mud','#7A5636','plaster',1.5),('canm','#C9CDD4','steel',2.),('vcb','#F2F3F6','plastic'),('vcd','#2E3340','plastic'),('dck','#F6C92E','plastic'),('dck2','#F08A2C','plastic'),('drs','#B97A42','wood'),('drs2','#9A6030','wood'),('drk_','#5A3A20','wood'),('wik','#C79A5A','canvas',.6),('wik2','#9E7238','canvas',.6),('lbx','#C8362E','worn'),('pst','#8A6238','woodv'),('sfb','#C8503E','cloth'),('sfb2','#B24332','cloth'),('fom','#F6EBC8','plaster'),('crd','#C89A62','card'),('glsx','#BFE3F2','glass'),('blk2','#23242C','rubber'),('ylw','#F5C32C','paint'),('grn3','#3E8A58','paint'),('tnb','#8E6A3C','wood'),('ctn','#F2EFE6','cloth'),('orn','#EE7E2E','paint'),('pbr','#7FB0D8','velvet'),('pbr2','#F0F4F8','velvet')):
    new(a[0],a[1],a[2],a[3] if len(a)>3 else 1.)
def bitten(g,x0,zc,R,dep,up=1,teeth=.16,yk=0.):
    """somebody has taken a bite: everything in front of a hollow edge (x > ...) is pressed back to it, with the marks of teeth"""
    o=[]
    for a in g:
        G=np.array(a[0],float); z=G[...,2]; y=G[...,1]; e=x0-dep*np.sqrt(np.maximum(0,1-((z-zc)/R)**2)); e=np.where(z<zc-R if up else z>zc+R,99.,e)+teeth*(np.abs(np.sin(z*3.3+y*1.9))-.3); o.append((np.stack([np.minimum(G[...,0],e),y,z],-1),*a[1:])) if (G[...,0]<e+.0).any() else None
    return o
def _form(n,st=0,w=760,h=1040):
    im=PImg.new('RGB',(w,h),(250,245,230)); d=ImageDraw.Draw(im); ink=(52,42,74); f=F_(74); t='DOG LICENSE'; d.rectangle((0,0,w,118),fill=(47,107,102)); d.text((w/2-d.textlength(t,font=f)/2,8),t,font=f,fill=(252,240,205)); g=F_(42)
    for i,q in enumerate(('NAME','WHERE FROM','BREED','FOOD','TRICKS','BITES?','OTHER DOGS','SHOTS','SLEEPS WHERE','FAMILY')):
        y=150+i*76; d.text((74,y),q,font=g,fill=ink); d.line((350,y+54,w-130,y+54),fill=(170,160,170),width=3); d.rectangle((w-104,y+2,w-50,y+56),outline=ink,width=6)
        if i<n: d.line((w-98,y+26,w-80,y+50),fill=(210,48,44),width=11); d.line((w-80,y+50,w-38,y-14),fill=(210,48,44),width=11); a=('Rexington','a shop','Labrador...','dog food','ALL','never!','they look up','done','dog house','LOTS')[i]; d.text((360,y+2),a,font=F_(38),fill=(44,84,170))
    d.rectangle((6,6,w-7,h-7),outline=ink,width=6)
    if st: s=PImg.new('RGBA',(620,300),(0,0,0,0)); e=ImageDraw.Draw(s); e.rounded_rectangle((10,10,610,290),34,outline=(206,38,36,235),width=20); q=F_(230); e.text((310-e.textlength('DOG',font=q)/2,2),'DOG',font=q,fill=(206,38,36,235)); s=s.rotate(14,expand=True,resample=PImg.BICUBIC); im.paste(s,(70,520),s)
    return im
for i_ in range(11): TEX['fm%d'%i_]=(lambda i_:lambda:_pil(_form(i_)))(i_); COL['fm%d'%i_]='#FFFFFF'; BUILD['form%d'%i_]=(lambda i_:lambda:[lpic(1.9,2.6,'fm%d'%i_,(0,0,0),None,.02)])(i_)
TEX['fmd']=lambda:_pil(_form(10,1)); COL['fmd']='#FFFFFF'; BUILD['formd']=lambda:[lpic(1.9,2.6,'fmd',(0,0,0),None,.02)]
def clipb(k='fm10'): return lambda:[bb((0,.05,-.05),(2.15,.09,2.95),'dwd2',.03,.7),lpic(1.9,2.6,k,(0,-.02,-.12),None,.02),bb((0,-.05,1.26),(.95,.12,.28),'steel',.04,.5),ring3((0,-.05,1.46),.12,.03,'y',16,'steel',.3)]
BUILD.update({'clip%d'%i:clipb('fm%d'%i) for i in(0,8,9,10)},clipd=clipb('fmd'))
def _dial(w=900):
    im=PImg.new('RGB',(w,w),(250,246,234)); d=ImageDraw.Draw(im); ink=(38,32,54); f=F_(112)
    for i in range(60): a=i/60*TAU; L=64 if i%5==0 else 26; d.line((450+418*S(a),450-418*C(a),450+(418-L)*S(a),450-(418-L)*C(a)),fill=ink,width=16 if i%5==0 else 6)
    [d.text((450+292*S(i/12*TAU)-d.textlength(str(i),font=f)/2,450-292*C(i/12*TAU)-92),str(i),font=f,fill=ink) for i in range(1,13)]; d.text((450-d.textlength('CLOSES AT FIVE',font=F_(44))/2,560),'CLOSES AT FIVE',font=F_(44),fill=(196,48,42)); return im
TEX['dialx']=lambda:_pil(_dial()); COL['dialx']='#FFFFFF'
def clockb():
    """a round office clock in wood and brass, face to -y, radius 1"""
    a=np.linspace(0,TAU,57); D_=(np.stack([np.stack([np.cos(a[:-1])*r*.93,np.full(56,-.10-.001*i),np.sin(a[:-1])*r*.93],1) for i,r in enumerate((1.,.6,.2,.004))]),'dialx',np.stack([np.stack([.5+np.cos(a[:-1])*r*.5,.5+np.sin(a[:-1])*r*.5],1) for r in(1.,.6,.2,.004)]),0.); return [(sweep(np.array([[0,.12,0],[0,.0,0],[0,-.05,0]]),[1.06,1.06,1.0],m=56,side=(1,0,0),cap=(.05,.05)),'sth',None,1.),ring3((0,-.10,0),1.0,.085,'y',56,'sth',.8,10),ring3((0,-.15,0),.92,.028,'y',56,'stm',.2,8),D_]
BUILD['clockb']=clockb; BUILD['hndm']=lambda:[bb((0,0,.30),(.055,.03,.82),'blk2',.012,.3)]; BUILD['hndh']=lambda:[bb((0,0,.20),(.085,.03,.58),'blk2',.012,.3)]; BUILD['hnds']=lambda:[bb((0,0,.25),(.022,.02,.98),'mvr',.006,.0),bl((0,-.01,0),(.055,.03,.055),'mvr',.2)]
def clock_(at,h=16,m=50,s=0,k=1.15,face=0.,tick=1):
    """h:m:s (numbers, s may be f(q,t)); the second hand jumps"""
    from mathutils import Matrix as Mx
    def f(T,sh,u,q,t):
        ss=(s(q,t) if callable(s) else s+t); ss=math.floor(ss)+min(1.,(ss%1)*7)-1 if tick else ss; mm=(m(q) if callable(m) else m)+ss/60; hh=h+mm/60; M=Mx.Translation(at)@Mx.Rotation(face,4,'Z'); put=T.P.t.put; put('clockb',M,k); R=lambda a,y:M@Mx.Translation((0,y*k,0))@Mx.Rotation(a,4,'Y'); put('hndh',R(hh/12*TAU,-.13),k); put('hndm',R(mm/60*TAU,-.155),k); put('hnds',R(ss/60*TAU,-.18),k)
    return f
def _clabel():
    im=PImg.new('RGB',(2048,700),(206,52,46)); d=ImageDraw.Draw(im); d.rectangle((0,0,2048,70),fill=(246,200,70)); d.rectangle((0,630,2048,700),fill=(246,200,70)); f=F_(250); g=F_(96)
    for x in(512,1536): [d.text((x-d.textlength(w,font=F_(215))/2,y),w,font=F_(215),fill=(255,246,220)) for w,y in(('DOG',52),('FOOD',248))]; d.text((x-d.textlength('for 1 normal dog',font=F_(66))/2,512),'for 1 normal dog',font=F_(66),fill=(255,224,130)); 
    return im
TEX['clab']=lambda:_pil(_clabel()); COL['clab']='#FFFFFF'
def canx(open_=False):
    """a can, 3 wide and 4 high (make it as big as you like): ribs, rims, a label, the ring to pull"""
    a=np.linspace(0,TAU,65)[:-1]; zz=np.linspace(.35,3.65,6); G=np.stack([np.stack([np.sin(a)*1.52,-np.cos(a)*1.52,np.full(64,z)],1) for z in zz]); uv=np.stack([np.stack([(a/TAU+.25)%1.0001,np.full(64,(z-.35)/3.3)],1) for z in zz]); uv[...,0]=a/TAU+.25; g=[lathe([(.02,0),(1.42,0),(1.55,.05),(1.55,.16),(1.48,.24),(1.50,.32),(1.50,3.68),(1.48,3.76),(1.55,3.84),(1.55,3.95),(1.48,3.99),(1.40,3.90)]+([(1.40,.3),(.02,.3)] if open_ else [(.02,3.88)]),'canm',m=64,ol=1.),(G,'clab',uv,.0)]
    g+=[ring3((0,0,z),1.56,.05,'z',64,'canm',.3,8) for z in(.10,3.90)]
    if not open_: g+=[ring3((0,0,3.89),r,.025,'z',50,'canm',.15,6) for r in(1.2,.9)]+[ring3((.75,0,3.97),.26,.05,'z',24,'canm',.4,8),bl((.42,0,3.95),(.12,.12,.06),'canm',.3)]
    else: g+=[bl((0,0,3.3),(1.38,1.38,.35),'kib',.3,12,40)]+[bl((1.1*math.sqrt(q)*C(b),1.1*math.sqrt(q)*S(b),3.55+.1*(1-q)),(.2,.17,.12),('kib','mud')[int(b*9)%2],.25,8,12) for q,b in[(random.Random(i).random(),i*2.4) for i in range(26)]]
    return g
def vacx():
    """a robot that sweeps the floor; it is small and it is not afraid of anything. Front to +x"""
    g=[lathe([(.02,.10),(1.0,.10),(1.12,.20),(1.14,.42),(1.06,.58),(.90,.64),(.02,.66)],'vcb',m=52,ol=1.),(sweep(np.array([(1.17*C(a),1.17*S(a),.32) for a in np.linspace(-1.5,1.5,23)]),.10,.17,10,side=(0,0,1)),'vcd',None,.7),lathe([(.02,.66),(.50,.66),(.52,.74),(.46,.80),(.02,.82)],'vcd',m=40,ol=.6),ring3((0,0,.83),.20,.03,'z',28,'glsx',.2),bl((.70,0,.66),(.14,.24,.03),'vcd',.3)]+[bl((1.02,q*.36,.50),(.06,.10,.06),'lit',.2) for q in(-1,1)]+[bb((q*.55,0,.665),(.02,1.4,.012),'vcd',.004,0.) for q in(-1,)]
    for q in(-1,1): c=np.array([.78,q*.78,.08]); g+=[bl(c,(.10,.10,.05),'mvr',.2)]+[tb([c,c+np.array([.44*C(a),.44*S(a),-.03])],.018,'blk2',.1,5) for a in np.arange(3)*TAU/3+.4*q]+[(sweep(np.array([(0,q*.92,.18),(0,q*1.02,.18)]),.18,m=18,side=(1,0,0),cap=(.2,.2)),'rubber2',None,.4)]
    return g
def duckx(): return [bl((0,0,.62),(.86,.66,.58),'dck',1.,20,30),(sweep(np.array([(-.5,0,.7),(-.9,0,1.0),(-1.12,0,1.28)]),[.34,.22,.05],[.44,.26,.05],14,side=(0,0,1)),'dck',None,.7),bl((.46,0,1.42),(.50,.46,.46),'dck',.9,18,26),bl((.94,0,1.34),(.24,.24,.07),'dck2',.5),bl((.92,0,1.25),(.20,.20,.05),'dck2',.3)]+[bl((.80,q*.24,1.56),(.07,.08,.10),'blk2',.0) for q in(-1,1)]+[(sheet(np.array([[(-.45+.8*u,q*(.62+.10*S(3*u)),.50+.30*v*(1-u*.4)) for v in(-1,-.3,.4,1)] for u in np.linspace(0,1,6)]),.10),'dck',None,.6) for q in(-1,1)]
def digger(bow=0):
    """a small excavator, 9 long; front (the arm) to +x: tracks with every link, cab with glass, hoses, bolts"""
    g=[]
    for q in(-1,1):
        y=q*1.75; P=[(-2.3,.5),(-2.75,.95),(-2.3,1.45),(2.3,1.45),(2.75,.95),(2.3,.5)]; W_=[]; L=np.array([(x,z) for x,z in P]+[P[0]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]; n=36
        for i in range(n): s=d[-1]*i/n; j=min(5,np.searchsorted(d,s,side='right')-1); f=(s-d[j])/(d[j+1]-d[j]); c=L[j]+(L[j+1]-L[j])*f; t=L[j+1]-L[j]; an=math.atan2(t[1],t[0]); g.append(bb((c[0],y,c[1]),(.34,.95,.16),'rubber2',.03,.35,R_(0,-an,0)))
        g.append(bb((0,y,.97),(4.9,.72,.80),'digb',.2,.5)); g+=[(sweep(np.array([(x,y-.44,.72),(x,y+.44,.72)]),.26,m=20,side=(1,0,0),cap=(.1,.1)),'dig2',None,.45) for x in(-1.6,-.55,.55,1.6)]+[(sweep(np.array([(x,y-.50,.97),(x,y+.50,.97)]),.42,m=24,side=(1,0,0),cap=(.1,.1)),'dig',None,.5) for x in(-2.15,2.15)]+[bolt((x+.24*C(a),y+q*.53,.97+.24*S(a)),.05,'digs') for x in(-2.15,2.15) for a in np.arange(5)*TAU/5]
    g+=[bb((0,0,1.15),(2.6,2.9,.5),'digb',.08,.6),lathe([(.02,1.35),(1.1,1.35),(1.1,1.62),(.02,1.62)],'digb',m=40,ol=.5),bb((-.5,0,2.05),(4.4,3.5,.85),'dig',.14,1.),bb((-2.1,0,3.0),(1.5,3.4,1.3),'dig2',.25,.9)]+[bb((-2.87,-1.1+.36*i,3.0),(.05,.16,.85),'digb',.02,.2) for i in range(7)]+[rod([(-1.9,-1.1,3.6),(-1.9,-1.1,4.5)],.13,'digb'),rod([(-1.9,-1.1,4.5),(-2.1,-1.1,4.75)],.13,'digb')]
    cx,cy=.35,.75; g+=[bb((cx,cy,2.62),(2.1,1.75,.30),'dig',.06,.6),bb((cx,cy,5.55),(2.35,2.0,.24),'dig',.10,.9)]+[rod([(cx+a*.95,cy+b*.78,2.6),(cx+a*.85,cy+b*.74,5.5)],.085,'digb') for a in(-1,1) for b in(-1,1)]+[panel([(cx+.96,cy-.72,2.85),(cx+.96,cy+.72,2.85),(cx+.88,cy+.68,5.4),(cx+.88,cy-.68,5.4)],.03,'glassb',.1),bb((cx-.35,cy,3.2),(.8,1.0,.28),'blk2',.1,.5),bb((cx-.72,cy,3.9),(.22,1.0,1.2),'blk2',.08,.5),rod([(cx+.45,cy-.3,2.8),(cx+.35,cy-.3,3.7)],.05,'digs'),rod([(cx+.45,cy+.3,2.8),(cx+.35,cy+.3,3.7)],.05,'digs'),bl((cx+.35,cy-.3,3.75),(.10,.10,.10),'mvr',.3),bl((cx+.35,cy+.3,3.75),(.10,.10,.10),'blk2',.3)]+[bl((cx+1.0,cy+q*.72,5.72),(.10,.22,.16),'lit',.4) for q in(-1,1)]
    A0,A1,A2,A3=np.array([1.6,-.75,2.5]),np.array([3.3,-.75,5.9]),np.array([5.3,-.75,4.9]),np.array([5.6,-.75,2.6])
    def beam(a,b,w0,w1,k='dig'): d=b-a; L=np.linalg.norm(d); an=math.atan2(d[2],d[0]); return [(sweep(np.array([a,a+d*.02,(a+b)/2,b-d*.02,b]),[w0*.5,w0,max(w0,w1)*1.1,w1,w1*.5],[.22,.26,.26,.22,.18],16,side=(-S(an),0,C(an)),cap=(.1,.1),ex=5.) if 0 else np.asarray(sw0(np.array([a,a+d*.05,(a+b)/2,b-d*.05,b]),np.array([w0*.7,w0,max(w0,w1)*1.05,w1,w1*.7]),np.full(5,.26),m=24,side=(-S(an),0,C(an)),cap=(.2,.2),ex=5.)),k,None,.9)]
    g+=beam(A0,A1,.34,.36)+beam(A1+[-.3,0,.2],A2,.34,.26)+beam(A2+[-.35,0,.05],A3,.28,.20); [g.extend([(sweep(np.array([p+[0,-.42,0],p+[0,.42,0]]),.17,m=18,side=(1,0,0),cap=(.1,.1)),'digs',None,.5)]) for p in(A0,A1,A2,A3)]
    for a,b in((A0+[.5,0,.0],A0+(A1-A0)*.62+[.45,0,0]),(A1+(A0-A1)*.3+[.35,0,.35],A1+(A2-A1)*.5+[0,0,.5]),(A1+(A2-A1)*.55+[0,0,.45],A2+[.3,0,.45])): g+=[rod([a,a+(b-a)*.6],.13,'digb',.5),rod([a+(b-a)*.55,b],.075,'chrome',.4)]
    g+=[tb([A0+[-.2,.3,.2],A0+[.2,.34,1.9],A1+[-.2,.30,.2],A1+[.9,.30,.1],A2+[-.2,.30,.35]],.045,'blk2',.2,6)]
    n=9; an=np.linspace(-.3,2.7,n); pr=np.array([(A3[0]-.15+.85*C(a+2.0),A3[2]-.55+.72*S(a+2.0)) for a in an]); g+=[(sheet(np.stack([np.stack([pr[:,0],np.full(n,-.75+w),pr[:,1]],1) for w in(-.80,-.3,.3,.80)]),.10),'digs',None,.9)]+[(sheet(np.stack([np.stack([pr[:,0]*(1-k)+(A3[0]-.05)*k,np.full(n,-.75+q*.80),pr[:,1]*(1-k)+(A3[2]-.35)*k],1) for k in(0,.5,.98)]),.07),'digs',None,.7) for q in(-1,1)]+[(sweep(np.array([(pr[-1][0],-.75+w,pr[-1][1]),(pr[-1][0]+.28,-.75+w,pr[-1][1]+.04)]),[.10,.02],m=8),'digs',None,.4) for w in np.linspace(-.66,.66,5)]
    if bow: g+=bowx_((cx,cy,5.9),1.25)+[(sweep(np.array([(cx+.98,cy+q*.42+d*.10,4.95),(cx+1.12,cy+q*.42+d*.20,5.18),(cx+1.14,cy+q*.42+d*.34,5.36)]),[.035,.03,.008],m=6),'blk2',None,.2) for q in(-1,1) for d in(-1,0,1)]+[bl((cx+.98,cy+q*.42,4.72),(.06,.30,.28),'white',.5) for q in(-1,1)]+[bl((cx+1.03,cy+q*.42-.05,4.70),(.05,.16,.17),'blk2',.1) for q in(-1,1)]
    return g
def bowx_(c,k=1.,col='mvr'): c=np.array(c,float); return [(sweep(np.array([c,c+np.array([0,q*.35,.12])*k,c+np.array([0,q*.85,.18])*k,c+np.array([0,q*1.0,.0])*k]),np.array([.10,.22,.42,.30])*k,np.array([.07,.12,.17,.10])*k,18,side=(0,0,1)),col,None,.8) for q in(-1,1)]+[bl(c,np.array([.20,.20,.20])*k,col,.7)]+[(sheet(np.array([[c+np.array([.02*i,q*(.12+.20*u)+d*.13,-.15-.75*u])*k for d in(-1,0,1)] for i,u in enumerate(np.linspace(0,1,5))]),.05*k),col,None,.6) for q in(-1,1)]
def mailvan(bite=True):
    """a mail van, 9.6 long, front to +x: box body with rounded roof, sliding door, lamps, plate, mail bags inside"""
    B_=lambda c,s,k,b=.06,ol=.7:(bx3(c,s,b),k,None,ol); g=[]; L0,L1,W,H=-4.9,2.2,4.3,6.3; z0=1.5
    box_=[B_((-1.35,0,z0+.15),(7.1,W-.2,.30),'iron2',.05,.5)]
    for s in(-1,1):
        box_+=[(sheet(np.stack([np.stack([np.linspace(L0,L1,70),np.full(70,s*(W/2-dy)),np.full(70,z)],1) for z,dy in [(z0+.2*i,.0) for i in range(20)]+[(z0+4.0,.0),(z0+4.5,.10),(z0+4.78,.42)]]),.12),'mvb',None,1.),(sheet(np.stack([np.stack([np.linspace(L0+.02,L1,40),np.full(40,s*(W/2+.03)),np.full(40,z)],1) for z in(z0+1.05,z0+1.55)]),.05),'mvw',None,.2)]
        box_+=[B_((x,s*(W/2+.05),z0+2.9),(.07,.05,3.2),'mvb',.01,.35) for x in(-2.6,.1)]+[B_((.9,s*(W/2+.06),z0+2.15),(.50,.08,.12),'chrome',.03,.35),B_((-1.25,s*(W/2+.05),z0+4.05),(2.6,.06,.08),'chrome',.02,.2)]
        p=page(2.6,1.5,'mailt','mvb',0,(0,0,0),th=.02); A_=np.asarray(p[0]); A_=A_ if s<0 else A_@rot(0,0,PI).T; box_.append((A_+np.array([-1.25,s*(W/2+.07),z0+2.9]),*p[1:]))
    box_+=[(sheet(np.stack([np.stack([np.linspace(L0,L1,70),np.full(70,y),np.full(70,z0+4.80+.16*C(y/W*PI))],1) for y in np.linspace(-W/2+.40,W/2-.40,7)]),.12),'mvb',None,1.),B_((L0+.03,0,z0+(1.0 if bite else 2.35)),(.14,W-.15,2.0 if bite else 4.6),'mvb',.05,.9),B_((L0-.06,0,z0+(1.0 if bite else 2.35)),(.05,.06,1.8 if bite else 4.3),'iron2',.01,.2)]+[B_((L0-.07,s*.55,z0+(1.2 if bite else 2.3)),(.08,.10,.55),'chrome',.03,.35) for s in(-1,1)]+[B_((L0-.05,s*1.6,z0+.75),(.08,.36,.62),'redl',.04,.4) for s in(-1,1)]
    box_=[a for a in box_ if a]
    if bite: box_=[(np.asarray(G)*np.array([-1,1,1]),*r) for G,*r in box_]; box_=bitten(box_,5.0,z0+4.4,2.7,3.0,teeth=.42); box_=[(np.asarray(G)*np.array([-1,1,1]),*r) for G,*r in box_]; r_=random.Random(2); g+=[bb((-2.2+r_.uniform(-1.6,2.2),r_.uniform(-1.2,1.2),z0+.75+.5*(i//5)),(.9,.7,.6),('crd','ctn')[i%3==0],.05,.5,R_(0,0,r_.uniform(-.6,.6))) for i in range(13)]
    g+=box_
    # the front: a short nose, screen, grille, lamps with glass
    N_=[(2.0,z0),(4.5,z0),(4.72,z0+.35),(4.72,z0+1.25),(4.5,z0+1.75),(3.75,z0+2.05),(2.95,z0+4.35),(2.2,z0+4.85)]; X_=np.array(N_)
    for s in(-1,1): P=np.array([(2.1,z0),(4.5,z0),(4.66,z0+.4),(4.64,z0+1.3),(4.4,z0+1.75),(3.72,z0+2.05)]); g+=[(sheet(np.stack([np.stack([P[:,0],np.full(6,s*(W/2-.04)),np.full(6,z0)],1),np.stack([P[:,0],np.full(6,s*(W/2-.02)),(P[:,1]*0+np.array([z0+1.0,z0+1.0,z0+1.0,z0+1.0,z0+1.0,z0+1.0]))],1),np.stack([P[:,0],np.full(6,s*(W/2-.06)),np.array([z0+2.05,z0+1.8,z0+1.5,z0+1.35,z0+1.75,z0+2.05])],1)]),.12),'mvb',None,.9),rod([(3.75,s*(W/2-.15),z0+2.0),(2.95,s*(W/2-.30),z0+4.4)],.11,'mvb',.6),rod([(2.2,s*(W/2-.08),z0+2.0),(2.2,s*(W/2-.2),z0+4.6)],.13,'mvb',.6),panel([(3.70,s*(W/2-.10),z0+2.12),(2.32,s*(W/2-.06),z0+2.12),(2.32,s*(W/2-.20),z0+4.35),(2.98,s*(W/2-.26),z0+4.35)],.03,'glassb',.15),B_((2.95,s*(W/2+.01),z0+1.05),(1.3,.06,1.6),'mvb',.04,.35),B_((2.55,s*(W/2+.07),z0+1.55),(.36,.07,.10),'chrome',.02,.3),rod([(3.5,s*(W/2-.05),z0+2.3),(3.7,s*(W/2+.55),z0+2.6)],.05,'chrome',.3),B_((3.72,s*(W/2+.62),z0+2.95),(.14,.40,.80),'mvb',.06,.6)]
    yy=np.linspace(-W/2+.06,W/2-.06,9); g+=[(sheet(np.stack([np.stack([np.full(9,x),yy,np.full(9,z)],1) for x,z in((3.75,z0+2.05),(4.3,z0+1.92),(4.58,z0+1.65),(4.72,z0+1.2),(4.72,z0+.4),(4.5,z0))]),.12),'mvb',None,1.),(sheet(np.stack([np.stack([np.full(9,x),yy*.94,np.full(9,z)],1) for x,z in((2.96,z0+4.35),(2.6,z0+4.78),(2.1,z0+4.9))]),.12),'mvb',None,.8),panel([(3.72,-W/2+.22,z0+2.12),(3.72,W/2-.22,z0+2.12),(2.99,W/2-.36,z0+4.30),(2.99,-W/2+.36,z0+4.30)],.03,'glassb',.15)]+[rod([(3.74,y,z0+2.15),(3.4,y+.75,z0+3.3)],.03,'blk2',.15) for y in(-1.3,.3)]+[B_((4.79,0,z0+.98-.20*i),(.06,1.7,.09),'chrome',.02,.25) for i in range(4)]+[z for s in(-1,1) for z in((sweep(np.array([[4.66,s*1.45,z0+1.0],[4.86,s*1.45,z0+1.0]]),[.40,.37],m=28,side=(0,1,0),cap=(.2,.3)),'glow',None,.5),ring3((4.84,s*1.45,z0+1.0),.40,.06,'x'),(sweep(np.array([[4.70,s*1.45,z0+.38],[4.82,s*1.45,z0+.38]]),.13,m=14,side=(0,1,0),cap=(.3,.3)),'amber',None,.3))]+[B_((4.86,0,z0-.12),(.30,W+.1,.42),'chrome',.08,.8),B_((L0-.12,0,z0-.12),(.28,W+.1,.40),'chrome',.08,.8)]
    for x in(-3.2,3.3):
        for s in(-1,1): g+=move(tyre2(1.1,.62),None,(x,s*(W/2-.20),1.1)); g.append((sweep(np.array([(x+1.32*C(a),s*(W/2+.03),1.1+1.32*S(a)) for a in np.linspace(.12,PI-.12,13)]),.09,m=8,side=(0,1,0)),'iron2',None,.4))
    return g
from vehicles import tyre2
def _mailt():
    im=PImg.new('RGB',(780,450),(47,98,176)); d=ImageDraw.Draw(im); d.rounded_rectangle((30,120,330,330),20,fill=(252,248,238)); d.line((34,128,180,240,326,128),fill=(210,59,52),width=18,joint='curve'); f=F_(190); d.text((368,104),'MAIL',font=f,fill=(252,248,238)); return im
TEX['mailt']=lambda:_pil(_mailt()); COL['mailt']='#FFFFFF'
def dresser(open_=1):
    """a chest of drawers, 5 wide, 5.4 high, front to -y; the second drawer is full of socks"""
    g=[bb((0,0,2.75),(5.0,2.3,4.7),'drs',.08,1.),bb((0,-.05,5.22),(5.5,2.7,.26),'drs2',.10,.9),bb((0,0,.38),(5.1,2.4,.34),'drs2',.05,.6)]+[lathe([(.02,0),(.16,0),(.22,.12),(.14,.26),(.02,.26)],'drk_',(x,y,0),16,.5) for x in(-2.1,2.1) for y in(-.9,.9)]
    for j,z in enumerate((1.15,2.35,3.55,4.6)):
        h=(1.05,1.05,1.05,.80)[j]; o=1.45 if open_ and j==2 else 0.
        if o: g+=[bb((0,-1.15-o/2+.1,z-h/2+.10),(4.4,o+.2,.10),'drk_',.02,.4)]+[bb((q*2.22,-1.15-o/2+.1,z-.05),(.12,o+.2,h-.15),'drs2',.02,.5) for q in(-1,1)]
        g+=[bb((0,-1.20-o,z),(4.6,.16,h),'drs2',.06,.7),bb((0,-1.29-o,z),(4.1,.06,h-.34),'drs',.05,.35)]+[z_ for q in(-1,1) for z_ in(lathe([(.02,0),(.09,0),(.07,.10),(.15,.18),(.13,.27),(.02,.30)],'stm',(0,0,0),18,.4),)]; 
        for k in(-1,-2): a=g[k]; g[k]=(np.asarray(a[0])@R_(PI/2,0,0).T+np.array([(1.2 if k==-1 else -1.2),-1.31-o,z]),*a[1:])
        if o:
            r=random.Random(5); ck=('mvr','ctn','teal2','ylw','mvb','pink','grn3')
            for i in range(26): x,y=r.uniform(-1.9,1.9),r.uniform(-1.3-o+.45,-1.5); a=r.uniform(0,TAU); k=ck[i%7]; P=np.array([(x,y,z-.10+.16*(i%3)),(x+.32*C(a),y+.20*S(a),z+.12+.14*(i%3)),(x+.62*C(a+.5),y+.26*S(a+.5),z+.08+.12*(i%3))]); g.append((sweep(P,[.17,.19,.13],[.11,.13,.09],14),k,None,.55)); g.append((sweep(np.array([P[1]-[.03,0,0],P[1]+[.03,0,0]]),.195,.135,14),'ctn',None,.1)) if i%2 else None
    return [x for x in g if x]
def rockb(n=11):
    """a wicker basket on a stand with round stones, and the sign"""
    g=[lathe([(.02,2.5),(1.25,2.5),(1.55,3.5),(1.45,3.5),(1.15,2.62),(.02,2.62)],'wik',m=40,ol=.9)]+[(sweep(np.array([((1.30+.075*i+.03*S(a*12+PI*(i%2)))*C(a),(1.30+.075*i+.03*S(a*12+PI*(i%2)))*S(a),2.62+.25*i) for a in np.linspace(0,TAU,61)]),.085,m=7,cap=(0,0)),('wik','wik2')[i%2],None,.25) for i in range(4)]+[ring3((0,0,3.55),1.55,.12,'z',44,'wik2',.6),bb((0,0,2.38),(3.0,3.0,.2),'dwd',.06,.7)]+[rod([(x*1.2,y*1.2,0),(x*1.1,y*1.1,2.3)],.11,'dwd2') for x in(-1,1) for y in(-1,1)]+[bb((0,0,.8),(2.3,.14,.14),'dwd2',.03,.4),bb((0,0,.8),(.14,2.3,.14),'dwd2',.03,.4)]
    r=random.Random(1)
    for i in range(n): a=i*2.4; q=.95*math.sqrt((i+.3)/n); s=.42+.10*r.random(); g.append(bl((q*C(a),q*S(a),3.62+.30*(1-q)),(s,s*.9,s*.85),('egs','dhs2','ivo2')[i%3] if i else 'dhs',.6,14,20,R_(r.uniform(-.5,.5),r.uniform(-.5,.5),0)))
    g+=[rod([(-.8,1.3,2.4),(-.8,1.45,6.3)],.06,'dwd2'),rod([(.8,1.3,2.4),(.8,1.45,6.3)],.06,'dwd2'),bb((0,1.35,6.1),(2.9,.10,1.6),'dwd3',.04,.7),lpic(2.65,1.38,'rksg',(0,1.28,6.1),None,.01)]; return g
def _rk():
    im=PImg.new('RGB',(840,440),(250,240,206)); d=ImageDraw.Draw(im); f=F_(200); d.text((420-d.textlength('ROCKS',font=f)/2,-10),'ROCKS',font=f,fill=(60,44,70)); g=F_(140); d.text((110,220),'$5',font=g,fill=(60,44,70)); d.line((90,330,300,290),fill=(206,40,38),width=18); d.text((380,206),'HALF\nPRICE!' if 0 else '½ PRICE' if 0 else '$2.50',font=F_(150),fill=(206,40,38)); return im
TEX['rksg']=lambda:_pil(_rk()); COL['rksg']='#FFFFFF'
def mailb():
    """a letter box on its post, torn out with a lump of earth, and a piece of fence still on it"""
    return [bb((0,0,1.9),(.34,.34,3.8),'pst',.05,.7),lathe([(.02,-.9),(.45,-.7),(.62,-.2),(.45,.25),(.02,.35)],'mud',m=18,ol=.7)]+[(sweep(np.array([(-.95,0,4.2),(-.90,0,4.2),(.90,0,4.2),(.95,0,4.2)]),[.50,.55,.55,.50],[.50,.55,.55,.50],30,side=(0,1,0),cap=(.05,.05)),'lbx',None,1.),bb((0,0,3.86),(1.9,1.1,.5),'lbx',.05,.6),bb((.98,0,4.1),(.06,.8,.75),'dhr2',.03,.5),bb((1.04,0,4.35),(.08,.24,.08),'chrome',.02,.3),rod([(.2,-.58,4.2),(.2,-.64,5.0)],.04,'ylw',.3),bb((.34,-.64,4.86),(.36,.06,.26),'ylw',.02,.4)]+[tb([(0,0,-.5),(q*.5,.2*q,-1.1),(q*.7,.3*q,-1.5)],[.09,.06,.02],'dwd2',.3,7) for q in(-1,1)]
def sofax(): 
    g=[bb((0,0,1.35),(7.,3.0,1.1),'sfb',.25,1.),bb((0,1.2,2.9),(7.,.9,2.6),'sfb',.35,1.)]+[bb((q*3.5,-.1,2.1),(.95,3.0,2.2),'sfb2',.35,1.) for q in(-1,1)]+[bb((q*1.5,-.25,2.15),(2.9,2.6,.65),'sfb2',.22,.8) for q in(-1,1)]+[lathe([(.02,0),(.14,0),(.2,.5),(.02,.6)],'drk_',(x,y,.2),14,.5) for x in(-3.,3.) for y in(-1.1,1.1)]+[bl((x,.70,z),(.09,.05,.09),'dhr2',.3) for x in(-2.4,-1.2,0,1.2,2.4) for z in(3.0,3.7)]
    return bitten(g,2.7,3.0,3.0,2.6)+[bl((2.7-2.6*math.sqrt(max(0,1-((z-3.)/3.)**2))+.12,y,z),(.26,.34,.28),'fom',.4) for i,(y,z) in enumerate(((-1.0,1.3),(-.5,1.55),(.1,1.3),(.5,1.7),(.9,2.3),(1.1,2.9),(1.2,3.5),(.2,1.0),(-.9,.95)))]
def skiffb(): from_=BUILD.get('skiff') or vehicles.skiff; g=from_(); return bitten(g,1.2,1.0,4.,1.8,teeth=.22)
import vehicles
BUILD.update(canx=canx,cano=lambda:canx(True),vacx=vacx,duckx=duckx,digger=digger,diggb=lambda:digger(1),mailvan=mailvan,mailvang=lambda:mailvan(False),dresser=dresser,rockb=rockb,mailb=mailb,sofax=sofax,skiffb=skiffb)
# ================================================================ third box
for a in (('brk1','#7A5636','woodv',1.3),('lfa','#4C9A44','velvet',1.2),('lfb','#64B453','velvet',1.2),('lfc','#3B8040','velvet',1.2),('trk','#B8342C','car'),('trk2','#8E2620','car'),('cgb','#3C4250','cast'),('cgy','#F2B92E','worn'),('brs1','#3F7FD0','velvet',.4),('brs2','#E2504A','velvet',.4),('brs3','#F4F1E8','velvet',.4),('pdw','#F4EFE2','paint'),('pdb','#2F6FB8','paint'),('arm','#B4BBC6','steel',1.3),('arm2','#8E96A4','steel',1.3),('plm','#C8342E','velvet',.4),('vsa','#F2F0E8','marble'),('vsb','#2F5FA8','paint'),('mfur','#8A5632','velvet',.8),('mfur2','#6E4226','velvet',.8),('mskn','#A87A5A','leather'),('tsk','#F2E8CC','bone',1.4),('brz','#6A5638','worn'),('brz2','#8A7048','cast'),('tlg','#2E3A3E','cast'),('mat_','#E9EEF6','cloth'),('bln','#3F74C8','cloth'),('bln2','#F2F4F8','cloth'),('crb','#C89A62','card'),('cgrn','#6FA84A','card'),('gldm','#D8A83C','gold'),('rbn','#D8362E','velvet',.5)):
    new(a[0],a[1],a[2],a[3] if len(a)>3 else 1.)
def leaves_(c,R,r,n=16,m=70):
    """a crown: clumps, then single leaves that stick out"""
    g=[]; c=np.array(c,float); R=np.array(R,float)
    for i in range(n): a=i*2.4; z=1-2*(i+.5)/n; q=math.sqrt(1-z*z); p=c+R*np.array([q*C(a),q*S(a),z])*.62; s=R.mean()*(.46+.12*r.random()); g.append(bl(p,(s,s,s*.85),('lfa','lfb','lfc')[2 if z<-.25 else r.randrange(2)],.7,14,20))
    for i in range(m):
        a=r.uniform(0,TAU); z=r.uniform(-.7,1); q=math.sqrt(1-z*z); d=np.array([q*C(a),q*S(a),z]); p=c+R*d*1.02; u=np.cross(d,[.3,.2,1]); u/=np.linalg.norm(u); L=.42+.25*r.random(); g.append((sheet(np.array([[p+u*x*L+np.cross(d,u)*y*w_*L+d*.05*(1-abs(2*x-1)) for y in(-1,0,1)] for x,w_ in((0,.03),(.35,.26),(.7,.20),(1,.02))]),.03),('lfb','lfa','lfc')[i%3],None,.3))
    return g
def thtree(house=1):
    """a whole tree, torn out: roots with earth, trunk, boughs, crown, and in it the house: boards, roof, ladder, a window, a lantern. Grip at the trunk (0,0,0); roots at z=-4.4, top at 9.5"""
    r=random.Random(7); g=[tb([(0,0,-3.6),(.10,0,-1.5),(-.08,0,1.),(.10,.1,3.4)],[.78,.58,.52,.48],'brk1',1.,18)]
    for a in np.arange(7)*TAU/7: d=np.array([C(a),S(a),0]); g.append(tb([d*.3+[0,0,-3.3],d*1.0+[0,0,-3.9],d*1.9+[0,0,-4.3+.3*S(a*3)],d*2.6+[0,0,-4.9+.4*S(a*2)]],[.34,.24,.13,.03],'brk1',.6,10))
    g+=[bl((.75*C(a)*q,.75*S(a)*q,-3.95+z),(.55,.5,.42),'mud',.6,10,16) for a,q,z in((0,1,0),(1.3,1.1,.1),(2.5,1,-.1),(3.8,1.2,.05),(5.1,1,0),(.6,.2,-.35))]
    B_=[((.1,.1,3.2),(-1.6,-.4,4.9),(-3.0,-.8,6.0)),((.1,.1,3.2),(1.5,.5,4.7),(3.0,.9,5.6)),((.1,.1,3.4),(.2,1.4,5.2),(.3,2.4,6.4)),((.1,.1,3.4),(.1,-.2,5.4),(.2,-.1,7.2))]; g+=[tb(list(p),[.42,.28,.12],'brk1',.7,12) for p in B_]
    for c,R in(((-3.1,-.3,6.6),(1.9,1.8,1.5)),((3.1,.9,6.4),(1.9,1.8,1.5)),((.3,2.3,7.4),(2.1,1.7,1.6)),((.2,.2,8.6),(2.2,2.0,1.4))): g+=leaves_(c,R,r,12,34)
    if house:
        o=np.array([.1,-1.25,4.3]); g+=[bb(o+[0,-.35+.52*i-.4,0],(3.6,.50,.14),('dwd','dwd3')[i%2],.03,.45,R_(0,0,r.uniform(-.01,.01))) for i in range(6)]+[bb(o+[q*1.5,.2,-.28],(.20,3.1,.34),'dwd2',.03,.5) for q in(-1,1)]
        for i in range(6):
            z=.30+.42*i; g+=[bb(o+[q*1.5,.55,z],(.12,2.1,.39),('dwd','dwd3','dwd2')[(i+(q>0))%3],.03,.4) for q in(-1,1)]; g+=[bb(o+[0,1.6,z],(3.1,.12,.39),'dwd',.03,.4)]
            if i<2: g.append(bb(o+[0,-.5,z],(3.1,.12,.39),('dwd3','dwd')[i%2],.03,.4))
        g+=[bb(o+[q*1.5,-.5,1.45],(.18,.18,2.6),'dwd2',.03,.5) for q in(-1,1)]+[bb(o+[q*.95,.45,3.15],(2.3,2.9,.14),'dhs' if 0 else 'cgrn' if 0 else 'dhr',.03,.7,R_(0,q*.52,0)) for q in(-1,1)]+[bb(o+[q*(.25+.55*k),-1.02,3.15+.33-.32*k],(.42,.10,.20),'dhw',.02,.35,R_(0,q*.52,0)) for q in(-1,1) for k in range(4)]+[bb(o+[0,-.58,1.02],(3.3,.30,.12),'dhw',.03,.5)]
        g+=[z_ for z_ in [lathe([(.02,0),(.14,0),(.16,.05),(.13,.30),(.02,.32)],'lampy',tuple(o+[1.2,-.85,1.9]),16,.4),lathe([(.02,.32),(.17,.32),(.06,.45),(.02,.46)],'iron2',tuple(o+[1.2,-.85,1.9]),14,.4)]]+[rod([tuple(o+[1.2,-.85,2.3]),tuple(o+[1.2,-.85,2.75])],.02,'iron2',.1,5)]
        L0_=o+np.array([-1.2,-1.0,-.1]); g+=[rod([tuple(L0_+[q*.34,0,0]),tuple(L0_+[q*.34,-.35,-3.2])],.06,'dwd2',.4) for q in(-1,1)]+[rod([tuple(L0_+[-.34,-.035*k-.03,-.32*k-.2]),tuple(L0_+[.34,-.035*k-.03,-.32*k-.2])],.05,'dwd3',.3) for k in range(10)]
    return g
def cagetr():
    """the truck of the museum with the big cage, 30 long, front to +x; the floor of the cage at z=3, inside x -14..5, y -4.4..4.4, 15 high; the back is a door of its own (cagedr)"""
    B_=lambda c,s,k,b=.06,ol=.7:(bx3(c,s,b),k,None,ol); g=[B_((-4.5,0,2.55),(20.6,9.4,.9),'cgb',.08,1.),B_((-4.5,0,3.08),(20.2,9.0,.16),'dwd2',.03,.4),B_((-1,0,1.85),(27,2.6,.6),'iron2',.06,.7)]+[B_((-4.5,q*4.72,2.55),(20.6,.10,.42),'cgy',.02,.4) for q in(-1,1)]+[B_((-13.9+1.35*i,q*4.79,2.55),(.62,.05,.40),'blk2',.01,.0,) for i in range(15) for q in(-1,1)]
    H=15.; xs=np.linspace(-14.4,5.4,16)
    for q in(-1,1): g+=[rod([(x,q*4.45,3.1),(x,q*4.45,3.1+H)],.15,'cgb',.8,12) for x in xs]+[B_((-4.5,q*4.45,3.1+z),(20.3,.36,.42),'cgb',.06,.8) for z in(.2,H/2,H)]+[bolt((x,q*4.66,3.1+z),.09,'steel') for x in xs[::3] for z in(.2,H/2,H)]
    g+=[rod([(5.4,y,3.1),(5.4,y,3.1+H)],.15,'cgb',.8,12) for y in np.linspace(-4.45,4.45,8)]+[B_((5.4,0,3.1+z),(.36,9.2,.42),'cgb',.06,.8) for z in(.2,H/2,H)]+[rod([(x,-4.45,3.1+H),(x,4.45,3.1+H)],.13,'cgb',.7,10) for x in xs]+[B_((-14.4,0,3.1+H),(.36,9.2,.42),'cgb',.06,.8)]
    g+=[B_((-1.,-4.72,3.1+H*.5+2.3),(9.4,.14,2.9),'pdw',.05,.8),lpic(9.0,2.5,'cgsg',(-1.,-4.81,3.1+H*.5+2.3),None,.01)]
    # the cab
    X=6.6; g+=[loaf([(X,2.1),(X+5.9,2.1),(X+6.3,2.6),(X+6.3,4.6),(X+5.8,5.2),(X+4.9,5.5),(X+3.6,8.8),(X+3.0,9.2),(X+.5,9.2),(X,8.7)],4.2,'trk',.30,1.2,.015,3.)]
    for q in(-1,1):
        y=q*4.2; w=lambda z:q*(4.2*(1-.015*max(0,z-3))+.03); g+=[(sheet(np.array([[(X+.9,w(6.),5.9),(X+2.6,w(6.),5.9),(X+4.35,w(6.),5.9)],[(X+.9,w(7.2),7.2),(X+2.4,w(7.2),7.2),(X+3.85,w(7.2),7.2)],[(X+.9,w(8.4),8.4),(X+2.2,w(8.4),8.4),(X+3.35,w(8.4),8.4)]]),.03),'glassb',None,.5),tb([(X+.7,w(5.6),8.6),(X+.7,w(5.6),3.0),(X+4.3,w(5.6),3.0),(X+4.5,w(5.6),5.7)],.035,'blk2',.1,6),B_((X+1.2,y*1.012,5.1),(.62,.12,.16),'chrome',.04,.4),B_((X+2.6,y*1.02,2.0),(2.4,.5,.16),'chrome',.03,.5),rod([(X+4.6,y,6.2),(X+5.0,y*1.16,6.6)],.06,'chrome',.3),B_((X+5.0,y*1.22,7.3),(.22,.62,1.5),'trk2',.08,.7)]
    yy=np.linspace(-3.6,3.6,7); g+=[(sheet(np.stack([np.stack([np.full(7,X+5.02-.0),yy,np.full(7,5.75)],1),np.stack([np.full(7,X+4.42),yy*.985,np.full(7,7.2)],1),np.stack([np.full(7,X+3.78),yy*.97,np.full(7,8.6)],1)]),.04),'glassb',None,.5)]+[rod([(X+5.1,y,5.85),(X+4.5,y+1.5,7.5)],.05,'blk2',.2) for y in(-2.6,.4)]
    g+=[B_((X+6.36,0,3.75),(.14,4.4,1.5),'blk2',.05,.6)]+[B_((X+6.46,0,3.2+.28*i),(.08,4.2,.12),'chrome',.03,.3) for i in range(5)]+[z for q in(-1,1) for z in((sweep(np.array([[X+6.3,q*3.1,3.8],[X+6.52,q*3.1,3.8]]),[.62,.58],m=30,side=(0,1,0),cap=(.2,.3)),'glow',None,.6),ring3((X+6.5,q*3.1,3.8),.62,.09,'x',30,'chrome',.5),bl((X+6.45,q*3.1,2.95),(.10,.30,.14),'amber',.4))]+[B_((X+6.5,0,2.3),(.5,8.7,.7),'chrome',.14,1.)]+[lathe([(.02,0),(.26,0),(.30,.10),(.24,.45),(.02,.50)],'amber',(X+1.4,q*2.6,9.15),20,.5) for q in(-1,0,1)]+[rod([(X+.1,q*3.5,2.6),(X-.25,q*3.5,3.2),(X-.25,q*3.5,10.5)],.20,'chrome',.5) for q in(-1,1)]
    for x in(-11.4,-8.6,10.6):
        for q in(-1,1): g+=move(tyre2(1.42,.95),None,(x,q*3.75,1.42)); g+=[(sweep(np.array([(x+1.7*C(a),q*3.9,1.42+1.7*S(a)) for a in np.linspace(.15,PI-.15,11)]),.09,.62,8,side=(0,1,0)),'iron2',None,.5)] if x<0 else []
    return g
def cagedr(): return [bb((0,y,7.5),(.30,.30,15.),'cgb',.08,.8) for y in np.linspace(-4.3,4.3,7)]+[bb((0,0,z),(.36,9.0,.5),'cgb',.06,.9) for z in(.3,7.5,14.7)]+[bb((-.24,1.6,7.5),(.35,1.3,1.5),'gldm',.1,.9),ring3((-.24,1.6,8.5),.45,.12,'x',20,'steel',.5),bl((-.44,1.6,7.4),(.05,.14,.14),'blk2',.1)]
def _sgn(t,w,h,bg,fg,s=.7):
    im=PImg.new('RGB',(w,h),bg); d=ImageDraw.Draw(im); f=F_(int(h*s)); 
    while d.textlength(t,font=f)>w*.92: f=F_(f.size-4)
    b=d.textbbox((0,0),t,font=f); d.text((w/2-(b[0]+b[2])/2,h/2-(b[1]+b[3])/2),t,font=f,fill=fg); d.rectangle((6,6,w-7,h-7),outline=fg,width=8); return im
def sgn(k,t,w,h,bg,fg,s=.7): TEX[k]=lambda:_pil(_sgn(t,w,h,bg,fg,s)); COL[k]='#FFFFFF'
sgn('cgsg','DINOSAUR',1080,300,(246,240,226),(200,44,40)); sgn('pd1','1',300,360,(246,240,226),(214,160,40),.8); sgn('pd2','2',300,360,(246,240,226),(120,130,150),.8); sgn('pd3','3',300,360,(246,240,226),(170,100,60),.8); sgn('wshs','CAR WASH',1100,240,(47,98,176),(255,244,210),.72)
def podium():
    """winners' steps, made of boards; the middle is 3 high"""
    g=[]
    for x,h,k in((0,3.0,'pd1'),(-3.1,2.0,'pd2'),(3.1,1.4,'pd3')):
        n=int(h/.5); g+=[bb((x,0,.25+h/n*i),(3.0,3.0,h/n-.03),('pdb','pdw')[i%2],.04,.5) for i in range(n)]+[bb((x,0,h+.06),(3.12,3.2,.16),'dwd',.05,.8),bb((x,-1.56,h/2+.05),(1.3,.08,min(1.5,h-.25)),'dwd3',.04,.5),lpic(1.05,min(1.26,h-.45),k,(x,-1.62,h/2+.05),None,.01)]+[nail((x+q*1.3,-1.52,.3+h/n*i)) for q in(-1,1) for i in range(n)]
    return g
def brushx(k='brs1'):
    """a standing brush of the car wash, 9 high: 18 rows of bristles that are all a little different"""
    r=random.Random(3); g=[rod([(0,0,0),(0,0,9.4)],.22,'steel',.5)]
    for j in range(15):
        z=.5+.58*j; n=26; a=np.linspace(0,TAU,2*n,endpoint=False)+j*.35; rr=np.where(np.arange(2*n)%2==0,1.75,1.05)*(1+.05*np.sin(j*2.1+a*3)); ck=(k,'brs3' if j%5==2 else k)[1]; L=[]
        for dz,f in((-.30,.15),(-.22,1.),(.06,1.06),(.28,.95),(.34,.15)): L.append(np.stack([rr*f*np.cos(a),rr*f*np.sin(a),np.full(2*n,z+dz)-.16*f*(rr>1.4)],1))
        g.append((np.array(L),ck,None,.4))
    return g
def washgate():
    """the frame: rollers, pipes with nozzles, lamps, the sign"""
    g=[bb((0,q*5.2,5.6),(1.4,.9,11.2),'mvw',.12,1.) for q in(-1,1)]+[bb((0,0,11.6),(1.7,11.8,1.3),'mvb',.14,1.),lpic(8.6,1.05,'wshs',(-.90,0,11.6),R_(0,0,-PI/2),.01)]+[bb((-.74,q*5.2,1.2+.9*i),(.06,.7,.34),('mvr','mvw')[i%2],.02,.3) for q in(-1,1) for i in range(11)]+[rod([(0,-4.6,10.7),(0,4.6,10.7)],.12,'chrome',.5)]+[lathe([(.02,0),(.16,0),(.22,-.28),(.02,-.28)],'brass',(0,y,10.6),14,.35) for y in np.linspace(-4,4,9)]+[bl((-.9,q*5.2,10.6),(.14,.26,.26),c,.5) for q,c in((-1,'red'),(1,'green2'))]; return g
def vasey():
    """a big old vase with a painted band"""
    return [lathe([(.02,0),(.52,0),(.55,.14),(.34,.34),(.42,.60),(.96,1.45),(1.06,2.05),(.86,2.65),(.46,3.0),(.40,3.35),(.62,3.62),(.56,3.62),(.34,3.4),(.02,3.2)],'vsa',m=52,ol=1.)]+[ring3((0,0,z),r,.05,'z',52,'vsb',.1,6) for z,r in((.34,.36),(1.45,.96),(2.62,.87),(3.0,.47))]+[bl((1.02*C(a),1.02*S(a),1.95),(.16,.16,.24),'vsb',.0,8,12) for a in np.arange(10)*TAU/10]+[(sweep(np.array([(q*.44,0,3.25),(q*.95,0,3.1),(q*1.02,0,2.5),(q*.86,0,2.3)]),.08,m=10),'vsb',None,.5) for q in(-1,1)]
def pedst(): return [bb((0,0,1.7),(1.7,1.7,3.0),'mrb',.05,.8),bb((0,0,.16),(2.1,2.1,.32),'mrb',.06,.7),bb((0,0,3.3),(2.05,2.05,.26),'mrb',.06,.8)]
def shard(k): r=random.Random(k); return [(sheet(np.array([[(x+r.uniform(-.1,.1),y+r.uniform(-.1,.1),.16*(x*x+y*y)) for y in np.linspace(-.5,.5,4)] for x in np.linspace(-.55,.55,4)])*(.5+.5*r.random()),.07),'vsa' if k%3 else 'vsb',None,.7)]
def knight():
    """an empty suit of armour with a lance: 9.4 high; every plate for itself, straps, rivets, a feather"""
    g=[lathe([(.02,0),(1.5,0),(1.5,.35),(.02,.35)],'mrb',m=40,ol=.8)]; S3=lambda P,a,b=None,k='arm',ol=.7,m=20,side=(1,0,0):(sweep(np.array(P,float),np.array(a,float),None if b is None else np.array(b,float),m,side=side),k,None,ol)
    for q in(-1,1):
        g+=[S3([(q*.42,-.25,.45),(q*.42,-.55,.42),(q*.42,-.95,.40)],[.26,.25,.12],[.14,.13,.07]),S3([(q*.42,0,.5),(q*.42,0,1.3),(q*.42,0,2.1)],[.20,.27,.25]),bl((q*.42,-.06,2.3),(.28,.30,.25),'arm2',.6),S3([(q*.42,0,2.4),(q*.45,0,3.2),(q*.48,0,4.0)],[.27,.34,.36]),S3([(q*1.02,0,6.9),(q*1.28,-.02,6.3),(q*1.34,-.06,5.9)],[.34,.27,.24]),bl((q*1.35,-.05,5.75),(.25,.26,.22),'arm2',.6),S3([(q*1.34,-.1,5.6),(q*1.26,-.5,5.0),(q*1.10,-.8,4.7)],[.23,.22,.19]),bl((q*1.06,-.90,4.66),(.23,.24,.22),'arm2',.6)]+[bl((q*(1.0+.05*k),0,7.05-.18*k),(.48-.03*k,.50,.20),'arm',.6) for k in range(3)]
        g+=[bolt((q*.42,-.30,z),.04,'brass') for z in(1.0,1.9,3.1)]
    g+=[S3([(0,0,4.1),(0,0,4.6),(0,0,5.2),(0,0,6.2),(0,0,7.0)],[.74,.68,.66,.92,.66],[.50,.48,.48,.66,.44],ol=.9,m=28),S3([(0,0,3.6),(0,0,4.0),(0,0,4.3)],[.92,.84,.70],[.60,.56,.50],'arm2',.7,28),S3([(0,-.62,4.6),(0,-.70,5.6),(0,-.60,6.5)],[.035,.05,.035],k='arm2',ol=.2,m=8),bl((0,0,7.75),(.52,.58,.66),'arm',.9,18,26),S3([(-.50,-.30,7.72),(0,-.62,7.66),(.50,-.30,7.72)],[.22,.26,.22],[.06,.06,.06],'arm2',.6,14,(0,0,1))]+[bb((0,-.685,7.58+.13*i),(.62,.03,.045),'blk2',.01,.0) for i in range(3)]+[S3([(0,.1,8.35),(0,.5,8.9),(0,1.0,8.9),(0,1.35,8.5)],[.10,.26,.24,.04],[.06,.14,.12,.03],'plm',.6,14)]+[rod([(1.1,-1.05,.4),(1.1,-1.05,9.6)],.10,'dwd2',.6),lathe([(.02,0),(.20,.1),(.02,.9)],'steel',(1.1,-1.05,9.5),14,.6)]
    return g
def mammoth(bow=1):
    """a mammoth from the front: shaggy, tusks like a swing, a bow on the head; 15 high, looks to -y"""
    r=random.Random(5); g=[bl((0,3.2,8.6),(4.6,4.6,5.0),'mfur',1.,26,40),bl((0,-.6,11.6),(2.9,2.6,3.0),'mfur',1.,24,36),bl((0,-.3,14.0),(1.9,1.7,1.3),'mfur2',.8,18,28)]
    for q in(-1,1): g+=[(sweep(np.array([(q*2.4,1.2,6.5),(q*2.5,.6,3.4),(q*2.5,.3,.7)]),[1.5,1.25,1.15],m=24),'mfur2',None,.9)]+[bl((q*2.5+.62*d,-.75,.42),(.34,.26,.34),'tsk',.5) for d in(-1,0,1)]+[(sheet(np.array([[(q*(2.6+1.9*u),-.2+.5*u+.3*S(u*3),12.6+1.5*v*(1-.35*u)-.5*u) for v in(-1,-.4,.3,1)] for u in np.linspace(0,1,7)]),.34),'mskn',None,.9)]
    for q in(-1,1): P=np.array(spl([(q*1.3,-2.3,9.9),(q*2.3,-4.0,7.4),(q*2.7,-6.2,6.3),(q*1.8,-7.9,7.6),(q*.6,-8.3,9.3)],25)); g.append((sweep(P,np.interp(np.linspace(0,1,25),[0,.5,1],[.46,.36,.05]),m=18,side=(1,0,0)),'tsk',None,.9))
    P=np.array(spl([(0,-2.3,11.0),(0,-3.7,9.0),(.2,-4.1,6.4),(.5,-4.3,4.0),(1.1,-5.0,2.9),(1.3,-6.1,3.3)],33)); w=np.interp(np.linspace(0,1,33),[0,.4,1],[1.0,.66,.34]); g.append((sweep(P,w,m=22),'mfur',None,1.)); g+=[(sweep(np.stack([P[i][0]+np.cos(np.linspace(PI,TAU,9))*w[i]*1.01,np.full(9,P[i][1])+np.sin(np.linspace(PI,TAU,9))*w[i]*1.01,np.full(9,P[i][2])],1),.035,m=6),'mfur2',None,.0) for i in range(5,31,2)]
    for q in(-1,1): g+=[bl((q*1.15,-2.86,12.0),(.58,.34,.66),'white',.8),bl((q*1.06,-3.15,11.95),(.34,.14,.42),'blk2',.2),bl((q*.96,-3.28,12.14),(.11,.05,.13),'white',.0),(sweep(np.array([(q*.5,-3.05,12.80),(q*1.15,-3.05,12.98),(q*1.85,-2.65,12.75)]),.15,m=10),'mfur2',None,.5)]
    def lock(p,d,L,k): p=np.array(p,float); d=np.array(d,float); return (sweep(np.array([p,p+d*.35*L+[0,0,-.3*L],p+d*.5*L+[0,0,-.75*L],p+d*.42*L+[0,0,-1.1*L]]),[.30,.34,.22,.02],[.14,.15,.10,.02],10,side=(d[1],-d[0],0)),k,None,.5)
    for i in range(64): a=r.uniform(PI*1.02,PI*1.98); z=r.uniform(5.,11.5); q=math.sqrt(max(.1,1-((z-8.6)/5.0)**2)); g.append(lock((4.5*q*C(a),3.2+4.5*q*S(a),z),(C(a),S(a),0),r.uniform(1.,1.7),('mfur','mfur2')[i%2]))
    for i in range(22): a=PI*(1.05+.9*i/21); g.append(lock((2.0*C(a),-.3+1.9*S(a),14.3),(C(a),S(a),0),r.uniform(1.2,1.8),('mfur2','mfur')[i%3==0]))
    return g+(move(bowx_((0,0,0),2.1,'mvr'),R_(0,0,-PI/2),(0,-1.9,15.2)) if bow else [])
def mleaf():
    """one leaf of the bronze doors, 4.5 wide, 14.4 high, hinge at x=0; panels with reliefs, studs, a lion's ring"""
    g=[bb((2.25,0,7.2),(4.4,.46,14.4),'brz',.06,1.)]
    for z in(1.9,5.2,8.9,12.3): g+=[bb((2.25,-.26,z),(3.5,.10,2.6 if z<12 else 2.9),'brz2',.06,.6),bb((2.25,-.32,z),(2.9,.08,2.0 if z<12 else 2.3),'brz',.06,.4)]
    g+=[bolt((x,-.28,z),.10,'brz2') for x in(.30,4.2) for z in np.linspace(.6,13.9,12)]+[bl((3.5,-.45,7.05),(.42,.20,.42),'gldm',.6),ring3((3.5,-.62,6.65),.42,.08,'y',26,'gldm',.5)]; g+=[bl((2.25+.5*C(a),-.38,5.2+.5*S(a)),(.18,.06,.18),'gldm',.2) for a in np.arange(8)*TAU/8]+[tb([(2.25,-.40,8.2),(2.0,-.40,8.9),(2.5,-.40,9.5)],.10,'gldm',.3)]; return g
def tlight(on=0):
    """traffic light: 0 red 1 green"""
    return [lathe([(.02,0),(.55,0),(.55,.2),(.25,.5),(.02,.5)],'tlg',m=26,ol=.7),rod([(0,0,0),(0,0,8.6)],.16,'tlg',.7),bb((0,0,10.0),(1.15,.85,3.1),'tlg',.16,1.)]+[z for i,(c,z0) in enumerate((('red',11.0),('amber',10.0),('green2',9.0))) for z in(ring3((0,-.44,z0),.37,.05,'y',26,'blk2',.3),bl((0,-.44,z0),(.33,.10,.33),c if (i==0 and not on) or (i==2 and on) else 'tlg',.3,10,20),(sweep(np.array([(.40*C(a),-.62,z0+.40*S(a)) for a in np.linspace(.1,PI-.1,11)]),.05,.28,8,side=(0,1,0)),'tlg',None,.4))]
def bedx():
    """a bed, 8 long (x), 4.6 wide: turned posts, boards, mattress, blanket with seams, pillow"""
    g=[z for x in(-4.,4.) for y in(-2.15,2.15) for z in(lathe([(.02,0),(.16,0),(.24,.5),(.17,.8),(.25,1.2),(.25,2.2),(.16,2.5),(.24,2.9 if x>0 else 3.7),(.17,3.1 if x>0 else 3.9),(.02,3.5 if x>0 else 4.5)],'drs2',(x,y,0),22,.7),)]+[bb((-4.,0,2.9),(.20,4.1,1.9),'drs',.08,.8),bb((4.,0,2.3),(.20,4.1,1.1),'drs',.08,.8)]+[bb((0,q*2.15,1.25),(7.8,.20,.60),'drs',.05,.7) for q in(-1,1)]+[bb((0,0,1.75),(7.7,4.1,.75),'mat_',.25,.9),bb((-2.95,0,2.35),(1.6,3.0,.55),'bln2',.24,.8)]
    u=np.linspace(-1.9,3.95,16); v=np.linspace(-1,1,13); G=np.array([[(x,2.35*b if abs(b)<.86 else 2.35*np.sign(b)*(.86+.02*abs(b)),2.34+.10*S(x*2.1+b*3)*(abs(b)<.8)-(0 if abs(b)<.86 else 1.25*(abs(b)-.86)/.14)) for b in v] for x in u]); g+=[(sheet(G,.16),'bln',None,1.),(sheet(G[:3]+np.array([0,0,.10]),.14),'bln2',None,.6)]; return g
def earsw(h,g,P,inf):
    """wear: two floppy ears on a band"""
    R=np.array([(-.10,q,.18+.70*math.sqrt(max(0,1-(q/.70)**2))) for q in np.linspace(-.69,.69,17)]); h.w(R,.045,'pink',.4,m=8)
    for q in(-1,1): P_=[[(-.10+.30*v*(.55+.9*u-.75*u*u),q*(.58+.26*u+.10*S(u*3)),.74-1.05*u*u-.05*abs(v)) for v in(-1,-.45,.45,1)] for u in np.linspace(0,1,9)]; h.g.append((sheet(np.array([[h.q(x)[0] for x in rw] for rw in P_]),.12*h.k),'mfur',None,.9)); h.b((-.10,q*.56,.70),(.12,.12,.12),'mfur2',.5)
def sockw(h,g,P,inf):
    """wear: a striped sock over the head"""
    Q=[(.16,0,.60),(.08,0,.96),(-.02,.20,1.34),(-.08,.62,1.52),(-.10,1.05,1.30)]; h.w(Q,[.42,.36,.27,.22,.17],'mvr',.8,[.40,.34,.25,.20,.16],22)
    for i,(a,b) in enumerate(((.18,.24),(.42,.48),(.66,.72),(.90,.97))): S_=np.asarray(spl(Q,41)); k=int(a*40),int(b*40)+1; p=S_[k[0]:k[1]+1]; rr=np.interp(np.linspace(a,b,len(p)),np.linspace(0,1,5),[.43,.37,.28,.23,.18]); h.w(p,rr*1.02,'ctn',.0,rr*.97,22)
    h.w([(.18,0,.56),(.14,0,.70)],[.47,.45],'ctn',.5,[.44,.42],22)
def capw(h,g,P,inf): h.b((0,0,.62),(.56,.54,.34),'mvb',.9,None,16,26); h.w([(.35,-.42,.60),(.72,-.25,.56),(.82,0,.55),(.72,.25,.56),(.35,.42,.60)],[.10,.18,.20,.18,.10],'blk2',.5,[.035]*5,12); h.b((.50,0,.76),(.05,.13,.12),'gldm',.3)
def rosette(t='#'): return [(np.stack([np.stack([rr*(1+.06*np.cos(a*22))*np.cos(a),np.full(88,y),rr*(1+.06*np.cos(a*22))*np.sin(a)],1) for rr,y in((.004,-.02),(.45,-.06),(.74,.0),(.74,.05),(.004,.05)) for a in(np.linspace(0,TAU,88,endpoint=False),)]),'rbn',None,.8),(sweep(np.array([[0,-.05,0],[0,-.14,0]]),.44,m=34,side=(1,0,0),cap=(.1,.1)),'gldm',None,.5),lpic(.44,.56,'pd1',(0,-.17,0),None,.005)]+[(sheet(np.array([[(q*(.12+.20*u)+d*.17,.02+.03*S(u*5),-.55-1.15*u) for d in(-1,0,1)] for u in np.linspace(0,1,7)]),.03),'rbn',None,.6) for q in(-1,1)]
def torchx(): return [lathe([(.02,-.42),(.12,-.42),(.13,-.38),(.12,.30),(.20,.46),(.22,.62),(.02,.60)],'vcd',m=24,ol=.6),lathe([(.02,.60),(.19,.62),(.10,.66),(.02,.67)],'lit',m=20,ol=.2),bb((0,-.13,.05),(.07,.04,.16),'mvr',.02,.2)]+[ring3((0,0,-.30+.10*i),.125,.012,'z',20,'steel',.05,5) for i in range(5)]
def mugx(): return [lathe([(.02,0),(.34,0),(.36,.06),(.36,.66),(.31,.66),(.31,.50),(.02,.50)],'mvr',m=30,ol=.8),lathe([(.02,.52),(.31,.52),(.02,.54)],'dwd2',m=24,ol=.1),(sweep(np.array([(.34,0,.55),(.60,0,.50),(.60,0,.20),(.34,0,.14)]),.055,m=8),'mvr',None,.5),bl((.10,.05,.56),(.10,.09,.05),'white',.2),bl((-.08,-.08,.56),(.09,.09,.05),'pink',.2)]
def needlex():
    """a syringe that met a dinosaur: the needle is a corkscrew"""
    a=np.linspace(0,TAU*3.2,50); return [lathe([(.02,-1.3),(.34,-1.3),(.34,-1.22),(.06,-1.2),(.06,-.5),(.02,-.5)],'steel',m=20,ol=.6),lathe([(.02,-.62),(.24,-.62),(.24,.72),(.10,.84),(.05,.98),(.02,.98)],'glsx',m=26,ol=.8),lathe([(.02,-.2),(.21,-.2),(.21,.68),(.02,.72)],'pink',m=22,ol=.2),ring3((0,0,-.62),.36,.04,'z',26,'steel',.4)]+[rod([(-.2,-.10,z),(0,-.235,z)],.012,'blk2',0.,4) for z in np.linspace(-.1,.6,6)]+[(sweep(np.stack([.16*np.cos(a),.16*np.sin(a),1.0+.06*a],1),.022,m=6),'steel',None,.3)]
def tbrush(): return [(sweep(np.array([(0,0,-1.2),(0,0,-.3),(0,.03,.5),(0,0,1.1)]),[.09,.10,.06,.09],[.05,.06,.05,.05],12),'mvb',None,.6)]+[bb((x,-.14,.72+.09*i),(.05,.20,.055),('white','mat_')[(i+j)%2],.01,.1) for i in range(5) for j,x in enumerate((-.045,.045))]
def licx():
    return [bb((0,0,0),(1.9,.05,1.2),'paperw',.03,.7),lpic(1.8,1.1,'lcc',(0,-.035,0),None,.005)]
def _lcc():
    im=PImg.new('RGB',(900,550),(206,232,236)); d=ImageDraw.Draw(im); ink=(40,50,80); d.rectangle((0,0,900,110),fill=(47,107,102)); d.text((40,0),'DOG LICENSE',font=F_(84),fill=(252,240,205)); d.rectangle((40,150,330,500),fill=(246,240,220),outline=ink,width=7); d.ellipse((90,210,290,420),fill=(125,178,74),outline=ink,width=7); d.ellipse((120,330,330,440),fill=(125,178,74),outline=ink,width=7); d.ellipse((130,235,190,305),fill=(255,255,255),outline=ink,width=5); d.ellipse((155,255,182,292),fill=ink); d.line((150,400,318,400),fill=ink,width=5); [d.polygon([(165+i*28,402),(178+i*28,402),(171+i*28,424)],fill=(255,255,255),outline=ink) for i in range(6)]; [d.text((370,y),t,font=F_(62),fill=ink) for t,y in(('REX',140),('Labrador',230),('(mostly)',300))]; s=PImg.new('RGBA',(360,180),(0,0,0,0)); e=ImageDraw.Draw(s); e.rounded_rectangle((6,6,354,174),20,outline=(206,38,36,255),width=13); e.text((180-e.textlength('DOG',font=F_(134))/2,-2),'DOG',font=F_(134),fill=(206,38,36,255)); s=s.rotate(12,expand=True); im.paste(s,(500,350),s); return im
TEX['lcc']=lambda:_pil(_lcc()); COL['lcc']='#FFFFFF'
def signx(k,w=4.4,h=2.9): return lambda:[rod([(q*w*.36,.1,0),(q*w*.36,.1,5.4)],.11,'gldm',.5) for q in(-1,1)]+[bb((0,0,4.6),(w+.3,.16,h+.3),'gldm',.06,.9),lpic(w,h,k,(0,-.10,4.6),None,.01)]+[lathe([(.02,0),(.55,0),(.5,.14),(.12,.26),(.02,.26)],'gldm',(q*w*.36,.1,0),24,.5) for q in(-1,1)]
def _dal():
    im=PImg.new('RGB',(1100,720),(142,42,52)); d=ImageDraw.Draw(im); g=(252,232,178); d.rectangle((18,18,1081,701),outline=(222,180,92),width=10); [d.text((550-d.textlength(t,font=F_(s))/2,y),t,font=F_(s),fill=g) for t,s,y in(('DOGS',210,20),('ALLOWED',180,220),('every night after ten',78,480))]
    for x in(150,950): d.ellipse((x-40,350,x+40,420),fill=g); [d.ellipse((x+a-16,b-18,x+a+16,b+18),fill=g) for a,b in((-52,348),(-20,326),(20,326),(52,348))]
    return im
TEX['dal']=lambda:_pil(_dal()); COL['dal']='#FFFFFF'
BUILD.update(thtree=thtree,cagetr=cagetr,cagedr=cagedr,podium=podium,brush1=lambda:brushx('brs1'),brush2=lambda:brushx('brs2'),washgate=washgate,vasey=vasey,pedst=pedst,knight=knight,mammoth=mammoth,mleaf=mleaf,tlight0=lambda:tlight(0),tlight1=lambda:tlight(1),bedx=bedx,rosette=rosette,torchx=torchx,mugx=mugx,needlex=needlex,tbrush=tbrush,licx=licx,dalsign=signx('dal')); BUILD.update({'shard%d'%i:(lambda i:lambda:shard(i))(i) for i in range(7)})

# ================================================================ the people
from extras import man,lady,add,PEOPLE,BLK,BRN,DBR,GRY
WHT='#ECECF0'; _before=set(PEOPLE)
lady('clerk','#6E5A9A','#3A3A4A',None,'grandma','#DCDCE2',.90,'round',1.17); PEOPLE['clerk']['lay']=dict(PEOPLE['clerk']['lay'],brow=1.1,wr=2)
man('bone','#B98F52','shirt','#5A4A3A','tufts',WHT,sc=1.28,w=.90,tache='handle',collar='shirt',shirt='#B98F52',glass='round',scarf='#8E2A34'); man('boney','#B98F52','shirt','#5A4A3A','side',DBR,sc=1.26,w=.88,collar='shirt',shirt='#B98F52',scarf='#8E2A34'); man('bonem','#B98F52','shirt','#5A4A3A','side','#7A6A60',sc=1.27,w=.90,tache='walrus',collar='shirt',shirt='#B98F52',glass='round',scarf='#8E2A34')
man('ngd','#2F4274','shirt','#26304E','cap','#2A3A66',sc=1.25,w=1.04,tache='walrus',collar='shirt',shirt='#2F4274',cols=dict(strap='#E0B040',bill='#1D2748')); PEOPLE['ngd']['tachec']=WHT
man('mailm','#6FA3DC','shirt','#2C3C66','cap','#2F62B0',sc=1.22,w=.90,collar='shirt',shirt='#6FA3DC',cols=dict(strap='#F2C23C',bill='#234A8A'))
man('burg','#2E3038','sweater','#26272E','beanie','#1E2028',sc=1.20,w=1.0,tache=None,scarf='#4A4C58'); PEOPLE['burg']['glove']='#1E2028'
man('judge','#8E3A5A','sweatervest','#3A3A4A','side',GRY,sc=1.24,w=1.0,tache='walrus',collar='shirt',shirt='#F4F2EC',slc='#F4F2EC'); man('teaman','#C8783A','sweatervest','#4A4E5A','dad','#8A8890',sc=1.18,w=.96,tache='walrus',collar='shirt',shirt='#F2EFE6',slc='#F2EFE6',glass='round'); man('docx','#F4F6F8','shirt','#5A7A8A','curly',BRN,sc=1.20,collar='shirt',shirt='#CFE6EA'); man('flatn','#4F8F6A','sweatervest','#5A4E46','dad',GRY,sc=1.22,w=1.04,tache='handle',collar='shirt',shirt='#F2EFE6',slc='#F2EFE6')
PEOPLE['fatherg']=dict(PEOPLE['father'],glass='round'); PEOPLE['boyp']=dict(PEOPLE['boy'],feet='flat',shoe='#F4F5FA',sole='#D5D9E6',lace='#F4F5FA')
for i in range(6): man('tour%d'%i,('#F2B23C','#E2506A','#4FA06A','#3F8FC8','#F08A3C','#8E5AA8')[i],'tee','#D8C8A4',(None,'cap','short','dad','curly','beanie')[i] or 'short',(BLK,'#E2506A',BRN,GRY,DBR,'#8E5AA8')[i],sc=1.14+.03*(i%4),w=(.9,1.06,.94,1.0,.88,.96)[i],tache=(None,'walrus',None,'handle',None,None)[i],glass=(None,None,'round',None,None,'round')[i],cols=dict(strap='#F4F2EC',bill='#B8344E'))
from people import close_fit
_n={k:PEOPLE[k] for k in set(PEOPLE)-_before}; close_fit(_n); PEOPLE.update(_n)
for k in _n:
    if PEOPLE[k].get('tachec',0) is None: PEOPLE[k].pop('tachec')
# ---- the dogs of the park; TANK is the smallest dog in the world
from animals import PAL,dog_
PAL['tank']=dict(c='tnk',l='bis2',e='tnk2',m='bis2',col='coll',ear='point',lid=.0,s=.50,hs=1.5,leg=.66,tail=.9); COL.update(tnk='#E0A466',tnk2='#9A6236')

def slamp():
    """a street lamp of iron: foot with four bolts, rings, a bent arm, the glass"""
    return [lathe([(.02,0),(.80,0),(.82,.14),(.62,.30),(.44,.9),(.34,1.1),(.30,1.5),(.02,1.5)],'tlg',m=30,ol=.8),rod([(0,0,1.4),(0,0,12.2)],.17,'tlg',.8,14)]+[ring3((0,0,z),.21,.05,'z',22,'tlg',.4) for z in(1.6,4.,11.6)]+[tb([(0,0,12.1),(0,-.15,13.2),(0,-1.1,14.1),(0,-2.3,14.0)],.14,'tlg',.8,12),lathe([(.02,.45),(.30,.42),(.75,.02),(.80,-.10),(.02,-.10)],'tlg',(0,-2.3,13.5),28,.8),bl((0,-2.3,13.28),(.56,.56,.34),'lampy',.5)]+[bolt((.62*C(a),.62*S(a),.24),.07,'steel') for a in(.8,2.4,3.9,5.5)]
BUILD['lampy_']=slamp
def tapem_(who='bone',txt=1):
    """a yellow tape between his two hands; it always wants to roll itself up again"""
    def f(T,sh_,u,q,t):
        from toastkit import live; c=T.C[who]; A_,B_=[np.array((c.grip(i)).translation) for i in(0,1)]; d=B_-A_; n=np.array([0,0,1.]); P_=[A_+d*v-np.array([0,0,.35*4*v*(1-v)*(.6+.4*S(t*3))]) for v in np.linspace(-.02,1.04,17)]; G=np.array([[p+n*z for z in(-.15,-.05,.05,.15)] for p in P_]); from mathutils import Matrix as Mx
        live(T,'tapeyy',[(sheet(G,.03),'ylw',None,.5)]+[(sweep(np.array([P_[i]+n*.0+np.array([0,-.03,-.13]),P_[i]+np.array([0,-.03,.02 if i%2 else -.05])]),.018,m=5),'blk2',None,0.) for i in range(1,16)]+[(sweep(np.array([A_+np.array([0,-.14,0]),A_+np.array([0,.14,0])]),.30,m=24,side=(1,0,0),cap=(.1,.1)),'mvr',None,.6)],Mx.Identity(4),1.)
    return f
