"""Corridor, bedroom (night) and the street outside school. Same units and painterly materials as the classroom."""
from world import *
import world
def _lamp(W,n,t,loc,rot,p,c,size=(1,1),ang=.012):
    l=D.lights.new(n,t); l.energy=p; l.color=c
    if t=='AREA': l.shape='RECTANGLE'; l.size,l.size_y=size
    if t=='SUN': l.angle=ang
    if t=='POINT': l.shadow_soft_size=size[0]
    o=link(D.objects.new(n,l)); o.location=loc; o.rotation_euler=rot; W[n]=o; o.visible_camera=False; return o
def _finish(W,bg,st):
    s=bpy.context.scene; w=D.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*bg,1); b.inputs[1].default_value=st; W['bg']=b
    cam=D.cameras.new('cam'); co=link(D.objects.new('cam',cam)); s.camera=co; W['cam']=co; W['world_objs']=[o for o in D.objects if o.type in('MESH','CURVE')]; return W
def M(name,f,*a,**k): return D.materials.get(name) or f(name,*a,**k)
def board(txt,w,h,bg,fg,font='deva',size=.6,name=None):
    im=PI.new('RGB',(int(w*120),int(h*120)),bg); d=ImageDraw.Draw(im); f=FT(font,int(h*120*size)); 
    while d.textlength(txt,font=f)>w*112: f=FT(font,f.size-4)
    b=d.textbbox((0,0),txt,font=f); d.text((w*60-(b[0]+b[2])/2,h*60-(b[1]+b[3])/2),txt,font=f,fill=fg); d.rectangle((3,3,w*120-4,h*120-4),outline=fg,width=6); return picture(name or 'sg_%x'%abs(hash((txt,w,h))),im)
def face_quad(n,c,w,h,face,mat):
    """picture hung flat; face = direction it looks at"""
    x,y,z=c; R=dict(S=((-1,0),),N=((1,0),),E=((0,-1),),W=((0,1),))[face][0]; R={'N':(-1,0),'S':(1,0),'E':(0,1),'W':(0,-1)}[face]   # viewer's right-hand direction
    a=(x-R[0]*w/2,y-R[1]*w/2); b=(x+R[0]*w/2,y+R[1]*w/2); return quad(n,[(a[0],a[1],z-h/2),(b[0],b[1],z-h/2),(b[0],b[1],z+h/2),(a[0],a[1],z+h/2)],mat)

# ---------------------------------------------------------------- corridor: x -7..7, y -45..30, windows on -x, classrooms on +x
def corridor():
    W={}; cream=paint('cream',(.80,.66,.46),(.88,.76,.57)); mint=paint('mint',(.20,.50,.47),(.27,.58,.54)); stripe=flat('stripe',(.72,.22,.07)); white=paint('ceil',(.72,.68,.60),(.80,.76,.68)); trim=paint('trim',(.78,.70,.56),(.86,.79,.66),.45); wd=woodp('door',(.30,.12,.05),(.42,.19,.08),'Z'); w1=woodp('desk',(.42,.20,.075),(.56,.30,.12)); r=random.Random(5)
    m=N('floor'); g=m.n('NewGeometry').outputs['Position']; br=m.n('TexBrick',offset=0.,_Scale=1.); m.l(g,br.inputs[0])
    for k,v in(('Color1',(.62,.47,.33,1)),('Color2',(.70,.55,.40,1)),('Mortar',(.33,.24,.17,1)),('Mortar Size',.035),('Brick Width',3.2),('Row Height',3.2)): br.inputs[k].default_value=v
    m.l(br.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=.14,Specular_IOR_Level=.5)
    X0,X1,Y0,Y1,H=-7,7,-48,32,14; box('floor',(16,82,.2),m.m,(0,-8,-.1),bev=0); box('ceil',(16,82,.2),white,(0,-8,H+.1),bev=0)
    def seg(x,y,l):
        box('d',(.5,l,5.2),mint,(x,y,2.6),bev=0); box('s',(.54,l,.28),stripe,(x,y,5.3),bev=0); box('c',(.5,l,H-5.4),cream,(x,y,(H+5.4)/2),bev=0)
    WY=[24,13,2,-9,-20,-31,-42]; ww=6.4; z0,z1=4.6,11.4; e=[Y1]+[v for y in WY for v in(y+ww/2,y-ww/2)]+[Y0]
    for a,b in zip(e[::2],e[1::2]): seg(X0-.2,(a+b)/2,a-b)
    for y in WY:
        box('sw',(.5,ww,z0),mint,(X0-.2,y,z0/2),bev=0); box('hd',(.5,ww,H-z1),cream,(X0-.2,y,(H+z1)/2),bev=0); box('sill',(1.0,ww+.5,.25),trim,(X0+.12,y,z0),bev=.05)
        for q in(-ww/2,0,ww/2): box('fr',(.34,.28,z1-z0),trim,(X0-.1,y+q,(z0+z1)/2),bev=.04)
        for q in(z0+.1,z0+4.4,z1-.1): box('fr',(.30,ww,.24),trim,(X0-.1,y,q),bev=.04)
    DY=[18,-4,-26]; dw=4.8; dz=10.4; e=[Y1]+[v for y in DY for v in(y+dw/2,y-dw/2)]+[Y0]
    for a,b in zip(e[::2],e[1::2]): seg(X1+.2,(a+b)/2,a-b)
    for i,y in enumerate(DY):
        box('dh',(.5,dw,H-dz),cream,(X1+.2,y,(H+dz)/2),bev=0)
        for q in(-1,1): box('df',(.8,.36,dz),trim,(X1+.1,y+q*dw/2,dz/2),bev=.05)
        box('df',(.8,dw+.36,.36),trim,(X1+.1,y,dz),bev=.05); box('leaf',(.24,dw-.4,dz-.2),wd,(X1+.35,y,dz/2),bev=.05); box('glass',(.1,1.1,1.6),flat('dgl',(.55,.72,.78),.1),(X1+.2,y+.9,7.6),bev=.02); revolve('kn',[(0.001,-.16),(.14,-.12),(.16,0),(.14,.12),(0.001,.16)],flat('brass',(.75,.5,.15),.3,spec=.8),None,20).location=(X1+.08,y-1.7,4.7)
        face_quad('cn',(X1-.12,y+3.6,8.6),1.9,1.0,'W',board(['8 - A','8 - B','LAB'][i],1.9,1.0,(34,70,120),(250,245,230),'latin'))
    for y,k in((9.5,0),(6.3,3),(-10,2),(-13.2,1),(-18,0)): face_quad('po',(X1-.10,y,8.6),2.5,3.3,'W',picture(f'poster{k}',poster(k)))
    cork=paint('cork',(.45,.26,.12),(.56,.34,.17),scale=6); box('nbf',(.12,7.8,4.6),w1,(X1-.05,-34,8.6),bev=.04); box('nb',(.2,7.4,4.2),cork,(X1-.1,-34,8.6),bev=.04)
    for i in range(10): o=box('np',(.03,.95,1.25),flat('np%d'%i,r.choice([(.9,.88,.8),(.95,.80,.35),(.55,.78,.9),(.95,.60,.55)]),.8),(X1-.24,-37+(i%5)*1.5,7.7+(i//5)*1.9),bev=0); o.rotation_euler=(r.uniform(-.08,.08),0,0)
    for y in(6.8,-12,-19): 
        box('bs',(1.7,6,.22),w1,(X1-1.3,y,2.0),bev=.06)
        for q in(-2.5,2.5): box('bl',(1.4,.25,2),flat('steel',(.10,.20,.30),.35),(X1-1.3,y+q,1),bev=.04)
    pot=paint('pot',(.48,.17,.08),(.58,.24,.11)); lf=[flat('lf%d'%i,c,.6) for i,c in enumerate(((.08,.30,.08),(.13,.42,.10),(.20,.50,.14)))]
    for y in(7.5,-14.5,-36.5):
        revolve('pot',[(0.001,0),(.7,0),(.95,1.5),(1.05,1.5),(1.05,1.75),(.85,1.75),(.8,1.6),(0.001,1.6)],pot,None,32).location=(X0+1.5,y,0)
        for i in range(16): a=i*2.4; o=sphere('lf',1,r.choice(lf),None,(X0+1.5+.8*math.cos(a)*(.5+i/20),y+.8*math.sin(a)*(.5+i/20),2.4+i*.13),(.20,.62,.95),14); o.rotation_euler=(r.uniform(.4,1.),0,a)
    lm=flat('lampm',(1.,.96,.88),emit=8); W['lamps']=lm
    for y in range(-40,30,14): box('tube',(.3,4.6,.22),lm,(0,y,H-.6),bev=.05); box('tb',(.55,5,.16),trim,(0,y,H-.42),bev=.03)
    # far ends
    for y,f in((Y1,'S'),(Y0,'N')):
        box('ed',(14.4,.5,5.2),mint,(0,y,2.6),bev=0); box('es',(14.4,.54,.28),stripe,(0,y,5.3),bev=0); box('ec',(14.4,.5,H-5.4),cream,(0,y,(H+5.4)/2),bev=0); face_quad('eb',(0,y+(-.3 if f=='S' else .3),8.8),7,3,f,board('सदा सच बोलो',7,3,(236,228,204),(150,50,40)))
    quad('sky',[(-60,-470,-7),(-60,430,-7),(-60,430,52),(-60,-470,52)],picture('sky',sky_img(),emit=1.15)); [setattr(l,'uv',(l.uv[0]*7.6,l.uv[1])) for l in D.objects['sky'].data.uv_layers[0].data]; D.objects['sky'].visible_shadow=False; box('ground',(47,900,.2),flat('grass',(.20,.42,.10),.9),(-31,-10,-1.1),bev=0)
    _lamp(W,'sun','SUN',(0,0,30),Vector((.80,-.30,-.60)).to_track_quat('-Z','Y').to_euler(),7.,(1,.80,.55))
    for i,y in enumerate(WY): _lamp(W,'win%d'%i,'AREA',(X0+.4,y,8),(0,-math.pi/2,0),260,(.86,.93,1.),(6.5,6))
    _lamp(W,'fill','AREA',(0,-8,H-.9),(0,0,0),900,(1,.92,.80),(10,70)); return _finish(W,(.55,.62,.75),.25)
def light_corridor(W,mood):
    d=mood=='dim'; W['sun'].data.energy=.5 if d else 7.; 
    for i in range(7): W[f'win{i}'].data.energy=130 if d else 260; W[f'win{i}'].data.color=(.62,.76,1.) if d else (.86,.93,1.)
    W['fill'].data.energy=340 if d else 900; W['fill'].data.color=(.62,.74,1.) if d else (1,.92,.80); W['lamps'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=4 if d else 8; D.materials['sky'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.4 if d else 1.15

# ---------------------------------------------------------------- bedroom at night: x -10..10, y -9..9; bed along the back wall (+y), window on -x
def bedroom():
    W={}; wall=paint('bwall',(.28,.36,.55),(.34,.43,.63)); wall2=paint('bwall2',(.22,.29,.46),(.27,.35,.54)); trim=paint('btrim',(.70,.66,.58),(.80,.75,.66),.5); w1=woodp('bwood',(.34,.16,.06),(.48,.25,.10)); fl=woodp('bfloor',(.30,.15,.07),(.42,.23,.11),'Y',.3); r=random.Random(3); X0,X1,Y0,Y1,H=-11,11,-12,9,13.5
    for i in range(12): box('fl',(1.8,21.4,.2),fl,(-10+i*1.84,-1.5,-.1),bev=.02)
    box('ceil',(23,22,.2),wall2,(0,-1.5,H+.1),bev=0); box('bw',(22.4,.5,H),wall,(0,Y1+.2,H/2),bev=0); box('rw',(.5,21.4,H),wall,(X1+.2,-1.5,H/2),bev=0); box('fw',(22.4,.5,H),wall,(0,Y0-.2,H/2),bev=0)
    z0,z1,ya,yb=4.8,11.,-3.2,3.4
    box('lw',(.5,Y1-yb,H),wall,(X0-.2,(Y1+yb)/2,H/2),bev=0); box('lw',(.5,ya-Y0,H),wall,(X0-.2,(ya+Y0)/2,H/2),bev=0); box('lw',(.5,yb-ya,z0),wall,(X0-.2,(ya+yb)/2,z0/2),bev=0); box('lw',(.5,yb-ya,H-z1),wall,(X0-.2,(ya+yb)/2,(H+z1)/2),bev=0)
    for q in(ya,(ya+yb)/2,yb): box('wf',(.35,.28,z1-z0),trim,(X0-.1,q,(z0+z1)/2),bev=.04)
    for q in(z0,7.9,z1): box('wf',(.35,yb-ya,.26),trim,(X0-.1,(ya+yb)/2,q),bev=.04)
    box('sill',(1.2,yb-ya+.7,.25),trim,(X0+.2,(ya+yb)/2,z0),bev=.05); cur=paint('curt',(.55,.22,.10),(.66,.30,.15),.8)
    for y,l in((ya-1.0,2.4),(yb+1.0,2.4)):
        P=[(X0+.45+.16*math.sin(i*1.1),y-l/2+l*i/28) for i in range(29)]; mesh('cu',[(x,yy,z) for x,yy in P for z in(3.4,11.8)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(28)],cur)
    tube('rod',[(X0+.45,ya-2.6,11.9),(X0+.45,yb+2.6,11.9)],.09,w1)
    for x in(X0+.2,X1-.05): box('sk',(.2,21,.7),trim,(x,-1.5,.35),bev=.03)
    box('sk',(22,.2,.7),trim,(0,Y1-.1,.35),bev=.03)
    # bed: head at +y wall
    sh=paint('sheet',(.62,.66,.80),(.72,.75,.88),.9); bl=paint('blanket',(.10,.20,.50),(.15,.27,.60),.9); box('bf',(7.4,12.5,1.0),w1,(4.6,2.6,1.1),bev=.12); box('hb',(7.6,.5,5.2),w1,(4.6,Y1-.4,2.9),bev=.15); box('mt',(7.0,12,1.0),sh,(4.6,2.5,2.0),bev=.35); box('bk',(7.2,7.4,.5),bl,(4.6,-.1,2.45),bev=.22); box('fold',(7.24,1.1,.62),sh,(4.6,3.9,2.45),bev=.25)
    for x in(2.9,6.3): o=box('pl',(2.9,1.9,.8),sh,(x,7.0,2.85),bev=.36); o.rotation_euler=(.25,0,.04)
    # desk with lamp under the window
    box('dt',(3.6,7.6,.24),w1,(X0+2.2,-7.4,4.1),bev=.07); 
    for y in(-11,-3.9): box('dl',(3.2,.3,4),w1,(X0+2.2,y,2),bev=.05)
    lm=flat('blampm',(1.,.72,.36),emit=16); W['blamp']=lm; mt=flat('blm',(.62,.12,.08),.35); e=empty('lampb'); e.location=(X0+1.5,-5.2,4.22); revolve('lb',[(0.001,0),(.62,0),(.62,.12),(.12,.2),(.09,1.7),(0.001,1.7)],mt,e,32); revolve('ls',[(.95,1.5),(.45,2.55),(.40,2.55),(.88,1.5)],mt,e,40); sphere('lbulb',.26,lm,e,(0,0,1.75),seg=20)
    cl=[(.62,.10,.08),(.08,.24,.52),(.72,.46,.08),(.12,.40,.24),(.40,.16,.48)]
    for i in range(6): box('bo',(1.5,.32,1.3+.3*U_(i,3)),flat('bob%d'%(i%5),cl[i%5],.6),(X0+1.2,-10.6+i*.36,4.9+.15*U_(i,3)),bev=.03)
    box('nbk',(1.3,1.7,.14),flat('bob1',cl[1],.6),(X0+2.6,-7.6,4.3),bev=.03)
    # wall things, wardrobe, door
    def P(k,x,z,w=2.7): face_quad('po',(x,Y1-.08,z),w,w*4/3,'S',picture(f'poster{k}',poster(k)))
    P(1,-3.2,8.6); P(3,-6.4,8.9,2.4); wdr=woodp('ward',(.26,.13,.06),(.38,.20,.09),'Z'); box('wr',(5.0,2.6,10.2),wdr,(-7.6,Y1-1.4,5.1),bev=.1) if 0 else None
    box('dr',(.2,4.8,10.2),woodp('bdoor',(.40,.20,.09),(.52,.29,.14),'Z'),(X1-.02,-7.2,5.1),bev=.05); 
    for y in(-9.8,-4.6): box('df',(.6,.36,10.4),trim,(X1-.1,y,5.2),bev=.05)
    box('df',(.6,5.5,.36),trim,(X1-.1,-7.2,10.4),bev=.05); box('rug',(8,7,.10),paint('rug',(.50,.16,.10),(.62,.24,.14),.95,scale=1.2),(-2.4,-1.8,.05),bev=.04); box('rug2',(6.6,5.6,.12),paint('rugb',(.70,.50,.24),(.78,.58,.30),.95,scale=1.2),(-2.4,-1.8,.055),bev=.04)
    sphere('fb',.75,flat('fbm',(.85,.83,.78),.5),None,(-7.6,3.8,.75),seg=28); o=box('bag',(2.0,1.2,2.6),flat('sbag',(.04,.08,.20),.8),(.2,7.8,1.3),None,.4)
    box('sd',(1.9,1.9,2.6),w1,(-.2,6.0,1.3),bev=.06) if 0 else None; box('shf',(4.6,1.0,.2),w1,(-4.6,Y1-.6,5.2),bev=.04)
    for i in range(7): box('bo',(.34,.9,1.1+.35*U_(i,5)),flat('bob%d'%(i%5),cl[i%5],.6),(-6.4+i*.42,Y1-.6,5.9+.17*U_(i,5)),bev=.03)
    revolve('tr',[(0.001,0),(.4,0),(.4,.15),(.1,.3),(.1,.6),(.45,.9),(.5,1.5),(.44,1.5),(0.001,.9)],flat('gold',(.9,.6,.15),.25,spec=.9),None,28).location=(-3.0,Y1-.6,5.3)
    # night sky
    im=PI.new('RGB',(1600,1000),(16,26,62)); d=ImageDraw.Draw(im); 
    for i in range(260): x,y,q=r.randrange(1600),r.randrange(760),r.choice((1,1,2,3)); d.ellipse((x,y,x+q,y+q),fill=(220,228,255))
    d.ellipse((900,170,1070,340),fill=(248,244,220)); d.ellipse((945,215,975,245),fill=(228,222,196)); d.ellipse((1000,270,1040,305),fill=(228,222,196))
    for i in range(14): x=i*125; h=r.randrange(140,330); d.rectangle((x,1000-h,x+118,1000),fill=(12,18,40)); [d.rectangle((x+14+a*34,1000-h+20+b*44,x+32+a*34,1000-h+42+b*44),fill=(250,200,110)) for a in range(3) for b in range(h//60) if r.random()<.35]
    quad('nsky',[(-40,-30,-6),(-40,34,-6),(-40,34,34),(-40,-30,34)],picture('nsky',im,emit=.9)); D.objects['nsky'].visible_shadow=False
    _lamp(W,'moon','AREA',(X0-7,1.5,13),Vector((.80,-.05,-.52)).to_track_quat('-Z','Y').to_euler(),5200,(.50,.66,1.),(2.2,2.2)); _lamp(W,'win0','AREA',(X0+.5,.1,8),(0,-math.pi/2,0),130,(.45,.60,1.),(6,6)); _lamp(W,'lampl','POINT',(X0+1.5,-5.2,5.8),(0,0,0),620,(1.,.62,.30),(.3,.3)); _lamp(W,'ceill','AREA',(0,-1.5,H-.5),(0,0,0),700,(1,.80,.56),(8,8)); _lamp(W,'fill','AREA',(4,-11,9),Vector((-.2,1,-.35)).to_track_quat('-Z','Y').to_euler(),90,(.42,.55,1.),(10,6)); return _finish(W,(.10,.14,.30),.35)
def light_bedroom(W,mood):
    L=mood=='lamp'; W['lampl'].data.energy=1300 if L else 0; W['ceill'].data.energy=1500 if L else 0; W['blamp'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=16 if L else 0; W['fill'].data.energy=260 if L else 330; W['moon'].data.energy=2500 if L else 6500; W['win0'].data.energy=80 if L else 240

# ---------------------------------------------------------------- street: road along x, y -5..13; school pavement y<-5, shops y>13
def tree(x,y,s,r,z=0):
    bark=M('bark',paint,(.22,.12,.06),(.32,.19,.10)); gs=[M('tg%d'%i,paint,tuple(v*.85 for v in c),c,.8) for i,c in enumerate(((.16,.40,.09),(.24,.52,.13),(.34,.60,.17)))]
    tube('trk',[(x,y,z),(x+.2*s,y,z+3*s),(x-.1*s,y+.1,z+6*s)],[.55*s,.42*s,.30*s],bark)
    for i in range(13): a=i*2.4; q=(1.9+1.1*U_(i,int(x*7)%50))*s; sphere('lf',q,gs[min(2,i//5)],None,(x+math.cos(a)*2.3*s*(1-i/26),y+math.sin(a)*2.0*s*(1-i/26),z+(6.2+i*.36)*s),(1,1,.86),20)
def shop(x,w,h,wallc,sign,sc,kind,y=20.):
    wm=M('sw%.2f%.2f'%wallc[:2],paint,tuple(v*.92 for v in wallc),wallc,.8); tr=M('strim',flat,(.88,.84,.76)); dk=M('sdark',flat,(.05,.045,.05),.9); d=8.
    box('sb',(w,d,h),wm,(x,y+d/2,h/2),bev=.05); box('cn',(w+.4,d+.4,.5),tr,(x,y+d/2,h),bev=.08); f=y-.02
    if h>13:
        for i in range(int(w//4)):
            xx=x-w/2+2+i*4+(w%4)/2; box('wf',(2.4,.3,3.0),tr,(xx,f,h-4.2),bev=.05); box('wg',(1.9,.34,2.5),M('wgl',flat,(.20,.34,.44),.08,0,.8),(xx,f,h-4.2),bev=.02); box('ws',(2.8,.9,.2),tr,(xx,f-.3,h-5.8),bev=.04)
    zs=9.4; ow=w-1.6; box('op',(ow,.3,7.2),dk,(x,f,3.8),bev=0) if kind!='glass' else None
    im=PI.new('RGB',(600,200)); q=ImageDraw.Draw(im); [q.rectangle((i*60,0,i*60+59,200),fill=sc if i%2 else (245,240,228)) for i in range(10)]; aw=picture('aw%x'%abs(hash(sc)),im) if kind!='glass' else None
    if aw: quad('awn',[(x-w/2+.2,y-3.6,7.2),(x+w/2-.2,y-3.6,7.2),(x+w/2-.2,y-.1,8.5),(x-w/2+.2,y-.1,8.5)],aw); quad('awf',[(x-w/2+.2,y-3.6,6.6),(x+w/2-.2,y-3.6,6.6),(x+w/2-.2,y-3.6,7.2),(x-w/2+.2,y-3.6,7.2)],aw)
    face_quad('sgn',(x,y-.35,9.8),w-.8,2.0,'S',board(sign,w-.8,2.0,sc,(255,246,214),'deva' if any(ord(c)>2000 for c in sign) else 'latin')); box('sgb',(w-.5,.3,2.3),tr,(x,y-.15,9.8),bev=.05)
    r=random.Random(int(x*3)); cs=[(.75,.12,.10),(.10,.30,.62),(.90,.62,.10),(.15,.48,.26),(.85,.40,.12),(.55,.20,.55)]
    if kind=='store':
        for j in range(3):
            box('shl',(ow-.4,.9,.12),tr,(x,y+.1,2.4+j*1.7),bev=.02)
            for i in range(int(ow/.62)): c=r.randrange(6); box('pk',(.44,.5,.6+.7*r.random()),M('pk%d'%c,flat,cs[c]),(x-ow/2+.5+i*.62,y-.1,2.95+j*1.7),bev=.04)
        box('ctr',(ow,1.4,2.6),M('ctr',woodp,(.42,.20,.075),(.56,.30,.12)),(x,y-1.6,1.3),bev=.08)
        for i in range(5): revolve('jar',[(0.001,0),(.34,0),(.36,.9),(.25,1.),(.25,1.15),(0.001,1.15)],M('pk%d'%(i%6),flat,cs[i%6]),None,20).location=(x-ow/2+1+i*1.2,y-1.7,2.6)
    if kind=='glass':
        box('gl',(ow,.2,6.6),M('sgl',flat,(.16,.24,.30),.03,0,1.),(x,f-.05,4.3),bev=.02); [box('gf',(.28,.4,7.2),tr,(x+q*ow/2,f-.05,4),bev=.04) for q in(-1,0,1)]; box('gb',(ow+.3,.5,.9),tr,(x,f-.05,.45),bev=.05)
    if kind=='chai':
        box('ctr',(ow,1.8,3.0),M('chw',woodp,(.36,.16,.06),(.50,.26,.10)),(x,y-2.0,1.5),bev=.08); al=M('alu',flat,(.70,.68,.64),.25,0,.9)
        e=empty('ket'); e.location=(x-1.6,y-2.0,3.3); revolve('kb',[(0.001,0),(.7,0),(.85,.4),(.75,.9),(.4,1.2),(.1,1.3),(0.001,1.4)],al,e,28); tube('sp',[(.7,0,.4),(1.1,0,.7),(1.3,0,1.1)],[.14,.1,.08],al,e); tube('hh',[(-.5,0,1.),(0,0,1.8),(.5,0,1.)],.05,al,e)
        for i in range(6): revolve('gls',[(0.001,0),(.13,0),(.18,.42),(0.001,.40)],M('tea',flat,(.62,.30,.10),.2),None,16).location=(x+.3+i*.45,y-2.4,3.0)
        for i in range(3): revolve('jar',[(0.001,0),(.4,0),(.42,1.),(.3,1.1),(.3,1.3),(0.001,1.3)],M('bis',flat,(.70,.45,.18)),None,20).location=(x+1+i*.95,y-1.5,3.0)
        box('bn',(5,1.4,.2),M('chw',woodp,(.36,.16,.06),(.50,.26,.10)),(x-.5,y-6.0,1.8),bev=.05); [box('bn',(.2,1.2,1.8),M('chw',woodp,(.36,.16,.06),(.50,.26,.10)),(x-.5+q*2.2,y-6.0,.9),bev=.03) for q in(-1,1)]
def street():
    W={}; r=random.Random(9); asp=N('asph'); g=asp.n('NewGeometry').outputs['Position']; n=asp.n('TexNoise',_Scale=.35,_Detail=8.,_Roughness=.7); asp.l(g,n.inputs[0]); asp.l(asp.ramp(n.outputs[0],[(.3,(.15,.15,.17)),(.7,(.22,.22,.24))]),asp.p.inputs['Base Color']); asp.set(Roughness=.75)
    box('road',(260,18,.2),asp.m,(0,4,-.1),bev=0); pv=N('pave'); g=pv.n('NewGeometry').outputs['Position']; br=pv.n('TexBrick',offset=.5,_Scale=1.); pv.l(g,br.inputs[0])
    for k,v in(('Color1',(.62,.50,.38,1)),('Color2',(.70,.58,.45,1)),('Mortar',(.36,.29,.22,1)),('Mortar Size',.03),('Brick Width',2.4),('Row Height',1.6)): br.inputs[k].default_value=v
    pv.l(br.outputs[0],pv.p.inputs['Base Color']); pv.set(Roughness=.8)
    box('pvA',(260,14,.5),pv.m,(0,-12.2,.05),bev=0); box('pvB',(260,30,.5),pv.m,(0,28.2,.05),bev=0); kw=flat('kw',(.86,.84,.78),.7); kb=flat('kby',(.92,.66,.08),.7)
    for i in range(80): x=-120+i*3; m=kw if i%2 else kb; box('kA',(2.96,.5,.6),m,(x,-5.1,.06),bev=.06); box('kB',(2.96,.5,.6),m,(x,13.1,.06),bev=.06)
    for i in range(34): box('ds',(3.4,.35,.03),kw,(-110+i*6.6,4,.01),bev=0)
    for i in range(9): box('zb',(3.2 if 0 else 5.2,1.05,.03),kw,(0,-4+i*2,.012),bev=0)
    # school side: wall, gate, board (y = -19)
    sw=paint('swall',(.82,.60,.34),(.90,.70,.44)); sb=paint('sbase',(.55,.18,.10),(.64,.24,.14)); tr=M('strim',flat,(.88,.84,.76)); Y=-19.2
    for x,w in((-37,58),(37,58)): box('w',(w,.8,6.4),sw,(x,Y,3.2),bev=.05); box('wb',(w,.9,1.8),sb,(x,Y,.9),bev=.05); box('wc',(w,1.2,.4),tr,(x,Y,6.5),bev=.06)
    for x in(-7.4,7.4): box('pil',(1.8,1.8,11),sw,(x,Y,5.5),bev=.1); box('pc',(2.3,2.3,.6),tr,(x,Y,11.1),bev=.1); sphere('pb',.9,tr,None,(x,Y,12.2),seg=24)
    box('arch',(16.6,.8,2.6),sb,(0,Y,12.6),bev=.1); face_quad('sn',(0,Y+.45,12.6),15.6,2.2,'N',board('आदर्श विद्यालय',15.6,2.2,(150,40,30),(255,240,200))); gm=flat('gate',(.06,.16,.34),.35)
    for sd in(-1,1):
        for i in range(8): p=tube('gb',[(sd*6.4,Y-.3-i*.85,.4),(sd*6.4,Y-.3-i*.85,8.2)],.12,gm)
        for z in(1,4.4,7.8): tube('gb',[(sd*6.4,Y-.2,z),(sd*6.4,Y-6.3,z)],.14,gm)
    # school building behind
    bm=paint('sbld',(.88,.74,.52),(.94,.82,.62)); box('bld',(64,10,22),bm,(0,-52,11),bev=.1); box('bldr',(66,12,.8),sb,(0,-52,22.2),bev=.1); wg=flat('wgl2',(.24,.42,.54),.1)
    for j in range(3):
        for i in range(13): box('bw',(3.,.4,3.4),tr,(-28.8+i*4.8,-46.9,4+j*6.6),bev=.04); box('bg',(2.4,.5,2.8),wg,(-28.8+i*4.8,-46.9,4+j*6.6),bev=.02)
        box('bs',(64,.5,.5),sb,(0,-46.8,7.+j*6.6),bev=.04)
    box('yard',(260,40,.3),paint('yard',(.66,.48,.30),(.74,.56,.36)),(0,-40,-.05),bev=0)
    for x in(-24,-14,15,26): tree(x,-28+U_(int(x),1)*5,1.15,r)
    # shop side
    shop(-29,13,17,(.80,.52,.36),'गुप्ता जनरल स्टोर',(176,40,34),'store'); shop(-14.5,13,11.6,(.55,.68,.60),'शर्मा टी स्टॉल',(200,110,20),'chai'); shop(1.5,16,18.5,(.86,.78,.60),'नवभारत बुक डिपो',(26,72,140),'glass'); shop(19,14,12,(.72,.50,.62),'MOBILE POINT',(110,40,130),'store'); shop(-45,15,14.5,(.70,.74,.56),'मिठाई भंडार',(30,110,70),'store')
    for x,h,c in((-60,20,(.78,.62,.50)),(-76,26,(.62,.68,.74)),(-94,18,(.84,.70,.52)),(72,24,(.70,.62,.56)),(90,19,(.82,.70,.58))): shop(x,15,h,c,'CLINIC' if x<0 else 'BANK',(40,90,130),'store')
    for i,(x,h) in enumerate(((104,17),(112,25),(121,20),(-104,22),(-114,17),(-123,24))): box('far',(9,30,h),M('farm%d'%(i%3),paint,*(((.66,.58,.54),(.72,.64,.60)),((.60,.64,.70),(.68,.72,.78)),((.78,.68,.54),(.84,.74,.60)))[i%3]),(x,(-1)**i*24+4,h/2),bev=.1)
    for x in(-128,130): box('fend',(6,70,16),M('farm1',paint,(.60,.64,.70),(.68,.72,.78)),(x,4,8),bev=.1); [tree(x*.93,-10+j*9,1.5,r) for j in range(4)]
    for x in(-52,-68,-84,48,64,82): tree(x,-13,1.1,r,.2)
    world.wallclock(W,Vector((7.4,Y+1.15,8.4)),1.0)
    # playground gap x 28..62 with goal posts of a cricket field
    box('fld',(36,60,.4),paint('fgr',(.22,.46,.12),(.32,.56,.17)),(46,44,.15),bev=0); 
    for x in range(29,64,3): tube('fn',[(x,15,.2),(x,15,3.8)],.10,gm)
    for z in(1.6,3.4): tube('fn',[(28.5,15,z),(40,15,z)],.07,gm); tube('fn',[(47,15,z),(63,15,z)],.07,gm)
    for q in(-.35,0,.35): tube('stp',[(46+q,40,.3),(46+q,40,3.)],.09,flat('stm',(.92,.80,.55)))
    for x in(30,38,54,62): tree(x,64+U_(x,2)*6,1.4,r)
    # bus stop, poles, wires, tree on the pavement, scooter
    st=flat('bst',(.62,.14,.10),.4); 
    for x in(-24.5,-17.5): tube('bp',[(x,-15.6,.3),(x,-15.6,8.6)],.16,st)
    box('br',(9,4.2,.3),st,(-21,-14.6,8.8),bev=.1); box('bbk',(8,.2,3.4),flat('bgl',(.45,.62,.70),.15),(-21,-16,5.4),bev=.04); box('bsn',(6.4,1.3,.22),M('ctr',woodp,(.42,.20,.075),(.56,.30,.12)),(-21,-15.2,2.2),bev=.05); face_quad('bss',(-21,-12.45,9.9),5.6,1.7,'N',board('BUS STOP',5.6,1.7,(24,70,140),(255,250,230),'latin')); [box('bl',(.25,1.1,2.2),st,(-21+q*2.6,-15.2,1.1),bev=.03) for q in(-1,1)]
    pm=flat('pole',(.42,.42,.40),.6)
    for x in(-66,-36,9,40,70):
        tube('pl',[(x,15.,0),(x,15.,20)],[.26,.18],pm); box('pa',(.2,4.4,.2),pm,(x,15.,18.6),bev=.03)
    for a,b in((-66,-36),(-36,9),(9,40),(40,70)):
        for q in(-1.8,0,1.8): tube('wr',[(a,15+q,18.7),((a+b)/2,15+q,17.2),(b,15+q,18.7)],.035,flat('wire',(.04,.04,.05)))
    tree(-31,-12,1.05,r,.2); tree(20,-13,1.1,r,.2); tree(27,17.5,1.,r,.2)
    e=empty('sct'); e.location=(-7.2,16.2,.3); e.rotation_euler=(0,-.10,.5); sc=flat('sctm',(.10,.42,.46),.3,spec=.6); tyre=flat('tyre',(.03,.03,.035),.8)
    for x in(-1.7,1.7): revolve('wh',[(.35,-.18),(.72,-.18),(.80,0),(.72,.18),(.35,.18)],tyre,e,28).matrix_local=Matrix.Translation((x,0,.8))@Matrix.Rotation(math.pi/2,4,'X')
    box('s1',(2.0,.95,1.2),sc,(-1.1,0,1.7),e,.35); box('s2',(1.9,.8,.22),sc,(.5,0,.9),e,.08); o=box('s3',(.3,1.1,2.4),sc,(1.35,0,1.9),e,.12); o.rotation_euler=(0,-.25,0); box('s4',(2.0,.85,.35),flat('seat',(.05,.04,.04),.6),(-1.0,0,2.45),e,.14); tube('hb',[(1.0,-.9,3.35),(1.05,0,3.2),(1.0,.9,3.35)],.09,pm,e); sphere('hl',.28,kw,e,(1.35,0,3.1),seg=16)
    # sky
    im=PI.new('RGB',(2400,900)); a=np.linspace(0,1,900)[:,None,None]; im=PI.fromarray(((np.array([88,164,230])*(1-a)+np.array([214,234,244])*a)*np.ones((900,2400,1))).astype('u1')); d=ImageDraw.Draw(im); rr=random.Random(4)
    for cx,cy,s in((300,260,1.2),(900,180,.9),(1450,300,1.3),(2050,200,1.)):
        for i in range(10): x=cx+(i-5)*58*s; q=(78-abs(i-5)*12+rr.randrange(20))*s; d.ellipse((x-q,cy-q,x+q,cy+q*.7),fill=(252,253,255))
    from PIL import ImageFilter
    sm=picture('ssky',im.filter(ImageFilter.GaussianBlur(4)),emit=1.1); [sm.node_tree.links.remove(l) for l in list(sm.node_tree.links) if l.to_socket.name=='Base Color']; sm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1); sm.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; R=135; n=24
    for i in range(n):
        a0,a1=i/n*math.tau,(i+1)/n*math.tau; o=quad('ssky%d'%i,[(R*math.cos(a1),R*math.sin(a1),-10),(R*math.cos(a0),R*math.sin(a0),-10),(R*math.cos(a0),R*math.sin(a0),95),(R*math.cos(a1),R*math.sin(a1),95)],sm); o.visible_shadow=False; o.visible_diffuse=False
        for l in o.data.uv_layers[0].data: l.uv=(-(i+1-l.uv[0])/n*2,l.uv[1])
    tp=N('stop'); tp.set(Base_Color=(0,0,0,1),Specular_IOR_Level=0,Emission_Color=(*lin('#58A4E6'),1),Emission_Strength=1.1); o=quad('stop',[(-150,-150,94),(150,-150,94),(150,150,94),(-150,150,94)],tp.m); o.visible_shadow=o.visible_diffuse=False
    box('grd',(300,300,.2),flat('gr',(.60,.48,.34),.9),(0,0,-.6),bev=0)
    _lamp(W,'sun','SUN',(0,0,60),Vector((.52,.50,-.66)).to_track_quat('-Z','Y').to_euler(),5.2,(1,.86,.66),ang=.02); return _finish(W,(.62,.74,.95),.95)
def light_street(W,mood):
    g=mood=='gold'; W['sun'].data.energy=6. if g else 5.2; W['sun'].data.color=(1,.66,.38) if g else (1,.86,.66); bpy.context.scene.view_settings.exposure=-.10; W['bg'].inputs[1].default_value=.48 if g else .58; W['bg'].inputs[0].default_value=(.70,.66,.85,1) if g else (.62,.74,.95,1)
def light_class(W,mood):
    d=mood!='day'; k=mood=='black'; W['sun'].data.energy=.6 if d else 7.5
    for i in range(3): W[f'win{i}'].data.energy=200 if d else 420; W[f'win{i}'].data.color=(.62,.76,1.) if d else (.86,.93,1.)
    W['fill'].data.energy=(300 if d else 900)*(.12 if k else 1); W['fill'].data.color=(.62,.74,1.) if d else (1,.92,.80); W['corr'].data.energy=1000 if mood=='door' else 640 if d else 520
    W['lamps'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(6 if d else 9)*(.02 if k else 1); D.materials['sky'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.42 if d else 1.15
SETS=dict(cls=(build,light_class),cor=(corridor,light_corridor),bed=(bedroom,light_bedroom),str=(street,light_street))
if __name__=='__main__':
    import sys,time
    V=dict(cor=[((0,-22,6.5),(0,10,6),26,'day'),((-3,8,6.5),(6,-18,6),26,'dim')],bed=[((-1,-11,7.5),(1,8,4),20,'lamp'),((8,-6,6.5),(-10,2,5.5),24,'dark')],str=[((-14,-13,8),(6,24,5),24,'day'),((14,24,9),(-6,-20,6),24,'day'),((-30,3,5),(40,8,6),30,'day'),((3,0,6.5),(1.5,22,6),34,'gold')])
    for n in sys.argv[1:]:
        reset(); t=time.time(); W=SETS[n][0](); print('T build',n,round(time.time()-t,1),len(W['world_objs']),flush=True); plate_setup(768,432,8)
        for i,(a,b,l,m) in enumerate(V[n]): SETS[n][1](W,m); look(W['cam'],a,b,l); t=time.time(); bpy.context.scene.render.filepath=f'/tmp/set_{n}{i}.png'; bpy.ops.render.render(write_still=True); print('T',n,i,round(time.time()-t,1),flush=True)
