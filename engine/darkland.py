"""Places of the film 'dark' (2026-12-30, the sun does not rise):
elm (the family's street; moods day gold night = no snow; snow = night, all windows lit; out1 out2 = half of them, a quarter; dark = only the old man's lamp; dim = the lamp is orange; dawn = the sun comes back over the snow),
lampr (the old man's room with the lamp in the window: white yellow orange dawn), gymn (the school's gym with one stove: stove dawn), hill (the hill road, the whole town below: lit = many lights, no snow; dark = one lamp in the snow; dawn),
pond (a frozen lake under the stars), sunsp (space: on = the sun shines, off = it is gone).
snowed(build) puts snow on everything that looks up, in ANY place: W['snow'] are its switches (0..1)."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,math,inspect,places,dream
from places import sky_ring
from coast import rocky,worn,slabs,field,tufts,treer,nz2,rope
from farland import snowm,fir,smooth_,stat
from blinkland import pic,ground
from land import _add,_pick,_set,_bg
S_,C_=math.sin,math.cos
def stars(name,stops,emit=1.,n=1500,way=1.,seed=3,R=230,z1=330,cap=None):
    """a sky with thousands of stars and the milky way, no moon"""
    im=grad(stops,2400,900); a=np.asarray(im).astype('f4'); r=np.random.default_rng(seed)
    if way:
        y,x=np.mgrid[0:900,0:2400]; c=330+150*np.sin(x/2400*2*math.pi+.8); d=np.exp(-((y-c)/95.)**2); s=np.asarray(PI.fromarray((r.random((23,60))*255).astype('u1')).resize((2400,900),PI.BICUBIC),float)/255; s2=np.asarray(PI.fromarray((r.random((60,160))*255).astype('u1')).resize((2400,900),PI.BICUBIC),float)/255; k=(d*(.35+.9*s)*(.5+.8*s2)*way)[...,None]; a+=k*np.array([74,84,140.])
    im=PI.fromarray(np.clip(a,0,255).astype('u1')); d_=ImageDraw.Draw(im)
    for _ in range(n): x,y=r.integers(4,2396),int(900*r.random()**1.25*.93); q=r.choice((1.2,1.6,2.,2.6,3.6),p=(.34,.32,.2,.1,.04)); k=r.integers(150,256); c=((k,k,min(255,k+20)),(255,236,206),(200,220,255))[r.integers(0,3)]; d_.ellipse((x-q,y-q,x+q,y+q),fill=c)
    A=np.asarray(im).astype('f4').copy(); m=200; f=np.linspace(0,1,m)[None,:,None]; A[:,2400-m:]=A[:,2400-m:]*(1-f)+A[:,:m][:,::-1]*f; O=sky_ring(name,PI.fromarray(A.astype('u1')),emit,R,-10,z1,cap or '#%02x%02x%02x'%tuple(int(v) for v in stops[0][1])); O[-1].scale=(R/130,R/130,1); return O
def snowed(W):
    """everything that looks up gets snow; W['snow'][i].default_value = how much"""
    sky={o for O in W.get('skies',{}).values() for o in O}; W['snow']=[]
    for mt in {m for o in D.objects if o.type in('MESH','CURVE') and o not in sky for m in o.data.materials if m}:
        t=mt.node_tree; out=next((n for n in t.nodes if n.type=='OUTPUT_MATERIAL'),None)
        if not out or not out.inputs[0].links: continue
        src=out.inputs[0].links[0].from_socket; N_=t.nodes.new; g=N_('ShaderNodeNewGeometry'); s=N_('ShaderNodeSeparateXYZ'); t.links.new(g.outputs['Normal'],s.inputs[0]); ab=N_('ShaderNodeMath'); ab.operation='ABSOLUTE'; t.links.new(s.outputs[2],ab.inputs[0])
        no=N_('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.1; no.inputs['Detail'].default_value=4.; t.links.new(g.outputs['Position'],no.inputs[0]); ad=N_('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.34; t.links.new(no.outputs[0],ad.inputs[0]); t.links.new(ab.outputs[0],ad.inputs[2])
        r=N_('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=.56; r.inputs[2].default_value=.78; t.links.new(ad.outputs[0],r.inputs[0]); mu=N_('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=0.; t.links.new(r.outputs[0],mu.inputs[0])
        b=N_('ShaderNodeBsdfPrincipled'); n2=N_('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=.4; n2.inputs['Detail'].default_value=7.; t.links.new(g.outputs['Position'],n2.inputs[0]); cr=N_('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.32; cr.color_ramp.elements[0].color=(*hx('#C6D8F2'),1); cr.color_ramp.elements[1].position=.62; cr.color_ramp.elements[1].color=(*hx('#F8FBFF'),1); t.links.new(n2.outputs[0],cr.inputs[0]); t.links.new(cr.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.75
        bu=N_('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.25; t.links.new(n2.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal']); mx=N_('ShaderNodeMixShader'); t.links.new(mu.outputs[0],mx.inputs[0]); t.links.new(src,mx.inputs[1]); t.links.new(b.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],out.inputs[0]); W['snow'].append(mu.inputs[1])
    return W
def setsnow(W,k,summer=(),winter=()):
    for v in W['snow']: v.default_value=k
    for o in D.objects:
        n=o.name.split('.')[0]
        if n in summer: o.hide_render=k>.1
        if n in winter: o.hide_render=k<.1
def warmwin(pre,warm=(1.,.70,.34)):
    """pictures of windows: a warm light can be switched on behind them; returns [(material, group 0..3)]"""
    O=[]
    for mt in sorted((m for m in D.materials if m.name.startswith(pre)),key=lambda m:m.name):
        t=mt.node_tree; p=t.nodes['Principled BSDF']; im=next((n for n in t.nodes if n.type=='TEX_IMAGE'),None)
        if not im: continue
        x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1.; t.links.new(im.outputs[0],x.inputs[6]); x.inputs[7].default_value=(1,1,1,1); [t.links.remove(l) for l in list(p.inputs['Emission Color'].links)]; t.links.new(x.outputs[2],p.inputs['Emission Color']); y=t.nodes.new('ShaderNodeMix'); y.data_type='RGBA'; y.blend_type='MULTIPLY'; y.inputs[0].default_value=1.; t.links.new(im.outputs[0],y.inputs[6]); [t.links.remove(l) for l in list(p.inputs['Base Color'].links)]; t.links.new(y.outputs[2],p.inputs['Base Color']); O.append((p.inputs['Emission Strength'],x.inputs[7],len(O)%4,y.inputs[7]))
    return O
def lightwin(O,n,e=2.4,day=.22,warm=(1.,.66,.30)):
    """n of 4 groups are lit; n=None: daylight"""
    for s,c,g,b in O:
        on=n is not None and g<n; s.default_value=day if n is None else e if on else 0.; c.default_value=(1,1,1,1) if n is None else (*warm,1); b.default_value=(1,1,1,1) if n is None else (.16,.20,.34,1)
def lampglow(at,name='olg'): sphere(name,1,M(name,flat,(1.,.86,.58),.4,9.),None,at,(.62,.62,.62),20)
OL=(1.,-34.); LW=(-3.6,-33.6,7.0)      # the old man's house (middle of its front, it looks north), his lamp
def oldhouse():
    X,Y=OL; wl=worn('ohw','#8FA6A0','#5E7470',.62,.6,.9); wt=worn('oht','#E9E2CE','#A89478',.66,1.3,.6); rf=slabs('ohr','#5A5560','#44404C',.7,1.2); bl=worn('ohd','#3E5A7A','#2C405A',.6,1.2,.6)
    box('ohs',(19,11,14),wl,(X,Y-5.5,7),bev=.06); box('ohf',(19.4,11.4,1.4),rocky('ohst','#6E685E','#948A7C','#B4AA98',.6,.95,.7),(X,Y-5.5,.7),bev=.05); mesh('ohrf',[(X-11,Y+1.6,13.4),(X+11,Y+1.6,13.4),(X+11,Y-5.5,21.5),(X-11,Y-5.5,21.5),(X-11,Y-12.6,13.4),(X+11,Y-12.6,13.4)],[(1,0,3,2),(2,3,4,5)],rf,None,False); mesh('ohg',[(X+q*9.5,Y,13.9) for q in(-1,1)]+[(X+q*9.5,Y-11,13.9) for q in(-1,1)]+[(X+q*9.5,Y-5.5,20.4) for q in(-1,1)],[(0,2,4),(1,3,5)],wl,None,False); box('ohe',(22,.4,.6),wt,(X,Y+1.5,13.3),bev=.05)
    box('ohc',(2.,2.,5.4),slabs('ohcb','#8E4A38','#A85C46',.5,1.1),(X-5.5,Y-6.5,20.6),bev=.05)
    x,z=LW[0],LW[2]; w,h=6.2,5.4; box('owf',(w+.9,.5,h+.9),wt,(x,Y+.1,z),bev=.06); face_quad('owq',(x,Y+.40,z),w,h,'N',picture('oldwin',_oldwin(),emit=.3)); [box('owm',(.16,.16,h),wt,(x+q*w/3,Y+.50,z),bev=.02) for q in(-.5,.5)]; box('owm',(w,.16,.16),wt,(x,Y+.50,z+1.1),bev=.02); box('ows',(w+1.4,1.1,.3),wt,(x,Y+.65,z-h/2-.45),bev=.05); [box('owh',(1.5,.2,h+.5),bl,(x+q*(w/2+1.3),Y+.18,z),bev=.05) for q in(-1,1)]; lampglow((x,Y+.55,z+.15))
    d=X+5.0; box('odf',(5.0,.4,9.6),wt,(d,Y+.1,5.9),bev=.06); box('odr',(3.9,.5,8.7),bl,(d,Y+.16,5.55),bev=.06); [box('odp',(1.3,.1,2.4),fl('#2F4664',.5),(d+q*.85,Y+.44,zz),bev=.05) for q in(-1,1) for zz in(3.4,)]; box('odg',(2.6,.1,1.8),M('odgm',flat,(1.,.70,.34),.3,.2),(d,Y+.44,8.2),bev=.04); sphere('odk',.18,fl('#D9A84C',.25,spec=.8),None,(d-1.4,Y+.6,5.2),seg=12); [box('ost',(5.4,1.2,.42*(3-i)),slabs('osts','#8A8478','#A49C8C',1.2,2.),(d,Y+.9+i*1.05,.21*(3-i)),bev=.05) for i in range(3)]
    mesh('odc',[(d-3.2,Y+3.0,11.2),(d+3.2,Y+3.0,11.2),(d+3.2,Y,12.4),(d-3.2,Y,12.4)],[(0,1,2,3)],rf,None,False); [tube('odb',[(d+q*2.7,Y+2.8,11.2),(d+q*2.7,Y+.2,8.9)],.12,wt) for q in(-1,1)]
    box('obn',(5.0,1.3,.22),wd('#6A4A30','#8A6442'),(x-.2,Y+2.0,2.2),bev=.05); [box('obn',(.3,1.2,2.1),wd('#6A4A30','#8A6442'),(x-.2+q*2,Y+2.0,1.1),bev=.04) for q in(-1,1)]; pot(d+3.6,Y+1.6,0,1.,4,'#A8603C')
def _oldwin():
    """an old man's window: a lamp on the sill, a coat hook, shelves"""
    im=PI.new('RGB',(620,540),(206,160,104)); d=ImageDraw.Draw(im); [d.rectangle((x,0,x+22,540),fill=(196,148,94)) for x in range(0,620,58)]; d.rectangle((410,120,590,140),fill=(110,70,44)); [d.rectangle((424+i*26,72+7*(i%3),444+i*26,120),fill=c) for i,c in enumerate(((160,64,56),(70,104,130),(206,170,90),(88,120,92),(140,90,130)))]; d.rectangle((60,150,170,300),fill=(110,70,44)); d.rectangle((72,162,158,288),fill=(150,110,76)); d.polygon([(220,470),(400,470),(372,540),(248,540)],fill=(96,62,42)); d.rectangle((300,300,320,470),fill=(96,70,50)); [d.polygon([(0,0),(q,0),(q-40,540),(0,540)],fill=(236,214,170)) for q in(70,)]; d.polygon([(620,0),(550,0),(590,540),(620,540)],fill=(236,214,170)); return im
_s=inspect.getsource(dream.lane_)
def _cut(s,a,b): i=s.index(a); return s[:i]+s[s.index(b,i):]
_s=_cut(_s,"leafs('hjl'","\n    pf=wd("); _s=_s.replace("    leafs","leafs",0)
for a,b in (("def lane_(money=False):","def elm_():\n    money=False"),("(1,21,22,'#C4B8D4'),",""),("(-11,-27.6,1.0),(14,-27,1.15)","(17,-27,1.1)"),("(-34,-27,1.2)","(-34,-27,1.2),(-18.5,-26.6,1.0)")): assert a in _s,a; _s=_s.replace(a,b)
exec(compile(_s,'elm','exec'),dream.__dict__,_L:={}); elm_=_L['elm_']
SUMMER=('ltf','jfs','jfp','jfc','wfl','wfg','hfl'); WINTER=('drft',)
def elm():
    W=elm_(); oldhouse(); r=random.Random(6); sn=snowm()
    for i in range(210):      # drifts along kerbs, walls and fences
        y,k=r.choice(((-2.6,.7),(-7.4,.5),(-19.0,.8),(-24.6,.8),(11.0,.9),(-31.6,.8),(3.,1.4),(7.,1.3),(-28.,1.3))); x=r.uniform(-60,60)
        if (abs(x+4)<3.4 and -3<y<8.) or (abs(x-6)<3.4 and y<-26) or (abs(x+3.6)<4 and y<-30): continue
        sphere('drft',1,sn,None,(x,y+r.uniform(-.4,.4),-.02),(r.uniform(1.8,4.6),k*r.uniform(.7,1.3),r.uniform(.22,.62)),18)
    W['skies']['star']=stars('elmst',[(0,(7,10,34)),(.6,(16,24,66)),(1,(40,54,108))],1.05,1500,.45); W['skies']['sdawn']=skydome('elmdw',[(0,(70,110,190)),(.45,(196,160,190)),(.8,(255,190,130)),(1,(255,232,170))],1.15,(255,224,206),12)
    _lamp(W,'olp','POINT',(LW[0],LW[1]+5.0,LW[2]-1.),(0,0,0),0,(1,.74,.40),(.5,)); _lamp(W,'olp2','AREA',(LW[0],LW[1]+1.4,LW[2]),(math.pi/2-.40,0,0),0,(1,.74,.40),(5.,4.)); W['wins']=warmwin('win_home')+warmwin('win_lane'); W['world_objs']=[o for o in D.objects if o.type in('MESH','CURVE')]; return snowed(W)
def _e(n,v,c=None):
    mt=D.materials.get(n)
    if mt: p=mt.node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value=v; c and p.inputs['Emission Color'].__setattr__('default_value',(*c,1))
LC=dict(w=(1,.80,.50),y=(1.,.70,.30),o=(1.,.36,.10))
def l_elm(W,m):
    nt=m not in('day','gold','dawn'); sn=0. if m in('day','gold','night') else 1.; dream.l_lane(W,{'day':'day','gold':'gold'}.get(m,'night' if nt else 'dawn')); _pick(W,{'day':'day','gold':'gold','dawn':'sdawn'}.get(m,'star')); setsnow(W,sn,SUMMER,WINTER)
    n={'day':None,'gold':None,'dawn':None,'night':4,'snow':4,'out1':2,'out2':1}.get(m,0); lightwin(W['wins'],n); e=lambda k,v:_e(k,v); lit=n not in(None,0); e('hwarm',(7. if m in('night','snow') else 0.) if nt else .3); e('hplm',(16. if m in('night','snow','out1') else 0.) if nt else 1.)
    sl=5200 if m in('night','snow') else 0; [_set(W,'ll%d'%i,sl) for i in(0,1)]; _set(W,'prl',2600 if m in('night','snow','out1') else 0)
    bulb=next(o for o in D.objects if o.name.startswith('sll')).data.materials[0]; _e(bulb.name,(9. if sl else 0.) if nt else .4)
    k='o' if m=='dim' else 'w'; p=(420 if m=='dim' else 1500) if nt else (900 if m=='gold' else 0); _set(W,'olp',p,LC[k]); _set(W,'olp2',p*.9,LC[k]); _e('olg',(5. if m=='dim' else 13.) if nt else 9.,LC[k]); _e('oldwin',(.35 if m=='dim' else .55) if nt else .5)
    if nt: _set(W,'sun',.55 if sn else .8,(.42,.54,1.)); _bg(W,(.13,.19,.50),.60 if n else .50)
    if m=='dawn': W['sun'].rotation_euler=Vector((-.80,.16,-.24)).to_track_quat('-Z','Y').to_euler(); _set(W,'sun',5.6,(1.,.66,.36)); _bg(W,(.62,.62,.92),.85)
# ================================================================ the old man's room. north = the street, there stands the lamp
RL=(-4.2,7.4,7.35)      # the lamp
def lampr():
    W={}; X0,X1,Y0,Y1,H=-11.5,11.5,-11,9,12.4; w1=wd('#5E3E26','#84603C'); w2=wd('#7A5432','#A67C50'); wp=N('lrwp'); g=wp.n('NewGeometry').outputs['Position']; sp=wp.n('SeparateXYZ'); wp.l(g,sp.inputs[0]); ad=wp.n('Math',operation='ADD'); wp.l(sp.outputs[0],ad.inputs[0]); wp.l(sp.outputs[1],ad.inputs[1]); mo=wp.n('Math',operation='PINGPONG'); wp.l(ad.outputs[0],mo.inputs[0]); mo.inputs[1].default_value=.55; wp.l(wp.ramp(mo.outputs[0],[(.0,hx('#8C9C82')),(.42,hx('#8C9C82')),(.46,hx('#A4B296')),(.55,hx('#A4B296'))]),wp.p.inputs['Base Color']); wp.set(Roughness=.95)
    room(X0,X1,Y0,Y1,H,wp.m,wd('#6E4A2E','#8E6642','Z'),4.0,parquet('lrf','#74502F','#8C643E',.9,4.4,.55),[('N',-4.2,6.6,4.4,10.2,'win','#B4564A'),('E',2.6,4.6,0,9.6,'door',None)],trim='#D8CCB0',ceil='#D8D0BE')
    # the lamp on a small chest before the window
    box('lct',(3.4,1.9,3.7),w1,(RL[0],7.6,1.85),bev=.08); [box('lcd',(2.9,.1,1.2),w2,(RL[0],6.62,1.1+q*1.4),bev=.05) for q in(0,1)]; [sphere('lck',.12,fl('#C8A050',.3,spec=.8),None,(RL[0],6.5,1.1+q*1.4),seg=10) for q in(0,1)]; br=fl('#B98A3A',.25,spec=.9); revolve('llb',[(.001,0),(.72,0),(.76,.16),(.30,.42),(.18,.9),(.30,1.3),(.42,1.6),(.18,1.95),(.16,2.3),(.001,2.3)],br,None,34).location=(RL[0],7.4,3.7); revolve('lls',[(1.75,-1.25),(1.72,-1.2),(.86,.62),(.80,.62),(1.66,-1.25)],M('lrs',flat,(1.,.84,.56),.7,6.),None,44).location=(RL[0],7.4,7.7); sphere('llu',.42,M('lru',flat,(1.,.9,.7),.4,20.),None,(RL[0],7.4,6.9),seg=18); W['wire']=(RL[0]+.4,7.3,3.95)
    # hooks with a coat, a cold iron stove, an armchair with a blanket, a table for one
    [box('hkb',(3.4,.2,.5),w1,(4.6,8.85,8.6),bev=.05)]; [tube('hkh',[(4.6+q*1.2,8.7,8.6),(4.6+q*1.2,8.3,8.5),(4.6+q*1.2,8.25,8.8)],.06,br) for q in(-1,0,1)]; o=box('hkc',(1.7,.7,4.2),pt('#4A5A46',.8,.95),(3.5,8.45,6.3),bev=.34); revolve('hkt',[(.001,.55),(.55,.5),(.62,0),(1.05,-.05),(1.05,-.14),(.001,-.1)],pt('#5A4636',.8,.9),None,28).location=(5.8,8.4,8.7)
    ir=fl('#34363E',.5,spec=.5); revolve('stv',[(.001,1.0),(1.25,1.0),(1.35,1.2),(1.25,4.4),(1.4,4.6),(.001,4.75)],ir,None,36).location=(9.2,6.6,0); tube('stp',[(9.2,6.6,4.6),(9.2,6.6,10.2),(9.2,9.4,10.9)],.42,ir); [tube('stl',[(9.2+.9*C_(a),6.6+.9*S_(a),1.1),(9.2+1.1*C_(a),6.6+1.1*S_(a),0)],.12,ir) for a in(.8,2.3,3.9,5.5)]; box('std',(1.3,.2,1.1),fl('#22242A',.5),(9.2,5.3,2.6),bev=.08)
    from farland import armch; armch(-8.6,-1.2,math.pi/2-.3,'#6E5A7A','#D8C08A'); table(8.4,-3.6,3.2,2.8,3.6,w2); chair(8.4,-1.2,0,w1); revolve('cp1',[(.001,0),(.28,0),(.34,.6),(.28,.6),(.001,.1)],fl('#E8E0D0',.3),None,20).location=(7.8,-3.6,3.6); revolve('pl1',[(.001,0),(.6,.02),(.85,.16),(.001,.06)],fl('#E8E0D0',.3),None,28).location=(8.8,-3.9,3.6)
    shelf(-9.4,8.5,8.6,3.0); books(-9.7,8.3,8.7,2.2,12,1.2); shelf(8.8,8.5,0,0) if 0 else None; rug(-.4,-1.2,11,8.6,'#7A4438','#D8C49A','#3F5A62'); pot(-10.2,4.6,0,.9,6,'#8A5A40'); clock_S(W,Vector((9.0,8.88,8.9)) if 0 else Vector((-9.2,8.88,11.0)),.72)
    [tube('fro',[(-7.4+i*.42,8.62,4.6+.05*S_(i*2)),(-7.4+i*.42,8.62,4.6+.30+.5*U(i,4))],[.05,.01],fl('#EAF4FF',.2)) for i in range(16)]      # frost in the corners of the window
    im=lambda s,h,w_:_snowtown(s,h,w_); W['skies']=dict(night=outside('lro1',im((8,12,40),(34,46,98),0),1.,34,-10,30),dawn=outside('lro2',im((96,130,200),(255,196,130),1),1.25,34,-10,30))
    _lamp(W,'lp','POINT',(RL[0],6.6,7.2),(0,0,0),900,(1,.80,.50),(.5,)); _lamp(W,'lpa','AREA',(RL[0]+1.4,5.0,8.6),(math.radians(-52),0,0),600,(1,.80,.50),(4,4)); _lamp(W,'fill','AREA',(0,-5,11.8),(0,0,0),230,(.52,.62,1.),(18,14)); _lamp(W,'win','AREA',(RL[0],8.4,7.4),(math.pi/2,0,0),120,(.5,.62,1.),(6,5)); _lamp(W,'sun','SUN',(0,0,30),Vector((.35,-.80,-.34)).to_track_quat('-Z','Y').to_euler(),0,(1.,.68,.38)); return _finish(W,(.20,.26,.54),.34)
def _snowtown(top,low,sun_,snow=1,lit=0.):
    im=grad([(0,top),(1,low)],2000,1000); d=ImageDraw.Draw(im); r=random.Random(12)
    if not sun_: [d.ellipse((x,y,x+q,y+q),fill=(230,236,255)) for x,y,q in [(r.randrange(2000),r.randrange(640),r.choice((2,3,4,5))) for _ in range(420)]]
    else: [d.ellipse((1000-q,560-q,1000+q,560+q),fill=(255,236-int(q*.12),190-int(q*.2))) for q in range(150,60,-10)]
    k=1. if sun_ else .30
    for row,(y0,s) in enumerate(((660,1.),(770,1.4))):
        x=-40
        while x<2000:
            w,h=int(r.randrange(100,190)*s),int(r.randrange(80,170)*s); c=tuple(int(v*k*.8) for v in r.choice([(150,150,176),(170,150,150),(140,160,170),(160,160,140)])); sn=(int(236*k+16),int(242*k+16),int(255*k)) if snow else tuple(int(v*k) for v in(150,80,70)); d.rectangle((x,y0-h,x+w,1000),fill=c); d.polygon([(x-10,y0-h),(x+w/2,y0-h-56*s),(x+w+10,y0-h)],fill=sn); [d.rectangle((x+16+i*40*s,y0-h+26*s,x+16+i*40*s+18*s,y0-h+54*s),fill=(255,206,110) if r.random()<lit else tuple(int(v*k*.5) for v in(90,110,150))) for i in range(int(w//(44*s)))]; x+=w+r.randrange(10,50)
    d.rectangle((0,900,2000,1000),fill=(int(230*k+12),int(238*k+14),int(250*k+10)) if snow else (22,44,40)); return im.filter(ImageFilter.GaussianBlur(1.6))
def l_lampr(W,m):
    d=m=='dawn'; k={'yellow':'y','orange':'o'}.get(m,'w'); e={'yellow':.62,'orange':.24,'dawn':.35}.get(m,1.); _pick(W,'dawn' if d else 'night'); _set(W,'lp',1500*e,LC[k]); _set(W,'lpa',900*e,LC[k]); _set(W,'fill',620 if d else 230+40*(m=='orange'),(1.,.86,.78) if d else (.52,.62,1.)); _set(W,'win',700 if d else 120,(1.,.78,.56) if d else (.5,.62,1.)); _set(W,'sun',6. if d else 0); _bg(W,(.66,.60,.72) if d else (.20,.26,.54),.5 if d else .34); _e('lrs',{'yellow':2.2,'orange':.8}.get(m,3.6),LC[k]); _e('lru',{'yellow':12.,'orange':3.}.get(m,20.),LC[k])
# ================================================================ the gym: the whole town round one stove
GS=(0.,2.5)      # the stove
def gymn():
    W={}; X0,X1,Y0,Y1,H=-27,27,-22,18,21; r=random.Random(8); fl_=parquet('gyf','#B9803F','#CC9654',.7,5.,.22); room(X0,X1,Y0,Y1,H,'#B9C8CC','#3F6A8A',6.4,fl_,[('N',x,6.4,12.5,18.,'win',None) for x in(-18,-6,6,18)]+[('E',-10,6,0,10.4,'door',None)],trim='#E6E0D0',ceil='#8E8A86'); w1=wd('#7A5432','#A67C50')
    ln=fl('#F4F2EA',.5); [box('gyl',(.22,34,.02),ln,(x,-2,.02),bev=0) for x in(-23,23)]; [box('gyl',(46,.22,.02),ln,(0,y,.02),bev=0) for y in(-19,15)]; box('gyl',(.22,34,.02),ln,(0,-2,.02),bev=0); [box('gyl',(.22,.6,.02),ln,(6*C_(a),-2+6*S_(a),.022),bev=0).__setattr__('rotation_euler',(0,0,a)) for a in np.arange(64)*TAU_/64]; [box('gyb',(1.,1.,.7) if 0 else (54,.9,.8),fl('#6A6E78',.5,spec=.5),(0,y,H-.9),bev=.05) for y in(-14,-4,6,15)]
    for q in(-1,1): e=empty('hp'); e.location=(q*25.6,-2,0); e.rotation_euler=(0,0,-q*math.pi/2); box('hpb',(6.6,.3,4.4),fl('#F6F6F2',.35),(0,0,13.8),e,.08); [box('hpl',s,fl('#D8433E',.5),p,e,0) for s,p in(((2.4,.08,.18),(0,-.2,14.2)),((2.4,.08,.18),(0,-.2,12.6)),((.18,.08,1.7),(-1.15,-.2,13.4)),((.18,.08,1.7),(1.15,-.2,13.4)))]; tube('hpr',[(.95*C_(a),-1.3+.95*S_(a),12.4) for a in np.linspace(0,TAU_,28)],.09,fl('#E8642A',.4),e); [tube('hpn',[(.95*C_(a),-1.3+.95*S_(a),12.4),(.6*C_(a+.4),-1.3+.6*S_(a+.4),10.8)],.03,ln,e) for a in np.arange(14)*TAU_/14]; [tube('hpn',[(.95*C_(a),-1.3+.95*S_(a),12.4),(.6*C_(a-.4),-1.3+.6*S_(a-.4),10.8)],.03,ln,e) for a in np.arange(14)*TAU_/14]
    # wall bars, a banner, benches, mats with blankets, boxes of tins
    for x0 in(-12,0,12): [box('wbp',(.3,.5,10),w1,(x0+q*2.4,17.5,5.4),bev=.04) for q in(-1,0,1)]; [tube('wbr',[(x0-2.4,17.2,1.+i*.86),(x0+2.4,17.2,1.+i*.86)],.13,w1) for i in range(12)]
    frame(-26.9,8,14.2,6.5,3.6,_ban(),'E','#FFFFFF'); ir=fl('#3A3C46',.5,spec=.5); gx,gy=GS
    revolve('gst',[(.001,1.),(1.9,1.),(2.05,1.3),(1.95,4.9),(2.15,5.1),(.001,5.4)],ir,None,44).location=(gx,gy,0); tube('gsp',[(gx,gy,5.2),(gx,gy,15.),(gx,17.8,18.8)],.6,ir); [tube('gsl',[(gx+1.5*C_(a),gy+1.5*S_(a),1.1),(gx+1.8*C_(a),gy+1.8*S_(a),0)],.16,ir) for a in(.8,2.3,3.9,5.5)]; box('gsd',(2.0,.3,1.7),M('gsfire',flat,(1.,.40,.10),.5,14.),(gx,gy-1.95,2.9),bev=.1); [box('gsg',(.14,.4,1.8),ir,(gx-.75+i*.5,gy-2.0,2.9),bev=.03) for i in range(4)]; [tube('gwd',[(gx+3.+.55*(i%3),gy+1.4,.3+.5*(i//3)),(gx+3.+.55*(i%3),gy-.6,.3+.5*(i//3))],.26,wd('#7A5230','#A87A4C')) for i in range(4)]
    bc=('#B8443C','#3F6FB5','#D9A23C','#5A8A5A','#8A5A8E','#C86A3C','#4F8FA0'); W['mats']=[]
    for i in range(26):
        x,y=r.uniform(-24,24),r.uniform(-1,15.4)
        if math.hypot(x-gx,y-gy)<7.2 or any(math.hypot((x-a)/1.3,y-b)<4.2 for a,b in W['mats']): continue
        W['mats'].append((x,y)); a=r.choice((0,.1,-.12)); e=empty('mt'); e.location=(x,y,0); e.rotation_euler=(0,0,a); box('mtb',(6.0,2.9,.45),pt('#4F7FA8',.85,.9),(0,0,.24),e,.14); box('mtq',(3.6,3.1,.34),pt(bc[i%7],.84,.95),(-1.1,0,.56),e,.16); box('mtp',(1.1,2.0,.5),pt('#F2EEE4',.94,.9),(2.2,0,.68),e,.22)
    [(box('bnc',(11,1.5,.3),w1,(x,-15.5,2.3),bev=.06),[box('bnl',(.3,1.3,2.2),w1,(x+q*4.6,-15.5,1.1),bev=.04) for q in(-1,1)]) for x in(-16,16)]; [box('tns',(2.2,1.8,1.6),pt('#C8A070',.88,.9),(23.4-(i%2)*2.4,12.6-(i//2)*2.1,.8),bev=.06) for i in range(5)]
    im=_snowtown((8,12,40),(34,46,98),0); W['skies']=dict(stove=outside('gyo1',im,.9,46,-6,40),dawn=outside('gyo2',_snowtown((96,130,200),(255,196,130),1),1.25,46,-6,40)); _lamp(W,'st','POINT',(gx,gy-4.2,4.2),(0,0,0),2600,(1,.52,.22),(1.2,)); _lamp(W,'st2','AREA',(gx,gy-1.,11),(0,0,0),1500,(1,.62,.32),(9,9)); _lamp(W,'fill','AREA',(0,-6,20),(0,0,0),900,(.50,.62,1.),(40,30)); _lamp(W,'sun','SUN',(0,0,30),Vector((.3,-.8,-.5)).to_track_quat('-Z','Y').to_euler(),0,(1.,.7,.4)); return _finish(W,(.20,.26,.54),.42)
def _ban():
    im=PI.new('RGB',(900,500),(47,79,120)); d=ImageDraw.Draw(im); d.rectangle((18,18,882,482),outline=(242,200,90),width=12); d.ellipse((350,90,550,290),fill=(255,206,84)); [d.line((450+116*C_(a),190+116*S_(a),450+150*C_(a),190+150*S_(a)),fill=(255,206,84),width=14) for a in np.arange(12)*TAU_/12]; d.text((450,400),'SUNRISE SCHOOL',font=FT('latin',74),fill=(255,255,255),anchor='mm'); return im
TAU_=math.tau
def l_gymn(W,m): d=m=='dawn'; _pick(W,'dawn' if d else 'stove'); _set(W,'sun',4.5 if d else 0); _set(W,'fill',2600 if d else 900,(1.,.88,.78) if d else (.50,.62,1.)); _bg(W,(.66,.62,.74) if d else (.20,.26,.54),.6 if d else .42)
# ================================================================ the hill: a road, and the whole town below it
HL=(-6.,150.,-26.)      # where the lamp stands, far down there
def hz(x,y):
    r=smooth_(3,44,y); return -34*r+smooth_(196,320,y)*(44+15*S_(x*.021+1)+8*S_(x*.052)+4*nz2(x*.12,3.))+(.5*nz2(x*.3,y*.3)+.12*nz2(x,y))*(.5+.6*smooth_(12,40,abs(x-roadx(y))))*(1-.7*smooth_(60,90,y)*(1-smooth_(210,240,y)))
def roadx(y): return 7+9*S_(y*.045)-(y*.06)
def hill():
    W={}; r=random.Random(21); g=ground('hlg',('#33583A','#4A7A44','#6A9A54'),.08); field('hlf',hz,-230,230,-40,360,170,150,g)
    n=60; Y=np.linspace(-38,150,n); mesh('hrd',[(roadx(y)+q*4.4,y,hz(roadx(y),y)+.10) for y in Y for q in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],pt('#4A4C58',.9,.95),None,False)
    C=['#C8986A','#8FA7A0','#D0B070','#B08878','#98A88A','#D8C0A0','#A89CB8','#B8C4CC']; R_=['#8A4A3A','#5F5A68','#7A4A3A']; LT=[[],[],[],[]]; k=0
    for i in range(640):
        a=r.random()*TAU_; q=78*r.random()**.6; x,y=-6+q*1.9*C_(a),150+q*.78*S_(a); x=round(x/11)*11+r.uniform(-1.6,1.6); y=round(y/10)*10+r.uniform(-1.4,1.4)
        if any(math.hypot(x-u,y-v)<8.4 for u,v,_ in LT[3][:0]) or (abs(x-HL[0])<8 and abs(y-HL[1])<8): continue
        if (int(round(x/11)),int(round(y/10))) in W.setdefault('gr',set()): continue
        W['gr'].add((int(round(x/11)),int(round(y/10)))); w,d,h=r.uniform(6,8.6),r.uniform(5.4,7),r.choice((5,6,8,9,11)); z=hz(x,y)-.6; box('hlh',(w,d,h),pt(r.choice(C),.9),(x,y,z+h/2),bev=0); mesh('hlr',[(x-w/2-.4,y-d/2-.4,z+h),(x+w/2+.4,y-d/2-.4,z+h),(x+w/2+.4,y+d/2+.4,z+h),(x-w/2-.4,y+d/2+.4,z+h),(x-w/2,y,z+h+3.),(x+w/2,y,z+h+3.)],[(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],pt(r.choice(R_),.86),None,False)
        for j in range(int(h//4)):
            for u in(-1,0,1):
                if r.random()<.8: k+=1; LT[k%4].append((x+u*w*.3,y-d/2-.06,z+2.4+j*3.4))
    del W['gr']
    for g_,P in enumerate(LT): V=[(x+a*.80,y,z+b*.95) for x,y,z in P for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; mesh('hlw',V,[tuple(range(4*i,4*i+4)) for i in range(len(P))],M('hlw%d'%g_,flat,((1.,.72,.34),(1.,.80,.48),(1.,.62,.26),(.96,.86,.66))[g_],.4,4.),None,False)
    x,y,z=HL; z=hz(x,y)-.4; box('hoh',(8,6,7),pt('#8FA6A0'),(x,y,z+3.5),bev=0); mesh('hor',[(x-4.6,y-3.6,z+7),(x+4.6,y-3.6,z+7),(x+4.6,y+3.6,z+7),(x-4.6,y+3.6,z+7),(x-4,y,z+10.5),(x+4,y,z+10.5)],[(0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5)],pt('#5A5560'),None,False); face_quad('how',(x,y-3.1,z+3.8),2.6,2.4,'S',M('howm',flat,(1.,.84,.54),.4,30.)); W['lampat']=(x,y-3.4,z+3.8)
    box('hct',(7,7,26),pt('#CDBB98'),(38,176,hz(38,176)+12),bev=0); mesh('hcu',[(33.6,171.6,hz(38,176)+25),(42.4,171.6,hz(38,176)+25),(42.4,180.4,hz(38,176)+25),(33.6,180.4,hz(38,176)+25),(38,176,hz(38,176)+40)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pt('#5A5560'),None,False)
    for i,(x,y,s) in enumerate(((-19,8,1.05),(-27,17,1.2),(-34,3,1.15),(27,12,1.1),(36,4,1.2),(43,20,1.3),(-48,24,1.3),(22,26,.9),(58,10,1.2),(-60,8,1.2))): fir(x,y,hz(x,y)-.4,s,i,0.)
    for i in range(60): x=r.choice((-1,1))*r.uniform(70,200); y=r.uniform(30,300); fir(x,y,hz(x,y)-.5,r.uniform(1.,1.6),i+30,0.)
    # a wooden rail beside the road, a sign without words
    w1=worn('hlp','#8A6A4A','#5A4632',.6,1.,.8); [box('hfp',(.5,.5,3.2),w1,(roadx(y)-6.4,y,hz(roadx(y)-6.4,y)+1.4),bev=.06) for y in range(-20,30,6)]; [tube('hfr',[(roadx(y)-6.4,y,hz(roadx(y)-6.4,y)+zz) for y in range(-20,30,6)],.17,w1) for zz in(1.5,2.6)]
    W['skies']=dict(star=stars('hls',[(0,(7,10,34)),(.6,(16,24,66)),(1,(44,58,114))],1.1,2000,1.25,5,R=420,z1=330),dawn=skydome('hld',[(0,(80,120,200)),(.5,(214,170,190)),(.82,(255,190,120)),(1,(255,236,176))],1.15,(255,224,206),12,R=420,z1=330)); [setattr(o,'location',(0,60,-34)) for O in W['skies'].values() for o in O]
    n=900; y,x=np.mgrid[1:-1:n*1j,-1:1:n*1j]; q=np.hypot(x,y); A=np.zeros((n,n,4)); A[...,:3]=(255,214,130); A[...,3]=np.clip(1-q,0,1)**2*190; A[q<.17]=(255,250,226,255); W['ball']=pic('hsun',PI.fromarray(A.astype('u1'),'RGBA'),(34,395,34),230,230,1.8)
    sun(W,(-.3,.4,-.8),.6); return snowed(_finish(W,(.14,.20,.52),.6))
def l_hill(W,m):
    d=m=='dawn'; _pick(W,'dawn' if d else 'star'); setsnow(W,0. if m=='lit' else 1.); W['ball'].hide_render=not d; W['sun'].rotation_euler=Vector((-.12,-.92,-.24) if d else (-.3,.4,-.8)).to_track_quat('-Z','Y').to_euler(); _set(W,'sun',5.2 if d else .55,(1.,.68,.38) if d else (.42,.54,1.)); _bg(W,(.66,.62,.92) if d else (.14,.20,.52),.85 if d else .6); [_e('hlw%d'%i,5. if m=='lit' else 0.) for i in range(4)]; _e('howm',6. if m=='lit' or d else 34.)
# ================================================================ a lake as hard as stone
def pond():
    W={}; r=random.Random(4); sn=snowm(); z_=lambda x,y:-1.0+smooth_(13,24,math.hypot(x*.62,y-1))*(1.9+.5*nz2(x*.6,y*.6))+smooth_(30,90,math.hypot(x,y))*8; field('pdg',z_,-120,120,-60,130,150,120,sn); ic=N('pdi'); g=ic.n('NewGeometry').outputs['Position']; v=ic.n('TexVoronoi',_Scale=.16,feature='DISTANCE_TO_EDGE'); no=ic.n('TexNoise',_Scale=.4,_Detail=6.); ic.l(g,no.inputs[0]); mv=ic.n('MixRGB',blend_type='ADD'); mv.inputs[0].default_value=.9; ic.l(g,mv.inputs[1]); ic.l(no.outputs[1],mv.inputs[2]); ic.l(mv.outputs[0],v.inputs[0]); ic.l(ic.ramp(v.outputs[0],[(.0,hx('#F2FAFF')),(.016,hx('#B8D8F0')),(.05,hx('#3F78A8')),(.6,hx('#2A5C8E'))]),ic.p.inputs['Base Color']); ic.set(Roughness=.10,Specular_IOR_Level=.8); box('pdc',(90,70,.2),ic.m,(0,0,-.1),bev=0)
    w1=worn('pdw','#7A5C40','#4E3A2A',.6,1.1,.8); [box('pdk',(1.1,5.4,.3),w1,(-16+i*1.2,3.5,1.5),bev=.04) for i in range(9)]; [tube('pdp',[(x,y,-1),(x,y,2.6)],.3,w1) for x in(-15.4,-11.,-6.6) for y in(.9,6.1)]
    e=empty('bt'); e.location=(9.5,6.,.15); e.rotation_euler=(.10,.16,.5); n=17; P=[]; 
    for i in range(n): u=i/(n-1); x=(u-.5)*9.; w=1.9*S_(math.pi*min(1,u*.86+.14))**.6; P.append([(x,-w,1.5+.5*(2*u-1)**2),(x,-w*.8,.45),(x,0,.1),(x,w*.8,.45),(x,w,1.5+.5*(2*u-1)**2)])
    m=mesh('bth',[p for q in P for p in q],[(i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1) for i in range(n-1) for j in range(4)],worn('btm','#C8504A','#8A3430',.6,1.1,.6),e,False); m.modifiers.new('s','SOLIDIFY').thickness=.16; [box('bts',(.8,3.2,.14),w1,(x,0,1.1),e,.03) for x in(-2,1)]; sphere('btn',1,sn,None,(9.5,6.,.8),(3.3,1.4,.55),20)
    [sphere('pds',1,sn,None,(r.uniform(-40,40),r.choice((r.uniform(17,24),r.uniform(-19,-14))),.3),(r.uniform(2,5),r.uniform(1.2,2.4),r.uniform(.6,1.4)),16) for _ in range(26)]
    for i in range(46): a=r.uniform(.05,3.1) if i%5 else r.uniform(3.3,6.1); q=r.uniform(33,74); x,y=q*1.35*C_(a),q*S_(a)*.9; fir(x,y,z_(x,y)-.4,r.uniform(.9,1.5),i,.85)
    [tube('rds',[(x,y,-.2),(x+.3,y,2.4+r.random()*1.6)],[.06,.03],fl('#A8946A',.8)) for x,y in [(r.uniform(-24,-17),r.uniform(6,13)) for _ in range(40)]]; W['skies']=dict(star=stars('pdst',[(0,(7,10,34)),(.6,(18,28,76)),(1,(52,70,130))],1.1,1700,1.3,8)); sun(W,(-.4,.5,-.7),.75,(.46,.58,1.)); return _finish(W,(.18,.26,.60),.8)
def l_pond(W,m): _pick(W,'star')
# ================================================================ space: the sun, and eight minutes of nothing
def sunsp():
    W={}; im=np.zeros((1300,2400,3),'f4'); im[:]=(5,6,18); d=stars('spst',[(0,(5,6,20)),(1,(5,6,20))],1.,2600,1.6,14,R=900,z1=520); [setattr(o,'location',(0,0,-640)) for o in d]; [setattr(o,'scale',(1,1,2.5)) for o in d]; W['skies']=dict(on=d)
    n=1400; y,x=np.mgrid[1:-1:n*1j,-1:1:n*1j]; q=np.hypot(x,y); an=np.arctan2(y,x); r=np.random.default_rng(3); ns=np.asarray(PI.fromarray((r.random((36,36))*255).astype('u1')).resize((n,n),PI.BICUBIC),float)/255; n2=np.asarray(PI.fromarray((r.random((22,22))*255).astype('u1')).resize((n,n),PI.BICUBIC),float)/255
    def ball(on): 
        ray=1+.11*np.sin(an*9+2*np.sin(an*3))+.05*np.sin(an*23); R0=.40; k=np.clip(1-q/R0,0,1); c=np.stack([np.full_like(q,255),186+34*ns+36*k,60+50*n2*ns+90*k],-1) if on else np.stack([64+26*k+70*np.clip(ns*n2*2.2-.9,0,1),50+22*k+14*ns,60+30*k+10*ns],-1); A=np.where((q<R0)[...,None],c,np.array([255,176,70.]) if on else np.array([150,90,80.])); al=np.where(q<R0,255,np.clip(1-(q-R0)/(.44*ray),0,1)**2.4*(215 if on else 60)); return PI.fromarray(np.dstack([np.clip(A,0,255),al]).astype('u1'),'RGBA')
    W['sun1']=pic('sps1',ball(1),(-95,300,14),330,330,1.7); W['sun0']=pic('sps0',ball(0),(-95,300,14),330,330,.8); e=dream.earthpic(900) if 'earthpic' in dream.__dict__ else None
    e=e.convert('RGBA') if e.mode!='RGBA' else e; W['earth']=pic('spe',e,(92,235,-4),46,46,1.1); sun(W,(.8,.3,-.2),3.); return _finish(W,(.05,.06,.14),.4)
def l_sunsp(W,m): W['sun1'].hide_render=m=='off'; W['sun0'].hide_render=m!='off'; _pick(W,'on'); _e('spe',.42 if m=='off' else 1.1)
# ================================================================ his room on the day without a sun: star = night with lit windows, day, gold, dawn as in den
def dend():
    W=land.den(); W['skies']['star']=outside('sk_dds',_snowtown((8,12,40),(34,46,98),0,0,.45),1.); W['world_objs']=[o for o in D.objects if o.type in('MESH','CURVE')]; return W
def l_dend(W,m): land.l_den(W,'night' if m=='star' else 'lamp' if m=='lampstar' else m); m in('star','lampstar') and _pick(W,'star')
_add('dend',dend,l_dend)
_add('elm',elm,l_elm,-.05,1); _add('lampr',lampr,l_lampr); _add('gymn',gymn,l_gymn); _add('hill',hill,l_hill,.0,1); _add('pond',pond,l_pond,.0,1); _add('sunsp',sunsp,l_sunsp,.0,1)
