import sys,os,time
from world import *
import toon,score,soundfile as sf
from score import S,V,dur,FPS,HIT,TICK,INK,FLICK,END
import os,sys; B=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,B+'../engine'); HX,HY=HERO
def ez(x,k='s'):
    x=max(0,min(1,x))
    if k=='b': c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
    if k=='l': return x
    if k=='o': return 1-(1-x)**3
    if k=='i': return x**3
    return x*x*(3-2*x)
NEU={**POSE,**FACE}
def track(base,keys,t):
    cur=dict(base)
    for k in keys:
        t0,d,to=k[:3]; e=k[3] if len(k)>3 else 's'
        if t<t0: break
        f=ez((t-t0)/d if d>0 else 1,e)
        for a,b in to.items():
            c=cur.get(a,NEU.get(a))
            if isinstance(b,str) or b is None or c is None: cur[a]=b
            elif isinstance(b,tuple): cur[a]=tuple(p+(q-p)*f for p,q in zip(c,b))
            else: cur[a]=c+(b-c)*f
    return cur
def blink(p,t,ts):
    for b in ts:
        if b<=t<b+.17: k=(.45,.02,.02,.55)[min(3,int((t-b)*24+.01))]; p['oL']=min(p.get('oL',1),k); p['oR']=min(p.get('oR',1),k); p['lid']=0
def env(id):
    a,sr=sf.read(f'{B}audio/{id}.wav'); h=sr//24; e=np.array([np.sqrt((a[i*h:(i+1)*h]**2).mean()) for i in range(len(a)//h+1)]); e/=np.percentile(e,90)+1e-6; e=np.convolve(e,[.2,.6,.2],'same')
    return lambda t: float(min(1.,e[int((t-V[id])*24+.01)])) if 0<=int((t-V[id])*24+.01)<len(e) and t>=V[id]-1e-6 else 0.
SIT=dict(pz=-1.5,fL=(-.60,-1.35,0),fR=(.60,-1.35,0),cp=.08)
REST=dict(aL=(-.78,-1.72,3.37),aR=(.78,-1.72,3.37),kL='flat',kR='flat',dL=(.25,-1,.02),dR=(-.25,-1,.02))
HOLD=dict(aL=(-1.13,-1.42,4.02),aR=(1.13,-1.42,4.02),kL='grip',kR='grip',dL=(.30,-.55,.80),dR=(-.30,-.55,.80),rL=1.25,rR=-1.25,eL=(-1,.3,-.7),eR=(1,.3,-.7))
PAPER=(0,-1.72,4.72); PT=.60; PW,PH=2.0,2.6
# ---------- live props ----------
def letter_img(p=0,h=1331):
    w=1024; im=PI.new('RGB',(w,h),(250,246,232)); d=ImageDraw.Draw(im)
    for y in range(210,h,88): d.line((0,y,w,y),fill=(176,200,226),width=4)
    d.line((120,0,120,h),fill=(232,140,140),width=5)
    for y,k in((h//3,226),(2*h//3,232)): d.line((0,y,w,y),fill=(k-20,k-24,k-40),width=7); d.line((0,y+7,w,y+7),fill=(255,253,244),width=5)
    ink=(28,48,140); f=FT('kalam-latin-700',118); d.text((560,60),'15 / 07',font=f,fill=ink)
    f=FT('kalam-latin-700',108)
    for i,s in enumerate(('Theek 10:15 baje,','khidki se door','hat jaana.')): d.text((150,285+i*132),s,font=f,fill=ink)
    if p>0:
        L=PI.new('L',(w,h),0); q=ImageDraw.Draw(L); f=FT('kalam-latin-700',128); T=['Ab peeche','mat dekhna.']; W=[q.textlength(s,font=f) for s in T]; tot=sum(W); done=p*tot
        for i,s in enumerate(T):
            c=max(0,min(1,(done-sum(W[:i]))/W[i])); l=PI.new('L',(w,h),0); ImageDraw.Draw(l).text((150+i*30,800+i*170),s,font=f,fill=255); l.paste(0,(int(150+i*30+c*W[i]),0,w,h)); L=PI.composite(PI.new('L',(w,h),255),L,l)
        im=PI.composite(PI.new('RGB',(w,h),(150,14,20)),im,L)
    return im
def pil_surf(im): 
    a=np.asarray(im.convert('RGBA'))[...,[2,1,0,3]].copy(); s=cairo.ImageSurface.create_for_data(memoryview(a.tobytes()) if 0 else bytearray(a.tobytes()),cairo.FORMAT_ARGB32,im.size[0],im.size[1]); return s
def paper_grid(w,h,curl=0,fold=0,n=19,t=.012):
    k=11; z=np.linspace(-h/2,h/2,n); x=np.concatenate([np.linspace(-w/2,w/2,k),np.linspace(w/2,-w/2,k)]); G=np.zeros((n,2*k,3)); UV=np.zeros((n,2*k,2))
    v=z/h+.5; y=curl*(v-.5)**2+fold*np.abs(((v*3)%1)-.5)*(1 if 1 else 0)
    G[...,0]=x; G[...,2]=z[:,None]; G[:,:k,1]=(y-t)[:,None]; G[:,k:,1]=(y+t)[:,None]; UV[:,:k,0]=np.linspace(.004,.996,k); UV[:,k:,0]=np.linspace(.99,.985,k); UV[...,1]=np.clip(v,.004,.996)[:,None]; UV[:,k:,1]=.02; return G,UV
class Letter:
    def __init__(s,name,w,h,im):
        s.root=empty(name); s.w,s.h=w,h; s.img=image('tex_'+name,8,8); s.img=put_image(s.img,pil_surf(im)); s.p=Part(name,s.root,[toon.toon('paper_'+name,lin('#FBF6E6'),lin('#D9D2C8'),-.5,.3,img=s.img)]); s.last=None; s.set()
    def set(s,curl=.12,fold=.05): G,U=paper_grid(s.w,s.h,curl,fold); s.p.set([(G,0,U,.55)])
    def ink(s,p):
        k=round(p,3)
        if k!=s.last: s.img=put_image(s.img,pil_surf(letter_img(k))); s.last=k
    def place(s,loc,M): s.root.location=loc; s.root.rotation_mode='QUATERNION'; s.root.rotation_quaternion=M.to_quaternion()
RX=lambda a:Matrix.Rotation(a,3,'X'); RY=lambda a:Matrix.Rotation(a,3,'Y'); RZ=lambda a:Matrix.Rotation(a,3,'Z')
def setup():
    global W,C,LET,FOLD,BALL,SH_,SHP,PANE,JAG,HANDS_,BR,BAT,BATR
    W=build(); C={}; global U_
    C['hero']=Char('hero'); C['fut']=Char('fut',hurt=1.,top='#1A58BE',cloth='torn'); C['friend']=Char('friend',hair='messy',hairc='#2A1A12',top='#2F9E62',cloth='plain',hood=False,pants='#39405A',shoe='#E9E4D8')
    for n,i,j,_,pal,fc in KIDS: C[n]=Char(n,**pal); C[n].seat=(COL[i],ROW[j]); C[n].fc=fc
    C['friend'].seat=(1.,3.4); C['friend'].fc={}
    LET=Letter('letter',PW,PH,letter_img()); f=PI.new('RGB',(700,400),(250,246,232)); d=ImageDraw.Draw(f); d.text((26,130),'Tumhare liye',font=FT('kalam-latin-700',74),fill=(28,48,140)); FOLD=Letter('fold',1.75,1.0,f); FOLD.set(0,.04)
    BATR=empty('bat'); BAT=Part('batp',BATR,[toon.toon('batm',lin('#E9C48A'),lin('#A9793F'))]); BAT.set([(sweep(np.array([[0,-.1,-.1],[0,-.1,-.7],[0,-.1,-.9],[0,-.1,-2.6]]),[.09,.09,.26,.28],[.09,.09,.10,.10],m=12),0)])
    BR=empty('ball'); R=.56; bm=toon.toon('ballm',lin('#C62A24'),lin('#7C1420'),-.05,.05,rim=.5,rimc=(1.,.45,.35)); sm=toon.toon('seam',(.92,.88,.80),(.6,.55,.55)); a=np.linspace(0,math.tau,41); BALL=Part('ball',BR,[bm,sm])
    BALL.set([(blob((0,0,0),R,n=24,m=36),0)]+[(sweep(np.stack([np.cos(a)*R*.985,np.sin(a)*R*.985,a*0+q],1),.028,m=8,side=(0,0,1),cap=(0,0)),1,None,0) for q in(-.09,.09)])
    gl=toon.toon('glass',lin('#D8F1FB'),lin('#8FC6E2'),.0,.3); r=random.Random(4); SH_=[]; HP=Vector((-12.05,3.0,7.4)); W['HP']=HP
    for i in range(44):
        n=r.choice((3,3,4)); q=r.uniform(.16,.62)*(1 if i%4 else 1.35); a0=r.uniform(0,6); P=[(math.cos(a0+k*math.tau/n+r.uniform(-.4,.4))*q,math.sin(a0+k*math.tau/n+r.uniform(-.4,.4))*q*r.uniform(.5,1.)) for k in range(n)]; P=(P+P)[:4] if n==3 else P; P=P[:3]+[P[3] if n==4 else tuple((u+v)/2 for u,v in zip(P[2],P[0]))]
        y0,z0=r.gauss(0,1.25),r.gauss(0,1.35); SH_.append((np.array(P),Vector((0,y0,z0)),Vector((r.uniform(5,17),y0*r.uniform(1.2,2.6)+r.uniform(-1.5,1.5),z0*r.uniform(1.,2.2)+r.uniform(-.5,4))),Vector((r.uniform(-9,9),r.uniform(-9,9),r.uniform(-9,9))),r.uniform(0,6)))
    SHP=Part('shards',empty('sh'),[gl]); shards(0)
    # jagged glass left in the frame + clean pane
    J=[]; ya,yb,za,zb=2.-3.7,2.+3.7,4.75,10.1
    for k in range(26):
        e=k/26*4; s=int(e); f=e-s; c=[(ya+(yb-ya)*f,za),(yb,za+(zb-za)*f),(yb-(yb-ya)*f,zb),(ya,zb-(zb-za)*f)][s]; w_=.62; d=[(1,0),(0,1),(-1,0),(0,-1)][s]; inn=[(0,1),(-1,0),(0,-1),(1,0)][s]; L=.45+1.0*U_(k,3)
        T=np.array([[c[0]-d[0]*w_,c[1]-d[1]*w_],[c[0]+d[0]*w_,c[1]+d[1]*w_],[c[0]+inn[0]*L+d[0]*.2,c[1]+inn[1]*L+d[1]*.2],[c[0]+inn[0]*L*.7,c[1]+inn[1]*L*.7]]); J.append((np.stack([np.concatenate([np.full((4,1),x),T.mean(0)+(T-T.mean(0))*k_],1) for x,k_ in((-12.12,.02),(-12.12,1),(-12.06,1),(-12.06,.02))]),0,None,.4))
    JAG=Part('jag',empty('jg'),[gl]); JAG.set(J)
    m=toon.new('pane'); t=[n for n in m.t.nodes if n.bl_idname=='ShaderNodeOutputMaterial'][0]; g=m.n('NewGeometry').outputs['Position']; s=m.n('SeparateXYZ'); m.l(g,s.inputs[0]); ad=m.n('Math',operation='ADD'); m.l(s.outputs[1],ad.inputs[0]); m.l(s.outputs[2],ad.inputs[1]); mm=m.n('Math',operation='PINGPONG'); m.l(ad.outputs[0],mm.inputs[0]); mm.inputs[1].default_value=2.6
    st=m.ramp(m_div(m,mm.outputs[0],2.6),[(.0,(.05,)*3),(.52,(.05,)*3),(.54,(.30,)*3),(.74,(.30,)*3),(.76,(.05,)*3),(.82,(.05,)*3),(.84,(.24,)*3),(.90,(.24,)*3),(.92,(.05,)*3)]); e=m.n('Emission'); tr=m.n('BsdfTransparent'); mx=m.n('MixShader'); m.l(st,mx.inputs[0]); m.l(tr.outputs[0],mx.inputs[1]); m.l(e.outputs[0],mx.inputs[2]); m.l(mx.outputs[0],t.inputs[0])
    PANE=[quad('pane',[(-12.08,y-3.7,4.7),(-12.08,y+3.7,4.7),(-12.08,y+3.7,12.7),(-12.08,y-3.7,12.7)],m.m) for y in(2.,-8.4,-18.8)]
    for p in PANE: p.visible_shadow=False
    ck=toon.toon('ckh',(.012,.014,.03),(.012,.014,.03)); cr=toon.toon('ckr',lin('#D6322B'),lin('#D6322B')); HANDS_=Part('ckhands',empty('ck'),[ck,cr]); clock(10,14,0)
def m_div(m,s,v): q=m.n('Math',operation='DIVIDE'); m.l(s,q.inputs[0]); q.inputs[1].default_value=v; return q.outputs[0]
def clock(h,mi,s):
    c=np.array(W['clock']); G=[]
    for a,L,w,d,mt,b in(((h%12+mi/60)/12,.72,.060,.10,0,.12),(mi/60,1.12,.045,.13,0,.15),(s/60,1.20,.018,.17,1,.26)):
        a*=math.tau; u=np.array([-math.sin(a),0,math.cos(a)]); G.append((sweep(np.linspace(c+[0,d,0]-u*b,c+[0,d,0]+u*L,4),w,.02,m=8,side=(math.cos(a),0,math.sin(a))),mt,None,0))
    G.append((blob(c+[0,.19,0],(.10,.05,.10),n=8,m=14),1,None,0)); HANDS_.set(G)
def shards(dt,slow=None):
    G=[]; HP=W['HP']
    for P,c,v,w,a0 in SH_:
        T=(v.z+math.sqrt(max(0,v.z**2+2*22*(HP.z+c.z-.05))))/22; q=max(0,min(dt,T)); k=min(1,dt/T) if T else 1
        pos=HP+c+Vector((v.x*q*(1-.18*q),v.y*q,v.z*q-11*q*q)); pos.z=max(.05,pos.z); e=Euler(tuple(Vector(w)*q)); M=np.array(e.to_matrix())
        if dt>=T: M=np.array(Euler((0,math.pi/2,a0)).to_matrix())
        if pos.x>18: pos.x=18
        th=.03; Z=lambda x,k:np.concatenate([np.full((4,1),x),P.mean(0)+(P-P.mean(0))*k],1)@M.T+np.array(pos); g=np.stack([Z(-th/2,.02),Z(-th/2,1),Z(th/2,1),Z(th/2,.02)]); G.append((g,0,None,.45))
    SHP.set(G)
def baked(n): return ['fut'] if n=='behind_b' else []
def onoff(o,on): o.hide_render=not on

# ---------- shots ----------
CAMS={}
def cam(n,q,t):
    """q: 0..1 across the shot -> loc,tgt,lens,fstop,focus,roll"""
    L=lambda a,b,k='s': tuple(p+(r-p)*ez(q,k) for p,r in zip(a,b)); hd=(HX,HY-.9,6.3); pw=Vector((HX,HY,0))+Vector(PAPER); nn=Vector((0,math.cos(PT),math.sin(PT))); up=Vector((0,-math.sin(PT),math.cos(PT)))
    ins=lambda u,x,d0,d1,l=34,k='s': (tuple(pw+nn*(d0+(d1-d0)*ez(q,k))+up*u+Vector((x,0,0))),tuple(pw+up*u+Vector((x,0,0))),l,3.2,None)
    if n=='wide': return L((-1.4,-12.3,8.0),(-1.7,-11.5,7.8),'l'),L((-2.7,3.0,4.75),(-3.1,3.2,4.85),'l'),30,5.,hd
    if n=='pull': return L((HX+.52,HY+.32,6.86),(HX+.42,HY+.22,6.76)),L((HX-.62,HY-2.22,3.1),(HX-.56,HY-2.16,3.1)),32,3.,None
    if n=='read': return L((-4.4,-4.4,5.8),(-4.7,-3.6,5.8)),(HX+.1,HY,5.55),44,2.2,hd
    if n=='date': return ins(.80,-.36,2.7,2.2,44)
    if n=='board': return L((-1.4,-12.4,8.8),(-1.7,-14.5,9.4),'o'),(-2.3,-23.6,10.4),52,6.,None
    if n in('eyes','last'): return L((HX+.25,HY-5.4,6.15),(HX+.15,HY-4.4 if n=='eyes' else HY-3.7,6.25),'o'),(HX+.0,HY,6.40),60,3.,(HX,HY-1.2,6.3)
    if n=='line': return ins(.12,0,3.0,2.45,36,'l')
    if n=='window': return L((HX+4.6,HY-3.0,6.0),(HX+3.9,HY-2.5,6.1)),L((-12,3.3,6.4),(-12,3.0,6.6)),30,4.,(HX,HY,6.3)
    if n=='lookup': return L((-5.6,-2.6,4.4),(-5.8,-2.0,4.4)),(HX+.1,HY-.1,6.0),40,2.2,hd
    if n=='clock': return L((1.6,-16.2,12.0),(1.9,-17.8,12.4),'l'),tuple(W['clock']),58,6.,None
    if n=='tick': return L((2.6,-18.6,13.0),(2.7,-19.4,13.2),'l'),tuple(W['clock']),58,6.,None
    if n=='friend': return L((-8.6,-1.9,6.1),(-8.0,-1.4,6.0)),(-.4,3.9,5.0),27,3.4,(1,3.4,6)
    if n=='tense': return L((-5.2,-3.2,5.4),(-5.9,-1.7,5.6)),(HX-.35,HY,6.05),44,2.,hd
    if n=='smash': return L((-3.0,-3.9,4.7),(-3.3,-3.5,4.8),'l'),(-9.3,3.2,6.35),25,6.,hd
    if n=='slow': return L((-5.9,-3.6,5.7),(-6.3,-2.9,5.7),'l'),L((-7.4,3.4,6.0),(-6.9,3.6,6.0),'l'),34,3.4,(HX,HY+1,5.9)
    if n=='class': return L((-7.6,1.9,7.0),(-6.8,1.7,6.8),'o'),(4.4,-.9,4.5),28,5.,(1,2,5)
    if n in('after','after2'): return L((-4.6,-3.0,5.0),(-5.0,-2.3,5.2)),(HX-.6,HY,5.75),36 if n=='after' else 46,2.8,hd
    if n=='floor': return L((-4.2,-1.9,1.5),(-4.7,-1.2,1.4)),(-5.9,2.4,.5),36,2.4,(-5.5,1.6,.5)
    if n=='newline': return ins(-.22,0,3.0,2.35,34,'s')
    if n=='eyes2': return L((HX+.9,HY-6.2,5.9),(HX+.5,HY-4.7,6.1)),(HX,HY,6.15),48,2.4,hd
    if n=='behind': return L((-9.2,-2.8,6.0),(-9.0,-2.4,6.05)),L((-2.0,5.5,5.8),(-1.7,5.5,5.8)),29,2.6,(HX,HY,6.2)
    if n=='door': return L((9.4,3.2,5.0),(10.6,5.4,5.6),'o'),L((15.1,13.4,5.8),(15.1,13.4,6.75),'o'),36,4.,(15,13.4,6.5)
POV=('date','line','newline','pull')
PO=dict(read=(0,-.10,-.50),eyes=(0,-.1,-.6),lookup=(0,-.15,-.85),window=(0,-.1,-.6),friend=(0,-.15,-.80),eyes2=(0,-.1,-.75),behind=(0,-.15,-.85),last=(0,-.1,-.8))
DIM=('eyes2','behind','door','last','newline')
def who(n):
    kids=[k[0] for k in KIDS]
    return dict(wide=['hero','friend','ivy'],friend=['hero','friend','dev'],window=['hero','dev','sam'],**{'behind':['hero','fut'] if False else ['hero'],'class':['friend','ria','sam','dev','zoya']},door=['fut'],board=[],clock=[],tick=[],smash=['hero'],floor=['hero']).get(n,['hero'])
def shot_at(t):
    for n,(a,b) in S.items():
        if a-1e-6<=t<b-1e-6: return n,t-a,(t-a)/(b-a)
def act(n,u,q,t):
    """hero pose+face for shot n at local time u"""
    v=lambda i:V[i]-S[n][0]; base={**SIT,**REST}; K=[]; bl=[]
    CH=dict(aL=(-.80,-1.05,5.12),kL='fist',dL=(.15,.25,1),eL=(-.5,-.9,-1.),hl=-.16)
    if n=='wide': base.update(CH,ht=-.55,hp=.05,cl=-.06,oL=.62,oR=.62,ms=-.1,mw=.18,gx=-.4,bh=.05); K=[(.55,.5,dict(ht=-.42,gx=-.1)),(1.35,.4,dict(hp=.16,ht=-.12,gy=-.6))]; bl=[.9]
    elif n=='pull':
        base.update(cp=.2,aR=(1.45,-1.10,3.36)); a=(-1.30,-2.05,3.42); K=[(0,.30,dict(aL=(-1.92,-1.98,3.44),dL=(-.05,-1,.02),kL='flat')),(.36,.10,dict(aL=(-1.90,-2.04,3.38))),(.55,.62,dict(aL=(-1.37,-1.24,3.38),dL=(.10,-1,.02)),'b')]
    elif n in('read','date','line','newline'):
        base.update(HOLD,hp=.20,gy=-.55,ms=-.15,mw=.17,bh=.1,ba=.2,oL=.85,oR=.85); 
        if n=='read': K=[(.08,.22,dict(gx=-.75)),(.34,.30,dict(gx=.7)),(.70,.12,dict(gx=-.7)),(.9,.3,dict(gx=.6)),(.62,.25,dict(bl=.8,br=-.3,hl=.09,ms=-.35),'b')]
        tr=.010*math.sin(t*46)+.007*math.sin(t*71) if n=='newline' and t>INK else 0; base['aL']=(base['aL'][0],base['aL'][1]+tr,base['aL'][2]+tr); base['aR']=(base['aR'][0],base['aR'][1]-tr,base['aR'][2]+tr)
    elif n=='eyes': base.update(HOLD,hp=.10,gy=-.35,oL=.9,oR=.9,ba=.1,ms=-.2,mw=.15); K=[(.10,.14,dict(oL=1.25,oR=1.25,es=1.10,ps=.62,bh=.75,ba=-.35,mo=.25,mw=.12,ms=0,gy=0,hp=.02,sweat=.4),'b')]
    elif n=='window': base.update(HOLD,ht=-.15,hp=.1); K=[(.15,.75,dict(ht=-1.15,hp=-.05,ct=-.22)),(1.0,.3,dict(hy=.05))]
    elif n=='lookup': base.update(HOLD,ht=-.6,hp=.05,ba=-.3,bh=.4,ms=-.4,mw=.18,oL=1.1,oR=1.1,ps=.8); K=[(.05,.26,dict(ht=.38,hp=-.24,gy=.75,gx=.3),'b')]; bl=[.12]
    elif n=='friend': base.update(HOLD,ht=.55,hp=.05,ba=-.4,bh=.4,ms=-.4); K=[(.4,.3,dict(ht=.95))]
    elif n=='tense':
        base.update(aL=(-.80,-1.70,3.38),aR=(.80,-1.70,3.38),kL='fist',kR='fist',dL=(.2,-1,-.1),dR=(-.2,-1,-.1),ba=-.7,bh=.45,ms=-.55,mw=.17,wob=.5,oL=1.12,oR=1.12,ps=.72,es=1.05,gloom=.45,sweat=.9,t=t,hp=.03)
        K=[(.12,.10,dict(gx=-.95)),(.12,.4,dict(ht=-.30)),(.58,.10,dict(gx=.8,gy=.6)),(.58,.4,dict(ht=.12,hp=-.08)),(.98,.10,dict(gx=-1.)),(1.0,.25,dict(ht=-.42,aL=(-.95,-1.35,3.6)))]
    elif n=='smash':
        h=HIT-S[n][0]; base.update(aL=(-.80,-1.70,3.38),aR=(.80,-1.70,3.38),kL='fist',kR='fist',ht=-.45,ba=-.7,bh=.5,ms=-.5,ps=.7,gloom=.4,sweat=.8,t=t); K=[(h-.20,.10,dict(oL=1.3,oR=1.3,es=1.12,ps=.5,mo=.5,mw=.2,cp=.16)),(h-.09,.26,dict(cp=-.62,py=.30,ht=-.65,hp=-.18,aL=(-1.55,-1.1,5.9),aR=(1.75,-.9,5.6),kL='open',kR='open',dL=(-.3,-.4,1),dR=(.4,-.3,1),mo=.9,uL=-.3,fL=(-.6,-1.9,.45),fR=(.6,-1.8,.25)),'b')]
    elif n=='slow': base.update(cp=-.60-.10*q,py=.30,hp=-.14,aL=(-1.75,-1.15,5.1+.3*q),aR=(1.8,-1.0,4.8+.35*q),kL='open',kR='open',dL=(-.5,-.4,1),dR=(.5,-.3,1),fL=(-.6,-1.9,.5),fR=(.6,-1.8,.3),oL=1.3,oR=1.3,es=1.13,ps=.55,bh=.9,ba=-.5,mo=.55,mw=.16,ms=-.1,ht=-.35+.75*q,gx=-1+2*ez(q),gy=.55,sweat=.9,t=t*.25,hz=.03*math.sin(q*3))
    elif n in('after','after2'):
        br=math.sin(t*9.5); base.update(cp=-.28,py=.12,aL=(-.95,-1.45,3.5),aR=(.95,-1.45,3.5),kL='claw',kR='claw',dL=(.2,-1,-.15),dR=(-.2,-1,-.15),oL=1.2,oR=1.2,es=1.07,ps=.7,ba=-.8,bh=.6,mo=.32+.10*br,mw=.17,ms=-.3,gloom=.4,sweat=1.,t=t,ht=-.7,gx=-.6); base['cp']+=.02*br
        if n=='after': K=[(.1,.5,dict(cp=.02,py=0)),(.45,.25,dict(ht=-.62,gx=-.8)),(.95,.3,dict(ht=.05,gx=.3,gy=-.5))]; bl=[.5]
        else: base.update(cp=.04,py=0,ht=.0,gx=0); K=[(.05,.30,dict(aR=(1.22,-.62,6.05),kR='flat',dR=(-.62,.15,.78),eR=(1,-.2,-.7),hp=.10,gy=.8)),(.5,.2,dict(mo=0,wob=.6))]; bl=[.42]
    elif n=='floor': base.update()
    elif n=='eyes2':
        base.update(HOLD,ba=-.95,bh=.6,ms=-.6,mw=.15,wob=.8,oL=1.2,oR=1.2,es=1.10,ps=.55,gloom=1.,sweat=1.,t=t,hp=.06,gy=-.3,blush=.3); K=[(.45,.2,dict(gy=0)),(V['n8']-S[n][0]+.75,.5,dict(gx=.95)),(1.55,.4,dict(ht=.12))]; bl=[.25]; base['hx']=.012*math.sin(t*50)
    elif n=='behind':
        f=FLICK-S[n][0]; base.update(HOLD,ba=-.95,bh=.6,ms=-.55,mw=.15,wob=.7,oL=1.15,oR=1.15,es=1.08,ps=.58,gloom=1.,sweat=1.,t=t,ht=.25,gx=.5,blush=.3); d=S[n][1]-S[n][0]; K=[(f,.08,dict(sq=.03,bh=.9,es=1.14)),(d-1.35,.55,dict(ht=1.05,gx=1.)),(d-.72,.60,dict(ht=1.95,ct=.45,hp=-.04))]
    elif n=='last': base.update(HOLD,ba=-.8,bh=1.,oL=1.3,oR=1.3,es=1.16,ps=.75,mo=.8,mw=.19,ms=-.1,gloom=1.,sweat=1.,t=t,blush=.2); K=[(.08,.35,dict(ps=.30))]
    p=track(base,K,u); blink(p,u,bl); po=PO.get(n)
    if po:
        for k in('aL','aR'): p[k]=tuple(a+b for a,b in zip(p[k],po))
    p['cp']=p.get('cp',0)+.012*math.sin(t*2.6); p['hz']=p.get('hz',0)+.012*math.sin(t*2.6-.5); return p
HFR=env('f1'); BFR=env('b1')
def others(k,n,u,q,t):
    c=C[k]; i=sum(map(ord,k)); base={**SIT,**REST,**c.fc}; K=[]; bl=[(i%7)*.31+.2,(i%5)*.4+1.7]; sx,sy=getattr(c,'seat',(0,0))
    if n=='wide':
        if k in('ria','zoya'): base.update(aR=(.55,-2.0,3.42),kR='point',dR=(-.2,-.8,-.55),hp=.28,gy=-.8,oL=.9,oR=.9,ms=.45,bh=.2); base['aR']=(.55+.10*math.sin(t*9+i),-2.0,3.42)
        elif k=='friend': base.update(ht=.3,ms=.9,aL=(-.80,-1.05,5.12),kL='fist',dL=(.15,.25,1),eL=(-.5,-.9,-1.),hl=-.12)
        elif k=='dev': base.update(hp=.42,eye='closed',mo=.14,mw=.07,hl=.2,cp=.22,hz=.03*math.sin(t*2.2))
        else: base.update(ht=.12*math.sin(t+i),ms=.3)
    elif k=='friend' and n=='friend':
        w=V['f1']-S[n][0]; e=HFR(t); la=max(0,min(1,(u-w-1.75)/.15)); base.update(rot=-.42,ht=-.62,cl=-.10,aL=(-1.0,-1.85,3.45),aR=(.78,-1.5,3.4),bl=.7,ms=.75,oL=.86,oR=.80,gx=-.25,mw=.27)
        K=[(.0,.25,dict(cl=-.18,hl=-.10)),(w,.22,dict(aL=(-1.95,-1.35,4.55),kL='point',dL=(-1,-.45,.10),bh=.4),'b'),(w+.75,.2,dict(hl=.10,ht=-.5)),(w+1.70,.18,dict(aL=(-.75,-1.35,4.0),kL='fist',dL=(.6,-.5,.3),cp=-.12,hp=-.18,eye='happy',ms=1.))]
        base['mo']=e*.75
        p=track(base,K,u); p['mo']=max(p['mo'],.55*la+.2*la*math.sin(t*30)); p['cp']+=.05*la*math.sin(t*30); p['hz']=.04*la*math.sin(t*30+1); return p
    elif n=='friend': base.update(ht=-.75,ms=.9,rot=-.25,eye='happy' if k=='dev' else 'open')
    elif n=='window':
        if k=='sam':
            base=dict(c.fc,rot=2.2,cp=.22,pz=-.2,fL=(-.8,0,0),fR=(.8,-.2,0),aL=(.15,-1.15,4.1),aR=(.45,-1.1,4.35),kL='fist',kR='fist',dL=(.1,-.4,-1),dR=(.1,-.4,-1)); K=[(.75,.22,dict(ct=-.7,aL=(.9,-.3,5.2),aR=(1.2,-.2,5.4),dL=(.3,.4,.8),dR=(.3,.4,.8))),(1.05,.20,dict(ct=.7,aL=(-.9,-1.2,5.0),aR=(-.6,-1.3,5.2)),'b')]
        else:
            a=min(1,u/1.0)*math.tau*1.05; base=dict(c.fc,rot=.65,cp=.15,pz=-.15,fL=(-.5,-.9,0),fR=(.5,.9,.3),aR=(.95,.2-1.7*math.sin(a),5.9-1.75*math.cos(a)),aL=(-1.4,-1.0,5.2),kR='fist')
        p=track(base,K,u); return p
    elif n=='class':
        yaw={'friend':-1.15,'ria':-2.0,'sam':-1.75,'dev':-1.35,'zoya':-1.95}[k]; base.update(rot=yaw*.42,ct=yaw*.18,ht=yaw*.40,oL=1.25,oR=1.25,es=1.10,ps=.6,bh=.9,ba=-.4,mo=.55,mw=.13,ms=-.1,lid=0,sweat=.35,t=t)
        if k=='friend': base.update(mo=.8,gloom=.5,aL=(-.9,-1.5,3.5),kL='claw')
        if k=='ria': base.update(mo=.35)
        K=[(.0,.16,dict(sq=-.04)),(.16,.2,dict(sq=0)),(.35,1.2,dict(hp=.03))]; bl=[]
    p=track(base,K,u); blink(p,u,bl); return p
def fut(u,t):
    e=BFR(t); w=V['b1']-S['door'][0]; br=math.sin(t*8)
    base=dict(cp=.30,cl=-.12,hp=.42,hl=-.12,aL=(-1.75,-.55,6.6),kL='claw',dL=(-.5,-.1,1),eL=(-1,.4,-.6),aR=(.30,-.95,4.75),kR='flat',dR=(-1,-.1,-.1),eR=(1,.2,-.6),fL=(-.75,.1,0),fR=(.7,-.35,0),rot=-.45,oL=.55,oR=.55,ba=-.5,ms=-.5,mw=.18,mo=.15,gloom=.7,sweat=1.,t=t,pz=-.10)
    K=[(.12,.40,dict(hp=-.02,oL=1.15,oR=1.15,es=1.08,ps=.6,bh=.4)),(w-.10,.12,dict(cp=.38,sq=.04)),(w,.22,dict(cp=.16,sq=-.02,aR=(1.25,-2.0,6.0),kR='open',dR=(.25,-.9,.65),ba=.2,bh=.7,hp=-.10),'b')]
    p=track(base,K,u); p['mo']=max(.12,.95*e) if u>w else .15+.06*br; p['mw']=.20+.05*e; p['cp']+=.025*br; return p
def ball(n,t):
    if n=='smash':
        d=t-HIT; P0=Vector((-12.05,3.0,7.4))
        if d<-.30: return None
        if d<0: q=-d/.30; return P0+Vector((-26*q,3*q,4.*q)),t*20
        v=Vector((52,1.2,-7.5)); p=P0+v*d; return (p,t*20) if p.x<4 else None
    if n=='slow': a,b=S[n]; q=(t-a)/(b-a); x=-10.6+7.8*(q*.88+.12*ez(max(0,(q-.8)/.2),'i')*2.4); return Vector((x,HY-1.62,7.45-.55*q)),t*2.2
    if n=='floor': a,b=S[n]; q=min(1,(t-a)/(b-a-.12)); d=2.9*(1-ez(q,'o')); return Vector((-5.0+d,1.15-d*.25,.56)),-d/.56
def apply(t,live=True):
    n,u,q=shot_at(t); L=who(n); dim=n in DIM
    loc,tgt,lens,f,fo=cam(n,q,t); loc=Vector(loc)
    s=.012 if n not in('tense','behind','eyes2') else .02; loc+=Vector((s*math.sin(t*1.9),s*math.sin(t*1.3+1),s*math.sin(t*1.6+2)))
    toon.CAM[0]=tuple(loc); toon.LW[0]=.055*max(.62,min(1.25,((Vector(tgt)-loc).length*lens/35/8)**.0))
    look(W['cam'],loc,tgt,lens,f=f if not live else None,focus=fo)
    cd=(loc-Vector(tgt)).normalized(); set_light(cd*.80+Vector((-.42,.0,.62)) if n!='door' else cd*.5+Vector((.35,.55,.6))); set_tint((.80,.84,.98) if dim else (1,1,1))
    for k,c in C.items(): c.vis(k in L,head=not(k=='hero' and n in POV))
    if n in POV: C['hero'].torso.o.hide_render=True
    if 'hero' in L:
        p=act(n,u,q,t); h=C['hero']; h.res=2048 if n in('eyes','last','eyes2') else 1024; dt=.07; p0=act(n,max(0,u-dt),q,t-dt); p['sw']=max(-.6,min(.6,-(p.get('cl',0)-p0.get('cl',0)+p.get('ct',0)*.5-p0.get('ct',0)*.5)*6+.05*math.sin(t*2.1))); p['swy']=max(-.5,min(.8,(p.get('cp',0)-p0.get('cp',0))*4))
        h.pose(x=HX,y=HY,**p); h.face(**p)
    for k in L:
        if k in('hero',): continue
        c=C[k]
        if k=='fut': p=fut(u,t); c.pose(x=14.9,y=13.3,**p); c.face(**p); continue
        p=others(k,n,u,q,t); xy=c.seat if n!='window' else dict(sam=(-46,-5.2),dev=(-47,3.2))[k]; c.pose(x=xy[0],y=xy[1],z=-1 if n=='window' else 0,**p); c.face(**p)
    onoff(BAT.o,n=='window')
    if n=='window' and t>=0:
        h=C['sam'].hand[1].o; bpy.context.view_layer.update(); m=h.matrix_world.copy(); m.normalize(); BATR.matrix_world=m
    # props
    l=n in('read','date','line','newline','eyes','window','lookup','friend','eyes2'); onoff(LET.p.o,l)
    if l:
        tr=.02*math.sin(t*46) if n in('newline','eyes2') and t>INK else 0; ro=Matrix.Rotation(0,3,'X'); LET.place(Vector((HX,HY,0))+Vector(PAPER)+Vector(PO.get(n,(0,0,0)))+Vector((0,0,tr*.5)),RX(PT+(.25 if n in PO else 0))@RZ(math.pi)@RY(tr*.5)); LET.ink(max(0,min(1,(t-INK)/1.35)) if t>=INK else 0)
    onoff(FOLD.p.o,n=='pull')
    if n=='pull':
        h=Vector(p_hand(u)); FOLD.place(Vector((HX,HY,0))+h,RZ(math.pi+.10*(1-ez((u-.55)/.6)))@RX(-math.pi/2))
    b=ball(n,t); onoff(BALL.o,b is not None)
    if b: BR.location=b[0]; BR.rotation_euler=(.5,b[1],.3) if n!='floor' else (.5,b[1],.3)
    broken=t>=HIT-1e-6; onoff(SHP.o,broken and n in('smash','slow','after','after2','floor','class','behind')); onoff(JAG.o,broken); onoff(PANE[0],not broken)
    if broken: shards((t-HIT)*1. if n=='smash' else .20+.13*q if n=='slow' else 9)
    if n in('clock','tick','wide'):
        if n=='tick': s=57+int((t-S[n][0]+.62)/.333) if t<TICK else 60; clock(10,15 if t>=TICK else 14,s)
        elif n=='clock': x=(t-S[n][0]); k=int(x*2.2); f=ez((x*2.2-k)/.35,'b'); clock(10,14,46+k-1+f)
        else: clock(10,14,20)
    return n,u,q
def p_hand(u):
    a=(-1.0,-2.42,3.13); b=(-.45,-1.62,3.16); f=ez((u-.55)/.62,'b'); return tuple(x+(y-x)*f for x,y in zip(a,b))
def lights(n,flick=0):
    d=n in DIM
    W['sun'].data.energy=.6 if d else 7.5; 
    for i in range(3): W[f'win{i}'].data.energy=200 if d else 420; W[f'win{i}'].data.color=(.62,.76,1.) if d else (.86,.93,1.)
    W['fill'].data.energy=(300 if d else 900)*(0.12 if flick else 1); W['fill'].data.color=(.62,.74,1.) if d else (1,.92,.80); W['corr'].data.energy=1000 if n=='door' else 640 if d else 520
    lm=W['lamps'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; lm.default_value=(6 if d else 9)*(0.02 if flick else 1)
    sk=D.materials['sky'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; sk.default_value=.42 if d else 1.15
def flick_state(t):
    """behind the hero: lights die, come back, die... and somebody is there"""
    if shot_at(t)[0]!='behind' or t<FLICK: return ''
    k=int((t-FLICK)*24+.01); return 'kk..kkkbbkbb'[k].replace('.','') if k<12 else 'b'
LIVE=lambda:[LET.p.o,FOLD.p.o,BALL.o,SHP.o,JAG.o,HANDS_.o,BAT.o,*PANE]
OV=dict(wide=1.34,clock=1.3,board=1.3,door=1.4,eyes=1.35,last=1.35,window=1.28,read=1.25,tense=1.3,friend=1.25,pull=1.35,line=1.3,newline=1.35,date=1.35,after=1.25,floor=1.3)
def plate_cam(n): loc,tgt,l,f,fo=cam(n,.5 if n in('wide','pull') else .35,0); return loc,tgt,l/OV.get(n,1.24),f,fo
def frame_of(n,x): a,b=S[n]; return min(b-1/24,a+round(x*(b-a)*24)/24)
def do_plate(name,path):
    n=name.split('_')[0]; v=name.split('_')[1] if '_' in name else ''; s=bpy.context.scene
    lights(n,flick=v=='k'); apply(frame_of(n,dict(smash=.3,window=.8,behind=.25,door=.7).get(n,.5)),live=False)
    if v=='b': c=C['fut']; c.vis(True); p=fut(.0,0); p.update(hp=.12,hl=-.25,aL=(-1.2,-.2,3.95),kL='relax',dL=None,aR=(1.25,-.2,3.95),kR='relax',dR=None,rot=-.35,oL=.9,oR=.9); c.pose(x=16.5,y=13.9,**p); c.face(**p); toon.TN and None
    for k,c in C.items():
        for o in c.objs(): o.visible_camera=(k=='fut' and v=='b')
        if not(k=='fut' and v=='b'):
            for x in(*c.hand,*c.shoes,c.arms): x.o.hide_render=True   # nothing touches a surface, so no black holes when they lift off
    for o in LIVE(): o.hide_render=True
    loc,tgt,l,f,fo=plate_cam(n); look(W['cam'],loc,tgt,l,f=f*1.0,focus=fo); s.render.filepath=path; bpy.ops.render.render(write_still=True)
def proj_setup():
    """world shows its pre-lit plate, projected from the plate camera: true parallax, no noise, ~2 s a frame"""
    P=empty('PROJ'); m=toon.new('proj'); t=[x for x in m.t.nodes if x.bl_idname=='ShaderNodeOutputMaterial'][0]; tc=m.n('TexCoord'); tc.object=P; s=m.n('SeparateXYZ'); m.l(tc.outputs['Object'],s.inputs[0])
    def ma(op,a,b): 
        q=m.n('Math',operation=op)
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): q.inputs[i].default_value=v
            else: m.l(v,q.inputs[i])
        return q
    z=ma('MULTIPLY',s.outputs[2],-1.).outputs[0]; kx=ma('DIVIDE',s.outputs[0],z); ky=ma('DIVIDE',s.outputs[1],z); fx=ma('MULTIPLY',kx.outputs[0],1.); fy=ma('MULTIPLY',ky.outputs[0],1.); cb=m.n('CombineXYZ'); m.l(ma('ADD',fx.outputs[0],.5).outputs[0],cb.inputs[0]); m.l(ma('ADD',fy.outputs[0],.5).outputs[0],cb.inputs[1])
    im=m.n('TexImage',extension='EXTEND'); m.l(cb.outputs[0],im.inputs[0]); e=m.n('Emission'); m.l(im.outputs[0],e.inputs[0]); m.l(e.outputs[0],t.inputs[0])
    for o in W['world_objs']:
        for i in range(len(o.data.materials)): o.data.materials[i]=m.m
    for l in D.lights: pass
    for o in D.objects:
        if o.type=='LIGHT': o.hide_render=True
    imgs={}
    def use(name):
        if use.last==name: return
        n=name.split('_')[0]
        if name not in imgs: imgs[name]=D.images.load(f'{B}plates/{name}.png')
        im.image=imgs[name]; loc,tgt,l,f,fo=plate_cam(n); loc=Vector(loc); P.location=loc; P.rotation_mode='QUATERNION'; P.rotation_quaternion=(Vector(tgt)-loc).to_track_quat('-Z','Y'); fx.inputs[1].default_value=l/36; fy.inputs[1].default_value=l/36*16/9; use.last=name
    use.last=None; return use
def live_setup(w=1920,h=1080,spp=10):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=False; c.use_denoising=False; c.max_bounces=0; c.transparent_max_bounces=24; c.pixel_filter_type='BLACKMAN_HARRIS'; s.render.use_persistent_data=True; s.render.resolution_x=w; s.render.resolution_y=h; s.view_settings.view_transform='Standard'; s.view_settings.exposure=0; s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=15
def live(use,t,path):
    n,u,q=shot_at(t); v=flick_state(t); apply(t); use(n+('_'+v if v else ''))
    if v=='k': set_tint((.20,.22,.34))
    bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
PLATES=[]
for n_ in S:
    if n_ not in('title',): PLATES+=[n_]+(['behind_k','behind_b'] if n_=='behind' else [])
if __name__=='__main__':
    reset(); setup(); s=bpy.context.scene; m=sys.argv[1]
    if m=='st':
        plate_setup(640,360,8)
        for a in sys.argv[2:]: n,x=a.split(':'); t=frame_of(n,float(x)); lights(n); apply(t,live=False); s.render.filepath=f'{B}stills/{n}_{x}.png'; bpy.ops.render.render(write_still=True)
    if m=='plates':
        plate_setup(2112,1188,16)
        for n in (sys.argv[2:] or PLATES):
            p=f'{B}plates/{n}.png'
            if os.path.exists(p): continue
            q=time.time(); do_plate(n,B+'plates/tmp.png'); os.rename(B+'plates/tmp.png',p); print('PL',n,round(time.time()-q,1),flush=True)
        print('PLATESDONE',flush=True)
    if m=='lst':
        use=proj_setup(); live_setup(960,540,8)
        for a in sys.argv[2:]: n,x=a.split(':'); q=time.time(); live(use,frame_of(n,float(x)),f'{B}stills/L{n}_{x}.png'); print('LV',a,round(time.time()-q,2),flush=True)
    if m=='live':
        use=proj_setup(); live_setup(); N1=round(S['title'][0]*24); q=time.time(); L=[i for i in range(N1) if len(sys.argv)<3 or shot_at(i/24)[0] in sys.argv[2:]]
        for i in L:
            p=f'{B}frames/{i:04d}.png'
            if os.path.exists(p): continue
            live(use,i/24,B+'frames/tmp.png'); os.rename(B+'frames/tmp.png',p); print('F',i,N1,round(time.time()-q),flush=True)
        print('LIVEDONE',flush=True)
