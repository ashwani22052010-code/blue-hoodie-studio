"""People, props and movement of the film 'blink': sisb (the sister at 13), mumo / dado (the parents eight years older); draw0-5 (the sister's drawings), drawback (their back: 'You owe me eight birthdays'), dbox, crayon, slice, dome (a glass bell of thin lines), gflower, dtue / dwed (the date on the board), bbread;
live: pop_(who,q0) somebody appears out of nothing with a ring of light, gone_(who,q0) somebody is gone, spark ring at both; moth_(lamp), chum_(at) a small creature with big eyes, whale_(A,B) a giant that swims through the clouds, steam_(at), fireflies_(area), bubbles_(area), fishes_(area), drawings_(list).
A shot can have lid=(a,b): the eyelids open for a seconds at its start and close for b seconds at its end (fast.py)."""
import math,numpy as np
from things import *
import things,fx,animals
from things import _pil,bx3
from wonder import M_
from animals import live
from extras import PEOPLE
from people import P_
from mathutils import Matrix,Euler,Vector
from PIL import Image as PIMG,ImageDraw as ID_
S,C=math.sin,math.cos
PEOPLE['sisb']=P_(b=dict(leg=.72,tor=.72,w=.80,d=.84,form='girl',aw=.84,lw=.84,hand=.88,shoe=.74,neck=1.05,nk=.24,hipw=.92),sc=1.29,top='#FBFBFD',cloth='tee',sleeve='short',overall='#FFC83B',pants='#FFC83B',legs='roll',roll='#FFDB82',shoe='#F05454',hair='sister',hairc='#FFFFFF',cols=dict(tie='#EE5A66',clip='#EE5A66'),lay=dict(ey=-.06,by=.30,my=-.52,cy=-.36,cx=.60,bl=.8,lash=1,brow=.85,ex=.375,er=1.24),fit=1)
PEOPLE['sisk']=dict(PEOPLE['sister'],feet='flat',shoe='#F4F5FA',sole='#D5D9E6',lace='#F4F5FA')      # the sister in her socks
PEOPLE['mumo']=dict(PEOPLE['mother'],hairc='#B9BABF',top='#B85A58',glass='thin',lay={**PEOPLE['mother']['lay'],'wr':1,'bl':.6})
PEOPLE['dado']=dict(PEOPLE['father'],hairc='#C4C5CA',top='#6A7F66',lay={**PEOPLE['father']['lay'],'wr':1})
COL.update(sou2='#F08A3C',sou3='#FFC070',sou4='#5FAE4E',dpap='#FBF8EE',slb='#F6E2B8',slc='#B8743A',cry='#3A7FE0',cry2='#F2B23C',doml='#DDF2FF',card_='#C8A070',card2='#A8804E',gfl='#7AF2E4',gfl2='#FFF0A8',gfs='#3FA08A',mo1='#E8D8B8',mo2='#B89A70',chm='#FFB07A',chm2='#FFE0C0',chm3='#7AF2E4',wh1='#7A6AD8',wh2='#C8C0FF',wh3='#7AF2E4',fia='#FF9A3C',fib_='#4FC0E8',fic='#F2D050',fid='#E8607A',chr1='#FFFFFF')
def _kid(k):
    """a child's drawing of one evening: the table, the lamp with the moth, the soup, a girl with two tails, a boy in blue whose eyes are half closed; k changes the hand a little"""
    r=np.random.default_rng(20+k); w,h=1200,860; im=PIMG.new('RGB',(w,h),(251,248,238)); d=ID_.Draw(im); j=lambda v=7: float(r.normal(0,v))
    def ln(P,c,wd=9):
        Q=[(x+j(3),y+j(3)) for x,y in P]
        for o in range(2): d.line([(x+j(2.5),y+j(2.5)) for x,y in Q],fill=c,width=wd,joint='curve')
    def blobc(x,y,a,b,c,fill=True):
        if fill: [d.line((x-a*math.sqrt(max(0,1-((yy-y)/b)**2))+j(5),yy,x+a*math.sqrt(max(0,1-((yy-y)/b)**2))+j(5),yy+j(5)),fill=c,width=9) for yy in np.arange(y-b,y+b,9)]
        ln([(x+a*C(t),y+b*S(t)) for t in np.linspace(0,6.4,26)],(40,30,80),7)
    [d.line((x,0,x-90+j(30),60+j(18)),fill=(200,214,240),width=8) for x in range(0,w+90,34)]
    d.rectangle((60,130,300,390),fill=(40,52,110)); ln([(60,130),(300,130),(300,390),(60,390),(60,130)],(120,70,40),12); ln([(180,130),(180,390)],(120,70,40),8); [d.regular_polygon((x,y,q),5,fill=(255,230,120)) for x,y,q in((120,190,14),(240,170,26),(230,320,12))]
    ln([(600,0),(600,110)],(60,50,60),7); d.polygon([(500,190),(560,105),(640,105),(700,190)],fill=(230,120,60)); [ln([(600+130*C(a),205+90*S(a)),(600+190*C(a),205+150*S(a))],(250,210,90),8) for a in np.linspace(.2,2.94,8)]; [d.ellipse((760+q*30-26,196,760+q*30+26,246),fill=(214,186,140),outline=(90,66,40),width=6) for q in(-1,1)]; [d.ellipse((760+q*22-17,236,760+q*22+17,272),fill=(214,186,140),outline=(90,66,40),width=6) for q in(-1,1)]; ln([(760,196),(760,270)],(90,66,40),9); [ln([(760,198),(760+q*20,170)],(90,66,40),5) for q in(-1,1)]      # the moth
    cx,cy=1060,170; blobc(cx,cy,78,78,(255,255,250)); ln([(cx,cy),(cx+66*S(7.7/12*6.283),cy-46*C(7.7/12*6.283))],(40,30,80),9); ln([(cx,cy),(cx+62*S(.7*6.283),cy-62*C(.7*6.283))],(40,30,80),6)
    from places import FT
    d.text((1056,292),'7:42',font=FT('kalam-latin-700',84),fill=(214,72,60),anchor='mm')
    d.polygon([(120,640),(1080,640),(1140,740),(60,740)],fill=(226,150,90)); ln([(120,640),(1080,640),(1140,740),(60,740),(120,640)],(110,64,36),10); [ln([(x,740),(x+j(),850)],(110,64,36),14) for x in(150,1050)]
    for x,c,b in((380,(255,205,70),0),(800,(40,100,235),1)):      # she and he
        [d.line((x-86+o,470+j(5),x-104+o+j(6),640),fill=c,width=12) for o in range(0,180,10)]; blobc(x,370,104,104,(255,255,255)); s_=1
        if b: [ln([(x+q*38-18,352),(x+q*38+18,352)],(40,30,80),10) for q in(-1,1)]; ln([(x-24,420),(x+24,420)],(40,30,80),8)      # his eyes are closing
        else: [d.ellipse((x+q*38-13,335,x+q*38+13,370),fill=(40,30,80)) for q in(-1,1)]; ln([(x-34,408),(x-12,430),(x+14,430),(x+36,406)],(200,50,70),9); [ln([(x+q*96,320),(x+q*150,280),(x+q*176,330),(x+q*140,352)],(240,90,100),10) for q in(-1,1)]
    for x in(420,790): blobc(x,672,76,26,(240,150,60)); ln([(x+60,650),(x+110,596)],(130,130,140),9)
    d.rectangle((585,625,650,690),fill=(250,205,60)); ln([(585,625),(650,625),(650,690),(585,690),(585,625)],(120,80,20),7); return im
def _back():
    from places import FT
    im=PIMG.new('RGB',(1200,860),(246,242,228)); d=ID_.Draw(im); [d.text((600,y),t,font=FT('kalam-latin-700',q),fill=(48,58,130),anchor='mm') for t,y,q in(('You owe me',280,150),('eight birthdays.',470,150))]; [d.ellipse((600+i*70-268,640,600+i*70-222,686),outline=(230,90,100),width=9) for i in range(8)]; return im
def _date(t):
    from places import FT
    im=PIMG.new('RGB',(1100,420),(250,247,236)); d=ID_.Draw(im); d.rectangle((8,8,1092,412),outline=(214,72,60),width=22); d.text((550,205),t,font=FT('kalam-latin-700',190),fill=(40,48,96),anchor='mm'); return im
TEX.update(**{'dr%d'%k:(lambda k:lambda:_pil(_kid(k)))(k) for k in range(6)},drb=lambda:_pil(_back()),dtu=lambda:_pil(_date('TUESDAY')),dwe=lambda:_pil(_date('WEDNESDAY'))); COL.update(**{'dr%d'%k:'#FBF8EE' for k in range(6)},drb='#F6F2E4',dtu='#FAF7EC',dwe='#FAF7EC')
def dbox():
    g=[box((4.2,3.2,.16),(0,0,.08),'card2',b=.03)]+[box((.16,3.2,1.9),(q*2.05,0,.95),'card_',b=.04) for q in(-1,1)]+[box((4.2,.16,1.9),(0,q*1.55,.95),'card_',b=.04) for q in(-1,1)]
    return g+[page(3.6,2.5,'dr%d'%(k%6),'dpap',.05,(0,-1.0+.34*k,1.35+.10*(k%3)),rot(-.18+.05*(k%3),0,.03*(k%2)),.02) for k in range(6)]
def slice_(): return [(sweep(np.array([[0,-.13,0],[0,.13,0]]),1.,m=4,side=(1,0,0)),'slc',None,0)][:0]+[box((1.15,.24,.86),(0,0,-.10),'slb',b=.10,ex=4.),box((1.24,.21,.92),(0,.03,-.10),'slc',b=.10,ex=4.),(blob((-.30,.0,.36),(.36,.12,.26),None,14,20),'slb',None,.6),(blob((.30,.0,.36),(.36,.12,.26),None,14,20),'slb',None,.6),(blob((-.30,.04,.38),(.41,.10,.30),None,14,20),'slc',None,.7),(blob((.30,.04,.38),(.41,.10,.30),None,14,20),'slc',None,.7)]
def dome_(at,z=0.,s=1.):
    """a bell of glass: only its light can be seen"""
    g=[]; a=np.linspace(0,TAU,41); pr=np.array([(1.5,0.),(1.5,.55),(1.46,1.05),(1.25,1.55),(.80,1.95),(.25,2.12),(0.,2.14)])
    for (r,z0),w in((pr[0],.045),): g.append((sweep(np.stack([r*np.cos(a),r*np.sin(a),a*0+z0],1),w,m=6,side=(0,0,1),cap=(0,0)),'doml',None,0))
    for b,w in((-2.55,.06),(-2.30,.03),(-.75,.04),(math.pi,.022),(0.,.022)): g.append((sweep(np.array([(r*C(b),r*S(b),q) for r,q in pr]),w,m=6),'doml',None,0))
    def f(T,sh,u,q,t): live(T,'wispdome',g,M_((*at,z)),s); T.P.t.put('dbase',M_((*at,z)),s)
    return f
def gflower():
    g=[(sweep(spl([(0,0,-.9),(.06,0,0),(0,0,.9)],12),.05,m=8),'gfs',None,.6)]
    for i in range(6): a=i*TAU/6; g.append((blob((.30*C(a),.30*S(a)*.8,1.05+.06*S(a*2)),(.27,.27,.13),rot(0,-.5*C(a),a),12,18),'gfl',None,.7))
    return g+[(blob((0,0,1.12),(.18,.18,.16),None,12,18),'gfl2',None,.6),(blob((.18,0,-.1),(.24,.08,.10),rot(0,.5,0),8,12),'gfs',None,.5)]
BUILD.update(bcup=lambda:[lathe([(.02,-.42),(.30,-.42),(.34,-.36),(.38,.42),(.33,.42),(.29,-.30),(.02,-.32)],'cry',m=32),(sweep(spl([(.36,0,.24),(.62,0,.20),(.60,0,-.14),(.34,0,-.18)],14),.055,m=10,side=(0,1,0)),'cry',None,.7)])
BUILD.update(**{'draw%d'%k:(lambda k:lambda:[page(3.0,2.15,'dr%d'%k,'dpap',.05,th=.02)])(k) for k in range(6)},drawback=lambda:[page(3.0,2.15,'drb','dpap',.05,th=.02)],dtue=lambda:[page(4.4,1.7,'dtu','dpap',0,th=.04)],dwed=lambda:[page(4.4,1.7,'dwe','dpap',0,th=.04)],dbox=dbox,slice=slice_,dbase=lambda:[lathe([(.02,-.10),(1.75,-.10),(1.80,-.02),(1.6,.03),(.02,.03)],'wood2',m=44)],gflower=gflower,crayon=lambda:[rod([(0,0,-.50),(0,0,.32)],.075,'cry',.9,14),rod([(0,0,.32),(0,0,.50)],.05,'cry',.6,12),rod([(0,0,-.2),(0,0,.1)],.080,'cry2',.4,14)],
    ycup=lambda:[lathe([(.02,-.42),(.30,-.42),(.34,-.36),(.38,.42),(.33,.42),(.29,-.30),(.02,-.32)],'cry2',m=32),(sweep(spl([(.36,0,.24),(.62,0,.20),(.60,0,-.14),(.34,0,-.18)],14),.055,m=10,side=(0,1,0)),'cry2',None,.7)],soupb=lambda:[lathe([(.02,-.05),(.42,-.05),(.80,.26),(.96,.54),(.88,.54),(.74,.28),(.02,.10)],'white',m=44),disc((0,0,.55),.86,.05,'sou2',.2),(blob((-.2,.15,.58),(.12,.10,.03),None,8,12),'sou3',None,.0),(blob((.2,-.25,.58),(.10,.12,.03),None,8,12),'sou3',None,.0),(blob((.1,.35,.58),(.09,.07,.03),None,8,12),'sou4',None,.0),rod([(.5,-.2,.56),(1.25,-.5,1.0)],.055,'steel2',.6,8)])
# ---------------------------------------------------------------- coming and going
def ring_of_light(T,p,k,s=1.):
    """k 0..1: a ring that runs outwards over the ground, sparks that rise, a soft puff"""
    if not 0<=k<1: return
    e=1-(1-k)**2.2
    for i in range(54): a=i*TAU/54; h=fx.H(i,3); fx.ember(T,(p[0]+s*(1.+7.5*e)*C(a),p[1]+s*(1.+7.5*e)*S(a),p[2]+.25+.5*h),(.34+.2*h)*s,'#8FE4FF',.95*(1-k)**1.2)
    for i in range(46): a,h,v=fx.H(i,1)*TAU,fx.H(i,2),fx.H(i,4); fx.ember(T,(p[0]+s*(1.3+2.6*e*h)*C(a),p[1]+s*(1.3+2.6*e*h)*S(a),p[2]+s*(9.*v+3.6*e*h)),(.13+.18*v)*s,('#FFFFFF','#8FE4FF','#5AB0FF')[i%3],1.-k)
    for i in range(8): a=i*TAU/8; fx.puff(T,(p[0]+s*(1.2+5*e)*C(a),p[1]+s*(1.2+5*e)*S(a),p[2]+.6),s*(1.+1.6*e),'#CFEFFF',.42*(1-k),i,i)
    T.glows.append(((p[0],p[1],p[2]+4.),(.35,.75,1.),9.*(1-k)*s))
def _things(T,sh,who):      # what he holds goes with him
    for n in [x[0] for x in (sh['cast'].get(who) or {}).get('hold',[])]:
        for key,p in T.P.t.o.items():
            if key[0]==n: p.o.hide_render=True
def pop_(who,q0=.0,d=.55,s=1.):
    def f(T,sh,u,q,t):
        D=sh['t1']-sh['t0']; k=(q-q0)*D/d; c=T.C[who]
        if k<0: c.vis(False); _things(T,sh,who); return
        ring_of_light(T,c.root.matrix_world.translation,k,s)
    return f
def gone_(who,q0=.6,d=.5,s=1.,mark=1):
    def f(T,sh,u,q,t):
        D=sh['t1']-sh['t0']; k=(q-q0)*D/d; c=T.C[who]; p=c.root.matrix_world.translation.copy()
        if k>=0: c.vis(False); _things(T,sh,who); mark and ring_of_light(T,p,k,s)
    return f
def moth_(L=(-11.,1.2,8.6),r=1.5,s=1.,n=1,v=1.):
    """a moth that cannot leave the lamp"""
    def f(T,sh,u,q,t):
        for i in range(n):
            a=t*v*3.1+i*2.; p=(L[0]+r*C(a)*(1+.3*S(t*5.3)),L[1]+r*.8*S(a*1.13),L[2]+.5*S(t*4.1+i)+.25*S(t*9.7)); fl=.15+.75*S(t*38+i); g=[(sweep(np.array([[0,-.16,0],[0,0,.0],[0,.22,-.04]]),[.05,.085,.03],m=10),'mo2',None,.5)]
            for q_ in(-1,1):
                M=rot(0,-q_*fl,0); g+=[(blob(M@np.array([q_*.24,-.05,0]),(.25,.17,.018),M@rot(0,0,-q_*.35),10,18),'mo1',None,.55),(blob(M@np.array([q_*.17,.15,0]),(.16,.13,.016),M@rot(0,0,q_*.5),10,16),'mo1',None,.5),(blob(M@np.array([q_*.27,-.05,.012]),(.07,.055,.012),M,8,12),'mo2',None,.0),(sweep(spl([(q_*.02,-.16,.03),(q_*.08,-.26,.08),(q_*.13,-.30,.13)],6),.012,m=5),'mo2',None,.0)]
            live(T,'moth',g,Matrix.Translation(p)@Matrix.Rotation(-a+.6,4,'Z')@Matrix.Rotation(-.9,4,'X'),1.0*s)
    return f
def chum_(at,z=0.,r=0.,s=1.,hop=1.,to=None,look=0.,cup=0.,happy=0.):
    """a small round creature with very big eyes and two lights on its head"""
    def f(T,sh,u,q,t):
        x,y=at if not to else (at[0]+(to[0]-at[0])*q,at[1]+(to[1]-at[1])*q); h=abs(S(t*6.2))*hop; sq=1+.14*C(t*12.4)*hop; b=1. if (t%2.7)<.12 else 0.; g=[(blob((0,0,1.0*sq),(1.02/sq**.5,.95/sq**.5,.98*sq),None,26,36),'chm',None,1.),(blob((0,-.50,.80*sq),(.66,.52,.60),None,18,26),'chm2',None,.2)]
        for q_ in(-1,1):
            g+=[(blob((q_*.40,-.80,1.28*sq),(.34,.20,.40*(1-.92*b)),None,18,26),'white',None,.7),(blob((q_*.38+.05*look,-.97,1.27*sq),(.20,.08,.26*(1-.92*b)),None,14,20),'black',None,.0),(blob((q_*.38+.05*look-.07,-1.05,1.38*sq),(.075,.03,.09*(1-b)+.001),None,8,12),'white',None,.0),(blob((q_*.42,-.28,.10),(.28,.40,.16),None,12,18),'chm',None,.7)]
            e=np.array([q_*(.46+.10*S(t*5)),0,2.55*sq+.10*S(t*7+q_)]); g+=[(sweep(spl([(q_*.26,0,1.80*sq),(q_*.34,.02,2.2*sq),tuple(e)],9),.05,m=8),'chm',None,.5),(blob(e,(.17,.17,.17),None,12,18),'chm3',None,.6),(blob((q_*(1.05+.05*S(t*9)),-.1,.95+.35*happy*abs(S(t*9))),(.16,.20,.30),rot(0,q_*(.5+.9*happy),0),12,18),'chm',None,.6)]
        g.append((sweep(spl([(-.16,-.98,.86*sq),(0,-1.02,.78*sq),(.16,-.98,.86*sq)],9),.035,m=6),'black',None,.0)); live(T,'chum',g,Matrix.Translation((x,y,z+h*.9*s))@Matrix.Rotation(r,4,'Z'),s); T.glows.append(((x,y,z+2.4*s+h),(.4,1.,.9),.9*s))
    return f
def whale_(A,B,s=1.,v=1.):
    """a giant in the clouds; it looks where it goes, its lights run along its sides"""
    A,B=Vector(A),Vector(B); d=(B-A).normalized(); yaw=math.atan2(d.y,d.x)
    def f(T,sh,u,q,t):
        p=A.lerp(B,q); w=t*1.5*v; x=np.linspace(-1,1,15); dy=lambda a: -.9*(1-a)*.5*S(w-(1-a)*1.5); P=np.array([[a*9.,0,2.2*dy(a)] for a in x]); R_=np.interp(x,[-1,-.75,-.3,.25,.7,.92,1.],[.22,.65,1.9,2.9,2.6,1.6,.35]); g=[(sweep(P,R_,R_*.86,m=34,side=(0,1,0)),'wh1',None,1.5),(sweep(P[4:]+[0,0,-.62],R_[4:]*.86,R_[4:]*.66,m=30,side=(0,1,0)),'wh2',None,.3)]
        e=P[0]; k_=S(w-3.2)
        for q_ in(-1,1):
            U,V_=np.linspace(0,1,7),np.linspace(-1,1,7); g.append((sheet(np.array([[(e[0]-.4-2.6*a+.9*b*(1-.4*a)-.5*a*a,q_*3.6*a,e[2]+.9*k_*a+.4*a) for b in V_] for a in U]),.12),'wh1',None,1.)); g.append((sheet(np.array([[(3.6-2.6*a+1.05*b*(1-.6*a),q_*(2.3+5.2*a),-1.1+1.9*a*S(w*.9+.6)-.4*a) for b in V_] for a in U]),.12),'wh1',None,1.)); g+=[(blob((7.0,q_*1.72,.15),(.24,.12,.26),None,12,16),'black',None,.0),(blob((7.08,q_*1.82,.24),(.08,.04,.08),None,6,10),'white',None,.0)]
            for i in range(9): a=-.62+i*.17; r_=np.interp(a,x,R_); g.append((blob((a*9,q_*r_*.93,2.2*dy(a)+.45),(.20+.07*S(t*5-i),.12,.20+.07*S(t*5-i)),None,10,14),'wh3',None,.0))
        live(T,'whale',g,Matrix.Translation(p)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(-math.asin(max(-1,min(1,d.z)))*.8,4,'Y'),s)
    return f
def steam_(at,s=1.,a=.30):
    def f(T,sh,u,q,t):
        for i in range(7): k=(t*.34+i/7)%1; fx.puff(T,(at[0]+.22*S(t*1.3+i*2)*s,at[1],at[2]+2.4*k*s),(.24+.55*k)*s,'#FFF8EE',a*min(1,k*5)*(1-k),i,t*.4+i)
    return f
def fireflies_(area=(-20,20,-10,30,1.,14.),n=80,cs=('#9FFFF0','#FFD0F4','#FFF0B0'),s=1.):
    def f(T,sh,u,q,t):
        for i in range(n): h=lambda j:fx.H(i,j); fx.ember(T,(area[0]+(area[1]-area[0])*h(1)+1.4*S(t*.7+i),area[2]+(area[3]-area[2])*h(2),area[4]+(area[5]-area[4])*h(3)+.9*S(t*.9+i*2)),(.10+.16*h(4))*s,cs[i%3],.45+.5*S(t*(1.4+h(5)*2)+i))
    return f
def bubbles_(at,n=26,h=13.,s=1.,v=1.):
    def f(T,sh,u,q,t):
        for i in range(n): k=(t*(.26+.2*fx.H(i,1))*v+fx.H(i,2))%1; T.P.t.put('bubl',M_((at[0]+(fx.H(i,3)-.5)*3.2+.4*S(t*3+i),at[1]+(fx.H(i,4)-.5)*2.4,at[2]+h*k)),(.12+.30*fx.H(i,5))*s)
    return f
def fishes_(n=9,y=(4,22),z=(3,13),v=4.,s=1.,seed=1,x=30.):
    def f(T,sh,u,q,t):
        for i in range(n):
            h=lambda j:fx.H(i+seed*17,j); d=1 if i%2 else -1; X=((h(1)*2*x+d*v*(.7+.6*h(2))*t)%(2*x))-x; Y=y[0]+(y[1]-y[0])*h(3); Z=z[0]+(z[1]-z[0])*h(4)+.4*S(t*1.7+i); k=('fia','fib_','fic','fid')[i%4]; w=S(t*9+i); q_=1.5*(.7+.8*h(5))
            g=[(sweep(np.array([[-1.1,.12*w,0],[-.6,.05*w,0],[.1,0,0],[.7,0,0],[1.0,0,0]]),[.16,.34,.46,.36,.10],[.32,.62,.78,.58,.12],m=18,side=(0,1,0)),k,None,.9),(sheet(np.array([[[-1.0,.12*w,.10],[-1.0,.12*w,-.10]],[[-1.75,.42*w,.62],[-1.75,.42*w,-.62]]]),.05),k,None,.7)]+[(blob((.62,e*.30,.14),(.11,.05,.13),None,8,12),'white',None,.4) for e in(-1,1)]+[(blob((.66,e*.34,.14),(.05,.03,.07),None,6,8),'black',None,.0) for e in(-1,1)]
            live(T,'fsh',g,M_((X,Y,Z),(0,0,0 if d>0 else 180)),q_*s)
    return f
def drawings_(L):
    """[(k, x, y, z, turn about z, tilt, size)]"""
    return lambda T,sh,u,q,t:[T.P.t.put('draw%d'%(k%6),M_((x,y,z),(b,0,a)),s) for k,x,y,z,a,b,s in L] and None
