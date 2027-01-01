"""The director: cameras that frame people by themselves, cuts on spoken words, crowds. A film's shots.py starts with  from cine import *
K(size,who,az=,h=,move=,off=,lens=)  size: xcu cu mcu ms mws ws xws (how wide the picture is where the person stands); who: a name, two names, or a point
  az: where the camera stands, degrees round the subject; rel=1 (default for names): 0 = in front of the face, 90 = the person's own left side of the picture...; rel=0: 0 = south of it, 90 = east
  h: how much higher than the subject the camera is; move: still push pull orbit truck crane follow hand; off: subject sideways in the picture (-.5..5)
B(line, ('', shot), ('a word', shot), ...): the shot begins when that word is spoken (words.json; without it, by the letters)"""
import film,json,os,hashlib; from film import *; import ep; from ep import Ep,PEOPLE; import moving,random
PI_=math.pi; D_=math.radians; W_={'xcu':3.2,'cu':5.0,'mcu':7.2,'ms':10.,'mws':14.,'ws':21.,'xws':34.}
v_=lambda a,k:a.get('sc',1)*(.62 if PEOPLE[k]['b'].get('form')=='kid' else 1.)
CAMS={}; WORDS=json.load(open(film.F+'/words.json')) if os.path.exists(film.F+'/words.json') else {}
INSIDE=dict(home=(-19,19.2,-15.2,11.2,.7,13.6),den=(-10.3,10.3,-12.3,9.3,.7,12.8),klas=(-14.3,14.3,-17.3,12.2,.7,13.3),coach=(-16.4,13.4,-4.2,4.2,.7,9.9),cottage=(-11.5,11.5,-10.5,8.5,.7,11.8),cell=(-7,7,-8.5,6.4,.6,10.9),bureau=(-17.4,17.4,-13.4,11.3,.7,12.9),ward=(-12.4,12.4,-11.4,8.3,.7,12.4),cinema=(-18.2,18.2,-18.8,18.2,.9,16.0),orbit=(-12.4,12.4,-14,5.4,.9,13.0),pickles=(-9.4,9.4,-10.4,6.9,.7,11.4),toyshop=(-13.4,13.4,-12.4,9.4,.7,12.6),study=(-13.4,13.4,-12.4,9.4,.7,12.4),observatory=(-13.8,13.8,-13.8,13.8,.9,16.0))
_E=Ep([],{},'')
def headof(s,k,q):
    a=s['cast'][k]; v=_E.head(s,k,q)[0]; r=_E.root(s,k,q*2,q)
    if a.get('seat') is not None and not (a.get('sit') and q<a['sit'][1]) and not a.get('rise'): o=PEOPLE[k]; b=o['b']; sc=o['sc']*a.get('sc',1); v=Vector((r[0],r[1],r[2]+a['seat']+(.12*b['leg']+.30*b.get('lw',.92)+2.45*b['tor']+b.get('neck',1.3))*sc))
    if a.get('lie'): o=PEOPLE[k]; b=o['b']; h=(3.82*b['leg']+2.45*b['tor']+b.get('neck',1.3))*o['sc']*a.get('sc',1); v=Vector((r[0]-math.sin(r[3])*h,r[1]+math.cos(r[3])*h,r[2]+.6*o['sc']*a.get('sc',1))); return v,a.get('front',0.)
    return v,r[3]
def K(size='ms',who=None,az=0,h=.4,move='push',off=0.,lens=None,rel=None,drop=None,k=1.,roll=0,q=.5,amt=None,dof=None,e=None,dz=0.): return dict(size=size,who=who,az=az,h=h,move=move,off=off,lens=lens,rel=rel,drop=drop,k=k,roll=roll,q=q,amt=amt,dof=dof,e=e,dz=dz)
def KA(p0,p1,t0,t1=None,lens=28,lens1=None,roll=0,mid=None,e=None): return dict(size='ms',e=e,who=None,fix=(p0,p1,t0,t1 or t0,lens,lens1 or lens,mid),roll=roll,dof=None)      # a camera put by hand: from p0 to p1, looking from t0 to t1
def camera(s,c):
    if c.get('fix'): p0,p1,t0,t1,l0,l1,m=c['fix']; n=lambda v:tuple(round(float(x),3) for x in v); m=m or [(a+b)/2 for a,b in zip(p0,p1)]; s['hand']=.012; return dict(p=[n(p0),n(m),n(p1)],t=[n(t0),n(t1)],l=[l0,l1],fs=8.,roll=D_(c['roll']),**({'e':'l'} if c.get('e')=='l' else {}))
    w=W_[c['size']]*c['k'] if isinstance(c['size'],str) else c['size']*c['k']; who=c['who']; mv=c['move']; D=s['t1']-s['t0']
    def tgt(q):
        if isinstance(who,str): v,r=headof(s,who,q); return v,r
        if isinstance(who,(list,tuple)) and isinstance(who[0],str): L=[headof(s,x,q) for x in who]; return sum((x[0] for x in L),Vector())/len(L),L[0][1]
        return Vector(who),0.
    fol=mv=='follow'; q0,q1=(0.,1.) if fol else (c['q'],c['q']); (T0,r0),(T1,r1)=tgt(q0),tgt(q1); rel=c['rel'] if c['rel'] is not None else isinstance(who,str); drop=c['drop'] if c['drop'] is not None else (0 if not (isinstance(who,str) or isinstance(who[0],str)) else {'xcu':.05,'cu':.35,'mcu':1.0,'ms':1.9,'mws':2.6,'ws':3.2,'xws':3.6}.get(c['size'],w*.18)); r=tgt(.5)[1] if rel else 0.
    T0,T1=T0-Vector((0,0,drop-c['dz'])),T1-Vector((0,0,drop-c['dz'])); lens=c['lens'] or {'xcu':58,'cu':48,'mcu':42,'ms':36,'mws':30,'ws':26,'xws':24}.get(c['size'],34); d=w*lens/36; a=r+D_(c['az']); u=Vector((math.sin(a),-math.cos(a),0)); side=Vector((math.cos(a),math.sin(a),0)); amt=c['amt']; P0=T0+u*d+Vector((0,0,c['h'])); P1=T1+u*d+Vector((0,0,c['h'])); f=min(1.,D/3.2); L0=L1=lens
    if mv=='push': m=(amt or .16)*(.5+.5*f); P0=T0+(P0-T0)*(1+m*.55); P1=T1+(P1-T1)*(1-m*.45)
    if mv=='pull': m=(amt or .20)*(.5+.5*f); P0=T0+(P0-T0)*(1-m*.45); P1=T1+(P1-T1)*(1+m*.55)
    if mv=='orbit': o=D_((amt or 14)*(.5+.5*f)); R0,R1=Matrix.Rotation(-o/2,3,'Z'),Matrix.Rotation(o/2,3,'Z'); P0=T0+R0@(P0-T0); P1=T1+R1@(P1-T1)
    if mv=='truck': m=(amt or .12)*w; P0-=side*m; P1+=side*m; T0-=side*m*.55; T1+=side*m*.55
    if mv=='crane': m=(amt or .30)*w; P0.z+=m*.9; P1.z-=m*.1
    if mv=='rise': m=(amt or .30)*w; P1.z+=m
    if mv=='hand' or mv=='still': P1=P1+side*.012*w+(T1-P1)*.012
    s0=side*(-c['off']*w); T0,T1,P0,P1=T0+s0,T1+s0,P0+s0,P1+s0
    if s['set'] in INSIDE and not s.get('free'):
        X=INSIDE[s['set']]; g=1.
        for P,T in((P0,T0),(P1,T1)):
            for i in range(3):
                v=P[i]-T[i]
                if abs(v)<1e-6: continue
                lim=X[2*i+1] if v>0 else X[2*i]; g=min(g,max(.28,(lim-T[i])/v) if (P[i]>X[2*i+1] or P[i]<X[2*i]) else 1.)
        if g<1: P0,P1=T0+(P0-T0)*g,T1+(P1-T1)*g; L0=L1=max(17.,lens*g)
    P0.z,P1.z=max(.7,P0.z),max(.7,P1.z); mid=(P0+P1)/2
    if fol: Pm=tgt(.5)[0]-Vector((0,0,drop-c['dz']))+s0; mid=Pm+((P0-T0)+(P1-T1))/2
    n=lambda v:tuple(round(x,3) for x in v); hand=c['move']=='hand'; s['hand']=.05 if hand else .012
    return dict(p=[n(P0),n(mid),n(P1)],t=[n(T0),n(T1)],l=[round(L0,2),round(L1,2)],fs=8.,roll=D_(c['roll']),**({'e':'l'} if fol or c['e']=='l' else {}))
def when(line,word,D,pre):
    """seconds from the start of the beat to a word"""
    tx=TX[line]; i=tx.lower().find(word.lower())
    assert i>=0,(line,word)
    if line in WORDS:
        n=len(tx[:i].split()); W=WORDS[line]
        if n<len(W): return pre+max(0,W[n][0]-.10)
    g=lambda t:len(t)+7*sum(t.count(x) for x in '.?!')+3*t.count(',')+6*t.count('...'); return pre+dur(line)*g(tx[:i])/max(1,g(tx))-.06
def B(line,*cuts,pre=.14,post=.34,d=None):
    """the line is spoken over its shots"""
    t0=T[0]
    if line: V[line]=Q(t0+pre); L=pre+dur(line)+post
    else: L=d
    L=Q(max(L,.5*len(cuts))); at=[0.]
    for j,(w,_) in enumerate(cuts[1:],1): x=when(line,w,L,pre) if isinstance(w,str) else w*L; at.append(max(at[-1]+.42,min(x,L-.42*(len(cuts)-j))))
    at.append(L)
    for (w,(st,mood,c,cast,kw)),a,b in zip(cuts,at[:-1],at[1:]):
        s=dict(set=st,mood=mood,cam=('abs',),lib=1,life=1,cast={k:dict(v) for k,v in cast.items()},line=line,i=len(SHOTS),t0=Q(t0+a),t1=Q(t0+b),**kw)
        cm=camera(s,c); s['su']=hashlib.md5(json.dumps([st,mood,cm['p'],cm['t'],cm['l'],cm['roll']]).encode()).hexdigest()[:9]; cm['size']=c['size']; cm['who']=([c['who']] if isinstance(c['who'],str) else list(c['who']) if c['who'] and isinstance(c['who'][0],str) else None); CAMS[s['i']]=cm; MARK[s['su']]=cm
        if c['dof'] is not None: s['dof']=c['dof']
        for k in [k for k,v in s['cast'].items() if v.get('bg')]:      # nobody of the crowd stands in the way of the camera
            for g in(0,.25,.5,.75,1.):
                P=Vector(cm['p'][0]).lerp(Vector(cm['p'][2]),g); T_=Vector(cm['t'][0]).lerp(Vector(cm['t'][1]),g); x,y,z,_=_E.root(s,k,g*(s['t1']-s['t0']),g); H=Vector((x,y,z+6.4*v_(s['cast'][k],k))); d=T_-P; f=max(0,min(1,(H-P).dot(d)/d.length_squared)); q_=P+d*f; near=(Vector((x,y))-Vector(q_[:2])).length
                if (f<.94 and near<1.5+1.1*f and q_.z>z-1 and q_.z<z+9.5*v_(s['cast'][k],k)) or (Vector((x,y))-P.xy).length<3.2: s['cast'].pop(k); break
        T_=cm['t'][0]
        if st in INSIDE and mood=='day' and cm['l'][0]<40: s['livefx']=list(s.get('livefx',[]))+[moving.dust(T_,eye=cm['p'][0])]
        if st in('yard','hamlet') and cm['l'][0]<34: s['livefx']=list(s.get('livefx',[]))+[moving.leaves(T_)]
        SHOTS.append(s)
    T[0]=Q(t0+L)
def sh(st,mood='day',**base):
    """a place: st(camera, cast, extras...)"""
    def f(c,cast=None,**k): kw={**base,**k}; fx=list(base.get('livefx',[]))+list(k.get('livefx',[])); fx and kw.__setitem__('livefx',fx); return (st,kw.pop('mood',mood),c,cast or {},kw)
    return f
W=lambda at,to,f='neutral',mv='walk',**k:{**dict(at=at,to=to,rot=None,mv=mv,b='stand',k=[],f=f),**k}
def face2(a,b): return yaw(a,b)
def talk(a,b,A,B_,mood='lively',fa='smile',fb='happy',half=.5,**k): return {a:P(A,face2(A,B_),fa,look=b,talk=mood,yak=(0,half),**k),b:P(B_,face2(B_,A),fb,look=a,talk=mood,yak=(half,1.),**k)}
def pick(d,*names): return {k:v for k,v in d.items() if k not in names}
def crowd(names,area,seed=1,z=0.,walkers=.6,v=(3.2,4.6),D=3.,avoid=(),gap=2.9,to=None,faces=('smile','neutral','happy','gentle')):
    """names scattered over (x0,x1,y0,y1); some walk along x, the others stand and talk or look about; nobody within gap of anybody or of avoid"""
    r=random.Random(seed); C={}; used=[tuple(p) for p in avoid]; ph=list(names); i=0
    def ok(pts): return all(math.dist(p,u)>gap for p in pts for u in used)
    while i<len(ph):
        k=ph[i]; done=False
        for _ in range(60):
            x,y=r.uniform(*area[:2]),r.uniform(*area[2:])
            if r.random()<walkers:
                s_=r.choice((-1,1)); vv=r.uniform(*v)*(.6 if k in('grandpa','grandma','uncle2','aunty2','oldie') else 1); X,Y=x+s_*vv*D,y+r.uniform(-.6,.6); pts=[(x+(X-x)*q,y+(Y-y)*q) for q in(0,.25,.5,.75,1)]
                if ok(pts): C[k]=W((x,y),(X,Y),r.choice(faces),z=z); used+=pts; done=True; break
            elif i+1<len(ph) and r.random()<.7:
                a=r.uniform(0,6.28); X,Y=x+2.7*math.cos(a),y+2.7*math.sin(a)*.8
                if ok([(x,y),(X,Y)]): C.update(talk(k,ph[i+1],(x,y),(X,Y),fa=r.choice(faces),fb=r.choice(faces),z=z)); used+=[(x,y),(X,Y)]; i+=1; done=True; break
            elif ok([(x,y)]): C[k]=P((x,y),r.uniform(-3,3),r.choice(faces),z=z,look=(x+r.uniform(-9,9),y+r.uniform(-9,9),6)); used.append((x,y)); done=True; break
        i+=1
    [v.__setitem__('bg',1) for v in C.values()]; return C
def finish_film():
    film.T[0]=film.T[0]; return dict(START=0,END=T[0])
