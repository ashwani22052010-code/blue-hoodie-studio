"""Every shot of episode 1. beat(line, [(weight, shot)...], pre, post): the line is spoken across its shots."""
import bpy,os,sys,math,json; from mathutils import Vector,Matrix; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/../engine']
from script import L as LINES
WHO={l['id']:l['who'] for l in LINES}; TX={l['id']:l['tx'] for l in LINES}; FPS=24
def dur(i):
    f=f'{HERE}/audio/{i}.wav'
    if os.path.exists(f): import soundfile as sf; return sf.info(f).duration
    return len(TX[i])/13.5+.2
Q=lambda x: round(x*FPS)/FPS
START=927/24+2.29   # the demo (up to its title card) opens the film
SHOTS=[];V={};MARK={}; T=[START]
def beat(line,shots,pre=.16,post=.40,d=None,mark=None):
    t0=T[0]; 
    if line: V[line]=Q(t0+pre); L=pre+dur(line)+post
    else: L=d
    L=max(L,.5*len(shots)); w=sum(x[0] for x in shots); t=t0
    if mark: MARK[mark]=t0
    for i,(k,s) in enumerate(shots):
        t1=Q(t0+L) if i==len(shots)-1 else Q(t+L*k/w); s=dict(s); s['t0']=Q(t); s['t1']=t1; s['cast']={a:dict(b) for a,b in s['cast'].items()}
        if line and WHO[line] in('h','f','k','m'):
            for n in dict(h=('hero','fut'),f=('fut',),k=('kab','kabc','kab2'),m=('mom',))[WHO[line]]:
                if n in s['cast'] and not (WHO[line]=='h' and n=='fut' and 'hero' in s['cast']): s['cast'][n].setdefault('say',line)
        s['i']=len(SHOTS); s['line']=line; SHOTS.append(s); t=t1
    T[0]=t
def yaw(a,b): return math.atan2(b[0]-a[0],-(b[1]-a[1]))
def P(at,rot=0,f='neutral',g=None,b='stand',k=(),**kw):
    r=dict(at=at,rot=rot if not isinstance(rot,tuple) else yaw(at,rot),f=f,b=b,k=list(k)); 
    if g: r['g']=g
    r.update(kw); return r
def X(st,cam,cast,mood='day',**kw): return dict(set=st,cam=cam,cast=cast,mood=mood,**kw)
PAP=dict(trust=(None,[('Us par',"r",150),('bharosa mat',"r",150),('karna.',"r",150)]),signs=(None,[('1. Neeli cycle',"r",112),('2. Toota chashma',"r",112),('3. Laal gubbara',"r",112),('',"b",50),('Teeno dikhein to',"b",96),('aankhein band',"b",96),('kar lena.',"b",96)]),
 s1=(None,[('1. Neeli cycle',"r",118)]),s2=(None,[('1. Neeli cycle',"b",118),('2. Toota chashma',"r",98)]),s3=(None,[('1. Neeli cycle',"b",118),('2. Toota chashma',"b",98),('3. Laal gubbara',"r",114)]),s4=(None,[('1. Neeli cycle',"b",112),('2. Toota chashma',"b",108),('3. Laal gubbara',"b",108),('',"b",40),('Teeno dikhein to',"r",106),('aankhein band',"r",106),('kar lena.',"r",106)]),
 nice=(None,[('',"b",120),('Achhi',"r",190),('koshish.',"r",190)]),turn=(None,[('',"b",60),('Ab',"r",190),('tumhari',"r",190),('baari.',"r",190)]),first=('15 / 07',[('Theek 10:15 baje,',"b",108),('khidki se door',"b",108),('hat jaana.',"b",108)]),wr=('15 / 07',[('Theek 10:15 baje,',"r",108),('khidki se door',"r",108),('hat jaana.',"r",108)]))
# ============================================================= B. corridor
A=(-1.75,-8.); Z=(1.75,-8.); hA=yaw(A,Z); hZ=yaw(Z,A)
run=lambda x,y0,y1,f,**k: dict(at=(x,y0),to=(x,y1),rot=None,mv='run',f=f,b='stand',k=[],**k)
def two(cam,h,z,mood='dim',**k): return X('cor',cam,dict(hero=P(A,hA,**h),fut=P(Z,hZ,**z)),mood,**k)
beat('b01',[(1.0,X('cor',('abs',(-3.6,-24,4.2),(-3.4,-23.4,4.4),(.6,0,5.6),(.4,-4,5.4),26),dict(fut=run(1.5,12,-13,'resolve'),hero=run(-1.4,16,-9,'scared')),'dim')),
 (.8,X('cor',('abs',(5.6,-2,2.2),(5.6,-3,2.4),(-1.,-6,5.),(-1.5,-15,5.2),30,dict(e='l')),dict(fut=run(-.6,6,-14,'resolve'),hero=run(-3.2,9,-11,'terror')),'dim')),
 (.8,X('cor',('abs',(0,-22,6.6),(0,-22,6.6),(0,-6,5.8),(0,-6,6.2),44),dict(fut=run(1.3,3,-15,'resolve'),hero=run(-1.4,7,-11,'terror')),'dim'))],pre=.35)
beat('b02',[(1,two(('hero',28,5.2,-.2,42,dict(push=.1)),dict(f='scared',g='knees',pant=1,k=[(.12,.35,'g:rest'),(.3,.25,'g:stop')]),dict(f='tired',pant=1)))],post=.3)
beat('b03',[(1.1,two(('fut',-24,4.9,-.1,46,dict(push=.12)),dict(f='scared'),dict(f='tired',g='wound',pant=1,k=[(.25,.3,'g:chest f:resolve')]))),(.6,two(('hero',14,3.9,.05,52,dict(push=.14)),dict(f='worried',k=[(.1,.14,'f:shock','b')]),dict(f='tired')))],post=.25)
beat('b04',[(.75,two(('fut',-40,3.0,.15,60,dict(orbit=14)),dict(f='shock'),dict(f='tired',g='wound'),hd=1)),(.75,X('cor',('fut',12,3.6,-2.2,56,dict(tz=-2.4)),dict(fut=P(Z,hZ,f='tired',g='wound')),'dim')),(1.1,X('cor',('abs',(0,-16.2,7.4),(0,-15.4,7.4),(0,-8,7.0),(0,-8,7.0),38),dict(hero=P(A,hA,f='shock',k=[(.3,.4,dict(cp=.12))]),fut=P(Z,hZ,f='tired',g='wound')),'dim'))])
beat('b05',[(1,two(('hero',22,4.4,0,46),dict(f='confused',g='shrug',k=[(.0,.2,dict(ms=.4,mo=.1)),(.6,.3,'g:rest f:worried')]),dict(f='tired')))],post=.12)
beat('b06',[(.9,two(('fut',-30,4.6,0,46,dict(push=.1)),dict(f='confused'),dict(f='resolve',k=[(.1,.25,'g:point')]))),(.9,two(('hero',30,5.0,-.6,42),dict(f='confused',k=[(.35,.4,'g:pocket f:worried')]),dict(f='resolve',g='point')))])
def coins(T,s,u,q,t): T.P.put(T.P.coins,Vector((A[0]+.0,A[1],0))+Vector((1.42,-.02,5.02)),(0,0,1.57),.62)
beat('b07',[(.9,two(('hero',18,4.4,-.9,44,dict(tz=-1.1)),dict(f='worried',g='pocket',p=dict(hp=.3,gy=-.8),k=[(.55,.3,dict(aR=(.30,-1.5,5.0),dR=(-.5,-.8,-.05),kR='flat'),'b')]),dict(f='tired'))),
 (1.2,X('cor',('abs',(-1.9,-7.9,7.4),(-1.8,-7.9,7.1),(-.55,-8.02,4.85),(-.55,-8.02,4.85),46,dict(fs=2.4)),dict(),'dim',props=[lambda T,s,u,q,t: palm(T)])),(.6,two(('hero',-10,3.7,.05,54,dict(push=.12)),dict(f='worried',k=[(.1,.14,'f:shock','b')]),dict(f='tired'),hd=1))])
def wt(cam,y,h,z_,**k): return X('cor',cam,dict(hero=dict(at=(-1.5,y),v=(0,-3.5),rot=None,mv='walk',b='stand',k=[],**h),fut=dict(at=(1.5,y),v=(0,-3.5),rot=None,mv='walk',b='stand',k=[],**z_)),'dim',**k)
beat('b08',[(1,wt(('fut',-26,4.4,.1,46),22,dict(f='shock',p=dict(ht=.6)),dict(f='resolve',p=dict(ht=-.55))))])
beat('b09',[(1.2,wt(('fut',24,3.7,.1,54),11,dict(f='worried',p=dict(ht=.6)),dict(f='sad',p=dict(ht=-.25,gy=-.3)))),(1.3,two(('hero',34,6.4,.2,38,dict(at2='fut',mix=.45,push=.10)),dict(f='worried',k=[(.55,.2,'f:shock')]),dict(f='sad',g='chest')))],pre=.2,post=.4)
KS=(1.,3.4)
beat('b10',[(1.,X('cls',('kab',16,5.2,-.1,44,dict(push=.10)),dict(kab=P(KS,-.3,f='laugh',g='desk',b='sit',k=[(.5,.3,'f:grin g:wave')]),dev=P((9.2,3.4),-.4,f='happy',g='desk',b='sit')),'day',grade='memory')),(1.,X('cls',('abs',(-3,-1.2,7.2),(-3,-.6,7.1),(-3,9,6.7),(-3,9,6.8),36),dict(hero=P((-4.3,8.6),.25,f='laugh',k=[(.2,.3,'g:up')]),kab=P((-1.7,8.6),-.25,f='grin',g='up',k=[(.5,.3,'g:hips f:laugh')])),'day',grade='memory')),(.7,two(('hero',12,3.8,.05,54,dict(push=.12)),dict(f='sad'),dict(f='sad'),hd=1))])
beat('b11',[(1,two(('hero',20,4.2,-.1,46,dict(push=.10)),dict(f='angry',g='fists',loud=1.,p=dict(cp=.12),k=[(.15,.2,'g:grab')]),dict(f='sad')))],post=.1)
beat('b12',[(1.,two(('fut',-28,4.6,0,46,dict(push=.12)),dict(f='angry'),dict(f='sad',g='wound',p=dict(hp=.16)))),(1.,two(('fut',-10,3.4,.15,58,dict(push=.15)),dict(f='sad'),dict(f='cry',p=dict(hp=.12,gy=-.6)),hd=1))],post=.35)
beat('b13',[(1.,two(('fut',-60,3.8,-1.3,50,dict(tz=-1.6)),dict(f='sad'),dict(f='sad',g='wound',shake=1.5))),(1.1,two(('hero',16,4.0,0,50,dict(push=.12)),dict(f='sad',k=[(.55,.3,'f:worried')]),dict(f='sad')))])
beat('b14',[(1.,two(('hero',26,4.8,-.2,44),dict(f='confused',k=[(.25,.3,'g:shrug'),(.7,.3,'g:rest')]),dict(f='sad')))],post=.15)
beat('b15',[(1,two(('fut',-20,4.0,.05,50,dict(push=.10)),dict(f='confused'),dict(f='sad',k=[(.0,.2,'f:confused','b')])))],post=.45)
beat('b16',[(1.1,X('cor',('abs',(0,-18,7),(0,-16.4,7.1),(0,-8,6.8),(0,-8,6.8),36,dict(e='l')),dict(hero=P(A,hA,f='confused'),fut=P(Z,hZ,f='confused')),'dim')),(.6,two(('hero',8,3.3,.1,62,dict(push=.10)),dict(f='worried',k=[(.3,.2,'f:scared')]),dict(f='confused'),hd=1))],post=.25)
beat('b17',[(1,two(('fut',-8,3.2,.1,62,dict(push=.14)),dict(f='scared'),dict(f='scared',shake=1),hd=1))],pre=.05,post=.35)
beat('b18',[(.9,two(('hero',24,4.7,-.4,44,dict(push=.08,tz=-.8)),dict(f='scared',g='hold',shake=1,k=[(0,.01,dict(cp=.05))]),dict(f='scared'),letter=dict(by='hero',tx='trust',dz=-.5,ink=(5,1)))),(1.2,X('cor',('pov','hero',dict(d=(3.1,2.7),u=.35)),dict(hero=P(A,hA,f='scared',g='hold',shake=1)),'dim',letter=dict(by='hero',tx='trust',ink=(.35,1.1))))],post=.05)
beat('b19',[(1.2,X('cor',('pov','hero',dict(d=(2.75,2.4),u=.42,e='l')),dict(hero=P(A,hA,f='scared',g='hold',shake=1)),'dim',letter=dict(by='hero',tx='trust',ink=(-.45,1.1)))),(.7,two(('hero',4,3.2,.1,62,dict(push=.12)),dict(f='terror',p=dict(gy=-.5),k=[(.5,.2,dict(gy=.1))]),dict(f='neutral'),hd=1))],post=.2)
beat('b20',[(.9,X('cor',('hero',118,3.3,.6,34,dict(tz=-.1,push=.05)),dict(hero=P(A,hA,f='terror',g='hold',k=[(.2,.3,'g:rest')])),'dim')),(1.1,X('cor',('abs',(0,-30,7.5),(0,-27,7.2),(0,0,5.6),(0,0,5.6),26,dict(e='l')),dict(hero=P((0,-8),0,f='terror',k=[(.3,.4,dict(ht=.9)),(.65,.4,dict(ht=-.9))])),'dim'))],post=.6)
# ============================================================= C. back in class with Kabir
H=(-4.4,8.8); K=(-.9,8.8); cH=yaw(H,K); cK=yaw(K,H)
def cl(cam,h,k,**kw): return X('cls',cam,dict(hero=P(H,cH,**h),kab=P(K,cK,**k)),'day',**kw)
beat('c01',[(1.,X('cls',('kab',24,5.6,-.2,42,dict(push=.10)),dict(kab=dict(at=(4.4,9.6),to=(-.9,8.8),rot=None,mv='walk',f='grin',ease='o',k=[]),hero=P(H,cH,f='scared')),'day')),(.9,cl(('hero',20,4.2,0,48),dict(f='terror',k=[(.0,.3,'f:shock'),(.5,.3,'f:worried')],p=dict(ht=0)),dict(f='grin',g='wave')))],pre=.2)
beat('c02',[(1.1,cl(('kab',-20,4.4,0,48,dict(push=.10)),dict(f='worried'),dict(f='laugh',g='hips',k=[(.5,.3,'f:happy')]))),(.9,cl(('hero',18,3.9,.05,52,dict(push=.12)),dict(f='worried',k=[(.35,.5,'f:tender')]),dict(f='happy'))),(.8,cl(('abs',(-2.6,-.4,7.2),(-2.6,.4,7.1),(-2.6,8.8,6.9),(-2.6,8.8,7.),36),dict(f='tender'),dict(f='happy',g='pat')))])
beat('c03',[(1,cl(('hero',26,4.4,-.1,46,dict(push=.10)),dict(f='worried',k=[(.2,.3,'g:plead')]),dict(f='confused')))])
beat('c04',[(1.1,cl(('kab',-26,4.7,-.1,44),dict(f='worried'),dict(f='grin',loud=.95,k=[(.12,.2,'g:up'),(.38,.3,'g:hips f:smug'),(.62,.25,'g:point')]))),(.7,cl(('kab',-12,3.9,0,52,dict(push=.1)),dict(f='worried'),dict(f='happy',g='pointup')))],post=.1)
beat('c05',[(1.,cl(('hero',12,3.5,.1,58,dict(push=.16)),dict(f='worried',k=[(.3,.25,'f:scared')]),dict(f='happy'),hd=1))],post=.35)
beat('c06',[(1,cl(('hero',28,4.6,-.1,46),dict(f='sad',g='grab',p=dict(cp=.12)),dict(f='confused')))])
beat('c07',[(1,cl(('kab',-22,4.3,0,48,dict(push=.08)),dict(f='sad'),dict(f='confused',k=[(.1,.25,'f:grin g:shrug'),(.65,.2,'f:laugh g:hips')])))])
beat('c08',[(1.,cl(('hero',14,3.8,.05,52,dict(push=.10)),dict(f='think',k=[(.45,.3,'f:sad g:pocket')]),dict(f='happy'))),(1.,cl(('hero',-152,4.4,.6,36,dict(at2='kab',mix=.45)),dict(f='sad'),dict(f='happy',k=[(.3,.3,'g:wave f:laugh')])))])
beat('c09',[(1.1,X('cls',('abs',(-3.4,.4,7.2),(-3.4,-.8,7.4),(-4.2,8.8,6.4),(-4.0,8.8,6.5),34,dict(e='l')),dict(hero=P(H,0,f='sad',p=dict(hp=.22))),'day')),(1.,cl(('hero',10,3.3,.1,60,dict(push=.14)),dict(f='sad',p=dict(hp=.1)),dict(f='neutral'),hd=1))],post=.5)
# ------------------------------------------------------------- how it began
LH=(6.2,11.2); LK=(3.2,10.2)
def lil(cam,h,k=None,**kw):
    c=dict(hero=P(LH,-.45,sc=.74,b='fallen',**h)); 
    if k is not None: c['kab']=dict(P(LK,yaw(LK,LH),sc=.74),**k)
    return X('cls',cam,c,'day',grade='memory',**kw)
beat('m01',[(1.2,lil(('abs',(-2.2,-1.4,7.0),(-1.0,-.2,6.4),(5.6,11,2.6),(5.8,11,2.6),32,dict(e='l',fs=7.)),dict(f='sad',p=dict(hp=.25)))),(1.,lil(('hero',14,4.2,.3,46,dict(push=.10,tz=-.1)),dict(f='sad',p=dict(hp=.15,gy=-.5))))],pre=.4)
beat('m02',[(1.,lil(('abs',(4.9,.2,5.4),(4.8,.8,5.2),(4.8,10.8,4.0),(4.7,10.8,4.1),32,dict(fs=6.)),dict(f='shock',p=dict(ht=-.6,hp=-.2)),dict(f='grin',say='m02',k=[(.35,.3,'g:grab'),(.0,.2,'g:wave')]))),(.8,lil(('kab',-32,4.0,-.1,46,dict(push=.08,tz=-.2)),dict(f='shock'),dict(f='grin',say='m02',k=[(0,.01,'g:grab')])))],post=.1)
beat('m03',[(.9,lil(('hero',16,3.6,.2,52,dict(push=.12,tz=0.)),dict(f='shock',k=[(.35,.5,'f:happy')],p=dict(ht=-.3,hp=-.15)))),(1.1,X('cls',('abs',(-3,-1.2,7.2),(-3,-.6,7.1),(-3,9,6.7),(-3,9,6.8),36),dict(hero=P((-4.3,8.6),.25,f='grin',g='pat',k=[(.4,.3,'f:laugh')]),kab=P((-1.7,8.6),-.25,f='laugh',k=[(.3,.3,'g:up')])),'day',grade='memory'))],post=.6)
# ============================================================= D. night
BD=(1.75,1.2); bR=-1.57+.25; MM=(-3.2,-1.6)
def bd(cam,h,mood='lamp',m=None,**kw):
    c=dict(hero=P(BD,bR,b='bed',**h)); 
    if m: c['mom']=P(MM,yaw(MM,BD),**m)
    return X('bed',cam,c,mood,**kw)
beat('d01',[(1.2,bd(('abs',(-8.4,-9.6,8.2),(-7.4,-8.8,7.8),(2.4,2.5,4.4),(2.2,2.2,4.6),25,dict(fs=8.)),dict(f='think',g='lap'))),(1.,bd(('hero',22,4.8,-.2,44,dict(push=.10)),dict(f='tired',g='chin' if 0 else 'lap',k=[(.4,.3,dict(gx=-.8)),(.7,.2,dict(gx=.8))])))],pre=.5)
beat('d02',[(1.,bd(('hero',-24,4.2,.05,48,dict(push=.10)),dict(f='worried',g='lap'))),(1.,bd(('hero',34,3.9,0,50,dict(push=.10)),dict(f='confused',g='head')))])
beat('d03',[(1,bd(('hero',4,3.2,.12,62,dict(push=.18)),dict(f='worried',k=[(.35,.3,'f:scared')]),hd=1))],post=.45)
beat('d04',[(1.,bd(('mom',18,5.4,-.4,42,dict(push=.08)),dict(f='worried'),m=dict(f='tender',k=[(.3,.4,dict(hl=.12))])))],pre=.3)
beat('d05',[(1.,bd(('hero',20,4.4,-.05,46,dict(push=.10)),dict(f='sad',g='lap',k=[(.15,.3,dict(gx=.5,ht=.25))]),m=dict(f='tender'))),(1.,bd(('mom',150,6.,.2,38,dict(at2='hero',mix=.55)),dict(f='worried',g='lap',k=[(.3,.3,'g:plead'),(.75,.3,'g:lap')]),m=dict(f='tender')))])
beat('d06',[(1.1,bd(('mom',14,4.6,-.1,48,dict(push=.12)),dict(f='sad'),m=dict(f='tender',g='chest',k=[(.55,.4,'f:happy')]))),(1.1,bd(('hero',16,3.8,.05,52,dict(push=.12)),dict(f='sad',g='lap',k=[(.4,.5,'f:tender')]),m=dict(f='tender')))],pre=.25,post=.4)
beat('d07',[(.9,bd(('abs',(-8.4,-9.6,8.2),(-8.0,-9.2,8.0),(1.6,2.,4.6),(1.6,2.,4.6),26,dict(fs=8.)),dict(f='tender',g='lap'),mood='dark')),(1.2,bd(('hero',20,4.4,-.7,44,dict(push=.08,tz=-1.1)),dict(f='shock',g='hold',k=[(.3,.3,'f:scared')]),mood='dark',letter=dict(by='hero',tx='s1',dz=-.4,ink=(5,1)),glow=1))],pre=.2)
beat('d08',[(1,X('bed',('pov','hero',dict(d=(3.2,2.8),u=.1)),dict(hero=P(BD,bR,b='bed',g='hold')),'dark',letter=dict(by='hero',tx='s1',ink=(.5,1.6)),glow=1))])
beat('d09',[(1,X('bed',('pov','hero',dict(d=(2.3,2.0),u=.75,e='l')),dict(hero=P(BD,bR,b='bed',g='hold')),'dark',letter=dict(by='hero',tx='s1',ink=(-1,.1)),glow=1))],post=.1)
beat('d10',[(1,X('bed',('pov','hero',dict(d=(2.4,2.1),u=.55,e='l')),dict(hero=P(BD,bR,b='bed',g='hold')),'dark',letter=dict(by='hero',tx='s2',ink=(.02,.6)),glow=1))],post=.1)
beat('d11',[(1,X('bed',('pov','hero',dict(d=(2.6,2.3),u=.35,e='l')),dict(hero=P(BD,bR,b='bed',g='hold')),'dark',letter=dict(by='hero',tx='s3',ink=(.02,.6)),glow=1))],post=.2)
beat('d12',[(1.2,X('bed',('pov','hero',dict(d=(3.25,2.95),u=.10)),dict(hero=P(BD,bR,b='bed',g='hold',shake=1)),'dark',letter=dict(by='hero',tx='s4',ink=(.05,.75)),glow=1)),(.9,bd(('hero',4,3.3,.05,60,dict(push=.15)),dict(f='scared',p=dict(gy=-.5)),mood='dark',hd=1,glow=1))],post=.3)
beat('d13',[(1.,bd(('hero',-22,4.2,0,48),dict(f='confused',g='shrug',k=[(.4,.3,'f:annoyed')]),mood='dark')),(.9,bd(('hero',12,3.6,.08,56,dict(push=.12)),dict(f='worried',k=[(.35,.4,'f:resolve')]),mood='dark',hd=1))],post=.5)
# ============================================================= X. plan number one: the shoes
AL=(-9.0,8.7); KB=(-2.6,8.4)
beat('x01',[(1.,X('cls',('hero',14,4.6,0,46,dict(push=.10)),dict(hero=dict(at=(-8.2,8.8),v=(3.3,0),rot=None,mv='walk',f='smirk',b='stand',g='chin',k=[(.55,.3,'g:pointup f:grin')])),'day'))],pre=.35)
def sh_floor(T,s,u,q,t): T.P.put(T.P.shoes,(-2.2,9.6,.0),(0,0,.35))
def sh_hand(T,s,u,q,t):
    a=s['cast']['hero']; x,y,z,r=T.ep.root(s,'hero',u,q); l=ez_(q); R=Vector((math.sin(r)*1.55,-math.cos(r)*1.55,4.1+4.6*l)); T.P.put(T.P.shoes,Vector((x,y,0))+R,(0,0,r),.9)
def sh_top(T,s,u,q,t): T.P.put(T.P.shoes,(-9.2,10.6,8.65),(0,0,.2))
ez_=lambda q: (lambda x:x*x*(3-2*x))(max(0,min(1,(q-.35)/.45)))
beat('x02',[(1.,X('cls',('abs',(-3.6,5.4,1.9),(-3.1,6.0,1.7),(-2.2,9.6,.5),(-2.2,9.6,.5),40,dict(fs=3.)),dict(),'day',props=[sh_floor])),(1.,X('cls',('hero',8,3.7,.05,54,dict(push=.12)),dict(hero=P((-5,8.6),.2,f='smirk',k=[(.2,.3,dict(gx=.8)),(.6,.2,dict(gx=-.8))])),'day',hd=1))])
beat('x03',[(1.,X('cls',('abs',(1.5,4.4,5.4),(.8,4.6,5.4),(-4,9.4,4.2),(-5.2,9.4,4.4),30,dict(e='l')),dict(hero=dict(at=(-1.6,8.4),to=(-7.2,8.7),rot=None,mv='walk',f='smirk',g='hold',p=dict(cp=.25),k=[])),'day',props=[lambda T,s,u,q,t: T.P.put(T.P.shoes,(-1.6-5.6*q-1.5,8.45+.3*q,4.0),(0,0,-1.57),.9)])),(1.1,X('cls',('abs',(-5.4,3.4,6.2),(-5.6,3.6,6.6),(-9.0,9.6,6.4),(-9.0,9.6,7.4),34),dict(hero=P(AL,math.pi,f='smirk',g='hold',k=[(.35,.45,'g:up')])),'day',props=[sh_hand]))])
beat('x04',[(1.,X('cls',('hero',10,3.6,-.1,54,dict(push=.10)),dict(hero=P((-7.4,8.4),.35,f='smug',g='hips')),'day',props=[sh_top],hd=1))],post=.5)
KX=(.4,8.6); HX_=(-3.4,8.6)
def sc(cam,h,k,who='kab',**kw): return X('cls',cam,{'hero':P(HX_,yaw(HX_,KX),**h),who:P(KX,yaw(KX,HX_),**k)},'day',**kw)
beat('x05',[(1.,X('cls',('kab',20,5.4,-.4,42),dict(kab=P(KX,-.4,f='confused',g='shrug',k=[(.0,.3,dict(ht=.7,hp=.2)),(.4,.3,dict(ht=-.6,hp=.1))])),'day'))],pre=.25)
beat('x06',[(1.1,sc(('hero',18,4.4,0,46,dict(push=.10)),dict(f='grin',g='shrug',k=[(.35,.3,'f:smirk g:hips')],p=dict(gx=-.6)),dict(f='confused')))])
beat('x07',[(1.,sc(('kabc',-18,4.8,-.2,44),dict(f='smirk'),dict(f='grin',k=[(.1,.2,'g:shrug'),(.5,.25,'g:up f:laugh')]),who='kabc')),(.7,X('cls',('abs',(-1.6,5.4,1.3),(-1.3,5.7,1.3),(.4,8.4,.7),(.4,8.4,.7),40,dict(fs=3.)),dict(kabc=P(KX,-.35,f='laugh',p=dict(uR=.35,fR=(.6,-.15,0)),k=[(.4,.15,dict(uR=-.4)),(.6,.15,dict(uR=.2))])),'day'))],post=.25)
beat('x08',[(1.,X('cls',('hero',6,3.9,0,52,dict(push=.05)),dict(hero=P((-3.4,8.6),.1,f='annoyed',k=[(.55,.12,'f:closed')])),'day',hd=1))],pre=.3,post=.5)
beat('x09',[(1.,X('cls',('hero',20,4.6,-.6,44,dict(tz=-.8)),dict(hero=P((-3.4,8.6),.1,f='confused',g='pocket',k=[(.5,.3,'g:hold f:worried')])),'day')),(1.,X('cls',('pov','hero',dict(d=(3.0,2.6),u=.1)),dict(hero=P((-3.4,8.6),.1,g='hold')),'day',letter=dict(by='hero',tx='nice',ink=(.2,.7))))],pre=.2)
beat('x10',[(1.,X('cls',('pov','hero',dict(d=(2.5,2.2),u=.1,e='l')),dict(hero=P((-3.4,8.6),.1,g='hold')),'day',letter=dict(by='hero',tx='nice',ink=(-1,.1))))],post=.35)
beat('x11',[(.9,X('cls',('hero',8,3.4,.1,60,dict(push=.14)),dict(hero=P((-3.4,8.6),.1,f='worried',k=[(.2,.2,'f:scared'),(.5,.1,dict(gx=.9)),(.75,.1,dict(gx=-.9))])),'day',hd=1)),(1.,X('cls',('abs',(-11.0,-1.0,12.6),(-10.8,-.6,12.4),(-3.4,8.6,5.4),(-3.4,8.6,5.4),40,dict(e='l')),dict(hero=P((-3.4,8.6),.1,f='scared',g='hold',k=[(.4,.4,dict(ht=-.8,hp=-.3))])),'dim'))],post=.7)
# ------------------------------------------------------------- plan number two: the truth
def co(cam,h,k,**kw): return X('cor',cam,dict(hero=P(A,hA,**h),kabc=P(Z,hZ,**k)),'day',**kw)
beat('w01',[(1.,X('cor',('hero',16,4.4,0,46,dict(push=.10)),dict(hero=dict(at=(-1.2,12),v=(0,-3.6),rot=None,mv='walk',f='resolve',b='stand',k=[])),'day'))],pre=.35)
beat('w02',[(1.,co(('hero',22,4.6,-.1,46,dict(push=.08)),dict(f='worried',g='plead'),dict(f='confused'))),(1.,co(('hero',34,6.0,.2,38,dict(at2='kabc',mix=.45,push=.08)),dict(f='worried',g='chest',k=[(.4,.3,'g:shrug')]),dict(f='confused')))])
beat('w03',[(.9,co(('kabc',-22,4.4,0,48,dict(push=.06)),dict(f='worried'),dict(f='confused',k=[(.3,.25,'f:laugh g:hips')]))),(.8,co(('abs',(0,-17,7.2),(0,-16,7.2),(0,-8,6.8),(0,-8,6.8),38),dict(f='annoyed'),dict(f='laugh',g='pat')))])
beat('w04',[(1.,co(('hero',6,3.9,0,52,dict(push=.05)),dict(f='annoyed',k=[(.5,.12,'f:closed')]),dict(f='laugh'),hd=1))],pre=.2,post=.4)
beat('w05',[(1.,X('cor',('abs',(5.4,-1,3.2),(5.2,-2,3.2),(-3,-8,5.6),(-3,-8,5.8),32,dict(e='l')),dict(hero=P((-3.2,-8.4),.95,f='think',k=[(.5,.3,'f:resolve')])),'day')),(1.1,X('cor',('hero',4,3.4,.1,60,dict(push=.14)),dict(hero=P((-3.2,-8.4),-.2,f='worried',k=[(.45,.4,'f:resolve')])),'day',hd=1))],pre=.25,post=.7)
# ============================================================= E. the street
z=.3; h0=(2.0,-9.6); k0=(6.0,-9.6)
def st(cam,cast,mood='day',**kw): return X('str',cam,cast,mood,**kw)
bys=dict(ria=P((-20,-13.4),math.pi,f='happy',z=z),sam=P((-11,17.2),.3,f='neutral',z=z))
beat('e01',[(1.3,st(('abs',(-20,-1.0,15),(-16,-2.0,13),(6,4,5),(5,3,5),26,dict(e='l',fs=9.)),dict(hero=P(h0,math.pi,z=z,f='worried')))),(1.,st(('abs',(0,6.5,7.5),(0,3.5,7.4),(0,-19,8.6),(0,-19,8.4),32,dict(fs=8.)),dict(hero=P((0,-11),math.pi,f='worried',z=z))))],pre=.7)
beat('e02',[(.8,st(('abs',(5.6,-11.8,8.2),(6.0,-13.2,8.3),(7.4,-18.2,8.4),(7.4,-18.2,8.4),50),dict(),props=[lambda T,s,u,q,t: T.P.clock(T.W,3,50,10+int(u*2))])),(1.1,st(('hero',18,5.2,-.2,42,dict(push=.08)),dict(hero=dict(at=(-7.5,-9.6),v=(3.4,0),rot=None,mv='walk',b='stand',f='worried',z=z,k=[(.35,.3,dict(ht=.5)),(.7,.3,dict(ht=-.5))]))))])
beat('e03',[(.8,st(('abs',(-9.,6.,6.),(-9.6,7.4,5.9),(-14.5,20,5.6),(-14.5,20,5.6),30,dict(fs=8.)),dict(sam=P((-11.2,16.6),2.6,f='happy',z=z,g='toss')))),(.7,st(('abs',(-12,-6.2,6.4),(-13,-6.8,6.3),(-21.4,-14,5.6),(-21.4,-14,5.6),28,dict(fs=8.)),dict(ria=P((-22,-13.),math.pi-.4,f='happy',z=z,g='wave')))),(1.1,st(('abs',(13,-13,8.),(12,-12.6,7.6),(-2,4,4.),(-2,4,4.2),28,dict(fs=8.)),dict(hero=P(h0,math.pi,f='worried',z=z))))])
def cyc(x0,x1,y,back=0):
    def f(T,s,u,q,t):
        x=x0+(x1-x0)*q; T.P.put(T.P.cyc,(x,y,0),(0,.0,0)); 
    return f
def rider(x0,x1,y): return dict(at=(x0-.75,y),to=(x1-.75,y),rot=1.5708,z=.55,f='happy',b='stand',g='grab',k=[],ease='l',p=dict(pz=-.75,cp=.34,aL=(-.75,-2.05,4.05),aR=(.75,-2.05,4.05),kL='fist',kR='fist',fL=(-.32,-.75,.35),fR=(.32,-.35,1.2)),pedal=1)
beat('e04',[(1.3,st(('hero',24,5.6,-.1,38,dict(push=.05)),dict(hero=P(h0,math.pi,f='worried',z=z,k=[(.55,.2,'f:shock'),(.45,.5,dict(ht=.5))])))),(1.1,st(('abs',(4.4,-13.6,6.6),(4.4,-13.6,6.6),(3,2,4.6),(5,2,4.6),27,dict(e='l',fs=8.)),dict(hero=P((.4,-7.4),math.pi,f='shock',z=z),dev=rider(-12,17,-2.6)),props=[cyc(-12,17,-2.6)]))],pre=.25,post=.1)
beat('e05',[(1,st(('hero',6,3.5,.1,58,dict(push=.10)),dict(hero=P(h0,math.pi,f='shock',z=z,k=[(.3,.3,'f:scared')])),hd=1))],pre=.25,post=.45)
hs=yaw(h0,k0); ks=yaw(k0,h0)
def sp(cam,h,k,who='kabc',**kw): return st(cam,{'hero':P(h0,hs,z=z,**h),who:P(k0,ks,z=z,**k)},**kw)
beat('e06',[(1.1,st(('kabc',18,6.2,-.3,40),dict(kabc=dict(at=(14,-10.6),to=k0,rot=None,mv='run',f='grin',ease='o',z=z,k=[]),hero=P(h0,hs,f='worried',z=z)))),(.8,sp(('kabc',-22,4.5,-.1,46),dict(f='worried'),dict(f='laugh',loud=1.,g='wave',pant=1)))])
beat('e07',[(1,sp(('hero',24,4.4,-.1,46,dict(push=.10)),dict(f='worried',g='grab',p=dict(cp=.14)),dict(f='confused')))])
beat('e08',[(1,sp(('kabc',-20,4.3,0,48),dict(f='worried'),dict(f='annoyed',g='hips',k=[(.5,.3,'g:shrug f:confused')])))],post=.05)
def spec_fall(T,s,u,q,t):
    f=min(1,u/.55); z_=5.2-5.05*f*f if f<1 else .42; T.P.put(T.P.spec,(1.3,-10.9-.5*f,max(.42,z_)),(-1.45*f,.3*(1-f),.4),1.)
def spec_flo(T,s,u,q,t): T.P.put(T.P.spec,(1.0,-11.2,.40),(-1.45,0,2.9),1.)
beat('e09',[(1.1,st(('hero',30,6.2,-.2,38),dict(hero=P(h0,math.pi,f='worried',z=z,k=[(.52,.12,dict(cp=.2,cl=.22,sq=.04)),(.62,.3,dict(cp=0,cl=0,sq=0)),(.55,.1,'f:shock')]),sam=dict(at=(-9,-10.9),to=(1.2,-10.7),rot=None,mv='run',f='happy',ease='l',z=z,k=[])))),(.6,st(('abs',(4.2,-8.0,2.4),(4.0,-8.2,2.2),(1.2,-11.2,1.6),(1.2,-11.2,.7),36),dict(),props=[spec_fall])),(.9,st(('abs',(1.2,-8.4,3.0),(1.1,-9.0,2.4),(1.0,-11.2,.4),(1.0,-11.2,.4),46,dict(fs=3.)),dict(),props=[spec_flo]))])
beat('e10',[(1,st(('hero',4,3.3,.1,60,dict(push=.10)),dict(hero=P(h0,math.pi,f='scared',z=z,p=dict(gy=-.4))),hd=1))],pre=.2,post=.45)
beat('e11',[(1.1,st(('hero',-14,3.7,0,54,dict(push=.12)),dict(hero=P(h0,math.pi,f='scared',g='touchface' if 0 else 'scared',z=z,shake=1)),hd=1)),(1.,st(('abs',(6.0,-13.0,8.3),(6.4,-14.2,8.35),(7.4,-18.2,8.4),(7.4,-18.2,8.4),56),dict(),props=[lambda T,s,u,q,t: T.P.clock(T.W,3,58,40+int(u*2))]))])
beat('e12',[(1,sp(('hero',18,4.0,0,50,dict(push=.10)),dict(f='shout',g='plead',loud=.95,p=dict(cp=.16,ba=-.8)),dict(f='annoyed')))],post=.05)
BALL=(k0[0]-1.0,k0[1]-1.55)
def toss(T,s,u,q,t):
    a=s['cast']['kabc']; x,y,z_,r=T.ep.root(s,'kabc',u,q); p=(u*1.35)%1; h=5.95+z_+2.6*4*p*(1-p); T.P.put(T.P.ball,(x+math.cos(r)*1.0+math.sin(r)*2.0,y+math.sin(r)*1.0-math.cos(r)*2.0,h),(t*9,t*5,0))
beat('e13',[(1,sp(('kabc',-24,4.8,-.2,44,dict(push=.06)),dict(f='worried'),dict(f='laugh',g='toss',k=[(.6,.3,'f:grin')]),livefx=[toss]))])
def ballcu(T,s,u,q,t): p=(u*1.1)%1; T.P.put(T.P.ball,(6.2,-7.6,6.3+1.5*4*p*(1-p)),(t*7,t*4,0),1.25)
beat('e14',[(.9,sp(('kabc',-30,5.0,-.1,42),dict(f='worried'),dict(f='grin',g='toss'),livefx=[toss])),(.9,st(('abs',(6.2,-13.2,6.6),(6.2,-12.4,6.7),(6.2,-7.6,7.1),(6.2,-7.6,7.1),44,dict(fs=3.)),dict(),livefx=[ballcu])),(.8,st(('hero',8,3.6,.05,56,dict(push=.10)),dict(hero=P(h0,hs,f='worried',z=z,k=[(.25,.15,'f:shock','b')])),hd=1))])
def roll(x0,y0,x1,y1,hop=0):
    def f(T,s,u,q,t): e=1-(1-q)**2; x,y=x0+(x1-x0)*e,y0+(y1-y0)*e; zz=.30 if y<-5.2 else 0; T.P.put(T.P.ball,(x,y,.42+zz+hop*abs(math.sin(u*9))*math.exp(-u*3)),(-(y-y0)/.42,0,.2))
    return f
def drop(T,s,u,q,t): f=max(0,u-.25); T.P.put(T.P.ball,(k0[0]-1.9,k0[1]-.9+1.8*f,max(.72,6.0-9.*f*f)),(t*6,0,0))
beat('e15',[(.9,sp(('kabc',-34,5.4,-.8,40,dict(tz=-1.2)),dict(f='shock'),dict(f='grin',g='toss',k=[(.3,.2,'f:shock g:grab')]),livefx=[drop])),(1.2,st(('abs',(9.4,-9.2,1.7),(9.2,-7.6,1.6),(6.5,-3,.6),(7.6,2.4,.5),32,dict(e='l',fs=6.)),dict(),livefx=[roll(5.6,-7.6,7.6,2.6,.8)])),(.9,st(('abs',(13.5,2.6,1.5),(12.6,2.6,1.4),(7.6,2.6,.6),(7.6,2.6,.6),44,dict(fs=5.)),dict(),livefx=[lambda T,s,u,q,t: T.P.put(T.P.ball,(7.6-.25*(1-q),2.6,.42),(q*.4,0,.2))]))])
KR=(7.4,1.4)
beat('e16',[(1,st(('abs',(8.7,-14.4,7.6),(8.4,-13.8,7.4),(4.5,-4.2,3.6),(5.2,-3.0,3.4),28,dict(e='l',fs=8.)),dict(hero=P((2.6,-8.6),yaw((2.6,-8.6),KR),f='shock',z=z,k=[(.35,.25,'g:grab f:terror')]),kabc=dict(at=(6.,-8.4),to=KR,rot=None,mv='run',f='grin',ease='l',k=[])),livefx=[lambda T,s,u,q,t: T.P.put(T.P.ball,(7.6,2.6,.42),(0,0,.2))]))],pre=.08,post=.1)
GD=(5.4,16.4)
def bln(z0,v): 
    def f(T,s,u,q,t): h=max(0,u-.55*(s['t1']-s['t0'])*.5); T.P.put(T.P.balloon,(GD[0]-.95+.35*math.sin(t*1.6)*min(1,h),GD[1]-.3+.2*h,z0+v*h+.05*math.sin(t*2)),(.06*math.sin(t*1.7),.08*math.sin(t*1.3),0))
    return f
beat('e17',[(1.1,st(('gud',14,5.2,.9,34,dict(tz=.95,push=.04)),dict(gud=P(GD,-.1,f='happy',z=z,p=dict(aR=(1.1,-.5,6.8),kR='fist'),g=None,k=[(.45,.2,'f:shock'),(.45,.25,dict(kR='open',aR=(1.2,-.7,8.),dR=(.1,-.1,1),hp=-.35))])),livefx=[bln(8.4,1.7)])),(1.1,st(('abs',(2.6,8.6,4.2),(2.6,8.6,4.2),(4.6,16.4,9.4),(4.6,17,13.4),30,dict(e='l',fs=9.)),dict(gud=P(GD,-.1,f='shock',z=z,p=dict(aR=(1.2,-.7,8.),kR='open',dR=(.1,-.1,1),hp=-.5))),livefx=[lambda T,s,u,q,t: T.P.put(T.P.balloon,(4.4+.4*math.sin(t*1.5),16.4,10.4+2.2*u),(.06*math.sin(t*1.7),.08*math.sin(t*1.3),0))]))],pre=.15)
beat('e18',[(1,st(('hero',2,3.1,.1,64,dict(push=.14)),dict(hero=P((2.6,-7.4),math.pi-.5,f='shock',z=z,k=[(.25,.2,'f:terror')])),hd=1))],pre=.2,post=.4)
def trk(x0,x1,y=1.6): 
    def f(T,s,u,q,t): x=x0+(x1-x0)*q; T.P.put(T.P.truck,(x,y,.04*math.sin(t*31)),(.006*math.sin(t*23),.008*math.sin(t*19),0))
    return f
beat('e19',[(1.1,st(('abs',(-2,-3.4,2.4),(-1.4,-3.2,2.2),(-40,2,5.),(-34,2,5.),46,dict(e='l',fs=9.)),dict(),livefx=[trk(-78,-34)],hand=.05)),(.9,st(('abs',(-16.5,-3.,1.3),(-16.5,-3.,1.3),(-30,2.,3.4),(-24,2.,3.4),30,dict(e='l',fs=9.)),dict(),livefx=[trk(-58,-29)],hand=.06))],pre=.1,post=.05)
CR=P(KR,yaw(KR,(7.6,3)),f='happy',b='crouch',p=dict(aR=(.4,-1.5,.9+1.75),kR='claw',dR=(0,-.4,-1)))
beat('e20',[(1,st(('hero',8,4.0,-.1,48,dict(push=.12)),dict(hero=P((2.6,-6.8),yaw((2.6,-6.8),KR),f='shout',loud=1.25,z=z,g='grab',p=dict(cp=.22))),hand=.04))],pre=.05,post=.45,mark='SCREAM')
# time stretches
beat('e21',[(1.,st(('kabc',30,5.2,.4,42,dict(push=.05)),dict(kabc=P(KR,2.0,f='happy',b='crouch',k=[(.3,.7,dict(hp=-.3,ht=-.7)),(.6,.3,'f:shock')])),'gold',slow=.5)),(1.1,st(('hero',2,2.9,.12,66,dict(push=.10)),dict(hero=P((2.6,-6.8),math.pi-.5,f='terror',z=z)),'gold',hd=1,slow=.5))],pre=.2,mark='SLOW')
flash=lambda T,s,u,q,t:None
beat('e22',[(.9,st(('hero',-20,3.8,0,52),dict(hero=P((2.6,-6.8),math.pi-.5,f='scared',z=z,g='head',shake=1)),'gold',slow=.4)),(.6,st(('abs',(6.2,-13.2,6.6),(6.2,-12.8,6.7),(6.2,-7.6,7.1),(6.2,-7.6,7.1),50,dict(fs=3.)),dict(),'gold',livefx=[lambda T,s,u,q,t: T.P.put(T.P.ball,(6.2,-7.6,7.1),(t*2,t,0),1.35)],grade='memory')),(.6,st(('abs',(2,-9.6,4.4),(2,-9.6,4.4),(1,2,3.2),(2.4,2,3.2),40,dict(e='l',fs=6.)),dict(dev=rider(-3,4,-1.4)),'gold',props=[cyc(-3,4,-1.4)],grade='memory')),(.6,st(('abs',(1.2,-8.6,2.8),(1.1,-9.2,2.4),(1.0,-11.2,.4),(1.0,-11.2,.4),50,dict(fs=3.)),dict(),'gold',props=[spec_flo],grade='memory'))])
beat('e23',[(1.,st(('abs',(13.4,-9.2,6.6),(12.8,-8.9,6.5),(5,-3,5.1),(4.8,-2.9,5.1),24,dict(e='l',fs=8.)),dict(hero=P((2.6,-6.8),yaw((2.6,-6.8),KR),f='terror',z=z),kabc=P(KR,-1.6,f='shock',b='crouch')),'gold',livefx=[trk(-26,-21)],slow=.4))],pre=.3,post=.3)
beat('e24',[(1.,bd(('mom',14,4.4,-.05,50,dict(push=.10)),dict(f='sad'),m=dict(f='tender',g='chest'),grade='memory')),(.9,st(('hero',2,3.0,.1,64,dict(push=.12)),dict(hero=P((2.6,-6.8),math.pi-.5,f='scared',z=z,k=[(.25,.5,'f:sad')])),'gold',hd=1,slow=.3))],pre=.15)
beat('e25',[(1.,st(('hero',2,3.2,.14,72,dict(push=.10,tz=.05)),dict(hero=P((2.6,-6.8),math.pi-.5,f='closed',z=z,k=[(.55,.14,'f:resolve','b')])),'gold',hd=1,slow=.3))],pre=.35,post=.25)
beat('e26',[(1.,st(('abs',(8.4,4.6,4.2),(8.6,5.2,4.4),(2.6,-7.4,5.8),(4.4,-4.,6.6),31,dict(e='l',fs=7.)),dict(hero=dict(at=(2.2,-8.4),to=(4.8,-3.4),rot=None,mv='run',f='resolve',ease='i',k=[])),'gold',slow=.75,hand=.03))],pre=.15,post=.1,mark='RUN')
beat(None,[(.9,st(('abs',(3.4,13.8,5.6),(3.8,13.0,5.5),(4.0,-.6,4.7),(4.8,.2,4.7),27,dict(e='l',fs=8.)),dict(hero=dict(at=(3.4,-5.6),to=(6.2,.2),rot=None,mv='run',f='shout',ease='l',k=[]),kabc=P(KR,-1.7,f='terror',b='crouch')),'gold',livefx=[trk(-22,-9)],hand=.05,slow=.9)),(.7,st(('abs',(16.5,1.6,1.7),(15.8,1.6,1.7),(0,1.6,4.6),(0,1.6,4.6),42,dict(e='l',fs=9.)),dict(kabc=P(KR,-1.57,f='terror',b='crouch')),'gold',livefx=[trk(-17,-6)],hand=.09)),
 (.75,st(('abs',(4.8,14.4,6.0),(5.4,14.6,5.8),(6.6,2.0,4.6),(7.6,3.0,4.6),26,dict(e='l',fs=8.)),dict(hero=dict(at=(6.0,-.4),to=(8.6,3.4),rot=None,mv='run',f='shout',ease='l',k=[],p=dict(cp=.2)),kabc=P(KR,-1.3,f='terror',b='stand',to=(10.6,5.6),ease='o',k=[(.25,.3,dict(cp=-.5,pz=-.6,cl=.3)),(.2,.2,'g:up')])),'gold',livefx=[trk(-13,-3)],hand=.10,slow=.7))],d=3.0,mark='PUSH')
beat(None,[(1,dict(st(('abs',(0,0,9),(0,0,9),(0,10,9),(0,10,9),40),dict()),white=1))],d=.95,mark='WHITE')
# ============================================================= F. after
FA=(4.6,15.9); FK=(8.0,15.7)
def af(cam,h,k=None,who='fut',mood='gold',**kw):
    c={who:P(FA,h.pop('rot',.35),z=z,**h)}
    if k is not None: c['kabc']=P(FK,k.pop('rot',-.4),z=z,**k)
    return st(cam,c,mood,**kw)
beat('f01',[(1.2,af(('abs',(6.2,2.6,5.4),(6.2,4.2,5.0),(6.2,15.8,2.6),(6.2,15.8,2.6),32,dict(e='l',fs=8.)),dict(f='shock',b='fallen',pant=1),dict(f='shock',b='fallen',pant=1))),(1.,af(('fut',14,4.6,.2,46,dict(push=.10)),dict(f='shock',b='fallen',pant=1,k=[(.5,.3,'f:tired')])))],pre=.8,post=.3)
beat('f02',[(1,af(('kabc',-16,4.8,.2,44,dict(push=.10)),dict(f='tired',b='fallen'),dict(f='shock',b='fallen',pant=1,rot=-.7,k=[(.35,.3,'f:cry')])))],post=.3)
beat('f03',[(1,af(('abs',(6.3,5.2,7.),(6.3,6.0,7.),(6.3,15.8,6.5),(6.3,15.8,6.6),36,dict(fs=7.)),dict(f='tender',rot=.9,k=[(.3,.4,'g:pat')]),dict(f='tender',rot=-.9,k=[(.45,.3,'f:laugh')])))])
beat('f04',[(1.,af(('fut',-26,3.5,.05,54,dict(orbit=12)),dict(f='worried',g='touchface',rot=.2),hd=1)),(1.,af(('fut',10,3.8,-2.1,54,dict(tz=-2.4)),dict(f='worried',g='wound',rot=.2,k=[(.3,.4,dict(hp=.4))])))])
GH=(1.6,14.7)
def pane(T,s,u,q,t): P=T.P.pane; P.hide_render=False; P.location=(GH[0]-.0,GH[1]+1.9,6.6); P.scale=(6,1,4); P.rotation_euler=(0,0,0)
beat('f05',[(1.,st(('fut',20,7.0,.9,36,dict(tz=-.6)),dict(fut=P(GH,0,f='worried',z=z,k=[(.3,.4,dict(ht=1.2)),(.6,.3,dict(ht=1.9,ct=.4))])),'gold')),(1.2,st(('fut',0,3.45,0,38,dict(push=.08)),dict(fut=P(GH,math.pi,f='worried',z=z,k=[(.4,.15,'f:shock','b')])),'gold',livefx=[pane]))])
beat('f06',[(.9,st(('fut',0,3.3,.1,58,dict(push=.10)),dict(fut=P(GH,math.pi,f='shock',z=z,g='touchface')),'gold',livefx=[pane],hd=1)),(1.1,X('cls',('abs',(10.6,5.4,5.6),(11.0,6.2,5.8),(15.1,13.4,6.6),(15.1,13.4,6.75),36),dict(fut=P((14.9,13.3),-.45,f='tired',p=dict(aL=(-1.75,-.55,6.6),kL='claw',dL=(-.5,-.1,1),aR=(.30,-.95,4.75),kR='flat',dR=(-1,-.1,-.1),hp=.2,cp=.2),pant=1)),'door',grade='memory'))],post=.2)
beat('f07',[(1,st(('fut',0,2.9,.12,68,dict(push=.18)),dict(fut=P(GH,math.pi,f='shock',z=z,k=[(.4,.4,'f:scared')])),'gold',livefx=[pane],hd=1))],pre=.2,post=.6)
beat('f08',[(1.,st(('fut',24,4.4,0,46,dict(push=.08)),dict(fut=dict(at=(-2.4,14.9),v=(2.8,0),rot=None,mv='walk',b='stand',f='confused',z=z,g='chin',k=[(.4,.3,'f:think')])),'gold')),(.8,st(('fut',-8,3.5,.05,56,dict(push=.10)),dict(fut=P(GH,.5,f='think',z=z,g='chin',k=[(.5,.3,'f:worried')])),'gold',hd=1))])
beat('f09',[(1,st(('fut',18,4.6,-.5,42,dict(tz=-.95)),dict(fut=P(GH,.5,f='worried',z=z,g='pocket',k=[(.55,.3,'g:hold f:scared')])),'gold'))],pre=.2)
beat('f10',[(1.2,st(('pov','fut',dict(d=(3.2,2.7),u=.22)),dict(fut=P(GH,.5,z=z,g='hold',shake=1)),'gold',letter=dict(by='fut',tx='turn',ink=(.03,.6)),glow=1)),(.7,st(('fut',4,3.2,.1,62,dict(push=.14)),dict(fut=P(GH,.5,f='terror',z=z,p=dict(gy=-.4))),'gold',hd=1,glow=1))],pre=.35,post=.35)
beat(None,[(1,dict(st(('abs',(0,0,9),(0,0,9),(0,10,9),(0,10,9),40),dict()),white=1))],d=.5,mark='BLINK')
# ============================================================= G. the loop closes
DR=(14.9,13.3); DS=(-7.2,3.4); PU=dict(aL=(-1.75,-.55,6.6),kL='claw',dL=(-.5,-.1,1),eL=(-1,.4,-.6))
hold=dict(b='sit',g='hold')
beat('g01',[(.8,X('cls',('fut',4,3.3,.1,60,dict(push=.10)),dict(fut=P(DR,-.6,f='closed',k=[(.35,.12,'f:shock','b')])),'door',hd=1)),(1.1,X('cls',('abs',(17.6,8.8,8.0),(16.9,8.7,7.9),(-3,4.4,5.0),(-4,4.4,5.0),28,dict(fs=7.)),dict(fut=P((11.6,10.6),-1.2,f='shock'),hero=P(DS,0,f='scared',**hold)),'dim'))],pre=.35)
beat('g02',[(1.,X('cls',('abs',(9.5,11.4,7.2),(6.5,10.2,6.8),(-7,3.4,5.4),(-7.2,3.4,5.6),32,dict(e='l',fs=5.)),dict(hero=P(DS,0,f='scared',shake=1,**hold)),'dim',letter=dict(by='hero',tx='first'))),(1.,X('cls',('hero',26,5.0,-.3,44,dict(push=.10)),dict(hero=P(DS,0,f='scared',shake=1,**hold)),'dim',letter=dict(by='hero',tx='first',dz=-.6))),(.6,X('cls',('pov','hero',dict(d=(2.6,2.3),u=.5)),dict(hero=P(DS,0,b='sit',g='hold',shake=1)),'dim',letter=dict(by='hero',tx='first')))])
beat('g03',[(1,X('cls',('abs',(-1.4,-12.4,8.8),(-1.7,-14.5,9.4),(-2.3,-23.6,10.4),(-2.3,-23.6,10.4),52),dict(),'dim'))],post=.3)
beat('g04',[(1.,X('cls',('fut',-18,4.2,0,48,dict(push=.10)),dict(fut=P(DR,-.6,f='worried',p=PU,k=[(.35,.3,'f:think')])),'door')),(1.1,X('cls',('abs',(16.8,8.6,8.2),(16.2,8.5,8.1),(-5,4,4.6),(-5,4,4.8),32,dict(fs=7.)),dict(fut=P((11.0,10.2),-1.2,f='worried',p=PU),hero=P(DS,0,f='scared',**hold)),'dim'))])
beat('g05',[(1.,st(('abs',(13.5,-6,3.),(13.0,-5.4,3.),(7.4,2,2.4),(7.4,2,2.4),36,dict(fs=7.)),dict(kabc=P(KR,-1.57,f='terror',b='crouch')),'gold',livefx=[trk(-9,-6.5)],grade='memory',slow=.3)),(1.,X('cls',('fut',8,3.4,.1,58,dict(push=.14)),dict(fut=P(DR,-.6,f='sad',p=PU)),'door',hd=1))])
beat('g06',[(1,X('cls',('fut',2,2.9,.12,68,dict(push=.16)),dict(fut=P(DR,-.6,f='sad',k=[(.45,.3,'f:closed'),(.8,.14,'f:resolve','b')])),'door',hd=1))],pre=.3,post=.4)
beat(None,[(1,X('cls',('abs',(9.4,3.2,5.0),(10.6,5.4,5.6),(15.1,13.4,5.8),(15.1,13.4,6.75),36,dict(e='o')),dict(fut=P(DR,-.45,f='tired',p=dict(PU,cp=.2,hp=.2),pant=1,say='b1',loud=1.1,k=[(.30,.2,dict(aR=(1.25,-2.0,6.0),kR='open',dR=(.25,-.9,.65)),'b'),(.28,.14,'f:shout')])),'door'))],d=1.75,mark='BHAG')
beat('g07',[(1.,X('cls',('hero',150,5.4,1.2,34,dict(tz=-.4)),dict(hero=P(DS,0,f='terror',b='sit',k=[(.2,.5,dict(ht=2.0,ct=.4))]),fut=P(DR,-.6,f='shout',p=PU)),'dim')),(1.1,X('cor',('abs',(0,-22,6.6),(0,-22,6.6),(0,-6,5.8),(0,-6,6.2),40),dict(fut=run(1.3,5,-14,'resolve'),hero=run(-1.4,9,-10,'terror')),'dim'))],pre=.3,post=.8)
# ============================================================= H. who writes the letters
beat('h01',[(1,X('cls',('abs',(16,-20,11),(14,-18,10.4),(-6,3,3.),(-6,3,3.2),24,dict(e='l',fs=9.)),dict(),'dim'))],pre=.6,post=.3)
beat('h02',[(1.,X('cls',('pov','hero',dict(d=(2.8,2.5),u=.4)),dict(hero=P(DS,0,b='sit',g='hold')),'dim',letter=dict(by='hero',tx='first'))),(.9,X('cls',('fut',-10,3.6,.05,54,dict(push=.10)),dict(fut=P(DR,-.6,f='worried',k=[(.4,.3,dict(ht=-.3))])),'door',hd=1))])
WR=dict(b='sit',g='write')
def pen(T,s,u,q,t): x,y=DS; T.P.put(T.P.pen,(x+.18+.25*math.sin(u*2.),y-2.62+.10*math.sin(u*17),3.16),(.5,.35,0)); desk_paper(T,q)
beat('h03',[(1.1,X('cls',('abs',(1.5,13.0,8.6),(-1.6,10.6,7.8),(-7.2,2.6,4.6),(-7.2,2.6,4.8),32,dict(e='l',fs=5.)),dict(kab2=P(DS,0,f='sad',**WR)),'dim',livefx=[pen])),(.8,X('cls',('abs',(-4.9,-.6,5.6),(-5.2,-.4,5.2),(-7.1,1.0,3.2),(-7.1,1.0,3.2),40,dict(fs=2.6)),dict(kab2=P(DS,0,f='sad',**WR)),'dim',livefx=[pen])),(1.,X('cls',('kab2',150,4.6,.7,42,dict(tz=-.2,push=.12)),dict(kab2=P(DS,0,f='sad',k=[(.55,.8,dict(ht=2.2,ct=.5,hp=0))],**WR)),'dim'))],post=.5)
beat('h04',[(1,X('cls',('fut',6,3.2,.1,62,dict(push=.10)),dict(fut=P((-1.6,8.0),yaw((-1.6,8.),DS),f='shock')),'dim',hd=1))],pre=.25,post=.5)
KE=dict(b='sit',g='desk',rot=None)
beat('h05',[(1.,X('cls',('kab2',14,5.0,-.1,44,dict(push=.12)),dict(kab2=P(DS,1.1,f='sad',b='sit',g='lap',k=[(.4,.4,'f:cry')])),'dim')),(1.1,X('cls',('kab2',4,3.3,.1,60,dict(push=.12)),dict(kab2=P(DS,1.1,f='cry',b='sit',g='lap')),'dim',hd=1))],pre=.35,post=.6)
KQ=(-5.3,4.6); HQ=(-1.8,7.2)
beat('h07',[(1.,X('cls',('kab2',16,4.6,0,46,dict(push=.10)),dict(kab2=P(KQ,yaw(KQ,HQ),f='cry',g='chest'),fut=P(HQ,yaw(HQ,KQ),f='shock')),'dim')),(1.,X('cls',('fut',-14,3.6,.05,54,dict(push=.12)),dict(kab2=P(KQ,yaw(KQ,HQ),f='cry'),fut=P(HQ,yaw(HQ,KQ),f='shock',k=[(.4,.5,'f:sad')])),'dim',hd=1))],pre=.25,post=.3)
beat('h08',[(1.,X('cor',('pov','hero',dict(d=(2.9,2.5),u=.35)),dict(hero=P(A,hA,g='hold')),'dim',letter=dict(by='hero',tx='trust',ink=(-1,.1)),grade='memory')),(.6,X('cls',('fut',2,3.2,.1,62,dict(push=.10)),dict(fut=P(HQ,yaw(HQ,KQ),f='shock',k=[(.4,.3,'f:cry')])),'dim',hd=1)),(1.,X('bed',('pov','hero',dict(d=(3.25,3.0),u=.10)),dict(hero=P(BD,bR,b='bed',g='hold')),'dark',letter=dict(by='hero',tx='s4',ink=(-1,.1)),grade='memory',glow=1))],pre=.3,post=.5)
beat('h06',[(1.,X('cls',('abs',(4.6,-2.6,7.),(3.8,-2.0,7.),(-4,5.6,6.2),(-4.4,5.6,6.3),34,dict(fs=6.)),dict(kab2=P((-5.3,4.6),yaw((-5.3,4.6),(-1.8,7.2)),f='sad'),fut=P((-1.8,7.2),yaw((-1.8,7.2),(-5.3,4.6)),f='shock')),'dim')),(1.2,X('cls',('kab2',4,3.2,.1,62,dict(push=.18)),dict(kab2=P((-5.3,4.6),yaw((-5.3,4.6),(-1.8,7.2)),f='sad',k=[(.45,.3,'f:resolve')])),'dim',hd=1))],pre=.3,post=.7)
for a_,b_ in zip(SHOTS,SHOTS[1:]):
    if a_.get('white') and not b_.get('white'): b_['after_white']=1
END0=T[0]; V['z01']=Q(END0+1.7); END=Q(V['z01']+dur('z01')+2.2)
def desk_paper(T,q):
    import ep; P_=T.P; k=('wr',round(.55+.45*q,2)); x,y=DS
    if P_.lk!=k: P_.li=ep.put_image(P_.li,ep.pil_surf(ep.paper_img(PAP['wr'][1],k[1],head=PAP['wr'][0]))); P_.lk=k
    P_.letp.o.hide_render=False; P_.let.location=(x+.1,y-2.45,3.16); P_.let.rotation_mode='QUATERNION'; P_.let.rotation_quaternion=(Matrix.Rotation(math.pi+.1,3,'Z')@Matrix.Rotation(-math.pi/2,3,'X')).to_quaternion()
def palm(T):
    P_=T.P
    if 'palm' not in P_.o:
        import toon; m=toon.D.materials['skin_hero']; s2=toon.D.materials['slv_hero']; g=toon.hand_grids('flat',False); p=P_.mk('palm',[m,s2],[(x[0],0) for x in g]+[(toon.sweep(__import__('numpy').array([[0,0,1.6],[0,0,.6],[0,0,.12]]),[.36,.32,.27],m=22),1)])
    from mathutils import Matrix
    e=Matrix(((0,0,-1),(1,0,0),(0,-1,0))).to_euler(); P_.put(P_.o['palm'],(-.80,-8.02,4.72),tuple(e),1.08); P_.put(P_.coins,(-.50,-8.02,4.86),(0,0,-1.57),.40)
if __name__=='__main__':
    n=len(SHOTS); print(n,'shots; film',round(END/60,2),'min; avg',round((END0-START)/n,2),'s; frames',round((END0-START)*24)); from collections import Counter; print(Counter(s['set'] for s in SHOTS))
