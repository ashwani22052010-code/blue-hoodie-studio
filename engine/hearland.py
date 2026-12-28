"""Places of 'hear' (What if you could hear what animals really say?), free for every later film.
foyer   the hall of the family's house: front door (a leaf that opens: fdoor(a)), stairs, coats, shoes, clock; day lamp night storm
river   a path along a river with a stone bridge, an old water mill on its island, a meadow for cows; day gold night
flood   the same place in the storm: the water is over the path, the bridge is broken
loft    under the roof of the mill: straw, beams, a round window; storm
zoo     penguin pool, camel yard, gate; day
townn   the market street in the middle of the night, lamps and windows lit; night storm"""
from kitbox import *
from sets import _lamp,_finish
from land import _sky_out,_pick,_set,_bg,_add
import land,math,random
from coast import rocky,slabs,worn,field,nz2,tufts,treer,crate,rope,barrel
from farland import smooth_,stat
from dream import picket
# ================================================================ 1. the hall
def foyer():
    W={}; X0,X1,Y0,Y1,H=-12,13,-13,9,13.; room(X0,X1,Y0,Y1,H,'#E3B774','#F3E6CB',4.4,parquet('fyf','#8A5230','#A86C40',.8,3.4,.28),[('N',0,5.0,0,10.2,'arch',None),('N',8.5,3.0,4.6,10.2,'win','#C8503C'),('E',-7,4.8,0,10.2,'door',None)],trim='#FBF3E2',ceil='#F4EAD6'); w1=wd('#5E3820','#80502E'); w2=wd('#A06A3A','#C48A50'); wt=pt('#FBF3E2',.95,.45)
    for sd,a,b in(('N',X0+5.8,-2.9),('N',2.9,6.9),('N',10.1,X1)): n=max(1,round((b-a)/1.9)); [box('pnl',((b-a)/n-.35,.12,3.0),pt('#EAD9B8',.93,.6),(a+(b-a)*(i+.5)/n,Y1-.05,2.3),bev=.05) for i in range(n)]
    # stairs along the west wall, up to the north
    for i in range(13): box('st',(5.0,1.36,.24),w1,(X0+2.6,-7.4+i*1.22,.86*(i+1)),bev=.05); box('str',(4.8,.14,.86),wt,(X0+2.6,-8.0+i*1.22,.86*i+.43),bev=.02); box('stc',(3.0,1.36,.06),pt('#B8443C',.88,.95),(X0+2.6,-7.4+i*1.22,.86*(i+1)+.14),bev=.02); tube('bal',[(X0+5.0,-7.4+i*1.22,.86*(i+1)),(X0+5.0,-7.4+i*1.22,.86*(i+1)+2.7)],.10,wt)
    mesh('sts',[(X0+5.02,-8.0,0),(X0+5.02,8.2,0),(X0+5.02,8.2,11.2),(X0+5.02,-8.0,.1)],[(0,1,2,3)],pt('#F3E6CB',.95),None,False); tube('hnd',[(X0+5.0,-8.4,3.3),(X0+5.0,-7.4,3.6),(X0+5.0,7.2,13.6)],.17,w1); box('nwl',(.62,.62,4.1),w1,(X0+5.0,-8.5,2.05),bev=.08); sphere('nwb',.45,w1,None,(X0+5.0,-8.5,4.45),seg=20)
    # frame of the front door with a fan of glass; outside: step, path, hedge, lamp
    gl=M('fygl',flat,(.62,.80,.92),.1,.25); box('dfr',(6.6,.5,1.5),wt,(0,Y1+.1,11.1),bev=.08); [box('dfp',(.7,.7,10.4),wt,(q*2.95,Y1+.05,5.2),bev=.08) for q in(-1,1)]; mesh('fan',[(0,Y1-.17,10.55)]+[(2.2*math.cos(a),Y1-.17,10.55+1.1*math.sin(a)) for a in np.linspace(0,math.pi,17)],[(0,i,i+1) for i in range(1,17)],gl,None,False); [tube('fnr',[(0,Y1-.2,10.55),(2.2*math.cos(a),Y1-.2,10.55+1.1*math.sin(a))],.05,wt) for a in np.linspace(0,math.pi,7)]
    box('stp',(8,4,.5),slabs('fys','#A8A094','#BDB4A6',1.8,2.6),(0,Y1+2.4,-.28),bev=.06); ground('fyg','#4F8A3C','#6FAE4A',90,60,0,Y1+34,-.6,.2); box('fyp',(4.6,40,.1),slabs('fys2','#B8AC98','#CDC2AE',1.8,2.4),(0,Y1+24,-.48),bev=.02); [treeb(q*9,Y1+14+j*9,.9,j*3+(q>0),-.5) for q in(-1,1) for j in range(3)]
    for q in(-1,1): [sphere('hdg',1,pt('#3F7F3A',.7,.95,2.),None,(q*(4.2+i*2.0),Y1+7.5,.6),(1.5,1.2,1.5),14) for i in range(6)]
    # coats, bench with shoes, umbrella stand, table with a lamp and keys, mirror, pictures, plant
    box('ckb',(.22,6.8,.7),w1,(X1-.15,4.0,7.6),bev=.05)
    for i,c in enumerate(('#D9483A','#3A5A8A','#F2B23C','#5E8A5A','#8E5AA8')): y=1.4+i*1.3; tube('ckh',[(X1-.3,y,7.6),(X1-.75,y,7.5),(X1-.8,y,7.8)],.07,fl('#D9A84C',.25,spec=.8)); sphere('cks',1,pt(c,.84,.9),None,(X1-.72,y,6.6),(.42,.60,.75),18); box('ckc',(.55,1.15,3.6-.5*(i%2)),pt(c,.84,.9),(X1-.70,y,5.0+.2*(i%2)),bev=.22)
    box('sbn',(1.9,6.8,.3),w2,(X1-1.2,4.0,2.0),bev=.08); [box('sbl',(1.7,.25,1.9),w2,(X1-1.2,4.0+q*3.1,.95),bev=.05) for q in(-1,0,1)]; [sphere('shy',1,fl(c,.5),None,(X1-1.5,1.4+i*.62+(.25 if i>3 else 0),.30),(.62,.27,.30),14) for i,c in enumerate(('#2F6FB0','#2F6FB0','#4A3428','#4A3428','#D9483A','#D9483A','#E8E4DA','#E8E4DA'))]
    revolve('ust',[(.001,0),(.55,0),(.62,2.0),(.55,2.0),(.001,.1)],fl('#3F8F88',.3),None,28).location=(5.0,8.0,0); [tube('usu',[(5.0+.1*i,8.0,.3),(5.1+.35*i,7.9,3.6),(5.1+.42*i,7.9,3.9),(4.9+.42*i,7.9,4.0)],.09,fl(c,.5)) for i,c in((-1,'#D9483A'),(1,'#2A2A36'))]
    table(-4.6,7.6,2.6,1.8,3.6,w1,name='hlt'); tlamp(-5.1,7.8,3.62,True,'#FFE2A8','#3F6FB5'); revolve('kbl',[(.001,0),(.3,0),(.5,.25),(.44,.25),(.001,.06)],fl('#E2705A',.3),None,24).location=(-4.0,7.3,3.62); W['tsh']=D.materials['tsh0'] if 'tsh0' in D.materials else None
    box('mrf',(2.7,.24,3.9),fl('#D9A84C',.3,spec=.6),(-4.6,8.92,7.4),bev=.12); face_quad('mrq',(-4.6,8.78,7.4),2.1,3.3,'S',M('mrg',flat,(.70,.82,.88),.04,.12)); clock_S(W,Vector((4.45,8.92,8.3)),1.0); pot(11.6,-1.4,0,1.2,5,'#3F8F88','big')
    [frame(X1-.05,y,z,w,h,im,'W','#8A5A30') for y,z,w,h,im in((-2.2,8.2,2.2,2.8,art(2)),(-11.,8.2,2.4,1.9,art(1)))]
    rug(0,2.0,8.4,9.0,'#2F6F7A','#F2DDAE','#C8503C'); box('mat',(4.4,2.0,.12),pt('#7A5A38',.8,.98,3.),(0,7.5,.12),bev=.04); tube('lch',[(0,-1,13),(0,-1,11.2)],.04,w1); revolve('lcs',[(1.5,0),(.5,1.2),(.45,1.2),(1.4,0)],pt('#C8503C',.9,.6),None,36).location=(0,-1,10.1); sphere('lcb',.42,M('fybulb',flat,(1.,.78,.42),.3,6.),None,(0,-1,10.3),seg=18)
    _sky_out(W,dict(day=(town_img(seed=44),1.2,(0,0)),lamp=(town_img(True,((14,18,52),(48,44,96)),44),.9,(0,0)),night=(town_img(True,((10,14,44),(34,34,84)),44),.7,(0,0)),storm=(town_img(True,((16,20,40),(40,46,74)),45),.55,(0,0))))
    _lamp(W,'sun','SUN',(0,0,30),Vector((.30,-.72,-.52)).to_track_quat('-Z','Y').to_euler(),6.,(1,.84,.60)); _lamp(W,'hall','POINT',(0,-1.2,9.2),(0,0,0),1500,(1,.76,.44),(.8,)); _lamp(W,'tl','POINT',(-5.1,7.2,5.0),(0,0,0),420,(1,.72,.40),(.4,)); _lamp(W,'fill','AREA',(0,-4,12.5),(0,0,0),900,(1,.92,.82),(20,14)); _lamp(W,'win','AREA',(0,8.4,7),(math.pi/2,0,0),420,(.92,.95,1.),(6,8)); return _finish(W,(.80,.82,.95),.34)
def l_foyer(W,m):
    k={'day':'day','lamp':'lamp','night':'night','storm':'storm'}.get(m,'day'); _pick(W,k); d=k=='day'; em=lambda e:D.materials['fybulb'].node_tree.nodes['Principled BSDF'].inputs.__getitem__('Emission Strength').__setattr__('default_value',e)
    _set(W,'sun',6. if d else .9 if k=='night' else 0,(1,.84,.60) if d else (.46,.60,1.)); _set(W,'hall',500 if d else 1700 if k=='lamp' else 1050 if k=='storm' else 0); _set(W,'tl',0 if d else 520 if k!='night' else 120); _set(W,'fill',1000 if d else 330 if k=='lamp' else 210 if k=='storm' else 190,(1,.92,.82) if d else (1,.80,.58) if k=='lamp' else (.52,.62,1.)); _set(W,'win',480 if d else 170,(.92,.95,1.) if d else (.45,.58,1.)); _bg(W,(.80,.82,.95) if d else (.34,.40,.74),.34 if d else .28); em(6. if k in('lamp','storm') else 1.)
# ================================================================ 2. the river, the bridge, the mill
ML=(20.,31.); BR=-15.
def rvz(x,y,fl_=False):
    """the ground: path at the south, the bed of the river between y=11 and y=52, an island under the mill, hills behind"""
    bed=smooth_(9.5,14.,y+.8*S_(x*.12))*(1-smooth_(49,55,y+1.2*S_(x*.09))); z=-3.6*bed+smooth_(56,110,y)*11*(.7+.3*S_(x*.05))+smooth_(-20,-60,y)*5
    d=math.hypot((x-ML[0])/11.5,(y-ML[1])/8.5); z+=(-.2-z)*(1-smooth_(.72,1.15,d)) if d<1.15 else 0; return z+.20*nz2(x*.8,y*.8)*(0 if -5.4<y<4.6 else 1)
S_=math.sin
def mill(fl_=False):
    """stone below, dark planks above, a wheel, a round window high up. The way in looks to the south"""
    x,y=ML; st=slabs('mls','#8F877C','#A9A195',1.0,1.9); wdk=[wd('#5A3A24','#7E5436','Z'),wd('#4E321E','#6E4A30','Z')]; tr=worn('mltr','#D8CBB0','#6A5238',.6,1.4,.7); rf=slabs('mlr','#7A4436','#96584A',.8,1.3); e=empty('mil'); e.location=(x,y,0); e.rotation_euler=(0,.045 if fl_ else 0,0)
    box('ml1',(15,11,7.6),st,(0,0,2.6),e,.12); [box('ml2',(1.52,.3,9.4),wdk[i%2],(-7.0+i*1.55,-5.55,11.0),e,.03) for i in range(10)]; [box('ml2',(.3,1.5,9.4),wdk[(i+q)%2],(q*7.6,-4.8+i*1.55,11.0),e,.03) for i in range(8) for q in(0,1)]; [box('ml2',(.3,1.5,9.4),wdk[i%2],(-7.6,-4.8+i*1.55,11.0),e,.03) for i in range(8)]; box('ml3',(14.6,10.6,9.2),pt('#3E2818'),(0,0,10.9),e,0)
    mesh('mlg',[(-7.6,-5.7,15.6),(7.6,-5.7,15.6),(0,-5.7,22.4),(-7.6,5.6,15.6),(7.6,5.6,15.6),(0,5.6,22.4)],[(0,1,2),(4,3,5)],wdk[0],e,False); [box('mlgp',(.18,.2,L),wdk[1],(X_,-5.8,15.6+L/2),e,.02) for X_,L in((-4.6,2.6),(-3.1,3.9),(-1.55,5.2),(0,6.4),(1.55,5.2),(3.1,3.9),(4.6,2.6))]
    for q in(-1,1): mesh('mlrf',[(q*8.8,-7.0,14.5),(q*8.8,7.0,14.5),(0,7.0,22.9),(0,-7.0,22.9),(q*8.8,-7.0,14.0),(q*8.8,7.0,14.0),(0,7.0,22.3),(0,-7.0,22.3)],[(0,1,2,3),(4,7,6,5),(0,3,7,4),(0,4,5,1)],rf,e,False)
    lit=M('mllit',flat,(1.,.70,.32),.4,1.4 if fl_ else .15); a=np.linspace(0,TAU_,25)
    tube('mlw',[(1.35*math.cos(t),-6.0,18.3+1.35*math.sin(t)) for t in a[:-1]],.22,tr,e,True); mesh('mlwq',[(0,-5.92,18.3)]+[(1.3*math.cos(t),-5.92,18.3+1.3*math.sin(t)) for t in a],[(0,i,i+1) for i in range(1,25)],lit,e,False); [box('mlwm',s_,tr,(0,-6.0,18.3),e,.02) for s_ in((2.7,.12,.14),(.14,.12,2.7))]
    for wx,wz in((-4.4,11.4),(4.4,11.4)): box('mw',(3.0,.3,3.2),tr,(wx,-5.75,wz),e,.06); box('mwg',(2.4,.32,2.6),fl('#2A3440',.2),(wx,-5.78,wz),e,.02); [box('mwm',s_,tr,(wx,-5.95,wz),e,.02) for s_ in((2.4,.1,.13),(.13,.1,2.6))]
    box('mdf',(4.6,.4,6.6),tr,(-1.6,-5.62,3.2),e,.08); box('mdi',(3.6,.5,5.8),fl('#1A1420',.9),(-1.6,-5.66,2.9),e,0); [box('mst',(4.6,1.0,.5),st,(-1.6,-6.2-i*.9,-.1-i*.45),e,.06) for i in range(4)]
    # the wheel on the west side
    wm=wd('#5E4028','#86603E'); c=(-9.4,0,2.8); R=5.6
    for q in(-.9,.9): tube('whr',[(c[0]+q,R*math.cos(t),c[2]+R*math.sin(t)) for t in a[:-1]],.30,wm,e,True); tube('whr2',[(c[0]+q,R*.82*math.cos(t),c[2]+R*.82*math.sin(t)) for t in a[:-1]],.20,wm,e,True); [tube('whs',[(c[0]+q,0,c[2]),(c[0]+q,R*math.cos(t),c[2]+R*math.sin(t))],.17,wm,e) for t in np.arange(8)*TAU_/8]
    for t in np.arange(16)*TAU_/16: o=box('whp',(2.1,.16,1.5),wm,(c[0],(R-.45)*math.cos(t),c[2]+(R-.45)*math.sin(t)),e,.03); o.rotation_euler=(t+math.pi/2,0,0)
    tube('wax',[(c[0]-1.4,0,c[2]),(-7,0,c[2])],.45,wm,e); box('hst',(.5,2.6,.5),wm,(0,-6.8,20.6),e,.05); tube('hsr',[(0,-7.8,20.4),(0,-7.8,14.6)],.07,fl('#C9A66B',.9),e); return e
TAU_=math.pi*2
def _river(fl_=False,ml=True):
    W={}; r=random.Random(12); G=M('rvg',paint,hx('#4F8A3A' if not fl_ else '#3F6E3A'),hx('#8CC656' if not fl_ else '#5E8E48'),.95,.22); field('rvgr',lambda x,y:rvz(x,y,fl_),-120,120,-60,130,150,120,G)
    pv=rocky('rvp','#B89A70','#CDB088','#DCC49C',.5,.95,.35); box('pth',(240,7.4,.16),pv,(0,-.6,.02),bev=0); [sphere('pst',1,rocky('pst','#8E8678','#A8A092','#C0B8A8',1.2),None,(x,q*4.0-.6+r.uniform(-.3,.3),.1),(r.uniform(.4,.8),r.uniform(.35,.6),.30),10) for x in np.arange(-60,60,2.3) for q in(-1,1)]
    tufts('rvt',lambda x,y:rvz(x,y),(-46,50,4.2,11.5),4200,M('rvt1',paint,hx('#4F9A3A'),hx('#A2D860'),.8,1.),(.35,1.1),4,lambda x,y:True); tufts('rvt2',lambda x,y:rvz(x,y),(-46,50,-19,-5.2),4600,M('rvt1',paint,hx('#4F9A3A'),hx('#A2D860'),.8,1.),(.25,.7),6,lambda x,y:True)
    rk=rocky('rvr','#6E6A66','#8C8880','#A8A49A',.5,.9,.7); [sphere('rvs',1,rk,None,(x,y,-1.9+z),(a,b,c),14) for x,y,z,a,b,c in [(r.uniform(-60,60),r.choice((r.uniform(12.5,15.5),r.uniform(48,52))),r.uniform(0,.8),r.uniform(.8,2.2),r.uniform(.7,1.6),r.uniform(.6,1.2)) for _ in range(46)]]
    for i in range(16): x=r.uniform(-50,50); y=11.6+r.uniform(-.6,.6); [tube('red',[(x+q*.25,y,-1.6),(x+q*.25+r.uniform(-.4,.4),y,1.9+r.random())],.05,fl('#6E8E3A',.8)) or tube('rdh',[(x+q*.25,y,1.7),(x+q*.25,y,2.5)],.15,fl('#7A4A2A',.9)) for q in range(4) if not(-22<x<-8)]
    # the bridge: three stone arches; in the flood the middle is gone
    st=slabs('brs','#A09684','#B9AF9C',1.0,2.0); W_=7.4; n=46; ys=np.linspace(9.6,55,n); top=lambda y:1.2+2.6*math.sin(math.pi*(y-9.6)/45.4); und=lambda y:max(-4.,-3.6+6.2*max(0,1-(((y-9.6)%15.13-7.56)/6.0)**2)**.5)
    keep=lambda y:not fl_ or y<18.5 or y>45
    for i in range(n-1):
        a,b=ys[i],ys[i+1]
        if not(keep(a) and keep(b)): continue
        V=[(BR+q*W_/2,y,z) for y,z in((a,top(a)),(b,top(b)),(b,min(und(b),top(b)-.7)),(a,min(und(a),top(a)-.7))) for q in(-1,1)]; mesh('brb',V,[(0,1,3,2),(2,3,5,4),(4,5,7,6),(6,7,1,0),(0,2,4,6),(1,7,5,3)],st,None,False)
        for q in(-1,1): box('brp',(.7,b-a+.06,1.9),st,(BR+q*(W_/2-.35),(a+b)/2,(top(a)+top(b))/2+.95),bev=.03); box('brc',(1.0,b-a+.06,.3),slabs('brcs','#BDB4A2','#CFC7B6',2.,2.),(BR+q*(W_/2-.35),(a+b)/2,(top(a)+top(b))/2+1.98),bev=.03)
    if fl_: [box('brk',(r.uniform(1,2.2),r.uniform(1,2),r.uniform(.8,1.4)),st,(BR+r.uniform(-4,4),y,r.uniform(-.4,.6)),bev=.12).__setattr__('rotation_euler',(r.random(),r.random(),r.random())) for y in(19.5,20.6,22.,43.,44.3,25)]
    ml and mill(fl_); [treer(x,y,rvz(x,y)-.2,s,int(abs(x)+y),0) for x,y,s in((-34,8.4,1.25),(38,7.8,1.15),(-44,-14,1.35),(48,-16,1.3),(11.5,30.6,.62))]; [treeb(x,y,s,int(abs(x*3)+y),rvz(x,y)-.2) for x,y,s in((-70,64,1.7),(-48,72,1.9),(-26,62,1.5),(-2,74,1.8),(16,66,1.4),(40,70,1.9),(64,62,1.6),(84,72,1.9),(-92,70,1.8),(-60,-36,1.7),(-24,-42,1.8),(14,-40,1.6),(52,-42,1.9),(84,-34,1.6),(-88,-30,1.6))]
    # a bench, a lamp, a fence for the cows, bales, houses of the town far away
    bn=wd('#8A5A30','#B07A45'); [box('bch',(6,.5,.16),bn,(5.5,5.6+i*.6,2.45),bev=.04) for i in range(3)]; [box('bcb',(6,.16,.5),bn,(5.5,7.35,3.2+i*.72),bev=.04) for i in range(2)]; [box('bcl',(.22,1.9,2.4),fl('#2F4A4A',.45),(5.5+q*2.6,6.2,1.2),bev=.04) for q in(-1,1)]; streetlamp(-5.5,5.8,.86,fl_,-1)
    fw=wd('#6E4A2C','#94683E'); [box('fnp',(.45,.45,3.4),fw,(x,-6.2,1.6),bev=.06) for x in np.arange(-58,60,5.2) if not 8<x<16]; [box('fnr',(5.3,.18,.42),fw,(x+2.6,-6.2,z),bev=.03) for x in np.arange(-58,56,5.2) if not 6<x+2.6<16 for z in(1.4,2.7)]
    for x,y in((-20,-15),(24,-17),(29.5,-15.6)): o=revolve('bal',[(.001,-1.3),(1.9,-1.3),(2.0,-1.1),(2.0,1.1),(1.9,1.3),(.001,1.3)],rocky('strw','#C49A48','#DDB860','#F0D488',1.4,.95,.6),None,36); o.location=(x,y,2.0+rvz(x,y)); o.rotation_euler=(math.pi/2,0,.4)
    [facade(x,96+abs(x)*.1,12,h,c,'S',seed=int(abs(x))+3,night=fl_,z0=8) for x,h,c in((-66,15,'#E2B890'),(-52,19,'#C8D4DC'),(-38,14,'#E8D0A0'),(-24,20,'#D8A89A'),(-8,16,'#CFE0C8'),(8,18,'#E8C8A0'),(46,17,'#D8C8D8'),(60,14,'#E8D8B8'))]; box('chs',(7,7,30),pt('#D8CCB8'),(28,104,22),bev=.1); mesh('chr',[(24,100,37),(32,100,37),(32,108,37),(24,108,37),(28,104,52)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pt('#7A4436'),None,False)
    sk=dict(day=skydome('rvd',[(0,(74,156,236)),(1,(206,232,248))],1.1,(253,253,255),5,R=200,z1=130),gold=skydome('rvgld',[(0,(96,124,206)),(.55,(250,186,130)),(1,(255,214,150))],1.0,(255,224,190),8,R=200,z1=130)) if not fl_ else dict(storm=skydome('rvst',[(0,(20,26,52)),(.6,(44,54,88)),(1,(84,98,132))],.9,(58,66,98),9,R=200,z1=130))
    W['skies']=sk; sun(W,(-.52,.46,-.58),5.4 if not fl_ else .9,(1,.88,.68) if not fl_ else (.56,.68,1.)); fl_ and [_lamp(W,'lpr','POINT',(-5.5,3.8,10.2),(0,0,0),2600,(1.,.68,.34),(.5,)),_lamp(W,'mls','AREA',(8,8,26),(math.radians(38),0,-.3),2600,(.50,.64,1.),(24,10))]
    W['sea']=dict(z=-1.25,amp=.10,deep='#2C7F96',top='#6CC6C8',sky='#CFEAF2',foam=.35,gold=dict(deep='#3E6E8E',top='#E0A878',sky='#FFDDB0')) if not fl_ else dict(z=1.05,amp=.62,deep='#16283E',top='#3E5E7A',sky='#7E94B4',foam=1.); return _finish(W,(.62,.74,.95) if not fl_ else (.30,.38,.62),.95 if not fl_ else .62)
def river(): return _river(False)
def flood(): return _river(True)
def floodx(): return _river(True,False)
def l_river(W,m): g=m=='gold'; _pick(W,'gold' if g else 'day'); _set(W,'sun',4.8 if g else 5.6,(1,.64,.38) if g else (1,.90,.72)); W['sun'].rotation_euler=Vector((-.74,.36,-.32) if g else (-.52,.46,-.58)).to_track_quat('-Z','Y').to_euler(); _bg(W,(.72,.64,.86) if g else (.62,.74,.95),.75 if g else .95)
def l_flood(W,m): _pick(W,'storm')
# ================================================================ 3. under the roof of the mill
def loft():
    W={}; r=random.Random(4); w1=wd('#5A3A24','#7E5436'); w2=wd('#6E4A2E','#94683F'); X=12.; box('lfl',(26,24,.3),parquet('lff','#6A452A','#8A6040',1.3,7.,.6),(0,-1,-.15),bev=0)
    for q in(-1,1):
        for i in range(9): z0=2.4+i*1.35; x0=X-(z0-2.4)*.92; o=box('lrf',(.25,24,1.95),[w1,w2][i%2],(q*x0,-1,z0+.6),bev=.03); o.rotation_euler=(0,-q*.745,0)
        box('lsw',(.3,24,2.6),w1,(q*X,-1,1.2),bev=0); [tube('lrb',[(q*(X-.3),y,2.2),(q*.4,y,14.6)],.34,w2) for y in(-9,-3.4,2.2,7.6)]
    [box('lgw',(1.55,.3,16),[w1,w2][i%2],(-11.6+i*1.55,9.2,7.5),bev=.03) for i in range(16) if not 6.6<i<8.4]; [box('lgw',(1.7,.3,z1-z0),w1,(x,9.2,(z0+z1)/2),bev=.03) for x in(-.75,.80) for z0,z1 in((-.5,5.3),(8.9,15.5))]
    a=np.linspace(0,TAU_,29); sq=lambda t:(lambda c,s:(2.6*c/max(abs(c),abs(s)),2.4*s/max(abs(c),abs(s))))(math.cos(t),math.sin(t)); mesh('lwd',[p for t in a for p in((1.75*math.cos(t),9.0,7.1+1.75*math.sin(t)),(sq(t)[0],9.0,7.1+sq(t)[1]))],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(28)],w2,None,False); tr=worn('lftr','#C9B790','#6A5238',.6,1.4); tube('lwr',[(1.85*math.cos(t),8.95,7.1+1.85*math.sin(t)) for t in a[:-1]],.30,tr,None,True); [box('lwm',s_,tr,(0,8.95,7.1),bev=.03) for s_ in((3.6,.16,.18),(.18,.16,3.6))]
    [box('lbm',(23,.7,.8),w2,(0,y,10.6),bev=.08) for y in(-3.4,5.2)]; [tube('lps',[(x,y,0),(x,y,10.4)],.42,w2) for x in(-6.2,6.2) for y in(5.2,)]; [tube('lbr',[(q*6.2,5.2,7.4),(q*3.8,5.2,10.3)],.22,w2) for q in(-1,1)]
    sm=rocky('strw','#C49A48','#DDB860','#F0D488',1.4,.95,.6); [box('blh',(4.2,2.3,2.0),sm,(x,y,z),bev=.18).__setattr__('rotation_euler',(0,0,a_)) for x,y,z,a_ in((-9,6.4,1.0,.1),(-9.2,3.8,1.0,-.15),(-8.8,5.2,3.0,.2),(9,6.6,1.0,.0),(8.6,6.0,3.0,.25),(9.4,-6,1.0,1.5))]
    # the nest
    st=[fl(c,.9) for c in('#E6C468','#D2A848','#F2DC90')]
    for i in range(620): t,q=r.uniform(0,TAU_),r.uniform(0,1)**.6*5.0; x,y=q*math.cos(t),2.6+q*.72*math.sin(t); b=r.uniform(0,TAU_); l=r.uniform(.5,1.1); z=.10+.55*math.exp(-((q-3.6)/1.0)**2)*r.random()+.12*r.random(); tube('stk',[(x,y,z),(x+l*math.cos(b),y+l*math.sin(b),z+r.uniform(-.06,.18))],.035,st[i%3]) if i<430 else None
    sphere('nst',1,sm,None,(0,2.6,-.12),(4.9,3.6,.40),30)
    tube('lch',[(-3.4,-.2,10.4),(-3.4,-.2,7.6)],.05,fl('#2A2430')); revolve('lnt',[(.001,0),(.5,0),(.5,.15),(.42,.2),(.42,1.0),(.2,1.3),(.001,1.35)],M('lfln',flat,(1.,.68,.30),.3,5.),None,24).location=(-3.4,-.2,6.3); [revolve('lnf',[(.55,z),(.55,z+.12),(.40,z+.12),(.40,z)],fl('#3A2A24',.4),None,24).__setattr__('location',(-3.4,-.2,6.3)) for z in(0,1.0)]
    crate(6.8,.2,0,.4,2.6,1.9,1.6); barrel(-7.6,-1.2,0,1.3); [box('sck',(1.5,1.1,2.0),pt('#D8C49A',.86,.95),(x,y,1.0),bev=.4) for x,y in((9.6,2.4),(8.2,3.2))]; rope([(6.2,5.0,9.6),(6.2,4.6,3.2)],.10)
    box('ldh',(3.6,3.6,.05),fl('#140E14',1.),(-7.2,-6.2,.04),bev=0); [tube('ldr',[(-7.2+q*.9,-6.8,-.4),(-7.2+q*.9,-7.8,5.6)],.16,w2) for q in(-1,1)]; [tube('ldg',[(-8.1,-6.95-i*.16,.6+i*.95),(-6.3,-6.95-i*.16,.6+i*.95)],.11,w2) for i in range(5)]
    _sky_out(W,dict(storm=(town_img(True,((30,40,74),(62,76,116)),52),1.2,(0,0)))); _lamp(W,'lan','POINT',(-3.4,-1.0,6.4),(0,0,0),1500,(1.,.66,.32),(.5,)); _lamp(W,'moon','AREA',(0,7.4,7.4),(math.radians(68),0,0),150,(.52,.68,1.),(4,4)); _lamp(W,'fill','AREA',(0,-5,12.),(0,0,0),260,(.70,.72,1.),(14,14)); return _finish(W,(.36,.40,.66),.30)
def l_loft(W,m): _pick(W,'storm')
# ================================================================ 4. the zoo
def zoo():
    W={}; r=random.Random(8); ground('zg','#6FAE4A','#8CC45E',220,140,0,20,-.12,.14); box('zp',(120,15,.16),parquet('zpv','#D9BE94','#C9AC80',2.0,2.8,.85),(0,-4,.0),bev=0); box('zp',(14,60,.17),parquet('zpv','#D9BE94','#C9AC80',2.0,2.8,.85),(0,-36,.0),bev=0)
    # west: the penguins' rocks and pool behind a low glass wall
    ic=rocky('zic','#A9BCCB','#C8D8E4','#EAF3F8',.35,.8,.5); [sphere('zr',1,ic,None,(x,y,z),(a,b,c),22) for x,y,z,a,b,c in((-28,23,1.5,9,5,5.5),(-17,25,1,8,5,4.4),(-36,20,0,6,6,4.0),(-9,23,0,4.5,5,3.2),(-22,17.5,-.4,8,3.6,1.7),(-31,14.5,-.5,5,3,1.5))]; box('zpl',(34,11,.3),fl('#4FB2CE',.08,spec=.6),(-20,8.4,.10),bev=0); box('zpe',(36,.8,1.5),slabs('zst','#A8A298','#BDB7AC',1.2,2.),(-20,3.9,.75),bev=.08); [box('zps',(.8,11,1.5),slabs('zst','#A8A298','#BDB7AC',1.2,2.),(x,9.0,.75),bev=.08) for x in(-37.6,-2.4)]
    gl=M('zgl',flat,(.74,.90,.95),.05); [box('zgp',(.24,.3,5.2),fl('#C8D0D8',.3,spec=.6),(x,3.9,2.9),bev=.03) for x in np.arange(-38,-1.9,6)]; box('zgr',(36,.3,.24),fl('#C8D0D8',.3,spec=.6),(-20,3.9,5.5),bev=.03)
    # east: the camel yard
    sd=rocky('zsd','#D9A860','#E8BE78','#F2D298',.3,.95,.3); box('zsy',(36,22,.2),sd,(22,16.4,.04),bev=0); [sphere('zrk',1,rocky('zrr','#B8895A','#CDA070','#DFB888',.3,.9,.6),None,(x,y,0),(a,b,c),20) for x,y,a,b,c in((36,24,6,4,7),(29,27,7,4,5),(10,27,5,3,4),(20,28.5,6,3,6))]; fw=wd('#6E4A2C','#94683E'); [box('zfp',(.5,.5,4.0),fw,(x,5.2,2.0),bev=.08) for x in np.arange(4.4,41,5.2)]; [tube('zfr',[(4.4,5.2,z),(40.8,5.2,z)],.18,fw) for z in(1.3,2.6,3.7)]
    from farland import palm; [palm(x,y,0,h,.15,i) for i,(x,y,h) in enumerate(((8.4,21,14),(39,17,12)))]; box('trg',(4,1.6,1.2),wd('#7A5230','#A87A4C'),(27,8.6,.9),bev=.08)
    for x,t,c in((-20,'PENGUINS',(47,111,160)),(24,'CAMELS',(201,120,50))): [box('sgp',(.35,.35,5.2),fw,(x+q*2.2,2.6 if x<0 else 3.8,2.6),bev=.05) for q in(-1,1)]; box('sgb',(6.4,.3,1.7),fw,(x,2.5 if x<0 else 3.7,5.4),bev=.1); face_quad('zs'+t,(x,2.30 if x<0 else 3.5,5.4),6.0,1.35,'S',board(t,6.0,1.35,c,(255,250,236),'kalam-latin-700',.55))
    # behind the visitors: the gate, a kiosk, benches
    for q in(-1,1): box('zgt',(2.4,2.4,12),slabs('zst','#A8A298','#BDB7AC',1.2,2.),(q*7.5,-30,6),bev=.1)
    box('zgb',(18,1.0,3.0),wd('#2F6F5A','#3F8A70'),(0,-30,12.8),bev=.15); face_quad('zgs',(0,-29.4,12.8),16,2.4,'N',board('ZOO',16,2.4,(47,111,90),(255,240,200),'kalam-latin-700',.6)); [box('zfn',(56,1.0,4.6),pt('#5E9A44',.75,.95,2.),(q*37,-30,2.3),bev=.3) for q in(-1,1)]
    box('ksk',(9,6,7.5),worn('kskw','#F2D9A0','#B8925A',.4,1.,.7),(-24,-19,3.75),bev=.1); [box('kra',(1.0,8,.25),pt('#D9483A' if i%2 else '#F6EFE0',.9),(-28.4+i*1.0,-18.2,8.0),bev=.03) for i in range(10)]; face_quad('ksf',(-24,-15.95,4.8),6.2,3.2,'N',fl('#3A2A2A',.8)); box('kct',(7,1.4,.3),fw,(-24,-15.4,3.1),bev=.06); face_quad('kss',(-24,-15.93,7.0),5.4,1.0,'N',board('ICE CREAM',5.4,1.0,(217,86,138),(255,250,236),'kalam-latin-700',.62))
    [treeb(x,y,s,int(abs(x*2)+y)) for x,y,s in((-52,14,1.6),(-46,32,1.8),(-20,38,1.7),(2,33,1.6),(16,42,1.8),(48,32,1.8),(56,12,1.6),(-44,-16,1.4),(22,-22,1.4),(40,-18,1.6),(-62,-8,1.6),(64,-10,1.7),(-14,-44,1.5),(16,-46,1.5))]; [streetlamp(x,-12.4,.8,face=1) for x in(-34,-11,12,34)]
    W['skies']=dict(day=skydome('zsk',[(0,(74,156,236)),(1,(206,232,248))],1.1,(253,253,255),12)); sun(W,(-.40,.56,-.62),5.5,(1,.90,.72)); return _finish(W,(.62,.74,.95),.95)
def l_zoo(W,m): _pick(W,'day')
# ================================================================ 5. the market street at night
def townn():
    old={n:getattr(land,n) for n in('facade','shopf','streetlamp')}; land.facade=lambda *a,**k:old['facade'](*a,**{**k,'night':True}); land.shopf=lambda *a,**k:old['shopf'](*a,**{**k,'night':False}); land.streetlamp=lambda x,y,s=1,on=False,face=-1:old['streetlamp'](x,y,s,True,face)
    try: W=land.town()
    finally: [setattr(land,n,f) for n,f in old.items()]
    n0=set(D.objects); W['skies'].update(night=skydome('tnn',[(0,(10,14,48)),(.6,(24,34,92)),(1,(64,72,140))],1.0,None,14,stars=True),storm=skydome('tns',[(0,(18,22,44)),(1,(58,68,98))],.8,(46,54,80),15)); 
    for i,(x,y) in enumerate(((-26,7.8),(8,7.8),(-20,-8.2),(28,-8.2),(40,7.8))): _lamp(W,'nl%d'%i,'POINT',(x,y,11.0),(0,0,0),2300,(1.,.66,.32),(.5,))
    W['world_objs']+=[o for o in D.objects if o not in n0 and o.type in('MESH','CURVE')]; l_townn(W,'night'); return W
def l_townn(W,m):
    s=m=='storm'; _pick(W,'storm' if s else 'night'); _set(W,'sun',.7 if s else 1.25,(.50,.64,1.)); W['sun'].rotation_euler=Vector((-.46,.50,-.62)).to_track_quat('-Z','Y').to_euler(); _bg(W,(.28,.36,.62) if s else (.24,.32,.72),.60); D.materials['asph'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.10 if s else .7
_add('foyer',foyer,l_foyer); _add('river',river,l_river,-.05,1); _add('flood',flood,l_flood,.10,1); _add('floodx',floodx,l_flood,.10,1); _add('loft',loft,l_loft); _add('zoo',zoo,l_zoo,-.05,1); _add('townn',townn,l_townn,.10,1,(-.35,-.30,.70))
