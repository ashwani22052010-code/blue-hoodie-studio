"""Places of 'drop' (What if gravity stopped for ten minutes every day?), free for every later film.
square   the town's square: fountain, town hall with a clock tower (shows the shot's clock), cafe, church, houses all round; day gold storm
lostroom the lost property office: umbrellas, hats, bags, a bell on the counter; day
skytown  high in the air, the whole town as small as a toy far below; storm (rain clouds) gold (clear evening)
incloud  in the middle of a grey cloud; storm"""
from kitbox import *
from sets import _lamp,_finish
from land import _pick,_set,_bg,_add,_sky_out
import land,math,random
from coast import rocky,slabs,worn,field,nz2,crate
from farland import smooth_
TAU_=math.pi*2
def houses(L,y,face,night=False):
    for i,(x,w,h,c,s) in enumerate(L): facade(x,y,w,h,c,face,seed=int(abs(x))+i*3,shut=s,balc=bool(i%2),roof=('#B5533C','#8A4A3A','#6A6F7F')[i%3],d=12)
def side(x,y0,y1,L,s):
    """fronts that look to the east (s=1) or to the west (s=-1): windows, shutters, shop doors"""
    y=y0
    for i,(w,h,c,k) in enumerate(L):
        yc=y+w/2; wm=pt(c); tr=pt('#F2EBDC',.94,.5); box('sdh',(12,w,h),wm,(x-s*6,yc,h/2),bev=.05); box('sdr',(12.8,w+.6,.5),tr,(x-s*6,yc,h),bev=.08); box('sdt',(12.2,w+.2,1.0),pt(('#B5533C','#8A4A3A','#6A6F7F')[i%3],.85),(x-s*6,yc,h+.7),bev=.1); f='E' if s>0 else 'W'; n=max(2,int(w/4.6)); m=max(2,int((h-5)/5))
        for a in range(n):
            Y=yc+(a-(n-1)/2)*w/n
            for b in range(m):
                Z=7.6+b*(h-8)/m+.8; box('sdf',(.3,2.6,3.5),tr,(x+s*.05,Y,Z),bev=.04); face_quad('sdq',(x+s*.24,Y,Z),2.1,3.0,f,picture(f'win_home0{(i+a*2+b)%12}',people_img((i+a*2+b)%12+3,360,480,what='home'),emit=.35)); [box('sds',(.16,.9,3.2),pt(k,.8),(x+s*.12,Y+q*1.75,Z),bev=.04) for q in(-1,1)] if (a+b+i)%4 else None
            if a%2==0: box('sdd',(.4,2.8,5.6),pt(k,.75),(x+s*.1,Y,2.8),bev=.08); box('sdb',(.5,3.4,.4),tr,(x+s*.1,Y,5.8),bev=.05)
            else: box('sdv',(.3,3.0,3.4),tr,(x+s*.05,Y,3.4),bev=.05); face_quad('sdw',(x+s*.24,Y,3.4),2.6,3.0,f,fl('#9CC4D4',.15)); mesh('saw',[(x+s*.2,Y-2,6.0),(x+s*.2,Y+2,6.0),(x+s*2.4,Y+2,5.0),(x+s*2.4,Y-2,5.0)],[(0,1,2,3)],fl(('#D9483A','#2F7F8F','#F0A23C')[(i+a)%3],.8),None,False)
        y+=w
def square():
    W={}; r=random.Random(21); X=46; ground('sqg','#C9B08A','#B89C76',260,220,0,10,-.12,.2); box('sqp',(X*2,64,.2),slabs('sqs','#CDBB9C','#BBA786',2.6,3.4),(0,-2,-.02),bev=0)
    for k,(R_,c) in enumerate(((15.5,'#A88A66'),(14.6,'#D9C8A8'),(9.6,'#A88A66'),(8.8,'#CDB892'))): revolve('sqr%d'%k,[(.001,0),(R_,0),(R_,.10+.02*k),(.001,.10+.02*k)],slabs('sqc%d'%k,c,c,1.1,1.4),None,72).location=(0,6,0)
    # the fountain: two basins, a stone fish on top
    st=rocky('fst','#9A9288','#B8B0A2','#CFC8BA',.9,.9,.5); wa=fl('#5FB4D0',.05,spec=.7); revolve('fb1',[(6.4,0),(6.6,.3),(6.5,1.9),(6.9,2.1),(6.9,2.5),(6.0,2.5),(5.9,.4),(.001,.4)],st,None,60).location=(0,6,0); revolve('fw1',[(.001,1.95),(6.0,1.95)],wa,None,48).location=(0,6,0); revolve('fc1',[(.9,.3),(1.0,1.6),(.55,2.4),(.5,4.4),(.8,4.9),(3.0,5.6),(3.1,6.1),(2.7,6.1),(.6,5.5),(.35,5.6),(.4,7.2),(.001,7.3)],st,None,48).location=(0,6,0); revolve('fw2',[(.001,5.95),(2.75,5.95)],wa,None,36).location=(0,6,0); sphere('ffi',1,st,None,(0,6,7.9),(.5,.9,.7),18); mesh('fft',[(0,6.7,8.0),(0,7.7,8.8),(0,7.6,7.4)],[(0,1,2)],st,None,False)
    [tube('fjt',[(.4*math.cos(a),6+.4*math.sin(a),7.4),(1.3*math.cos(a),6+1.3*math.sin(a),7.9),(2.0*math.cos(a),6+2.0*math.sin(a),6.0)],[.07,.05,.04],fl('#D8F0F8',.05,spec=.6)) for a in np.arange(8)*TAU_/8]; [tube('fjs',[(3.0*math.cos(a),6+3.0*math.sin(a),6.0),(3.6*math.cos(a),6+3.6*math.sin(a),5.4),(4.1*math.cos(a),6+4.1*math.sin(a),2.0)],[.06,.05,.05],fl('#D8F0F8',.05,spec=.6)) for a in np.arange(12)*TAU_/12+.2]
    # town hall with the tower
    wl=worn('thw','#EAD6AC','#B8946A',.55,.6,.8); tr=pt('#F8F1E0',.95,.45); rf=slabs('thr','#8A4A3A','#A05A46',.8,1.3); Y=30; box('th',(34,14,17),wl,(0,Y+7,8.5),bev=.08); box('thc',(35.4,15,.9),tr,(0,Y+7,17.2),bev=.1); mesh('thf',[(-18,Y-.6,17.6),(18,Y-.6,17.6),(13,Y+7,23),(-13,Y+7,23),(-18,Y+15,17.6),(18,Y+15,17.6)],[(0,1,2,3),(5,4,3,2),(4,0,3),(1,5,2)],rf,None,False)
    for i in range(6):
        x=-14+i*5.6
        if abs(x)<1.: continue
        for z in(5.6,12.6): box('thwf',(3.0,.4,4.4),tr,(x,Y-.1,z),bev=.06); face_quad('thwq',(x,Y-.33,z),2.3,3.6,'S',picture('win_home0%d'%((i+int(z))%12),people_img((i+int(z))%12+3,360,480,what='home'),emit=.35)); box('thwm',(.12,.1,3.6),tr,(x,Y-.4,z),bev=.02); box('thwm',(2.3,.1,.12),tr,(x,Y-.4,z+.6),bev=.02)
    box('thd',(6.4,.6,9),tr,(0,Y-.2,4.5),bev=.1); box('thd2',(4.8,.5,7.6),wd('#5E3820','#80502E','Z'),(0,Y-.45,3.8),bev=.06); [box('ths',(9-i*.9,1.2,.45),slabs('sqst','#B5AC9C','#C8C0B0',1.,2.),(0,Y-3.6+i*1.0,.22+i*.45),bev=.05) for i in range(3)]; [revolve('thp',[(.001,0),(.62,0),(.62,.4),(.46,.6),(.42,7.4),(.62,7.8),(.62,8.2),(.001,8.2)],tr,None,28).__setattr__('location',(q*3.9,Y-1.6,1.3)) for q in(-1,1)]; box('thb',(10,3.2,.6),tr,(0,Y-1.4,9.8),bev=.08); [tube('thbl',[(-4.6+i*.92,Y-2.8,10.1),(-4.6+i*.92,Y-2.8,12.1)],.09,tr) for i in range(11)]; box('thbr',(10,.3,.3),tr,(0,Y-2.8,12.2),bev=.05)
    box('tw',(9,9,19),wl,(0,Y+4.4,26.4),bev=.08); [box('twb',(9.8,9.8,.8),tr,(0,Y+4.4,z),bev=.1) for z in(19.4,29.6,36)]; revolve('twd',[(.001,0),(3.9,0),(3.9,.35),(3.4,.35),(.001,.3)],tr,None,52).__setattr__('rotation_euler',(math.pi/2,0,0)); D.objects[-1] if 0 else None
    from places import clock_S; clock_S(W,Vector((0,Y-.35,24.6)),3.1)
    [box('twa',(.8,.8,6),tr,(q*3.9,Y+4.4+p*3.9,39.4),bev=.05) for q in(-1,1) for p in(-1,1)]; box('twt',(9.6,9.6,.7),tr,(0,Y+4.4,42.6),bev=.1); mesh('twr',[(-5.2,Y-.8,42.9),(5.2,Y-.8,42.9),(5.2,Y+9.6,42.9),(-5.2,Y+9.6,42.9),(0,Y+4.4,53)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],rf,None,False); revolve('twbl',[(.001,2.6),(.6,2.5),(1.1,1.4),(1.4,.3),(1.8,0),(1.5,0),(.001,.6)],fl('#C9963A',.25,spec=.8),None,30).location=(0,Y+4.4,38.6); tube('twv',[(0,Y+4.4,53),(0,Y+4.4,56)],.10,fl('#C9963A',.3,spec=.7))
    houses([(-29,16,20,'#E2A878','#3F7F78'),(-45,16,24,'#A8C8C0','#B8443C'),(29,16,22,'#E8C49A','#4F6FA0'),(45,16,18,'#D8A8B0','#3F7F78')],Y,'S'); houses([(-40,18,21,'#C8D4DC','#8A5A30'),(-21,18,18,'#E8D0A0','#4F6FA0'),(-2,18,23,'#D8B0A0','#3F7F78'),(17,18,19,'#B8D0B8','#B8443C'),(36,18,22,'#E8C8A8','#4F6FA0')],-36,'N')
    side(-X,-34,26,[(16,19,'#E8B890','#3F7F78'),(14,23,'#C8D8C8','#B8443C'),(16,18,'#E0C8A0','#4F6FA0'),(14,21,'#C8B8D8','#8A5A30')],1); side(X,-34,26,[(15,22,'#B8CCD8','#B8443C'),(16,18,'#F0D0A0','#3F7F78'),(14,24,'#D8A898','#4F6FA0'),(15,20,'#D0D8B8','#8A5A30')],-1)
    # cafe on the west side, flower beds, benches, lamps, trees, a stand
    for i,(x,y) in enumerate(((-34,-6),(-29,-11),(-35,-15),(-28,-2))): revolve('cft',[(.001,3.5),(1.5,3.5),(1.55,3.65),(.001,3.7)],fl('#F4F0E6',.4),None,32).location=(x,y,0); tube('cfl',[(x,y,0),(x,y,3.5)],.10,fl('#3A4256')); [chair(x+2.2*math.cos(a),y+2.2*math.sin(a),a-math.pi/2,wd('#5F8FA0','#7FB0C0'),2.4) for a in((.4,3.4) if i%2 else (1.6,4.4))]
    for x,y in((-19,16),(19,16),(-20,-20),(20,-20)): revolve('bed',[(3.2,0),(3.2,1.0),(2.8,1.0),(2.8,.8),(.001,.9)],st,None,36).location=(x,y,0); treeb(x,y,.95,int(abs(x)+y+30),.7); [sphere('bfl',.28,fl(('#E8455E','#F7C23C','#F4F0FA','#F0803C')[i%4],.7),None,(x+2.2*math.cos(i*.7),y+2.2*math.sin(i*.7),1.15),seg=10) for i in range(9)]
    for x,y in((-24,4),(24,4),(-12,-24),(12,-24)): streetlamp(x,y,.92,False,-1)
    bn=wd('#8A5A30','#B07A45')
    for x,y in((-13,-10),(13,-10)): [box('bnk',(6,.5,.16),bn,(x,y+i*.6,2.45),bev=.04) for i in range(3)]; [box('bnb',(6,.16,.5),bn,(x,y+1.7,3.2+i*.7),bev=.04) for i in range(2)]; [box('bnl',(.22,1.9,2.4),fl('#2F4A4A',.45),(x+q*2.5,y+.6,1.2),bev=.04) for q in(-1,1)]
    e=(33,-10); box('std',(8,4,3.2),wd('#8A5A30','#B07A45'),(e[0],e[1],1.6),bev=.08); [box('stp',(.3,.3,8),bn,(e[0]+q*3.8,e[1]+p*1.8,4),bev=.04) for q in(-1,1) for p in(-1,1)]; [box('sta',(1.0,5.4,.2),fl('#D9483A' if i%2 else '#F6EFE0',.8),(e[0]-4+i*1.0,e[1],8.1),bev=.03) for i in range(9)]; [sphere('stf',.36,fl(('#E2553F','#F2B23C','#6FAE4A','#F0803C')[(i//3)%4],.45),None,(e[0]-3.3+(i%9)*.8,e[1]-1.2+(i//9)*.8,3.5),seg=12) for i in range(27)]
    W['skies']=dict(day=skydome('sqd',[(0,(74,156,236)),(1,(206,232,248))],1.1,(253,253,255),18),gold=skydome('sqgl',[(0,(96,128,208)),(.55,(250,190,134)),(1,(255,218,156))],1.0,(255,226,192),19),storm=skydome('sqst',[(0,(30,36,62)),(.6,(62,72,104)),(1,(108,120,148))],.85,(80,90,120),20)); sun(W,(-.44,.52,-.62),5.4); return _finish(W,(.62,.74,.95),.95)
def l_square(W,m):
    k=m if m in('gold','storm') else 'day'; _pick(W,k); _set(W,'sun',dict(day=5.4,gold=4.7,storm=1.0)[k],dict(day=(1,.88,.68),gold=(1,.64,.38),storm=(.66,.76,1.))[k]); W['sun'].rotation_euler=Vector((-.70,.46,-.36) if k=='gold' else (-.44,.52,-.62)).to_track_quat('-Z','Y').to_euler(); _bg(W,*dict(day=((.62,.74,.95),.95),gold=((.74,.66,.84),.78),storm=((.44,.52,.74),.80))[k])
# ================================================================ things that nobody has fetched
def lostroom():
    W={}; r=random.Random(6); X0,X1,Y0,Y1,H=-13,13,-13,9,13; room(X0,X1,Y0,Y1,H,'#8FA88A','#6E4A30',4.2,checker('lrf','#D9CBB0','#7E9A8E',2.2,.25),[('W',-3,6.6,4.6,11,'win','#C8963C')],trim='#EDE2C8',ceil='#E8DEC8'); w1=wd('#6A4428','#8E6038'); w2=wd('#8A5C34','#B07C4A')
    C=['#D9483A','#2F6FB0','#F2B23C','#3F8F78','#8E5AA8','#E8743A','#2A2A36','#D9568A','#6FA6C0']
    for z in(2.0,4.6,7.2,9.8): box('lsh',(25.6,2.0,.22),w1,(0,7.9,z),bev=.05)
    [box('lsv',(.24,2.0,11),w1,(x,7.9,5.5),bev=.04) for x in(-12.6,-6.4,-.2,6.2,12.6)]; box('lsb',(25.6,.2,11),pt('#54382A'),(0,8.85,5.5),bev=0)
    for z in(2.12,4.72,7.32):
        x=-12.0
        while x<12:
            k=r.random(); c=pt(r.choice(C),.86,.7)
            if min(abs(x-q) for q in(-6.4,-.2,6.2))<.55: x+=.6; continue
            if k<.30: box('lbg',(1.5,.9,1.2),c,(x+.4,7.6,z+.6),bev=.2); tube('lbh',[(x+.0,7.6,z+1.2),(x+.1,7.6,z+1.65),(x+.7,7.6,z+1.65),(x+.8,7.6,z+1.2)],.06,c); x+=1.9
            elif k<.55: revolve('lht',[(.001,.75),(.42,.72),(.50,.12),(.95,.06),(.95,0),(.001,0)],c,None,26).location=(x+.5,7.6,z); x+=1.9
            elif k<.72: sphere('ltb',1,pt('#B07A45',.85,.9),None,(x+.4,7.6,z+.5),(.45,.4,.5),14); sphere('ltb',.34,pt('#B07A45',.85,.9),None,(x+.4,7.5,z+1.2),seg=14); [sphere('ltb',.13,pt('#B07A45',.85,.9),None,(x+.4+q*.26,7.5,z+1.5),seg=8) for q in(-1,1)]; x+=1.4
            elif k<.88: box('lbx',(1.3,1.2,.9+.6*r.random()),pt('#C9A274',.86,.9),(x+.4,7.7,z+.6),bev=.04); x+=1.7
            else: sphere('lbl',.55,c,None,(x+.4,7.6,z+.55),seg=20); x+=1.5
    # barrels and stands full of umbrellas, the counter with a bell and a big book
    for bx,by in((-10.4,4.2),(-7.2,5.0),(9.8,4.6),(10.9,1.2),(6.8,5.2)):
        revolve('lum',[(.001,0),(1.1,0),(1.25,2.6),(1.1,2.6),(.001,.2)],w2,None,28).location=(bx,by,0)
        for i in range(9): a=i*2.4; q=.75; m=fl(C[(i+int(bx))%9],.5); tube('lus',[(bx+q*.5*math.cos(a),by+q*.5*math.sin(a),.4),(bx+q*1.0*math.cos(a),by+q*1.0*math.sin(a),4.3)],[.10,.17],m); tube('luh',[(bx+q*1.0*math.cos(a),by+q*1.0*math.sin(a),4.3),(bx+q*1.05*math.cos(a),by+q*1.05*math.sin(a),5.0),(bx+q*1.05*math.cos(a)+.2,by+q*1.05*math.sin(a),5.25),(bx+q*1.05*math.cos(a)+.38,by+q*1.05*math.sin(a),5.0)],.07,w1)
    box('lct',(13,2.6,.35),w1,(0,-1.4,4.2),bev=.08); box('lcf',(12.6,2.2,4.0),w2,(0,-1.4,2.05),bev=.05); [box('lcp',(2.7,.12,2.8),w1,(-4.8+i*3.2,-2.55,2.1),bev=.05) for i in range(4)]; revolve('lbe',[(.001,.45),(.12,.42),(.36,.22),(.42,0),(.001,0)],fl('#E0B050',.2,spec=.8),None,24).location=(3.6,-1.8,4.38); box('lbk',(2.4,1.7,.3),pt('#7A2F34'),(-1.6,-1.5,4.5),bev=.05); box('lbk',(2.2,1.5,.1),pt('#F6EFDC'),(-1.6,-1.5,4.7),bev=.03)
    box('lsg',(9,.3,1.8),w1,(0,7.0,11.9),bev=.1); face_quad('lsq',(0,6.8,11.9),8.4,1.4,'S',board('LOST THINGS',8.4,1.4,(47,82,96),(255,240,200),'kalam-latin-700',.62)); tube('lcd',[(0,-1,13),(0,-1,10.8)],.05,w1); revolve('lcs',[(1.7,0),(.5,1.1),(.45,1.1),(1.6,0)],pt('#3F7F6A',.9,.5),None,36).location=(0,-1,9.8); sphere('lcb',.42,M('lrbl',flat,(1.,.80,.46),.3,5.),None,(0,-1,10.0),seg=16)
    _sky_out(W,dict(day=(town_img(seed=61),1.2,(0,0)))); _lamp(W,'sun','SUN',(0,0,30),Vector((.74,.26,-.56)).to_track_quat('-Z','Y').to_euler(),5.5,(1,.84,.60)); _lamp(W,'hng','POINT',(0,-1.4,9.0),(0,0,0),900,(1,.78,.48),(.7,)); _lamp(W,'fill','AREA',(0,-4,12.4),(0,0,0),900,(1,.93,.84),(20,14)); return _finish(W,(.80,.82,.92),.32)
def l_lost(W,m): _pick(W,'day')
# ================================================================ high in the air
GZ=-150.
def cloudmat():
    mt=N('cldm2'); g=mt.n('NewGeometry').outputs['Position']; n=mt.n('TexNoise',_Scale=.30,_Detail=6.); mt.l(g,n.inputs[0]); mt.l(mt.ramp(n.outputs[0],[(.3,(.82,.86,.95)),(.65,(1,1,1))]),mt.p.inputs['Base Color']); mt.set(Roughness=1.); mt.p.inputs['Emission Color'].default_value=(.80,.86,1.,1); mt.p.inputs['Emission Strength'].default_value=.10; return mt.m
def puffs(L,ml):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); b=bpy.context.object; bd=b.data; D.objects.remove(b); bd.materials.append(ml); [p.__setattr__('use_smooth',True) for p in bd.polygons]; r=random.Random(2)
    for i,(x,y,z,s) in enumerate(L): o=link(D.objects.new('cp%d'%i,bd)); o.location=(x,y,z); o.scale=(s*r.uniform(.9,1.3),s*r.uniform(.85,1.2),s*.74); o.rotation_euler=(0,0,r.random()*6)
def bank_(x,y,z,s,seed): r=random.Random(seed); return [(x+r.uniform(-1,1)*s*1.8,y+r.uniform(-1,1)*s*1.2,z+r.uniform(-.25,.4)*s,s*r.uniform(.5,1.)) for _ in range(11)]
def skytown():
    W={}; r=random.Random(33); G=GZ; gm=M('stg',paint,hx('#5E9A48'),hx('#9CC862'),.95,.03); box('stgr',(1100,1100,1),gm,(0,0,G-.6),bev=0)
    for i in range(46): x,y=r.uniform(-420,420),r.uniform(-420,420); math.hypot(x,y)>95 and box('stf',(r.uniform(40,90),r.uniform(30,70),.6),pt(('#C9B45A','#7FB04A','#A8C860','#B8904E','#6A9E44')[i%5],.9,.95,.05),(x,y,G+.02*i),bev=0).__setattr__('rotation_euler',(0,0,r.uniform(-.5,.5)))
    rd=pt('#8A8A92',.95); [box('str',(900,5,.5),rd,(0,y,G+1),bev=0) for y in(-34,40)]; [box('str',(5,900,.5),rd,(x,0,G+1.05),bev=0) for x in(-46,30)]; box('stq',(40,40,.6),pt('#D9C8A8',.95),(-8,4,G+1.2),bev=0)
    n=44; P=[(-430+i*860/n,150+46*math.sin(i*.33)) for i in range(n+1)]; mesh('strv',[(x,y+q*11,G+1.3) for x,y in P for q in(-1,1)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],fl('#5FA8C8',.1,spec=.6),None,False)
    C=['#E2A878','#8FB7B0','#E8C070','#C98A78','#A8C08A','#F0D0A0','#B8A8D0','#D8B0A0','#C8D4DC']; R_=['#B5533C','#8A4A3A','#A8543E','#6A6F7F']
    for i in range(330):
        a=r.random()*TAU_; q=22+118*r.random()**.8; x,y=-8+q*math.cos(a),4+q*math.sin(a)*.9
        if min(abs(y+34),abs(y-40))<6 or min(abs(x+46),abs(x-30))<6 or 128<y<176: continue
        w,d,h=r.uniform(6,11),r.uniform(6,10),r.uniform(6,14); g_=G+1; box('sth',(w,d,h),pt(r.choice(C),.92),(x,y,g_+h/2),bev=0); mesh('sto',[(x-w/2-.4,y-d/2-.4,g_+h),(x+w/2+.4,y-d/2-.4,g_+h),(x+w/2+.4,y+d/2+.4,g_+h),(x-w/2-.4,y+d/2+.4,g_+h),(x-w/2,y,g_+h+4),(x+w/2,y,g_+h+4)],[(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],pt(r.choice(R_),.86),None,False)
    box('stt',(8,8,34),pt('#EAD6AC'),(-8,28,G+17),bev=0); mesh('stu',[(-13,23,G+34),(-3,23,G+34),(-3,33,G+34),(-13,33,G+34),(-8,28,G+46)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pt('#8A4A3A'),None,False)
    for i in range(170): x,y=r.uniform(-260,260),r.uniform(-260,260); sphere('stb',r.uniform(3,6),pt(('#2F7A34','#459A42','#5FAA4A')[i%3],.8),None,(x,y,G+3.4),seg=10)
    puffs([p for k,(x,y,z,s) in enumerate(((-90,60,-46,22),(70,90,-60,26),(-60,-70,-70,20),(110,-20,-40,22),(20,140,-30,30),(-140,-10,-24,26),(60,-110,-50,20),(-30,190,-10,34),(150,120,-14,30),(-170,130,-20,34))) for p in bank_(x,y,z,s,k)],cloudmat())
    W['skies']=dict(storm=skydome('sts',[(0,(28,34,60)),(.6,(66,76,108)),(1,(120,132,158))],.85,(84,94,124),24,R=420,z1=260),gold=skydome('sgo',[(0,(70,110,206)),(.5,(236,176,140)),(1,(255,222,160))],1.05,(255,228,196),25,R=420,z1=560)); [setattr(o,'location',(0,0,-40)) for O in W['skies'].values() for o in O]; sun(W,(-.62,.40,-.52),4.8); return _finish(W,(.72,.68,.86),.85)
def l_skytown(W,m): g=m!='storm'; _pick(W,'gold' if g else 'storm'); _set(W,'sun',4.8 if g else 1.1,(1,.68,.42) if g else (.68,.78,1.)); _bg(W,(.76,.68,.84) if g else (.42,.50,.72),.82 if g else .72)
def incloud():
    W={}; r=random.Random(9); puffs([(r.uniform(-46,46),r.uniform(6,70),r.uniform(-26,40),r.uniform(5,14)) for _ in range(120)],cloudmat()); W['skies']=dict(storm=skydome('ics',[(0,(92,102,130)),(1,(150,160,182))],.9,(120,130,156),28)); sun(W,(-.4,.5,-.7),.9,(.74,.82,1.)); return _finish(W,(.52,.60,.80),.85)
def l_incloud(W,m): _pick(W,'storm')
_add('square',square,l_square,-.05,1); _add('lostroom',lostroom,l_lost); _add('skytown',skytown,l_skytown,-.05,1); _add('incloud',incloud,l_incloud,.05,1)
