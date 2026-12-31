"""People and things of the film 'pizza' (My first day at work went PERFECTLY).
People: bruno (the boss: white hat, giant moustache), boyc (the hero in a red apron and cap colours), healt (the health inspector), marg arth (the old couple of table four), cop0 cop1 (police), heliman, repo (television), rob0 rob1, keeper, plady (the old lady in the plane), bride groom, climb (the mountaineer), momd (Mother in disguise: headscarf, sunglasses, red sweater).
Things: shopx (the restaurant from outside), peel (the giant spoon with yeast), bowlb, pza (a pizza), pzh (the heart), pbox (closed, squashed), pboxo (open), tick12, tickr (eleven tickets), recp (the recipe), cardh card10 (HELP, 10), phoneb, heli, rotor, linr (an airliner), plwin (one of its windows from near), megap, micp, polcar, statu, warch, npkp (a napkin parachute with a box), hab0-5 (balloons), gmedal, forkb, mtruck (mattresses), holex, bathh (the house without a wall), tvk (the television LIVE), bpack, calm (the calendar), cndl, keysx, wsign, housex, dcart, napk, goalx, gribbon, doormat.
Live: dough_(...) the dough: lumps that breathe, eyes=1 at the beginning, crust=1 when lightning has baked it; Shop(path,...) the flying restaurant (a carrier: people hang on it with 'in':S.on(x,y,z)); chutes_ napkins that sail; cheese_(A,B) a string of cheese; flour_ white dust; coins_ money in the air."""
import math,random,numpy as np
from things import *
import things,fx,hands,animals,toon
from things import _pil
from people import PEOPLE,sheet,spl
from extras import add,lady,man,BLK,DBR,GRY,BRN
from animals import live,sweep,Rm
from hands import G
from vehicles import tyre2,loaf
from darkkit import headm,E_
from toastkit import FN,_txt
from PIL import Image as PIMG,ImageDraw as ID_
from mathutils import Matrix,Vector
S,C,PI,TAU=math.sin,math.cos,math.pi,math.tau; R_=math.radians
_before=set(PEOPLE)
# ================================================================ people
man('bruno','#F6F4EE','shirt','#3A4256','chef' if False else 'dad','#2A2230',sc=1.34,w=1.14,tache='walrus',collar='shirt',shirt='#F6F4EE',scarf='#D8392E',apron=dict(col='#F6F4EE',drop=1.2)); PEOPLE['bruno']['lay']=E_(er=1.0,by=.36,my=-.62,tz=-.40,brow=1.5)
PEOPLE['boyc']=dict(PEOPLE['boy'],apron=dict(col='#D8392E',drop=1.0))
man('healt','#7A8A9A','sweatervest','#4A5464','side','#6A4A34',sc=1.30,w=.80,collar='shirt',shirt='#F2F4F8',slc='#F2F4F8',glass='thin',scarf='#3A4A6A')
lady('marg','#B8A0D0','#7A6A9A',None,'grandma','#E4E2EA',.96,'round',1.10,'#F2B632'); man('arth','#8A6A4A','cardigan','#5A4A3E','grandpa','#E4E2EA',sc=1.14,w=.96,tache='walrus',glass='round',collar='shirt',shirt='#F4EFE2',scarf='#B8443C')
for i in range(2): man('cop%d'%i,'#2F5FA8','shirt','#26324E','cap','#26324E',sc=1.26-.05*i,w=(1.0,.92)[i],tache=(None,'handle')[i],collar='shirt',shirt='#2F5FA8',cols=dict(strap='#F2C23C',bill='#14182A'))
man('heliman','#4A6A4A','sweater','#3A4A3A','cap','#E8E8EE',sc=1.24,cols=dict(strap='#2F5FA8',bill='#2A2A34')); man('repo','#C8405A','sweater','#3A3A4A','side','#D8A040',sc=1.24,w=.88,collar='shirt',shirt='#F4F2EC')
for i in range(2): man('rob%d'%i,'#2A2A34','sweater','#26262E','beanie','#1A1A22',sc=1.24+.06*i,w=(1.04,.86)[i],scarf='#6A6A76')
man('keeper','#F2C23C','tee','#2A2A34','curly',BLK,sc=1.28,w=.96); PEOPLE['keeper']['glove']='#F4F4F8'
lady('plady','#8FB8C8','#5A7A8A',None,'grandma','#F0EEF4',.94,'round',1.10,'#E2705A'); lady('bride','#FBFBFF','#FBFBFF',None,'close','#8A4A2A',.86,None,1.18,'#F2B8C8'); man('groom','#26262E','sweatervest','#26262E','side',BLK,sc=1.26,w=.92,collar='shirt',shirt='#F4F4F8',slc='#26262E',scarf='#F4F4F8')
man('climb','#D8392E','sweater','#D8392E','beanie','#F2C23C',sc=1.24,w=1.04,tache='walrus',scarf='#3F86C4'); PEOPLE['climb'].update(tachec='#EAF4FF',beard='full',beardc='#EAF4FF',glove='#3A3A44')
PEOPLE['momd']=dict(PEOPLE['mother'],hair='kerchief',hairc='#F2C23C',cols=dict(band='#F6F0E2',lock='#FFFFFF',pin='#E2705A'))
PEOPLE['brunof']=dict(PEOPLE['bruno'],lay=dict(PEOPLE['bruno']['lay'],soot=4))
from people import close_fit
_n={k:PEOPLE[k] for k in set(PEOPLE)-_before}; close_fit(_n); PEOPLE.update(_n)
for k in _n:
    for a in [a for a,x in PEOPLE[k].items() if x is None]: del PEOPLE[k][a]
# ================================================================ pictures
def _live(k=0):
    im=PIMG.new('RGB',(960,560),(92,168,232)); d=ID_.Draw(im); r=random.Random(3+k)
    for i in range(560): d.line((0,i,960,i),fill=(70+int(110*i/560),150+int(70*i/560),236))
    [d.ellipse((x-s,y-s*.4,x+s,y+s*.4),fill=(250,252,255)) for x,y,s in [(r.uniform(0,960),r.uniform(300,560),r.uniform(60,160)) for _ in range(14)]]
    cx,cy=480+k*30,210; [d.ellipse((cx+a-70,cy+b-60,cx+a+70,cy+b+60),fill=(246,226,180)) for a,b in((-80,0),(80,-6),(0,-50),(0,30),(-50,-40),(56,-46))]; d.ellipse((cx-120,cy-96,cx+120,cy+92),fill=(250,234,196)); d.rectangle((cx-64,cy+78,cx+64,cy+176),fill=(200,90,66)); d.polygon([(cx-74,cy+80),(cx+74,cy+80),(cx+60,cy+60),(cx-60,cy+60)],fill=(120,60,50)); d.rectangle((cx-48,cy+110,cx+6,cy+150),fill=(255,226,150)); d.rectangle((cx-60,cy+94,cx+60,cy+108),fill=(47,122,84))
    d.rectangle((0,452,960,560),fill=(196,30,40)); d.text((30,466),'BREAKING NEWS',font=FN('inter',76),fill=(255,255,255)); d.rectangle((760,26,930,92),fill=(196,30,40)); d.text((784,34),'LIVE',font=FN('inter',46),fill=(255,255,255)); return im
def _pwin():
    im=PIMG.new('RGB',(900,560),(255,214,140)); d=ID_.Draw(im); [d.rectangle((x,380,x+150,400),fill=(200,60,50)) for x in(40,380,700)]; [d.rectangle((x+60,400,x+80,560),fill=(120,70,40)) for x in(40,380,700)]
    for x,c in((70,(60,130,90)),(170,(150,120,180)),(420,(60,110,170)),(730,(200,90,60)),(820,(90,90,120))): d.ellipse((x-34,220,x+34,290),fill=(255,250,246),outline=(60,30,90),width=5); d.rounded_rectangle((x-40,288,x+40,420),24,fill=c,outline=(60,30,90),width=5)
    [d.polygon([(x-60,70),(x+60,70),(x+24,20),(x-24,20)],fill=(200,60,50)) for x in(180,480,780)]; [d.line((x,0,x,20),fill=(40,40,50),width=6) for x in(180,480,780)]; return im
def _recipe():
    im=PIMG.new('RGB',(700,980),(248,238,212)); d=ID_.Draw(im); F=lambda s:FN('kalam-latin-700.ttf',s); r=random.Random(2)
    d.text((350,90),"Grandpa Bruno's",font=F(58),fill=(120,60,40),anchor='mm'); d.text((350,170),'PIZZA DOUGH',font=F(96),fill=(196,50,40),anchor='mm'); [d.text((90,260+i*92),t,font=F(64),fill=(60,50,80)) for i,t in enumerate(('flour, water, salt','a little love','yeast: ONE spoon'))]; d.line((86,520,610,506),fill=(196,50,40),width=9)
    d.text((350,640),'(a SMALL spoon!)',font=F(62),fill=(196,50,40),anchor='mm'); d.text((350,850),'doubles every hour',font=F(40),fill=(110,100,130),anchor='mm'); [d.ellipse((x-s,y-s,x+s,y+s),fill=(232,206,150)) for x,y,s in [(r.uniform(0,700),r.uniform(0,980),r.uniform(8,34)) for _ in range(12)]]; return im
def _cal():
    im=PIMG.new('RGB',(640,760),(250,248,242)); d=ID_.Draw(im); d.rectangle((0,0,640,150),fill=(210,70,60)); d.text((320,76),'JUNE',font=FN('inter',92),fill=(255,255,255),anchor='mm')
    for i in range(30): x,y=60+(i%7)*87,210+(i//7)*106; d.text((x,y),str(i+1),font=FN('inter',40),fill=(70,70,90),anchor='mm')
    x,y=60+(17%7)*87+26,210+(17//7)*106+26; d.ellipse((x-12,y-12,x+1,y+1),fill=(120,120,140)); d.ellipse((x-1,y-12,x+12,y+1),fill=(120,120,140)); d.polygon([(x-12,y-3),(x+12,y-3),(x,y+14)],fill=(120,120,140)); return im
def _t12(big=0):
    im=PIMG.new('RGB',(520,640),(252,246,226)); d=ID_.Draw(im); F=lambda s:FN('kalam-latin-700.ttf',s); d.text((260,110),'No. 12',font=F(120),fill=(60,60,90),anchor='mm'); d.line((40,190,480,190),fill=(200,190,170),width=5); d.text((260,300),'for',font=F(80),fill=(60,60,90),anchor='mm'); d.text((260,430),'MOM',font=F(170),fill=(206,48,44),anchor='mm'); return im
def _t12b(n=12): 
    im=PIMG.new('RGB',(520,640),(252,246,226)); d=ID_.Draw(im); F=lambda s:FN('kalam-latin-700.ttf',s); d.text((260,150),'No. %d'%n,font=F(130),fill=(60,60,90),anchor='mm'); d.line((40,240,480,240),fill=(200,190,170),width=5); [d.line((60,330+i*70,60+r,330+i*70),fill=(150,150,170),width=9) for i,r in enumerate((380,300,340))]; return im
TEX.update(tvl0=lambda:_pil(_live(0)),tvl1=lambda:_pil(_live(2)),pwin=lambda:_pil(_pwin()),recp=lambda:_pil(_recipe()),calx=lambda:_pil(_cal()),tk12=lambda:_pil(_t12()),tk12b=lambda:_pil(_t12b()),helpx=lambda:_pil(_txt('HELP',900,560,(250,248,240),(200,40,40),300)),tenx=lambda:_pil(_txt('10',900,560,(250,248,240),(40,130,70),400)),psgn=lambda:_pil(_txt("BRUNO'S PIZZERIA",1800,300,(47,122,84),(255,246,224),180)),wsg=lambda:_pil(_wsg()),polt=lambda:_pil(_txt('POLICE',900,260,(244,246,250),(40,80,160),190)),beds=lambda:_pil(_txt('DREAM MATTRESSES',1700,300,(70,120,190),(255,255,255),165)),bankt=lambda:_pil(_txt('$',400,400,(232,220,180),(70,120,70),330)),fly_=lambda:_pil(_txt('FLYING PIZZA',1500,300,(246,240,222),(206,48,44),190)))
TEX.update({'tkn%d'%i:(lambda i=i:_pil(_t12b(i))) for i in range(1,12)}); COL.update({'tkn%d'%i:'#FCF6E2' for i in range(1,12)})
def _flm(i):
    im=PIMG.new('RGB',(1120,704),(250,240,214)); d=ID_.Draw(im); r=random.Random(6); [d.ellipse((x-s,y-s*.6,x+s,y+s*.6),fill=(254,248,230)) for x,y,s in [(r.uniform(0,1120),r.uniform(0,704),r.uniform(40,130)) for _ in range(40)]]; k=(196,120,70); F=FN('kalam-latin-700.ttf',88); W=16
    if i==0: d.rectangle((440,330,680,560),outline=k,width=W); d.line((410,340,560,210,710,340),fill=k,width=W); d.ellipse((400,40,720,300),outline=k,width=W); d.text((560,640),'2:00',font=F,fill=k,anchor='mm')
    if i==1: d.ellipse((190,60,930,540),outline=k,width=W); d.ellipse((360,240,760,440),outline=k,width=W); [d.line((190+i_*82,300-60*abs(4.5-i_)/4.5,190+i_*82,250-60*abs(4.5-i_)/4.5),fill=k,width=10) for i_ in range(10)]; d.text((560,640),'3:00',font=F,fill=k,anchor='mm')
    if i==2: d.ellipse((60,20,1060,470),outline=k,width=W); [d.rectangle((160+j*84,560-h,226+j*84,560),outline=k,width=11) for j,h in enumerate((90,160,120,230,140,190,100,170,130,90))]; d.text((560,640),'5:00',font=F,fill=k,anchor='mm')
    if i==3: d.ellipse((260,60,800,600),outline=k,width=W+4); d.ellipse((880,60,1010,190),outline=k,width=W); d.ellipse((925,105,965,145),fill=k); [d.arc((260+a,60+b,460+a,200+b),200,340,fill=k,width=11) for a,b in((60,120),(210,60),(150,260),(300,220),(60,340),(260,380))]; d.text((150,120),'12:00',font=F,fill=k,anchor='mm')
    return im
TEX.update(**{'flm%d'%i:(lambda i:lambda:_pil(_flm(i)))(i) for i in range(4)}); COL.update(**{'flm%d'%i:'#FAF0D6' for i in range(4)})
def _wsg():
    im=PIMG.new('RGB',(900,700),(250,244,226)); d=ID_.Draw(im); F=lambda s:FN('kalam-latin-700.ttf',s); d.rectangle((14,14,886,686),outline=(206,48,44),width=14); d.text((450,120),'HELP WANTED',font=F(118),fill=(206,48,44),anchor='mm'); d.text((450,310),'ONE DAY OF WORK',font=F(92),fill=(60,50,80),anchor='mm'); d.text((450,430),'=',font=F(110),fill=(60,50,80),anchor='mm'); d.text((450,560),'ONE PIZZA',font=F(130),fill=(47,122,84),anchor='mm'); return im
COL.update(tvl0='#5CA8E8',tvl1='#5CA8E8',pwin='#FFD68C',recp='#F8EED4',calx='#FAF8F2',tk12='#FCF6E2',tk12b='#FCF6E2',helpx='#FAF8F0',tenx='#FAF8F0',psgn='#2F7A54',wsg='#FAF4E2',polt='#F4F6FA',beds='#4678BE',bankt='#E8DCB4',fly_='#F6F0DE',
 dgh='#F8E7BE',dgh2='#FFF4D8',dgc='#DFA24E',dgc2='#C07E34',rai='#2A2030',brk='#B4553C',brk2='#8A3E2C',rfx='#7A3A34',awr='#D8392E',aww='#F8F2E6',grn3='#2F7A54',wdx='#6A3F26',pip='#6E7684',pls='#F6D34A',pizc='#DE9A48',pizt='#D9442E',pizm='#FFE9A8',pizs='#B8302A',olv='#3A3A44',box1='#E8D3A8',box2='#D8392E',hblu='#2F5FA8',hwht='#F4F6FA',hgl='#BFE0F2',lnw='#F6F8FC',lnb='#2F6FC4',stn='#C9C4B8',stn2='#A8A294',mat1='#F4F4FA',mat2='#7FB0DC',trkb='#4678BE',tub='#FBFBFE',tubw='#BFE6F4',foam='#FFFFFF',wal1='#BFD8D0',wal2='#E8C8A0',ert='#5A4434',ert2='#3E2E26',bpk='#D8392E',bpk2='#8A2A26',gld2='#F2C23C',hs1='#F4DDA8',hs2='#B5503A',hs3='#FFE08A',hs4='#3F7F98',mic='#2A2A34',hbA='#E2453C',hbB='#F2C23C',hbC='#3F8FC8',hbD='#4FA06A',hbE='#8E5AA8',hbF='#F4F0E6',bsk='#A8703C',tyb='#22222A')
# ================================================================ things
def peel(): return [rod([(0,0,-4.6),(0,0,1.2)],.17,'wood2',.9,14),(sweep(np.array([[0,0,1.0],[0,0,1.8],[0,0,3.2],[0,0,4.0]]),[.25,1.15,1.25,.9],[.09,.10,.10,.08],26,side=(1,0,0)),'wood',None,1.),(blob((0,-.42,2.6),(1.05,.62,1.0),None,18,26),'dgh2',None,.9),(blob((.4,-.55,3.1),(.55,.45,.5),None,14,20),'dgh2',None,.6),(blob((-.45,-.5,2.1),(.5,.42,.45),None,14,20),'dgh2',None,.6)]
def bowlb(): return [lathe([(.02,0),(1.3,0),(1.4,.15),(2.5,1.5),(2.9,2.6),(3.0,2.75),(2.85,2.8),(2.4,1.6),(1.2,.35),(.02,.30)],'hbC',m=46)]
def _pz(r_=1.45,seed=1):
    r=random.Random(seed); a=np.linspace(0,TAU,49); g=[(sweep(np.array([[0,0,-.06],[0,0,.0],[0,0,.08]]),r_,m=48,cap=(.05,.05)),'pizc',None,1.),(sweep(np.stack([(r_-.06)*np.cos(a),(r_-.06)*np.sin(a),a*0+.10],1),.15*r_/1.45,.13,m=12,side=(0,0,1),cap=(0,0)),'pizc',None,.6),(sweep(np.array([[0,0,.08],[0,0,.13]]),r_*.86,m=44,cap=(.02,.02)),'pizt',None,.2),(sweep(np.array([[0,0,.12],[0,0,.17]]),r_*.80,m=44,cap=(.02,.02)),'pizm',None,.1)]
    for i in range(9): b,q=r.uniform(0,TAU),r.uniform(.15,.68)*r_; g.append((sweep(np.array([[q*C(b),q*S(b),.16],[q*C(b),q*S(b),.22]]),.20*r_/1.45,m=18,cap=(.03,.03)),'pizs',None,.35))
    for i in range(6): b,q=r.uniform(0,TAU),r.uniform(.1,.7)*r_; g.append((blob((q*C(b),q*S(b),.20),(.09,.09,.06),None,8,12),'olv',None,.2))
    return g
def pza(): return _pz()
def pzh():
    t=np.linspace(0,TAU,49); X=.082*16*np.sin(t)**3; Y=.082*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t)); L=lambda k,z0,z1:np.array([[(0,.05,z0)]*49,[(k*x,k*y,z0) for x,y in zip(X,Y)],[(k*x,k*y,z1) for x,y in zip(X,Y)],[(0,.05,z1)]*49]); g=[(L(1.,-.05,.10),'pizc',None,1.),(sweep(np.stack([X*.97,Y*.97,t*0+.10],1),.13,.12,m=12,side=(0,0,1),cap=(0,0)),'pizc',None,.6),(L(.86,.08,.15),'pizt',None,.2),(L(.79,.13,.19),'pizm',None,.1)]; r=random.Random(5)
    for x,y in((-.5,.45),(.5,.5),(0,.0),(-.25,-.45),(.3,-.35),(.72,.12),(-.75,.15)): g.append((sweep(np.array([[x,y,.18],[x,y,.24]]),.17,m=16,cap=(.03,.03)),'pizs',None,.35))
    return g+[(blob((.1,.62,.24),(.14,.10,.05),None,8,12),'olv',None,.2),(blob((-.15,.25,.24),(.09,.09,.06),None,8,12),'olv',None,.2)]
def pbox(): return [(np.array([[(x*(1+.0*z),y,z+(.10*S(x*3)+.08*C(y*4))*(z>.2)) for x,y in ((-1.7,-1.7),(0,-1.75),(1.7,-1.7),(1.76,0),(1.7,1.7),(0,1.72),(-1.7,1.7),(-1.75,0),(-1.7,-1.7))] for z in(0,.02,.40,.42)]),'box1',None,1.)][:0]+[box((3.4,3.4,.42),(0,0,.22),'box1',b=.05),box((3.0,.05,.26),(0,-1.71,.22),'box2',b=.01,ol=.3),(sweep(np.array([[0,0,.44],[0,0,.47]]),1.0,m=34,cap=(.01,.01)),'box2',None,.3),page(1.5,1.9,'tk12b','box1',0,(0,0,0),rot(R_(-90),0,0) if False else I3,th=.01) if False else (blob((1.2,-1.2,.40),(.55,.55,.12),None,10,16),'box1',None,.4)]
def pboxo(): return [box((3.4,3.4,.12),(0,0,.06),'box1',b=.03)]+[box((3.4,.12,.5),(0,s*1.7,.26),'box1',b=.03,ol=.6) for s in(-1,1)]+[box((.12,3.4,.5),(s*1.7,0,.26),'box1',b=.03,ol=.6) for s in(-1,1)]+[(np.asarray(k[0])@rot(R_(-68),0,0).T+np.array([0,1.75,.5]),*k[1:]) for k in[box((3.4,3.4,.12),(0,1.7,0),'box1',b=.03),(sweep(np.array([[0,1.7,.06],[0,1.7,.10]]),1.0,m=34,cap=(.01,.01)),'box2',None,.3)]]
def tick12(): return [page(1.05,1.30,'tk12','tk12b',.05,(0,0,0),th=.02)]
def tick12b(): return [page(1.05,1.30,'tk12b','tk12b',.05,(0,0,0),th=.02)]
def tickr(): return [box((9.4,.16,.30),(0,0,0),'steel',b=.04)]+[page(.72,.94,'tkn%d'%(i+1),'tk12b',.06,(-4.3+i*.86,-.10,-.52),th=.02) for i in range(11)]
def recp(): return [page(2.1,2.9,'recp','recp',.04,(0,0,0),th=.03)]
def cardh(): return [page(2.4,1.5,'helpx','helpx',0,(0,0,0),th=.05),rod([(0,.06,-.7),(0,.06,-2.0)],.05,'wood',.4)]
def card10(): return [page(2.4,1.5,'tenx','tenx',0,(0,0,0),th=.05),rod([(0,.06,-.7),(0,.06,-2.0)],.05,'wood',.4)]
def phoneb(): return [box((1.5,1.2,.7),(0,0,.35),'red',b=.16),rod([(-.9,0,1.0),(-.5,0,1.15),(.5,0,1.15),(.9,0,1.0)],.17,'red',.8,12),(blob((-.9,0,.88),(.26,.26,.22),None,12,18),'red',None,.7),(blob((.9,0,.88),(.26,.26,.22),None,12,18),'red',None,.7),(sweep(np.array([[0,-.50,.62],[0,-.62,.60]]),.36,m=24,cap=(.02,.02)),'white',None,.4)]
def shopx():
    """20 wide, 15 deep, 15 high; its face to -y; stands on z=0; below hangs what was under the street"""
    g=[box((20,15,15),(0,0,7.5),'brk',b=.15,ol=1.4),box((20.8,15.8,1.0),(0,0,15.2),'rfx',b=.14,ol=1.2),box((20.4,15.4,1.1),(0,0,.4),'brk2',b=.1,ol=.9),page(17.,2.7,'psgn','grn3',0,(0,-7.72,11.9),th=.14)]
    g+=[box((9.6,.3,5.6),(3.8,-7.6,5.2),'aww',b=.05),page(8.9,4.9,'pwin','aww',0,(3.8,-7.80,5.2),th=.06)]+[box((.22,.2,4.9),(x,-7.92,5.2),'aww',b=.03,ol=.5) for x in(.9,3.8,6.7)]+[box((4.4,.3,8.4),(-6.0,-7.6,4.6),'aww',b=.05),box((3.6,.34,7.8),(-6.0,-7.62,4.4),'wdx',b=.04,ol=.6),page(3.2,7.2,'pwin','wdx',0,(-6.0,-7.84,4.5),th=.02)]
    n=14
    for i in range(n): x=-9.8+i*1.4; g.append((sheet(np.array([[(x+w*1.4,-7.7-3.0*u,10.2-1.7*u-.25*(u>.95)*(1-(2*w-1)**2)) for w in(0,.5,1)] for u in(0,.5,.9,1.)]),.12),('awr','aww')[i%2],None,.6))
    for x,z in((-6.2,17.0),(6.6,16.6)): g.append(box((1.6,1.6,3.),(x,3.,z),'brk2',b=.08))
    r=random.Random(3)
    for i in range(26): x,y=r.uniform(-9.6,9.6),r.uniform(-7,7); s=r.uniform(.5,1.3); g.append((blob((x,y,-.4-r.uniform(0,1.0)),(s*1.3,s*1.2,s),None,8,12),('ert','ert2')[i%2],None,.7))
    for x,y,l,k in((-5,-4,4.6,'pip'),(-1,2,6.2,'pip'),(4,-3,3.8,'pip'),(7,3,5.4,'pip')): g.append(rod([(x,y,0),(x,y,-l*.7),(x+.9,y,-l),(x+1.6,y,-l-.2)],.34,k,.8,12))
    for x,y,l in((-7,2,7.),(1.5,-5,6.),(8.4,-1,7.4)): g.append(rod([(x,y,0),(x+.4,y,-l*.4),(x-.3,y,-l*.8),(x+.2,y,-l)],.10,'black',.5,8))
    return g
def doormat(): return [(sheet(np.array([[(x,-.3*S(u*2.6),-4.2*u) for x in(-1.6,0,1.6)] for u in np.linspace(0,1,9)]),.16),'sokg' if 'sokg' in COL else 'green',None,.9)]
def heli():
    """nose to +x, 17 long"""
    g=[(blob((0,0,0),(4.6,2.5,2.6),None,26,38),'hblu',None,1.2),(blob((1.9,0,.45),(2.95,2.25,1.95),None,22,32),'hgl',None,.9),(sweep(np.array([[-3.2,0,.6],[-7.,0,1.1],[-11.2,0,1.5]]),[1.25,.62,.36],m=20,side=(0,1,0)),'hwht',None,1.),(sheet(np.array([[(-10.2-1.7*u-w*1.4,0,1.4+3.2*u) for w in(0,1)] for u in(0,1)]),.22),'hblu',None,.9),rod([(0,0,2.4),(0,0,3.5)],.30,'steel',.8,12)]
    for s in(-1,1): g+=[rod([(3.6,s*2.1,-2.9),(4.2,s*2.1,-3.35),(3.4,s*2.1,-3.5),(-3.6,s*2.1,-3.5)],.17,'steel',.7),rod([(1.6,s*1.6,-1.9),(1.6,s*2.1,-3.5)],.12,'steel',.5),rod([(-1.8,s*1.6,-1.9),(-1.8,s*2.1,-3.5)],.12,'steel',.5)]
    return g+[page(3.0,.9,'polt','hwht',0,(-2.0,-2.42,-.5),th=.05)]
def rotor(): return [box((15.,.62,.10),(0,0,0),'black',b=.04),box((.62,15.,.10),(0,0,0),'black',b=.04),(blob((0,0,0),(.55,.55,.35),None,12,18),'steel',None,.7)]
def linr():
    g=[(sweep(np.array([[-24,0,1.6],[-19,0,.8],[-12,0,0],[0,0,0],[14,0,0],[19.5,0,-.2],[23,0,-.6]]),[.5,1.9,3.0,3.1,3.1,2.4,.5],m=34,side=(0,1,0)),'lnw',None,1.3),(sheet(np.array([[(-17-3.4*u-w*(4.4-2.*u),0,2.2+7.4*u) for w in(0,1)] for u in(0,1)]),.45),'lnb',None,1.)]
    for s in(-1,1): g+=[(sheet(np.array([[(3.-9.*u-w*(6.6-4.2*u),s*(2.6+17.*u),-1.0+1.5*u) for w in(0,.5,1)] for u in(0,.5,1)]),.5),'lnw',None,1.),(sheet(np.array([[(-19.4-2.6*u-w*(2.8-1.2*u),s*(1.2+6.*u),1.9+.4*u) for w in(0,1)] for u in(0,1)]),.3),'lnw',None,.9),(sweep(np.array([[1.8,s*8.4,-2.4],[-2.6,s*8.4,-2.3]]),1.15,m=22,side=(0,1,0),cap=(.3,.2)),'lnb',None,.9)]+[box((.75,.14,1.05),(x,s*3.02,.75),'hs4',b=.1,ol=.5) for x in np.arange(-14.5,15,2.1)]
    return g+[(blob((20.6,0,.9),(1.5,1.35,.6),None,14,22),'hs4',None,.6)]
def plwin(): 
    g=[box((3.4,.5,12.),(-5.2,0,0),'lnw',b=.1),box((3.4,.5,12.),(5.2,0,0),'lnw',b=.1),box((7.2,.5,3.2),(0,0,4.6),'lnw',b=.1),box((7.2,.5,3.2),(0,0,-4.6),'lnw',b=.1),box((7.6,.3,.5),(0,-.2,3.05),'lnb',b=.12,ol=.7),box((7.6,.3,.5),(0,-.2,-3.05),'lnb',b=.12,ol=.7),box((.5,.3,6.4),(-3.6,-.2,0),'lnb',b=.12,ol=.7),box((.5,.3,6.4),(3.6,-.2,0),'lnb',b=.12,ol=.7),box((13.,.3,12.),(0,5.,0),'wal2',b=.1,ol=0.),box((3.4,.8,5.4),(-1.8,3.6,-.6),'hs4',b=.4,ol=.7),box((3.4,.8,5.4),(2.4,3.6,-.6),'hs4',b=.4,ol=.7)]; return g
def megap(): return [(sweep(np.array([[0,.2,0],[0,-.4,0],[0,-1.3,.0],[0,-1.55,0]]),[.18,.24,.62,.72],m=26,side=(1,0,0)),'hwht',None,.9),(sweep(np.array([[0,-1.50,0],[0,-1.56,0]]),.60,m=26,side=(1,0,0),cap=(.02,.02)),'black',None,.2),rod([(0,-.1,-.1),(0,-.05,-.75)],.10,'red',.6)]
def micp(): return [rod([(-9,0,0),(0,0,0)],.09,'steel',.5),(blob((.4,0,0),(.75,.52,.52),None,16,24),'mic',None,.9),box((.5,.9,.6),(-.6,0,0),'red',b=.08)]
def polcar():
    g=[loaf([(-5.6,1.2),(-5.6,3.4),(-4.4,3.7),(-3.2,5.6),(1.6,5.6),(3.2,3.8),(5.6,3.4),(5.8,1.2)],2.35,'hwht',.30,1.2),box((4.4,4.8,1.2),(-.6,0,2.4),'hblu',b=.08,ol=.5)]; g+=[(np.asarray(k[0])+[x,s*2.2,1.05],*k[1:]) for x in(-3.6,3.6) for s in(-1,1) for k in tyre2(1.05,.6)]
    return g+[(sheet(np.array([[(1.72+1.45*u,y,5.35-1.45*u) for y in(-1.9,0,1.9)] for u in(0,1)]),.08),'hgl',None,.6),box((1.0,2.8,.5),(-.8,0,5.9),'black',b=.08),(blob((-.8,-.9,6.2),(.42,.42,.36),None,12,18),'red',None,.6),(blob((-.8,.9,6.2),(.42,.42,.36),None,12,18),'lnb',None,.6),page(2.4,.7,'polt','hwht',0,(-.6,-2.46,2.5),th=.04)]
def statu():
    g=[box((4.6,4.6,4.6),(0,0,2.3),'stn2',b=.15),box((5.2,5.2,.6),(0,0,4.7),'stn2',b=.1),(sweep(np.array([[0,0,5.],[0,0,8.],[0,0,10.4],[0,0,11.6]]),[1.5,1.3,1.35,.7],[1.2,1.05,1.0,.6],24),'stn',None,1.1),(blob((0,-.1,13.0),(1.15,1.15,1.25),None,20,28),'stn',None,1.1),(blob((0,-1.1,12.9),(.2,.25,.3),None,10,14),'stn',None,.5),rod([(1.2,0,11.0),(2.5,-.5,12.2),(3.6,-.8,14.6)],.42,'stn',1.,14),rod([(-1.2,0,11.),(-2.0,-.6,9.4),(-1.0,-1.3,9.2)],.42,'stn',1.,14)]
    return g+[(blob((s*.42,-1.05,13.2),(.16,.10,.12),None,8,12),'stn2',None,.2) for s in(-1,1)]+[(blob((0,-1.15,12.55),(.62,.16,.17),None,10,16),'stn2',None,.4)]
def warch(): 
    a=np.linspace(0,PI,25); g=[(sweep(np.stack([4.4*np.cos(a),a*0,6.+5.*np.sin(a)],1),.42,m=16,side=(0,1,0)),'white',None,1.)]+[rod([(s*4.4,0,0),(s*4.4,0,6.2)],.42,'white',1.,16) for s in(-1,1)]; r=random.Random(2)
    for i in range(46): b=PI*i/45; q=r.uniform(.3,.52); g.append((blob((4.4*C(b)+r.uniform(-.3,.3),-.3+r.uniform(-.2,.2),6.+5.*S(b)+r.uniform(-.3,.3)),(q,q,q),None,10,14),('hbA','pink','white','xy')[i%4] if 'xy' in COL else ('hbA','pink','white','gold')[i%4],None,.4))
    return g
def npkp():
    a=np.linspace(0,TAU,33); G_=np.array([[(r*C(x)*(1+.05*C(8*x)),r*S(x)*(1+.05*C(8*x)),z) for x in a] for r,z in((2.5,4.2),(2.35,4.7),(1.8,5.25),(1.0,5.6),(.02,5.7))]); g=[(G_,'aww',None,1.)]+[(sheet(np.array([[(r*C(x+d),r*S(x+d),z+.05) for d in(-.19,0,.19)] for r,z in((2.52,4.2),(2.38,4.72),(1.82,5.28),(1.0,5.64),(.1,5.74))]),.05),'awr',None,.0) for x in np.arange(8)*TAU/8]
    g+=[rod([(2.4*C(x),2.4*S(x),4.25),(1.2*C(x),1.2*S(x),.5)],.03,'white',.3,6) for x in np.arange(4)*TAU/4+PI/4]; return g+[box((2.6,2.6,.36),(0,0,.2),'box1',b=.04),(sweep(np.array([[0,0,.38],[0,0,.41]]),.8,m=26,cap=(.01,.01)),'box2',None,.2)]
def hab(i):
    c1,c2=(('hbA','hbF'),('hbB','hbC'),('hbC','hbF'),('hbD','hbB'),('hbE','hbF'),('hbA','hbB'))[i]; m=16; a=np.linspace(0,TAU,m*4+1); P=((.9,5.4),(2.2,7.),(4.6,10.),(6.,13.6),(5.6,16.8),(3.6,19.),(.02,20.)); s=spl([(r,0,z) for r,z in P],19); g=[]
    g.append((np.array([[(p[0]*C(x),p[0]*S(x),p[2]) for x in a] for p in s]),c1,None,1.2))
    for k in range(0,m,2): b=np.linspace(k*TAU/m,(k+1)*TAU/m,5); g.append((np.array([[(p[0]*1.006*C(x),p[0]*1.006*S(x),p[2]) for x in b] for p in s]),c2,None,.0))
    return g+[box((2.2,2.2,1.9),(0,0,1.),'bsk',b=.12)]+[rod([(x*1.,y*1.,1.9),(x*.8,y*.8,5.6)],.05,'black',.3,6) for x in(-1,1) for y in(-1,1)]
def gmedal(): return [(sweep(np.array([[0,-.05,0],[0,.05,0]]),.46,m=30,side=(1,0,0),cap=(.03,.03)),'gld2',None,.9),rod([(-.3,0,1.3),(0,0,.42),(.3,0,1.3)],.09,'hbA',.5)]
def forkb(): return [rod([(0,0,-1.5),(0,0,.4)],.075,'steel',.6),(sweep(np.array([[0,0,.3],[0,0,.7],[0,0,.95]]),[.08,.26,.28],[.05,.06,.05],16,side=(1,0,0)),'steel',None,.7)]+[rod([(x,0,.9),(x,-.04,1.7)],.045,'steel',.4,8) for x in(-.22,-.075,.075,.22)]
def mtruck():
    g=[loaf([(3.2,1.3),(3.2,6.6),(3.6,7.1),(5.8,7.1),(6.8,5.2),(8.6,4.8),(8.9,4.3),(8.9,1.3)],2.35,'trkb',.28,1.2),box((13.0,5.6,.8),(-3.6,0,2.2),'trkb',b=.08),page(11.4,1.5,'beds','trkb',0,(-3.6,-2.86,3.1),th=.06)]
    for x in(6.2,-3.6,-6.4): g+=[(np.asarray(k[0])+[x,s*2.2,1.12],*k[1:]) for s in(-1,1) for k in tyre2(1.12,.75)]
    for i in range(5): g+=[(bx3((-3.6+.25*S(i*2),.1*C(i*3),3.4+i*1.0),(11.6,5.4,.94),.34),'mat1',None,1.),(bx3((-3.6+.25*S(i*2),.1*C(i*3),3.4+i*1.0),(11.66,5.46,.24),.10),'mat2',None,.2)]
    return g+[(sheet(np.array([[(5.95+.82*u,y,6.7-1.35*u) for y in(-1.85,0,1.85)] for u in(0,1)]),.06),'hgl',None,.6),(blob((8.85,-1.6,3.0),(.14,.42,.42),None,14,20),'lit',None,.7),(blob((8.85,1.6,3.0),(.14,.42,.42),None,14,20),'lit',None,.7)]
def holex():
    r=random.Random(5); a=np.linspace(0,TAU,37); rr=[1+.10*S(5*x)+.05*S(11*x) for x in a]; g=[(np.array([[(0,0,.06)]*37,[(12.2*q*C(x),9.4*q*S(x),.06) for x,q in zip(a,rr)],[(12.6*q*C(x),9.8*q*S(x),.03) for x,q in zip(a,rr)]]),'ert2',None,.8),(np.array([[(0,0,.09)]*37,[(9.8*q*C(x),7.2*q*S(x),.09) for x,q in zip(a,rr)]]),'tyb',None,0.)]
    for i in range(34): b=r.uniform(0,TAU); s=r.uniform(.5,1.4); g.append((blob((12.4*C(b)+r.uniform(-.8,.8),9.6*S(b)+r.uniform(-.8,.8),.2),(s,s*.9,s*.6),None,8,12),('ert','brk','stn2')[i%3],None,.7))
    return g+[rod([(-4,2,0),(-4,2,2.2),(-3,2,2.8)],.36,'pip',.8,12),rod([(3,-1,0),(3,-1,3.0)],.34,'pip',.8,12),rod([(6,3,0),(6.2,3,1.4),(7,3,1.8)],.10,'black',.5,8)]
def bathh():
    """the house next door, its wall to -x is gone: upstairs a bathroom, below a kitchen"""
    g=[box((14,15,.6),(0,0,.3),'stn2',b=.06),box((14,15,.6),(0,0,9.2),'stn2',b=.06),box((14.6,15.6,1.),(0,0,18.6),'rfx',b=.1),box((.6,15,18),(6.9,0,9),'wal1',b=.05),box((14,.6,18),(0,7.3,9),'wal1',b=.05),box((14,.6,18),(0,-7.3,9),'wal2',b=.05,ol=.8)]
    r=random.Random(2); g+=[(blob((-7.0,-7.2+i*.62,(9.2,.4,18.2)[i%3]+r.uniform(-.2,.2)),(.55,.5,.45),None,8,12),'brk',None,.6) for i in range(24)]
    g+=[(bx3((-2.0,0,11.0),(4.2,7.6,2.4),.7),'tub',None,1.1),(bx3((-2.0,0,12.0),(3.5,6.9,.6),.25),'tubw',None,.4)]+[(blob((-2.0+r.uniform(-1.3,1.3),r.uniform(-2.9,2.9),12.4),(q,q,q*.8),None,12,16),'foam',None,.5) for q in [r.uniform(.35,.75) for _ in range(20)]]+[rod([(-2,3.9,12.4),(-2,3.9,14.2),(-2,3.2,14.4)],.13,'steel',.6),(blob((-1.6,-3.2,12.8),(.42,.5,.40),None,14,20),'yellow',None,.7),box((3.,2.2,3.4),(3.6,3.5,2.2),'hbF',b=.1),box((4.4,2.6,.3),(-1.4,-2.6,4.0),'wood',b=.05)]
    return g
def tvk(i=0): return [box((5.4,.9,3.6),(0,.4,2.2),'black',b=.12),page(4.9,3.0,'tvl%d'%i,'black',0,(0,-.08,2.25),th=.02),box((2.0,1.2,.3),(0,.4,.2),'black',b=.05),box((.5,.9,.6),(0,.4,.5),'black',b=.05,ol=.4)]
def bpack(k=0.): return [(sweep(np.array([[0,0,.0],[0,0,.7],[0,0,1.9],[0,0,2.7],[0,0,3.1]]),[1.05,1.25,1.25,1.05,.55],[.75,.95,.95,.8,.45],26),'bpk',None,1.1),(blob((0,-.95,1.0),(.85,.35,.70),None,16,22),'bpk2',None,.9),rod([(-.4,0,3.0),(0,0,3.5),(.4,0,3.0)],.10,'bpk2',.6),box((1.5,.08,.10),(0,-.98,1.95),'gold',b=.02,ol=.3)]
def calm(): return [page(2.4,2.85,'calx','white',.03,(0,0,0),th=.05),rod([(-.5,.05,1.4),(0,.05,1.9),(.5,.05,1.4)],.03,'black',.3)]
def cndl(): return [rod([(0,0,0),(0,0,1.0)],.10,'candy',.6,12),rod([(0,0,1.0),(0,0,1.15)],.02,'black',.2,6)]
def keysx(): 
    a=np.linspace(0,TAU,25); return [(sweep(np.stack([.30*np.cos(a),a*0,.30*np.sin(a)+.9],1),.035,m=8,side=(0,1,0),cap=(0,0)),'steel',None,.4)]+[x for s,t_ in((-1,.35),(1,-.3)) for x in(rod([(0,0,.6),(s*.25,0,-.3)],.055,'gold',.5,8),(blob((s*.02,0,.62),(.17,.05,.17),None,12,16),'gold',None,.5),box((.16,.05,.10),(s*.30,0,-.12),'gold',b=.02,ol=.3))]+[box((.8,.10,.36),(.1,-.05,-.55),'trkb',b=.05)]
def wsign(): return [page(4.4,3.4,'wsg','white',0,(0,0,0),th=.06)]
def housex():
    """their house, seen from outside, with one lit window; 18 wide, face to -y"""
    sh=lambda P,h=.5: sheet(np.array(P,float),h); fr=lambda y,z,a=-10.,b=10.:[(a+(b-a)*k/6,y,z) for k in range(7)]
    g=[box((18,13,13),(0,0,6.5),'hs1',b=.12,ol=1.3)]+[(sh([[(s*8.8,-6.4+12.8*k/6,12.9) for k in range(7)],[(s*8.8,(-6.4+12.8*k/6)*.04,18.7) for k in range(7)]],.3),'hs1',None,.9) for s in(-1,1)]
    g+=[(sh([fr(s*8.0,12.1),fr(s*5.2,14.6),fr(s*2.6,17.0),fr(s*.02,19.3)],.6),'hs2',None,1.3) for s in(-1,1)]+[box((20.2,.7,.5),(0,-8.0,12.0),'aww',b=.08),box((2.2,2.2,4.6),(5.6,2.4,19.4),'brk',b=.08),box((2.7,2.7,.6),(5.6,2.4,21.8),'aww',b=.08)]
    g+=[(sh([fr(-10.8,7.7,-9.6,-1.6),fr(-6.4,9.5,-9.6,-1.6)],.45),'hs2',None,1.1),box((8.2,4.6,.8),(-5.6,-8.7,.3),'wood',b=.08)]+[rod([(x,-10.4,.6),(x,-10.4,7.6)],.24,'white',.9) for x in(-9.2,-5.6,-2.0)]
    g+=[box((3.4,.3,6.6),(-5.6,-6.6,3.9),'red',b=.06),box((1.8,.34,1.5),(-5.6,-6.66,5.6),'hs3',b=.04,ol=.5),(blob((-4.3,-6.85,3.8),(.2,.2,.2),None,8,12),'gold',None,.4),box((7.2,.3,5.4),(3.2,-6.6,5.6),'aww',b=.05),box((6.6,.34,4.8),(3.2,-6.62,5.6),'hs3',b=.03,ol=.5),box((7.4,1.1,.8),(3.2,-7.1,2.5),'hs4',b=.08)]+[(blob((.4+i*.8,-7.2,3.1),(.42,.42,.40),None,10,14),('red','gold','white')[i%3],None,.5) for i in range(8)]
    for x in(-4.8,4.8): g+=[box((3.4,.3,3.2),(x,-6.6,10.6),'aww',b=.05),box((2.9,.34,2.7),(x,-6.62,10.6),'hs3',b=.03,ol=.5),box((.14,.36,2.7),(x,-6.66,10.6),'aww',b=.02,ol=0.),box((2.9,.36,.14),(x,-6.66,10.6),'aww',b=.02,ol=0.)]+[box((1.1,.24,3.3),(x+s*2.35,-6.62,10.6),'hs4',b=.05) for s in(-1,1)]
    r=random.Random(4); g+=[(blob((r.uniform(-8.6,8.6),r.uniform(-6,6),-.4-r.uniform(0,1.1)),(1.3*q,1.2*q,q),None,8,12),('ert','ert2')[i%2],None,.7) for i,q in enumerate([r.uniform(.5,1.2) for _ in range(22)])]+[rod([(x,y,0),(x,y,-l*.7),(x+.9,y,-l)],.30,'pip',.7,12) for x,y,l in((-5,-3,4.),(2,2,5.4),(6,-2,3.6))]; return g
def kdoor():
    """the kitchen door, 4.8 wide and 10 high, with a round window; looks to -x; hinge side does not matter: it only breathes"""
    a=np.linspace(0,TAU,33); return [(sweep(np.array([[0,-2.3,5.],[0,0,5.],[0,2.3,5.]]),[.42,.62,.42],[4.9,4.95,4.9],24,side=(1,0,0),cap=(.05,.05),ex=5.),'grn3',None,1.1),(sweep(np.stack([a*0-.55,1.0*np.cos(a),1.0*np.sin(a)+7.4],1),.16,m=12,side=(1,0,0),cap=(0,0)),'gold',None,.7),(sweep(np.array([[-.50,0,7.4],[-.58,0,7.4]]),.92,m=30,side=(0,1,0),cap=(.02,.02)),'dgh',None,.3),box((.12,3.4,1.2),(-.52,0,2.0),'gold',b=.03,ol=.5)]
def tvst(): return [box((6.0,2.2,2.6),(0,0,1.3),'wood2',b=.08),box((2.6,.1,1.9),(-1.45,-1.1,1.3),'wood',b=.05,ol=.5),box((2.6,.1,1.9),(1.45,-1.1,1.3),'wood',b=.05,ol=.5)]
def rugx(): return [(sheet(np.array([[(x,y,.35*S(x*.5)*S(y*.6)) for x in np.linspace(-5,5,17)] for y in np.linspace(-3.2,3.2,9)]),.16),'awr',None,1.),(sheet(np.array([[(x,y,.09+.35*S(x*.5)*S(y*.6)) for x in np.linspace(-4.2,4.2,17)] for y in np.linspace(-2.5,2.5,9)]),.05),'aww',None,.3),(sheet(np.array([[(x,y,.13+.35*S(x*.5)*S(y*.6)) for x in np.linspace(-3.4,3.4,17)] for y in np.linspace(-1.8,1.8,9)]),.05),'awr',None,.2)]
def ovdoor(): return [(sweep(np.array([[0,-.16,0],[0,.16,0]]),[2.1,2.1],[2.5,2.5],36,side=(1,0,0),cap=(.05,.05)),'iron',None,1.),rod([(-1.0,-.3,.3),(-1.0,-.8,.4),(1.0,-.8,.4),(1.0,-.3,.3)],.13,'gold',.7),(blob((0,-.25,-1.2),(.5,.12,.3),None,12,18),'gold',None,.5)]
def ovhand(): return [rod([(-1.0,.4,0),(-1.0,-.1,.1),(1.0,-.1,.1),(1.0,.4,0)],.13,'gold',.7)]
def ropec(): return [rod([(0,0,0),(0,0,-9.)],.16,'ropek',.7,10)]
def flmap(i):
    """drawn with a finger in the flour"""
    return [page(7.0,4.4,'flm%d'%i,'dgh2',0,(0,0,0),th=.06)]
def bagsh(): return [(sweep(np.array([[0,0,0],[0,0,1.6],[0,0,2.2]]),[.9,1.05,.95],[.5,.6,.5],22,ex=4.),'kraft',None,1.),rod([(-.4,0,2.1),(-.3,0,3.0),(.3,0,3.0),(.4,0,2.1)],.06,'kraft',.5),(blob((.4,-.1,2.4),(.32,.3,.32),None,12,18),'hbA',None,.6),(blob((-.3,0,2.5),(.3,.3,.4),None,12,18),'crg' if 'crg' in COL else 'green',None,.6)]
def napk(): return [(sheet(np.array([[(x*(1-.75*u),-.05-.16*(1-x*x*.4)*u,-1.5*u) for x in np.linspace(-1.,1.,7)] for u in np.linspace(0,1,6)]),.05),'aww',None,.9)]
def goalx(): 
    g=[rod([(-9,0,0),(-9,0,8.6)],.24,'white',.9,14),rod([(9,0,0),(9,0,8.6)],.24,'white',.9,14),rod([(-9,0,8.6),(9,0,8.6)],.24,'white',.9,14)]; g+=[rod([(x,0,8.5),(x,4.5,6.),(x,5.,0)],.03,'white',.2,6) for x in np.arange(-9,9.1,1.2)]+[rod([(-9,4.5*min(1,k/3),8.5-2.5*min(1,k/3)-max(0,k-3)*1.5),(9,4.5*min(1,k/3),8.5-2.5*min(1,k/3)-max(0,k-3)*1.5)],.03,'white',.2,6) for k in range(7)]; return g
def moneyx(): return [box((1.1,.03,.6),(0,0,0),'xw' if 'xw' in COL else 'green',b=.01,ol=.6),box((.34,.05,.34),(0,0,0),'bankt',b=.08,ol=.2)]
BUILD.update(peel=peel,bowlb=bowlb,pza=pza,pzh=pzh,pbox=pbox,pboxo=pboxo,tick12=tick12,tick12b=tick12b,tickr=tickr,recp=recp,cardh=cardh,card10=card10,phoneb=phoneb,shopx=shopx,doormat=doormat,heli=heli,rotor=rotor,linr=linr,plwin=plwin,megap=megap,micp=micp,polcar=polcar,statu=statu,warch=warch,npkp=npkp,gmedal=gmedal,forkb=forkb,mtruck=mtruck,holex=holex,bathh=bathh,tvk0=lambda:tvk(0),tvk1=lambda:tvk(1),bpack=bpack,calm=calm,cndl=cndl,keysx=keysx,wsign=wsign,housex=housex,ovdoor=ovdoor,ovhand=ovhand,ropec=ropec,bagsh=bagsh,**{'flmap%d'%i:(lambda i:lambda:flmap(i))(i) for i in range(4)},kdoor=kdoor,tvst=tvst,rugx=rugx,napk=napk,goalx=goalx,moneyx=moneyx,**{'hab%d'%i:(lambda i:lambda:hab(i))(i) for i in range(6)})
X_,Z_=(1,0,0),(0,0,1)
G('peel',p=(0,.15,-1.6),n=(0,-1,0),th=Z_,z=-.33); G('peel','other',p=(0,.15,-3.4),n=(0,-1,0),th=Z_,z=-.33); G('pbox',p=(-1.7,0,.2),n=X_,th=Z_,z=-.45); G('pbox','other',p=(1.7,0,.2),n=(-1,0,0),th=Z_,z=-.45)
for n in('tick12','tick12b','recp'): G(n,p=(.0,.05,-.5 if n!='recp' else -1.2),n=(0,-1,0),th=(-1,0,0),z=-.52,d=.02)
G('recp','other',p=(.9,.05,-.6),n=(-1,0,0),th=(0,-1,0),z=-.52); G('megap',p=(0,-.05,-.45),n=(0,-1,0),th=Z_,z=-.33); G('forkb',p=(0,.075,-.9),n=(0,-1,0),th=Z_,z=-.33); G('ovhand',p=(0,-.23,.1),n=(0,1,0),th=X_,z=-.33); G('bagsh',p=(0,.05,3.0),n=(0,-1,0),th=X_,z=-.33); G('micp',p=(-6.,.09,0),n=(0,-1,0),th=X_,z=-.33); G('keysx',p=(0,.05,.9),n=(0,-1,0),th=Z_,z=-.5); G('cndl',p=(0,.1,.3),n=(0,-1,0),th=Z_,z=-.33); G('cardh',p=(0,.11,-1.7),n=(0,-1,0),th=Z_,z=-.33); G('card10',p=(0,.11,-1.7),n=(0,-1,0),th=Z_,z=-.33); G('gmedal',p=(0,.05,.9),n=(0,-1,0),th=Z_,z=-.33)
# ================================================================ alive
def _lump(s,t,seed=1,amp=.07,n=26,m=40,flat_=.9):
    th=np.linspace(.001,PI-.001,n)[:,None]; a=(np.arange(m)/m*TAU-PI)[None,:]; x,y,z=np.sin(th)*np.cos(a),np.sin(th)*np.sin(a),-np.cos(th)*np.ones_like(a); k=1+amp*(np.sin(3.1*x+t*1.1+seed)+np.sin(4.3*y-t*.9+seed*2)+np.sin(3.7*z+t*.7+seed*3))+.5*amp*np.sin(7*x+5*y+seed); return np.stack([x*k,y*k,z*k*flat_],-1)*s
def dough_(at,s=1.,z=0.,eyes=0.,crust=0.,seed=1,look=None,bulge=7,amp=.06,flat_=.9,key='dgh',M0=None,lid=0.,mouth=0.):
    """at: point or f(q); s: size or f(q); eyes: two raisins (0..1); it breathes"""
    def f(T,sh,u,q,t):
        v=lambda a:a(q) if callable(a) else a; x,y=v(at)[:2]; k=v(s); zz=v(z); 
        if k<=.01: return
        g=[(_lump(1.,t,seed,amp,flat_=flat_),'dgh',None,1.1)]; r=random.Random(seed)
        for i in range(bulge): a,b=r.uniform(0,TAU),r.uniform(-.5,1.1); d=.72+.05*S(t*1.3+i); q_=r.uniform(.34,.52)*(1+.06*S(t*1.7+i*2)); g.append((_lump(q_,t+i,seed+i,.05,14,22)+np.array([d*C(b)*C(a),d*C(b)*S(a),d*S(b)*flat_]),'dgh',None,.8))
        for i in range(10): a,b=r.uniform(0,TAU),r.uniform(-.2,1.3); g.append((blob((1.02*C(b)*C(a),1.02*C(b)*S(a),1.02*S(b)*flat_),(.10,.10,.08),None,8,12),'dgh2',None,.2))
        c=v(crust)
        if c>0:
            for i in range(30): a,b=r.uniform(0,TAU),r.uniform(-.7,1.4); q_=r.uniform(.14,.30)*c; g.append((blob((1.0*C(b)*C(a),1.0*C(b)*S(a),1.0*S(b)*flat_),(q_,q_,q_*.8),Rm(a,b),10,16),('dgc','dgc','dgc2')[i%3],None,.25))
        e=v(eyes)
        if e>0:
            d=np.array([0,-1.,0.]); 
            if look is not None: p=animals._tgt(T,sh,look)-np.array([x,y,zz]); d=p/np.linalg.norm(p); d[1]=min(d[1],-.35); d/=np.linalg.norm(d)
            sd=np.cross(d,[0,0,1.]); sd/=np.linalg.norm(sd); up=np.cross(sd,d); bl=1. if (t*.33+.2)%1<.04 else v(lid)
            for q_ in(-1,1): c0=(d*1.03+sd*.24*q_+up*.26); g+=[(blob(c0,(.15,.15,.19*(1-.86*bl)),None,14,20),'rai',None,.3)]+([(blob(c0+d*.10+up*.08+sd*.04,(.05,.05,.05),None,8,10),'white',None,0.)] if bl<.5 else [])
            m_=v(mouth); m_>0 and g.append((blob(d*1.02-up*.12,(.20,.16,.06+.20*m_),None,14,20),'mou',None,.4))
        live(T,key,g,Matrix.Translation((x,y,zz)),k)
    return f
class Shop:
    """the flying restaurant. path as with Flier; yaw, tilt (about y) and roll (about x): numbers or f(q,t). dough: size of the balloon in shop units (17 = normal)"""
    afloat=1
    def __init__(s,path,k=1.,yaw=0.,tilt=None,roll=None,R=17.,crust=0.,mat=1,sway=.05,key='sx',leak=0.,shake=0.):
        s.path,s.k,s.yaw,s.tilt,s.roll,s.R,s.crust,s.mt,s.sw,s.key,s.leak,s.sk=path,k,yaw,tilt,roll,R,crust,mat,sway,key,leak,shake
    def at(s,q):
        if callable(s.path): return np.array(s.path(q),float)
        P=[np.array(p,float) for p in s.path]
        if len(P)==1: return P[0]
        if len(P)==2: return P[0]+(P[1]-P[0])*q
        L=spl([tuple(p) for p in P],41); x=max(0,min(1,q))*40; i=min(39,int(x)); return np.array(L[i])+(np.array(L[i+1])-np.array(L[i]))*(x-i)
    def mat(s,q,t=0.):
        v=lambda a:0. if a is None else a(q,t) if callable(a) else a; p=s.at(q); r=(s.R(q) if callable(s.R) else s.R)*s.k; H=15.5*s.k; piv=Matrix.Translation((0,0,H+r*.8)); return Matrix.Translation((p[0]+s.sk*.2*S(t*37),p[1],p[2]+.5*s.k*S(t*.9)))@piv@Matrix.Rotation(v(s.yaw),4,'Z')@Matrix.Rotation(v(s.tilt)+s.sw*S(t*.8),4,'Y')@Matrix.Rotation(v(s.roll)+s.sw*.7*S(t*.63+1),4,'X')@piv.inverted()
    def on(s,x,y,z): return (s,(x*s.k,y*s.k,z*s.k))
    def fx(s,T,sh,u,q,t):
        M=s.mat(q,t); T.P.t.put('shopx',M,s.k); s.mt and T.P.t.put('doormat',M@Matrix.Translation((-6.*s.k,-8.0*s.k,.6*s.k)),s.k); r=(s.R(q) if callable(s.R) else s.R)*s.k; r>.6 and dough_((0,0),1.,0.,0.,s.crust(q) if callable(s.crust) else s.crust,3,None,9,.05,.94,'dgh_'+s.key)(_T2(T,M@Matrix.Translation((0,0,(14.6*s.k+r*.80)))@Matrix.Diagonal((r,r,r,1))),sh,u,q,t)
        if r<9*s.k: return
        g=[(sweep(np.array(spl([(a*9.4,b*6.9,15.6),(a*10.6,b*8.0,17.5),(a*8.2,b*6.,22.)],9)),np.linspace(1.5,2.6,9),m=16),'dgh',None,.9) for a in(-1,1) for b in(-1,1)]; live(T,'dghl_'+s.key,g,M,s.k)
class _T2:
    """a stage whose live things are drawn relative to a matrix"""
    def __init__(s,T,M): s._T=T; s._M=M; s.P=T.P; s.C=T.C
    def __getattr__(s,n): return getattr(s._T,n)
_live0=live
def live(T,key,g,M,s=1.):
    if isinstance(T,_T2): return _live0(T._T,key,g,T._M@M,s)
    return _live0(T,key,g,M,s)
def heli_(path,k=1.,yaw=0.,tilt=0.,spin=7.):
    """a police helicopter; path: point, list or f(q)"""
    F=Shop(path,1.,yaw) 
    def f(T,sh,u,q,t):
        v=lambda a:a(q) if callable(a) else a; p=F.at(q); M=Matrix.Translation((p[0],p[1],p[2]+.25*S(t*2.1)))@Matrix.Rotation(v(yaw),4,'Z')@Matrix.Rotation(v(tilt)+.03*S(t*1.7),4,'Y'); T.P.t.put('heli',M,k); T.P.t.put('rotor',M@Matrix.Translation((0,0,3.6*k))@Matrix.Rotation(t*v(spin)*TAU*.61,4,'Z'),k); T.P.t.put('rotor',M@Matrix.Translation((-11.4*k,-.4*k,3.*k))@Matrix.Rotation(R_(90),4,'X')@Matrix.Rotation(t*v(spin)*5,4,'Z'),k*.22)
    return f
def cheese_(A,B,n=4,sag=2.,w=.16,s=1.):
    """strings of melted cheese between two places (points or f(q))"""
    def f(T,sh,u,q,t):
        v=lambda a:np.array(a(q) if callable(a) else a,float); a,b=v(A),v(B); g=[]
        for i in range(n): d=np.array([.5*S(i*2.3),.5*C(i*1.7),0])*s; L=[a+(b-a)*k+d*S(PI*k)-np.array([0,0,(sag+.4*S(t*2+i))*4*k*(1-k)]) for k in np.linspace(0,1,13)]; g.append((sweep(np.array(L),w*(.6+.4*np.abs(np.linspace(-1,1,13)))*s,m=8),'pizm',None,.5))
        live(T,'chz%d'%n,g,Matrix.Identity(4),1.)
    return f
def flour_(at,t0=0.,s=1.,n=16,c='#FFF6E0'):
    def f(T,sh,u,q,t):
        k=(q-t0)*(sh['t1']-sh['t0'])
        if k<0: return
        for i in range(n): a=i*2.4; m=min(1.,k*1.1); fx.puff(T,(at[0]+s*2.4*m*C(a)*(.5+.5*S(i*1.3)),at[1]+s*1.6*m*S(a),at[2]+s*(.6+1.6*m)*abs(S(i*.9))),s*(.5+1.2*m),c,.7*max(0,1-k*.45),i,t*.1+i)
    return f
def chutes_(L,v=2.2,sway=1.):
    """napkin parachutes: L=[(x,y,z,size)]"""
    def f(T,sh,u,q,t):
        for i,(x,y,z,s) in enumerate(L): T.P.t.put('npkp',Matrix.Translation((x+sway*S(t*1.2+i),y+.4*sway*C(t+i*2),z-v*u))@Matrix.Rotation(.16*S(t*1.2+i+1),4,'Y')@Matrix.Rotation(i*.7+t*.3,4,'Z'),s)
    return f
def coins_(at,n=26,s=1.,v=1.):
    r=random.Random(3); D=[(r.uniform(-7,7),r.uniform(-4,4),r.uniform(0,12),r.random()*6) for _ in range(n)]
    def f(T,sh,u,q,t):
        for x,y,z,p in D: T.P.t.put('moneyx',Matrix.Translation((at[0]+x*s+.6*S(t*2+p),at[1]+y*s,at[2]+(z*s-v*2.2*u)%(12*s)))@Matrix.Rotation(S(t*3+p),4,'X')@Matrix.Rotation(t*1.4+p,4,'Z'),s)
    return f
def shades_on(who): 
    from darkkit import shades_ as _s
    return None
def pige_(at,r=-PI/2,z=0.,s=1.25,cap=1,**k):
    """the pigeon that works here; cap=1: it wears his cap"""
    b=animals.bird_('pigeon1',at,r,z=z,s=s,**k)
    def f(T,sh,u,q,t):
        b(T,sh,u,q,t)
        if cap: M,K=T.P.t.at['pigeon1']; ps=k.get('pose','stand'); hx,hz=(.62,1.74) if ps!='fly' else (.86,.72); T.P.t.put('capx',M@Matrix.Translation((hx*K-.02,0,(hz+.24)*K)),K*.62)
    f.afloat=1; return f
def capx(): return [(blob((0,0,.05),(.62,.60,.42),None,16,24),'awr',None,.9),(blob((.55,0,-.02),(.42,.44,.07),None,12,18),'awr',None,.7),(blob((0,0,.46),(.08,.08,.06),None,8,10),'aww',None,.3)]
BUILD['capx']=capx
__all__=['dough_','Shop','heli_','cheese_','flour_','chutes_','coins_','pige_']
