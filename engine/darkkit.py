"""People, things and movement of the film 'dark' (the sun does not rise).
People: ned (the old man with the lamp, 80), ada (his daughter), adag (eleven years ago), busman, pilota, fisha fishb fishc fishd (oilskins), grump (the angry man), shades_ (sells sunglasses), sci0-2 (white coats),
coat0-13 (grown people dressed for the snow), wee0-9 (children dressed for the snow), boyw / sisw / mumw / dadw (the family with scarves).
Things: sbike (a bicycle without wheels), crank, dynw, valise, bhat (knitted hat), pback / pfront (the photograph on the wall), lorry, chutep, bflow, eggn, torch_.
Live: bike_(at,rot,rps) + in the cast pedal=rps (the feet turn the pedals); wire_(); hat_(who); breath_(who,...); photo_(q0,q1) turns the photograph round; lorry_(at,r,beam); rooster_(at,mad); bflowers_(L); ray_(q0,q1) light on its way from the sun to the earth; lampstar_() the lamp seen from the hill; chute_(who)."""
import math,numpy as np,random
from things import *
import things,fx,animals,toon
from things import _pil,bx3
from vehicles import tyre2,loaf,ring3
from wonder import M_
from animals import live
from extras import PEOPLE,add,man,lady,_b,_g,E_,K_
from people import P_,close_fit
from mathutils import Matrix,Euler,Vector
from PIL import Image as PIMG,ImageDraw as ID_
S,C=math.sin,math.cos; _before=set(PEOPLE)
WHT,BLK,BRN,DBR='#F1EFF2','#24222E','#6B4A34','#4A2E22'
add('ned',b=dict(leg=.70,tor=.78,neck=1.10,w=.88,d=.92,form='boy',hand=1.04,shoe=.98,cp=.10,aw=.94),sc=1.26,top='#6E7F62',cloth='sweater',slv='rib',pants='#5A4636',legs='straight',legt='trouser',shoe='#7A4A2C',feet='low',hair='tufts',hairc=WHT,tache='walrus',tachec=WHT,scarf='#B8443C',lay=E_(er=1.16,by=.42,my=-.66,tz=-.44,bg=(.93,.92,.94),brow=1.25,wr=2))
for n_,t_,h_ in(('ada','#8E2F48','mother'),('adag','#E2A83A','mother')): add(n_,b=dict(leg=.80,tor=.80,w=.84,d=.92,form='girl',bust=.08,aw=.92,lw=.90,hand=.92,shoe=.95),sc=1.20,top=t_,cloth='sweater',slv='rib',pants='#3A4256',legs='slim',shoe='#4A3428',feet='leather',hair=h_,hairc='#7A3F2A',plain=1,cols=dict(bow='#7A3F2A',petal='#F2D489',pin='#F2D489'),scarf='#E8D8B8' if n_=='ada' else None,lay=dict(ey=-.10,by=.25,my=-.52,cx=.55,cy=-.33,bl=1.,lash=1,brow=.9,ex=.35,er=1.20))
man('busman','#2F4A7A','sweater','#2B3348','cap','#24365C',sc=1.25,w=1.02,tache='handle',scarf='#E0A326',cols=dict(strap='#E0A326',bill='#1D2B40'))
man('grump','#8A5A2E','sweater','#3E3A40','beanie','#3E4A5C',sc=1.27,w=1.04,tache='walrus',scarf='#3E6A5A')
man('sunman','#F2B23C','tee','#3A5A8A','curly',BLK,sc=1.22,sleeve='short')
lady('pilota','#D9702E','#D9702E',None,'close','#3A2A24',.88,None,1.18); PEOPLE['pilota'].update(cloth='sweater',slv='rib',scarf='#F4F0E4',glove='#5A4030')
for i,(c,h,hc) in enumerate((('#F0B632','beanie','#C8402F'),('#F0B632','cap','#2B3E5A'),('#E8952A','beanie','#2F6F7A'),('#F0B632','flatcap','#5A4A3A'))): man('fish'+'abcd'[i],c,'sweater','#C98A1E','%s'%h,hc,sc=1.20+.03*(i%3),w=(1.0,.92,1.04,.94)[i],tache=(None,'handle','walrus','walrus')[i],scarf=('#2F6F7A','#C8402F','#F4F0E4','#3E6A5A')[i],cols=dict(strap='#E0A326',bill='#1D2B40',lock='#CFCBD8'))
for i,(h,hc,g) in enumerate((('grandpa','#B9BABF','round'),('curly',BLK,'thin'),('short',DBR,'round'))): man('sci%d'%i,'#F4F6FA','shirt','#4A5468',h,hc,sc=1.2+.03*i,w=.92,glass=g,collar='shirt',shirt='#F4F6FA')
_c=('#B8443C','#2F6F7A','#D98A22','#5A4E8A','#4F8A5A','#C8587A','#3A5A9A','#8A5A3A','#7A8F3A','#A83A6A','#3F8F98','#C86A32','#6A6F86','#D8B040'); _s=('#F2E3B8','#E0A326','#3F6A8A','#F0C8A0','#D8433E','#F4F0E4','#E07A2E','#7FB8B0','#F4F0E4','#F2C23C','#C8402F','#3F5F8A','#E8A0A8','#5A7A4A'); _h=('beanie','flatcap','cap','beanie','flatcap','beanie','cap'); _q=('close','mother','kerchief','grandma','mother','close','kerchief')
for i in range(14):
    if i%2: lady('coat%d'%i,_c[i],('#3A4256','#4A3A34','#2F4A5A','#5A4A5A')[i%4],None,_q[i//2],(BLK,DBR,'#C8583A',BRN,'#B9BABF','#8A4A2A','#3F7F86')[i//2],(.86,.94,1.0,.90)[i//2%4],'round' if i==7 else None,1.14+.02*(i%3)); PEOPLE['coat%d'%i].update(cloth='sweater',slv='rib',scarf=_s[i],glove=_s[i])
    else: man('coat%d'%i,_c[i],'sweater',('#3A4256','#4A3A34','#2F4A5A','#5A4A3E')[i%4],_h[i//2],('#3A4A6A','#5A4A3E','#2B3E5A','#8A3A34','#4A4A54','#3E6A5A','#6A4A34')[i//2],sc=1.20+.03*(i%3),w=(.92,1.02,.96)[i%3],tache=('handle',None,'walrus',None)[i//2%4],scarf=_s[i],cols=dict(strap='#E0A326',bill='#24303E',lock='#8A5A3A')); PEOPLE['coat%d'%i]['glove']=_s[i]
for i in range(10): add('wee%d'%i,b=dict(leg=.48+.03*(i%3),tor=.44+.02*(i%2),w=.78+.03*(i%3),d=.82,form='kid',arm=.64,aw=.80,lw=.84,hand=.70,shoe=.76,neck=1.03,nk=.22,hipw=.92),sc=1.13+.03*(i%4),top=_c[(i*3+2)%14],cloth='sweater',slv='rib',pants=('#3A4A6A','#5A4A3E','#2F4A5A')[i%3],legs='straight',shoe='#6A4630',feet='leather',hair='bobble' if i%2 else 'beanie',hairc=_c[(i*5+1)%14],cols=dict(band='#F6F0E2',cuff='#F6F0E2',lock=(DBR,'#8A4A26',BLK,'#D8A040')[i%4],tie='#D83A3A'),scarf=_s[(i*3)%14],glove='#F6F0E2',lay=E_(er=1.28,ey=-.12,by=.24,my=-.52,cx=.60,cy=-.38,bl=1.,lash=i%2,ex=.37,brow=.8))
PEOPLE['boyw']=dict(PEOPLE['boy'],scarf='#F2B632'); PEOPLE['sisw']=dict(PEOPLE['sister'],scarf='#EE5A66',glove='#EE5A66',top='#F2F4FA',sleeve=None,cloth='sweater',slv='rib'); PEOPLE['mumw']=dict(PEOPLE['mother'],scarf='#FFC83B',glove='#FFC83B'); PEOPLE['dadw']=dict(PEOPLE['father'],scarf='#C8683A')
for v in [PEOPLE[k] for k in set(PEOPLE)-_before if PEOPLE[k].get('tache')]: v['tachec']='#4A2E22' if v.get('tachec') not in (WHT,) else WHT
close_fit({k:v for k,v in PEOPLE.items() if k not in _before})
for k in set(PEOPLE)-_before:
    for a in [a for a,x in PEOPLE[k].items() if x is None]: del PEOPLE[k][a]
COL.update(sbk='#3F6F86',sbs='#5A3A2A',sbw='#7A5636',sbw2='#9A7450',cop='#C8783A',vls='#8A4E2E',vls2='#5A301C',htp='#EE6A8A',htc='#FFF4F0',trk='#C8483A',trk2='#E8E2D4',logw='#8A5A34',loge='#E0B478',chu='#F0803C',chw='#FBF6EA',blf='#2A2430',bls='#3A3A34',ros='#E8E0D4',ros2='#C8683A',ros3='#D83A34',ros4='#F2B23C',ros5='#2F5A4A',pbk='#8A6A48',pbk2='#6A4A30',wir='#2A2630',snh='#F4F8FF')
# ---------------------------------------------------------------- the bicycle without wheels (he sits over (0,0), looks to -y)
BC=(0.,-1.05,1.78); BR=.40; SEATH=4.15; BAR=(.50,-2.22,5.02)
def sbike():
    g=[box((.42,6.4,.34),(q*.95,-1.0,.17),'sbw',b=.06) for q in(-1,1)]+[box((2.5,.46,.30),(0,y,.42),'sbw2',b=.05) for y in(-3.7,1.5)]
    g+=[rod([(0,1.5,.5),(0,.55,2.9)],.13,'sbk'),rod([(0,-3.7,.5),(0,-2.75,4.6)],.13,'sbk'),rod([(0,.55,2.9),(0,BC[1],BC[2])],.12,'sbk'),rod([(0,BC[1],BC[2]),(0,-2.95,3.9)],.13,'sbk'),rod([(0,.55,2.95),(0,-2.88,4.2)],.12,'sbk'),rod([(0,1.5,.5),(0,BC[1],BC[2])],.08,'sbk')]
    g+=[rod([(0,.62,2.7),(0,.30,3.85)],.10,'steel'),(blob((0,.28,SEATH-.13),(.40,.66,.15),None,14,24),'sbs',None,.9),(blob((0,-.40,SEATH-.13),(.17,.44,.12),None,12,18),'sbs',None,.7)]
    g+=[rod([(0,-2.75,4.5),(0,-2.80,4.95)],.10,'steel'),rod([(-BAR[0]-.26,BAR[1]+.05,BAR[2]),(-.62,-2.62,BAR[2]+.02),(-.2,-2.82,BAR[2]),(.2,-2.82,BAR[2]),(.62,-2.62,BAR[2]+.02),(BAR[0]+.26,BAR[1]+.05,BAR[2])],.075,'steel')]+[rod([(q*(BAR[0]-.30),BAR[1]-.02,BAR[2]),(q*(BAR[0]+.34),BAR[1]+.06,BAR[2])],.10,'sbs') for q in(-1,1)]
    return g+[box((.9,.7,.8),(.0,-3.75,1.0),'cop',b=.10),rod([(.0,-3.75,1.4),(.0,-3.75,1.75)],.09,'steel')]
def crank(): return [rod([(-.30,0,0),(.30,0,0)],.09,'steel'),(sweep(np.array([[.14,0,0],[.20,0,0]]),.44,m=30,side=(0,1,0),cap=(.02,.02)),'steel',None,.6),rod([(.24,0,0),(.24,BR,0)],.065,'steel'),rod([(-.24,0,0),(-.24,-BR,0)],.065,'steel')]
def dynw(): return [ring3((0,0,0),.98,.10,'x',34,'cop',.8,10),(sweep(np.array([[-.12,0,0],[.12,0,0]]),.20,m=18,side=(0,1,0),cap=(.03,.03)),'steel',None,.5)]+[rod([(0,.18*C(a),.18*S(a)),(0,.93*C(a),.93*S(a))],.05,'cop',.5) for a in np.arange(5)*TAU/5]
def pedphase(rps,u,D=1.): return (rps(u/max(.01,D)) if callable(rps) else rps*u)*TAU
def bike_(at,r=0.,rps=1.1,z=0.):
    """rps: turns a second, or a function of q that gives the turns made so far"""
    def f(T,sh,u,q,t):
        ph=pedphase(rps,u,sh['t1']-sh['t0']); B=Matrix.Translation((*at,z))@Matrix.Rotation(r,4,'Z'); P=T.P.t.put; P('sbike',B,1.); P('crank',B@Matrix.Translation(BC)@Matrix.Rotation(ph,4,'X'),1.); P('dynw',B@Matrix.Translation((0,-2.55,1.72))@Matrix.Rotation(ph*2.6,4,'X'),1.)
        for sd,a in((-1,ph+math.pi),(1,ph)): P('pedal_',B@Matrix.Translation((sd*.42,BC[1]+BR*C(a),BC[2]+BR*S(a))),1.)
        A=lambda s: BC[1]+0*s; b=[(.17,BC[1]+.44*C(a),BC[2]+.44*S(a)) for a in np.linspace(math.pi/2,-math.pi/2,2)]+[(.17,-2.55+.20*C(a),1.72+.20*S(a)) for a in np.linspace(-math.pi/2,math.pi/2,2)]; live(T,'tape',[rod([b[0],b[3]],.03,'wir',.3,6),rod([b[1],b[2]],.03,'wir',.3,6)],B,1.)
    return f
def wire_(P): return lambda T,sh,u,q,t: live(T,'tape',[(sweep(spl(P,40),.055,m=8),'wir',None,.5)],Matrix.Identity(4),1.) and None
# ---------------------------------------------------------------- what is worn or carried
def valise(): return [box((2.3,.80,1.55),(0,0,0),'vls',b=.16),rod([(-.42,0,.76),(-.36,0,1.02),(.36,0,1.02),(.42,0,.76)],.075,'vls2',.7)]+[box((.16,.86,1.60),(q*.72,0,0),'vls2',b=.05,ol=.6) for q in(-1,1)]+[box((.24,.12,.20),(q*.72,-.42,.52),'gold',b=.04,ol=.4) for q in(-1,1)]
def bhat():
    a=np.linspace(0,TAU,61); pr=((1.02,.0),(1.05,.22),(1.02,.46),(.90,.80),(.62,1.08),(.26,1.22),(.02,1.25)); G=np.array([[(r*C(x)*(1+.012*C(x*20)),r*S(x)*(1+.012*C(x*20)),z) for x in a] for r,z in pr]); g=[(G,'htp',None,1.),(sweep(np.stack([1.06*np.cos(a),1.06*np.sin(a),a*0+.02],1),.17,.15,m=12,side=(0,0,1),cap=(0,0)),'htc',None,.9),(blob((0,0,1.42),(.33,.33,.31),None,16,24),'htc',None,.9)]; return g
def headm(c): return c.root.matrix_world@Matrix.Translation(Vector([float(x) for x in c.hc]))@Euler(tuple(c.head.o.rotation_euler)).to_matrix().to_4x4()
def hat_(who,s=1.,z=.42,y=.10,tilt=.20,fall=None):
    """a knitted hat on somebody's head; fall=(q0,q1): it is put on, from above"""
    def f(T,sh,u,q,t):
        k=0. if fall is None else 1-max(0.,min(1.,(q-fall[0])/(fall[1]-fall[0]))); 
        if k>=1 and fall: return
        T.P.t.put('bhat',headm(T.C[who])@Matrix.Translation((0,y,z+1.5*k*k))@Matrix.Rotation(-tilt,4,'X'),s)
    return f
def breath_(*who,a=.30,s=1.,v=.42):
    """breath that can be seen in the cold"""
    def f(T,sh,u,q,t):
        for i,w in enumerate(who):
            if w not in T.C or w not in sh['cast']: continue
            M=headm(T.C[w]); p0=M@Vector((0,-1.12,-.46)); d=(M.to_3x3()@Vector((0,-1,.10))).normalized(); k=(t*v+i*.37)%1
            c_=toon.CAM[0]
            if c_ and (Vector(c_)-p0).normalized().dot(d)>.72: continue      # straight into the lens it would only be a grey spot on the face
            if k<.62:
                for j in range(4): h=k/.62-.07*j; h>0 and fx.puff(T,tuple(p0+d*(.75+1.7*h)+Vector((.10*S(j*2+t),0,.55*h*h))),(.14+.42*h)*s,'#EAF2FF',a*min(1,h*6)*(1-h)**1.2,j+i*5,t*.3+j)
    return f
def torch_(who='boyw',hand='R'):
    return None
def _portrait():
    import os; p=things.__file__.rsplit('/',1)[0]+'/pics/ada.png'; im=PIMG.new('RGB',(760,900),(214,196,160)); d=ID_.Draw(im); [d.ellipse((380-q,380-q,380+q,380+q),fill=(214+int((430-q)*.08),196+int((430-q)*.08),160+int((430-q)*.10))) for q in range(430,0,-12)]
    if os.path.exists(p): a=PIMG.open(p).convert('RGBA'); w=700; a=a.resize((w,int(a.height*w/a.width)),PIMG.LANCZOS); im.paste(a,(30,900-min(840,a.height)),a)
    return im
TEX.update(adap=lambda:_pil(_portrait())); COL['adap']='#D6C4A0'
fr_=lambda: [box((2.5,.12,.22),(0,0,q*1.38),'pbk2',b=.04) for q in(-1,1)]+[box((.22,.12,2.98),(q*1.15,0,0),'pbk2',b=.04) for q in(-1,1)]
def pfront(): return fr_()+[page(2.1,2.58,'adap','pbk',0,(0,-.03,0),th=.02),box((2.1,.05,2.6),(0,.05,0),'pbk',b=.01,ol=.3)]+[rod([(-.8,.10,.9),(0,.13,1.5),(.8,.10,.9)],.025,'wir',.3)]
PH=(1.35,8.72,8.2)      # where it hangs (lampr)
def photo_(k=0.,at=PH):
    """0: its back is shown, 1: the picture; a function of q turns it"""
    def f(T,sh,u,q,t): a=k(q) if callable(k) else k; T.P.t.put('pfront',Matrix.Translation((at[0],at[1]-.9*S(math.pi*a),at[2]+.02*S(math.pi*a)))@Matrix.Rotation(math.pi*(1-a),4,'Z'),1.)
    return f
# ---------------------------------------------------------------- the truck with the firewood; x is forward
def lorry():
    g=[loaf([(2.4,1.5),(2.4,7.2),(2.8,7.7),(5.2,7.7),(5.9,5.6),(8.2,5.1),(8.6,4.6),(8.6,1.5)],2.35,'trk',.28,1.2),bx3((-3.1,0,1.75),(11.6,4.5,.5),.06)] ; g=[g[0],(g[1],'black',None,.8)]
    g+=[(bx3((-3.2,0,2.35),(11.2,4.8,.5),.08),'trk2',None,1.)]+[(bx3((x,s*2.3,4.1),(.3,.24,3.4),.05),'trk2',None,.8) for x in(-8.4,-4.9,-1.5,1.9) for s in(-1,1)]
    for j,(n,z) in enumerate(((6,2.98),(5,3.68),(6,4.38),(5,5.08),(4,5.78))): g+=[x for i in range(n) for x in((sweep(np.array([[-8.5+.2*((i+j)%2),(i-(n-1)/2)*.74,z],[1.8-.25*((i*2+j)%3),(i-(n-1)/2)*.74,z]]),.37,m=16,side=(0,1,0),cap=(.02,.02)),'logw',None,.8),(sweep(np.array([[-8.53+.2*((i+j)%2),(i-(n-1)/2)*.74,z],[-8.50+.2*((i+j)%2),(i-(n-1)/2)*.74,z]]),.30,m=16,side=(0,1,0),cap=(.02,.02)),'loge',None,.3))]
    for x in(5.9,-3.2,-6.6): g+=[(np.asarray(k[0])+[x,s*2.2,1.12],*k[1:]) for s in(-1,1) for k in tyre2(1.12,.7)]
    g+=[(bx3((8.7,0,1.6),(.4,4.9,.7),.1),'chrome',None,.8),(bx3((8.62,0,3.2),(.1,2.6,1.5),.04),'black',None,.5)]+[(bx3((8.70,0,2.7+.3*i),(.08,2.5,.10),.03),'chrome',None,.2) for i in range(4)]
    for s in(-1,1): g+=[(blob((8.62,s*1.85,3.2),(.16,.42,.42),None,14,22),'glow',None,.5),ring3((8.66,s*1.85,3.2),.46,.07,'x',26,'chrome',.4,8),(sheet(np.array([[[2.95,s*2.37,5.6],[5.55,s*2.37,5.6]],[[2.95,s*2.37,7.2],[5.05,s*2.37,7.2]]]),.02),'glassb',None,.5),(bx3((3.1,s*2.40,4.4),(.5,.08,.12),.03),'chrome',None,.2)]
    g+=[(sheet(np.array([[[5.98,-1.95,5.75],[5.98,1.95,5.75]],[[5.32,-1.85,7.35],[5.32,1.85,7.35]]]),.02),'glassb',None,.5),(blob((3.85,0,7.66),(1.45,2.25,.42),None,16,26),'snh',None,.8),(blob((-3.4,0,6.0),(5.1,1.9,.62),None,18,30),'snh',None,.8)]; return g
def lorry_(at,y=0.,r=0.,z=0.,beam=1.,s=1.):
    def f(T,sh,u,q,t):
        v=at(q,t) if callable(at) else (at,y,z,r); x,y_,z_,r_=v; M=Matrix.Translation((x,y_,z_+.04*S(t*13)))@Matrix.Rotation(r_,4,'Z')@Matrix.Rotation(.006*S(t*9),4,'X'); T.P.t.put('lorry',M,s); d=M.to_3x3()
        for sd in(-1,1): P=M@(Vector((8.8,sd*1.85,3.2))*s); beam and T.beams.append(dict(o=tuple(P),d=tuple(d@Vector((1,sd*.04,-.07))),a=.17,c=(1.,.90,.62),i=.9*beam,fall=.025)); T.glows.append((tuple(P),(1.,.82,.5),2.6*beam*s))
    return f
def chute_(who):
    """a parachute that was not taken off: it drags behind her"""
    def f(T,sh,u,q,t):
        c=T.C[who]; M=c.root.matrix_world.normalized(); g=[box((1.7,.7,2.0),(0,1.15,5.3),'chu',b=.2)]+[(sweep(spl([(s_*.5,-.0+.62,6.3),(s_*.62,-.55,5.7),(s_*.62,-.55,4.6),(s_*.5,.62,3.9)],16),.10,.05,m=8),'chw',None,.6) for s_ in(-1,1)]; n=17
        for i in range(9): a0,a1=-1.25+i*2.5/9,-1.25+(i+1)*2.5/9; U_=np.linspace(0,1,n); h=lambda a,v:(3.0*S(a)*(.35+v)*1.1+.12*S(v*9+i+t),1.3+6.6*v*C(a*.55),max(.10,5.0*(1-v)**1.7+.36*abs(S(v*7+a*3))*v+.18*S(a*8+v*5))); g.append((sheet(np.array([[h(a,v) for a in(a0,(a0+a1)/2,a1)] for v in U_]),.05),('chu','chw')[i%2],None,.8))
        live(T,'tape',g,M,1.)
    return f
# ---------------------------------------------------------------- small jokes
def rooster_(at,z=0.,r=0.,s=1.,mad=1.):
    """a cock who does not know any more what time it is"""
    def f(T,sh,u,q,t):
        w=S(t*15)*mad; k=t*3.1; tr=.7*S(k)*mad; hy=.18*S(t*23)*mad; g=[(blob((.0,0,1.75),(.92,.62,.78),rot(0,-.18,0),24,32),'ros2',None,1.),(sweep(spl([(.55,0,2.0),(.92,tr*.2,2.65),(1.02,tr*.5+hy,3.25)],10),[.44,.40,.36,.33,.31,.30,.29,.28,.28,.28],m=18),'ros4',None,.9)]
        hd=np.array([1.08,tr*.55+hy,3.42]); R_=rot(0,0,tr*.9); P=lambda *p: hd+R_@np.array(p,float); g+=[(blob(hd,(.36,.33,.36),R_,18,24),'ros4',None,.9),(sweep(np.array([P(.28,0,-.02),P(.52,0,-.03),P(.76,0,-.08)]),[.15,.10,.01],m=10),'ros4' if 0 else 'loge',None,.6)]
        g+=[(sweep(np.array([P(.26,0,-.16-.06*max(0,w)),P(.62,0,-.24-.14*max(0,w))]),[.10,.02],m=8),'loge',None,.4)]+[(blob(P(-.22+.2*i,0,.38+.08*(i==1)),(.13,.07,.20),R_,10,14),'ros3',None,.6) for i in range(3)]+[(blob(P(.30,0,-.36),(.08,.09,.18),R_,10,12),'ros3',None,.5)]
        for e in(-1,1): g+=[(blob(P(.14,e*.27,.08),(.15,.08,.17),R_,12,16),'white',None,.6),(blob(P(.20+.03*S(t*19+e),e*.33,.08+.05*C(t*17+e*2)),(.055,.04,.06),R_,8,10),'black',None,.0),(blob((-.10,e*(.66+.30*max(0,w)),1.92+.42*max(0,w)),(.66,.11,.40),rot(e*(.15+1.0*max(0,w)),-.25,0),14,22),'ros2',None,.9),(blob((-.42,e*(.72+.42*max(0,w)),1.80+.55*max(0,w)),(.46,.09,.26),rot(e*(.15+1.0*max(0,w)),-.45,0),12,18),'ros5',None,.8),rod([(.10,e*.26,1.1),(.14,e*.28,.10)],.055,'loge',.6),rod([(.14,e*.28,.08),(.48,e*.34,.05)],.045,'loge',.5),rod([(.14,e*.28,.08),(.42,e*.14,.05)],.045,'loge',.5)]
        for i in range(6): a=.5+.26*i; g.append((sweep(spl([(-.70,.10*(i%3-1),1.95),(-1.15-.25*C(a),.16*(i%3-1),2.5+.5*S(a)),(-1.5-.55*C(a)*1.2,.22*(i%3-1),2.35+.75*S(a)-.1*i)],10),np.linspace(.13,.05,10),m=10),('ros5','ros3','ros2')[i%3],None,.7))
        live(T,'birdr',g,Matrix.Translation((*at,z+.35*max(0,w)*mad))@Matrix.Rotation(r+.35*S(t*2.3)*mad,4,'Z'),s)
    return f
def bflow(): 
    g=[(sweep(spl([(0,0,0),(.05,0,.9),(.22,0,1.45),(.52,0,1.30)],14),.05,m=8),'bls',None,.6),(blob((.56,0,1.16),(.12,.12,.12),None,10,14),'bls',None,.5)]+[(blob((.56+.20*C(a),.20*S(a),1.02-.10*(i%2)),(.12,.08,.24),rot(.3*S(a),-.3*C(a),0),10,14),'blf',None,.6) for i,a in enumerate(np.arange(6)*TAU/6)]
    return g+[(blob((.18,0,.45),(.30,.10,.07),rot(0,.5,0),8,12),'bls',None,.5),(blob((.40,0,1.47),(.22,.16,.07),None,10,14),'snh',None,.4)]
def bflowers_(L): return lambda T,sh,u,q,t:[T.P.t.put('bflow',M_((x,y,z),(3*S(t*1.3+i),0,(i*67)%360)),s) for i,(x,y,z,s) in enumerate(L)] and None
SUNP,EARP=(-95.,298.,14.),(92.,234.,-4.)
def ray_(q0=0.,q1=1.,n=170):
    """light on its way: a front of sparks from the sun to the earth"""
    def f(T,sh,u,q,t):
        k=max(0.,min(1.,(q-q0)/(q1-q0))); A,B=Vector(SUNP),Vector(EARP); d=(B-A).normalized(); up=Vector((0,0,1)); sd=d.cross(up).normalized(); L=(B-A).length; f0=66+(L-66-20)*k
        for i in range(n):
            h=lambda j:fx.H(i,j); w=(h(1)**1.6)*min(130.,f0-52); x=f0-w; r=(3.+20.*(1-x/L))*(h(2)-.5)*1.2; p=A+d*x+sd*0+up*(r+1.6*S(t*2+i)); e=1-w/max(1.,min(130.,f0-52)); fx.ember(T,tuple(p),(.8+2.6*e*h(4)),('#FFF6C8','#FFD36A','#FFB03C')[i%3],.30+.65*e)
        p=A+d*f0; fx.ember(T,tuple(p),6.5,'#FFF8DA',.95); T.glows.append((tuple(p),(1.,.82,.4),26.))
    return f
def lampstar_(P=(-6.,146.4,-30.4),s=1.,c='#FFE2A0'):
    def f(T,sh,u,q,t): k=.86+.10*S(t*5.1)+.06*S(t*13.7); fx.ember(T,P,3.4*s*k,'#FFF4D0',1.); fx.ember(T,P,9.*s*k,c,.42); fx.ember(T,P,20.*s*k,'#FFB84A',.16); T.glows.append((P,(1.,.76,.36),22.*s*k))
    return f
BUILD.update(sbike=sbike,crank=crank,dynw=dynw,pedal_=lambda:[box((.42,.34,.12),(0,0,-.05),'sbs',b=.04,ol=.6)],valise=valise,bhat=bhat,pfront=pfront,lorry=lorry,bflow=bflow)
import hands; hands.G('valise',p=(0,0,1.02),n=(0,0,-1),th=(0,-1,0),z=-.38)
