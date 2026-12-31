"""The builder's box: rooms with real windows, furniture, trees with branches, houses with people behind the glass. Every new place is made of these.
Units: a grown person is about 8.7 high, a seat 2.5, a table 4."""
from sets import *
from sets import _lamp,_finish
import sets,world,math,random
from places import grad,clouds,clock_S,tquad
from PIL import ImageFilter
from people import spl
hx=lambda s: tuple(lin(s))
def pt(c,k=.88,rough=.7,scale=.35): c=hx(c) if isinstance(c,str) else c; return M('p%.3f%.3f%.3f'%tuple(c),paint,tuple(v*k for v in c),tuple(min(1,v*1.05) for v in c),rough,scale)
def fl(c,rough=.5,emit=0,spec=.3): c=hx(c) if isinstance(c,str) else c; return M('f%.3f%.3f%.3f%d%d'%(*c,rough*10,emit*10),flat,tuple(c),rough,emit,spec)
def wd(c1='#8A5A30',c2='#B07A45',ax='X',rough=.42): return M('w%s%s%s'%(c1,c2,ax),woodp,hx(c1),hx(c2),ax,rough)
U=lambda *a:U_(*a)
def parquet(name,c1,c2,bw=.8,l=4.,rough=.3,off=.5):
    m=N(name); g=m.n('NewGeometry').outputs['Position']; b=m.n('TexBrick',offset=off,_Scale=1.); m.l(g,b.inputs[0])
    for k,v in(('Color1',(*hx(c1),1)),('Color2',(*hx(c2),1)),('Mortar',(*[x*.45 for x in hx(c1)],1)),('Mortar Size',.022),('Brick Width',l),('Row Height',bw)): b.inputs[k].default_value=v
    n=m.n('TexNoise',_Scale=.5,_Detail=6.); m.l(g,n.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.45; m.l(b.outputs[0],x.inputs[1]); m.l(m.ramp(n.outputs[0],[(.3,(.74,.72,.70)),(.7,(1,1,1))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=rough); return m.m
def checker(name,c1,c2,s=2.4,rough=.25):
    m=N(name); g=m.n('NewGeometry').outputs['Position']; b=m.n('TexChecker',_Scale=1/s); m.l(g,b.inputs[0]); b.inputs[1].default_value=(*hx(c1),1); b.inputs[2].default_value=(*hx(c2),1); n=m.n('TexNoise',_Scale=.8,_Detail=5.); m.l(g,n.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.35; m.l(b.outputs[0],x.inputs[1]); m.l(m.ramp(n.outputs[0],[(.3,(.78,.76,.74)),(.7,(1,1,1))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color']); m.set(Roughness=rough); return m.m
# ------------------------------------------------------------------ rooms
def room(X0,X1,Y0,Y1,H,up,low=None,dado=4.6,floor=None,holes=(),trim='#EADFC8',ceil='#EFE8DA',th=.5,skip=''):
    """four walls with holes. holes: (side N|S|E|W, centre, width, z0, z1, 'win'|'door'|'arch', curtain colour or None)"""
    tr=pt(trim,.93,.45); U1=up if not isinstance(up,str) else pt(up); L=low if low is None or not isinstance(low,str) else pt(low); st=tr
    if floor is not None: box('floor',(X1-X0+2,Y1-Y0+2,.2),floor,((X0+X1)/2,(Y0+Y1)/2,-.1),bev=0)
    if ceil and 'C' not in skip: box('ceil',(X1-X0+2,Y1-Y0+2,.2),pt(ceil,.95),((X0+X1)/2,(Y0+Y1)/2,H+.1),bev=0)
    for sd in 'NSEW':
        if sd in skip: continue
        hz=sd in 'NS'; a0,a1=(X0,X1) if hz else (Y0,Y1); c0=dict(N=Y1+th/2,S=Y0-th/2,E=X1+th/2,W=X0-th/2)[sd]; s_=dict(N=-1,S=1,E=-1,W=1)[sd]
        def bx(n,a,b,z0,z1,m,t=th,o=0.,bev=0):
            if b-a<.01 or z1-z0<.01: return
            box(n,(b-a,t,z1-z0) if hz else (t,b-a,z1-z0),m,((a+b)/2,c0+o,(z0+z1)/2) if hz else (c0+o,(a+b)/2,(z0+z1)/2),bev=bev)
        def wall(a,b,z0,z1):
            if L is None or z0>=dado: return bx('wl',a,b,z0,z1,U1)
            bx('wl',a,b,z0,min(z1,dado),L); 
            if z1>dado: bx('wl',a,b,dado,z1,U1); bx('dd',a,b,dado-.12,dado+.12,st,th+.14)
        e=a0
        for (_,c,w,z0,z1,k,cu) in sorted([h for h in holes if h[0]==sd],key=lambda h:h[1]):
            a,b=c-w/2,c+w/2; wall(e,a,0,H); wall(a,b,0,z0); wall(a,b,z1,H); e=b
            if k=='door':      # there is a hallway behind every door
                n=s_*-5.; bx('hw_',a-4,b+4,0,H,pt('#D9C39A'),.3,n); box('hf_',(b-a+8,5.6,.2) if hz else (5.6,b-a+8,.2),pt('#A8784A'),((a+b)/2,c0+n/2,-.12) if hz else (c0+n/2,(a+b)/2,-.12),bev=0); [box('hs_',(.3,5.4,H) if hz else (5.4,.3,H),pt('#CDB68C'),(g,c0+n/2,H/2) if hz else (c0+n/2,g,H/2),bev=0) for g in(a-4,b+4)]; box('hc_',(b-a+8,5.6,.2) if hz else (5.6,b-a+8,.2),pt('#D9CDB4'),((a+b)/2,c0+n/2,H) if hz else (c0+n/2,(a+b)/2,H),bev=0)
            for q in(a,b): bx('fr',q-.18,q+.18,z0,z1+.18,tr,th+.3,bev=.04)
            bx('fr',a-.18,b+.18,z1-.05,z1+.31,tr,th+.34,bev=.04)
            if k=='win':
                bx('sl',a-.4,b+.4,z0-.2,z0+.05,tr,th+1.0,s_*.35,bev=.05); [bx('mu',q-.09,q+.09,z0,z1,tr,.22) for q in np.linspace(a,b,max(2,int(w/2.6)+1)+1)[1:-1]]; bx('mu',a,b,z0+(z1-z0)*.68-.08,z0+(z1-z0)*.68+.08,tr,.18)      # a little thinner than the upright: two faces in one plane give a black square
                if cu:
                    cm=pt(cu,.8,.85); z=z1+.7; tube('rod',[(a-1.5,c0+s_*.75,z),(b+1.5,c0+s_*.75,z)] if hz else [(c0+s_*.75,a-1.5,z),(c0+s_*.75,b+1.5,z)],.08,wd('#6A3F1E','#7E5030'))
                    for qa,qb in((a-1.5,a+.15),(b-.15,b+1.5)):
                        n=26; P=[(qa+(qb-qa)*i/n,c0+s_*(.62+.17*math.sin(i*1.25+qa))) for i in range(n+1)]; P=P if hz else [(y,x) for x,y in P]; mesh('cu',[(x,y,zz) for x,y in P for zz in(z0-1.4,z)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],cm)
        wall(e,a1,0,H); bx('sk',a0,a1,0,.55,tr if L is None else wd('#6A3F1E','#7E5030'),th+.16,bev=.03) if not [h for h in holes if h[0]==sd and h[5]!='win'] else None
def outside(name,im,emit=1.2,R=60,z0=-10,z1=40,c=(0,0),rep=2.2,sides='NSEW'):
    m=picture(name,im,emit=emit); O=[]
    for sd,p in dict(N=((-R,R),(R,R)),S=((R,-R),(-R,-R)),E=((R,R),(R,-R)),W=((-R,-R),(-R,R))).items():
        if sd not in sides: continue
        (x0,y0),(x1,y1)=p; o=quad('sky'+sd,[(x0+c[0],y0+c[1],z0),(x1+c[0],y1+c[1],z0),(x1+c[0],y1+c[1],z1),(x0+c[0],y0+c[1],z1)],m); o.visible_shadow=False; o.visible_diffuse=False; [setattr(l,'uv',(l.uv[0]*rep,l.uv[1])) for l in o.data.uv_layers[0].data]; O.append(o)
    return O
def town_img(night=False,sky=((104,176,236),(214,234,246)),seed=3):
    """roofs and trees seen from a window"""
    im=grad([(0,sky[0]),(1,sky[1])],2000,1000); 
    if not night: im=clouds(im,(253,253,255),seed,210,5,1.1)
    d=ImageDraw.Draw(im); r=random.Random(seed)
    if night: [d.ellipse((x,y,x+q,y+q),fill=(240,240,255)) for x,y,q in [(r.randrange(2000),r.randrange(520),r.choice((2,3,4))) for _ in range(150)]]; d.ellipse((1500,120,1600,220),fill=(252,248,226))
    for row,(y0,s) in enumerate(((640,1.),(740,1.35))):
        x=-60
        while x<2000:
            w=int(r.randrange(90,170)*s); h=int(r.randrange(90,220)*s); c=r.choice([(236,206,160),(226,180,140),(204,214,220),(240,222,190),(214,160,130)]); c=tuple(int(v*(.22 if night else .92+.08*row)) for v in c); d.rectangle((x,y0-h,x+w,1000),fill=c); rc=tuple(int(v*(.25 if night else 1)) for v in r.choice([(196,92,64),(176,84,70),(90,120,150)])); d.polygon([(x-8,y0-h),(x+w+8,y0-h),(x+w-14,y0-h-34*s),(x+14,y0-h-34*s)],fill=rc)
            for i in range(int(w//(34*s))):
                for j in range(int(h//(46*s))): lit=r.random()<.4; d.rectangle((x+12+i*34*s,y0-h+14+j*46*s,x+12+i*34*s+16*s,y0-h+14+j*46*s+24*s),fill=((255,214,120) if lit else (40,46,80)) if night else (120,164,190))
            x+=w+r.randrange(6,50)
        for i in range(34): x,q=r.randrange(2000),r.randrange(26,60); g=r.choice([(80,150,74),(104,172,84),(62,130,70)]); g=tuple(int(v*(.25 if night else 1)) for v in g); d.ellipse((x-q,y0+60-q,x+q,y0+60+q),fill=g)
    d.rectangle((0,900,2000,1000),fill=(26,40,40) if night else (120,176,92)); return im.filter(ImageFilter.GaussianBlur(2.5))
# ------------------------------------------------------------------ furniture
def table(x,y,w=6,d=3.6,h=4.,m=None,cloth=None,name='tb'):
    m=m or wd(); box(name,(w,d,.26),m,(x,y,h-.13),bev=.08); [box(name,(.34,.34,h-.2),m,(x+a*(w/2-.35),y+b*(d/2-.35),(h-.2)/2),bev=.05) for a in(-1,1) for b in(-1,1)]; box(name,(w-.8,d-.8,.5),m,(x,y,h-.5),bev=.04)
    if cloth: box('cl',(w+.5,d+.5,.07),cloth,(x,y,h+.035),bev=.03); [box('cl',(w+.5,.07,1.1),cloth,(x,y+q*(d/2+.25),h-.5),bev=.02) for q in(-1,1)]; [box('cl',(.07,d+.5,1.1),cloth,(x+q*(w/2+.25),y,h-.5),bev=.02) for q in(-1,1)]
def chair(x,y,rot=0,m=None,h=2.5,back=2.7,cu=None):
    """rot 0: the sitter looks to -y"""
    m=m or wd('#7A4A26','#9C6638'); e=empty('ch'); e.location=(x,y,0); e.rotation_euler=(0,0,rot); box('c1',(2.0,1.9,.2),m,(0,0,h-.1),e,.07); [box('c2',(.2,.2,h+back),m,(q*.88,.86,(h+back)/2),e,.05) for q in(-1,1)]; [box('c2',(.2,.2,h-.1),m,(q*.86,-.80,(h-.1)/2),e,.05) for q in(-1,1)]; [box('c3',(1.7,.14,.42),m,(0,.86,h+z),e,.05) for z in(.8,1.6,2.45)]
    if cu: box('c4',(1.8,1.7,.24),cu,(0,-.02,h+.06),e,.12)
    return e
def sofa(x,y,rot=0,w=8.,m='#3F8F88',cu='#F0B13C',h=2.5):
    e=empty('so'); e.location=(x,y,0); e.rotation_euler=(0,0,rot); a=pt(m,.84,.85); b=pt(cu,.85,.85); box('s1',(w,3.0,1.35),a,(0,0,1.05),e,.25); [box('s2',((w-1.5)/2-.05,2.7,.75),a,(q*(w-1.5)/4,-.12,h-.36),e,.24) for q in(-1,1)]; box('s3',(w,1.1,4.6),a,(0,1.35,2.75),e,.40); [box('s4',(1.15,3.3,3.5),a,(q*(w/2-.1),-.05,2.05),e,.38) for q in(-1,1)]; [box('sl',(.3,.3,.5),wd(),(q*(w/2-.5),r*1.1,.22),e,.05) for q in(-1,1) for r in(-1,1)]
    for q in(-1,1): o=box('s5',(1.75,.7,1.75),b,(q*(w/2-1.7),.42,h+.85),e,.30); o.rotation_euler=(-.22,q*.12,0)
def books(x,y,z,w,seed=1,h=1.2,d=.8,parent=None):
    r=random.Random(seed); c=['#C4473A','#2F6FB0','#E2A83A','#3F8F5F','#7A4E8C','#E8E0CC','#D9743A','#2E3F66']; e=x-w/2
    while e<x+w/2-.2: t=r.uniform(.14,.30); hh=h*r.uniform(.72,1.); box('bk',(t,d*r.uniform(.8,1.),hh),fl(r.choice(c),.6),(e+t/2,y,z+hh/2),parent,.02); e+=t+.015; e+=r.choice((0,0,0,0,.35))
def shelf(x,y,z,w,m=None,rot=0): return box('sf',(w,1.0,.18),m or wd('#7A4A26','#9C6638'),(x,y,z),bev=.05)
def bookcase(x,y,w=5,h=9,n=4,seed=1,m=None,d=1.3):
    m=m or wd('#7A4A26','#9C6638'); [box('bc',(.22,d,h),m,(x+q*w/2,y,h/2),bev=.05) for q in(-1,1)]; box('bc',(w,.12,h),m,(x,y+d/2-.08,h/2),bev=0); r=random.Random(seed)
    for i in range(n+1): box('bc',(w,d,.2),m,(x,y,.2+i*(h-.3)/n),bev=.04)
    for i in range(n):
        z=.3+i*(h-.3)/n; k=r.random()
        if k<.7: books(x-w*.12,y-.1,z,w*.62,seed*9+i,min(1.5,(h-.3)/n*.75)); pot(x+w*.34,y-.1,z,.36,seed+i)
        else: [box('bx',(w*.26,d*.7,(h-.3)/n*.5),pt(r.choice(('#D9A35A','#6FA6A0','#C96A50'))),(x+(j-1)*w*.3,y-.05,z+(h-.3)/n*.25),bev=.05) for j in range(3)]
def pot(x,y,z=0,s=1.,seed=1,c='#C0603A',kind='bush'):
    r=random.Random(seed); m=pt(c,.8); revolve('pt',[(.001,0),(.62*s,0),(.86*s,1.25*s),(.95*s,1.25*s),(.95*s,1.5*s),(.78*s,1.5*s),(.72*s,1.3*s),(.001,1.3*s)],m,None,28).location=(x,y,z); g=[fl(k,.55) for k in('#2F7A3A','#46A04A','#73BE5A')]
    if kind=='bush':
        for i in range(15): a=i*2.4; q=.55+.45*U(i,seed); o=sphere('lf',1,g[i%3],None,(x+.62*s*math.cos(a)*q,y+.62*s*math.sin(a)*q,z+(1.75+.16*i*.8)*s),(.17*s,.42*s,.78*s),12); o.rotation_euler=(.35+.5*q,0,a+1.57)
    else:
        for i in range(9): a=i*2.4; P=[(x,y,z+1.2*s),(x+.7*s*math.cos(a),y+.7*s*math.sin(a),z+(2.6+.2*i)*s),(x+1.6*s*math.cos(a),y+1.6*s*math.sin(a),z+(2.7+.1*i)*s)]; leaf(P,.42*s,g[i%3])
def leaf(P,w,m,n=9):
    P=spl(np.array(P,float),n); V=[];F=[]
    for i,p in enumerate(P):
        t=i/(n-1); d=P[min(n-1,i+1)]-P[max(0,i-1)]; s=np.cross(d,(0,0,1.)); s/=np.linalg.norm(s)+1e-9; q=w*math.sin(math.pi*min(1,t*.92+.06))**.8; V+=[tuple(p-s*q),tuple(p+np.array([0,0,-.10*w])),tuple(p+s*q)]
    for i in range(n-1): a=i*3; F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    return mesh('lfb',V,F,m)
def frame(x,y,z,w,h,im,face='S',c='#8A5A30',name=None):
    """a framed picture; the wall is behind it"""
    d=dict(S=(0,-1),N=(0,1),E=(1,0),W=(-1,0))[face]; hz=face in 'NS'; box('pf',(w+.36,.16,h+.36) if hz else (.16,w+.36,h+.36),wd(c,c) if c!='#FFFFFF' else fl(c),(x+d[0]*.06,y+d[1]*.06,z),bev=.05); face_quad('pq',(x+d[0]*.16,y+d[1]*.16,z),w,h,face,picture(name or 'pic%x'%(hash((im.size,im.tobytes()[:9000:7]))&0xffffff),im))
def art(k,w=600,h=460):
    im=PI.new('RGB',(w,h),(238,214,170)); d=ImageDraw.Draw(im)
    if k==0: d.rectangle((0,0,w,h),fill=(130,190,214)); d.polygon([(0,300),(160,120),(330,300)],fill=(90,130,150)); d.polygon([(180,320),(380,90),(600,320)],fill=(70,110,136)); d.polygon([(320,160),(380,90),(440,160),(400,150),(380,170),(350,150)],fill=(250,250,250)); d.rectangle((0,300,w,h),fill=(96,160,96)); d.ellipse((440,40,520,120),fill=(250,214,110))
    if k==1: d.rectangle((0,0,w,h),fill=(244,196,120)); d.rectangle((0,290,w,h),fill=(52,110,150)); d.polygon([(200,280),(330,60),(330,280)],fill=(250,246,236)); d.polygon([(345,280),(345,100),(440,280)],fill=(214,80,60)); d.polygon([(170,300),(470,300),(420,350),(220,350)],fill=(110,60,40)); d.ellipse((60,60,140,140),fill=(236,110,70))
    if k==2: d.rectangle((0,0,w,h),fill=(40,48,96)); [d.ellipse((x,y,x+7,y+7),fill=(250,240,200)) for x,y in [(int(U(i,1)*w),int(U(i,2)*h)) for i in range(60)]]; d.ellipse((330,240,560,470),fill=(230,150,70)); d.arc((270,300,620,420),0,360,fill=(250,214,150),width=16); d.polygon([(150,120),(200,40),(250,120),(250,300),(150,300)],fill=(240,240,246)); d.polygon([(150,240),(100,320),(150,310)],fill=(214,70,60)); d.polygon([(250,240),(300,320),(250,310)],fill=(214,70,60)); d.ellipse((178,130,222,174),fill=(110,180,220)); d.polygon([(170,305),(230,305),(200,390)],fill=(250,190,70))
    if k==3: d.rectangle((0,0,w,h),fill=(236,232,220)); [d.ellipse((x-r,y-r,x+r,y+r),fill=c) for x,y,r,c in((160,200,90,(224,110,80)),(330,150,70,(240,180,70)),(420,290,100,(80,150,150)),(240,320,60,(60,80,130)))]
    if k==4: d.rectangle((0,0,w,h),fill=(250,226,120)); d.rectangle((0,330,w,h),fill=(120,180,90)); d.rectangle((210,180,400,340),fill=(230,110,90)); d.polygon([(190,190),(305,80),(420,190)],fill=(120,60,50)); d.rectangle((280,250,330,340),fill=(90,60,44)); d.ellipse((470,40,560,130),fill=(250,150,60)); [d.line((x,330,x,300),fill=(60,130,60),width=6) for x in range(20,600,40)]
    if k==5: return photo_(0)
    if k==6: return photo_(1)
    return im
def photo_(k): import places; return places.photo(k)
def lampst(x,y,h=7.4,m='#F2D9A0',on=False): st=fl('#5A3A22',.4); tube('ls',[(x,y,.2),(x,y,h-1.2)],.10,st); revolve('lb',[(.001,0),(.9,0),(.9,.14),(.2,.3),(.001,.3)],st).location=(x,y,0); s=M('lsh%d'%on,flat,hx(m),.8,3.5 if on else .25); revolve('lh',[(1.25,-1.5),(.78,0),(.72,0),(1.19,-1.5)],s).location=(x,y,h)
def tlamp(x,y,z,on=False,c='#F2D9A0',b='#4F8FA0'): revolve('tl',[(.001,0),(.42,0),(.5,.2),(.34,.8),(.12,1.1),(.10,1.4),(.001,1.4)],pt(b,.8,.3)).location=(x,y,z); revolve('tls',[(.95,1.2),(.55,2.3),(.50,2.3),(.89,1.2)],M('tsh%d'%on,flat,hx(c),.8,4. if on else .25)).location=(x,y,z)
def rug(x,y,w,d,c1='#B8443C',c2='#F0D9A8',c3='#2F5F7A'): [box('rg',(w-i*1.1,d-i*1.1,.08+.02*i),pt(c,.86,.95,1.2),(x,y,.05+.012*i),bev=.03) for i,c in enumerate((c1,c2,c1,c3,c2,c1)) if min(w,d)-i*1.1>.6]
# ------------------------------------------------------------------ outdoors
def treeb(x,y,s=1.,seed=1,z=0,cols=('#2F7A34','#459A42','#6DB84E'),bark='#6B4A30'):
    """a real tree: trunk, forked branches, a crown of many clumps, leaves on their edge"""
    r=random.Random(seed*7+int(x*3)); b=M('bk'+bark,paint,tuple(v*.7 for v in hx(bark)),hx(bark),.9,1.4); g=[M('tl%s'%c,paint,tuple(v*.82 for v in hx(c)),hx(c),.75,.9) for c in cols]; h=5.4*s; T_=[(x,y,z-.2),(x+.25*s,y,z+2.2*s),(x-.1*s,y+.1*s,z+h)]; tube('trk',T_,[.62*s,.44*s,.34*s],b)
    tips=[]
    for i in range(6): a=i*1.05+r.random()*.6; l=r.uniform(2.0,3.3)*s; p0=(x-.05*s,y+.05*s,z+h*r.uniform(.66,.98)); p2=(x+math.cos(a)*l,y+math.sin(a)*l,z+h+r.uniform(.9,2.6)*s); tube('trk',[p0,((p0[0]+p2[0])/2,(p0[1]+p2[1])/2,(p0[2]+p2[2])/2-.25*s),p2],[.24*s,.17*s,.09*s],b); tips.append(p2)
    tips+=[(x,y,z+h+2.6*s),(x+.8*s,y-.5*s,z+h+3.6*s)]; LV=[]
    for i,t in enumerate(tips):
        for j in range(5): q=r.uniform(.85,1.45)*s; c=(t[0]+r.uniform(-1.2,1.2)*s,t[1]+r.uniform(-1.2,1.2)*s,t[2]+r.uniform(-.5,1.1)*s); k=2 if c[2]>z+h+2.9*s else 1 if c[2]>z+h+1.5*s else 0; sphere('lf',q,g[k],None,c,(1,1,.84),14); LV.append((c,q,k))
    for k in range(3):   # single leaves on the clumps
        V=[];F=[]
        for c,q,kk in LV:
            if kk!=k: continue
            for _ in range(34):
                u,v=r.uniform(0,math.tau),r.uniform(-.5,1.); n=np.array([math.cos(u)*math.sqrt(1-v*v),math.sin(u)*math.sqrt(1-v*v),v]); p=np.array(c)+n*q*np.array([1,1,.84]); t1=np.cross(n,[r.random()-.5,r.random()-.5,.3]); t1/=np.linalg.norm(t1)+1e-9; t2=np.cross(n,t1); w=.21*s; i0=len(V); V+=[tuple(p-t1*w*1.5+n*.02),tuple(p+t2*w*.62+n*.10*s),tuple(p+t1*w*1.5+n*.05*s),tuple(p-t2*w*.62+n*.10*s)]; F.append((i0,i0+1,i0+2,i0+3))
        if V: mesh('lfl',V,F,g[min(2,k+1)])
def people_img(seed,w=360,h=400,night=False,bg=(150,196,214),what='class'):
    """who is behind a window"""
    r=random.Random(seed); im=PI.new('RGB',(w,h),bg if not night else (250,206,120)); d=ImageDraw.Draw(im); ink=(34,22,66)
    if what=='class': d.rectangle((20,40,w-20,150),fill=(44,96,80)); [d.line((50+i*70,80,95+i*70,80+10*(i%2)),fill=(230,240,230),width=6) for i in range(4)]
    if what=='home': d.rectangle((0,0,w,h),fill=(238,204,150) if not night else (252,212,130)); d.rectangle((40,60,130,150),fill=(120,170,190),outline=(120,80,50),width=8)
    for i in range(r.choice((2,3,3) if what=='class' else (0,1,1,2))):
        x=60+i*(w-90)/2.4+r.randrange(-14,14); y=h-150+r.randrange(-16,20); c=r.choice([(234,241,248),(90,150,200),(214,110,90),(240,180,70),(110,170,120)]) if what!='class' else (234,241,248); hc=r.choice([(36,34,46),(74,46,34),(52,36,32),(190,150,80)]); d.rounded_rectangle((x-48,y+38,x+48,h+40),26,fill=c,outline=ink,width=5); d.ellipse((x-50,y-52,x+50,y+48),fill=(252,248,250),outline=ink,width=5); d.chord((x-54,y-60,x+54,y+44),178,362,fill=hc,outline=ink,width=4); f=r.choice((-10,0,10)); [d.ellipse((x+q+f-5,y-4,x+q+f+5,y+12),fill=ink) for q in(-16,16)]; d.arc((x+f-14,y+10,x+f+14,y+32),20,160,fill=ink,width=4)
    d.polygon([(w*.08,h),(w*.34,0),(w*.46,0),(w*.20,h)],fill=tuple(min(255,int(v*1.12)) for v in im.getpixel((5,5)))) if not night else None; return im.filter(ImageFilter.GaussianBlur(.8))
def facade(x,y,w,h,c,face='S',cols=None,rows=None,night=False,what='home',seed=1,roof='#B5533C',shut=None,z0=0.,d=8.,balc=False,emit=.0,ww=2.2,wh=3.1):
    """a house front with windows in which somebody lives. (x,y) = middle of the front"""
    s={'S':-1,'N':1}[face]; wm=pt(c); tr=pt('#F2EBDC',.94,.5); box('hs',(w,d,h),wm,(x,y-s*d/2,z0+h/2),bev=.05); box('hr',(w+.7,d+.7,.45),tr,(x,y-s*d/2,z0+h),bev=.08); box('hrr',(w+.2,d+.2,.7),pt(roof,.85),(x,y-s*d/2,z0+h+.5),bev=.1); cols=cols or max(1,int(w/4.2)); rows=rows or max(1,int((h-1)/5.4)); r=random.Random(seed)
    for i in range(cols):
        for j in range(rows):
            X=x+(i-(cols-1)/2)*w/cols; Z=z0+h*(j+.55)/rows; lit=night and r.random()<.6; box('hw',(ww+.5,.3,wh+.5),tr,(X,y+s*.05,Z),bev=.04); k=r.randrange(12); face_quad('hq',(X,y+s*.23,Z),ww,wh,face,picture(f'win_{what}{int(night and lit)}{k}',people_img(k,night=night and lit,what=what),emit=(1.6 if lit else .0) if night else .22) if (lit or not night) else fl('#26304E',.12)); box('hm',(.12,.12,wh),tr,(X,y+s*.27,Z),bev=.02); box('hm',(ww,.12,.12),tr,(X,y+s*.27,Z+wh*.18),bev=.02); box('hs2',(ww+.9,.8,.18),tr,(X,y+s*.35,Z-wh/2-.28),bev=.04)
            if shut and r.random()<.8: [box('hsh',(.95,.16,wh+.3),pt(shut,.8),(X+q*(ww/2+.72),y+s*.12,Z),bev=.04) for q in(-1,1)]
            if balc and j and r.random()<.5: box('hb',(ww+1.6,1.5,.2),tr,(X,y+s*.8,Z-wh/2-.35),bev=.04); [tube('hbr',[(X-ww/2-.7+q*(ww+1.4)/7,y+s*1.45,Z-wh/2-.3),(X-ww/2-.7+q*(ww+1.4)/7,y+s*1.45,Z-wh/2+1.1)],.05,fl('#2B3550',.4)) for q in range(8)]; tube('hbr',[(X-ww/2-.75,y+s*1.45,Z-wh/2+1.1),(X+ww/2+.75,y+s*1.45,Z-wh/2+1.1)],.07,fl('#2B3550',.4))
            elif r.random()<.45: box('hfb',(ww,.55,.45),pt('#9A5A34'),(X,y+s*.6,Z-wh/2-.02),bev=.05); [sphere('hfl',.24,fl(r.choice(('#E8505A','#F2B23C','#E77FB3','#5FAE4E','#4C9A44')),.7),None,(X-ww/2+.25+q*.3,y+s*(.55+.18*U(q,j)),Z-wh/2+.36),seg=10) for q in range(int(ww/.3))]
def shopf(x,y,w,sign,kind,c,sc,face='S',h=12.,aw=('#D9483A','#F6EFE0'),seed=1,night=False,fg=(255,246,214)):
    """a shop at street level: board, awning, open front with goods"""
    s={'S':-1,'N':1}[face]; r=random.Random(seed); wm=pt(c); tr=pt('#F2EBDC',.94,.5); ow=w-1.4; [box('sw',(.7,1.,h),wm,(x+q*(w/2-.35),y-s*.5,h/2),bev=.06) for q in(-1,1)]; box('sw',(w,1.,h-10.6),wm,(x,y-s*.5,(h+10.6)/2),bev=.05); face_quad('sgn',(x,y+s*.36,h-.75),w-.8,1.5,face,board(sign,w-.8,1.5,tuple(int(sc[i:i+2],16) for i in(1,3,5)),fg,'latin',.62)); box('sgb',(w-.5,.3,1.75),tr,(x,y+s*.15,h-.75),bev=.05)
    box('sfl',(ow,5.4,.2),checker('shfl','#D9C9A8','#B89A74',1.4),(x,y-s*3.2,.35),bev=0); box('sbw',(ow,.3,10.6),pt('#C98F5A' if not night else '#E0A860'),(x,y-s*5.9,3.8),bev=0); [box('ssw',(.3,5.8,10.6),pt('#B87F4C'),(x+q*(ow/2+.1),y-s*3.,3.8),bev=0) for q in(-1,1)]; box('sc',(ow,6,.2),pt('#E8DCC4'),(x,y-s*3.,10.6),bev=0)
    n=max(6,int(w*1.1)); A,B=fl(aw[0],.8),fl(aw[1],.8)
    for i in range(n): xa,xb=x-w/2+.1+(w-.2)*i/n,x-w/2+.1+(w-.2)*(i+1)/n; m=A if i%2 else B; mesh('aw',[(xa,y+s*3.2,9.4),(xb,y+s*3.2,9.4),(xb,y+s*.1,10.5),(xa,y+s*.1,10.5)],[(0,1,2,3)],m); mesh('aw',[(xa,y+s*3.2,8.95),((xa+xb)/2,y+s*3.22,8.75),(xb,y+s*3.2,8.95),(xb,y+s*3.2,9.4),(xa,y+s*3.2,9.4)],[(0,1,2,3,4)],m)
    P=['#E2553F','#F2B23C','#4F9A4A','#8E5AA8','#3F86C4','#F0803C','#D9486E']; sh=wd('#8A5A30','#A87040'); Y=y-s*5.4
    if kind in('general','books','shoes','bakery'):
        for j in range(6):
            box('shl',(ow-.3,.9,.14),sh,(x,Y,1.6+j*1.5),bev=.03)
            if kind=='books': books(x,Y,1.7+j*1.5,ow-.6,seed+j,1.15,.7)
            else:
                q=-ow/2+.5
                while q<ow/2-.4:
                    cc=fl(r.choice(P),.5)
                    if kind=='general': k=r.random(); (box('pk',(.5,.5,.6+.6*r.random()),cc,(x+q,Y,2.15+j*1.5),bev=.05) if k<.6 else (lambda o:setattr(o,'location',(x+q,Y,1.68+j*1.5)))(revolve('jr',[(.001,0),(.28,0),(.30,.8),(.2,.9),(.2,1.),(.001,1.)],cc,None,14))); q+=.68
                    if kind=='shoes': [sphere('shy',1,cc,None,(x+q+u*.2,Y-s*.1,1.85+j*1.5),(.15,.38,.20),10) for u in(-1,1)]; q+=1.05
                    if kind=='bakery': sphere('brd',1,fl(r.choice(('#D98F45','#E8B060','#C4742E')),.6),None,(x+q,Y,1.9+j*1.5),(.36,.30,.22),12); q+=.86
        box('ctr',(ow-1.,1.6,3.3),wd('#7A4A26','#9C6638'),(x,y-s*1.6,1.65),bev=.08); [(lambda o:setattr(o,'location',(x-ow/2+1.4+i*.95,y-s*1.5,3.3)))(revolve('jar',[(.001,0),(.34,0),(.36,.9),(.25,1.),(.25,1.15),(.001,1.15)],fl(P[(i+seed)%7],.25),None,18)) for i in range(int(ow*.45))]
    if kind=='fruit':
        for j in range(3):
            for i in range(int(ow/1.7)):
                X=x-ow/2+1.0+i*1.7; Yb=y-s*(.6+j*1.25); Z=2.0+j*.85; o=box('crt',(1.6,1.2,.6),sh,(X,Yb,Z),bev=.05); cc=fl(['#E2553F','#F2B23C','#6FAE4A','#F0803C','#8E3A4E','#E8D04A'][(i*2+j)%6],.45); [sphere('fr',.21,cc,None,(X-.55+.37*(q%4),Yb-.35+.35*(q//4),Z+.38+.12*U(q,i)),seg=10) for q in range(12)]
        box('crs',(ow-.4,4.2,1.6),sh,(x,y-s*2.2,.9),bev=.05)
    if kind=='tea':
        box('ctr',(ow-.6,1.7,3.3),wd('#6A3F1E','#8A5A30'),(x,y-s*1.3,1.65),bev=.08); al=fl('#C9CCD2',.25); e=empty('ket'); e.location=(x-1.7,y-s*1.4,3.35); revolve('kb',[(.001,0),(.7,0),(.85,.4),(.75,.9),(.4,1.2),(.1,1.3),(.001,1.4)],al,e,28); tube('sp',[(.7,0,.4),(1.1,0,.7),(1.3,0,1.1)],[.14,.1,.08],al,e); tube('hh',[(-.5,0,1.),(0,0,1.8),(.5,0,1.)],.05,al,e); [(lambda o:setattr(o,'location',(x+.1+i*.42,y-s*1.0,3.32)))(revolve('gls',[(.001,0),(.14,0),(.19,.44),(.001,.42)],fl('#B8662E',.2),None,14)) for i in range(7)]; [(lambda o:setattr(o,'location',(x-ow/2+1+i*1.0,Y,4.6)))(revolve('jar',[(.001,0),(.36,0),(.38,1.),(.27,1.1),(.27,1.3),(.001,1.3)],fl(P[i%7],.3),None,18)) for i in range(int(ow-1))]; box('shl',(ow-.3,.9,.14),sh,(x,Y,4.5),bev=.03)
    if kind=='tailor': [box('sht',(1.1,.25,2.2),fl(P[i%7],.8),(x-ow/2+1.1+i*1.4,Y,4.6),bev=.14) for i in range(int(ow/1.4))]; tube('rl',[(x-ow/2+.3,Y,5.9),(x+ow/2-.3,Y,5.9)],.06,fl('#C9CCD2',.3)); box('ctr',(ow-1.,1.6,3.3),wd('#7A4A26','#9C6638'),(x,y-s*1.6,1.65),bev=.08)
    lm=fl('#FFE2A8',.5,6. if night else .6); [sphere('blb',.24,lm,None,(x+q*ow*.28,y-s*1.8,9.7),seg=12) for q in(-1,1)]
def streetlamp(x,y,s=1,on=False,face=-1): m=fl('#2F4A4A',.45); tube('slp',[(x,y,0),(x,y,12.5*s),(x,y+face*.6*s,13.4*s),(x,y+face*2.4*s,13.5*s)],[.24*s,.15*s,.11*s,.10*s],m); revolve('slb',[(.001,0),(.5*s,0),(.42*s,.9*s),(.24*s,1.1*s),(.001,1.1*s)],m).location=(x,y,0); sphere('sll',.46*s,fl('#FFE9B0',.4,9. if on else .4),None,(x,y+face*2.6*s,13.2*s),(1,1.4,.55),14)
def ground(name,c1,c2,w,d,x=0,y=0,z=-.1,scale=.25,rough=.9): return box(name,(w,d,.2),M(name,paint,hx(c1),hx(c2),rough,scale),(x,y,z),bev=0)
def road(y,w,x0=-120,x1=120,zebra=(),wet=False,c=('#54545E','#6A6A74')):
    m=N('asph'); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=.35,_Detail=8.,_Roughness=.7); m.l(g,n.inputs[0]); k=.62 if wet else 1.; m.l(m.ramp(n.outputs[0],[(.3,tuple(v*k for v in hx(c[0]))),(.7,tuple(v*k for v in hx(c[1])))]),m.p.inputs['Base Color'])
    if wet: m.l(m.ramp(n.outputs[0],[(.42,(.03,.03,.03)),(.56,(.35,.35,.35))]),m.p.inputs['Roughness'])
    else: m.set(Roughness=.8)
    box('road',(x1-x0,w,.2),m.m,((x0+x1)/2,y,-.1),bev=0); wm=fl('#EDEAE0',.7); [box('ds',(3.2,.32,.03),wm,(x0+4+i*7,y,.01),bev=0) for i in range(int((x1-x0)/7))]; [box('zb',(4.8,.95,.034),wm,(zx,y-w/2+1.2+i*1.9,.013),bev=0) for zx in zebra for i in range(int((w-1)/1.9))]
def pavement(y0,y1,x0=-120,x1=120,c=('#D8C09A','#C6AA84'),h=.30,kerb=None):
    m=parquet('pave%d'%int(y0),*c,1.6,2.4,.85); box('pv',(x1-x0,abs(y1-y0),h+.2),m,((x0+x1)/2,(y0+y1)/2,h/2-.1),bev=0)
    if kerb is not None: a,b=fl('#EDE8DA',.7),fl('#E2A93A',.7); [box('kb',(2.95,.45,h+.12),a if i%2 else b,(x0+1.5+i*3,kerb,(h+.12)/2-.02),bev=.05) for i in range(int((x1-x0)/3))]
def sun(W,d,e=5.2,c=(1,.86,.66),ang=.02): _lamp(W,'sun','SUN',(0,0,60),Vector(d).to_track_quat('-Z','Y').to_euler(),e,c,ang=ang)
def skydome(name,stops,emit=1.05,cl=None,seed=4,cap=None,stars=False,R=135,z1=95):
    from places import sky_ring
    im=grad(stops); im=clouds(im,cl,seed,260,7,1.1) if cl else im
    if stars: d=ImageDraw.Draw(im); [d.ellipse((x,y,x+4,y+4),fill=(236,236,255)) for x,y in [(int(U(i,1)*2400),int(U(i,2)*560)) for i in range(260)]]; d.ellipse((1500,130,1590,220),fill=(252,248,226))
    W0=im.width; n=260; A=np.asarray(im).astype('f4'); f=np.linspace(0,1,n)[None,:,None]; A[:,W0-n:]=A[:,W0-n:]*(1-f)+A[:,:n][:,::-1]*f; im=PI.fromarray(A.astype('u1'))      # the sky closes without a seam
    top=stops[0][1]; return sky_ring(name,im,emit,R,-10,z1,cap or '#%02x%02x%02x'%tuple(int(v) for v in top))
