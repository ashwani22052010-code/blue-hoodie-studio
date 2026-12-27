"""What if everything your mom said came true? A hook of four worlds, six gags that grow, a clock, a twist planted early (his headphones), an end that hugs."""
from people_here import *
BR=-PI_/2
MG=dict(grade='memory')
R=lambda **k: dict(**k)
# ================================================================ a: the hook
MK=(-9.6,7.7)      # mother in the kitchen
mk=lambda f='neutral',rot=0.,**k: P(MK,rot,f,**k)
JL=[drops((8.3,-1.5))]
B('a01',('',bank(KA((-2.5,-12.5,3.0),(-1.0,-11.0,3.4),(5.6,0,8.4),(6.2,1,9.4),25),{'boy':P((3.6,-4.6),(0,-12),'giddy',z=.3,k=[(.05,.2,'g:up')],loop='dance'),**folk(3,(-14,16,-6,-3.6),8,.3,[(3.6,-4.6),(1,-5.5),(6,-4.6)])},livefx=[billrain((4,-3),44,12,15)])),
 ('single thing',lane(KA((-9,-17,4.4),(-7.5,-15.5,4.6),(1,-4,5.6),(1,-4,6.2),23),{'boy':P((.6,-5.0),(-5,-13),'panicked',z=.3,hold=[('umbrella','R','main',(0,0,0),1.)],p=dict(aR=(.55,-.9,6.2),aL=(-1.4,-1.2,5.4),kL='open',_arms=1))},livefx=[falling(['cat1','cat2','cat3','cat2','pup1','pup2','pup3'],(-16,16,-15,5),44,seed=4,keep=[(.6,-5,2.8),(-8,-16,7),(-3,-11,3)])],mood='grey',alone=1)),
 ('your mom said',home(K('mcu','mother',az=-14,h=.1,move='push',lens=38,amt=.4),dict(mother=mk('playful',.2,talk='lively',look=(-9,2,7))),clock=(8,5))),
 ('came true',moon(KA((-5,-17,3.0),(-4,-13.5,3.3),(4,20,11),(4,20,12),22),{'boyk':P((0,0),(-3,-12),'shocked',z=moonz(0,0),k=[(.45,.2,'g:shrug')])})),pre=.10,post=.35)
B('a02',('',home(K('ms',('boy','mother'),az=6,h=.5,move='push',lens=30,rel=0),dict(boy=P((-13,3.9),.1,'pouting',seat=2.65,p=TBL,look=(-13,1,4.5)),mother=P((-9.2,4.9),(-12,3),'stern',look='boy',p=dict(aR=(1.0,-1.6,5.6),kR='point',dR=(-.7,-.6,-.35),_arms=1)),),livefx=[put('platefood',(-12.9,2.0),3.98,(0,0,0),1.2)],clock=(13,10))),
 ('I mean',home(K('cu','mother',az=10,h=-.1,move='push',amt=.4),dict(mother=mk('mischievous',0.,look=(-9.4,1,7.6),k=[(.35,.2,'g:pointup')])),clock=(13,10))),post=.30)
MD_=(6.6,-5.6)
B('a03',('',den(K('mws','motherb' if 0 else 'mother',az=24,h=.6,move='push',lens=27,amt=.4),dict(mother=P(MD_,(-2,-1),'furious',look=(-1,1,3),g='hips',p=dict(mo=.7,mw=.27),yak=(0,1))),livefx=MESS,clock=(9,5))),post=.05)
B('a04',('',jungle(KA((-1.6,-10.6,5.4),(-1.9,-9.4,5.4),(.6,3.6,4.4),(.9,3.6,4.6),19),{'boyk':P((2.2,3.6),-.35,'shocked',seat=2.7,p=dict(aL=(-.9,-1.4,4.4),aR=(.9,-1.4,4.4),kL='claw',kR='claw',_arms=1))},livefx=JL+[still('tigpeek',(-7.6,-1.6),.45,0,.86),still('parrot',(-.8,6.0),-1.9,4.0,1.5)],clock=(9,6))),post=1.15)
B('a05',('',den(KA((-.2,8.4,7.4),(.8,8.2,7.0),(6.8,5.4,4.4),None,30),dict(boyk=bedk('content',look=(6,4,8),k=[(.6,.3,'f:smile')]),mother=P((5.2,3.3),(7.4,7.0),'loving',look='boyk',p=dict(cp=.34),touch=[dict(hand='R',who='boyk',at='forehead',on=(.15,1),t=.5)])),livefx=[covers()],mood='lamp',clock=(21,30))),post=.25)
B('a06',('',moon(K('ws','boyk',az=-26,h=1.4,move='pull',lens=24,amt=.5),{'boyk':P((0,0),(-6,-14),'embarrassed',z=moonz(0,0),loop='wave',p=dict(aR=(1.55,-.6,7.4),kR='open',_arms=1))})),post=1.25)
B('a07',('',arena(K('ws','boy',az=-18,h=.4,move='push',lens=24),{'boy':P((44,-4),(30,-14),'cheering',k=[(.05,.15,'g:up')],loop='dance'),'ply3':P((40.6,-1.8),(44,-4),'cheering',look='boy',g='up',loop='dance'),'ply4':P((47.6,-1.4),(44,-4),'laughing',look='boy',g='up'),'ply1':W((36,8),(41,1),'hyped','run')},livefx=[flashes()])),
 ('Until she says',home(K('mws','mother',az=158,h=.5,move='push',lens=30,amt=.4),dict(mother=P((-13.4,8.3),PI_,'tired',look=(-13.4,12,5),p=dict(cp=.16,aL=(-.45,-1.5,4.4),aR=(.45,-1.5,4.4),_arms=1))),mood='night',clock=(21,40))),
 ('The same six',home(K('cu','mother',az=-26,h=.0,move='push',amt=.4),dict(mother=P((-13.4,8.3),2.0,'tired',look=(-6,2,6),k=[(.5,.3,'f:sad')])),mood='night',clock=(21,41))),
 ('And a clock',home(K('ms',(17.0,11.6,11.4),az=-10,h=-1.4,move='push',lens=40,k=.62,amt=.4),{},mood='night',clock=(21,42),dof=0,alone=1)),post=.45)
B('a08',('',lane(K('ms',('boy','mother'),az=8,h=.3,move='hand',lens=36,rel=0),{'boy':P((-7.4,4.4),(-4.6,4.6),'panicked',look='mother',p=dict(cp=.10),touch=[dict(hand='R',who='mother',at='cheek',side=-1,off=(.55,-.5,-.12),on=(0,1))]),'mother':P((-4.5,4.6),(-7.4,3.6),'surprised',look='boy')})),
 ('And by tomorrow',home(K('ms','boy',az=22,h=.6,move='push',lens=36),dict(boy=P((9.4,7.9),0,'tearful',seat=2.55,look=(9.4,6.2,4),hold=[('sweater','LR',('main','other'),(0,0,0),1.)],p=dict(aL=(-.5,-1.5,4.0),aR=(.5,-1.5,4.0),_arms=1))),mood='night',clock=(3,0))),
 ('just one more time',lantern(KA((-6.4,-4.2,6.4),(-5.6,-4.6,6.3),(2.0,-6.2,5.6),None,25),{'motherb':ml('sad',p=dict(aR=(.7,-1.7,5.2),kR='open',_arms=1)),'boy':bl('tearful',p=dict(aL=(-.7,-1.7,5.0),kL='open',_arms=1))},ghost=dict(motherb=.68),glow=.42,livefx=LAMPF)),post=.85)
# ================================================================ b: fourteen candles
B('b01',('',lane(KA((-24,-19,8.5),(-19,-16,8.0),(-2,12,10.5),(-3,12,9.4),24),{**across(2,2),'salt':W((14,-5),(8,-5),'content',z=.3,bg=1)},mood='night',livefx=[moving.drive('car2',(30,-10.4),(-10,-10.4))],alone=1)),
 ('One cake',home(K('xws',(-10.4,2.4,5.2),az=20,h=3.0,move='crane',lens=23),{**FAM(),'boy':bday('happy',look=(-9,1,5)),'mother':P((-5.6,2.6),(-9,3),'loving',look='boy')},livefx=party(),**EVE)),
 ('Fourteen candles',home(K('ms',(-8.95,1.6,6.4),az=-16,h=.8,move='push',lens=44,k=.86),{'boy':bday('amazed',look=(-8.9,1.1,5.5)),**{k:x for k,x in FAM().items() if k!='sister'}},livefx=party(),**EVE)),
 ('already arguing',home(K('ms',('boy','mother'),az=-10,h=.3,move='push',lens=34,rel=0),{'boy':bday('annoyed',look='mother'),'mother':P((-6.0,3.6),(-9,3.6),'stern',look='boy',talk='lively'),**{k:x for k,x in FAM().items() if k!='sister'}},livefx=party(),**EVE)),post=.35)
SLV=dict(aR=(.62,-2.25,4.35),kR='relax',dR=(-.1,-1,-.1),aL=(-.8,-1.7,4.3),kL='flat',cp=.34,_arms=1)
B('b02',('',home(K('mcu','mother',az=2,h=.1,move='push',rel=0),{'mother':P((-5.9,5.0),(-9,3.0),'worried',look='boy',talk='lively'),'boy':bday('happy',look=(-8.9,1.1,5.5)),'father':FAM()['father']},livefx=party(),**EVE)),
 ("You'll burn",home(K('ms',(-8.8,2.2,5.4),az=-24,h=.8,move='push',lens=40,k=.9),{'boy':bday('concentrating',look=(-8.9,1.1,5.4),p=SLV),'father':FAM()['father']},livefx=party(),**EVE)),post=.30)
B('b03',('',home(K('cu','boy',az=-12,h=.1,move='push',amt=.3),{'boy':bday('unimpressed',look=(-9.6,-1,11.5),p=dict(TBL,ht=.14),k=[(.3,.25,dict(hl=.18))]),'father':FAM()['father']},livefx=party(),**EVE)),
 ('And your sleeve',home(K('ms','boy',az=-16,h=.3,move='hand',lens=36),{'boy':bday('shocked',p=dict(aR=(1.0,-1.5,6.0),kR='open',dR=(.1,-.3,1),aL=(-1.2,-1.0,5.2),kL='open',_arms=1),look=(-7.6,1.6,6.4),k=[(.4,.12,'f:terror')]),'father':P((-13,3.9),.2,'shocked',seat=2.65,look='boy'),'mother':P((-5.6,3.6),(-9,3.6),'unimpressed',look='boy')},livefx=party()+[onhand('boy',1,.60,off=(-.1,-.55,-.1))],**EVE)),post=.75)
B('b04',('',home(K('mcu','mother',az=14,h=-.1,move='push',amt=.45,lens=44),{'mother':P((-5.7,3.2),(-9,1.2),'unimpressed',look=(-9,0,6.6),g='hips',k=[(.6,.3,dict(ht=.12))]),'father':FAM()['father']},livefx=party(),**EVE)),
 ('You know',home(K('mcu','boy',az=-14,h=.1,move='still'),{'boy':bday('embarrassed',look='mother',p=dict(aR=(.7,-1.4,5.0),kR='relax',_arms=1)),'mother':P((-5.6,3.6),(-9,3.6),'unimpressed',look='boy'),'father':P((-13,3.9),.2,'laughing',seat=2.65,look='boy')},livefx=party()+[onhand('boy',1,.3,lambda q,t:0.,smoke=.6)],**EVE)),post=.40)
B('b05',('',home(K('ms','boy',az=10,h=.2,move='push',lens=36),{'boy':bday('annoyed',look='mother',p=dict(aL=(-1.4,-1.2,5.4),aR=(1.4,-1.2,5.4),kL='open',kR='open',dL=(-.4,-.5,.7),dR=(.4,-.5,.7),_arms=1),yak=(0,.9)),'mother':P((-5.6,3.6),(-9,3.6),'smug',look='boy'),'father':FAM()['father']},livefx=party()+[onhand('boy',1,.3,lambda q,t:0.,smoke=.3)],**EVE)),
 ('Happy',home(K('mcu','mother',az=22,h=.0,move='push'),{'mother':P((-5.7,3.2),(-9,2.4),'smug',look=(-9,1.5,6.6)),'boy':bday('grumpy',look='mother'),'father':FAM()['father']},livefx=party(),**EVE)),post=.55)
out_=lambda i,q,t: 1. if q<.40+.012*i else -min(1.,(q-.40-.012*i)*2.2) if q<.98 else 0.
BLOW=dict(cp=.36,mo=.22,mw=.10,ms=0,aL=(-.8,-1.7,4.4),aR=(.8,-1.7,4.4),kL='flat',kR='flat',_arms=1)
B('b06',('',home(K('ms',(-8.95,2.2,5.6),az=-30,h=.5,move='push',lens=40),{'boy':bday('focused',look=(-8.9,1.0,5.6),p=BLOW),'father':P((-13,3.9),.2,'cheering',seat=2.65,look='boy',loop='clap')},livefx=party(out_),**EVE)),
 ('All fourteen',home(K('mcu',(-8.9,1.4,5.9),az=12,h=.7,move='push',lens=48),{'boy':bday('proud',look=(-8.9,1,5)),'father':FAM()['father']},livefx=party(lambda i,q,t:-min(1.,.15+q*.8)),**EVE)),post=.5)
B('b07',('',home(K('mcu',(-8.9,1.4,6.0),az=-20,h=.6,move='push',lens=50,amt=.4),{'boy':bday('happy',look='mother'),'father':FAM()['father']},livefx=party(lambda i,q,t:max(0.,min(1.25,(q-.30-.03*i)*5))),**EVE)),
 ('Nobody',home(K('ws',(-9.2,2.6,5.2),az=-26,h=1.8,move='pull',lens=24),{**FAM(sister=P((-12.6,-2.6),(-9,1),'excited',look='father',loop='clap'),father=P((-13,3.9),.3,'laughing',seat=2.65,look='sister')),'boy':bday('laughing',look='father'),'mother':P((-5.6,2.6),(-9,3),'loving',look='boy')},livefx=party(lambda i,q,t:1.25),glows=[((-8.9,1.15,5.9),(1.,.78,.40),1.4)],**EVE)),post=.85)
# ================================================================ c: a jungle
M7=dict(clock=(7,0))
B('c01',('',den(KA((-8.6,-9.6,8.0),(-7.2,-7.6,7.4),(2.6,5.4,3.6),(3.4,5.8,3.8),21),dict(boyk=bedk('asleep')),livefx=MESS+[covers()],**M7)),
 ("You are never",den(KA((5.0,2.6,9.0),(5.4,3.2,8.4),(6.6,6.9,3.2),None,34),dict(boyk=bedk('asleep',loop='snore',p=dict(aL=(-1.5,-.8,5.4),aR=(1.3,-.8,6.4),kL='relax',kR='relax',ht=.4,_arms=1))),livefx=[covers()],**M7)),post=.35)
B('c02',('',home(K('ms','mother',az=-20,h=.2,move='push',lens=36,amt=.35),dict(mother=P((-6.8,5.6),(4,-4),'shout',look=(6,-3,9),p=dict(aL=(-1.15,-1.0,6.35),aR=(1.15,-1.0,6.35),kL='flat',kR='flat',dL=(.35,-.35,.9),dR=(-.35,-.35,.9),_arms=1)),father=P((-9,3.9),0,'startled',seat=2.65,look='mother',hold=[('cup','R','main',(0,0,90),1.)],p=dict(aR=(.5,-1.6,5.0),_arms=1))),clock=(7,1))),post=.25)
B('c03',('',den(KA((6.0,3.4,8.8),(6.3,3.9,8.2),(7.2,6.9,3.5),None,44),dict(boyk=bedk('smirk',p=dict(aL=(-1.1,-.75,4.4),aR=(1.1,-.75,4.4),ht=.2,_arms=1),k=[(.55,.12,'f:confused'),(.78,.12,'f:worried')])),livefx=[covers()],**M7)),post=.45)
FT=(6.75,3.05)
grow_=lambda n,at,q0,q1,s: (lambda T,sh_,u,q,t: T.P.t.put(n,Matrix.Translation((*at,.02))@Matrix.Diagonal((1,1,max(.05,min(1,(q-q0)/(q1-q0))),1)),s) if q>q0 else None)
B('c04',('',den(K('cu',(6.9,3.1,1.5),az=-24,h=1.1,move='push',lens=44,k=1.1),dict(boyk=edgek('confused',look=(6.8,3.0,.6))),livefx=[grow_('root1',FT,-.1,.75,1.05)],**M7)),
 (.62,den(K('mcu','boyk',az=-10,h=.2,move='push'),dict(boyk=edgek('worried',look=(6.8,2.6,.6),p=dict(cp=.18),k=[(.45,.12,'f:shocked')])),livefx=[grow_('root1',FT,-1,0,1.05)],**M7)),post=.45)
def dragged(T,sh_,u,q,t):
    c=T.C['boyk']; x,y=c.root.matrix_world.translation.xy; g=.35*math.sin(t*9)*(.5+.5*math.sin(t*3)); T.P.t.put('bedp',M_((x-6.9,y+3.4,.12+.18*abs(math.sin(t*7.4))),(1.5*math.sin(t*9),2.2*math.sin(t*7.4),-24+3*math.sin(t*5))),.92); T.P.t.put('root1',M_((x-.45,y+.25,0)),1.05)
    for i in range(5): f=i/4; T.P.t.put('rootl',M_((x-.5-1.75*f,y+.3+.85*f,.45+.12*math.sin(i*2)),(0,90,154)),1.)
import things
things.BUILD['rootl']=lambda:[things.rod([(0,0,-.65),(.12,.05,-.1),(-.06,-.04,.65)],.13,'rootb',.7,8),things.rod([(.12,.1,-.6),(-.10,.08,0),(.10,-.1,.6)],.08,'rootb',.5,7)]
B('c05',('',den(KA((-7.8,-10.4,6.2),(-6.8,-11.0,5.8),(-1.4,.2,3.4),(2.6,-2.0,3.6),21,e='l'),dict(boyk=W((-1.6,-3.6),(3.6,-5.6),'panicked',walk='heavy' if 0 else 'tired',p=dict(aL=(-1.6,-1.2,6.2),aR=(1.6,-1.2,6.2),kL='open',kR='open',_arms=1))),livefx=[dragged],**M7)),post=.80)
B('c06',('',den(K('mws','mother',az=20,h=.5,move='pull',lens=26),dict(mother=W((10.2,-7.0),(6.6,-6.0),'curious',stop=1,look=(-2,0,2),k=[(.6,.2,'f:unimpressed')])),livefx=MESS,**M7)),
 ('the socks',den(K('cu',(-1.4,-3.4,.4),az=-18,h=1.7,move='push',lens=40),{},livefx=MESS,alone=1,**M7)),('The plates',den(K('cu',(-3.4,-.2,.4),az=-30,h=2.0,move='push',lens=44),{},livefx=MESS,alone=1,**M7)),
 ('The three',den(K('cu',(-6.95,6.2,.9),az=-14,h=.9,move='push',lens=40),{},livefx=MESS,alone=1,**M7)),
 ('And she says',den(K('cu','mother',az=12,h=.1,move='push',amt=.45),dict(mother=P((6.6,-5.8),(-2,-1),'annoyed',look=(-1,1,3.5),k=[(.35,.3,dict(cp=-.10,hp=-.12)),(.5,.3,'f:furious')])),livefx=MESS,**M7)),post=.25)
B('c07',('',den(K('mcu','mother',az=-8,h=-.35,move='push',amt=.6,lens=34),dict(mother=P((6.6,-5.8),(-2,-2),'furious',look=(-1,-1,5),yak=(0,1),p=dict(mo=.75,mw=.27,aL=(-1.12,-.35,4.25),kL='fist',dL=(.8,.2,-.4),eL=(-1,.5,.2),aR=(1.25,-1.9,5.7),kR='point',dR=(-.2,-1,-.1),_arms=1))),livefx=MESS,**M7)),post=.20)
B('c08',('',jungle(K('ms','boyk',az=-24,h=.4,move='push',lens=30),{'boyk':P((-1.0,-1.4),(-7,-8),'shocked',look=(-4,-4,9),k=[(.45,.25,'f:scared')],p=dict(aL=(-.95,-1.2,5.4),aR=(.95,-1.2,5.4),kL='claw',kR='claw',_arms=1))},livefx=JL+[still('parrot',(-.8,6.0),-1.9,4.0,1.5)],clock=(7,6))),
 ('something growls',jungle(KA((4.4,-6.2,3.8),(3.4,-6.0,3.7),(-5.0,-5.0,4.0),None,34),{},livefx=[lambda T,sh_,u,q,t:T.P.t.put('tigpeek' if q<.62 else 'tigroar',M_((-7.9+1.3*min(1,q*1.8),-5.0,-.35),(0,0,2)),.88)],alone=1,clock=(7,6))),post=.75)
B('c09',('',jungle(KA((1.4,-10.8,4.9),(5.6,-10.6,5.0),(-5.2,-1.4,4.7),(2.8,-3.4,5.0),21,e='l'),{'boyk':W((-6.4,-.6),(4.2,-4.0),'terror','run')},livefx=JL+[tigerrun((-15.5,1.6),(-3.6,-1.6),.86)],clock=(7,7))),
 ('You run past',jungle(KA((2.6,-10.8,4.6),(2.0,-11.0,4.8),(5.4,0,5.2),(6.4,-3.4,5.0),25,e='l'),{'boyk':W((1.8,2.0),(6.0,-5.4),'panicked','run')},livefx=JL,clock=(7,7))),
 ('You have',jungle(KA((-8.4,2.0,5.4),(-7.4,1.4,5.8),(8,-2.0,5.4),(8,-2,6.0),24),{'boyk':P((3.6,-3.4),(7.6,-1.0),'amazed',look=(9,-1.5,8.5))},livefx=JL+[still('parrot',(-.8,6.0),-1.9,4.0,1.5)],clock=(7,7))),post=.40)
VN=[put('blade',(19.7,y),z,(rx,0,rz),s_) for y,z,rx,rz,s_ in((-6.0,1.0,0,200,.8),(-5.9,3.4,0,170,.6),(-11.1,.5,0,160,.95),(-11.0,2.6,0,195,.7),(-9.6,10.2,160,175,.7),(-7.4,10.3,200,190,.8),(-8.6,.1,0,180,.7))]
things.BUILD['banl']=lambda:[(things.sheet(np.stack([np.stack([.0+a*np.array([-.42,0,.42])*w,np.full(3,-.0),np.full(3,0.)],1)+np.array([x,0,z]) for x,z,w,a in((.0,0,.3,1),(.5,.9,1.,1),(1.2,1.5,1.2,1),(2.0,1.5,.9,1),(2.7,1.1,.1,1))]),.05),'leaf2',None,.7),(things.sheet(np.stack([np.array([[x,-.42*w,z],[x,0,z+.1],[x,.42*w,z]]) for x,z,w in((.0,.2,.3),(.4,1.3,1.),(.9,2.2,1.2),(1.5,2.7,.9),(2.2,2.7,.1))]),.05),'leaf2',None,.7)]
shk=lambda q,t:.05*math.sin(t*41)*max(0,math.sin(t*5.2))**2
B('c10',('',home(K('ws','boyk',az=8,h=.2,move='push',lens=26,rel=0) if 0 else KA((8.6,-10.6,4.6),(10.0,-10.2,4.8),(18.4,-8.5,4.8),(18.6,-8.5,5.0),24),dict(boyk=P((18.6,-8.5),BR,'panicked',pant=1,look=(8,-9,5),p=dict(cp=-.10,aL=(-1.5,.35,4.6),aR=(1.5,.35,4.6),kL='flat',kR='flat',_arms=1))),livefx=VN,clock=(7,9))),
 ('And your mom',home(K('mcu','mother',az=-12,h=.1,move='push'),dict(mother=P((13.4,-6.6),(18.4,-8.6),'neutral',look='boyk',hold=[('cup','R','main',(0,0,90),1.)],p=dict(aR=(.5,-1.6,5.3),_arms=1),talk=None),boyk=P((18.6,-8.5),BR,'panicked',look='mother',p=dict(aL=(-1.5,.35,4.6),aR=(1.5,.35,4.6),kL='flat',kR='flat',_arms=1))),clock=(7,9))),post=.90)
# ================================================================ d: words that go wrong
BF=dict(clock=(8,0)); KSS=dict(f='tongueout')
FACE_=dict(tongue=1.) if 0 else {}
B('d01',('',home(K('ws',(-11,2.0,5.0),az=-22,h=1.3,move='push',lens=25),dict(boy=P((-13,3.9),0,'grumpy',seat=2.65,p=TBL,look=(-13,0,5)),father=P((-9,3.9),0,'content',seat=2.65,look=(-9,1,4.5),hold=[('cup','R','main',(0,0,90),1.)],p=dict(aR=(.5,-1.6,5.0),_arms=1)),sister=P((-15.8,1.2),(-12,2),'happy',look='boy'),mother=P((-6.0,7.4),(-11,3),'neutral',look='boy')),livefx=[put('platefood',(-13,2.1),3.98,(0,0,0),1.2),put('platefood',(-9,2.2),3.98,(0,0,0),1.2),put('platefood',(-9,.2),3.98,(0,0,0),1.2),steam((-9.4,2.6),5.6,7,.6)],**BF)),
 ('You just',home(K('cu','boy',az=4,h=.0,move='push',amt=.5),dict(boy=P((-13,3.9),0,'unimpressed',seat=2.65,look=(-13,-3,6.6),k=[(.28,.10,'f:tongueout')],p=dict(TBL,ht=.12))),**BF)),post=.55)
B('d02',('',home(K('mcu','mother',az=14,h=.1,move='push',rel=0),dict(mother=P((-8.6,6.6),(-12.6,3.6),'stern',look='boy',hold=[('ladle','R','main',(0,0,0),1.)],p=dict(aR=(1.1,-1.5,5.9),_arms=1)),boy=P((-13,3.9),0,'tongueout',seat=2.65,p=TBL,look='mother')),**BF)),post=.25)
B('d03',('',home(K('cu','boy',az=-6,h=.0,move='push',amt=.25,lens=52),dict(boy=P((-13,3.9),0,'tongueout',seat=2.65,look=(-13,-3,6.6),p=dict(TBL,ht=.12),steady=1,k=[(.55,.12,dict(bh=.9,ba=-.6)),(.6,.12,dict(gx=.6)),(.8,.12,dict(gx=-.6))])),**BF)),post=1.0)
GAL=.22
B('d04',('',yard(KA((-26.0,35.4,5.2),(-25.0,35.2,5.3),(-8,35,5.0),(-9,35,5.0),28),{'boy':W((-13,34.6),(-16.4,34.6),'tongueout',z=GAL,steady=1),'stu3':P((-10.6,38.6),-1.2,'giggling',z=GAL,look='boy'),'stu0':P((-8.0,38.8),-1.2,'laughing',z=GAL,look='boy'),'stu6':W((-4,35.6),(-8,36.2),'curious',z=GAL,look='boy'),'kidA':P((-12.6,31.6),-1.9,'surprised',z=GAL,look='boy'),'stu9':W((4,33),(0,33),'happy',z=GAL)})),
 ('It stays like that in math',klas(K('ms','boy',az=-6,h=.3,move='push',lens=32),{**lesson(3,skip=[(1,0)]),**pupil('boy',1,0,'tongueout',look=(-1.5,12.6,7),steady=1)},clock=(9,40))),
 ('And of course',yard(KA((8.8,5.4,8.4),(7.8,6.2,8.2),(-.4,20.0,5.2),None,28),{'late':P((.9,10.6),PI_,'smile',look='boy',p=dict(cp=.16,aR=(.6,-1.5,6.0),kR='grip',_arms=1)),**{k:P((-7.5+i*2.5,20.0),0,('smile','happy','grin','smile','happy','smile')[i],look=(0,10,6)) for i,k in enumerate(('kidA','stu1','boy','stu3','kidB','stu5'))},**{k:P((-8.7+i*2.7,23.0),0,('smile','happy','smile','grin','smile','happy','smile')[i],z=1.5,look=(0,10,6)) for i,k in enumerate(('stu0','stu2','stu7','stu4','stu9','stu6','stu8'))},'boy':P((-2.5,20.0),0,'tongueout',look=(0,10,6),steady=1)},livefx=[still('photocam',(0,12.2),PI_,0,.98),put('bench',(-5.0,23.0),0,(0,0,0),1.),put('bench',(1.5,23.0),0,(0,0,0),1.),put('bench',(6.8,23.0),0,(0,0,0),1.)])),
 ('school photo',yard(K('mcu','boy',az=0,h=.0,move='push',amt=.3,rel=0,lens=42),{**{k:P((-7.5+i*2.5,20.0),0,('smile','happy','grin','smile','happy','smile')[i],look=(0,10,6)) for i,k in enumerate(('kidA','stu1','boy','stu3','kidB','stu5'))},**{k:P((-8.7+i*2.7,23.0),0,'smile',z=1.5,look=(0,10,6)) for i,k in enumerate(('stu0','stu2','stu7','stu4','stu9'))},'boy':P((-2.5,20.0),0,'tongueout',look=(-2.5,8,6),steady=1)},livefx=[lambda T,sh_,u,q,t:T.glows.append(((-2.5,12,7.),(1,1,1),22*max(0,1-abs(q-.62)/.09)))])),post=.85)
# the square eyes
things.BUILD['sqeye']=lambda:[(things.bx3((s_*.40,0,0),(.56,.16,.56),.05),'eyew',None,.8) for s_ in(-1,1)]+[(things.bx3((s_*.40+.06,-.10,-.02),(.24,.06,.24),.02),'black',None,.0) for s_ in(-1,1)]+[(things.bx3((s_*.40-.02,-.15,.08),(.09,.03,.09),.01),'white',None,.0) for s_ in(-1,1)]
SQ=onhead('sqeye','boy',(0,-.93,-.02),(0,0,0),1.12); SOFA=dict(mood='lamp',clock=(18,40))
ph_=lambda f='bored',**k: P((8.6,7.9),0,f,seat=2.55,**{**dict(look=(8.8,6.0,5.0),hold=[('phone1','R','main',(0,0,180),1.)],p=dict(aR=(.35,-1.6,4.05),aL=(-.7,-1.3,4.0),kL='relax',_arms=1)),**k})
B('q01',('',home(K('ws',(9.6,7.2,4.8),az=-16,h=1.4,move='push',lens=25),dict(boy=ph_(),sister=P((11.6,7.9),0,'happy',seat=2.55,look=(11,2,4),hold=[('teddy','LR',('main','other'),(0,0,0),.8)] if 0 else [])),**SOFA)),
 ('Stop staring',home(K('mcu','mother',az=22,h=.1,move='push',rel=0),dict(mother=P((3.3,7.8),(8.6,6.4),'stern',look='boy',talk='lively'),boy=ph_()),**SOFA)),
 ("You'll get",home(K('mcu','boy',az=-8,h=.1,move='push',lens=42),dict(boy=ph_('unimpressed',k=[(.45,.2,dict(hl=.16))])),**SOFA)),post=.25)
B('q02',('',home(K('cu','boy',az=4,h=.0,move='push',amt=.45,lens=50),dict(boy=ph_('neutral',look=(8.7,2,7.4),steady=1,p=dict(aR=(.7,-1.3,4.4),aL=(-.7,-1.3,4.2),oL=.02,oR=.02,bh=.9,_arms=1))),livefx=[SQ],**SOFA)),post=.80)
def pixels(T,sh_,u,q,t):
    """the world as he sees it now: everything built of cubes"""
    r=random.Random(5)
    for i in range(44):
        x,y=r.uniform(-15,17),r.uniform(-7,9.5); s_=r.choice((.8,1.1,1.4,1.8)); k=i%6; T.P.t.put('cub%d'%k,M_((x,y,s_/2+(.10 if y>-2 else .32)+(s_*.9 if i%5==0 else 0)+(.25 if int(t*3+i)%5==0 else 0)),(0,0,0)),s_)
for j_,c_ in enumerate(('leaf2','baly','balr','balb','leafg','cream2')): things.BUILD['cub%d'%j_]=(lambda c_:lambda:[(things.bx3((0,0,0),(1,1,1),.03),c_,None,.8)])(c_)
B('q03',('',lane(KA((-13,-15,8.5),(-10,-14.5,7.6),(1,-1,4.6),(2,-1,4.8),23),{'boy':P((-1.6,-4.8),(-5,-14),'confused',z=.30,look=(-6,-12,6),steady=1,p=dict(oL=.02,oR=.02),g='shrug')},livefx=[pixels,SQ,moving.drive('car1',(30,-10.4),(12,-10.4))],alone=1)),
 ('An old one',lane(K('mcu','boy',az=8,h=.1,move='push'),{'boy':P((-1.6,-4.8),(-5,-14),'neutral',z=.30,look=(-3,-13,7),steady=1,p=dict(oL=.02,oR=.02,ms=-.3),k=[(.4,.2,dict(ht=.2))])},livefx=[SQ,pixels],alone=1)),post=.50)
PV=.30
B('d05',('',lane(K('ms','mother',az=-10,h=.3,move='push',lens=34,amt=.35),{'mother':P((-4,8.6),0,'shout',z=PORCH,look=(4,-6,5),hold=[('scarf','L','main',(0,0,0),1.)] if 0 else [],p=dict(aR=(1.5,-1.3,7.0),kR='open',aL=(-.7,-1.5,5.2),kL='fist',_arms=1))})),
 ('Where is',lane(K('mws','boy',az=14,h=.4,move='follow',lens=30),{'boy':W((-3.8,-3.6),(3.2,-4.8),'annoyed',z=PV,k=[(.4,.3,dict(ht=.2))]),**folk(5,(6,24,-6,-3.6),4,.4,[(x,-4.6) for x in range(-6,8,2)])},livefx=[cars(3)])),
 ("You're going",lane(K('cu','mother',az=6,h=.1,move='push',amt=.45),{'mother':P((-4,8.4),0,'worried',z=PORCH,look=(4,-6,5),k=[(.4,.15,'f:shout')])})),post=.12)
ICE=lambda x=3.4,y=-4.8,z=PV: still('iceb',(x,y),.12,z-.05,.92)
B('d06',('',lane(K('mws','boy',az=-14,h=.3,move='push',lens=32,amt=.3),{'boy':P((3.4,-4.8),(0,-14),'shocked',z=PV,steady=1,noblink=1,p=dict(aL=(-1.35,-1.2,4.6),aR=(1.35,-1.0,5.4),kL='open',kR='open',fL=(-.5,-.7,0),fR=(.5,.6,0),_arms=1)),**folk(5,(8,24,-6,-3.6),4,.4,[(3.4,-4.8)])},livefx=[ICE(),cars(3)],ghost={'iceb':.52})),post=1.05)
B('d07',('',lane(KA((1.6,2.6,9.4),(2.4,3.4,9.8),(1.6,-11,4.0),(3.4,-11,4.0),23),{'boy':P((3.4,-10.0),(1,-2),'shocked',z=0,steady=1,p=dict(aL=(-1.35,-1.2,4.6),aR=(1.35,-1.0,5.4),kL='open',kR='open',fL=(-.5,-.7,0),fR=(.5,.6,0),_arms=1)),'uncle0':P((10.4,-20.8),(3,-10),'confused',z=PV,look='boy'),'tiny':P((13.2,-20.6),(3,-10),'giggling',z=PV,look='boy')},livefx=[ICE(3.4,-10.0,0.),busround(-46,46,3.4,.42)],ghost={'iceb':.52})),post=.55)
PUD=lambda at,s=1.: put('puddle',at,PV+.01,(0,0,0),s)
things.COL['pudl']='#8FC4DC'; things.BUILD['puddle']=lambda:[(things.blob((0,0,0),(2.6,1.7,.05),None,8,34),'pudl',None,.25),(things.blob((1.9,.7,0),(1.0,.7,.05),None,8,24),'pudl',None,.25)]
B('d08',('',lane(K('ms','boy',az=-12,h=.3,move='push',lens=34),{'boy':P((-6.4,-4.7),(-4,-14),'tired',z=PV,look=(-6,-8,4),p=dict(cp=.12,aL=(-1.5,-.6,4.4),aR=(1.5,-.6,4.4),kL='open',kR='open',_arms=1)),'mother':P((-2.6,-3.4),(-6,-5),'gentle',z=PV,look='boy')},livefx=[PUD((-6.4,-4.9)),cars(6)])),
 ('she looks up',lane(K('mcu','mother',az=-10,h=-.5,move='push'),{'mother':P((-2.6,-3.4),(-6,-7),'curious',z=PV,look=(-4,-9,20),look0='boy',turn=.05,k=[(.35,.3,'f:smile')])},mood='grey')),
 ('You jump',lane(K('ms','boy',az=-60,h=.0,move='follow',lens=30),{'boy':W((-9.6,-6.0),(-5.4,-4.2),'terror','run',z=PV,look='mother',p=dict(aR=(.8,-2.2,7.0),kR='open',aL=(-.8,-2.1,6.4),kL='open',_arms=1)),'mother':P((-2.4,-3.5),(-6,-7),'smile',z=PV,look=(-4,-9,20))},mood='grey',slow=.5)),
 ("But you're",lane(K('mcu',('boy','mother'),az=8,h=.1,move='hand',lens=38,rel=0),{'boy':P((-5.4,-3.6),(-2.6,-3.4),'panicked',z=PV,look='mother',p=dict(cp=.10),touch=[dict(hand='R',who='mother',at='cheek',side=-1,off=(.55,-.5,-.12),on=(-.6,1))]),'mother':P((-2.5,-3.4),(-5.4,-4.4),'happy',z=PV,look=(-4,-9,16))},mood='grey')),post=.25)
RNC=['cat1','cat2','cat3','cat1','cat2','cat3','pup1','pup2','pup3']
B('d09',('',lane(K('mcu','mother',az=12,h=-.5,move='push',amt=.4),{'mother':P((-2.4,-3.5),(-5.0,-9.0),'happy',z=PV,look=(-3,-9,20),p=dict(aR=(1.1,-1.6,6.0),kR='flat',dR=(.2,-.9,.2),_arms=1),talk=None),'boy':P((-5.4,-4.0),(-4,-12),'terror',z=PV,look=(-3,-9,20))},mood='grey')),post=.30)
UMB=dict(hold=[('umbrella','R','main',(0,0,0),1.)],p=dict(aR=(.55,-.9,6.2),aL=(-1.4,-1.2,5.4),kL='open',_arms=1))
B('d10',('',lane(KA((-22,-22,10),(-18,-20,8.4),(0,-4,9.0),(0,-3,7.6),23),{'mother':P((-2.4,-3.5),(-5,-9),'amazed',z=PV,look=(-3,-9,16)),'boy':P((-5.8,-4.4),(-6,-12),'panicked',z=PV,look=(-3,-9,16),p=dict(aL=(-1.2,-.7,7.6),aR=(1.2,-.7,7.6),kL='flat',kR='flat',_arms=1)),'uncle0':W((14,-4.6),(24,-4.6),'panicked','run',z=PV),'aunty0':W((8,-21.6),(18,-21.6),'terror','run',z=PV)},livefx=[falling(RNC,(-26,26,-20,6),64,seed=2,h=38,keep=[(-4,-4,4.6),(-20,-21,8),(-14,-15,4)])],mood='grey')),
 ('Nineteen',lane(K('ws','boy',az=16,h=.4,move='hand',lens=26,drop=2.6,k=.9),{'boy':P((-5.8,-4.6),(-9,-14),'scared',z=PV,look=(-8,-9,12),**UMB),'cloth':None} if 0 else {'boy':P((-5.8,-4.6),(-9,-14),'scared',z=PV,look=(-8,-9,12),**UMB)},livefx=[falling(RNC,(-18,10,-9,4),34,seed=7,h=30,keep=[(-5.8,-4.6,3.8),(-8,-11,4)]),still('cat3s',(-9.4,-5.4),-1.6,PV,.95),still('dogsit',(-2.4,-5.6),-1.8,PV,1.05)],mood='grey')),
 ('And one',lane(K('mcu','boy',az=-8,h=.45,move='push',lens=40,drop=-.55,k=1.12),{'boy':P((-5.8,-4.6),(-6,-14),'startled',z=PV,look=(-6,-12,9.5),k=[(.35,.12,'f:closed'),(.55,.2,'f:unimpressed')])},livefx=[lambda T,sh_,u,q,t:onhead('kitten','boy',(0,0,1.0+7*max(0,.34-q)/.34),(0,0,-90),.72)(T,sh_,u,q,t)],mood='grey')),post=.70)
exec(open(os.path.dirname(os.path.abspath(__file__))+'/shots2.py').read())
START=0; END=T[0]; KEY=set(); HITS=[]
if __name__=='__main__': print(len(SHOTS),'shots',round(END,1),'s')
