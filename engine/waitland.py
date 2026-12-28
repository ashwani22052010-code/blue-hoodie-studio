"""Four more places behind the red door (film 'wait'): orbit (inside a space station; the earth in the window), pickles (Walter's little kitchen: jars everywhere), floe (penguins' ice; day), crater (the rim of a volcano).
Also: snowstop has a mood 'storm' (lamp out, blizzard), study a mood 'cold' (no fire, one lamp)."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,math,farland
from farland import snowm,smooth_,stat
from coast import rocky,worn,slabs,field,nz2,crate
from land import _add,_pick,_set,_bg
S_,C_=math.sin,math.cos
# ================================================================ a space station
def earth_img():
    im=PI.new('RGB',(1400,900),(6,9,30)); d=ImageDraw.Draw(im); r=random.Random(4)
    for _ in range(420): x,y,q=r.randrange(1400),r.randrange(620),r.choice((1,2,2,3)); d.ellipse((x,y,x+q,y+q),fill=(230,234,255))
    for i in range(26): k=26-i; d.ellipse((-500-k*5,330-k*5,1900+k*5,2730+k*5),fill=tuple(int(6+(110-6)*(i/25)**2*(1,1.6,2.1)[j]) for j in range(3)))
    d.ellipse((-500,330,1900,2730),fill=(40,120,206))
    for i in range(60):
        a=r.uniform(3.6,5.8); q=r.uniform(860,1190); x,y=700+q*math.cos(a),1530+q*math.sin(a); w=r.randrange(40,170); d.ellipse((x-w,y-w*.42,x+w,y+w*.42),fill=r.choice(((86,150,84),(110,164,92),(196,170,110),(70,136,90))))
    c=PI.new('RGBA',im.size,(0,0,0,0)); e=ImageDraw.Draw(c)
    for i in range(170): a=r.uniform(3.5,5.9); q=r.uniform(800,1195); x,y=700+q*math.cos(a),1530+q*math.sin(a); w=r.randrange(20,120); e.ellipse((x-w,y-w*.20,x+w,y+w*.20),fill=(255,255,255,r.randrange(110,220)))
    im=PI.alpha_composite(im.convert('RGBA'),c.filter(ImageFilter.GaussianBlur(5))).convert('RGB'); return im.filter(ImageFilter.GaussianBlur(1.2))
def orbit():
    W={}; X=13.; R_=7.2; r=random.Random(3); wh=pt('#E4E8EF',.93,.55); gy=pt('#B4BCC9',.9,.5); dk=fl('#3A4254',.45); org=fl('#E8742A',.5); zc=6.4
    n=13      # the wall: panels round a tube, open to the south
    for i in range(n):
        th=math.radians(114)-i*math.radians(186)/(n-1); y,z=R_*C_(th),zc+R_*S_(th)
        for k in range(5):
            x=-X+X*.4*(k+.5); o=box('op',(X*.4-.14,2.02,.4),(wh,gy,wh)[(i*2+k)%3],(x,y,z),bev=.10); o.rotation_euler=(th+math.pi/2,0,0)
            if (i*5+k*3)%4==0: q=box('op2',(X*.22,1.1,.3),(gy,dk,wh)[(i+k)%3],(x,y-.32*C_(th),z-.32*S_(th)),bev=.08); q.rotation_euler=(th+math.pi/2,0,0)
    for x in np.linspace(-X,X,6): tube('orb',[(x,(R_-.15)*C_(t),zc+(R_-.15)*S_(t)) for t in np.linspace(math.radians(118),math.radians(-74),26)],.24,dk)
    box('ofl',(2*X,10,.3),pt('#8E98AA',.9,.6),(0,1.0,.35),bev=.05); [box('ogr',(2*X,.14,.06),dk,(0,y,.52),bev=0) for y in np.arange(-3.4,6,1.1)]
    for s in(-1,1): revolve('ocap',[(.001,0),(7.3,0),(7.3,.4),(.001,.4)],gy,None,48).__setattr__('rotation_euler',(0,s*math.pi/2,0)); D.objects[-1].location=(0,0,0) if 0 else D.objects[-1].location
    for o in [o for o in D.objects if o.name.startswith('ocap')]: i=0 if o.name=='ocap' else 1; o.location=((X+.1)*(-1 if i==0 else 1),0,zc)
    [revolve('ohat',[(1.9,0),(2.5,0),(2.5,.3),(1.9,.3)],org,None,40) for _ in(0,1)]; hh=[o for o in D.objects if o.name.startswith('ohat')]; [(setattr(o,'location',(s*(X-.25),0,zc)),setattr(o,'rotation_euler',(0,math.pi/2,0))) for o,s in zip(hh,(-1,1))]
    # the window, the earth
    box('owf',(8.6,.7,6.2),dk,(-1.5,6.55,7.0),bev=.5); face_quad('owq',(-1.5,6.12,7.0),7.6,5.2,'S',picture('earthq',earth_img(),emit=1.15)); [box('owm',(.18,.2,5.2),dk,(-1.5+x,6.06,7.0),bev=.03) for x in(-1.3,1.3)]; [sphere('obt',.12,gy,None,(-1.5+4.05*C_(a)*(1/max(abs(C_(a)),abs(S_(a)))),6.15,7.0+2.85*S_(a)*(1/max(abs(C_(a)),abs(S_(a))))),seg=8) for a in np.arange(22)*.2856]
    # laptops, cables, bags, a plant in a bag, a flag, straps, buttons
    for x,z,c in((-9.6,6.6,'#2F6FB0'),(6.2,7.0,'#3F8F5F'),(9.4,5.2,'#8E5AA8')): box('lp',(2.4,.16,1.6),dk,(x,5.5,z),bev=.08).rotation_euler=(-.12,0,0); face_quad('lq',(x,5.36,z),2.1,1.32,'S',fl(c,.2,.9)); box('lk',(2.4,1.3,.14),gy,(x,4.8,z-1.0),bev=.05)
    for i in range(46): x=r.uniform(4.2,11.6); sphere('btn',.13,fl(r.choice(('#E2523E','#F2C23C','#4FA05A','#F6F0E2','#3F86C4')),.4,.6),None,(x,5.2-.02*i%3,r.uniform(8.8,10.4)),(1,.5,1),10)
    box('btp',(8.6,.4,2.3),dk,(7.9,5.6,9.6),bev=.15)
    for i,(p,c) in enumerate((([(-12,4.6,3.4),(-7,5.6,2.2),(-2,5.4,2.9),(3,5.6,2.0),(8,5.0,3.0),(12.4,4.0,2.2)],'#E8742A'),([(-12,3.2,11.8),(-6,3.9,12.3),(0,3.4,12.0),(6,3.8,12.4),(12,3.2,11.7)],'#3F86C4'),([(-12,4.4,10.6),(-8,4.4,11.4),(-3,4.9,10.9),(4,4.6,11.5),(12,4.3,10.8)],'#F2C23C'))): tube('cab',p,.13,fl(c,.6))
    for i in range(8): o=box('bag',(1.5,.9,1.2),pt(('#F6F0E2','#D8C9A8','#C8D4E0')[i%3],.86,.8),(-11.4+(i%4)*1.75,5.0+.2*(i%2),1.4+1.5*(i//4)),bev=.22); o.rotation_euler=(.1*S_(i),0,.12*C_(i*2)); box('bst',(1.54,.94,.16),org,(-11.4+(i%4)*1.75,5.0+.2*(i%2),1.4+1.5*(i//4)),bev=.03)
    pot(3.6,5.2,1.0,.85,3,'#D8DCE6'); [box('hdl',(2.6,.16,.16),org,(x,4.9,z),bev=.05) for x,z in((-6.4,4.3),(3.6,11.2),(10.6,7.6))]; [box('hdp',(.14,.5,.14),org,(x+q*1.2,5.1,z),bev=.03) for x,z in((-6.4,4.3),(3.6,11.2),(10.6,7.6)) for q in(-1,1)]
    li=M('olit',flat,(1.,.98,.94),.3,5.); [box('oli',(4.4,.5,.16),li,(x,1.2,zc+R_-.75),bev=.05) for x in(-8.4,0,8.4)]
    _lamp(W,'fill','AREA',(0,-1,12.6),(0,0,0),1250,(1,.98,.96),(24,8)); _lamp(W,'front','AREA',(0,-12,8),(math.radians(78),0,0),900,(.94,.96,1.),(22,10)); _lamp(W,'earth','AREA',(-1.5,5.6,7),(math.radians(-90),0,0),420,(.50,.72,1.),(7,5)); return _finish(W,(.50,.56,.72),.42)
def l_orbit(W,m): pass
# ================================================================ Walter's kitchen
def cjar(x,y,z,s=.9,seed=1):
    r=random.Random(seed); g=M('cjg',flat,hx('#A9C97E'),.12,.05); e=empty('cj'); e.location=(x,y,z); e.scale=(s,)*3; e.rotation_euler=(0,0,r.random()*6); revolve('cj',[(.001,0),(.38,0),(.43,.07),(.43,.78),(.36,.90),(.36,1.0),(.001,1.0)],g,e,22); revolve('cjl',[(.41,.98),(.41,1.14),(.37,1.18),(.001,1.18)],fl(r.choice(('#D9483A','#D9483A','#E0A326','#3F86C4')),.35),e,22); [sphere('cjp',1,fl(('#5F8F2E','#7FA83C')[i%2],.4),e,(.38*C_(i*1.9),.38*S_(i*1.9),.24+.10*(i%5)),(.07,.07,.22),8) for i in range(7)]
def pickles():
    W={}; X0,X1,Y0,Y1,H=-10,10,-11,7.5,12.; r=random.Random(21); room(X0,X1,Y0,Y1,H,'#F0C878','#EFE6D0',4.0,checker('pkf','#D9684A','#F0E2C4',2.0,.3),[('N',3.4,5.2,4.8,10.4,'win','#D9483A')],trim='#F6EEDC',ceil='#F6EEDC'); w1=wd('#9A6234','#C08A50'); tp=pt('#F4EFE2',.95,.3); gr=pt('#6FA08A',.86,.5)
    box('kc',(13.0,2.5,3.8),gr,(-3.2,6.2,1.9),bev=.06); box('kt',(13.3,2.8,.26),tp,(-3.2,6.1,3.93),bev=.05); [box('kd',(2.0,.12,3.0),pt('#83B49E',.9,.45),(-8.6+i*2.3,4.88,1.9),bev=.06) for i in range(5)]; [sphere('kn',.12,fl('#E0B050',.3,spec=.8),None,(-7.9+i*2.3,4.76,2.6),seg=10) for i in range(5)]
    box('tl',(13,.1,1.7),checker('pktl','#FFFFFF','#8FC0B4',.8),(-3.2,7.42,4.9),bev=0); box('frg',(3.2,2.8,8.8),pt('#E8574A',.94,.3),(8.2,5.9,4.4),bev=.5); tube('frh',[(6.9,4.42,5.2),(6.9,4.25,5.7),(6.9,4.25,6.6),(6.9,4.42,7.1)],.09,fl('#D8DEE4',.25,spec=.8)); tube('tap',[(3.4,6.8,4.0),(3.4,6.8,5.5),(3.4,6.0,5.6),(3.4,5.9,5.1)],.09,fl('#C9CED8',.2,spec=.8))
    box('stv',(3.0,2.5,.14),fl('#2A2A32',.35),(-7.6,6.0,4.10),bev=.04); e=empty('ket'); e.location=(-7.0,6.0,4.2); kt=pt('#3F86C4',.85,.25); revolve('kb',[(.001,0),(.62,0),(.74,.35),(.62,.85),(.3,1.05),(.08,1.12),(.001,1.2)],kt,e,28); tube('sp',[(.6,0,.35),(.95,0,.6),(1.1,0,.95)],[.12,.09,.07],kt,e); tube('hh',[(-.45,0,.9),(0,0,1.6),(.45,0,.9)],.05,fl('#2A2A32',.4),e)
    k=0      # jars: shelves, counter, fridge top, floor, window sill
    for z in(6.6,8.6,10.6):
        shelf(-5.2,6.95,z,8.6,w1)
        for x in np.arange(-9.1,-1.2,.92): k+=1; cjar(x,6.95,z+.09,.95,k)
    for x in np.arange(-4.9,2.4,.95): k+=1; cjar(x,6.5+.35*(k%2),4.06,.95,k)
    for i in range(3): k+=1; cjar(7.4+i*.85,6.0,8.8,.95,k)
    for i in range(4): k+=1; cjar(2.1+i*.86,7.0,4.90 if 0 else 4.86,.72,k)
    for i in range(12): k+=1; cjar(-9.2+.9*(i%3),-1.+1.0*(i//3),.05,1.15,k)
    table(0,0,6.6,4.0,3.9,w1,pt('#F6F0E2',.96,.85)); [box('chk',(7.12,.36,.02),fl('#5FA08F',.9),(0,q*1.1,3.99),bev=0) for q in(-1.5,-.5,.5,1.5)]; [box('chk',(.36,4.52,.021),fl('#5FA08F',.9),(q*1.1,0,3.991),bev=0) for q in(-2.5,-1.5,-.5,.5,1.5,2.5)]; W['tz']=4.0
    chair(-5.0,.4,math.pi/2,w1,2.4,cu=pt('#D9483A')); chair(5.2,1.2,-math.pi/2-.3,w1,2.4,cu=pt('#D9483A')); rug(0,-6.4,8,5,'#3F7F86','#F0E2C4','#D9684A'); pot(9.0,-3.4,0,1.1,4,'#E2A83A','big'); lampst(-8.8,-7.6,8.,'#F2D39A',False)
    tube('pn',[(0,0,H),(0,0,10.4)],.05,fl('#3A2A1E')); revolve('pnl',[(1.6,0),(.4,1.0),(.3,1.0),(1.52,0)],pt('#D9483A',.85,.5),None,36).location=(0,0,9.4); bl=M('pkb',flat,(1,.88,.62),.5,4.); sphere('pbl',.42,bl,None,(0,0,9.6),seg=16); [frame(9.95,y,z,w,h,art(q),'W','#F4F0E4') for y,z,w,h,q in((-1.4,8.2,2.6,2.0,4),(-6.2,8.4,3.0,2.3,0))]; [frame(-9.95,y,8.2,2.4,1.9,art(q),'E','#F4F0E4') for y,q in((-4.2,3),(-7.6,1))]; clock_S(W,Vector((.0,7.4,9.9)),.75)
    # a hammer, a tea towel and a handkerchief: he has tried everything
    tube('hmr',[(2.3,-1.2,4.12),(1.0,-1.5,4.12)],.09,wd('#A87A48','#CFA06A')); box('hmr',(.36,.95,.36),fl('#8E96A6',.3,spec=.7),(2.5,-1.15,4.18),bev=.05); o=box('twl',(1.5,.9,.10),fl('#F6F0E2',.9),(-2.3,-1.3,4.05),bev=.04); o.rotation_euler=(0,0,.3)
    W['skies']=dict(day=outside('sk_pk1',town_img(False,((120,184,236),(232,240,244)),51),1.25)); _lamp(W,'sun','SUN',(0,0,30),Vector((-.42,-.60,-.54)).to_track_quat('-Z','Y').to_euler(),6.,(1,.84,.60)); _lamp(W,'w1','AREA',(3.4,7.0,7.6),(math.pi/2,0,0),420,(.95,.96,1.),(5,5)); _lamp(W,'fill','AREA',(0,-3,11.4),(0,0,0),980,(1,.93,.80),(16,14)); return _finish(W,(.84,.86,1.),.32)
def l_pickles(W,m): _pick(W,'day')
# ================================================================ where the penguins live
def flz(x,y): return .16*nz2(x*.8,y*.8)+smooth_(16,44,y)*(3.2+1.6*nz2(x*.3,y*.3))-smooth_(-9,-13,y)*3.2
def floe():
    W={}; r=random.Random(5); sn=snowm(); field('fl',flz,-120,120,-13,90,130,90,sn); ic=N('icb'); g=ic.n('NewGeometry').outputs['Position']; n=ic.n('TexNoise',_Scale=.22,_Detail=7.); ic.l(g,n.inputs[0]); ic.l(ic.ramp(n.outputs[0],[(.3,hx('#7FC4E4')),(.5,hx('#BFE6F6')),(.66,hx('#F6FCFF'))]),ic.p.inputs['Base Color']); ic.set(Roughness=.22)
    field('fle',lambda x,y:-3.6+3.5*smooth_(-14.6,-12.4,y)+.5*nz2(x*2.4,y*3),-120,120,-15,-12,200,12,ic.m)
    def berg(x,y,z,w,h,sd):
        q=random.Random(sd); m=11; V=[]; L=[(0,1.12),(.18,1.0),(.55,.72),(.82,.44),(1.,.16)]
        for zz,k in L: V+=[(x+w*k*(1+.22*S_(i*2.3+sd+zz*3))*C_(i/m*6.283),y+w*.7*k*(1+.2*C_(i*1.7+sd))*S_(i/m*6.283),z+h*zz*(1+.10*S_(i*1.9+sd))) for i in range(m)]
        mesh('brg',V+[(x+.05*w,y,z+h*1.08)],[(j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i) for j in range(len(L)-1) for i in range(m)]+[((len(L)-1)*m+i,(len(L)-1)*m+(i+1)%m,len(L)*m) for i in range(m)],ic.m,None,False)
    for i,(x,y,w,h) in enumerate(((-34,-46,14,17),(30,-60,20,25),(4,-96,26,30),(-80,-84,24,22),(78,-90,28,34),(-22,30,7,9),(26,26,6,8),(-46,40,12,16),(48,44,14,19),(8,52,12,14))): berg(x,y,-3.6 if y<0 else flz(x,y)-.6,w,h,i)
    for i in range(20): a=r.uniform(-60,60); sphere('plt',1,sn,None,(a,r.uniform(-60,-19),-3.5),(r.uniform(2,6),r.uniform(1.4,3.4),.32),16)
    for i in range(26): x,y=r.uniform(-40,40),r.uniform(-8,24); sphere('lmp',1,sn,None,(x,y,flz(x,y)+.05),(.5+1.2*r.random(),.4+.8*r.random(),.25+.4*r.random()),12) if math.hypot(x,y)>7 else None
    W['skies']=dict(day=skydome('fld',[(0,(70,150,232)),(.6,(170,214,244)),(1,(255,240,220))],1.15,(255,255,255),41,R=230,z1=150)); W['sea']=dict(z=-3.7,amp=.16,deep='#0F5F92',top='#3FB4CC',sky='#D6EEF8',foam=.5,lines=.6,dir=-.4); sun(W,(.52,.40,-.50),5.2,(1.,.90,.74)); return _finish(W,(.66,.78,1.),.95)
def l_floe(W,m): _pick(W,'day')
# ================================================================ the volcano
def crz(x,y):
    q=math.hypot(x,y-36); inn=smooth_(29,25.5,q); rim=(1.2+15*smooth_(6,58,y)+3.5*abs(S_(x*.21+y*.13)))*smooth_(27,33,q)*(1-.8*smooth_(44,100,q)); pl=smooth_(11,6,math.hypot(x*.7,y+2)); z=(rim+.9*nz2(x*1.3,y*1.3)*smooth_(27,32,q)-smooth_(46,110,q)*18)*(1-pl); return z*(1-inn)-9*inn
def crater():
    W={}; r=random.Random(7); rk=rocky('crk','#1E1618','#3A2A2A','#5E4438',.42,.95,1.1); field('crf',crz,-120,120,-60,130,170,150,rk)
    m=N('lava'); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=.30,_Detail=8.,_Roughness=.7); m.l(g,n.inputs[0]); v=m.n('TexVoronoi',_Scale=.24); v.feature='DISTANCE_TO_EDGE'; m.l(g,v.inputs[0]); a=m.n('Math',operation='SUBTRACT'); m.l(n.outputs[0],a.inputs[0]); m.l(v.outputs[0],a.inputs[1]); rp=m.ramp(a.outputs[0],[(.10,(.10,.012,.006)),(.30,(.75,.07,.01)),(.46,(1.,.34,.03)),(.60,(1.,.80,.22))]); m.l(rp,m.p.inputs['Base Color']); m.l(rp,m.p.inputs['Emission Color']); m.p.inputs['Emission Strength'].default_value=1.25
    field('lav',lambda x,y:-3.2+.35*nz2(x*2,y*2),-31,31,5,67,50,50,m.m); [tube('lvf',[(x,y,crz(x,y)+.12) for x,y in P],.42,m.m) for P in([(9,6),(12,0),(11,-7),(15,-14),(14,-22)],[(-13,8),(-15,1),(-12,-6),(-17,-15)])]
    for i in range(60): x,y=r.uniform(-40,40),r.uniform(-24,14); q=r.uniform(.4,1.7); math.hypot(x*.7,y+3)>8 and sphere('crs',1,rk,None,(x,y,crz(x,y)),(q,q*.8,q*.8),12).__setattr__('rotation_euler',(r.random(),r.random(),r.random()))
    W['skies']=dict(day=skydome('crd',[(0,(34,16,40)),(.45,(110,34,40)),(.75,(226,92,44)),(1,(255,176,84))],1.05,(90,50,58),45,R=230,z1=150)); sun(W,(.2,.7,-.5),1.2,(1.,.55,.36)); _lamp(W,'glow','AREA',(0,30,1.5),(math.radians(-60),0,0),16000,(1.,.36,.08),(40,30)); _lamp(W,'front','AREA',(0,-22,12),(math.radians(60),0,0),5200,(1.,.66,.52),(20,12)); return _finish(W,(.56,.28,.28),.55)
def l_crater(W,m): _pick(W,'day')
_add('orbit',orbit,l_orbit,.30); _add('pickles',pickles,l_pickles); _add('floe',floe,l_floe,-.05,1); _add('crater',crater,l_crater,.0,1)
