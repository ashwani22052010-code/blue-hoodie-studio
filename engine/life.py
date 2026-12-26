"""People who notice each other. Switched on for a shot with life=1. In the cast: look='mother' (or a point), turn=.4 (from when, 0..1; before that look0), talk=1 (the hands speak too), listen comes by itself.
Order in life: the eyes jump, the head follows, then the shoulders. A listener nods and sometimes looks away; a speaker looks away to think and comes back."""
import math,random
S=math.sin; sm=lambda x:(lambda x:x*x*(3-2*x))(max(0.,min(1.,x))); wrap=lambda d:(d+math.pi)%(2*math.pi)-math.pi; cl=lambda v,a,b:max(a,min(b,v))
HAND=dict(
 low=dict(aL=(-1.20,-.45,4.0),aR=(1.20,-.45,4.0),kL='relax',kR='relax',dL=(.1,-.3,-1),dR=(-.1,-.3,-1)),
 openR=dict(aL=(-1.18,-.55,4.1),aR=(1.35,-1.45,5.25),kL='relax',kR='open',dL=(.1,-.4,-1),dR=(.35,-.8,.45)),
 openL=dict(aL=(-1.35,-1.45,5.25),aR=(1.18,-.55,4.1),kL='open',kR='relax',dL=(-.35,-.8,.45),dR=(-.1,-.4,-1)),
 both=dict(aL=(-1.05,-1.55,5.15),aR=(1.05,-1.55,5.15),kL='open',kR='open',dL=(-.30,-.85,.35),dR=(.30,-.85,.35)),
 self=dict(aL=(-1.18,-.55,4.1),aR=(.30,-1.02,5.55),kL='relax',kR='flat',dL=(.1,-.4,-1),dR=(-.9,-.2,.25)),
 clasp=dict(aL=(-.22,-1.30,4.85),aR=(.22,-1.36,4.85),kL='relax',kR='relax',dL=(.6,-.6,-.2),dR=(-.6,-.6,-.2)))
TALK=dict(warm=('low','openR','both','self','low','openL'),shy=('clasp','self','clasp','openR','clasp'),lively=('openR','both','openL','low','both'),table=('clasp','openR','clasp','both'))
def mixh(p,A,B,f):
    dz=min(0,p.get('pz',0))*(.9 if p.get('pz',0)<-.4 else 0)      # sitting: the hands come down with the body
    for k in('aL','aR','dL','dR'): p[k]=tuple(a+(b-a)*f+(dz if k[0]=='a' and n==2 else 0) for n,(a,b) in enumerate(zip(A[k],B[k])))
    import hands
    for k in('kL','kR'): p[k]=hands.mixed(A[k],B[k],f)
    p['eL']=(-.8,.5,-.5); p['eR']=(.8,.5,-.5)
def segs(seed,D,speaker,start):
    r=random.Random(seed); L=[(-9.,1,0,0)]; t=start+r.uniform(1.0,2.0) if speaker else start+r.uniform(1.7,2.9)
    while t<D:
        a=r.uniform(.45,.85); L.append((t,0,r.uniform(-.75,.75),r.choice((-.30,-.26,.16)))); L.append((t+a,1,0,0)); t+=a+(r.uniform(1.1,2.2) if speaker else r.uniform(2.0,3.4))
    return L
def live(e,s,k,p,a,u,q,D,t):
    if a.get('lie'): return
    tg=a.get('look'); i=sum(map(ord,k)); x,y,z,r=e.root(s,k,u,q); h,_=e.head(s,k,q); sp=bool(a.get('talk')) and (not a.get('yak') or a['yak'][0]<=q<=a['yak'][1])
    if a.get('talk'):    # the hands
        W=TALK[a['talk'] if isinstance(a['talk'],str) else 'warm']; y0=(a['yak'][0] if a.get('yak') else 0)*D; y1=(a['yak'][1] if a.get('yak') else 1)*D; n=(u-y0)/1.05; rest=HAND[W[0]]; g=lambda j: rest if j<0 or y0+j*1.05>y1-.2 else HAND[W[(j+i)%len(W)]]
        j=math.floor(n); f=sm((n-j)*1.05/.34); mixh(p,g(j-1),g(j),f); w=S(u*7.1+i)*.5+S(u*4.3)*.5
        if y0<=u<=y1: p['aL']=(p['aL'][0],p['aL'][1],p['aL'][2]+.06*w); p['aR']=(p['aR'][0],p['aR'][1],p['aR'][2]-.06*w); p['cp']=p.get('cp',0)+.05; p['cl']=p.get('cl',0)+.03*S(u*2.2+i)
    import grasp
    from people import PEOPLE
    LK=grasp.focus(e,s,k,a,q,D,PEOPLE[k]['sc']*a.get('sc',1)) if a.get('take') else []
    if tg is None:
        if not LK: return
        tg=(x+6*S(r),y-6*math.cos(r),h.z-.4)
    def ang(g):
        if isinstance(g,str) and g not in s['cast']: return 0.,-.05
        if isinstance(g,str): H=e.head(s,g,q)[0]; G=(H.x,H.y,H.z-.12)
        else: G=g
        dx,dy,dz=G[0]-h.x,G[1]-h.y,G[2]-h.z; return cl(wrap(math.atan2(dx,-dy)-r),-1.65,1.65),cl(math.atan2(dz,math.hypot(dx,dy)),-1.0,1.0)
    A,E_=ang(tg); st=(a['turn']*D if a.get('turn') is not None else -9.); L=segs(i*7+s['i'],D,sp,max(0,st))
    if a.get('steady'): L=L[:1]
    if a.get('turn') is not None: A0,E0=ang(a['look0']) if a.get('look0') is not None else (0.,-.05); L=[(-9.,2,A0,E0),(st,1,0,0)]+[x for x in L[1:] if x[0]>st+.8]
    for t0_,t1_,pt in LK: L=[g for g in L if not t0_-.1<=g[0]<=t1_+.2]+[(t0_,3,pt,0),(t1_,1,0,0)]
    L.sort(key=lambda g:g[0])
    goal=lambda g:ang(g[2]) if g[1]==3 else (A,E_) if g[1]==1 else (g[2],g[3]) if g[1]==2 else (cl(A*.45+g[2],-1.3,1.3),g[3])
    n=max(j for j,g in enumerate(L) if g[0]<=u); G1=goal(L[n]); G0=goal(L[n-1]) if n else G1; du=u-L[n][0]; ee,hh,bb=sm(du/.09),sm((du-.05)/.36),sm((du-.14)/.60)
    mix=lambda f,j:G0[j]+(G1[j]-G0[j])*f
    body=cl(mix(bb,0)*.24,-.36,.36); head=cl(mix(hh,0)-body,-1.12,1.12)*.84; p['ct']=p.get('ct',0)+body; p['ht']=head; p['gx']=cl((mix(ee,0)-body-head)/.42,-1.,1.); up=cl(mix(hh,1)*.62,-.55,.50); p['hp']=p.get('hp',0)-up; p['gy']=cl((mix(ee,1)-up)/.42,-1.,1.); p['hl']=p.get('hl',0)+.06*S(t*.9+i)+.05*head
    if n and du<.16: z_=(.5,.05,.05,.5)[min(3,int(du*24))]; p['oL']=min(p.get('oL',1),z_); p['oR']=min(p.get('oR',1),z_)      # we blink when the eyes jump
    if sp: p['hp']+=.045*S(u*5.3+i)+.03*S(u*8.7); p['hz']=p.get('hz',0)+.03*S(u*5.3+i); p['cp']=p.get('cp',0)+.05
    else:                                  # mm-hm
        c=2.35; x=(u+i*.37)%c
        if a.get('nod',1) and x<.80: p['hp']+=.13*S(x/.40*math.pi)**2*(1-x*.6)*a.get('nod',1)
        p['cp']=p.get('cp',0)+.035
