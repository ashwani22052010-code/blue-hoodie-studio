import os
from toon import *
from rigbase import box, revolve, tube, sphere, N, reset, mesh, grid_faces, Vector
from PIL import Image as PI, ImageDraw, ImageFont
import random,os
ROOT=os.path.dirname(os.path.abspath(__file__)); os.makedirs(ROOT+'/tex',exist_ok=True)
HERO=(-7.2,3.4); COL=(-7.2,1.0,9.2); ROW=(3.4,-4.0,-11.4)
def paint(name,c1,c2,rough=.6,scale=.35,bump=.0,spec=.3):
    m=N(name); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=scale,_Detail=5.,_Roughness=.55,_Distortion=.6); m.l(g,n.inputs[0]); m.l(m.ramp(n.outputs[0],[(.3,c1),(.7,c2)]),m.p.inputs['Base Color']); m.set(Roughness=rough,Specular_IOR_Level=spec); return m.m
def flat(name,c,rough=.5,emit=0,spec=.3):
    m=N(name); m.set(Base_Color=(*c,1),Roughness=rough,Specular_IOR_Level=spec)
    if emit: m.set(Emission_Color=(*c,1),Emission_Strength=emit)
    return m.m
def woodp(name,c1,c2,ax='X',rough=.38):
    m=N(name); tc=m.n('TexCoord').outputs['Object']; mp=m.n('Mapping'); m.l(tc,mp.inputs[0]); mp.inputs['Scale'].default_value=dict(X=(.25,3,3),Y=(3,.25,3),Z=(3,3,.25))[ax]
    oi=m.n('ObjectInfo'); mu=m.n('Math',operation='MULTIPLY'); m.l(oi.outputs['Random'],mu.inputs[0]); mu.inputs[1].default_value=30; cb=m.n('CombineXYZ'); [m.l(mu.outputs[0],cb.inputs[i]) for i in(0,1,2)]; m.l(cb.outputs[0],mp.inputs['Location'])
    n=m.n('TexNoise',_Scale=1.1,_Detail=4.,_Roughness=.55,_Distortion=1.4); m.l(mp.outputs[0],n.inputs[0]); m.l(m.ramp(n.outputs[0],[(.30,c1),(.48,c2),(.55,tuple(a*.5+b*.5 for a,b in zip(c1,c2))),(.70,c2)]),m.p.inputs['Base Color']); m.set(Roughness=rough); return m.m
def picture(name,im,emit=0,rough=.7):
    p=ROOT+f'/tex/{name}.png'; q_=f'{p}.{os.getpid()}.png'; im.save(q_); os.replace(q_,p); m=N(name); t=m.n('TexImage'); t.image=D.images.load(p); uv=m.n('UVMap'); m.l(uv.outputs[0],t.inputs[0]); m.l(t.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=rough)
    if emit: m.l(t.outputs[0],m.p.inputs['Emission Color']); m.set(Emission_Strength=emit)
    return m.m
def quad(name,pts,mat):
    o=mesh(name,pts,[(0,1,2,3)],mat,None,False); u=o.data.uv_layers.new(name='UVMap')
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    return o
FT=lambda f,s: ImageFont.truetype(f'{ROOT}/fonts/{f}.ttf',s)
def board_img():
    im=PI.new('RGB',(1680,720),(30,72,58)); d=ImageDraw.Draw(im); r=random.Random(3)
    from PIL import ImageFilter
    s=PI.new('L',im.size,0); ds=ImageDraw.Draw(s)
    for _ in range(26): x,y=r.randrange(1680),r.randrange(720); ds.ellipse((x-200,y-50,x+200,y+50),fill=r.randrange(18,46))
    im=PI.composite(PI.new('RGB',im.size,(120,150,140)),im,s.filter(ImageFilter.GaussianBlur(38))); d=ImageDraw.Draw(im); W=(236,240,232); Y=(250,224,130)
    d.text((60,30),'गति के नियम',font=FT('kalam-devanagari-700',92),fill=Y); d.line((60,150,500,146),fill=Y,width=6); d.text((1330,34),'14 / 07',font=FT('kalam-latin-700',84),fill=W)
    d.text((70,200),'1.  F = m x a',font=FT('kalam-latin-700',96),fill=W); d.text((70,330),'2.  v = u + at',font=FT('kalam-latin-700',96),fill=W); d.text((70,470),'H.W.  Q. 4, 5, 9',font=FT('kalam-latin-700',84),fill=(245,170,150))
    d.arc((900,240,1500,900),200,325,fill=W,width=7); d.ellipse((1150,200,1230,280),outline=Y,width=8); d.line((1195,290,1195,420),fill=(245,170,150),width=7); d.polygon([(1175,410),(1215,410),(1195,445)],fill=(245,170,150)); d.text((1235,320),'mg',font=FT('kalam-latin-700',70),fill=W); return im
def poster(k):
    P=[((246,196,70),(200,60,60),'पानी बचाओ'),((64,120,190),(250,240,220),'SPORTS DAY'),((236,232,214),(60,130,90),'पेड़ लगाओ'),((120,70,150),(250,220,120),'SCIENCE FAIR')][k]
    im=PI.new('RGB',(480,640),P[0]); d=ImageDraw.Draw(im); 
    if k==0: d.polygon([(240,90),(140,300),(340,300)],fill=(70,150,220)); d.ellipse((138,230,342,434),fill=(70,150,220)); d.ellipse((180,320,220,380),fill=(190,225,245))
    if k==1: d.ellipse((130,120,350,340),fill=(230,80,60)); d.arc((150,110,250,350),-70,70,fill=(255,255,255),width=8); d.arc((230,110,330,350),110,250,fill=(255,255,255),width=8)
    if k==2: d.rectangle((222,280,258,440),fill=(120,80,50)); [d.ellipse(b,fill=(70,150,90)) for b in((130,180,270,320),(210,170,350,320),(165,90,315,240))]
    if k==3: d.ellipse((180,170,300,290),fill=P[1]); d.ellipse((80,190,400,270),outline=(255,255,255),width=10)
    f=FT('deva' if k%2==0 else 'latin',78 if k%2==0 else 62); w=d.textlength(P[2],font=f); d.text(((480-w)/2,470),P[2],font=f,fill=P[1]); d.rectangle((0,0,479,639),outline=(255,255,255),width=14); return im
def sky_img():
    from PIL import ImageFilter
    w,h=2400,1200; y=np.linspace(0,1,h)[:,None,None]; a=(np.array([96,170,232])*(1-y)+np.array([206,232,246])*y)*np.ones((h,w,1)); im=PI.fromarray(a.astype('u1')); d=ImageDraw.Draw(im); r=random.Random(5)
    for cx,cy,s in((420,300,1.2),(1150,190,1.),(1850,340,1.4),(2250,150,.8)):
        for i in range(9): x=cx+(i-4)*55*s; q=(70-abs(i-4)*11+r.randrange(18))*s; d.ellipse((x-q,cy-q,x+q,cy+q*.75),fill=(252,253,255))
    d.rectangle((1250,560,2050,1010),fill=(232,196,150)); 
    for i in range(9):
        for j in range(3): d.rectangle((1290+i*84,600+j*130,1340+i*84,680+j*130),fill=(126,168,196))
    d.rectangle((1230,540,2070,566),fill=(190,110,84))
    for i in range(46):
        x=i*56+r.randrange(-20,20); q=r.randrange(70,150); yy=980-r.randrange(0,120)*(1 if not 1200<x<2080 else .2); g=r.choice([(86,158,72),(104,176,80),(72,140,70),(124,190,90)]); d.ellipse((x-q,yy-q,x+q,yy+q),fill=g); d.ellipse((x-q*.7,yy-q*.85,x+q*.4,yy+q*.1),fill=tuple(min(255,c+18) for c in g))
    d.rectangle((0,1010,w,h),fill=(150,196,104)); return im.filter(ImageFilter.GaussianBlur(5))
def wallclock(W,CL,cr):
    W['clock']=CL; W['cr']=cr
    rim=flat('clockrim',(.10,.12,.18),.3); im=PI.new('RGB',(900,900),(250,247,238)); d=ImageDraw.Draw(im)
    for i in range(60):
        a=i/60*math.tau; L=70 if i%5==0 else 30; d.line((450+410*math.sin(a),450-410*math.cos(a),450+(410-L)*math.sin(a),450-(410-L)*math.cos(a)),fill=(24,26,40),width=16 if i%5==0 else 6)
    f=FT('latin',104)
    for i in range(1,13): a=i/12*math.tau; t=str(i); w=d.textlength(t,font=f); d.text((450+285*math.sin(a)-w/2,450-285*math.cos(a)-84),t,font=f,fill=(24,26,40))
    o=revolve('cr',[(cr-.02,-.0),(cr+.22,.0),(cr+.22,.35),(cr,.38),(cr-.03,.2)],rim); o.location=CL-Vector((0,.2,0)); o.rotation_euler=(-math.pi/2,0,0); quad('cfc',[CL+Vector((-cr,-.05,-cr)),CL+Vector((cr,-.05,-cr)),CL+Vector((cr,-.05,cr)),CL+Vector((-cr,-.05,cr))],None)
    cf=D.objects['cfc']; cf.data.materials.clear(); 
    V=[(CL.x+cr*1.01*math.sin(a),CL.y-.02,CL.z+cr*1.01*math.cos(a)) for a in np.linspace(0,math.tau,49)[:-1]]; D.objects.remove(cf); cf=mesh('cfc',V,[tuple(range(48))],picture('clock',im),None,False); u=cf.data.uv_layers.new(name='UVMap')
    for l in cf.data.loops: v=cf.data.vertices[l.vertex_index].co; u.data[l.index].uv=(.5-(v.x-CL.x)/(2*cr),.5+(v.z-CL.z)/(2*cr))
def build():
    W={}; s=bpy.context.scene
    cream=paint('cream',(.80,.66,.46),(.88,.76,.57)); mint=paint('mint',(.20,.50,.47),(.27,.58,.54)); stripe=flat('stripe',(.72,.22,.07)); white=paint('ceil',(.72,.68,.60),(.80,.76,.68)); trim=paint('trim',(.78,.70,.56),(.86,.79,.66),.45)
    w1=woodp('desk',(.42,.20,.075),(.56,.30,.12)); w1y=woodp('desky',(.42,.20,.075),(.56,.30,.12),'Y'); wd=woodp('door',(.30,.12,.05),(.42,.19,.08),'Z'); steel=flat('steel',(.10,.20,.30),.35,spec=.5)
    # floor: big polished tiles
    m=N('floor'); g=m.n('NewGeometry').outputs['Position']; br=m.n('TexBrick',offset=0.,_Scale=1.); m.l(g,br.inputs[0]); br.inputs['Color1'].default_value=(.62,.47,.33,1); br.inputs['Color2'].default_value=(.70,.55,.40,1); br.inputs['Mortar'].default_value=(.33,.24,.17,1); br.inputs['Mortar Size'].default_value=.035; br.inputs['Brick Width'].default_value=3.2; br.inputs['Row Height'].default_value=3.2
    n=m.n('TexNoise',_Scale=.6,_Detail=6.); m.l(g,n.inputs[0]); mx=m.n('MixRGB',blend_type='MULTIPLY'); mx.inputs[0].default_value=.5; m.l(br.outputs[0],mx.inputs[1]); m.l(m.ramp(n.outputs[0],[(.3,(.75,.72,.70)),(.7,(1,1,1))]),mx.inputs[2]); m.l(mx.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=.16,Specular_IOR_Level=.45)
    box('floor',(34,40,.2),m.m,(4,-5.5,-.1),bev=0)
    X0,X1,Y0,Y1,H=-12.,20.,-24.,13.,16.
    def wall(n,c,size):  # two-tone Indian school wall: mint dado, stripe, cream
        x,y=c; sx,sy=size; return [box(n,(sx,sy,5.2),mint,(x,y,2.6),bev=0),box(n,(sx*1.0+(.04 if sx<1 else 0),sy+(.04 if sy<1 else 0),.28),stripe,(x,y,5.3),bev=0),box(n,(sx,sy,H-5.4),cream,(x,y,(H+5.4)/2),bev=0)]
    # window wall
    WY=(2.,-8.4,-18.8); ww=7.6; z0,z1=4.6,12.8; edges=[Y1]+[v for y in WY for v in(y+ww/2,y-ww/2)]+[Y0]
    for a,b in zip(edges[::2],edges[1::2]): wall('pier',(X0-.2,(a+b)/2),(.5,a-b))
    for y in WY:
        box('sillw',(.5,ww,z0),mint,(X0-.2,y,z0/2),bev=0); box('head',(.5,ww,H-z1),cream,(X0-.2,y,(H+z1)/2),bev=0); box('sill',(1.1,ww+.6,.25),trim,(X0+.12,y,z0),bev=.05)
        for q in(-ww/2,0,ww/2): box('fr',(.34,.30,z1-z0),trim,(X0-.1,y+q,(z0+z1)/2),bev=.04)
        for q in(z0+.1,z0+5.6,z1-.1): box('fr',(.30,ww,.26),trim,(X0-.1,y,q),bev=.04)
    wall('front',(4,Y0-.2),(32.4,.5)); wall('right',(X1+.2,-5.5),(.5,37.5))
    dx0,dx1,dz=12.6,17.4,10.6; wall('backL',((X0+dx0)/2,Y1+.2),(dx0-X0,.5)); wall('backR',((dx1+X1)/2,Y1+.2),(X1-dx1,.5)); box('doorhead',(dx1-dx0,.5,H-dz),cream,((dx0+dx1)/2,Y1+.2,(H+dz)/2),bev=0)
    for x in(dx0,dx1): box('df',(.4,.9,dz),trim,(x,Y1+.1,dz/2),bev=.05)
    box('df',(dx1-dx0+.4,.9,.4),trim,((dx0+dx1)/2,Y1+.1,dz),bev=.05); dl=box('leaf',(4.5,.25,10.3),wd,(dx1+2.1,Y1-.9,5.2),bev=.05); dl.rotation_euler=(0,0,-.35)
    # corridor beyond the door
    box('cf',(120,10,.2),m.m,(12,18.5,-.12),bev=0); box('cw',(120,.4,5.2),mint,(12,23,2.6),bev=0); box('cw',(120,.4,11),cream,(12,23,10.7),bev=0); box('cw',(120,.45,.28),stripe,(12,23,5.3),bev=0); box('cc',(120,10,.2),white,(12,18.5,16),bev=0)
    c=box('ceil',(33,38,.2),white,(4,-5.5,H+.1),bev=0)
    for x in(-4,4,12): box('beam',(.7,37,.8),white,(x,-5.5,H-.35),bev=.04)
    lm=flat('lampm',(1.,.96,.88),emit=9); W['lamps']=lm
    for y in(-1,-14):
        for x in(0,8): box('tube',(4.6,.30,.22),lm,(x,y,H-1.0),bev=.05); box('tubeh',(5.,.55,.16),trim,(x,y,H-.82),bev=.03)
    fan=flat('fan',(.62,.50,.36),.4); W['fans']=[]
    for x,y in((0,-7),(8,-7)):
        e=empty('fan'); e.location=(x,y,H-2.4); revolve('fm',[(0.001,-.25),(.4,-.22),(.55,0),(.4,.2),(0.001,.25)],fan,e,24)
        for k in range(3): b=box('bl',(3.4,.62,.05),fan,(0,0,0),e,.02); b.matrix_local=Matrix.Rotation(k*math.tau/3,4,'Z')@Matrix.Translation((2.1,0,0)); 
        tube('rod',[(x,y,H-2.2),(x,y,H-1)],.07,fan); W['fans'].append(e)
    # blackboard, clock, posters
    box('bf',(15.4,.35,6.9),w1,(3,Y0+.2,8.3),bev=.08); quad('bb',[(3+7.3,Y0+.42,5.2),(3-7.3,Y0+.42,5.2),(3-7.3,Y0+.42,11.4),(3+7.3,Y0+.42,11.4)],picture('board',board_img())); 
    D.objects['bb'].scale=(1,1,1); box('tray',(14,.5,.14),w1,(3,Y0+.6,4.95),bev=.03)
    wallclock(W,Vector((3,Y0+.30,13.7)),1.45)
    pm=[picture(f'poster{k}',poster(k)) for k in range(4)]
    def hang(k,x,z,w=2.6,wall='back',y=None):
        h=w*4/3
        if wall=='back': quad('po',[(x-w/2,Y1-.08,z-h/2),(x+w/2,Y1-.08,z-h/2),(x+w/2,Y1-.08,z+h/2),(x-w/2,Y1-.08,z+h/2)],pm[k])
        if wall=='right': quad('po',[(X1-.08,x+w/2,z-h/2),(X1-.08,x-w/2,z-h/2),(X1-.08,x-w/2,z+h/2),(X1-.08,x+w/2,z+h/2)],pm[k])
        if wall=='front': quad('po',[(x+w/2,Y0+.08,z-h/2),(x-w/2,Y0+.08,z-h/2),(x-w/2,Y0+.08,z+h/2),(x+w/2,Y0+.08,z+h/2)],pm[k])
    hang(0,-8.6,9.2,2.9); hang(3,10.2,9.0,2.6); hang(2,-5.0,9.4,2.5); hang(1,-9,9.2,2.6,'front'); hang(2,14.5,9.2,2.6,'front'); hang(1,2,9,2.8,'right'); hang(0,-5,9,2.6,'right'); hang(3,-13,9,2.6,'right')
    cork=paint('cork',(.45,.26,.12),(.56,.34,.17),scale=6); box('nb',(9.2,.2,4.4),cork,(2.6,Y1-.1,9.0),bev=.04); box('nbf',(9.6,.12,4.8),w1,(2.6,Y1-.02,9.0),bev=.04); r=random.Random(8)
    for i in range(13): x=-1.2+(i%7)*1.25+r.uniform(-.15,.15); z=8.0+(i//7)*2.0+r.uniform(-.15,.15); o=box('np',(1.0,.03,1.3+r.uniform(-.3,.2)),flat('np%d'%i,r.choice([(.9,.88,.8),(.95,.80,.35),(.55,.78,.9),(.95,.60,.55),(.65,.85,.55)]),.8),(x,Y1-.24,z),bev=0); o.rotation_euler=(0,r.uniform(-.08,.08),0)
    # almirah + shelf at the back
    al=paint('almirah',(.20,.30,.42),(.26,.37,.50),.35); box('al',(4.4,2.2,8.6),al,(-9.4,Y1-1.3,4.3),bev=.08); 
    for q in(-1,1): box('ald',(2.0,.1,8.0),al,(-9.4+q*1.06,Y1-2.44,4.3),bev=.05); box('alh',(.12,.16,.8),trim,(-9.4+q*.22,Y1-2.55,4.6),bev=.03)
    for i in range(6): box('bk',(.9+r.uniform(-.2,.3),1.4,.34),flat('bk%d'%i,r.choice([(.6,.08,.06),(.08,.22,.5),(.7,.45,.08),(.12,.38,.2)]),.6),(-10.2+.12*r.uniform(-1,1)+(i//3)*1.7,Y1-1.3,8.8+(i%3)*.36),bev=.03)
    # outside
    quad('sky',[(-60,-150,-7),(-60,110,-7),(-60,110,52),(-60,-150,52)],picture('sky',sky_img(),emit=1.15)); [setattr(l,'uv',(l.uv[0]*2.2,l.uv[1])) for l in D.objects['sky'].data.uv_layers[0].data]; D.objects['sky'].visible_shadow=False
    box('ground',(47,300,.2),flat('grass',(.20,.42,.10),.9),(-36.2,-10,-1.1),bev=0); box('pitch',(7,26,.05),flat('pitchm',(.52,.38,.20),.9),(-46,-1.5,-.97),bev=0)
    # desks and chairs
    W['chairs']={}
    def desk(x,y,k):
        y-=2.15; box('top',(4.3,2.5,.20),w1,(x,y,3.0),bev=.07); box('shelf',(3.8,2.0,.10),w1,(x,y+.05,2.35),bev=.03); box('modesty',(3.9,.10,1.1),w1,(x,y-1.05,2.35),bev=.03)
        for a in(-1,1):
            for b in(-1,1): tube('lg',[(x+a*1.9,y+b*.95,2.9),(x+a*1.95,y+b*1.0,.05)],.085,steel)
    def chair(x,y):
        e=empty('chair'); e.location=(x,y,0); box('seat',(2.0,1.9,.16),w1y,(0,0,1.66),e,.06); box('cb',(2.0,.14,1.15),w1,(0,.98,3.2),e,.06)
        for a in(-1,1): tube('cl',[(a*.85,.95,3.7),(a*.88,.95,1.6),(a*.92,1.02,.05)],.075,steel,e); tube('cl',[(a*.85,-.8,1.6),(a*.9,-.86,.05)],.075,steel,e)
        return e
    for i,x in enumerate(COL):
        for j,y in enumerate(ROW): desk(x,y,i*3+j); W['chairs'][i,j]=chair(x,y+.1)
    # things on desks, bags on the floor
    bc=[(.62,.08,.07),(.06,.20,.50),(.80,.45,.06),(.10,.36,.20),(.36,.14,.46)]
    def book(x,y,z,k,a=0,sz=(1.05,1.4,.16)): o=box('book',sz,flat('bookm%d'%k,bc[k%5],.5),(x,y,z+sz[2]/2),bev=.03); o.rotation_euler=(0,0,a); p=box('pages',(sz[0]*.96,sz[1]*.96,sz[2]*.6),flat('pg',(.88,.85,.75),.8),(x+.03,y-.03,z+sz[2]/2),bev=0); p.rotation_euler=(0,0,a)
    def bottle(x,y,z,c): e=empty('bo'); e.location=(x,y,z); revolve('b',[(0.001,0),(.22,0),(.24,.05),(.24,.75),(.14,.92),(.14,1.0)],flat('bm%.2f'%c[0],c,.2,spec=.6),e,24); revolve('bc',[(0.001,1.16),(.16,1.15),(.17,.98)],flat('bcap',(.9,.9,.9),.3),e,24)
    for i,x in enumerate(COL):
        for j,y in enumerate(ROW):
            if (i,j)==(0,0): continue
            k=i*3+j; book(x-1.2+.2*U_(k,1),y-2.3,3.1,k,.2*U_(k,2)-.1)
            if k%2: book(x-1.2,y-2.25,3.26,k+2,-.15)
            if k%3==0: bottle(x+1.6,y-2.9,3.1,((.05,.45,.75),(.9,.35,.10),(.2,.65,.35))[k%2])
            e=empty('bag'); e.location=(x+2.9,y-1.2,0); e.rotation_euler=(-.12,0,U_(k,5)*1.2); bm=D.materials.get('bag%d'%(k%5)) or flat('bag%d'%(k%5),bc[(k+3)%5],.7); box('bg',(1.5,.85,2.0),bm,(0,0,1.0),e,.32); box('bg2',(1.15,.5,.95),bm,(0,-.5,.65),e,.2); tube('bh',[(-.25,.1,1.95),(0,.1,2.3),(.25,.1,1.95)],.06,trim,e)
    book(HERO[0]-1.45,HERO[1]-2.6,3.1,1,.12); book(HERO[0]-1.42,HERO[1]-2.6,3.26,2,-.08); bottle(HERO[0]+1.75,HERO[1]-3.0,3.1,(.05,.45,.75))
    # light
    def lamp(n,t,loc,rot,p,c,size=1):
        l=D.lights.new(n,t); l.energy=p; l.color=c
        if t=='AREA': l.shape='RECTANGLE'; l.size,l.size_y=size
        if t=='SUN': l.angle=.012
        o=link(D.objects.new(n,l)); o.location=loc; o.rotation_euler=rot; W[n]=o; o.visible_camera=False; return o
    sd=Vector((.80,-.34,-.62)); lamp('sun','SUN',(0,0,30),sd.to_track_quat('-Z','Y').to_euler(),7.5,(1,.80,.55))
    for i,y in enumerate(WY): lamp('win%d'%i,'AREA',(X0+.35,y,8.8),(0,-math.pi/2,0),420,(.86,.93,1.),(7.5,7))
    lamp('fill','AREA',(6,-6,15.2),(0,0,0),900,(1,.92,.80),(22,26)); lamp('corr','AREA',(13,18.5,15.5),(0,0,0),520,(1,.93,.80),(20,7))
    w=D.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.75,1); w.node_tree.nodes['Background'].inputs[1].default_value=.25
    cam=D.cameras.new('cam'); co=link(D.objects.new('cam',cam)); s.camera=co; W['cam']=co; W['world_objs']=[o for o in D.objects if o.type in('MESH','CURVE')]; return W
def look(co,loc,tgt,lens=35,roll=0,f=None,focus=None):
    loc=Vector(loc); tgt=Vector(tgt); co.location=loc; co.rotation_mode='QUATERNION'; co.rotation_quaternion=(tgt-loc).to_track_quat('-Z','Y')@Euler((0,0,roll)).to_quaternion(); co.data.lens=lens; co.data.clip_end=1200
    co.data.dof.use_dof=bool(f)
    if f: co.data.dof.aperture_fstop=f/6; co.data.dof.focus_distance=(Vector(focus)-loc).length if focus is not None else (tgt-loc).length
def plate_setup(w,h,spp):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transparent_max_bounces=12; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=6; c.use_light_tree=False
    s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=.42; s.render.image_settings.file_format='PNG'
KIDS=[('ria',1,1,0,dict(hair='pony',hairc='#2B1A14',top='#D9534F',cloth='plain',hood=False,pants='#3B4A6B',shoe='#C94C4C'),dict(lash=1)),
('sam',2,1,0,dict(hair='neat',hairc='#17171F',top='#F0E3C0',cloth='shirt',hood=False,pants='#5A4636',shoe='#6B4A33'),dict(glass=1)),
('zoya',1,2,0,dict(hair='bob',hairc='#1B1420',top='#7A4FA3',cloth='plain',hood=False,pants='#2E2A3F',shoe='#D8D3E8'),dict(lash=1)),
('dev',2,0,0,dict(hair='messy',hairc='#6B3F1D',top='#E0A326',cloth='plain',hood=False,pants='#3F4F3A',shoe='#8A5A2B'),dict(freckle=1)),
('ivy',0,1,0,dict(hair='bun',hairc='#7A3B1E',top='#5FA777',cloth='plain',hood=False,pants='#3A3350',shoe='#5FA777'),dict(lash=1))]
