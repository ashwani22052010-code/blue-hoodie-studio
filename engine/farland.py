"""Five places behind one red door (film 'door'), free for every later film:
dune (desert camp: tent, oasis, palms, mesas; day gold night), snowstop (a tiny mountain station in deep snow; night dawn), teahill (tea terraces above the clouds; dawn day),
toyshop (an old toymaker's workshop; lamp day), study (a cosy sitting room with a fire and two armchairs; lamp day).
stat(name,...) puts anything of things.py into a place for good."""
from kitbox import *
from kitbox import _lamp,_finish
import kitbox,random,land,math
from coast import rocky,worn,slabs,field,tufts,treer,nz2,rope,crate,barrel
from dream import quads,leafs
from land import _add,_pick,_set,_bg
S_,C_=math.sin,math.cos
def stat(name,loc,r=(0,0,0),s=1.):
    """a thing of things.py as a part of the place"""
    import things; e=empty('st_'+name); e.location=loc; e.rotation_euler=[math.radians(v) for v in r]; e.scale=(s,)*3
    for g in things.BUILD[name]():
        G=np.asarray(g[0],float); a,b=G.shape[:2]; F=[(i*b+j,i*b+(j+1)%b,(i+1)*b+(j+1)%b,(i+1)*b+j) for i in range(a-1) for j in range(b)]; mesh('st',[tuple(v) for v in G.reshape(-1,3)],F,fl(things.COL.get(g[1],'#CCCCCC'),.5),e)
    return e
def smooth_(a,b,x): x=max(0.,min(1.,(x-a)/(b-a))); return x*x*(3-2*x)
# ================================================================ 1. the desert
def duz(x,y):
    r=math.hypot(x*.9,y+2); k=smooth_(15,46,r); q=x*.050+y*.022+.9*S_(y*.034+1); w=abs(S_(q)); a=(1-w)**1.5*(9+5*S_(x*.013+2)); b=(1-abs(S_(x*.021-y*.047+2.2)))**1.8*6
    return k*(a+b)*(1.15 if y>0 else .55)+.14*nz2(x*.5,y*.5)*min(1,r/10)
def sandm():
    m=N('sand'); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=.10,_Detail=8.); m.l(g,n.inputs[0]); w=m.n('TexWave',_Scale=.62,_Distortion=5.5,_Detail=3.); w.inputs['Detail Scale'].default_value=.5; m.l(g,w.inputs[0]); x=m.n('MixRGB',blend_type='MULTIPLY'); x.inputs[0].default_value=.8; m.l(m.ramp(n.outputs[0],[(.32,hx('#E09A54')),(.52,hx('#F0B870')),(.70,hx('#FAD698'))]),x.inputs[1]); m.l(m.ramp(w.outputs[0],[(.15,(.80,.74,.72)),(.6,(1,1,1))]),x.inputs[2]); m.l(x.outputs[0],m.p.inputs['Base Color'])
    b=m.n('Bump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.18; m.l(w.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); m.set(Roughness=.95); return m.m
def palm(x,y,z,h=15,lean=.2,seed=1,s=1.):
    r=random.Random(seed); b=rocky('palmb','#5A3E26','#8A6440','#B08A5A',2.2,.95,.9); P=[(x+lean*h*(t**1.7),y+.6*S_(t*2+seed),z-.4+h*t) for t in np.linspace(0,1,12)]; tube('pm',P,[s*(.62-.28*t) for t in np.linspace(0,1,12)],b)
    for i in range(1,24): t=i/24; k=int(t*11); f=t*11-k; p=[P[k][j]*(1-f)+P[min(11,k+1)][j]*f for j in range(3)]; revolve('pr',[(s*(.62-.28*t)*1.02,0),(s*(.62-.28*t)*1.18,.18),(s*(.62-.28*t)*1.0,.34)],b,None,12).location=p
    T_=np.array(P[-1]); g=[M('pl%d'%i,paint,tuple(v*.78 for v in hx(c)),hx(c),.6,.8) for i,c in enumerate(('#3E8A3E','#5FA646','#2F7038'))]; V=[[],[],[]]; F=[[],[],[]]
    for i in range(15):
        a=i*2.4+r.uniform(-.2,.2); u=.35+.65*((i*7)%15)/15; L=(5.6+1.6*r.random())*s; up=2.6*(1-u)+.6; d=np.array([C_(a),S_(a),0]); sd=np.array([-S_(a),C_(a),0]); n=22; Q=[T_+d*L*t+np.array([0,0,up*S_(t*2.3)*1.2-3.4*u*t*t*s]) for t in np.linspace(0,1,n)]; tube('pf',[tuple(q) for q in Q],[.09*s*(1-.8*t) for t in np.linspace(0,1,n)],fl('#7A9A44',.7)); k=i%3
        for j in range(2,n-1):
            t=j/(n-1); w=(1.75*S_(min(1,t*1.1)*math.pi)**.6+.15)*s; q=Q[j]; fw=(Q[min(n-1,j+1)]-Q[j-1]); fw/=np.linalg.norm(fw)
            for q_ in(-1,1): e=q+sd*q_*w*.86+fw*w*.62+np.array([0,0,-.46*w]); m_=(q+e)/2+np.array([0,0,.10*w]); i0=len(V[k]); V[k]+=[tuple(q-fw*.13*s),tuple(m_-fw*.15*s),tuple(e),tuple(m_+fw*.15*s),tuple(q+fw*.13*s)]; F[k]+=[(i0,i0+1,i0+3,i0+4),(i0+1,i0+2,i0+3)]
    for k in range(3): mesh('plf%d'%k,V[k],F[k],g[k],None,False)
    [sphere('dt',.24*s,fl('#A85A24',.5),None,tuple(T_+np.array([.55*C_(i*1.1),.55*S_(i*1.1),-.7-.22*(i%4)])),seg=8) for i in range(16)]
def tent(x,y,w=15,d=11,h=10.5):
    """goat hair tent of the caravan, open to the south"""
    W0=[('#8E2A2E','#F0DDB4','#2F5F6A','#F0DDB4')]; cl=[M('tn'+c,paint,tuple(v*.82 for v in hx(c)),hx(c),.95,1.4) for c in('#9A2F30','#F2E0B8','#B8482F','#F2E0B8')]; pw=wd('#6A4426','#8A5C36'); n=24
    def f(u,v): a=1-abs(u*2-1)**1.25; b=S_(min(1,.32+v*.68)*math.pi); return 5.4+(h-5.4)*a*b**.8-.5*S_(u*math.pi*4)**2*(1-a)-.35*S_(v*math.pi)*S_(u*math.pi*2)**2
    for i in range(n): u0,u1=i/n,(i+1)/n; V=[(x+(u-.5)*w,y+(v-.5)*d,f(u,v)) for v in np.linspace(0,1,9) for u in(u0,u1)]; mesh('tnt',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(8)],cl[i%4])
    for i in range(n): u0,u1=i/n,(i+1)/n; a=(x+(u0-.5)*w,y-d/2,f(u0,0)); b=(x+(u1-.5)*w,y-d/2,f(u1,0)); mesh('tnf',[a,b,(b[0],b[1]-.05,b[2]-.75),((a[0]+b[0])/2,b[1]-.05,b[2]-1.15),(a[0],a[1]-.05,a[2]-.75)],[(0,1,2,3,4)],cl[(i+1)%4])
    for sx in(-1,1): m=12; mesh('tns',[(x+sx*w/2+sx*(1-z/5.4)*1.2+.12*S_(j*1.7),y+(j/m-.5)*d,z) for j in range(m+1) for z in(0.,5.4)],[(2*j,2*j+2,2*j+3,2*j+1) for j in range(m)],cl[0])
    m=26; mesh('tnb',[(x+(j/m-.5)*w,y+d/2+.18*S_(j*1.3),z) for j in range(m+1) for z in(0.,6.2)],[(2*j,2*j+2,2*j+3,2*j+1) for j in range(m)],cl[2])
    for px in(-.5,0,.5): u=px+.5; tube('tnp',[(x+px*w,y-d/2,0),(x+px*w,y-d/2,f(u,0)+.4)],.17,pw)
    for px in(-.5,.5): rope([(x+px*w,y-d/2,5.5),(x+px*w*1.55,y-d/2-3.6,0.2)],.06,'#D8BE8A',.05); box('peg',(.2,.2,.8),pw,(x+px*w*1.55,y-d/2-3.6,.2),bev=.03)
    for i,(a,b,c) in enumerate(((-4.,-1.4,'#B8443C'),(3.4,-1.0,'#2F6F7A'))): rug(x+a,y+b,6.4,6.,c,'#F2DDB0',('#2F5F7A','#C8683A')[i])
    cu=[pt(c,.84,.9) for c in('#E0A23A','#C24A3E','#2F7F86','#8A4E7A')]
    for i in range(6): o=box('cs',(2.3,1.1,1.5),cu[i%4],(x-w*.36+i*w*.145,y+d*.34,.95),bev=.34); o.rotation_euler=(-.35,0,.1*S_(i*2))
    box('low',(3.0,2.0,.22),wd('#7A4A26','#A06A3A'),(x+.2,y-.8,1.35),bev=.06); [box('low',(.24,.24,1.3),wd('#7A4A26','#A06A3A'),(x+.2+a*1.25,y-.8+b*.8,.66),bev=.04) for a in(-1,1) for b in(-1,1)]; br=fl('#D9A23C',.25,spec=.8); e=empty('tp'); e.location=(x+.2,y-.8,1.46); revolve('tpb',[(.001,0),(.42,0),(.62,.4),(.55,.8),(.26,1.15),(.30,1.3),(.10,1.55),(.001,1.75)],br,e,26); tube('tps',[(.55,0,.4),(.95,0,.7),(1.1,0,1.25)],[.11,.08,.06],br,e); tube('tph',[(-.45,0,1.1),(-.85,0,.95),(-.6,0,.35)],.05,br,e); [revolve('gl',[(.001,0),(.12,0),(.16,.36),(.001,.34)],fl(c,.2),None,14).__setattr__('location',(x+q,y-1.4,1.46)) for q,c in((-.7,'#C8683A'),(-.2,'#C8683A'),(1.1,'#C8683A'))]
    tube('lnr',[(x,y-1,h-.4),(x,y-1,8.4)],.03,fl('#3A2A1E')); L=M('lanm',flat,(1,.78,.42),.3,5.); revolve('lnb',[(.001,0),(.34,.05),(.42,.5),(.34,.95),(.001,1.2)],L,None,18).location=(x,y-1,7.2); [tube('lnc',[(x+.44*C_(a),y-1+.44*S_(a),7.2),(x+.44*C_(a),y-1+.44*S_(a),8.2)],.03,br) for a in np.arange(6)*1.047]
def jarp(x,y,z=0,s=1.,c='#B8683C'): revolve('jrp',[(.001,0),(.5,0),(.95,.8),(1.0,1.4),(.62,2.1),(.40,2.4),(.52,2.75),(.42,2.75),(.001,2.3)],rocky('jr'+c,'#8A4A2A',c,'#D89468',.9,.8,.2),None,26).__setattr__('location',(x,y,z)); 
def dune():
    W={}; r=random.Random(5); sm_=sandm(); field('sd',duz,-190,190,-70,210,190,150,sm_)
    tent(-23,9.5); palm(21,13,duz(21,13),16,.16,2,1.1); palm(26.5,10,duz(26.5,10),12.5,.30,5,.95); palm(17.5,18.5,duz(17.5,18.5),18.5,-.10,8,1.15); palm(-31,20,duz(-31,20),16,-.16,11,1.05)
    # the well-spring under the palms
    po=N('oas'); po.p.inputs['Base Color'].default_value=(*hx('#2FA0A8'),1); po.set(Roughness=.05); sphere('oas',1,po.m,None,(22.5,8.0,.12),(6.2,3.6,.14),48); st=rocky('ost','#8A6A4C','#B8946A','#DCC094',.8,.95,.8); [sphere('osr',1,st,None,(22.5+6.3*C_(a),8+3.7*S_(a),.2),(.6+.5*r.random(),.55+.3*r.random(),.45+.3*r.random()),12) for a in np.linspace(0,6.1,25)]
    gm=M('odg',paint,hx('#5A8E3A'),hx('#A8C05A'),.8,1.); tufts('ogt',lambda x,y:duz(x,y),(14.5,30.5,2.4,14.5),1500,gm,(.8,2.4),3,lambda x,y:4.0<math.hypot((x-22.5)/1.55,y-8)<5.6)
    # fire ring, goods, saddles
    [sphere('frs',1,st,None,(-7.5+1.3*C_(a),-2.4+1.2*S_(a),.22),(.42,.36,.32),10) for a in np.arange(9)*.698]; [tube('log',[(-7.5+1.0*C_(a),-2.4+.9*S_(a),.25),(-7.5-.5*C_(a),-2.4-.5*S_(a),.75)],.17,wd('#4A2E1C','#6E4A2C')) for a in(.3,2.4,4.4)]
    for x,y,s,c in((-13.4,13.2,1.25,'#B8683C'),(-11.4,13.6,.95,'#8A5A40'),(-33.0,4.2,1.2,'#B8683C'),(-12.2,11.6,.7,'#C88A5A')): jarp(x,y,duz(x,y),s,c)
    crate(-34.0,8.4,duz(-34.0,8.4),.3,seed=2); crate(-14.6,15.6,0,-.2,2.6,1.9,1.3,seed=4); stat('saddle',(-9.6,13.4,.2),(0,0,30),1.)
    for i in range(46):
        a=r.uniform(0,6.28); q=r.uniform(17,60); x,y=q*C_(a),q*S_(a)
        if y<-34 or math.hypot(x-22,y-9)<9 or abs(x+23)<11 and 0<y<18: continue
        sphere('stn',1,st,None,(x,y,duz(x,y)+.05),(.3+.9*r.random(),.3+.6*r.random(),.25+.4*r.random()),10)
    # table mountains, far away
    me=N('mesa'); g=me.n('NewGeometry').outputs['Position']; sp=me.n('SeparateXYZ'); me.l(g,sp.inputs[0]); w=me.n('TexWave',_Scale=.05,_Distortion=2.); w.bands_direction='Z'; me.l(g,w.inputs[0]); me.l(me.ramp(w.outputs[0],[(.1,hx('#B4684A')),(.45,hx('#D08A62')),(.8,hx('#E2A67C'))]),me.p.inputs['Base Color']); me.set(Roughness=.95)
    for x,y,a,h in((-96,150,30,34),(-52,176,19,26),(66,172,34,40),(122,140,22,28),(8,190,16,19)):
        n=26; R_=[a*(1+.16*nz2(i*3.1,x)) for i in range(n)]; V=[(x+R_[i]*k*C_(i/n*6.283),y+R_[i]*.6*k*S_(i/n*6.283),z) for z,k in((-3,1.45),(h*.35,1.12),(h*.42,1.0),(h*.95,.93),(h,.86)) for i in range(n)]; mesh('ms',V+[(x,y,h)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(4) for i in range(n)]+[(4*n+i,4*n+(i+1)%n,5*n) for i in range(n)],me.m,None,False)
    W['skies']=dict(day=skydome('dnd',[(0,(44,132,226)),(.6,(136,196,240)),(1,(255,232,190))],1.15,(255,252,244),31,R=230,z1=150),gold=skydome('dng',[(0,(70,86,160)),(.5,(240,146,104)),(1,(255,214,140))],1.15,(255,206,160),12,R=230,z1=150),night=skydome('dnn',[(0,(8,12,40)),(.6,(26,34,84)),(1,(66,60,110))],1.,None,9,R=230,z1=150,stars=True))
    sun(W,(.60,.42,-.52),6.2,(1.,.88,.66)); return _finish(W,(.62,.72,.95),.92)
def l_dune(W,m):
    _pick(W,m if m in W['skies'] else 'day'); s={'gold':(4.8,(1.,.62,.36),(.70,.52,.62),.72),'night':(1.3,(.60,.70,1.),(.22,.27,.56),.72)}.get(m,(6.2,(1.,.88,.66),(.62,.72,.95),.92)); _set(W,'sun',s[0],s[1]); _bg(W,s[2],s[3])
# ================================================================ 2. the little station in the snow
SN=('#DCE8F8','#F4F8FF')
def snowm(): 
    m=N('snw'); g=m.n('NewGeometry').outputs['Position']; n=m.n('TexNoise',_Scale=.35,_Detail=8.); m.l(g,n.inputs[0]); m.l(m.ramp(n.outputs[0],[(.32,hx('#CBDCF4')),(.62,hx('#F6FAFF'))]),m.p.inputs['Base Color']); b=m.n('Bump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.3; m.l(n.outputs[0],b.inputs['Height']); m.l(b.outputs[0],m.p.inputs['Normal']); m.set(Roughness=.7); return m.m
def fir(x,y,z=0,s=1.,seed=1,snow=.8):
    """a spruce, branch upon branch, bent by the snow"""
    r=random.Random(seed*13+int(x)); tube('fbk',[(x,y,z-.3),(x,y,z+17*s)],[.55*s,.08*s],rocky('firb','#3A2A20','#5C4432','#7A5E46',1.6,.95,.8)); V=[[],[]];F=[[],[]]; L=13
    for j in range(L):
        t=j/(L-1); zz=z+(2.6+14.2*t)*s; R_=(5.2*(1-t)**.85+.45)*s; n=int(9+10*(1-t))
        for i in range(n):
            a=i/n*6.283+j*.7+r.uniform(-.12,.12); l=R_*r.uniform(.82,1.12); d=np.array([C_(a),S_(a),0]); e=np.array([-S_(a),C_(a),0]); w=(.62*(1-t)+.26)*s; P=[np.array([x,y,zz+.4*s]),np.array([x,y,zz])+d*l*.5+[0,0,.05*s],np.array([x,y,zz])+d*l+[0,0,-.34*l]]
            k=len(V[0]); V[0]+=[tuple(P[0]),tuple(P[1]-e*w),tuple(P[1]+[0,0,.16*s]),tuple(P[1]+e*w),tuple(P[2]),tuple(P[1]-e*w*1.5+d*l*.28+[0,0,-.3*s]),tuple(P[1]+e*w*1.5+d*l*.28+[0,0,-.3*s])]; F[0]+=[(k,k+1,k+2),(k,k+2,k+3),(k+1,k+5,k+4,k+2),(k+2,k+4,k+6,k+3)]
            if r.random()<snow: k=len(V[1]); u=[0,0,.15*s]; V[1]+=[tuple(P[0]*.5+P[1]*.5+u),tuple(P[1]-e*w*.9+u),tuple(P[1]+[0,0,.42*s]),tuple(P[1]+e*w*.9+u),tuple(P[2]*.86+P[1]*.14+np.array(u)),tuple(P[1]-e*w*1.1+d*l*.24+[0,0,-.05*s]),tuple(P[1]+e*w*1.1+d*l*.24+[0,0,-.05*s])]; F[1]+=[(k,k+1,k+2),(k,k+2,k+3),(k+1,k+5,k+4,k+2),(k+2,k+4,k+6,k+3)]
    mesh('fir',V[0],F[0],M('firg',paint,hx('#1E4A40'),hx('#3A7A5C'),.8,.7),None,False); mesh('firs',V[1],F[1],snowm() if 'snw' not in D.materials else D.materials['snw'],None,False)
def snz(x,y):
    """the ground: the line lies lower than the platform, behind the house the hill begins"""
    a=-2.4 if y<-3.4 else 0.; h=smooth_(20,70,y)*15+smooth_(38,95,abs(x))*9*smooth_(6,30,y); return a+h+.22*nz2(x*.8,y*.8)*(1 if y>12 or y<-12 or abs(x)>40 else .12)+smooth_(-14,-34,y)*4.2
def snowstop():
    W={}; r=random.Random(3); sn=snowm(); field('sng',snz,-170,170,-60,170,150,120,sn)
    # platform: old planks, swept in the middle, snow at the edges
    pk=parquet('plk','#6E5138','#8A6A4A',1.1,6.,.75); box('pfm',(84,14.6,.5),pk,(0,4.2,-.12),bev=0); box('pfe',(84,.7,2.6),slabs('pfs','#7E8494','#9AA0AE',1.2,3.0),(0,-3.2,-1.2),bev=.05); box('pfl',(84,.55,.05),fl('#F2C23C',.6),(0,-2.2,.15),bev=0)
    for i in range(64): x=r.uniform(-40,40); y=r.choice((r.uniform(9.,11.4),r.uniform(-3.1,-2.5))); sphere('sdr',1,sn,None,(x,y,.14),(r.uniform(1.6,3.6),r.uniform(.7,1.4) if y>0 else .45,r.uniform(.18,.5) if y>0 else .18),14)
    # the line
    [box('slp',(.9,6.4,.4),wd('#4A3626','#6A4E36'),(x,-7.4,-2.25),bev=.05) for x in np.arange(-84,84,2.2)]; [box('ral',(170,.24,.42),fl('#8E96A6',.25,spec=.8),(0,y,-1.88),bev=.03) for y in(-9.3,-5.5)]; [box('rsn',(170,.7,.16),sn,(0,y,-2.05),bev=.06) for y in(-10.4,-7.4,-4.6)]
    # the house: logs, carved eaves, warm windows, a deep white roof
    X,Y=-9.,16.; w_,d_=21.,8.; lg=[wd('#6E4426','#96623A'),wd('#5E3A20','#865630')]
    for i in range(11): tube('lg',[(X-w_/2-.5,Y-d_/2,.5+i*.92),(X+w_/2+.5,Y-d_/2,.5+i*.92)],.50,lg[i%2]); [tube('lg',[(X+q*w_/2,Y-d_/2-.6,.95+i*.92),(X+q*w_/2,Y+d_/2,.95+i*.92)],.50,lg[(i+1)%2]) for q in(-1,1)]
    box('hsb',(w_-.4,d_-.6,10.2),pt('#5E3A20'),(X,Y+.4,5.1),bev=0); tr=worn('sntr','#E9E2CE','#8A6A48',.62,1.4,.6); warm=M('snwin',flat,(1.,.62,.24),.3,1.5); cu=pt('#C8443A',.85,.9)
    for i,(x,w) in enumerate(((-7.0,3.4),(6.9,3.4))):
        box('wf',(w+.7,.4,4.3),tr,(X+x,Y-d_/2-.52,5.5),bev=.06); face_quad('wq',(X+x,Y-d_/2-.78,5.5),w,3.6,'S',warm); [box('wm',(.14,.16,3.6),tr,(X+x+q*w/6,Y-d_/2-.84,5.5),bev=.02) for q in(-1,1)]; box('wm',(w,.16,.14),tr,(X+x,Y-d_/2-.84,5.9),bev=.02); box('ws',(w+1.1,.9,.2),tr,(X+x,Y-d_/2-.9,3.35),bev=.04); sphere('wss',1,sn,None,(X+x,Y-d_/2-.9,3.5),(w*.52,.42,.24),16)
        [mesh('wc',[(X+x+q*(w/2-.05),Y-d_/2-.72,7.2),(X+x+q*(w/2-1.0),Y-d_/2-.72,7.2),(X+x+q*(w/2-.35),Y-d_/2-.72,5.3),(X+x+q*(w/2-.02),Y-d_/2-.72,3.8)],[(0,1,2,3)],cu) for q in(-1,1)]; [box('sh',(1.1,.18,4.1),worn('snsh','#2F7F86','#5A4A3A',.6,1.3),(X+x+q*(w/2+.95),Y-d_/2-.6,5.5),bev=.04) for q in(-1,1)]
    box('hd',(3.6,.4,7.9),tr,(X,Y-d_/2-.5,3.95),bev=.08); box('hd2',(2.9,.5,7.3),worn('sndr','#2F6F5A','#5A4A3A',.6,1.2),(X,Y-d_/2-.52,3.65),bev=.06); face_quad('hdw',(X,Y-d_/2-.80,5.6),1.7,1.9,'S',warm); sphere('hdk',.15,fl('#D9A84C',.25,spec=.8),None,(X+1.1,Y-d_/2-.95,3.4),seg=10); [tube('wr',[(X+.75*C_(a),Y-d_/2-.95,7.9+.0+.0*a) for a in(0,1)],.01,tr)] if 0 else None
    # roof: two slopes; the front one hangs over the bench
    e0=Y-d_/2-4.6; rz=9.4; rh=16.2; box('eb',(w_+3,.35,.5),tr,(X,e0+.1,rz-.1),bev=.04)
    n=30; V=[];F=[]
    for i in range(n+1):
        x=X-w_/2-1.6+(w_+3.2)*i/n
        for j,(y,z) in enumerate(((e0-.25,rz-.05),(e0-.5,rz+.5),(e0+.1,rz+1.3),(Y-3,13.2),(Y+.6,rh+1.),(Y+d_/2+2,10.))): V.append((x,y+(.18*S_(i*1.3) if j<2 else 0),z+.13*S_(i*.9+j)*(j>0)))
    for i in range(n): F+=[(i*6+j,(i+1)*6+j,(i+1)*6+j+1,i*6+j+1) for j in range(5)]
    F+=[tuple(range(6)),tuple(n*6+j for j in range(5,-1,-1))]; mesh('rsnw',V,F,sn); mesh('gab',[(X-w_/2,Y-d_/2,10),(X-w_/2,Y+d_/2,10),(X-w_/2,Y+.6,rh)],[(0,1,2)],lg[0]); mesh('gab',[(X+w_/2,Y-d_/2,10),(X+w_/2,Y+d_/2,10),(X+w_/2,Y+.6,rh)],[(0,1,2)],lg[0]); mesh('und',[(X-w_/2-1.5,e0,rz),(X+w_/2+1.5,e0,rz),(X+w_/2+1.5,Y-d_/2,10.2),(X-w_/2-1.5,Y-d_/2,10.2)],[(0,1,2,3)],lg[1])
    ic=N('icl'); ic.p.inputs['Base Color'].default_value=(*hx('#CFEAFA'),1); ic.set(Roughness=.08); [tube('ic',[(X-w_/2-1.2+i*.62,e0-.3,rz+.1),(X-w_/2-1.2+i*.62,e0-.3,rz-.4-1.3*r.random())],[.11,.01],ic.m) for i in range(37)]; [tube('eps',[(X+q*(w_/2+.6),e0+.5,0),(X+q*(w_/2+.6),e0+.5,rz)],.24,lg[1]) for q in(-1,-.2,.33,1)]
    box('chm',(1.9,1.9,5),slabs('chb','#8E4A38','#A85C46',.5,1.1),(X+6,Y+1,17),bev=.05); sphere('chs',1,sn,None,(X+6,Y+1,19.6),(1.2,1.2,.4),16); W['chimney']=(X+6,Y+1,19.8)
    # a clock on an iron arm, the bench, a milk churn, a sledge, fire wood
    bn=wd('#8A5A30','#B07A45'); bx_=(-15.5,9.4); [box('bcs',(7.4,.52,.18),bn,(bx_[0],bx_[1]-.55+i*.62,2.5),bev=.04) for i in range(3)]; [box('bcb',(7.4,.16,.55),bn,(bx_[0],bx_[1]+1.15,3.3+i*.75),bev=.04) for i in range(3)]; [(box('bcl',(.22,2.0,2.4),fl('#2F4A4A',.45),(bx_[0]+q*3.1,bx_[1],1.2),bev=.04),box('bcl',(.22,.22,5.1),fl('#2F4A4A',.45),(bx_[0]+q*3.1,bx_[1]+1.3,2.5),bev=.04)) for q in(-1,1)]; W['bench']=bx_
    [tube('wood',[(-22.4+(i%6)*.62+(i//6)*.31,11.2,.3+(i//6)*.54),(-22.4+(i%6)*.62+(i//6)*.31,8.8,.3+(i//6)*.54)],.29,wd('#7A5230','#A87A4C')) for i in range(20) if i%6<6-(i//6)]; revolve('chn',[(.001,0),(.8,0),(.85,2.0),(.45,2.7),(.45,3.1),(.62,3.2),(.001,3.35)],fl('#A9B4C4',.3,spec=.7),None,26).location=(-21.6,6.9,.1); sphere('chc',1,sn,None,(-21.6,6.9,3.4),(.6,.6,.2),12)
    for x in(-24.5,11.5): streetlamp(x,8.4,.86,True,-1); sphere('lps',1,sn,None,(x,8.4-2.2,12.0),(.8,.95,.25),14)
    # signal: red
    tube('sgp',[(24,-1.4,0),(24,-1.4,11)],.16,fl('#2B3442',.4)); box('sgb',(1.2,.6,2.6),fl('#1E2430',.5),(24,-1.6,9.6),bev=.1); sphere('sgr',.36,M('sigr',flat,(1.,.10,.08),.3,14.),None,(24,-1.95,10.2),seg=14); sphere('sgg',.36,fl('#1F4A36',.3),None,(24,-1.95,9.0),seg=14)
    for i,(x,y,s) in enumerate(((-33,18,1.1),(-27.5,26,1.25),(-40,28,1.35),(8,27,1.3),(15.5,21,1.0),(22,27,1.25),(30,20,1.1),(38,27,1.3),(-49,20,1.2),(48,21,1.15),(1,34,1.35),(-14,36,1.4),(56,32,1.4),(-60,34,1.4),(-30,-26,1.15),(34,-27,1.2),(52,-24,1.1),(-52,-24,1.15))): fir(x,y,snz(x,y)-.3,s,i)
    for i in range(34): x=r.uniform(-120,120); y=r.uniform(44,92); fir(x,y,snz(x,y)-.5,r.uniform(1.1,1.6),i+40)
    mt=N('snmt'); g=mt.n('NewGeometry').outputs['Position']; sp=mt.n('SeparateXYZ'); mt.l(g,sp.inputs[0]); no=mt.n('TexNoise',_Scale=.055,_Detail=9.); mt.l(g,no.inputs[0]); ad=mt.n('Math',operation='MULTIPLY_ADD'); mt.l(no.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=46.; mt.l(sp.outputs[2],ad.inputs[2]); dv=mt.n('Math',operation='DIVIDE'); mt.l(ad.outputs[0],dv.inputs[0]); dv.inputs[1].default_value=80.; mt.l(mt.ramp(dv.outputs[0],[(.38,hx('#3A4E74')),(.52,hx('#6F86AE')),(.60,hx('#E4EEFC'))]),mt.p.inputs['Base Color']); mt.set(Roughness=.9)
    field('mtn',lambda x,y:-8+70*max(0,1-abs((y-190)/75))**1.1*(.45+.55*abs(S_(x*.017+.8))**.7*(1.1+.4*S_(x*.041)))+3.5*nz2(x*.6,y*.6),-260,260,118,250,150,50,mt.m)
    W['skies']=dict(night=skydome('snn',[(0,(8,14,46)),(.6,(24,40,96)),(1,(70,96,156))],1.05,None,14,R=270,z1=170,stars=True),dawn=skydome('snd',[(0,(92,132,206)),(.55,(236,190,196)),(1,(255,222,176))],1.1,(255,226,220),17,R=270,z1=170))
    sun(W,(-.42,.40,-.62),1.5,(.60,.72,1.)); [_lamp(W,'lp%d'%i,'POINT',(x,5.9,10.6),(0,0,0),1500,(1.,.66,.30),(.5,)) for i,x in enumerate((-24.5,11.5))]; _lamp(W,'win','AREA',(X,Y-d_/2-1.6,6),(math.radians(-68),0,0),900,(1.,.64,.28),(18,4)); return _finish(W,(.26,.36,.70),.62)
def l_snow(W,m):
    if m=='storm': _pick(W,'night'); _set(W,'sun',1.1,(.62,.74,1.)); [_set(W,k,0) for k in('lp0','lp1','win')]; _bg(W,(.30,.40,.70),.62); D.materials['snwin'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.0; return
    D.materials['snwin'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.5
    d=m=='dawn'; _pick(W,'dawn' if d else 'night'); _set(W,'sun',3.4 if d else 1.5,(1.,.78,.62) if d else (.60,.72,1.)); [_set(W,k,v*(.35 if d else 1)) for k,v in(('lp0',1500),('lp1',1500),('win',900))]; _bg(W,(.66,.70,.92) if d else (.26,.36,.70),.85 if d else .62)
# ================================================================ 3. tea above the clouds
def tez(x,y):
    """terraces: a flat path at y -4..5, the hill goes up behind it and falls away in front"""
    c=3.2*S_(x*.045)+1.6*S_(x*.10+1); 
    if -4<=y<=5: return .0
    u=(y-5) if y>5 else (y+4); u+=c*min(1,abs(u)/9); n=u/5.4; k=math.floor(n); f=n-k; st=k+smooth_(.0,.24,f) if u>0 else k+smooth_(.76,1.,f); return st*2.15*(1 if u>0 else 1.)+(0 if abs(u)<60 else 0)
def teahill():
    W={}; r=random.Random(8); gr=M('teg',paint,hx('#5F8434'),hx('#8FB04A'),.95,.5); field('teg',tez,-110,110,-74,110,200,240,gr)
    pa=M('tep',paint,hx('#B0824E'),hx('#D8AE78'),.95,.6); box('tepa',(220,5.6,.12),pa,(0,.2,.02),bev=0); [sphere('tst',1,rocky('tes','#7A7468','#A39C8C','#C8C0AE',.7,.95,.7),None,(x,3.5+.4*S_(x),.1),(.8,.4,.35),10) for x in np.arange(-60,60,1.5)]
    # rows of bushes that follow the hill
    bm=[M('teb%d'%i,paint,tuple(v*.74 for v in hx(c)),hx(c),.8,.8) for i,c in enumerate(('#2F7A3E','#3F9444','#57A848'))]; C=[]
    for k in list(range(0,13))+list(range(-9,0)):
        for x in np.arange(-86,86,2.5):
            c=3.2*S_(x*.045)+1.6*S_(x*.10+1); u=(k+.62)*5.4 if k>=0 else (k+.40)*5.4; a=abs(u); y=(5 if k>=0 else -4)+u-c*min(1,a/9)
            if (k in(0,) and abs(x)<4.4) or y<-60 or (k==1 and -30<x<-15): continue
            z=tez(x,y); q=r.uniform(.9,1.1); o=sphere('teb',1,bm[r.randrange(3)],None,(x+r.uniform(-.2,.2),y,z+.55),(1.52*q,1.28*q,1.28*q),14)
            if -46<y<52 and abs(x)<62: C.append((x,y,z+.75))
    V=[[],[],[]];F=[[],[],[]]; cols=('#3A8A42','#64B84A','#A4DC5C')
    for x,y,z in C:
        near=1 if abs(y)<22 and abs(x)<34 else 0
        for _ in range(64 if near else 20):
            u,v=r.uniform(0,6.283),r.uniform(-.1,1.); s=math.sqrt(1-v*v); n_=np.array([C_(u)*s,S_(u)*s,v]); p=np.array([x,y,z-.2])+n_*np.array([1.52,1.28,1.30]); up=n_*.6+np.array([r.uniform(-.4,.4),r.uniform(-.4,.4),.75]); up/=np.linalg.norm(up); w=np.cross(up,[r.random()-.5,r.random()-.5,.1]); w/=np.linalg.norm(w)+1e-9; l=r.uniform(.34,.60)*(1 if near else 1.5); k=2 if v>.72 and r.random()<.6 else 1 if v>.3 else 0; i=len(V[k]); V[k]+=[tuple(p),tuple(p+up*l*.5+w*l*.21),tuple(p+up*l),tuple(p+up*l*.5-w*l*.21)]; F[k].append((i,i+1,i+2,i+3))
    [mesh('tel%d'%k,V[k],F[k],M('telm%d'%k,paint,tuple(v*.82 for v in hx(c)),hx(c),.6,1.),None,False) for k,c in enumerate(cols)]
    # a hut on stilts, a shade tree here and there, coloured flags
    X,Y=-22.,13.8; z=tez(X,Y); w=wd('#7A5230','#A87A4A'); box('hu',(9,6.4,6.4),worn('huw','#E8D8B0','#A8845A',.6,.9,.8),(X,Y,z+4.2),bev=.06); [tube('hup',[(X+a*4.2,Y+b*2.9,z-3),(X+a*4.2,Y+b*2.9,z+1.2)],.2,w) for a in(-1,0,1) for b in(-1,1)]; box('huv',(10.6,3.2,.25),w,(X,Y-4.4,z+1.0),bev=.04); [tube('hur',[(X-5+i*1.25,Y-5.9,z+1.),(X-5+i*1.25,Y-5.9,z+3.0)],.08,w) for i in range(9)]; tube('hur',[(X-5.1,Y-5.9,z+3.0),(X+5.1,Y-5.9,z+3.0)],.10,w)
    rm=worn('hurm','#C8553A','#8A6A5A',.60,.9,.6); mesh('huf',[(X-5.6,Y-6.6,z+7.2),(X+5.6,Y-6.6,z+7.2),(X+5.6,Y,z+10.8),(X-5.6,Y,z+10.8),(X+5.6,Y+4.2,z+7.4),(X-5.6,Y+4.2,z+7.4)],[(0,1,2,3),(3,2,4,5)],rm,None,False); [tube('hrr',[(X-5.6+i*.56,Y-6.62,z+7.25),(X-5.6+i*.56,Y,z+10.85)],.07,rm) for i in range(21)]; box('hwd',(2.4,.3,3.0),w,(X+2.3,Y-3.2,z+4.4),bev=.05); face_quad('hwq',(X+2.3,Y-3.38,z+4.4),1.9,2.5,'S',fl('#3A4A5A',.2)); box('hdr',(2.4,.3,5.2),worn('hudr','#3F7F86','#7A5A40',.6,1.2),(X-1.8,Y-3.2,z+3.7),bev=.05)
    for x,y,s,sd in((20,14.5,1.35,3),(-41,24,1.5,6),(47,30,1.6,9),(5,43,1.4,12)): treer(x,y,tez(x,y)-.2,s,sd,.15,('#3A7E3A','#579E44','#88BE50','#C8D868'),leaves=3600)
    fc=('#E2523E','#F2C23C','#F6F0E2','#3F86C4','#4FA05A'); P=[Vector((-16.5,14.4,tez(-22,13.8)+10.)).lerp(Vector((20,14.,9.5)),t)-Vector((0,0,9.*t*(1-t))) for t in np.linspace(0,1,40)]; tube('flr',[tuple(p) for p in P],.035,fl('#4A3A2E')); [mesh('flg',[tuple(p),tuple(p+Vector((.72,0,0))),tuple(p+Vector((.76,-.12+.1*S_(i),-1.0))),tuple(p+Vector((.05,-.10,-1.04)))],[(0,1,2,3)],fl(fc[i%5],.8)) for i,p in enumerate(P[1:-1])]
    [stat('basketb',(x,y,.05),(0,0,40*i),1.05) for i,(x,y) in enumerate(((11.6,3.7),(-9.6,3.6)))]
    # hills behind hills, each one paler
    for j,(y,h,c) in enumerate(((-150,46,'#4F7F86'),(-200,70,'#7F9FB4'),(-250,96,'#B0B8CC'))): m=pt(c,.94,.95); n=260; V=[];F=[]; [V.extend([(x,y,-90),(x,y+6,-52+h*(.42+.34*S_(x*.021+j*2)+.20*S_(x*.047+j)+.06*S_(x*.13)+.025*S_(x*.41+j)))]) for x in np.linspace(-330,330,n)]; F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]; mesh('tmt%d'%j,V,F,m)
    W['skies']=dict(dawn=skydome('ted',[(0,(86,140,216)),(.52,(250,196,150)),(1,(255,232,186))],1.15,(255,232,206),19,R=300,z1=180),day=skydome('tey',[(0,(66,150,232)),(1,(218,240,250))],1.1,(255,255,255),21,R=300,z1=180)); cm=N('cldm'); cm.p.inputs['Base Color'].default_value=(1,.97,.95,1); cm.p.inputs['Emission Color'].default_value=(1,.86,.80,1); cm.p.inputs['Emission Strength'].default_value=.10; cm.set(Roughness=1.)
    for i in range(230):      # the sea of clouds under the last terraces
        x=r.uniform(-190,190); y=-62-150*r.random()**1.2; q=r.uniform(7,17)*(1+(-y-60)/170); sphere('cld',1,cm.m,None,(x,y,-31+r.uniform(-2.5,2.5)),(q,q*.75,q*r.uniform(.26,.42)),18)
    sun(W,(-.66,.42,-.36),5.2,(1.,.78,.52)); return _finish(W,(.70,.76,.90),.95)
def l_tea(W,m): d=m!='day'; _pick(W,'dawn' if d else 'day'); _set(W,'sun',5.4 if d else 6.,(1.,.80,.54) if d else (1.,.94,.82)); _bg(W,(.74,.74,.86) if d else (.66,.78,.96),.92)
# ================================================================ 4. the toymaker
def robot(x,y,z,s=1.,c='#C8443A',c2='#E8B83A',rot=0.):
    e=empty('rbt'); e.location=(x,y,z); e.rotation_euler=(0,0,rot); e.scale=(s,)*3; a,b,st=fl(c,.3,spec=.6),fl(c2,.3,spec=.6),fl('#B8C0CC',.25,spec=.8); box('r',(1.1,.7,1.2),a,(0,0,1.3),e,.08); box('r',(.8,.66,.7),b,(0,0,2.3),e,.08); [box('r',(.36,.5,.7),st,(q*.3,0,.36),e,.05) for q in(-1,1)]; [tube('r',[(q*.6,0,1.7),(q*.9,0,1.1)],.12,st,e) for q in(-1,1)]; [sphere('r',.12,fl('#FFF6D8',.2,1.),e,(q*.2,-.34,2.4),seg=10) for q in(-1,1)]; tube('r',[(0,0,2.6),(0,0,3.0)],.04,st,e); sphere('r',.10,a,e,(0,0,3.05),seg=8); [box('r',(.12,.05,.12),(b,st)[i%2],(-.3+i*.2,-.37,1.4),e,.01) for i in range(4)]
def rockh(x,y,z=0,s=1.,rot=0.,c='#F4EADB',m2='#B8443C'):
    e=empty('rkh'); e.location=(x,y,z); e.rotation_euler=(0,0,rot); e.scale=(s,)*3; a,b=fl(c,.45),fl(m2,.45); w=wd('#8A4A2A','#B0683C'); [tube('rk',[(-2.4,q*.7,.9),(-1.4,q*.75,.25),(0,q*.78,.05),(1.4,q*.75,.25),(2.4,q*.7,.9)],.13,w,e) for q in(-1,1)]; sphere('rk',1,a,e,(0,0,2.6),(1.5,.72,.78),24); tube('rk',[(1.0,0,2.8),(1.6,0,3.8),(1.9,0,4.5)],[.56,.46,.40],a,e); sphere('rk',1,a,e,(2.3,0,4.45),(.72,.40,.42),20); [tube('rk',[(p*1.0,q*.42,2.2),(p*1.45,q*.72,.35)],[.26,.17],a,e) for p in(-1,1) for q in(-1,1)]; [sphere('rk',1,b,e,(1.3-.18*i,0,4.7-.42*i),(.30,.16,.34),10) for i in range(5)]; tube('rk',[(-1.4,0,3.0),(-2.1,0,2.7),(-2.3,0,1.7)],[.2,.26,.06],b,e); box('rk',(1.2,1.5,.2),b,(-.1,0,3.35),e,.1); [sphere('rk',.09,fl('#241A2E',.2),e,(2.5,q*.34,4.62),seg=8) for q in(-1,1)]
def blocks(x,y,z,seed=1,n=6,s=.8): r=random.Random(seed); [box('blk',(s,s,s),fl(r.choice(('#E2523E','#F2C23C','#3F86C4','#4FA05A','#8E5AA8')),.5),(x+(i%3-1)*s*1.12+(i//3)*s*.5,y+.06*r.random(),z+s/2+(i//3)*s),bev=.08).__setattr__('rotation_euler',(0,0,r.uniform(-.25,.25))) for i in range(n)]
def doll(x,y,z,s=1.,c='#D9568A',h='#5A3A22',rot=0.):
    e=empty('dl'); e.location=(x,y,z); e.rotation_euler=(0,0,rot); e.scale=(s,)*3; revolve('d',[(.001,0),(.62,0),(.30,1.0),(.16,1.15),(.001,1.15)],fl(c,.7),e,20); sphere('d',.40,fl('#FBF4F0',.5),e,(0,0,1.5),seg=18); sphere('d',1,fl(h,.7),e,(0,.07,1.62),(.43,.40,.36),16); [sphere('d',.05,fl('#241A2E'),e,(q*.14,-.37,1.5),seg=8) for q in(-1,1)]; [tube('d',[(q*.18,0,1.0),(q*.52,-.05,.6)],.08,fl(c,.7),e) for q in(-1,1)]
def topsp(x,y,z,s=1.,c=('#E2523E','#F2C23C')): e=empty('tps'); e.location=(x,y,z); e.rotation_euler=(.25,.1,0); e.scale=(s,)*3; [revolve('t',p,fl(k,.35),e,24) for p,k in(([(.001,0),(.5,.6),(.72,.9)],c[0]),([(.72,.9),(.6,1.1),(.12,1.25),(.10,1.7),(.001,1.7)],c[1]))]
def toyshop():
    W={}; X0,X1,Y0,Y1,H=-14,14,-13,10,13.5; r=random.Random(12); room(X0,X1,Y0,Y1,H,'#C98A5C','#6F8F86',4.2,parquet('tyf','#7E5030','#9C6A40',.9,3.2,.4),[('N',-6.4,6.4,4.4,10.8,'win','#B8443C')],trim='#5E3A22',ceil='#B08058'); w1=wd('#6A3F22','#8E5A34'); w2=wd('#A8733F','#CC965A')
    [box('bm',(X1-X0,.8,.9),w1,(0,y,H-.45),bev=.06) for y in(-8,-2,4)]; [tube('bmr',[(x,Y0,H-1.2),(x,Y1,H-1.2)],.16,w1) for x in(-9,0,9)]
    # the bench: worn wood, paint pots, brushes, shavings, half-made toys
    BX,BY=2.2,2.6; box('wb',(11,3.8,.45),worn('wbm','#B07C48','#7A4E2C',.55,1.1,.6),(BX,BY,3.95),bev=.08); [box('wb',(.6,.6,3.8),w1,(BX+a*4.9,BY+b*1.5,1.9),bev=.06) for a in(-1,1) for b in(-1,1)]; box('wb',(10,.3,.9),w1,(BX,BY-1.6,3.3),bev=.05); W['benchz']=4.18
    pc=('#E2523E','#F2C23C','#3F86C4','#4FA05A','#F6F0E2','#8E5AA8')
    for i,c in enumerate(pc): x=BX+2.6+(i%3)*.72; y=BY+.9-(i//3)*.8; revolve('pot',[(.001,0),(.28,0),(.30,.55),(.24,.55),(.001,.40)],fl('#D8DCE4',.3,spec=.6),None,18).location=(x,y,4.18); sphere('pnt',1,fl(c,.25),None,(x,y,4.66),(.25,.25,.07),14)
    revolve('mg',[(.001,0),(.36,0),(.40,1.0),(.32,1.0),(.001,.1)],pt('#5FA08F',.85,.3),None,20).location=(BX+1.7,BY-1.2,4.18); [tube('brs',[(BX+1.7,BY-1.2,4.3),(BX+1.7+.35*C_(i*1.1),BY-1.2+.3*S_(i*1.1),5.9)],.05,w2) for i in range(6)]; [sphere('brt',1,fl(pc[i],.6),None,(BX+1.7+.38*C_(i*1.1),BY-1.2+.33*S_(i*1.1),6.0),(.09,.09,.20),8) for i in range(6)]
    for i in range(26): a=r.uniform(0,6.28); x,y=BX+r.uniform(-4.6,4.6),BY+r.uniform(-1.4,1.4); tube('shv',[(x+.16*C_(t+a),y+.16*S_(t+a),4.2+.03*t) for t in np.linspace(0,5,9)],.022,w2) if abs(x-BX+.4)>1.6 else None
    robot(BX+4.6,BY-.6,4.18,.62,rot=.5); topsp(BX-3.4,BY-.5,4.18,.55); blocks(BX+3.4,BY-1.1,4.18,4,3,.42)
    tube('lmp',[(BX-2.2,BY+.4,H-1),(BX-2.2,BY+.4,10.6)],.05,fl('#2A2A32')); revolve('lms',[(1.7,0),(.5,1.2),(.3,1.3),(1.62,0)],pt('#2F6F5A',.85,.35),None,36).location=(BX-2.2,BY+.4,9.5); lb=M('tylb',flat,(1.,.84,.55),.4,9.); sphere('lmb',.42,lb,None,(BX-2.2,BY+.4,9.7),seg=16)
    stool=lambda x,y:(revolve('stl',[(.001,2.35),(1.0,2.35),(1.05,2.6),(.001,2.65)],w2,None,24).__setattr__('location',(x,y,0)),[tube('sll',[(x+.6*C_(a),y+.6*S_(a),2.4),(x+.95*C_(a),y+.95*S_(a),0)],.12,w1) for a in(.8,2.4,3.9,5.5)]); stool(1.7,5.8); W['stool']=(1.7,5.8)
    # shelves full of toys on three walls
    def toy(x,y,z,i,rot=0.):
        k=i%11; q=r.random()
        if k==0: robot(x,y,z,.62,pc[i%4],pc[(i+2)%5],rot)
        elif k==1: doll(x,y,z,.95,pc[(i*3)%6],('#5A3A22','#2A2230','#C8843A')[i%3],rot)
        elif k==2: blocks(x,y,z,i,3,.5)
        elif k==3: stat('teddy',(x,y,z+.72),(0,0,math.degrees(rot)),.85)
        elif k==4: topsp(x,y,z,.85,(pc[i%6],pc[(i+1)%6]))
        elif k==5: sphere('bl',.62,fl(pc[(i+3)%6],.35),None,(x,y,z+.62),seg=22); tube('blr',[(x+.63*C_(a),y+.63*S_(a),z+.62) for a in np.linspace(0,6.2,20)],.05,fl('#F6F0E2'),None,True)
        elif k==6: rockh(x,y,z,.36,rot+(-.3 if q<.5 else 2.8),('#F4EADB','#8A5A3A')[i%2],pc[i%6])
        elif k==7: robot(x,y,z,.55,'#3F86C4','#D8DCE4',rot)
        elif k==8: [doll(x+q_*.62,y,z,.62-.12*abs(q_),pc[(i+j)%6],'#2A2230',rot) for j,q_ in enumerate((-1,0,1))]
        elif k==9: box('dr',(1.1,1.0,.8),fl('#E2523E',.5),(x,y,z+.42),bev=.04); [tube('drz',[(x-.55+j*.22,y-.53,z+.05),(x-.44+j*.22,y-.53,z+.80)],.025,fl('#F6F0E2')) for j in range(5)]; sphere('drt',1,fl('#F6F0E2',.6),None,(x,y,z+.86),(.56,.50,.06),14)
        else: [(revolve('cw',[(.001,-.08),(.26,-.08),(.26,.08),(.001,.08)],fl('#F2C23C',.4),None,16).__setattr__('rotation_euler',(math.pi/2,0,0)),) and None for _ in()]; box('cr',(1.3,.6,.4),fl(pc[i%6],.35),(x,y,z+.42),bev=.12); box('cr',(.7,.56,.36),fl('#DCEFF6',.2),(x-.05,y,z+.76),bev=.12); [sphere('cw',1,fl('#241A2E',.5),None,(x+a*.4,y-.32,z+.24),(.24,.08,.24),14) for a in(-1,1)]
    i=0
    for z in(2.0,4.7,7.4,10.1):
        box('sh',(12.6,1.5,.2),w1,(7.4,9.2,z-.1),bev=.04)
        for x in np.arange(1.9,13.4,1.5): toy(x,9.1,z,i,r.uniform(-.3,.3)); i+=1
    for z in(2.0,4.7,7.4,10.1):
        box('sh',(1.5,13,.2),w1,(13.2,1.,z-.1),bev=.04)
        for y in np.arange(-4.6,7.2,1.6): toy(13.1,y,z,i,-math.pi/2); i+=1
    [box('shp',(.24,1.5,11),w1,(x,9.2,5.5),bev=.04) for x in(1.1,13.8)]; rockh(-10.4,-5.0,0,1.15,.5); blocks(-7.4,-9.6,0,9,6,1.0); stat('train',(9.6,-7.4,.1),(0,0,160),1.) 
    # under the roof: aeroplanes, a moon, puppets on strings
    for j,(x,y,z,a,c) in enumerate(((-4.6,-3.2,9.8,.6,'#E2523E'),(5.4,-5.0,10.2,2.4,'#3F86C4'),(-10.2,2.4,10.,-.7,'#F2C23C'))):
        e=empty('ap'); e.location=(x,y,z); e.rotation_euler=(.12,-.1,a); m,m2=fl(c,.4),fl('#F6F0E2',.5); tube('ap',[(-1.6,0,.1),(0,0,0),(1.2,0,0)],[.12,.36,.30],m,e); box('ap',(.8,4.2,.10),m2,(.3,0,-.18),e,.04); box('ap',(.8,3.8,.10),m2,(.3,0,.75),e,.04); [tube('ap',[(.3,q*1.4,-.18),(.3,q*1.4,.75)],.03,w1,e) for q in(-1,1)]; box('ap',(.5,1.5,.08),m2,(-1.5,0,.15),e,.03); box('ap',(.5,.08,.7),m,(-1.5,0,.5),e,.03); box('ap',(.06,1.5,.18),w2,(1.3,0,0),e,.03); tube('aps',[(x,y,z+.8),(x,y,H)],.015,fl('#2A2A32'))
    for j,x in enumerate((-12.4,-10.8)): doll(x,8.7,6.6,1.3,pc[j+1],('#2A2230','#C8843A')[j]); [tube('pps',[(x+q*.5,8.7,7.4),(x+q*.3,8.8,10.6)],.015,fl('#2A2A32')) for q in(-1,1)]; box('ppb',(1.2,.12,.12),w1,(x,8.8,10.6),bev=.02)
    # stove in the corner, clock with birds, the round rug
    ir=fl('#2B2F3A',.45); revolve('stv',[(.001,0),(1.5,0),(1.6,.3),(1.4,.5),(1.5,3.4),(1.2,3.9),(.001,4.0)],ir,None,30).location=(-11.6,-1.6,0); tube('stp',[(-11.6,-1.6,3.8),(-11.6,-1.6,H)],.42,ir); face_quad('stw',(-10.08,-1.6,2.0),1.3,1.1,'E',M('tystv',flat,(1.,.42,.10),.4,9.)); rug(-1,-5.4,11,6.6,'#2F6F7A','#F2DDB0','#C8683A'); clock_S(W,Vector((-1.2,9.9,10.6)),.95)
    W['skies']=dict(lamp=outside('sk_ty1',town_img(True,((30,34,86),(200,110,110)),27),1.),day=outside('sk_ty2',town_img(False,((120,170,226),(255,220,180)),27),1.25))
    _lamp(W,'sun','SUN',(0,0,30),Vector((.30,-.72,-.50)).to_track_quat('-Z','Y').to_euler(),0,(1,.80,.56)); _lamp(W,'bl','POINT',(BX-2.2,BY+.2,8.9),(0,0,0),1500,(1,.74,.42),(.7,)); _lamp(W,'fire','POINT',(-9.4,-1.6,2.4),(0,0,0),420,(1,.46,.16),(.6,)); _lamp(W,'fill','AREA',(0,-4,12.4),(0,0,0),760,(1,.80,.60),(20,14)); _lamp(W,'win','AREA',(-6.4,9.4,7.6),(math.radians(90),0,0),260,(.70,.62,1.),(6,6)); return _finish(W,(.62,.50,.62),.34)
def l_toy(W,m):
    d=m=='day'; _pick(W,'day' if d else 'lamp'); _set(W,'sun',5.5 if d else 0); _set(W,'fill',1100 if d else 760); _set(W,'win',700 if d else 260,(1.,.95,.88) if d else (.70,.62,1.)); _set(W,'bl',900 if d else 1500)
# ================================================================ 5. home: two armchairs and a fire
def armch(x,y,rot=0,c='#2F6F6A',c2='#F0C878',s=1.):
    """a wing chair; rot 0: the sitter looks to -y; the seat is 2.5 high"""
    e=empty('ac'); e.location=(x,y,0); e.rotation_euler=(0,0,rot); m=pt(c,.82,.92); w=wd('#5A3420','#7E4E30'); box('a',(3.9,3.5,1.35),m,(0,0,1.15),e,.28); box('a',(2.7,3.0,.8),pt(c,.94,.92),(0,-.25,2.15),e,.28); b=box('a',(3.7,1.0,5.2),m,(0,1.55,3.5),e,.42); b.rotation_euler=(-.10,0,0); [box('a',(.95,3.4,1.5),m,(q*1.6,-.05,2.75),e,.40) for q in(-1,1)]; [box('a',(.62,1.6,2.3),m,(q*1.62,1.05,4.55),e,.28) for q in(-1,1)]; [tube('a',[(q*1.6,p*1.4,.6),(q*1.65,p*1.5,0)],[.20,.12],w,e) for q in(-1,1) for p in(-1,1)]; [sphere('ab',.09,fl('#C99A4A',.3,spec=.6),e,(q*.7,1.02,4.2+z),seg=8) for q in(-1,0,1) for z in(0,1.1)]
    p=box('ap',(1.9,.6,1.6),pt(c2,.86,.9),(.2,.72,3.2),e,.26); p.rotation_euler=(-.25,.1,0); return e
def famphoto(k):
    """photographs on the wall: he and Grandpa, years ago"""
    im=PI.new('RGB',(520,420),((190,214,226),(236,208,160),(204,222,184))[k]); d=ImageDraw.Draw(im); ink=(40,22,84); d.rectangle((0,300,520,420),fill=((150,178,120),(196,150,104),(140,170,110))[k])
    def who(x,y,r,c,old): d.rounded_rectangle((x-r*.95,y+r*.7,x+r*.95,440),int(r*.5),fill=c,outline=ink,width=7); d.ellipse((x-r,y-r,x+r,y+r),fill=(253,250,254),outline=ink,width=7); [d.ellipse((x+q*r*.36-7,y-14,x+q*r*.36+7,y+10),fill=ink) for q in(-1,1)]; d.arc((x-r*.36,y,x+r*.36,y+r*.5),20,160,fill=ink,width=6); (d.chord((x-r*.62,y+r*.06,x+r*.62,y+r*1.06),20,160,fill=(222,222,230),outline=ink),d.pieslice((x-r*1.12,y-r*1.12,x+r*1.12,y+r*.2),190,350,fill=(122,92,70),outline=ink)) if old else None
    who(330,170,92,(176,120,72),1); who((170,190,170)[k],(262,240,250)[k],66,(24,92,232),0); return im
def study():
    W={}; X0,X1,Y0,Y1,H=-14,14,-13,10,13.; r=random.Random(9); room(X0,X1,Y0,Y1,H,'#3F6E70','#EADFC6',4.4,parquet('stf','#8A5632','#A87044',.8,3.4,.32),[('N',4.6,5.6,4.0,10.6,'win','#D98A3C')],trim='#EFE4CC',ceil='#EFE6D4'); w1=wd('#5E3820','#80502E'); w2=wd('#8A5A30','#B07A45')
    # fireplace on the right
    st=slabs('fps','#9A8E80','#B4A898',.9,1.7); fx,fy=13.2,1.2; box('fp',(1.8,1.6,6.2),st,(fx,fy-2.9,3.1),bev=.08); box('fp',(1.8,1.6,6.2),st,(fx,fy+2.9,3.1),bev=.08); box('fp',(1.8,7.4,1.5),st,(fx,fy,5.6),bev=.08); box('fpi',(.4,4.4,5),fl('#1E1820',.9),(13.9,fy,2.4),bev=0); box('fpm',(2.4,8.4,.4),w1,(fx-.1,fy,6.6),bev=.08); box('fpc',(1.4,5.2,H-6.8),st,(fx+.3,fy,(H+6.8)/2),bev=.05); box('fph',(3.2,7.0,.2),st,(12.2,fy,.1),bev=.05); [tube('fpl',[(12.9,fy-1.4+i*.3,.55+.34*(i%2)),(13.2,fy+1.2-i*.2,.60+.34*(i%2))],.26,wd('#4A2E1C','#70482C')) for i in range(4)]; W['fire']=(12.9,fy-.1,.7)
    for i,(y,h) in enumerate(((-2.8,1.5),(-1.9,1.1),(2.9,1.6))): tube('cnd',[(12.9,fy+y,6.8),(12.9,fy+y,6.8+h)],.17,fl('#F6EFE0',.6)); sphere('cnf',1,M('stcf',flat,(1.,.70,.30),.3,10.),None,(12.9,fy+y,7.05+h),(.09,.09,.2),8)
    [frame(12.45,fy+y,8.6,w,h,famphoto(k),'W','#8A5A30') for y,w,h,k in((-1.3,2.0,1.7,0),(1.3,2.0,1.7,1))]
    # chess between two chairs
    revolve('cht',[(.001,3.3),(2.05,3.3),(2.15,3.42),(2.15,3.56),(.001,3.6)],w2,None,44).location=(0,1.4,0); revolve('chl',[(.001,0),(1.2,0),(1.1,.25),(.32,.6),(.26,1.6),(.40,2.2),(.28,2.9),(.9,3.3),(.001,3.3)],w1,None,28).location=(0,1.4,0); W['table']=(0,1.4,3.6); armch(-4.2,1.4,math.pi/2,'#2E5F8A','#F0C878'); armch(4.2,1.4,-math.pi/2,'#A8443A','#F0C878')
    rug(0,1.0,15,10,'#8E2F34','#EBD3A0','#2F4F6A'); bookcase(-9.6,9.2,6.8,10.2,5,17,w1,1.5); bookcase(11.4,9.2,4.4,10.2,5,23,w1,1.5)
    # a tall clock, a lamp, a radio, a plant, slippers by the hearth
    cx=-4.2; box('gc',(1.9,1.2,8.2),w1,(cx,9.3,4.1),bev=.1); box('gc',(2.3,1.4,2.5),w1,(cx,9.25,9.3),bev=.12); mesh('gct',[(cx-1.2,8.6,10.5),(cx+1.2,8.6,10.5),(cx,8.6,11.6),(cx-1.2,9.9,10.5),(cx+1.2,9.9,10.5),(cx,9.9,11.6)],[(0,1,2),(1,4,5,2),(0,2,5,3)],w1,None,False); clock_S(W,Vector((cx,8.48,9.3)),.80); face_quad('gcd',(cx,8.66,4.8),1.1,4.2,'S',fl('#2A1E22',.2)); tube('gcp',[(cx,8.6,6.6),(cx+.12,8.6,3.8)],.035,fl('#D9A84C',.25,spec=.8)); sphere('gcb',1,fl('#D9A84C',.2,spec=.9),None,(cx+.12,8.58,3.6),(.34,.08,.34),20)
    lampst(-8.4,4.2,8.4,'#F2D39A',True); table(8.2,8.8,2.6,2.0,3.2,w2,name='rdt'); box('rad',(1.9,1.0,1.3),wd('#7A4424','#9C5E34'),(8.2,8.8,3.85),bev=.2); face_quad('rdq',(7.85,8.28,3.9),.9,.8,'S',pt('#D8C08A')); sphere('rdk',.14,fl('#E8DCC0'),None,(8.75,8.28,3.9),seg=10); pot(-12.5,5.2,0,1.2,6,'#C8683A','big'); [sphere('slp',1,pt('#7A8F5A',.85,.95),None,(9.6+i*.75,-1.9,.24),(.34,.66,.26),16) for i in(0,1)]
    [frame(-13.95,y,z,w,h,im,'E','#8A5A30') for y,z,w,h,im in((.6,8.4,2.4,1.9,famphoto(2)),(4.0,8.7,2.2,1.8,art(1)))]; box('bm',(28,.6,.7),w1,(0,-3,H-.35),bev=.05); box('bm',(28,.6,.7),w1,(0,4.4,H-.35),bev=.05)
    W['skies']=dict(lamp=outside('sk_st1',town_img(True,((14,18,52),(48,44,96)),33),.9),day=outside('sk_st2',town_img(False,seed=33),1.25))
    _lamp(W,'sun','SUN',(0,0,30),Vector((-.35,-.62,-.55)).to_track_quat('-Z','Y').to_euler(),0,(1,.82,.6)); _lamp(W,'fire','POINT',(11.0,fy,2.2),(0,0,0),1100,(1,.48,.18),(1.,)); _lamp(W,'stand','POINT',(-8.4,3.6,7.0),(0,0,0),1000,(1,.72,.40),(.6,)); _lamp(W,'fill','AREA',(0,-4,12.4),(0,0,0),520,(1,.80,.62),(20,14)); _lamp(W,'win','AREA',(4.6,9.4,7.4),(math.pi/2,0,0),200,(.55,.64,1.),(5,6)); return _finish(W,(.42,.44,.70),.30)
def l_study(W,m):
    if m=='cold': _pick(W,'lamp'); _set(W,'sun',0); _set(W,'fill',330,(.74,.80,1.)); _set(W,'fire',0); _set(W,'stand',560); _bg(W,(.34,.40,.70),.30); return
    if m=='dull': _pick(W,'day'); _set(W,'sun',1.1); _set(W,'fill',560,(.80,.87,1.)); _set(W,'fire',0); _set(W,'stand',0); _bg(W,(.62,.70,.86),.34); return      # a grey morning
    _set(W,'fill',520,(1,.80,.62)); _bg(W,(.42,.44,.70),.30); d=m=='day'; _pick(W,'day' if d else 'lamp'); _set(W,'sun',6 if d else 0); _set(W,'fill',1100 if d else 520); _set(W,'fire',300 if d else 1100); _set(W,'stand',0 if d else 1000)
_add('dune',dune,l_dune,-.05,1); _add('snowstop',snowstop,l_snow,-.05,1); _add('teahill',teahill,l_tea,-.05,1); _add('toyshop',toyshop,l_toy); _add('study',study,l_study)
