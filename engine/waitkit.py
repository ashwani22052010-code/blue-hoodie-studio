"""Things and creatures of the long film 'wait': pickle jar (closed, open, lid), apple, brass bell, tin of tea, red mitten, flamingo ring, flippers, old door with a hole like a little girl, framed photo of the grandparents, nail,
chair with coats, soup pot, burning pancakes, penguin, steam engine with wagons, lantern of the boy, snowdrift, footprints. Live: jars(), penguin(), train(), prints(), lookout() = the door seen from the inside with any place behind it."""
import math,numpy as np,os
from things import *
import things,fx,hands,doorway
from things import bx3,_pil
from doorway import dframe,DW,DH
from wonder import M_
from mathutils import Matrix,Euler,Vector
from PIL import Image as PI_,ImageDraw as ID_
S,C=math.sin,math.cos
COL.update(pkg='#B9D9A0',pkl='#5F8F2E',pkl2='#86AE3C',lidr='#D9483A',apr='#D8322E',apl='#5DA43C',stem='#6A4426',bra='#E3AC3A',brad='#A87420',strap='#A8443A',tin1='#2F7F6A',tin2='#F2D489',mitr='#D8322E',mitr2='#B02226',flam='#F26A9A',flam2='#FBD0DE',flip='#F0902A',odoor='#A8743E',odoor2='#8A5A2E',hole='#2A1C24',gfr='#8A5A30',gfpic='#CDBB98',potr='#D9483A',potr2='#A8342A',soupo='#E8A048',pcak='#D99A4A',pcak2='#5A3420',pen1='#2A3046',pen2='#FBFBFF',peno='#F2A23C',loc1='#23303F',loc2='#C8403A',loc3='#E0AE48',loci='#4A5262',lglow='#FFE9A8',wag='#7A2F36',wagw='#FFD98A',snw='#F2F7FF',snw2='#C9D9F2',coat1='#3C4857',coat2='#B8443C',coat3='#5FA08F',coat4='#C98A3C',chw_='#6E4426')
def pjar(lid=1,full=1):
    """a jar of pickles, about a hand high"""
    g=[lathe([(.02,0),(.38,0),(.43,.07),(.43,.78),(.36,.90),(.36,1.0),(.31,1.0),(.02,.96)],'pkg',m=36,ol=.8)]
    for i in range(9 if full else 3): a=i*2.4; g.append((sweep(np.array([[.40*C(a),.40*S(a),.16+.07*(i%4)],[.425*C(a+.10),.425*S(a+.10),.34+.07*(i%4)],[.40*C(a+.16),.40*S(a+.16),.54+.07*(i%4)]]),[.03,.085,.03],[.02,.03,.02],10,side=(-S(a),C(a),0)),('pkl','pkl2')[i%2],None,.3))
    return g+(plid(.98) if lid else [])
def plid(z=0.): return [lathe([(.02,z+.20),(.37,z+.20),(.41,z+.16),(.41,z),(.02,z)],'lidr',m=32,ol=.7)]+[(blob((.41*S(a),.41*C(a),z+.09),(.018,.018,.07),None,6,8),'lidr',None,.15) for a in np.arange(20)*TAU/20]
def apple(): return [(sweep(np.stack([np.zeros(24),np.zeros(24),np.interp(np.linspace(0,1,24),[0,1],[-.40,.40])*np.cos(np.linspace(0,1,24)**6*.9)],1),.445*np.sin(np.clip(np.linspace(.05,.985,24),0,1)*math.pi)**.62*(1+.05*np.linspace(-1,1,24)),m=40),'apr',None,1.),rod([(0,0,.26),(.04,0,.40),(.10,0,.52)],.028,'stem',.4,8),(sweep(np.array([[.05,0,.42],[.20,0,.52],[.38,0,.48]]),[.01,.11,.01],[.01,.02,.01],10,side=(0,1,0)),'apl',None,.4)]
def bell(): return [lathe([(.02,.44),(.11,.44),(.16,.36),(.20,.14),(.31,.0),(.27,.0),(.02,.12)],'bra',m=32,ol=.8),(blob((0,0,-.03),(.075,.075,.08),None,10,14),'brad',None,.4),(sweep(np.stack([.12*np.sin(np.linspace(0,TAU,25)),np.zeros(25),.56+.15*np.cos(np.linspace(0,TAU,25))],1),.040,.05,10,side=(0,1,0),cap=(0,0)),'strap',None,.5),(ring(.13,.215,.215,.020,30,8),'brad',None,.2)]
def tin(): return [box((.74,.50,.92),(0,0,0),'tin1',b=.06,ex=8),box((.76,.52,.20),(0,0,.46),'tin2',b=.05,ex=8,ol=.7),(blob((0,-.262,-.04),(.22,.03,.22),None,12,20),'tin2',None,.4),(sweep(np.array([[-.08,-.29,-.14],[0,-.295,.0],[.10,-.29,.10]]),[.01,.07,.01],[.01,.02,.01],8,side=(1,0,-1)),'tin1',None,.2)]
def mitten(): return [(sweep(np.array([[0,0,-.36],[0,0,-.18],[0,0,.06],[.0,0,.26],[0,0,.38]]),[.17,.20,.24,.21,.06],[.10,.12,.13,.12,.05],24),'mitr',None,1.),(sweep(np.array([[.14,0,-.10],[.30,0,.02],[.33,0,.16]]),[.09,.095,.05],m=14),'mitr',None,.8),(sweep(np.array([[0,0,-.52],[0,0,-.32]]),[.19,.19],[.115,.115],24),'mitr2',None,.8)]+[(blob((.19*S(a),.115*C(a),-.42),(.012,.012,.09),None,6,8),'mitr',None,.1) for a in np.arange(14)*TAU/14]
def flamingo():
    """a rubber ring with a proud bird"""
    a=np.linspace(0,TAU,41); g=[(sweep(np.stack([1.30*np.sin(a),-1.12*np.cos(a),a*0],1),.40,m=20,side=(0,0,1),cap=(0,0)),'flam',None,1.1)]; g.append((sweep(spl([(0,-1.40,.25),(0,-1.72,.95),(0,-1.50,1.70),(0,-1.55,2.05)],14),np.interp(np.linspace(0,1,14),[0,1],[.26,.20]),m=18),'flam',None,1.)); g.append((blob((0,-1.62,2.18),(.30,.36,.30),None,16,24),'flam',None,1.)); g.append((sweep(np.array([[0,-1.90,2.18],[0,-2.12,2.12],[0,-2.22,1.92]]),[.15,.12,.03],m=12),'black',None,.6)); g.append((blob((0,-1.90,2.18),(.17,.10,.15),None,10,14),'flam2',None,.4))
    for q in(-1,1): g+=[(blob((q*.24,-1.74,2.26),(.05,.07,.09),None,8,12),'black',None,.05),(sweep(np.array([[q*1.45,-.35,.25],[q*1.78,.25,.42],[q*1.62,.85,.62]]),[.10,.34,.05],[.10,.12,.04],14,side=(0,0,1)),'flam2',None,.8)]
    return g+[(sweep(np.array([[0,1.40,.20],[0,1.72,.52],[0,1.80,.92]]),[.24,.28,.04],[.12,.12,.04],14),'flam2',None,.8)]
def flipper(): return [(sweep(np.array([[0,.34,.12],[0,-.10,.16],[0,-.70,.10],[0,-1.35,.07],[0,-1.62,.06]]),[.24,.30,.42,.60,.56],[.16,.19,.08,.05,.03],22,side=(1,0,0)),'flip',None,.9)]+[(sweep(np.array([[q*.14,-.55,.19],[q*.36,-1.45,.13]]),.035,m=6),'flip',None,.3) for q in(-1,0,1)]
def _hole():
    """the wall behind an old door: a hole, arms up, two bunches"""
    im=PI_.new('RGB',(490,980),(168,116,62)); d=ID_.Draw(im)
    for x in range(20,490,82): d.line((x,0,x+6,980),fill=(150,100,52),width=5)
    for x0,x1 in((60,220),(270,430)):
        for y0,y1 in((70,400),(500,900)): d.rectangle((x0,y0,x1,y1),outline=(134,88,44),width=9)
    k=(44,30,38); w=(196,146,88)
    def shape(o,c):
        d.ellipse((165-o,430-o,325+o,585+o),fill=c); [d.ellipse((x-34-o,y-30-o,x+34+o,y+30+o),fill=c) for x,y in((140,440),(350,440))]; d.rounded_rectangle((190-o,570-o,300+o,780+o),40,fill=c); [d.line([(245,620),(245+q*120,560),(245+q*150,480)],fill=c,width=46+2*o,joint='curve') for q in(-1,1)]; [d.ellipse((245+q*150-26-o,456-o,245+q*150+26+o,508+o),fill=c) for q in(-1,1)]; [d.line([(245+q*28,760),(245+q*44,945)],fill=c,width=52+2*o) for q in(-1,1)]
    shape(11,w); shape(0,k); [d.line([(245+a,520+b),(245+a*1.35,520+b*1.35)],fill=(90,58,34),width=6) for a,b in((-150,60),(150,90),(90,-150),(-90,-150),(110,240),(-110,260))]; return _pil(im)
TEX['holeq']=_hole; COL['holeq']='#A8743E'
def holedoor():
    w,h=2*DW,DH; return [box((w,.30,h),(0,0,h/2),'odoor',b=.05),page(w-.1,h-.1,'holeq','odoor2',0,(0,-.17,h/2),th=.02),(blob((w/2-.42,-.42,h*.46),(.2,.18,.2),None,12,18),'steel',None,.7)]+[box((.62,.95,DH+.75),(q*(DW+.31),0,(DH+.75)/2),'dfr',b=.07) for q in(-1,1)]+[box((2*DW+1.9,1.15,.62),(0,0,DH+.40),'dfr',b=.08)]
def _gphoto():
    """Grandma and Grandpa, laughing"""
    im=PI_.new('RGB',(560,440),(246,222,176)); d=ID_.Draw(im); ink=(40,22,84); d.rectangle((0,330,560,440),fill=(150,178,120)); d.ellipse((400,36,480,116),fill=(250,196,96))
    for x,c in((196,(165,98,127)),(366,(155,117,80))): d.rounded_rectangle((x-86,270,x+86,470),50,fill=c,outline=ink,width=7)
    for x in(196,366): d.ellipse((x-84,120,x+84,288),fill=(253,250,254),outline=ink,width=7); [d.ellipse((x+q*31-27,176,x+q*31+27,230),outline=ink,width=6) for q in(-1,1)]; [d.arc((x+q*31-13,192,x+q*31+13,216),200,340,fill=ink,width=6) for q in(-1,1)]; d.chord((x-34,226,x+34,272),0,180,fill=(150,50,60),outline=ink)
    d.pieslice((108,100,284,250),182,358,fill=(201,201,206),outline=ink); d.ellipse((160,62,232,122),fill=(201,201,206),outline=ink,width=6); d.polygon([(330,226),(402,226),(420,250),(312,250)],fill=(190,190,196),outline=ink); [d.arc((282 if q<0 else 380,130,352 if q<0 else 450,250),100 if q<0 else 270,270 if q<0 else 80,fill=(201,201,206),width=22) for q in(-1,1)]; return _pil(im)
TEX['gfpic']=_gphoto
def gframe(): return [box((3.1,.18,2.5),(0,0,0),'gfr',b=.07),page(2.66,2.08,'gfpic','gfr',0,(0,-.11,0),th=.012)]
def nail(): return [rod([(0,.05,0),(0,-.22,.05)],.045,'steel',.6,10),(blob((0,-.24,.055),(.09,.03,.09),None,8,12),'steel',None,.5)]
def coats():
    """coats thrown over an armchair (its seat 2.5 high, its back at +y): over the back, down on the seat, a sleeve on each side, a hat on top"""
    g=[]
    def cloth(x0,w,P,k,ph=0.,lift=0.):
        p=spl(np.array(P,float),26); u=np.linspace(-1,1,19); G=[]
        d=np.gradient(p,axis=0); nr=np.stack([-d[:,1],d[:,0]],1); nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
        for i,(y,z) in enumerate(p): t=i/25; ww=w*(.86+.20*S(t*3.0+ph)); f=lift+.10*np.sin(u*7+ph+t*4)+.05*np.sin(u*13+t*9); G.append(np.stack([x0+u*ww+.10*S(t*6+ph),y-nr[i,0]*f,z-nr[i,1]*f],1))
        return (sheet(np.array(G),.14),k,None,1.)
    g+=[cloth(-.35,1.55,[(2.15,3.4),(2.25,5.2),(1.75,6.35),(1.05,6.05),(.72,4.7),(.55,3.5)],'coat1',.3,.05),cloth(.75,1.10,[(2.05,4.4),(1.70,6.45),(1.00,6.10),(.55,4.9),(.25,3.55),(-.9,3.05),(-1.85,2.7),(-2.1,1.7)],'coat2',1.7,.16),cloth(-.85,.95,[(.85,5.2),(.45,3.9),(-.5,3.10),(-1.7,2.95),(-2.05,2.1)],'coat4',2.9,.20)]
    for q,k in((-1,'coat1'),(1,'coat2')): g.append((sweep(spl([(q*1.2,1.2,5.6),(q*1.95,.3,4.2),(q*2.15,-.4,3.2),(q*2.2,-.6,2.0)],12),np.interp(np.linspace(0,1,12),[0,1],[.42,.36]),m=16),k,None,.9))
    return g+[lathe([(.02,.62),(.46,.60),(.60,.30),(.62,.06),(1.02,.04),(1.02,-.03),(.02,-.03)],'coat3',c=(.1,1.35,6.45),m=30)]
def souppot(): return [lathe([(.02,0),(.98,0),(1.06,.10),(1.08,1.10),(1.0,1.16),(.98,1.02),(.02,.98)],'potr',m=40),lathe([(.02,.94),(.98,.94)],'soupo',m=30,ol=.1)]+[(blob((r_*C(a),r_*S(a),.97),(.13,.11,.05),None,6,10),k,None,.1) for r_,a,k in((.4,.5,'pkl2'),(.6,2.1,'cream'),(.3,3.9,'orange'),(.68,5.0,'pkl2'),(.62,3.2,'orange'))]+[(sweep(np.array([[q*1.05,-.22,.86],[q*1.34,-.18,.90],[q*1.34,.18,.90],[q*1.05,.22,.86]]),.075,m=10,side=(0,0,1)),'black',None,.7) for q in(-1,1)]
def pancake(): return [(sweep(np.array([[0,0,0],[0,0,.05],[0,0,.10]]),[.62,.66,.60],m=30,cap=(.05,.05)),'pcak',None,.7),(blob((.05,.02,.10),(.42,.40,.03),None,10,20),'pcak2',None,.2)]
def penguin(ph=0.,flap=0.,look=0.,blink=0.):
    """about 5 high, looks to -y"""
    w=S(ph*TAU); l=.10*w; g=[(sweep(np.array([[0,0,.30],[l*.3,0,.9],[l*.7,0,2.2],[l,0,3.3],[l*1.1,0,3.9]]),[.86,1.22,1.28,.92,.60],[.80,1.08,1.10,.82,.60],30),'pen1',None,1.2),(sweep(np.array([[0,-.36,.42],[l*.3,-.42,1.0],[l*.7,-.42,2.2],[l,-.33,3.2]]),[.62,.92,.94,.55],[.55,.80,.80,.55],26),'pen2',None,.4)]
    h=np.array([l*1.2+.12*S(look),0,4.35]); R_=rot(0,0,.5*S(look)); q_=lambda x,y,z:h+R_@np.array([x,y,z]); g+=[(blob(h,(.92,.88,.82),None,22,32),'pen1',None,1.1),(blob(q_(0,-.30,-.10),(.70,.66,.58),R_,18,26),'pen2',None,.3),(sweep(np.array([q_(0,-.88,-.08),q_(0,-1.18,-.14),q_(0,-1.36,-.20)]),[.20,.13,.02],[.13,.09,.02],14),'peno',None,.7)]
    for s in(-1,1):
        g+=[(blob(q_(s*.34,-.86,.14),(.10,.05,.14*(1-.9*blink)+.01),R_,10,14),'black',None,.0),(blob(q_(s*.31,-.91,.19),(.03,.02,.04),None,6,8),'white',None,.0)]; f=.35+flap*1.5; g.append((sweep(np.array([[s*(.95+l),0,3.1],[s*(1.25+.75*S(f)),-.10,3.1-1.0*C(f)],[s*(1.3+1.5*S(f)),-.12,3.1-1.95*C(f)]]),[.20,.40,.12],[.10,.13,.05],14,side=(0,1,0)),'pen1',None,.9)); g.append((sweep(np.array([[s*.48,.10,.16+max(0,s*w)*.28],[s*.52,-.45,.12+max(0,s*w)*.34],[s*.56,-.95,.10+max(0,s*w)*.36]]),[.22,.36,.34],[.12,.12,.06],14,side=(1,0,0)),'peno',None,.7))
    return g
def loco(ph=0.):
    """a small mountain engine, looks to +x, wheels on z=0; about 16 long"""
    g=[(sweep(np.array([[-2.6,0,3.9],[5.0,0,3.9],[5.3,0,3.9]]),[1.62,1.62,1.45],m=40,side=(0,1,0)),'loc1',None,1.3),(sweep(np.array([[5.25,0,3.9],[5.55,0,3.9],[5.62,0,3.9]]),[1.45,1.40,1.1],m=40,side=(0,1,0)),'loci',None,.9),box((13.0,3.5,.55),(-.6,0,2.0),'loc2',b=.08),box((4.2,4.0,.35),(-4.8,0,8.15),'loc1',b=.12),box((.35,3.9,3.0),(-6.7,0,3.6),'loc1',b=.05),box((.35,3.9,1.7),(-2.85,0,3.1),'loc1',b=.05)]
    g+=[box((.30,.30,5.9),(x,y,5.2),'loc1',b=.05) for x in(-6.7,-2.9) for y in(-1.8,1.8)]+[box((3.8,.24,2.2),(-4.8,y,3.3),'loc1',b=.05) for y in(-1.85,1.85)]+[box((3.4,.05,.18),(-4.8,y,4.45),'loc3',b=.02,ol=.4) for y in(-1.98,1.98)]
    g+=[lathe([(.02,5.2),(.62,5.2),(.52,5.7),(.48,6.9),(.80,7.5),(.84,7.9),(.60,7.9),(.02,7.6)],'loc1',c=(3.9,0,0),m=32),lathe([(.02,5.3),(.66,5.3),(.66,5.9),(.40,6.4),(.02,6.5)],'loc3',c=(1.4,0,0),m=30),lathe([(.02,5.3),(.40,5.3),(.42,5.8),(.12,6.1),(.02,6.6)],'loc3',c=(-.9,0,0),m=26)]
    g+=[(sweep(np.array([[5.6,0,5.9],[6.15,0,5.9],[6.35,0,5.9]]),[.62,.66,.60],m=30,side=(0,1,0)),'loc3',None,.9),(blob((6.36,0,5.9),(.10,.52,.52),None,12,24),'lglow',None,.3)]+[(ringx(5.0-i*2.6),'loc3',None,.4) for i in range(3)]+[box((.7,3.7,.8),(6.1,0,1.75),'loc2',b=.1)]
    for y in(-1,1):
        g+=[(sweep(np.array([[6.5,y*1.1,1.75],[6.9,y*1.1,1.75]]),.32,m=18,side=(0,1,0)),'loci',None,.6)]
        for x,r in((-4.6,1.35),(-1.6,1.35),(1.4,1.35),(4.3,.85)):
            a=np.linspace(0,TAU,29); g.append((sweep(np.stack([x+(r-.12)*np.cos(a),np.full(29,y*1.75),r+(r-.12)*np.sin(a)],1),.16,.26,10,side=(0,1,0),cap=(0,0)),'loc2',None,.7)); g+=[rod([(x,y*1.75,r),(x+(r-.2)*C(b+ph*TAU),y*1.75,r+(r-.2)*S(b+ph*TAU))],.075,'loc2',.4,6,(0,1,0)) for b in np.arange(8)*TAU/8]; g.append((blob((x,y*1.86,r),(.24,.16,.24),None,10,14),'loc3',None,.4))
        c=(.62*C(ph*TAU),.62*S(ph*TAU)); g.append((sweep(np.array([[-4.6+c[0],y*2.02,1.35+c[1]],[1.4+c[0],y*2.02,1.35+c[1]]]),.12,.07,8,side=(0,0,1)),'steel',None,.6)); g.append(box((1.7,.6,1.1),(4.5,y*1.75,2.2),'loc1',b=.12))
    return g+[(sweep(np.array([[7.0,0,.35],[6.4,0,1.2]]),[1.9,1.7],[.10,.10],20,side=(0,1,0)),'loc2',None,.7)]
def ringx(x): a=np.linspace(0,TAU,33); return sweep(np.stack([np.full(33,x),1.64*np.sin(a),3.9+1.64*np.cos(a)],1),.06,.12,8,side=(1,0,0),cap=(0,0))
def wagon():
    """a passenger wagon, 15 long, warm windows"""
    g=[box((14.4,3.7,4.6),(0,0,4.4),'wag',b=.12),box((14.9,4.1,.5),(0,0,6.95),'loc1',b=.20),box((14.4,3.3,.6),(0,0,1.8),'loc1',b=.08),box((14.45,3.74,.22),(0,0,3.35),'loc3',b=.03,ol=.4)]
    for y in(-1,1):
        g+=[box((1.55,.10,1.75),(-5.7+i*2.28,y*1.86,5.05),'wagw',b=.10,ol=.8) for i in range(6)]
        for x in(-5.2,-3.4,3.4,5.2): a=np.linspace(0,TAU,25); g.append((sweep(np.stack([x+.72*np.cos(a),np.full(25,y*1.6),.85+.72*np.sin(a)],1),.14,.2,8,side=(0,1,0),cap=(0,0)),'loci',None,.6)); g.append((blob((x,y*1.66,.85),(.5,.1,.5),None,10,18),'loci',None,.4))
    return g
def drift(): return [(blob((0,0,.2),(4.2,2.0,2.3),None,24,40),'snw',None,1.),(blob((2.4,.3,.0),(2.6,1.6,1.5),None,18,30),'snw',None,.8),(blob((-2.9,.2,-.1),(2.4,1.7,1.3),None,18,30),'snw',None,.8)]
def fprint(): return [(blob((0,0,0),(.17,.34,.035),None,8,14),'snw2',None,.35),(blob((0,-.30,0),(.14,.14,.035),None,8,12),'snw2',None,.0)]
BUILD.update(pjar=pjar,pjaro=lambda:pjar(0),plid=plid,apple=apple,bell=bell,tin=tin,mitten=mitten,flamingo=flamingo,flipper=flipper,holedoor=holedoor,gframe=gframe,nail=nail,coats=coats,souppot=souppot,pancake=pancake,wagon=wagon,drift=drift,fprint=fprint)
for i in range(8): BUILD['peng%d'%i]=(lambda i:lambda:penguin(i/8,.12))(i); BUILD['loco%d'%i]=(lambda i:lambda:loco(i/8))(i)
for i in range(6): BUILD['pflap%d'%i]=(lambda i:lambda:penguin(0,.25+.55*(.5+.5*S(i/6*TAU)),.3*S(i/6*TAU)))(i)
BUILD['pblink']=lambda:penguin(0,.05,0,1.); BUILD['plook']=lambda:penguin(0,.05,1.2)
G=hands.G; X_,Y_,Z_=(1,0,0),(0,1,0),(0,0,1)
G('pjar',p=(-.43,0,.42),n=X_,th=Z_,z=-.33); G('pjar','other',p=(.43,0,.42),n=(-1,0,0),th=Z_,z=-.33); G('pjar','lid',p=(0,0,1.18),n=(0,0,-1),th=X_,z=-.40,spread=(.20,.06,-.07,-.20)); hands.GRIPS['pjaro']=hands.GRIPS['pjar']; G('plid',p=(0,0,.20),n=(0,0,-1),th=X_,z=-.42)
G('apple',p=(-.42,0,.02),n=X_,th=Z_,z=-.33,spread=(.14,.04,-.05,-.15)); G('bell',p=(0,.05,.66),n=(0,-1,0),th=Z_,z=-.52,start=.3); G('tin',p=(-.37,0,.0),n=X_,th=Z_,z=-.32); G('tin','other',p=(.37,0,0),n=(-1,0,0),th=Z_,z=-.32); G('mitten',p=(0,.12,-.30),n=(0,-1,0),th=(-1,0,0),z=-.50,start=.3); G('mitten','flat',p=(0,.13,0),n=(0,-1,0),th=(-1,0,0),z=-.36)
G('pup10',p=(-.46,0,.62),n=X_,th=Z_,z=-.30); G('pup10','other',p=(.46,0,.62),n=(-1,0,0),th=Z_,z=-.30); G('goggles',p=(.72,-.62,0),n=(-1,.3,0),th=(0,-1,0),z=-.45,start=.3); G('goggles','other',p=(-.72,-.62,0),n=(1,.3,0),th=(0,-1,0),z=-.45,start=.3); G('souppot',p=(-1.30,0,.9),n=(0,0,-1),th=(0,-1,0),z=-.38)
hands.ROUND|={'pjar','pjaro','apple','plid','bell'}
# ------------------------------------------------------------------ the door from the inside: what is behind it
def _pic(k):
    def f(): p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pics',k+'.jpg'); return _pil(PI_.open(p).convert('RGB') if os.path.exists(p) else PI_.new('RGB',(49,98),(230,160,90)))
    return f
def _framed(k): return lambda:[((g[0]),('b_'+k if g[1]=='roomq' else g[1]),*g[2:]) for g in dframe()]
for k in('sand','snow','storm','walter','tea','space','ice','fire','living','hall'): TEX['b_'+k]=_pic(k); COL['b_'+k]='#D9B48A'; BUILD['dframe_'+k]=_framed(k)
def lookout(at,k,z=0.,r=0.,a=0.,s=1.,hot=0.):
    """the red door in his room; behind it lies the place k (sand snow storm walter tea space ice fire living hall). hot: how much the star glows"""
    def f(T,sh,u,q,t):
        M=Matrix.Translation((*at,z))@Matrix.Rotation(r,4,'Z'); k_=k(q) if callable(k) else k; T.P.t.put('dframe_'+k_,M,s); v=a(q,t) if callable(a) else a; L=M@Matrix.Translation(((-DW+.03)*s,-.36*s,.26*s))@Matrix.Rotation(-v*1.95,4,'Z'); T.P.t.put('dleaf',L,s)
        h=hot(q,t) if callable(hot) else hot
        if h>0: p=L@Vector((DW,-.5,DH*.68)); T.glows.append((tuple(p),(1.,.70,.28),1.3*h))
    return f
def jars(L,s=.9):
    """Walter's jars: L = [(x,y,z,open)]"""
    def f(T,sh,u,q,t): [T.P.t.put('pjaro' if o else 'pjar',M_((x,y,z),(0,0,x*70)),s) for x,y,z,o in L]
    return f
def pengu(at,r=0.,z=0.,s=1.,to=None,do=None):
    """do: None (stands, blinks, looks), 'flap'"""
    def f(T,sh,u,q,t):
        x,y=at; k='peng0'
        if to: g=q; x,y=at[0]+(to[0]-at[0])*g,at[1]+(to[1]-at[1])*g; k='peng%d'%int(t*2.6*8%8)
        elif do=='flap': k='pflap%d'%int(t*12%6)
        else: v=(t*.7+at[0])%3; k='pblink' if v<.12 else 'plook' if 1.<v<1.9 else 'peng0'
        T.P.t.put(k,Matrix.Translation((x,y,z))@Matrix.Rotation(r,4,'Z'),s)
    return f
def train(x,y=-7.4,z=-1.67,n=3,s=1.18,beam=1.,steam=1.):
    """the night train on the line; x(q) = where the front of the engine is; it goes to +x"""
    def f(T,sh,u,q,t):
        X=x(q) if callable(x) else x; X0=x(0) if callable(x) else x; M=lambda a:Matrix.Translation((a,y,z)); T.P.t.put('loco%d'%(int((X-X0)/(TAU*1.35*s)*8)%8),M(X-7.0*s),s); [T.P.t.put('wagon',M(X-(7.0+7.2+8.2+15.6*i)*s),s) for i in range(n)]
        if beam: T.beams.append(dict(o=(X-.6,y,z+5.9*s),d=(1.,0.,-.035),a=.20,c=(1.,.90,.62),i=.85*beam,fall=.010)); T.glows.append(((X-.2,y,z+5.9*s),(1.,.86,.5),2.6*beam))
        if steam:
            for i in range(16): p=(t*.55+i/16)%1; mv=(x(min(1,q+.02))-x(max(0,q-.02)))/.04/max(.5,sh['t1']-sh['t0']) if callable(x) else 0.; fx.puff(T,(X-(7.0-3.9)*s-mv*p*1.8+.3*S(i*2.),y+.5*S(i*1.7)*p,z+8.2*s+5.5*p),.7+2.4*p,'#DDE6F6',.55*steam*min(1,p*7)*(1-p),i,i)
    return f
def prints(A,B,n=14,z=0.):
    def f(T,sh,u,q,t):
        a=math.atan2(B[1]-A[1],B[0]-A[0])
        for i in range(n): k=i/(n-1); sd=1 if i%2 else -1; T.P.t.put('fprint',Matrix.Translation((A[0]+(B[0]-A[0])*k-S(a)*.32*sd,A[1]+(B[1]-A[1])*k+C(a)*.32*sd,z+.03))@Matrix.Rotation(a+math.pi/2,4,'Z'),1.)
    return f
def onfeet(n,k,s=1.):
    def f(T,sh,u,q,t): bpy.context.view_layer.update(); [T.P.t.put(n,(c_.o.matrix_world).normalized(),s*T.C[k].sc) for c_ in T.C[k].shoes]
    return f
# ------------------------------------------------------------------ a few more
COL.update(popw='#FBF8F0',popr='#C82E3A',popy='#F7DA78',sandc='#EFBE78',seatr='#A81F32',tearc='#BFE6FA',drv='#D9483A')
def popc(): return [lathe([(.01,-.78),(.52,-.78),(.76,.62),(.70,.62),(.48,-.68),(.01,-.68)],'popw',m=32,ol=.9)]+[rod([(C(a)*.54,S(a)*.54,-.72),(C(a)*.76,S(a)*.76,.56)],.10,'popr',.25,8) for a in np.arange(8)*TAU/8]+[(blob((.52*r_*C(a),.52*r_*S(a),.62+.28*(1-r_)),(.17,.15,.14),None,8,12),'popy',None,.4) for a,r_ in [(i*2.4,((i*7)%19)/19) for i in range(19)]]
def spark_(): return [(blob((0,0,0),(.16,.13,.12),None,8,12),'popy',None,.4)]
def sandp(): return [(sweep(np.array([[0,0,0],[0,0,.20],[0,0,.62],[0,0,.86]]),[1.25,.95,.32,.03],m=30),'sandc',None,.8)]
def tearb(): return [(blob((0,0,0),(.24,.22,.23),None,16,24),'tearc',None,.5),(blob((-.08,-.18,.09),(.06,.03,.05),None,8,12),'white',None,.0)]
def driver_(): return [rod([(0,0,-.35),(0,0,.30)],.12,'drv',.7,14),rod([(0,0,.30),(0,0,1.05)],.045,'steel',.5,10)]
def hammer(): return [rod([(0,0,-.55),(0,0,1.15)],.085,'wood',.7,12),box((.95,.36,.38),(0,0,1.28),'steel',b=.07)]
def screwbox(): return [box((3.0,2.4,1.5),(0,0,.75),'wood2',b=.06),box((3.04,2.44,.2),(0,0,1.0),'wood',b=.03,ol=.4)]
def saltp(): return [lathe([(.02,0),(.20,0),(.22,.06),(.16,.42),(.02,.42)],'white',m=24),lathe([(.02,.58),(.12,.55),(.17,.42),(.02,.42)],'steel',m=24)]
def boil(): return [lathe([(.02,0),(.44,0),(.50,.12),(.50,.18),(.44,.16),(.02,.12)],'white',m=30),lathe([(.02,.13),(.42,.13)],'soupo',m=26,ol=.05)]
BUILD.update(popc=popc,pkern_=spark_,sandp=sandp,tearb=tearb,driver_=driver_,hammer=hammer,screwbox=screwbox,saltp=saltp,bowls=boil)
G('popc',p=(-.64,0,-.05),n=X_,th=Z_,z=-.31); G('popc','other',p=(.64,0,-.05),n=(-1,0,0),th=Z_,z=-.31); G('driver_',p=(0,.13,-.02),n=(0,-1,0),th=Z_,z=-.35); G('hammer',p=(0,.095,-.15),n=(0,-1,0),th=Z_,z=-.35); hands.ROUND|={'popc','driver_'}
class Line:
    """something that stands on the engine: 'in':(Line(x), place seen from the front of the engine)"""
    afloat=1
    def __init__(s,x,y=-7.4,z=-1.67): s.x,s.y,s.z=x,y,z
    def mat(s,q,t=0): return Matrix.Translation((s.x(q) if callable(s.x) else s.x,s.y,s.z+.02*S(t*21)))
def blow(n=420,c=(0,0),r=26.,h=17.,wind=15.,seed=2):
    """a blizzard: the flakes come from the side"""
    import random; R_=random.Random(seed); D=[(R_.uniform(-r,r),R_.uniform(-r,r),R_.random(),R_.random()*6.28,R_.uniform(.7,1.7)) for _ in range(n)]
    def f(T,sh,u,q,t):
        cam=toon.CAM[0]
        for x,y,p,a,s in D:
            k=(t*.42*(.8+.3*s)+p)%1; P=(c[0]+(x+wind*k+r)%(2*r)-r,c[1]+y+1.2*S(t*2+a),c[2]+h*(1-k) if len(c)>2 else h*(1-k))
            if cam and (cam[0]-P[0])**2+(cam[1]-P[1])**2+(cam[2]-P[2])**2<14: continue
            T.P.t.put('flake_',Matrix.Translation(P)@Matrix.Rotation(-.9,4,'Y')@Matrix.Diagonal((2.6,1,1,1)),s)
    return f

# ---- a scarf that hangs over a hand, goggles with a loose strap, what the snow leaves on the floor
COL.update(knitv='#A48BD0',knitw='#8468B8',pud='#5A3820',pudl='#D8BE9C')
def scarfh():
    """hangs over the fist: two soft tails with stripes and fringes; the hand holds it at the origin"""
    g=[]
    for q,L_ in((-1,2.05),(1,1.55)):
        P=spl([(0,0,.10),(q*.03,q*.10,.03),(q*.10,q*.17,-.30),(q*.16,q*.21,-L_*.6),(q*.12,q*.17,-L_)],22); w=np.interp(np.linspace(0,1,22),[0,.15,.5,1],[.13,.17,.34,.36])
        g.append((sweep(P,w,.075,18,side=(1,0,0),cap=(1,1)),'knitv',None,.9))
        for f in(.62,.80): p=P[int(f*21)]; g.append((sweep(np.array([p+[0,0,.09],p,p-[0,0,.09]]),w[int(f*21)]*1.02,.088,18,side=(1,0,0)),'knitw',None,.3))
        for i in range(5): y=-.28+.14*i; b=P[-1]; g.append(rod([(b[0]+y,b[1],b[2]+.02),(b[0]+y*1.05,b[1]+.02*(i%2),b[2]-.26)],.042,'knitw',.5,8))
    return g
def goggleh():
    """the goggles in the hands: lenses in front, the strap hangs"""
    a=np.linspace(0,TAU,29); g=[rod([(-.10,0,0),(.10,0,0)],.07,'gogl',.6,8)]
    for s in(-1,1): g+=[(sweep(np.stack([s*.42+.34*np.cos(a),0*a,.30*np.sin(a)],1),.085,.13,10,side=(0,1,0),cap=(0,0)),'gogl',None,.8),(blob((s*.42,.0,0),(.29,.07,.25),None,12,20),'goglg',None,.2),(blob((s*.42-.09,-.07,.09),(.08,.02,.05),rot(0,.5,0),6,10),'white',None,.0),(sweep(spl([(s*.80,.02,0),(s*.98,.05,-.12),(s*.86,.08,-.55),(s*.62,.10,-.98),(s*.30,.10,-1.18),(0,.10,-1.22)],18),.10,.035,10,side=(1,0,0)),'black',None,.6)]
    return g
def puddle(): return [(sweep(np.array([[0,0,.0],[0,0,.03],[0,0,.045]]),[1.0,1.0,.90],[.72,.72,.63],34),'pud',None,.0),(sweep(np.array([[-.25,.16,.046],[-.25,.16,.052]]),[.42,.40],[.20,.19],24),'pudl',None,.0)]
def snowbit(): return [(sweep(np.array([[0,0,-.02],[0,0,.08],[0,0,.17],[0,0,.21]]),[1.0,.86,.46,.04],[.8,.7,.36,.03],24),'white',None,.5)]
BUILD.update(scarfh=scarfh,goggleh=goggleh,puddle=puddle,snowbit=snowbit)
G('scarfh',p=(0,-.10,-.02),n=(0,1,0),th=X_,z=-.30)
G('goggleh',p=(.93,-.02,-.02),n=(-1,0,0),th=Z_,z=-.28); G('goggleh','other',p=(-.93,-.02,-.02),n=X_,th=Z_,z=-.28)
