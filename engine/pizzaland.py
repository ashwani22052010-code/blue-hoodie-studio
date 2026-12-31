"""Places of the film 'pizza' (2026-12-31, My first day at work went PERFECTLY):
pizzeria (the whole restaurant: brick oven, counter, tables, a front door in the west that opens on nothing; moods day = the square outside, sky = clouds outside, storm, gold), gallery (a museum hall with paintings; day).
OVEN, BOWL, T4 (table four), DOORW: where things stand."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,math,dream,places
from coast import rocky,worn,slabs
from land import _add,_pick,_set,_bg
S_,C_=math.sin,math.cos
OVEN=(-7.0,8.2); BOWL=(3.2,6.4); T4=(11.2,3.2); DOORW=(-16.,-5.5)
def pizzeria():
    W={}; X0,X1,Y0,Y1,H=-16,16,-13,11,13.2; r=random.Random(5); br=parquet('pzb','#B4553C','#CC6E4E',.62,1.5,.75); wt=pt('#F6EFE0'); w1=wd('#7A4A28','#A06A3C'); gn=pt('#2F7A54',.9,.6)
    room(X0,X1,Y0,Y1,H,'#F2D9A6','#3F8A62',4.4,checker('pzf','#F4EDE0','#C8453A',2.6,.2),[('N',12.4,5.6,4.6,11.0,'win','#D8453A'),('E',3.2,6.4,4.6,11.0,'win','#D8453A'),('E',-7.4,4.8,0,10.0,'door',None),('W',-5.5,5.4,0,10.4,'arch',None),('W',4.6,6.0,4.6,11.0,'win','#D8453A')],trim='#F4EDE0',ceil='#EFE4CC')
    [box('pbm',(.8,24.4,.9),w1,(x,-1,H-.4),bev=.05) for x in(-11,-3.5,4,11.5)]
    # the oven: a brick dome with a round mouth full of fire
    ox,oy=OVEN; box('ovb',(9.4,5.2,3.8),br,(ox,oy+.6,1.9),bev=.08); box('ovt',(9.9,5.7,.5),slabs('ovs','#C9BCA6','#DDD2BE',2.,2.4),(ox,oy+.5,4.0),bev=.06); revolve('ovd',[(4.3,0),(4.2,1.8),(3.5,3.6),(2.2,4.9),(.9,5.5),(.001,5.6)],br,None,48).location=(ox,oy+.8,4.2); box('ovc',(2.2,2.2,4.6),br,(ox,oy+1.4,11.2),bev=.06)
    n=26; a_=np.linspace(0,math.pi,n); mesh('ovm',[(ox+2.0*C_(a),oy-3.30,4.3+2.5*S_(a)) for a in a_],[tuple(range(n))],M('ovfire',flat,(1.,.38,.07),.8,2.0),None,False); [box('ova',(.62,.9,.42),slabs('ovk','#D8CCB4','#E8DEC8',.8,.8),(ox+2.35*C_(a),oy-3.42,4.35+2.85*S_(a)),bev=.05).__setattr__('rotation_euler',(0,-a+math.pi/2,0)) for a in np.linspace(0,math.pi,13)]
    box('ovf',(6.6,.9,3.3),br,(ox,oy-2.9,5.6),bev=.06) if False else None; revolve('ovn',[(3.0,0),(3.0,1.2),(2.4,1.2)],br,None,30) if False else None
    [tube('ovl',[(ox-3.6+i*.62,oy-2.1,.45+.62*(j)),(ox-3.6+i*.62,oy+.2,.45+.62*j)],.27,wd('#8A5A34','#B07E50','Y')) for j in range(3) for i in range(4-j)]
    # the counter with the scales, tomatoes, cheese, a bowl for the dough
    box('ctr',(12.4,2.6,4.0),gn,(4.6,1.6-6.4+4.0+7.0,2.0),bev=.08) if False else None; box('ctr',(9.6,2.8,3.9),gn,(3.4,6.4,1.95),bev=.08); box('ctp',(10.2,3.3,.35),slabs('ctm','#E8E2D6','#F6F2EA',3.,4.),(3.4,6.4,4.05),bev=.06); [box('ctl',(.14,.1,3.2),wt,(-.9+i*1.1,4.96,1.9),bev=.02) for i in range(9)]
    for i in range(7): sphere('tom',.42,fl('#D9382E',.3,spec=.6),None,(6.2+.8*(i%3)+.3*(i//3),6.1+.7*(i//3),4.6),seg=14); 
    [sphere('mzz',.5,fl('#FBF7EC',.5),None,(-.4+.9*i,7.2,4.7),(1,1,.8),14) for i in range(3)]; shelf(3.4,10.4,8.2,9.0); [revolve('jrs',[(.001,0),(.42,0),(.46,.2),(.46,1.2),(.3,1.45),(.3,1.6),(.001,1.6)],fl(('#D9382E','#E8B23C','#7A9A3C','#8A4A2C','#F2E2C0')[i%5],.3,spec=.7),None,22).__setattr__('location',(-.4+i*.95,10.3,8.35)) for i in range(9)]
    [ (tube('grl',[(7.4+i*.5,10.6,11.6),(7.4+i*.5,10.6,10.2)],.05,w1),[sphere('grk',.24,fl('#F4EEE4',.6),None,(7.4+i*.5+.1*S_(j*3),10.5,10.9-j*.38),seg=8) for j in range(4)]) for i in range(3)]
    # tables with checked cloths, chairs; table four stands in the light of the window in the east
    ck=checker('pzc','#D8453A','#F8F2E6',.62,.8)
    for i,(x,y) in enumerate((T4,(8.4,-6.6),(-1.6,-6.8),(-10.2,-.6))):
        table(x,y,4.4,3.4,3.9,w1,ck); 
        if i: [chair(x+q*3.1,y,q*math.pi/2,w1,2.4,cu=pt('#3F8A62')) for q in(-1,1)]; revolve('btl',[(.001,0),(.34,0),(.34,1.0),(.13,1.4),(.13,1.75),(.001,1.75)],fl('#2F6A3A',.15,spec=.9),None,18).location=(x,y+.3,4.0); [tube('cnd',[(x,y+.3,5.7),(x,y+.3,6.4)],.09,fl('#F6EFDC',.6))]
    [chair(T4[0]+q*3.1,T4[1],q*math.pi/2,w1,2.4,cu=pt('#3F8A62')) for q in(-1,1)]
    [frame(x,Y1-.05,z,w,h,art(k),'S','#8A5A30') for x,z,w,h,k in((-13.4,8.6,2.8,2.2,0),)]; [frame(X1-.05,y,8.6,2.6,2.,art(k),'E','#8A5A30') for y,k in((-2.4,2),(-11.0,5))]; clock_S(W,Vector((8.4,Y1-.12,10.6)),1.05); [lampst for _ in()]
    for x,y in((-6,-5),(4,-4),(11,2)): tube('plr',[(x,y,H),(x,y,10.2)],.05,fl('#2A2A34')); revolve('pls',[(.25,.9),(1.4,-.2),(1.3,-.2),(.2,.8)],pt('#C8453A',.9,.4),None,30).location=(x,y,9.6); sphere('plb',.34,M('plbm',flat,(1.,.86,.56),.4,6.),None,(x,y,9.4),seg=14)
    box('mtd',(3.4,4.6,.12),pt('#7A5A3A',.8,.95),(-13.6,-5.5,.06),bev=.03); pot(-14.2,-11.4,0,1.2,3,'#C8603A','big'); pot(14.4,9.4,0,1.1,6,'#C8603A'); im=board('PIZZERIA',9.,1.6,(47,122,84),(255,246,224),'latin',.74); box('sgn',(9.4,.2,1.9),w1,(3.4,Y1-.2,11.6),bev=.06); face_quad('sgq',(3.4,Y1-.34,11.6),9.,1.6,'S',im)
    W['skies']=dict(day=outside('pzs1',town_img(False,((104,176,236),(214,234,246)),21),1.2,60,-12,36),sky=outside('pzs2',clouds(grad([(0,(70,150,236)),(.7,(190,224,250)),(1,(250,252,255))],2000,1000),(255,255,255),7,320,6,1.3),1.2,60,-20,44),storm=outside('pzs3',clouds(grad([(0,(40,48,76)),(1,(96,106,140))],2000,1000),(70,78,108),9,320,6,1.3),1.,60,-20,44),gold=outside('pzs4',clouds(grad([(0,(120,120,210)),(.55,(250,176,120)),(1,(255,226,160))],2000,1000),(255,222,196),11,300,6,1.2),1.15,60,-20,44))
    _lamp(W,'sun','SUN',(0,0,30),Vector((-.62,.10,-.46)).to_track_quat('-Z','Y').to_euler(),4.6,(1,.88,.66)); _lamp(W,'fill','AREA',(0,-3,H-.6),(0,0,0),1500,(1,.95,.86),(26,18)); _lamp(W,'ov','POINT',(ox,oy-4.6,6.0),(0,0,0),700,(1,.52,.20),(1.2,)); _lamp(W,'dl','AREA',(-14.6,-5.5,6.),(0,math.radians(-90),0),420,(.86,.93,1.),(6,8)); return _finish(W,(.72,.76,.90),.5)
def l_pizzeria(W,m):
    k=m if m in W['skies'] else 'day'; _pick(W,k); s,g=k=='storm',k=='gold'; _set(W,'sun',0 if s else 4.2 if g else 4.6,(1,.66,.36) if g else (1,.88,.66)); _set(W,'fill',420 if s else 1050 if g else 1500,(.62,.70,1.) if s else (1,.84,.70) if g else (1,.95,.86)); _set(W,'ov',1100 if s else 800); _set(W,'dl',260 if s else 420,(.56,.66,1.) if s else (1,.74,.50) if g else (.86,.93,1.)); _bg(W,(.34,.40,.62) if s else (.80,.66,.70) if g else (.72,.76,.90),.34 if s else .5)
def _paint(k,w=700,h=520):
    im=PI.new('RGB',(w,h),((238,226,204),(34,44,74),(246,238,226),(200,70,54))[k%4]); d=ImageDraw.Draw(im); r=random.Random(k+3)
    if k%4==0: [d.ellipse((x-s,y-s,x+s,y+s),fill=c) for x,y,s,c in [(r.randrange(w),r.randrange(h),r.randrange(30,120),r.choice(((220,80,60),(60,110,170),(240,180,60),(40,40,60)))) for _ in range(9)]]
    elif k%4==1: d.ellipse((430,60,560,190),fill=(250,232,160)); [d.polygon([(x,h),(x+90,h-r.randrange(120,300)),(x+190,h)],fill=(60+r.randrange(40),80+r.randrange(40),130)) for x in range(-60,w,110)]
    elif k%4==2: [d.rectangle((x,y,x+r.randrange(60,200),y+r.randrange(40,140)),fill=r.choice(((220,60,50),(250,200,60),(50,90,170),(30,30,40)))) for x,y in [(r.randrange(w),r.randrange(h)) for _ in range(9)]]
    else: [d.line((r.randrange(w),0,r.randrange(w),h),fill=r.choice(((250,220,150),(40,30,40),(255,255,255))),width=r.randrange(6,30)) for _ in range(12)]
    return im
def gallery():
    W={}; X0,X1,Y0,Y1,H=-20,20,-15,9,16; room(X0,X1,Y0,Y1,H,'#EFEAE2','#EFEAE2',.6,parquet('gaf','#9A7048','#B88A5C',1.0,5.,.25),[('W',-6,6,0,11.5,'arch',None)],trim='#FFFFFF',ceil='#F8F6F2')
    for x,k,w,h in((-14.2,0,5.4,4.2),(14.2,1,5.4,4.2)): frame(x,Y1-.05,7.0,w,h,_paint(k),'S','#C8A050')
    [frame(X1-.05,y,7.,4.6,3.6,_paint(k),'E','#C8A050') for y,k in((-9,2),(0,3))]; g=fl('#C8A050',.25,spec=.9)      # the empty golden frame in the middle waits for the pizza
    for a,b,c,e in((0,10.9,7.6,.7),(0,3.1,7.6,.7)): box('gfr',(c+1.4,.7,e),g,(a,Y1-.2,b),bev=.12)
    for q in(-1,1): box('gfr',(.7,.7,8.5),g,(q*4.15,Y1-.2,7.0),bev=.12)
    box('gfb',(7.7,.12,7.3),pt('#2C3A54',.9,.9),(0,Y1-.1,7.0),bev=.01); [ (tube('rpp',[(x,3.8,0),(x,3.8,3.2)],.12,g),sphere('rpk',.24,g,None,(x,3.8,3.3),seg=14)) for x in(-6,-2,2,6)]; [tube('rpr',[(x,3.8,3.0),(x+2,3.8,2.1),(x+4,3.8,3.0)],.11,fl('#A8283A',.8)) for x in(-6,-2,2)]
    box('bnc',(6.4,1.9,.5),pt('#3A3A44'),(8.6,-3.4,2.3),bev=.1); [box('bnl',(.3,1.6,2.1),fl('#2A2A34'),(8.6+q*2.7,-3.4,1.05),bev=.05) for q in(-1,1)]; lm=fl('#FFFDF4',.5,3.); [box('gli',(6.,.7,.2),lm,(x,-2,H-.3),bev=.04) for x in(-12,0,12)]
    W['skies']=dict(day=outside('gas',town_img(False,((104,176,236),(214,234,246)),23),1.2,60,-12,36)); _lamp(W,'fill','AREA',(0,-4,H-.8),(0,0,0),2600,(1,.98,.94),(34,18)); _lamp(W,'sp','SPOT',(0,-2,H-1),(math.radians(44),0,0),1800,(1,.95,.84),(.9,)) if False else _lamp(W,'sp','AREA',(0,2.0,H-1.2),(math.radians(38),0,0),700,(1,.95,.84),(5,3)); return _finish(W,(.84,.86,.92),.5)
def l_gallery(W,m): _pick(W,'day')
_add('pizzeria',pizzeria,l_pizzeria); _add('gallery',gallery,l_gallery)
# ---- the kitchen at home without the bowl of fruit: there the box with the pizza has to stand
import inspect,land as _l
_s=inspect.getsource(_l.home); _i=_s.index("    revolve('frb'"); _j=_s.index('\n',_i); _s=(_s[:_i]+_s[_j+1:]).replace('def home(','def homeb(',1)
exec(compile(_s,'homeb','exec'),{**_l.__dict__},globals()); _add('homeb',homeb,_l.l_home)
