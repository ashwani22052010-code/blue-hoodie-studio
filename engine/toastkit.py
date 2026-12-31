"""People and things of the film 'toast' (We NEVER had a dragon).
People: insp (the old inspector: grey coat, hat, notebook), smile (Mister Smile: black suit, golden teeth), goon0-3 (his men), vet, vets (ash on his face), swim0-11 (people in bathing things), guardl (lifeguard), bad (the neighbour whose car is gone), prof (the teacher), profs (sooty), boyn sisn (the two without eyebrows, sooty), boyp sisp (in pyjamas), smiles (Mister Smile after the sneeze), mumc (Mother in her coat).
Things: pram, brd0 brd1 (a slice before and after), cfood, ctrolley, tinheap, tstand, tstack, cageb, posterb, btruck, sniffer, gsocks, scaleo, logt (a tree that is a stick), nbook, nbookc, oldph, bisc, toaster2, bowr, carrotb, phoned, tvwall, jamcl, colb (the collar), sofabn (the burnt sofa), deskb, xstar, teapot2, stampn.
Live: egg_(at,...) , wears for the dragon: CAT SHELL GRAN XMAS TIE CAPB, cwings_(who) cardboard wings, flip_(...) the notebook runs through a thumb, sneeze_(from,to), bolt_l(...) lightning far away, inked_(who) the stamp on a forehead, rainfall_ (heavy rain with splashes), beamsearch_ (lamps that search)."""
import math,random,numpy as np
from things import *
import things,fx,hands,animals,dragon,toon
from things import _pil
from people import PEOPLE,sheet,spl
from extras import add,lady,man,BLK,DBR,GRY,BRN
from animals import live,sweep,Rm
from dragon import *
from hands import G
from vehicles import tyre2,loaf
from darkkit import headm,E_
from PIL import Image as PIMG,ImageDraw as ID_,ImageFont as IF_
from mathutils import Matrix,Vector
S,C,PI,TAU=math.sin,math.cos,math.pi,math.tau
_before=set(PEOPLE); FD=things.__file__.rsplit('/',1)[0]+'/fonts/'; INTER='/usr/share/fonts/opentype/inter/Inter-Black.otf'
def FN(n,s):
    try: return IF_.truetype(INTER if n=='inter' else FD+n,s)
    except Exception: return IF_.truetype(FD+'latin.ttf',s)
WHT='#F4F4F8'
# ================================================================ people
add('insp',b=dict(leg=.72,tor=.82,neck=1.06,w=.92,d=.96,form='stout',hand=1.0,shoe=.98,cp=.10,aw=1.0),sc=1.27,top='#8A8578',cloth='sweater',slv='rib',pants='#4A4A52',legs='straight',legt='trouser',shoe='#3A3034',feet='leather',hair='flatcap',hairc='#6A665C',cols=dict(bill='#5A564E',lock='#D6D3DE'),tache='walrus',tachec='#E4E2EA',glass='round',collar='shirt',shirt='#F4EFE2',scarf='#7A4A44',lay=E_(er=1.06,by=.36,my=-.66,tz=-.44,bg=(.93,.92,.94),brow=1.15,wr=2))
PEOPLE['insph']=dict(PEOPLE['insp'],hair='grandpa',hairc='#E4E2EA')      # without his hat
PEOPLE['inspp']=dict(PEOPLE['insph'],top='#9DB4CC',pants='#9DB4CC',scarf=None,feet='flat',shoe='#F4F5FA')      # in pyjamas
man('smile','#22222C','sweater','#22222C','side','#1A1A22',sc=1.36,w=.92,tache=None,collar='shirt',shirt='#F4F2EC',scarf='#B8283A',glove='#F4F4F8'); PEOPLE['smile']['lay']=E_(er=1.0,by=.38,my=-.52,brow=1.25,tooth=(1.,.80,.22),smile=.2)
PEOPLE['smiles']=dict(PEOPLE['smile'],top='#F0EDE6',cloth='undertee',pants='#E8506A',legs='short' if 0 else 'straight',scarf=None,glove=None,collar=None,hairc='#1A1A22',lay=dict(PEOPLE['smile']['lay'],brow=.02,tooth=(1,1,1),soot=3))
for i in range(4): man('goon%d'%i,'#2E3038','sweater','#26272E',('cap','beanie','cap','side')[i],'#1E2028',sc=1.26+.04*(i%3),w=(1.04,.96,1.1,.92)[i],tache=(None,'walrus','handle',None)[i],glass='shades' if 0 else 'round' if i==3 else None,scarf='#4A4C58',cols=dict(strap='#C8A040',bill='#14151A')); PEOPLE['goon%d'%i]['glove']='#1E2028'
man('vet','#F4F6F8','shirt','#5A7A8A','side',BRN,sc=1.22,collar='shirt',shirt='#BFE0E8',glass='round',tache='handle'); PEOPLE['vets']=dict(PEOPLE['vet'],top='#C9C6CC',hair='tufts',hairc='#5A5048',lay=dict(PEOPLE['vet']['lay'],brow=.02,soot=5))
man('bad','#C8783A','sweatervest','#4A4E5A','dad','#5A4030',sc=1.24,w=1.08,tache='walrus',collar='shirt',shirt='#F2EFE6',slc='#F2EFE6'); man('prof','#5A7A6A','sweatervest','#4A4440','side',GRY,sc=1.26,w=.90,collar='shirt',shirt='#F2EFE6',slc='#F2EFE6',glass='round',tache='handle')
PEOPLE['profs']=dict(PEOPLE['prof'],hair='tufts',hairc='#8A8890',lay=dict(PEOPLE['prof']['lay'],brow=.02,soot=7))
PEOPLE['boyn']=dict(PEOPLE['boy'],lay=dict(PEOPLE['boy'].get('lay',{}),brow=.02)); PEOPLE['sisn']=dict(PEOPLE['sister'],lay=dict(PEOPLE['sister'].get('lay',{}),brow=.02)); PEOPLE['boyso']=dict(PEOPLE['boy'],lay=dict(PEOPLE['boy'].get('lay',{}),brow=.02,soot=9))
for i in range(6): n=('stu0','stu1','stu2','stu4','stu5','stu7')[i]; PEOPLE['soot%d'%i]=dict(PEOPLE[n],lay=dict(PEOPLE[n].get('lay',{}),brow=.02,soot=11+i))
PEOPLE['boyp']=dict(PEOPLE['boyk']) if 'boyk' in PEOPLE else dict(PEOPLE['boy']); PEOPLE['sisp']=dict(PEOPLE['sister'],feet='flat',shoe='#F4F5FA',sole='#D5D9E6',lace='#F4F5FA')
PEOPLE['mumc']=dict(PEOPLE['mother'],scarf='#FFC83B',top='#7A5A8A')
_sw=('#E2453C','#3F8FC8','#F2B23C','#4FA06A','#8E5AA8','#E77FA0')
for i in range(12):
    if i%2: lady('swim%d'%i,_sw[i//2],_sw[i//2],None,('close','mother','grandma')[i//2%3],(BLK,DBR,'#C8583A',BRN,'#D8A040',GRY)[i//2],(.88,1.02)[i//2%2],None,1.12)
    else: man('swim%d'%i,_sw[(i//2+3)%6],'undertee',_sw[(i//2+3)%6],('short','curly','side',None,'dad','beanie')[i//2],(BLK,BRN,DBR,BLK,GRY,_sw[(i//2+1)%6])[i//2],sc=1.18+.03*(i%3),tache=(None,'walrus',None,'handle')[i//2%4])
man('guardl','#E2453C','tee','#E2453C','short','#D8A040',sc=1.26,w=.96); 
from people import close_fit
_n={k:PEOPLE[k] for k in set(PEOPLE)-_before}; close_fit(_n); PEOPLE.update(_n)
for k in _n:
    for a in [a for a,x in PEOPLE[k].items() if x is None]: del PEOPLE[k][a]
# ================================================================ pictures
SIL=[(0,0),(3.0,0),(3.7,.7),(3.3,1.4),(3.6,2.8),(2.9,4.2),(4.2,3.5),(5.4,4.6),(6.8,3.5),(8.2,4.9),(9.9,4.0),(10.9,6.4),(10.9,9.4),(10.2,10.4),(9.4,9.6),(6.4,8.4),(3.6,5.9),(1.7,5.5),(1.3,6.2),(2.1,6.8),(3.9,6.2),(3.6,7.4),(4.7,8.2),(3.5,8.7),(3.3,9.9),(2.2,9.4),(2.2,11.3),(1.7,11.2),(1.1,9.9),(.4,10.2),(0,10.15)]
def silh(d,cx,cy,k,fill,ang=0.):
    P=SIL+[(-x,z) for x,z in SIL[::-1]]; d.polygon([(cx+k*(x*C(ang)-z*S(ang)),cy-k*(z*C(ang)+x*S(ang))) for x,z in P],fill=fill)
def _storm(w,h,seed=1,k=1.):
    im=PIMG.new('RGB',(w,h),(26,32,70)); d=ID_.Draw(im); r=random.Random(seed)
    for i in range(h): d.line((0,i,w,i),fill=(20+int(50*i/h),26+int(56*i/h),64+int(80*i/h)))
    for _ in range(26): x,y,s=r.uniform(0,w),r.uniform(0,h*.8),r.uniform(.06,.2)*w; d.ellipse((x-s,y-s*.4,x+s,y+s*.4),fill=(46+r.randrange(20),54+r.randrange(20),100+r.randrange(24)))
    x,y=w*r.uniform(.62,.86),0
    while y<h*.8: X,Y=x+r.uniform(-.06,.06)*w,y+h*.11; d.line((x,y,X,Y),fill=(255,250,220),width=max(2,int(w*.014))); x,y=X,Y
    d.ellipse((w*.30,h*.10,w*.80,h*.10+w*.50),fill=(236,238,214)); silh(d,w*.55,h*.74,w*.030*k,(18,18,34),.12); return im
def _phone():
    im=PIMG.new('RGB',(420,840),(20,22,30)); im.paste(_storm(420,620,3,1.25),(0,110)); d=ID_.Draw(im); d.ellipse((180,752,240,812),outline=(240,240,240),width=6); d.ellipse((190,762,230,802),fill=(226,60,60)); d.rectangle((20,40,120,72),fill=(226,60,60)); d.text((34,42),'REC',font=FN('inter',24),fill=(255,255,255)); return im
def _tv(seed):
    im=_storm(640,420,seed,1.0+.15*(seed%3)); d=ID_.Draw(im); d.rectangle((0,336,640,420),fill=(200,34,44)); d.text((24,350),('BREAKING NEWS','WHAT IS IT?','LIVE')[seed%3],font=FN('inter',46),fill=(255,255,255)); return im
def _poster():
    im=PIMG.new('RGB',(900,1200),(246,214,120)); d=ID_.Draw(im)
    for a in range(0,360,20): d.polygon([(450,620),(450+1200*C(math.radians(a)),620+1200*S(math.radians(a))),(450+1200*C(math.radians(a+10)),620+1200*S(math.radians(a+10)))],fill=(232,120,50))
    d.rectangle((0,0,900,190),fill=(170,28,36)); d.text((450,100),'THE DRAGON',font=FN('inter',116),fill=(255,236,170),anchor='mm'); silh(d,450,880,36,(70,34,30)); [d.ellipse((186+i*66,806-10*abs(4-i),236+i*66,846-10*abs(4-i)),outline=(60,60,70),width=13) for i in range(9)]
    d.rectangle((0,930,900,1200),fill=(170,28,36)); d.text((450,1000),'TICKETS $40',font=FN('inter',104),fill=(255,255,255),anchor='mm'); d.text((450,1118),'TWO SHOWS A DAY',font=FN('inter',74),fill=(255,226,140),anchor='mm'); return im
def _nb(i):
    im=PIMG.new('RGB',(620,820),(246,240,222)); d=ID_.Draw(im); [d.line((30,150+j*58,590,150+j*58),fill=(176,196,214),width=3) for j in range(11)]; d.line((92,0,92,820),fill=(230,150,150),width=3)
    d.text((112,70),('Elm Street 4','Hill Road 12','Mill Lane 7','Harbour 21','King Street 3','Garden Way 9','Park Lane 30','Old Bridge 1')[i%8],font=FN('kalam-latin-700.ttf',46),fill=(60,70,120)); d.text((330,300),'NO DRAGON',font=FN('kalam-latin-700.ttf',98),fill=(178,36,44),anchor='mm'); d.line((96,366,566,352),fill=(178,36,44),width=8)
    c=((90,160,90),(80,130,210),(230,150,60),(160,110,200),(220,100,120),(80,170,170),(200,170,60),(120,120,130))[i%8]; k=(9,13,8,11,10,14,7,12)[i%8]; silh(d,430,770,k,c); 
    if i%8==2: d.ellipse((392,684,428,720),outline=(40,40,60),width=6); d.ellipse((434,684,470,720),outline=(40,40,60),width=6)
    if i%8==4: d.ellipse((380,690,480,770),fill=c)
    return im
def _old():
    import os; p=things.__file__.rsplit('/',1)[0]+'/pics/biscuit.png'; W,H=900,680; im=PIMG.new('RGB',(W,H),(244,236,214))
    if os.path.exists(p): a=PIMG.open(p).convert('L').resize((W-90,H-90)); im.paste(PIMG.merge('RGB',[a.point(lambda v,g=g:int(24+v*g)) for g in(.90,.80,.62)]),(45,45))
    else: d=ID_.Draw(im); d.rectangle((45,45,W-45,H-45),fill=(190,168,128)); silh(d,520,600,34,(110,96,80))
    return im
def _txt(t,w,h,bg,fg,s,font='inter',box_=None):
    im=PIMG.new('RGB',(w,h),bg); d=ID_.Draw(im); box_ and d.rounded_rectangle((12,12,w-12,h-12),30,outline=box_,width=14); d.text((w/2,h/2),t,font=FN(font,s),fill=fg,anchor='mm'); return im
TEX.update(phd=lambda:_pil(_phone()),pst=lambda:_pil(_poster()),oph=lambda:_pil(_old()),tgt=lambda:_pil(_txt('TOAST',640,420,(242,190,66),(120,62,20),170)),stand1=lambda:_pil(_txt('TOAST  $1',1400,300,(246,240,222),(196,60,40),210)),cat_=lambda:_pil(_txt('CAT FOOD',700,300,(240,168,60),(255,255,255),130)),ndr=lambda:_pil(_txt('NO DRAGON',900,300,(252,250,255),(190,28,40),142,box_=(190,28,40))),**{'nb%d'%i:(lambda i:lambda:_pil(_nb(i)))(i) for i in range(8)},**{'tv%d'%i:(lambda i:lambda:_pil(_tv(i)))(i) for i in range(6)})
COL.update(phd='#202030',pst='#F6D678',oph='#E8DCC0',tgt='#F2BE42',stand1='#F6F0DE',cat_='#F0A83C',ndr='#FCFAFF',**{'nb%d'%i:'#F6F0DE' for i in range(8)},**{'tv%d'%i:'#30406A' for i in range(6)},
 egs='#FFE3B0',egs2='#F08A3C',egs3='#FFF4DC',shl='#FFEBC8',brw='#F8E6BE',brc='#C98A46',brt='#D9953F',brt2='#8E5524',prm='#4F8FA8',prm2='#F4EDE0',tinc='#C8CED6',ppr='#D8B07A',strw='#F4F4F8',strr='#E2453C',krch='#C8405A',krch2='#F6E6C8',glsg='#B98A3A',xg='#E2453C',xy='#FFD24A',xb='#4F9FE8',xw='#7AD07A',tieb='#2C4A8A',tiew='#F2C23C',cap_='#2C4A8A',cbw='#C99A66',cgi='#4A4E5A',cgi2='#2E3038',btk='#26272E',btk2='#3A3C46',brass='#D9A33A',snf='#5A6A7A',snf2='#E2453C',sokg='#7A8F5A',sokr='#B8443C',sclo='#F0803A',lgb='#8A5A36',lgl='#5FA04A',nbk='#2F3A4A',bscb='#3A2A22',bscb2='#5A3E2C',tst='#D9DEE6',tst2='#E2453C',bwr='#E2303C',crr='#F0822E',crg='#5FA04A',jmg='#DDF0F6',jml='#E2B23C',cldw='#FFFFFF',sfb='#4F7F86',sfb2='#2A2630',sfb3='#F2E2C0',mnn='#FFF6D8',gldt='#FFCF3A',tpt='#F4F0E6',tpt2='#4F8FC8',stp='#6A3E26',stp2='#B8283A',rnd='#CFE4F6',pnd='#5FB8D8',ylb='#F5BE2E',ins='#2A3048',seatb='#3E6E5A',hgr='#6DB24E')
# ================================================================ things
R_=math.radians
def pram():
    """handle at x=-2.6 (he pushes it in the direction +x)"""
    tub=np.array([[(-1.7+3.6*u)+.0, y, 2.2+1.5*(abs(y)/1.15)**2.2*.0+z] for u in(0,1) for y in(0,) for z in(0,)]); g=[(sweep(np.array([[-1.7,0,2.95],[-1.2,0,2.55],[.0,0,2.4],[1.3,0,2.6],[1.8,0,3.05]]),[1.05,1.22,1.28,1.22,1.05],[.62,.82,.90,.82,.62],24,side=(0,1,0)),'prm',None,1.),(sweep(np.array([[-1.75,0,3.12],[0,0,3.05],[1.85,0,3.2]]),[1.12,1.30,1.12],[.10,.12,.10],24,side=(0,1,0)),'prm2',None,.7)]
    for sd in(-1,1): g+=[rod([(-1.9,sd*.95,3.0),(-2.7,sd*.9,4.6),(-3.0,sd*.8,4.75)],.075,'steel',.6)]
    g.append(rod([(-3.0,-.85,4.75),(-3.0,.85,4.75)],.12,'black',.7)); [g.extend([(np.asarray(k[0])+[x,sd*1.25,.85],*k[1:]) for k in tyre2(.85,.22)]) for x in(-1.25,1.35) for sd in(-1,1)]; g+=[rod([(-1.25,sd*1.0,.85),(0,sd*.9,2.0),(1.35,sd*1.0,.85)],.07,'steel',.5) for sd in(-1,1)]; return g
def _slice(a,b): return [(sweep(np.array([[0,-.15,0],[0,-.12,0],[0,.12,0],[0,.15,0]]),[.60,.66,.66,.60],[.52,.58,.58,.52],30,side=(1,0,0),cap=(.03,.03),ex=3.2),b,None,1.),(blob((-.34,0,.44),(.40,.145,.30),None,14,22),b,None,.7),(blob((.34,0,.44),(.40,.145,.30),None,14,22),b,None,.7),(sweep(np.array([[0,-.175,-.02],[0,.175,-.02]]),[.53,.53],[.46,.46],30,side=(1,0,0),cap=(.01,.01),ex=3.2),a,None,.15),(blob((-.32,0,.40),(.31,.178,.22),None,12,20),a,None,.0),(blob((.32,0,.40),(.31,.178,.22),None,12,20),a,None,.0)]
def cfood(k=1.): return [lathe([(.02,0),(.62,0),(.62,.06),(.58,.10),(.58,.86),(.62,.90),(.62,.96),(.02,.96)],'tinc',m=34),(sweep(np.array([[0,0,.13],[0,0,.83]]),.60,m=34,cap=(.01,.01)),'xy',None,.2),page(.95,.46,'cat_','xy',.0,(0,-.60,.48),th=.02)]
def ctrolley():
    g=[rod([(a*2.0,b*1.2,1.6),(a*2.2,b*1.35,3.6)],.06,'steel',.4) for a in(-1,1) for b in(-1,1)]+[rod([(-2.2,b*1.35,z),(2.2,b*1.35,z)],.055,'steel',.35) for b in(-1,1) for z in(2.1,2.6,3.1,3.6)]+[rod([(a*2.2,-1.35,z),(a*2.2,1.35,z)],.055,'steel',.35) for a in(-1,1) for z in(2.1,2.6,3.1,3.6)]+[box((4.1,2.4,.12),(0,0,1.6),'steel',b=.03),rod([(-2.2,-1.35,3.6),(-2.9,-1.2,4.3),(-2.9,1.2,4.3),(-2.2,1.35,3.6)],.11,'red',.6)]
    for a in(-1,1):
        for b in(-1,1): g+=[rod([(a*1.7,b*1.1,1.6),(a*1.7,b*1.1,.6)],.07,'steel',.4),(blob((a*1.7,b*1.1,.32),(.32,.12,.32),None,12,18),'black',None,.6)]
    r=random.Random(3)
    for z in range(4):
        for i in range(4-(z>2)):
            for j in range(2): g+=[(np.asarray(k[0])@rot(r.uniform(-.2,.2)*(z>1),r.uniform(-.2,.2)*(z>1),r.uniform(0,3)).T*[.92,.92,.92]+np.array([-1.5+i*1.0+.1*z,-.55+j*1.1,1.7+z*.88]),*k[1:]) for k in cfood()[:2]]
    return g
def tinheap(n=46):
    r=random.Random(5); g=[]
    for i in range(n): q=r.random()**.6*3.4; a=r.uniform(0,TAU); z=max(0,2.6*(1-q/3.4)+r.uniform(-.2,.2)); g+=[(np.asarray(k[0])@rot(r.uniform(-1.3,1.3),r.uniform(-1.3,1.3),r.uniform(0,3)).T+np.array([q*C(a),q*S(a)*.8,z+.2]),*k[1:]) for k in cfood()[:2]]
    return g
def tstand():
    g=[box((7.4,2.2,.3),(0,0,3.5),'wood',b=.06),box((7.0,1.9,3.4),(0,.05,1.7),'wood2',b=.05)]+[box((7.1,.1,.12),(0,-.95,z),'wood',b=.02,ol=.3) for z in(.9,1.8,2.7)]+[page(6.2,1.32,'stand1','wood',0,(0,-1.02,1.85),th=.04)]
    return g
def tstack(n=9): return [(np.asarray(k[0])@rot(R_(90),0,0).T*1.+np.array([.10*S(i*2.1),.08*C(i*1.7),.16+i*.32]),*k[1:]) for i in range(n) for k in _slice('brt','brt2')]
def cageb():
    L,W_,H=17.,12.,15.; g=[box((L,W_,1.2),(0,0,2.2),'cgi2',b=.1),box((L,W_,.8),(0,0,H+2.4),'cgi2',b=.1)]; n=11
    for i in range(n): x=-L/2+.6+i*(L-1.2)/(n-1); g+=[(sweep(np.array([[x,s*(W_/2-.5),2.7],[x,s*(W_/2-.5),H+2.2]]),.24,m=10),'cgi',None,.7) for s in(-1,1)]
    for j in range(1,7): y=-W_/2+.5+j*(W_-1.)/7; g+=[(sweep(np.array([[s*(L/2-.6),y,2.7],[s*(L/2-.6),y,H+2.2]]),.24,m=10),'cgi',None,.7) for s in(-1,1)]
    for x in(-6,-2,2,6): g+=[(np.asarray(k[0])+[x,s*(W_/2-.2),1.2],*k[1:]) for s in(-1,1) for k in tyre2(1.2,.8)]
    return g+[box((1.2,.5,1.4),(L/2-.2,0,9.5),'brass',b=.1)]
def posterb(): return [page(5.4,7.2,'pst','black',.0,(0,0,0),th=.08)]
def btruck():
    g=[loaf([(4.6,1.3),(4.6,6.9),(5.0,7.4),(7.2,7.4),(8.2,5.4),(9.6,4.9),(9.9,4.4),(9.9,1.3)],2.4,'btk',.28,1.2),box((12.2,5.2,8.2),(-2.0,0,5.6),'btk',b=.18),box((12.3,5.3,.5),(-2.0,0,2.2),'btk2',b=.06,ol=.4)]
    for x in(7.0,-3.6,-6.2): g+=[(np.asarray(k[0])+[x,s*2.35,1.2],*k[1:]) for s in(-1,1) for k in tyre2(1.2,.8)]
    g+=[box((.3,4.9,.8),(9.95,0,1.6),'steel',b=.08),(blob((9.9,-1.7,3.2),(.14,.44,.44),None,14,20),'lit',None,.8),(blob((9.9,1.7,3.2),(.14,.44,.44),None,14,20),'lit',None,.8)]
    g+=[(sheet(np.array([[(7.42+.0+.72*u*0+(.62*u),y,6.9-1.35*u) for y in(-1.9,0,1.9)] for u in(0,1)]),.06),'glass',None,.6)]
    return g
def sniffer():
    g=[box((3.4,2.6,2.6),(0,0,2.5),'snf',b=.16),box((2.4,.12,1.5),(-.2,-1.34,2.6),'steel',b=.05),(blob((-.8,-1.42,2.8),(.42,.08,.42),None,16,24),'white',None,.6),(blob((.35,-1.42,2.85),(.24,.10,.24),None,12,18),'snf2',None,.6),(blob((.35,-1.42,2.25),(.24,.10,.24),None,12,18),'xw',None,.6),rod([(0,0,3.8),(-.2,0,4.8),(.5,0,5.6),(1.6,0,5.6)],.34,'black',.8,16)]
    g+=[(sweep(np.array([[1.5,0,5.6],[2.1,0,5.6],[2.9,0,5.45],[3.3,0,5.2]]),[.36,.50,.95,1.05],[.36,.46,.80,.86],26,side=(0,1,0)),'brass',None,1.),(blob((3.38,-.38,5.05),(.12,.24,.30),None,12,18),'black',None,.2),(blob((3.38,.38,5.05),(.12,.24,.30),None,12,18),'black',None,.2)]
    for x in(-1.2,1.2): g+=[(np.asarray(k[0])+[x,s*1.4,.8],*k[1:]) for s in(-1,1) for k in tyre2(.8,.4)]
    return g+[rod([(-1.6,0,2.6),(-2.6,0,4.4),(-3.0,0,4.4)],.12,'steel',.6)]
def gsocks(): return [x for s in(-1,1) for x in((sweep(np.array([[s*.5,0,1.5],[s*.52,0,.5],[s*.55,-.1,-.4],[s*.55,-.55,-.85],[s*.55,-1.15,-.9]]),[.34,.33,.34,.33,.24],m=20),'sokg',None,.9),(sweep(np.array([[s*.5,0,1.2],[s*.5,0,1.55]]),.38,m=20,cap=(.1,.1)),'sokr',None,.6),(blob((s*.55,-1.2,-.88),(.24,.22,.22),None,12,18),'sokr',None,.4))]
def scaleo(): return [flat([(-.34,.10),(0,.62),(.34,.10),(.22,-.34),(0,-.48),(-.22,-.34)],.09,'sclo'),rod([(0,-.06,-.36),(0,-.07,.40)],.018,'dro2',.0,6)]
def logt():
    """a whole tree, lying along x, roots at -x"""
    r=random.Random(2); g=[(sweep(np.array([[-5.4,0,0],[-3.,.1,.05],[0,-.1,0],[4.,.1,.1],[7.,0,0]]),[.95,.72,.62,.50,.30],m=18,side=(0,1,0)),'lgb',None,1.)]
    for i in range(8): a=i*TAU/8+.2; g.append((sweep(np.array([[-5.1,.5*C(a),.5*S(a)],[-6.0,1.1*C(a),1.1*S(a)],[-6.6,1.9*C(a),1.7*S(a)]]),[.30,.18,.04],m=8),'lgb',None,.7))
    for i in range(26): x=r.uniform(2.6,9.6); a=r.uniform(0,TAU); q=r.uniform(.2,2.1)*(1-abs(x-6)/6); s=r.uniform(1.0,1.7); g.append((blob((x,q*C(a),q*S(a)),(s,s*.9,s*.85),None,12,16),'lgl',None,.8))
    return g
def nbook(i=0): return [box((1.32,.10,1.76),(-.70,.07,0),'nbk',b=.05),box((1.32,.10,1.76),(.70,.07,0),'nbk',b=.05),page(1.24,1.64,'nb%d'%(i%8),'cream',.05,(-.66,-.04,0),th=.05),page(1.24,1.64,'nb%d'%((i+3)%8),'cream',.05,(.66,-.04,0),th=.05)]
def nbookc(): return [box((1.36,.26,1.80),(0,0,0),'nbk',b=.06),box((1.28,.20,1.70),(.05,0,0),'pages',b=.02,ol=.2),page(.8,.3,'cat_','nbk',0,(0,-.14,.3),th=.01)][:2]
def oldph(): return [page(2.5,1.9,'oph','cream',.03,(0,0,0),th=.03)]
def bisc(): 
    a=np.linspace(0,TAU,41); return [(sweep(np.array([[0,-.11,0],[0,.11,0]]),.62,m=40,side=(1,0,0),cap=(.05,.05)),'bscb',None,1.)]+[(blob((.44*C(b),-.13,.44*S(b)),(.05,.03,.05),None,6,10),'bscb2',None,0.) for b in np.arange(8)*TAU/8]+[(blob((x,-.13,z),(.05,.03,.05),None,6,10),'bscb2',None,0.) for x,z in((0,0),(.2,.12),(-.2,-.1),(.05,-.24))]
def toaster2(): return [box((2.3,1.2,1.5),(0,0,.85),'tst2',b=.26),box((2.1,.9,.14),(0,0,.1),'black',b=.04),box((1.7,.22,.06),(0,-.25,1.61),'black',b=.02,ol=.2),box((1.7,.22,.06),(0,.25,1.61),'black',b=.02,ol=.2),box((.16,.4,.2),(1.24,0,1.0),'black',b=.04,ol=.5)]
def bowr(): return [(blob((s*1.0,0,.45),(1.0,.45,.55),Rm(0,s*.35),16,24),'bwr',None,1.) for s in(-1,1)]+[(blob((0,-.1,.35),(.34,.36,.34),None,14,20),'bwr',None,.8)]+[(sheet(np.array([[(s*(.1+.9*u)+w*.24,-.1-.2*u,.2-.9*u) for w in(-1,1)] for u in np.linspace(0,1,5)]),.05),'bwr',None,.7) for s in(-1,1)]
def pondd():
    a=np.linspace(0,TAU,41); r=random.Random(3); return [(sweep(np.array([[0,0,-.10],[0,0,.12]]),4.6,3.4,m=44,side=(1,0,0),cap=(.02,.02)),'pnd',None,.4)]+[(blob((4.7*C(b),3.5*S(b),.10),(r.uniform(.4,.75),r.uniform(.35,.6),r.uniform(.28,.42)),None,10,14),'stone',None,.8) for b in np.arange(22)*TAU/22]+[(sweep(np.array([[x,y,.13],[x,y,.17]]),.55,m=20,cap=(.02,.02)),'xw',None,.6) for x,y in((2.2,1.4),(-2.6,-1.0),(-1.6,1.7))]
def maw():
    """we look into an open mouth from the front (the side -y is open): teeth above and below, the tongue, a dark throat"""
    g=[(blob((0,6.2,6.),(9.5,5.2,8.2),None,24,36),'mou',None,0.),(blob((0,1.6,1.1),(5.2,5.6,1.7),None,18,28),'tong',None,1.),(sweep(np.array([[0,-3.2,2.55],[0,5.,2.75]]),.10,m=8),'mou',None,0.)]
    for i in range(9): x=-7.6+i*1.9; k=1.-.03*abs(i-4)**1.6; g+=[(sweep(np.array([[x,-1.8+.10*(i-4)**2,12.6],[x,-1.9+.10*(i-4)**2,10.6],[x,-1.7+.10*(i-4)**2,8.9+.12*abs(i-4)]]),[1.0*k,.72*k,.05],m=18),'scl',None,1.),(sweep(np.array([[x+.4,-2.2+.10*(i-4)**2,-.8],[x+.4,-2.3+.10*(i-4)**2,1.0],[x+.4,-2.1+.10*(i-4)**2,2.4]]),[.86*k,.62*k,.05],m=18),'scl',None,1.)]
    g+=[(sweep(np.array([[-9.6+i*1.2,-2.4+.10*((i*1.2-9.6)/1.9)**2,12.9] for i in range(17)]),1.35,m=16),'dro',None,1.),(sweep(np.array([[-9.6+i*1.2,-2.9+.10*((i*1.2-9.6)/1.9)**2,-1.0] for i in range(17)]),1.35,m=16),'dro2',None,1.)]; return g
def bwin():
    """one window of the school bus seen from outside, 9 wide, with a dark inside; heads stand behind it (y 1..3)"""
    g=[box((13.,.5,3.2),(0,0,-1.6),'ylb',b=.1),box((13.,.5,3.2),(0,0,6.6),'ylb',b=.1),box((2.,.5,5.4),(-5.6,0,2.5),'ylb',b=.1),box((2.,.5,5.4),(5.6,0,2.5),'ylb',b=.1),box((13.,.56,.5),(0,-.02,-1.3),'black',b=.04,ol=.4),box((9.4,.2,.28),(0,-.2,.12),'black',b=.04,ol=.4),box((9.4,.2,.28),(0,-.2,4.88),'black',b=.04,ol=.4),box((.28,.2,5.),(0,-.15,2.5),'black',b=.04,ol=.4),box((.28,.2,5.),(-4.7,-.2,2.5),'black',b=.04,ol=.4),box((.28,.2,5.),(4.7,-.2,2.5),'black',b=.04,ol=.4),box((13.,.3,9.),(0,6.,2.5),'ins',b=.1,ol=0.)]
    return g+[box((9.2,1.6,3.),(0,3.8,.2),'seatb',b=.3)]
def clawb():
    """one finger of a very big paw, from the right; the tip of the claw at (0,0,0)"""
    return [(sweep(np.array([[9.5,.4,-1.2],[6.8,.2,.2],[4.4,0,.75],[2.6,0,.45]]),[2.0,1.75,1.45,1.15],m=30,side=(0,1,0)),'dro',None,1.1),(sweep(np.array([[2.9,0,.40],[1.7,0,.42],[.7,0,.22],[0,0,-.02]]),[.86,.62,.30,.03],m=24,side=(0,1,0)),'drh',None,1.)]+[(sweep(np.array([[x,-1.5*.0-1.18-.10*i,1.0+.1*i],[x+.1,-.2,1.95+.18*i],[x+.2,.9,1.5+.2*i]]),[.03,.05,.03],m=6),'dro3',None,0.) for i,x in enumerate((4.2,5.2,6.3))]
def hillc():
    """a hill that breathes: grass, daisies, a little flag, a bench"""
    r=random.Random(4); g=[(blob((0,0,-1.),(9.6,6.6,9.2),None,30,46),'hgr',None,1.)]
    for i in range(64): a,b=r.uniform(.12,1.35),r.uniform(PI,TAU); x,y,z=9.6*C(a)*C(b),6.6*C(a)*S(b),-1.+9.2*S(a); g.append((blob((x,y,z),(.26,.26,.26),None,8,12),('scl','gldt','xg')[i%3],None,.4)) if i%2 else g.append((sweep(np.array([[x,y,z-.1],[x*1.03,y*1.03,z+.7]]),[.16,.02],m=6),'crg',None,.3))
    return g+[rod([(1.2,-.6,8.0),(1.2,-.6,11.6)],.10,'white',.5),(sheet(np.array([[(1.3+2.2*u,-.6+.15*S(u*6),11.5-1.5*w*(1-.0*u)) for w in(0,.5,1)] for u in np.linspace(0,1,8)]),.05),'red',None,.7)]
def castleb():
    """a bouncy castle; his head stands above the gate"""
    g=[(bx3((0,0,.9),(17.,11.,1.9),.6),'xy',None,1.)]; [g.append((sweep(np.array([[x,y,1.],[x,y,5.],[x,y,8.6]]),[1.35,1.25,1.3],m=24),('xg','xb')[i%2],None,1.)) for i,(x,y) in enumerate(((-7.4,-4.4),(7.4,-4.4),(-7.4,4.4),(7.4,4.4)))]
    g+=[(sweep(np.array([[x,y,8.5],[x,y,10.],[x,y,11.4]]),[1.55,.9,.06],m=24),'gldt',None,.9) for x,y in((-7.4,-4.4),(7.4,-4.4),(-7.4,4.4),(7.4,4.4))]+[(sweep(np.array([[-6.4,4.6,z],[6.4,4.6,z]]),.95,m=18),('xw','xg','xy')[i],None,.9) for i,z in enumerate((2.4,4.2,6.))]+[(sweep(np.array([[s*7.4,-3.4,z],[s*7.4,3.4,z]]),.8,m=18,side=(1,0,0)),('xy','xw')[i],None,.9) for s in(-1,1) for i,z in enumerate((2.4,4.0))]; return g
def sandw(): return _slice('brw','brc')+[(np.asarray(k[0])+[0,.34,0],*k[1:]) for k in _slice('brw','brc')]+[box((1.0,.14,.9),(0,.17,-.05),'xw',b=.03),box((.95,.12,.8),(.05,.17,.12),'xg',b=.03)]
def gtable(): return [box((6.4,4.0,.3),(0,0,3.1),'white',b=.08),box((6.5,4.1,.9),(0,0,2.75),'scl',b=.10,ol=.7)]+[box((.32,.32,2.9),(a*2.8,b*1.6,1.45),'wood',b=.04) for a in(-1,1) for b in(-1,1)]
def carrotb(): return [(sweep(np.array([[0,0,-2.0],[0,0,-1.2],[0,0,0],[0,0,.7],[0,0,.95]]),[.03,.24,.50,.52,.30],m=22),'crr',None,1.)]+[(sweep(np.array([[0,0,.9],[.3*C(a),.3*S(a),1.7],[.7*C(a),.7*S(a),2.3]]),[.09,.12,.03],m=8),'crg',None,.6) for a in np.arange(6)*TAU/6]
def phoned(): return [box((1.02,.14,2.02),(0,0,0),'black',b=.12),page(.92,1.84,'phd','black',0,(0,-.085,0),th=.01)]
def tvwall():
    g=[box((13.8,1.2,9.6),(0,.9,4.8),'cgi2',b=.1)]
    for j in range(3):
        for i in range(3): g+=[box((4.2,.7,2.85),(-4.4+i*4.4,.2,1.75+j*3.05),'black',b=.12),page(3.9,2.55,'tv%d'%((i+j*2)%6),'black',0,(-4.4+i*4.4,-.18,1.75+j*3.05),th=.02)]
    return g
def jamcl(): return [lathe([(.02,0),(.62,0),(.66,.1),(.66,1.25),(.50,1.45),(.50,1.55),(.02,1.55)],'jmg',m=32,ol=.8),lathe([(.02,1.52),(.56,1.52),(.56,1.78),(.02,1.80)],'jml',m=32),(blob((0,0,.55),(.50,.50,.42),None,14,22),'cldw',None,.4),(blob((.22,.1,.85),(.34,.34,.32),None,14,20),'cldw',None,.3),(blob((-.2,-.1,.95),(.32,.32,.30),None,14,20),'cldw',None,.3)]
def colb():
    a=np.linspace(0,TAU,49); return [(sweep(np.stack([2.3*np.cos(a),2.3*np.sin(a),a*0+.6],1),.42,.62,m=16,side=(0,0,1),cap=(0,0)),'colr',None,1.),(sweep(np.array([[0,-2.72,-.35],[0,-2.60,-.35]]),1.05,m=36,side=(1,0,0),cap=(.05,.05)),'tagg',None,1.),page(1.5,.98,'tgt','tagg',0,(0,-2.80,-.35),th=.02),rod([(0,-2.70,.25),(0,-2.72,.75)],.10,'brass',.5)]
def sofabn():
    r=random.Random(4); g=[bx3((0,0,1.3),(9.0,3.6,1.6),.35),bx3((0,1.75,3.1),(9.0,1.1,3.4),.42)]; g=[(g[0],'sfb',None,1.1),(g[1],'sfb',None,1.1)]+[(bx3((s*4.7,-.1,2.2),(1.2,3.8,2.7),.45),'sfb',None,1.) for s in(-1,1)]+[(bx3((s*2.05,-.35,2.35),(4.0,3.0,.8),.3),'sfb',None,.9) for s in(-1,1)]
    g+=[(blob(p,s,None,12,20),'sfb2',None,.2) for p,s in(((-3.2,1.18,3.9),(1.0,.10,.75)),((3.4,1.16,2.7),(.8,.10,.55)),((4.75,-2.02,2.4),(.5,.10,.7)),((-4.3,-1.2,2.78),(.8,.7,.10)),((1.1,-1.86,2.3),(.6,.10,.32)))]
    for x,y,z in((3.1,-.9,2.75),(-1.0,.6,2.75)): t=np.linspace(0,1,40); g.append((sweep(np.stack([x+.24*np.cos(t*22),y+.24*np.sin(t*22),z+1.1*t],1),.035,m=6),'steel',None,.3))
    return g+[(blob((x,-1.3,2.75),(.5,.4,.26),None,10,14),'sfb3',None,.5) for x in(3.3,)]+[box((.4,.4,.6),(a*4.2,b*1.3,.3),'wood2',b=.05) for a in(-1,1) for b in(-1,1)]
def deskb(): return [box((3.4,2.2,.2),(0,0,4.0),'wood',b=.05)]+[rod([(a*1.5,b*.9,0),(a*1.5,b*.9,3.9)],.09,'black',.6) for a in(-1,1) for b in(-1,1)]+[box((1.3,.9,.05),(.2,-.1,4.13),'paper',b=.01,ol=.4)]
def teapot2(): return [(blob((0,0,.85),(1.05,1.0,.85),None,20,30),'tpt',None,1.),lathe([(.02,1.55),(.48,1.55),(.44,1.72),(.10,1.80),(.12,1.95),(.02,2.05)],'tpt',m=26),rod([(.9,0,.7),(1.5,0,1.0),(1.75,0,1.5)],.16,'tpt',.8,12),rod([(-.9,0,1.25),(-1.6,0,1.3),(-1.65,0,.7),(-.95,0,.5)],.11,'tpt',.8,10)]+[(blob((.35*C(a)-.0,-.93,.85+.35*S(a)),(.12,.10,.12),None,8,12),'tpt2',None,0.) for a in np.arange(5)*TAU/5]
def stampn(): return [box((1.5,.9,.36),(0,0,.18),'stp',b=.06),rod([(0,0,.3),(0,0,1.0)],.16,'stp',.8,14),(blob((0,0,1.2),(.36,.36,.32),None,14,20),'stp',None,.9)]
def xstar(): return [flat([(0,1.),(.24,.32),(.95,.31),(.38,-.12),(.59,-.81),(0,-.40),(-.59,-.81),(-.38,-.12),(-.95,.31),(-.24,.32)],.22,'gldt')]
BUILD.update(pram=pram,brd0=lambda:_slice('brw','brc'),brd1=lambda:_slice('brt','brt2'),cfood=cfood,ctrolley=ctrolley,tinheap=tinheap,tstand=tstand,tstack=tstack,cageb=cageb,posterb=posterb,btruck=btruck,sniffer=sniffer,gsocks=gsocks,scaleo=scaleo,logt=logt,nbookc=nbookc,oldph=oldph,bisc=bisc,toaster2=toaster2,bowr=bowr,carrotb=carrotb,phoned=phoned,tvwall=tvwall,jamcl=jamcl,colb=colb,sofabn=sofabn,bwin=bwin,gtable=gtable,clawb=clawb,hillc=hillc,castleb=castleb,sandw=sandw,pondd=pondd,maw=maw,deskb=deskb,teapot2=teapot2,stampn=stampn,xstar=xstar,**{'nbook%d'%i:(lambda i:lambda:nbook(i))(i) for i in range(8)})
X_,Z_=(1,0,0),(0,0,1)
for n in('brd0','brd1'): G(n,p=(.0,.15,-.46),n=(0,-1,0),th=(-1,0,0),z=-.50,d=.02)
G('nbookc',p=(0,.13,-.4),n=(0,-1,0),th=(-1,0,0),z=-.50,d=.02); G('sandw',p=(.0,.40,-.46),n=(0,-1,0),th=(-1,0,0),z=-.50,d=.02); [G('nbook%d'%i,p=(-.6,.12,-.55),n=(0,-1,0),th=(-1,0,0),z=-.50,d=.02) for i in range(8)]
G('oldph',p=(-.7,.02,-.72),n=(0,-1,0),th=(0,-1,0) if 0 else (-1,0,0),z=-.52,d=.02); G('phoned',p=(0,.08,-.3),n=(0,-1,0),th=Z_,z=-.32); G('stampn',p=(0,0,1.2),n=(0,0,-1),th=(0,-1,0),z=-.35); G('carrotb',p=(-.45,0,.1),n=X_,th=Z_,z=-.32); G('jamcl',p=(-.66,0,.7),n=X_,th=Z_,z=-.32); G('jamcl','other',p=(.66,0,.7),n=(-1,0,0),th=Z_,z=-.32); G('bisc',p=(0,.12,-.45),n=(0,-1,0),th=(-1,0,0),z=-.50,d=.02); G('scaleo',p=(0,.05,-.4),n=(0,-1,0),th=(0,0,1),z=-.55); G('gsocks',p=(-.5,.36,1.3),n=(0,-1,0),th=Z_,z=-.33); G('cfood',p=(-.58,0,.45),n=X_,th=Z_,z=-.32)
# ================================================================ what the dragon wears; every function gets (head frame, pieces, palette, places of the body)
def CAT(h,g,P,i):
    for q in(-1,1): h.w([(.02,q*.46,.60),(.0,q*.60,1.02),(.02,q*.66,1.40)],[.34,.22,.02],'ppr',.9,[.07,.06,.02],10); h.w([(.06,q*.47,.68),(.05,q*.59,1.0),(.06,q*.64,1.24)],[.19,.12,.02],'ros',.1,[.05,.04,.01],8); [h.w([(.86,q*.24,-.20-.07*j),(.80,q*.92,-.06-.22*j)],.028,('strw','strr')[j%2],.35,m=8) for j in range(3)]
    h.b((1.02,0,-.05),(.07,.11,.08),'ros',.4)
def SHELL(h,g,P,i):
    a=np.linspace(0,TAU,41); G_=np.array([[(.80*s*C(x),.82*s*S(x),z+(.10*((k%4)<2)-.05 if r==0 else 0)) for k,x in enumerate(a)] for r,(s,z) in enumerate(((1.,.34),(.96,.55),(.80,.82),(.48,1.0),(.02,1.08)))]); h.g.append((np.array([[h.q(p)[0] for p in rw] for rw in G_]),'shl',None,1.)); [h.b((.62*C(b),.62*S(b),.72),(.13,.13,.10),'egs2',0.) for b in(.3,1.9,3.6,5.2)]
def GRAN(h,g,P,i):
    h.b((-.16,0,.10),(.80,.90,.80),'krch',1.,n=22,m=34); h.b((.10,0,-.70),(.22,.30,.16),'krch',.8); [h.w([(.12,0,-.74),(.22,q*.34,-1.02)],[.12,.17],'krch',.7,[.05,.06],10) for q in(-1,1)]; [h.b((-.16+.80*C(a)*C(b)*1.0,.90*S(b)*C(a),.10+.80*S(a)),(.07,.07,.07),'krch2',0.) for a in(.3,.8,1.2) for b in(1.6,2.3,3.1,4.0,4.7)]
    for q in(-1,1): t=np.linspace(0,TAU,29); h.w([(.80,q*.36+.30*C(x),.16+.32*S(x)) for x in t],.035,'glsg',.3,m=6)
    h.w([(.84,-.08,.20),(.86,0,.24),(.84,.08,.20)],.03,'glsg',.3,m=6)
def XMAS(h,g,P,i):
    r=random.Random(1); K=('xg','xy','xb','xw')
    for q in(-1,1): [h.b((-.10-.14*u,q*(.36+.12*u),.66+.60*u),(.10,.10,.12),K[(k+(q>0))%4],.5) for k,u in enumerate((.1,.5,.95))]
    bp=np.array(spl([tuple(p) for p in i['B']],13)); rr=np.interp(np.linspace(0,1,13),np.linspace(0,1,4),i['rr'])
    for k in range(64): u=k/64*12; j=int(u); p=bp[min(12,j)]; a=k*1.02; q=rr[min(12,j)]*1.04; g.append((blob(p+np.array([q*C(a)*.9,q*S(a),.1*S(k)]),(.12,.12,.14),None,8,12),K[k%4],None,.4))
    NP=i['NP']; [g.append((blob(NP[1+k%9]+np.array([i['nr'][1+k%9]*1.05*C(k*1.3),i['nr'][1+k%9]*1.05*S(k*1.3),0]),(.11,.11,.13),None,8,12),K[(k+1)%4],None,.4)) for k in range(22)]
    a=np.linspace(0,TAU,11); st=[(0.02,.0+(.46 if j%2==0 else .20)*S(x),1.28+(.46 if j%2==0 else .20)*C(x)) for j,x in enumerate(a)]; c=h.q((.02,0,1.28))[0]; h.g.append((np.array([[c]*11,[h.q((x+.10,y,z))[0] for x,y,z in st],[h.q((x-.10,y,z))[0] for x,y,z in st],[h.q((-.0,0,1.28))[0]]*11]),'gldt',None,.8))
def TIE(h,g,P,i):
    m=i['NP'][2]; r=i['nr'][2]; d=i['NP'][3]-i['NP'][1]; d/=np.linalg.norm(d); g.append((sweep(np.array([m-d*.08,m,m+d*.08]),r*1.10,m=28,cap=(.15,.15)),'strw',None,.7)); f=np.array([1,0,0.]); g.append((blob(m+f*r*1.18-[0,0,.10],(.14,.18,.16),None,12,18),'tieb',None,.7)); g.append((sheet(np.array([[m+np.array([r*1.20+.10*u+.42*u*(1-u),y*w,-.18-1.15*u]) for y in(-1,0,1)] for u,w in((0,.10),(.35,.20),(.8,.28),(1.,.02))]),.05),'tieb',None,.8))
def UNDIES(h,g,P,i):
    h.b((-.06,0,.60),(.80,.84,.36),'strw',1.); h.b((-.06,0,.36),(.83,.87,.09),'strr',.7); [h.b((-.06+.62*C(a),.66*S(a),.70),(.09,.09,.09),'strr',0.) for a in(.2,1.1,2.0,3.2,4.3,5.4)]
def CREAM(h,g,P,i):
    r=random.Random(2); [h.b((.05+.55*C(a)*C(b),.62*S(b)*C(a),.12+.62*S(a)),(q,q,q*.8),'cldw',.5) for a,b,q in [(r.uniform(.2,1.4),r.uniform(0,TAU),r.uniform(.16,.34)) for _ in range(16)]]; h.b((.95,0,.02),(.16,.16,.13),'cldw',.4); h.b((.0,0,.98),(.13,.13,.13),'red',.6)
def CAPB(h,g,P,i): h.b((-.06,0,.78),(.50,.52,.26),'cap_',.9); h.b((.40,0,.70),(.34,.36,.06),'cap_',.7); h.b((-.06,0,1.05),(.07,.07,.07),'tiew',.3)
# ================================================================ alive
def egg_(at,z=0.,s=1.,shake=0.,crack=0.,glow=1.,tilt=.12,hum=0.,legs=0.,yaw=0.):
    """the egg, as big as a washing machine; shake, crack: numbers or f(q)"""
    def f(T,sh,u,q,t):
        v=lambda a:a(q) if callable(a) else a; k=v(shake); x,y=(at(q)[:2] if callable(at) else at); zz=at(q)[2] if callable(at) and len(at(q))>2 else v(z); P=np.array([[0,0,h] for h in(0,.12,.5,1.1,1.9,2.7,3.3,3.62)]); g=[(sweep(P,[.35,.75,1.18,1.48,1.50,1.16,.66,.12],m=34),'egs',None,1.)]; r=random.Random(3)
        for i in range(17): a,h=r.uniform(0,TAU),r.uniform(.4,3.1); w=float(np.interp(h,[0,.5,1.1,1.9,2.7,3.3],[.5,1.18,1.48,1.50,1.16,.66])); d=r.uniform(.12,.30); g.append((blob((w*.96*C(a),w*.96*S(a),h),(d,d,d*.9),None,8,14),'egs2',None,0.))
        c=v(crack)
        if c>0:
            n=int(3+c*11); L=[(1.52*C(a),1.52*S(a),2.15+.22*(1 if i%2 else -1)) for i,a in enumerate(np.linspace(-PI/2-1.3*c,-PI/2+1.3*c,n))]; g.append((sweep(np.array(L)*[.985,.985,1.],.04,m=6),'black',None,0.))
        if legs:      # it has hatched below only: two feet and a tail run about under the egg
            w=t*TAU*legs
            for q_ in(-1,1): a=S(w+(q_>0)*PI); l=max(0,C(w+(q_>0)*PI)); g+=[(sweep(np.array([[0,q_*.55,.35],[.30*a+.10,q_*.58,-.45+.25*l],[.55*a,q_*.60,-1.0+.45*l]]),[.30,.24,.20],m=14),'dro',None,.9),(blob((.55*a+.22,q_*.60,-1.08+.45*l),(.42,.28,.18),None,12,18),'dro',None,.8)]+[(blob((.55*a+.55,q_*.60+.15*j,-1.12+.45*l),(.10,.07,.08),None,8,10),'drh',None,.3) for j in(-1,0,1)]
            g+=[(sweep(np.array([[-1.1,0,.7],[-1.9,.2*S(w),.6],[-2.6,.45*S(w),1.0]]),[.26,.18,.06],m=14),'dro',None,.9),(blob((-2.75,.5*S(w),1.15),(.32,.08,.26),None,12,16),'dro3',None,.7)]; zz=zz+1.25*s+.18*abs(S(w))
        live(T,'drg_egg',g,Matrix.Translation((x+.05*k*S(t*47),y,zz+.10*k*abs(S(t*23))))@Matrix.Rotation(yaw(q) if callable(yaw) else yaw,4,'Z')@Matrix.Rotation(tilt*S(t*2.1)*(.4+hum)+.10*k*S(t*39),4,'Y'),s); glow and T.glows.append(((x,y,zz+1.8*s),(1.,.62,.28),(3.0+.5*S(t*3))*glow*s))
    return f
def cwings_(who,flap=0.):
    """wings of cardboard, tied to both arms"""
    def f(T,sh,u,q,t):
        c=T.C[who]; r=c.root.matrix_world
        for i,sd in((0,-1),(1,1)):
            h=c.grip(i).translation; m=r@Vector((sd*.9,.15,5.2)); m=Vector((r@Vector((0,0,0)))[:2]+(h.z*.4+m.z*.6,)) if 0 else m; d=(h-m); up=Vector((0,0,1)); E=[]
            for a,b in((0.,.35),(.25,.55),(.5,.75),(.75,.95),(1.05,1.0),(1.35,.55)): p=m+d*a; dn=1.9+.35*S(a*9); E.append([p+up*.25,p-up*(.5*b),p-up*(dn*b+.35*(1 if int(a*4)%2 else 0))])
            live(T,'tape%d'%i if 0 else 'cwg%d'%i,[(sheet(np.array([[tuple(v) for v in e] for e in E]),.09),'cbw',None,1.)],Matrix.Identity(4),1.)
    return f
def flip_(at,z,e=(0,0,0),s=1.,v=11.,n=99):
    """the notebook runs through a thumb: a new page many times a second"""
    def f(T,sh,u,q,t):
        i=int(min(n,u*v)); M=Matrix.Translation((*at,z))@Matrix.Rotation(R_(e[2]),4,'Z')@Matrix.Rotation(R_(e[0]),4,'X'); T.P.t.put('nbook%d'%(i%8),M,s); k=(u*v)%1; a=PI*k
        if u*v<n: w=1.24*s; live(T,'cwpg',[(sheet(np.array([[(w*(j/6)*C(a),-.12*s-w*(j/6)*S(a)*.8,zz*s) for zz in(-.82,.82)] for j in range(7)]),.02),'cream',None,.6)],M,1.)
    return f
def sneeze_(A,B,q0=.3,d=.22,s=1.):
    """a dragon's sneeze: a burst of fire from A to B, then smoke"""
    def f(T,sh,u,q,t):
        k=(q-q0)/d
        if k<0: return
        a,b=[np.array(x(q) if callable(x) else x,float) for x in(A,B)]
        if k<1:
            for i in range(9): v=min(1,k*1.8)*(i+.6)/9; p=a+(b-a)*v; fx.flame(T,tuple(p),s*(.5+1.5*v)*(1-.5*k),seed=i*1.7+t*2,a=.95)
            fx.ember(T,tuple(a+(b-a)*.6),s*4.2*(1-k),'#FFD070',.8)
        else:
            for i in range(10): v=(i+.5)/10; m=min(1.,(k-1)*.35); fx.puff(T,tuple(b+(a-b)*.35*S(i*3)+np.array([.9*S(i*2.3)*s,.5*C(i*1.9)*s,(.3+2.2*m)*s*v*1.6])),s*(.35+.8*m),'#4A4652',.75*(1-m)**.8,i,i+t*.3)
    return f
def bolt_l(ts=(.3,),P=((-30,80,60),(-26,80,0)),w=.5,p=9.):
    """lightning: a crooked line that is there for a moment, and its light on everything"""
    def f(T,sh,u,q,t):
        for j,t0 in enumerate(ts):
            k=(q-t0)*(sh['t1']-sh['t0'])
            if 0<=k<.26 and not .08<k<.12:
                r=random.Random(j+3); a,b=np.array(P[0],float),np.array(P[1],float); L=[a+(b-a)*v+np.array([r.uniform(-1,1)*3.4*(0<i<12),0,0]) for i,v in enumerate(np.linspace(0,1,13))]; live(T,'wispb',[(sweep(np.array(L),np.linspace(w,w*.3,13),m=6),'white',None,0.)],Matrix.Identity(4),1.); [T.glows.append((tuple(l),(.8,.88,1.),w*9)) for l in L[::3]]; T.glows.append((tuple((a+b)/2),(.7,.8,1.),w*90))
    return f
def inked_(who,q0=0.,e=0.):
    """NO DRAGON on somebody's forehead"""
    def f(T,sh,u,q,t):
        if q<q0: return
        c=T.C[who]; M=headm(c); n=9; S_=np.array([[(1.03*S(a),-1.03*C(a),.52+.17*v) for a in np.linspace(-.62,.62,n)] for v in(-1,1)]); uv=np.zeros((2,n,2)); uv[...,0]=np.linspace(0,1,n)[None]; uv[1,:,1]=1.
        T.P.t.put('nd_f',M@Matrix.Rotation(-.16,4,'X'),1.)
    return f
def _ndf():
    x=np.linspace(-.60,.60,17); z=np.linspace(.36,.76,7); X,Z=np.meshgrid(x,z); Y=-np.sqrt(np.maximum(.01,1.05**2-X**2-(Z*.92)**2))-.02; Q=np.stack([X,Y,Z],-1); return [(sheet(Q[:,::-1],.015),'ndr',suv(np.clip(X/1.2+.5,.004,.996)[:,::-1],np.clip((Z-.36)/.40,.004,.996),flip=False,inner=(.02,.02)),0.)]
BUILD['nd_f']=_ndf
def rainfall_(c=(0,0),r=26.,h=22.,n=420,v=1.9,wind=3.,skip=None,seed=1):
    """heavy rain; skip(x,y,z) -> True where it does not rain (under a wing)"""
    R=random.Random(seed); D=[(R.uniform(-r,r),R.uniform(-r,r),R.random(),R.uniform(.8,1.3)) for _ in range(n)]
    def f(T,sh,u,q,t):
        g=[]
        for x,y,p,s in D:
            k=(t*v*s+p)%1; P=(c[0]+x+wind*(1-k)*-1,c[1]+y,h*(1-k))
            if skip and skip(*P): continue
            if toon.CAM[0] is not None and math.dist(P,tuple(toon.CAM[0]))<7.: continue      # no drop right before the lens
            g.append((sweep(np.array([[P[0]-.05*wind*.4,P[1],P[2]+.95],[P[0],P[1],P[2]]]),[.012,.03],m=4),'rnd',None,0.))
        live(T,'wispr',[(np.concatenate([x[0] for x in g[i::1]][:1]),)+tuple(g[0][1:])] if 0 else g[:n],Matrix.Identity(4),1.) if 0 else [T.P.t.put('rdrop_',Matrix.Translation((x_[0][0,0,0],x_[0][0,0,1],x_[0][0,0,2]))@Matrix.Rotation(-.10*wind*.35,4,'Y'),1.) for x_ in g]
    return f
BUILD['rdrop_']=lambda:[(sweep(np.array([[0,0,0],[0,0,-1.1]]),[.012,.032],m=5),'rnd',None,0.)]
def busm_(f_,wh=1.):
    """the school bus anywhere, tilted: f(q,t) -> (x,y,z,yaw,pitch,roll)"""
    def f(T,sh,u,q,t):
        x,y,z,a,b,c=f_(q,t); M=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(b,4,'Y')@Matrix.Rotation(c,4,'X'); T.P.t.put('sbus',M,1.)
        for wx in(9.8,-7.6):
            for s in(-1,1): T.P.t.put('bwheel',M@Matrix.Translation((wx,s*3.25,1.62))@Matrix.Rotation(t*2*wh,4,'Y'),1.)
        for s in(-1,1): P=M@Vector((13.2,s*2.0,2.9)); T.glows.append((tuple(P),(1.,.86,.55),2.4))
    return f
def moon_(P=(60,150,62),r=17.): return lambda T,s,u,q,t:(live(T,'tape',[(blob((0,0,0),(1.,1.,1.),None,34,50),'mnn',None,0.)],Matrix.Translation(P),r),T.glows.append((P,(1.,.94,.74),r*2.4))) and None
def beamsearch_(L,a=.20,c=(1.,.93,.70),sp=.8):
    """lamps in hands: L=[(x,y,z,yaw,pitch,swing)]"""
    def f(T,sh,u,q,t):
        for i,(x,y,z,yw,pt,sw) in enumerate(L): w=yw+sw*S(t*sp+i*1.7); T.beams.append(dict(o=(x,y,z),d=(C(w)*C(pt),S(w)*C(pt),S(pt)),a=a,c=c,i=1.,fall=.02)); T.glows.append(((x,y,z),c,1.6))
    return f
__all__=['CAT','SHELL','GRAN','XMAS','TIE','CAPB','UNDIES','CREAM','egg_','cwings_','flip_','sneeze_','bolt_l','inked_','rainfall_','moon_','busm_','beamsearch_','drg_','flame_','Flier']
