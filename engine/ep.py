"""Episode engine: a shot is {set, mood, cam, cast, ...}. Rooms are lit once per shot and projected back; people are live."""
import sys,os,time,json,math
from sets import *
import toon, sets
from people import Person,PEOPLE,EXPR
REST=dict(ek=None,ekL=None,ekR=None,mk=None,sk=0.,bags=0.,crease=0.,hatch=0.,band=0.,red=0.,puff=0.,drool=0.,gloom=0.,sweat=0.,lid=0.,low=0.,bl=0.,br=0.,ba=0.,bh=0.,mo=0.,mx=0.,my=0.,es=1.,ps=1.,oL=1.,oR=1.,bt=1.,blush=0.,tears=0.)      # a new face forgets the old one
from things import Things,place,MX
from places import EXPO,OUTDOOR,LIGHTS
import wonder,doorway,waitkit,land,coast,dream,skyworld,farland,waitland,hearland,hearkit,dropland,dropkit,speedland,speedkit,blinkland,blinkkit,darkland,darkkit
import fx,life,extras,hands,grasp,solid,walk,moving,vehicles,wonder
from acting import LOOPS,alive,tread,grown,yak
import acting as acting_
from poses import POSES
HERE=os.path.dirname(os.path.abspath(__file__))
def ez(x,k='s'):
    x=max(0,min(1,x))
    if k in 'bn': c=1.7 if k=='b' else .85; return 1+(c+1)*(x-1)**3+c*(x-1)**2
    if k=='l': return x
    if k=='o': return 1-(1-x)**3
    if k=='i': return x**3
    return x*x*(3-2*x)
NEU={**POSE,**FACE}
# ------------------------------------------------------------------ vocabulary of gestures (standing numbers) and faces
G=dict(
 rest=dict(aL=(-1.27,-.26,3.87),aR=(1.27,-.26,3.87),kL='relax',kR='relax',dL=None,dR=None,eL=(-.6,.9,-.35),eR=(.6,.9,-.35),rL=0,rR=0),
 point=dict(aR=(1.25,-2.0,6.0),kR='point',dR=(.15,-1,.06)), pointup=dict(aR=(1.35,-1.1,6.9),kR='point',dR=(.05,-.3,1)), chin=dict(aL=(-.62,-1.15,6.55),kL='fist',dL=(.25,.25,1),eL=(-.5,-.7,-1.)),
 shrug=dict(aL=(-1.75,-1.0,5.0),aR=(1.75,-1.0,5.0),kL='open',kR='open',dL=(-.8,-.5,.45),dR=(.8,-.5,.45)), plead=dict(aL=(-.75,-1.85,5.25),aR=(.75,-1.85,5.25),kL='open',kR='open',dL=(-.15,-.8,.6),dR=(.15,-.8,.6)),
 stop=dict(aR=(.95,-2.0,6.1),kR='open',dR=(.05,-.25,1)), grab=dict(aR=(.75,-2.05,5.7),kR='claw',dR=(-.1,-1,0)), hips=dict(aL=(-1.12,-.35,4.25),aR=(1.12,-.35,4.25),kL='fist',kR='fist',dL=(.8,.2,-.4),dR=(-.8,.2,-.4),eL=(-1,.5,.2),eR=(1,.5,.2)),
 wave=dict(aR=(1.75,-.7,7.5),kR='open',dR=(.25,-.1,1)), scared=dict(aL=(-.85,-1.4,5.8),aR=(.85,-1.4,5.8),kL='claw',kR='claw',dL=(.25,-.1,1),dR=(-.25,-.1,1)), head=dict(aL=(-1.25,-.55,7.65),aR=(1.25,-.55,7.65),kL='flat',kR='flat',dL=(.65,.2,.7),dR=(-.65,.2,.7),eL=(-1,-.2,-.4),eR=(1,-.2,-.4)),
 headone=dict(aR=(1.22,-.62,7.5),kR='flat',dR=(-.62,.15,.78),eR=(1,-.2,-.7)), pocket=dict(aR=(.80,-.85,4.45),kR='flat',dR=(-.6,-.2,-.7),eR=(1,.6,0)), wound=dict(aR=(.30,-.98,5.0),kR='flat',dR=(-1,-.1,-.1),eR=(1,.2,-.6)), chest=dict(aR=(.15,-1.05,5.75),kR='flat',dR=(-1,-.1,.35),eR=(1,.1,-.6)),
 knees=dict(cp=.62,aL=(-.62,-1.35,2.95),aR=(.62,-1.35,2.95),kL='flat',kR='flat',dL=(.05,-.4,-1),dR=(-.05,-.4,-1),hp=-.35), hold=dict(aL=(-1.13,-1.50,5.0),aR=(1.13,-1.50,5.0),kL='grip',kR='grip',dL=(.30,-.55,.80),dR=(-.30,-.55,.80),rL=1.25,rR=-1.25,eL=(-1,.3,-.7),eR=(1,.3,-.7),hp=.18),
 toss=dict(aR=(1.0,-1.55,5.4),kR='flat',dR=(0,-.9,.3)), up=dict(aL=(-1.2,-1.0,8.3),aR=(1.2,-1.0,8.3),kL='flat',kR='flat',dL=(.1,-.3,1),dR=(-.1,-.3,1)), fists=dict(aL=(-1.2,-.6,4.0),aR=(1.2,-.6,4.0),kL='fist',kR='fist'), pat=dict(aR=(.55,-2.0,6.0),kR='flat',dR=(-.1,-1,-.25)), touchface=dict(aR=(.72,-1.25,6.95),kR='flat',dR=(-.35,.3,1),eR=(1,-.4,-.7)),
 desk=dict(aL=(-.78,-1.72,4.87),aR=(.78,-1.72,4.87),kL='flat',kR='flat',dL=(.25,-1,.02),dR=(-.25,-1,.02)), lap=dict(aL=(-.55,-1.25,4.05),aR=(.55,-1.25,4.05),kL='relax',kR='relax',dL=(.5,-.8,-.3),dR=(-.5,-.8,-.3)), write=dict(cp=.42,hp=.30,aL=(-.85,-1.95,4.9),kL='flat',dL=(.4,-1,0),aR=(.35,-2.25,5.0),kR='point',dR=(-.25,-.7,-.6)))
F=dict(neutral=dict(ms=.1,mw=.22),happy=dict(ms=.9,mw=.32,bh=.2),grin=dict(ms=1.,mo=.45,mw=.32,bh=.4),laugh=dict(eye='happy',ms=1.,mo=.6,mw=.32,bh=.5),smirk=dict(ms=.7,mw=.24,mx=.07,oL=.72,oR=.72,bl=.6),
 worried=dict(ba=-.65,bh=.35,ms=-.45,mw=.18,oL=1.05,oR=1.05,ps=.88),scared=dict(ba=-.8,bh=.6,ms=-.45,mw=.17,wob=.6,oL=1.2,oR=1.2,es=1.07,ps=.66,sweat=.8,gloom=.45),terror=dict(ba=-.6,bh=.95,mo=.75,mw=.19,ms=-.1,oL=1.3,oR=1.3,es=1.14,ps=.48,sweat=1.,gloom=.8),shock=dict(bh=.9,ba=-.3,mo=.55,mw=.14,ms=-.05,oL=1.28,oR=1.28,es=1.1,ps=.6),
 angry=dict(ba=.9,bh=-.35,lid=-.34,oL=.82,oR=.82,ms=-.5,mw=.22),shout=dict(ba=-.2,bh=.6,mo=1.0,mw=.27,ms=.05,oL=1.2,oR=1.2,ps=.7),sad=dict(ba=-.95,bh=.25,oL=.72,oR=.72,ms=-.7,mw=.18,gy=-.4),think=dict(bl=.6,br=-.25,ms=-.15,mw=.16,mx=.05,gx=.5,gy=.4,oL=.9,oR=.8),resolve=dict(ba=.75,bh=-.25,oL=.88,oR=.88,lid=-.18,ms=-.3,mw=.22),tired=dict(oL=.62,oR=.62,ba=-.4,ms=-.35,mw=.18,gloom=.4),tender=dict(ba=-.55,bh=.3,ms=.6,mw=.22,oL=1.,oR=1.),confused=dict(bl=.75,br=-.3,ms=-.25,mw=.16,oL=1.05,oR=.95),annoyed=dict(oL=.62,oR=.62,ba=.35,bh=-.1,ms=-.35,mw=.2),closed=dict(eye='closed',ms=-.1,mw=.18),smug=dict(eye='closed',ms=.95,mw=.28,bh=.4),cry=dict(ba=-1.,bh=.4,oL=.85,oR=.85,ms=-.8,mw=.2,wob=.5,sweat=.35))
B=dict(stand=dict(),lean=dict(cp=.12),sit=dict(pz=-1.5,fL=(-.6,-1.35,0),fR=(.6,-1.35,0),cp=.08),bed=dict(pz=-.72,fL=(-.6,-1.45,.0),fR=(.6,-1.35,0),cp=.14),crouch=dict(pz=-1.75,fL=(-.75,-.7,0),fR=(.75,-.15,0),cp=.55,hp=-.25),fallen=dict(pz=-2.95,py=.2,cp=-.32,fL=(-.8,-2.4,0),fR=(.75,-2.0,.0),nL=(-.3,-.6,1),nR=(.3,-.6,1),uL=-.35,uR=-.2))
CAST=dict(hero=dict(),fut=dict(hurt=1.,top='#1A58BE',cloth='torn'),kab=dict(hair='messy',hairc='#2A1A12',top='#2F9E62',cloth='plain',hood=False,pants='#39405A',shoe='#E9E4D8'),kabc=dict(hair='messy',hairc='#2A1A12',top='#2F9E62',cloth='plain',hood=False,pants='#39405A',shoe='#E9E4D8',chappal=1),kab2=dict(hair='messy',hairc='#2A1A12',top='#1A58BE',cloth='torn',pants='#39405A',shoe='#E9E4D8',hurt=1.),
 mom=dict(hair='bun',hairc='#1E1210',top='#A8324A',cloth='plain',hood=False,pants='#E3C27A',shoe='#8A4B2A'),gud=dict(hair='pony',hairc='#4A2A16',top='#F2B632',cloth='plain',hood=False,pants='#C2477A',shoe='#FFFFFF'),
 dev=dict(hair='messy',hairc='#6B3F1D',top='#E0A326',cloth='plain',hood=False,pants='#3F4F3A',shoe='#8A5A2B'),sam=dict(hair='neat',hairc='#17171F',top='#F0E3C0',cloth='shirt',hood=False,pants='#5A4636',shoe='#6B4A33'),ria=dict(hair='pony',hairc='#2B1A14',top='#D9534F',cloth='plain',hood=False,pants='#3B4A6B',shoe='#C94C4C'),zoya=dict(hair='bob',hairc='#1B1420',top='#7A4FA3',cloth='plain',hood=False,pants='#2E2A3F',shoe='#D8D3E8'))
FX=dict(sam=dict(glass=1),dev=dict(freckle=1),ria=dict(lash=1),zoya=dict(lash=1),mom=dict(lash=1),gud=dict(lash=1)); SC=dict(mom=1.13,gud=.66)
MAINS={'boy','close','mother','father','grandpa','grandma','sister','best','cool','nerd','sporty','rocker','chef'}
DIM={'dim','black','dark','door'}
PH={}
def look_up(name,k):
    """a pose by name: this person's own, else anybody's who has one"""
    return POSES.get(k,{}).get(name) or next(v[name] for v in POSES.values() if name in v)
def words(spec,sit,fd=None):
    """'g:plead f:sad' or a dict -> pose numbers; arms given for standing people drop with the hips"""
    out={}
    for w in (spec if isinstance(spec,(list,tuple)) else [spec]):
        if isinstance(w,dict): out.update(w); continue
        for x in w.split():
            k,v=x.split(':'); out.update({'g':G,'f':fd or F,'b':B}[k][v])
    if sit:
        for a in('aL','aR'):
            if a in out: out[a]=(out[a][0],out[a][1],out[a][2]+sit)
    return out
FACEKEYS=[k for k in FACE if k not in('gx','gy','t','hurt','fx','fy')]
def track(base,K,t,sit,fd=None):
    cur=dict(base)
    for t0,d,to,*e in K:
        if t<t0: break
        f=ez((t-t0)/d if d>0 else 1,e[0] if e else 'n' if fd else 's'); isf=isinstance(to,str) and 'f:' in to; to=words(to,sit,fd)
        if isf:   # a new expression replaces the whole old one
            for k in FACEKEYS:
                if k not in to and k not in('freckle','lash','glass'): to[k]=FACE[k]
        for a,b in to.items():
            c=cur.get(a,NEU.get(a))
            if a in('kL','kR') and isinstance(b,str) and c is not None: cur[a]=hands.mixed(c,b,f)      # fingers move from shape to shape
            elif isinstance(b,str) or b is None or c is None: cur[a]=b
            elif isinstance(b,tuple): cur[a]=tuple(p+(q-p)*f for p,q in zip(c,b))
            else: cur[a]=c+(b-c)*f
    return cur
def gait(p,t,run,ph=0):
    w=(9.4 if run else 6.0)*t+ph; s=math.sin; c=math.cos; A,L=(1.75,1.25) if run else (.95,.42)
    p.update(fL=(-.42,-A*c(w)*(1.),max(0,-s(w))*L),fR=(.42,A*c(w),max(0,s(w))*L),uL=(.8 if run else .3)*max(0,-s(w-.6)),uR=(.8 if run else .3)*max(0,s(w-.6)),tL=-.08,tR=.08,pz=-(.42 if run else .16)+(.26 if run else .07)*abs(s(w+.4)),cl=p.get('cl',0)+.05*c(w),ct=p.get('ct',0)+(.30 if run else .12)*c(w))
    if run: p.update(cp=.34+p.get('cp',0),aL=(-1.05,-.2+1.35*c(w),5.0+.45*max(0,-c(w))),aR=(1.05,-.2-1.35*c(w),5.0+.45*max(0,c(w))),kL='fist',kR='fist',dL=(.1,-.8,.4),dR=(-.1,-.8,.4),eL=(-.5,1,-.5),eR=(.5,1,-.5),hp=p.get('hp',0)-.12)
    elif not p.get('_arms'): p.update(aL=(-1.22,-.2+.62*c(w),3.98),aR=(1.22,-.2-.62*c(w),3.98))
_FL={}
def film_len(e,id):
    f=f'{e.vdir}/{id}.wav'
    if f not in _FL: import soundfile as sf; _FL[f]=sf.info(f).duration if os.path.exists(f) else 0
    return _FL[f]
class Ep:
    def __init__(e,shots,voices,vdir,cams=None): e.S=shots; e.V=voices; e.vdir=vdir; e.env={}; e.C={int(k):v for k,v in json.load(open(cams)).items()} if cams and os.path.exists(cams) else {}
    def mouth(e,id,t):
        if os.environ.get('DRAFT') and not os.path.exists(f'{e.vdir}/{id}.wav'): return 0.   # stills before the voices are ready
        if id not in e.env:
            import soundfile as sf
            fn=f'{e.vdir}/{id}.wav'
            a,sr=sf.read(fn); h=sr//24; v=np.array([np.sqrt((a[i*h:(i+1)*h]**2).mean()) for i in range(len(a)//h+1)]); v/=np.percentile(v,90)+1e-6; e.env[id]=np.convolve(v,[.2,.6,.2],'same')
        i=int((t-e.V[id])*24+.01); v=e.env[id]; return float(min(1.,v[i])) if t>=e.V[id]-1e-6 and i<len(v) else 0.
    LATE=dict(hp=.05,hl=.05,ht=.05,hx=.05,hy=.05,hz=.05,aL=.025,aR=.04,dL=.06,dR=.075,kL=.06,kR=.075,eL=.03,eR=.04)
    def beats(e,p,a,u,D,FD):
        """beat=[(when, dict(f='laughing',aR=...,kR='open',cp=...)), ...]  when: share of the shot (0..1). The body snaps into the next pose in a fifth of a second:
        a little back first, a little too far, then it stands. The hips go first, then the arms, the head and the fingers follow. Held poses, no gliding."""
        from toon import POSE
        for q0,to in a['beat']:
            t0=q0*D; dur=to.get('dur',.23); x=u-t0
            if x<=-.05: break
            new={**{k_:v for k_,v in REST.items() if p.get(k_,v)!=v},**{k_:v for k_,v in FD[to['f']].items()},**{k_:v for k_,v in to.items() if k_ not in('f','dur')}} if 'f' in to else {k_:v for k_,v in to.items() if k_!='dur'}
            for k_,v in new.items():
                y=(x-e.LATE.get(k_,0.))/dur
                if k_ in POSE and not isinstance(v,str) and v is not None:
                    f=0. if y<=0 else -.07*math.sin(math.pi*y/.22) if y<.22 else 1. if y>=1.35 else (lambda r:1+2.35*r**3+1.35*r**2)(min(1.,(y-.22)/1.13)-1.); o=p.get(k_,POSE[k_]); o=POSE[k_] if o is None else o
                    if o is None: p[k_]=v if y>.3 else None
                    elif hasattr(v,'__len__'): p[k_]=tuple(i_+(j_-i_)*f for i_,j_ in zip(o,v))
                    else: p[k_]=o+(v-o)*f
                elif k_ in('kL','kR'): p[k_]=hands.mixed(p.get(k_,'relax'),v,max(0.,min(1.,y)))
                elif y>.12: p[k_]=v
            y=x/dur; p['sq']=p.get('sq',0)+(.030*math.sin(math.pi*y/.3) if 0<y<.3 else -.026*math.sin(math.pi*(y-.3)/.6) if .3<=y<.9 else .010*math.sin(math.pi*(y-.9)/.7) if .9<=y<1.6 else 0.)
        return p
    def acting(e,s,k,u,q,t):
        a=s['cast'][k]; b=a.get('b','stand'); new=k in PEOPLE; fd=EXPR if new else F; base=dict(FX.get(k,{})); base.update(B.get(b,{})); sit=B.get(b,{}).get('pz',0) if b in('sit','bed','crouch','fallen') else 0
        base.update(words('g:rest',sit)); base.update(words(a.get('g',{}) if not isinstance(a.get('g'),str) else ' '.join('g:'+x for x in a['g'].split()),sit)); ps=look_up(a['pose'],k) if a.get('pose') else None
        if ps: base.update({x:v for x,v in ps['p'].items() if x not in('rot','z')}); base['_arms']=1
        base.update(fd[a.get('f',ps['f'] if ps else 'neutral')]); base.update(a.get('p',{})); 
        if a.get('g'): base['_arms']=1
        D_=s['t1']-s['t0']; K=[(x[0]*D_ if x[0]<=1 and not a.get('sec') else x[0],*x[1:]) for x in a.get('k',[])]; p=track(base,K,u,sit,EXPR if new else None); i=sum(map(ord,k))
        if new and a.get('beat'): e.beats(p,a,u,D_,EXPR)
        if a.get('mv'):   # walks or runs from `at` to `to`
            if new and s.get('life') and (a.get('v') or a.get('to') or a.get('stair')): walk.gait(p,k,a,q,D_,i)
            else: gait(p,tread(s,a,k,u,D_) if new and (a.get('v') or a.get('to')) else t if not s.get('slow') else s['t0']+u*s['slow'],a['mv']=='run',i%6)
        if new and a.get('seat') is not None: walk.seat(p,k,a,q,D_)
        if new and a.get('trip'): acting_.trip(p,a['trip'],u,D_,t)
        if s.get('wind'): w_=s['wind']; p['_wind']=(.30*w_*(.7+.5*math.sin(t*5.3+i)),.35*w_*(.6+.4*math.sin(t*7.7+i)))
        for w in range(6):   # blinks, irregular
            tb=.5+w*(2.3+(i*(w+3)%7)*.27)+(i%5)*.22-(s['t0']*1.7%1.9)
            if tb<=u<tb+.17 and p.get('eye','open')=='open' and not s.get('slow') and D_>1.25: z=(.45,.02,.02,.55)[min(3,int((u-tb)*24+.01))]; p['oL']=min(p.get('oL',1),z); p['oR']=min(p.get('oR',1),z)
        if a.get('say'):
            for id in a['say'].split():
                m=e.mouth(id,t)
                if new and p.get('mk') in('sad','wavy','wail','gnash','pout') and e.V.get(id,1e9)-.04<t<e.V.get(id,1e9)+film_len(e,id): p.update(mk=None,ms=-.62,mo=0,mw=max(.20,p.get('mw',.2)))   # sad people speak with a sad mouth
                if m>.06: p['mo']=max(.08,m*a.get('loud',.7)); p['cp']=p.get('cp',0)+.03*m; p['hp']=p.get('hp',0)-.05*m; p['mw']=p.get('mw',.3)*(.85+.25*((int(t*24)*5)%4)/3); p['wob']=0; p['mk']=None
        sh=a.get('shake',0)
        if sh: p['hx']=p.get('hx',0)+.014*sh*math.sin(t*50); p['cp']=p.get('cp',0)+.006*sh*math.sin(t*43)
        if new:
            yak(p,a,u,q,D_); alive(p,s,dict(a,gaze=0) if a.get('look') is not None and s.get('life') else a,k,u,t,D_,i)
            if s.get('life'): life.live(e,s,k,p,a,u,q,D_,t)
        elif not a.get('mv') and a.get('b','stand')=='stand': w=math.sin(t*.55+i*1.7); p['px']=p.get('px',0)+.13*w; p['cl']=p.get('cl',0)-.035*w; p['ct']=p.get('ct',0)+.05*math.sin(t*.4+i); p['pz']=p.get('pz',0)-.05*abs(w)
        br=2.6 if not a.get('pant') else 9.; am=.012 if not a.get('pant') else .035
        p['cp']=p.get('cp',0)+am*math.sin(t*br+i); p['hz']=p.get('hz',0)+am*math.sin(t*br-.5+i); p['hl']=p.get('hl',0)+.018*math.sin(t*1.3+i); p['t']=t; return p
    def carrier(e,s,a,u,q):
        """the place in or on something that moves, as a matrix"""
        o,w=a['in']
        if hasattr(o,'seat') and isinstance(w,str): return o.seat(w,q,s['t1']-s['t0'])[0]
        M=o.mat(q,s['t0']+u) if hasattr(o,'afloat') or not hasattr(o,'seat') else o.mat(q,s['t1']-s['t0'])[0]; return M@Matrix.Translation(Vector(w))
    def root(e,s,k,u,q):
        a=s['cast'][k]; x,y=a.get('at',(0,0)); z=a.get('z',0); r=a.get('rot',0)
        if a.get('in'):      # sits in a car, stands on a boat: 'in':(vehicle, seat name or (x,y,z))
            M=e.carrier(s,a,u,q); v=M.translation; return v.x,v.y,v.z+a.get('z',0),math.atan2(M[1][0],M[0][0])+a.get('rot',math.pi/2)
        if a.get('stair'): x,y,r_,_,_=walk.way(a,q,s['t1']-s['t0']); return x,y,a.get('z',0)+(walk.stairk(a,q,s['t1']-s['t0'])-.5)*walk.RISE,r_ if a.get('rot') is None else r
        if k in PEOPLE and a.get('mv') and s.get('life') and (a.get('v') or a.get('to')):
            x,y,r_,_,_=walk.way(a,q,s['t1']-s['t0']); r=r_ if a.get('rot') is None else r
        elif a.get('v'):   # walking at a steady pace, however long the line turns out
            D=s['t1']-s['t0']; vx,vy=a['v']; x+=vx*q*D; y+=vy*q*D
            if a.get('rot') is None: r=math.atan2(vx,-vy)
        if a.get('to') and not (k in PEOPLE and a.get('mv') and s.get('life')):
            f=ez(q,a.get('ease','l')); X,Y=a['to']; 
            if a.get('rot') is None: r=math.atan2(X-x,-(Y-y))
            x+=(X-x)*f; y+=(Y-y)*f
        if 'zto' in a: z+=(a['zto']-z)*ez(q,a.get('zease','s'))
        return x,y,z,r
    def head(e,s,k,q=.5):
        a=s['cast'][k]; x,y,z,r=e.root(s,k,q*(s.get('t1',1)-s.get('t0',0)),q); b=B.get(a.get('b','stand'),{}); h=7.75+b.get('pz',0); sc=a.get('sc',SC.get(k,1))
        if k in PEOPLE: o=PEOPLE[k]; q_=o['b']; h=3.82*q_['leg']+2.45*q_['tor']+q_.get('neck',1.30)+(b.get('pz',0) or (look_up(a['pose'],k)['p'].get('pz',0) if a.get('pose') else 0))*q_['leg']; sc=o['sc']*a.get('sc',1)
        return Vector((x+math.sin(r)*.2*0,y,z+h*sc)),r
    def cam(e,s,q,t=0):
        c=s['cam']; k=e.C.get(s['i'])
        if k:   # the director's move: a curve, the point looked at, and the lens, never quite at rest
            f=.55*q+.45*ez(q) if k.get('e','s')=='s' else q; a,m,b=map(Vector,k['p']); m=m*2-(a+b)/2; f_=max(0,min(1,f)); return a*(1-f_)**2+m*2*f_*(1-f_)+b*f_*f_,Vector(k['t'][0]).lerp(Vector(k['t'][1]),f_),k['l'][0]+(k['l'][1]-k['l'][0])*f_,dict(fs=k['fs'],roll=k.get('roll',0))
        if c[0]=='abs':
            _,l0,l1,t0,t1,lens,*o=c; o=o[0] if o else {}; f=ez(q,o.get('e','s')); L=lambda a,b:Vector(a).lerp(Vector(b),f); return L(l0,l1),L(t0,t1),lens,o
        if c[0]=='pov':   # over your own hands, at the letter
            x,y,z,r=e.root(s,c[1],0,.5); o=c[2] if len(c)>2 else {}; pw,nn,up=e.paper(s,c[1]); d0,d1=o.get('d',(3.0,2.45)); u=o.get('u',0); x0=o.get('x',0); rt=Vector((-math.cos(r),-math.sin(r),0)); d=d0+(d1-d0)*ez(q); a=pw+up*u+rt*x0; return a+nn*d,a,o.get('lens',35),o
        who,az,dist,dz,lens,*o=c; o=o[0] if o else {}; h,r=e.head(s,who,o.get('q',.5)); f=ez(q,o.get('e','s')); a=r+math.radians(az+o.get('orbit',0)*(f-.5)); d=1.4*dist*(1-o.get('push',.07)*f); dv=Vector((math.sin(a),-math.cos(a),0)); rt=Vector((math.cos(a),math.sin(a),0))
        tg=h+Vector((0,0,o.get('tz',-.35)))+rt*o.get('tx',0); 
        if 'at2' in o: h2,_=e.head(s,o['at2']); tg=tg.lerp(h2+Vector((0,0,o.get('tz',-.35))),o.get('mix',.5))
        return h+dv*d+Vector((0,0,dz))+rt*o.get('cx',0),tg,lens,o
    def paper(e,s,k):
        x,y,z,r=e.root(s,k,0,.5); sit=B.get(s['cast'][k].get('b','stand'),{}).get('pz',0); PT=.60; R=Matrix.Rotation(r,3,'Z'); return Vector((x,y,z))+R@Vector((0,-1.80,5.72+sit)),R@Vector((0,math.cos(PT),math.sin(PT))),R@Vector((0,-math.sin(PT),math.cos(PT)))
OV=1.3
def paper_img(L,p=1,h=1331,glow=False,head=None):
    """L: [(text, colour b/r, size)] ; the last red line writes itself with p"""
    w=1024; bg=(250,246,232); im=PI.new('RGB',(w,h),bg); d=ImageDraw.Draw(im)
    for y in range(210,h,88): d.line((0,y,w,y),fill=(176,200,226),width=4)
    d.line((120,0,120,h),fill=(232,140,140),width=5)
    for y,k in((h//3,226),(2*h//3,232)): d.line((0,y,w,y),fill=(k-20,k-24,k-40),width=7); d.line((0,y+7,w,y+7),fill=(255,253,244),width=5)
    if head: d.text((560,60),head,font=FT('kalam-latin-700',118),fill=(28,48,140))
    red=[x for x in L if x[1]=='r']; W_=[ImageDraw.Draw(im).textlength(x[0],font=FT('kalam-latin-700',x[2])) for x in red]; done=p*sum(W_); y=235 if head else 120; j=0
    for tx,c,sz in L:
        f=FT('kalam-latin-700',sz); l=PI.new('L',(w,h),0); ImageDraw.Draw(l).text((158,y),tx,font=f,fill=255)
        if c=='r': cut=max(0,min(1,(done-sum(W_[:j]))/W_[j])); l.paste(0,(int(158+cut*(W_[j]+12)),0,w,h)); j+=1
        im=PI.composite(PI.new('RGB',(w,h),(150,14,20) if c=='r' else (28,48,140)),im,l); y+=int(sz*1.28)
    return im
def pil_surf(im): a=np.asarray(im.convert('RGBA'))[...,[2,1,0,3]].copy(); return cairo.ImageSurface.create_for_data(bytearray(a.tobytes()),cairo.FORMAT_ARGB32,*im.size)
def paper_grid(w,h,curl=.12,fold=.05,n=19,t=.012):
    k=11; z=np.linspace(-h/2,h/2,n); x=np.concatenate([np.linspace(-w/2,w/2,k),np.linspace(w/2,-w/2,k)]); G_=np.zeros((n,2*k,3)); UV=np.zeros((n,2*k,2)); v=z/h+.5; y=curl*(v-.5)**2+fold*np.abs(((v*3)%1)-.5); G_[...,0]=x; G_[...,2]=z[:,None]; G_[:,:k,1]=(y-t)[:,None]; G_[:,k:,1]=(y+t)[:,None]; UV[:,:k,0]=np.linspace(.004,.996,k); UV[:,k:,0]=np.linspace(.99,.985,k); UV[...,1]=np.clip(v,.004,.996)[:,None]; UV[:,k:,1]=.02; return G_,UV
def bx(c,s,b=.12,m=28,ex=7.):
    """rounded cartoon box as one closed sweep along z"""
    x,y,z=c; a,b_,h=s; P=np.array([[x,y,z-h/2],[x,y,z-h/2+b],[x,y,z+h/2-b],[x,y,z+h/2]]); k=np.array([1-b/max(a,.01),1,1,1-b/max(a,.01)]); g=sweep(P,a/2*k,b_/2*k,m,side=(1,0,0),cap=(.02,.02),ex=ex); return g
class Props:
    def __init__(P):
        T=toon.toon; P.o={}; P.let=empty('let'); P.li=image('tex_let',8,8); P.li=put_image(P.li,pil_surf(paper_img([]))); P.letp=Part('letter',P.let,[T('paperm',lin('#FBF6E6'),lin('#D9D2C8'),-.5,.3,img=P.li)]); g,u=paper_grid(2.,2.6); P.letp.set([(g,0,u,.55)]); P.lk=None
        red=T('ballm',lin('#C62A24'),lin('#7C1420'),-.05,.05,rim=.5,rimc=(1.,.45,.35)); crm=T('seam',(.92,.88,.80),(.6,.55,.55)); R=.42; a=np.linspace(0,math.tau,41); P.ball=P.mk('ball',[red,crm],[(blob((0,0,0),R,n=24,m=36),0)]+[(sweep(np.stack([np.cos(a)*R*.985,np.sin(a)*R*.985,a*0+q],1),.022,m=8,side=(0,0,1),cap=(0,0)),1,None,0) for q in(-.07,.07)])
        P.balloon=P.mk('balloon',[T('blnm',lin('#E8322C'),lin('#9C1626'),-.1,.08,rim=.8,rimc=(1.,.6,.55)),T('strg',(.9,.9,.9),(.6,.6,.6))],[(blob((0,0,0),(1.05,1.05,1.25),n=26,m=36),0),(blob((0,0,-1.32),(.16,.16,.12),n=8,m=12),0),(sweep(np.array([[.12*math.sin(i*.9),0,-1.4-i*.34] for i in range(12)]),.022,m=6),1,None,.5)])
        rub=T('rub',(.03,.03,.04),(.012,.012,.018)); blu=T('cyc',lin('#2E86E8'),lin('#154A96'),-.1,.05,rim=.6,rimc=(.6,.85,1.)); met=T('met',(.72,.74,.78),(.36,.38,.44)); g=[]
        for x in(-2.0,2.0):
            c=np.stack([x+np.cos(a)*1.25,a*0,1.32+np.sin(a)*1.25],1); g.append((sweep(c,.11,m=10,side=(0,1,0),cap=(0,0)),0)); g+= [(sweep(np.array([[x,0,1.32],[x+math.cos(b)*1.2,0,1.32+math.sin(b)*1.2]]),.02,m=6,side=(0,1,0)),2,None,.3) for b in np.arange(8)/8*math.tau]
        for q in(((-2,0,1.32),(-.2,0,1.3)),((-2,0,1.32),(-.75,0,3.0)),((-.2,0,1.3),(-.85,0,3.3)),((-.2,0,1.3),(1.45,0,3.0)),((-.75,0,3.0),(1.4,0,3.1)),((2,0,1.32),(1.35,0,3.7))): g.append((sweep(np.array(q,float),.10,m=12,side=(0,1,0)),1))
        g+=[(blob((-.9,0,3.5),(.55,.24,.16),n=10,m=16),0),(sweep(np.array([[1.35,-.85,3.95],[1.4,-.3,3.8],[1.4,.3,3.8],[1.35,.85,3.95]]),.075,m=10,side=(1,0,0)),2),(bx((1.95,0,3.35),(.75,1.1,.7)),2)]; P.cyc=P.mk('cycle',[rub,blu,met],g)
        gl=T('glassf',(.03,.03,.05),(.012,.012,.02)); ln=T('lens',lin('#CFEAF6'),lin('#9CC8DE'),.0,.3); g=[]
        for s in(-1,1): c=np.stack([s*.42+np.cos(a)*.33,a*0,np.sin(a)*.33],1); g+=[(sweep(c,.045,m=8,side=(0,1,0),cap=(0,0)),0,None,.4),(sweep(np.array([[s*.42,-.012,0],[s*.42,.012,0]]),.30,m=24,side=(1,0,0),cap=(.01,.01)),1,None,.2),(sweep(np.array([[s*.75,0,.05],[s*.80,.5,.03],[s*.76,1.0,-.08]]),.035,m=8),0,None,.4)]
        g.append((sweep(np.array([[-.1,0,.06],[0,0,.12],[.1,0,.06]]),.04,m=8,side=(0,1,0)),0,None,.4)); ck=T('ckl',(.93,.97,1.),(.8,.86,.9)); blk=T('crk',(.02,.02,.03),(.02,.02,.03))
        for q in(((-.60,.20),(-.44,.04),(-.30,-.20)),((-.44,.04),(-.22,.12)),((-.44,.04),(-.62,-.10)),((-.40,.0),(-.36,.24))): g.append((sweep(np.array([[x,-.03,z] for x,z in q]),.013,m=6,side=(0,1,0)),3,None,0))
        P.spec=P.mk('spec',[gl,ln,ck,blk],g)
        # the truck: +x is forward
        og=T('trk1',lin('#E8742A'),lin('#9E3F16'),.02,.05,rim=.5,rimc=(1.,.75,.4)); bl=T('trk2',lin('#2557A7'),lin('#12305F'),.02,.05,rim=.4); ye=T('trk3',lin('#F4C233'),lin('#A87A12'),.02,.05); wn=T('trk4',lin('#5E8CA6'),lin('#2C4A5E'),.2,.3); lt=T('trk5',(1.,.95,.72),(1.,.85,.5)); im=PI.new('RGB',(1000,160),(244,194,51)); d=ImageDraw.Draw(im); d.text((60,18),'HORN  OK  PLEASE',font=FT('latin',98),fill=(160,24,24))
        g=[(bx((-5.4,0,5.6),(15,7.4,7.2),.2),0),(bx((-5.4,0,9.4),(15.4,7.8,.5)),2),(bx((-5.4,0,2.1),(15.4,7.8,.7)),2),(bx((5.4,0,5.0),(5.6,7.0,6.6),.5,ex=5.),1),(bx((5.2,0,8.7),(5.8,7.2,.9),.3),2),(bx((8.05,0,6.3),(.35,5.8,2.6)),3),(bx((5.8,0,6.4),(2.6,7.15,2.2)),3),(bx((8.25,0,2.3),(.7,7.4,.9)),2),(bx((8.2,0,3.7),(.4,3.6,1.5)),4 if 0 else 2)]
        for y in(-2.7,2.7): g.append((blob((8.3,y,3.6),(.3,.62,.62),n=12,m=20),4))
        for i in range(5): g.append((bx((-11+i*2.8,0,5.6),(.35,7.7,6.8)),2))
        for x in(5.2,-6.5,-10): 
            for y in(-3.4,3.4): g.append((sweep(np.array([[x,y-.55,1.5],[x,y+.55,1.5]]),1.5,m=30,side=(1,0,0),cap=(.2,.2)),5)); g.append((sweep(np.array([[x,y-.62,1.5],[x,y+.62,1.5]]),.6,m=20,side=(1,0,0),cap=(.2,.2)),2))
        P.truck=P.mk('truck',[og,bl,ye,wn,lt,rub],g); tf=toffee=None
        P.shoes=P.mk('shoesp',[T('shw',(.93,.93,.95),(.6,.61,.76)),T('shk',lin('#E9E4D8'),lin('#A9A294'))],[(x[0]+np.array([s*.42,0,0]),*x[1:]) for s in(-1,1) for x in shoe_grids()])
        P.coins=P.mk('coins',[T('coin',lin('#E2A92C'),lin('#94651A'),.1,.2),T('tof',lin('#F0467A'),lin('#A01C48'),-.1,.1)],[(sweep(np.array([[x,y,.02],[x,y,.09]]),r,m=26,side=(1,0,0),cap=(.05,.05)),0,None,.35) for x,y,r in((-.5,.1,.28),(-.15,-.35,.24),(.05,.25,.26))]+[(blob((.62,-.05,.14),(.26,.15,.13),n=12,m=18),1,None,.45)]+[(sweep(np.array([[.62+s*.25,-.05,.14],[.62+s*.46,-.05+.02,.15]]),[.05,.17],[.05,.05],m=10,side=(0,1,0),cap=(.1,.1)),1,None,.45) for s in(-1,1)])
        P.pen=P.mk('pen',[T('penm',lin('#1C3FA8'),lin('#0E2262')),T('pent',(.05,.05,.07),(.03,.03,.04))],[(sweep(np.array([[0,0,.2],[0,0,1.5]]),.06,m=12),0,None,.5),(sweep(np.array([[0,0,0],[0,0,.22]]),[.012,.055],m=12),1,None,.5)])
        ckm=T('ckh',(.012,.014,.03),(.012,.014,.03)); cr=T('ckr',lin('#D6322B'),lin('#D6322B')); P.hands=Part('ckhands',empty('ck'),[ckm,cr]); P.clock(dict(clock=(0,0,0),cr=1.),10,14,0)
        m=toon.new('shadowm'); t=[n for n in m.t.nodes if n.bl_idname=='ShaderNodeOutputMaterial'][0]; tr=m.n('BsdfTransparent'); tc=m.n('TexCoord'); gr=m.n('TexGradient',gradient_type='SPHERICAL'); m.l(tc.outputs['Object'],gr.inputs[0]); rp=m.ramp(gr.outputs[0],[(.0,(1,1,1)),(.55,(.52,.50,.60)),(1.,(.38,.36,.48))]); m.l(rp,tr.inputs[0]); m.l(tr.outputs[0],t.inputs[0]); P.sh=[]
        for i in range(48): o=mesh('bs%d'%i,[(math.cos(b)*1.,math.sin(b)*1.,0) for b in np.arange(32)/32*math.tau],[tuple(range(32))],m.m); P.sh.append(o)
        pm=toon.new('paneg'); t=[n for n in pm.t.nodes if n.bl_idname=='ShaderNodeOutputMaterial'][0]; em=pm.n('Emission'); em.inputs[0].default_value=(.75,.90,1.,1); tr=pm.n('BsdfTransparent'); mx=pm.n('MixShader'); uv=pm.n('UVMap'); sp=pm.n('SeparateXYZ'); pm.l(uv.outputs[0],sp.inputs[0]); ad=pm.n('Math',operation='ADD'); pm.l(sp.outputs[0],ad.inputs[0]); pm.l(sp.outputs[1],ad.inputs[1]); pp=pm.n('Math',operation='PINGPONG'); pm.l(ad.outputs[0],pp.inputs[0]); pp.inputs[1].default_value=.5; mu=pm.n('Math',operation='MULTIPLY'); pm.l(pp.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=2.
        st=pm.ramp(mu.outputs[0],[(.0,(.10,)*3),(.40,(.10,)*3),(.42,(.34,)*3),(.62,(.34,)*3),(.64,(.10,)*3),(.70,(.10,)*3),(.72,(.26,)*3),(.78,(.26,)*3),(.80,(.10,)*3)]); pm.l(st,mx.inputs[0]); pm.l(tr.outputs[0],mx.inputs[1]); pm.l(em.outputs[0],mx.inputs[2]); pm.l(mx.outputs[0],t.inputs[0]); P.pane=quad('pane',[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],pm.m)
    def mk(P,n,mats,g): e=empty(n); p=Part(n,e,mats); p.set(g); p.root=e; P.o[n]=p; return p
    def all(P): return P.t.all()+[P.letp.o,P.hands.o,P.pane,*P.sh]+[p.o for p in P.o.values()]
    def hide(P):
        P.t.hide()
        for o in P.all(): o.hide_render=True
    def put(P,p,loc,rot=(0,0,0),s=1.): p.o.hide_render=False; p.root.location=loc; p.root.rotation_mode='XYZ'; p.root.rotation_euler=rot; p.root.scale=(s,)*3 if not hasattr(s,'__len__') else s
    def clock(P,W,h,mi,s):
        c=np.array(W['clock']); k=W['cr']/1.45; g=[]; f_=W.get('cdir',1); O=np.array([1,1,1]) if f_>0 else np.array([-1,-1,1])
        for a,L,w,d,mt,b in(((h%12+mi/60)/12,.72,.060,.10,0,.12),(mi/60,1.12,.045,.13,0,.15),(s/60,1.20,.018,.17,1,.26)): a*=math.tau; u=np.array([-math.sin(a),0,math.cos(a)])*k; g.append((sweep(np.linspace(c+[0,d,0]-u*b,c+[0,d,0]+u*L,4),w*k,.02,m=8,side=(math.cos(a),0,math.sin(a))),mt,None,0))
        g.append((blob(c+[0,.19,0],(.10*k,.05,.10*k),n=8,m=14),1,None,0)); P.hands.set([((x[0]-c)*O+c,*x[1:]) for x in g]); P.hands.o.hide_render=False
def grow(im,j,px=9):
    """near things are made a little fatter in the depth map, so their soft edges never get painted on the wall behind"""
    from scipy.ndimage import minimum_filter
    w,h=im.size; a=np.empty(w*h*4,'f4'); im.pixels.foreach_get(a); d=a.reshape(h,w,4)[...,0]; d=np.where(d<.02,1e4,d); m=minimum_filter(d,px); d=np.where(d-m>.05*d+.12,m,d); D.images.remove(im)
    v=np.where(d>9e3,1e-7,1/(d*1.015+.10)).astype('f4'); v[:4]=v[-4:]=1e6; v[:,:4]=v[:,-4:]=1e6; a=np.ones((h,w,4),'f4'); a[...,3]=v
    o=D.images.new('z%d_%d'%(j,int(time.time()*1e3)%10**7),w,h,alpha=True,float_buffer=True,is_data=True); o.alpha_mode='CHANNEL_PACKED'; o.pixels.foreach_set(a.ravel()); o.update(); return o
class Stage:
    def __init__(T,ep,setname):
        [x.clear() for x in(toon.LN,toon.TN,toon.USERS,toon.IMG,toon.OLD)]; reset(); T.ep=ep; T.set=setname; T.W=SETS[setname][0](); T.P=Props(); T.P.t=Things(); T.C={}; T.live_=False
        for s in ep.S:
            if s.get('set')==setname:
                for k in s['cast']:
                    if k not in T.C: T.C[k]=Person(k) if k in PEOPLE else Char(k,**CAST[k])
    def apply(T,s,t,plate=False):
        e=T.ep; u=t-s['t0']; q=u/(s['t1']-s['t0']); loc,tgt,lens,o=e.cam(s,q,t); sh=s.get('hand',.012); loc=loc+Vector((sh*math.sin(t*1.9),sh*math.sin(t*1.3+1),sh*math.sin(t*1.6+2))); toon.CAM[0]=tuple(loc); toon.LW[0]=.055
        T.tgt=tuple(tgt); look(T.W['cam'],loc,tgt,lens,roll=o.get('roll',0)); cd=(loc-tgt).normalized(); side=s.get('L',{'cls':(-.42,.0,.62),'cor':(-.42,.0,.62),'bed':(-.55,-.15,.45),'str':(-.35,-.30,.70),**LIGHTS}[T.set]); set_light(cd*.80+Vector(side)); m=s.get('mood','day'); set_tint(s.get('tint',(.62,.70,.98) if m=='dark' else (.20,.22,.34) if m=='black' else (.80,.84,.98) if m in DIM else (.98,.92,.86) if m=='lamp' else (1,.95,.88) if m=='gold' else (1.,.90,.88) if m=='dusk' else (.92,.92,.97) if m=='sad' else (.78,.84,1.) if m=='night' else (1,1,1)))
        P=T.P; P.hide(); D_=s['t1']-s['t0']; j=0; T.fx=[]; T.beams=[]; T.glows=list(s.get('glows',[]))
        if 'clock' in T.W: P.clock(T.W,*s.get('clock',(10,14)),int(t*1.0)%60)   # a clock in the room always has its hands
        for k,c in sorted(T.C.items(),key=lambda x:(bool(s['cast'].get(x[0],{}).get('ride')),bool(s['cast'].get(x[0],{}).get('touch')) or any(z_.get('of') for z_ in s['cast'].get(x[0],{}).get('take',[])))):   # who stands on a hand comes after the hand
            on=k in s['cast'] and not T.blocks(s,k,loc,q); c.vis(on)
            if not on: continue
            a=s['cast'][k]; p=e.acting(s,k,u,q,t); p0=e.acting(s,k,max(0,u-.07),q,t-.07) if not plate else p; p['sw']=max(-.6,min(.6,-(p.get('cl',0)-p0.get('cl',0)+.5*(p.get('ct',0)-p0.get('ct',0)))*6+.05*math.sin(t*2.1))); p['swy']=max(-.5,min(.8,(p.get('cp',0)-p0.get('cp',0))*4)); wd_=p.pop('_wind',None); p.update(sw=max(-.9,min(.9,p['sw']+wd_[0])),swy=max(-.6,min(.9,p['swy']+wd_[1]))) if wd_ else None; x,y,z,r=e.root(s,k,u,q); p['z']=p.get('z',0)+z
            p.update(x=x,y=y,rot=r,sc=grown(a,u,q,D_) if k in PEOPLE else a.get('sc',SC.get(k,1))); zz=p['sc'] if k in PEOPLE else 1
            if a.get('ride'):   # standing on somebody's palm: ('mother','R',(dx,dy,dz))
                w_,sd,off=a['ride']; g_=T.C[w_].grip(0 if sd=='L' else 1).translation; x,y,z=g_.x+off[0],g_.y+off[1],T.C[w_].top(0 if sd=='L' else 1,g_.x+off[0],g_.y+off[1])+off[2]; p.update(x=x,y=y); p['z']=z
            c.res=2048 if s.get('hd') else 1024
            if k in PEOPLE:   # what they wear today and what their pose holds
                ps=look_up(a['pose'],k) if a.get('pose') else None; c.on=set(PEOPLE[k].get('wear',[]))|({'glass'} if PEOPLE[k].get('glass') else set())|set(a.get('on',[]))|set(ps['on'] if ps else []); c.on-=set(a.get('off',[]))|({'neckphones'} if 'phones' in c.on else set()); p['rot']=r+(ps['p'].get('rot',0) if ps else 0); p['z']+=(ps['p'].get('z',0)*c.sc*zz if ps else 0)
            if k in PEOPLE:
                if a.get('in'):      # leans with the car or the boat
                    M=e.carrier(s,a,u,q); r3=M.to_3x3().normalized(); zz_=r3@Vector((0,0,1)); lx=Matrix.Rotation(-p['rot'],3,'Z')@zz_; f_=a.get('stiff',.75); p['pitch']=p.get('pitch',0)-math.asin(max(-1,min(1,lx.y)))*f_; p['roll']=math.asin(max(-1,min(1,lx.x)))*f_
                if a.get('lie'): p['pitch']=-math.pi/2+a.get('prop',0); p['z']+=.60*p['sc']*c.sc      # on the back; at= the feet, the head lies in the direction opposite to rot
                c.aim,TH=grasp.plan(T,s,k,c,a,p,q,D_) if a.get('take') or a.get('hold') or a.get('touch') else ({},[])
                if s.get('life') and a.get('mv')!='run':
                    for h_,w_ in(('kL',0),('kR',1)):    # empty fingers are never quite still
                        if w_ not in c.aim and k in MAINS: F_=np.array(hands.shape(p[h_])); F_[:12]+=np.repeat([.07*math.sin(t*1.7+w_*2+j*.8+len(k)) for j in range(4)],3); p[h_]=F_
            if k in PEOPLE:      # is this shot close enough to see the skin of a hand? decided once for the shot
                nk_=(s['i'],k,s['t0']); T.nearh=getattr(T,'nearh',{})
                if nk_ not in T.nearh: l0,_,ln_,_=T.pcam(s,.5); T.nearh[nk_]=1.0*c.b.hand*c.sc*zz/max(.5,(Vector(l0)-Vector((x,y,z+3.6*c.sc*zz))).length)*ln_/36*16/9>s.get('nearhand',.30)
                c.near=T.nearh[nk_]; h_=s.get('clock',(10,10)); c.clockt=(h_[0]%12,h_[1],36) if not a.get('spd') else speedkit.spdat(a['spd'],q)
            if k in PEOPLE: c.push={0:np.zeros(3),1:np.zeros(3)}; c.elb={0:np.zeros(3),1:np.zeros(3)}; c.slip={0:np.zeros(3),1:np.zeros(3)}
            c.pose(**p)
            if k in PEOPLE and c.aim:
                go=lambda:c.pose(**p); c.miss=grasp.lean(c,p,c.aim,go)
                if grasp.second(T,c,p,c.aim,TH,__import__('things').BUILD): go(); c.miss=max(c.miss,grasp.lean(c,p,{i:d for i,d in c.aim.items() if d['must']},go))
            if k in PEOPLE and s.get('life'): grasp.apart(T,s,k,c,p,lambda:c.pose(**p)); c.when=(s['i'],t)
            if k in PEOPLE:
                go=lambda c=c,p=p,TH=TH:(c.pose(**p),grasp.second(T,c,p,c.aim,TH,__import__('things').BUILD) and c.pose(**p)); c.TH=TH; c.p_=p; c.go_=go
                if s.get('solid',1) and not plate: c.inside=solid.solve(T,s,k,c,p,TH,go); c.sewn=(s['i'],t)
            c.face(**p)
            if k in PEOPLE: c.vis(True); place(P.t,c,list(ps['th'] if ps and not a.get('empty') else [])+[h for h in a.get('hold',[]) if not grasp.is_new(h)],q)
            if s['cam'][0]=='pov' and s['cam'][1]==k: c.vis(True,head=False); c.torso.o.hide_render=True
            if not plate and not a.get('ride') and (T.set in OUTDOOR or a.get('mv') or s.get('lib')) and not a.get('noblob'):
                b=P.sh[j]; j+=1; b.hide_render=False; b.location=(x,y,z+(.34 if T.set=='str' and (y<-5.2 or y>13.2) and not z else .05*min(1,zz*1.2))); zk=zz if k in PEOPLE else SC.get(k,1); b.scale=(1.75*zk*(c.sc if s.get('lib') else 1),1.25*zk*(c.sc if s.get('lib') else 1),1)
        if not hasattr(T,'solidw') and not plate: T.solidw=solid.room(T)
        now=[(k,c) for k,c in T.C.items() if getattr(c,'sewn',None)==(s['i'],t) and k in s['cast'] and k in PEOPLE]
        if s.get('solid',1) and not plate:       # once more, now that everybody stands where they stand
            for k,c in now:
                if not s['cast'][k].get('bg') and any(q is not c and not s['cast'][m].get('bg') and (q.root.matrix_world.translation-c.root.matrix_world.translation).length<7*c.sc for m,q in now): c.inside=solid.solve(T,s,k,c,c.p_,c.TH,c.go_,first=False,n=8)
        for k,c in T.C.items():
            if k in PEOPLE and k in s['cast'] and hasattr(c,'TH') and not T.blocks(s,k,loc,q): grasp.put(T,c,c.p_,c.TH)
        if s.get('letter'):
            L=s['letter']; k=L['by']; pw,nn,up=e.paper(s,k); x,y,z,r=e.root(s,k,u,q); dz=L.get('dz',0); w0,wd=L.get('ink',(0,.01)); pr=max(0,min(1,(u-w0*D_)/(wd*D_))); key=(L['tx'],round(pr,2)); 
            if key!=P.lk: P.li=put_image(P.li,pil_surf(paper_img(PAPERS[L['tx']][1],pr,head=PAPERS[L['tx']][0]))); P.lk=key
            P.letp.o.hide_render=False; P.let.location=pw+Vector((0,0,dz)); P.let.rotation_mode='QUATERNION'; P.let.rotation_quaternion=(Matrix.Rotation(r,3,'Z')@Matrix.Rotation(.60+(.25 if dz else 0),3,'X')@Matrix.Rotation(math.pi,3,'Z')).to_quaternion()
        for pr in s.get('props',[]): pr(T,s,u,q,t)
        for pr in ([] if plate else s.get('livefx',[])): pr(T,s,u,q,t)
    def blocks(T,s,k,loc,q):
        """a friend whose head would hide the face we are looking at steps out of the shot, as on any film set"""
        c=s['cam']
        if c[0] in('abs','pov') or k==c[0] or s.get('keep') or s['i'] in T.ep.C: return False
        a=loc.xy; b=T.ep.head(s,c[0],.5)[0].xy; x,y,_,_=T.ep.root(s,k,0,q); p=Vector((x,y)); d=b-a; L=d.length; d/=L; f=(p-a).dot(d); return -.5<f<L-.6 and abs((p-a).cross(d))<1.5+.75*(f/L)
    def qs(T,s):
        """where along the move the room is photographed"""
        if s['cam'][0]=='pov' or s['i'] not in T.ep.C: return [.45]
        a,b=T.ep.cam(s,0)[0],T.ep.cam(s,1)[0]; D=(a-T.ep.cam(s,0)[1]).length; m=(a-b).length/max(D,1); return [.5] if m<.03 else [.06,.5,.94]
    def plate(T,s,path,res=(2112,1188),spp=16,q=.45):
        SETS[T.set][1](T.W,s.get('mood','day')); sc=bpy.context.scene; ex=sc.view_settings.exposure; plate_setup(*res,spp); 
        sc.view_settings.exposure=EXPO.get(T.set,.42)
        T.apply(s,s['t0']+.5*(s['t1']-s['t0']),plate=True); mv=[k for k in s['cast'] if s['cast'][k].get('mv') or T.set in OUTDOOR]
        for k,c in T.C.items():
            for o in c.objs(): o.visible_camera=False
            for x in(*c.hand,*c.shoes,c.arms): x.o.hide_render=True
            if k in mv: c.vis(False)
        for o in T.P.all(): o.hide_render=True
        loc,tgt,l,o=T.pcam(s,q); f=o.get('fs',2.6 if s['cam'][0] not in('abs',) else 7.)*(1.3 if s['i'] in T.ep.C else 1); f=max(f,8.) if len(T.qs(s))>1 else f; fo=T.focus(s,loc,tgt); look(T.W['cam'],loc,tgt,l/OV,f=f,focus=fo,roll=o.get('roll',0)); sc.render.filepath=path; bpy.ops.render.render(write_still=True)
        for c in T.C.values():
            for o in c.objs(): o.visible_camera=True
    def pcam(T,s,q=.45): return T.ep.cam(s,q)
    def focus(T,s,loc,tgt):
        c=s['cam']; 
        if c[0] in('abs','pov','hand'): return tgt
        h,_=T.ep.head(s,c[0]); return h+(loc-h).normalized()*.9
    def go_live(T,w=1920,h=1080,spp=8):
        """the room now shows its own photographs. Two of them (before and after this moment of the move) are mixed; the third
        only fills what neither saw. Kept to few nodes on purpose: this shader runs 30 million times a frame"""
        W=T.W; m=toon.new('proj'); t=[x for x in m.t.nodes if x.bl_idname=='ShaderNodeOutputMaterial'][0]; T.pr=[]
        def ma(op,a,b=None):
            q=m.n('Math',operation=op)
            for i,v in enumerate((a,b)):
                if v is None: continue
                if isinstance(v,(int,float)): q.inputs[i].default_value=v
                else: m.l(v,q.inputs[i])
            return q
        def emit(tex): e=m.n('Emission'); m.l(tex.outputs[0],e.inputs[0]); return e.outputs[0]
        def mix(f,a,b): x=m.n('MixShader'); m.l(f,x.inputs[0]); m.l(a,x.inputs[1]); m.l(b,x.inputs[2]); return x.outputs[0]
        blank=D.images.new('blank',4,4); root=empty('PROOT')
        for j in range(3):
            P=empty('PROJ%d'%j); P.parent=root; tc=m.n('TexCoord'); tc.object=P; sp=m.n('SeparateXYZ'); m.l(tc.outputs['Object'],sp.inputs[0]); iz=ma('DIVIDE',1.,sp.outputs[2]).outputs[0]; uv=m.n('VectorMath',operation='SCALE'); m.l(tc.outputs['Object'],uv.inputs[0]); m.l(iz,uv.inputs['Scale'])
            tx=lambda ip: (lambda n:(setattr(n,'image',blank),m.l(uv.outputs[0],n.inputs[0]),n)[2])(m.n('TexImage',extension='EXTEND',interpolation=ip))
            im=tx('Linear'); de=tx('Closest'); seen=ma('GREATER_THAN',iz,de.outputs[1]).outputs[0]; T.pr.append(dict(P=P,im=[im]+([tx('Cubic')] if j<2 else []),de=de,seen=seen,w=ma('MULTIPLY',seen,0.)))
        A,B_,F_=T.pr; su=ma('ADD',A['w'].outputs[0],B_['w'].outputs[0]).outputs[0]; T.avg=m.n('Value'); T.avg.outputs[0].default_value=0
        main=mix(ma('DIVIDE',B_['w'].outputs[0],su).outputs[0],emit(A['im'][0]),emit(B_['im'][0])); rest=mix(F_['seen'],mix(T.avg.outputs[0],emit(A['im'][1]),emit(B_['im'][1])),emit(F_['im'][0]))
        m.l(mix(ma('LESS_THAN',su,1e-6).outputs[0],main,rest),t.inputs[0])
        z=toon.new('zed'); t2=[x for x in z.t.nodes if x.bl_idname=='ShaderNodeOutputMaterial'][0]; cd=z.n('CameraData'); cz=z.n('CombineXYZ'); [z.l(cd.outputs['View Z Depth'],cz.inputs[i]) for i in(0,1,2)]; e=z.n('Emission'); z.l(cz.outputs[0],e.inputs[0]); z.l(e.outputs[0],t2.inputs[0]); T.zed=z.m
        for o in W['world_objs']:
            for i in range(len(o.data.materials)): o.data.materials[i]=m.m
        for o in D.objects:
            if o.type=='LIGHT': o.hide_render=True
        s=bpy.context.scene; c=s.cycles; s.render.engine='CYCLES'; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; c.transparent_max_bounces=32; s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='Standard'; s.view_settings.exposure=0; s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15; T.live_=True
    def use(T,s,paths):
        if isinstance(paths,str): paths=[paths]
        T.qq=T.qs(s) if len(paths)>1 else [T.qs(s)[0]]; sc=bpy.context.scene; r=sc.render; old=(r.resolution_x,r.resolution_y,sc.cycles.samples,r.filepath); hid=[(o,o.hide_render) for c in T.C.values() for o in c.objs()]+[(o,o.hide_render) for o in T.P.all()]
        for o,_ in hid: o.hide_render=True
        vl=bpy.context.view_layer; vl.material_override=T.zed; r.use_persistent_data=False   # every shot starts with a clean renderer: twice in 199 shots a thing stayed black from a stale one
        r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; sc.cycles.samples=1; sc.cycles.filter_width=.01; r.resolution_x,r.resolution_y=1920,1080; ims=[]
        for j,(q,p) in enumerate(zip(T.qq,paths)):   # how far the photograph saw, pixel by pixel
            loc,tgt,l,o=T.pcam(s,q); look(T.W['cam'],loc,tgt,l/OV,roll=o.get('roll',0)); r.filepath=p[:-4]+'_z.exr'; bpy.ops.render.render(write_still=True); ims.append(grow(D.images.load(r.filepath),j))
        vl.material_override=None; r.use_persistent_data=True; r.image_settings.file_format='PNG'; r.image_settings.color_depth='8'; r.image_settings.compression=15; r.resolution_x,r.resolution_y,sc.cycles.samples,r.filepath=old; sc.cycles.filter_width=1.5
        for o,h in hid: o.hide_render=h
        T.vw=[]; T.role=None
        for j,q in enumerate(T.qq):
            loc,tgt,l,o=T.pcam(s,q); l/=OV; C=Matrix.Translation(loc)@((Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y')@Euler((0,0,o.get('roll',0))).to_quaternion()).to_matrix().to_4x4()
            T.vw.append((C@Matrix(((l/36,0,-.5,0),(0,l/36*16/9,-.5,0),(0,0,-1,0),(0,0,0,1))).inverted(),D.images.load(paths[j],check_existing=True),ims[j]))
    def weigh(T,q):
        Q=T.qq; n=len(Q); k=0 if n<3 or q<Q[1] else 1; ro=(k,k+1,2 if k==0 else 0) if n==3 else (0,0,0)
        if ro!=T.role:
            T.role=ro
            for j,d in zip(ro,T.pr):
                M,im,de=T.vw[j]; d['P'].matrix_parent_inverse=M; d['de'].image=de
                for x in d['im']: x.image=im
        w=[.02+max(0.,1-abs(q-Q[j])/(Q[1]-Q[0]))**1.5 if Q[0]<=q<=Q[-1] else .02+(1. if (j==0 and q<Q[0]) or (j==n-1 and q>Q[-1]) else 0) for j in ro[:2]] if n==3 else [1.,0.]
        T.pr[0]['w'].inputs[1].default_value,T.pr[1]['w'].inputs[1].default_value=w; T.avg.outputs[0].default_value=w[1]/sum(w)
    def frame(T,s,t,path):
        T.apply(s,t)
        if T.live_: T.weigh((t-s['t0'])/(s['t1']-s['t0']))
        bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
    def quick(T,s,q,path,res=(640,360)):
        """cheap look at a shot: everything in one pass"""
        SETS[T.set][1](T.W,s.get('mood','day')); plate_setup(*res,6); 
        bpy.context.scene.view_settings.exposure=EXPO.get(T.set,.42)
        T.frame(s,s['t0']+q*(s['t1']-s['t0'])*.999,path)
PAPERS={}
