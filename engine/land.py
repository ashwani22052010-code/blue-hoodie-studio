"""The places of the film 'touch', free for every later film. Facts for the director stand in PLACE at the end."""
from kitbox import *
from sets import _lamp,_finish
def _sky_out(W,imgs):
    W['skies']={}
    for k,(im,e,c) in imgs.items(): W['skies'][k]=outside('sk_'+k,im,e,c=c)
def _pick(W,k):
    for n,O in W.get('skies',{}).items():
        for o in O: o.hide_render=n!=k
def _set(W,n,e,c=None):
    if n in W:
        W[n].data.energy=e
        if c: W[n].data.color=c
def _bg(W,c,s): W['bg'].inputs[0].default_value=(*c,1); W['bg'].inputs[1].default_value=s
# ================================================================ home: kitchen on the left, living room on the right
def home():
    W={}; X0,X1,Y0,Y1,H=-20,20,-16,12,14.5; fo=parquet('hfl','#B98350','#CC9A64',.9,4.2,.28)
    room(X0,X1,Y0,Y1,H,'#E9C98C','#4F8F86',4.6,fo,[('N',-13.4,6.4,5.6,11.2,'win','#E8734A'),('N',9.5,7.2,4.4,11.4,'win','#C8503C'),('W',-1,7,4.6,11.4,'win','#E8734A'),('E',-8.5,4.8,0,10.4,'door',None),('S',-6,5,0,10.4,'arch',None),('S',10,8,4.6,11.4,'win','#C8503C')])
    box('kfl',(15,17,.05),checker('kfc','#F1E6CF','#7FB3A4',2.),(-12.6,3.4,.02),bev=0); w1=wd('#7A4A26','#9C6638'); w2=wd('#A8693A','#C88A54'); tp=pt('#F2EBDC',.94,.3); gr=pt('#5FA08F',.86,.45)
    # kitchen: counter under the window, stove, fridge, shelves
    box('kc',(11,2.6,3.9),gr,(-13.4,10.6,1.95),bev=.06); box('kt',(11.3,2.9,.26),tp,(-13.4,10.5,4.03),bev=.05); [box('kd',(2.0,.12,3.2),pt('#6FB09E',.9,.45),(-18+i*2.3,9.24,1.95),bev=.06) for i in range(5)]; [sphere('kn',.12,fl('#E0B050',.3,spec=.8),None,(-17.3+i*2.3,9.12,2.7),seg=10) for i in range(5)]
    box('tiles',(11.5,.10,1.6),checker('ktl','#F4EFE2','#E0B98A',.8),(-13.4,11.93,4.85),bev=0); box('snk',(2.6,1.5,.10),fl('#B8BEC8',.25,spec=.7),(-13.4,10.4,4.16),bev=.03); tube('tap',[(-13.4,11.4,4.1),(-13.4,11.4,5.6),(-13.4,10.6,5.7),(-13.4,10.5,5.2)],.09,fl('#C9CED8',.2,spec=.8))
    box('stv',(2.6,2.6,.16),fl('#2A2A32',.35),(-9.4,10.5,4.22),bev=.04); [revolve('brn',[(.3,0),(.42,0),(.42,.1),(.3,.1)],fl('#55565E',.4),None,20).__setattr__('location',(-9.4+q*.62,10.4,4.32)) for q in(-1,1)]
    e=empty('ket'); e.location=(-8.8,10.4,4.42); kt=pt('#D9483A',.85,.25); revolve('kb',[(.001,0),(.62,0),(.74,.35),(.62,.85),(.3,1.05),(.08,1.12),(.001,1.2)],kt,e,28); tube('sp',[(.6,0,.35),(.95,0,.6),(1.1,0,.95)],[.12,.09,.07],kt,e); tube('hh',[(-.45,0,.9),(0,0,1.6),(.45,0,.9)],.05,fl('#2A2A32',.4),e)
    box('frg',(3.2,2.8,9.2),pt('#E8EEF0',.94,.3),(-5.2,10.5,4.6),bev=.22); box('frl',(3.0,.1,.08),fl('#9AA6AC'),(-5.2,9.06,5.8),bev=0); [tube('frh',[(-6.4,8.98,z),(-6.4,8.85,z+.5),(-6.4,8.85,z+1.3),(-6.4,8.98,z+1.8)],.07,fl('#9AA6AC',.3)) for z in(3.4,6.3)]
    for i,(x,z,c) in enumerate(((-5.6,7.6,'#F2B23C'),(-4.6,7.2,'#E2705A'),(-5.0,6.5,'#7FB0D9'),(-4.4,8.2,'#F4F0E4'))): box('mag',(.62,.04,.7),fl(c),(x,9.05,z),bev=.01).rotation_euler=(0,.12*(i-1.5),0)
    for z in(8.0,10.0): shelf(-18.0,11.3,z,3.4); 
    for i in range(6): revolve('jar',[(.001,0),(.34,0),(.36,.95),(.26,1.05),(.28,1.3),(.001,1.32)],fl(('#D9743A','#7A4A26','#E8D9A8','#B8443C','#6FAE4A','#E2A83A')[i],.35),None,20).location=(-19.1+(i%3)*.95,11.2,8.1+(i//3)*2)
    shelf(-8.9,11.3,8.6,3.6); [revolve('pl',[(.001,0),(.5,.02),(.56,.1),(.001,.1)],fl('#F4F6FA'),None,20).__setattr__('location',(-9.9,11.1,8.7+.09*i)) for i in range(5)]; [revolve('mug',[(.001,0),(.24,0),(.27,.55),(.22,.55),(.20,.08),(.001,.06)],fl(c,.35),None,18).__setattr__('location',(-8.9+i*.65,11.1,8.7)) for i,c in enumerate(('#E2705A','#F2B23C','#5FA08F'))]
    tube('rl',[(-10.6,11.75,7.6),(-7.2,11.75,7.6)],.06,fl('#C9CED8',.3)); [(tube('lh',[(-10.2+i*.8,11.7,7.6),(-10.2+i*.8,11.65,6.4)],.05,fl('#C9CED8',.3)),sphere('ld',.26,fl('#C9CED8',.3),None,(-10.2+i*.8,11.6,6.2),(1,.4,1.2),12)) for i in range(4)]
    table(-11,1.2,6.4,4.0,3.9,w1,pt('#F6F0E2',.96,.85)); [box('chk',(6.92,.42,.02),fl('#E2705A',.9),(-11,1.2+q*1.1,3.99),bev=0) for q in(-1.4,-.5,.5,1.4)]; [chair(-13+q*4,-1.6,math.pi,w2,2.4,cu=pt('#E8A24A')) for q in(0,1)]; [chair(-13+q*4,4.0,0,w2,2.4,cu=pt('#E8A24A')) for q in(0,1)]
    revolve('frb',[(.001,0),(.4,0),(.95,.5),(1.0,.55),(.9,.5),(.4,.1),(.001,.08)],pt('#3F86C4',.85,.3),None,28).location=(-11,2.1,3.98); [sphere('fr',.27,fl(c,.4),None,(-11+x,2.1+y,4.5+z),seg=14) for x,y,z,c in((-.3,0,0,'#D9483A'),(.3,.1,0,'#F2B23C'),(0,-.3,.05,'#7FB04A'),(.05,.2,.25,'#F0803C'))]
    tube('pn',[(-11,1.2,H),(-11,1.2,10.6)],.05,fl('#3A2A1E')); revolve('pnl',[(1.5,0),(.4,1.0),(.3,1.0),(1.42,0)],pt('#D9743A',.85,.5),None,36).location=(-11,1.2,9.6); bl=M('pbulb',flat,(1,.86,.6),.5,2.); W['bulbs']=bl; sphere('pbl',.42,bl,None,(-11,1.2,9.8),seg=16)
    # living room
    rug(9.5,1.6,13,9); sofa(9.5,8.6,0,9.6,'#C8574A','#F0C05A',2.5); table(9.5,2.6,5,2.6,1.9,w1,name='ct'); books(8.3,2.6,1.92,1.0,4,.3,1.4); revolve('vs',[(.001,0),(.3,0),(.45,.5),(.2,1.0),(.28,1.2),(.001,1.1)],pt('#4F8F86',.8,.2),None,24).location=(10.8,2.7,1.9); [sphere('fl',.24,fl(c,.7),None,(10.8+x,2.7+y,3.5+z),seg=10) for x,y,z,c in((0,0,.3,'#F2B23C'),(.3,.1,0,'#E2705A'),(-.3,0,.1,'#F4F0E4'),(.1,-.25,.1,'#E77FB3'))]; [tube('st',[(10.8,2.7,2.9),(10.8+x,2.7,3.5)],.03,fl('#3E8A3A')) for x in(-.25,0,.28)]
    box('tvs',(6.6,2.0,2.2),w1,(9.5,-14.6,1.1),bev=.08); box('tv',(5.8,.35,3.5),fl('#1E1E26',.3),(9.5,-14.9,4.25),bev=.1); face_quad('tvq',(9.5,-14.68,4.25),5.4,3.1,'N',fl('#30405E',.12,.25)); 
    bookcase(17.4,11.1,4.2,9.4,4,3); pot(3.6,10.4,0,1.25,2,'#4F8F86','big'); lampst(15.2,8.2,7.6); W['lsh']=D.materials['lsh0']
    [frame(x,11.95,z,w,h,art(k)) for x,z,w,h,k in((1.5,8.6,2.6,2.0,5),(-1.8,9.2,2.2,1.7,6),(-1.6,6.9,2.0,1.55,4))]; frame(19.95,2.5,8.6,3.8,2.9,art(0),'W'); frame(19.95,-2.0,8.9,2.0,1.6,art(3),'W'); clock_S(W,Vector((17.2,11.9,11.7)),1.05)
    # by the door: hooks, bench, shoes, umbrella stand, the place of father's bag
    box('hk',(.2,4.6,.5),w1,(19.85,-13.6,8.0),bev=.04); [tube('hkk',[(19.8,-15.3+i*1.1,8.0),(19.4,-15.3+i*1.1,7.8),(19.35,-15.3+i*1.1,8.1)],.06,fl('#C9A04A',.3)) for i in range(4)]
    for i,(c,l) in enumerate((('#3C4857',4.4),('#B8443C',3.2),('#5FA08F',3.6))): o=box('ct',(.55,1.35,l),pt(c,.8,.9),(19.35,-15.1+i*1.15,7.9-l/2),bev=.25)
    box('bch',(1.6,4.8,.24),w2,(18.8,-13.4,1.7),bev=.06); [box('bch',(1.3,.24,1.6),w2,(18.8,-13.4+q*2.1,.8),bev=.04) for q in(-1,1)]; [sphere('sho',1,fl(c,.6),None,(18.6+.1*(i%2),-15.2+i*.7,.28),(.62,.25,.26),12) for i,c in enumerate(('#6B3F22','#6B3F22','#3579E6','#3579E6','#D8433E','#D8433E'))]
    dl=box('leaf',(.25,4.5,10.2),wd('#6A3A1E','#8A5030','Z'),(20.15,-8.5,5.1),bev=.06); sphere('dk',.22,fl('#E0B050',.25,spec=.8),None,(19.85,-10.2,5.0),seg=14); box('mat',(3.0,4.4,.1),pt('#7A8F5A',.8,.95),(17.6,-8.5,.08),bev=.03)
    for y in(2.6,-3.4): box('bm',(X1-X0,.6,.7),w1,(0,y,H-.35),bev=.05)
    _sky_out(W,dict(day=(town_img(),1.25,(0,0)),night=(town_img(True,((14,18,52),(48,44,96))),.9,(0,0)),dawn=(town_img(False,((70,78,130),(246,176,140)),8),.55,(0,0))))
    _lamp(W,'sun','SUN',(0,0,30),Vector((.62,-.52,-.56)).to_track_quat('-Z','Y').to_euler(),6.5,(1,.84,.60)); _lamp(W,'w1','AREA',(-13.4,11.6,8.4),(math.pi/2,0,0),420,(.92,.95,1.),(6,5)); _lamp(W,'w2','AREA',(9.5,11.6,8),(math.pi/2,0,0),480,(.92,.95,1.),(7,6)); _lamp(W,'w3','AREA',(-19.6,-1,8),(0,-math.pi/2,0),380,(.92,.95,1.),(6,6)); _lamp(W,'fill','AREA',(-6,-9,14.),(0,0,0),1100,(1,.92,.80),(26,10)); _lamp(W,'fil2','AREA',(8,0,14.),(0,0,0),650,(1,.92,.80),(16,12))
    _lamp(W,'pend','POINT',(-11,1.2,9.4),(0,0,0),0,(1,.74,.42),(.35,)); _lamp(W,'stand','POINT',(15.2,8.2,6.6),(0,0,0),0,(1,.72,.40),(.45,)); return _finish(W,(.80,.86,1.),.30)
def l_home(W,m):
    n=m in('night','sad','lamp'); d=m=='dawn'; _pick(W,'night' if n else 'dawn' if d else 'day'); bl=(.42,.52,1.)
    _set(W,'sun',0 if n else 1.2 if d else 6.5,(1,.66,.50) if d else (1,.84,.60)); [_set(W,k,v*(.30 if n else .35 if d else 1),bl if n else (.62,.62,1.) if d else (.92,.95,1.)) for k,v in(('w1',420),('w2',480),('w3',380))]; _set(W,'fill',210 if n else 170 if d else 1100,bl if n or d else (1,.92,.80)); _set(W,'fil2',150 if n else 110 if d else 650,bl if n or d else (1,.92,.80)); _set(W,'pend',1150 if d or m=='lamp' else 0); _set(W,'stand',900 if n else 0)
    W['bulbs'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=9. if d or m=='lamp' else 1.; W['lsh'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=4. if n else .25; _bg(W,(.30,.36,.75) if n or d else (.80,.86,1.),.22 if n or d else .30)
# ================================================================ the boy's room
def den():
    W={}; X0,X1,Y0,Y1,H=-11,11,-13,10,13.5; room(X0,X1,Y0,Y1,H,'#7FB3B0','#E8D3A8',3.6,parquet('dfl','#A8703F','#BE8652',.8,3.6,.3),[('W',0,7.4,4.2,11.2,'win','#F0A23C'),('E',-7,4.6,0,10.2,'door',None)]); w1=wd('#8A5A30','#B07A45'); w2=wd('#C08A52','#D9A468')
    # bed along the back wall, pillow at the right
    box('bf',(9.6,5.2,1.3),w1,(4.2,6.9,.95),bev=.12); box('bh',(.5,5.4,5.0),w1,(9.2,6.9,2.5),bev=.15); box('bh',(.45,5.4,2.9),w1,(-.8,6.9,1.45),bev=.15); box('mt',(9.0,4.8,.95),pt('#F4F0E6',.95,.9),(4.2,6.9,2.0),bev=.28); o=box('pw',(1.9,3.4,.75),pt('#FBFBFD',.94,.9),(7.7,6.9,2.75),bev=.34)
    W['blanket']=box('bq',(6.0,5.1,.42),pt('#3F6FB5',.82,.95),(1.9,6.85,2.62),bev=.2); [box('bqs',(6.02,.5,.44),pt('#F0B13C',.85,.95),(1.9,5.2+i*1.7,2.63),bev=.18) for i in range(3)]
    table(-6.8,8.2,6.6,2.8,3.9,w2); chair(-6.8,5.6,math.pi,w1,2.4,cu=pt('#D9483A')); tlamp(-9.3,8.6,3.9,False,'#F2D9A0','#D9483A'); W['tsh']=D.materials['tsh0']; books(-5.0,8.9,3.92,2.2,6,1.2); [box('nb',(1.1,1.4,.14),fl(c,.6),(-7.2+.1*i,7.7,4.0+.15*i),bev=.03) for i,c in enumerate(('#2F6FB0','#E2705A'))]; revolve('pc',[(.001,0),(.28,0),(.30,.8),(.24,.8),(.001,.1)],fl('#5FA08F'),None,18).location=(-8.0,9.0,3.9); [tube('pcl',[(-8.0,9.0,4.1),(-8.0+.18*math.cos(i*2.),9+.18*math.sin(i*2.),5.2)],.05,fl(c)) for i,c in enumerate(('#F2B21E','#D9483A','#2F6FB0','#3E9A3A'))]
    table(9.4,2.2,2.2,2.2,2.9,w1,name='nt'); tlamp(10.0,2.7,2.9,False,'#F2D9A0','#4F8FA0')
    shelf(-6.8,9.5,7.6,6); books(-8.4,9.3,7.7,2.2,8); sphere('glb',.7,pt('#3F86C4',.8,.3),None,(-6.0,9.2,8.5),seg=24); [box('trp',(.5,.5,.2),w1,(-4.6,9.2,7.8),bev=.03),revolve('tr',[(.001,.2),(.12,.3),(.12,.6),(.4,.9),(.42,1.5),(.36,1.5),(.001,.9)],fl('#E0B050',.25,spec=.8),None,24).__setattr__('location',(-4.6,9.2,7.7))]
    [frame(x,9.95,z,w,h,art(k),c=c) for x,z,w,h,k,c in((1.2,8.2,3.0,3.9,2,'#F4F0E4'),(5.2,8.7,3.6,2.7,1,'#8A5A30'),(8.9,8.4,2.0,2.6,3,'#F4F0E4'))]; box('wrd',(2.4,5.6,9.6),w2,(-9.7,-9.2,4.8),bev=.1); [box('wrd2',(.12,2.6,8.8),w1,(-8.46,-10.5+q*2.75,4.9),bev=.06) for q in(0,1)]; [sphere('wk',.16,fl('#E0B050',.3),None,(-8.35,-9.2+q*.35,5.0),seg=10) for q in(-1,1)]; frame(10.95,-1.6,8.6,3.4,2.6,art(4),'W','#F4F0E4'); pot(9.6,-2.2,0,1.0,4,'#D9743A','big')
    rug(-1.5,-1.0,10,8,'#2F5F7A','#F0D9A8','#D9743A'); [box('cb',(1,1,1),fl(c,.6),(x,y,z),bev=.1).__setattr__('rotation_euler',(0,0,a)) for x,y,z,a,c in((3.8,-10.,.5,.2,'#D9483A'),(5.0,-10.4,.5,-.3,'#F2B23C'),(4.3,-10.1,1.5,.5,'#3F86C4'))]; pot(-9.4,-4.8,0,1.1,5,'#E2A83A'); revolve('bkt',[(.001,0),(.8,0),(1.0,1.8),(.9,1.8),(.001,.2)],pt('#D9743A'),None,24).location=(-3.6,8.6,0); clock_S(W,Vector((-2.6,9.9,10.6)),.85); tube('cr',[(0,-1,H),(0,-1,H-1.6)],.05,fl('#3A2A1E')); sphere('gl',.8,M('dbulb',flat,(1,.9,.7),.5,.8),None,(0,-1,H-2.2),seg=20)
    _sky_out(W,dict(day=(town_img(seed=5),1.25,(0,0)),night=(town_img(True,((14,18,52),(48,44,96)),5),.9,(0,0)),dawn=(town_img(False,((70,78,130),(246,176,140)),5),.55,(0,0))))
    _lamp(W,'sun','SUN',(0,0,30),Vector((.78,.20,-.52)).to_track_quat('-Z','Y').to_euler(),7,(1,.82,.56)); _lamp(W,'w1','AREA',(-10.6,0,8),(0,-math.pi/2,0),700,(.92,.95,1.),(7,7)); _lamp(W,'fill','AREA',(0,-3,13.),(0,0,0),950,(1,.93,.84),(18,16)); _lamp(W,'bedl','POINT',(9.6,2.4,4.9),(0,0,0),0,(1,.70,.38),(.4,)); return _finish(W,(.80,.86,1.),.30)
def l_den(W,m):
    n=m in('night','lamp','sad'); d=m=='dawn'; _pick(W,'night' if n else 'dawn' if d else 'day'); bl=(.42,.52,1.); _set(W,'sun',0 if n else 1.0 if d else 7.,(1,.66,.50) if d else (1,.82,.56)); _set(W,'w1',430 if n else 260 if d else 700,bl if n or d else (.92,.95,1.)); _set(W,'fill',170 if n else 150 if d else 950,bl if n or d else (1,.93,.84)); _set(W,'bedl',780 if m=='lamp' else 0); W['tsh'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=4. if m=='lamp' else .25; _bg(W,(.30,.36,.75) if n or d else (.80,.86,1.),.22 if n or d else .30)
# ================================================================ the market street: road along x, shops at y>=13, bus stop and park at y<=-13
def town():
    W={}; road(0,17,zebra=(-2,),wet=False); pavement(8.6,40,kerb=8.5); pavement(-40,-8.6,c=('#CFC2A8','#BBAA8C'),kerb=-8.5); r=random.Random(5)
    L=[(-50,14,'GENERAL STORE','general','#E2A878','#B8322A',('#D9483A','#F6EFE0'),17,'#E8C49A'),(-34,15,'SHOE HOUSE','shoes','#8FB7B0','#2F5F7A',('#2F7F8F','#F6EFE0'),21,'#A8C8C0'),(-17.5,14,'TEA & SNACKS','tea','#E8C070','#C9641E',('#F0A23C','#F6EFE0'),16,'#F0D29A'),(-1,16,'BOOKS','books','#C98A78','#6A2F4E',('#8E3A5E','#F6EFE0'),24,'#D9A08A'),(16,14,'FRESH FRUIT','fruit','#A8C08A','#2F6A3A',('#4F9A4A','#F6EFE0'),18,'#C4D4A0'),(32,14,'BAKERY','bakery','#F0D0A0','#8A4A1E',('#D9743A','#F6EFE0'),22,'#F4DCB4'),(48,15,'TAILOR','tailor','#B8A8D0','#4A3A7A',('#6A5AA8','#F6EFE0'),19,'#CFC2E0')]
    for i,(x,w,sg,k,c,sc,aw,h,uc) in enumerate(L): shopf(x,17,w,sg,k,c,sc,aw=aw,seed=i+2); facade(x,17.4,w,h-9,uc,'S',seed=i+5,shut=('#3F7F78','#B8443C','#4F6FA0','#8A5A30')[i%4],z0=12,balc=True,roof=('#B5533C','#8A4A3A')[i%2])
    for x,w,h,c in((-68,18,26,'#D9B48A'),(66,17,28,'#C8D0D8'),(84,17,22,'#E0C4A8'),(-86,16,20,'#B8C8B8'),(102,18,30,'#D8B8A8'),(-104,18,25,'#C8B8D0')): facade(x,17.4,w,h,c,'S',seed=int(abs(x)),shut='#4F6FA0',balc=True)
    for i,(x,h,c) in enumerate(((-44,34,'#C8D4DC'),(-8,38,'#D8C8D8'),(24,33,'#D0D8C8'),(58,40,'#DCD0C4'))): box('far',(22,14,h),pt(c,.94),(x,42,h/2),bev=.1); [box('fw',(1.4,.2,2),fl('#8FB0C4',.3),(x-9+j*3,34.9,8+k*4.4),bev=0) for j in range(7) for k in range(int(h/4.4)-2) if h>20]
    for x in(-58,-26,8,40,74): streetlamp(x,10.0,.95,face=-1)
    for x in(-42,-9.6,24,57): treeb(x,11.0,.82,int(x)); box('grt',(2.6,2.6,.12),fl('#4A3A2E',.9),(x,11.0,.36),bev=.02)
    # goods on the pavement
    for x,k in((20.5,3),(12,5)): pot(x,13.0,.3,.9,k,'#4F8FA0')
    box('cht',(5,1.3,.22),wd(),(-17.5,12.0,2.4),bev=.05); [box('cht',(.24,1.1,2.1),wd(),(-17.5+q*2.2,12.0,1.3),bev=.03) for q in(-1,1)]; box('cht',(5,1.3,.22),wd(),(-22.5,11.4,2.4),bev=.05); [box('cht',(.24,1.1,2.1),wd(),(-22.5+q*2.2,11.4,1.3),bev=.03) for q in(-1,1)]
    box('sgb2',(3.0,.3,4.0),wd('#6A3F1E','#8A5A30'),(3.6,12.4,2.3),bev=.08).rotation_euler=(-.16,0,0); face_quad('sgk',(3.6,12.2,2.45),2.5,3.4,'S',board('NEW!',2.5,3.4,(34,48,60),(255,240,200),'kalam-latin-700',.3)).rotation_euler=(0,0,0)
    # south side: bus stop, park fence, trees
    gl=M('bsgl',flat,(.55,.72,.78),.08); st=fl('#2F6F78',.4); [tube('bp',[(x,-15.4,.3),(x,-15.4,8.8)],.16,st) for x in(6,16)]; box('brf',(12.4,4.8,.35),pt('#E2A83A',.88,.4),(11,-14.0,9.0),bev=.12); box('glb',(9.6,.16,5.2),gl,(11,-15.5,5.0),bev=.02); box('bst',(8.0,1.5,.24),wd('#8A5A30','#B07A45'),(11,-14.6,2.6),bev=.06); [box('bst',(.24,1.2,2.2),st,(11+q*3.4,-14.6,1.5),bev=.03) for q in(-1,1)]; tube('bsp',[(18.6,-10.6,.3),(18.6,-10.6,9.6)],.14,st); box('bsb',(2.6,.24,2.6),pt('#D9483A',.9,.4),(18.6,-10.6,9.4),bev=.1); face_quad('sgs',(18.6,-10.45,9.4),2.3,2.3,'N',board('BUS',2.3,2.3,(214,70,56),(255,250,240),'latin',.36)); face_quad('sgs',(18.6,-10.75,9.4),2.3,2.3,'S',board('BUS',2.3,2.3,(214,70,56),(255,250,240),'latin',.36))
    ground('prk','#6FAE4A','#8CC45E',260,46,0,-44,.12); fm=fl('#2F4A4A',.45); [tube('fnc',[(-118+i*1.25,-20,.3),(-118+i*1.25,-20,4.3)],.08,fm) for i in range(188)]; [box('fnr',(236,.16,.16),fm,(0,-20,z),bev=0) for z in(1.0,3.9)]
    for x,y,s in((-60,-27,1.1),(-44,-33,1.3),(-28,-26,1.0),(-12,-31,1.25),(2,-27,1.05),(24,-28,1.15),(38,-34,1.3),(54,-26,1.0),(70,-31,1.2),(-78,-32,1.3),(88,-28,1.2)): treeb(x,y,s,int(abs(x))+3)
    for x in(-52,-20,28,62): streetlamp(x,-10.4,.95,face=1)
    for i,(x,h,c) in enumerate(((-70,20,'#D9C0A0'),(-36,24,'#C8CCD4'),(6,18,'#E0C8B0'),(44,26,'#C4D0C0'),(82,20,'#D8BCB0'))): facade(x,-66,26,h,c,'N',seed=i+40,shut='#8A5A30')
    for x in(-128,128): box('end',(6,150,24),pt('#C8BCA8'),(x,0,12),bev=.1); [treeb(x*.92,-12+j*8,1.3,j) for j in range(4)]
    W['skies']=dict(day=skydome('tsky',[(0,(74,156,236)),(1,(206,232,248))],1.1,(253,253,255)),rain=skydome('train',[(0,(92,104,128)),(1,(158,168,182))],.75,(126,136,156),6),gold=skydome('tgold',[(0,(104,132,206)),(.55,(250,190,130)),(1,(255,216,150))],1.0,(255,226,190),7)); sun(W,(-.46,.50,-.62),5.4); return _finish(W,(.62,.74,.95),.95)
def l_town(W,m):
    k='rain' if m=='rain' else 'gold' if m=='gold' else 'day'; _pick(W,k); _set(W,'sun',.0 if k=='rain' else 4.6 if k=='gold' else 5.4,(1,.66,.40) if k=='gold' else (1,.86,.66)); W['sun'].rotation_euler=Vector((-.70,.42,-.34) if k=='gold' else (-.46,.50,-.62)).to_track_quat('-Z','Y').to_euler(); _bg(W,(.60,.68,.84) if k=='rain' else (.72,.66,.86) if k=='gold' else (.62,.74,.95),1.15 if k=='rain' else .75 if k=='gold' else .95)
    n=D.materials['asph'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.12 if k=='rain' else .8
# ================================================================ school yard: the building in the north with open galleries, sand, cricket, a mural
def yard():
    W={}; ground('ysand','#D9B080','#E6C294',170,120,0,-8,-.1,.18); r=random.Random(7); cr=pt('#F0D8A4'); tr=pt('#F6EEDC',.95,.5); red=pt('#C8503C',.85); teal=pt('#3F8F88',.85)
    Y=30; w=76; 
    for f in range(3):
        z=f*9.4; box('sl',(w+2,13,.6),tr,(0,Y+5.5,z-.1),bev=.06); box('bw',(w,.5,9.),cr,(0,Y+11.,z+4.7),bev=0)
        for i in range(10):
            x=-w/2+w*(i+.5)/10; k=(i*3+f*5)%12
            if i%3==1: box('dr',(2.9,.3,7.2),wd('#6A3A1E','#8A5030','Z'),(x,Y+10.7,z+3.9),bev=.05); box('drf',(3.4,.24,7.6),tr,(x,Y+10.75,z+4.1),bev=.04)
            else: box('hw',(5.0,.3,4.2),tr,(x,Y+10.7,z+5.2),bev=.04); face_quad('hq',(x,Y+10.5,z+5.2),4.5,3.7,'S',picture(f'win_class{k}',people_img(k,520,430),emit=.35)); [box('hm',(.13,.12,3.7),tr,(x+q*1.1,Y+10.45,z+5.2),bev=.02) for q in(-1,1)]
        for i in range(11): x=-w/2+w*i/10; box('plr',(1.0,1.0,9.),red if f==0 else teal,(x,Y-.4,z+4.5),bev=.12)
        if f: box('prp',(w,.35,2.9),cr,(0,Y-.6,z+1.6),bev=.05); box('prt',(w+.4,.7,.28),tr,(0,Y-.6,z+3.1),bev=.05)
        else: box('stp',(w+3,2.4,.4),tr,(0,Y-2.0,.1),bev=.05)
    box('rf',(w+4,16,1.0),red,(0,Y+5,28.4),bev=.1); box('pd',(18,1.2,5),cr,(0,Y-1.4,30.5),bev=.1); face_quad('sgn',(0,Y-2.05,30.6),16.4,3.2,'S',board('SUNRISE SCHOOL',16.4,3.2,(38,84,112),(255,244,214),'latin',.62)); wallc=Vector((0,Y-2.0,35.2)); clock_S(W,wallc,1.8); box('ckb',(5,1.0,5),cr,(0,Y-1.3,35),bev=.15)
    # side wings
    for s in(-1,1): box('wg',(12,34,20),pt('#E8C890'),(s*50,20,10),bev=.1); box('wgr',(13,35,.8),red,(s*50,20,20.3),bev=.1); [ (box('hw',(.3,4,4.),tr,(s*43.9,8+j*7.5,5.4+f*8.8),bev=.04),face_quad('hq',(s*43.7,8+j*7.5,5.4+f*8.8),3.4,3.4,'E' if s<0 else 'W',picture(f'win_class{(j+f*4)%12}',people_img((j+f*4)%12,520,430),emit=.35))) for j in range(4) for f in(0,1)]
    # south wall with a mural and the gate, trees, benches, basket, cricket pitch
    im=PI.new('RGB',(3000,340),(250,214,130)); d=ImageDraw.Draw(im); d.rectangle((0,230,3000,340),fill=(96,170,110)); d.ellipse((200,30,360,190),fill=(240,120,70))
    for i in range(15): x=430+i*170; c=[(214,80,70),(60,130,170),(240,170,60),(120,90,160)][i%4]; d.rectangle((x,130-(i%3)*30,x+110,250),fill=c); d.polygon([(x-14,130-(i%3)*30),(x+55,80-(i%3)*30),(x+124,130-(i%3)*30)],fill=(250,240,220)); d.ellipse((x+110,170,x+170,240),fill=(70,150,90))
    face_quad('sgm',(0,-44.55,3.6),84,6.4,'N',picture('mural',im)); box('sw',(120,.8,7),pt('#D9A070'),(0,-45,3.5),bev=.05); box('swc',(120,1.3,.4),tr,(0,-45,7.1),bev=.05)
    for x,y,s in((-30,14,1.25),(-37,-14,1.3),(31,-26,1.35),(36,10,1.15),(-20,-38,1.2),(12,-39,1.1),(46,-34,1.3),(-52,-34,1.4)): treeb(x,y,s,int(abs(x*3+y))); revolve('trg',[(2.6*s,0),(3.0*s,0),(3.0*s,1.5),(2.6*s,1.5)],pt('#C98A5A'),None,28).location=(x,y,0)
    for x,y,a in((-22,18,0),(22,18,0),(26,-14,1.57)): e=empty('bn'); e.location=(x,y,0); e.rotation_euler=(0,0,a); m=wd('#8A5A30','#B07A45'); [box('bn',(6,.5,.2),m,(0,q*.62-.3,2.4),e,.05) for q in(0,1,2)]; [box('bn',(6,.16,.6),m,(0,1.25,3.4+q*.9),e,.05) for q in(0,1)]; [tube('bnl',[(q*2.5,-.5,0),(q*2.5,-.3,2.3),(q*2.5,1.1,2.4),(q*2.5,1.35,4.8)],.12,fl('#2F4A4A',.4),e) for q in(-1,1)]
    pm=pt('#C89A68',.94,.95); box('ptc',(5.6,26,.06),pm,(4,-12,.03),bev=0); cm=fl('#F4F0E6',.8); [box('crs',(5,.18,.03),cm,(4,y,.07),bev=0) for y in(-2,-22)]; [ (tube('stp2',[(4+q*.42,y,0),(4+q*.42,y,3.1)],.09,wd('#C08A52','#D9A468')),) for q in(-1,0,1) for y in(-.6,-23.4)]
    tube('hp',[(-41,-2,0),(-41,-2,11),(-39.4,-2,12.4)],.25,teal); box('hpb',(.3,5.4,3.8),tr,(-39.2,-2,12.6),bev=.08); revolve('hpr',[(.95,0),(1.05,0),(1.05,.1),(.95,.1)],red,None,28).location=(-37.9,-2,11.4)
    for s,(x,h,c) in enumerate(((-80,26,'#D0C0D0'),(80,30,'#C8D0D8'),(-66,-36,'#E0C8B0'),(70,-40,'#D8BCB0'))): box('far',(20,20,abs(h)),pt(c,.94),(x,30 if h>0 else -70,abs(h)/2),bev=.1)
    for x in(-60,-20,24,62): treeb(x,-58,1.5,int(abs(x))+9)
    W['skies']=dict(day=skydome('ysky',[(0,(70,152,236)),(1,(210,234,248))],1.1,(253,253,255),9)); sun(W,(.50,.44,-.64),5.4); return _finish(W,(.62,.74,.95),.95)
def l_yard(W,m): pass
# ================================================================ classroom: board in the north (y=12), windows in the west, desks look north
def klas():
    W={}; X0,X1,Y0,Y1,H=-15,15,-18,13,14; room(X0,X1,Y0,Y1,H,'#A9C9A4','#C98A48',4.4,checker('clf','#F1E8CF','#7DB79E',2.6,.18),[('W',5,6.6,4.8,11.8,'win','#D9582F'),('W',-4.5,6.6,4.8,11.8,'win','#D9582F'),('W',-13.5,6,4.8,11.8,'win','#D9582F'),('E',-13,4.6,0,10.4,'door',None)],trim='#F2EBDC'); w1=wd('#B07A3E','#D09A58'); st=fl('#3A5A6A',.4)
    for y in np.arange(Y0+.8,Y1,1.15): [box('pnl',(.06,.05,4.2),fl('#8A5A2C',.8),(x,y,2.4),bev=0) for x in(X0+.02,X1-.02)]
    im=PI.new('RGB',(1800,640),(28,66,62)); d=ImageDraw.Draw(im); f=FT('kalam-latin-700',88); d.text((70,40),'y = sin x',font=f,fill=(240,244,236)); P=[(700+i*9,330-190*math.sin(i*.062)) for i in range(116)]; d.line(P,fill=(250,214,110),width=9); d.line((690,330,1760,330),fill=(200,214,206),width=5); d.line((720,80,720,580),fill=(200,214,206),width=5); d.text((80,200),'7 x 8 = 56',font=FT('kalam-latin-700',76),fill=(240,244,236)); d.text((80,330),'9 x 6 = 54',font=FT('kalam-latin-700',76),fill=(240,244,236)); d.text((80,470),'Homework: p. 42',font=FT('kalam-latin-700',66),fill=(246,170,150))
    box('bbf',(15.6,.35,6.4),wd(),(-1.5,Y1-.15,8.3),bev=.08); face_quad('bbq',(-1.5,Y1-.36,8.3),15,5.6,'S',picture('clbb',im)); box('bbt',(14.6,.6,.16),wd(),(-1.5,Y1-.5,5.0),bev=.03); [box('chk',(.36,.12,.12),fl(c,.8),(-6+i*1.1,Y1-.55,5.14),bev=.03) for i,c in enumerate(('#FFFFFF','#F6E08A','#F2A6A0'))]; box('dst',(.9,.4,.3),fl('#5A6A8A',.9),(3,Y1-.55,5.22),bev=.05)
    clock_S(W,Vector((9.6,Y1-.1,11.2)),1.05); [frame(x,Y1-.05,z,2.0,2.6,art(k),'S','#F4F0E4') for x,z,k in((8.9,7.6,0),(11.6,7.6,2),(13.7,10.2,3))]; [frame(X1-.05,y,8.6,2.8,3.4,art(k),'W','#F4F0E4') for y,k in((8,4),(3.6,1),(-1,2))]
    table(8.6,9.4,5.4,2.6,4.0,wd('#7A4A26','#9C6638'),name='tt'); tlamp(6.7,9.9,4.0,False,'#F2D9A0','#D9483A'); chair(8.6,11.6,0,wd('#7A4A26','#9C6638'),2.5,cu=pt('#3F6FB5')); [box('nbs',(1.2,1.6,.14),fl(('#D9483A','#3F86C4','#F2B23C','#5FA08F')[i%4],.6),(7.2+.04*(i%3),9.5,4.08+.14*i),bev=.03) for i in range(8)]; sphere('gl',.62,pt('#3F86C4',.8,.3),None,(10.4,9.7,4.95),seg=22); W['chalkbox']=1
    W['desks']=[]
    for j in range(4):
        for i in range(4):
            x,y=-10.2+i*6.0,3.2-j*5.0; W['desks'].append((x,y)); box('dk',(4.4,2.3,.22),w1,(x,y,3.7),bev=.08); [tube('dl',[(x+a*1.95,y+b*.9,3.6),(x+a*2.0,y+b*1.0,.05)],.09,st) for a in(-1,1) for b in(-1,1)]; tube('dl',[(x-1.98,y,.9),(x+1.98,y,.9)],.07,st); chair(x,y-2.4,math.pi,wd('#D9923A','#F0B45A'),2.3,2.3)
            if (i+j)%3: box('ob',(1.5,1.1,.1),fl('#F6F2E4',.8),(x-.5,y,3.87),bev=.02); box('ob',(1.6,1.2,.05),fl(('#D9483A','#3F86C4','#5FA08F')[(i+j)%3],.6),(x-.5,y,3.83),bev=.02)
            if (i*j)%2==0: box('bg',(1.3,.8,1.6),pt(('#C8452F','#2E7D6B','#4A4E9A','#D99A22')[(i+2*j)%4]),(x+2.7,y-2.2,.85),bev=.3)
    bookcase(-13.4,-16.9,2.8,5.4,2,8); pot(13.4,11.2,0,1.2,3); pot(-13.6,11.4,0,1.1,6,'#4F8F86','big'); [box('ck',(.9,.4,2.6),pt(c,.8,.9),(X1-.5,-6.5-i*1.1,6.4),bev=.2) for i,c in enumerate(('#D9483A','#3F86C4','#F2B23C','#5FA08F'))]; box('ckb',(.2,5,.4),wd(),(X1-.1,-8.2,7.9),bev=.04)
    lm=fl('#FFF6E0',.5,5.); [(box('tb',(4.8,.5,.2),lm,(x,y,H-.5),bev=.05),box('tb2',(5.2,.8,.14),pt('#F2EBDC'),(x,y,H-.34),bev=.03)) for x in(-6,6) for y in(-10,2)]
    _sky_out(W,dict(day=(town_img(seed=11),1.25,(0,0)),night=(town_img(True,((14,18,52),(48,44,96)),11),.9,(0,0)))); _lamp(W,'dl','POINT',(6.9,9.2,6.6),(0,0,0),0,(1,.72,.40),(.35,)); W['tub']=lm; _lamp(W,'sun','SUN',(0,0,30),Vector((.72,.20,-.56)).to_track_quat('-Z','Y').to_euler(),6.5,(1,.84,.60)); [_lamp(W,'w%d'%i,'AREA',(-14.6,y,8.4),(0,-math.pi/2,0),480,(.92,.95,1.),(7,6)) for i,y in enumerate((5,-4.5,-13.5))]; _lamp(W,'fill','AREA',(2,-3,13.4),(0,0,0),1500,(1,.94,.84),(24,24)); return _finish(W,(.80,.86,1.),.30)
def l_klas(W,m):
    n=m=='night'; _pick(W,'night' if n else 'day'); _set(W,'sun',0 if n else 6.5); [_set(W,'w%d'%i,150 if n else 480,(.42,.52,1.) if n else (.92,.95,1.)) for i in range(3)]; _set(W,'fill',260 if n else 1500,(.46,.55,1.) if n else (1,.94,.84)); _set(W,'dl',1500 if n else 0); W['tub'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.3 if n else 5.; _bg(W,(.30,.36,.75) if n else (.80,.86,1.),.2 if n else .30)
# ================================================================ inside a city bus: it drives to +x; aisle y=0, seats on both sides, poles
def coach():
    W={}; X0,X1,Y0,Y1,H=-17,14,-4.6,4.6,10.4; wl=pt('#F0E6D0',.94,.45); gr=pt('#3F8F88',.85,.5); yl=fl('#F0A92E',.3,spec=.6); box('fl',(X1-X0,Y1-Y0,.2),checker('cfl','#6E7684','#7E8694',1.6,.5),((X0+X1)/2,0,-.1),bev=0); box('rf',(X1-X0,Y1-Y0,.3),wl,((X0+X1)/2,0,H+.1),bev=0); [box('rfl',(X1-X0-2,.5,.12),M('cotube',flat,(1,.95,.84),.5,4.),((X0+X1)/2,q*1.5,H-.1),bev=.04) for q in(-1,1)]; W['tubes']=D.materials['cotube']
    for s,Y in((-1,Y0),(1,Y1)):
        box('sd',(X1-X0,.3,3.6),gr,((X0+X1)/2,Y,1.8),bev=0); box('sd',(X1-X0,.3,H-8.6),wl,((X0+X1)/2,Y,(H+8.6)/2),bev=0); box('sdl',(X1-X0,.5,.22),yl,((X0+X1)/2,Y-s*.05,3.7),bev=.05)
        for i in range(7): x=X0+i*(X1-X0)/6; box('sp',(.55,.36,5.2),wl,(x,Y,6.1),bev=.06)
        box('mu',(X1-X0,.2,.14),wl,((X0+X1)/2,Y,7.4),bev=0); [face_quad('ad',(X0+3+i*6,Y-s*.2,9.5),4.2,1.3,'S' if s>0 else 'N',picture('ad%d'%(i%4),art(i%4).crop((0,90,600,276)))) for i in range(5)]
    for x,f in((X0,'E'),(X1,'W')): box('en',(.3,Y1-Y0,3.8),gr,(x,0,1.9),bev=0); box('en',(.3,Y1-Y0,H-8.4),wl,(x,0,(H+8.4)/2),bev=0); [box('en',(.3,.5,5),wl,(x,q*(Y1-.2),6.2),bev=.04) for q in(-1,1)]
    sm=pt('#2F7F8F',.80,.85); sb=pt('#E8EEF0',.92,.4); W['seats']=[]
    for i in range(6):
        for s in(-1,1):
            x=-14.5+i*4.4; 
            if i>=5 and s<0: continue
            for q in(1.55,3.35): y=s*q; W['seats'].append((x,y)); box('st',(1.9,1.65,.45),sm,(x,y,2.35),bev=.16); box('st',(.42,1.65,3.2),sm,(x-1.0,y,4.0),bev=.18); box('st',(.14,1.72,3.4),sb,(x-1.27,y,3.95),bev=.08); tube('sth',[(x-1.2,y-.6,5.6),(x-1.2,y-.5,6.0),(x-1.2,y+.5,6.0),(x-1.2,y+.6,5.6)],.08,yl)
            box('stl',(.5,3.2,2.1),pt('#55606E'),(x,s*2.45,1.05),bev=.05)
    for x,y in((-9.5,-.85),(-.7,.85),(8.6,-.85),(8.6,.85)): tube('pl',[(x,y,0),(x,y,H)],.115,yl)
    [tube('rl',[(X0+1,q*.95,9.2),(X1-1,q*.95,9.2)],.09,yl) for q in(-1,1)]; [(tube('hg',[(-15+i*2.1,q*.95,9.2),(-15+i*2.1,q*.95,8.2)],.05,fl('#2A2A32',.6)),box('hg2',(.1,.62,.16),fl('#2A2A32',.6),(-15+i*2.1,q*.95,8.1),bev=.04)) for i in range(13) for q in(-1,1)]
    box('drv',(.3,4,5.2),pt('#E8EEF0'),(12.2,2.4,2.6),bev=.06); box('bell',(.3,.3,.4),fl('#D9483A'),(-.7,.66,5.4),bev=.05)
    n=PI.new('RGB',(2400,700),(130,190,232)); im=town_img(seed=14).resize((2400,700)); W['skies']=dict(day=outside('cod',im,1.3,R=26,z0=-4,z1=18,rep=1.2),night=outside('con',town_img(True,((14,18,52),(48,44,96)),14).resize((2400,700)),.9,R=26,z0=-4,z1=18,rep=1.2))
    _lamp(W,'sun','SUN',(0,0,30),Vector((.30,.66,-.56)).to_track_quat('-Z','Y').to_euler(),6.,(1,.86,.64)); [_lamp(W,'w%d'%i,'AREA',(-1.5,s*4.3,6.2),(s*math.pi/2,0,0),520,(.92,.95,1.),(28,4.4)) for i,s in enumerate((-1,1))]; _lamp(W,'fill','AREA',(-1.5,0,10.),(0,0,0),620,(1,.95,.86),(28,3)); return _finish(W,(.80,.86,1.),.35)
def l_coach(W,m):
    n=m=='night'; _pick(W,'night' if n else 'day'); _set(W,'sun',0 if n else 6.); [_set(W,k,90 if n else 520,(.42,.52,1.) if n else (.92,.95,1.)) for k in('w0','w1')]; _set(W,'fill',330 if n else 620,(1,.80,.55) if n else (1,.95,.86)); W['tubes'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.4 if n else 1.6; _bg(W,(.30,.36,.75) if n else (.80,.86,1.),.2 if n else .35)
# ================================================================ Rocky's room: one bulb, one bed
def cell():
    W={}; X0,X1,Y0,Y1,H=-7.5,7.5,-9,7,11.5; room(X0,X1,Y0,Y1,H,'#8FA3A0','#6F7F86',3.6,parquet('cel','#7F7468','#8E8276',3.0,3.0,.7,0.),[('W',1,3.4,5.4,9.2,'win',None),('E',-3,4.2,0,9.8,'door',None)],trim='#A8A294',ceil='#B0ACA0')
    for x,y,z,s in((-3,6.93,8.6,1.6),(4.6,6.93,3.0,1.1),(1.2,6.93,9.8,.9)): mesh('stn',[(x+s*(1+.3*math.sin(a*3))*math.cos(a),y,z+s*.8*(1+.2*math.cos(a*4))*math.sin(a)) for a in np.linspace(0,math.tau,25)[:-1]],[tuple(range(24))],pt('#7E908C',.95,.95),None,False)
    w=wd('#6B4526','#85592F'); box('bd',(7.4,3.6,.4),w,(2.6,5.0,1.7),bev=.06); [box('bd',(.3,.3,1.8),w,(2.6+a*3.5,5+b*1.6,.9),bev=.04) for a in(-1,1) for b in(-1,1)]; box('mt',(7.2,3.4,.45),pt('#C8BCA0',.92,.95),(2.6,5,2.1),bev=.16); box('qlt',(3.8,3.5,.3),pt('#9A5A5A',.80,.95),(1.0,5,2.42),bev=.12); [box('qlt',(.7,3.52,.32),pt(c,.8,.95),(-.3+i*1.3,5,2.43),bev=.1) for i,c in enumerate(('#C89A4A','#5A7A8A','#C89A4A'))]; box('pw',(1.5,2.5,.5),pt('#D8D4C8',.92,.95),(5.4,5,2.55),bev=.22)
    table(-5.2,5.4,3.6,2.4,3.4,w); [revolve('pt',[(.001,0),(.5,0),(.55,.7),(.48,.7),(.001,.1)],fl('#A8ACB4',.35,spec=.6),None,24).__setattr__('location',(-6.0+i*1.3,5.6,3.4)) for i in range(2)]; box('stv',(1.6,1.2,.5),fl('#4A6A7A',.4),(-5.4,4.7,3.65),bev=.06); shelf(-5.0,6.4,7.0,3.4,w); [box('tin',(.7,.6,.9),fl(c,.4),(-6.1+i*.95,6.3,7.55),bev=.08) for i,c in enumerate(('#B8443C','#4F8FA0','#C89A4A'))]
    box('trk',(3.4,1.9,1.7),pt('#4A6A8A',.8,.4),(-5.3,-6.6,.86),bev=.08); box('trk2',(3.5,2.0,.2),pt('#3F5A78',.8,.4),(-5.3,-6.6,1.75),bev=.05); [frame(4.4,6.95,7.8,1.7,1.4,art(4),'S','#6B4526')]; tube('rp',[(-7.3,-4,9),(-2,-3.8,8.6),(3,-4,9.0)],.035,fl('#C8BCA0')); [box('cl',(1.1,.08,1.5),pt(c,.85,.95),(x,-3.9,7.9),bev=.04) for x,c in((-5.6,'#EAF1F8'),(-4.2,'#7A8AA0'),(-2.8,'#C89A4A'))]
    tube('wr',[(0,.6,H),(.05,.6,H-1.4),(0,.6,H-2.3)],.035,fl('#2A2A32')); sphere('bulb',.34,M('cbulb',flat,(1,.80,.48),.5,14.),None,(0,.6,H-2.7),(1,1,1.2),18); revolve('bs',[(.001,0),(.16,0),(.16,.4),(.001,.4)],fl('#2A2A32'),None,14).location=(0,.6,H-2.35)
    _sky_out(W,dict(night=(town_img(True,((14,18,52),(48,44,96)),21),.8,(0,0)))); _lamp(W,'bl','POINT',(0,.6,H-3.1),(0,0,0),1500,(1,.70,.36),(.3,)); _lamp(W,'w1','AREA',(-7.2,1,7.4),(0,-math.pi/2,0),130,(.42,.52,1.),(3.2,3.6)); _lamp(W,'fill','AREA',(0,-5,11.),(0,0,0),90,(.6,.66,1.),(12,8)); return _finish(W,(.30,.36,.75),.16)
def l_cell(W,m): _pick(W,'night')
# ================================================================ a building site under the sun
def site():
    W={}; ground('sg0','#C9A070','#D8B484',160,140,0,0,-.1,.2); br=parquet('brk','#B8583A','#C96A46',.55,1.3,.85); cn=pt('#B8B4AC',.88,.9); wd_=wd('#B08A54','#CBA468'); r=random.Random(3)
    for f in range(3): box('sl',(46,16,.7),cn,(0,22,f*9.6+.2),bev=.05); [box('cl',(1.2,1.2,9.),cn,(-22+i*8.8,y,f*9.6+5),bev=.05) for i in range(6) for y in(14.8,29)]
    for i,(a,b,h,f) in enumerate(((-21,-13,8.9,0),(-12,-4.6,5.2,0),(5,13,8.9,0),(-21,-13,7,1),(14,21.5,8.9,0),(5,13,3.6,1))): box('bw',(b-a,.7,h),br,((a+b)/2,15.2,f*9.6+.5+h/2),bev=0)
    [tube('rb',[(-22+i*8.8+q,14.8+u,28),(-22+i*8.8+q,14.8+u,31+U(i,q))],.06,fl('#7A4A3A',.6)) for i in range(6) for q in(-.35,.35) for u in(-.35,.35)]
    for x in(-24,-16,-8,0,8,16,24): tube('sc',[(x,12.0,0),(x,12.0,25)],.13,wd_); tube('sc',[(x,9.4,0),(x,9.4,25)],.13,wd_)
    for z in(9.4,18.8): [tube('sc',[(-25,y,z),(25,y,z)],.12,wd_) for y in(9.4,12)]; box('pl',(49,2.4,.2),wd_,(0,10.7,z+.2),bev=.03)
    e=empty('ld'); e.location=(-11,8.6,0); e.rotation_euler=(-.14,0,0); [tube('ldr',[(q,0,0),(q,0,10.4)],.1,wd_,e) for q in(-.7,.7)]; [tube('ldr',[(-.7,0,1+i*1.05),(.7,0,1+i*1.05)],.07,wd_,e) for i in range(9)]
    def bricks(x,y,nx,ny,nz,sd): [box('b1',(1.24,.6,.42),M('b1%d'%(k%3),paint,tuple(v*.82 for v in hx(('#B8583A','#C96A46','#A84E34')[k%3])),hx(('#B8583A','#C96A46','#A84E34')[k%3]),.85,1.),(x+i*1.3+(j%2)*.1,y+j*.66,.21+l*.44),bev=.03) for l in range(nz) for j in range(ny) for i in range(nx) if (k:=(i*7+j*3+l*5+sd)) is not None and not (l==nz-1 and U(i,j+sd)<.35)]
    bricks(10,-1,6,5,6,1); bricks(-20,1,4,4,4,2)
    for x,y,s,c in((-13,-7,4.2,'#E0BE84'),(24,-4,5,'#9A9A9E')): o=revolve('snd',[(.001,s*.62),(s*.35,s*.46),(s*.7,s*.2),(s,.0)],pt(c,.86,.98),None,36,jit=.25,seed=int(s)); o.location=(x,y,0)
    revolve('mx',[(.001,-1.6),(1.,-1.5),(1.9,0),(1.6,1.6),(.9,2.4),(.8,2.4),(.001,1.)],pt('#E0A030',.85,.45),None,36).__setattr__('rotation_euler',(.9,0,.4)); o=[q for q in D.objects if q.name.startswith('mx')][0]; o.location=(-2.5,6.0,3.6); [tube('mxl',[(-2.5+a*1.6,6+b*1.4,0),(-2.5+a*.8,6,3.0)],.15,fl('#3A4A5A',.4)) for a in(-1,1) for b in(-1,1)]
    [box('cm',(2.4,1.4,.75),pt('#B8B0A0',.92,.95),(17+.1*i,4+1.5*(i%2),.4+.78*(i//2)),bev=.22) for i in range(6)]; box('crn',(1.4,1.4,46),pt('#E8B030',.9,.5),(34,34,23),bev=0); box('crn',(52,1.2,1.4),pt('#E8B030',.9,.5),(22,34,44),bev=0); tube('crc',[(8,34,43.5),(8,34,34)],.08,fl('#2A2A32'))
    for x,h,c in((-46,30,'#C8D0D8'),(-66,22,'#E0C8B0'),(52,34,'#D0C4D0'),(70,24,'#C8D4C4')): facade(x,40,18,h,c,'S',seed=h,shut=None)
    [treeb(x,y,1.2,int(abs(x))) for x,y in((-38,10),(44,6),(-50,-20),(52,-18))]; W['skies']=dict(day=skydome('ssky',[(0,(96,168,232)),(1,(248,232,200))],1.1,(255,252,244),12)); sun(W,(.40,.52,-.70),6.0,(1,.84,.58)); return _finish(W,(.66,.74,.92),.9)
def l_site(W,m): pass
# ================================================================ railway platform: rails at y 5..15 (a train stands or runs there), platform y<=3
def depot():
    W={}; pavement(-30,3.0,c=('#CDBFA6','#BBAB90'),h=2.6,kerb=None); box('edg',(240,.9,.12),fl('#F0C040',.6),(0,2.0,2.66),bev=.02); ground('bal','#8A8078','#A09488',260,30,0,16,-.1,1.2); rl=fl('#8A8E98',.3,spec=.7); sl=wd('#5A3E28','#6E4E32')
    for y0 in(7,17): [box('rl',(260,.22,.4),rl,(0,y0+q*2.1,.35),bev=.03) for q in(-1,1)]; [box('slp',(.8,6.2,.25),sl,(-118+i*2.2,y0,.05),bev=.03) for i in range(108)]
    for x in np.arange(-66,67,16.5): box('pl',(1.1,1.1,13),pt('#2F6F78',.85,.4),(x,-9,9.0),bev=.12); [tube('br',[(x,-9,13.5),(x,-9+q*4.6,15.2)],.2,fl('#2F6F78',.4)) for q in(-1,1)]; box('plb',(1.7,1.7,1.4),pt('#C8503C',.85),(x,-9,3.2),bev=.1)
    rf=pt('#C8503C',.80,.6); [box('rf',(150,8.4,.35),rf,(0,-9+q*4.0,15.75),bev=.05).__setattr__('rotation_euler',(q*-.10,0,0)) for q in(-1,1)]; [box('rfb',(150,.3,1.2),pt('#F2EBDC'),(0,-9+q*8.1,14.9),bev=.04) for q in(-1,1)]
    box('bl',(150,1.0,19),pt('#EBC98C'),(0,-24,9.5),bev=.05); box('bls',(150,1.1,4.6),pt('#4F8F86',.86),(0,-24,4.8),bev=.04); r=random.Random(2)
    for i in range(9):
        x=-60+i*15; 
        if i%3==1: face_quad('hq',(x,-23.35,8.2),7,5,'N',picture('win_home0%d'%i,people_img(i,560,400,what='home'),emit=.3)); box('hw',(7.6,.3,5.6),pt('#F2EBDC'),(x,-23.5,8.2),bev=.04); box('ctr',(8,1.4,.3),wd(),(x,-23,5.4),bev=.05); face_quad('sgk',(x,-23.3,12.2),6.4,1.4,'N',board(['TICKETS','TEA','BOOKS'][i//3],6.4,1.4,(38,84,112),(255,244,214),'latin',.6))
        else: box('dr',(4,.3,8.6),wd('#6A3A1E','#8A5030','Z'),(x,-23.4,6.9),bev=.06); box('drf',(4.7,.24,9.1),pt('#F2EBDC'),(x,-23.45,7.1),bev=.04)
    for x in(-30,-6,20,44): 
        for q in range(3): box('bn',(6.4,.5,.2),wd('#8A5A30','#B07A45'),(x,-13.4+q*.62,5.0),bev=.05)
        [box('bn',(6.4,.16,.6),wd('#8A5A30','#B07A45'),(x,-14.1,6.2+q*.9),bev=.04) for q in(0,1)]; [box('bnl',(.3,1.9,2.4),fl('#2F4A4A',.4),(x+q*2.7,-12.9,3.8),bev=.04) for q in(-1,1)]
    face_quad('sgp',(6,-9.45,13.2),9,2.0,'N',board('PLATFORM 1',9,2.0,(250,210,80),(40,40,60),'latin',.62)); face_quad('sgp',(6,-8.4,13.2),9,2.0,'N',board('PLATFORM 1',9,2.0,(250,210,80),(40,40,60),'latin',.62)); face_quad('sgp',(6,-8.55,13.2),9,2.0,'S',board('PLATFORM 1',9,2.0,(250,210,80),(40,40,60),'latin',.62)); [tube('sgr',[(6+q*3.6,-8.5,14.2),(6+q*3.6,-8.5,15.4)],.07,fl('#2A2A32')) for q in(-1,1)]
    e=empty('ckd'); wallclock(W,Vector((-14,-8.35,12.6)),1.25); tube('ckr',[(-14,-8.6,14),(-14,-8.6,15.4)],.09,fl('#2A2A32'))
    for x,y in((-20,-16),(34,-19)): pot(x,y,2.6,1.2,3)
    [box('lg',(2.2,1.2,1.7),pt(c,.82),(x,y,3.5),bev=.2) for x,y,c in((26,-19.5,'#8A5A3A'),(28.6,-19.3,'#4F6FA0'),(27,-18,'#C8503C'))]
    for x,h,c in((-70,26,'#D9B48A'),(-46,20,'#C8D0D8'),(-18,28,'#E0C4A8'),(12,22,'#B8C8B8'),(40,30,'#D8B8A8'),(70,24,'#C8B8D0')): facade(x,48,22,h,c,'S',seed=h+3,shut='#4F6FA0')
    [treeb(x,34,1.2,int(abs(x))) for x in(-58,-32,-4,26,54)]; box('fn',(240,.4,5),pt('#D8C8A8'),(0,27,2.5),bev=0); W['skies']=dict(day=skydome('dsky',[(0,(86,160,234)),(1,(216,234,246))],1.1,(253,253,255),15),dawn=skydome('ddsk',[(0,(92,104,176)),(.6,(244,170,140)),(1,(255,214,160))],.95,(255,216,196),16)); sun(W,(.46,-.54,-.60),5.2); return _finish(W,(.62,.74,.95),.95)
def l_depot(W,m): d=m=='dawn'; _pick(W,'dawn' if d else 'day'); _set(W,'sun',3.6 if d else 5.2,(1,.64,.42) if d else (1,.86,.66)); _bg(W,(.70,.62,.86) if d else (.62,.74,.95),.72 if d else .95)
# ================================================================ a village: hut, well, fields, a big sky for a kite
def hamlet():
    W={}; ground('hg','#C99A62','#DBB07A',150,60,0,-4,-.1,.2); ground('hg2','#6FAE3E','#8CC552',260,120,0,86,-.05,.12); mud=pt('#D8A468',.88,.95,.6); th=pt('#C8A050',.78,.98,2.2); w=wd('#6B4526','#85592F')
    for x,y,wd2,h,a in((-15,16,16,8.4,0),(24,20,13,7.6,.12),(-44,24,15,8,-.1)):
        e=empty('ht'); e.location=(x,y,0); e.rotation_euler=(0,0,a); box('hu',(wd2,10,h),mud,(0,5,h/2),e,.2); box('hub',(wd2+1.4,11.4,.9),pt('#B87A48',.88,.95),(0,5,.4),e,.15); mesh('rf',[(-wd2/2-1.6,-2,h-.7),(wd2/2+1.6,-2,h-.7),(wd2/2+1.6,12,h-.7),(-wd2/2-1.6,12,h-.7),(-wd2/2+2,5,h+5),(wd2/2-2,5,h+5),(-wd2/2-1.6,-2,h-1.3),(wd2/2+1.6,-2,h-1.3),(wd2/2+1.6,12,h-1.3),(-wd2/2-1.6,12,h-1.3)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(6,7,1,0),(7,8,2,1),(8,9,3,2),(9,6,0,3)],th,e,False); box('hd',(3.4,.3,6.6),wd('#4F7F8F','#5F93A4','Z'),(-wd2*.18,-.1,3.7),e,.06); box('hdf',(4.0,.24,7.1),pt('#F2E4C4'),(-wd2*.18,-.04,3.8),e,.05); box('hw',(2.6,.3,2.6),pt('#4F7F8F'),(wd2*.26,-.1,4.8),e,.05); [box('hwb',(.12,.2,2.6),pt('#F2E4C4'),(wd2*.26+q*.7,-.25,4.8),e,.02) for q in(-1,0,1)]
        for i in range(7): sphere('dot',.18,fl('#F6EEDC',.8),None,(x-wd2/2+1.2+i*(wd2-2)/6,y-.02,1.7),(1,.3,1),8)
    revolve('well',[(1.8,0),(2.4,0),(2.4,2.6),(1.8,2.6)],pt('#A89A88',.8,.95),None,36).location=(6,10,0); [box('wp',(.35,.35,7.6),w,(6+q*2.5,10,3.8),bev=.05) for q in(-1,1)]; tube('wb',[(3.2,10,7.0),(8.8,10,7.0)],.24,w); box('wrf',(7,3.6,.25),th,(6,9.2,8.0),bev=.05).rotation_euler=(.5,0,0); box('wrf',(7,3.6,.25),th,(6,10.8+1.0,8.0),bev=.05).rotation_euler=(-.5,0,0); revolve('bk',[(.001,0),(.5,0),(.65,1.1),(.55,1.1),(.001,.1)],wd('#8A5A30','#B07A45'),None,22).location=(8.6,8.2,2.7)
    e=empty('cot'); e.location=(-8,10.6,0); box('ct',(6.4,3.2,.2),pt('#E8D8B0',.86,.95,3.),(0,0,2.2),e,.05); [box('ct',(.3,.3,2.4),w,(a*3.1,b*1.5,1.2),e,.05) for a in(-1,1) for b in(-1,1)]; [box('ct',(6.5,.26,.26),w,(0,b*1.5,2.2),e,.05) for b in(-1,1)]
    treeb(-28,9,1.9,4); treeb(40,14,1.7,6); treeb(14,34,1.5,8); [treeb(x,y,1.3,int(abs(x)+y)) for x,y in((-60,60),(-20,74),(18,80),(52,64),(80,50),(-86,44))]
    G=[fl(c,.8) for c in('#7FB83E','#9ACB55','#E0C050')]; r=random.Random(5)
    for k in range(3):
        V=[];F=[]
        for i in range(900): x,y=r.uniform(-90,90),r.uniform(32,80); h=r.uniform(1.6,3.); i0=len(V); a=r.uniform(-.5,.5); V+=[(x-.12,y,0),(x+.12,y,0),(x+a,y+.1,h)]; F.append((i0,i0+1,i0+2))
        mesh('crop',V,F,G[k],None,False)
    for i,(x,y,s) in enumerate(((-70,130,46),(0,150,60),(70,136,50))): sphere('hl',s,pt('#7FA88A',.94),None,(x,y,-s*.62),(1.5,.6,.9),30)
    for x,y in((-3,6.6),(-1.2,6.9),(12,16.5)): revolve('mt',[(.001,0),(.5,0),(.95,.8),(.6,1.5),(.7,1.7),(.5,1.7),(.001,1.4)],pt('#B8643A',.85,.7),None,26).location=(x,y,0)
    W['skies']=dict(day=skydome('hsky2',[(0,(72,156,238)),(1,(214,236,250))],1.1,(253,253,255),18)); sun(W,(.44,.50,-.62),5.6); return _finish(W,(.62,.74,.95),.95)
def l_hamlet(W,m): pass
# ================================================================ the office at night
def bureau():
    W={}; X0,X1,Y0,Y1,H=-18,18,-14,12,13.5; room(X0,X1,Y0,Y1,H,'#6F86A8','#4A5A78',4.4,parquet('ofl','#4F5A70','#5C6880',3.,3.,.35,0.),[('N',-9,11,3.4,11.6,'win',None),('N',7,11,3.4,11.6,'win',None),('E',-8,4.8,0,10.2,'door',None)],trim='#C8CCD8',ceil='#C0C6D4'); w1=wd('#8A5A30','#B07A45'); mt=fl('#3A4256',.4)
    W['desk']=(1.5,3.2)
    for k,(x,y) in enumerate(((1.5,3.2),(-9.5,3.2),(12.0,3.2),(-9.5,-6.5),(1.5,-6.5),(12,-6.5))):
        box('dk',(6.4,3.0,.24),w1,(x,y,3.9),bev=.06); [box('dk',(.24,2.7,3.8),mt,(x+q*3.0,y,1.9),bev=.04) for q in(-1,1)]; box('dkf',(6.0,.14,2.4),mt,(x,y-1.3,2.6),bev=.03); box('mn',(2.6,.2,1.7),fl('#1E1E28',.3),(x-(2.3 if k==0 else 1.2),y-.7,5.6),bev=.06); face_quad('mq',(x-(2.3 if k==0 else 1.2),y-.58,5.6),2.35,1.45,'N',M('ofsc%d'%(k==0),flat,(.35,.55,.85) if k==0 else (.02,.025,.04),.2,1.6 if k==0 else 0)); box('mns',(.2,.2,.8),fl('#1E1E28',.3),(x-(2.3 if k==0 else 1.2),y-.75,4.4),bev=.03); box('mns',(1.1,.8,.08),fl('#1E1E28',.3),(x-(2.3 if k==0 else 1.2),y-.7,4.06),bev=.03); box('kb',(1.9,.7,.1),fl('#C8CCD8'),(x-(2.3 if k==0 else 1.2),y+.35,4.07),bev=.03)
        [box('fl_',(1.3,1.7,.12),fl(('#D9A35A','#6FA6A0','#C96A50','#E8E0CC')[(i+k)%4],.7),(x+1.5+.05*(i%3),y-.2,4.08+.12*i),bev=.02) for i in range(9 if k==0 else 3+k)]; e=empty('oc'); e.location=(x-.2,y+2.9,0); e.rotation_euler=(0,0,0 if k else 0); box('oc',(2.2,2.0,.45),pt('#2F3F66',.8,.8),(0,0,2.35),e,.16); box('oc',(2.1,.4,3.0),pt('#2F3F66',.8,.8),(0,1.0,4.3),e,.18) if k else None; tube('oc2',[(0,0,.4),(0,0,2.2)],.14,mt,e); [tube('oc3',[(0,0,.45),(1.0*math.cos(a),1.0*math.sin(a),.2)],.1,mt,e) for a in np.arange(5)*1.2566]
    tlamp(4.0,3.6,4.02,True,'#FFDFA0','#D9743A'); [box('cb',(3.4,1.6,8.6),pt('#8A94A8',.86,.4),(x,11.0,4.3),bev=.06) for x in(-16,)]; bookcase(16.2,11.2,3.0,9.0,4,12,mt); pot(-1.2,10.8,0,1.3,3,'#C8CCD8','big'); clock_S(W,Vector((-1.2,11.9,9.6)),1.15); [frame(-17.95,y,8.4,3.2,2.4,art(k),'E') for y,k in((4,1),(-2,3))]; box('wc',(1.4,1.4,3.4),pt('#E8EEF0'),(-16.6,-12.2,1.7),bev=.1); revolve('wcb',[(.001,0),(.55,0),(.62,.4),(.62,1.6),(.3,2.0),(.001,2.0)],fl('#7FB0D9',.1,spec=.8),None,26).location=(-16.6,-12.2,3.4)
    lm=M('oftube',flat,(.8,.88,1),.5,.35); [box('tb',(5,.6,.2),lm,(x,y,H-.3),bev=.04) for x in(-9,3,13) for y in(-6,4)]; _sky_out(W,dict(night=(town_img(True,((16,16,54),(74,48,104)),31),1.1,(0,0)))); _lamp(W,'dl','POINT',(4.0,3.6,6.0),(0,0,0),1700,(1,.70,.36),(.35,)); _lamp(W,'w1','AREA',(-1,11.4,7.6),(math.pi/2,0,0),560,(.42,.50,1.),(26,8)); _lamp(W,'fill','AREA',(0,-3,13.),(0,0,0),620,(.50,.58,1.),(28,18)); _lamp(W,'scr','AREA',(.3,2.9,5.6),(-math.pi/2,0,0),60,(.5,.7,1.),(2.3,1.4)); return _finish(W,(.26,.32,.72),.20)
def l_bureau(W,m): _pick(W,'night')
# ================================================================ a hospital room, morning
def ward():
    W={}; X0,X1,Y0,Y1,H=-13,13,-12,9,13; room(X0,X1,Y0,Y1,H,'#BFDDD6','#7FB8AE',4.4,checker('wfl','#EEF2EC','#CFE2DA',2.6,.16),[('N',5.4,7.4,4.4,11.2,'win','#F4D9A0'),('E',-7,4.8,0,10.2,'door',None)],trim='#F6F4EC',ceil='#F2F4EE'); wm=fl('#F4F6F4',.35); mt=fl('#B8C4CC',.25,spec=.7)
    W['bed']=(-3.4,4.2); e=empty('hb'); e.location=(-3.4,4.2,0); box('b1',(4.6,8.6,.5),wm,(0,0,2.2),e,.12); box('b2',(4.4,8.2,.8),pt('#F8F8F4',.95,.9),(0,0,2.75),e,.25); [box('b3',(4.8,.3,3.2),wm,(0,q*4.3,2.9+(.7 if q>0 else 0)),e,.14) for q in(-1,1)]; [tube('b4',[(a*2.1,b*3.9,0),(a*2.1,b*3.9,2.2)],.12,mt,e) for a in(-1,1) for b in(-1,1)]; [tube('b5',[(a*2.35,-1.5,2.6),(a*2.35,-1.5,4.0),(a*2.35,1.9,4.0),(a*2.35,1.9,2.6)],.08,mt,e) for a in(-1,)]; box('pw',(3.4,1.7,.8),pt('#FFFFFF',.95,.9),(0,3.2,3.4),e,.36); box('bq',(4.7,4.4,.35),pt('#8FC4D8',.86,.95),(0,-1.9,3.2),e,.16)
    table(-7.6,6.6,2.2,2.2,3.4,wd('#C08A52','#D9A468')); revolve('vs',[(.001,0),(.3,0),(.42,.6),(.24,1.2),(.32,1.4),(.001,1.3)],fl('#F2B23C',.3),None,24).location=(-7.6,6.6,3.4); [(tube('st',[(-7.6,6.6,4.6),(-7.6+x,6.6+y,5.6+z)],.03,fl('#3E8A3A')),sphere('fl',.3,fl(c,.7),None,(-7.6+x,6.6+y,5.7+z),seg=12)) for x,y,z,c in((0,0,.4,'#E2705A'),(.4,.1,0,'#F6D0D8'),(-.4,.1,.1,'#F2B23C'),(.15,-.3,.05,'#F4F0E4'))]
    tube('iv',[(.6,7.4,0),(.6,7.4,9.6)],.08,mt); box('ivb',(.7,.25,1.3),fl('#DCEFF6',.1,spec=.8),(.6,7.2,8.7),bev=.12); chair(1.6,1.2,-1.2,wd('#C08A52','#D9A468'),2.5,cu=pt('#E8A24A')); box('crb',(3.4,2.2,.3),wm,(7.4,3.0,3.2),bev=.1); [box('crb',(3.4,.12,1.1),fl('#DCEFF6',.1),(7.4,3.0+q*1.05,3.9),bev=.04) for q in(-1,1)]; [box('crb',(.12,2.2,1.1),fl('#DCEFF6',.1),(7.4+q*1.65,3.0,3.9),bev=.04) for q in(-1,1)]; [tube('crl',[(7.4+a*1.5,3+b*.9,0),(7.4+a*1.5,3+b*.9,3.1)],.09,mt) for a in(-1,1) for b in(-1,1)]; box('crm',(3.1,1.9,.35),pt('#F6D9A0',.92,.9),(7.4,3,3.5),bev=.14)
    [frame(x,8.95,8.6,2.4,2.0,art(k),'S','#F4F0E4') for x,k in((-9.6,4),(-6.2,3))]; frame(-12.95,2,8.4,3.2,2.4,art(0),'E','#F4F0E4'); clock_S(W,Vector((-2.4,8.9,10.9)),.95); tube('cr',[(-6.6,8.5,11.6),(-6.6,-1,11.6)],.07,mt); n=22; mesh('cu',[(-6.6+.16*math.sin(i*1.25),8.4-i*.16,zz) for i in range(n+1) for zz in(1.6,11.5)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],pt('#A9D4CC',.86,.9)); pot(11.4,7.4,0,1.2,3,'#F4F6F4','big'); lm=fl('#FFFDF4',.5,3.); [box('tb',(4.8,.6,.2),lm,(x,-2,H-.3),bev=.04) for x in(-5,6)]
    _sky_out(W,dict(day=(town_img(False,((150,170,220),(255,214,170)),41),1.2,(0,0)))); _lamp(W,'sun','SUN',(0,0,30),Vector((-.46,-.62,-.52)).to_track_quat('-Z','Y').to_euler(),6.4,(1,.80,.56)); _lamp(W,'w1','AREA',(5.4,8.5,8),(math.pi/2,0,0),560,(1,.94,.86),(7,6)); _lamp(W,'fill','AREA',(0,-3,12.6),(0,0,0),1050,(1,.97,.92),(22,16)); return _finish(W,(.86,.88,1.),.32)
def l_ward(W,m): _pick(W,'day')
# ------------------------------------------------------------------ known to the engine
import places
def _add(n,b,l,expo=None,out=0,light=None):
    SETS[n]=(b,l); expo is not None and places.EXPO.__setitem__(n,expo); out and places.OUTDOOR.add(n); places.LIGHTS[n]=light or ((-.35,-.30,.70) if out else (-.45,-.10,.60))
from places import SETS
_add('home',home,l_home); _add('den',den,l_den); _add('town',town,l_town,-.05,1); _add('yard',yard,l_yard,-.05,1)
_add('klas',klas,l_klas); _add('coach',coach,l_coach); _add('cell',cell,l_cell); _add('site',site,l_site,-.05,1); _add('depot',depot,l_depot,-.05,1); _add('hamlet',hamlet,l_hamlet,-.05,1); _add('bureau',bureau,l_bureau); _add('ward',ward,l_ward)
