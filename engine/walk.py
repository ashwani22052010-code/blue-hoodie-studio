"""How people walk, run, start, stop, turn, sit and get up. The step comes from the way that is really covered, so no foot ever slides.
In the cast: at, to (or via=[points]), mv='walk'|'run', walk='sad' (a style below; else the person's own), start=1 / stop=1 (sets off, comes to rest inside the shot).
seat=height of the seat (world units over the floor): the person sits on it with both feet on the ground; sit=(q0,q1) sits down between q0 and q1, rise=(q0,q1) gets up."""
import math
from people import PEOPLE
S,C=math.sin,math.cos; sm=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x))); cl=lambda v,a,b:max(a,min(b,v))
# A: half a step, L: how high the foot goes, bob, sway of the hips, turn of the shoulders, arm swing, lean, head
_=lambda **k:dict(dict(A=.74,L=.42,bob=.095,sway=.12,twist=.15,arm=.86,lean=.09,head=0.,elbow=.30,stance=.60,toe=.10),**k)
STYLE=dict(normal=_(),child=_(A=.70,L=.58,bob=.17,sway=.11,arm=.98,twist=.18,elbow=.55),old=_(A=.46,L=.20,bob=.045,sway=.16,twist=.05,arm=.26,lean=.20,head=.06,stance=.68,toe=.20),lady=_(A=.68,L=.34,bob=.075,sway=.17,twist=.16,arm=.68,toe=.02),
 sad=_(A=.66,L=.14,bob=.05,sway=.10,twist=.05,arm=.22,lean=.17,head=.34,stance=.66),happy=_(A=.80,L=.56,bob=.16,sway=.15,twist=.20,arm=.95,lean=-.02,head=-.08,elbow=.5),hurry=_(A=.88,L=.48,bob=.09,sway=.07,twist=.17,arm=.95,lean=.17,elbow=.85),
 proud=_(A=.80,L=.42,bob=.07,sway=.17,twist=.16,arm=.72,lean=-.06,head=-.12,toe=.24),tired=_(A=.60,L=.12,bob=.09,sway=.20,twist=.06,arm=.20,lean=.24,head=.26,stance=.68),sneak=_(A=.90,L=.75,bob=.16,sway=.08,twist=.05,arm=.30,lean=.24,head=-.10,elbow=.9),
 run=_(A=1.36,L=1.15,bob=.27,sway=.05,twist=.30,arm=1.35,lean=.32,head=-.10,elbow=1.15,stance=.40,toe=.03),jog=_(A=.96,L=.80,bob=.24,sway=.06,twist=.24,arm=1.0,lean=.20,elbow=1.1,stance=.44))
# 2026-12-30 (owner: faster movement): shorter steps, so the feet go about a quarter faster over the same way; more arm and more bounce
OWN=dict(tot='child',babe='child',grandpa='old',grandma='old',uncle2='old',aunty2='old',sister='child',kidA='child',kidB='child',mother='lady',close='lady',teach='lady',aunty0='lady',aunty1='lady',sporty='happy',cool='proud',rocker='proud',nerd='hurry',guard='proud')
def trap(q,D,a,b):
    """constant pace with a soft beginning and a soft end"""
    t0=min(.45,D*.4)/D if a else 0.; t1=min(.45,D*.4)/D if b else 0.; v=1/(1-t0/2-t1/2)
    if q<t0: return v*q*q/(2*t0)
    if q>1-t1: r=1-q; return 1-v*r*r/(2*t1)
    return v*(q-t0/2)
STEP=math.radians(22.5); RISE=.66      # the stairs of the lighthouse (coast.spire): one step
def stairk(a,q,D):
    """on which step (a broken number): stair=dict(k0=,k1=,r=way from the middle,until=when it stops)"""
    c=a['stair']; u=c.get('until',1.); f=trap(min(1,q/u),D*u,a.get('start'),a.get('stop') or u<1); return c['k0']+(c['k1']-c['k0'])*f
def way(a,q,D):
    """x, y, direction, metres gone, share of the full pace"""
    if a.get('stair'):
        c=a['stair']; r=c.get('r',5.9); k=stairk(a,q,D); g=k*STEP; e=.004; v=(stairk(a,min(1,q+e),D)-stairk(a,max(0,q-e),D))/((min(1,q+e)-max(0,q-e))*(c['k1']-c['k0'])/c.get('until',1.)); s_=1 if c['k1']>=c['k0'] else -1; return r*C(g),r*S(g),math.atan2(-S(g)*s_,-C(g)*s_),r*STEP*k*s_,cl(v,0,1)
    f=trap(q,D,a.get('start'),a.get('stop')) if (a.get('start') or a.get('stop')) else q; P=[a['at'],*a.get('via',[]),a['to']] if a.get('to') else None
    e=.004; pace=1.
    if a.get('start') or a.get('stop'): v=(trap(min(1,q+e),D,a.get('start'),a.get('stop'))-trap(max(0,q-e),D,a.get('start'),a.get('stop')))/(min(1,q+e)-max(0,q-e)); pace=cl(v,0,1)
    if P is None: vx,vy=a['v']; L=math.hypot(vx,vy)*D; return a['at'][0]+vx*D*f,a['at'][1]+vy*D*f,math.atan2(vx,-vy),L*f,pace
    if len(P)==2:
        (x,y),(X,Y)=P; return x+(X-x)*f,y+(Y-y)*f,math.atan2(X-x,-(Y-y)),math.dist(*P)*f,pace
    Q=[(2*P[0][0]-P[1][0],2*P[0][1]-P[1][1])]+list(P)+[(2*P[-1][0]-P[-2][0],2*P[-1][1]-P[-2][1])]; pts=[]
    for i in range(1,len(Q)-2):
        for j in range(16):
            t=j/16; pts.append(tuple(.5*((2*Q[i][c])+(-Q[i-1][c]+Q[i+1][c])*t+(2*Q[i-1][c]-5*Q[i][c]+4*Q[i+1][c]-Q[i+2][c])*t*t+(-Q[i-1][c]+3*Q[i][c]-3*Q[i+1][c]+Q[i+2][c])*t**3) for c in(0,1)))
    pts.append(tuple(P[-1])); l=[0.]
    for a_,b_ in zip(pts[:-1],pts[1:]): l.append(l[-1]+math.dist(a_,b_))
    def at(d):
        d=cl(d,0,l[-1]); i=max(j for j in range(len(l)-1) if l[j]<=d); g=(d-l[i])/max(1e-9,l[i+1]-l[i]); return pts[i][0]+(pts[i+1][0]-pts[i][0])*g,pts[i][1]+(pts[i+1][1]-pts[i][1])*g
    d=l[-1]*f; x,y=at(d); a0,b0=at(d-.5); a1,b1=at(d+.5); return x,y,math.atan2(a1-a0,-(b1-b0)),d,pace
def gait(p,k,a,q,D,i):
    o=PEOPLE[k]; run=a['mv']=='run'; st=STYLE[a.get('walk') or ('run' if run else OWN.get(k,'normal'))]; _,_,_,d,pace=way(a,q,D); size=o['b']['leg']*o['sc']*a.get('sc',1); A=st['A']; sf=st['stance']; cyc=2*A*size/sf; ph=d/cyc+(i%7)/7; amp=.12+.88*pace if (a.get('start') or a.get('stop')) else 1.
    A_=A*amp; ss=o['b'].get('shoe',.92)
    def foot(f):
        f%=1.
        if f<sf:
            u=f/sf; y=-A_+2*A_*u; pit=-.42*max(0,1-u/.16)*(0 if run else 1)+.85*max(0,(u-.70)/.30)**1.4; z=0.
        else:
            u=(f-sf)/(1-sf); v=sm(u); y=A_-2*A_*v; z=st['L']*S(math.pi*min(1,u*1.05))**1.1*(1 if u<.96 else 0); pit=.85*(1-sm(u/.55))-.42*sm((u-.55)/.45)*(0 if run else 1); 
            if run: z=st['L']*max(0,S(math.pi*(u*.92+.08)))
        pit*=amp; up=(.80*S(pit) if pit>0 else .34*S(-pit))*ss; return y,z*amp+up/max(.4,o['b']['leg']),pit
    fr,fl=foot(ph),foot(ph+.5); w=ph*2*math.pi        # right foot lands at ph=0
    if a.get('stair'):      # every foot finds the middle of a step; two steps for each stride
        c=a['stair']; r=c.get('r',5.9); td=r*STEP; up_=1 if c['k1']>=c['k0'] else -1; kk=stairk(a,q,D); cyc=2*td; sf=.60 if not run else .46; Aw=cyc*sf/2; d0=kk*td*up_; amp=max(amp,.25)
        def sfoot(o):
            f=(d0+Aw-.5*td)/cyc+o; n=math.floor(f); u=f-n; tr=2*(n-o)+.5; lv=lambda p_:math.floor(up_*p_+1e-6)      # tr: the step it stands on, counted along the way
            if u<sf: pos=tr; z=lv(tr); pit=.75*max(0,(u/sf-.72)/.28)**1.4
            else: v=(u-sf)/(1-sf); m=sm(v); pos=tr+2*m; z0,z1=lv(tr),lv(tr+2); z=z0+(z1-z0)*(sm(v/.70) if up_>0 else sm((v-.25)/.75))+.60*S(math.pi*v); pit=.75*(1-sm(v/.5))-.10*S(math.pi*v)
            y=-(pos*td-d0)/size; hz=(z*RISE-(kk-.5)*RISE)/size; return y,hz+.8*S(pit)*ss/max(.4,o_leg),pit
        o_leg=o['b']['leg']; ph=(d0+Aw-.5*td)/cyc; fr,fl=sfoot(0.),sfoot(.5); w=ph*2*math.pi; A_=.55
    k_=C(w-.25); sp_=.40-.09*(1 if st is STYLE['proud'] else 0)
    p.update(fL=(-sp_,fl[0],fl[1]),fR=(sp_,fr[0],fr[1]),uL=fl[2],uR=fr[2],tL=-st['toe'],tR=st['toe'])
    b=st['bob']*amp; p['pz']=p.get('pz',0)-(.03+.17*(A_/1.0)**2)+b*(C(2*w-(2.3 if run else math.pi*.95+2*math.pi*sf*.5-1.2)))*1.0-(.06 if run else 0)
    p['px']=p.get('px',0)+st['sway']*amp*S(w+.35); p['pt']=p.get('pt',0)-st['twist']*.7*amp*C(w); p['ct']=p.get('ct',0)+st['twist']*1.6*amp*C(w); p['pl']=p.get('pl',0)+st['sway']*.28*amp*S(w+.35); p['cl']=p.get('cl',0)-st['sway']*.42*amp*S(w+.35)
    p['cp']=p.get('cp',0)+st['lean']*(.4+.6*amp); p['hp']=p.get('hp',0)+st['head']-st['lean']*.6-.05*amp*C(2*w+.6); p['ht']=p.get('ht',0)-st['twist']*.7*amp*C(w); p['hl']=p.get('hl',0)+st['sway']*.10*amp*S(w+.2)
    r=st['arm']*amp; e=st['elbow']
    for n,sg in(('L',1),('R',-1)):
        c=C(w-.18)*sg; 
        if not p.get('_arms'):
            fw=max(0,-c) if 0 else max(0,c)
            if run: p['a'+n]=((-1 if n=='L' else 1)*(1.20-.50*max(0,c)),-.22-1.12*c,4.45+.95*max(0,c)+.10*max(0,-c)); p['k'+n]='fist'; p['d'+n]=((.15 if n=='L' else -.15),-.8,.5); p['e'+n]=((-.55 if n=='L' else .55),1,-.35)
            else: p['a'+n]=((-1 if n=='L' else 1)*(1.24-.14*max(0,c)),-.20-r*c-e*.35*(.6+.4*c),3.90+e*.55*(.7+.3*c)+.12*max(0,c)); p['e'+n]=((-.5 if n=='L' else .5),1,-.3); p['d'+n]=((.10 if n=='L' else -.10),-.35-.30*c,-1.)
def seat(p,k,a,q,D):
    """on a chair: the hips really lie on the seat, the knees bend over its edge, the feet stand on the floor"""
    o=PEOPLE[k]; b=o['b']; sc=o['sc']*a.get('sc',1); h=a['seat']/sc; f=1.
    if a.get('sit'): f=sm((q-a['sit'][0])/(a['sit'][1]-a['sit'][0]))
    if a.get('rise'): f=1-sm((q-a['rise'][0])/(a['rise'][1]-a['rise'][0]))
    leg=b['leg']; pz=(h+.12*leg+.30*b.get('lw',.92)+(.10 if o.get('skirt') else 0)-3.82*leg)/leg; thigh=1.88*leg; H=3.82*leg+pz*leg; dang=max(0.,H-1.95*leg-.35)                                                     # too high a seat: the feet hang
    y=a.get('knee',.92)*thigh/leg; fz=dang/leg*(1 if H>2.6*leg else 0); w_=.44 if not o.get('skirt') else .30; go=lambda x,z: x+(z-x)*f
    lean=S(math.pi*f)*.62*(1 if (a.get('sit') or a.get('rise')) else 0); st=a.get('legs')
    L,R_=(-w_,-y,fz),(w_,-y,fz)
    if st=='cross': R_=(-.05,-y-.35,fz+.55); 
    if st=='bed': fz_=(h+.42)/leg; L,R_=(-w_*.75,-3.35,fz_),(w_*.75,-3.35,fz_)      # in bed, half sitting against the pillow: legs straight out on the mattress
    if st=='tuck': L,R_=(-w_*.8,-y*.45,fz),(w_*.8,-y*.55,fz)
    p.update(pz=go(p.get('pz',0),pz),fL=(L[0],L[1],go(0,L[2])),fR=(go(w_,R_[0]),go(-y,R_[1]),go(0,R_[2])),nL=(-.14,-1.,.55*f),nR=(.14,-1.,.55*f)); p['py']=p.get('py',0)-(1-f)*y*leg; p['cp']=p.get('cp',0)+.05*f+lean; p['hp']=p.get('hp',0)-lean*.7
    p['_sit']=f
    if a.get('pedal'):      # the feet turn the pedals of darkkit.bike_
        import darkkit as K_; ph=K_.pedphase(a['pedal'],q*D,D); k_=leg*sc; p.update(fL=(-.42,(K_.BC[1]+K_.BR*C(ph+math.pi)+.12)/k_,(K_.BC[2]+K_.BR*S(ph+math.pi))/k_),fR=(.42,(K_.BC[1]+K_.BR*C(ph)+.12)/k_,(K_.BC[2]+K_.BR*S(ph))/k_)); p['roll']=p.get('roll',0)+.035*S(ph)
    if not p.get('_arms'):
        for n,sg in(('L',-1),('R',1)): a0=p.get('a'+n) or (sg*1.27,-.26,3.87); p['a'+n]=tuple(go(u,v) for u,v in zip(a0,(sg*.50,-1.30*min(1,leg/.8),4.12+pz*.92))); p['d'+n]=(-sg*.35*f,-.3-.6*f,-1+.75*f)
