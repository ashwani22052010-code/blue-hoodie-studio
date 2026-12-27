"""What if one night the lighthouse went dark? The test film of the hard bodies and the new places. Everything here is in a place nobody has seen yet."""
from people_here import *
PI_=math.pi; C_,S__=math.cos,math.sin
def P(at,rot=0,f='neutral',z=0.,**k):
    if isinstance(rot,(tuple,list)): rot=math.atan2(rot[0]-at[0],-(rot[1]-at[1]))
    return {**dict(at=at,rot=rot,f=f,z=z,b='stand',k=[]),**k}
off=lambda q,t:1. if q<.50 else .7 if .54<q<.57 else .4 if .62<q<.64 else 0.
def boat(x=0,y=0,r=0.,amp=1.25,**k): return v.afloat('trawler',x,y,r,lev=0.,amp=amp,wd=-.5,spray=1,**k)
SEAS=dict(seamod=dict(amp=1.25)); rainy=[moving.rain((-30,30,-26,30),220,26)] if 0 else []
deck=lambda b,w=(-1.5,-1.65,2.74),rot=0,f='worried',**k: {**P((0,0),rot,f),**{'in':(b,w),'rot':rot},**k}
JS=1.25
rail=dict(aL=(-.95,-1.25,4.9),aR=(.95,-1.25,4.9),kL='wrap',kR='wrap',_arms=1)
# ================================================================ a: the light
b1=boat(0,0,.35)
B('a01',('',cape(KA((-15,-1,5.2),(-11,-.4,6.4),(62,26,27),(66,27,28),25),{'salt':P((-4.4,6.6),(20,26),'neutral',look=(60,26,30),bg=1)},livefx=[v.beacon(LH,off,-.42,ph=2.95,a=.040,i=2.4)]+moored(),**NIGHT)),
 ('lighthouse went',cape(KA((62,-6,24),(64,-4,25),LH,(LH[0],LH[1],LH[2]-1),46),{},livefx=[v.beacon(LH,lambda q,t:1. if q<.38 else .75 if .44<q<.50 else .35 if .58<q<.62 else 0.,-.5,ph=2.9,a=.05,i=2.6),fx.mist((70,130,30,50),40,18,9,'#33426E',.4)],**NIGHT)),
 ('and your father',brine(KA((21,-24,6.5),(17,-21,5.2),(0,0,5.6),(0,0,6.2),30),{'sailor':deck(b1,rot=PI_/2,f='worried',look=(60,30,20))},livefx=[b1],**STORM,**SEAS)),
 ('still out',brine(K('mcu','sailor',az=-24,h=-.3,move='hand',lens=44),{'sailor':deck(b1,rot=.3,f='worried',look=(30,-40,16),look0=(8,-20,9),turn=.4,p=rail)},livefx=[b1],**STORM,**SEAS)),post=.55)
mb=v.afloat('trawler',0,18.7,0.,to=(16,21.5)); D1=dict(livefx=moored()+FLAGS+WASH+[moving.birds((10,30),9,18,17)])
B('a02',('',cape(KA((-46,-11,8.5),(-38,-9.5,13.5),(6,15,3.5),(16,17,6),21),{**quay(3,av=[(-40,-10)],n=9)},livefx=D1['livefx']+[v.afloat('trawler',-3,18.7,0.)])),
 ('The boats know',cape(KA((-2.5,-3.5,6.0),(.5,-2.2,6.0),(4,18,3.6),(9,19,3.8),30),{'boy':P((1.2,8.6),(6,19),'happy',look='sailor',p=dict(aR=(1.35,-.5,7.9),kR='open',_arms=1),loop='wave'),'sailor':{**P((0,0),0,'happy'),'in':(mb,(1.8,-2.0,2.74)),'rot':-.3,'look':'boy','p':dict(aR=(1.5,-.4,7.7),kR='open',_arms=1),'loop':'wave'}},livefx=[mb]+moored()+FLAGS)),
 ('The gulls',cape(KA((-7.5,4.0,2.5),(-6.6,4.6,2.7),(-.5,12,1.6),(.4,12,1.8),34),{},livefx=[v.gulls([(-4.2,11.4,.42,1.9),(-2.6,11.5,.42,1.2),(-1.2,11.35,.42,2.4),(.9,11.5,.42,.4),(2.6,11.4,.42,2.8)]),moving.birds((8,26),6,9,8)]+moored())),post=.3)
WK=(0,-4.35,4.05); LEN_=(0,0,7.); GF=lambda f='gentle',**k: P((-2.7,-4.7),(0,-4.35),f,**k)
FIRE=lambda s=.62,on=None: fx.fire((WK[0],WK[1],WK[2]-.05),s,5,.12,True,on)
B('a03',('',lantern(KA((4.4,-6.7,6.7),(3.6,-7.1,6.4),(-1.6,-4.6,5.3),None,18),{'grandpa':GF('gentle',look=(0,-4.35,4.6),take=[dict(th='match',hand='R',s=1.5,world=1,keys=[(0,(-1.0,-4.9,5.7),(0,60,10)),(.55,(-.35,-4.55,4.75),(0,95,0)),(1,(-1.1,-4.9,5.6),(0,60,10))])]),'boy':P((-4.6,-6.9),(0,-4.35),'amazed',look=(0,-4.35,5))},livefx=[FIRE(.70,lambda q,t:max(0.,min(1.,(q-.52)/.18))),v.lit('match',.8,lambda q,t:1. if q<.8 else 0.)],mood='lamp')),
 ('for fifty',lantern(K('mcu','grandpa',az=-50,h=-.1,move='push',lens=24,k=1.2),{'grandpa':GF('proud',look=(3,-6,6.2),k=[(.5,.4,'f:loving')])},livefx=[FIRE(.70)],mood='lamp')),post=.4)
BED=dict(livefx=[put('cover',(5.2,1.62),2.78,(0,0,90),1.24),v.cloth('cu1',(2.0,8.55,11.0),(4.0,8.55,11.0),6.2,'cream',.75,lift=.30,dirn=(0,-1,0)),v.cloth('cu2',(6.6,8.55,11.0),(8.4,8.55,11.0),6.2,'cream',.75,seed=2,lift=.30,dirn=(0,-1,0)),fx.fire((-6.2,7.2,1.0),1.15,6,.25)],glows=[((10.4,6.7,4.75),(.8,.5,.2),1.1)],clock=(18,20)); GB=lambda f='tired',**k: P((5.2,-1.7),0,f,z=1.68,lie=1,front=-1.2,**{**dict(p=dict(aL=(-.95,-.80,4.6),aR=(.95,-.80,4.6),kL='relax',kR='relax',dL=(.2,-.3,-1),dR=(-.2,-.3,-1),ht=-.45,_arms=1)),**k})
KN=dict(seat=1.15,legs='tuck',knee=.5)
B('a04',('',cottage(K('ws',(2.6,3.0,4.6),az=-30,h=1.6,move='push',lens=23),{'grandpa':GB(),'boy':P((.7,3.3),(5.2,4.4),'worried',look='grandpa',**KN)},**BED)),
 ("can't get up",cottage(KA((10.2,.2,6.6),(9.6,1.0,6.3),(3.4,4.3,4.7),(3.3,4.4,4.8),30),{'grandpa':GB('sleepy',k=[(.55,.3,'f:gentle')]),'boy':P((1.5,3.5),(5.2,4.6),'worried',look='grandpa',p=dict(aL=(-.7,-1.6,5.0),_arms=1),touch=[dict(hand='R',who='grandpa',at='hand',side=-1,on=(.2,1),t=.4)],**KN)},**BED)),
 ('And the fog',cape(KA((-30,-4,7),(-24,-3,7.6),(40,22,12),(44,22,13),24),{**quay(7,av=[(-28,-3)],n=5,walk=.9)},livefx=moored()+[fx.mist((-50,90,13,40),-1.5,34,8,'#D8BFCB',.42,2.6),fx.mist((-40,60,2,12),.5,16,4,'#D8BFCB',.30,2.2,seed=3)],**DUSK)),post=.3)
# ================================================================ b: the way up
lan=dict(hold=[('lantern','L','main',(0,0,0),.95)]); LIT=v.lit('lantern',.62,head=(0,0,.45),ember=0)
run=lambda A,B_,f='determined',**k: W(A,B_,f,'run',look0=None,**{**lan,**k})
FOG1=fx.mist((-50,60,8,22),-.5,22,5.5,'#D8BFCB',.34,2.4)
B('b01',('',cape(K('mws','boy',az=16,h=.2,move='follow',lens=26),{'boy':run((-24,1.2),(-9,.4),'panicked'),**quay(11,av=[(-24,1),(-18,1),(-12,1),(-6,0),(-1,0)],n=6,z0=(-34,10))},livefx=moored()+[LIT,FOG1]+FLAGS,**DUSK)),
 ('Past the nets',cape(K('ws','boy',az=62,h=.5,move='follow',lens=27),{'boy':run((13,2.6),(28,2.2)),'netta':P((37,8.8),(28,2),'surprised',look='boy')},livefx=moored()+[LIT,FOG1],**DUSK)),
 ('Past the barrels',cape(K('ms','boy',az=-38,h=.1,move='follow',lens=30),{'boy':run((4,4.0),(16,3.0),k=[(.45,.12,dict(cl=.3,ct=-.5))]),'salt':P((14.6,8.3),(8,3),'shocked',look='boy',k=[(.30,.12,'g:up')])},livefx=moored()+[LIT,FOG1],**DUSK)),post=.12)
JA=v.Jeep((-34,-.4),(6,-.4),1.25,s=JS); JA.lights=.9; JB=v.Jeep((-20,-.4),(16,-.4),1.5,s=JS); JB.lights=.9; JC=v.Jeep((72,-.4),(72.0001,-.4),0.,s=JS); JC.D=.0001; JC.rot=0.
drv=lambda j,f='determined',**k: {**P((0,0),0,f),'in':(j,'driver'),'rot':PI_/2,'z':2.08,'seat':1.12,'take':[dict(th='swheel',hand='LR',grip=('a','b'),s=1.1,yaw=0,keys=[(0,(0,-1.62,2.55),(-58,0,-9)),(.5,(0,-1.62,2.55),(-58,0,10)),(1,(0,-1.62,2.55),(-58,0,-7))])],**k}
nxt=lambda j,f='scared',**k: {**P((0,0),0,f),'in':(j,'next'),'rot':PI_/2,'z':2.08,'seat':1.12,**k}
B('b02',('',cliff(KA((-2,-19,5.0),(6,-17,5.4),(-16,0,3.4),(6,0,3.6),27),{'skipper':drv(JA),'boy':nxt(JA,p=dict(aL=(-.6,-1.75,2.9),aR=(.9,-1.65,2.9),kL='grip',kR='grip',_arms=1))},livefx=[JA],**DUSK)),
 ('up the hill',cliff(KA((-5.2,-3.4,5.4),(30.8,-3.4,5.6),(-20.2,-.2,4.6),(15.8,-.2,4.6),30,e='l'),{'skipper':drv(JB,'hyped',k=[(.5,.2,'f:grin')]),'boy':nxt(JB,'terror',p=dict(aL=(-.6,-1.75,2.9),aR=(.9,-1.65,2.9),kL='grip',kR='grip',_arms=1))},livefx=[JB],**DUSK)),
 ('Mostly',cliff(KA((60,-14,5.4),(61.5,-13.2,5.8),(76,1,5),(77,1,5.4),24),{'skipper':P((79.6,-3.6),(76.0,-1.2),'embarrassed',look=(76,-.4,3.6),p=dict(aR=(.75,-.55,7.4),kR='claw',dR=(-.6,.1,.6),_arms=1)),'boy':run((82,-1.5),(100,-1.2),'determined')},livefx=[JC,LIT,fx.smoke((76.4,-.4,4.6),1.1,'#D9D4DC',16,7,.42,.62,(.5,.1)),v.gulls([])],**DUSK)),post=.55)
# ================================================================ c: the stairs
up=lambda k0,k1,mv='run',f='determined',r=6.1,**k: dict(P((0,0),0,f),rot=None,mv=mv,stair=dict(k0=k0,k1=k1,r=r),**{**lan,**k}); LS=[LIT]
B('c01',('',spire(KA((.9,.4,62.5),(.3,.9,59),(-.2,-.3,18),(.1,.2,18),15.5,roll=0),{'boy':up(68.4,72.6)},livefx=LS)),
 (.30,spire(KA(pol(49.6,5.4,5.4),pol(50.4,5.3,5.4),pol(43.5,6.3,4.6),pol(45.3,6.3,4.8),22),{'boy':up(40.5,45.5,'walk','tired',walk='hurry',pant=1)},livefx=LS)),
 (.66,spire(KA(pol(35.5,5.0,1.5),pol(37.0,5.0,1.7),pol(37.6,6.3,1.0),pol(39.6,6.3,1.1),26),{'boy':up(36,40.5)},livefx=LS)),post=.95)
fall=dict(q=.40,h=1.25)
B('c02',('',spire(KA(pol(52.0,7.0,4.6),pol(51.8,7.0,4.2),pol(46.2,6.3,4.0),pol(47.2,6.4,2.6),21),{'boy':dict(up(42,47.2),stair=dict(k0=42,k1=47.2,r=6.1,until=.42),trip=fall,k=[(.40,.08,'f:shocked'),(.62,.2,'f:closed')])},livefx=LS+[fx.dustcloud(pol(48.4,6.2,.1),1.36,.9,'#CFC4B0')])),
 ('you fall',spire(KA(pol(51.6,5.7,2.8),pol(51.2,5.8,2.6),pol(47.6,6.2,2.3),None,30),{'boy':dict(up(46,47.2),stair=dict(k0=46,k1=47.2,r=6.1,until=.01),trip=dict(q=-.9,h=1.25),k=[(.02,.05,'f:closed'),(.45,.3,'f:tearful')],pant=1)},livefx=LS)),post=.75)
B('c03',('',spire(KA(pol(43.2,7.3,3.4),pol(43.8,7.2,4.0),pol(47.4,6.2,3.6),pol(48.0,6.2,5.0),24),{'boy':dict(up(46,47.2),stair=dict(k0=46,k1=47.2,r=6.1,until=.01),trip=dict(q=-.9,h=1.25,up=.10),k=[(.02,.05,'f:closed'),(.35,.2,'f:resolve')])},livefx=LS)),post=.55)
# ================================================================ d: three matches
WIND=dict(wind=.9); RAG=[v.cloth('rag',(-1.7,-8.9,11.8),(1.6,-8.9,11.8),4.4,'hullw',1.25,lift=.62,dirn=(0,1,0)),v.cloth('rag2',(3.0,-8.5,8.8),(4.2,-8.0,8.8),2.6,'canv',1.0,seed=3,lift=.5,dirn=(-.3,1,0))]; PAP=[moving.leaves((0,-5),6,5,9)]
BD=(2.35,-4.75); by=lambda f='worried',**k: P(BD,(0,-4.45),f,**k)
mb_=('matchbox','L','main',(0,0,0),1.35); LH_=dict(aL=(-.40,-1.60,4.95),aR=(.62,-1.55,5.35),dL=(.75,-.65,.0),dR=(-.7,-.7,.1),_arms=1)
B('d01',('',lantern(KA((-6.6,-5.6,7.0),(-5.6,-6.4,6.8),(2.6,-2.6,5.6),(2.2,-3.6,5.6),19),{'boy':W((6.6,-1.0),(3.1,-4.6),'tired',walk='tired',stop=1,pant=1,**lan)},livefx=RAG+[LIT]+[fx.mist((-7,7,-8,-3),3.,8,2.2,'#7A8AB8',.22,3.4)],**WIND)),
 ('The storm',lantern(KA((-5.4,-.6,5.0),(-4.6,-1.4,5.4),(.3,-9,6.6),(.5,-9,7.4),20),{},livefx=RAG+[fx.mist((-7,7,-8,-3),3.,8,2.2,'#7A8AB8',.22,3.4)],**WIND)),
 ('And you have',lantern(K(4.0,(1.0,-4.75,5.35),az=-50,h=.7,move='push',lens=40),{'boy':by('worried',look=(1,-4.75,5),hold=[mb_],take=[dict(th='match',hand='R',s=1.5,keys=[(0,(.55,-1.62,5.55),(0,-40,0)),(1,(.40,-1.62,5.60),(0,-40,0))])],p=LH_)},livefx=[],**WIND)),post=.35)
strike=lambda on: v.lit('match',1.,on,wind=.7)
def st_(f0,f1,q0,q1,az,**k): return lantern(K('mcu','boy',az=az,h=.0,move='hand',lens=42,drop=.8) if az<0 else KA((-3.9,-7.3,6.0),(-3.6,-7.3,6.1),(2.2,-4.75,6.3),None,38),{'boy':by(f0,look=(1.0,-4.75,5.6),hold=[mb_],take=[dict(th='match',hand='R',s=1.5,keys=[(0,(.10,-1.55,4.95),(0,-70,0)),(q0,(.75,-1.62,5.25),(0,-40,0)),(1,(.55,-1.55,5.55),(0,-25,0))])],p=LH_,k=[(q1,.10,'f:'+f1)])},livefx=[strike(lambda q,t:min(1.,(q-q0)/.06) if q0<q<q1-.05 else max(0.,1-(q-q1+.05)/.05) if q0<q<q1 else 0.)]+RAG[:1],**WIND,**k)
B('d02',('',st_('concentrating','startled',.22,.62,-22)),post=.75)
B('d03',('',st_('nervous','tearful',.18,.60,34)),post=.85)
CUP=dict(aL=(-1.02,-1.62,5.25),dL=(.35,-.45,.85),kL='cup',_arms=1); TN=dict(tint=(1.,.86,.70)); fl_=v.lit('match',1.15,lambda q,t:1.-.35*max(0.,math.sin(t*7))*max(0.,math.sin(t*2.3)),wind=.35)
B('d04',('',lantern(K('mcu','boy',az=-26,h=-.1,move='push',lens=42,amt=.35,drop=.9),{'boy':by('focused',look=(1.0,-4.75,5.8),take=[dict(th='match',hand='R',s=1.5,keys=[(0,(.30,-1.50,5.35),(0,-12,0)),(1,(.28,-1.50,5.40),(0,-12,0))])],p=CUP,k=[(.6,.4,'f:tender')])},livefx=[fl_],**TN)),
 ('like',lantern(K(2.9,(.75,-4.75,5.95),az=-62,h=.4,move='push',lens=50),{'boy':by('tender',look=(1.0,-4.75,5.8),take=[dict(th='match',hand='R',s=1.5,keys=[(0,(.28,-1.50,5.40),(0,-12,0)),(1,(.30,-1.52,5.42),(0,-12,0))])],p=CUP)},livefx=[fl_],**TN)),post=.6)
B('d05',('',lantern(K(4.2,(.2,-4.5,4.9),az=-50,h=.6,move='push',lens=40),{'boy':by('focused',look=(0,-4.35,4.6),take=[dict(th='match',hand='R',s=1.5,world=1,keys=[(0,(.95,-4.75,5.6),(0,-60,0)),(.62,(.30,-4.45,4.55),(0,-100,0)),(1,(.75,-4.6,5.0),(0,-80,0))])],p=dict(aL=(-1.1,-.7,4.4)))},livefx=[v.lit('match',1.1,lambda q,t:1. if q<.92 else 0.),FIRE(.66,lambda q,t:max(0.,min(1.,(q-.60)/.25)))],**TN)),
 ('light',lantern(KA((-5.8,-6.4,5.2),(-6.2,-6.6,5.6),(1.2,-3.6,5.9),(1.0,-3.0,6.8),19),{'boy':by('amazed',look=(0,0,8),k=[(.4,.3,'f:loving')],p=dict(aL=(-1.2,-.9,5.0),aR=(1.2,-.9,5.0),kL='open',kR='open',_arms=1))},livefx=[FIRE(.78)],glows=[((0,0,7),(1.,.80,.42),4.2)],mood='lamp')),
 (.56,cape(KA((-26,-1,6),(-21,0,7.4),(60,26,26),(62,27,29),25),{**quay(17,av=[(-20,-1),(-16,0),(-10,1),(-24,0)],n=4,z0=(-6,16),walk=0.)},livefx=[v.beacon(LH,lambda q,t:min(1.,q/.12),-.40,ph=3.0,a=.045,i=2.2)]+moored(),**NIGHT)),post=2.6)
# ================================================================ e: out there
b2=boat(0,0,(2.5,.55),turn=1) if 0 else boat(0,0,(2.35,1.85)); b3=boat(0,0,.7); b4=boat(0,0,(1.25,.62))
sweep_=lambda T,sh_,u,q,t: T.beams.append(dict(o=(262,122,17),d=(-math.cos(.4357+.26*(q-.5)),-math.sin(.4357+.26*(q-.5)),-.036),a=.026,c=(1.,.88,.60),i=1.0,fall=.002))
B('e01',('',brine(KA((-30,-34,15),(-26,-30,13),(0,2,4.5),None,26),{'sailor':deck(b2,rot=PI_/2,f='worried',look=(60,30,20))},livefx=[b2,sweep_],**STORM,**SEAS)),
 ('one small',brine(K('mcu','sailor',az=18,h=-.2,move='push',lens=42),{'sailor':deck(b3,rot=.5,f='surprised',look=(60,24,20),look0=(10,-30,6),turn=.25,p=rail,k=[(.45,.3,'f:tearful')])},livefx=[b3,sweep_],glows=[],tint=(1.,.90,.78),**STORM,**SEAS)),
 ('turns around',brine(KA((26,-17,5.0),(24,-15,4.4),(0,1,5.0),None,28),{'sailor':deck(b4,rot=PI_/2,f='resolve',look=(60,30,20))},livefx=[b4,sweep_],**STORM,**SEAS)),post=.5)
B('e02',('',lantern(KA((-5.6,-6.0,6.2),(-4.8,-6.6,6.0),(1.6,-4.4,5.6),None,20),{'boy':P((1.9,-5.9),(0,-4.35),'tired',look=(0,-4.35,5),p=dict(aL=(-.9,-1.55,5.2),aR=(.9,-1.55,5.2),kL='cup',kR='cup',dL=(.3,-.6,.7),dR=(-.3,-.6,.7),_arms=1))},livefx=[FIRE(.70)]+RAG,mood='lamp',wind=.7)),
 ('and you keep',lantern(K('mcu','boy',az=58,h=.0,move='push',lens=25,amt=.3),{'boy':P((1.9,-5.9),(0,-4.35),'sleepy',look=(0,-4.35,5),k=[(.35,.2,'f:closed'),(.60,.12,'f:resolve')],p=dict(aL=(-.9,-1.55,5.2),aR=(.9,-1.55,5.2),kL='cup',kR='cup',dL=(.3,-.6,.7),dR=(-.3,-.6,.7),_arms=1))},livefx=[FIRE(.70)],mood='lamp',wind=.5)),post=.6)
# ================================================================ f: the morning
hb=v.afloat('trawler',-13,24,(-.42,0.),amp=.16,to=(-2,18.8),wake=1); hs=v.afloat('trawler',-2,18.8,0.,amp=.16); D2=[f for f in moored()]+FLAGS+[moving.birds((14,34),8,16,18)]
B('f01',('',cape(KA((-38,-8,9),(-31,-7,11),(24,18,7),(30,19,10),23),{**quay(23,av=[(-34,-7)],n=7,walk=.5)},livefx=D2+[hb],**DAWN)),
 ("And there's a boat",cape(KA((8,-5,6),(6.5,-4.4,6),(-4,18,4),(-2,18,4.2),30),{'boys':W((13,2),(4.4,7.6),'hyped','run'),'sailor':{**P((0,0),0,'happy'),'in':(hs,(1.8,-1.9,2.74)),'rot':.4,'look':'boys','p':dict(aR=(1.5,-.4,7.7),kR='open',_arms=1),'loop':'wave'},'salt':P((-7,6.4),(0,18),'happy',look='sailor'),'netta':P((-10,5.4),(0,18),'smile',look='sailor')},livefx=D2+[hs],**DAWN)),post=.35)
FA,BO=(-.3,4.6),(2.65,4.6)
fa=lambda f='gentle',**k: P(FA,BO,f,**{**KN,**dict(look='boys')},**k); bo=lambda f='tired',**k: P(BO,FA,f,**{**dict(look='sailor'),**k})
HL=dict(aL=(-.42,-1.35,4.35),aR=(.42,-1.35,4.35),kL='flat',kR='flat',dL=(.05,-1,.05),dR=(-.05,-1,.05),rL=math.pi,rR=math.pi,_arms=1)
B('f02',('',cape(K('ms',(1.0,4.6,5.6),az=24,h=.5,move='push',lens=32,k=1.12),{'sailor':fa(touch=[dict(hand='R',who='boys',at='hand',side=-1,on=(.35,1),t=.5),dict(hand='L',who='boys',at='hand',side=1,on=(.40,1),t=.5)]),'boys':bo(p=HL)},livefx=D2+[hs],**DAWN)),
 ('He just',cape(KA((1.5,.2,7.7),(1.4,.7,7.4),(1.05,4.6,4.35),None,42),{'sailor':fa(p=dict(aL=(-.36,-1.30,3.62),aR=(.36,-1.30,3.62),kL='cup',kR='cup',dL=(.05,-1,.05),dR=(-.05,-1,.05),rL=PI_,rR=PI_,_arms=1)),'boys':bo(p=HL)},livefx=D2+[hs],**DAWN)),
 (.60,cape(KA((4.4,-1.0,6.5),(4.1,-.6,6.4),(.35,4.6,6.05),None,42),{'sailor':fa('nostalgic',k=[(.35,.4,'f:tearful')]),'boys':bo(p=HL)},livefx=D2+[hs],**DAWN)),
 (.74,cape(KA((-7,-9,5.5),(-9.5,-13,8.5),(2.5,5,4.6),(9,9,8),30,23),{'sailor':fa('loving',p=dict(cp=.16,aL=(-.70,-1.95,5.0),aR=(.70,-1.95,4.3),kL='relax',kR='relax',dL=(.9,-.3,0),dR=(-.9,-.3,0),_arms=1)),'boys':bo('loving',p=dict(aL=(-.9,-1.6,6.1),aR=(.9,-1.6,6.1),kL='relax',kR='relax',_arms=1))},livefx=D2+[hs],**DAWN)),post=3.6)
START=0; END=T[0]; KEY=set(); HITS=[]
if __name__=='__main__': print(len(SHOTS),'shots',round(END,1),'s')
