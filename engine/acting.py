"""Life in the bodies of the new cast: nobody stands like a statue, hands do what the thing in them does, feet do not slide."""
import math
from people import PEOPLE
S=math.sin
def sp(p,k,*d):
    """add to a hand position or direction"""
    v=p.get(k); 
    if v is not None: p[k]=tuple(a+b for a,b in zip(v,d))
def tread(s,a,k,u,D):
    """time for the walk cycle such that the foot on the ground keeps still"""
    x=math.hypot(*a['v']) if a.get('v') else math.dist(a['at'],a['to'])/D; o=PEOPLE[k]; size=o['b']['leg']*o['sc']*a.get('sc',1); per=(1.75*2/math.pi if a['mv']=='run' else .95*2/math.pi)*size; return u*x/per/(9.4 if a['mv']=='run' else 6.0)
def wave(p,t,i,side='R'): w=S(t*9.+i); sp(p,'a'+side,.16*w,0,.05*abs(w)); sp(p,'d'+side,.45*w,0,0)
def strum(p,t,i): w=S(t*13.); sp(p,'aL',.02*w,0,.15*w); p['hp']=p.get('hp',0)+.07*S(t*6.5); p['cl']=p.get('cl',0)+.03*S(t*3.25); sp(p,'aR',.05*S(t*1.6),0,.04*S(t*1.6)); p['pz']=p.get('pz',0)-.06*abs(S(t*3.25))
def drum(p,t,i): a,b=max(0,S(t*12)),max(0,-S(t*12)); sp(p,'aL',0,0,.75*a); sp(p,'aR',0,0,-1.0+.75*b); p['hp']=p.get('hp',0)+.07*S(t*12); p['cl']=p.get('cl',0)+.04*S(t*6)
def dhol(p,t,i): a,b=max(0,S(t*12)),max(0,S(t*6+1)); sp(p,'aL',-.28*a,0,.06*a); sp(p,'aR',.30*b,0,.05*b); p['pz']=p.get('pz',0)-.10*abs(S(t*6)); p['hl']=p.get('hl',0)+.10*S(t*6)
def knit(p,t,i): w=S(t*8); sp(p,'aL',0,.05*w,.04*w); sp(p,'aR',0,-.05*w,-.04*w); p['cp']=p.get('cp',0)+.03*S(t*1.8)
def stir(p,t,i): sp(p,'aR',.14*S(t*5),.14*math.cos(t*5),0); p['hp']=p.get('hp',0)+.03*S(t*2.5)
def laugh(p,t,i): w=abs(S(t*9)); p['cp']=p.get('cp',0)+.035*w; p['hz']=p.get('hz',0)+.05*w; p['hp']=p.get('hp',0)-.05*w
def dance(p,t,i): w=S(t*5.6); p['cl']=p.get('cl',0)+.09*w; p['hl']=p.get('hl',0)-.12*w; p['px']=p.get('px',0)+.18*w; p['pz']=p.get('pz',0)-.10*abs(w); p['ct']=p.get('ct',0)+.18*S(t*2.8); sp(p,'aL',0,0,.35*w); sp(p,'aR',0,0,-.35*w)
def roll(p,t,i): w=S(t*2.4); p['cl']=p.get('cl',0)+.07*w; p['pz']=p.get('pz',0)-.10*(1+w)/2; sp(p,'aL',0,0,.28*w); sp(p,'aR',0,0,-.28*w)
def sob(p,t,i): w=max(0,S(t*5.5))*max(0,S(t*1.1+.4)); p['cp']=p.get('cp',0)+.05*w; p['hz']=p.get('hz',0)+.05*w
def grown(a,u,q,D):
    """size of a person at this moment: a['grow']=(when 0..1, new size[, seconds]) or a list of them. A pop: swells a little, snaps, wobbles"""
    z=a.get('sc',1)
    g=a.get('grow'); g=[] if not g else [g] if not isinstance(g[0],(tuple,list)) else g
    for w,s1,*d in g:
        d=d[0] if d else .30; x=(u-w*D)/d
        if x<=-.5: break
        if x<0: z*=1+.10*(x+.5)*2*(1 if s1<z else -.6); continue
        e=1-math.exp(-5.5*x)*math.cos(9.5*x) if d<.7 else min(1,x)**2*(3-2*min(1,x)); z=z*((s1/z)**e)
    return z
def yak(p,a,u,q,D):
    """moves the lips of whoever the narrator is speaking for: a['yak']=(from,to) in 0..1"""
    y=a.get('yak')
    if not y or not y[0]<=q<=y[1]: return
    m=max(0,.15+.62*abs(S(u*10.3)*S(u*6.1+.7)))
    if p.get('mk') in('sad','wavy','wail','gnash','pout'): p.update(ms=-.62,mw=max(.20,p.get('mw',.2)))
    p.update(mk=None,wob=0,mo=max(.08,m)); p['cp']=p.get('cp',0)+.03*m; p['hp']=p.get('hp',0)-.05*m
NOW=[0.]
def tossz(t,T=.72,g=38.):
    """one hand throws a ball up and catches it: height of the hand, height of the ball over the hand. The hand goes down, swings up, lets go, waits, and gives way at the catch"""
    P=T+.52; x=t%P; hz=.55; e=lambda q:q*q*(3-2*q)
    if x<T: ball=hz+g*T/2*x-g*x*x/2; h=hz+.22*S(min(1,x/.16)*math.pi) if x<.16 else hz-.45*S((x-.16)/(T-.16)*math.pi); return h,ball-h
    x-=T; return (hz-1.15*e(x/.30) if x<.30 else hz-1.15+1.15*((x-.30)/.22)**2),0.
def toss(p,t,i): h,b=tossz(t); q=max(0,min(1,b/2.6)); sp(p,'aR',0,0,h); p['hp']=p.get('hp',0)-.16*q; p['gy']=.9*q-.15; p['pz']=p.get('pz',0)-.10*max(0,-h)
def talk(p,t,i): sp(p,'aR',.06*S(t*2.7+i),.05*S(t*2.1),.10*S(t*3.1+i)); p['hl']=p.get('hl',0)+.035*S(t*2.3+i)
def snore(p,t,i): w=S(t*2.4); p['cp']=p.get('cp',0)-.07*w; p['hz']=p.get('hz',0)+.10*w; p['hp']=p.get('hp',0)-.10*w; p.update(mk=None,mo=.10+.38*max(0,w),ms=0,mw=.16)
def climb(p,t,i): w=S(t*6); p.update(aL=(-.55,-1.0,7.6+.9*w),aR=(.55,-1.0,7.6-.9*w),kL='grip',kR='grip',dL=(0,-.4,1),dR=(0,-.4,1),fL=(-.35,-.5,.6-.6*w),fR=(.35,-.5,.6+.6*w)); p['cl']=p.get('cl',0)+.08*w
def clap(p,t,i):
    w=abs(S(t*8.5)); p.update(aL=(-.16-.62*w,-1.75,5.25),aR=(.16+.62*w,-1.75,5.25),kL='flat',kR='flat',dL=(.10,-.75,.65),dR=(-.10,-.75,.65),rL=0,rR=0); p['cp']=p.get('cp',0)+.04*w; p['hp']=p.get('hp',0)+.05*w
def pedal(p,t,i): w=t*7.; p.update(fL=(-.42,-.55-.42*math.cos(w),1.0+.42*S(w)),fR=(.42,-.55+.42*math.cos(w),1.0-.42*S(w)),nL=(-.3,-1,.2),nR=(.3,-1,.2)); p['cl']=p.get('cl',0)+.05*S(w)
def need(p,t,i): w=S(t*13); p['px']=p.get('px',0)+.10*w; p['cp']=p.get('cp',0)+.14; p['tL']=.45; p['tR']=-.45; p['pz']=p.get('pz',0)-.22-.05*abs(w)
LOOPS=dict(pedal=pedal,clap=clap,need=need,snore=snore,climb=climb,toss=toss,wave=wave,strum=strum,drum=drum,dhol=dhol,knit=knit,stir=stir,laugh=laugh,dance=dance,roll=roll,sob=sob,talk=talk)
AUTO=dict(waving='wave',playing='strum',confident='strum',rockout='strum',onamp='strum',drumming='drum',knitting='knit',cooking='stir',frying='stir',dancing='dance',riding='roll',skating='roll',bellylaugh='laugh',giggling='laugh',chuckling='laugh')
def alive(p,s,a,k,u,t,D,i):
    NOW[0]=t; f=LOOPS.get(a.get('loop') or AUTO.get(a.get('pose'),''))
    if f:
        if f is wave: wave(p,t,i,'L' if p.get('aL',(0,0,0))[2]>p.get('aR',(0,0,0))[2] else 'R')
        else: f(p,t,i)
    if a.get('hop'): x=(u%.62)/.62; p['z']=p.get('z',0)+3.6*4*x*(1-x); p['sq']=.16*max(0,1-x*7)
    calm=0 if a.get('mv') else 1; seated=p.get('pz',0)<-.7 or a.get('still')
    if calm and not seated:     # weight goes slowly from one leg to the other
        w=S(t*.62+i*1.7); p['px']=p.get('px',0)+.12*w; p['cl']=p.get('cl',0)-.035*w; p['ct']=p.get('ct',0)+.05*S(t*.41+i); p['pz']=p.get('pz',0)-.05*abs(w)
    # eyes dart, the head follows a little later
    n=t*.55+i*.37; c=math.floor(n); r=lambda q:(S(q*12.9898+i*4.1)*43758.5453)%1*2-1; e=min(1,(n-c)/.10); h=min(1,max(0,(n-c)-.05)/.28); h=h*h*(3-2*h); g=lambda q,z:r(c-1+q)*(1-z)+r(c+q)*z; k_=a.get('gaze',.5); p['gx']=max(-1,min(1,p.get('gx',0)+.55*k_*g(0,e))); p['ht']=p.get('ht',0)+.09*k_*g(0,h); p['hp']=p.get('hp',0)+.035*k_*g(7,h)
    if a.get('g') or a.get('pose'):   # hands in the air are never quite still
        for q,o in(('aL',0),('aR',2.1)):
            if p.get(q) and p[q][2]>4.4+min(0,p.get('pz',0)): sp(p,q,.025*S(t*2.1+o+i),.02*S(t*1.7+o),.035*S(t*2.6+o+i))

def trip(p,c,u,D,t):
    """the foot catches, the body goes down on knees and hands, a breath, and up again. c: dict(q=when, h=how high the hands land (stairs in front), up=when he gets up or None)"""
    v=u-c['q']*D; h=c.get('h',.2); sm=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x)))
    if v<0: return
    a=sm(v/.24); b=sm((v-.14)/.26); lnd=max(0.,v-.40); shk=math.exp(-7*lnd)*S(lnd*34) if lnd>0 else 0; up=0.
    if c.get('up') is not None: up=sm((u-c['up']*D)/.95)
    f=b*(1-up); g=a*(1-b)
    mix=lambda k,z,w: p.__setitem__(k,tuple(x+(y-x)*w for x,y in zip(p.get(k) or z,z)))
    p['cp']=p.get('cp',0)+.62*g+.98*f+.05*shk; p['pz']=p.get('pz',0)*(1-f)-2.35*f-.10*abs(shk)-.35*S(math.pi*up)*.6; p['py']=p.get('py',0)-.45*f; p['hp']=p.get('hp',0)-.25*g-.62*f*(.35+.65*sm((v-.75)/.5))+.10*shk
    for n,sg in(('L',-1),('R',1)):
        mix('a'+n,(sg*.95,-2.0,4.6),g); mix('a'+n,(sg*.72,-2.05,h+.55),f); p['k'+n]='open' if f<.6 else 'flat'; p['d'+n]=(-.05*sg,-.75,-.45) if f>.3 else (.1*sg,-1,.2); mix('f'+n,(sg*.42,(1.15 if n=='L' else .75),0.),f); p['u'+n]=p.get('u'+n,0)*(1-f)+(1.15)*f
    p['_arms']=1
