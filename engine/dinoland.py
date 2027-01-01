"""Places of the film 'dino' (2027-01-01, Our Dog Is Definitely NOT a Dinosaur):
licence (the dog licence office: counter along y at x=CX, the clerk east of it, the big window in the north; mood day), musea (the hall of the museum: the mother at MO, columns, a gallery at z=GZ, a skylight; moods night day), musfront (its front with steps and columns; night dusk), ring (the dog show on a lawn: tents, stands, bunting; day gold)."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,math,places
from coast import worn,slabs
from dream import crowdpic
from land import _add,_pick,_set,_bg
S_,C_=math.sin,math.cos
CX=4.2; CT=4.75; MO=(-3.,3.); MS=1.7; GZ=17.
def stone_(name,c,amt=.35,scale=.6,rough=.7,bump=.25):
    m=N(name); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=scale,_Detail=9.,_Roughness=.66); m.l(g,n.inputs[0]); h=hx(c); m.l(m.ramp(n.outputs[0],[(.30,tuple(v*(1-amt) for v in h)),(.56,h),(.80,tuple(min(1,v*1.08) for v in h))]),m.p.inputs['Base Color']); b=m.n('Bump'); b.inputs['Strength'].default_value=bump; n2=m.n('TexNoise',_Scale=scale*9,_Detail=6.); m.l(g,n2.inputs[0]); m.l(n2.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); m.set(Roughness=rough); return m.m
def marble_(name,c1,c2,s,rough=.14):
    """big polished slabs in two colours, veins, thin joints"""
    m=N(name); g=m.n('NewGeometry').outputs['Position']; b=m.n('TexChecker',_Scale=1/s); m.l(g,b.inputs[0]); b.inputs[1].default_value=(*hx(c1),1); b.inputs[2].default_value=(*hx(c2),1); n=m.n('TexNoise',_Scale=.35,_Detail=10.,_Roughness=.62,_Distortion=2.2); m.l(g,n.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.6; m.l(b.outputs[0],x.inputs[1]); m.l(m.ramp(n.outputs[0],[(.40,(1,1,1)),(.49,(.68,.67,.70)),(.52,(1,1,1)),(.66,(.90,.89,.90))]),x.inputs[2])
    k=m.n('TexBrick',offset=0.,_Scale=1.); m.l(g,k.inputs[0]); [k.inputs[a].__setattr__('default_value',v) for a,v in(('Color1',(1,1,1,1)),('Color2',(1,1,1,1)),('Mortar',(.36,.33,.34,1)),('Mortar Size',.022),('Brick Width',s),('Row Height',s))]; y=m.n('MixRGB',blend_type='MULTIPLY'); y.inputs[0].default_value=1.; m.l(x.outputs[0],y.inputs[1]); m.l(k.outputs[0],y.inputs[2]); m.l(y.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=rough); return m.m
def solid(G,M=None,mats=None,name='sol'):
    """things built for the live drawing (lists of grids) as part of the place, with the light of the place"""
    from mathutils import Matrix
    M=np.array(M or Matrix.Identity(4)); by={}
    for a in G: by.setdefault(a[1],[]).append(np.asarray(a[0],float))
    for k,L in by.items():
        V=[]; F=[]; o=0
        for g in L:
            n,m=g.shape[:2]; V+=[tuple(p) for p in (g.reshape(-1,3)@M[:3,:3].T+M[:3,3])]; F+=[(o+i*m+j,o+i*m+(j+1)%m,o+(i+1)*m+(j+1)%m,o+(i+1)*m+j) for i in range(n-1) for j in range(m)]; F+=[tuple(o+j for j in range(m))[::-1],tuple(o+(n-1)*m+j for j in range(m))]; o+=n*m
        ob=mesh(name+k,V,F,(mats or {}).get(k) or M_of(k),None,True)
        import bmesh; bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(ob.data); bm.free(); [setattr(p,'use_smooth',True) for p in ob.data.polygons]
def M_of(k): import things; return fl(things.COL.get(k,'#888888'),.5)
def drawers(x,y,w,h,cols,rows,c='#5E7A6C',d=2.6,face='W'):
    """a filing cabinet that looks to the west: every drawer with a frame for its label and a handle"""
    m=worn('fc'+c,c,'#3A3A3E',.56,1.2,.45); br=fl('#C9A24A',.25,spec=.9); pa=pt('#F4EEDC'); box('fcb',(d,w,h),m,(x,y,h/2+.15),bev=.05); box('fcs',(d-.3,w-.3,.3),fl('#26262C'),(x,y,.12)); r=random.Random(int(x*7+y*3)); cw=w/cols; rh=h/rows
    for i in range(cols):
        for j in range(rows):
            Y=y-w/2+cw*(i+.5); Z=.15+rh*(j+.5); o=.0 if r.random()>.06 else .5; box('fcd',(.16+o,cw-.18,rh-.16),m,(x-d/2-.06-o/2,Y,Z),bev=.05); box('fcl',(.05,cw*.46,rh*.26),br,(x-d/2-.16-o,Y,Z+rh*.17),bev=.01); box('fcp',(.06,cw*.38,rh*.17),pa,(x-d/2-.17-o,Y,Z+rh*.17),bev=.0); tube('fch',[(x-d/2-.14-o,Y-cw*.18,Z-rh*.14),(x-d/2-.34-o,Y-cw*.15,Z-rh*.17),(x-d/2-.34-o,Y+cw*.15,Z-rh*.17),(x-d/2-.14-o,Y+cw*.18,Z-rh*.14)],.045,br)
def dogposter(w=900,h=1240):
    """KNOW YOUR DOG: nine shapes; the last one is missing"""
    im=PI.new('RGB',(w,h),(246,238,214)); d=ImageDraw.Draw(im); ink=(54,40,70); f=FT('latin',92); t='KNOW YOUR DOG'; d.text((w/2-d.textlength(t,font=f)/2,26),t,font=f,fill=(190,52,44)); d.line((60,160,w-60,160),fill=ink,width=6); g=FT('latin',34); N_=['SMALL','LONG','ROUND','FLUFFY','THIN','FLAT','TALL','SLEEPY','OTHER']; r=random.Random(2); C0=[(176,112,62),(222,170,104),(90,74,70),(240,232,220),(150,150,160),(206,130,80),(120,84,60),(232,196,140),(200,200,196)]
    for k in range(9):
        x=w*(k%3+.5)/3; y=330+(k//3)*330; c=C0[k]; L,H_=((56,44),(112,36),(76,70),(84,60),(64,34),(96,26),(54,56),(92,32),(0,0))[k]; leg=(28,18,20,26,64,12,104,0,0)[k]
        if k<8:
            [d.rounded_rectangle((x+q*L*.62-9,y+H_*.3,x+q*L*.62+9,y+H_+leg),8,fill=c,outline=ink,width=5) for q in(-1,1)]; d.ellipse((x-L,y-H_,x+L,y+H_),fill=c,outline=ink,width=6); hx_=x+L*.86; hy=y-H_*.9-leg*.2; d.ellipse((hx_-36,hy-34,hx_+40,hy+34),fill=c,outline=ink,width=6); d.ellipse((hx_-44,hy-30,hx_-14,hy+26),fill=tuple(int(v*.7) for v in c),outline=ink,width=5); d.ellipse((hx_+30,hy-6,hx_+50,hy+12),fill=ink); d.ellipse((hx_+4,hy-14,hx_+14,hy-2),fill=ink); d.arc((x-L-44,y-H_-36,x-L+16,y+10),60,200,fill=ink,width=8)
            if k==3: [d.ellipse((x+q*16-22,y-H_-10+abs(q)*3,x+q*16+22,y-H_+34),fill=c,outline=ink,width=4) for q in range(-5,5)]
        else: q=FT('latin',190); d.text((x-d.textlength('?',font=q)/2,y-130),'?',font=q,fill=(190,52,44))
        d.text((x-d.textlength(N_[k],font=g)/2,y+136),N_[k],font=g,fill=ink)
    d.rectangle((12,12,w-12,h-12),outline=ink,width=10); return im
def notice(seed=1,w=900,h=620):
    im=PI.new('RGB',(w,h),(196,148,96)); d=ImageDraw.Draw(im); r=random.Random(seed); [d.point((r.randrange(w),r.randrange(h)),fill=r.choice(((160,112,66),(220,176,122)))) for _ in range(26000)]; f=FT('latin',44)
    for x,y,a,b,c,t in((40,40,240,300,(250,246,232),'LOST CAT'),(310,30,260,190,(252,224,120),'WALKIES!'),(610,50,240,280,(206,232,244),'PAWS 4\nEVER'),(330,260,220,310,(250,246,232),'NO LIONS'),(60,380,230,190,(246,190,190),'BATH DAY'),(600,370,250,210,(210,238,196),'GOOD BOY\nCLUB')):
        d.rectangle((x+8,y+10,x+a+8,y+b+10),fill=(120,84,50)); d.rectangle((x,y,x+a,y+b),fill=c,outline=(90,70,60),width=3); d.multiline_text((x+14,y+12),t,font=f,fill=(70,46,70)); [d.line((x+18,yy,x+a-20-r.randrange(60),yy),fill=(150,140,140),width=5) for yy in range(y+112,y+b-14,26)]; d.ellipse((x+a/2-11,y-8,x+a/2+11,y+14),fill=r.choice(((214,48,44),(48,110,190),(40,150,90))))
    return im
def licence():
    W={}; X0,X1,Y0,Y1,H=-17,17,-13,10,14.; w1=wd('#7A4A26','#A56E3C'); w2=wd('#6A3E20','#8E5A30','Y'); w3=wd('#8A5830','#B8804A','Z'); br=fl('#C9A24A',.22,spec=.95); gn='#2F6B66'; gm=worn('lcg',gn,'#7A5A3A',.60,1.1,.5); cr=pt('#F2E7CC',.94,.45); dk=fl('#2A2A32',.4)
    room(X0,X1,Y0,Y1,H,'#E8C88E',gn,4.9,checker('lcf','#E9DFC6','#7F9C94',2.2,.22),[('N',-4.2,12.,4.8,12.4,'win',None),('W',-3.2,8.4,0,11.6,'arch',None)],trim='#F2E7CC',ceil='#F0E6D0')
    # panels of the wainscot, rail with screws
    for x in np.arange(X0+1.1,X1-.5,1.9): box('pn',(1.45,.10,3.1),gm,(x,Y1-.05,2.6),bev=.05); box('pn2',(1.0,.08,2.5),gm,(x,Y1-.12,2.6),bev=.05)
    for y in np.arange(Y0+1.1,Y1-.5,1.9): box('pn',(.10,1.45,3.1),gm,(X1-.05,y,2.6),bev=.05); (abs(y+3.2)>5.4) and (box('pn',(.10,1.45,3.1),gm,(X0+.05,y,2.6),bev=.05),box('pn2',(.08,1.0,2.5),gm,(X0+.12,y,2.6),bev=.05))
    [box('pbm',(.7,24.,.8),w2,(x,-1.5,H-.35),bev=.05) for x in(-11.5,-3.8,3.9,11.6)]; [box('pbn',(34.,.5,.5),w1,(0,y,H-.22),bev=.04) for y in(-7,3)]
    # the counter: raised panels, a thick top with a rounded edge, a brass rail for the feet
    L=13.; y0=Y1-3.4-L/2+.2; box('ctb',(2.3,L,CT-.35),w3,(CX,y0,(CT-.35)/2),bev=.06); box('ctt',(3.3,L+.7,.38),wd('#8A5228','#BA7C42','Y',.22),(CX,y0,CT-.16),bev=.14); box('cte',(3.1,L+.5,.14),w2,(CX,y0,CT-.42),bev=.04); box('ctk',(2.5,L+.1,.5),w2,(CX,y0,.25),bev=.05)
    for i in range(6): y=y0-L/2+L*(i+.5)/6; box('ctp',(.14,L/6-.42,3.0),w2,(CX-1.18,y,2.35),bev=.06); box('ctq',(.14,L/6-.95,2.45),w3,(CX-1.27,y,2.35),bev=.10); tube('ctr',[(CX-1.18,y-.8,.8),(CX-1.75,y-.8,.8)],.07,br)
    tube('ctrl',[(CX-1.75,y0-L/2+.1,.8),(CX-1.75,y0+L/2-.1,.8)],.13,br); [sphere('ctrb',.2,br,None,(CX-1.75,y0+q*(L/2-.1),.8),seg=14) for q in(-1,1)]
    # on it: the green lamp, trays with paper, a pot of pens, a little flag of a dog
    lx,ly=CX+.5,y0+L/2-1.5; revolve('bl1',[(.001,0),(.72,0),(.78,.10),(.56,.22),(.16,.32),(.11,.5),(.11,2.0),(.001,2.0)],br,None,36).location=(lx,ly,CT+.03); m_=[(lx,ly+2.0*q*.62,CT+2.25) for q in np.linspace(-1,1,13)]; V=[(lx+.62*C_(a),y,CT+1.98+.58*S_(a)) for _,y,_ in m_ for a in np.linspace(0,math.pi,15)]; mesh('bl2',V,[(j*15+i,j*15+i+1,(j+1)*15+i+1,(j+1)*15+i) for j in range(12) for i in range(14)],fl('#1F8A5A',.12,.35,.9)); box('bl3',(.1,2.3,.1),fl('#FFF0C0',.4,9.),(lx,ly,CT+2.06)); [sphere('bl4',.12,br,None,(lx,ly+q*1.24,CT+2.5),seg=12) for q in(-1,1)]; tube('bl5',[(lx+.30,ly,CT+1.9),(lx+.30,ly,CT+1.5)],.02,br)
    for k in range(3): box('tr',(1.7,1.25,.06),w1,(CX+.6,y0+L/2-3.4,CT+.10+.48*k),bev=.02); [box('tr2',(1.7,.06,.26),w1,(CX+.6,y0+L/2-3.4+q*.62,CT+.22+.48*k),bev=.01) for q in(-1,1)]; [box('trp',(1.45,1.05,.03),pt(('#F6F0DE','#E6EEF2')[j%2]),(CX+.6+U(j,k)*.06,y0+L/2-3.4,CT+.15+.48*k+.035*j),bev=0).__setattr__('rotation_euler',(0,0,.10*(U(k,j)-.5))) for j in range(6)]
    [tube('trs',[(CX+.6+a*.8,y0+L/2-3.4+b*.6,CT),(CX+.6+a*.8,y0+L/2-3.4+b*.6,CT+1.2)],.03,br) for a in(-1,1) for b in(-1,1)]
    # behind the counter: two walls of drawers, boxes, a globe, ledgers
    drawers(X1-1.5,-6.6,6.0,7.6,3,5); drawers(X1-1.5,-.4,6.0,7.6,3,5,'#7A6A54'); [box('bxs',(2.0,1.5,1.1),M('bxc%d'%(i%2),paint,hx(('#B98A56','#A8784A')[i%2]),hx(('#CFA06A','#BE8C58')[i%2]),.8,.6),(X1-1.5,-8.6+i*1.75,8.35),bev=.04) for i in(0,1,2)]; [face_quad('bxl',(X1-2.53,-8.6+i*1.75,8.4),.8,.5,'W',board(('A-F','G-M','N-Z')[i],.8,.5,(246,240,224),(60,40,60),'latin',.7)) for i in range(3)]; books(X1-1.5,1.3,7.8,3.0,5,1.3,1.1) if 0 else None
    revolve('glb',[(.001,0),(.55,0),(.55,.1),(.12,.25),(.1,.5),(.001,.5)],w1,None,26).location=(X1-1.5,-1.6,7.76); sphere('gl2',.82,M('globe',paint,hx('#3F86B8'),hx('#6FA66A'),.3,1.1),None,(X1-1.5,-1.6,9.1),seg=30); tube('gl3',[(X1-1.5,-1.6+.92*C_(a),9.1+.92*S_(a)) for a in np.linspace(-1.5,1.5,9)],.05,br)
    for i in range(7): box('ldg',(1.3,.26,1.75),pt(('#8A2F2A','#2F5F7A','#3F6B46','#7A5A2A')[i%4],.85),(X1-1.6,.3+i*.30,8.65),bev=.04); box('ldgb',(.03,.2,.3),br,(X1-2.27,.3+i*.30,8.9),bev=0)
    # north wall: the clock hangs there as a live thing (11.0, 10.4); posters, radiator, a fern
    im=dogposter(); box('pf',(4.5,.14,6.1),w2,(7.0,Y1-.06,8.7),bev=.05); face_quad('pq',(7.0,Y1-.15,8.7),4.1,5.65,'S',picture('dogpost',im,emit=.05)); frame(14.6,Y1-.05,8.6,3.2,3.9,_bestdog(),'S','#C9A24A')
    for i in range(11): box('rad',(.62,.5,2.7),cr,(-9.2+i*.98,Y1-.62,2.0),bev=.16)
    [tube('radp',[(-9.9,Y1-.62,z),(1.3,Y1-.62,z)],.16,cr) for z in(.85,3.15)]; tube('radv',[(1.3,Y1-.62,.85),(1.9,Y1-.62,.85),(1.9,Y1-.62,.0)],.11,br); sphere('radk',.22,fl('#B8342C',.4),None,(1.65,Y1-.9,.85),seg=12); pot(-15.2,8.0,0,1.25,4,'#C8603A','big'); pot(-12.2,Y1-.55,5.05,.55,6,'#4F8FA0') if 0 else None
    # waiting: a bench, a machine that gives numbers, hooks, the notice board in the south
    for x,y,rz in((-13.2,-11.0,0),):
        box('bn',(6.4,1.7,.26),w1,(x+1,y,2.35),bev=.06); [box('bns',(6.4,.16,.55),w1,(x+1,y-.85-.10*k,3.1+.72*k),bev=.05) for k in range(3)]; [tube('bnl',[(x+1+q*2.8,y+.6,0),(x+1+q*2.8,y+.6,2.3)],.11,dk) for q in(-1,1)]; [tube('bnl',[(x+1+q*2.8,y-.7,0),(x+1+q*2.8,y-.75,2.3),(x+1+q*2.8,y-1.15,4.9)],.11,dk) for q in(-1,1)]
    box('nbf',(7.2,.14,5.),w2,(1.0,Y0+.06,8.2),bev=.05); face_quad('nbq',(1.0,Y0+.16,8.2),6.7,4.6,'N',picture('notice1',notice(1),emit=.05)); frame(9.6,Y0+.05,8.4,3.4,4.2,_bestdog(1),'N','#C9A24A'); box('hk',(6.,.16,.5),w1,(-10.6,Y0+.06,7.4),bev=.04); [tube('hkk',[(-13.+i*1.2,Y0+.1,7.4),(-13.+i*1.2,Y0+.5,7.3),(-13.+i*1.2,Y0+.62,7.55)],.06,br) for i in range(5)]
    tx,ty=-.9+.0,Y1-1.6; 
    revolve('tkb',[(.001,0),(.8,0),(.85,.12),(.5,.3),(.14,.4),(.14,4.3),(.001,4.3)],dk,None,28).location=(-12.4,4.4,0); box('tkm',(.9,1.0,1.3),worn('tkr','#C43A30','#5A5A60',.58,1.6,.4),(-12.4,4.4,4.9),bev=.14); face_quad('tkq',(-12.4,3.88,5.1),.7,.5,'S',board('41',.7,.5,(250,246,232),(190,40,40),'latin',.9)); box('tkp',(.34,.3,.5),pt('#F6F0DE'),(-12.4,3.8,4.45),bev=.0)
    # the sign over the counter, hanging on two chains, seen from both sides
    sb=board('DOG LICENSES',9.,1.7,(47,107,102),(250,236,196),'latin',.66); box('sgn',(.24,9.4,2.0),w2,(CX-.2,y0+.2,11.9),bev=.06); face_quad('sgq',(CX-.34,y0+.2,11.9),9.,1.7,'W',sb); face_quad('sgq',(CX-.06,y0+.2,11.9),9.,1.7,'E',sb); [tube('sgc',[(CX-.2,y0+.2+q*3.8,12.9),(CX-.2,y0+.2+q*3.8,H)],.05,br) for q in(-1,1)]
    for x,y in((-8.4,-5.),(-.2,-6.5),(9.4,0.)): revolve('lp1',[(.001,0),(.55,0),(.4,-.2),(.07,-.3),(.07,-1.7),(.30,-1.8),(.36,-2.0),(.001,-2.0)],br,None,26).location=(x,y,H); sphere('lp2',.72,M('lpgl',flat,(1.,.90,.70),.3,2.2),None,(x,y,H-2.55),(1,1,.9),22)
    [box('dl',(.28,4.0,11.2),w1,(X0-2.1*1-.4,-3.2+q*4.1,5.7),bev=.05).__setattr__('rotation_euler',(0,0,q*1.35)) for q in(-1,1)]; box('mtd',(3.6,6.4,.12),M('matd',paint,hx('#6A4A30'),hx('#84603E'),.95,2.2),(X0+2.4,-3.2,.06),bev=.04); face_quad('wlc',(X0+2.4,-3.2,.14),.1,.1,'S',fl('#6A4A30')) if 0 else None
    sky=((98,166,232),(252,226,190)); W['skies']=dict(day=outside('lcs1',town_img(False,sky,27),1.25,60,-12,36))
    _lamp(W,'sun','SUN',(0,0,30),Vector((.30,-.62,-.46)).to_track_quat('-Z','Y').to_euler(),4.2,(1,.84,.60)); _lamp(W,'fill','AREA',(0,-3,H-.9),(0,0,0),1500,(1,.94,.84),(28,16)); _lamp(W,'dl','AREA',(X0+1.2,-3.2,6.),(0,math.radians(-90),0),520,(1.,.92,.80),(7,9)); _lamp(W,'bl','POINT',(lx,ly,CT+1.7),(0,0,0),60,(1,.86,.52),(.3,)); return _finish(W,(.80,.78,.84),.55)
def _bestdog(k=0,w=560,h=700):
    """the portrait of a very serious dog"""
    im=PI.new('RGB',(w,h),((92,62,48),(40,66,80))[k]); d=ImageDraw.Draw(im); ink=(40,26,44); c=((214,160,96),(236,230,220))[k]; d.ellipse((90,430,470,900),fill=((150,34,40),(44,54,110))[k],outline=ink,width=8); d.ellipse((150,120,410,470),fill=c,outline=ink,width=8); [d.ellipse((a,150,a+110,400),fill=tuple(int(v*.66) for v in c),outline=ink,width=8) for a in(90,360)]; d.ellipse((200,300,360,450),fill=(250,240,220),outline=ink,width=6); d.ellipse((246,300,314,350),fill=ink); [d.ellipse((a,220,a+40,272),fill=ink) for a in(206,314)]; d.arc((230,340,280,400),20,160,fill=ink,width=6); d.arc((280,340,330,400),20,160,fill=ink,width=6); d.polygon([(280,470),(210,440),(210,510)],fill=(240,200,80),outline=ink); d.polygon([(280,470),(350,440),(350,510)],fill=(240,200,80),outline=ink); return im.filter(ImageFilter.GaussianBlur(.7))
def l_licence(W,m): _pick(W,'day')
# ---------------------------------------------------------------- the museum
def column(x,y,z0,h,r,m,cap=None):
    """a fluted column with base and capital"""
    n=72; P=[(r*(1.0-.055*max(0,S_(a*18))**.7),a) for a in np.linspace(0,math.tau,n,endpoint=False)]; V=[(x+q*k*C_(a),y+q*k*S_(a),z) for z,k in((z0+1.0,1.0),(z0+h*.35,.985),(z0+h*.7,.93),(z0+h-1.5,.86)) for q,a in P]; mesh('colm',V,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)],m); box('colb',(r*2.9,r*2.9,.45),m,(x,y,z0+.22),bev=.06); revolve('colr',[(r*1.36,.45),(r*1.42,.6),(r*1.34,.78),(r*1.12,.84),(r*1.16,.98),(r*1.0,1.06)],m,None,48).location=(x,y,z0); revolve('colc',[(r*.86,-1.55),(r*.98,-1.48),(r*.98,-1.34),(r*.90,-1.28),(r*1.02,-.95),(r*1.36,-.62)],cap or m,None,48).location=(x,y,z0+h); box('colt',(r*2.95,r*2.95,.62),cap or m,(x,y,z0+h-.31),bev=.08)
def case_(x,y,w=4.4,d=2.6,kind=0):
    """a glass case on a wooden stand"""
    wm=wd('#5A3420','#7E4E2C'); br=fl('#C9A24A',.25,spec=.95); box('csb',(w,d,2.7),wm,(x,y,1.35),bev=.06); box('csb2',(w+.3,d+.3,.24),wm,(x,y,2.8),bev=.05); [box('csp',(w/2-.5,.08,1.9),wd('#6A4028','#8E5A34'),(x+q*w/4,y-d/2-.03,1.35),bev=.05) for q in(-1,1)]; G=M('csgl',flat,(.62,.80,.86),.02,0,.9); G.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.10 if 'Principled BSDF' in G.node_tree.nodes else .10
    [tube('csf',[(x+a*w/2,y+b*d/2,2.9),(x+a*w/2,y+b*d/2,6.2)],.07,br) for a in(-1,1) for b in(-1,1)]; [tube('csg',P,.07,br) for P in([(x-w/2,y-d/2,6.2),(x+w/2,y-d/2,6.2)],[(x-w/2,y+d/2,6.2),(x+w/2,y+d/2,6.2)],[(x-w/2,y-d/2,6.2),(x-w/2,y+d/2,6.2)],[(x+w/2,y-d/2,6.2),(x+w/2,y+d/2,6.2)])]
    st=stone_('fos','#B8A384',.4,1.2,.8,.5); box('csv',(w-.4,d-.4,.3),pt('#7A2A34',.85,.95),(x,y,3.05),bev=.05)
    if kind==0: [tube('amm',[(x+(.10+.062*i)*C_(i*.52),y-.2,4.55+(.10+.062*i)*S_(i*.52)) for i in range(22)],[.06+.017*i for i in range(22)],st)]
    elif kind==1: [sphere('egn',.52,stone_('egm','#C9BFA6',.3,2.,.8,.4),None,(x-1.1+i*1.1,y+.2*(i%2),3.75),(.85,.85,1.2),18) for i in range(3)]; [tube('nst',[(x+1.6*C_(a+j),y+.8*S_(a+j),3.25+.1*j) for a in(0,.5,1.)],.08,wd('#8A6A40','#B08A54')) for j in np.linspace(0,6.2,17)]
    else: [tube('tth',[(x-1.2+i*.8,y,3.2),(x-1.15+i*.8,y,4.0+.25*i),(x-.95+i*.8,y,4.7+.4*i)],[.28+.04*i,.22+.03*i,.02],pt('#EADFC2',.8,.4)) for i in range(4)]
    face_quad('csq',(x,y-d/2-.09,2.35),1.5,.42,'S',board(('AMMONITE','EGGS','TEETH')[kind%3],1.5,.42,(214,176,90),(70,44,24),'latin',.7))
def balustrade(x0,x1,y,z,m,n=None):
    n=n or int((x1-x0)/1.05); box('bsr',(x1-x0,.9,.34),m,((x0+x1)/2,y,z+3.1),bev=.08); box('bsb',(x1-x0,.8,.3),m,((x0+x1)/2,y,z+.15),bev=.06)
    for i in range(n): revolve('bst',[(.30,.3),(.30,.46),(.15,.56),(.17,.8),(.33,1.25),(.30,1.55),(.14,2.1),(.13,2.45),(.26,2.6),(.30,2.9)],m,None,20).location=(x0+(x1-x0)*(i+.5)/n,y,z)
def musea():
    import things,dinokit; from mathutils import Matrix
    W={}; X0,X1,Y0,Y1,H=-36,36,-20,22,36.; r=random.Random(8); mb=stone_('mcol','#DDD3C2',.22,.35,.45,.06); wl=M('mwl',paint,hx('#2F5560'),hx('#3E6A74'),.75,.16); gr=stone_('mgr','#4A5A58',.3,.5,.4,.05); br=fl('#C9A24A',.22,spec=.95); w1=wd('#5A3420','#7E4E2C'); st=fl('#2C3038',.4,spec=.5)
    room(X0,X1,Y0,Y1,H,'#365F6B','#4C5A58',5.2,marble_('mfl','#E6DFD2','#9FA9AA',4.2),[('W',-2.,11.,0,17.,'arch',None),('E',-3.,10.,0,13.,'arch',None)],trim='#D8CDB8',ceil=None)
    # the roof: coffers round a big skylight of iron and glass
    cl=pt('#D9CFBC',.9,.8); SX,SY=(-19,17),(-9,13)
    for a,b,c,d in((X0-1,X1+1,Y0-1,SY[0]),(X0-1,X1+1,SY[1],Y1+1),(X0-1,SX[0],SY[0],SY[1]),(SX[1],X1+1,SY[0],SY[1])): box('rf',(b-a,d-c,.5),cl,((a+b)/2,(c+d)/2,H+.25),bev=0)
    [box('rfb',(.8,42,1.1),mb,(x,1,H-.4),bev=.06) for x in(-34,-26,24,32)]; [tube('skl',[(x,SY[0],H+.2),(x,(SY[0]+SY[1])/2,H+4.4),(x,SY[1],H+.2)],.17,st) for x in np.linspace(SX[0],SX[1],10)]; [tube('skm',[(SX[0],y,H+z),(SX[1],y,H+z)],.13,st) for y,z in((-9,.2),(-5.3,1.7),(-1.6,3.1),(2,4.2),(5.6,3.1),(9.3,1.7),(13,.2))]; [box('skr',s,mb,c,bev=.06) for s,c in(((37,.9,1.3),(-1,SY[0],H-.2)),((37,.9,1.3),(-1,SY[1],H-.2)),((.9,22,1.3),(SX[0],2,H-.2)),((.9,22,1.3),(SX[1],2,H-.2)))]
    # columns, the gallery behind them
    for x in(-30,-20,-10,0,10,20,30): column(x,13.4,0,GZ-.7,1.15,mb); column(x,13.4,GZ+.35,H-GZ-.35,.85,mb)
    box('gal',(72,9.4,.9),mb,(0,17.4,GZ-.15),bev=.1); box('gal2',(72,.5,1.5),mb,(0,13.0,GZ-.5),bev=.1); [balustrade(a+1.1,a+8.9,12.9,GZ+.3,mb) for a in range(-40,40,10) if -36<a+5<36]
    for i,x in enumerate((-25,-15,-5,5,15,25)):
        case_(x,18.2,4.6,2.8,i%3); face_quad('pic',(x,Y1-.2,11.4),5.6,4.0,'S',picture('dscene%d'%(i%3),_dscene(i%3),emit=.06)); [box('pif',s,br,(x+a,Y1-.15,11.4+b),bev=.08) for s,a,b in(((6.1,.3,.35),0,2.15),((6.1,.3,.35),0,-2.15),((.35,.3,4.6),-2.95,0),((.35,.3,4.6),2.95,0))]
        frame(x,Y1-.1,GZ+6.2,4.6,5.4,_bestdog(i%2) if 0 else _dscene((i+1)%3,500,620),'S','#C9A24A')
    # the mother on her platform; posts with a red rope, open where her head is
    B=stone_('bonea','#DCC9A4',.45,.9,.55,.45); B2=stone_('boneb','#C4AC82',.45,1.1,.6,.45); MM=dict(mbn=B,mbn2=B2,ivo=pt('#F0E6CC',.85,.3),ivo2=B2,mst=fl('#2A2C34',.35,spec=.6),steel=fl('#9AA0AC',.25,spec=.9))
    solid(dinokit.mother(),Matrix.Translation((MO[0],MO[1],0))@Matrix.Diagonal((MS,MS,MS,1)),MM,'mum'); bx_,by_=MO[0]-.9*MS,MO[1]; PL=parquet('mpl','#5A3822','#74492C',1.0,7.,.3,.37); box('mb1',(21.5*MS,8.2*MS,.82),PL,(bx_,by_,.41),bev=.08); [box('mb2',(21.9*MS,.16,.62),br,(bx_,by_+q*4.13*MS,.44),bev=.03) for q in(-1,1)]; [box('mb2',(.16,8.35*MS,.62),br,(bx_+q*10.8*MS,by_,.44),bev=.03) for q in(-1,1)]
    PS=[(x,by_-4.13*MS-2.2) for x in np.linspace(-23,8.4,8)]+[(-24.6,y) for y in(-1.5,4.,9.)]
    for i,(x,y) in enumerate(PS):
        revolve('rpb',[(.001,0),(.85,0),(.90,.10),(.70,.26),(.18,.36),(.13,.5),(.13,3.3),(.24,3.36),(.24,3.5),(.10,3.6),(.20,3.72),(.24,3.9),(.17,4.08),(.001,4.14)],br,None,30).location=(x,y,0)
        if i+1<8 or i in(8,9): (x2,y2)=PS[i+1]; tube('rpr',[(x+(x2-x)*k,y+(y2-y)*k,3.35-1.1*(1-(2*k-1)**2)) for k in np.linspace(0,1,9)],.16,M('velr',paint,hx('#8E1F2C'),hx('#B02C3A'),.9,2.))
    # a desk with the plate in front of her
    box('pls',(.5,.5,3.2),st,(4.6,by_-4.13*MS-3.2,1.6),bev=.05); o=box('plt',(4.4,.22,2.5),br,(4.6,by_-4.13*MS-3.45,3.9),bev=.06); o.rotation_euler=(math.radians(-38),0,0); q=face_quad('plq',(0,0,0),4.0,2.1,'S',picture('mplate',mplate(),emit=.10)); q.location=(4.6,by_-4.13*MS-3.45-.12*C_(.66),3.9+.12*S_(.66)); q.rotation_euler=(math.radians(-38),0,0)
    # benches, banners, the shop in the east with its baskets and shelves, doors in the west
    for x in(-16,-2): box('mbn',(7.,2.,.5),w1,(x,-15.5,2.3),bev=.1); box('mbc',(6.8,1.9,.35),pt('#7A2A34',.85,.9),(x,-15.5,2.68),bev=.14); [tube('mbl',[(x+a*3.,-15.5+b*.7,0),(x+a*3.,-15.5+b*.7,2.1)],.14,br) for a in(-1,1) for b in(-1,1)]
    for x,t in((-25,'DINOSAURS'),(25,'DINOSAURS')): box('bnr',(4.4,.12,12.5),pt('#8E2A34',.86,.95),(x,11.9,24.0),bev=.02); im=PI.new('RGB',(440,1250),(142,42,52)); d=ImageDraw.Draw(im); f=FT('latin',120); [d.text((220-d.textlength(c,font=f)/2,70+i*122),c,font=f,fill=(250,226,164)) for i,c in enumerate(t)]; d.rectangle((16,16,424,1234),outline=(220,176,90),width=8); face_quad('bnq',(x,11.8,24.0),4.3,12.2,'S',picture('bnr'+t,im,emit=.05)); tube('bnt',[(x-2.6,11.9,30.4),(x+2.6,11.9,30.4)],.14,br)
    box('sh1',(1.8,11.,10.),w1,(X1-1.,8.-.0,5.),bev=.06) if 0 else None
    for k in range(4): box('shf',(1.7,9.,.2),w1,(X1-1.1,9.4,2.2+2.4*k),bev=.04); [_plush(X1-1.3,5.9+1.15*j,2.3+2.4*k,(j*3+k)%4,.5) for j in range(7)]
    [box('shs',(1.8,.3,10.4),w1,(X1-1.1,9.4+q*4.6,5.2),bev=.05) for q in(-1,1)]; box('shb',(.2,9.,10.4),pt('#7FA39A'),(X1-.2,9.4,5.2),bev=0); box('shq',(.3,8.6,1.7),w1,(X1-1.9,9.4,11.2),bev=.06); face_quad('shz',(X1-2.07,9.4,11.2),8.2,1.4,'W',board('GIFT SHOP',8.2,1.4,(142,42,52),(252,236,190),'latin',.74))
    box('shc',(2.6,7.6,4.0),w1,(29.5,1.2+7.,2.0),bev=.07); box('shd',(3.1,8.1,.32),wd('#8A5228','#B87A42','Y',.25),(29.5,8.2,4.14),bev=.1)
    for q,a in((-1,.95),(1,-.95)): o=box('mdr',(.5,5.4,16.6),worn('bronz','#5A4A34','#8A6A3A',.55,.8,.35),(X0-1.9,-2.+q*7.4,8.4),bev=.06); o.rotation_euler=(0,0,q*.72)
    # the square before the doors, both sides: without it a high camera saw white nothing through the door
    for x in(-103,103): ground('gmu%d'%(x>0),'#242A3A','#2E3548',130,200,x,0,-.14)
    W['skies']=dict(night=places.sky_ring('mus1',_moonsky(),1.0,140,-30,110,'#0E1838'),day=places.sky_ring('mus2',clouds(grad([(0,(70,140,226)),(.7,(176,214,246)),(1,(246,246,246))],2400,1000),(255,255,255),7,320,6,1.3),1.3,140,-30,110,'#4A8CE0'))
    _lamp(W,'sun','SUN',(0,0,60),Vector((.10,.16,-.60)).to_track_quat('-Z','Y').to_euler(),5.6,(.62,.76,1.)); _lamp(W,'fill','AREA',(0,-4,H-2),(0,0,0),1500,(.46,.60,1.),(50,26)); _lamp(W,'key','AREA',(-4,-17,26),(math.radians(52),0,0),2400,(.62,.74,1.),(26,8)); _lamp(W,'w1','POINT',(30.,8.,9.),(0,0,0),500,(1,.74,.40),(1.,)); _lamp(W,'w2','AREA',(0,18.,GZ-1.4),(0,0,0),520,(1,.72,.42),(56,3)); _lamp(W,'dl','AREA',(X0+1.,-2.,9.),(0,math.radians(-90),0),900,(.60,.72,1.),(9,14)); return _finish(W,(.20,.28,.52),.55)
def _moonsky():
    im=grad([(0,(12,22,58)),(.5,(28,46,98)),(1,(70,92,150))],2400,1000); d=ImageDraw.Draw(im); [d.ellipse((x,y,x+s,y+s),fill=(236,240,255)) for x,y,s in [(int(U(i,1)*2400),int(U(i,2)*760),2+int(3*U(i,3)**3)) for i in range(420)]]; return im
def l_musea(W,m):
    d=m=='day'; _pick(W,'day' if d else 'night'); _set(W,'sun',5.0 if d else 6.4,(1,.92,.78) if d else (.60,.75,1.)); _set(W,'fill',9000 if d else 1500,(1,.96,.90) if d else (.46,.60,1.)); _set(W,'key',5200 if d else 2600,(1,.96,.90) if d else (.62,.74,1.)); _set(W,'w1',900 if d else 420); _set(W,'w2',900 if d else 620,(1,.90,.76) if d else (1,.70,.38)); _set(W,'dl',2200 if d else 1100,(1,.96,.9) if d else (.60,.72,1.)); _bg(W,(.84,.86,.92) if d else (.20,.28,.54),.75 if d else .55)
def _dscene(k,w=840,h=600):
    """old paintings of the time before"""
    im=grad(([(0,(250,190,110)),(.6,(250,226,170)),(1,(214,190,130))],[(0,(120,170,190)),(.6,(200,222,206)),(1,(120,150,96))],[(0,(70,60,110)),(.6,(210,120,110)),(1,(90,70,70))])[k],w,h); d=ImageDraw.Draw(im); r=random.Random(k+4); [d.polygon([(x,h*.66),(x+r.randrange(60,140),h*.66-r.randrange(60,200)),(x+r.randrange(180,300),h*.66)],fill=((196,140,96),(104,140,110),(70,50,80))[k]) for x in range(-80,w,150)]; d.rectangle((0,h*.66,w,h),fill=((150,126,66),(86,120,64),(56,44,54))[k])
    for _ in range(5): x=r.randrange(w); y=h*.70; d.line((x,y,x+10,y-170),fill=(84,58,40),width=14); [d.polygon([(x+10,y-170),(x+10+90*C_(a),y-170+46*S_(a)-10),(x+10+110*C_(a),y-170+70*S_(a)+18)],fill=(60,110,58)) for a in np.linspace(0,6.1,8)]
    c=(54,70,50) if k!=2 else (34,26,44); x,y=w*.52,h*.62; d.ellipse((x-130,y-56,x+110,y+46),fill=c); d.polygon([(x-90,y-30),(x-330,y-10),(x-80,y+34)],fill=c); d.polygon([(x+60,y-30),(x+140,y-190),(x+190,y-170),(x+110,y+10)],fill=c); d.ellipse((x+130,y-226,x+256,y-156),fill=c); [d.line((x+a,y+20,x+a+b,h*.84),fill=c,width=32) for a,b in((-70,-16),(-20,20),(50,-10),(84,18))]; return im.filter(ImageFilter.GaussianBlur(1.6))
def mplate(w=1200,h=630):
    im=PI.new('RGB',(w,h),(206,164,84)); d=ImageDraw.Draw(im); r=random.Random(3)
    for _ in range(900): x,y=r.randrange(w),r.randrange(h); c=r.randrange(-12,13); d.line((x,y,x+r.randrange(20,160),y),fill=(206+c,164+c,84+c),width=1)
    ink=(66,42,22); f=FT('latin',230); t='MOTHER'; d.text((w/2-d.textlength(t,font=f)/2,20),t,font=f,fill=ink); g=FT('latin',78); [d.text((w/2-d.textlength(t,font=g)/2,y),t,font=g,fill=ink) for t,y in(('66 million years old',310),('Found with one egg.',430))]; d.rounded_rectangle((16,16,w-16,h-16),30,outline=ink,width=7); [d.ellipse((x-14,y-14,x+14,y+14),fill=(120,84,40),outline=ink,width=4) for x in(46,w-46) for y in(46,h-46)]; return im
def _plush(x,y,z,k,s=.5):
    c=pt(('#5FA65A','#E08A3A','#5A8FC8','#C86A9A')[k],.86,.95); w=pt('#F6EAD0',.9,.9); sphere('ps1',s,c,None,(x,y,z+s*.9),(.9,.85,1.),16); sphere('ps2',s*.62,c,None,(x-s*.25,y,z+s*2.05),(1.15,.9,.9),16); sphere('ps3',s*.62,w,None,(x-s*.42,y,z+s*.85),(.7,.8,1.),14); [sphere('ps4',s*.11,fl('#1E1830',.2),None,(x-s*.78,y+q*s*.28,z+s*2.2),seg=10) for q in(-1,1)]; [sphere('ps5',s*.30,c,None,(x-s*.55,y+q*s*.5,z+s*.3),(1.2,.8,.8),12) for q in(-1,1)]
def musfront():
    """the front of the museum at y=10: eight steps, six columns, bronze doors (live, mdoor_ at (0,DY)); a street before it"""
    W={}; mb=stone_('fcol','#D8CCB6',.30,.35,.6,.10); m2=stone_('fwl','#C3B49A',.34,.3,.75,.15); br=fl('#C9A24A',.25,spec=.95); st=fl('#2C3A3C',.4); Z=4.9
    road(-16.,11.,-110,110,(),c=('#4A4C58','#5C5E6A')); pavement(-10.2,-1.0,-110,110,('#BFB09A','#AC9C84')); ground('gl','#3E6B3C','#4E8248',220,90,0,45,-.1); ground('gs','#3E6B3C','#4E8248',220,60,0,-52,-.1)
    for i in range(8): box('stp',(44-i*.5,1.35*(8-i)+12,Z/8),mb,(0,-1.0+1.35*i+(1.35*(8-i)+12)/2,Z/8*(i+.5)),bev=.05)
    box('plf',(40,12,.3),mb,(0,15.,Z-.1),bev=.03)
    for x in(-17.5,-10.5,-4.6,4.6,10.5,17.5): column(x,11.6,Z,17.,1.15,mb)
    HD=14.5; [box('fw',s,m2,c,bev=.03) for s,c in(((17.,1.2,19.),(-13.,17.,Z+9.5)),((17.,1.2,19.),(13.,17.,Z+9.5)),((9.,1.2,19.-HD),(0,17.,Z+HD+(19.-HD)/2)))]; [box('fj',(.7,1.6,HD+.4),mb,(q*4.75,16.8,Z+HD/2),bev=.06) for q in(-1,1)]; box('fj2',(11.4,1.9,1.1),mb,(0,16.7,Z+HD+.5),bev=.08)
    for x in(-13.8,13.8): box('fnch',(4.6,.3,9.),stone_('fwl2','#A89878',.3,.3,.8,.1),(x,16.35,Z+6.5),bev=.05); box('fnb',(3.6,1.4,2.),mb,(x,15.6,Z+1.0),bev=.06)
    box('ent1',(41.5,8.6,1.5),mb,(0,13.6,Z+17.75),bev=.08); box('ent2',(41.,8.2,2.3),mb,(0,13.7,Z+19.6),bev=.05); face_quad('entq',(0,9.52,Z+19.6),22.,1.9,'S',board('M U S E U M',22.,1.9,(216,204,182),(74,56,40),'latin',.86)); box('ent3',(43.,9.6,.7),mb,(0,13.4,Z+21.1),bev=.1); [box('dent',(.7,.5,.6),mb,(-20.4+i*1.36,8.8,Z+20.45),bev=.03) for i in range(31)]
    V=[(-21.3,9.4,Z+21.4),(21.3,9.4,Z+21.4),(0,9.4,Z+28.6),(-21.3,18,Z+21.4),(21.3,18,Z+21.4),(0,18,Z+28.6)]; mesh('ped',V,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],m2,None,False); [tube('pedr',[a,b],.45,mb) for a,b in(((-21.6,8.9,Z+21.6),(0,8.9,Z+29.)),((21.6,8.9,Z+21.6),(0,8.9,Z+29.)))]; import dinokit; from mathutils import Matrix; solid([a for a in dinokit.mother(False)],Matrix.Translation((1.5,9.3,Z+21.9))@Matrix.Diagonal((.46,.10,.40,1)),dict(mbn=mb,mbn2=mb,ivo=mb,ivo2=mb),'frz')
    box('hall',(9.,10.,.2),marble_('ffl','#E6DFD2','#9FA9AA',3.),(0,22.,Z-.05),bev=0); box('hlw',(24,.4,20.),pt('#3E6A74'),(0,32.,Z+10.),bev=0); [box('hls',(.4,16,20.),pt('#365F6B'),(q*9.,24.,Z+10.),bev=0) for q in(-1,1)]; box('hlc',(20,16,.3),pt('#C8BCA4'),(0,24.,Z+18.),bev=0); box('hlf',(20,16,.2),marble_('ffl','#E6DFD2','#9FA9AA',3.),(0,25.,Z-.02),bev=0)
    for x in(-7.55,7.55): box('fbn',(3.6,.10,11.),pt('#8E2A34',.86,.95),(x,10.3,Z+10.2),bev=.01); im=PI.new('RGB',(360,1100),(142,42,52)); d=ImageDraw.Draw(im); f=FT('latin',118); [d.text((180-d.textlength(c,font=f)/2,120+i*142),c,font=f,fill=(250,226,164)) for i,c in enumerate('MOTHER')]; d.rectangle((14,14,346,1086),outline=(220,176,90),width=8); face_quad('fbq',(x,10.22,Z+10.2),3.5,10.8,'S',picture('fbnm',im,emit=.10))
    for x in(-23.5,23.5): streetlamp(x,-2.6,1.05,True); [box('ldg',(5.,5.,3.4),mb,(x*.93,3.4,1.7),bev=.1)]; [_lion(x*.93,2.6,3.4,mb,-1)]
    [treeb(x,y,s,i,0,('#1F4A30','#2C6A3E','#478A4C')) for i,(x,y,s) in enumerate(((-35,6,1.5),(-46,14,1.8),(36,7,1.5),(48,13,1.9),(-60,8,1.6),(62,6,1.5)))]; [box('hdg',(14,1.7,2.2),M('hdgm',paint,hx('#2C5A34'),hx('#3E7A42'),.95,2.5),(x,1.,1.1),bev=.3) for x in(-33,33,-49,49)]
    [facade(x,-34.,15.,24.,c,'N',seed=i,night=True,what='home',d=10.) for i,(x,c) in enumerate(((-34,'#8E6A5A'),(-17,'#6A7A8E'),(0,'#8A7A5A'),(17,'#7A5A6A'),(34,'#5A7A70')))]
    W['skies']=dict(night=places.sky_ring('mfs1',_moonsky(),1.,140,-10,95,'#0E1838'),dusk=skydome('mfs2',[(0,(60,60,130)),(.6,(226,130,120)),(1,(255,206,150))],1.05,(250,190,180)))
    _lamp(W,'sun','SUN',(0,0,60),Vector((.42,.55,-.62)).to_track_quat('-Z','Y').to_euler(),2.6,(.60,.74,1.)); _lamp(W,'dr','AREA',(0,24.,Z+15.),(math.radians(-38),0,0),1700,(1,.74,.40),(8,6)); _lamp(W,'hl','POINT',(0,23.,Z+13.),(0,0,0),1500,(1,.78,.46),(1.5,)); [_lamp(W,'up%d'%i,'AREA',(x,7.2,Z+.4),(math.radians(200),0,0),260,(1,.76,.46),(2,2)) for i,x in enumerate((-14,-7.5,7.5,14))]; [_lamp(W,'sl%d'%i,'POINT',(x,-5.,13.),(0,0,0),900,(1,.78,.44),(.7,)) for i,x in enumerate((-23.5,23.5))]; return _finish(W,(.22,.28,.52),.75)
def _lion(x,y,z,m,s=1):
    """a stone lion that has seen everything"""
    sphere('ln',1.5,m,None,(x,y+1.0,z+1.3),(1.,1.5,.85),20); sphere('ln',1.25,m,None,(x,y-.7,z+2.6),(1.05,.9,1.1),20); sphere('ln',.72,m,None,(x,y-1.5,z+2.45),(1.,1.,.95),18); [tube('ln',[(x+q*.75,y-.3,z+1.1),(x+q*.8,y-1.6,z+.35),(x+q*.8,y-2.3,z+.3)],[.5,.4,.42],m) for q in(-1,1)]; [sphere('ln',.28,m,None,(x+q*.85,y-.6,z+3.7),seg=12) for q in(-1,1)]; [sphere('ln',.10,fl('#3A3028'),None,(x+q*.30,y-2.05,z+2.75),seg=8) for q in(-1,1)]; tube('ln',[(x+1.2,y+2.6,z+.4),(x+1.9,y+1.6,z+.3),(x+1.8,y+.3,z+.35)],[.22,.2,.34],m)
def l_musfront(W,m):
    d=m=='dusk'; _pick(W,'dusk' if d else 'night'); _set(W,'sun',3.4 if d else 2.8,(1,.62,.42) if d else (.60,.74,1.)); _bg(W,(.56,.44,.62) if d else (.22,.28,.54),.9 if d else .8)
def ring():
    """the dog show: a lawn 60 x 34, a low white fence, stands in the north, two striped tents, an arch in the west"""
    W={}; g=M('rgr',paint,hx('#5FA84A'),hx('#78BE58'),.95,.5); box('rg',(260,220,.2),M('rgo',paint,hx('#57984A'),hx('#6DB058'),.95,.12),(0,30,-.12),bev=0); [box('rgs',(64,3.4,.04),pt(('#69B552','#5CA547')[i%2],.94,.95,.8),(0,-15.3+i*3.4,.02),bev=0) for i in range(11)]
    wt=worn('rwt','#F7F3EA','#B89A74',.60,1.4,.5); w1=wd('#8A5A30','#B8824A'); rd='#D63B34'; bl='#2F6FB8'; r=random.Random(3)
    def fence(a,b,y=None,x=None):
        n=int(abs(b-a)/1.25)
        for i in range(n+1): q=a+(b-a)*i/n; p=(q,y) if y is not None else (x,q); box('fp',(.34,.34,2.5),wt,(p[0],p[1],1.25),bev=.06) if i%4==0 else box('fq',(.30,.12,1.9) if y is not None else (.12,.30,1.9),wt,(p[0],p[1],1.15),bev=.04); i%4==0 and sphere('fk',.26,fl(rd,.4),None,(p[0],p[1],2.66),seg=12)
        for z in(.75,1.65): box('fr',((b-a),.14,.24) if y is not None else (.14,(b-a),.24),wt,((a+b)/2,y+.12,z) if y is not None else (x+.12,(a+b)/2,z),bev=.03)
    fence(-32,32,y=18.); fence(-32,-5,y=-16.) ; fence(5,32,y=-16.); fence(-16,-3.5,x=-32.) ; fence(7.,18.,x=-32.); fence(-16,18,x=32.)
    for a,b,y,x in((-30,-6,-15.7,None),(-30,30,17.6,None)): [ (box('ad',(6.,.14,1.5),pt(c),(xx,y+(.0 if y<0 else -.1),1.1),bev=.03),face_quad('adq',(xx,y+(.09 if y<0 else -.19),1.1),5.7,1.3,'N' if y<0 else 'S',board(t,5.7,1.3,tuple(int(c[i:i+2],16) for i in(1,3,5)),(255,250,236),'latin',.72))) for xx,t,c in zip(np.arange(a+3,b,6.3),('GOOD BOY SNACKS','BONES & CO','PAWS','WOOF WATER','THE BALL SHOP','GOOD BOY SNACKS','BONES & CO','PAWS','WOOF WATER','THE BALL SHOP'),('#D63B34','#2F6FB8','#E8A92C','#3F8A5A','#7A4FA0')*2)]
    # stands of planks with people on them
    for k in range(6): box('sd',(52,2.2,.3),w1,(0,23.+k*2.2,1.8+k*1.5),bev=.04); box('sd2',(52,.16,1.5),pt(('#2F6FB8','#F4EEDF')[k%2]),(0,22.+k*2.2,1.1+k*1.5),bev=.02)
    im=crowdpic(3200,800,5); q=face_quad('crq',(0,29.,9.6),52,12.5,'S',picture('crowdr',im,emit=.35)); q.rotation_euler=(0,0,0); [box('sdp',(.4,.4,20),wt,(x,22.,10.),bev=.05) for x in(-26.2,26.2)]; [box('sdp',(.4,.4,22),wt,(x,36.,11.),bev=.05) for x in(-26.2,26.2)]
    n=26
    for i in range(n): x0=-27+54*i/n; x1=x0+54/n; c=pt((rd,'#FBF6EA')[i%2],.9,.8); mesh('aw',[(x0,20.4,19.2),(x1,20.4,19.2),(x1,37.,22.),(x0,37.,22.)],[(0,1,2,3)],c,None,False); mesh('aw2',[(x0,20.4,19.2),(x1,20.4,19.2),(x1,20.3,18.0),((x0+x1)/2,20.3,17.5),(x0,20.3,18.0)],[(0,1,2,3,4)],c,None,False)
    for tx,ty,c in((-44,22,bl),(44,20,rd)):
        m=16; [mesh('tn',[(tx+9*C_(a),ty+9*S_(a),9.),(tx+9*C_(b),ty+9*S_(b),9.),(tx,ty,18.)],[(0,1,2)],pt((c,'#FBF6EA')[i%2],.9,.8),None,False) for i in range(m) for a,b in((i/m*math.tau,(i+1)/m*math.tau),)]; [mesh('tw',[(tx+8.6*C_(a),ty+8.6*S_(a),0),(tx+8.6*C_(b),ty+8.6*S_(b),0),(tx+9*C_(b),ty+9*S_(b),9.),(tx+9*C_(a),ty+9*S_(a),9.)],[(0,1,2,3)],pt((c,'#FBF6EA')[i%2],.9,.8),None,False) for i in range(m) for a,b in((i/m*math.tau,(i+1)/m*math.tau),)]; sphere('tk',.5,fl('#E8B23C',.3),None,(tx,ty,18.4),seg=14)
    # the arch in the west, bunting over everything
    [tube('ar',[(-32,q*5.2+1.8,0),(-32,q*5.2+1.8,12.5)],.42,wt) for q in(-1,1)]; box('ars',(.5,12.,2.8),pt(bl),(-32,1.8,13.4),bev=.1); [face_quad('arq',(-32+s*.28,1.8,13.4),11.,2.3,f,board('DOG SHOW',11.,2.3,(47,111,184),(255,246,214),'latin',.76)) for s,f in((1,'E'),(-1,'W'))]
    FL=[fl(c,.7) for c in(rd,'#F2B93C',bl,'#3F9A5A','#F7F3EA')]
    for a,b in(((-27,20.2,18.4),(0,0,20.)),((27,20.2,18.4),(0,0,20.)),((-32,7,13),(0,0,20.)),((32,0,13),(0,0,20.))):
        P=[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k-2.2*(1-(2*k-1)**2)) for k in np.linspace(0,1,23)]; tube('bu',P,.05,fl('#F7F3EA')); [mesh('bf',[P[i],P[i+1],((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2,(P[i][2]+P[i+1][2])/2-1.25)],[(0,1,2)],FL[i%5],None,False) for i in range(22)]
    [tube('mst',[(x,y,0),(x,y,13.6)],.2,wt) for x,y in((-32,7),(32,0))]; [treeb(x,y,s,i) for i,(x,y,s) in enumerate(((-62,30,1.9),(-50,46,2.2),(-20,50,2.3),(8,52,2.),(34,48,2.3),(60,34,2.),(72,12,1.8),(-74,8,1.8)))]
    W['skies']=dict(day=skydome('rgs1',[(0,(70,150,236)),(.7,(178,220,250)),(1,(248,250,252))],1.1,(255,255,255)),gold=skydome('rgs2',[(0,(96,110,200)),(.6,(250,180,120)),(1,(255,226,170))],1.05,(255,226,200))); sun(W,(.42,.50,-.62),5.0,(1,.90,.72)); return _finish(W,(.62,.74,.96),.95)
def l_ring(W,m): g=m=='gold'; _pick(W,'gold' if g else 'day'); _set(W,'sun',4.2 if g else 5.0,(1,.66,.40) if g else (1,.90,.72)); _bg(W,(.80,.64,.74) if g else (.62,.74,.96),.9)
_add('licence',licence,l_licence); _add('musea',musea,l_musea,None,0,(-.20,-.35,.80)); _add('musfront',musfront,l_musfront,None,1,(-.42,-.50,.60)); _add('ring',ring,l_ring,-.05,1)

# ---- the town square without the tree and the lamp in the south-west: there the truck with the cage has to stand
import inspect,dropland as _d
_s=inspect.getsource(_d.square)
for a,b in (("(-19,16),(19,16),(-20,-20),(20,-20)","(-19,16),(19,16),(20,-20)"),("(-24,4),(24,4),(-12,-24),(12,-24)","(-24,4),(24,4),(12,-24)"),("def square(","def squareb(")): assert a in _s,a; _s=_s.replace(a,b,1)
exec(compile(_s,'squareb','exec'),{**_d.__dict__},globals()); _add('squareb',squareb,places.SETS['square'][1],places.EXPO.get('square'),1,places.LIGHTS.get('square'))
