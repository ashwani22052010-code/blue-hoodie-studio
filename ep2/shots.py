"""Dada ji ki Jeb: every shot. Continuity: the clock says 8:05 in the first and the last scene; Grandpa keeps his cane in his left hand outside; the toffee is always red."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio')
import film; from film import *
CASTOF.update(h=('boy',),d=('grandpa',),a=('grandma',),m=('mother',),s=('sister',),k=('best',))
PI_=math.pi
# ------------------------------------------------------------------ HOME
GC=(-7.,-1.); BO=(-2.6,-2.6); rG=.45; KN=(5.8,-1.6)
CLK=(8,5)
seat=lambda **k: P(GC,rG,pose='armchair',**k); knit=lambda **k: P(KN,-.55,pose='knitting',**k)
OFF=dict(aR=(.85,-1.80,3.35),kR='flat',dR=(-.1,-1,.10),rR=PI_,cp=.02); PKT=dict(aR=(.98,-.72,2.55),kR='flat',dR=(-.45,-.25,-1),rR=0)
TF=lambda q0=0,q1=1.1: ('toffee','R',(0,0,.16),(0,0,25),.95,(q0,q1))
H=lambda cam,cast,c=None,mood='day',**k: X('hall',mood,cam,cast,c,clock=CLK,**k)
beat('a01',[(1.0,H(('abs',(6,-12.6,7.2),(2.5,-12.,6.4),(-1,3,4.6),(-3,2,4.6),20),dict(grandpa=seat(f='gentle'),grandma=knit(),boy=go((8.6,3.6),(-5.6,-3.0),'run',f='excited')))),
 (1.15,H('grandpa',dict(grandpa=seat(f='chuckling',p=PKT,hold=[TF(.34)],k=[(.12,.34,OFF)]),boy=P(BO,GC,'smile',k=[(.30,.25,'f:excited'),(.55,.30,dict(aL=(-.35,-1.9,5.1),kL='flat',dL=(.1,-1,.05),rL=PI_,cp=.10))])),C('two','arc'),grade='memory')),
 (.75,H('boy',dict(boy=P(BO,.5,'laughing',loop='dance',hold=[('toffee','R',(0,-.05,.30),(0,20,0),.9)],p=dict(aR=(.95,-1.1,7.2),kR='pinch',dR=(-.1,-.2,1)))),C('mfull','push',18),grade='memory'))],pre=.7,post=.35)
beat('a02',[(1.25,H('grandpa',dict(grandpa=seat(f='gentle',p=dict(aR=(1.30,-1.05,2.55)),gaze=.2,k=[(.16,.42,PKT),(.52,.35,'f:nostalgic'),(.62,.5,dict(hp=.22,gy=-.7,ht=.25))]),boy=P(BO,GC,'happy')),C('med','push',-22))),
 (.8,H('boy',dict(boy=P(BO,GC,'happy',k=[(.30,.35,'f:smile'),(.62,.4,'f:worried')]),grandpa=seat(f='nostalgic',p=PKT)),C('mcu','push',30)))],post=.45)
beat('a03',[(1.15,H('grandpa',dict(grandpa=seat(f='nostalgic',p=PKT,gaze=.3,k=[(.08,.4,dict(ht=.30,hp=-.04,gy=.2)),(.45,.3,'f:confused'),(.5,.5,dict(aR=(1.05,-1.2,2.9),kR='open',dR=(.2,-.9,.2)))]),boy=P(BO,GC,'worried')),C('mcu','push',-20))),
 (.95,H('boy',dict(boy=P(BO,GC,'worried',gaze=0,k=[(.18,.14,'f:shocked','b'),(.72,.4,'f:sad'),(.72,.5,dict(hp=.16,cp=.08))]),grandpa=seat(f='confused')),C('cu','push',24)))],pre=.2,post=.95)
beat('a04',[(1.,H(('abs',(-4,-9.5,11.4),(1.5,-13.2,12.6),(-3.2,-1,3.6),(-2.2,.5,3.4),21),dict(grandpa=seat(f='nostalgic',p=dict(hp=.18)),boy=P(BO,GC,'sad',gaze=.1,p=dict(hp=.22,cp=.10)),grandma=P((2.2,-1.4),GC,'sad',g='chest'),mother=P((6.6,1.6),GC,'worried',g='touchface')),mood='sad')),
 (.75,H('boy',dict(boy=P(BO,GC,'sad',gaze=0,p=dict(hp=.14),k=[(.35,.5,dict(ht=.35,hp=.05)),(.35,.3,'f:tearful')]),grandpa=seat(f='gentle')),C('mfull','pull',-40),mood='sad'))],pre=.3,post=.35)
beat(None,[(1,card([('दादा जी की जेब',.26,250,(150,14,20),.20,.9),('Sochो… agar wo tumhe bhool jaayein?'.replace('ो','o'),.62,96,(28,48,140),1.15,.8)]))],d=2.7,mark='TITLE')
beat('a05',[(1.1,H('mother',dict(mother=P((8.2,2.6),-.55,'worried',g='chest',k=[(.55,.4,'f:tearful')]),father=P((12.0,3.2),(8.2,2.6),'thoughtful',k=[(.40,.6,dict(aL=(-.95,-2.0,6.0),kL='flat',dL=(-.2,-1,-.2)))]),boy=P((2.4,-.6),(8.2,2.6),'sad')),C('mfull','truck',18),mood='sad')),
 (.8,H('boy',dict(boy=P((2.4,-.6),(8.2,2.6),'sad',gaze=0,k=[(.3,.5,dict(hp=.24,cp=.10)),(.45,.4,dict(kL='fist',kR='fist'))]),mother=P((8.2,2.6),-.55,'worried'),father=P((12.0,3.2),(8.2,2.6),'sad')),C('med','push',-30),mood='sad'))],post=.55)
# ------------------------------------------------------------------ ROOF
RB=(-2.6,2.6); N=dict(tint=(.76,.82,1.)); GR=(4.9,1.2); SR=(1.3,1.0); SL=(-5.4,.9)
R=lambda cam,cast,c=None,**k: X('roof','dark',cam,cast,c,**{**N,**k})
sit=lambda f='sad',**k: P(RB,.10,pose='sitting',f=f,**k)
beat('b01',[(1.1,R(('abs',(10,-11.5,12.5),(5.5,-10.2,7.2),(-2,4,6.5),(-2.2,3.2,4.8),21),dict(boy=sit(p=dict(hp=.18))))),
 (.9,R('boy',dict(boy=sit('tearful',p=dict(hp=.16,gy=-.8),still=1,loop='sob',hold=[('toffee','R',(0,.0,.26),(10,0,20),.95)],k=[(.02,.3,dict(aR=(.35,-1.95,4.35),kR='flat',dR=(-.1,-1,.1),rR=PI_))])),C('med','arc',22)))],pre=.5,post=.40)
beat('b02',[(1.1,R(('abs',(2.6,-11.2,5.2),(.2,-10.6,4.9),(.6,2,4.3),(-.6,2,4.2),30),dict(sister=go((5.2,-.4),(-2.0,.55),pose='teddy',f='worried'),boy=sit('sad',k=[(.30,.35,dict(ht=.75)),(.40,.3,'f:worried')])),C('two','truck'))),
 (.8,R(('abs',(3.6,-8.0,5.0),(2.2,-6.4,5.0),(-2.0,2.4,4.7),(-2.2,2.4,4.9),30),dict(boy=sit('worried',k=[(0,.01,dict(ht=.8)),(.35,.4,'f:nostalgic'),(.30,.5,dict(aR=(1.5,-1.55,5.4),kR='flat',dR=(.5,-.8,-.2)))]))))],pre=.25,post=.45)
def big_wheel(at=(22,40,17.5),sp_=.25):
    def f(T,s,u,q,t):
        c=Matrix.Translation(at)@Matrix.Rotation(-.35,4,'Z'); Z=T.P.t; Z.put('wheelstand',c); Z.put('wheel',c@Matrix.Rotation(-t*sp_,4,'Y'))
        for i in range(12): a=i/12*math.tau+t*sp_; Z.put(('cabin','cabin2','cabin3')[i%3],c@Matrix.Translation((11*math.cos(a),0,11*math.sin(a)))@Matrix.Rotation(.10*math.sin(t*1.8+i),4,'Y'))
    return f
WH=[big_wheel()]
M=lambda mood,cam,cast,c=None,wh=True,**k: X('mela',mood,cam,cast,c,livefx=(WH if wh else [])+k.pop('fx',[]),**k)
beat('b03',[(.95,R('grandma',dict(grandma=go((7.6,.2),(-1.25,.42),f='wise'),boy=sit('sad',k=[(.30,.4,dict(ht=1.0)),(.35,.3,'f:worried')]),sister=P(SL,(7,0),pose='teddy',f='worried')),C('mfull','truck',34))),
 (1.05,M('dusk',('abs',(-7,-16,5.4),(-3,-17.5,6.2),(0,4,6.4),(2,4,7.0),24),dict(grandpa=go((-1.7,-9.5),(0,1.5),f='happy',p=dict(ht=-.55)),grandma=go((1.7,-9.5),(0,1.5),f='laughing',p=dict(ht=.55)),chef=P((-9,4),.4,pose='serving')),grade='memory')),
 (1.15,R('grandma',dict(grandma=P(GR,RB,'loving',loop='talk',g='chest',k=[(.45,.4,'f:warm'),(.5,.5,dict(aR=(1.3,-1.5,5.6),kR='open',dR=(.2,-.7,.7)))]),boy=sit('smile',k=[(0,.01,dict(ht=1.0))]),sister=P(SL,GR,pose='teddy',f='amazed')),C('med','arc',-24)))],pre=.35,post=.45)
beat('b04',[(1.1,R('boy',dict(boy=sit('thinking',still=1,gaze=.9,k=[(0,.01,dict(aL=(-.42,-1.50,5.0),kL='point',dL=(.45,.1,.9),eL=(-.7,-.5,-1))),(.52,.12,'f:amazed','b'),(.52,.2,dict(hz=.10,aL=(-1.2,-1.2,6.9),kL='point',dL=(0,-.2,1)),'b')]),sister=P(SL,RB,pose='teddy',f='worried')),C('mcu','push',18))),
 (.75,R(('abs',(1.6,-11.6,2.6),(.4,-11.0,4.0),(.4,1,4.6),(.2,1,5.0),25),dict(boy=P((-1.0,.6),.10,pose='celebrating',f='hyped',loop='dance'),sister=P((-4.6,.2),.2,pose='jump'),grandma=P((3.6,1.0),-.2,pose='joy',loop='laugh'))))],pre=.15,post=.30)
# ------------------------------------------------------------------ STREET, next morning
FR=dict(best=(-1.9,9.6),close=(1.6,9.9),cool=(-5.4,10.1),nerd=(5.0,10.3),rocker=(-8.8,10.7),sporty=(8.4,10.7)); BS=(0,4.6)
def gang(f,skip=(),**k): return {n:P(p,BS,f if isinstance(f,str) else f.get(n,'curious'),**k.get(n,{})) for n,p in FR.items() if n not in skip}
S=lambda cam,cast,c=None,**k: X('str','day',cam,cast,c,clock=(9,20),**k)
beat('c01',[(.95,S(('abs',(12.6,-3.6,3.0),(10.6,-2.8,3.8),(6.9,9,6.0),(6.8,9,6.2),28),dict(sporty=P((8.4,8.6),-.05,'smile',loop='toss',gaze=.1,hold=[('football','T',(0,-.05,.55),(0,0,0),.82)],p=dict(aR=(1.75,-1.45,4.75),kR='flat',dR=(.15,-1,.05),rR=PI_)),nerd=P((4.6,9.4),.45,pose='notes',f='content')))),
 (1.1,S('boy',dict(boy=P((0,-1.5),PI_,'determined',g='pointup',k=[(.45,.25,'g:shrug f:excited'),(.75,.25,'g:up')])),C('mfull','push',-24))),
 (.9,S(('abs',(-6.5,-2.6,5.0),(-1.5,-3.4,5.6),(-.6,9,5.4),(.4,9,5.5),22),{**gang(dict(best='confused',close='surprised',cool='unimpressed',nerd='startled',rocker='surprised',sporty='shocked'),rocker=dict(pose='pockets'),sporty=dict(hold=[('football','B',(-1.05,-.35,-.05),(20,30,0),.95)],p=dict(aL=(-1.25,-.95,4.45),kL='flat',dL=(.5,-.5,-.3)))),'boy':P(BS,PI_,'hyped',g='up')}))],pre=.4,post=.40)
beat('c02',[(1.,S('best',{**gang('smile',('sporty','rocker','nerd')),'best':P(FR['best'],BS,'laughing',g='head',loop='laugh',k=[(.46,.3,'f:confident g:rest'),(.60,.25,dict(aR=(.35,-1.4,5.0),kR='fist',dR=(-.8,-.5,.3))),(.60,.25,dict(aL=(-.25,-1.55,4.9),kL='flat',dL=(.6,-.7,.4)))]),'boy':P(BS,PI_,'excited')},C('med','arc',20)))],pre=.12,post=.35)
beat('c03',[(1.,S(('abs',(16,-3.2,3.0),(14.5,-2.4,3.8),(0,6,5),(3,6,5),24),{n:go((x-9,y),(9.6*q,0),'run',f=f) for (n,(x,y)),f,q in zip(dict(boy=(4.5,3.6),best=(1.2,5.6),close=(-1.6,2.6),sporty=(3.4,8.2),cool=(-3.2,7.2),nerd=(-7.6,4.6),rocker=(-6.4,9.4)).items(),('hyped','laughing','excited','determined','happy','nervous','singing'),(1.,.98,1.02,1.1,.95,.86,.93))}))],pre=.10,post=.30)
# ------------------------------------------------------------------ THE FIELD: everybody builds a fair
def fly(T,s,u,q,t):   # the frightened reader's papers
    for i in range(5): a=max(0,u-.35-.05*i); T.P.t.put('paper',Matrix.Translation((3.2+i*.7+1.6*a,-7.2-.6*i,4.6+5.*a-4.2*a*a+.4*i))@Euler((a*4+i,a*3,i)).to_matrix().to_4x4(),.9) if a>0 and 4.6+5.*a-4.2*a*a>0 else None
LD=(-12.7,-17.2)
def ladder(T,s,u,q,t): T.P.t.put('ladder',Matrix.Translation((LD[0]-.2,LD[1]+1.7,0))@Matrix.Rotation(-.16,4,'X'))
beat('c04',[(1.,M('day',('abs',(-6.6,-25,5.2),(-8.6,-24.6,8.4),(-12.4,-16,8.6),(-12.6,-16,9.6),25),dict(close=P(LD,PI_*.86,'friendly',z=4.0,still=1,hold=[('lights','L',(0,0,-.15),(0,90,0),1.2)],p=dict(aR=(1.1,-1.0,8.6),kR='pinch',dR=(0,-.2,1),aL=(-1.3,-1.2,5.2),kL='grip',dL=(-.2,-.9,.2),fL=(-.6,-.55,.95))),boy=P((-9.6,-18.4),(-13,-17),'cheering',g='pointup')),fx=[ladder],wh=False)),
 (.85,M('day','best',dict(best=go((5.5,-9.6),(-3.4,-.8),f='singing',loop='dhol',hold=[('dholak','B',(0,-1.35,-.55),(0,0,0),.95)],p=dict(_arms=1,aL=(-1.42,-1.35,4.5),kL='flat',dL=(.8,-.5,-.1),aR=(1.42,-1.35,4.5),kR='flat',dR=(-.8,-.5,-.1))),sporty=go((2.0,-8.0),(-3.4,-.8),f='cheering',g='fists')),C('mfull','truck',26))),
 (1.25,M('day',('abs',(-3,-15.5,3.6),(-6,-14.6,4.6),(9.2,-2.4,5.0),(4.2,-4.2,5.0),31),dict(chef=go((9.8,-2.4),(-3.1,-1.1),pose='serving',f='content'),sister=go((6.0,-3.4),(-3.1,-1.1),f='giggling',hold=[('ladle','R',(0,0,0),(10,10,0),1.1),('bowl','L',(0,-.1,.12),(0,0,0),.8)],p=dict(_arms=1,aR=(1.5,-1.0,6.4),kR='grip',dR=(.1,-.3,1),aL=(-1.0,-1.6,5.0),kL='flat',dL=(0,-1,0),rL=PI_)))))],pre=.18,post=.25)
beat(None,[(1.0,M('day',('abs',(9.5,-17,4.4),(6.5,-16.5,5.2),(0,-5,4.6),(1.5,-5,5),24),dict(cool=go((-6.6,-8.6),(6.9,.55),pose='skating',rot=PI_/2-.7),nerd=P((3.4,-5.4),.2,'content',pose='notes',k=[(.36,.12,'f:startled','b'),(.36,.2,dict(cp=-.18,aL=(-1.9,-.9,6.4),aR=(1.9,-.9,6.4),kL='open',kR='open',pz=-.25),'b')])),fx=[fly])),
 (.9,M('day',('abs',(3.0,-14.6,3.4),(-1.0,-13.4,5.4),(.2,-1,4.9),(.2,-1,5.0),30),dict(father=P((-1.6,-1.0),.35,'proud',g='hips',k=[(.5,.3,'g:rest f:chuckling'),(.5,.3,dict(aR=(1.35,-1.1,6.9),kR='point',dR=(.05,-.3,1)))]),mother=P((2.0,-1.2),-.3,'laughing',pose='clapping')))),
 (.9,M('day',('abs',(-4.5,6.5,3.4),(-1.5,9.0,4.0),(.2,23,6.6),(.2,23,6.8),29),dict(rocker=P((-2.6,23.2),.1,pose='rockout',z=2.2),sporty=P((3.2,23.6),-.15,pose='drumming',z=2.2))))],d=5.4,mark='WORK')
AL=dict(boy=P((0,-9.2),PI_*1.0,'hyped',k=[(.18,.18,'g:up','b')],p=dict(ht=.0)),sister=P((2.7,-9.0),PI_*.97,'amazed',g='cheer' if 0 else 'up'),best=P((-3.2,-8.8),PI_*1.03,'cheering',g='up'))
beat(None,[(.8,M('day',('abs',(0,-21,5.6),(0,-21.6,5.9),(0,4,7),(0,4,7.2),23),{**AL,'boy':P((0,-9.2),PI_,'determined',p=dict(aR=(.6,-1.7,5.6),kR='fist',dR=(0,-.6,.8)),k=[(.55,.25,dict(aR=(.6,-1.4,4.4)))]),'sister':P((2.7,-9.0),PI_*.97,'curious'),'best':P((-3.2,-8.8),PI_*1.03,'curious')})),
 (1.6,M('dusk',('abs',(0,-21.6,5.9),(0,-24.5,7.8),(0,4,7.2),(0,4,8.),23),AL))],d=3.2)
MARK['ON']=SHOTS[-1]['t0']
# ------------------------------------------------------------------ THE FAIR
GP=(-1.5,-8.6); face=lambda a,b: yaw(a,b); GM=(2.7,-5.4); BY=(2.7,-11.9)
cane=lambda at,to,f='gentle',**k: P(at,to,f,pose='cane',**k)
FAM=lambda **k: {**dict(father=P((-6.2,-5.6),GP,'gentle'),mother=P((-8.6,-4.6),GP,'loving',g='chest'),sister=P((-4.4,-8.8),GP,pose='teddy',f='warm')),**k}
STG=dict(rocker=P((-3.0,23.2),0,pose='playing',z=2.2),sporty=P((3.4,23.6),0,pose='drumming',z=2.2))
SIDE=dict(best=P((8.6,3.2),(0,-8),'cheering',loop='dhol',hold=[('dholak','B',(0,-1.35,-.55),(0,0,0),.95)],p=dict(aL=(-1.42,-1.35,4.5),kL='flat',dL=(.8,-.5,-.1),aR=(1.42,-1.35,4.5),kR='flat',dR=(-.8,-.5,-.1))),chef=P((-8.4,3.6),(0,-8),pose='serving',f='proud'),close=P((5.2,4.6),(0,-8),'friendly',g='wave',loop='wave'),nerd=P((-4.8,5.0),(0,-8),pose='raisinghand',loop='wave'),cool=P((11.8,.4),(0,-8),pose='thumbsup'))
HAND=dict(aR=(1.85,-.75,4.7),kR='grip',dR=(.8,-.4,-.3))
beat('d01',[(1.,M('dusk',('abs',(5.4,-14.5,4.6),(3.4,-13.2,5.4),(-.4,-26,5.0),(-.4,-22,5.2),27),dict(father=go((-2.6,-30.5),(0,2.1),f='gentle',p=dict(_arms=1,aL=(-1.75,-.9,4.6),kL='grip',dL=(-.8,-.4,-.3),ht=-.35)),grandpa=go((1.2,-30.5),(0,2.1),pose='cane',f='curious',p=dict(aR=(1.55,-.9,4.6),kR='relax',dR=(.6,-.6,-.4),aL=(-1.55,-1.15,4.55)),gaze=1.)),wh=False))],pre=.35,post=.30)
beat('d02',[(1.,M('dusk',('abs',(.6,-25.5,4.4),(-.2,-28.,8.6),(0,4,6.0),(0,6,8.4),23),{**STG,**SIDE,'father':P((2.4,-17.2),PI_*1.04,'proud'),'grandpa':cane((-1.6,-16.6),PI_*.98,'amazed',gaze=1.2),'grandma':P((0,3.4),0,'loving',g='chest')}))],pre=.30,post=.45)
beat('d03',[(1.,M('dusk','grandpa',dict(grandpa=cane((-1.6,-16.6),PI_*.98,'confused',gaze=1.2,k=[(.10,.4,'f:surprised','b'),(.45,.4,'f:amazed'),(.55,.5,dict(aR=(.55,-1.6,6.2),kR='open',dR=(0,-.5,.9)))]),father=P((3.0,-17.6),(-1.6,-16.6),'gentle')),C('mcu','push',-16))),
 (.9,M('dusk','grandpa',dict(grandpa=cane((-1.6,-16.6),PI_*.98,'amazed',gaze=.7,k=[(.4,.4,'f:chuckling')])),C('full','arc',30)))],pre=.25,post=.40)
beat(None,[(1.,M('dusk',('abs',(5.5,7.0,3.2),(1.0,9.4,4.4),(.2,23,6.6),(.2,23,6.8),29),dict(STG))),(.9,M('dusk',('abs',(6.4,-11.4,3.4),(3.6,-9.8,5.0),(6.7,3.4,4.8),(6.7,3.4,5.0),31),dict(best=dict(SIDE['best'],rot=.3,f='laughing'),close=P((4.9,3.6),.1,'laughing',loop='dance',g='up')))),
 (.9,M('dusk',('abs',(-3.2,-14.6,3.0),(2.6,-13.8,4.4),(0,-1,4.4),(.1,-1,4.7),29),dict(cool=P((-3.4,-1.),.35,'cool',on=['shades'],loop='dance',g='shrug'),nerd=P((.4,-.6),-.1,'excited',loop='dance',g='fists'),sister=P((3.4,-1.6),-.4,'laughing',pose='dancing'))))],d=5.0,mark='DANCE')
beat('d04',[(.9,M('dusk','grandma',dict(grandma=go((5.4,-1.0),(-.95,-1.55),f='loving'),grandpa=cane(GP,GM,'curious',k=[(.35,.4,'f:nostalgic')])),C('full','pull',12))),
 (1.2,M('dusk','grandpa',dict(grandpa=cane(GP,GM,'nostalgic',gaze=0,k=[(.10,.5,'f:tearful'),(.30,.6,dict(aR=(.75,-1.9,5.4),kR='flat',dR=(0,-1,.0))),(.62,.4,'f:loving')]),grandma=P(GM,GP,'loving')),C('med','push',-42)))],pre=.35,post=.45)
beat('d05',[(1.05,M('dusk','grandma',dict(grandma=P(GM,GP,'warm',gaze=0,loop='sob',k=[(.10,.2,'f:surprised'),(.32,.35,'f:tearful'),(.34,.3,dict(aL=(-.42,-1.45,6.3),aR=(.42,-1.45,6.3),kL='flat',kR='flat',dL=(.2,.1,1),dR=(-.2,.1,1)))])),C('mcu','push',-20))),
 (1.0,M('dusk',('abs',(2.4,-19.0,4.4),(-1.6,-17.6,5.4),(.1,-7.2,5.0),(.1,-7.2,5.2),31),FAM(grandpa=cane((-1.6,-8.0),(1.5,-6.9),'loving',p=dict(aR=(.45,-1.75,5.0),kR='grip',dR=(-.2,-1,0),hp=.08)),grandma=P((1.55,-6.9),(-1.6,-8.0),'proud',p=dict(aL=(-.40,-1.75,5.6),aR=(.25,-1.8,5.5),kL='grip',kR='grip',dL=(.2,-1,-.1),dR=(-.2,-1,-.1),hp=-.05))))),
 (.7,M('dusk',('abs',(-4.6,-16.2,4.8),(-5.4,-14.8,5.3),(-7.1,-5.2,5.6),(-7.2,-5.2,5.7),27),dict(mother=P((-8.6,-4.6),GP,'tearful',g='chest',loop='sob',k=[(.5,.4,'f:loving')]),father=P((-6.0,-5.4),GP,'proud',k=[(.4,.4,dict(aL=(-1.7,-1.0,6.2),kL='flat',dL=(-.8,-.4,.1)))]))))],pre=.35,post=.45)
beat('d06',[(1.,M('dusk','boy',dict(boy=go((5.8,-15.2),(-1.0,1.08),f='nostalgic',p=dict(_arms=1,aL=(-.45,-1.45,5.2),aR=(.45,-1.45,5.2),kL='fist',kR='fist',dL=(.4,-.5,.6),dR=(-.4,-.5,.6))),grandpa=cane(GP,BY,'gentle',k=[(.2,.4,'f:curious')])),C('mfull','push',24)))],pre=.35,post=.60)
beat('d07',[(1.1,M('dusk','grandpa',dict(grandpa=cane(GP,BY,'curious',gaze=.35,k=[(.30,.5,'f:thoughtful'),(.35,.6,dict(hl=.14,hp=.10,cp=.10))]),boy=P(BY,GP,'nostalgic')),C('mcu','push',18))),
 (1.,M('dusk','boy',dict(boy=P(BY,GP,'nostalgic',gaze=0,k=[(.35,.5,'f:smile'),(.4,.5,dict(hp=-.06))])),C('cu','push',-20)))],pre=.35,post=.80)
beat('d08',[(1.,M('dusk','grandpa',dict(grandpa=cane(GP,BY,'thoughtful',gaze=0,k=[(.05,.3,'f:nostalgic'),(.18,.3,dict(ht=.24)),(.36,.3,dict(ht=-.22)),(.54,.3,dict(ht=.12)),(.60,.4,dict(ht=0,hp=.20)),(.55,.3,'f:sad')]),boy=P(BY,GP,'smile')),C('med','pull',-24)))],pre=.20,post=.60)
beat('d09',[(1.,M('dusk','boy',dict(boy=P(BY,GP,'smile',gaze=0,k=[(.10,.3,'f:sad'),(.36,.5,'f:proud'),(.36,.4,dict(hp=-.05)),(.70,.3,dict(wob=.5))])),C('cu','push',22))),
 (.8,M('dusk','boy',dict(boy=P(BY,yaw(BY,GP)-.9,'tearful',gaze=0,p=dict(hp=.22,cp=.12),loop='sob',k=[(.45,.3,dict(aR=(.40,-1.25,7.4),kR='flat',dR=(-.3,.1,1),eR=(1,-.2,-.7)))]),grandpa=cane(GP,BY,'worried')),C('mfull','arcL',40)))],pre=.25,post=.45)
OUT=dict(aR=(.70,-2.0,5.15),kR='flat',dR=(-.05,-1,.06),rR=PI_); TG=lambda a=0,b=1.1: ('toffee','R',(0,0,.18),(0,0,25),1.15,(a,b))
def spill(T,s,u,q,t):    # the pocket is full: they rain on the ground
    x0,y0=GP[0]+1.3,GP[1]-1.1
    for i in range(14):
        a=u-.30-.055*i
        if a<=0: continue
        vx,vy=.9*math.cos(i*2.4),.9*math.sin(i*2.4)-.5; tf_=math.sqrt(2*3.6/16.); b=min(a,tf_); z=3.7-8.*b*b; h=0
        if a>tf_: c_=min(a-tf_,.34); h=max(0,2.2*c_-6.5*c_*c_); z=.14+h; b=tf_+.6*c_
        T.P.t.put(('toffee','toffee2','toffee3')[i%3] if i%4 else 'toffee',Matrix.Translation((x0+vx*b,y0+vy*b,max(.14,z)))@Euler((min(a,.8)*7*(i%3-1),0,i*1.3+min(a,.8)*5)).to_matrix().to_4x4(),1.15)
beat('d10',[(1.05,M('dusk','grandpa',dict(grandpa=cane(GP,BY,'surprised',k=[(.10,.35,'g:pocket f:gentle'),(.44,.30,OUT),(.44,.3,'f:happy')],hold=[TG(.47)]),boy=P(BY,GP,'nostalgic',k=[(.5,.25,'f:surprised')])),C('med','arc',22))),
 (.8,M('dusk',('hand','grandpa','R',4.6),dict(grandpa=cane(GP,BY,'happy',p=OUT,hold=[('toffeeC','R',(0,-.12,.24),(0,8,-38),1.2)])))),
 (.95,M('dusk',('abs',(2.4,-14.8,2.6),(1.8,-14.2,2.0),(-.2,-9.6,1.7),(-.1,-9.7,1.1),34),dict(grandpa=cane(GP,BY,'happy',p=OUT,hold=[TG()])),fx=[spill]))],pre=.25,post=.45,mark='POCKET')
def lying(T,s,u,q,t):
    x0,y0=GP[0]+1.3,GP[1]-1.1
    for i in range(14): b=.86; vx,vy=.9*math.cos(i*2.4),.9*math.sin(i*2.4)-.5; T.P.t.put(('toffee','toffee2','toffee3')[i%3] if i%4 else 'toffee',Matrix.Translation((x0+vx*b,y0+vy*b,.14))@Euler((0,0,i*1.3+4)).to_matrix().to_4x4(),1.15)
beat('d11',[(1.1,M('dusk','grandpa',dict(grandpa=cane(GP,BY,'proud',gaze=.2,p=OUT,hold=[TG()],k=[(.45,.4,'f:warm'),(.5,.5,dict(hl=.12))]),boy=P(BY,GP,'surprised')),C('mcu','push',-18),fx=[lying])),
 (1.,M('dusk','boy',dict(boy=P(BY,GP,'surprised',gaze=0,loop='sob',k=[(.20,.4,'f:tearful'),(.62,.4,dict(ms=.8,mk=None,mw=.30))])),C('cu','push',20),fx=[lying]))],pre=.25,post=.70)
HG=(-.35,-9.75); hug=dict(boy=P(HG,GP,'crying',still=1,gaze=0,loop='sob',p=dict(cp=.16,hl=.30,hp=.10,tears=.5,mk=None,ms=.6,mo=0,aL=(-1.05,-1.9,5.7),aR=(1.05,-1.9,5.5),kL='flat',kR='flat',dL=(.8,-.6,0),dR=(-.8,-.6,0),eL=(-1,.1,.1),eR=(1,.1,.1))),grandpa=cane(GP,HG,'loving',gaze=0,p=dict(hl=-.22,hp=.12,aR=(.75,-1.95,5.9),kR='flat',dR=(-.8,-.5,-.1),eR=(1,.2,.2))))
beat('d12',[(1.,M('dusk','boy',hug,C('mfull','arc',75),fx=[lying])),
 (1.15,M('dusk',('abs',(8.5,-22,5.0),(3.5,-31,15.0),(-1,-6,5.0),(0,2,7.4),25),{**STG,**SIDE,**hug,'grandma':P((2.3,-6.4),GP,'loving',g='chest'),'father':P((-6.2,-5.8),GP,'proud'),'mother':P((-8.6,-4.6),GP,'loving',g='chest'),'sister':P((-4.2,-8.6),GP,'laughing',pose='jump')},fx=[lying]))],pre=.45,post=1.0)
# ------------------------------------------------------------------ HOME, the next morning: now the toffee goes the other way
SB=(-3.3,-2.5)
beat(None,[(1.15,H('boy',dict(boy=P(SB,GC,'smile',k=[(.10,.35,'g:pocket'),(.40,.32,OUT),(.42,.3,'f:happy')],hold=[TG(.44)]),grandpa=seat(f='curious',k=[(.55,.3,'f:surprised'),(.75,.3,'f:happy')])),C('two','arc'))),
 (.95,H('grandpa',dict(grandpa=seat(f='happy',p=dict(aR=(.95,-1.4,4.05),kR='pinch',dR=(-.2,-.3,.9)),hold=[('toffee','R',(0,-.05,.16),(0,15,0),.95)],k=[(.35,.4,'f:proud'),(.5,.4,dict(hl=.14))]),boy=P(SB,GC,'laughing',g='chest')),C('med','push',-24))),
 (1.,H(('abs',(-1.4,-12.6,5.6),(.2,-13.3,6.8),(-1.0,2,4.4),(-.6,2,4.7),19),dict(grandpa=seat(f='chuckling',loop='laugh'),boy=P(SB,-.35,'laughing',loop='laugh'),grandma=knit(f='laughing'),mother=P((.6,3.6),-.2,'warm',g='chest'),father=P((3.8,4.0),-.3,'proud'),sister=P((.2,-.6),-.35,'cheering',g='up'))))],d=7.2,mark='HOME')
beat(None,[(1,card([('आज अपने दादा-दादी को',.28,150,(28,48,140),.25,.9),('एक फ़ोन कर लेना।',.47,150,(28,48,140),1.05,.8),('दादा जी की जेब',.73,96,(150,14,20),2.1,.7)]))],d=4.2,mark='CARD')
START=0; END=T[0]
KEY=set(); HITS=[(MARK['ON'],7,7)]
if __name__=='__main__':
    from collections import Counter; print(len(SHOTS),'shots',round(END,1),'s',round(END*24),'frames',Counter(s['set'] for s in SHOTS))
