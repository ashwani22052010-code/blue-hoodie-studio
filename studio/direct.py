"""The director. Turns every shot's rough camera into a real camera move: size, side, height, path and lens.
   run:  FILM=ep2 python studio/direct.py   -> writes <film>/cams.json (reviewed by eye, then used by every render machine)"""
import sys,os,math,json; sys.argv=['x','none']; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import bpy; from mathutils import Vector
import film,shots; from shots import SHOTS,V,KEY; import ep; from ep import Ep,B,SC,look_up,Stage; from people import PEOPLE,Person; from places import LIMIT; HERE=film.F
from sets import SETS; from rigbase import reset
E=Ep(SHOTS,V,HERE+'/audio')
BOX=dict(cls=((-11.2,-22.8,1.0),(19.2,12.3,14.6)),cor=((-6.25,-46,.9),(6.25,30.5,13.0)),bed=((-10.5,-11.6,1.2),(10.6,8.6,12.6)),str=((-90,-17.8,.9),(90,14.2,30)),**LIMIT)
#        what is seen: height of the frame, its centre, lens, side angle wanted, camera height above the floor
SIZE=dict(full=(11.4,4.6,27),fulllow=(11.6,5.2,24),fullhigh=(12.4,4.2,28),mfull=(8.3,5.5,32),mlow=(8.0,5.9,28),med=(6.3,6.35,35),mcu=(5.0,6.9,42),cu=(3.5,7.6,54))
HGT=dict(full=6.2,fulllow=2.0,fullhigh=11.6,mfull=6.6,mlow=3.2,med=7.0,mcu=7.3,cu=7.7)
SOLO=['mfull','med','full','mlow','mcu','fullhigh','med','fulllow']; DUO=['two','mfull','med','twolow','mcu','full','twohigh','mlow']
MOVE=['arc','push','truck','crane','pull','arcL','push','rise']
FORCE=json.load(open(HERE+'/force.json')) if os.path.exists(HERE+'/force.json') else {}
def tops(s,k):
    if k in PEOPLE: a=s['cast'][k]; pz=(look_up(a['pose'],k)['p'].get('pz',0) if a.get('pose') else 0); h,_=E.head(s,k); return pz,(h.z-a.get('z',0))/max(3.,7.75+pz)
    b=B.get(s['cast'][k].get('b','stand'),{}); return b.get('pz',0),s['cast'][k].get('sc',SC.get(k,1))
def pt(s,k,q): x,y,z,r=E.root(s,k,q*(s['t1']-s['t0']),q); return Vector((x,y,z)),r
class Scene_:
    def __init__(c,st): reset(); SETS[st][0](); c.dg=bpy.context.evaluated_depsgraph_get(); c.st=st
    def hit(c,a,b):   # is there anything solid between a and b?
        d=b-a; L=d.length; ok,loc,*_=bpy.context.scene.ray_cast(c.dg,a,d/L,distance=L-.3); return ok
    def inside(c,p): lo,hi=BOX[c.st]; return all(l<=v<=h for l,v,h in zip(lo,p,hi)) and not any(c.hit(p,p+Vector(d)*.9) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0)))
def solve(sc,s,size,move,az0,prev,strict=1):
    who=s['cam'][0]; P0,r=pt(s,who,.05); P1,_=pt(s,who,.95); pz,k=tops(s,who); two=size.startswith('two'); others=[q for q in s['cast'] if q!=who]
    if two and not others: two=False; size=dict(two='full',twolow='fulllow',twohigh='fullhigh')[size]
    best=None; base=size if not two else dict(two='mfull',twolow='mlow',twohigh='fullhigh')[size]; cov,cz,lens=SIZE[base]; h=HGT[base]
    if two:
        o=max(others,key=lambda q:-(pt(s,q,.5)[0]-P0).length); O,_=pt(s,o,.5); sep=(O-P0).length; mid=(O-P0)*.5; cov=max(cov,(sep+4.6)*9/16,9.4)
        if sep>14: return None
    else: mid=Vector((0,0,0))
    cz=(cz+pz*.75)*k; h=max(1.2,(h+pz*.6)*k) if size not in('fullhigh','twohigh') else h; cov*=k*(1 if pz>-1 else .92)
    azs=[az0*g for g in(1,-1)]+[a*g for a in(20,32,45,58,72,88) for g in(1,-1)]
    if two: azs=[a*g for a in(90,75,60,105,45) for g in(1,-1)]
    for lf in(1.,.88,.78,.68):
        ln=lens*lf; D=cov*ln/20.25
        for i,az in enumerate(azs):
            sgn=1 if az>=0 else -1
            def at(P,daz=0,kd=1.,dh=0,side=0):
                a=r+math.radians(az+daz); d=Vector((math.sin(a),-math.cos(a),0)); rt=Vector((math.cos(a),math.sin(a),0)); c=P+mid+Vector((0,0,0)); c.z=max(P.z,0); return c+d*D*kd+Vector((0,0,h+dh))+rt*side
            tg=lambda P,dz=0,side=0:(lambda a:P+mid+Vector((math.cos(a),math.sin(a),0))*side+Vector((0,0,cz+dz)))(r+math.radians(az))
            m=move; L1=ln
            if m in('arc','arcL'): w=(16 if size in('cu','mcu') else 24)*(1 if m=='arc' else -1); A,Bp=at(P0,-w/2),at(P1,w/2); t0,t1=tg(P0),tg(P1)
            elif m=='push': A,Bp=at(P0,3,1.12,.5),at(P1,-3,.84,-.2); t0,t1=tg(P0,-.1),tg(P1,.25)
            elif m=='pull': A,Bp=at(P0,-4,.80),at(P1,4,1.14,.8); t0,t1=tg(P0,.3),tg(P1,-.2)
            elif m=='truck': q=.17*D*sgn; A,Bp=at(P0,0,1,0,-q),at(P1,0,1,0,q); t0,t1=tg(P0,0,-q*.35),tg(P1,0,q*.35)
            elif m=='crane': A,Bp=at(P0,-5,1.02,2.9),at(P1,5,.95,-.8); t0,t1=tg(P0,-.2),tg(P1,.1)
            elif m=='rise': A,Bp=at(P0,5,.97,-min(h-1.2,3.0)),at(P1,-5,1.,1.2); t0,t1=tg(P0,.35),tg(P1)
            elif m=='vertigo': A,Bp=at(P0,0,1.0),at(P1,0,.60); L1=ln*.60; t0,t1=tg(P0),tg(P1)
            elif m=='still': A,Bp=at(P0,1),at(P1,-1); t0,t1=tg(P0),tg(P1)
            M=(A+Bp)/2; M+=(M-(t0+t1)/2).normalized()*((A-Bp).length**2/8/max(D,1)) if m.startswith('arc') else Vector((0,0,0))
            c=lf<1 and (1-lf)*3.2 or 0; c+=abs(abs(az)-abs(az0))/40 if not two else i*.12; c+=0 if az*az0>0 else .12
            if prev and prev[0]==who and abs(prev[1]-az)<22: c+=.7
            bad=0
            for p in(A,M,Bp):
                if not sc.inside(p): bad+=4
            for p,P in((A,P0),(Bp,P1)):
                for zz,w in((7.4+pz,3),(5.2+pz*.8,1.5),(1.2 if size.startswith(('full','two')) else 4.0,.5)):
                    if sc.hit(p,P+Vector((0,0,max(.6,zz*k)))): bad+=w
                for q in others:   # nobody stands in front of the face
                    O,_=pt(s,q,.05 if p is A else .95); d=(P-p).xy; Lq=d.length; d/=Lq; f=(O-p).xy.dot(d); off=abs((O-p).xy.cross(d))
                    if .5<f<Lq-.8 and off<1.25+.9*f/Lq: bad+=2.2
            c+=bad
            if best is None or c<best[0]: best=(c,dict(p=[tuple(A),tuple(M),tuple(Bp)],t=[tuple(t0),tuple(t1)],l=[ln,L1],size=size,move=m,az=az,bad=bad,fs=dict(cu=3.,mcu=3.6,med=4.5).get(size,7.)))
        if best[0]<1.2: break
    return best
def widen(sc,s,i,raw=0):
    """shots with a hand-placed camera: keep the picture, give it a longer, curved travel"""
    _,l0,l1,t0,t1,lens,*o=s['cam']; o=o[0] if o else {}; a,b,t0,t1=map(Vector,(l0,l1,t0,t1)); D=(a-t0).length; go=(b-a); D1=(b-t1).length; people=len(s['cast'])>0
    if D<7 or lens>=44: w=.10
    else: w=.20
    want=w*D; side=Vector((-(t0-a).y,(t0-a).x,0)).normalized()*(1 if i%2 else -1); up=Vector((0,0,1)); out=None
    for f in((0.,) if raw else (1.,.7,.45,.2,0.)):
        for sg in(1,-1):
            for dz in((.10,-.05) if i%3 else (-.10,.06)):
                A=a-side*sg*want*.5*f-up*D*dz*f; Bp=b+side*sg*want*.5*f+up*D*dz*f*.6
                if go.length<want*.5 and D>9: Bp+=(t1-b).normalized()*want*.5*f
                M=(A+Bp)/2
                if all(sc.inside(p) for p in(A,M,Bp)) and not(people and any(sc.hit(p,pt(s,k,q)[0]+Vector((0,0,5))) for p,q in((A,.05),(Bp,.95)) for k in list(s['cast'])[:1])): out=(A,M,Bp); break
            if out: break
        if out: break
    if not out: out=(a,(a+b)/2,b)
    return dict(p=[tuple(v) for v in out],t=[tuple(t0),tuple(t1)],l=[lens,lens],size='hand',move='wide',az=0,bad=0,fs=o.get('fs',7.),e=o.get('e','s'))
if __name__=='__main__':
    out={}; rep=[]
    for st in dict.fromkeys(s['set'] for s in SHOTS if not s.get('card')):
        sc=Scene_(st); prev=None; ns=nd=nm=0
        for s in SHOTS:
            if s['set']!=st or s.get('card') or s['cam'][0]=='pov': continue
            i=s['i']; f={**s.get('cx',{}),**FORCE.get(str(i),{})}
            if s['cam'][0]=='hand':     # an insert of what a hand holds
                _,k,sd,dist=s['cam']; A=Person(k); D_=s['t1']-s['t0']; p=E.acting(s,k,.5*D_,.5,s['t0']+.5*D_); x,y,z,r0=E.root(s,k,.5*D_,.5); p.update(x=x,y=y,z=z,rot=r0,sc=1); A.pose(**p); g=A.grip(0 if sd=='L' else 1).translation; [o.__setattr__('hide_render',True) for o in A.objs()]; a=r0+math.radians(s['cam'][4] if len(s['cam'])>4 else -38); d=Vector((math.sin(a),-math.cos(a),0)); c=dict(p=[tuple(g+d*dist*1.15+Vector((0,0,1.5))),tuple(g+d*dist+Vector((0,0,1.2))),tuple(g+d*dist*.82+Vector((0,0,1.1)))],t=[tuple(g+Vector((0,0,.1)))]*2,l=[44,46],size='hand!',move='push',az=0,bad=0,fs=4.)
            elif s['cam'][0]=='abs': c=widen(sc,s,i,f.get('raw',1)); c['t']=[(x,y,z+f.get('up',0)) for x,y,z in c['t']]; g=f.get('part',1); mx=lambda p,q,g:tuple(u+(v-u)*g for u,v in zip(p,q)); c['p']=[c['p'][0],mx(c['p'][0],c['p'][1],g),mx(c['p'][0],c['p'][2],g)]; c['t'][1]=mx(c['t'][0],c['t'][1],g)
            else:
                insert=s['cam'][2]<0 or 0; who=s['cam'][0]; az=s['cam'][1]; o=s['cam'][5] if len(s['cam'])>5 else {}; duo=len(s['cast'])>1
                if s.get('hd') and s['line'] in KEY: size='cu'; mv='push'
                elif o.get('tz',0)<=-1.5: size='med'; mv='rise'
                elif duo: size=DUO[nd%len(DUO)]; nd+=1; mv=MOVE[nm%len(MOVE)]; nm+=1
                else: size=SOLO[ns%len(SOLO)]; ns+=1; mv=MOVE[nm%len(MOVE)]; nm+=1
                if abs(az)>100: size='mfull'
                size=f.get('size',size); mv=f.get('move',mv); az=f.get('az',az if abs(az)>12 else 14*(1 if i%2 else -1))
                r_=solve(sc,s,size,mv,az,prev)
                if r_ is None or r_[1]['bad']>3:
                    for alt in('mfull','med','mcu'):
                        q=solve(sc,s,alt,mv if alt!='mcu' else 'push',az,prev)
                        if q and (r_ is None or q[0]<r_[0]): r_=q
                        if r_ and r_[1]['bad']<1: break
                c=r_[1]; prev=(who,c['az'])
            out[i]=c; rep.append((i,s['line'],c['size'],c['move'],round(c['az']),c['bad'],round(c['l'][0])))
    json.dump(out,open(HERE+'/cams.json','w')); from collections import Counter; print(Counter(r[2] for r in rep)); print(Counter(r[3] for r in rep)); print('problems',[r for r in rep if r[5]>=1])
