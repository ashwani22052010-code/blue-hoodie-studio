"""Places where words came true (film 'mom'): jungle (the boy's room, overgrown), lane (the family's house, garden and street; day grey gold night dawn), bank (the same lane, money grows on the tree),
moon (dust, craters, the earth in the sky), arena (stadium at night), above (over the clouds; day gold)."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,places
from coast import rocky,worn,slabs,field,tufts,treer,nz2
from land import _add,_pick,_set,_bg
def quads(name,Q,mat,uv=True):
    """many small rectangles with a picture on each: (centre, u, v)"""
    V=[];F=[]
    for c,u,v in Q: i=len(V); c,u,v=Vector(c),Vector(u),Vector(v); V+=[tuple(c-u-v),tuple(c+u-v),tuple(c+u+v),tuple(c-u+v)]; F.append((i,i+1,i+2,i+3))
    o=mesh(name,V,F,mat,None,False)
    if uv:
        l=o.data.uv_layers.new(name='UVMap') if not o.data.uv_layers else o.data.uv_layers[0]
        for p in o.data.polygons:
            for k,li in enumerate(p.loop_indices): l.data[li].uv=((0,0),(1,0),(1,1),(0,1))[k]
    return o
def leafs(name,C,n,cols,s=(.5,.9),spread=1.1,seed=1,flat_=.5):
    """a cloud of big leaves round the points C"""
    r=random.Random(seed); L=[([],[]) for _ in cols]
    for _ in range(n):
        c=Vector(r.choice(C))+Vector((r.gauss(0,spread),r.gauss(0,spread),r.gauss(0,spread*flat_))); k=r.randrange(len(cols)); V,F=L[k]; u=Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1.1,.1))).normalized(); w=u.cross(Vector((r.uniform(-1,1),r.uniform(-1,1),1))).normalized(); q=r.uniform(*s); i=len(V); m=c+u*q*.5
        V+=[tuple(c),tuple(m+w*q*.26),tuple(c+u*q*1.2-Vector((0,0,.12*q))),tuple(m-w*q*.26),tuple(m+Vector((0,0,.05*q)))]; F+=[(i,i+1,i+4),(i+1,i+2,i+4),(i+2,i+3,i+4),(i+3,i,i+4)]
    for k,c in enumerate(cols): mesh(name+str(k),L[k][0],L[k][1],M('lfj'+c,paint,tuple(v*.80 for v in hx(c)),hx(c),.5,1.2),None,False)
# ================================================================ the boy's room, a jungle
JC=('#1F5E34','#2F8040','#4FA04A','#86C04E')
def jtree(x,y,r,seed=1,h=13.6):
    R_=random.Random(seed); b=rocky('jbark','#3A2C20','#6B5238','#8E7550',1.3,.95,.9); tube('jt',[(x+.35*math.sin(z*.5+seed),y+.25*math.cos(z*.4+seed),z) for z in np.linspace(-.2,h,9)],[r*(1.25-.5*i/8) for i in range(9)],b)
    for i in range(6): a=i*1.05+R_.random(); l=r*R_.uniform(2.2,3.6); tube('jr',[(x+.5*r*math.cos(a),y+.5*r*math.sin(a),1.6*r),(x+1.1*r*math.cos(a),y+1.1*r*math.sin(a),.7*r),(x+l*math.cos(a+.2),y+l*math.sin(a+.2),.06)],[.42*r,.34*r,.12*r],b)
    ms=M('jmoss',paint,hx('#3F6E2C'),hx('#6E9E42'),.95,2.); [sphere('jms',1,ms,None,(x+r*.9*math.cos(a),y+r*.9*math.sin(a),z),(.35*r,.35*r,.7*r),12) for a,z in((.4,2.2),(2.2,5.0),(3.6,3.0),(5.0,7.4))]
def vine(x,y,z,l,seed=1,c='#2F6A34'):
    r=random.Random(seed); P=[(x+.35*math.sin(i*.8+seed)*i/7,y+.25*math.sin(i*.6+seed*2)*i/7,z-l*i/7) for i in range(8)]; tube('vn',P,.055,fl('#3F5E2A',.8)); return P
def banana(x,y,z=0,s=1.,n=7,seed=1,c=('#3F9A4A','#5DB454','#2F7F44')):
    r=random.Random(seed)
    for i in range(n): a=i*6.283/n+r.uniform(-.3,.3); l=r.uniform(3.0,4.6)*s; h=r.uniform(3.4,5.6)*s; leaf([(x,y,z),(x+.18*l*math.cos(a),y+.18*l*math.sin(a),z+h*.72),(x+.55*l*math.cos(a),y+.55*l*math.sin(a),z+h),(x+l*math.cos(a),y+l*math.sin(a),z+h*.62)],.62*s*r.uniform(.8,1.2),M('ban'+c[i%3],paint,tuple(v*.8 for v in hx(c[i%3])),hx(c[i%3]),.45,.8),11)
def falls(W,x,y0,y1,zt,zb,dx):
    """water that comes down over rock, x = the rock's face, it leaps out by dx to -x"""
    m=N('wfall'); g=m.n('NewGeometry').outputs['Position']; mp=m.n('Mapping'); mp.inputs['Scale'].default_value=(2.6,3.2,.16); m.l(g,mp.inputs[0]); n=m.n('TexNoise',_Scale=1.6,_Detail=7.); m.l(mp.outputs[0],n.inputs[0]); rp=m.ramp(n.outputs[0],[(.32,hx('#5FB4D0')),(.50,hx('#BDE6F0')),(.62,(.97,1.,1.))]); m.l(rp,m.p.inputs['Base Color']); m.l(rp,m.p.inputs['Emission Color']); m.p.inputs['Emission Strength'].default_value=.45; m.set(Roughness=.15)
    n1,n2=16,9; V=[(x-dx*min(1,(i/n1*2.2))**.6-.10*math.sin(j*2.1+i*.3),y0+(y1-y0)*j/n2+(.10*(i/n1)*(j-n2/2)),zt-(zt-zb)*(max(0,i-1)/(n1-1))**1.5) for i in range(n1+1) for j in range(n2+1)]; mesh('wfl',V,[(i*(n2+1)+j,i*(n2+1)+j+1,(i+1)*(n2+1)+j+1,(i+1)*(n2+1)+j) for i in range(n1) for j in range(n2)],m.m)
def overgrow(W):
    r=random.Random(4); ms=rocky('jfloor','#3B5E2A','#567F38','#86AC4E',.55,.95,.5); field('jfl',lambda x,y:.05+.07*(nz2(x*2,y*2)*.5+.5),-10.9,10.9,-12.9,9.9,60,60,ms)
    bed=lambda x,y:x>-1.6 and y>3.9; path=lambda x,y:-4.5<x<3.5 and y<2.6
    tufts('jgr',lambda x,y:.05,(-10.6,10.4,-12.6,9.6),3400,M('jg1',paint,hx('#3F8A3A'),hx('#7CBF4E'),.8,1.),(.5,1.5),3,lambda x,y:not bed(x,y) and (not path(x,y) or r.random()<.30))
    for x,y,q,sd in((-9.7,4.2,.75,1),(-9.6,-3.8,.6,2),(9.9,-10.6,.8,3),(-3.4,9.3,.55,5),(-1.2,-12.2,.7,6)): jtree(x,y,q,sd)
    tops=[(x,y,z) for x,y,z in [(-9.7,4.2,12.4),(-9.4,-3.8,12.6),(9.6,-10.4,12.4),(-3.4,9.0,12.4),(-1.2,-12,12.6),(9.8,3.8,12.9),(9.2,9.2,12.6),(3,9.4,13.),(-9.6,9.,12.5),(-9.6,-11,12.4),(4.5,-12,13.),(9.6,-4,13)]]; leafs('jcan',tops,5200,JC,(.6,1.25),1.55,2,.42)
    leafs('jcan2',[(r.uniform(-10,10),r.uniform(-12,9),13.2) for _ in range(26)],2200,JC,(.6,1.1),1.2,7,.18)
    VP=[]
    for i,(x,y,l) in enumerate(((-7.6,2.6,5.),(-5.2,-6.8,4.),(6.8,-11.6,6.),(-8.8,-7.6,3.2),(1.2,9.5,4.4),(4.0,9.5,3.4),(6.6,9.4,4.8),(9.9,5.6,5.6),(-6.6,9.4,4.4),(-2.2,-12.4,6.),(3.0,-12.4,5.),(10.3,-3.2,4.),(-10.4,1.2,4.6),(-10.4,-1.6,3.6),(-3.0,3.2,2.6),(4.6,-3.8,2.4),(-.4,-7.4,2.2))): VP+=vine(x,y,13.4,l,i)[1:]
    leafs('jvn',VP,1500,JC[1:],(.34,.66),.20,9,1.)
    for i,(x,y,s) in enumerate(((-7.6,-1.6,.80),(8.8,-4.4,.62),(-5.4,-11.2,1.05),(5.6,-11.6,.95),(-9.4,7.4,.7),(9.6,8.8,.70),(-2.6,8.6,.72),(-8.6,-6.0,.7))): banana(x,y,.05,s,7,i+3)
    # rock, water, pond on the east wall
    st=rocky('jrk','#4E554E','#7A8276','#A3AA96',.6,.95,1.)
    for i in range(26): a=r.random(); z=r.uniform(.4,10.4); y=-1.5+(1 if i%2 else -1)*r.uniform(1.5,2.9); o=sphere('jrc',1,st,None,(10.5-.5*r.random(),y,z),(1.1+.5*r.random(),.95+.4*r.random(),.85+.4*r.random()),14); o.rotation_euler=(r.random(),r.random(),r.random())
    for z in np.arange(.5,10.8,1.2): sphere('jrc',1,st,None,(10.95,-1.5+.3*math.sin(z),z),(.9,1.7,.9),14)
    falls(W,10.0,-2.9,-.1,10.9,.25,1.35); po=N('pondm'); po.p.inputs['Base Color'].default_value=(*hx('#2C8C98'),1); po.set(Roughness=.06); sphere('pond',1,po.m,None,(7.4,-1.5,.10),(2.7,2.6,.12),40); [sphere('prk',1,st,None,(7.4+2.75*math.cos(a),-1.5+2.65*math.sin(a),.22),(.55+.25*r.random(),.5,.40),12) for a in np.linspace(.3,6.0,15) if abs(a-0)>.2]
    for i,(x,y) in enumerate(((-6.4,-3.4),(-6.0,-2.9),(4.4,-1.0),(-3.6,6.6),(5.4,-5.0),(-7.9,-9.4),(3.6,-9.4))): q=.5+.3*r.random(); revolve('mus',[(.001,0),(.16*q,0),(.12*q,.9*q),(.001,.9*q)],fl('#F4EBD6',.7),None,12).location=(x,y,.08); revolve('muc',[(.62*q,.78*q),(.50*q,1.08*q),(.22*q,1.28*q),(.001,1.32*q)],fl(('#D9483A','#F0A23C')[i%2],.4),None,18).location=(x,y,.08)
    for i in range(18): x,y=r.uniform(-10,-5),r.uniform(-11,7.); c=('#F2587A','#F7C23C','#F4F0FA','#E87A2E')[i%4]; z=r.uniform(.8,1.7); tube('jfs',[(x,y,0),(x+.1,y,z)],.04,fl('#3F7A34')); [sphere('jfp',1,fl(c,.6),None,(x+.1+.24*math.cos(a),y-.05,z+.24*math.sin(a)),(.18,.07,.18),8) for a in np.arange(5)*1.257]; sphere('jfc',.13,fl('#F7D34A',.5),None,(x+.1,y-.10,z),seg=8)
def jungle():
    keep=land._finish; land._finish=lambda W,bg,st:(overgrow(W),keep(W,bg,st))[1]
    try: return land.den()
    finally: land._finish=keep
def l_jungle(W,m): land.l_den(W,'day'); _set(W,'sun',8.5,(1,.90,.58)); _set(W,'fill',780,(.80,1.,.74)); _set(W,'w1',620,(.86,1.,.80))
# ================================================================ in front of the house
def billpic():
    im=PI.new('RGB',(400,190),(150,196,120)); d=ImageDraw.Draw(im); d.rectangle((10,10,390,180),outline=(48,96,56),width=8); d.rectangle((28,28,372,162),outline=(84,136,84),width=3); d.ellipse((140,34,260,156),fill=(206,226,178),outline=(48,96,56),width=6); d.ellipse((172,56,228,116),fill=(250,250,246),outline=(48,80,56),width=5); [d.ellipse((x,78,x+8,92),fill=(30,40,40)) for x in(188,206)]; [d.ellipse((x,y,x+34,y+30),outline=(48,96,56),width=5) for x in(38,328) for y in(36,124)]; return im
def paytree(x,y,z=0,s=1.,seed=1,n=1150):
    """the tree of treer with banknotes for leaves"""
    r=random.Random(seed); b=rocky('brk#6B4E38','#3E2C20','#6B4E38','#8F7256',1.6,.95,.8); tips=[]
    def grow(p,d,l,w,k):
        P=[p]
        for i in range(4): d=d+Vector((r.uniform(-.16,.16),r.uniform(-.16,.16),r.uniform(-.02,.10))); d.normalize(); P.append(P[-1]+d*l/4)
        tube('trk',[tuple(q) for q in P],[w*(1-.09*i) for i in range(5)],b)
        if k==0: tips.extend([(P[i],d) for i in(1,2,3,4)]); return
        for j in range(3 if k>2 else r.choice((2,3))): a=j/3*6.28+r.uniform(-.5,.5); e=(d*.86+Vector((math.cos(a),math.sin(a),0))*r.uniform(.50,.78)+Vector((0,0,.10))); e.normalize(); grow(P[-1]-d*l*.04*j,e,l*r.uniform(.62,.80),w*.60,k-1)
    grow(Vector((x,y,z-.3)),Vector((0,0,1)),4.2*s,.62*s,4); Q=[]
    for _ in range(n):
        t,d=r.choice(tips); c=t+Vector((r.gauss(0,.55),r.gauss(0,.55),r.gauss(-.1,.45)))*s; u=Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.9,.2))).normalized(); w=u.cross(Vector((r.uniform(-1,1),r.uniform(-1,1),.6))).normalized(); q=r.uniform(.78,1.0); Q.append((c,u*q,w*q*.48))
    quads('bills',Q,picture('billq',billpic(),emit=.38)); return tips
def picket(x0,x1,y,h=2.5):
    m=worn('pick','#F2EEE2','#B8A78C',.62,1.4,.7); n=int((x1-x0)/.62)
    for i in range(n): x=x0+(i+.5)*(x1-x0)/n; mesh('pk',[(x-.19,y-.05,.1),(x+.19,y-.05,.1),(x+.19,y-.05,h-.25),(x,y-.05,h),(x-.19,y-.05,h-.25),(x-.19,y+.05,.1),(x+.19,y+.05,.1),(x+.19,y+.05,h-.25),(x,y+.05,h),(x-.19,y+.05,h-.25)],[(0,1,2,3,4),(9,8,7,6,5),(0,5,6,1),(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0)],m,None,False)
    [box('pkr',(x1-x0,.12,.24),m,((x0+x1)/2,y+.12,z),bev=.02) for z in(.75,1.75)]
def lane_(money=False):
    W={}; r=random.Random(9); road(-13.2,12,-130,130); pavement(-7.2,-2.4,-130,130,('#D6CBB4','#C2B59A'),.30,-7.3); pavement(-24,-19.2,-130,130,('#CDC4B0','#BBB098'),.30,-19.1); W['cars']=(-10.4,-16.2)
    gr=M('lgr',paint,hx('#5C9E3C'),hx('#8CC656'),.95,.30); box('lawn',(260,46,.2),gr,(0,20.6,-.06),bev=0); box('lawn',(260,60,.2),gr,(0,-54,.02),bev=0); tufts('ltf',lambda x,y:0.,(-34,34,-1.6,11.4),5200,M('lg1',paint,hx('#4F9A3A'),hx('#A2D860'),.8,1.),(.25,.62),5,lambda x,y:not(-6.4<x<-1.6))
    pv=slabs('lpth','#C9B79A','#B5A184',1.5,1.9); box('pth',(3.4,11.6,.16),pv,(-4,1.9,.04),bev=.03)
    # the house: two floors, porch, door, flower boxes
    wl=worn('hwl','#F4DDA8','#C9A878',.70,.5,.85); wt=pt('#F8F4EA',.95,.45); bl=worn('hbl','#3F7F98','#2A5668',.60,1.2,.6); rf=slabs('hrf','#B5503A','#9C402E',.75,1.3); box('hs',(26,12,25),wl,(0,18.2,12.5),bev=.06); box('hs2',(26.4,12.4,2.),rocky('hst2','#8A8074','#B0A594','#CFC5B2',.6,.95,.7),(0,18.2,1.0),bev=.05); box('hsb',(26.5,12.5,.5),wt,(0,18.2,14.9),bev=.05)
    mesh('hrf',[(-14.4,10.6,24.4),(14.4,10.6,24.4),(14.4,18.2,32.4),(-14.4,18.2,32.4),(-14.4,25.8,24.4),(14.4,25.8,24.4)],[(0,1,2,3),(3,2,5,4)],rf,None,False); mesh('hgb',[(q*13,12.2,25) for q in(-1,)]+[(-13,24.2,25),(-13,18.2,31.4),(13,12.2,25),(13,24.2,25),(13,18.2,31.4)],[(0,1,2),(3,5,4)],wl,None,False); box('hge',(29,.4,.7),wt,(0,10.6,24.3),bev=.05)
    box('chm',(2.4,2.4,6),parquet('chb','#A8503A','#BE6448',.5,1.2,.8),(8.5,19.5,31.5),bev=.05); [box('chm2',(2.9,2.9,.5),wt,(8.5,19.5,34.6),bev=.05)]
    gls=M('hgl',flat,(.36,.52,.62),.06,.25); wm=M('hwarm',flat,(1.,.74,.38),.4,.25); W['warm']=wm
    def win(x,z,w=4.4,h=5.0,seed=0,box_=True):
        box('wfr',(w+.7,.5,h+.7),wt,(x,12.1,z),bev=.05); face_quad('wq',(x,11.80,z),w,h,'S',picture(f'win_lane{seed}',people_img(seed+70,440,500,what='home'),emit=.35)) if seed%2==0 else box('wgl',(w,.2,h),gls,(x,11.9,z),bev=0); [box('wmu',(.14,.14,h),wt,(x+q*w*.0,11.72,z),bev=.02) for q in(0,)]; box('wmu',(w,.14,.14),wt,(x,11.72,z+.4),bev=.02); [box('shu',(1.5,.2,h+.4),bl,(x+q*(w/2+1.2),11.85,z),bev=.04) for q in(-1,1)]
        for q in(-1,1): n=9; mesh('wcu',[(x+q*(w/2-.1)-q*i*.16,11.78-.05*(i%2),zz) for i in range(n+1) for zz in(z-h/2,z+h/2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],fl('#F6E9CF',.9),None,False)
        if box_: box('wbx',(w+.6,1.0,.8),bl,(x,11.3,z-h/2-.5),bev=.06); [sphere('wfl',.30,fl(('#E8455E','#F7C23C','#F4F0FA','#F0803C')[(i+seed)%4],.6),None,(x-w/2+.3+i*(w-.6)/7,11.0+.2*(i%2),z-h/2+.15+.15*(i%3)),seg=10) for i in range(8)]; [sphere('wfg',.36,fl('#4A8F3A',.8),None,(x-w/2+.2+i*(w-.4)/6,11.2,z-h/2-.05),seg=8) for i in range(7)]
    win(6.2,6.8,6.0,5.6,0); win(-10.6,7.2,2.6,4.8,1); win(-7.4,19.2,4.2,4.8,4,False); win(7.4,19.2,4.2,4.8,2); W['mywin']=(-7.4,11.0,19.2)
    leafs('hjl',[(-9.2,11.0,17.0),(-7.4,10.8,16.6),(-5.6,11.0,17.2),(-9.6,11.1,21.0),(-5.4,11.1,20.6),(-7.4,10.9,21.8)],520,JC,(.45,.95),.42,3,.8); [leafs('hjv',[(x+.2*math.sin(i),11.4,16.6-i*.7) for i in range(int(l))],int(40*l),JC[1:],(.3,.6),.16,i_,1.) for i_,(x,l) in enumerate(((-9.4,5),(-8.0,3),(-5.8,6)))]      # his window: the jungle leans out
    pf=wd('#A87A4C','#C99A66'); box('por',(13.4,4.6,2.3),pf,(-4,10.0,1.15),bev=.05); [box('prb',(.12,.1,2.0),pf,(-10.4+i*1.15,7.66,1.05),bev=0) for i in range(12)]; [box('stp',(4.4,1.05,.58*(3-i)),pf,(-4,7.2-i*1.0,.29*(3-i)),bev=.04) for i in range(3)]
    [box('pst',(.55,.55,10.6),wt,(x,8.0,7.6),bev=.06) for x in(-10.3,-6.7,-1.3,2.3)]; mesh('prf',[(-11.4,7.0,12.9),(3.4,7.0,12.9),(3.4,12.2,14.7),(-11.4,12.2,14.7)],[(0,1,2,3)],rf,None,False); box('prg',(14.8,.35,.7),wt,(-4,7.1,12.8),bev=.05); [(tube('ral',[(a,8.0,z),(b,8.0,z)],.10,wt),) for a,b in((-10.3,-6.7),(-1.3,2.3)) for z in(4.6,)]; [tube('ral',[(a+i*(b-a)/6,8.0,2.4),(a+i*(b-a)/6,8.0,4.6)],.07,wt) for a,b in((-10.3,-6.7),) for i in range(1,6)]
    box('dor',(4.0,.4,9.0),worn('dorm','#C8432F','#7A2A20',.60,1.1,.5),(-4,12.05,6.85),bev=.06); box('drf',(5.0,.3,9.8),wt,(-4,12.15,7.1),bev=.05); [box('dpn',(1.3,.1,2.6),fl('#A8351F',.5),(-4+q*.85,11.84,z),bev=.05) for q in(-1,1) for z in(4.4,)]; box('dgl',(2.6,.1,1.7),wm,(-4,11.84,9.4),bev=.04); sphere('dkn',.18,fl('#F0C860',.25,spec=.8),None,(-2.6,11.75,6.0),seg=12); revolve('plm',[(.001,-.5),(.45,-.4),(.36,.2),(.12,.4),(.001,.45)],M('hplm',flat,(1,.84,.52),.4,1.2),None,18).location=(-1.5,11.5,9.8); box('mt2',(3.2,1.6,.08),pt('#7A8F5A',.8,.95),(-4,10.6,2.35),bev=.02)
    e=empty('swg'); [tube('swr',[(x,9.4,10.6),(x,9.4,5.4)],.05,fl('#3A3A44')) for x in(-9.8,-7.6)] if 0 else None; pot(-2.0,7.2,0,.9,4,'#4F8FA0') ; pot(1.4,11.0,2.3,.95,6,'#C8603A','big'); chair(-8.6,10.4,.35,wd('#5F8FA0','#7FB0C0'),2.5,cu=pt('#F0B13C')).location=(-8.6,10.4,2.3)
    # garden: hedge, flower beds, mailbox, hose, the tree
    picket(-34,-6.2,-1.9); picket(-1.8,34,-1.9); [box('gps',(.55,.55,3.2),wt,(x,-1.9,1.6),bev=.08) for x in(-6.1,-1.9)]; [sphere('gpk',.36,wt,None,(x,-1.9,3.4),seg=12) for x in(-6.1,-1.9)]
    leafs('hdg',[(x,12.2-q*.9,1.0+.9*(k)) for x in np.arange(3.6,12.5,.7) for q in(0,1) for k in(0,1)],2600,('#2F6E34','#4C9440','#7DB850'),(.28,.52),.36,8,.9)
    for i in range(46): x=r.choice((r.uniform(3.4,12.4),r.uniform(-12.6,-11.0),r.uniform(-12,12))); y=9.6+r.uniform(-.5,.5) if x>2 else r.uniform(4,9) if x<-10.9 else -1.1+r.uniform(-.3,.3); z=r.uniform(.7,1.4); c=('#F2587A','#F7C23C','#F4F0FA','#E87A2E','#8A6AD0')[i%5]; [tube('jfs',[(x,y,0),(x+.05,y,z)],.035,fl('#3F7A34')),[sphere('jfp',1,fl(c,.6),None,(x+.05+.17*math.cos(a),y-.04,z+.17*math.sin(a)),(.13,.05,.13),7) for a in np.arange(5)*1.257],sphere('jfc',.10,fl('#F7D34A',.5),None,(x+.05,y-.08,z),seg=7)] if not(-6.4<x<-1.6) else None
    tube('mbp',[(-.4,-2.9,.2),(-.4,-2.9,3.6)],.14,wt); o=box('mbx',(1.1,1.9,1.1),pt('#C8432F',.85,.4),(-.4,-2.9,4.1),bev=.3); box('mbf',(.1,.5,.7),fl('#F7C23C',.4),(.22,-2.6,4.6),bev=.03)
    TX=W['tree']=(9.6,2.6)
    if money: paytree(*TX,0,1.42,3)
    else: treer(*TX,0,1.42,3,.0,('#2C6E3A','#4C9A40','#7DBB4E','#C0D860'),leaves=5200)
    [sphere('trs',1,rocky('grs','#7A766C','#A09A8C','#C4BEAE',.9,.95,.8),None,(TX[0]+1.7*math.cos(a),TX[1]+1.7*math.sin(a),.12),(.42,.36,.28),10) for a in np.arange(9)*.7]
    # neighbours, trees, lamps
    for i,(x,w,h,c,s) in enumerate(((-35,21,19,'#B8D0D8','#C8603A'),(34,20,20,'#E8B49A','#3F7F78'),(-62,22,18,'#E8D8B0','#4F6FA0'),(61,22,21,'#C9D8B4','#B8443C'),(-90,20,19,'#D8C0C8','#3F7F78'),(90,20,18,'#F0D9A0','#4F6FA0'))): facade(x,12.6,w,h,c,'S',seed=i+130,shut=s,d=11,roof=('#8A4A3A','#5F6F7F')[i%2]); picket(x-11,x+11,-1.9) if abs(x)<50 and 0 else None
    for i,(x,w,h,c) in enumerate(((-70,20,19,'#E0C4A8'),(-46,19,21,'#A8C4B4'),(-23,20,18,'#F0D0A0'),(1,21,22,'#C4B8D4'),(26,20,19,'#E8A890'),(50,20,21,'#B8CCD8'),(74,20,19,'#E8D8A8'))): facade(x,-34,w,h,c,'N',seed=i+150,shut=('#3F7F78','#8A4A3A','#4F6FA0')[i%3],roof=('#B5533C','#6A6F7F')[i%2],d=10)
    for x,y,s in((-24,4,1.15),(23,6,1.1),(-50,5,1.25),(49,4,1.2),(-58,-27,1.1),(-34,-27,1.2),(-11,-27.6,1.0),(14,-27,1.15),(38,-27.5,1.2),(62,-27,1.1),(-19.5,10,1.25),(-21,18,1.5),(18.5,16,1.3)): treeb(x,y,s,int(abs(x))+5)
    for x in(-44,-18,18,44): streetlamp(x,-6.4,.92,face=-1); W['lampx']=(-44,-18,18,44)
    for i,(x,y,z,s) in enumerate(((-90,120,-26,60),(-10,140,-30,70),(80,125,-28,62))): sphere('hil',1,pt(('#7FAE7A','#8FBE86','#76A878')[i],.94),None,(x,y,z),(s*1.4,s*.6,s*.95),36)
    W['skies']=dict(day=skydome('lday',[(0,(66,150,236)),(1,(208,234,250))],1.1,(255,255,255),14),grey=skydome('lgry',[(0,(104,118,142)),(1,(186,196,208))],.9,(150,160,178),6),gold=skydome('lgld',[(0,(96,124,204)),(.5,(246,176,132)),(1,(255,222,156))],1.0,(255,214,186),9),night=skydome('lngt',[(0,(10,14,42)),(1,(44,52,104))],.9,None,3,None,True),dawn=skydome('ldwn',[(0,(110,130,196)),(.6,(250,186,160)),(1,(255,226,176))],1.0,(255,224,206),12)); sun(W,(-.40,.62,-.68),5.6); [_lamp(W,'ll%d'%i,'POINT',(x,-8.6,11.2),(0,0,0),0,(1,.78,.46),(.5,)) for i,x in enumerate((-18,18))]; _lamp(W,'prl','POINT',(-3.4,9.6,8.6),(0,0,0),0,(1,.70,.38),(.3,)); return _finish(W,(.62,.74,.95),.95)
def lane(): return lane_()
def bank(): return lane_(True)
def l_lane(W,m):
    n=m=='night'; k=m if m in('grey','gold','night','dawn') else 'day'; _pick(W,k); _set(W,'sun',dict(day=5.6,grey=1.2,gold=4.6,night=.8,dawn=3.8)[k],dict(day=(1,.88,.68),grey=(.80,.86,1.),gold=(1,.62,.36),night=(.46,.58,1.),dawn=(1,.72,.52))[k]); W['sun'].rotation_euler=Vector(dict(day=(-.40,.62,-.68),grey=(-.2,.4,-.9),gold=(-.72,.44,-.34),night=(.35,.5,-.8),dawn=(.70,.42,-.38))[k]).to_track_quat('-Z','Y').to_euler(); _bg(W,*dict(day=((.62,.74,.95),.95),grey=((.66,.72,.84),1.05),gold=((.76,.60,.78),.72),night=((.16,.21,.52),.42),dawn=((.72,.66,.86),.80))[k])
    e=lambda mt,v:mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value',v); e(W['warm'],7. if n else .3); e(D.materials['hplm'],16. if n else 1.); [_set(W,'ll%d'%i,5200 if n else 0) for i in(0,1)]; _set(W,'prl',2600 if n else 0)
    for i in(0,2,4): mt=D.materials.get(f'win_lane{i}'); mt and [x.inputs['Emission Strength'].__setattr__('default_value',2.6 if n else .35) for x in mt.node_tree.nodes if 'Emission Strength' in x.inputs]
# ================================================================ the moon
CR=[(9,14,6.5,2.2),(-15,20,9,3.),(-9,-7,3.4,1.1),(16,-9,5.,1.6),(30,30,13,4.),(-34,34,14,4.4),(3,34,7,2.2),(-26,-4,6,1.9),(38,4,8,2.6),(0,62,15,4.6),(5,-22,5,1.4),(-6,8,1.6,.5),(4.5,-4,1.5,.45),(-2.6,-12,1.8,.5),(22,10,2.4,.8),(-40,12,5,1.6),(12,46,4,1.2),(-20,50,6,2),(46,48,9,3),(-54,56,12,4)]
def moonz(x,y):
    z=.32*nz2(x*.5,y*.5)+.08*nz2(x*2,y*2)
    for a,b,r,d in CR:
        q=math.hypot(x-a,y-b)/r
        if q<1: z+=d*(q**2.4*1.36-1.)
        elif q<1.9: z+=d*.36*(1-(q-1)/.9)**2
    far=max(0,(math.hypot(x,y)-60)/40); return z+min(far,2.)**1.3*7*(.75+.32*math.sin(x*.055+1)+.22*math.sin(y*.05+x*.035)+.10*math.sin(x*.19)+.06*math.sin(x*.41+y*.2))
def earthpic(n=900):
    r=np.random.default_rng(7); from PIL import Image as I_; f=np.zeros((n,n))
    for k,a in((5,1.),(10,.55),(22,.30),(48,.16),(110,.08)): f+=a*np.asarray(I_.fromarray((r.random((k,k))*255).astype('u1')).resize((n,n),I_.BICUBIC),float)/255
    g=np.zeros((n,n))
    for k,a in((9,1.),(20,.7),(50,.5),(120,.3)): g+=a*np.asarray(I_.fromarray((r.random((k,max(2,k//2)))*255).astype('u1')).resize((n,n),I_.BICUBIC),float)/255
    y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j]; x,y=x*1.12,y*1.12; q=np.hypot(x,y); f=(f-f.mean())/f.std(); g=(g-g.mean())/g.std(); A=np.zeros((n,n,3)); A[:]=(28,104,196); A[f>-.9]=(38,132,214); L=f>.35; A[L]=(92,168,74); A[f>.62]=(66,142,62); A[f>1.25]=(206,180,112); A[np.abs(y)>.90]=(240,248,252); c=np.clip((g-.45)/.55,0,1)[...,None]; A=A*(1-c)+np.array([255,255,255])*c; z=np.sqrt(np.maximum(0,1-q*q)); l=np.clip(.62*z+.62*x*-1*.8-.45*y*.6+.30,.10,1.12)[...,None]; A=A*l; rim=np.clip(1-np.abs(q-1.0)/.10,0,1)[...,None]; sky=np.array([6,7,18.]); al=np.clip((1.-q)/.006,0,1)[...,None]; A=A*al+sky*(1-al)+np.array([90,170,255])*rim**2*np.where(q[...,None]>1,.55,.35)*np.clip(l+.2,0,1); return PI.fromarray(np.clip(A,0,255).astype('u1'))
def regolith():
    m=N('mnd'); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=.16,_Detail=10.,_Roughness=.66); m.l(g,n.inputs[0]); n2=m.n('TexNoise',_Scale=2.6,_Detail=6.,_Roughness=.7); m.l(g,n2.inputs[0]); v=m.n('TexVoronoi',_Scale=.62); m.l(g,v.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.8; m.l(m.ramp(n.outputs[0],[(.32,hx('#8A8890')),(.52,hx('#AEACB4')),(.68,hx('#CFCDD2'))]),x.inputs[1]); m.l(m.ramp(v.outputs[0],[(.0,(.60,.60,.64)),(.12,(.80,.80,.83)),(.17,(1.,1.,1.)),(.25,(.95,.95,.95))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color'])
    b=m.n('Bump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.25; m.l(n2.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); m.set(Roughness=1.); return m.m
def moon():
    W={}; m=regolith(); field('mfl',moonz,-120,120,-60,150,230,200,m); r=random.Random(3); st=rocky('mrk','#5E5C66','#8A8892','#B2B0B8',.7,1.,.9)
    for i in range(120): x,y=r.uniform(-46,46),r.uniform(-24,70); s=r.uniform(.10,.42) if i%9 else r.uniform(.8,2.); (abs(x)>3 or abs(y)>4) and sphere('mr',1,st,None,(x,y,moonz(x,y)+s*.2),(s,s*.8,s*.62),12).__setattr__('rotation_euler',(r.random(),r.random(),r.random()))
    dk=rocky('mpr','#55535C','#6A6872','#7A7882',.8,1.,.5); W['steps']=[]
    im=PI.new('RGB',(2400,1000),(6,7,18)); d=ImageDraw.Draw(im)
    for i in range(900): x,y,q=r.randrange(2400),r.randrange(1000),r.choice((1,1,2,2,3,4)); k=r.randrange(150,256); d.ellipse((x,y,x+q,y+q),fill=(k,k,min(255,k+20)))
    im=im.filter(ImageFilter.GaussianBlur(.5)); W['skies']=dict(day=places.sky_ring('mnsky',im,1.0,190,-40,300,'#000000')); W['earth']=(16,150,46); ep=earthpic(); em=N('earthq'); ep.save(ROOT+'/tex/earthq.png'); tx=em.n('TexImage'); tx.image=D.images.load(ROOT+'/tex/earthq.png'); uv=em.n('UVMap'); em.l(uv.outputs[0],tx.inputs[0]); em.l(tx.outputs[0],em.p.inputs['Emission Color']); em.p.inputs['Base Color'].default_value=(0,0,0,1); em.set(Emission_Strength=1.15,Roughness=1.); o=mesh('erth',[(16+27.6*math.cos(a),150,46+27.6*math.sin(a)) for a in np.arange(72)*6.28319/72],[tuple(range(72))],em.m,None,False); l=o.data.uv_layers.new(name='UVMap') if not o.data.uv_layers else o.data.uv_layers[0]; [l.data[i].__setattr__('uv',(.5+.4755*math.cos(a),.5+.4755*math.sin(a))) for i,a in enumerate(np.arange(72)*6.28319/72)]; sun(W,(.80,.30,-.46),5.2,(1.,.96,.90),.004); return _finish(W,(.10,.13,.26),.55)
def l_moon(W,m): pass
# ================================================================ the final, at night
def crowdpic(w=3200,h=800,seed=1,rows=11):
    r=random.Random(seed); im=PI.new('RGB',(w,h),(34,38,74)); d=ImageDraw.Draw(im); ink=(30,20,60); C=[(214,70,64),(48,110,200),(246,190,60),(240,240,246),(70,150,110),(150,90,180),(240,130,50),(60,70,120)]
    for j in range(rows):
        y=int(h*(j+.55)/rows); q=h/rows*.36; d.rectangle((0,y+q*1.0,w,y+q*1.7),fill=(70,76,116))
        for i in range(int(w/(q*2.35))+1):
            x=(i+.5*(j%2))*q*2.35+r.uniform(-4,4); c=r.choice(C); up=r.random()<.45; d.rounded_rectangle((x-q*.95,y+q*.5,x+q*.95,y+q*2.2),q*.5,fill=c,outline=ink,width=3)
            if up: [d.line((x+s*q*.8,y+q*.9,x+s*q*1.15,y-q*1.0),fill=c,width=int(q*.45)) for s in(-1,1)]; [d.ellipse((x+s*q*1.15-q*.25,y-q*1.35,x+s*q*1.15+q*.25,y-q*.85),fill=(252,250,252),outline=ink,width=2) for s in(-1,1)]
            d.ellipse((x-q*.80,y-q*.85,x+q*.80,y+q*.75),fill=(252,250,252),outline=ink,width=3); hc=r.choice([None,(36,34,46),(74,46,34),(150,120,60),(180,60,50)]); hc and d.chord((x-q*.84,y-q*.95,x+q*.84,y+q*.55),185,355,fill=hc,outline=ink,width=2); [d.ellipse((x+s*q*.28-3,y-q*.05,x+s*q*.28+3,y+q*.16),fill=ink) for s in(-1,1)]; d.ellipse((x-q*.18,y+q*.26,x+q*.18,y+q*.55),fill=(150,40,60)) if up else d.arc((x-q*.2,y+q*.12,x+q*.2,y+q*.42),20,160,fill=ink,width=3)
    return im
def arena():
    W={}; m=N('pitch'); g=m.n('NewGeometry').outputs['Position']; sx=m.n('SeparateXYZ'); m.l(g,sx.inputs[0]); mo=m.n('Math',operation='PINGPONG'); m.l(sx.outputs[0],mo.inputs[0]); mo.inputs[1].default_value=9.; n=m.n('TexNoise',_Scale=2.4,_Detail=7.); m.l(g,n.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.5; m.l(m.ramp(mo.outputs[0],[(.49,hx('#3F9A3E')),(.51,hx('#57B24C'))]),x.inputs[1]) if 0 else None
    dv=m.n('Math',operation='DIVIDE'); m.l(mo.outputs[0],dv.inputs[0]); dv.inputs[1].default_value=9.; m.l(m.ramp(dv.outputs[0],[(.48,hx('#1F6A2C')),(.52,hx('#33843A'))]),x.inputs[1]); m.l(m.ramp(n.outputs[0],[(.3,(.74,.78,.72)),(.7,(1,1,1))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=.9); box('pit',(230,130,.2),m.m,(0,0,-.1),bev=0)
    wl=fl('#F6F8F4',.8); X,Y=66,40; L=lambda a,b,w=.45: box('ln',(abs(b[0]-a[0])+w,abs(b[1]-a[1])+w,.03),wl,((a[0]+b[0])/2,(a[1]+b[1])/2,.012),bev=0); L((-X,-Y),(X,-Y)); L((-X,Y),(X,Y)); L((-X,-Y),(-X,Y)); L((X,-Y),(X,Y)); L((0,-Y),(0,Y)); [(L((s*X,-22),(s*(X-22),-22)),L((s*X,22),(s*(X-22),22)),L((s*(X-22),-22),(s*(X-22),22))) for s in(-1,1)]; tube('cir',[(13*math.cos(a),13*math.sin(a),.0) for a in np.linspace(0,6.283,49)[:-1]],.12,wl,None,True)
    gm=fl('#F8F8FA',.3,.25); nm=fl('#DDE4F2',.8)
    for s in(-1,1):
        gx=s*X; [tube('gl',[a,b],.28,gm) for a,b in(((gx,-13,0),(gx,-13,9.7)),((gx,13,0),(gx,13,9.7)),((gx,-13.1,9.6),(gx,13.1,9.6)))]; [tube('gl2',[(gx,q*13,9.6),(gx+s*3.0,q*13,9.4),(gx+s*7,q*13,.1)],.09,gm) for q in(-1,1)]
        for i in range(27): y=-13+i; tube('nt',[(gx,y,9.6),(gx+s*3.,y,9.3),(gx+s*7,y,.05)],.03,nm)
        for j in range(12): q=j/11; x_,z_=(gx+s*3*q/.3,9.6-.3*q/.3) if q<.3 else (gx+s*(3+4*(q-.3)/.7),9.3*(1-(q-.3)/.7)+.05); tube('nt',[(x_,-13,z_),(x_,13,z_)],.03,nm)
    cp=[picture('stand%d'%i,crowdpic(3200,800,i+1),emit=.55) for i in range(3)]; ct=pt('#5A6488',.85,.6); bx=['KESHU PARTHU','GO GO GO','KESHU PARTHU','SUNRISE CUP']
    def stand(cx,cy,l,rot,k):
        e=empty('std'); e.location=(cx,cy,0); e.rotation_euler=(0,0,rot)
        box('sdw',(l,1.2,4.4),ct,(0,0,2.2),e,.05); nb=max(3,int(l/26)); 
        for i in range(nb): im=board(bx[(i+k)%4],l/nb-1.2,2.3,((22,60,140),(200,50,50),(20,24,48))[(i+k)%3],(255,240,200),'latin',.62,name='adb%d%d'%((i+k)%4,(i+k)%3)); q=quad_('adq',[(-l/2+.6+i*l/nb,-.75,.4),(-l/2+(i+1)*l/nb-.6,-.75,.4),(-l/2+(i+1)*l/nb-.6,-.75,2.9),(-l/2+.6+i*l/nb,-.75,2.9)],im,e)
        for t in range(2):
            y0,z0,y1,z1=((.6,4.4,24,20),(26,25,50,46))[t]; n=max(1,round(l/64))
            for i in range(n): quad_('stq',[(-l/2+i*l/n,y0,z0),(-l/2+(i+1)*l/n,y0,z0),(-l/2+(i+1)*l/n,y1,z1),(-l/2+i*l/n,y1,z1)],cp[(i+t+k)%3],e)
            box('stf',(l,2.4,4.2 if t==0 else 1.4),ct,(0,y1+1.2,z1+(1.4 if t==0 else .5)),e,.05)
        box('srf',(l,30,1.0),pt('#D8DEEC',.9,.4),(0,40,62),e,.1); [tube('srp',[(-l/2+4+i*(l-8)/6,52,46),(-l/2+4+i*(l-8)/6,40,61.5)],.5,fl('#C8D0E4',.4),e) for i in range(7)]
    stand(0,52,190,0,0); stand(0,-52,190,math.pi,1); stand(94,0,120,-math.pi/2,2); stand(-94,0,120,math.pi/2,0)
    lm=M('flood',flat,(1.,.98,.92),.5,40.)
    for x in(-88,88):
        for y in(-72,72): a=math.atan2(-y,-x); e=empty('fld'); e.location=(x*1.02,y,0); e.rotation_euler=(0,0,a); tube('fp',[(0,0,0),(0,0,76)],1.1,fl('#8A94B0',.4),e); box('fb',(1.2,17,10),fl('#6A7490',.4),(0,0,81),e,.1); [sphere('fl',1.15,lm,e,(1.1,-6.6+i*3.3,77.8+j*3.1),(.4,1,1),12) for i in range(5) for j in range(3)]
    box('scb',(1.6,30,13),fl('#10142C',.4),(98,0,69),bev=.1); im=PI.new('RGB',(900,380),(12,16,34)); d=ImageDraw.Draw(im); f=FT('latin',210); d.text((120,60),'3 : 0',font=f,fill=(255,206,80)); face_quad('scq',(97.0,0,69),28,11.5,'W',picture('scoreq',im,emit=2.2))
    W['skies']=dict(day=skydome('asky',[(0,(8,12,38)),(1,(40,50,104))],1.0,None,3,None,True,R=170,z1=130)); [_lamp(W,'f%d'%i,'AREA',(x,y,76),Vector((-x,-y,-70)).to_track_quat('-Z','Y').to_euler(),52000,(.92,.96,1.),(16,10)) for i,(x,y) in enumerate(((-86,-68),(86,-68),(-86,68),(86,68)))]; sun(W,(-.35,.45,-.82),1.9,(.94,.97,1.),.03); return _finish(W,(.30,.36,.62),.45)
def quad_(n,P,mat,e=None):
    o=mesh(n,P,[(0,1,2,3)],mat,e,False); l=o.data.uv_layers.new(name='UVMap') if not o.data.uv_layers else o.data.uv_layers[0]
    for k,li in enumerate(o.data.polygons[0].loop_indices): l.data[li].uv=((0,0),(1,0),(1,1),(0,1))[k]
    return o
def l_arena(W,m): pass
# ================================================================ over the clouds
def above():
    W={}; r=random.Random(5); mt=N('cldm'); g=mt.n('NewGeometry').outputs['Position']; n=mt.n('TexNoise',_Scale=.35,_Detail=6.); mt.l(g,n.inputs[0]); mt.l(mt.ramp(n.outputs[0],[(.3,(.86,.90,.98)),(.65,(1,1,1))]),mt.p.inputs['Base Color']); mt.set(Roughness=1.); mt.p.inputs['Emission Color'].default_value=(.80,.86,1.,1); mt.p.inputs['Emission Strength'].default_value=.12; ml=mt.m; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); b=bpy.context.object; bd=b.data; D.objects.remove(b); bd.materials.append(ml); [p.__setattr__('use_smooth',True) for p in bd.polygons]; j=0
    def puff(x,y,z,s,f=.72): nonlocal j; o=link(D.objects.new('cl%d'%j,bd)); j+=1; o.location=(x,y,z); o.scale=(s*r.uniform(.9,1.3),s*r.uniform(.85,1.2),s*f); o.rotation_euler=(0,0,r.random()*6)
    for i in range(420):
        x,y=r.uniform(-120,120),r.uniform(-34,150); d=math.hypot(x,y); s=r.uniform(3.,7.)*(1+d/90)
        if d<9: continue
        puff(x,y,-s*.52-.6+.03*d*r.random(),s)
    for i in range(40): a=i*.157+r.random()*.1; q=r.uniform(1.9,8.5); s=r.uniform(1.0,1.9)*(.65+q/9); puff(q*math.cos(a),q*math.sin(a),-s*.62-.35,s)
    for x,y,h in((-34,46,20),(30,62,26),(-70,80,30),(64,40,18),(4,110,34),(-14,28,8),(18,24,7)):
        for i in range(16): t=i/15; s=h*.34*(1-.55*t); puff(x+r.uniform(-1,1)*h*.42*(1-t),y+r.uniform(-1,1)*h*.3,h*t*.8-2,s,.9)
    box('nul',(.1,.1,.1),fl('#000000'),(0,0,-90),bev=0); W['skies']=dict(day=skydome('abd',[(0,(40,116,220)),(1,(178,222,250))],1.1,None,3,R=200,z1=150),gold=skydome('abg',[(0,(70,96,190)),(.55,(240,160,130)),(1,(255,220,150))],1.05,None,3,R=200,z1=150)); sun(W,(-.62,.40,-.40),5.4); return _finish(W,(.66,.76,.98),.9)
def l_above(W,m): g=m=='gold'; _pick(W,'gold' if g else 'day'); _set(W,'sun',5.0 if g else 5.6,(1,.60,.36) if g else (1,.93,.82)); _bg(W,(.62,.56,.86) if g else (.66,.76,.98),.75 if g else .95)
OUT_=((-.35,-.30,.70))
_add('jungle',jungle,l_jungle); _add('lane',lane,l_lane,-.05,1); _add('bank',bank,l_lane,-.05,1); _add('moon',moon,l_moon,.0,1); _add('arena',arena,l_arena,.10,1); _add('above',above,l_above,-.10,1)
