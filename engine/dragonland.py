"""Places of the film 'toast' (2026-12-31, We NEVER had a dragon):
ruin (the family's living room after the dragon: a hole in the wall in the exact shape of a dragon, behind it the garden with a footprint full of water; day night grey), bath (an open-air swimming pool: the water is the living sea; day),
gorge (an old bridge over a deep gorge, broken in the middle; storm), flat (the old inspector's small flat; night dawn), abovn (over the clouds at night, stars and moonlight).
DRS: the outline of the hole (x,z), for things that must fit through it."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,math,dream,places
from coast import rocky,worn,slabs,field,tufts,treer,nz2,rope
from farland import fir
from darkland import stars
from land import _add,_pick,_set,_bg
S_,C_=math.sin,math.cos
def cut2d(name,outer,holes,th,mat,loc=(0,0,0)):
    """a flat plate with holes (a filled curve); the outline lies in x and z, it looks to the south"""
    c=D.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=th/2; c.bevel_depth=0
    for P in [outer]+list(holes):
        s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for p,(x,z) in zip(s.points,P): p.co=(x,z,0,1)
    o=link(D.objects.new(name,c),None); c.materials.append(mat); o.location=loc; o.rotation_euler=(math.pi/2,0,0); return o
_H=[(0,-.02),(3.0,-.02),(3.7,.7),(3.3,1.4),(3.6,2.8),(2.9,4.2),(4.2,3.5),(5.4,4.6),(6.8,3.5),(8.2,4.9),(9.9,4.0),(10.9,6.4),(10.9,9.4),(10.2,10.4),(9.4,9.6),(6.4,8.4),(3.6,5.9),(1.7,5.5),(1.3,6.2),(2.1,6.8),(3.9,6.2),(3.6,7.4),(4.7,8.2),(3.5,8.7),(3.3,9.9),(2.2,9.4),(2.2,11.3),(1.7,11.2),(1.1,9.9),(.4,10.2),(0,10.15)]
_r=random.Random(4); DRS=[(x+_r.uniform(-.10,.10)*(0<x<9),z+_r.uniform(-.10,.10)*(z>.2)) for x,z in _H]+[(-x+_r.uniform(-.10,.10)*(x>0),z+_r.uniform(-.10,.10)*(z>.2)) for x,z in _H[-2:0:-1]]
FOOT=(1.6,23.)      # the footprint in the garden: the new pool
def footp(k=1.):
    P=[]
    for a in np.linspace(-.45*math.pi,1.45*math.pi,16): P.append((3.6*C_(a)*k,2.9*S_(a)*k-1.2*k)) if not(.12*math.pi<a<.88*math.pi) else None
    L=[(3.35,-.1),(4.3,1.6),(4.9,3.4),(3.7,4.1),(2.6,2.5),(1.5,1.7),(1.35,3.6),(1.0,5.4),(-.4,5.6),(-1.0,3.7),(-1.3,1.7),(-2.5,2.5),(-3.8,4.0),(-4.9,3.2),(-4.2,1.5),(-3.4,-.1),(-3.7,-1.5),(-2.4,-3.2),(0,-3.9),(2.4,-3.2),(3.7,-1.5)]; return [(x*k,y*k) for x,y in L]
def spl2(P,n=6):
    Q=np.array(spl([(x,y,0) for x,y in P+P[:1]],len(P)*n+1)); return [(float(x),float(y)) for x,y,_ in Q[:-1]]
def ruin():
    W={}; X0,X1,Y0,Y1,H=-14,14,-12.4,9,12.6; r=random.Random(3)
    wp=N('ruwp'); g=wp.n('NewGeometry').outputs['Position']; vm=wp.n('VectorMath',operation='DISTANCE'); mp=wp.n('VectorMath',operation='MULTIPLY'); mp.inputs[1].default_value=(.62,.9,.92); wp.l(g,mp.inputs[0]); wp.l(mp.outputs[0],vm.inputs[0]); vm.inputs[1].default_value=(0,8.1,5.4); no=wp.n('TexNoise',_Scale=.55,_Detail=7.); wp.l(g,no.inputs[0]); ad=wp.n('Math',operation='MULTIPLY_ADD'); wp.l(no.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=6.4; wp.l(vm.outputs['Value'],ad.inputs[2]); wp.l(wp.ramp(ad.outputs[0],[(.0,hx('#221C24')),(.40,hx('#2C2428')),(.56,hx('#6A5140')),(.70,hx('#DDB673')),(1.,hx('#ECC98A'))]),wp.p.inputs['Base Color']); wp.set(Roughness=.95)
    # the ramp works between 0 and 1: distance / 16
    dv=wp.n('Math',operation='DIVIDE'); dv.inputs[1].default_value=16.; L_=[l for l in wp.m.node_tree.links if l.from_node==ad]; t_=[l.to_socket for l in L_]; [wp.m.node_tree.links.remove(l) for l in L_]; wp.l(ad.outputs[0],dv.inputs[0]); [wp.l(dv.outputs[0],s) for s in t_]
    room(X0,X1,Y0,Y1,H,wp.m,None,4.0,parquet('ruf','#8A5C36','#A87646',.9,4.6,.5),[('W',-2.0,6.4,4.2,10.4,'win','#C8563C'),('E',-1.0,4.8,0,9.8,'door',None)],trim='#E4D6BA',ceil='#CFC2AC',skip='N')
    cut2d('wlN',[(X0-.5,0),(X1+.5,0),(X1+.5,H),(X0-.5,H)],[DRS],.9,wp.m,(0,Y1+.45,0))
    ch=worn('ruch','#2A242C','#5A4A44',.35,1.6,.95); bk=parquet('rubk','#A8503A','#BE6448',.55,1.3,.8)
    n=len(DRS)      # bricks and burnt edge along the hole
    for i in range(n):
        (x0,z0),(x1,z1)=DRS[i],DRS[(i+1)%n]; d=math.dist((x0,z0),(x1,z1))
        for j in range(max(1,int(d/.55))):
            t=(j+.5)/max(1,int(d/.55)); x,z=x0+(x1-x0)*t,z0+(z1-z0)*t
            if z<.2: continue
            b=box('rub',(r.uniform(.5,.9),r.uniform(.7,1.15),r.uniform(.26,.42)),bk if r.random()<.55 else ch,(x+r.uniform(-.12,.12),Y1+.45+r.uniform(-.1,.1),z+r.uniform(-.1,.1)),bev=.04); b.rotation_euler=(r.uniform(-.1,.1),r.uniform(-.25,.25),r.uniform(-.1,.1))
    for i in range(70): x=r.gauss(0,5.2); y=r.uniform(4.4,8.6) if r.random()<.6 else r.uniform(9.8,14.); s=r.uniform(.25,.62); b=box('rbl',(s*1.7,s*1.1,s*.7),bk if r.random()<.6 else ch,(x,y,s*.3),bev=.05); b.rotation_euler=(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,3))
    for x,y,a,l in((-7.6,6.9,.35,5.6),(6.9,7.2,-.6,4.8),(9.6,5.2,1.1,4.2)): b=box('bem',(l,.5,.5),ch,(x,y,.55),bev=.05); b.rotation_euler=(0,.09,a)
    [box('bmc',(.7,21.4,.8),wd('#6A4528','#8C603A','Y') if x!=0 else ch,(x,-1.7,H-.35),bev=.05) for x in(-9,0,9)]
    # what is left of the furniture: a television without its middle, a lamp that bows, pictures that hang crooked, a bookcase, a plant that is only sticks
    box('tvc',(5.2,1.9,2.2),wd('#6E4A2E','#8E6642'),(-10.4,7.2,1.1),bev=.08); box('tvb',(4.6,.35,3.0),fl('#1C1A22',.5),(-10.5,7.4,3.7),bev=.12).rotation_euler=(0,.10,.1); o=face_quad('tvq',(-10.5,7.15,3.7),4.1,2.5,'S',fl('#33303C',.2,spec=.8)); mesh('tvh',[(-10.6+1.0*C_(a)*(1+.3*(i%2)),7.12,3.7+.8*S_(a)*(1+.3*(i%2))) for i,a in enumerate(np.linspace(0,math.tau,17)[:-1])],[tuple(range(16))],fl('#0A0910',1.),None,False)
    tube('lms',[(11.9,6.6,0),(11.9,6.6,5.4),(11.2,6.2,7.4),(10.0,5.6,7.6)],.12,ch); revolve('lmh',[(.7,.9),(1.6,-.8),(1.5,-.8),(.6,.9)],pt('#5A4A40',.8,.95),None,30).location=(9.6,5.5,7.0); revolve('lmb',[(.001,0),(1.1,0),(1.1,.2),(.001,.3)],ch,None,28).location=(11.9,6.6,0)
    for x,z,w,h,k,a in((-10.6,8.9,2.8,2.1,0,.22),(11.6,9.4,2.3,1.8,2,-.16)):
        fr=frame(x,Y1-.05,z,w,h,art(k),'S','#5A3A24'); 
    bookcase(12.9,-7.4,4.6,8.6,4,3) ; pot(-12.2,3.2,0,1.05,3,'#8A5A40'); [tube('stk',[(-12.2,3.2,1.8),(-12.2+q*.7,3.2+.3*q,4.2+abs(q)),(-12.2+q*1.6,3.0,5.6)],[.09,.05,.02],ch) for q in(-1,-.3,.4,1.)]
    rug(0,-1.6,15.,8.6,'#8C3A34','#D8C49A','#3F5A62'); [mesh('hol',[(x+a*C_(t)*(1+.12*S_(3*t)),y+b*S_(t),.045) for t in np.linspace(0,math.tau,22)[:-1]],[tuple(range(21))],fl('#1E1A20',1.),None,False) for x,y,a,b in((3.6,1.2,2.6,1.4),(-4.9,-3.6,1.5,.9),(8.6,-5.2,1.2,.8))]
    # the garden behind it
    gr=M('rugr',paint,hx('#5C9E3C'),hx('#8CC656'),.95,.30); F=spl2(footp(1.),5); x0,y0=FOOT; c=D.curves.new('gdn','CURVE'); c.dimensions='2D'; c.fill_mode='FRONT'
    for P in([(-90,Y1+.9),(90,Y1+.9),(90,130),(-90,130)],[(x0+x,y0+y) for x,y in F]):
        s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for p,(x,y) in zip(s.points,P): p.co=(x,y,0,1)
    o=link(D.objects.new('gdn',c),None); c.materials.append(gr); o.location=(0,0,-.05)
    m=len(F); mesh('fpw',[(x0+x,y0+y,z) for x,y in F for z in(-.05,-1.5)],[(2*i,2*i+1,(2*i+3)%(2*m),(2*i+2)%(2*m)) for i in range(m)],worn('mud','#6A4A30','#8A6442',.5,1.5,.95),None,False); mesh('fpf',[(x0+x,y0+y,-1.5) for x,y in F],[tuple(range(m))],fl('#2F8FA8',.4),None,False)
    for i in range(m):
        x,y=F[i]; k=1.06; sphere('fpe',1,rocky('fpe_','#5A4430','#7A5E40','#8E7450',.8),None,(x0+x*k,y0+y*k,-.02),(r.uniform(.42,.7),r.uniform(.38,.6),r.uniform(.16,.30)),9) if i%2==0 else None
    tufts('rutf',lambda x,y:-.05,(-30,30,Y1+1.4,60),5200,M('lg1',paint,hx('#4F9A3A'),hx('#A2D860'),.8,1.),(.25,.62),5,lambda x,y:math.hypot((x-x0)/6.2,(y-y0)/6.4)>1)
    [treer(x,y,0,s,int(abs(x)+y),0) for x,y,s in((-22,36,1.25),(25,40,1.35),(-40,48,1.4),(44,46,1.3))]; wt=pt('#F8F4EA',.95,.45); [box('pk',(.62,.16,2.5),wt,(x,52,1.2),bev=.05) for x in np.arange(-60,60,1.0)]; [box('pkr',(120,.14,.3),wt,(0,52.1,z),bev=.02) for z in(.7,1.8)]
    [facade(x,150,17,h*.8,c_,'S',seed=int(abs(x))+9,roof=('#8A4A3A','#5F6F7F')[i%2]) for i,(x,h,c_) in enumerate(((-70,17,'#B8D0D8'),(-40,20,'#E8B49A'),(-12,16,'#E8D8B0'),(20,21,'#C9D8B4'),(56,18,'#D8C0C8')))]
    W['skies']=dict(day=skydome('rusd',[(0,(74,156,236)),(1,(206,232,248))],1.1,(253,253,255),5,R=200,z1=130),night=stars('rusn',[(0,(7,10,34)),(.6,(16,24,66)),(1,(40,54,108))],1.0,1500,.5),grey=skydome('rusg',[(0,(120,134,160)),(1,(190,200,214))],1.0,(206,212,224),9,R=200,z1=130))
    W['sea']=dict(z=-.62,amp=.05,deep='#1E9AB8',top='#7FDDE8',sky='#D8F4F8',foam=.2)
    sun(W,(-.42,-.62,-.60),5.); _lamp(W,'fill','AREA',(0,-3,H-.6),(0,0,0),900,(1,.95,.88),(20,16)); _lamp(W,'hl','AREA',(0,Y1+3.4,8.5),(math.radians(-62),0,0),900,(.86,.93,1.),(13,8)); _lamp(W,'nl','POINT',(-9.5,-5,7.4),(0,0,0),0,(1,.72,.40),(.6,)); return _finish(W,(.66,.76,.95),.6)
def l_ruin(W,m):
    n=m=='night'; g=m=='grey'; _pick(W,'night' if n else 'grey' if g else 'day'); _set(W,'sun',.35 if n else .7 if g else 5.2,(.55,.66,1.) if n else (.85,.9,1.) if g else (1,.90,.74)); _set(W,'fill',95 if n else 420 if g else 2300,(.50,.60,1.) if n else (.86,.9,1.) if g else (1,.95,.88)); _set(W,'hl',260 if n else 560 if g else 1500,(.5,.62,1.) if n else (.86,.93,1.)); _set(W,'nl',520 if n else 0); _bg(W,(.16,.22,.46) if n else (.60,.66,.78) if g else (.66,.76,.95),.34 if n else .5 if g else .9)
# ================================================================ the swimming pool
PL=(-20.,20.,-2.,16.)
def bath():
    W={}; X0,X1,Y0,Y1=PL; r=random.Random(8); tl=checker('btl','#EAF4F4','#CFE6E8',2.0,.25); ti=checker('bti','#4FC4D8','#7ADCE6',1.0,.2)
    for x0,x1,y0,y1 in((-70,X0,-60,70),(X1,70,-60,70),(X0,X1,-60,Y0),(X0,X1,Y1,70)): box('dck',(x1-x0,y1-y0,.3),tl if abs(y0)<61 and x1-x0<200 else tl,((x0+x1)/2,(y0+y1)/2,-.15),bev=0)
    for w,d,x,y in((X1-X0,.3,0,Y0-.1),(X1-X0,.3,0,Y1+.1),(.3,Y1-Y0,X0-.1,7),(.3,Y1-Y0,X1+.1,7)): box('pwl',(w,d,6),ti,(x,y,-3.05),bev=0); 
    box('pfl',(X1-X0,Y1-Y0,.2),ti,(0,7,-6),bev=0); ed=pt('#F6F8F8',.95,.4); [box('ped',(w,d,.5),ed,(x,y,.12),bev=.12) for w,d,x,y in((X1-X0+2.2,1.1,0,Y0-.55),(X1-X0+2.2,1.1,0,Y1+.55),(1.1,Y1-Y0,X0-.55,7),(1.1,Y1-Y0,X1+.55,7))]
    st=fl('#C8D2DA',.2,spec=.9); [tube('pld',[(x+q*.8,Y1+1.4,0),(x+q*.8,Y1+1.2,2.4),(x+q*.8,Y1-.4,2.4),(x+q*.8,Y1-.5,-3)],.10,st) for x in(-14,14) for q in(-1,1)]
    # a tower to jump from, the lifeguard's chair, cabins with stripes, parasols, loungers, a snack bar
    bl=pt('#3F8FC8',.9,.4); [box('dtw',(.6,.6,11),bl,(23.6+a*1.5,7+b*1.6,5.5),bev=.06) for a in(-1,1) for b in(-1,1)]; box('dtp',(9.6,3.6,.35),pt('#F6F1E4'),(20.6,7,11.1),bev=.08); box('dtb',(4.4,1.5,.16),fl('#F0F4F6',.4),(14.8,7,11.3),bev=.05); [box('dts',(.3,3.2,.2),bl,(25.0,7,.9+i*1.0),bev=.03) for i in range(10)]; [tube('dtr',[(25.2,7+q*1.7,11.2),(25.2,7+q*1.7,13.6),(17.8,7+q*1.7,13.6),(17.8,7+q*1.7,11.2)],.09,st) for q in(-1,1)]
    rd=pt('#E2453C',.9,.5); [tube('lgc',[(-24.6+a*1.5,2+b*1.5,0),(-24.6+a*1.0,2+b*1.0,6.6)],.17,wd('#E8E0D0','#F6F0E2')) for a in(-1,1) for b in(-1,1)]; box('lgs',(2.6,2.4,.3),rd,(-24.6,2,6.7),bev=.08); box('lgb',(.3,2.4,3.),rd,(-25.8,2,8.2),bev=.1); [box('lgt',(.2,2.0,.2),wd('#E8E0D0','#F6F0E2'),(-23.2-.12*i,2,1.2+i*1.4),bev=.02) for i in range(4)]
    for i in range(9): x=-32+i*7.6; c=('#E2453C','#F2B23C','#3F8FC8','#4FA06A')[i%4]; box('cab',(6.2,4.2,9),pt(c,.94,.7),(x,34,4.5),bev=.06); [box('cas',(.62,.1,8.6),pt('#F8F4EA'),(x-2.6+j*1.24,31.86,4.4),bev=.02) for j in range(5)]; box('cad',(2.8,.12,6.6),pt('#F8F4EA'),(x,31.8,3.5),bev=.05); mesh('car',[(x-3.6,31.2,9),(x+3.6,31.2,9),(x,31.2,12.2),(x-3.6,36.6,9),(x+3.6,36.6,9),(x,36.6,12.2)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],pt('#F8F4EA',.9),None,False)
    for i,(x,y) in enumerate(((-15,23),(-3,24.5),(9,23),(20,25),(-30,16),(31,20),(-17,-13),(17,-13.5))):
        c=('#E2453C','#F2B23C','#3F8FC8','#4FA06A')[i%4]; tube('pps',[(x,y,0),(x,y,8.6)],.12,wt_()); revolve('ppr',[(.001,2.0),(1.8,1.3),(3.6,.2),(3.6,.0),(1.8,1.1),(.001,1.8)],stripes('ppm%d'%(i%4),c),None,40).location=(x,y,7.2); box('lou',(2.0,5.2,.3),pt('#F8F4EA'),(x+3.2,y,1.1),bev=.08); box('lou2',(2.0,.3,2.8),pt('#F8F4EA'),(x+3.2,y+2.8,2.3),bev=.08).rotation_euler=(-.5,0,0); box('tow',(1.8,4.6,.1),pt(c),(x+3.2,y,1.32),bev=.03); [box('lol',(.14,.14,1.),st,(x+3.2+a*.8,y+b*2.1,.5),bev=.02) for a in(-1,1) for b in(-1,1)]
    for i in range(3): [sphere('bal',.42,fl(('#E2453C','#F6F1E4')[j%2],.4),None,(X0+1+j*1.05,2.5+i*4.5,-.55),seg=12) for j in range(37)] if i!=9 else None
    [treeb(x,y,s,int(abs(x)+y),0) for x,y,s in((-52,44,1.7),(-36,48,1.9),(-18,46,1.6),(4,49,1.8),(24,46,1.7),(44,48,1.9),(60,42,1.6),(-56,8,1.7),(56,4,1.8))]; [facade(x,66,20,h,c,'S',seed=int(abs(x))+2) for x,h,c in((-60,22,'#E8D0A8'),(-34,27,'#D8A89A'),(-8,23,'#C8D8D0'),(18,28,'#E8C890'),(44,24,'#D8C8D8'))]
    im=board('SWIMMING POOL',18,2.6,(250,248,240),(40,110,160),'latin',.72); face_quad('psq',(0,31.1,13.2),18,2.6,'S',im); box('psb',(18.6,.3,3.1),bl,(0,31.4,13.2),bev=.08)
    W['skies']=dict(day=skydome('btd',[(0,(56,146,236)),(1,(200,232,250))],1.1,(253,253,255),6,R=200,z1=130)); W['sea']=dict(z=-.7,amp=.16,deep='#1597BE',top='#6FDCEA',sky='#DDF6FA',foam=.35); sun(W,(-.46,.50,-.62),5.6); return _finish(W,(.64,.78,.98),.95)
def wt_(): return pt('#F8F4EA',.95,.45)
def stripes(name,c):
    m=N(name); g=m.n('TexCoord').outputs['Object']; w=m.n('SeparateXYZ'); m.l(g,w.inputs[0]); at=m.n('Math',operation='ARCTAN2'); m.l(w.outputs[1],at.inputs[0]); m.l(w.outputs[0],at.inputs[1]); mu=m.n('Math',operation='MULTIPLY'); mu.inputs[1].default_value=4.; m.l(at.outputs[0],mu.inputs[0]); s=m.n('Math',operation='SINE'); m.l(mu.outputs[0],s.inputs[0]); m.l(m.ramp(s.outputs[0],[(.0,hx(c)),(.49,hx(c)),(.51,hx('#F8F4EA')),(1,hx('#F8F4EA'))]),m.p.inputs['Base Color']); m.set(Roughness=.8); return m.m
def l_bath(W,m): _pick(W,'day')
# ================================================================ the gorge in the storm
def gz(x,y):
    """the ground: two high sides (z=0) and the deep gorge between them"""
    k=16.5+2.2*S_(y*.21)+1.4*S_(y*.53+1); d=abs(x)-k; e=max(0.,min(1.,-d/7.+0.)); e=e*e*(3-2*e); road=abs(y)<6.5; h=(1.1*nz2(x,y,.5)+.9*nz2(x*2,y*2,.5))*(0. if road else min(1.,(abs(y)-6.5)/8.))+(max(0.,abs(y)-20.)*.10); return h*(1-e)-40.*e-.12
def gorge():
    W={}; r=random.Random(6); rk=rocky('gok','#4E4A52','#6E6A70','#8A868C',.30,.95,.8); gr=M('gog',paint,hx('#3F6038'),hx('#5E7E48'),.95,.25)
    field('gof',gz,-130,130,-70,110,210,120,gr)
    field('gof2',lambda x,y:gz(x,y)+(.16 if gz(x,y)<-.9 else -.5),-21,21,-70,110,64,150,rk)
    for i in range(240): y=r.uniform(-60,96); sd=r.choice((-1,1)); k=16.5+2.2*S_(y*.21)+1.4*S_(y*.53+1); z=r.uniform(-38,-1.2); x=sd*(k-1.0-3.4*(-z/40)**.6+r.uniform(-1.2,.6)); s=r.uniform(1.8,4.6); o=sphere('gos',1,rk,None,(x,y,z),(s*.8,s*r.uniform(.7,1.3),s*r.uniform(.6,1.2)),12); o.rotation_euler=(r.random(),r.random(),r.random())
    # the old bridge: stone piers, iron girders, planks; the middle is gone, its ends hang down
    st=slabs('gst','#8A8078','#A49A90',1.0,2.0); ir=fl('#5A4A46',.5,spec=.5); pl=wd('#5A4636','#7A6048','Y')
    for sd,xe in((-1,-5.5),(1,9.0)):
        xa=sd*19; [box('gpr',(4.4,11.4,12),st,(sd*17.6,0,-6.4),bev=.12)]; [box('gpt',(1.8,1.8,7.6),st,(sd*17.4,q*5.6,3.4),bev=.1) for q in(-1,1)]; [sphere('gpb',1.1,st,None,(sd*17.4,q*5.6,7.6),seg=14) for q in(-1,1)]
        L=abs(xe-xa); n=int(L/1.05)
        for i in range(n): x=xa+(xe-xa)*(i+.5)/n; b=box('gpl',(.94,9.6,.3),pl,(x,0,-.16),bev=.03); (i>n-3) and b.__setattr__('rotation_euler',(r.uniform(-.1,.1),r.uniform(-.2,.2)*sd,r.uniform(-.12,.12)))
        for q in(-1,1):
            tube('gir',[(xa,q*4.9,-.7),(xe,q*4.9,-.7)],.42,ir); tube('gir',[(xa,q*5.2,3.3),(xe+sd*1.2,q*5.2,3.3)],.20,ir); [tube('gir',[(xa+(xe-xa)*j/6,q*5.1,-.4),(xa+(xe-xa)*j/6,q*5.2,3.3)],.15,ir) for j in range(6)]; [tube('gir',[(xa+(xe-xa)*j/6,q*5.1,-.4),(xa+(xe-xa)*(j+1)/6,q*5.2,3.2)],.10,ir) for j in range(5)]
            tube('grg',[(xe,q*4.9,-.7),(xe-sd*1.4,q*5.0,-2.2),(xe-sd*1.7,q*5.1,-5.2)],.30,ir); tube('grc',[(xe,q*5.2,3.3),(xe-sd*2.4,q*5.5,.4),(xe-sd*2.1,q*5.4,-7.0)],.09,ir)
        for j in range(5): b=box('gpl2',(.9,r.uniform(4,8.6),.28),pl,(xe-sd*(.4+.5*j),r.uniform(-1.4,1.4),-1.0-1.5*j),bev=.03); b.rotation_euler=(r.uniform(-.4,.4),sd*r.uniform(.7,1.3),r.uniform(-.3,.3))
    for sd in(-1,1): x0,x1=(sd*19,sd*130); box('grd',(abs(x1-x0),9.4,.12),worn('grdm','#4A4A56','#3A3A44',.3,.6,.7),((x0+x1)/2,0,.0),bev=0); [box('grs',(3.4,.34,.03),fl('#D8D4C8',.8),(sd*(23+i*7.2),0,.08),bev=0) for i in range(14)]; [box('gfp',(.5,.5,3.0),wd('#4A3A2E','#6A5442'),(sd*(22+i*5.2),q*7.2,1.4),bev=.05) for i in range(18) for q in(-1,1)]; [tube('gfr',[(sd*22,q*7.2,z),(sd*110,q*7.2,z)],.12,wd('#4A3A2E','#6A5442')) for q in(-1,1) for z in(1.3,2.5)]
    [fir(x,y,gz(x,y)-.4,s,int(abs(x*3)+abs(y)),0.) if y>0 or abs(x)>62 else None for x,y,s in [(r.choice((-1,1))*r.uniform(28,110),r.uniform(14,90) if k%3 else r.uniform(-34,-15)-0,r.uniform(1.0,1.9)) for k in range(46)]]
    W['skies']=dict(storm=skydome('gst_',[(0,(16,20,44)),(.55,(38,46,82)),(1,(84,96,134))],.95,(60,68,104),9,R=220,z1=150)); W['sea']=dict(z=-36.,amp=.9,deep='#14283E',top='#3E6480',sky='#8AA0BE',foam=1.); sun(W,(-.42,.40,-.66),1.7,(.60,.72,1.)); _lamp(W,'gl','AREA',(-14,-22,26),(math.radians(42),0,-.2),5200,(.56,.68,1.),(30,14)); return _finish(W,(.30,.38,.64),.95)
def l_gorge(W,m): _pick(W,'storm')
# ================================================================ the old man's flat
def flat_():
    W={}; X0,X1,Y0,Y1,H=-9,9,-9.6,7,11.2; room(X0,X1,Y0,Y1,H,'#C9B48E','#8A6A4C',3.8,parquet('flf','#6E4A2C','#8A6240',.9,4.2,.5),[('N',1.6,8.4,3.6,9.8,'win','#6F8A7A'),('W',-4.4,4.2,0,9.,'door',None)],trim='#E6DAC2',ceil='#DDD2BE'); w=wd('#5E3E26','#7E5A38')
    e=empty('fb'); e.location=(-6.2,3.0,0); box('fb1',(4.4,7.4,.5),w,(0,0,1.7),e,.08); box('fb2',(4.2,7.0,.8),pt('#F4EEE0',.95,.9),(0,0,2.2),e,.25); box('fb3',(4.6,.35,4.6),w,(0,3.8,2.4),e,.12); box('fb4',(4.6,.35,2.8),w,(0,-3.8,1.6),e,.12); box('fb5',(3.2,1.5,.7),pt('#FFFFFF',.95,.9),(0,2.7,2.8),e,.32); box('fb6',(4.6,4.6,.4),pt('#5F7F8A',.8,.95),(.1,-1.0,2.6),e,.18)
    table(6.6,-2.6,3.4,4.4,3.7,w); chair(4.0,-2.6,-math.pi/2,w); bookcase(7.9,4.4,3.4,8.4,5,9); [box('nbk',(1.0,1.3,.22),pt(('#4A5A6A','#7A4A3A','#5A6A4A')[i%3]),(6.9,-3.9,3.85+i*.24),bev=.03).__setattr__('rotation_euler',(0,0,.15*S_(i*2))) for i in range(8)]; tlamp(6.6,-1.2,3.7,True,'#F2D9A0','#6A5A4A')
    tube('hst',[(-8.2,-1.2,0),(-8.2,-1.2,7.6)],.13,w); [tube('hsh',[(-8.2,-1.2,7.2),(-8.2+.7*C_(a),-1.2+.7*S_(a),7.6)],.07,w) for a in(0,1.6,3.1,4.7)]; [frame(x,Y1-.05,z,w_,h_,art(k),'S','#5A3A24') for x,z,w_,h_,k in((-4.7,8.4,1.6,1.3,1),(6.9,9.6,1.4,1.1,3))]; rug(.6,-1.6,8.,5.6,'#6A4A5A','#D8C49A','#3F5A62'); clock_S(W,Vector((-6.9,Y1-.12,9.3)),.8); pot(-1.9,6.0,3.62,.45,5,'#A8603C')
    W['skies']=dict(night=outside('fls1',town_img(True,((14,20,54),(44,58,110)),12),1.,40,-10,30),dawn=outside('fls2',town_img(False,((120,170,226),(255,206,160)),12),1.2,40,-10,30)); _lamp(W,'fill','AREA',(0,-3,10.6),(0,0,0),420,(1,.92,.82),(14,12)); _lamp(W,'win','AREA',(1.6,6.6,7),(math.pi/2,0,0),420,(1,.86,.70),(8,6)); _lamp(W,'lp','POINT',(6.4,-1.6,6.6),(0,0,0),260,(1,.76,.46),(.4,)); sun(W,(-.30,-.80,-.34),3.2,(1,.74,.48)); return _finish(W,(.62,.62,.78),.42)
def l_flat(W,m): d=m!='night'; _pick(W,'dawn' if d else 'night'); _set(W,'fill',420 if d else 110,(1,.92,.82) if d else (.55,.64,1.)); _set(W,'win',420 if d else 90,(1,.86,.70) if d else (.5,.62,1.)); _set(W,'lp',200 if d else 420); _set(W,'sun',3.2 if d else 0); _bg(W,(.62,.62,.78) if d else (.18,.24,.48),.42 if d else .3)
# ================================================================ over the clouds at night
def abovn(): W=dream.above(); W['skies']['star']=stars('abns',[(0,(8,12,44)),(.55,(20,32,86)),(1,(66,84,150))],1.05,1700,.8); return W
def l_abovn(W,m):
    if m in('gold','day'): return dream.l_above(W,m)
    _pick(W,'star'); _set(W,'sun',1.7,(.62,.74,1.)); W['sun'].rotation_euler=Vector((.42,-.50,-.52)).to_track_quat('-Z','Y').to_euler(); _bg(W,(.24,.32,.66),.62)
_add('ruin',ruin,l_ruin,.10); _add('bath',bath,l_bath,-.05,1); _add('gorge',gorge,l_gorge,.16,1); _add('flat',flat_,l_flat); _add('abovn',abovn,l_abovn,.0,1)
