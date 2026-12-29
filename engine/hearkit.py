"""People and things of 'hear': Mia; hdoor (leaf of the front door), dbowl (a dog's bowl, 'BISCUIT'), rball, hnote (notebook with hearts), keysr, teeth, tissue, dquilt, cwall (a garden wall for a cat), wire, straws, juice, pokal, drawer; live: hdoor_(a), wire_(...), drops_(...), flood helpers"""
import math,numpy as np
from things import *
import things,fx,hands,animals
from things import _pil,bx3
from wonder import M_
from extras import add,_g,_b,L1
from people import close_fit,PEOPLE
from mathutils import Matrix,Euler,Vector
from PIL import Image as PIMG,ImageDraw as ID_
S,C=math.sin,math.cos
add('mia',b=_g(leg=.72,tor=.76,w=.80),sc=1.06,top='#F2715C',cloth='sweater',slv='rib',pants='#3F6EA8',legs='straight',shoe='#F6F4FA',hair='mother',hairc='#7A3B2A',plain=1,cols=dict(tie='#F2C23C',clip='#F2C23C',bow='#7A3B2A',petal='#F2C23C',pin='#F2C23C',band='#7A3B2A'),lay=L1(lash=1,cx=.55,cy=-.34,bl=1.))
close_fit(PEOPLE)
COL.update(hdr='#2F7F86',hdr2='#256A72',hgl='#BFE0EE',brs='#E3AC3A',dbw='#D9383A',dbw2='#F6EFE0',dbi='#8E2230',wat='#9AD4EE',watd='#5FB0D8',rbl='#E2342E',rbl2='#FBE3DA',ntc='#8E6AD8',hrtc='#F2506A',key1='#E3AC3A',key2='#B8C0CC',tee='#FFFFFF',gum='#F08C98',tis='#5FB0C8',qlt='#5F8FD0',qlt2='#F2D489',brk1='#C98468',brk2='#B06C54',cap1='#E8DCC8',wirec='#2A2A36',jui='#F2A23C',jui2='#7FBF4E',strr='#F2506A',lsh='#8E6AD8',goldt='#F0B93A')
def _name():
    from places import FT
    im=PIMG.new('RGB',(1024,200),(217,56,58)); d=ID_.Draw(im); d.text((512,98),'BISCUIT',font=FT('latin',150),fill=(255,246,226),anchor='mm')
    return im
def _note():
    im=PIMG.new('RGB',(900,640),(252,248,236)); d=ID_.Draw(im); r=np.random.default_rng(2); [d.line((20,y,880,y),fill=(196,214,236),width=3) for y in range(60,620,44)]
    for i in range(41): x,y=60+(i%7)*122+r.uniform(-8,8),70+(i//7)*94+r.uniform(-8,8); d.line([(x+j*9,y+18*S(j*1.7+i)) for j in range(7)],fill=(58,42,110),width=6); q=(x+76,y-6); d.ellipse((q[0]-12,q[1]-12,q[0]+2,q[1]+2),fill=(242,80,106)); d.ellipse((q[0]-2,q[1]-12,q[0]+12,q[1]+2),fill=(242,80,106)); d.polygon([(q[0]-12,q[1]-3),(q[0]+12,q[1]-3),(q[0],q[1]+14)],fill=(242,80,106))
    return im
TEX.update(bowlnm=lambda:_pil(_name()),hpage=lambda:_pil(_note())); COL.update(bowlnm='#D9383A',hpage='#FCF8EC')
def hdoor():
    """the leaf: hinge at x=0, opens to +x 4.9 wide, 10.1 high; brass knob, a small window, a letter slot"""
    g=[box((4.86,.36,10.1),(2.45,0,5.08),'hdr',b=.06,ol=1.)]
    for y in(-.2,.2):
        s=1 if y>0 else -1; g+=[box((1.65,.10,2.7),(x,y,2.1),'hdr2',b=.08,ol=.5) for x in(1.35,3.55)]+[box((3.9,.10,.62),(2.45,y,4.25),'hdr2',b=.06,ol=.5),box((1.5,.08,.34),(2.45,y*1.35,4.25),'brs',b=.04,ol=.5),box((3.3,.08,3.2),(2.45,y,7.6),'hdr2',b=.10,ol=.6),box((2.8,.10,2.7),(2.45,y*1.12,7.6),'hgl',b=.06,ol=.5),box((.14,.14,2.7),(2.45,y*1.3,7.6),'hdr',b=.03,ol=.3),box((2.8,.14,.14),(2.45,y*1.3,7.6),'hdr',b=.03,ol=.3)]
        g+=[(sweep(np.array([[4.35,y,4.9],[4.35,y+s*.30,4.9]]),.09,m=12),'brs',None,.4),(blob((4.35,y+s*.42,4.9),(.24,.20,.24),None,14,20),'brs',None,.7)]
    return g
def dbowl(water=1):
    g=[lathe([(.02,0),(1.02,0),(1.10,.05),(.86,.62),(.80,.66),(.74,.66)],'dbw',m=48,ol=1.),(blob((0,0,.655),(.70,.70,.035),None,14,40),'dbi',None,.5)]; x=np.linspace(-1,1,25); z=np.linspace(.13,.53,5); X,Z=np.meshgrid(x,z); R_=1.10-(Z-.05)*.421+.016; Q=np.stack([R_*np.sin(X*1.05),-R_*np.cos(X*1.05),Z],-1); g.append((sheet(Q[:,::-1],.012),'bowlnm',suv(np.clip(X/2+.5,.004,.996)[:,::-1],np.clip((Z-.13)/.40,.004,.996),flip=False,inner=(.02,.02)),.1))
    if water: g.append((blob((0,0,.672),(.65,.65,.035),None,14,40),'wat',None,.3)); g.append((blob((-.22,-.2,.70),(.24,.07,.014),None,8,14),'dbw2',None,0))
    return g
def rball(): return [(blob((0,0,0),(.42,.42,.42),None,24,36),'rbl',None,.9),(sweep(np.stack([.425*np.sin(np.linspace(0,TAU,41)),.425*np.cos(np.linspace(0,TAU,41)),np.zeros(41)],1),.035,.05,8,side=(0,0,1),cap=(0,0)),'rbl2',None,.1)]
def hnote(): return [box((2.3,.10,1.6),(0,.06,0),'ntc',b=.06),page(2.2,1.5,'hpage','cream',.05,(0,-.02,0))]
def keysr():
    a=np.linspace(0,TAU,25); g=[(sweep(np.stack([.26*np.sin(a),a*0,.26*np.cos(a)+.2],1),.03,m=8,side=(0,1,0),cap=(0,0)),'key2',None,.5)]
    for i,q in enumerate((-.7,-.25,.2,.65)): R_=rot(0,q,0); k=('key1','key2')[i%2]; f=lambda p:(np.array(p)@R_.T); g+=[(sweep(np.array([f((0,.02*i,-.05)),f((0,.02*i,-.85))]),.045,.03,8),k,None,.5),(blob(f((0,.02*i,-.12)),(.16,.05,.17),None,10,16),k,None,.5),(blob(f((.08,.02*i,-.72)),(.09,.03,.05),None,8,10),k,None,.4),(blob(f((.08,.02*i,-.58)),(.07,.03,.04),None,8,10),k,None,.4)]
    return g
def teeth():
    a=np.linspace(-1.9,1.9,17); g=[]
    for z,s in((.0,1),(.62,-1)):
        g.append((sweep(np.stack([.62*np.sin(a),-.62*np.cos(a)+.2,a*0+z],1),.17,.15,12,side=(0,0,1)),'gum',None,.8))
        for t in np.linspace(-1.6,1.6,10): g.append((blob((.66*S(t),-.66*C(t)+.2,z+s*.20),(.11,.09,.15),None,10,14),'tee',None,.45))
    return g
def tissue(): return [box((1.5,.9,.62),(0,0,.31),'tis',b=.08),(blob((0,0,.63),(.42,.10,.03),None,8,16),'white',None,.3),(sweep(np.array([[0,0,.6],[.05,0,.95],[-.08,.02,1.35]]),[.18,.34,.06],[.06,.12,.02],14,side=(1,0,0)),'white',None,.6)]
def dquilt():
    """a blanket that lies round something lying on the floor"""
    g=[(blob((0,0,.42),(1.9,1.25,.60),None,20,36),'qlt',None,1.)]; return g+[(sweep(np.array([[x,-1.23*math.sqrt(max(.05,1-(x/1.9)**2)),.35],[x,0,1.03*math.sqrt(max(.05,1-(x/2.1)**2))],[x,1.2*math.sqrt(max(.05,1-(x/1.9)**2)),.35]]),.07,.03,8,side=(1,0,0)),'qlt2',None,.1) for x in(-1.1,-.4,.4,1.1)]
def cwall():
    """a brick garden wall, 9 long, top at 5.4"""
    g=[box((9,.9,5.0),(0,0,2.5),'brk1',b=.05),box((9.5,1.35,.42),(0,0,5.2),'cap1',b=.10)]; r=np.random.default_rng(3)
    for j in range(9):
        for i in range(8):
            if r.random()<.42: x=-4.2+i*1.16+(j%2)*.5; x<4.2 and g.append(box((1.02,.08,.42),(x,-.45,.32+j*.53),('brk2','brk1')[int(r.random()<.3)],b=.04,ol=.25))
    return g
def wirep(): return [(sweep(np.array([[-1,0,0],[0,0,0],[1,0,0]]),.085,m=10,side=(0,1,0)),'wirec',None,.5)]
def juice(): return [box((.62,.44,.95),(0,0,0),'jui',b=.05,ex=8),box((.64,.46,.26),(0,0,-.18),'jui2',b=.04,ex=8,ol=.3),(blob((0,-.235,.18),(.17,.02,.17),None,10,16),'white',None,.2),(sweep(np.array([[.12,0,.45],[.14,0,.85],[.30,0,1.02]]),.045,m=8),'strr',None,.4)]
def bigstraw(): return [(sweep(spl([(0,0,0),(0,0,1.7),(.05,0,2.0),(.65,0,2.25)],14),.07,m=10),'strr',None,.6)]
def bolt(): return [(sheet(np.array([[[-.6,0,14],[.4,0,14]],[[.4,0,8.5],[1.2,0,8.6]],[[-.5,0,8.0],[.1,0,8.2]],[[.6,0,3.5],[1.0,0,3.6]],[[-.1,0,3.1],[.2,0,3.2]],[[.9,0,-2],[.92,0,-2]]],float),.05),'scl',None,0)]
def plank(): return [box((5.,.8,.22),(0,0,0),'wood2',b=.05)]
def hbeam(): return [box((.6,.6,9.),(0,0,0),'wood2',b=.06)]
BUILD.update(hdoor=hdoor,dbowl=dbowl,dbowle=lambda:dbowl(0),rball=rball,hnote=hnote,keysr=keysr,teeth=teeth,tissue=tissue,dquilt=dquilt,cwall=cwall,wirep=wirep,juice=juice,bigstraw=bigstraw,bolt=bolt,plank=plank,hbeam=hbeam,wdrop=lambda:[(blob((0,0,0),(.09,.09,.13),None,10,12),'wat',None,.4)],hrt=lambda:[(blob((s*.16,0,.12),(.21,.12,.20),None,12,18),'hrtc',None,.6) for s in(-1,1)]+[(sweep(np.array([[0,0,.12],[0,0,-.08],[0,0,-.30]]),[.32,.24,.02],[.12,.10,.02],14),'hrtc',None,.6)])
G=hands.G if hasattr(hands,'G') else None; X_,Y_,Z_=(1,0,0),(0,1,0),(0,0,1)
G('rball',p=(0,.42,0),n=(0,-1,0),th=X_,z=-.40,spread=(.24,.07,-.08,-.26)); G('juice',p=(-.31,0,0),n=X_,th=Z_,z=-.32); G('keysr',p=(0,.05,.36),n=(0,-1,0),th=X_,z=-.50,start=.3); G('hnote',p=(-1.15,.05,0),n=X_,th=(0,-1,0),z=-.30); G('hnote','other',p=(1.15,.05,0),n=(-1,0,0),th=(0,-1,0),z=-.30); G('teeth',p=(0,.45,.3),n=(0,-1,0),th=X_,z=-.40); hands.ROUND|={'rball'}
def millx():
    """the old mill as a thing that can fall: same size and colours as in the place 'river'"""
    g=[box((15,11,7.6),(0,0,2.6),'mst',b=.12),box((15.3,11.3,9.4),(0,0,11.0),'mpl',b=.05)]
    g+=[box((.12,.16,9.3),(-7.2+i*1.03,-5.68,11.0),'mpl2',b=.03,ol=.25) for i in range(15)]+[box((.16,.12,9.3),(s*7.68,-5.2+i*1.03,11.0),'mpl2',b=.03,ol=.25) for i in range(11) for s in(-1,1)]
    for y in(-5.6,5.6): g.append((sheet(np.array([[[-7.6,y,15.6],[-3.8,y,15.6],[0,y,15.6],[3.8,y,15.6],[7.6,y,15.6]],[[-3.8,y,19.0],[-1.9,y,19.0],[0,y,19.0],[1.9,y,19.0],[3.8,y,19.0]],[[-.1,y,22.4],[-.05,y,22.4],[0,y,22.4],[.05,y,22.4],[.1,y,22.4]]],float),.10),'mpl',None,.7))
    for s in(-1,1): g.append((sheet(np.array([[[s*(8.8-8.8*k),y,14.3+8.5*k] for y in(-7,-3.5,0,3.5,7)] for k in np.linspace(0,1,6)]),.35),'mrf',None,1.)); g+=[(sweep(np.array([[s*(8.8-8.8*k),-7,14.55+8.5*k],[s*(8.8-8.8*k),7,14.55+8.5*k]]),.07,m=6),'mrf2',None,.1) for k in np.linspace(.08,.92,8)]
    a=np.linspace(0,TAU,33); g+=[(blob((0,-5.86,18.3),(1.35,.06,1.35),None,14,28),'mlit',None,.4),(sweep(np.stack([1.42*np.cos(a),a*0-5.95,18.3+1.42*np.sin(a)],1),.22,m=10,side=(0,1,0),cap=(0,0)),'mtr',None,.6),box((2.7,.14,.15),(0,-6.0,18.3),'mtr',b=.02,ol=.3),box((.15,.14,2.7),(0,-6.0,18.3),'mtr',b=.02,ol=.3)]
    for x in(-4.4,4.4): g+=[box((3.,.3,3.2),(x,-5.78,11.4),'mtr',b=.05,ol=.6),box((2.4,.34,2.6),(x,-5.82,11.4),'mdk',b=.03,ol=.4),box((2.4,.40,.12),(x,-5.84,11.4),'mtr',b=.02,ol=.2),box((.12,.40,2.6),(x,-5.84,11.4),'mtr',b=.02,ol=.2)]
    g+=[box((4.6,.4,6.6),(-1.6,-5.62,3.2),'mtr',b=.06,ol=.6),box((3.6,.5,5.8),(-1.6,-5.66,2.9),'mdk',b=.03,ol=.4)]; R_=5.6
    for q in(-.9,.9): g.append((sweep(np.stack([a*0-9.4+q,R_*np.cos(a),2.8+R_*np.sin(a)],1),.30,m=10,side=(1,0,0),cap=(0,0)),'mpl2',None,.7)); g+=[(sweep(np.array([[-9.4+q,0,2.8],[-9.4+q,R_*C(b),2.8+R_*S(b)]]),.17,m=8,side=(1,0,0)),'mpl2',None,.4) for b in np.arange(8)*TAU/8]
    return g+[box((2.1,.18,1.4),(-9.4,(R_-.45)*C(b),2.8+(R_-.45)*S(b)),'mpl',rot(b+math.pi/2,0,0),b=.03,ol=.4) for b in np.arange(16)*TAU/16]
COL.update(mst='#8E877C',mpl='#6E4A30',mpl2='#523622',mrf='#83493A',mrf2='#5E3228',mlit='#FFC468',mtr='#D8CBB0',mdk='#241C26'); BUILD['millx']=millx
# ------------------------------------------------------------------ live
CARRY=dict(aL=(-.12,-1.60,4.36),aR=(.16,-1.72,4.22),kL='relax',kR='relax',dL=(1,.30,.12),dR=(-1,.30,.12),eL=(-1.4,-.25,-.10),eR=(1.4,-.25,-.10),_arms=1)      # both arms round what is pressed to the chest: elbows out, the hands meet below it
def pups_(who='boy',n=3,s=.44,look=None,f=None,only=None):
    """whole puppies in somebody's arms, pressed to the chest: head, belly, paws and tail can be seen. The person needs p=CARRY (both forearms lie round them).
    n=1..5; whoever runs with them keeps p=CARRY (the arms do not swing)"""
    X={1:[(0,0,.1)],2:[(-.50,0,0),(.50,0,0)],3:[(-.72,0,0),(0,-.10,.26),(.72,0,0)],4:[(-.74,0,-.12),(0,-.14,-.02),(.74,0,-.12),(.02,.16,.80)],5:[(-.76,0,-.16),(0,-.16,-.06),(.76,0,-.16),(-.40,.14,.66),(.42,.14,.70)]}[n]; s=s*(1.12 if n<3 else 1. if n==3 else .90)      # the others are held above the first three
    def fx(T,sh,u,q,t):
        c=T.C[who]; M=c.mount(.30) if hasattr(c,'mount') else c.root.matrix_world; loc,rq,_=M.decompose(); M=Matrix.Translation(loc)@rq.to_matrix().to_4x4()
        for j,(x,y,z) in enumerate(X):
            i=(only or range(5))[j]; P_=animals.PAL['pup%d'%i]; b_=S(t*4.4+i*2)
            a=dict(yaw=.35*S(t*1.3+i*2.1),pit=.12*S(t*1.7+i),tilt=.16*S(t*1.1+i*1.7),jaw=max(0,S(t*6+i*1.9))*.7 if (i+int(t*1.3))%3==0 else .05,lid=1. if (t*.4+i*.21)%1<.05 else .08,brow=.14,slope=-.05 if f=='happy' else .45,flap=.05*S(t*7+i))
            g=animals.dogg(P_,'held',t*1.7+i*.3,a); animals.live(T,'phead%d'%i,g,M@Matrix.Translation((x,y-1.06,z-(.30 if n>3 else .02)+.03*b_))@Matrix.Rotation(-math.pi/2+x*.32,4,'Z')@Matrix.Rotation(.05*b_,4,'X'),s)
    return fx
def millfall_(at=(20.,31.),q0=.12,q1=.92,a0=.045):
    """it leans, holds its breath, and lies down in the river"""
    def f(T,sh,u,q,t):
        k=max(0.,min(1.,(q-q0)/(q1-q0))); a=a0+.05*min(1,k*4)+1.28*max(0,(k-.22)/.78)**2.3; T.P.t.put('millx',Matrix.Translation((at[0]+7,at[1],-1.2-5.2*max(0,k-.35)**1.3+.05*S(t*31)*(k>.05)*(k<.9)))@Matrix.Rotation(a,4,'Y')@Matrix.Translation((-7,0,0)),1.)
    return f
def hdoor_(a=0.,x=-2.45,y=9.05):
    """the front door of 'foyer': a = how far open 0..1, or a function of q"""
    def f(T,sh,u,q,t): k=a(q) if callable(a) else a; T.P.t.put('hdoor',Matrix.Translation((x,y,.02))@Matrix.Rotation(-1.75*k,4,'Z'),1.)
    return f
def wire_(x0,x1,y,z,sag=.5,n=12):
    P=[Vector((x0+(x1-x0)*i/n,y,z-sag*4*(i/n)*(1-i/n))) for i in range(n+1)]
    def f(T,sh,u,q,t):
        for p,r in zip(P[:-1],P[1:]): d=r-p; T.P.t.put('wirep',Matrix.Translation((p+r)/2)@d.to_track_quat('X','Z').to_matrix().to_4x4()@Matrix.Diagonal((d.length*.51,1,1,1)),1.)
    f.z=lambda x:z-sag*4*((x-x0)/(x1-x0))*(1-(x-x0)/(x1-x0)); return f
def drops_(at,t0=.1,n=22,v=7.,s=1.,spread=2.6,seed=1):
    """water that is thrown up and falls"""
    r=np.random.default_rng(seed); D=[(r.uniform(-1,1)*spread,r.uniform(-1,1)*spread*.7,r.uniform(.45,1.)*v,r.uniform(.6,1.5)) for _ in range(n)]
    def f(T,sh,u,q,t):
        w=u-t0
        if w<0: return
        for vx,vy,vz,k in D:
            z=at[2]+vz*w-10*w*w
            if z>.05: T.P.t.put('wdrop',Matrix.Translation((at[0]+vx*w,at[1]+vy*w,z)),k*s)
    return f
def flash_(ts,at=None,p=9.):
    """lightning: seconds after the cut; the sky and the edges go white for a moment"""
    def f(T,sh,u,q,t):
        for k in ts:
            w=u-k
            if 0<=w<.42: a=(1-w/.42)*(1 if w<.08 or w>.14 else .25); T.glows.append((at or (0,30,40),(.70,.82,1.),p*a)); at and w<.16 and T.P.t.put('bolt',Matrix.Translation(at),2.2)
    return f
def hearts_(at,n=7,s=1.,v=1.6):
    def f(T,sh,u,q,t):
        for i in range(n): k=(u*.55+i/n)%1; T.P.t.put('hrt',Matrix.Translation((at[0]+.9*S(i*2.1+u*2),at[1]-.1*i,at[2]+k*3.2*v/1.6))@Matrix.Rotation(.4*S(u*3+i),4,'Y'),s*min(1,k*5)*(1-k)**.4*(.7+.3*(i%3)))
    return f
__all__=['hdoor_','wire_','drops_','flash_','hearts_','pups_','CARRY','millfall_']
BUILD['slipr']=lambda:[(sweep(np.array([[0,.55,.10],[0,0,.14],[0,-.55,.13],[0,-.80,.10]]),[.26,.30,.36,.20],[.09,.10,.10,.08],18),'rbl2',None,.6),(sweep(np.array([[0,-.02,.24],[0,-.45,.30],[0,-.78,.16]]),[.33,.37,.20],[.10,.14,.10],18),'gum',None,.7),(blob((0,-.42,.48),(.15,.15,.13),None,10,16),'white',None,.5)]
def broken_(at,t0=.1,n=9,v=8.,k='plank',seed=2):
    """planks that burst"""
    r=np.random.default_rng(seed); D=[(r.uniform(-1,1)*5,r.uniform(-1,.4)*5,r.uniform(.4,1)*v,r.uniform(-300,300),r.uniform(-300,300),r.uniform(.4,.9)) for _ in range(n)]
    def f(T,sh,u,q,t):
        w=max(0.,u-t0)
        for vx,vy,vz,a,b,s in D: T.P.t.put(k,M_((at[0]+vx*w,at[1]+vy*w,at[2]+vz*w-9*w*w),(a*w,b*w,a)),s)
    return f
__all__.append('broken_')
