"""The village by the sea: cape (harbour), cliff (the road along the edge), spire (stairs inside the lighthouse), lantern (the lamp room), cottage (Grandpa's room), brine (the open sea).
The sea itself is alive (fx.py); sets only say where it is and which colours it has."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random
def rocky(name,c1,c2,c3,scale=.18,rough=.95,bump=.55):
    """rock and rough stone: three colours, cracks, a real relief"""
    m=N(name); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=scale,_Detail=9.,_Roughness=.62); m.l(g,n.inputs[0]); v=m.n('TexVoronoi',_Scale=scale*2.1); v.feature='DISTANCE_TO_EDGE'; m.l(g,v.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.75; m.l(m.ramp(n.outputs[0],[(.30,hx(c1)),(.50,hx(c2)),(.68,hx(c3))]),x.inputs[1]); m.l(m.ramp(v.outputs[0],[(.0,(.42,.40,.42)),(.06,(.86,.84,.84)),(.18,(1,1,1))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color'])
    b=m.n('Bump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.5; m.l(n.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); m.set(Roughness=rough); return m.m
def worn(name,c,under='#8A6A48',amt=.50,scale=1.6,rough=.6):
    """old paint: chips and stains, the wood or the brick comes through"""
    m=N(name); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=scale,_Detail=8.,_Roughness=.7); m.l(g,n.inputs[0]); n2=m.n('TexNoise',_Scale=scale*.22,_Detail=5.); m.l(g,n2.inputs[0]); h=hx(c); x=m.n('MixRGB'); m.l(m.ramp(n.outputs[0],[(amt+.12,(0,0,0)),(amt+.16,(1,1,1))]),x.inputs[0]); m.l(m.ramp(n2.outputs[0],[(.30,tuple(v*.74 for v in h)),(.62,h)]),x.inputs[1]); x.inputs[2].default_value=(*hx(under),1); m.l(x.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=rough); return m.m
def slabs(name,c1,c2,bw=3.2,l=5.2,wet=False):
    m=N(name); g=m.n('NewGeometry').outputs['Position']; b=m.n('TexBrick',offset=.5,_Scale=1.); m.l(g,b.inputs[0])
    for k,v in(('Color1',(*hx(c1),1)),('Color2',(*hx(c2),1)),('Mortar',(*[x*.40 for x in hx(c1)],1)),('Mortar Size',.05),('Brick Width',l),('Row Height',bw)): b.inputs[k].default_value=v
    n=m.n('TexNoise',_Scale=.30,_Detail=9.,_Roughness=.68); m.l(g,n.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.8; m.l(b.outputs[0],x.inputs[1]); m.l(m.ramp(n.outputs[0],[(.30,(.55,.55,.60)),(.46,(.86,.85,.85)),(.7,(1,1,1))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color']); m.l(m.ramp(n.outputs[0],[(.34,(.05,.05,.05) if wet else (.30,)*3),(.48,(.85,.85,.85))]),m.p.inputs['Roughness']); bu=m.n('Bump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.2; m.l(b.outputs[1],bu.inputs['Height']); bu.invert=True; m.l(bu.outputs[0],m.p.inputs['Normal']); return m.m
def field(name,f,x0,x1,y0,y1,n,m,mat):
    """a piece of land from a height function"""
    X=np.linspace(x0,x1,n); Y=np.linspace(y0,y1,m); V=[(x,y,f(x,y)) for y in Y for x in X]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m-1) for i in range(n-1)]; return mesh(name,V,F,mat)
def nz2(x,y,s=1.): return math.sin(x*.31*s+1.3*math.sin(y*.23*s))+.5*math.sin(y*.47*s+x*.19*s+2)+.25*math.sin(x*1.1*s+y*.9*s)
def tufts(name,f,area,n,mat,h=(.5,1.3),seed=1,keep=lambda x,y:True):
    """grass that stands: thousands of single blades, bent by the wind"""
    r=random.Random(seed); V=[];F=[]
    for _ in range(n):
        x,y=r.uniform(area[0],area[1]),r.uniform(area[2],area[3])
        if not keep(x,y): continue
        z=f(x,y); q=r.uniform(*h); a=r.uniform(.2,.7)*q; i=len(V); d=r.uniform(-.09,.09); V+=[(x-.07,y+d,z-.05),(x+.07,y-d,z-.05),(x+a*.45,y,z+q*.62),(x+a,y+.05,z+q)]; F+=[(i,i+1,i+2),(i+1,i+3,i+2)]
    return mesh(name,V,F,mat,None,False)
def treer(x,y,z=0,s=1.,seed=1,lean=.0,cols=('#2C6E3A','#3F8E44','#6DB24E','#A8CC58'),bark='#6B4E38',leaves=5200):
    """a tree as it grows: the trunk forks, branches fork again, every leaf is a leaf. lean: the wind of many years"""
    r=random.Random(seed); b=rocky('brk'+bark,'#3E2C20',bark,'#8F7256',1.6,.95,.8); tips=[]
    def grow(p,d,l,w,k):
        P=[p];
        for i in range(4): d=d+Vector((r.uniform(-.16,.16)+lean*.10,r.uniform(-.16,.16),r.uniform(-.02,.10))); d.normalize(); P.append(P[-1]+d*l/4)
        tube('trk',[tuple(q) for q in P],[w*(1-.09*i) for i in range(5)],b)
        if k==0: tips.extend([(P[i],d) for i in(2,3,4)]); return
        n=3 if k>2 else r.choice((2,3))
        for j in range(n): a=j/n*6.28+r.uniform(-.5,.5); e=(d*.86+Vector((math.cos(a),math.sin(a),0))*r.uniform(.50,.78)+Vector((lean*.35,0,.10))); e.normalize(); grow(P[-1]-d*l*.04*j,e,l*r.uniform(.62,.80),w*.60,k-1)
    grow(Vector((x,y,z-.3)),Vector((lean*.35,0,1)),4.2*s,.62*s,4); L=[[],[],[],[]]; FF=[[],[],[],[]]; zz=[t[0].z for t in tips]; lo,hi=min(zz),max(zz)
    for _ in range(leaves):
        t,d=r.choice(tips); c=t+Vector((r.gauss(0,.62),r.gauss(0,.62),r.gauss(.1,.46)))*s; k=min(3,max(0,int((c.z-lo)/(hi-lo+.1)*2.6+r.uniform(-.4,1.)))); u=Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.7,.35))).normalized(); w=u.cross(Vector((r.uniform(-1,1),r.uniform(-1,1),1))).normalized(); q=r.uniform(.24,.40)*s; V,F=L[k],FF[k]; i=len(V); m_=c+u*q*.55-Vector((0,0,.05*s)); V+=[tuple(c),tuple(m_+w*q*.30),tuple(c+u*q*1.25-Vector((0,0,.10*s))),tuple(m_-w*q*.30)]; F.append((i,i+1,i+2,i+3))
    for k in range(4): mesh('lfr%d'%k,L[k],FF[k],M('lfc'+cols[k],paint,tuple(v*.84 for v in hx(cols[k])),hx(cols[k]),.6,1.2),None,False)
def rope(P,r=.10,c='#C9A66B',sag=0.): P=[Vector(p) for p in P]; Q=[]; [Q.append(P[0].lerp(P[-1],t)-Vector((0,0,sag*4*t*(1-t)))) for t in np.linspace(0,1,14)] if len(P)==2 else Q.extend(P); return tube('rp',[tuple(q) for q in Q],r,rocky('ropem','#8F7040',c,'#E2C894',5.,.95,.9))
def coil(x,y,z=0,r=.9,n=4,c='#C9A66B'): [tube('rc',[(x+(r-.02*i)*math.cos(a),y+(r-.02*i)*math.sin(a),z+.10+.17*i) for a in np.linspace(0,6.28,19)[:-1]],.10,rocky('ropem','#8F7040',c,'#E2C894',5.,.95,.9),None,True) for i in range(n)]
def bollard(x,y,z=0,rp=True):
    revolve('bol',[(.001,0),(.62,0),(.62,.12),(.36,.22),(.34,1.1),(.56,1.35),(.58,1.62),(.40,1.78),(.001,1.82)],worn('bolm','#2B3442','#8A4A2C',.52,1.8,.5),None,26).location=(x,y,z); rp and [tube('rc',[(x+.46*math.cos(a),y+.46*math.sin(a),z+.45+.17*i+.06*math.sin(a)) for a in np.linspace(0,6.28,15)[:-1]],.09,rocky('ropem','#8F7040','#C9A66B','#E2C894',5.,.95,.9),None,True) for i in range(3)]
def tyre(x,y,z,r=1.0,face='N'): m=rocky('rub','#1C1C22','#2A2A32','#3A3A44',2.,.9,.4); P=[(x+r*math.cos(a),y,z+r*math.sin(a)) if face in 'NS' else (x,y+r*math.cos(a),z+r*math.sin(a)) for a in np.linspace(0,6.28,21)[:-1]]; tube('tyr',P,.30,m,None,True)
def crate(x,y,z=0,rot=0,w=2.2,d=1.5,h=.8,fill=None,c=('#9A6A3C','#C2905A'),seed=1):
    e=empty('cr'); e.location=(x,y,z); e.rotation_euler=(0,0,rot); m=wd(*c); [box('crs',(w,.09,h*.27),m,(0,q*d/2,h*(.17+.33*i)),e,.02) for q in(-1,1) for i in range(3)]; [box('crs',(.09,d,h*.27),m,(q*w/2,0,h*(.17+.33*i)),e,.02) for q in(-1,1) for i in range(3)]; [box('crp',(.16,.16,h),m,(a*(w/2-.1),b*(d/2-.1),h/2),e,.02) for a in(-1,1) for b in(-1,1)]; box('crb',(w,d,.08),m,(0,0,.05),e,.01); r=random.Random(seed)
    if fill=='fish':
        box('ice',(w-.2,d-.2,h*.55),rocky('icem','#CFE6F2','#E6F4FA','#FFFFFF',3.,.35,.5),(0,0,h*.36),e,.03)
        for i in range(9): f=empty('fs',e); f.location=(-w*.36+(i%5)*w*.18,(-.25+.5*(i//5))*d*.8,h*.72+.04*(i%3)); f.rotation_euler=(0,.1,r.uniform(-.5,.5)+1.57); m2=fl(('#9FB6C6','#C98A78','#7FA0B4')[i%3],.25,spec=.8); sphere('fsb',1,m2,f,(0,0,0),(.62,.17,.20),14); mesh('fst',[(-.55,0,0),(-.92,0,.24),(-.80,0,0),(-.92,0,-.24)],[(0,1,2,3)],m2,f); sphere('fse',.05,fl('#101018',.2),f,(.44,-.13,.05),seg=8)
    if fill=='floats': [sphere('flt',.33,fl(('#E8642E','#F2C23C','#E8E2D2')[i%3],.45),e,(-w*.32+(i%4)*w*.21,-.3+.55*(i//4),h*.85+.1*(i%2)),seg=14) for i in range(8)]
    if fill=='ropes': [tube('rc',[(.55*math.cos(a)+.1*i,.45*math.sin(a),h*.6+.15*i) for a in np.linspace(0,6.28,15)[:-1]],.09,rocky('ropem','#8F7040','#C9A66B','#E2C894',5.,.95,.9),e,True) for i in range(4)]
    return e
def net(P,Q,h,c='#3E7F6A',n=22,m=10,sag=.5,seed=1,floats=True):
    """a fishing net hung over a rail from P to Q"""
    r=random.Random(seed); P,Q=Vector(P),Vector(Q); mt=fl(c,.8); g=[[P.lerp(Q,i/n)+Vector((r.uniform(-.06,.06),.18*math.sin(i*.9+j*.5)+.05*j*math.sin(i*.4),-h*j/m*(1+.10*math.sin(i*.7+seed))-sag*4*(i/n)*(1-i/n)*.2)) for j in range(m+1)] for i in range(n+1)]
    for i in range(n): 
        for j in range(m):
            a,b=(g[i][j],g[i+1][j+1]); tube('nt',[tuple(a),tuple(b)],.022,mt); a,b=(g[i+1][j],g[i][j+1]); tube('nt',[tuple(a),tuple(b)],.022,mt)
    if floats: [sphere('flt',.26,fl(('#E8642E','#F2C23C')[i%2],.45),None,tuple(g[i][m]),seg=12) for i in range(0,n+1,3)]
def netheap(x,y,z=0,s=1.,c='#3E7F6A',seed=1):
    r=random.Random(seed); o=sphere('nh',1,rocky('nhm'+c,'#1F4A40',c,'#7FB8A0',2.6,.95,1.),None,(x,y,z+.25*s),(1.9*s,1.4*s,.85*s),30); mt=fl(c,.8)
    for i in range(26): a=r.uniform(0,6.28); q=r.uniform(.5,1.); P=[(x+1.95*s*q*math.cos(a+t),y+1.45*s*q*math.sin(a+t),z+.3*s+.86*s*math.sqrt(max(0,1-q*q))+.05) for t in np.linspace(0,1.3,6)]; tube('nt',P,.03,mt)
    [sphere('flt',.24*s,fl(('#E8642E','#F2C23C','#EDE7D8')[i%3],.45),None,(x+1.7*s*math.cos(i*1.1),y+1.25*s*math.sin(i*1.1),z+.35*s+.3*s*(i%2)),seg=12) for i in range(6)]
def barrel(x,y,z=0,s=1.,c=('#7A4A26','#A06A3A')): o=revolve('brl',[(.001,0),(.62,0),(.78,.55),(.82,1.05),(.78,1.55),(.62,2.1),(.52,2.1),(.52,1.95),(.001,1.95)],wd(*c,'Z'),None,28); o.location=(x,y,z); o.scale=(s,)*3; [tube('hop',[(x+q*s*math.cos(a),y+q*s*math.sin(a),z+h*s) for a in np.linspace(0,6.28,23)[:-1]],.045*s,fl('#3A3F4A',.4),None,True) for q,h in((.70,.28),(.82,.85),(.82,1.28),(.69,1.84))]
def tower(x,y,z,s=1.,on=False):
    """the lighthouse from outside"""
    e=empty('lh'); e.location=(x,y,z); e.scale=(s,)*3; R=lambda h:5.4-1.9*(h/38)
    for i in range(7): a,b=i*38/7,(i+1)*38/7; revolve('lht',[(R(a),a),(R(b),b)],worn('lhr%d'%(i%2),('#D8402F','#F3EEE2')[i%2],('#B9A894','#A89C8C')[i%2],.56,.35,.75),e,56)
    box('lhd',(3.0,.6,5.6),worn('lhdr','#2F6F7F','#7A5A3C',.55,1.2),(0,-R(3)-.02,2.8),e,.1); box('lhd',(3.8,.5,6.2),pt('#E8E0CC'),(0,-R(3)+.12,3.1),e,.08); [box('lhs',(4.4+i*.9,1.0,.5),pt('#CFC6B4'),(0,-R(0)-.4-i*.9,.6-i*.5+.0),e,.05) for i in range(3)]
    for i,h in enumerate((10,18,26,33)): a=(.5,-.6,.2,-.3)[i]; q=empty('lw',e); q.rotation_euler=(0,0,a); box('lhw',(1.5,.5,2.3),pt('#E8E0CC'),(0,-R(h)+.05,h),q,.06); box('lhw',(1.05,.56,1.85),fl('#FFDFA0' if on else '#33506A',.15,2. if on else 0),(0,-R(h)+.02,h),q,.02)
    revolve('lhg',[(3.4,37.4),(5.4,38.2),(5.6,38.2),(5.6,38.7),(3.0,38.7)],pt('#E8E0CC'),e,48); st=fl('#2B3442',.4); [tube('lhr',[(5.4*math.cos(a),5.4*math.sin(a),38.7),(5.4*math.cos(a),5.4*math.sin(a),41.2)],.09,st,e) for a in np.arange(24)*6.2832/24]; [tube('lhr',[(5.4*math.cos(a),5.4*math.sin(a),h) for a in np.linspace(0,6.28,49)[:-1]],.09,st,e,True) for h in(40.0,41.2)]
    revolve('lhl',[(3.0,38.7),(3.0,40.0)],pt('#D8402F'),e,40); g=M('lhglass%d'%on,flat,(.98,.80,.42) if on else (.55,.74,.82),.08,9. if on else .15); revolve('lhl',[(2.8,40.0),(2.8,45.0)],g,e,40); [tube('lhl',[(2.86*math.cos(a),2.86*math.sin(a),40),(2.86*math.cos(a),2.86*math.sin(a),45)],.11,st,e) for a in np.arange(10)*.62832]; revolve('lhc',[(3.5,45),(3.5,45.5),(2.6,47.0),(.9,48.2),(.5,48.6),(.6,49.2),(.001,49.8)],worn('lhcap','#C23A2C','#6A3A2A',.56,.6),e,40); tube('lhp',[(0,0,49.6),(0,0,53)],.08,st,e); return e
SEA=dict(z=-3.6,amp=.22,deep='#0F6A92',top='#36B9C2',sky='#BFE4F0',foam=.8,lines=.8,dir=-.5,dusk=dict(deep='#3A4A78',top='#7A7FAE',sky='#E8B9A8',lines=.35,amp=.35),night=dict(deep='#0A1838',top='#1C3A66',sky='#2A3E6E',lines=.15,amp=.6,sun=(.5,.6,.9),foamc='#9FB6D8'),dawn=dict(deep='#4A7FA6',top='#8FC6CE',sky='#FFD9B8',lines=.5,amp=.16,sun=(1.,.75,.5)))
def capez(x,y):
    """the headland in the east"""
    k=max(0,min(1,(x-44)/40)); k=k*k*(3-2*k); f=max(0,min(1,(58-y)/14)) if y>40 else 1.; b=max(0,min(1,(y+16)/10)); return (lambda z:z-9*max(0,min(1,(y-9)/3))*max(0,min(1,(56-x)/9)))(-.4+27*k*f*(.35+.65*b)+nz2(x,y,.6)*1.3*k*f-(12*(1-f) if y>40 and x>44 else 0))
def cape():
    W={}; qs=slabs('quay','#B9AE9C','#A3988A',3.4,5.6); box('qy',(120,30,6),qs,(-8,-3,-3.0),bev=.0); box('qyb',(120,16,6),slabs('quay2','#C6B294','#B39E80',2.2,3.6),(-8,-26,-3.0),bev=0); st=rocky('kst','#8F8678','#B4AA98','#CFC6B4',.7,.9,.5)
    [box('ks',(3.9,1.5,.55),st,(-66+i*4,11.4,.12),bev=.12) for i in range(29)]; box('qw',(120,.6,7),rocky('qwm','#4E5A50','#7A7A6E','#9A9484',.4,.95,.8),(-8,12.1,-3.6),bev=0)      # the edge, the green wall under it
    for x in range(-60,50,11): bollard(x,10.2)
    [tyre(x,12.6,-1.5+.2*(x%3)) for x in range(-54,48,9)]; [tube('ldr',[(x+q*.7,12.7,1.2),(x+q*.7,12.7,-5)],.10,fl('#8A4A2C',.6)) for x in(-20,22) for q in(-1,1)]; [tube('ldr',[(x-.7,12.7,-4.6+i*.9),(x+.7,12.7,-4.6+i*.9)],.08,fl('#8A4A2C',.6)) for x in(-20,22) for i in range(6)]
    # nets drying, crates, barrels: a harbour is never tidy
    w=wd('#6E5138','#94714C')
    for x0,x1,y in((-30,-19,5.6),(17,27,6.6)): [tube('nr',[(x,y,0),(x,y,6.4)],.17,w) for x in(x0,(x0+x1)/2,x1)]; tube('nr',[(x0-.6,y,6.2),(x1+.6,y,6.2)],.13,w); net((x0,y,6.2),(x1,y,6.2),4.8,'#3E7F6A' if x0<0 else '#C0683E',26,9,.5,int(x0))
    netheap(-12,7.4,0,1.15,'#3E7F6A',2); netheap(30.5,4.6,0,1.,'#C0683E',3); netheap(-40,6,0,1.1,'#4A6FA0',4); coil(-3.4,8.6); coil(9.5,9.0,0,.8,3); coil(-34,8,0,.95,5)
    for i,(x,y,z,r_,f) in enumerate(((3.6,8.4,0,.1,'fish'),(3.9,8.5,.84,-.12,'fish'),(6.3,8.2,0,-.2,'floats'),(-15.8,8.6,0,.3,'ropes'),(13,7.8,0,.05,'fish'),(13.2,7.6,.84,.2,None),(-24,8.8,0,.15,'fish'),(-26.8,8.9,0,-.1,'floats'),(35,8.4,0,.3,None),(35.2,8.3,.84,.0,'fish'),(-46,8.6,0,.2,'fish'))): crate(x,y,z,r_,fill=f,seed=i,c=(('#9A6A3C','#C2905A'),('#4F7F8F','#6FA0AE'),('#A84A34','#C86A4E'))[i%3])
    for x,y in((10.4,6.4),(11.9,6.0),(-37.4,8.8),(39,6.4)): barrel(x,y)
    [(tube('oar',[(-27.6+i*.7,4.6,0),(-27.2+i*.7,5.5,8.4)],.09,wd('#A87A48','#CFA06A')),box('oab',(.5,.12,2.0),worn('oarp','#E8E0CC','#A87A48',.5),(-27.2+i*.7,5.55,8.8),bev=.05)) for i in range(2)]
    # an anchor, rusty, against a bollard
    rs=rocky('rust','#5A2E1C','#8A4A2C','#B86A3C',1.4,.85,.6); tube('anc',[(-49,8.4,.4),(-50.4,8.0,4.6)],.22,rs); tube('anc',[(-51.0,7.4,2.0),(-50.2,7.8,.7),(-48.9,8.3,.3),(-47.6,8.8,.7),(-46.9,9.2,2.0)],.24,rs); tube('anc',[(-51.4,8.6,4.1),(-49.3,7.4,4.1)],.13,rs)
    # the village behind: houses in many colours, close together, going up the hill
    H=[(-58,15,14,'#E8B0A0','#3F7F86'),(-44,12,17,'#F0D9A0','#B5533C'),(-31,13,13.5,'#9CC4C8','#3E5A7A'),(-17.5,14,18,'#F3ECDC','#2F6F7F'),(-4,12.5,14.5,'#D98F6E','#6A3F2E'),(9.5,14,17.5,'#B9D0A8','#A8472F'),(23,12,14,'#F2C27C','#3F7F86'),(36,13.5,18.5,'#C9B6D6','#4A3F6A')]
    for i,(x,w_,h,c,s) in enumerate(H): facade(x,-19,w_,h,c,'N',seed=i+31,shut=s,balc=i%2==0,roof=('#B5533C','#8A4636','#A85A3A')[i%3],what='home')
    for i,(x,w_,h,c) in enumerate(((-52,14,27,'#E9C9A8'),(-36,13,30,'#B8CCD8'),(-22,12,28,'#E8A890'),(-8,14,31,'#F0E2C0'),(7,12,29,'#A8C4B4'),(21,14,33,'#E6BE8E'),(37,13,31,'#D8C0C8'))): facade(x,-34,w_,h,c,'N',seed=i+61,shut='#4F6F8F',roof='#A85A3A',d=9)
    for x,sg,k,c,sc in((-31,'NET LOFT','tailor','#8FB4B8','#2F5F6F'),(-4,'FISH','fruit','#D98F6E','#A8472F'),(23,'ROPE & OIL','general','#E8B870','#3F6F4F')): shopf(x,-18.4,11.5,sg,k,c,sc,'N',11.6,seed=int(x)+50)
    # grass headland with the road and the lighthouse
    gr=M('gras',paint,hx('#47803C'),hx('#79A84C'),.95,.22); rk=rocky('clf','#6E6258','#9A8C7C','#C4B49C',.12,.95,1.); field('hd',capez,42,150,-40,60,60,56,gr); cl=field('cl',lambda x,y:capez(x,40)*(1-max(0,min(1,(y-40)/12)))-14*max(0,min(1,(y-40)/12))+nz2(x*3,y*3)*1.0,44,150,40,54,70,16,rk); tufts('gt',capez,(56,120,-18,40),5200,gr,(.8,2.0),3)
    rd=rocky('rdm','#A89070','#C4AC88','#DCC8A4',.5,.95,.3); P=[(40,-8),(50,-6),(60,2),(70,14),(82,20),(94,22)]; Q=[(*p,capez(*p)+.25) for p in kitbox.spl(np.array([(a,b,0) for a,b in P],float),40)[:,:2]]; V=[];F=[]
    for i,q in enumerate(Q): a=Q[min(39,i+1)]; b=Q[max(0,i-1)]; d=Vector((a[0]-b[0],a[1]-b[1],0)).normalized(); s_=Vector((-d.y,d.x,0))*2.6; V+=[tuple(Vector(q)-s_+Vector((0,0,.05))),tuple(Vector(q)+Vector((0,0,.25))),tuple(Vector(q)+s_+Vector((0,0,.05)))]
    for i in range(39): F+=[(i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4)]
    mesh('rd',V,F,rd); [box('gst',(.6,.6,1.7),fl('#F3EEE2',.8),(q[0]+1.2,q[1]+3.0,capez(q[0]+1.2,q[1]+3.0)+.6),bev=.12) for q in Q[8::3]]; W['tower']=tower(98,26,capez(98,26)-.5,.92); box('kc',(10,8,6),worn('kcm','#F3EEE2','#A89C8C',.58,.5),(88,30,capez(88,30)+2.4),bev=.1); mesh('kcr',[(82.4,25.6,capez(88,30)+5.2),(93.6,25.6,capez(88,30)+5.2),(93.6,34.4,capez(88,30)+5.2),(82.4,34.4,capez(88,30)+5.2),(82.4,30,capez(88,30)+9.2),(93.6,30,capez(88,30)+9.2)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],pt('#B5533C',.8,.9),None,False)
    treer(47,-13,0,1.25,5,.5); treer(-68,-9,0,1.35,8,.3)
    # the other side of the bay, far away
    for x,y,s,h in((-150,120,60,15),(-90,150,70,22),(10,170,80,18),(-200,90,70,20)): sphere('isl',s,pt('#7FA3A8',.94),None,(x,y,-s*.42*0-4),(1.4,.5,h/s),28)
    for x in(-26,2,30): streetlamp(x,-9.4,.78,face=1)
    [tube('wire',[(x0+(x1-x0)*t,-14.4,12.6-3.2*t*(1-t)) for t in np.linspace(0,1,10)],.05,fl('#2B2B38',.5)) for x0,x1 in((-37,-10),(3,30))]
    W['skies']=dict(day=skydome('cday',[(0,(70,150,232)),(1,(216,238,248))],1.1,(254,254,255),23),dusk=skydome('cdsk',[(0,(72,84,140)),(.5,(168,130,160)),(1,(246,190,150))],1.0,(206,170,180),27),dawn=skydome('cdwn',[(0,(120,170,220)),(.55,(236,206,196)),(1,(255,214,160))],1.12,(255,232,214),29),night=skydome('cngt',[(0,(8,12,36)),(1,(30,44,86))],.9,(38,48,84),31))
    W['sea']=SEA; sun(W,(.40,.46,-.66),5.4); return _finish(W,(.62,.74,.95),.95)
def _sky(W,m):
    for k,L in W['skies'].items(): [setattr(o,'hide_render',k!=m) for o in (L if isinstance(L,(list,tuple)) else [L])]
def l_sea(W,m):
    k=m if m in W['skies'] else 'night' if m in('night','storm','dark') else 'day'; _sky(W,k); e,c,b,s=dict(day=(5.4,(1,.86,.66),(.62,.74,.95),.95),dusk=(1.6,(1,.62,.46),(.52,.50,.72),.70),dawn=(4.2,(1,.72,.48),(.74,.70,.86),.85),night=(.55,(.55,.66,1.),(.16,.22,.46),.40))[k]; W['sun'].data.energy=e; W['sun'].data.color=c; W['bg'].inputs[0].default_value=(*b,1); W['bg'].inputs[1].default_value=s
    d=dict(day=(.40,.46,-.66),dusk=(.86,.20,-.26),dawn=(-.80,-.34,-.32),night=(.3,-.5,-.7))[k]; W['sun'].rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
# ================================================================ the road on the cliff
def clz(x,y): return -.15+(.5*nz2(x,y,.5) if y<-7 or y>8 else 0)*min(1,max(0,(abs(y)-7)/6))-(0 if y<16 else (y-16)**1.6*1.4)
def cliff():
    W={}; gr=M('gras',paint,hx('#47803C'),hx('#79A84C'),.95,.22); field('cf',clz,-150,170,-70,17,120,60,gr); field('cfr',lambda x,y:clz(x,16.9)-max(0,(y-16))*2.2+nz2(x*2.2,y*2.2)*1.1,-150,170,16.2,30,130,16,rocky('clf','#6E6258','#9A8C7C','#C4B49C',.12,.95,1.)); rd=rocky('rdm','#A89070','#C4AC88','#DCC8A4',.5,.95,.35); box('rd',(330,9.6,.3),rd,(10,0,-.08),bev=0); [box('rut',(330,.9,.04),rocky('rdm2','#8A7458','#A08A68','#B8A07C',.6,.95,.4),(10,y,.08),bev=0) for y in(-1.9,1.9)]
    r=random.Random(3); st=rocky('kst','#8F8678','#B4AA98','#CFC6B4',.7,.9,.5); [box('gst',(.8,.8,2.1),fl('#F3EEE2',.8) if i%2 else fl('#D8402F',.8),(-140+i*7,7.4,.8),bev=.16) for i in range(44)]; [rope([(-140+i*7,7.4,1.5),(-133+i*7,7.4,1.5)],.08,sag=.45) for i in range(43)]
    for i in range(46): x=r.uniform(-140,160); y=r.choice((r.uniform(-30,-8),r.uniform(9,14))); s=r.uniform(.3,1.2); o=sphere('rk',1,st,None,(x,y,clz(x,y)+s*.2),(s*1.3,s,s*.75),16)
    tufts('gt1',clz,(-60,80,9,16),5200,gr,(.7,1.9),4); tufts('gt2',clz,(-60,80,-30,-6),8200,M('gras2',paint,hx('#5F9440'),hx('#A9BC62'),.95,.4),(.6,1.8),5); fls=[fl(c,.7) for c in('#F2C23C','#E8E2F2','#E2705A')]
    for i in range(240): x,y=r.uniform(-50,70),r.choice((r.uniform(9,15),r.uniform(-26,-6.4))); z=clz(x,y); h=r.uniform(.6,1.3); tube('fst',[(x,y,z),(x+.2,y,z+h)],.02,gr); sphere('flw',.13,fls[i%3],None,(x+.2,y,z+h),(1,1,.6),8)
    for i in range(9): x=-120+i*33; tube('pol',[(x,-10,-.5),(x+.1,-10,17)],[.28,.18],wd('#5E4632','#7E6248','Z')); box('pol',(3.6,.25,.25),wd('#5E4632','#7E6248'),(x,-10,15.8),bev=.03); [sphere('iso',.16,fl('#DCEFF6',.1),None,(x+q*1.5,-10,16.1),seg=10) for q in(-1,0,1)]; [tube('wire',[(x+q*1.5+33*t,-10,16.2-2.*4*t*(1-t)*.5) for t in np.linspace(0,1,10)],.045,fl('#2B2B38',.5)) for q in(-1,0,1)]
    e=empty('sig'); e.location=(24,-7.6,0); tube('sg',[(0,0,0),(0,0,7)],.16,wd('#5E4632','#7E6248','Z'),e); box('sgb',(5.2,.24,1.3),worn('sgp','#F3EEE2','#8A6A48',.55),(.9,-.2,6.0),e,.05); face_quad('sgq',(24.9,-7.94,6.0),4.8,1.0,'S',board('LIGHTHOUSE',4.8,1.0,(240,234,220),(40,60,84),'latin',.6))
    for x,y,s,l in((-34,-22,1.5,.7),(48,-26,1.7,.6),(92,-20,1.4,.6)): treer(x,y,clz(x,y),s,int(x)+99,l,leaves=4200)
    W['tower']=tower(150,2,1.5,1.25); [sphere('isl',s,pt('#7FA3A8',.94),None,(x,y,-26),(1.4,.5,h/s),28) for x,y,s,h in((-60,190,70,20),(60,210,60,15))]
    W['skies']=dict(day=skydome('cday2',[(0,(70,150,232)),(1,(216,238,248))],1.1,(254,254,255),23),dusk=skydome('cdsk2',[(0,(64,76,132)),(.5,(156,122,156)),(1,(240,180,146))],1.0,(196,160,176),27),night=skydome('cngt2',[(0,(8,12,36)),(1,(30,44,86))],.9,(38,48,84),31)); W['sea']=dict(SEA,z=-24,amp=.5); sun(W,(.40,.46,-.66),5.4); return _finish(W,(.62,.74,.95),.95)
# ================================================================ inside: the stairs
STEP=22.5; RISE=.66; R0,R1=3.3,8.8                          # degrees and height of a step, open well, wall
def stz(a): return a/math.radians(STEP)*RISE                 # height of the stair at an angle (radians, counted from the bottom)
def spire(n=80):
    W={}; H=n*RISE+12; br=N('brw'); g=br.n('NewGeometry').outputs['Position']; no=br.n('TexNoise',_Scale=.5,_Detail=8.,_Roughness=.7); br.l(g,no.inputs[0]); n2=br.n('TexNoise',_Scale=.12,_Detail=4.); br.l(g,n2.inputs[0]); x=br.n('MixRGB'); br.l(br.ramp(no.outputs[0],[(.52,(0,0,0)),(.60,(1,1,1))]),x.inputs[0]); br.l(br.ramp(n2.outputs[0],[(.3,hx('#C9C0AE')),(.65,hx('#E9E2D2'))]),x.inputs[1]); x.inputs[2].default_value=(*hx('#A87A62'),1); br.l(x.outputs[0],br.p.inputs['Base Color']); b=br.n('Bump'); b.inputs['Strength'].default_value=.5; br.l(no.outputs[0],b.inputs['Height']); br.l(b.outputs[0],br.p.inputs['Normal']); br.set(Roughness=.9)
    wins=[(k,k*STEP+STEP/2) for k in range(5,n+6,11)]; V=[];F=[];na=64; nh=int(H/1.05); hole=set()
    for k,d in wins:
        z0=k*RISE+3.4; ia=int((d%360)/360*na); iz=int((z0+2)/H*nh); [hole.add(((ia+a)%na,iz+c)) for a in(0,1) for c in range(4)]
    for j in range(nh+1):
        for i in range(na): a=i/na*math.tau; V.append(((R1+.15)*math.cos(a),(R1+.15)*math.sin(a),j/nh*H-2))
    F=[(j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i) for j in range(nh) for i in range(na) if (i,j) not in hole]; mesh('twl',V,F,br.m); tr=pt('#D9CFB8')
    for i,j in hole: pass
    for k,d in wins:      # deep windows, with a lantern hook beside them
        ia=int((d%360)/360*na); iz=int((k*RISE+5.4)/H*nh); a=(ia+1)/na*math.tau; z=(iz+2)/nh*H-2; e=empty('wn'); e.location=((R1+.9)*math.cos(a),(R1+.9)*math.sin(a),z); e.rotation_euler=(0,0,a-math.pi/2); [box('wnf',s,tr,l,e,.04) for s,l in(((2.2,1.7,.3),(0,-.1,-2.15)),((2.2,1.7,.3),(0,-.1,2.15)),((.3,1.7,4.4),(-.98,-.1,0)),((.3,1.7,4.4),(.98,-.1,0)),((.10,.12,4.2),(0,.5,0)),((1.9,.12,.10),(0,.5,.3)))]
    sm_=rocky('stp','#7E766A','#A8A092','#C6BEAE',.8,.9,.6)
    for k in range(-2,n+4):
        a0=math.radians(k*STEP); a1=math.radians((k+1)*STEP+1.2); z=k*RISE; A=np.linspace(a0,a1,5); vb=[]; 
        for zz in(z-.62,z): vb+=[(R0*math.cos(a),R0*math.sin(a),zz) for a in A]+[((R1+.4)*math.cos(a),(R1+.4)*math.sin(a),zz) for a in A]
        f=[(5+i,6+i,1+i,0+i)[::-1] for i in range(4)]+[(10+i,11+i,16+i,15+i)[::-1] for i in range(4)]+[(i,i+1,11+i,10+i)[::-1] for i in range(4)]+[(0,10,15,5)[::-1],(4,9,19,14)[::-1]]; mesh('stp',vb,f,sm_,None,False); tube('nos',[(R0*math.cos(a0),R0*math.sin(a0),z-.04),((R1+.2)*math.cos(a0),(R1+.2)*math.sin(a0),z-.04)],.07,rocky('stp2','#6A6258','#8F877A','#B0A898',1.4,.9,.6))
    ir=fl('#2B3442',.35); K=[math.radians(k*STEP/2) for k in range(-3,2*n+6)]; tube('hr',[((R0+.12)*math.cos(a),(R0+.12)*math.sin(a),stz(a)+4.0) for a in K],.13,wd('#6A3F1E','#94602F')); [tube('bl',[((R0+.12)*math.cos(a),(R0+.12)*math.sin(a),stz(a)-.2),((R0+.12)*math.cos(a),(R0+.12)*math.sin(a),stz(a)+4.0)],.06,ir) for a in K]; tube('wr',[((R1-.25)*math.cos(a),(R1-.25)*math.sin(a),stz(a)+4.3+.12*math.sin(a*9)) for a in K],.10,rocky('ropem','#8F7040','#C9A66B','#E2C894',5.,.95,.9)); [sphere('wrh',.16,ir,None,((R1-.1)*math.cos(a),(R1-.1)*math.sin(a),stz(a)+4.35),seg=10) for a in K[::4]]
    for k in range(8,n+4,8):    # numbers painted on the wall, as sailors do
        a=math.radians((k+.5)*STEP); e=empty('nm'); e.location=((R1+.02)*math.cos(a),(R1+.02)*math.sin(a),k*RISE+5.6); e.rotation_euler=(0,0,a-math.pi/2); im=PI.new('RGB',(240,140),(226,218,200)); d=ImageDraw.Draw(im); t=str(k+32); f=kitbox.sets.FT('latin',110); d.text((120-d.textlength(t,font=f)/2,8),t,font=f,fill=(60,84,110)); quad('nmq',[(-.9,0,-.55),(.9,0,-.55),(.9,0,.55),(-.9,0,.55)],picture('nm%d'%k,im)).parent=e
    W['lan']=[]
    for q,k in enumerate(range(3,n+4,10)):   # lanterns
        a=math.radians((k+.5)*STEP); p=((R1-.9)*math.cos(a),(R1-.9)*math.sin(a),k*RISE+6.9); revolve('lnt',[(.001,0),(.34,0),(.34,.12),(.26,.2)],ir,None,18).location=p; revolve('lnt',[(.24,.2),(.30,.55),(.24,.9)],fl('#FFC76A',.2,7.),None,18).location=p; revolve('lnt',[(.34,.9),(.12,1.2),(.001,1.25)],ir,None,18).location=p; tube('lnh',[(p[0],p[1],p[2]+1.2),(p[0],p[1],p[2]+1.6),((R1+.1)*math.cos(a),(R1+.1)*math.sin(a),p[2]+1.7)],.05,ir); _lamp(W,'ln%d'%q,'POINT',(p[0]*.93,p[1]*.93,p[2]+.4),(0,0,0),620,(1,.62,.28),(.3,))
    box('flr',(20,20,.3),checker('spf','#8A8478','#6E685E',2.2,.8),(0,0,-1.5),bev=0); _lamp(W,'sky','AREA',(0,0,H-3),(0,0,0),1500,(.42,.54,1.),(9,9)); o=revolve('ngt',[(24,-30),(24,H+30)],M('ngtm',flat,hx('#3A4C86'),.9,.9),None,40); o.visible_shadow=False; o.visible_diffuse=False; return _finish(W,(.20,.26,.52),.34)
# ================================================================ the lamp room at the top
LR=9.2
def lantern():
    W={}; fl_=parquet('lpf','#7A4E2A','#9C6A3C',1.0,6.,.45); revolve('lfl',[(.001,0),(LR+4.5,0),(LR+4.5,-.5)],fl_,None,64); ir=worn('irn','#2F5F6F','#9A5A34',.60,1.2,.45); wl=worn('lwl','#D8402F','#8F8478',.60,.6,.6); revolve('lwl',[(LR,0),(LR,2.9),(LR+.35,2.9),(LR+.35,0)],wl,None,96); revolve('sil',[(LR-.35,2.9),(LR+.6,2.9),(LR+.6,3.15),(LR-.35,3.15)],ir,None,96); br=fl('#C9983E',.22,spec=.9)
    gl=N('panes'); gl.set(Roughness=.06); gl.p.inputs['Base Color'].default_value=(.60,.78,.90,1); [gl.p.inputs[k].__setattr__('default_value',v) for k,v in(('Alpha',.10),)]
    for i in range(16):
        a=(i+.5)/16*math.tau; tube('mul',[(LR*math.cos(a),LR*math.sin(a),3.0),(LR*math.cos(a),LR*math.sin(a),12.4)],.17,ir)
        if i==11: continue            # the wind has taken this pane: in the south-east... only splinters are left
        b=(i+1.5)/16*math.tau; q=quad('pan',[(LR*math.cos(a),LR*math.sin(a),3.1),(LR*math.cos(b),LR*math.sin(b),3.1),(LR*math.cos(b),LR*math.sin(b),12.3),(LR*math.cos(a),LR*math.sin(a),12.3)],gl.m)
    for h in(6.1,9.2,12.4): tube('mul',[(LR*math.cos(a),LR*math.sin(a),h) for a in np.linspace(0,math.tau,65)[:-1]],.13,ir,None,True)
    a,b=11.5/16*math.tau,12.5/16*math.tau; A,B=Vector((LR*math.cos(a),LR*math.sin(a),0)),Vector((LR*math.cos(b),LR*math.sin(b),0)); g2=fl('#CFE6F0',.08,spec=.8); r=random.Random(4)
    for i in range(9): t=r.random(); up=i%2; p=A.lerp(B,t); z=3.15 if up else r.choice((6.1,9.2)); s=.5+1.3*r.random(); mesh('spl',[(p.x-.35,p.y,z),(p.x+.35,p.y,z),(p.x+r.uniform(-.3,.3),p.y,z+(s if up else -s))],[(0,1,2)],g2)
    [mesh('spf',[(x,y,.03),(x+.5*r.random()+.1,y+.1,.05),(x+.2,y+.5*r.random()+.1,.03)],[(0,1,2)],g2) for x,y in[(r.uniform(-1.5,4.5),r.uniform(-8.2,-4.8)) for _ in range(26)]]
    revolve('lcl',[(LR+.4,12.4),(LR+.6,12.9),(6,15.4),(1.2,16.6),(.001,16.7)],worn('lcm','#E9E2D2','#9A5A34',.62,.5),None,64); [tube('rib',[(LR*math.cos(a),LR*math.sin(a),12.5),(6*math.cos(a),6*math.sin(a),15.2),(1*math.cos(a),1*math.sin(a),16.5)],.14,ir) for a in np.arange(16)*math.tau/16+math.tau/32]
    # the great lens: rings of glass in brass, on its iron table
    revolve('tbl',[(.001,0),(2.6,0),(2.6,.3),(1.2,.6),(1.0,2.4),(1.7,3.0),(2.5,3.1),(2.5,3.5),(.001,3.5)],ir,None,40); [tube('rvt',[(2.62*math.cos(a),2.62*math.sin(a),3.2),(2.62*math.cos(a),2.62*math.sin(a),3.4)],.08,br) for a in np.arange(20)*math.tau/20]; lg=N('lensg'); lg.set(Roughness=.04); lg.p.inputs['Base Color'].default_value=(.72,.90,.96,1); lg.p.inputs['Alpha'].default_value=.34
    P=[(1.55,3.7),(1.95,4.2),(1.7,4.3),(2.15,4.9),(1.9,5.0),(2.32,5.7),(2.10,5.8),(2.45,6.6),(2.45,7.2),(2.10,8.0),(2.32,8.1),(1.9,8.8),(2.15,8.9),(1.7,9.5),(1.95,9.6),(1.4,10.1)]; revolve('len',P,lg.m,None,56); [tube('lnb',[(q*math.cos(a),q*math.sin(a),h) for a in np.linspace(0,math.tau,41)[:-1]],.09,br,None,True) for q,h in((1.6,3.7),(2.5,6.9),(1.45,10.1),(2.2,5.0),(2.2,8.85))]; [tube('lnb',[(p*1.02*math.cos(a),p*1.02*math.sin(a),h) for p,h in P[::3]],.07,br) for a in np.arange(8)*math.tau/8]; revolve('lct',[(1.5,10.1),(.9,10.7),(.3,11.0),(.3,12.8),(.2,16.4)],br,None,30)
    # the burner in front, low enough for a boy: a brass bowl with its wick
    W['wick']=(0,-4.35,4.05); e=empty('brn'); e.location=(0,-4.35,0); revolve('bst',[(.001,0),(1.0,0),(.95,.2),(.28,.5),(.22,2.5),(.45,2.8),(.75,3.1),(.95,3.6),(.98,3.85),(.80,3.85),(.72,3.6),(.001,3.4)],br,e,36); [tube('wk',[(.18*math.cos(a),.18*math.sin(a),3.5),(.14*math.cos(a),.14*math.sin(a),4.0)],.05,pt('#D9CDB4'),e) for a in np.arange(5)*1.2566]; revolve('wkk',[(.001,3.5),(.26,3.5),(.2,4.02),(.001,4.05)],pt('#E4DAC2',.8,.95),e,16)
    table(6.0,1.6,2.6,1.9,3.6,wd('#6A4426','#8F6238')); revolve('oil',[(.001,0),(.55,0),(.6,.3),(.6,1.2),(.25,1.6),(.2,1.9),(.001,1.9)],worn('oilc','#3F7F5A','#8A4A2C',.55,1.6),None,24).location=(6.4,1.9,3.6); books(5.3,1.5,3.6,.9,4,.9,.7); coil(-5.6,3.6,0,.8,4); crate(-5.8,-1.2,0,.4,fill='ropes'); barrel(4.6,5.2,0,.9); [tube('pst',[(-6.4,4.8+q*.4,0),(-6.9,5.0+q*.4,6.6)],.08,wd()) for q in(0,1)]; box('chk',(1.8,1.8,1.7),worn('chs','#7A5A3C','#4A3826',.55),(3.4,6.2,.85),bev=.08)
    W['skies']=dict(night=skydome('lng',[(0,(8,12,36)),(1,(34,50,96))],1.0,(46,58,98),33,R=170),dawn=skydome('ldw',[(0,(116,166,218)),(.55,(236,206,196)),(1,(255,210,156))],1.12,(255,232,214),29,R=170),day=skydome('ldy',[(0,(70,150,232)),(1,(216,238,248))],1.1,(254,254,255),23,R=170)); W['sea']=dict(SEA,z=-60,amp=1.6)
    _lamp(W,'cold','AREA',(0,-13,9),(math.radians(70),0,0),1100,(.46,.58,1.),(16,9)); _lamp(W,'cold2','AREA',(11,8,10),(math.radians(-70),0,math.radians(-50)),700,(.42,.54,1.),(12,9)); _lamp(W,'fire','POINT',(0,-4.35,5.3),(0,0,0),1.,(1,.60,.24),(.35,)); _lamp(W,'great','POINT',(0,0,7),(0,0,0),1.,(1,.82,.50),(1.2,)); sun(W,(-.80,-.34,-.32),.01,(1,.72,.48)); return _finish(W,(.16,.22,.46),.36)
def l_lantern(W,m):
    """night: cold and dark; lit: the lamp burns; dawn"""
    _sky(W,'dawn' if m=='dawn' else 'day' if m=='day' else 'night'); lit=m in('lit','lamp'); W['fire'].data.energy=2600 if lit else 1.; W['great'].data.energy=3400 if lit else 1.; W['cold'].data.energy=420 if lit else 1100 if m!='dawn' else 900; W['cold2'].data.energy=300 if lit else 700; W['sun'].data.energy=4.2 if m=='dawn' else .01; W['bg'].inputs[0].default_value=(*((.74,.70,.86) if m=='dawn' else (.16,.22,.46)),1); W['bg'].inputs[1].default_value=.8 if m=='dawn' else .36
# ================================================================ Grandpa's room
def cottage():
    W={}; X0,X1,Y0,Y1,H=-12,12,-11,9,12.5; room(X0,X1,Y0,Y1,H,worn('cwl','#C9D6CE','#A89C8C',.66,.5,.85),worn('cwl2','#5F7F86','#8A6A48',.62,1.1,.6),4.2,parquet('cfl','#6E4A2C','#8F6640',1.15,7.,.4),[('N',5.2,5.6,4.6,10.4,'win',None),('W',-3,4.6,0,9.6,'door',None)],trim='#E9E0CC',ceil='#CFC4AC'); w=wd('#5E3E24','#80592F'); [box('bm',(24,.9,1.0),w,(0,y,H-.45),bev=.08) for y in(-7,-1,5)]
    # the hearth
    st=rocky('hst','#6E665C','#948A7C','#B8AE9E',.9,.95,.9); W['fire']=(-6.2,7.3,1.0); r=random.Random(2)
    for sx in(-1,1):
        for j in range(8): box('hs',(1.5+.25*r.random(),2.1,.98),st,(-6.2+sx*3.1,7.9,.5+j*1.0),bev=.16)
    [box('hs',(1.45,2.2,1.1),st,(-9.0+i*1.4,7.9,7.6),bev=.16) for i in range(5)]; box('hb',(5.4,.5,8),pt('#3A322C',.7,.95),(-6.2,8.9,4),bev=0); box('hm',(8.6,2.6,.5),w,(-6.2,7.6,8.4),bev=.1); box('hf',(8.2,3.6,.35),st,(-6.2,6.6,.12),bev=.12); [tube('log',[(-7.3+.3*i,7.2+.25*(i%2),.6+.32*(i//2)),(-5.1-.2*i,7.5-.2*(i%2),.65+.32*(i//2))],.24,rocky('lgm','#2E2018','#5A3E28','#7A5638',1.6,.95,.7)) for i in range(5)]; [tube('grt',[(-7.6+i*.7,6.7,.3),(-7.6+i*.7,6.7,1.5)],.07,fl('#22242C',.4)) for i in range(5)]; tube('grt',[(-7.8,6.7,1.4),(-4.6,6.7,1.4)],.08,fl('#22242C',.4))
    # on the mantel: a ship in a bottle, a clock, a shell
    e=empty('btl'); e.location=(-8.4,7.4,9.15); gl=N('btg'); gl.set(Roughness=.04); gl.p.inputs['Base Color'].default_value=(.7,.88,.84,1); gl.p.inputs['Alpha'].default_value=.28; o=revolve('btl',[(.001,-1.3),(.44,-1.3),(.5,-1.1),(.5,.6),(.18,1.0),(.17,1.5),(.001,1.5)],gl.m,e,28); o.rotation_euler=(0,math.pi/2,0); box('shp',(1.0,.22,.2),wd(),(-.3,0,-.18),e,.06); [mesh('shs',[(-.6+i*.4,0,-.05),(-.6+i*.4,0,.34),(-.34+i*.4,0,-.02)],[(0,1,2)],fl('#F3EEE2',.8),e) for i in range(2)]; clock_S(W,Vector((-6.2,7.0,9.65)),.85); sphere('shl',.36,fl('#F2C9A8',.4),None,(-4.1,7.3,8.95),(1,.8,.7),18)
    # the bed
    W['bed']=(5.2,2.2); e=empty('bd'); e.location=(5.2,2.0,0); [box('bdh',(5.2,.4,h),w,(0,y,h/2),e,.14) for y,h in((4.6,6.2),(-4.6,3.6))]; box('bdf',(5.0,9.0,.9),w,(0,0,1.6),e,.1); box('bdm',(4.7,8.7,1.0),pt('#EDE6D6',.94,.95),(0,0,2.35),e,.3); box('bdp',(3.2,1.7,.9),pt('#FFFFFF',.94,.95),(0,3.3,3.2),e,.38); q=box('bdq',(5.2,5.4,.5),pt('#9A4A3A',.8,.95),(0,-1.5,2.95),e,.24); [box('bdqs',(5.24,.55,.52),pt(c,.85,.95),(0,-3.6+i*1.1,2.96),e,.2) for i,c in enumerate(('#E8D8B0','#4F7F8F','#E8D8B0','#D9A23C'))]
    table(9.8,6.2,2.2,2.2,3.5,w); revolve('bsn',[(.001,0),(.5,0),(.9,.5),(.95,.6),(.85,.6),(.001,.15)],fl('#E8EEF0',.2),None,26).location=(9.6,6.0,3.5); revolve('cnd',[(.001,0),(.42,0),(.42,.08),(.12,.14),(.12,.9),(.001,.9)],fl('#F3EBD6',.6),None,16).location=(10.4,6.7,3.5); W['candle']=(10.4,6.7,4.55)
    # what a keeper owns
    [frame(x,Y1-.05,z,w_,h_,art(k),'S') for x,z,w_,h_,k in((-.4,8.6,2.8,2.2,1),(-.9,5.6,1.7,1.5,5))]; frame(11.95,-2,7.6,3.4,2.6,art(1),'W') ; box('brm',(1.2,.3,1.2),w,(1.6,8.8,7.4),bev=.2); [tube('hk',[(x,-10.6,7.0),(x,-10.1,7.0)],.08,fl('#22242C',.4)) for x in(-6,-4.4)]; chair(-3.2,3.4,2.6,w,cu=pt('#B5533C')); rug(-2.6,.2,8.6,6.6,'#4F6F8F','#E8D8B0','#B5533C'); bookcase(-10.9,2.6,4.4,8.4,4,5,w); coil(9.6,-8.6,0,.9,5); crate(6.4,-9.0,0,.1,fill='floats'); net((-1,-10.7,8.6),(6,-10.7,8.6),3.4,'#3E7F6A',18,7,1.2,5)
    _sky_out2(W); _lamp(W,'hearth','POINT',(-6.2,5.6,2.4),(0,0,0),3000,(1,.50,.18),(.6,)); _lamp(W,'cndl','POINT',(10.2,6.0,5.4),(0,0,0),520,(1,.66,.32),(.2,)); _lamp(W,'win','AREA',(5.2,8.6,7.4),(math.pi/2,0,0),420,(.50,.62,1.),(5.4,5.4)); _lamp(W,'fill','AREA',(0,-2,H-.6),(0,0,0),520,(.60,.62,.95),(18,14)); return _finish(W,(.30,.34,.62),.22)
def _sky_out2(W):
    im=grad([(0,(60,70,122)),(.6,(150,128,160)),(1,(214,170,160))],2000,1000); d=ImageDraw.Draw(im); d.rectangle((0,700,2000,1000),fill=(70,84,128)); [d.line((x,720+i*22,x+80,720+i*22),fill=(150,150,186),width=4) for i in range(12) for x in range((i*137)%200,2000,260)]; W['imgs']=dict(day=outside('cot_o',im.filter(ImageFilter.GaussianBlur(3)),1.1,sides='N'))
def l_cottage(W,m): pass
# ================================================================ nothing but water
def brine():
    W={}; box('nul',(.1,.1,.1),fl('#000000'),(0,0,-90),bev=0); W['skies']=dict(night=skydome('bng',[(0,(10,14,40)),(.6,(26,38,76)),(1,(44,62,106))],1.0,(54,66,104),37,R=230,z1=150),dawn=skydome('bdw',[(0,(116,166,218)),(.55,(236,206,196)),(1,(255,210,156))],1.12,(255,232,214),29,R=230,z1=150),day=skydome('bdy',[(0,(70,150,232)),(1,(216,238,248))],1.1,(254,254,255),23,R=230,z1=150)); W['sea']=dict(SEA,z=0,amp=1.5); sun(W,(.3,.4,-.7),1.); return _finish(W,(.3,.4,.7),.6)
from land import _add
_add('cape',cape,l_sea,-.05,1); _add('cliff',cliff,l_sea,-.05,1); _add('spire',spire,lambda W,m:None,.35); _add('lantern',lantern,l_lantern,.25); _add('cottage',cottage,l_cottage,.35); _add('brine',brine,l_sea,-.05,1)
