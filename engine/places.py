"""Home, roof and fair. Same units and paint as the other sets. Added to SETS at the end; LIMIT = where a camera may stand."""
from sets import *
from sets import _lamp,_finish
import sets,world
def clock_S(W,CL,cr):
    """wall clock that looks towards -y (seen from the room). Its hands are put on in every shot by the engine"""
    W['clock']=CL; W['cr']=cr; W['cdir']=-1; rim=flat('clockrim',(.24,.11,.05),.35); im=PI.new('RGB',(900,900),(250,247,238)); d=ImageDraw.Draw(im); f=FT('latin',104)
    for i in range(60): a=i/60*math.tau; L=70 if i%5==0 else 30; d.line((450+410*math.sin(a),450-410*math.cos(a),450+(410-L)*math.sin(a),450-(410-L)*math.cos(a)),fill=(24,26,40),width=16 if i%5==0 else 6)
    for i in range(1,13): a=i/12*math.tau; t=str(i); w=d.textlength(t,font=f); d.text((450+285*math.sin(a)-w/2,450-285*math.cos(a)-84),t,font=f,fill=(24,26,40))
    o=revolve('cr',[(cr-.02,0),(cr+.22,0),(cr+.22,.35),(cr,.38),(cr-.03,.2)],rim); o.location=CL+Vector((0,.2,0)); o.rotation_euler=(math.pi/2,0,0)
    cf=mesh('cfc',[(CL.x+cr*1.01*math.sin(a),CL.y+.02,CL.z+cr*1.01*math.cos(a)) for a in np.linspace(0,math.tau,49)[:-1]],[tuple(range(48))[::-1]],picture('clockS',im),None,False); u=cf.data.uv_layers.new(name='UVMap')
    for l in cf.data.loops: v=cf.data.vertices[l.vertex_index].co; u.data[l.index].uv=(.5+(v.x-CL.x)/(2*cr),.5+(v.z-CL.z)/(2*cr))
def sky_ring(name,im,emit,R=135,z0=-10,z1=95,cap=None):
    sm=picture(name,im,emit=emit); [sm.node_tree.links.remove(l) for l in list(sm.node_tree.links) if l.to_socket.name=='Base Color']; p=sm.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(0,0,0,1); p.inputs['Specular IOR Level'].default_value=0; n=24; O=[]
    for i in range(n):
        a0,a1=i/n*math.tau,(i+1)/n*math.tau; o=quad(name+'%d'%i,[(R*math.cos(a1),R*math.sin(a1),z0),(R*math.cos(a0),R*math.sin(a0),z0),(R*math.cos(a0),R*math.sin(a0),z1),(R*math.cos(a1),R*math.sin(a1),z1)],sm); o.visible_shadow=False; o.visible_diffuse=False; O.append(o)
        for l in o.data.uv_layers[0].data: l.uv=(-(i+1-l.uv[0])/n*2,l.uv[1])
    tp=N(name+'top'); tp.set(Base_Color=(0,0,0,1),Specular_IOR_Level=0,Emission_Color=(*lin(cap),1),Emission_Strength=emit); c=max(150,R*1.03); o=quad(name+'t',[(-c,-c,z1-1),(c,-c,z1-1),(c,c,z1-1),(-c,c,z1-1)],tp.m); o.visible_shadow=o.visible_diffuse=False; return O+[o]
def grad(stops,w=2400,h=900):
    y=np.linspace(0,1,h); c=np.stack([np.interp(y,[s[0] for s in stops],[s[1][i] for s in stops]) for i in range(3)],1); return PI.fromarray((c[:,None]*np.ones((1,w,1))).astype('u1'))
def clouds(im,col,seed=4,y0=200,n=6,s0=1.):
    from PIL import ImageFilter
    l=PI.new('L',im.size,0); d=ImageDraw.Draw(l); r=random.Random(seed)
    for k in range(n):
        cx,cy,s=(k+.5)*im.size[0]/n+r.randrange(-90,90),y0+r.randrange(-90,130),s0*r.uniform(.7,1.3)
        for i in range(10): x=cx+(i-5)*58*s; q=(74-abs(i-5)*12+r.randrange(18))*s; d.ellipse((x-q,cy-q*.7,x+q,cy+q*.5),fill=235)
    return PI.composite(PI.new('RGB',im.size,col),im,l.filter(ImageFilter.GaussianBlur(5)))
def photo(k):
    """framed pictures on the wall: a couple at a fair, long ago; the family; a child"""
    im=PI.new('RGB',(600,460),(214,190,150)); d=ImageDraw.Draw(im); ink=(70,50,36); T=lambda x,y,r,c:d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=ink,width=7)
    if k==0:
        d.ellipse((330,30,570,270),outline=(150,116,80),width=9); [d.line((450,150,450+118*math.cos(a),150+118*math.sin(a)),fill=(150,116,80),width=5) for a in np.arange(8)*.785]
        for x,c in((210,(120,84,60)),(360,(150,110,120))): d.rounded_rectangle((x-62,270,x+62,470),40,fill=c,outline=ink,width=7); T(x,210,66,(244,236,222)); d.arc((x-30,205,x+30,240),10,170,fill=ink,width=6); [d.ellipse((x+q-6,190,x+q+6,208),fill=ink) for q in(-24,24)]
        d.chord((294,140,426,250),180,360,fill=(60,44,36)); d.chord((144,140,276,240),190,350,fill=(60,44,36))
    if k==1:
        im.paste((176,206,220),(0,0,600,460)); d.rectangle((0,340,600,460),fill=(130,176,96))
        for x,r,c in((90,46,(138,82,48)),(190,44,(177,156,217)),(300,50,(123,145,82)),(410,46,(240,84,84)),(510,38,(28,102,223))): d.rounded_rectangle((x-r,250,x+r,470),30,fill=c,outline=ink,width=6); T(x,200,r,(255,255,255)); d.arc((x-20,200,x+20,226),10,170,fill=ink,width=5); [d.ellipse((x+q-4,188,x+q+4,202),fill=ink) for q in(-14,14)]
    if k==2: im.paste((240,214,150),(0,0,600,460)); d.rounded_rectangle((190,300,410,480),50,fill=(28,102,223),outline=ink,width=8); T(300,200,110,(255,255,255)); d.arc((250,200,350,262),10,170,fill=ink,width=8); [d.ellipse((300+q-9,170,300+q+9,202),fill=ink) for q in(-40,40)]
    return im
def hall():
    W={}; wall=paint('hwall',(.80,.62,.40),(.88,.71,.49)); wall2=paint('hwall2',(.42,.56,.50),(.50,.64,.57)); trim=paint('htrim',(.80,.72,.58),(.88,.81,.68),.45); w1=woodp('hwood',(.30,.13,.05),(.44,.21,.09)); w2=woodp('hwood2',(.50,.27,.11),(.64,.37,.17)); X0,X1,Y0,Y1,H=-17,17,-15,11,14.5; ce=paint('hceil',(.78,.74,.66),(.85,.81,.74)); r=random.Random(2)
    t1=paint('tile1',(.62,.42,.28),(.70,.49,.34),.28); t2=paint('tile2',(.74,.58,.42),(.80,.64,.48),.28)
    for i in range(12):
        for j in range(9): box('tl',(2.9,2.9,.2),t1 if (i+j)%2 else t2,(-16+i*2.95,-13.6+j*2.95,-.1),bev=.03)
    box('ceil',(35,27,.2),ce,(0,-2,H+.1),bev=0); box('fw',(34.4,.5,H),wall,(0,Y0-.2,H/2),bev=0)
    # back wall with an arch to the kitchen (x 7..12.6)
    box('bw',(24,.5,H),wall,(-5,Y1+.2,H/2),bev=0); box('bw',(4.4,.5,H),wall,(14.8,Y1+.2,H/2),bev=0); box('bw',(5.6,.5,H-10.6),wall,(9.8,Y1+.2,(H+10.6)/2),bev=0); [box('af',(.5,.9,10.8),w1,(x,Y1+.1,5.4),bev=.06) for x in(7,12.6)]; box('af',(6.3,1.02,.5),w1,(9.8,Y1+.1,10.7),bev=.06)
    box('kf',(16,10,.2),t2,(9.8,Y1+5.4,-.1),bev=0); box('kb',(16,.4,H),wall2,(9.8,Y1+9,H/2),bev=0); box('kc',(12,2.4,4),w2,(9.8,Y1+7.6,2),bev=.08); box('kt',(12.2,2.6,.3),trim,(9.8,Y1+7.6,4.1),bev=.05); [box('ks',(5,1.4,3),w2,(6.5+i*5.6,Y1+8,9.2),bev=.08) for i in(0,1)]; st=flat('hsteel',(.62,.62,.64),.25,0,.9); revolve('pt',[(.001,0),(.9,0),(.95,1.1),(1.05,1.15),(.8,1.2),(.001,1.6)],st,None,28).location=(8.4,Y1+7.4,4.25); revolve('pt2',[(.001,0),(.6,0),(.62,.8),(.001,1.1)],st,None,24).location=(10.6,Y1+7.5,4.25)
    box('rw',(.5,26.4,H),wall,(X1+.2,-2,H/2),bev=0); z0,z1,ya,yb=4.4,11.6,-7.5,2.5
    box('lw',(.5,Y1-yb,H),wall,(X0-.2,(Y1+yb)/2,H/2),bev=0); box('lw',(.5,ya-Y0,H),wall,(X0-.2,(ya+Y0)/2,H/2),bev=0); box('lw',(.5,yb-ya,z0),wall,(X0-.2,(ya+yb)/2,z0/2),bev=0); box('lw',(.5,yb-ya,H-z1),wall,(X0-.2,(ya+yb)/2,(H+z1)/2),bev=0)
    for q in(ya,(2*ya+yb)/3,(ya+2*yb)/3,yb): box('wf',(.4,.3,z1-z0),trim,(X0-.1,q,(z0+z1)/2),bev=.04)
    for q in(z0,9.2,z1): box('wf',(.5,yb-ya,.28),trim,(X0-.1,(ya+yb)/2,q),bev=.04)
    box('sill',(1.3,yb-ya+.8,.28),trim,(X0+.3,(ya+yb)/2,z0),bev=.05); cu=paint('hcurt',(.66,.22,.13),(.76,.31,.18),.85)
    for y,l in((ya-1.1,2.8),(yb+1.1,2.8)): Pp=[(X0+.55+.18*math.sin(i*1.1),y-l/2+l*i/28) for i in range(29)]; mesh('cu',[(x,yy,z) for x,yy in Pp for z in(.6,12.4)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(28)],cu)
    tube('rod',[(X0+.55,ya-2.8,12.5),(X0+.55,yb+2.8,12.5)],.10,w1)
    for i,(z,y) in enumerate(((4.7,-5.6),(4.7,-.6))): revolve('pt',[(.001,0),(.42,0),(.55,.9),(.62,.95),(.45,1.0),(.001,.9)],flat('terra',(.62,.27,.13),.7),None,24).location=(X0+.5,y,z); [sphere('pl',.36+.12*U_(k,i),M('leafh',flat,(.18,.42,.12)),None,(X0+.55+.35*math.cos(k*1.7),y+.45*math.sin(k*1.7),z+1.3+.28*(k%3)),seg=14) for k in range(7)]
    for x in(X0+.15,X1-.1): box('sk',(.2,26,.8),w1,(x,-2,.4),bev=.03)
    box('sk',(23.8,.2,.8),w1,(-5.1,Y1-.12,.4),bev=.03)
    # rug, coffee table, sofa on the right, shelf with a jar, TV corner, dining table by the arch
    box('rg',(15,10,.10),paint('rgA',(.46,.10,.09),(.56,.16,.12),.95,scale=1.2),(-4,-2.6,.06),bev=.04); box('rg2',(13.4,8.4,.12),paint('rgB',(.78,.58,.30),(.84,.65,.38),.95,scale=1.2),(-4,-2.6,.065),bev=.04); box('rg3',(11.6,6.6,.14),paint('rgC',(.16,.30,.34),(.22,.38,.42),.95,scale=1.2),(-4,-2.6,.07),bev=.04)
    so=paint('sofa',(.20,.42,.44),(.27,.50,.52),.9); so2=paint('sofa2',(.86,.62,.22),(.92,.70,.30),.9); box('s1',(3.4,10,1.9),so,(14.4,-3.6,1.4),bev=.35); box('s2',(1.3,10,3.6),so,(16.0,-3.6,3.0),bev=.4); [box('s3',(3.6,1.4,3.0),so,(14.3,-3.6+q*5.2,1.9),bev=.4) for q in(-1,1)]; [box('s4',(2.6,4.3,.8),so,(13.8,-3.6+q*2.2,2.6),bev=.3) for q in(-1,1)]; [setattr(box('cs',(.8,2.2,2.2),so2,(14.9,-3.6+q*3.3,4.0),bev=.35),'rotation_euler',(0,-.3,q*.2)) for q in(-1,1)]
    box('shf',(7.4,1.3,.24),w1,(-10.4,Y1-.7,6.0),bev=.05); cl=[(.62,.10,.08),(.08,.24,.52),(.72,.46,.08),(.12,.40,.24),(.40,.16,.48)]; [box('bo',(.38,.95,1.2+.4*U_(i,5)),M('hb%d'%(i%5),flat,cl[i%5],.6),(-13.5+i*.46,Y1-.7,6.75+.2*U_(i,5)),bev=.03) for i in range(7)]
    revolve('jar',[(.001,0),(.62,0),(.66,1.3),(.5,1.5),(.5,1.72),(.001,1.72)],flat('jarg',(.62,.78,.80),.05,0,1.),None,28).location=(-9.2,Y1-.75,6.12); [sphere('tf',.17,M('tfj%d'%(i%3),flat,((.85,.16,.32),(.92,.62,.10),(.20,.50,.72))[i%3],.4),None,(-9.2+.40*math.cos(i*2.4),Y1-.85-.42*abs(math.sin(i*2.4)),6.4+i*.07),(1.4,.8,.8),10) for i in range(15)]; box('jl',(1.1,1.1,.2),w1,(-9.2,Y1-.75,7.94),bev=.04)
    revolve('tr',[(0.001,0),(.4,0),(.4,.15),(.1,.3),(.1,.6),(.45,.9),(.5,1.5),(.44,1.5),(0.001,.9)],flat('gold',(.9,.6,.15),.25,spec=.9),None,28).location=(-7.6,Y1-.7,6.12)
    box('cab',(8,2.0,4.0),w1,(-10.4,Y1-1.2,2.0),bev=.1); [box('cd',(2.4,.12,3.0),w2,(-13.0+i*2.6,Y1-2.24,2.05),bev=.05) for i in range(3)]; [sphere('kn',.11,M('gold',flat,(.9,.6,.15)),None,(-12.1+i*2.6,Y1-2.36,2.1),seg=12) for i in range(3)]
    for k,x,z,w in((0,-3.2,8.7,3.5),(1,1.0,9.2,3.2),(2,1.0,6.2,2.2)): box('fr',(w+.5,.22,w*.767+.5),M('gold2',flat,(.56,.34,.12),.35,0,.7),(x,Y1-.12,z),bev=.06); face_quad('ph',(x,Y1-.26,z),w,w*.767,'S',picture('photo%d'%k,photo(k)))
    clock_S(W,Vector((4.7,Y1-.25,9.3)),1.15)
    # pendulum-less wall, table and chairs
    box('dt',(5.4,3.6,.28),w2,(3.2,6.6,4.0),bev=.10); [box('dl',(.35,.35,3.9),w2,(3.2+a*2.3,6.6+b*1.4,1.95),bev=.06) for a in(-1,1) for b in(-1,1)]; revolve('vs',[(.001,0),(.35,0),(.5,.6),(.28,1.1),(.34,1.25),(.001,1.2)],flat('vase',(.16,.36,.60),.2,0,.8),None,24).location=(3.2,6.6,4.15); [sphere('fl',.3,M('flw%d'%(i%2),flat,((.92,.42,.12),(.95,.74,.20))[i%2]),None,(3.2+.42*math.cos(i*1.3),6.6+.42*math.sin(i*1.3),5.9+.2*(i%3)),seg=14) for i in range(6)]
    for x,ro in((-.6,0),(7.0,math.pi)): e=empty('chr'); e.location=(x,6.4,0); e.rotation_euler=(0,0,ro); box('c1',(1.7,1.8,.2),w2,(0,0,2.4),e,.06); box('c2',(.2,1.8,2.8),w2,(-.8,0,3.8),e,.06); [box('c3',(.22,.22,2.4),w2,(a*.7,b*.7,1.2),e,.03) for a in(-1,1) for b in(-1,1)]
    e=empty('plant'); e.location=(15.0,8.6,0); revolve('pp',[(.001,0),(1.0,0),(1.3,2.0),(1.42,2.1),(1.1,2.2),(.001,2.0)],M('terra',flat,(.62,.27,.13)),e,28); [sphere('lf',1.0+.35*U_(i,9),M('leafh',flat,(.18,.42,.12)),e,(1.0*math.cos(i*2.4),1.0*math.sin(i*2.4),3.2+i*.42),seg=16) for i in range(9)]
    # fan
    tube('fr',[(-4,-2.6,H),(-4,-2.6,H-1.6)],.10,w1); revolve('fh',[(.001,-.3),(.6,-.25),(.7,.1),(.001,.3)],w1,None,24).location=(-4,-2.6,H-1.7); [setattr(box('fb',(4.6,1.0,.10),w2,(-4+2.9*math.cos(a),-2.6+2.9*math.sin(a),H-1.75),bev=.03),'rotation_euler',(0.1,0,a)) for a in(.4,.4+math.tau/3,.4+2*math.tau/3)]
    im=clouds(grad([(0,(120,180,226)),(1,(226,238,240))],1200,800),(252,252,252),3,240,3); d=ImageDraw.Draw(im); [d.ellipse((x-120,560+U_(x,1)*90,x+150,900),fill=(96+x%40,156,70)) for x in range(0,1300,120)]; quad('hsky',[(-34,-34,-6),(-34,30,-6),(-34,30,30),(-34,-34,30)],picture('hsky',im,emit=1.1)); D.objects['hsky'].visible_shadow=False
    _lamp(W,'sun','SUN',(0,0,30),Vector((.80,.30,-.50)).to_track_quat('-Z','Y').to_euler(),6.5,(1,.80,.56)); _lamp(W,'win0','AREA',(X0+.5,-2.5,8),(0,-math.pi/2,0),700,(.90,.94,1.),(9,7)); _lamp(W,'fill','AREA',(3,-9,13.4),(0,0,0),1050,(1,.90,.76),(22,12)); _lamp(W,'kit','AREA',(9.8,Y1+4,13.6),(0,0,0),420,(1,.88,.70),(8,5)); return _finish(W,(.62,.62,.66),.30)
def light_hall(W,mood):
    g=mood=='sad'; W['sun'].data.energy=2.2 if g else 6.5; W['sun'].data.color=(.86,.84,.92) if g else (1,.80,.56); W['win0'].data.energy=520 if g else 700; W['win0'].data.color=(.78,.86,1.) if g else (.90,.94,1.); W['fill'].data.energy=560 if g else 1050; W['fill'].data.color=(.92,.90,.96) if g else (1,.90,.76); n=mood=='night'; D.materials['hsky'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.05 if n else 1.1; W['kit'].data.energy=900 if n else 420
    if n: W['sun'].data.energy=2.6; W['sun'].data.color=(.50,.64,1.); W['win0'].data.energy=900; W['win0'].data.color=(.40,.56,1.); W['fill'].data.energy=1050; W['fill'].data.color=(.50,.58,1.)
def house(x,y,w,d,h,c,r,lit=.4):
    m=M('hs%.2f%.2f'%c[:2],paint,tuple(v*.9 for v in c),c,.85); box('h',(w,d,h),m,(x,y,h/2-22),bev=.1); box('hc',(w+.6,d+.6,.6),M('hcap',flat,(.40,.38,.46)),(x,y,h-22),bev=.08); on=M('wlit',flat,(1.,.70,.32),.5,3.2); off=M('woff',flat,(.08,.10,.18),.2)
    sy=-1 if y>0 else 1; [box('hw',(1.7,.3,2.2),on if r.random()<lit else off,(x-w/2+2+i*3.4,y+sy*(d/2+.02),h-26-j*4.6),bev=.03) for i in range(int((w-2)//3.4)) for j in range(3)]
def roof():
    W={}; r=random.Random(11); fl=paint('rfl',(.40,.36,.36),(.48,.43,.42),.85); wl=paint('rwl',(.60,.48,.42),(.68,.56,.48),.85); tr=paint('rtr',(.70,.60,.52),(.78,.68,.58),.7); X,Y=20,14
    box('fl',(2*X,2*Y,.4),fl,(0,0,-.2),bev=0); [box('jn',(2*X,.06,.02),M('rj',flat,(.28,.25,.27)),(0,-Y+i*4,.01),bev=0) for i in range(8)]
    for y in(-Y,Y): box('pw',(2*X+.8,.8,3.0),wl,(0,y,1.5),bev=.06); box('pc',(2*X+1.2,1.2,.35),tr,(0,y,3.15),bev=.06)
    for x in(-X,X): box('pw',(.8,2*Y,3.0),wl,(x,0,1.5),bev=.06); box('pc',(1.2,2*Y+1.2,.35),tr,(x,0,3.15),bev=.06)
    # stair room with a door and a bulb, water tank, clothes line, cot, plants, antenna
    box('sr',(9,8,11),wl,(14.4,9.0,5.5),bev=.08); box('sc',(10,9,.5),tr,(14.4,9.0,11.2),bev=.08); box('sd',(3.6,.2,8.4),woodp('rdoor',(.14,.26,.28),(.20,.34,.36),'Z'),(13.4,4.95,4.2),bev=.05); [box('sf',(.35,.4,8.8),tr,(13.4+q*2,4.9,4.4),bev=.04) for q in(-1,1)]; box('sf',(4.6,.5,.35),tr,(13.4,4.9,8.7),bev=.04)
    W['bulb']=flat('rbulb',(1.,.74,.38),emit=14); sphere('bl',.32,W['bulb'],None,(13.4,4.2,9.7),seg=18); tube('bh',[(13.4,4.9,10.1),(13.4,4.2,10.1)],.07,M('blk',flat,(.05,.05,.06)))
    tk=flat('tank',(.045,.05,.065),.35); revolve('tk',[(.001,0),(2.5,0),(2.6,.3),(2.5,1.4),(2.6,1.6),(2.5,2.8),(2.6,3.0),(2.4,4.1),(1.2,4.9),(.8,4.9),(.8,5.2),(.001,5.2)],tk,None,40).location=(-15,9.4,1.8); [box('tl',(.5,.5,1.8),wl,(-15+a*1.6,9.4+b*1.6,.9),bev=.04) for a in(-1,1) for b in(-1,1)]; tube('pp',[(-12.6,9.4,2.4),(-11.6,9.4,2.4),(-11.6,9.4,.2)],.12,M('hsteel',flat,(.62,.62,.64)))
    pm=M('blk',flat,(.05,.05,.06)); [tube('cp',[(x,10.6,0),(x,10.6,8.6)],.12,pm) for x in(-9.5,6.5)]; P0=lambda q:(-9.5+16*q,10.6,8.4-2.2*q*(1-q)*2); tube('cl',[P0(q) for q in(0,.25,.5,.75,1)],.035,pm)
    for q,w,h,c in((.12,2.0,2.6,(.28,.40,.62)),(.29,1.4,1.8,(.72,.30,.28)),(.44,2.6,3.0,(.74,.70,.62)),(.63,1.8,2.2,(.70,.54,.22)),(.80,2.2,2.8,(.42,.34,.56))):
        x,y,z=P0(q); a=np.linspace(-w/2,w/2,13); V=[(x+u,y+.16*math.sin(u*3.2+q*9)*(1-k),z-h*(1-k)) for u in a for k in(1,.5,0)]; mesh('ct',V,[(3*i+j,3*i+3+j,3*i+4+j,3*i+1+j) for i in range(12) for j in(0,1)],paint('cloth%d'%int(q*100),tuple(v*.85 for v in c),c,.95))
    wd=woodp('cot',(.32,.16,.07),(.46,.24,.11)); [box('kl',(.4,.4,2.4),wd,(-10.5+a*2.4,1.5+b*4.2,1.2),bev=.06) for a in(-1,1) for b in(-1,1)]; [box('kf',(.35,8.6,.4),wd,(-10.5+a*2.4,1.5,2.1),bev=.06) for a in(-1,1)]; [box('kf',(5,.35,.4),wd,(-10.5,1.5+b*4.2,2.1),bev=.06) for b in(-1,1)]; box('kn',(4.6,8.2,.12),paint('rope',(.62,.52,.38),(.72,.62,.46),.95,scale=2.),(-10.5,1.5,2.22),bev=.03); box('qu',(4.4,3.6,.35),paint('quilt',(.52,.16,.22),(.64,.24,.28),.95,scale=1.),(-10.5,3.6,2.45),bev=.14)
    for x,y in((8.2,12.4),(10.0,12.6),(-3.2,12.6),(-18.2,-6),(-18.2,-3.6)): revolve('pt',[(.001,0),(.7,0),(.95,1.4),(1.05,1.5),(.8,1.55),(.001,1.4)],M('terra',flat,(.62,.27,.13)),None,24).location=(x,y,0); [sphere('lf',.55+.2*U_(i,int(abs(x)*3)),M('leafh',flat,(.18,.42,.12)),None,(x+.5*math.cos(i*2.4),y+.5*math.sin(i*2.4),1.9+i*.26),seg=14) for i in range(8)]
    tube('an',[(17,12,11.4),(17,12,17)],.07,pm); [tube('an',[(17-q,12,16.6-i*.7),(17+q,12,16.6-i*.7)],.05,pm) for i,q in enumerate((1.6,1.2,.8))]
    for x,y,w,d,h,c in((-40,44,22,16,30,(.30,.28,.40)),(-14,50,20,16,22,(.36,.30,.38)),(10,46,18,14,33,(.26,.30,.42)),(34,48,22,16,25,(.36,.32,.40)),(60,40,20,18,36,(.28,.28,.38)),(-64,30,20,20,38,(.30,.30,.42)),(-44,-40,22,16,26,(.34,.30,.38)),(-12,-46,22,14,31,(.28,.28,.40)),(16,-44,20,14,24,(.36,.32,.40)),(44,-38,22,16,33,(.30,.30,.42)),(56,2,16,26,28,(.34,.30,.40)),(-60,-6,16,26,27,(.32,.30,.40))): house(x,y,w,d,h,c,r)
    im=grad([(0,(14,20,58)),(.55,(34,44,104)),(.82,(78,70,128)),(1,(120,88,124))]); d=ImageDraw.Draw(im)
    for i in range(520): x,y,q=r.randrange(2400),int(r.random()**1.5*620),r.choice((1,1,2,2,3)); d.ellipse((x,y,x+q,y+q),fill=(226,232,255))
    # with two turns of the picture round the ring the moon hangs at +y
    for x in(600,1800): d.ellipse((x-46,250,x+46,342),fill=(250,246,224)); d.ellipse((x-20,276,x-2,294),fill=(228,222,200)); d.ellipse((x+6,302,x+26,320),fill=(230,224,202))
    sky_ring('rsky',im,1.0,cap='#0E143A'); box('gr',(300,300,.2),M('rgr',flat,(.05,.05,.09)),(0,0,-23),bev=0)
    _lamp(W,'moon','SUN',(0,0,60),Vector((-.35,-.55,-.72)).to_track_quat('-Z','Y').to_euler(),1.5,(.56,.68,1.),ang=.03); _lamp(W,'fill','AREA',(0,-10,22),Vector((0,.35,-1)).to_track_quat('-Z','Y').to_euler(),2300,(.48,.58,1.),(30,20)); _lamp(W,'bulbl','POINT',(13.2,3.4,9.4),(0,0,0),1500,(1.,.66,.32),(.4,.4)); return _finish(W,(.16,.20,.42),.55)
def light_roof(W,mood): pass
def stall(x,y,rot,col,sign,kind,r):
    e=empty('stall'); e.location=(x,y,0); e.rotation_euler=(0,0,rot); w1=M('mwood',woodp,(.36,.17,.07),(.50,.26,.11)); tr=M('mtrim',flat,(.90,.85,.74))
    [box('p',(.4,.4,9),w1,(a*4.2,b*2.0,4.5),e,.05) for a in(-1,1) for b in(-1,1)]; box('ct',(9,1.6,3.6),w1,(0,-2.0,1.8),e,.08); box('cp',(9.4,2.0,.3),tr,(0,-2.0,3.7),e,.06); box('bk',(8.6,.2,8.6),M('stb%s'%kind,paint,tuple(v*.45/255 for v in col),tuple(v*.55/255 for v in col)),(0,2.1,4.4),e,0)
    im=PI.new('RGB',(600,200)); q=ImageDraw.Draw(im); [q.rectangle((i*60,0,i*60+59,200),fill=col if i%2 else (248,242,228)) for i in range(10)]; aw=picture('maw%s'%kind,im); a=[(-5,-3.9,8.2),(5,-3.9,8.2),(5,2.4,10.6),(-5,2.4,10.6)]; quad('aw',a,aw).parent=e; quad('awf',[(-5,-3.9,7.3),(5,-3.9,7.3),(5,-3.9,8.2),(-5,-3.9,8.2)],aw).parent=e; o=face_quad('sg',(0,-4.05,9.3),7.6,1.5,'S',board(sign,7.6,1.5,col,(255,246,214))); o.parent=e; box('sgb',(8,.2,1.8),tr,(0,-3.9,9.3),e,.05)
    cs=[(.85,.16,.20),(.95,.66,.12),(.16,.46,.72),(.22,.56,.30),(.62,.26,.62)]
    if kind=='sweet': [(revolve('jb',[(.001,0),(.9,0),(1.0,.18),(.001,.2)],M('hsteel',flat,(.62,.62,.64)),e,24).__setattr__('location',(-3+i*2,-2.0,3.9)),[sphere('ld',.26,M('ldu',flat,(.95,.52,.08),.6),e,(-3+i*2+.45*math.cos(k*1.05)*(k<6),-2.0+.45*math.sin(k*1.05)*(k<6),4.25+.35*(k>=6)),seg=12) for k in range(7)]) for i in range(4)]
    if kind=='toy': [box('ty',(.9,.8,.9),M('tyb%d'%(i%5),flat,cs[i%5]),(-3.4+i*1.35,-2.0+.2*(i%2),4.3),e,.10) for i in range(6)]; [sphere('bl',.62,M('tyb%d'%(i%5),flat,cs[i%5]),e,(-3.6+i*1.45,1.2,6.0+.5*(i%2)),(1,1,1.2),18) for i in range(6)]
    if kind=='bangle': [tube('bn',[(-3.6+i*.9,-2.0+.42*math.cos(t),4.4+.42*math.sin(t)) for t in np.linspace(0,6.28,9)[:-1]],.09,M('tyb%d'%(i%5),flat,cs[i%5]),e,True) for i in range(9)]
    return e
def mela():
    W={}; r=random.Random(21); g1=paint('mg',(.30,.42,.16),(.42,.52,.22),.95,scale=.12); pt=paint('mp',(.60,.42,.25),(.70,.51,.32),.95,scale=.2); box('gr',(300,300,.2),g1,(0,0,-.12),bev=0); mesh('pth',[(-9,-60,.0),(9,-60,.0),(8,10,.0),(-8,10,.0)],[(0,1,2,3)],pt); mesh('pt2',[(17*math.cos(a),4+13*math.sin(a),.005) for a in np.linspace(0,math.tau,49)[:-1]],[tuple(range(48))],pt)
    w1=M('mwood',woodp,(.36,.17,.07),(.50,.26,.11)); tr=M('mtrim',flat,(.90,.85,.74)); rd=paint('mred',(.60,.10,.09),(.72,.16,.12),.8)
    # stage with curtain
    box('st',(20,9,2.2),w1,(0,25,1.1),bev=.1); box('stf',(20.2,.2,2.0),rd,(0,20.4,1.1),bev=.03); [box('sp',(.8,.8,14),w1,(x,26.5,7),bev=.08) for x in(-10,10)]; n=61; V=[(-9.6+19.2*i/(n-1),28.6+.35*math.sin(i*1.35),z) for i in range(n) for z in(2.2,13.4)]; mesh('cu',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],rd); face_quad('sn',(0,26.0,13.2),14,2.8,'S',board('SUMMER FAIR',14,2.8,(150,30,40),(255,226,140),'latin')); box('snb',(14.8,.3,3.4),M('mgold',flat,(.86,.58,.16),.35,0,.8),(0,26.3,13.2),bev=.08); [box('stp',(4,1.0,.75*k),w1,(0,20.2-k*.0-(3-k)*1.0,.375*k),bev=.04) for k in(1,2)]
    # gate at the entrance (seen from inside and outside)
    for x in(-9.5,9.5): box('gp',(1.8,1.8,14),rd,(x,-34,7),bev=.1); sphere('gb',1.2,M('mgold',flat,(.86,.58,.16)),None,(x,-34,15),seg=24)
    box('ga',(21,1.0,2.6),rd,(0,-34,14),bev=.1); [face_quad('gs%s'%f,(0,-34+s*.56,14),14,2.1,f,board('SUMMER FAIR',14,2.1,(120,24,34),(255,226,140),'latin')) for f,s in(('S',-1),('N',1))]
    for x,y,ro,c,s,k in((-19,8,.62,(196,52,44),'गरम जलेबी','sweet'),(-24,-6,1.2,(36,104,160),'खिलौने','toy'),(19,8,-.62,(40,128,84),'चूड़ियाँ','bangle'),(24,-6,-1.2,(206,120,24),'मिठाई','sweet')): stall(x,y,ro,c,s,k,r)
    # lamp posts and strings of bulbs, buntings
    W['bulb']=flat('mbulb',(1.,.76,.36),emit=.2); W['lant']=flat('mlant',(1.,.50,.20),emit=.1); post=[(-14,-16),(14,-16),(-14,-2),(14,-2),(-13,16),(13,16)]
    for x,y in post: tube('po',[(x,y,0),(x,y,13)],.20,w1); sphere('pt',.5,M('mgold',flat,(.86,.58,.16)),None,(x,y,13.3),seg=16)
    def line(a,b,sag,n,z=12.8,k=0):
        P=[(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q,z-sag*4*q*(1-q)) for q in np.linspace(0,1,9)]; tube('wr',P,.04,M('blk',flat,(.05,.05,.06)))
        for i in range(1,n): q=i/n; x,y,z_=a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q,z-sag*4*q*(1-q); sphere('bu',.20,W['bulb'],None,(x,y,z_-.26),seg=10) if k==0 else mesh('fl',[(x-.42,y,z_),(x+.42,y,z_),(x,y,z_-1.0)],[(0,1,2)],M('fl%d'%(i%4),flat,((.85,.16,.20),(.95,.66,.12),(.16,.46,.72),(.22,.56,.30))[i%4],.8))
    for a,b in((0,1),(2,3),(4,5),(0,2),(1,3),(2,4),(3,5),(0,3),(1,2)): line(post[a],post[b],1.7,13)
    line((-9.5,-34),(-14,-16),1.2,9); line((9.5,-34),(14,-16),1.2,9); [line(post[a],post[b],1.0,11,11.2,1) for a,b in((2,3),(4,5))]
    for x,y,z in((-7,-2,10.6),(7,-2,10.6),(0,16,10.4),(-5,16,10.8),(5,16,10.8)): sphere('ln',.95,W['lant'],None,(x,y,z-.9),(1,1,1.15),20); tube('lw',[(x,y,z+.6),(x,y,z+.1)],.04,M('blk',flat,(.05,.05,.06)))
    for x,y,s in((-40,20,1.6),(-34,38,1.8),(36,40,1.7),(44,16,1.6),(-46,-10,1.6),(46,-12,1.7),(-30,-34,1.4),(32,-34,1.5),(-16,48,1.7),(14,52,1.8),(-54,30,1.9),(56,34,1.9),(-50,-36,1.7),(52,-38,1.7)): tree(x,y,s,r)
    for i in range(46): a=i/46*math.tau; q=9+5*U_(i,4); sphere('hd',q,M('hedge%d'%(i%2),paint,((.10,.22,.08),(.13,.27,.10))[i%2],((.15,.30,.11),(.18,.36,.13))[i%2],.95),None,(86*math.cos(a),86*math.sin(a),1.5),(1.5,1.5,.8),16)
    # a tent far back, benches, crates
    mesh('tn',[(-34+9*math.cos(a),26+9*math.sin(a),6) for a in np.linspace(0,math.tau,17)[:-1]]+[(-34,26,15)],[(i,(i+1)%16,16) for i in range(16)],rd,smooth=False); [tube('tp',[(-34+9*math.cos(a),26+9*math.sin(a),0),(-34+9*math.cos(a),26+9*math.sin(a),6)],.16,w1) for a in np.linspace(0,math.tau,9)[:-1]]
    for x,y,ro in((-10.5,-9,.5),(10.5,-9,-.5)): e=empty('bn'); e.location=(x,y,0); e.rotation_euler=(0,0,ro); box('b1',(6,1.6,.25),w1,(0,0,2.0),e,.05); [box('b2',(.3,1.4,2),w1,(q*2.5,0,1),e,.04) for q in(-1,1)]; box('b3',(6,.2,1.4),w1,(0,.8,3.4),e,.05)
    day=clouds(grad([(0,(96,168,226)),(1,(246,224,190))]),(255,248,236),7,240,6); W['skyA']=sky_ring('mskyA',day,1.05,cap='#60A8E2'); du=clouds(grad([(0,(42,40,104)),(.45,(112,70,140)),(.75,(228,116,104)),(1,(255,186,110))]),(196,104,132),9,420,6,1.1); d=ImageDraw.Draw(du); [d.ellipse((x,y,x+2,y+2),fill=(255,244,230)) for x,y in((r.randrange(2400),r.randrange(260)) for _ in range(120))]; W['skyB']=sky_ring('mskyB',du,.85,cap='#2A2868')
    _lamp(W,'sun','SUN',(0,0,60),Vector((.55,.42,-.60)).to_track_quat('-Z','Y').to_euler(),5.,(1,.84,.62),ang=.02)
    for i,(x,y,p) in enumerate(((0,-2,3600),(0,12,3000),(-10,4,1700),(10,4,1700),(0,-18,2600),(0,22,2400),(-19,4,900),(19,4,900))): _lamp(W,'warm%d'%i,'POINT',(x,y,10.5),(0,0,0),p,(1.,.66,.34),(1.2,1.2)); W['warm%d'%i]['p']=p
    return _finish(W,(.62,.74,.95),.6)
def light_mela(W,mood):
    d=mood=='dusk'; e=lambda m,v: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value',v); e(W['bulb'],16 if d else .25); e(W['lant'],1.7 if d else .12); W['sun'].data.energy=.9 if d else 4.6; W['sun'].data.color=(1,.52,.46) if d else (1,.82,.60)
    for i in range(8): W['warm%d'%i].data.energy=W['warm%d'%i]['p'] if d else 0
    for o in W['skyA']: o.hide_render=d
    for o in W['skyB']: o.hide_render=not d
    W['bg'].inputs[0].default_value=(.46,.36,.66,1) if d else (.62,.74,.95,1); W['bg'].inputs[1].default_value=.42 if d else .60
# ---------------------------------------------------------------- mother's kitchen: a table on which somebody one inch tall can walk about
def _cloth():
    im=PI.new('RGB',(1024,1024),(246,240,226)); a=np.asarray(im).astype('f4'); y,x=np.mgrid[0:1024,0:1024]; k=((x//128)%2).astype('f4')[...,None]; l=((y//128)%2).astype('f4')[...,None]; red=np.array([206,48,40],'f4'); m=(k+l)/2; a=a*(1-m)+red*m; r=np.random.default_rng(2); w=(np.sin(x*math.pi/4)*np.sin(y*math.pi/4))[...,None]*7+r.normal(0,3,(1024,1024,1)); return PI.fromarray(np.clip(a+w,0,255).astype('u1'))
def _marks():
    """the door post: his height goes up, hers goes down. 1 px = 1/120 unit; the picture covers z 1.6 .. 10"""
    im=PI.new('RGB',(264,1008),(236,226,204)); d=ImageDraw.Draw(im); Y=lambda z: int(1008-(z-1.6)*120); f=FT('kalam-latin-700',34)
    for i,z in enumerate((2.6,3.5,4.4,5.3,6.1,6.9,7.7,8.5)): d.line((14,Y(z),104,Y(z)+2),fill=(28,72,190),width=8); d.text((40,Y(z)-40),str(i+3),font=f,fill=(28,72,190))
    for i,z in enumerate((9.5,9.36,9.2,9.02,8.84,8.62,8.4,8.16)): d.line((160,Y(z)+2,250,Y(z)),fill=(206,40,60),width=6)
    d.polygon([(205,Y(7.4)),(186,Y(7.75)),(224,Y(7.75))],fill=(206,40,60)); d.polygon([(60,Y(9.5)),(40,Y(9.15)),(80,Y(9.15))],fill=(28,72,190)); return im
def _tiles(c1,c2,n=8):
    im=PI.new('RGB',(1024,1024),(236,230,216)); d=ImageDraw.Draw(im); r=random.Random(5); s=1024//n
    for i in range(n):
        for j in range(n): q=r.uniform(.92,1.06); c=c1 if (i+j)%2 else c2; d.rounded_rectangle((i*s+4,j*s+4,i*s+s-4,j*s+s-4),8,fill=tuple(min(255,int(v*q)) for v in c))
    return im
def tquad(n,pts,mat,su,sv):
    o=quad(n,pts,mat)
    for l in o.data.uv_layers[0].data: l.uv=(l.uv[0]*su,l.uv[1]*sv)
    return o
def jar(x,y,z,s,c,lid,k):
    revolve('jr',[(.001,0),(.42*s,0),(.46*s,.08*s),(.46*s,.86*s),(.36*s,1.0*s),(.001,1.0*s)],M('jr%d'%k,flat,c,.25,0,.8),None,28).location=(x,y,z); revolve('jl',[(.001,1.0*s),(.40*s,1.0*s),(.40*s,1.20*s),(.001,1.22*s)],M('jl%d'%(k%3),flat,lid,.4),None,28).location=(x,y,z)
def kit():
    W={}; X0,X1,Y0,Y1,H=-15,15,-15,11,14; r=random.Random(4)
    wall=paint('kwall',(.90,.74,.44),(.95,.81,.53)); green=paint('kgreen',(.24,.44,.36),(.31,.53,.43),.6); w1=woodp('kwood',(.36,.18,.07),(.52,.28,.12)); w2=woodp('kwood2',(.56,.32,.14),(.70,.43,.20)); trim=paint('ktrim',(.88,.84,.74),(.94,.90,.80),.5); steel=flat('ksteel',(.66,.67,.70),.22,0,.9); cop=flat('kcop',(.80,.40,.18),.25,0,.9); dark=flat('kdark',(.05,.05,.06),.5)
    tf=picture('ktf',_tiles((226,120,70),(244,226,196),8)); tquad('fl',[(X0,Y0,0),(X1,Y0,0),(X1,Y1,0),(X0,Y1,0)],tf,2.5,2.2)
    box('ceil',(31,27,.2),paint('kceil',(.86,.80,.68),(.92,.87,.76)),(0,-2,H+.1),bev=0); [box('bm',(.7,26,.8),w1,(x,-2,H-.4),bev=.08) for x in(-9,0,9)]
    box('bw',(30.4,.5,H),wall,(0,Y1+.25,H/2),bev=0); box('rw',(.5,26.4,H),wall,(X1+.25,-2,H/2),bev=0); box('fw',(30.4,.5,H),wall,(0,Y0-.25,H/2),bev=0)
    z0,z1,ya,yb=4.8,11.6,-6.5,4.5
    for y0,y1 in((yb,Y1),(Y0,ya)): box('lw',(.5,y1-y0,H),wall,(X0-.25,(y0+y1)/2,H/2),bev=0)
    box('lw',(.5,yb-ya,z0),wall,(X0-.25,(ya+yb)/2,z0/2),bev=0); box('lw',(.5,yb-ya,H-z1),wall,(X0-.25,(ya+yb)/2,(H+z1)/2),bev=0)
    for q in np.linspace(ya,yb,4): box('wf',(.42,.32,z1-z0),trim,(X0-.1,q,(z0+z1)/2),bev=.04)
    for q in(z0,8.6,z1): box('wf',(.52,yb-ya,.30),trim,(X0-.1,(ya+yb)/2,q),bev=.04)
    box('sill',(1.5,yb-ya+.8,.3),trim,(X0+.4,(ya+yb)/2,z0),bev=.06); cu=picture('kcur',_cloth())
    for y,l in((ya-.9,2.6),(yb+.9,2.6)):
        Pp=[(X0+.55+.18*math.sin(i*1.1),y-l/2+l*i/28) for i in range(29)]; o=mesh('cu',[(x,yy,z) for x,yy in Pp for z in(4.4,12.4)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(28)],cu); u=o.data.uv_layers.new(name='UVMap')
        for lp in o.data.loops: v=o.data.vertices[lp.vertex_index].co; u.data[lp.index].uv=(v.y*.35,v.z*.35)
    tube('rod',[(X0+.55,ya-2.6,12.5),(X0+.55,yb+2.6,12.5)],.10,w1)
    for i,y in enumerate((-5.2,-2.6,.4,3.2)): revolve('pt',[(.001,0),(.40,0),(.54,.85),(.60,.9),(.44,.95),(.001,.85)],M('terra',flat,(.68,.30,.14),.7),None,24).location=(X0+.6,y,z0+.15); [sphere('pl',.30+.12*U_(k,i),M('leafh',flat,(.18,.46,.12)),None,(X0+.65+.32*math.cos(k*1.7),y+.40*math.sin(k*1.7),z0+1.3+.26*(k%3)),seg=14) for k in range(7)]; [sphere('fw',.13,M('kfl%d'%(i%2),flat,((.92,.30,.36),(.96,.74,.24))[i%2]),None,(X0+.85+.3*math.cos(k*2.1),y+.45*math.sin(k*2.1),z0+1.75+.2*(k%2)),seg=10) for k in range(5)]
    # panelling, counter with sink and stove, tiles, shelves full of jars
    box('pn',(.12,15,4.6),green,(X1-.02,-5,2.3),bev=0); [box('pg',(.2,.10,4.6),M('kgr2',flat,(.16,.32,.26)),(X1-.08,-12.4+i*1.0,2.3),bev=0) for i in range(16)]
    tquad('bt',[(-14.8,Y1-.05,4.6),(6.2,Y1-.05,4.6),(6.2,Y1-.05,8.0),(-14.8,Y1-.05,8.0)],picture('ktb',_tiles((92,168,140),(120,190,160),8)),6,1)
    box('ct',(21,3.0,3.9),green,(-4.4,Y1-1.6,1.95),bev=.06); box('cp',(21.3,3.3,.35),w2,(-4.4,Y1-1.7,4.1),bev=.07)
    for i in range(7): 
        if i not in(4,): box('cd',(2.6,.14,3.0),M('kgr3',paint,(.30,.52,.43),(.36,.60,.49)),(-13.2+i*2.95,Y1-3.16,1.95),bev=.05); sphere('kn',.13,M('gold',flat,(.9,.6,.15),.25,0,.9),None,(-12.3+i*2.95,Y1-3.3,2.7),seg=14)
    box('ov',(2.8,.2,3.2),trim,(-1.4,Y1-3.2,1.95),bev=.08); box('ow',(2.0,.1,1.4),dark,(-1.4,Y1-3.32,1.9),bev=.04); [sphere('ok',.16,M('kred',flat,(.80,.16,.12)),None,(-2.4+i*.66,Y1-3.36,3.25),seg=14) for i in range(4)]; box('st',(2.9,2.6,.14),dark,(-1.4,Y1-1.7,4.34),bev=.04)
    for x in(-2.1,-.7): tube('br',[(x+.45*math.cos(a),Y1-1.7+.45*math.sin(a),4.5) for a in np.linspace(0,6.28,13)[:-1]],.06,steel,None,True)
    revolve('pot',[(.001,0),(.80,0),(.86,.1),(.86,1.0),(.94,1.04),(.70,1.15),(.001,1.35)],steel,None,32).location=(-2.1,Y1-1.7,4.55); sphere('pk',.13,dark,None,(-2.1,Y1-1.7,5.98),seg=14); revolve('ket',[(.001,0),(.62,0),(.70,.3),(.50,.85),(.18,1.0),(.001,1.1)],M('kred',flat,(.80,.16,.12)),None,32).location=(-.7,Y1-1.7,4.55); tube('kh',[(-1.15,Y1-1.7,5.2),(-1.0,Y1-1.7,6.0),(-.4,Y1-1.7,6.0),(-.25,Y1-1.7,5.2)],.07,dark)
    box('sk',(2.8,2.0,.1),steel,(-8.4,Y1-1.6,4.30),bev=.05); box('sk2',(2.4,1.6,.1),M('ksink',flat,(.36,.38,.42),.3),(-8.4,Y1-1.6,4.34),bev=.05); tube('tap',[(-8.4,Y1-.5,4.3),(-8.4,Y1-.5,5.8),(-8.4,Y1-.9,6.2),(-8.4,Y1-1.4,6.0),(-8.4,Y1-1.4,5.7)],.11,steel)
    cl=[(.86,.20,.14),(.95,.66,.16),(.52,.68,.22),(.80,.44,.16),(.42,.24,.52),(.90,.82,.60),(.30,.52,.66)]; ld=[(.92,.90,.84),(.62,.14,.10),(.20,.34,.44)]
    for zz,n,xs in((8.9,11,-13.4),(11.0,11,-13.2)): box('shf',(17.6,1.3,.24),w1,(-5.6,Y1-.7,zz-.12),bev=.05); [jar(xs+i*1.55+.2*U_(i,int(zz)),Y1-.75,zz,1.0+.35*U_(i,3),cl[(i*3+int(zz))%7],ld[i%3],(i*3+int(zz))%7) for i in range(n)]
    tube('rl',[(-12.6,Y1-.3,7.7),(4.2,Y1-.3,7.7)],.07,steel)
    for i,x in enumerate((-12,-10.6,-5.6,-4.2,2.0,3.4)): tube('hk',[(x,Y1-.35,7.7),(x,Y1-.4,6.5)],.05,w1); (revolve('pn',[(.001,0),(.55,0),(.6,.12),(.001,.13)],cop if i%2 else steel,None,28)).__setattr__('location',(x,Y1-.42,5.95)); D.objects[-1] if 0 else None
    for o in [o for o in D.objects if o.name.startswith('pn') and o.type=='MESH' and abs(o.location.z-5.95)<.01]: o.rotation_euler=(math.pi/2,0,0)
    # fridge, door to the hall, the post with the marks
    box('fr',(3.6,3.2,9.4),paint('kfrg',(.56,.78,.76),(.63,.84,.81),.35),(12.9,Y1-1.7,4.7),bev=.35); box('fl2',(3.62,.08,.1),dark,(12.9,Y1-3.31,6.3),bev=0); [box('fh',(.18,.24,l),steel,(11.5,Y1-3.42,z),bev=.06) for l,z in((1.2,7.4),(2.2,4.6))]; [box('mg',(.5,.06,.6),M('mg%d'%i,flat,c),(12.7+i*.75,Y1-3.32,7.9-.3*(i%2)),bev=.03) for i,c in enumerate(((.95,.76,.20),(.90,.34,.40),(.36,.62,.86)))]
    box('dop',(3.7,.2,10.2),flat('kdoor',(.12,.09,.07),.9),(8.2,Y1-.04,5.1),bev=0); box('dg',(3.6,.12,10.0),woodp('kdr',(.18,.38,.36),(.24,.47,.44),'Z'),(8.2,Y1-.1,5.0),bev=.05); sphere('dk',.2,M('gold',flat,(.9,.6,.15)),None,(9.6,Y1-.35,4.9),seg=18); [box('df',(w,.5,10.6),trim,(x,Y1-.2,5.3),bev=.05) for x,w in((10.3,.5),(6.45,.4))]; box('df',(4.6,.56,.5),trim,(8.2,Y1-.2,10.6),bev=.05)
    box('mb',(2.3,.30,9.4),trim,(5.0+.1,Y1-.18,4.9+.6),bev=.04) if 0 else None
    quad('mk',[(4.05,Y1-.36,1.6),(6.25,Y1-.36,1.6),(6.25,Y1-.36,10.0),(4.05,Y1-.36,10.0)],picture('marks',_marks())); box('mb',(2.34,.3,8.6),w2,(5.15,Y1-.19,5.8),bev=.04)
    # the table (top at z=4.2), chairs, everything on it
    cm=picture('kcloth',_cloth()); tx,ty=5.6,3.5; tquad('tt',[(-tx,-ty,4.2),(tx,-ty,4.2),(tx,ty,4.2),(-tx,ty,4.2)],cm,5.6,3.5); box('tb',(2*tx-.1,2*ty-.1,.3),w1,(0,0,4.03),bev=.05)
    n=60; per=[(-tx+2*tx*i/n,-ty) for i in range(n)]+[(tx,-ty+2*ty*i/n) for i in range(n)]+[(tx-2*tx*i/n,ty) for i in range(n)]+[(-tx,ty-2*ty*i/n) for i in range(n)]; V=[];nn=len(per)
    for i,(x,y) in enumerate(per): k=.10*math.sin(i*.9); nx,ny=(0,-1) if i<n else (1,0) if i<2*n else (0,1) if i<3*n else (-1,0); V+=[(x,y,4.2),(x+nx*(.10+k),y+ny*(.10+k),2.9)]
    o=mesh('ts',V,[(2*i+1,(2*i+3)%(2*nn),(2*i+2)%(2*nn),2*i) for i in range(nn)],cm,None,False); u=o.data.uv_layers.new(name='UVMap')
    for p_ in o.data.polygons:
        i=p_.index
        for lp,(a,b) in zip(p_.loop_indices,((i,1),(i+1,1),(i+1,0),(i,0))): u.data[lp].uv=(a*.1866/2 if i<n or 2*n<=i<3*n else a*.1166/2,b*.65)
    [box('tl',(.5,.5,3.9),w1,(a*4.8,b*2.8,1.95),bev=.06) for a in(-1,1) for b in(-1,1)]
    for x,y,ro in((-2.6,5.4,-math.pi/2),(1.8,5.4,-math.pi/2),(-7.4,0,0),(7.4,0,math.pi)):
        e=empty('chr'); e.location=(x,y,0); e.rotation_euler=(0,0,ro); box('c1',(1.9,2.0,.22),w2,(0,0,2.5),e,.06); [box('c2',(.18,2.0,.5),w2,(-.9,0,z),e,.06) for z in(4.0,4.8,5.6)]; [box('c4',(.22,.22,6.0),w2,(-.9,b*.9,3.0),e,.04) for b in(-1,1)]; [box('c3',(.24,.24,2.5),w2,(.75,b*.8,1.25),e,.03) for b in(-1,1)]
    wat=flat('kwat',(.55,.80,.90),.08,0,1.); gls=flat('kgls',(.80,.91,.94),.06,0,1.)
    revolve('gl',[(.001,0),(.20,0),(.215,.03),(.24,.56),(.001,.56)],wat,None,48).location=(-2.2,-.5,4.2); revolve('gl2',[(.243,.54),(.262,.74),(.246,.74),(.236,.56)],gls,None,48).location=(-2.2,-.5,4.2); revolve('gr',[(.262,.735),(.268,.75),(.250,.76),(.246,.735)],M('kwht',flat,(.95,.95,.93),.2),None,48).location=(-2.2,-.5,4.2)
    revolve('pl',[(.001,0),(.55,0),(.92,.10),(.95,.13),(.90,.13),(.55,.04),(.001,.04)],M('kwht',flat,(.95,.95,.93),.2),None,56).location=(1.6,1.0,4.2); revolve('cv',[(.80,.06),(.80,.16),(.70,.50),(.34,.72),(.08,.76),(.001,.76)],steel,None,56).location=(1.6,1.0,4.24); sphere('cvk',.09,M('gold',flat,(.9,.6,.15)),None,(1.6,1.0,5.08),seg=20)
    for x,c,k in((-.35,(.95,.95,.92),0),(-.75,(.30,.24,.22),1)): revolve('sp',[(.001,0),(.13,0),(.15,.05),(.10,.34),(.001,.35)],M('ksp%d'%k,flat,c,.3),None,28).location=(x,1.9,4.2); revolve('spl',[(.001,.34),(.105,.34),(.09,.46),(.001,.48)],steel,None,28).location=(x,1.9,4.2)
    jar(-3.6,1.6,4.2,.95,(.86,.42,.10),(.62,.14,.10),3); jar(-4.4,.9,4.2,.7,(.80,.16,.10),(.92,.90,.84),0)
    revolve('fb',[(.001,0),(.40,0),(.95,.42),(1.0,.44),(.86,.42),(.36,.08),(.001,.08)],M('kblu',flat,(.18,.42,.66),.3),None,48).location=(3.9,.2,4.2); [sphere('fu',.30,M('kfu%d'%(i%3),flat,((.88,.18,.14),(.96,.60,.12),(.55,.72,.20))[i%3],.4),None,(3.9+.42*math.cos(i*1.26)*(i<5),.2+.42*math.sin(i*1.26)*(i<5),4.62+.34*(i==5)),seg=24) for i in range(6)]
    tube('spn',[(.1,-1.6,4.24),(.75,-1.75,4.27),(1.05,-1.82,4.25)],.035,steel); s_=sphere('spb',.17,steel,None,(1.24,-1.87,4.25),(1.3,.85,.25),24); box('nap',(1.1,.8,.03),M('knap',flat,(.96,.80,.36),.9),(-3.7,-2.0,4.225),bev=.01)
    # pendant lamp above the table, day and night outside
    tube('pd',[(0,.4,H),(0,.4,11.2)],.05,dark); revolve('ps',[(.2,1.3),(1.5,0),(1.42,0),(.14,1.2)],M('kred',flat,(.80,.16,.12)),None,48).location=(0,.4,10.0); W['bulb']=flat('kbulb',(1.,.78,.44),emit=3); sphere('pb',.42,W['bulb'],None,(0,.4,10.25),seg=24)
    im=clouds(grad([(0,(96,170,232)),(1,(214,234,240))],1400,900),(255,255,255),5,230,4); d=ImageDraw.Draw(im); [d.ellipse((x-150,600+U_(x,1)*80,x+190,1000),fill=(84+x%50,160,66)) for x in range(0,1500,130)]; [d.ellipse((x-90,700+U_(x,2)*60,x+100,1000),fill=(60+x%40,130,52)) for x in range(40,1500,170)]; P_=[(-34,-34,-8),(-34,32,-8),(-34,32,32),(-34,-34,32)]; W['skyA']=quad('kskyA',P_,picture('kskyA',im,emit=1.25))
    im=grad([(0,(16,24,64)),(1,(60,64,128))],1400,900); d=ImageDraw.Draw(im); [d.ellipse((x,y,x+q,y+q),fill=(230,236,255)) for x,y,q in((r.randrange(1400),r.randrange(620),r.choice((2,2,3,4))) for _ in range(160))]; d.ellipse((820,150,950,280),fill=(250,246,222)); [d.ellipse((x-150,620+U_(x,1)*80,x+190,1000),fill=(18,34,52)) for x in range(0,1500,130)]; W['skyB']=quad('kskyB',P_,picture('kskyB',im,emit=.9))
    for k in('skyA','skyB'): W[k].visible_shadow=False
    _lamp(W,'sun','SUN',(0,0,30),Vector((.82,.22,-.50)).to_track_quat('-Z','Y').to_euler(),6.5,(1,.84,.60)); _lamp(W,'win0','AREA',(X0+.6,-1,8.2),(0,-math.pi/2,0),700,(.90,.95,1.),(10,7)); _lamp(W,'fill','AREA',(2,-9,13.2),(0,0,0),1200,(1,.93,.82),(22,12)); _lamp(W,'pend','POINT',(0,.4,9.7),(0,0,0),1500,(1.,.72,.40),(.4,.4)); _lamp(W,'hood','AREA',(-2,Y1-1.6,8.6),(0,0,0),120,(1,.80,.52),(10,1)); return _finish(W,(.66,.66,.70),.35)
def light_kit(W,mood):
    n=mood in('lamp','night'); W['skyA'].hide_render=n; W['skyB'].hide_render=not n; W['sun'].data.energy=0 if n else 6.5; W['win0'].data.energy=130 if n else 700; W['win0'].data.color=(.46,.60,1.) if n else (.90,.95,1.); W['fill'].data.energy=170 if n else 1200; W['pend'].data.energy=2300 if n else 0; W['hood'].data.energy=170 if n else 60
    W['bulb'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=22 if n else 1.; W['bg'].inputs[0].default_value=(.22,.28,.52,1) if n else (.66,.66,.70,1); W['bg'].inputs[1].default_value=.25 if n else .35
def bed2():
    """the bedroom, now with a morning too"""
    W=SETS_bed[0](); im=clouds(grad([(0,(110,178,232)),(1,(250,226,190))],1400,900),(255,250,240),9,230,4); d=ImageDraw.Draw(im); [d.ellipse((x-150,640+U_(x,1)*80,x+190,1000),fill=(96+x%50,166,76)) for x in range(0,1500,130)]
    W['day']=quad('bdsky',[(-39,-30,-6),(-39,34,-6),(-39,34,34),(-39,-30,34)],picture('bdsky',im,emit=1.2)); W['day'].visible_shadow=False; _lamp(W,'bsun','SUN',(0,0,30),Vector((.80,.10,-.52)).to_track_quat('-Z','Y').to_euler(),7,(1,.82,.58)); W['world_objs'].append(W['day']); return W
def light_bed2(W,mood):
    SETS_bed[1](W,'lamp' if mood=='day' else mood); d=mood=='day'; W['day'].hide_render=not d; W['bsun'].data.energy=7 if d else 0
    if d: W['lampl'].data.energy=0; W['blamp'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0; W['moon'].data.energy=0; W['win0'].data.energy=900; W['win0'].data.color=(.92,.95,1.); W['fill'].data.energy=700; W['fill'].data.color=(1,.94,.84); W['ceill'].data.energy=900
    else: W['win0'].data.color=(.45,.60,1.); W['fill'].data.color=(.42,.55,1.)
SETS_bed=SETS['bed']
SETS.update(kit=(kit,light_kit),bed=(bed2,light_bed2),hall=(hall,light_hall),roof=(roof,light_roof),mela=(mela,light_mela))
EXPO=dict(str=-.10,mela=-.05,roof=.30)            # exposure of the room photographs; .42 for the rest
OUTDOOR={'str','mela','roof'}                     # people get a soft contact shadow of their own
LIGHTS=dict(kit=(-.45,-.10,.60),hall=(-.50,-.05,.55),roof=(.35,-.10,.62),mela=(-.30,-.25,.70))
LIMIT=dict(hall=((-15.8,-13.8,1.0),(16,9.6,13.6)),roof=((-18.6,-12.6,1.0),(18.6,12.6,30)),mela=((-60,-60,.8),(60,19.0,34)))
if __name__=='__main__':
    import sys,time
    V=dict(kit=[((4,-13,8),(-2,6,5),20,'day'),((-1.9,-2.6,4.75),(-1.6,3,4.7),24,'day'),((0,-12,7),(0,8,5.4),22,'lamp'),((-3.2,-1.8,4.6),(1.6,3.2,5.6),24,'lamp')],bed=[((-8.6,-9,7.5),(5,5,4),23,'day')],hall=[((3,-13,7.5),(-5,8,5),20,'day'),((-13,8,8),(10,-8,4),20,'day'),((-12,-10,6),(12,10,6),20,'sad')],roof=[((2,-11,7),(-2,12,6),20,'dark'),((-16,8,8),(14,-4,4),20,'dark')],mela=[((0,-26,7),(0,20,7),22,'dusk'),((-14,14,9),(8,-30,6),22,'dusk'),((6,-28,8),(-4,20,6),22,'day')])
    for n in sys.argv[1:]:
        reset(); t=time.time(); W=SETS[n][0](); print('T build',n,round(time.time()-t,1),len(W['world_objs']),flush=True)
        for i,(a,b,l,m) in enumerate(V[n]): SETS[n][1](W,m); plate_setup(960,540,8); bpy.context.scene.view_settings.exposure=EXPO.get(n,.42); look(W['cam'],a,b,l); t=time.time(); bpy.context.scene.render.filepath=f'/tmp/set_{n}{i}.png'; bpy.ops.render.render(write_still=True); print('T',n,i,round(time.time()-t,1),flush=True)
