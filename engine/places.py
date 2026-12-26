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
    tp=N(name+'top'); tp.set(Base_Color=(0,0,0,1),Specular_IOR_Level=0,Emission_Color=(*lin(cap),1),Emission_Strength=emit); o=quad(name+'t',[(-150,-150,z1-1),(150,-150,z1-1),(150,150,z1-1),(-150,150,z1-1)],tp.m); o.visible_shadow=o.visible_diffuse=False; return O+[o]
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
    g=mood=='sad'; W['sun'].data.energy=2.2 if g else 6.5; W['sun'].data.color=(.86,.84,.92) if g else (1,.80,.56); W['win0'].data.energy=520 if g else 700; W['win0'].data.color=(.78,.86,1.) if g else (.90,.94,1.); W['fill'].data.energy=560 if g else 1050; W['fill'].data.color=(.92,.90,.96) if g else (1,.90,.76)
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
    box('st',(20,9,2.2),w1,(0,25,1.1),bev=.1); box('stf',(20.2,.2,2.0),rd,(0,20.4,1.1),bev=.03); [box('sp',(.8,.8,14),w1,(x,26.5,7),bev=.08) for x in(-10,10)]; n=61; V=[(-9.6+19.2*i/(n-1),28.6+.35*math.sin(i*1.35),z) for i in range(n) for z in(2.2,13.4)]; mesh('cu',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)],rd); face_quad('sn',(0,26.0,13.2),14,2.8,'S',board('पुराना मेला',14,2.8,(150,30,40),(255,226,140))); box('snb',(14.8,.3,3.4),M('mgold',flat,(.86,.58,.16),.35,0,.8),(0,26.3,13.2),bev=.08); [box('stp',(4,1.0,.75*k),w1,(0,20.2-k*.0-(3-k)*1.0,.375*k),bev=.04) for k in(1,2)]
    # gate at the entrance (seen from inside and outside)
    for x in(-9.5,9.5): box('gp',(1.8,1.8,14),rd,(x,-34,7),bev=.1); sphere('gb',1.2,M('mgold',flat,(.86,.58,.16)),None,(x,-34,15),seg=24)
    box('ga',(21,1.0,2.6),rd,(0,-34,14),bev=.1); [face_quad('gs%s'%f,(0,-34+s*.56,14),14,2.1,f,board('मेला',14,2.1,(120,24,34),(255,226,140))) for f,s in(('S',-1),('N',1))]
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
SETS.update(hall=(hall,light_hall),roof=(roof,light_roof),mela=(mela,light_mela))
EXPO=dict(str=-.10,mela=-.05,roof=.30)            # exposure of the room photographs; .42 for the rest
OUTDOOR={'str','mela','roof'}                     # people get a soft contact shadow of their own
LIGHTS=dict(hall=(-.50,-.05,.55),roof=(.35,-.10,.62),mela=(-.30,-.25,.70))
LIMIT=dict(hall=((-15.8,-13.8,1.0),(16,9.6,13.6)),roof=((-18.6,-12.6,1.0),(18.6,12.6,30)),mela=((-60,-60,.8),(60,19.0,34)))
if __name__=='__main__':
    import sys,time
    V=dict(hall=[((3,-13,7.5),(-5,8,5),20,'day'),((-13,8,8),(10,-8,4),20,'day'),((-12,-10,6),(12,10,6),20,'sad')],roof=[((2,-11,7),(-2,12,6),20,'dark'),((-16,8,8),(14,-4,4),20,'dark')],mela=[((0,-26,7),(0,20,7),22,'dusk'),((-14,14,9),(8,-30,6),22,'dusk'),((6,-28,8),(-4,20,6),22,'day')])
    for n in sys.argv[1:]:
        reset(); t=time.time(); W=SETS[n][0](); print('T build',n,round(time.time()-t,1),len(W['world_objs']),flush=True)
        for i,(a,b,l,m) in enumerate(V[n]): SETS[n][1](W,m); plate_setup(960,540,8); bpy.context.scene.view_settings.exposure=EXPO.get(n,.42); look(W['cam'],a,b,l); t=time.time(); bpy.context.scene.render.filepath=f'/tmp/set_{n}{i}.png'; bpy.ops.render.render(write_still=True); print('T',n,i,round(time.time()-t,1),flush=True)
