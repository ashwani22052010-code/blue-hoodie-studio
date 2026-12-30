"""Places of the film 'blink' (2026-12-30): mars (day: everything red; gold: the sun goes down blue), rings (one runs on Saturn's rings), astra (the planet of the nearest star: a red sun over half of the sky, trees that glow),
seabed (the bottom of the sea), homef (the family's living room eight and a half years later: other walls, another table)."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,math,inspect,places
from farland import smooth_,stat,duz,sandm
from coast import rocky,field,tufts,nz2
from dream import quads,leafs
from land import _add,_pick,_set,_bg
S_,C_=math.sin,math.cos
def ground(name,cs,scale=.12,wave=None,rough=.95,bump=.45,emit=None):
    m=N(name); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=scale,_Detail=9.,_Roughness=.62); m.l(g,n.inputs[0]); n2=m.n('TexNoise',_Scale=1.9,_Detail=5.); m.l(g,n2.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.6
    m.l(m.ramp(n.outputs[0],[(.32,hx(cs[0])),(.50,hx(cs[1])),(.68,hx(cs[2]))]),x.inputs[1]); m.l(m.ramp(n2.outputs[0],[(.30,(.72,.70,.74)),(.62,(1,1,1))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color'])
    b=m.n('Bump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.2; m.l(n2.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); m.set(Roughness=rough); return m.m
def pic(name,im,at,w,h,emit=1.):
    """a picture that stands in the sky and shines by itself (black = nothing is lost: put it before a dark sky)"""
    p=ROOT+f'/tex/{name}.png'; im.save(p); e=N(name); t=e.n('TexImage'); t.image=D.images.load(p,check_existing=False); uv=e.n('UVMap'); e.l(uv.outputs[0],t.inputs[0]); e.l(t.outputs[0],e.p.inputs['Emission Color']); e.p.inputs['Base Color'].default_value=(0,0,0,1); e.set(Emission_Strength=emit,Roughness=1.)
    if im.mode=='RGBA': e.l(t.outputs[1],e.p.inputs['Alpha'])
    x,y,z=at; o=mesh(name,[(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[(0,1,2,3)],e.m,None,False); l=o.data.uv_layers.new(name='UVMap'); [l.data[i].__setattr__('uv',u) for i,u in enumerate(((0,0),(1,0),(1,1),(0,1)))]; return o
def mesas(cs,L,name='mesb'):
    me=N(name); g=me.n('NewGeometry').outputs['Position']; w=me.n('TexWave',_Scale=.05,_Distortion=2.); w.bands_direction='Z'; me.l(g,w.inputs[0]); me.l(me.ramp(w.outputs[0],[(.1,hx(cs[0])),(.45,hx(cs[1])),(.8,hx(cs[2]))]),me.p.inputs['Base Color']); me.set(Roughness=.95)
    for x,y,a,h in L:
        n=26; R_=[a*(1+.16*nz2(i*3.1,x)) for i in range(n)]; V=[(x+R_[i]*k*C_(i/n*6.283),y+R_[i]*.6*k*S_(i/n*6.283),z) for z,k in((-3,1.45),(h*.35,1.12),(h*.42,1.0),(h*.95,.93),(h,.86)) for i in range(n)]; mesh('ms',V+[(x,y,h)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(4) for i in range(n)]+[(4*n+i,4*n+(i+1)%n,5*n) for i in range(n)],me.m,None,False)
# ================================================================ Mars
def rover(x,y,z,rot=.0,s=1.):
    e=empty('rov'); e.location=(x,y,z); e.rotation_euler=(0,0,rot); e.scale=(s,)*3; w,g,k,o=fl('#F2EEE6',.4,spec=.5),fl('#C9A04A',.3,spec=.8),fl('#2A2A32',.6),fl('#3A6FB0',.3,spec=.6)
    box('rv',(4.6,3.0,1.1),w,(0,0,2.2),e,.16); box('rv',(5.4,4.2,.12),o,(-.4,0,2.86),e,.03); [box('rv',(.06,4.2,.04),w,(-2.6+i*1.1,0,2.94),e,0) for i in range(5)]
    for q in(-1,1): [(revolve('rw',[(.001,-.3),(.78,-.3),(.86,-.18),(.86,.18),(.78,.3),(.001,.3)],k,e,28).__setattr__('location',(px,q*2.1,.86)),None) for px in(-2.3,0,2.3)]; tube('rv',[(-2.3,q*2.1,.9),(-1.1,q*1.8,1.9),(2.3,q*2.1,.9)],.10,g,e); tube('rv',[(0,q*2.1,.9),(.6,q*1.8,1.7)],.10,g,e)
    for o_ in [x_ for x_ in D.objects if x_.name.startswith('rw')]: o_.rotation_euler=(math.pi/2,0,0)
    tube('rv',[(1.8,0,2.8),(1.8,0,5.2)],.13,w,e); box('rv',(1.0,1.7,.72),w,(1.9,0,5.4),e,.14); [sphere('rv',.26,k,e,(2.42,q*.42,5.42),seg=14) for q in(-1,1)]; [sphere('rv',.10,fl('#8FE0FF',.2,1.),e,(2.64,q*.42,5.5),seg=10) for q in(-1,1)]; tube('rv',[(-1.8,.8,2.9),(-1.8,.8,4.4)],.05,g,e); revolve('rv',[(.001,.0),(.5,.12),(.8,.4),(.76,.42),(.46,.18),(.001,.08)],w,e,28).location=(-1.8,.8,4.4)
MA=lambda x,y: duz(x*.9+40,y+18)*.8*smooth_(11,40,math.hypot(x*.8,y+3))+.10*nz2(x*.8,y*.8)
def mars():
    W={}; r=random.Random(8); g=ground('marsg',('#A8401F','#C8582C','#E07A44')); field('mg',MA,-190,190,-70,210,190,150,g); st=rocky('mst','#6E2A18','#A04A2A','#CC7448',.8,.95,.9)
    for i in range(130):
        x,y=r.uniform(-60,60),r.uniform(-26,70); q=r.uniform(.15,.5) if i%7 else r.uniform(.9,2.6)
        if abs(x)<13 and -14<y<6: q=min(q,.22)
        sphere('mrc',1,st,None,(x,y,MA(x,y)+q*.2),(q,q*.8,q*.66),12).__setattr__('rotation_euler',(r.random(),r.random(),r.random()*3))
    mesas(('#8A3A22','#B4583A','#D08058'),((-96,150,30,30),(-46,180,22,40),(66,172,34,52),(122,140,22,26),(14,196,18,22)),'mesm'); rover(11.5,3.5,MA(11.5,3.5),-2.5,1.05)
    W['skies']=dict(day=skydome('mad',[(0,(176,92,58)),(.55,(222,140,92)),(1,(248,196,148))],1.05,None,31,R=230,z1=150),gold=skydome('mag',[(0,(46,28,44)),(.55,(120,66,64)),(.86,(150,108,120)),(1,(110,160,214))],1.05,None,12,R=230,z1=150))
    im=PI.new('RGBA',(700,700),(120,180,255,0)); a=np.zeros((700,700,4)); y,x=np.mgrid[-1:1:700j,-1:1:700j]; q=np.hypot(x,y); a[...,:3]=(120,190,255); a[...,3]=np.clip(1-q,0,1)**2.2*200; d=q<.13; a[d]=(236,248,255,255); W['blue']=pic('mabl',PI.fromarray(a.astype('u1'),'RGBA'),(-58,184,36),110,110,1.7)
    sun(W,(.55,.42,-.55),5.6,(1.,.86,.72)); return _finish(W,(.92,.62,.46),.85)
def l_mars(W,m):
    g=m=='gold'; _pick(W,'gold' if g else 'day'); W['blue'].hide_render=not g; _set(W,'sun',2.6 if g else 5.6,(.62,.78,1.) if g else (1.,.86,.72)); _bg(W,(.42,.40,.62) if g else (.92,.62,.46),.75 if g else .85)
# ================================================================ Saturn: a river of ice round a planet
def saturnpic(n=1300):
    """the planet and its rings, seen almost from their edge"""
    w=int(n*2.5); y,x=np.mgrid[1.08:-1.08:n*1j,-2.7:2.7:w*1j]; q=np.hypot(x,y/.94); b=y*1.0+.05*np.sin(x*2); c=np.stack([np.interp(b,np.linspace(-1,1,13),v) for v in zip(*[(150,120,92),(188,150,108),(214,176,128),(232,198,150),(222,180,126),(240,212,168),(248,226,186),(238,206,158),(224,186,136),(236,204,158),(210,170,124),(184,148,112),(150,122,98)])],-1)
    l=np.clip(.35+.9*(x*.62+y*.35+np.sqrt(np.maximum(0,1-q*q))*.62),.06,1.1)[...,None]; A=np.where((q<1)[...,None],c*l,0); al=np.clip((1-q)/.004,0,1)
    v=y*C_(.10)-x*S_(.10); u=x*C_(.10)+y*S_(.10); e=np.hypot(u,v/.17); k=np.interp(e,[1.20,1.26,1.5,1.62,1.95,1.99,2.05,2.09,2.35,2.45],[0,.55,.75,.95,1.,.08,.10,.85,.75,0]); band=(.84+.16*np.sin(e*63)+.10*np.sin(e*151))[...,None]; R=np.array([246,226,190.])*band; vis=np.where((v>0)&(q<1),0,k)
    sh=np.where((v>0)&(x<-.2)&(np.abs(y+.1)<.9)&(e<2.0),.75,1.)[...,None]; A=A*(1-vis[...,None])+R*sh*vis[...,None]; al=np.maximum(al,vis); return PI.fromarray(np.dstack([np.clip(A,0,255),al*255]).astype('u1'),'RGBA')
def rgz(x,y): return .30*nz2(x*1.1,y*1.3)+.16*nz2(x*2.7,y*3.1)-2.6*smooth_(6.5,9.5,abs(y+1+1.6*S_(x*.09)))
def rings():
    W={}; r=random.Random(4); ic=N('ricb'); g=ic.n('NewGeometry').outputs['Position']; n=ic.n('TexNoise',_Scale=.34,_Detail=8.); ic.l(g,n.inputs[0]); ic.l(ic.ramp(n.outputs[0],[(.30,hx('#7FA8D8')),(.48,hx('#CFE2F6')),(.64,hx('#FFFFFF'))]),ic.p.inputs['Base Color']); ic.set(Roughness=.18); b=ic.n('Bump'); b.inputs['Strength'].default_value=.5; ic.l(n.outputs[0],b.inputs['Height']); ic.l(b.outputs[0],ic.p.inputs['Normal'])
    field('rgf',rgz,-170,170,-11,10,300,44,ic.m)
    for i in range(420):
        x=r.uniform(-120,120); far=r.random()<.62; y=r.uniform(14,150) if far else r.choice((-1,1))*r.uniform(8,13)-1; q=r.uniform(.5,1.6)*(1+max(0,y)/45)*(2.2 if i%11==0 and (y>20) else 1); sphere('rgi',1,ic.m,None,(x,y,-2.4-r.random()*1.6-max(0,y)*.02+(q*.3)),(q*r.uniform(.8,1.5),q,q*r.uniform(.6,.95)),10).__setattr__('rotation_euler',(r.random()*3,r.random()*3,r.random()*3))
    # the ring itself, far out: bright and dark bands
    m=N('rband'); g=m.n('NewGeometry').outputs['Position']; s=m.n('SeparateXYZ'); m.l(g,s.inputs[0]); w=m.n('TexNoise',_Scale=.11,_Detail=4.); w.noise_dimensions='1D'; m.l(s.outputs[1],w.inputs['W']); m.l(m.ramp(w.outputs[0],[(.36,hx('#1A1C34')),(.44,hx('#8A8296')),(.52,hx('#E6D8C0')),(.60,hx('#A89A94')),(.66,hx('#F2E8D6'))]),m.p.inputs['Base Color']); m.set(Roughness=.9); mesh('rgb',[(-420,24,-7),(420,24,-7),(420,520,-9),(-420,520,-9)],[(0,1,2,3)],m.m,None,False)
    im=PI.new('RGB',(2400,1000),(8,8,26)); d=ImageDraw.Draw(im)
    for i in range(900): x,y,q=r.randrange(2400),r.randrange(1000),r.choice((1,1,2,2,3,4)); k=r.randrange(140,256); d.ellipse((x,y,x+q,y+q),fill=(k,k,min(255,k+20)))
    W['skies']=dict(day=places.sky_ring('rgsky',im.filter(ImageFilter.GaussianBlur(.5)),1.,980,-160,900,'#04040E')); pic('satp',saturnpic(),(60,500,128),760,304,1.05); sun(W,(-.62,.50,-.46),5.4,(1.,.95,.88),.006); return _finish(W,(.16,.18,.34),.75)
def l_rings(W,m): _pick(W,'day')
# ================================================================ the planet of the nearest star
def asz(x,y): r=math.hypot(x*.85,y+3); return smooth_(14,48,r)*(4.5+4.5*nz2(x*.25,y*.25)+2.*nz2(x*.7,y*.6))*(1.1 if y>0 else .4)+.12*nz2(x*.7,y*.7)
def gtree(x,y,z,h=13,seed=1,c=('#35E0D0','#7AF2E4','#B6FFF0')):
    r=random.Random(seed); b=rocky('gtb','#2A1A44','#4A2E6E','#6E4A96',1.6,.9,.8); lean=r.uniform(-.12,.12); P=[(x+lean*h*t*t+.5*S_(t*4+seed),y+.4*S_(t*3+seed*2),z-.4+h*t) for t in np.linspace(0,1,11)]; tube('gt',P,[.75-.48*t for t in np.linspace(0,1,11)],b); T_=P[-1]
    for i in range(6): a=i*1.047+r.random(); L=h*.34*r.uniform(.8,1.2); tube('gt',[T_,(T_[0]+L*.5*C_(a),T_[1]+L*.5*S_(a),T_[2]+1.2),(T_[0]+L*C_(a),T_[1]+L*S_(a),T_[2]+.4)],[.24,.17,.08],b)
    m=[M('gl%s%d'%(c[0],i),flat,hx(k),.6,[.55,.9,1.35][i]) for i,k in enumerate(c)]
    for i in range(46): a,q,u=r.uniform(0,6.28),r.random()**.6*h*.42,r.uniform(-.8,2.6); s=r.uniform(.45,1.15); sphere('gtl',1,m[i%3],None,(T_[0]+q*C_(a),T_[1]+q*S_(a),T_[2]+u*(1-q/h)),(s,s,s*.72),12)
    for i in range(9): a,q=r.uniform(0,6.28),r.uniform(.8,h*.36); z1=T_[2]-r.uniform(2.,h*.42); X,Y=T_[0]+q*C_(a),T_[1]+q*S_(a); tube('gtv',[(X,Y,T_[2]),(X+.1,Y,z1)],.035,m[0]); sphere('gtd',.20,m[2],None,(X+.1,Y,z1),seg=10)
def isle(x,y,z,s=1.,seed=1):
    r=random.Random(seed); st=rocky('isr','#3A2656','#5E4080','#8A62A8',.5,.95,.9); n=30; L=((0,1.),(-.12,1.04),(-.4,.8),(-.8,.46),(-1.25,.16),(-1.5,.02)); V=[(x+s*7*k*(1+.15*S_(i*1.3+seed+j))*C_(i/n*6.283),y+s*5*k*(1+.12*C_(i*1.9+seed))*S_(i/n*6.283),z+s*5.4*zz) for j,(zz,k) in enumerate(L) for i in range(n)]
    mesh('is',V,[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(len(L)-1) for i in range(n)],st,None,False); sphere('ist',1,ground('asg',('#3A2A78','#5A3FA6','#8A5FD0')),None,(x,y,z-.1),(s*7.1,s*5.1,s*.7),32); [gtree(x+s*r.uniform(-4,4),y+s*r.uniform(-2.4,2.4),z+.2,s*r.uniform(5,8),seed*7+i,(('#35E0D0','#7AF2E4','#B6FFF0'),('#F05AC8','#FF8ADA','#FFC0EE'))[i%2]) for i in range(2)]
    fm=M('isf',flat,hx('#9FF0FF'),.3,.7); [mesh('isfa',[(x+s*(3.4+.35*k),y-s*4.9,z-.1),(x+s*(3.9+.35*k),y-s*4.9,z-.1),(x+s*(4.0+.4*k),y-s*5.3,z-s*13),(x+s*(3.3+.4*k),y-s*5.3,z-s*13)],[(0,1,2,3)],fm,None,False) for k in range(3)]
def astra():
    W={}; r=random.Random(6); g=ground('asg',('#3A2A78','#5A3FA6','#8A5FD0')); field('ag',asz,-170,170,-60,190,170,140,g)
    gm=M('asgr',paint,hx('#2FA8A0'),hx('#7AF2E4'),.7,.8); tufts('agt',asz,(-46,46,-20,60),5200,gm,(.5,1.7),3,lambda x,y:not(abs(x)<9 and -9<y<2)); gm2=M('asgr2',paint,hx('#C8449A'),hx('#FF9ADF'),.7,.8); tufts('agu',asz,(-46,46,-18,50),1500,gm2,(.5,1.4),9,lambda x,y:not(abs(x)<9 and -9<y<2))
    for i,(x,y,h) in enumerate(((-15,9,15),(17,12,17),(-26,24,20),(29,27,19),(-8,34,16),(9,40,18),(-40,38,22),(44,44,22),(-20,-6,11),(24,-3,12))): gtree(x,y,asz(x,y),h,i+1,(('#35E0D0','#7AF2E4','#B6FFF0'),('#F05AC8','#FF8ADA','#FFC0EE'),('#F2B23C','#FFD87A','#FFF0C0'))[i%3])
    for i in range(34):      # mushrooms that shine
        x,y=r.uniform(-32,32),r.uniform(-12,34); q=r.uniform(.5,1.5)
        if abs(x)<10 and -10<y<3: continue
        c=('#FFB45A','#7AF2E4','#FF8ADA')[i%3]; z=asz(x,y); tube('msh',[(x,y,z-.1),(x+.1,y,z+q*1.3)],.16*q,fl('#E8D8F8',.6)); revolve('msc',[(.001,.75*q),(.5*q,.62*q),(.9*q,.2*q),(.94*q,0),(.5*q,.06*q),(.001,.1*q)],M('mc'+c,flat,hx(c),.5,.8),None,24).location=(x+.1,y,z+q*1.1)
    [isle(*p) for p in((-44,78,34,1.9,1),(38,96,46,2.4,2),(4,120,30,1.5,3),(-78,120,56,2.2,4))]
    W['skies']=dict(day=skydome('asd',[(0,(26,16,66)),(.45,(92,40,120)),(.78,(222,92,122)),(1,(255,178,120))],1.05,(250,150,190),17,R=230,z1=300,stars=False,cap='#140a36'))
    n=1100; y,x=np.mgrid[1:-1:n*1j,-1:1:n*1j]; q=np.hypot(x,y); f=.5+.5*np.sin(y*22+3*np.sin(x*5+y*4))*.4; A=np.stack([np.full_like(q,255),np.clip(92+50*f+60*(1-q/.72),0,255),np.clip(60+26*f,0,255)],-1); al=np.where(q<.72,255,np.clip(1-(q-.72)/.28,0,1)**2*150); A=np.where((q<.72)[...,None],A,np.array([255,120,90.])); pic('assun',PI.fromarray(np.dstack([A,al]).astype('u1'),'RGBA'),(26,150,48),168,168,1.15)
    sun(W,(-.18,.72,-.46),3.2,(1.,.62,.50)); _lamp(W,'key','AREA',(-8,-26,22),(math.radians(52),0,math.radians(-14)),9000,(.86,.80,1.),(24,16)); return _finish(W,(.62,.46,.86),.85)
def l_astra(W,m): _pick(W,'day')
# ================================================================ the bottom of the sea
def seabed():
    W={}; r=random.Random(9); z_=lambda x,y:.5*nz2(x*.5,y*.5)*smooth_(6,24,math.hypot(x,y))+.10*nz2(x*1.4,y*1.2)+smooth_(30,80,y)*9; field('sbf',z_,-120,120,-50,130,150,120,ground('sbg',('#3F7F96','#6FB0B4','#A8D8C8'))); C=('#F0607A','#F2A23C','#B45AD0','#FF8A6A','#5AD0C0','#F2D060')
    for i in range(70):
        x,y=r.uniform(-42,42),r.uniform(-10,52); 
        if abs(x)<8 and y<7: continue
        c=C[i%6]; m=rocky('cor'+c,'#%02x%02x%02x'%tuple(int(v*150) for v in hx(c)),c,'#FFE0D0',1.4,.8,.6); z=z_(x,y); h=r.uniform(1.6,5.)
        if i%3==0: [tube('cb',[(x,y,z-.2),(x+.5*C_(a)*h*.4,y+.3*S_(a),z+h*.5),(x+C_(a+.3)*h*.5,y+.4*S_(a),z+h*r.uniform(.8,1.1))],[.34,.24,.13],m) for a in np.arange(6)*1.05]
        elif i%3==1: sphere('cs',1,m,None,(x,y,z+h*.2),(h*.5,h*.45,h*.42),24)
        else: n=9; mesh('cf',[(x+(j-n/2)*h*.14*(1+k),y+.2*S_(j*1.3),z+k*h) for k in(0,.5,1.) for j in range(n)],[(k*n+j,k*n+j+1,(k+1)*n+j+1,(k+1)*n+j) for k in range(2) for j in range(n-1)],m,None,False)
    gm=M('swd',paint,hx('#1F6A5A'),hx('#4FC08A'),.7,.9); tufts('swt',z_,(-44,44,8,60),1500,gm,(2.5,8.),4)
    W['skies']=dict(day=skydome('sbd',[(0,(120,226,236)),(.35,(40,150,190)),(.8,(16,84,140)),(1,(12,60,110))],1.0,None,3,R=230,z1=130)); sun(W,(.15,.25,-.95),3.4,(.66,.95,1.)); return _finish(W,(.22,.62,.78),1.05)
def l_seabed(W,m): _pick(W,'day')
# ================================================================ the living room, eight and a half years later
_s=inspect.getsource(land.home)
for a,b in (("'#E9C98C','#4F8F86'","'#C9D3E2','#7A86A8'"),("table(-11,1.2,6.4,4.0,3.9,w1,pt('#F6F0E2',.96,.85))","revolve('rtb',[(.001,0),(1.5,0),(1.4,.25),(.35,.5),(.30,3.5),(3.1,3.62),(3.2,3.75),(3.1,3.9),(.001,3.9)],pt('#EEF1F6',.94,.4),None,60).location=(-11,1.2,0)"),("'#5FA08F',.86,.45","'#8E96B4',.86,.45"),("'#6FB09E',.9,.45","'#A2AAC6',.9,.45"),("cu=pt('#E8A24A')","cu=pt('#6F86C4')"),("'#C8574A','#F0C05A'","'#6E7A94','#C9D3E2'"),("'#D9743A',.85,.5","'#5B6FB0',.85,.5"),("def home()","def homef()"),("[box('chk',(6.92,.42,.02),fl('#E2705A',.9),(-11,1.2+q*1.1,3.99),bev=0) for q in(-1.4,-.5,.5,1.4)]","0"),("'win','#E8734A'","'win','#8FA0C8'"),("'win','#C8503C'","'win','#7A8CBC'")): assert a in _s,a; _s=_s.replace(a,b)
_i=_s.index("    revolve('frb'"); _j=_s.index('\n',_i); _s=_s[:_i]+_s[_j+1:]      # no bowl of fruit: there stands the bread
exec(compile(_s,'homef','exec'),{**land.__dict__},globals())
_add('mars',mars,l_mars,-.05,1); _add('rings',rings,l_rings,.0,1); _add('astra',astra,l_astra,.0,1); _add('seabed',seabed,l_seabed,.0,1); _add('homef',homef,land.l_home)
