"""Places of 'speed' (a watch that sets how fast you run), free for every later film.
sportday   the school's sports day on a meadow: six chalk lanes from x=-44 (start) to x=52 (finish arch), stands with people, tents, bunting, balloons, hills; day
rails      a long straight railway (y=0) with masts and wires, a country road beside it (y=-17), fields, hills, a village, a small station at x=112 (platform y=-9..-3.4, bench, clock); day gold"""
from kitbox import *
from sets import _lamp,_finish
from land import _pick,_set,_bg,_add
from coast import rocky,slabs,worn,field,nz2,tufts
from dream import crowdpic,quad_
import land,math,random,places
import numpy as np
SX0,SX1=-44.,52.; LANES=[-7.5+3.*i for i in range(6)]
def bunting(P,Q,n=14,sag=1.6,seed=1):
    P,Q=np.array(P,float),np.array(Q,float); f=lambda t:P+(Q-P)*t-np.array([0,0,sag*4*t*(1-t)]); tube('bns',[tuple(f(t)) for t in np.linspace(0,1,12)],.035,fl('#F6F1E4',.6)); d=(Q-P)/np.linalg.norm(Q-P)
    for i in range(n): c=f((i+.5)/n); mesh('bnf',[tuple(c-d*.42),tuple(c+d*.42),tuple(c-np.array([0,0,1.15]))],[(0,1,2)],fl(('#E2453C','#F7C23C','#3F86C4','#4FA05A','#F0803C','#8E5AA8')[(i+seed)%6],.7),None,False)
def tentb(x,y,w,d,h,c1,c2,rot=0.):
    e=empty('tnt'); e.location=(x,y,0); e.rotation_euler=(0,0,rot); [tube('tnp',[(sx*w/2,sy*d/2,0),(sx*w/2,sy*d/2,h)],.13,fl('#E9EDF4',.4),e) for sx in(-1,1) for sy in(-1,1)]; n=8
    for s in(-1,1):
        for i in range(n): a,b=-w/2-.4+i*(w+.8)/n,-w/2-.4+(i+1)*(w+.8)/n; m=fl(c1 if i%2 else c2,.75); mesh('tnr',[(a,s*(d/2+.4),h),(b,s*(d/2+.4),h),(b,0,h+2.6),(a,0,h+2.6)],[(0,1,2,3)],m,e,False); mesh('tnv',[(a,s*(d/2+.4),h),(b,s*(d/2+.4),h),(b,s*(d/2+.42),h-.7),((a+b)/2,s*(d/2+.42),h-1.05),(a,s*(d/2+.42),h-.7)],[(0,1,2,3,4)],m,e,False)
    box('tnt2',(w-1.6,1.8,.2),fl('#F6F2EA',.6),(0,-d/2+1.4,3.2),e,.05); box('tnt3',(w-1.6,1.9,2.4),fl(c1,.8),(0,-d/2+1.4,1.95),e,.04); r=random.Random(int(x*3+y)); [sphere('tno',.30,fl(r.choice(('#F0803C','#E2453C','#F2C23C','#6FAE4A')),.45),e,(-w/2+1.6+i*.72,-d/2+1.2+.3*(i%2),3.6),seg=12) for i in range(int((w-2.6)/.72))]
def hill(name,x,y,r,h,c1,c2): o=sphere(name,1,M(name+'m',paint,hx(c1),hx(c2),.95,.06),None,(x,y,-2),(r,r*.62,h),28); return o
def flagp(x,y,h,c): tube('fgp',[(x,y,0),(x,y,h)],.10,fl('#E9EDF4',.4)); mesh('fgf',[(x+.1,y,h-.2),(x+1.7,y+.3,h-.35),(x+3.3,y-.1,h-.15),(x+3.3,y-.1,h-2.1),(x+1.7,y+.3,h-2.3),(x+.1,y,h-2.15)],[(0,1,4,5),(1,2,3,4)],fl(c,.7),None,False)
def sportday():
    W={}; r=random.Random(5); ground('sdg','#5DA345','#76BC55',420,320,0,20,-.12,.12); [box('sdm',(420,7,.02),M('sdmw',paint,hx('#6DB24E'),hx('#83C862'),.95,.2),(0,-60+i*14,-.012),bev=0) for i in range(5)]
    X0,X1=SX0-14,SX1+16; box('trk',(X1-X0,19.6,.06),worn('trkm','#C4623C','#A24A2C',.42,1.1,.9),((X0+X1)/2,0,.0),bev=0); wl=fl('#FBF8F0',.85)
    for i in range(7): box('lnl',(X1-X0-2,.17,.03),wl,((X0+X1)/2,-9+3*i,.045),bev=0)
    box('lns',(.34,18.2,.03),wl,(SX0,0,.05),bev=0); [box('lnf',(.75,.75,.03),wl if (i+j)%2 else fl('#22222C',.8),(SX1+.38+.75*j,-8.62+.75*i,.05),bev=0) for i in range(24) for j in range(2)]
    for i,y in enumerate(LANES): im=PI.new('RGBA',(200,260),(196,98,60,255)); d=ImageDraw.Draw(im); d.text((100,130),str(i+1),font=FT('latin',230),fill=(251,248,240),anchor='mm'); quad_('nmq',[(SX0-1.2,y+.9,.07),(SX0-1.2,y-.9,.07),(SX0-3.5,y-.9,.07),(SX0-3.5,y+.9,.07)],picture('lnn%d'%i,im.convert('RGB')))
    # start: blocks; finish: an arch with a banner
    [ (box('stb',(1.1,.28,.16),fl('#2A2E3A',.5),(SX0-1.0,y,.12),bev=.03),[box('stb2',(.5,.5,.55),fl('#E8B03A',.5),(SX0-.75-.75*k,y+q*.34,.36),bev=.06) for k,q in enumerate((-1,1))]) for y in LANES if y!=LANES[3]]
    ar=pt('#E2453C',.9,.5); [box('fap',(1.5,1.5,15),ar,(SX1+.8,s*11.2,7.5),bev=.12) for s in(-1,1)]; [box('fab',(1.9,1.9,.9),pt('#F7F2E6'),(SX1+.8,s*11.2,.45),bev=.08) for s in(-1,1)]; box('fat',(1.7,24.4,4.2),ar,(SX1+.8,0,15.4),bev=.12); [face_quad('faq',(SX1+.8+s*.9,0,15.4),21.6,3.2,'E' if s>0 else 'W',board('FINISH',21.6,3.2,(255,250,238),(34,36,60),'latin',.74)) for s in(-1,1)]
    [sphere('bal',.85,fl(('#E2453C','#F7C23C','#3F86C4','#F6F1E4','#4FA05A')[i%5],.25,spec=.7),None,(SX1+.8+r.uniform(-.7,.7),(-12.2+i*24.4/19),17.9+.55*math.sin(i*2.1)),(1,1,1.12),14) for i in range(20)]
    # people behind the ropes, both sides
    cp=[picture('sds%d'%i,crowdpic(3200,800,i+21),emit=.04) for i in range(2)]; ct=pt('#EFE6D2',.9); wb=wd('#8A5A30','#B07A45')
    for i in range(4):
        x=-66+i*44; quad_('sdq',[(x,24,2.2),(x+43,24,2.2),(x+43,40,13.2),(x,40,13.2)],cp[i%2]); box('sdw',(43.4,.8,2.4),pt(('#3F86C4','#E2453C','#4FA05A','#F0B23C')[i],.9),(x+21.5,23.5,1.2),bev=.05); [box('sdb',(43,.5,.3),wb,(x+21.5,24.2+j*2.6,2.3+j*1.78),bev=0) for j in range(0)]; box('sdt',(43.4,.6,14),ct,(x+21.5,40.4,7),bev=.05)
    for s,y in((1,15),(-1,-15)):
        for i in range(27): x=-62+i*4.8; tube('rpp',[(x,y,0),(x,y,2.9)],.10,fl('#F6F1E4' if i%2 else '#E2453C',.6))
        [tube('rpr',[(-62+i*4.8+k*1.2,y,z-.16*math.sin(math.pi*k/4)) for i in range(26) for k in range(4)],.05,fl('#F6F1E4',.6)) for z in(2.75,1.5)]
    [bunting((-62+i*26,21.5,11.5),(-36+i*26,21.5,11.5),13,1.9,i) for i in range(5)]; [tube('bnp',[(-62+i*26,21.5,0),(-62+i*26,21.5,12)],.14,fl('#F6F1E4',.5)) for i in range(6)]
    [bunting((-62+i*30,-22,10.5),(-32+i*30,-22,10.5),14,1.9,i+2) for i in range(4)]; [tube('bnp',[(-62+i*30,-22,0),(-62+i*30,-22,11)],.14,fl('#F6F1E4',.5)) for i in range(5)]
    for x,y,w,a,b in((-52,-32,13,'#E2453C','#FBF6EA'),(-30,-34,13,'#3F86C4','#FBF6EA'),(-6,-33,13,'#F0B23C','#FBF6EA'),(20,-34,13,'#4FA05A','#FBF6EA'),(46,-32,13,'#8E5AA8','#FBF6EA')): tentb(x,y,w,8,8,a,b,math.pi)
    [flagp(x,y,17,c) for x,y,c in((-70,18,'#E2453C'),(-70,8,'#F7C23C'),(-70,-8,'#3F86C4'),(-70,-18,'#4FA05A'),(70,20,'#E2453C'),(70,-20,'#3F86C4'))]
    # podium and the table with the cups
    for i,(y,h) in enumerate(((-20.5,1.9),(-23.7,1.3),(-17.3,.9))): box('pdm',(3.4,3.1,h),pt('#F7F2E6'),(64,y,h/2),bev=.06); face_quad('pdn',(62.24,y,h*.55),1.0,min(1.,h*.7),'W',board('123'[i],1.0,min(1.,h*.7),(247,242,230),(226,69,60),'latin',.9))
    # school, trees, hills
    box('sch',(74,16,20),pt('#EBC98C'),(-10,72,10),bev=.1); box('schr',(77,18,1.4),pt('#C8503C',.85),(-10,72,20.6),bev=.1); [ (box('scw',(4.6,.3,4.),pt('#F6EEDC',.95),(-42+i*7.1,63.9,5.2+j*9),bev=.04),face_quad('scq',(-42+i*7.1,63.7,5.2+j*9),4.0,3.4,'S',picture(f'win_class{(i+j*5)%12}',people_img((i+j*5)%12,520,430),emit=.35))) for i in range(10) for j in(0,1)]; face_quad('scn',(-10,63.6,18.2),20,2.4,'S',board('SPORTS DAY',20,2.4,(38,84,112),(255,244,214),'latin',.66))
    [treeb(x,y,s,int(abs(x*3+y))) for x,y,s in((-84,46,1.6),(-70,58,1.8),(44,52,1.7),(58,62,1.9),(74,48,1.6),(90,34,1.7),(-92,20,1.6),(96,6,1.6),(100,-18,1.7),(-90,-14,1.5),(-86,-40,1.7),(-62,-52,1.6),(-34,-56,1.5),(-8,-54,1.7),(18,-56,1.5),(44,-54,1.7),(72,-46,1.6),(94,-44,1.8))]
    for i,(x,y,R_,h) in enumerate(((-130,150,90,34),(-20,170,110,44),(110,150,95,36),(170,60,60,24),(-180,60,64,26),(160,-120,80,26),(-150,-130,90,28),(0,-160,120,30))): hill('sdh%d'%i,x,y,R_,h,'#6FA85C','#8CC070')
    W['skies']=dict(day=skydome('sdsk',[(0,(62,146,236)),(1,(206,232,248))],1.1,(253,253,255),31,R=230,z1=150)); sun(W,(-.46,.50,-.64),5.5); return _finish(W,(.62,.76,.95),.95)
def l_sportday(W,m): pass
# ================================================================ the railway
STX=112.
def rails():
    W={}; r=random.Random(8); ground('rwg','#7FB04C','#98C45E',900,700,40,40,-.35,.05); cols=['#E0B84E','#8CC05A','#C9A444','#6FAE4A','#D8C46A','#5F9F48']
    # fields as a patchwork, with furrows
    k=0
    for j,(y0,y1) in enumerate(((16,48),(50,92),(94,150),(-66,-30),(-120,-68),(-190,-122))):
        x=-250+j*13
        while x<330:
            w=r.uniform(38,72); c=cols[(k*5+j)%6]; k+=1; m=N('fld%d'%k); g=m.n('NewGeometry').outputs['Position']; wv=m.n('TexWave',_Scale=(.34 if j in(0,3) else .22),_Distortion=1.2); m.l(g,wv.inputs[0]); a=hx(c); m.l(m.ramp(wv.outputs[0],[(.25,tuple(v*.80 for v in a)),(.75,tuple(min(1,v*1.06) for v in a))]),m.p.inputs['Base Color']); m.set(Roughness=.95); box('fdb',(w-1.6,y1-y0-1.6,.5 if c in('#E0B84E','#C9A444','#D8C46A') else .16),m.m,(x+w/2,(y0+y1)/2,-.14),bev=0); x+=w
    # the line: ballast, sleepers, rails, masts, wires
    L0,L1=-230,300; box('blb',(L1-L0,11,.9),rocky('blm','#857C74','#9C938A','#B4ABA0',.9,.95,.7),((L0+L1)/2,0,.1),bev=.4); rl=fl('#9298A4',.22,spec=.9); sl=wd('#5A4030','#75553C','Y'); [box('rwr',(L1-L0,.24,.42),rl,((L0+L1)/2,q*2.2,.95),bev=.03) for q in(-1,1)]; [box('rws',(.85,6.8,.3),sl,(L0+i*2.3,0,.62),bev=.03) for i in range(int((L1-L0)/2.3))]
    ms=fl('#5F7F74',.45)
    for i in range(18): x=-200+i*28; tube('msp',[(x,6.6,0),(x,6.6,15.6)],.24,ms); tube('msa',[(x,6.6,13.4),(x,-.2,14.0)],.12,ms); tube('msa',[(x,6.6,15.0),(x,2.6,13.7)],.07,ms); revolve('msi',[(.001,0),(.22,.05),(.12,.2),(.22,.35),(.12,.5),(.001,.55)],fl('#8A4A32',.35),None,14).location=(x,5.7,13.4)
    [tube('wir',[(-200+28*(i+t),0,z-(sg*4*t*(1-t))) for i in range(17) for t in(0,.25,.5,.75)],.05,fl('#3A3F48',.4)) for z,sg in((14.0,1.3),(12.6,.05))]
    # the road with its white line, reflectors, a fence, flowers
    box('rrd',(560,11,.12),M('rrdm',paint,hx('#565862'),hx('#6C6E78'),.85,.4),(30,-17,-.02),bev=0); [box('rrl',(5,.3,.02),fl('#F4F0E4',.7),(-240+i*10,-17,.055),bev=0) for i in range(56)]; [box('rre',(560,.22,.02),fl('#F4F0E4',.7),(30,-17+q*4.9,.055),bev=0) for q in(-1,1)]
    for i in range(56): x=-240+i*10; box('rpo',(.28,.28,2.0),fl('#F6F3EC',.6),(x,-23.6,1.0),bev=.05); box('rpq',(.30,.30,.36),fl('#E2453C',.5),(x,-23.6,1.62),bev=.03)
    fw=wd('#8A6A48','#AC8A62'); [box('fnp',(.34,.34,3.1),fw,(-120+i*6,9.6,1.4),bev=.04) for i in range(60) if not 96<-120+i*6<132]; [box('fnr',(210,.14,.36),fw,(-9,9.4,z),bev=.02) for z in(1.5,2.6)]
    [sphere('pop',.26,fl(('#E2453C','#F7F2E6','#F7C23C')[r.randrange(3)],.7),None,(r.uniform(-130,160),r.choice((r.uniform(-29,-24.6),r.uniform(-11.4,-7.6),r.uniform(10.5,15))),.75),seg=8) for _ in range(520) ] if 1 else None
    tufts('rwt',lambda x,y:-.2,(-130,170,-11,-7.4),2600,fl('#6FAE4A',.8),(.4,1.1),3); tufts('rwt2',lambda x,y:-.2,(-130,170,-29,-24.4),2600,fl('#84BC56',.8),(.4,1.2),4); tufts('rwt3',lambda x,y:-.2,(-130,96,10,16),2400,fl('#7CB650',.8),(.5,1.3),5)
    # poplars, trees, a village with a church, hills, a windmill of today
    [ (revolve('ppt',[(.001,0),(.4,0),(.3,3),(.001,3)],wd('#6B4A30','#80603F'),None,10).__setattr__('location',(x,y,0)),sphere('ppl',1,pt(('#4F8F3E','#5FA34A','#447F38')[i%3],.8),None,(x,y,10.5),(2.1,2.1,8.6),18)) for i,(x,y) in enumerate([(-110+j*17,49) for j in range(9)]+[(70+j*15,-67) for j in range(8)]+[(-150+j*14,-67) for j in range(6)])]
    [treeb(x,y,s,int(abs(x*2+y))) for x,y,s in((-64,-31,1.5),(-28,-34,1.7),(22,-32,1.5),(58,-36,1.6),(146,-32,1.5),(-86,20,1.6),(4,22,1.3),(52,20,1.7),(150,22,1.6),(180,18,1.5))]
    for i,(x,y,w,h,c) in enumerate(((-40,118,14,9,'#F2E2C4'),(-20,126,12,8,'#E8C8A8'),(0,116,16,10,'#F6EAD4'),(24,124,12,8,'#E2B89A'),(42,114,15,9,'#F2E2C4'),(64,122,13,9,'#EAD4B0'),(-60,122,13,8,'#E8C8A8'))): box('vlh',(w,11,h),pt(c,.92),(x,y,h/2),bev=.05); mesh('vlr',[(x-w/2-.8,y-6.4,h),(x+w/2+.8,y-6.4,h),(x+w/2+.8,y+6.4,h),(x-w/2-.8,y+6.4,h),(x-w/2-.8,y,h+5.4),(x+w/2+.8,y,h+5.4)],[(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],pt('#B5533C',.86),None,False); [box('vlw',(1.7,.2,2.2),fl('#4A5A78',.3),(x+q*w*.27,y-5.6,h*.5),bev=.03) for q in(-1,1)]
    box('vlt',(7,7,24),pt('#F2E6CE',.93),(12,132,12),bev=.08); mesh('vlu',[(8,128,24),(16,128,24),(16,136,24),(8,136,24),(12,132,40)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pt('#5F6F88',.8),None,False)
    for i,(x,y,R_,h) in enumerate(((-190,230,120,46),(-40,260,150,60),(130,240,130,50),(280,190,110,42),(-320,140,100,38),(-160,-250,130,40),(60,-270,160,46),(260,-230,120,38),(380,20,90,36),(-380,-30,90,34))): hill('rwh%d'%i,x,y,R_,h,'#6E9F66','#8DB97C')
    # the station
    st=pt('#E9D9BC',.92); pv=slabs('stpv','#C9BCA4','#B8AA92',2.2,3.2); x=STX; box('spl',(64,7.4,2.3),pv,(x,-8.0,.9),bev=.06); box('spe',(64,.7,.14),fl('#F2C23C',.6),(x,-4.75,2.1),bev=.02); wt=pt('#F7F0E0',.95,.5)
    if 1:      # stands north of the line, looks to the south
        y=9.5; box('sph',(30,9,11),pt('#D98A5C',.9),(x+2,y+6.5,5.5),bev=.08); mesh('spr',[(x-14,y+.6,11),(x+18,y+.6,11),(x+18,y+12.4,11),(x-14,y+12.4,11),(x-11,y+6.5,16.5),(x+15,y+6.5,16.5)],[(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],slabs('sprm','#5F6F88','#6F8098',.8,1.4),None,False); [ (box('spw',(3.4,.3,4.6),wt,(x-10+i*6,y+1.9,5.6),bev=.05),face_quad('spwq',(x-10+i*6,y+1.7,5.6),2.8,4.0,'S',picture('win_home0%d'%(i%12),people_img(i+5,360,480,what='home'),emit=.35))) for i in range(5) if i!=2]; box('spd',(3.8,.4,7.4),wd('#2F5F6A','#3F7F88','Z'),(x+2,y+1.9,3.8),bev=.06)
        face_quad('spn',(x+2,y+1.55,9.6),12,1.7,'S',board('SUNNY HILL',12,1.7,(38,84,112),(255,244,214),'latin',.66)); from places import clock_S; clock_S(W,Vector((x+2,y+1.5,13.6)),1.35); box('spc',(3.6,1.2,3.6),wt,(x+2,y+2.2,13.6),bev=.1)
    for q in(-20,-7,6,19): pl=pt('#2F6F78',.85,.4); tube('pcp',[(x+q,-10.6,2),(x+q,-10.6,11.6)],.26,pl); tube('pca',[(x+q,-10.6,9.6),(x+q,-7.4,11.3)],.12,pl)
    box('pcr',(50,7.6,.4),pt('#C8503C',.85,.5),(x,-8.4,12.0),bev=.06); [box('pct',(1.0,.12,.9),wt if i%2 else pt('#C8503C',.85,.5),(x-24.5+i,-4.6,11.6),bev=.03) for i in range(50)]
    for q in(-13,0,13):
        bn=wd('#8A5A30','#B07A45'); [box('sbn',(6.4,.5,.16),bn,(x+q,-10.2+i*.6,4.5),bev=.04) for i in range(3)]; [box('sbb',(6.4,.16,.5),bn,(x+q,-10.75,5.4+i*.7),bev=.04) for i in range(2)]; [box('sbl',(.22,1.9,2.4),fl('#2F4A4A',.45),(x+q+s*2.6,-9.6,3.2),bev=.04) for s in(-1,1)]
    [pot(x+q,-10.0,2.1,1.1,int(q+40)) for q in(-6.5,6.5,22)]; face_quad('spg',(x-6.5,-7.9,10.0),7,1.5,'N',board('PLATFORM 1',7,1.5,(38,84,112),(255,244,214),'latin',.62)); face_quad('spg',(x-6.5,-8.0,10.0),7,1.5,'S',board('PLATFORM 1',7,1.5,(38,84,112),(255,244,214),'latin',.62)); [box('slg',(2.2,1.2,1.7),pt(c,.82),(x+a,-9.6,2.95),bev=.2) for a,c in((17.6,'#8A5A3A'),(-18,'#4F6FA0'))]
    W['skies']=dict(day=skydome('rwsk',[(0,(66,148,236)),(1,(212,236,248))],1.1,(253,253,255),33,R=430,z1=260),gold=skydome('rwsg',[(0,(92,118,206)),(.55,(250,186,132)),(1,(255,220,160))],1.0,(255,224,190),34,R=430,z1=300)); sun(W,(-.44,.56,-.60),5.5); return _finish(W,(.62,.76,.95),.95)
def l_rails(W,m): g=m=='gold'; _pick(W,'gold' if g else 'day'); _set(W,'sun',4.8 if g else 5.5,(1,.64,.38) if g else (1,.88,.70)); W['sun'].rotation_euler=Vector((-.74,.46,-.32) if g else (-.44,.56,-.60)).to_track_quat('-Z','Y').to_euler(); _bg(W,(.74,.66,.84) if g else (.62,.76,.95),.8 if g else .95)
_add('sportday',sportday,l_sportday,-.05,1); _add('rails',rails,l_rails,-.05,1)
