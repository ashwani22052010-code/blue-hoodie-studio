"""the people and things of the places in this film"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cine import *; import things; things.BUSNAME[0]='SUNRISE SCHOOL'
G=.30
home,den,town,yard,klas,coach,cell,site,depot,hamlet,bureau,ward=[sh(n) for n in('home','den','town','yard','klas','coach','cell','site','depot','hamlet','bureau','ward')]
mem=dict(grade='memory')
def put(n,at,z=0.,e=(0,0,0),s=1.,win=None):
    def f(T,sh_,u,q,t):
        if win and not win[0]<=q<win[1]: return
        T.P.t.put(n,Matrix.Translation((*at,z))@Euler([math.radians(v) for v in e]).to_matrix().to_4x4(),s/1.1)
    return f
def steam(at,z,n=7,s=1.):
    def f(T,sh_,u,q,t):
        T.P.t.put('wisp%d'%(int(t*9)%10),Matrix.Translation((at[0],at[1],z-.12)),s*.95)
    return f
# ---------------------------------------------------------------- the street in the morning
def street(seed=1,av=(),D=3.,z0=(-30,30),n=9,south=5,tr=1,keep=True,walk=.62):
    N=['aunty0','uncle0','stu2','stu5','worker','aunty1','uncle1','stu8','aunty2','uncle2','rider','lover','stiff','late','stu7','kidA']; r=random.Random(seed); r.shuffle(N); C=crowd(N[:n],(z0[0],z0[1],9.7,12.6),seed,G,walk,D=D,avoid=[*av,*[(x,11.0) for x in(-42,-9.6,24,57)],(-17.5,12),(-22.5,11.4),(20.5,13),(12,13),(3.6,12.4),*[(x,10.) for x in(-58,-26,8,40)]],gap=2.5); C.update(crowd(N[n:n+south],(z0[0],z0[1],-12.4,-9.6),seed+9,G,.8,D=D,avoid=[*av,(18.6,-10.6)],gap=2.6))
    if keep: C.update(shop=P((-49,20.2),0,'gentle',z=.35),chai=P((-17.5,20.1),0,'smile',z=.35,talk='warm',look=(-17,11,6)),sir=P((33,20.2),.2,'neutral',z=.35))
    return C
def traffic(seed=1,**k): return moving.traffic(seed=seed,**k)
# ---------------------------------------------------------------- the school yard in the break
def pupils(seed=1,av=(),D=3.,area=(-34,30,2,24),n=9,up=True,sit=True,extra=()):
    N=['stu0','stu1','stu2','stu3','stu4','stu5','stu6','stu7','stu8','stu9','stu10','stu11','kidA','kidB','sporty','nerd']; r=random.Random(seed*3); r.shuffle(N); N=[k for k in N if k not in extra]; C=crowd(N[:n],area,seed,0.,.55,D=D,avoid=[*av,(-30,14),(36,10),(-22,18),(22,18),(26,-14)],gap=2.7); m=N[n:]
    if up:
        for i,k in enumerate(m[:4]): x=(-27,-9,8,26)[i]+r.uniform(-3,3); C[k]=P((x,31.2),r.uniform(-.4,.4),r.choice(('smile','happy','curious')),z=(9.6,19.0,9.6,19.0)[i],look=(x+r.uniform(-8,8),0,5)) if i%2 else W((x-5,33.5),(x+5,33.5),'smile',z=(9.6,19.0)[i%2])
        m=m[4:]
    if sit and m: C[m[0]]=P((-23.4,17.9),0,'happy',seat=2.5,look=(-20,8,5)); 
    if sit and len(m)>1: C[m[1]]=P((-20.6,17.9),.1,'laughing',seat=2.5,look=m[0]); C[m[0]]['look']=m[1]
    [v.__setitem__('bg',1) for v in C.values()]
    C['teach']=C.get('teach') or P((12,26.5),.3,'gentle',look=(4,4,5),bg=1); return C
# ---------------------------------------------------------------- the class
def desk(i,j): return (-10.2+i*6.0,3.2-j*5.0-2.4)
def pupil(k,i,j,f='neutral',**kw): return {k:P(desk(i,j),PI_,f,seat=2.35,**{**dict(look=(-1.5,12.6,8.4)),**kw})}
def lesson(seed=1,skip=(),teacher=True,**kw):
    N=['stu0','stu1','stu2','stu3','stu4','stu5','stu6','stu7','stu8','stu9','stu10','stu11','nerd','sporty']; C={}; r=random.Random(seed); cells=[(i,j) for j in range(4) for i in range(4) if (i,j) not in skip]
    for k,(i,j) in zip(N,cells): C.update(pupil(k,i,j,r.choice(('neutral','focused','bored','curious','smile')),bg=1))
    return C
# ---------------------------------------------------------------- the bus
SEATS=[(-14.5+i*4.4,s*q) for i in range(6) for s in(-1,1) for q in(1.55,3.35) if not (i>=5 and s<0)]
def ride(seed=1,stand=True,skip=(),n=14):
    N=['aunty0','uncle1','stu3','stu6','worker','aunty1','uncle2','grandma','stiff','rider','stu9','uncle0','aunty2','lass','sporty','nerd']; r=random.Random(seed); C={}; S_=[s for s in SEATS if s not in skip]; r.shuffle(S_)
    for k,(x,y) in zip(N[:n],S_): C[k]=P((x+.1,y),PI_/2,r.choice(('neutral','sleepy','bored','smile','tired')),seat=2.55,bg=1,look=(x+9,y*(1.6 if abs(y)>2 else .4),5.4))
    return C
def rattle(s=1.): return lambda T,sh_,u,q,t:None
# ---------------------------------------------------------------- the station
def platform(seed=1,av=(),D=3.,area=(-30,34,-19,-1),n=11):
    N=['uncle0','aunty1','uncle1','late','stu4','aunty0','lover','rider','uncle2','stiff','worker','stu7','kidB','aunty2','guard']; r=random.Random(seed); r.shuffle(N); return crowd(N[:n],area,seed,2.6,.6,D=D,avoid=[*av,*[(x,-9) for x in np.arange(-66,67,16.5)],*[(x,-13) for x in(-30,-6,20,44)],(-20,-16),(34,-19),(27,-19)],gap=2.8)
def coaches(x0,x1,y=7.,n=4,**k): 
    fs=[moving.drive('railcoach',(x0+i*35,y),(x1+i*35,y),z=.55,rot=0,**k) for i in range(n)]
    return lambda T,sh_,u,q,t:[f(T,sh_,u,q,t) for f in fs]
import numpy as np
# ================================================================ this film: places where words come true
import wonder as wd_,fx,vehicles as v,coast,dream
from dream import moonz
from coast import capez,stz,STEP,RISE
from wonder import onhead,candles,falling,billrain,drops,backclock,tigerrun,M_
jungle,lane,bank,moon,arena,above,cape,spire,lantern,brine=[sh(n,m) for n,m in(('jungle','day'),('lane','day'),('bank','day'),('moon','day'),('arena','day'),('above','gold'),('cape','night'),('spire','night'),('lantern','night'),('brine','night'))]
still=moving.still
LH=(98.,26.,capez(98,26)-.5+42.5*.92)
NIGHT=dict(mood='night',fog=dict(c='#22305E',d=.008,z0=20.,h=26.)); STORM=dict(mood='night',fog=dict(c='#1E2C58',d=.010,z0=16.,h=30.),wind=1.); DAWNS=dict(mood='dawn',fog=dict(c='#FFE0C4',d=.0035,z0=30.,h=16.))
SEAS=dict(seamod=dict(amp=1.25))
def pol(k,r=6.2,dz=0.): a=k*STEP*math.pi/180; return (r*math.cos(a),r*math.sin(a),(k-.5)*RISE+dz)
def boat(x=0,y=0,r=0.,amp=1.25,**k): return v.afloat('trawler',x,y,r,lev=0.,amp=amp,wd=-.5,spray=1,**k)
deck=lambda b,w=(-1.5,-1.65,2.74),rot=0,f='worried',**k: {**P((0,0),rot,f),**{'in':(b,w),'rot':rot},**k}
def moored(mine=False): L=[v.afloat('trawler2',-36,18.6,0.),v.afloat('skiff',-15,16.3,.12),v.afloat('trawler3',33,18.8,math.pi),v.afloat('skiff',15.5,15.9,3.0)]; mine and L.append(v.afloat('trawler',0,18.6,0.)); return L
def onhand(k,i,s=.5,on=lambda q,t:1.,off=(0,0,.1),smoke=0.):
    """fire (or only smoke) on somebody's sleeve"""
    def f(T,sh_,u,q,t):
        a=on(q,t); w=T.C[k].wr[i]; p=T.C[k].root.matrix_world@Vector(tuple(w[0])); p=(p.x+off[0],p.y+off[1],p.z+off[2])
        if a>.03: [fx.flame(T,(p[0]+.12*math.sin(j*2.4),p[1]+.05*j,p[2]+.05*j),s*a*(.7+.3*(j%2)),j*1.3,min(1,a)) for j in range(3)]; T.glows.append((p,(1.,.62,.25),.5*a)); fx.puff(T,(p[0]+.2*math.sin(t*2),p[1],p[2]+s*2.2),.35,'#6A6470',.30*a,1.)
        if smoke: [fx.puff(T,(p[0]+.14*math.sin(t*2+j*1.9)*(1+k_*2),p[1],p[2]+.2+2.4*k_),.12+.34*k_,'#8A8592',smoke*(1-k_),j) for j in range(5) for k_ in[(t*.55+j/5)%1]]
    return f
# ---------------------------------------------------------------- the birthday
CK=(-8.9,1.15); CKZ=3.99
def party(on=lambda i,q,t:1.):
    def f(T,sh_,u,q,t):
        for i,(x,y,z,c) in enumerate(((-15.9,6.2,10.0,'r'),(-14.6,7.0,11.3,'y'),(-17.0,7.2,11.8,'b'),(-3.6,6.6,10.6,'g'),(-2.4,7.2,11.9,'r'),(-1.2,6.4,10.2,'b'),(-18.3,-6.4,10.8,'y'),(-17.2,-7.4,11.8,'g'))): T.P.t.put('bal'+c,M_((x+.12*math.sin(t*.9+i),y,z+.14*math.sin(t*1.3+i*1.7)),(3*math.sin(t+i),4*math.sin(t*.8+i),0)),1.05)
        for i in range(17):
            x=-18.5+i*1.05; T.P.t.put('flg'+'rybg'[i%4],M_((x,8.4,11.9-1.0*math.sin(math.pi*i/16)),(6*math.sin(t*1.4+i*.7),0,0)),1.)
    return [f,still('cake',CK,0,CKZ,.92),candles(CK,CKZ,on,.92)]
import things
for c_ in 'rybg': things.BUILD['flg'+c_]=(lambda c_:lambda:[(things.sheet(np.stack([np.linspace((-.44,0,0),(.44,0,0),5),np.linspace((-.22,0,-.5),(.22,0,-.5),5),np.linspace((-.02,0,-1.0),(.02,0,-1.0),5)]),.04),'bal'+c_,None,.6)])(c_)
FAM=lambda **k: {**dict(father=P((-13,3.9),0,'happy',seat=2.65,look='boy'),grandpa=P((-15.7,1.0),(-9,1),'gentle',look='boy'),sister=P((-6.2,-2.2),(-9,1.2),'excited',look='boy')),**k}
TBL=dict(aL=(-.95,-1.75,4.25),aR=(.95,-1.75,4.25),kL='flat',kR='flat',dL=(.25,-1,.02),dR=(-.25,-1,.02),_arms=1)
bday=lambda f='happy',**k: P((-9,3.9),0,f,seat=2.65,**{**dict(p=TBL),**k})
EVE=dict(mood='lamp',clock=(20,10))
# ---------------------------------------------------------------- his bed, the mess of his room
def bedk(f='asleep',k_='boyk',**k): return P((.55,6.9),-PI_/2,f,z=2.42,lie=1,noblob=1,front=-.5,**{**dict(p=dict(aL=(-1.1,-.75,4.4),aR=(1.1,-.75,4.4),kL='relax',kR='relax',dL=(.2,-.3,-1),dR=(-.2,-.3,-1),ht=.35,_arms=1)),**k})
def covers(dx=0.): return put('cover',(3.4+dx,6.9),2.60)
edgek=lambda f='neutral',**k: P((7.0,4.9),.15,f,seat=2.55,**{**k,'p':{**dict(aL=(-1.25,-.55,3.5),aR=(1.25,-.55,3.5),kL='flat',kR='flat',_arms=1),**k.get('p',{})}})
MESS=[put('sock',(-2.2,-2.6),.12,(0,0,30),1.25),put('sock',(-.6,-4.4),.12,(0,0,-50),1.25),put('sock',(2.6,1.0),.12,(0,0,100),1.25),put('sock',(4.6,-2.6),.12,(0,0,10),1.2),put('plate',(-3.6,-.2),.10,(0,0,0),1.1),put('plate',(-3.4,-.3),.20,(4,0,20),1.05),put('platefood',(1.6,-3.2),.10,(0,0,0),1.1),put('shirtx',(-.4,.8),.20,(0,0,30),1.5),put('shirtx',(3.4,-5.4),.20,(0,0,-60),1.4),put('glassw',(-7.6,6.2),.05,(0,0,0),1.6),put('glassw',(-6.9,6.5),.05,(0,0,0),1.6),put('glassw',(-6.3,6.0),.05,(0,0,0),1.6),put('football',(6.6,.2),.75,(0,0,0),1.),put('openbook',(-1.9,2.2),.16,(-90,0,20),1.1),put('paperbag',(5.4,2.2),.0,(0,0,40),1.1)]
# ---------------------------------------------------------------- the neighbours in front of the house
NB=['aunty0','uncle0','oldie','uncle1','worker','aunty1','kidA','lass','uncle2','rider','gopi','salt','tiny','chai','aunty2','late']
def folk(seed=1,area=(-22,20,-6.4,-3.4),n=8,walk=.6,av=(),keep=(),**k): N=[x for x in NB if x not in keep]; r=random.Random(seed); r.shuffle(N); return crowd(N[:n],area,seed,.30,walk,avoid=[*av,(-.4,-2.9),(-18,-6.4),(18,-6.4)],gap=2.4,**k)
def across(seed=1,n=4): return crowd(['stu4','stu7','uncle2','netta','stu1','mason'][:n],(-30,30,-23,-20.4),seed,.30,.8,gap=2.8)
cars=lambda seed=1,**k: moving.traffic(y1=-16.2,y2=-10.4,seed=seed,**{**dict(n=5,v=11.,names=('car1','car2','car3','bike2','car4','car5','car2')),**k})
def busround(x0=-34,x1=34,bx=0.,honk=.45):
    """the school bus comes, stops before him, honks (it shakes), then drives round him"""
    def f(T,sh_,u,q,t):
        if q<honk: g=min(1,q/(honk*.62)); x=x0+(bx-17-x0)*(1-(1-g)**2); y=-10.4; r=0; b=1.
        else: g=(q-honk)/(1-honk); g=g*g*(3-2*g)*.5+g*.5; x=bx-17+(x1-bx+17)*g; y=-10.4-6.4*max(0,min(1,(x-bx+17)/9))**2*(3-2*max(0,min(1,(x-bx+17)/9))); r=-.42*math.sin(PI_*max(0,min(1,(x-bx+17)/9)))
        moving.put(T,'bus',x,y,r,x-x0,0,t)
    return f
PORCH=2.3
# ---------------------------------------------------------------- the final
def team(av=(),seed=1):
    D=dict(ply0=(50,-7),ply1=(41,9),ply2=(55,6),ply3=(30,-16),ply4=(26,14)); r=random.Random(seed); return {k:W((x,y),(x+r.uniform(-7,3),y+r.uniform(-4,4)),r.choice(('determined','surprised','competitive')),'run',bg=1) for k,(x,y) in D.items() if all(math.dist((x,y),a)>5 for a in av)}
keeper=lambda f='nervous',at=(63.4,0),**k: P(at,-PI_/2,f,**{**dict(p=dict(cp=.35,aL=(-1.5,-1.4,4.8),aR=(1.5,-1.4,4.8),kL='open',kR='open',fL=(-1.0,0,0),fR=(1.0,0,0),_arms=1)),**k})
def flashes(n=60,seed=1):
    """cameras flash in the stands"""
    r=random.Random(seed); D=[(r.uniform(-85,85),r.choice((56,60,66,72,80,90)),r.random()*9) for _ in range(n)]
    def f(T,sh_,u,q,t):
        for x,y,p in D:
            k=(t*1.1+p)%3.
            if k<.12: fx.ember(T,(x,y,4+(y-52)*.72),1.5*(1-k/.12),'#FFFFFF',.95)
    return f
def ballpath(P0,P1,h,q0,q1,s=1.):
    """the ball: lies, is kicked, flies"""
    def f(T,sh_,u,q,t):
        g=max(0,min(1,(q-q0)/(q1-q0))); g=1-(1-g)**1.5; T.P.t.put('football',M_((P0[0]+(P1[0]-P0[0])*g,P0[1]+(P1[1]-P0[1])*g,P0[2]+(P1[2]-P0[2])*g+h*math.sin(PI_*g)),(g*900,0,g*400)),s)
    return f
# ---------------------------------------------------------------- the top of the lighthouse
BD=(2.35,-4.5); MD=(1.8,-7.9)
bl=lambda f='tearful',at=BD,to=(1.0,-8.),**k: P(at,to,f,**{**dict(look=(.5,-7.4,7.7)),**k}); ml=lambda f='sad',at=MD,to=(.9,-4.6),**k: P(at,to,f,**{**k,'look':(.5,-4.9,7.4) if k.get('look','boy')=='boy' else k['look']})
LAMPF=[fx.fire((0,-4.35,4.0),.62,5,.12,True)]
