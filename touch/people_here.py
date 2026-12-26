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
