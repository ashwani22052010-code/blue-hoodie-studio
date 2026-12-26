"""Har Jhooth Par Ek Inch: every shot. Sizes are in inches of 60 (IN). Continuity: he is 60 on Monday, 36 that night, 24 Tuesday evening, 7 Wednesday, 2 after the big lie, 1 at the table, then back to 60."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film; from film import *; from setups import cam,SU
PI_=math.pi; IN=lambda n:n/60.
def Z(st,su,mood,cast,**k): return dict(set=st,su=su,mood=mood,cam=('abs',),cast=cast,lib=1,**k)
mk=lambda st,md: (lambda su,cast,mood=md,**k: Z(st,su,mood,cast,**k))
K,H,B,C,O,S,R,M=mk('kit','day'),mk('hall','day'),mk('bed','day'),mk('cls','day'),mk('cor','day'),mk('str','day'),mk('roof','dark'),mk('mela','dusk')
KN=lambda su,c,**k: K(su,c,mood='lamp',**k); HN=lambda su,c,**k: H(su,c,mood='night',**k); BL=lambda su,c,**k: B(su,c,mood='lamp',**k); MD=lambda su,c,**k: M(su,c,mood='day',**k)
def beat3(line,shots,pre=.10,post=.38,**k): beat(line,shots,pre=pre,post=post,**k)
N=beat3
def put(name,loc,e=(0,0,0),s=1.):     # a thing that stands in the shot
    def f(T,sh,u,q,t): T.P.t.put(name,Matrix.Translation(Vector(loc))@Euler(tuple(math.radians(x) for x in e)).to_matrix().to_4x4(),s)
    return f
def fxs(*L): return list(L)
FL=(-90,0,0)
# ------------------------------------------------------------------ who stands where
seat=dict(b='stand',pose='sitting',empty=1)
MS=(1.8,4.9)                                   # mother's chair
def mum(f='warm',**k): return P(MS,k.pop('rot',0),f,**{**seat,'z':1.0,**k})
def tb(x,y,n,f='worried',rot=0,**k): return P((x,y),rot,f,z=4.2,sc=IN(n),**k)      # somebody small on the table
LX=lambda *a,**k: dict(k=list(a[0]) if a else [],**k)
TR=lambda y,n,f,mv='run',**k: dict(at=(-5.0,y),to=(2.2,y),rot=None,b='stand',k=[],f=f,sc=IN(n),**({'mv':mv} if mv else {}),**k)
TE=lambda n,f,**k: dict(at=(-2.7,-.95),to=(1.0,-.95),rot=None,b='stand',k=[],f=f,sc=IN(n),z=4.2,mv='run',**k)
# ================================================================== 1. THE HOOK
N('a01',[(1.,KN('mA',dict(boy=tb(-1.62,-.72,2,'scared',.25,g='scared',k=[(.30,.4,dict(hp=-.38,gy=1.)),(.34,.3,'f:amazed')])))),(1.1,KN('mD',dict(boy=tb(.0,-.8,2,'nervous',0,gaze=1.4)))),(1.,KN('front',dict(mother=P((-3,6.6),PI_*.9,'worried'))))],pre=.5)
N('a02',[(1.,KN('mB',dict(mother=mum('worried',gaze=1.6),boy=tb(-.12,-1.25,2,'shout',PI_*.9,g='up',loop='wave')))),(1.,KN('mC',dict(boy=tb(.27,-.8,2,'shout',.1,g='up',yak=(0,1),k=[(.72,.2,'f:tearful g:rest')]))))])
N('a03',[(1.1,KN('mG',dict(boy=tb(.2,-.6,1.7,'tearful',-.9,p=dict(cp=.1))),hud=(1,1))),(1.,KN('mC',dict(boy=tb(.27,-.8,1.7,'scared',0,shake=.6,k=[(.74,.06,'f:shocked')])))),(.5,KN('mC',{}))],post=.55)
N('a04',[(1.,H('talk',dict(boy=P((-1,-.4),0,'confident',g='hips',k=[(.45,.3,'f:happy')])),hud=(60,60)))],pre=.25,post=.4)
# ================================================================== 2. MONDAY MORNING
SF=(13.3,-3.6); onsofa=dict(pose='sitting',empty=1,z=1.25)
N('b01',[(1.,K('counter',dict(mother=P((-2.2,7.2),-.35,'warm',pose='cooking',yak=(.45,1.))))),(1.,H('sofa',dict(boy=P(SF,-PI_/2,'bored',**onsofa),sister=P((8.6,-1.2),-.3,pose='playing',f='smile'))))])
N('b02',[(1.,H('sofa',dict(boy=P(SF,-PI_/2,'bored',**onsofa,yak=(.45,1.),gaze=.1,k=[(.45,.2,'f:smile')]))))])
N('b03',[(1.,H('sofa',dict(boy=P(SF,-PI_/2,'smile',**onsofa,grow=(.10,IN(58.2)),k=[(.14,.1,'f:startled'),(.45,.3,'f:confused')])),hud=(60,59,.12))),(1.,K('counter',dict(mother=P((-2.2,7.2),-.35,'surprised',pose='cooking',k=[(.4,.3,'f:warm')]))))])
N('b04',[(1.,K('wide',dict(mother=P((-1.9,-4.9),(1.8,-5.4),'warm',yak=(.0,.45)),boy=P((1.9,-5.4),(-1.9,-4.9),'friendly',sc=IN(58),yak=(.45,1.),hold=[('milk','R',(0,-.05,.0),(0,0,0),1.5)],p=dict(aR=(1.0,-1.6,5.2),kR='grip',dR=(0,-1,.1))))))])
N('b05',[(.55,K('wide',dict(mother=P((-1.9,-4.9),(1.8,-5.4),'loving'),boy=P((1.9,-5.4),(-1.9,-4.9),'smile',sc=IN(58),grow=(.3,IN(56)),k=[(.35,.1,'f:surprised')])),hud=(59,58,.3))),(1.2,H('plant',dict(boy=P((9.0,3.3),(11.8,5.0),'mischievous',sc=IN(56),hold=[('milk','R',(0,-.05,.0),(0,70,0),1.5)],p=dict(aR=(1.1,-1.75,5.6),kR='grip',dR=(0,-1,.1)),gaze=1.5)),livefx=fxs(put('bigplant',(11.9,5.0,0),s=.55)))),(.8,H('plant',dict(boy=P((9.0,3.3),.35,'smug',sc=IN(56),g='hips')),livefx=fxs(put('bigplant',(11.9,5.0,0),s=.62))))])
N('b06',[(1.3,H('wide',dict(boy=P((-1.4,1.6),(2.2,3.0),'amazed',sc=IN(56),p=dict(hp=-.3)),sister=P((-4.4,1.0),(2.2,3.0),'amazed',p=dict(hp=-.3))),livefx=fxs(put('bigplant',(2.4,3.4,0),s=1.02)))),(1.,H('talklow',dict(boy=P((-1,-.2),.2,'confused',sc=IN(56),p=dict(hp=.25),k=[(.3,.4,dict(kL='open',kR='open',aL=(-1.6,-1.0,4.6),aR=(1.6,-1.0,4.6)))])),hud=(58,58)))])
N('b07',[(1.,H('talklow',dict(boy=P((-1,-.2),.1,'confused',sc=IN(56),b='crouch',g='knees',gaze=.2)))),(1.1,S('gate',dict(boy=go((9.5,-2.2),(-3.4,-.5),f='happy',sc=IN(56)))))])
N('b08',[(1.,H('two',dict(boy=P((2.4,1.4),0,'smile',sc=IN(56),k=[(.55,.2,'f:unimpressed'),(.55,.3,dict(ht=.3))]),sister=P((5.6,1.8),-.4,'giggling',loop='laugh')),clock=(7,50))),(.9,S('gate',dict(boy=go((3.6,-3.0),(-2.6,-.5),f='confident',sc=IN(56)))))])
# ================================================================== 3. SCHOOL
BE=(2.5,-5.4); BO=(-1.7,-4.8)
N('c01',[(1.,S('gate',dict(best=P(BE,PI_*.94,'proud',g='hips',k=[(.35,.3,'f:laughing g:up')]),boy=go((-6.4,-4.4),(2.0,-.1),f='happy',sc=IN(56)))))])
N('c02',[(1.,S('gate',dict(best=P(BE,(-1.7,-4.8),'excited',yak=(0,.42),g='head'),boy=P(BO,BE,'curious',sc=IN(56),k=[(.40,.12,'f:shocked'),(.56,.12,'f:nervous')])))),(1.,O('talk',dict(best=P((2.0,2),(-1.4,1.6),'proud',g='head'),boy=P((-1.6,1.6),(2.0,2),'nervous',sc=IN(56),yak=(.35,1.),k=[(.3,.15,'f:friendly g:up')]))))])
N('c03',[(1.,O('talk',dict(best=P((2.0,2),(-1.4,1.6),'proud',g='head'),boy=P((-1.6,1.6),(2.0,2),'friendly',sc=IN(56),g='up',grow=(.14,IN(51)),k=[(.18,.1,'f:startled g:rest'),(.6,.3,dict(hp=-.35))])),hud=(58,57,.14)))])
N('c03b',[(1.,O('low',dict(best=P((1.6,.4),(-1.4,0),'curious',yak=(0,.45),hold=[('phone4','R',(0,-.1,.2),(-20,0,0),.6)],p=dict(aR=(.9,-1.7,5.6),kR='grip',dR=(0,-.8,.5))),boy=P((-1.5,0),(1.6,.4),'nervous',sc=IN(51),yak=(.45,.88),k=[(.4,.2,'f:friendly g:shrug')],grow=(.93,IN(49)))),hud=(57,56,.93)))])
N('c03c',[(1.,O('low',dict(best=P((1.6,.4),(-1.4,0),'unimpressed',hold=[('phone4','R',(0,-.1,.2),(-20,0,0),.6)],p=dict(aR=(.9,-1.9,6.0),kR='grip',dR=(0,-.8,.5))),boy=P((-1.5,0),(1.6,.4),'embarrassed',sc=IN(49),g='head')))),(1.,O('far',dict(boy=go((-1.2,-3),(0.,-6.),'run',f='panicked',sc=IN(49)),best=go((1.6,4),(-.2,-5.6),'run',f='shout'))))])
D1,D2,D3=(-7.2,3.4),(1.0,3.4),(1.0,-4.0); sit=dict(b='sit',g='desk')
kids=lambda **k:{**dict(best=P(D2,-.2,'smile',**sit),close=P(D3,-.1,'neutral',**sit),nerd=P((9.2,3.4),-.3,'content',**sit)),**k}
N('c04',[(1.,C('back',kids(boy=P(D1,.1,'panicked',sc=IN(49),**sit),best=P(D2,(-7.2,3.4),'worried',**sit)))),(.9,C('hero',dict(boy=P(D1,.1,'nervous',sc=IN(49),g='desk',b='sit',shake=.5,k=[(.4,.2,dict(gy=.8,gx=-.6))]))))])
N('c05',[(1.,C('low',dict(boy=P((-4.6,2.6),.35,'confident',sc=IN(49),g='pointup',yak=(.25,.6))))),(1.,C('side',kids(boy=P((-4.4,2.6),.3,'confident',sc=IN(49),g='hips'),best=P(D2,(-4.4,2.6),'unimpressed',**sit),close=P(D3,(-4.4,2.6),'laughing',**sit))))])
N('c06',[(1.,C('hero',dict(boy=P((-6.2,1.6),.2,'confident',sc=IN(49),g='hips',grow=[(.14,IN(47)),(.36,IN(44))],k=[(.18,.1,'f:startled g:rest'),(.55,.3,'f:embarrassed')])),hud=(56,54,.14)))])
N('c07',[(1.,O('talk',dict(best=P((2.4,2.4),(-1.2,1.8),'curious',hold=[('pie','R',(0,-.1,.0),(0,0,0),.7)],p=dict(aR=(.8,-1.7,4.9),kR='flat',dR=(0,-1,0),rR=PI_)),boy=P((-1.4,1.8),.15,'confident',sc=IN(44),g='hips',yak=(.4,1.))))),(1.,O('low',dict(boy=P((-.4,0),.1,pose='running',f='confident',sc=IN(44),yak=(0,1)),best=P((3.0,1.6),(-.4,0),'unimpressed',g='chin'))))])
N('c08',[(1.,O('low',dict(boy=P((-.4,0),.1,'smug',sc=IN(44),g='wave',yak=(0,.6),loop='talk')))),(1.1,O('talk',dict(boy=P((-1.4,1.8),.15,'sad',sc=IN(44),g='chest',yak=(.1,1.),k=[(.6,.3,'f:proud')]),best=P((2.4,2.4),(-1.2,1.8),'bored',k=[(.5,.3,'f:unimpressed')]))))])
N('c09',[(1.,O('talk',dict(boy=P((-1.4,1.8),.15,'proud',sc=IN(44),g='chest',grow=[(.08,IN(40),.2),(.27,IN(36),.2),(.46,IN(33),.2),(.65,IN(30),.2),(.84,IN(27),.2)],k=[(.1,.1,'f:startled g:rest'),(.4,.2,'f:panicked')]),best=P((2.4,2.4),(-1.2,1.8),'startled',k=[(.3,.2,'f:shocked')])),hud=(54,49,.3)))],post=.35)
N('c10',[(1.,O('low',dict(boy=P((-1.2,0),.3,'unimpressed',sc=IN(27),gaze=.1)),livefx=fxs(put('duffel',(1.3,.5,1.7),(0,90,20),2.0))))],pre=.25,post=.6)
N('c11',[(1.,O('talk',dict(boy=P((0,1),0,'content',sc=IN(27),k=[(.35,.3,'f:laughing')],p=dict(aL=(-1.5,-.9,4.8),aR=(1.5,-.9,4.8),kL='open',kR='open')),best=P((3.0,2.4),(0,1),'laughing',loop='laugh')))),(1.,O('low',dict(boy=P((-.4,0),0,'embarrassed',sc=IN(27),g='belly' if 0 else 'chest'))))])
# ------------------------------------------------------------------ home, the same evening
N('c12',[(1.,H('talk',dict(boy=go((-6.5,-.6),(1.5,0),f='tired',sc=IN(30)),sister=P((1.4,-.4),(-4,-.6),'curious',g='hips')))),(1.,H('talklow',dict(sister=P((.6,-.2),(-2.4,-.3),'confused',yak=(0,1),g='chin'),boy=P((-2.4,-.3),(.6,-.2),'nervous',sc=IN(30)))))])
N('c13',[(1.,H('talklow',dict(sister=P((.6,-.2),(-2.4,-.3),'curious'),boy=P((-2.4,-.3),(.6,-.2),'determined',sc=IN(34),yak=(0,.45),g='point',grow=(.55,IN(31)),k=[(.6,.1,'f:startled g:rest')])),hud=(40,39,.55))),(.8,H('talk',dict(sister=P((.2,-.4),(-2.2,-.4),'mischievous'),boy=P((-2.2,-.4),(.2,-.4),'unimpressed',sc=IN(31)))))])
N('c14',[(1.,H('two',dict(father=P((5.2,1.8),(1.4,1.2),'gentle',yak=(0,.4),pose='newspaper',empty=0),boy=P((1.4,1.2),(5.2,1.8),'nervous',sc=IN(31),yak=(.42,.85),k=[(.4,.15,'f:friendly g:shrug')],grow=(.9,IN(30)))),hud=(39,38,.9)))])
ph=lambda k,s=.55: [(f'phone{k}','R',(0,-.12,.30),(-15,0,0),s)]
ib=lambda n: dict(pose='sitting',empty=1,z=2.62-1.75*n/60)
N('c15',[(1.1,BL('near',dict(boy=P((4.6,1.6),-.25,'bored',sc=IN(30),**ib(30),hold=ph(1,.8),p=dict(aR=(.75,-1.7,5.2),kR='grip',dR=(0,-.8,.5)),yak=(.38,.6),gaze=.2,grow=(.66,IN(26)),k=[(.7,.1,'f:startled')])),hud=(38,37,.66))),(.8,BL('room',dict(boy=P((4.6,1.6),-.5,'amazed',sc=IN(26),**ib(26))),livefx=fxs(put('phone1',(3.1,.6,4.0),(0,0,-20),1.5))))])
N('c16',[(1.,BL('room',dict(boy=P((4.6,-.4),-.4,'tired',sc=IN(20),z=2.7,g='shrug'))))])
# ================================================================== 4. THE ROOF: HE UNDERSTANDS
RB=(-2.5,2.6); rs=dict(pose='sitting',sc=IN(38)); N1=dict(tint=(.76,.82,1.))
N('d01',[(1.,R('wide',dict(boy=P(RB,.1,'thoughtful',**rs)),**N1))],pre=.35,post=.35)
fl=dict(grade='memory')
N('d02',[(.42,H('sofa',dict(boy=P(SF,-PI_/2,'smile',**onsofa)),**fl)),(.42,H('plant',dict(boy=P((9.0,3.3),(11.8,5.0),'mischievous',sc=IN(56),hold=[('milk','R',(0,-.05,.0),(0,70,0),1.5)],p=dict(aR=(1.1,-1.75,5.6),kR='grip',dR=(0,-1,.1)))),livefx=fxs(put('bigplant',(11.9,5.0,0),s=.55)),**fl)),(.42,S('gate',dict(best=P(BE,(-1.7,-4.8),'excited',g='head'),boy=P(BO,BE,'nervous',sc=IN(56))),**fl)),(.42,C('low',dict(boy=P((-4.6,2.6),.35,'confident',sc=IN(49),g='pointup')),**fl)),(.5,O('low',dict(boy=P((-.4,0),.1,pose='running',f='confident',sc=IN(44))),**fl)),(1.6,R('close',dict(boy=P(RB,.05,'thinking',**rs,k=[(.35,.12,'f:shocked')])),**N1))])
N('d03',[(1.,R('close',dict(boy=P(RB,.05,'curious',**rs,yak=(.35,.8),grow=(.86,IN(37)),k=[(.9,.08,'f:startled')],p=dict(aR=(.9,-1.6,5.6),kR='open',dR=(0,-.6,.8)))),hud=(37,37),**N1))],post=.3)
N('d04',[(1.,R('moon',dict(boy=P((-1.8,1.6),2.9,'determined',sc=IN(37),g='pointup',grow=(.62,IN(35)),yak=(0,.5)),),hud=(37,36.5,.62),**N1)),(1.1,R('close',dict(boy=P(RB,.05,'friendly',**{**rs,'sc':IN(37)},yak=(0,.55),grow=[(.66,IN(35)),(.86,IN(33))],k=[(.7,.08,'f:panicked')])),hud=(37,36,.66),**N1))],post=.3)
N('d05',[(1.,R('close',dict(boy=P(RB,.05,'scared',**{**rs,'sc':IN(33)},shake=.6)),**N1)),(1.,R('moon',dict(boy=P((-1.8,1.6),2.9,'shout',sc=IN(33),g='up')),**N1))])
N('d06',[(1.,R('moon',dict(boy=P((-1.8,1.6),2.9,'sad',sc=IN(33),k=[(.4,.4,dict(ht=.5))])),**N1)),(1.,R('close',dict(boy=P(RB,.05,'unimpressed',**{**rs,'sc':IN(33)})),hud=(36,36),**N1))])
N('d06b',[(1.,R('wide',dict(boy=P(RB,.1,'thoughtful',**{**rs,'sc':IN(36)})),**N1)),(.9,R('close',dict(boy=P(RB,.05,'thoughtful',**{**rs,'sc':IN(33)},k=[(.5,.3,'f:confused')])),**N1))])
N('d07',[(1.,R('close',dict(boy=P(RB,.05,'worried',**{**rs,'sc':IN(33)},k=[(.55,.4,'f:thinking')])),hud=(36,36),**N1))],post=.3)
N('d08',[(1.,R('close',dict(boy=P(RB,.05,'thinking',**{**rs,'sc':IN(33)},k=[(.35,.4,'f:mischievous')])),**N1))],post=.45)
# ================================================================== 5. TUESDAY: SMALL IS WONDERFUL
s3=IN(32)
N('e01',[(1.,S('shops',dict(boy=P((0,4.6),0,'hyped',sc=s3,pose='celebrating',loop='dance')))),(.8,MD('field',dict(boy=P((0,-6),.3,'laughing',sc=s3,pose='jumping'))))])
N('e02',[(1.,S('bus',dict(boy=P((-20.4,-10.6),PI_*.95,'smug',sc=s3,g='pointup'),father=P((-23.2,-11),PI_*.9,'surprised',pose='newspaper')))),(1.,H('two',dict(boy=P((4.0,2.2),-.1,'giggling',sc=IN(28),b='crouch',g='chest')),livefx=fxs(put('bigplant',(1.8,1.2,0),s=.62))))])
N('e03',[(1.,H('wide',dict(sister=go((-6,-3),(2.0,.4),f='confused'),father=go((4.6,1.6),(-1.6,-.5),f='confused'),mother=P((9.0,3.0),-1.2,'confused',g='chin')))),(1.,H('two',dict(boy=P((4.2,.6),-.2,'asleep',sc=IN(28),pose='sitting',empty=1,z=-.6)),livefx=fxs(put('bigplant',(1.8,1.4,0),s=.62))))])
N('e03b',[(1.,S('run',dict(boy=go((-1.5,5.2),(3.4,-.2),pose='skating',f='hyped',sc=IN(26),rot=PI_/2-.5)))),(1.,O('low',dict(boy=P((-.2,.2),0,'content',sc=IN(22),z=2.0,p=dict(aL=(-1.2,-1.0,5.4),aR=(1.2,-1.0,5.4),kL='grip',kR='grip')),),livefx=fxs(put('duffel',(-.2,-.1,1.0),(0,0,0),1.8))))])
N('e03c',[(1.,S('gate',dict(best=go((6.4,-4.0),(-3.0,-.2),f='whistle' if 0 else 'smile',hold=[('duffel','B',(1.0,.5,-.7),(0,0,70),.75)]),boy=go((6.9,-3.5),(-3.0,-.2),f='asleep',sc=IN(16),z=5.6,noblob=1,rot=PI_*.9)))),(1.,C('back',kids(boy=P((-7.2,1.4),.1,'asleep',sc=IN(20),z=3.3,pose='sitting',empty=1),best=P(D2,-.2,'laughing',g='up',b='sit'))))])
N('e04',[(1.,MD('field',dict(boy=P((-1.2,-6),.4,'determined',sc=IN(20),hold=[('spoon','R',(0,-.1,.3),(20,0,0),1.2)],p=dict(aR=(.8,-1.6,4.6),kR='grip',dR=(0,-1,0))),best=P((4.6,-9.0),(-1.2,-6),'determined',loop='toss',hold=[('football','T',(0,-.05,.5),(0,0,0),.7)],p=dict(aR=(1.75,-1.45,4.75),kR='flat',dR=(.15,-1,.05),rR=PI_))))),(1.,MD('pair',dict(boy=P((.2,1.6),0,'laughing',sc=IN(20),pose='celebrating'),best=P((3.6,2.4),(0,1.6),'furious' if 0 else 'pouting',g='hips'))))])
N('e05',[(1.,K('counter',dict(mother=P((-2.2,7.2),-.3,'loving',pose='cooking')))),(1.3,K('front',dict(boy=P((.2,-.3),.1,'happy',sc=IN(20),z=5.0,noblob=1,pose='celebrating',loop='dance')),livefx=fxs(put('kheer',(.2,-.3,4.2),s=1.35)))),(1.,K('front',dict(boy=P((.6,-.2),.3,'content',sc=IN(20),z=4.55,noblob=1,p=dict(aL=(-1.9,-.3,6.0),aR=(1.9,-.3,6.0),kL='open',kR='open'))),livefx=fxs(put('kheer',(.2,-.3,4.2),s=1.35))))])
def trampoline(T,s,u,q,t):
    T.P.t.put('dholak',Matrix.Translation((.4,1.0,1.45))@Euler((0,math.pi/2,0)).to_matrix().to_4x4(),1.45)
def hop(u): x=(u%.62)/.62; return 4.05+3.*4*x*(1-x)
N('e05b',[(1.,MD('pair',dict(best=P((3.6,2.6),(.6,1),'laughing',loop='dhol',p=dict(aL=(-1.3,-1.5,4.6),aR=(1.3,-1.5,4.6),kL='flat',kR='flat',dL=(.5,-.8,-.2),dR=(-.5,-.8,-.2))),boy=P((.4,1.0),0,'hyped',sc=IN(18),z=2.95,hop=1,noblob=1,g='up')),livefx=[trampoline])),(.8,MD('pair',dict(best=P((3.6,2.6),(.6,1),'laughing',loop='dhol',p=dict(aL=(-1.3,-1.5,4.6),aR=(1.3,-1.5,4.6),kL='flat',kR='flat')),boy=P((.4,1.0),0,'laughing',sc=IN(18),z=2.95,hop=1,noblob=1,g='up')),livefx=[trampoline]))])
def trainfx(v,y,s=1.6,z=0):
    def f(T,sh,u,q,t): T.P.t.put('train',Matrix.Translation((v[0]+(v[1]-v[0])*q,y,z))@Euler((0,0,0)).to_matrix().to_4x4(),s)
    return f
N('e05c',[(1.2,H('f5',dict(boy={**TR(-5,4.4,'excited',None,z=1.02,noblob=1,g='up'),'rot':PI_/2-.6,'at':(-4.88,-5.0),'to':(2.32,-5.0)}),livefx=fxs(trainfx((-5.0,2.2),-5,1.1)))),(.9,H('talk',dict(sister=P((1.0,-.6),-.6,'loving',g='chest'),boy=P((-1.6,-.8),.5,'wink',sc=IN(20),g='wave',loop='wave'))))])
N('e06',[(1.,H('talklow',dict(boy=P((-1,-.4),.15,'thinking',sc=IN(24),g='chin',k=[(.5,.3,'f:mischievous')]))))],post=.35)
N('e07',[(1.,B('room',dict(boy=P((-1.6,-1.6),-.4,'confident',sc=IN(28),g='hips',yak=(0,.55),grow=(.76,IN(24)),k=[(.8,.1,'f:smug')])),hud=(30,29,.76))),(1.,B('near',dict(boy=P((4.6,1.0),-.3,'content',sc=IN(24),**ib(24),yak=(0,.55),grow=(.78,IN(21)),pose_='',hold=[('book','L',(0,-.2,.2),(0,0,0),1.)])),hud=(29,28,.78)))])
N('e08',[(1.,H('talklow',dict(boy=P((-1,-.8),.05,'friendly',sc=IN(28),g='up',yak=(0,.7),grow=(.86,IN(25)),k=[(.9,.08,'f:startled')])),hud=(28,27,.86))),(1.25,H('talklow',dict(boy=P((-1,-1.4),.05,'smirk',sc=IN(25),gaze=.05,p=dict(aR=(.5,-2.0,6.0),kR='point',dR=(-.1,-1,.05)),yak=(.1,.9),k=[(.55,.25,dict(ht=.25))]))))],post=.4)
N('e09',[(.9,H('talk',dict(boy=P((-1,-.4),0,'happy',sc=IN(20),g='hips'),sister=P((2.4,0),(-1,-.4),'excited',g='up')),hud=(27,24,.2))),(1.2,H('talk',dict(sister=go((1.6,2.0),(-.9,-1.1),f='loving',p=dict(_arms=1,aL=(-.62,-1.5,4.9),aR=(.62,-1.5,4.9),kL='flat',kR='flat',dL=(.8,-.5,0),dR=(-.8,-.5,0))),boy={**go((1.05,1.28),(-.9,-1.1),f='unimpressed',sc=IN(16),z=2.15,noblob=1,rot=-.4),'mv':None})))])
N('e10',[(1.,H('f4' if 0 else 'talk',dict(sister=P((1.6,-.6),-.7,'giggling',pose='playing'),boy=P((-1.2,-1.0),.4,'unimpressed',sc=IN(20),pose='sitting',empty=1,z=-.4)),livefx=fxs(put('teddy',(-3.6,-.8,1.0),(0,0,20),1.5)))),(1.,H('talklow',dict(boy=P((-1.2,-1.0),.2,'content',sc=IN(24),pose='sitting',empty=1,z=-.5,hold=[('milk','R',(0,-.05,.0),(0,0,0),1.)],p=dict(aR=(.6,-1.4,5.2),kR='pinch',dR=(0,-1,.1)),k=[(.6,.2,'f:tasting')])),livefx=fxs(put('teddy',(-3.4,-.4,1.0),(0,0,20),1.6))))])
N('e11',[(1.,H('talklow',dict(boy=P((-1.2,-1.0),.1,'loving',sc=IN(22),hold=[('toffeeC','B',(0,-1.2,.3),(0,0,8),3.4)],p=dict(aL=(-1.2,-1.5,5.0),aR=(1.2,-1.5,5.0),kL='flat',kR='flat',dL=(.6,-.7,0),dR=(-.6,-.7,0)))))),(.7,H('sofa',dict(boy=P((13.2,-3.8),-PI_/2+.3,'cool',sc=IN(24),on=['shades'],pose='sitting',empty=1,z=2.2))))])
N('e12',[(1.1,H('two',dict(boy=P((2.4,1.0),0,'smile',sc=IN(22),k=[(.4,.4,'f:neutral')]),mother=go((6.4,2.4),(-1.2,-.1),f='warm')))),(1.,H('talklow',dict(boy=P((-1,-.4),.1,'confused',sc=IN(24),g='chin'))))])
def three(who,at,face,g0,g1,**k): at=(at[0]+.6,3.4); return dict(boy=P((-1.2,2.9),at,'smile',sc=IN(g0),grow=(.72,IN(g1)),yak=(.35,.6),gaze=.1),**{who:P(at,(-1.2,2.9),face,yak=(0,.3),**k)})
N('e13',[(1.,H('talk',three('sister',(1.4,-.4),'smile',22,19),hud=(24,23,.72))),(1.,H('talk',three('mother',(2.0,-.2),'warm',19,16),hud=(23,22,.72))),(1.,H('talk',three('father',(2.2,-.2),'gentle',16,13),hud=(22,21,.72)))])
N('e14',[(1.,H('wide',dict(boy=P((-1.2,-2.4),.1,'thoughtful',sc=IN(12))),hud=(21,18,.4)))],post=.6)
# ================================================================== 6. WEDNESDAY: IT IS NOT FUNNY ANY MORE
N('f01',[(1.,B('room',dict(boy=P((3.4,-2.8),-.4,'sleepy',sc=IN(9),z=2.7,g='up',k=[(.6,.2,'f:worried g:rest')])),hud=(12,12)))],pre=.3)
N('f01b',[(.9,B('edge',dict(boy=P((1.35,-1.0),-.7,'nervous',sc=IN(7),z=2.72,k=[(.3,.3,dict(hp=.4))])))),(1.2,B('edge',dict(boy=P((.55,-1.0),-.7,'panicked',sc=IN(7),z=2.6,zto=.1,zease='i' if 0 else 'l',noblob=1,p=dict(aL=(-1.4,-.4,7.6),aR=(1.4,-.4,7.6),kL='open',kR='open'),shake=1))))])
s7=IN(5.5); walk=lambda k,at,v,f='neutral',**q:{k:go(at,v,f=f,**q)}
N('f02',[(1.1,S('low',{**dict(boy=P((1.6,3.4),-2.2,'nervous',sc=s7)),**walk('father',(-5.0,6.6),(3.2,-.9),'content'),**walk('mother',(4.6,8.4),(-2.6,-.3),'content')})),(1.1,S('low',{**dict(boy=go((2.6,3.0),(-1.1,.5),'run',f='panicked',sc=s7)),**walk('close',(-3.6,5.2),(3.0,-.6),'smile'),**walk('father',(5.4,6.4),(-2.9,-.4),'content')})),(.9,S('top',{**dict(boy=go((1.0,4.6),(-1.0,1.0),'run',f='panicked',sc=IN(7))),**walk('close',(-3.2,7.4),(2.6,-.9),'smile')}))])
def meteor(T,s,u,q,t):
    x=q; z=6.2*(1-x)**1.0+.75; T.P.t.put('football',Matrix.Translation((.2+2.0*(1-x),6.2-1.6*(1-x),z))@Euler((u*7,u*4,0)).to_matrix().to_4x4(),1.35)
N('f03',[(1.,S('sky',dict(boy=P((1.0,4.4),1.6,'shocked',sc=s7,p=dict(hp=-.45),g='scared')),livefx=[meteor])),(1.,S('low',dict(boy=go((2.6,2.6),(1.6,-1.0),'run',f='panicked',sc=s7)),livefx=[meteor]))])
N('f04',[(1.,S('low',dict(boy=P((3.4,2.4),-1.2,'scared',sc=IN(6.5),pose='tripping' if 0 else None,b='crouch',g='scared',k=[(.5,.15,'f:furious g:fists')],yak=(.55,1.)),best=go((-4,8.0),(2.0,.2),f='laughing')),livefx=fxs(put('football',(1.0,4.2,.8),s=1.3))))])
N('f05',[(1.1,S('low',{**dict(boy=P((3.4,2.4),PI_*.9,'sad',sc=IN(6.5),g='up',k=[(.4,.4,'g:rest')])),**walk('best',(-1,7.4),(-1.4,.6),'laughing'),**walk('father',(2.6,7.0),(-1.8,.3),'content')})),(1.,S('sky',dict(boy=P((1.0,4.4),.5,'sad',sc=IN(6),p=dict(hp=.25)))))])
N('f05c',[(1.,S('shops',dict(boy=P((-.6,5.4),.1,'sad',sc=IN(12),p=dict(hp=.2))),mood='gold')),(.9,S('sky',dict(boy=P((1.0,4.4),.3,'thoughtful',sc=IN(6))),mood='gold'))],post=.5)
ONB=dict(z=2.72)
N('f06',[(1.,BL('scr',dict(boy=P((3.5,1.0),2.7,'surprised',sc=IN(6),**ONB)),livefx=fxs(put('phone1',(4.0,2.4,3.75),(-8,0,0),1.)))),(.9,BL('scr2',{},livefx=fxs(put('phone1',(4.0,2.4,3.75),(-8,0,0),1.))))])
N('f07',[(1.,MD('pair',dict(best=P((.2,2),0,'concentrating',loop='dhol',hold=[('dholak','B',(0,-1.35,-.55),(0,0,0),.95)],p=dict(aL=(-1.42,-1.35,4.5),kL='flat',dL=(.8,-.5,-.1),aR=(1.42,-1.35,4.5),kR='flat',dR=(-.8,-.5,-.1)))),grade='memory')),(1.,R('close',dict(best=P((-2.5,2.2),.1,'happy',loop='dhol',hold=[('dholak','B',(0,-1.35,-.55),(0,0,0),.95)],p=dict(aL=(-1.42,-1.35,4.5),kL='flat',dL=(.8,-.5,-.1),aR=(1.42,-1.35,4.5),kR='flat',dR=(-.8,-.5,-.1)))),grade='memory',**N1))])
N('f08',[(1.,BL('scr',dict(boy=P((3.5,.8),.2,'bored',sc=IN(6),**ONB,k=[(.5,.3,'f:unimpressed g:shrug')])),livefx=fxs(put('phone1',(4.0,2.4,3.75),(-8,0,0),1.)))),(1.,BL('room',dict(boy=P((3.4,-2.2),-.4,'thinking',sc=IN(9),**ONB))))])
N('f09',[(1.,BL('scr',dict(boy=P((3.7,1.7),2.9,'nervous',sc=IN(6),**ONB,g='up')),livefx=fxs(put('phone2',(4.0,2.4,3.75),(-8,0,0),1.)))),(1.,BL('scr2',{},livefx=fxs(put('phone2',(4.0,2.4,3.75),(-8,0,0),1.))))],post=.5)
N('f10',[(1.,BL('scr',dict(boy=P((3.6,1.4),.2,'nervous',sc=IN(6),**ONB,gaze=1.6)),livefx=fxs(put('phone2',(4.0,2.4,3.75),(-8,0,0),1.))))],pre=.5,post=.7)
N('f11',[(1.,BL('scr',dict(boy=P((3.6,1.4),.2,'shocked',sc=IN(6),**ONB,shake=1.2,grow=(.1,IN(2),2.6))),hud=(12,2,.1,2.6),livefx=fxs(put('phone2',(4.0,2.4,3.75),(-8,0,0),1.))))],post=.6)
N('f12',[(1.,BL('scr',dict(boy=P((3.62,1.45),2.8,'amazed',sc=IN(2),**ONB,p=dict(hp=-.4))),livefx=fxs(put('phone2',(4.0,2.4,3.75),(-8,0,0),1.)))),(1.,BL('scr2',{},livefx=fxs(put('phone4',(4.0,2.4,3.75),(-8,0,0),1.))))])
N('f13',[(1.3,BL('scr2',{},livefx=fxs(put('phone4',(4.0,2.4,3.75),(-8,0,0),1.)))),(1.,MD('pair',dict(best=P((.2,2),0,'sad',p=dict(hp=.2),hold=[('dholak','B',(0,-1.35,-.55),(0,0,0),.95)],k=[(.5,.4,'f:gentle')]))))],post=.45)
N('f14',[(1.,BL('scr',dict(boy=P((3.62,1.45),.2,'tearful',sc=IN(2.4),**ONB,loop='sob',p=dict(hp=.2))),livefx=fxs(put('phone4',(4.0,2.4,3.75),(-8,0,0),1.)))),(1.,MD('wide',dict(best=P((0,-6),0,'sad',p=dict(hp=.25)))))],pre=.3,post=.9)
# ================================================================== 7. THE JOURNEY
T2=IN(2.4)
N('g01',[(1.1,HN('wide',{})),(1.2,HN('f1',dict(boy=P((-1.1,-6.9),PI_*.95,'scared',sc=T2,gaze=1.5)),hud=(2,2)))],pre=.35)
N('g02',[(1.,HN('f1',dict(boy=P((-1.15,-7.2),.1,'determined',sc=T2,g='fists')))),(1.,KN('front',dict(mother=P((-3,6.6),PI_*.92,'worried'))))])
N('g03',[(1.,HN('f5',dict(boy=TR(-5.4,4,'determined')))),(1.,HN('f5',dict(boy=P((-.9,-5.4),.8,'excited',sc=IN(4),z=.18,g='pointup')),livefx=fxs(put('chappal',(-.6,-5.3,.0),(0,0,80),.62))))])
N('g04',[(1.,HN('f1',dict(boy=P((-1.5,-6.9),2.2,'disgusted' if 0 else 'dizzy',sc=T2)),livefx=fxs(put('sock',(-.6,-6.2,.02),(0,0,120),.55)))),(1.,HN('f5',dict(boy=TR(-5.6,4,'panicked')),livefx=fxs(put('sock',(-1.6,-4.2,.02),(0,0,120),.7))))])
GP=(-7.,-1.); gp=lambda **k: P(GP,.45,'asleep',pose='armchair',**k)
def snore(u): return math.sin(u*2.4)
N('g04b',[(1.,HN('chair',dict(grandpa=gp(loop='snore')))),(1.1,HN('f2',dict(grandpa=gp(loop='snore'),boy=P((-5.4,-5.2),2.8,'scared',sc=IN(4),p=dict(aL=(-1.3,-1.4,6.4),aR=(1.3,-1.4,6.4),kL='open',kR='open'),shake=.8))))])
N('g04c',[(1.,HN('mou',dict(grandpa=gp(loop='snore'),boy=P((-6.0,-3.4),2.9,'panicked',sc=IN(5),z=4.9,zto=5.9,to=(-6.6,-2.6),noblob=1,shake=1,p=dict(cp=.6))))),(1.1,HN('f3',dict(boy=P((8.6,-5.6),1.2,'dizzy',sc=IN(4),to=(12.4,-4.4),z=1.6,zto=.12,zease='l',noblob=1,shake=1.2,p=dict(aL=(-1.4,-.4,7.0),aR=(1.4,-.4,7.0))))))])
coins=fxs(put('coin',(12.0,-4.4,.02),s=1.),put('coin',(12.6,-3.9,.02),s=1.),put('coin',(12.9,-4.7,.02),s=1.),put('toffee',(11.5,-3.8,.14),(0,0,30),1.),put('photo',(13.2,-3.9,.60),(-12,0,-25),.78))
N('g04d',[(1.,HN('f3',dict(boy=P((11.4,-4.9),-.3,'dizzy',sc=IN(3.4),k=[(.35,.2,'f:surprised')])),livefx=coins)),(1.,HN('f3',dict(boy=go((11.6,-4.9),(.75,.35),f='amazed',sc=IN(3.4))),livefx=coins))])
N('g04e',[(1.,HN('f3',dict(boy=P((12.7,-4.6),2.4,'nostalgic',sc=IN(3.4))),livefx=coins)),(1.1,H('talk',dict(mother=P((-1,.6),0,'laughing',sc=.68,p=dict(aL=(-.9,-.5,6.6),aR=(.9,-.5,6.6),kL='grip',kR='grip')),boy=P((-1,.9),0,'laughing',sc=IN(22),z=5.7,noblob=1,pose='sitting',empty=1,g='up')),grade='memory'))],post=.45)
N('g05',[(1.2,KN('mF',dict(boy=P((-.5,-3.72),PI_,'determined',sc=IN(3),z=3.0,zto=3.75,zease='l',noblob=1,loop='climb')))),(1.,KN('mF',dict(boy=P((-.5,-3.72),PI_,'panicked',sc=IN(3),z=3.5,zto=4.1,zease='l',noblob=1,loop='climb'))))])
N('g06',[(1.,KN('mC',dict(boy=P((.12,-1.25),0,'proud',z=4.2,sc=T2,g='up',k=[(.45,.4,'f:surprised g:rest')]))))],post=.4)
N('g07',[(1.3,KN('mom',dict(mother=mum('sad',p=dict(hp=.18))))),(1.,KN('mB',dict(mother=mum('sad',p=dict(hp=.18)),boy=tb(-.12,-1.25,2.4,'nostalgic',PI_*.85)))),(1.,KN('mH',dict(boy=tb(-.35,-1.1,2,'nostalgic',2.6))))],pre=.3,post=.45)
N('g08',[(1.,KN('door',dict(father=P((8.2,8.6),-.75,'gentle',yak=(.5,1.),g='chest'))))])
N('g09',[(1.,KN('mom',dict(mother=mum('smile',yak=(.32,.95),k=[(.2,.3,'f:warm'),(.4,.4,dict(aR=(1.3,-1.3,5.4),kR='open',dR=(.2,-.7,.7)))]))))],post=.3)
N('g10',[(1.,KN('mom',dict(mother=mum('warm',grow=(.12,.95),k=[(.2,.2,'f:surprised'),(.6,.3,'f:warm')]))))],pre=.30,post=.8)
N('g11',[(1.,KN('mC',dict(boy=tb(.27,-.8,2,'shocked',0,gaze=0))))],pre=.2,post=.6)
N('g12',[(1.,KN('mB',dict(mother=mum('gentle',sc=.95),boy=tb(-.12,-1.25,2.4,'shocked',PI_*.85)))),(.8,KN('momlow',dict(mother=mum('tired',sc=.95))))],pre=.3,post=1.0)
# ================================================================== 8. THE MARKS ON THE WALL
N('h01',[(1.,KN('mC',dict(boy=tb(.27,-.8,2,'confused',0,k=[(.4,.4,dict(ht=-.7,hp=-.2))])))),(1.,KN('marks',{})),(1.4,KN('marksup',{}))])
N('h02',[(1.,KN('mG',dict(boy=tb(.2,-.6,1.8,'curious',-1.2)))),(1.2,KN('marksdn',{}))],post=.5)
N('h03',[(1.2,KN('marksdn',{})),(1.,KN('mC',dict(boy=tb(.27,-.8,2,'tearful',0,gaze=0))))],pre=.35,post=.9)
kid=IN(26); me=dict(grade='memory')
N('h04',[(1.2,H('talk',dict(mother=P((1.6,1.2),(-1.8,-.5),'warm',yak=(.5,.85)),boy=P((-1.8,-.5),(1.6,1.2),'happy',sc=kid,hold=[('pie','R',(0,-.1,0),(0,0,0),.6)],p=dict(aR=(.7,-1.7,4.9),kR='flat',dR=(0,-1,0),rR=PI_))),**me)),(1.,H('talk',dict(mother=P((1.6,1.2),(-1.8,-.5),'loving',grow=(.45,.965)),boy=P((-1.8,-.5),(1.6,1.2),'laughing',sc=kid)),**me))],post=.35)
N('h05',[(1.1,S('shops',dict(boy=P((-1.4,8.6),2.8,'excited',sc=IN(32),g='pointup'),mother=P((2.2,8.4),-2.4,'thoughtful')),**me)),(1.1,S('shops',dict(boy=P((-1.4,7.0),.3,'hyped',sc=IN(32),pose='jumping'),mother=P((2.2,7.2),-.4,'smile',yak=(.1,.7),grow=(.82,.965),k=[(.86,.1,'f:gentle')])),**me))],post=.35)
N('h06',[(1.1,BL('room',dict(boy=P((4.2,1.4),-.2,'tired',sc=IN(36),**ib(36)),mother=P((-.1,4.6),(4.2,1.0),'worried',p=dict(aR=(.9,-1.8,5.4),kR='flat',dR=(0,-1,-.1)))),**me)),(1.,B('room',dict(boy=P((4.2,1.4),-.2,'smile',sc=IN(36),**ib(36)),mother=P((-.1,4.6),(4.2,1.0),'tired',yak=(.25,.7),grow=(.86,.965),k=[(.2,.3,'f:warm')])),**me))],post=.35)
N('h06b',[(1.1,S('gate',dict(mother=P((3.0,-4.6),(-1.4,-4.8),'tearful',g='chest'),boy=P((-1.4,-4.8),(3.0,-4.6),'worried',sc=IN(28),yak=(.4,.75))),**me)),(1.,S('gate',dict(mother=P((3.0,-4.6),PI_*1.05,'tearful',yak=(.1,.7),grow=(.86,.965),k=[(.1,.3,'f:gentle')],p=dict(aR=(.45,-1.2,7.2),kR='flat',dR=(-.3,.1,1))),boy=go((-1.4,-5.2),(-1.5,-1.6),f='happy',sc=IN(28))),**me))],post=.45)
N('h07',[(1.,KN('marksdn',{})),(1.,KN('momlow',dict(mother=mum('tired',sc=.95,p=dict(hp=.15)))))],pre=.3,post=.7)
N('h08',[(1.,KN('mC',dict(boy=tb(.27,-.8,2,'tearful',0,gaze=0,loop='sob')))),(1.1,KN('mom',dict(mother=mum('gentle',sc=.95,k=[(.4,.4,'f:nostalgic')]))))],pre=.3,post=.8)
N('h09',[(1.,H('talk',dict(boy=P((-2.4,-.4),.4,'proud',sc=IN(20),grow=(.05,IN(58),2.4)),mother=P((1.6,-.2),-.4,'gentle',grow=(.05,.80,2.6),p=dict(cp=.10,hp=.12))),**me))],pre=.3,post=1.1)
# ================================================================== 9. ONE INCH LEFT
N('i01',[(1.,KN('mE',dict(boy=TE(2.4,'shout')))),(1.,KN('mB',dict(mother=mum('sad',sc=.95),boy=tb(-.12,-1.25,2.4,'shout',PI_*.85,g='up',loop='wave'))))])
N('i02',[(1.,KN('mom',dict(mother=mum('worried',sc=.95,k=[(.05,.3,dict(hp=-.10,ht=.5)),(.45,.3,dict(ht=-.7))])))),(.8,KN('door',{}))])
N('i03',[(1.,KN('momlow',dict(mother=mum('tearful',sc=.95,yak=(.3,.85),k=[(.2,.3,'f:gentle')],grow=(.93,.88)))))],post=.45)
N('i03b',[(1.,KN('mC',dict(boy=tb(.27,-.8,2,'scared',0,shake=.6)))),(1.,KN('front',dict(mother=mum('tired',sc=.88,p=dict(hp=.2)))))],post=.4)
N('i04',[(1.,KN('mC',dict(boy=tb(.27,-.8,2,'shout',.2,g='up',yak=(0,1)))))],post=.12)
N('i05',[(1.,KN('mC',dict(boy=tb(.27,-.8,2,'shocked',.2,grow=(.08,IN(1.25)),k=[(.4,.2,'f:scared')])),hud=(2,1,.08)))],pre=.2,post=.6)
N('i06',[(1.,KN('mD',dict(boy=tb(.05,-.75,1.6,'scared',0,g='scared',shake=.5)),hud=(1,1))),(1.,KN('mC',dict(boy=tb(.24,-.9,1.25,'scared',0,shake=.6))))],pre=.25,post=.7)
N('i07',[(1.,KN('mC',dict(boy=tb(.2,-1.0,1.5,'worried',0,k=[(.35,.4,'f:determined'),(.4,.3,'g:fists')]))))],post=.6)
PG=(.05,-.70,4.215); page_=lambda n: put(f'letter{n}',PG,FL,.52)
def pencil(p0,p1,tilt=38,s=.36):
    def f(T,sh,u,q,t): x=p0[0]+(p1[0]-p0[0])*q; y=p0[1]+(p1[1]-p0[1])*q; T.P.t.put('pencil',Matrix.Translation((x,y,4.225))@Euler((math.radians(-8),math.radians(tilt+3*math.sin(t*9)),math.radians(12*math.sin(t*7)))).to_matrix().to_4x4(),s)
    return f
lying=put('pencil',(-1.35,-1.25,4.24),(0,90,14),.36); HG=dict(aL=(-.3,-1.4,5.6),aR=(.35,-1.35,5.0),kL='grip',kR='grip',dL=(.5,-.6,.3),dR=(-.5,-.6,.3),_arms=1)
N('i08',[(1.,KN('mE',dict(boy=TE(2.2,'determined')),livefx=fxs(put('pencil',(1.35,-.75,4.24),(0,90,70),.36)))),(1.2,KN('mD',dict(boy=tb(-.32,-.95,2.,'concentrating',.4,p=HG,shake=.8)),livefx=fxs(page_(0),pencil((-.24,-.98),(-.24,-.98),20))))])
def wr(n,p0,p1): return KN('mD',dict(boy=P((p0[0]-.09,p0[1]-.04),1.2,'determined',z=4.21,sc=IN(2),to=(p1[0]-.09,p1[1]-.04),mv='run',p=HG)),livefx=fxs(page_(n),pencil(p0,p1)))
N('i09',[(1.,wr(0,(-.52,-.62),(.02,-.60))),(1.,wr(1,(-.42,-.78),(-.10,-.76))),(.9,wr(2,(-.02,-.78),(.26,-.76)))])
N('i09b',[(1.,KN('mG',dict(boy=P((-.2,-.8),.6,'panicked',z=4.21,sc=IN(1.7),b='fallen')),livefx=fxs(page_(3),lying))),(1.,wr(3,(.24,-.78),(.50,-.76))),(1.,wr(4,(-.32,-.98),(.10,-.98)))])
N('i10',[(1.,KN('mD',dict(boy=tb(.42,-1.02,2,'tired',-.4,pant=1)),livefx=fxs(page_(5))))],pre=.35,post=1.0)
N('i11',[(1.,KN('mom',dict(mother=mum('confused',sc=.88,p=dict(hp=.30),k=[(.5,.3,'f:shocked')])))),(1.,KN('mB',dict(mother=mum('shocked',sc=.88,p=dict(hp=.35),k=[(.5,.3,'f:tearful')]),boy=tb(-.12,-1.25,2.4,'tearful',PI_*.85,g='up')),livefx=fxs(put('letter5',(.1,-.45,4.215),FL,.52))))],post=.5)
PALM=dict(aR=(.30,-2.15,5.05),kR='flat',dR=(-.1,-1,.05),rR=PI_,hp=.28)
N('i12',[(1.,KN('palm',dict(mother=mum('loving',sc=.88,p=PALM),boy=dict(P((0,0),PI_*.9,'tearful',sc=IN(4)),ride=('mother','R',(0,-.05,.16)))))),(1.,KN('palm',dict(mother=mum('tearful',sc=.88,p=PALM),boy=dict(P((0,0),.2,'gentle',sc=IN(4)),ride=('mother','R',(0,-.05,.16))))))],post=.7)
# ================================================================== 10. THE TRUTHS
rd=lambda n,f,**k: dict(P((0,0),.35,f,sc=IN(n),**k),ride=('mother','R',(0,-.05,.16)))
N('j01',[(1.,KN('palm',dict(mother=mum('curious',sc=.88,p=PALM),boy=rd(4,'nervous',yak=(.35,1.)))))],post=.3)
N('j02',[(1.,KN('palm',dict(mother=mum('surprised',sc=.88,p=PALM),boy=rd(4,'nervous',grow=(.42,IN(7)),k=[(.5,.15,'f:amazed')])),hud=(1,2,.42)))],post=.3)
N('j03',[(1.,KN('mC' if 0 else 'palm',dict(mother=mum('unimpressed',sc=.88,p=PALM),boy=rd(7,'determined',yak=(0,.7),grow=(.82,IN(10)),k=[(.86,.1,'f:happy')])),hud=(2,3,.82)))])
BT=lambda x,y,n,f,**k: P((x,y),k.pop('rot',.1),f,z=4.2,sc=IN(n),**k)
N('j04',[(1.,KN('mom',dict(mother=mum('confused',sc=.88,k=[(.5,.2,'f:unimpressed')]),boy=BT(-.4,.4,12,'shout',rot=1.0,yak=(0,.75),g='pointup',grow=(.85,IN(16)))),hud=(3,5,.85)))])
N('j04b',[(1.,KN('front',dict(mother=mum('shocked',sc=.88),boy=BT(-1.6,0,16,'determined',rot=.6,yak=(0,.8),g='fists',grow=(.8,IN(22)))),hud=(5,8,.8))),(.9,KN('mom',dict(mother=mum('stern',sc=.88,gaze=0),boy=BT(-.5,.4,16,'embarrassed',rot=1.0,g='head'))))])
N('j04c',[(1.,KN('mom',dict(mother=mum('worried',sc=.88),boy=BT(-.5,.4,18,'sad',rot=1.0,yak=(0,1))))),(1.,KN('front',dict(mother=mum('gentle',sc=.88),boy=BT(-1.6,0,20,'tearful',rot=.3,yak=(.1,.8),p=dict(hp=.2)))))],post=.5)
FB=(-1.6,-5.6)
N('j05',[(1.,KN('front',dict(mother=mum('amazed',sc=.88),boy=BT(-1.6,0,20,'surprised',grow=(.3,IN(27)),g='up')),hud=(12,24,.3,1.2))),(1.2,KN('wide',dict(mother=P((2.2,-5.4),(-1.6,-5.6),'laughing',sc=.88,g='chest'),boy=P(FB,(2.2,-5.4),'laughing',sc=IN(27),grow=[(.25,IN(38)),(.6,IN(50))],pose='celebrating')),hud=(24,50,.25,1.2)))])
N('j06',[(1.,KN('wide',dict(mother=P((2.2,-5.4),(-1.6,-5.6),'tearful',sc=.88,loop='laugh',p=dict(aR=(.45,-1.2,7.2),kR='flat',dR=(-.3,.1,1)),k=[(.5,.3,'f:laughing')]),boy=P(FB,(2.2,-5.4),'laughing',sc=IN(50),grow=(.4,1.)))  ,hud=(50,60,.4,.8)))],post=.4)
TB=(-2.6,4.9); sb=lambda f,**k: P(TB,k.pop('rot',.0),f,**{**seat,'z':1.0,**k})
N('j07',[(1.,KN('front',dict(mother=mum('warm',sc=.88),boy=sb('thoughtful',rot=.5))))],pre=.3,post=.5)
N('j08',[(1.,KN('front',dict(mother=mum('gentle',sc=.88),boy=sb('nostalgic',rot=.5,yak=(.1,1.),gaze=0))))],pre=.3,post=.8)
N('j09',[(1.,KN('mom',dict(mother=mum('gentle',sc=.88,gaze=.1,k=[(.25,.5,'f:nostalgic'),(.55,.5,dict(hp=.22))])))) ],pre=.3,post=.9)
N('j10',[(1.,KN('mom',dict(mother=mum('tearful',sc=.88,gaze=0,p=dict(hp=.16),yak=(.72,.95)))))],pre=.2,post=1.0)
N('j11',[(1.,KN('mom',dict(mother=mum('tearful',sc=.88,grow=(.55,.96),k=[(.6,.2,'f:surprised'),(.8,.4,'f:loving')])))),(.9,KN('front',dict(mother=mum('loving',sc=.96),boy=sb('proud',rot=.5))))],pre=.3,post=.7)
N('j12',[(1.,KN('front',dict(mother=mum('laughing',sc=.96,loop='laugh'),boy=sb('happy',rot=.6,k=[(.4,.2,'f:tasting')])))),(1.,KN('wide',dict(mother=mum('loving',sc=.96),boy=sb('laughing',rot=.6))))],pre=.3,post=.7)
N('j13',[(1.1,KN('mom',dict(mother=mum('wise',sc=.96,yak=(.15,1.),g='pointup')))),(1.,KN('front',dict(mother=mum('warm',sc=.96),boy=sb('smile',rot=.7,k=[(.5,.2,dict(hp=.2)),(.65,.2,dict(hp=0))]))))],post=.7)
# ================================================================== 11. THE DAY OF TRUTH
N('k01',[(1.,S('shops',dict(best=P((2.2,8.4),(-2.0,7.6),'surprised'),boy=go((-7,6.8),(2.6,.2),f='determined')))),(1.1,S('shops',dict(best=P((2.2,8.0),(-1.6,7.4),'worried'),boy=P((-1.6,7.4),(2.2,8.0),'sad',yak=(.1,1.),g='chest'))))])
HUG=dict(aL=(-1.05,-1.9,5.7),aR=(1.05,-1.9,5.5),kL='flat',kR='flat',dL=(.8,-.6,0),dR=(-.8,-.6,0))
N('k02',[(1.,S('shops',dict(best=P((2.2,8.0),(-1.6,7.4),'serious',gaze=0),boy=P((-1.6,7.4),(2.2,8.0),'nervous',shake=.4)))),(1.,S('shops',dict(best=P((1.0,7.8),(-.6,7.6),'laughing',p={**HUG,'hl':.25}),boy=P((-.62,7.6),(1.0,7.8),'surprised',p={**HUG,'hl':-.25},k=[(.4,.2,'f:loving')]))))],post=.4)
N('k03',[(1.,S('shops',dict(best=P((2.4,7.8),(-1.6,7.4),'happy',g='head',k=[(.72,.15,'f:shocked')]),boy=P((-1.6,7.4),(2.4,7.8),'thinking',yak=(.45,1.),k=[(.4,.2,'f:friendly g:shrug')]))))],post=.45)
N('k04',[(.8,S('shops',dict(best=P((2.4,7.8),(-1.6,7.4),'furious',g='fists'),boy=P((-1.6,7.4),.2,'proud',sc=.97,grow=(.4,1.02))),hud=(60,61,.4))),(1.2,S('run',dict(boy=go((-.5,5.0),(5.2,-.2),'run',f='laughing'),best=go((-5.2,5.6),(5.4,-.2),'run',f='shout'))))])
N('k04b',[(1.1,C('low',dict(boy=P((-4.8,2.6),.3,'determined',yak=(.3,.8),g='chest',grow=(.9,1.03))),hud=(61,62,.9))),(1.,C('hero',dict(boy=P(D1,.1,'tired',**sit)),livefx=fxs(*[put('book',(-8.0+.25*(i%2),1.6,3.3+.24*i),(90,0,10*i),1.1) for i in range(5)])))])
N('k04c',[(1.,H('talk',dict(sister=P((1.6,-.4),(-1.8,-.4),'curious',k=[(.55,.2,'f:furious')]),boy=P((-1.8,-.4),(1.6,-.4),'nervous',yak=(.1,.6),g='head',grow=(.72,1.02))),hud=(62,63,.72))),(1.,H('talk',dict(sister=P((1.6,-.4),1.5,'pouting',pose='armscrossed'),boy=P((-1.8,-.4),(1.6,-.4),'embarrassed',hold=[('toffee','R',(0,0,.18),(0,0,25),1.1)],p=dict(aR=(.7,-1.9,4.9),kR='flat',dR=(0,-1,0),rR=PI_)))))])
N('k04d',[(1.,S('gate',dict(boy=go((-6,-3.2),(2.6,-.1),f='content')),mood='gold')),(1.1,S('shops',dict(boy=P((0,5.4),0,'proud',k=[(.4,.4,dict(cp=-.1,hp=-.08))])),mood='gold'))],post=.5)
DH=dict(loop='dhol',hold=[('dholak','B',(0,-1.35,-.55),(0,0,0),.95)],p=dict(aL=(-1.42,-1.35,4.5),kL='flat',dL=(.8,-.5,-.1),aR=(1.42,-1.35,4.5),kR='flat',dR=(-.8,-.5,-.1)))
fam=lambda: dict(boy=P((0,1),PI_,'cheering',g='up'),mother=P((3.4,1.4),PI_*.96,'laughing',pose='clapping',sc=.97),father=P((6.6,2.2),PI_*.94,'cheering',pose='clapping'),sister=P((-3.0,.8),PI_*1.03,'cheering',pose='jump'),grandpa=P((-6.2,2.0),PI_*1.05,'laughing',pose='cane'))
N('k05',[(1.,M('wide',{**{k:dict(v,rot=PI_) for k,v in fam().items()},'best':P((0,23.2),0,'laughing',z=2.2,**DH)})),(1.1,M('stage',dict(best=P((.2,23.2),0,'singing',z=2.2,**DH)))),(1.2,M('crowd',fam()))],post=1.2)
N('k06',[(1.,K('marks',{})),(1.2,K('wide',dict(boy=P((4.0,7.0),1.2,'proud'),mother=P((7.0,6.6),-.6,'loving',sc=.98)))),(1.,K('marksup',{}))],post=.6)
N('k07',[(1.,H('two',dict(sister=P((4.6,1.6),(1.8,1.2),'mischievous',hold=[('milk','R',(0,-.05,.0),(0,70,0),1.3)],p=dict(aR=(1.1,-1.75,5.4),kR='grip',dR=(0,-1,.1)))),livefx=fxs(put('bigplant',(1.8,1.8,0),s=.86)))),(.8,H('two',dict(sister=P((4.6,1.6),.35,'startled',sc=1.,grow=(.35,.9))),livefx=fxs(put('bigplant',(1.8,1.8,0),s=.92))))],post=.5)
# ================================================================== 12. ONE LAST POP
N('l01',[(1.,KN('door',dict(father=P((8.2,8.8),-.7,'tired',k=[(.5,.4,'f:gentle')])))),(.8,KN('front',dict(mother=mum('smile',sc=.98),boy=sb('smile',rot=.3))))])
N('l02',[(1.,KN('mom',dict(mother=mum('warm',sc=.98,yak=(.25,1.),k=[(.1,.3,dict(ht=-.4))]))))])
N('l03',[(1.,KN('door',dict(father=P((8.2,8.4),-.75,'tired',yak=(.4,1.),k=[(.2,.3,'f:friendly g:hips')]))))],post=.25)
N('l04',[(1.,KN('door',dict(father=P((8.2,8.4),-.75,'friendly',g='hips',grow=(.15,.93),k=[(.22,.12,'f:startled g:rest')]))))],pre=.3,post=.8)
N('l05',[(1.,KN('front',dict(mother=mum('unimpressed',sc=.98,rot=-.7),boy=sb('smirk',rot=.5)))),(1.,KN('front',dict(mother=mum('laughing',sc=.98),boy=sb('laughing',rot=.3),father=P((-6.7,1.6),.45,'laughing',sc=.93,**seat,z=1.0)))),],post=.6)
N('l06',[(1.,KN('mom',dict(mother=mum('loving',sc=.98)))),(1.,KN('front',dict(mother=mum('warm',sc=.98),boy=sb('gentle',rot=.4,yak=(.45,1.)),father=P((-6.7,1.6),.45,'happy',sc=.93,**seat,z=1.0))))],pre=.4,post=.7)
N('l07',[(.9,KN('marks',{})),(1.,KN('mG',{})),(2.2,KN('wide',dict(mother=mum('laughing',sc=.98),boy=sb('laughing',rot=.4),father=P((-6.7,1.6),.45,'laughing',sc=.93,**seat,z=1.0),sister=P((6.7,1.8),-.5,'laughing',pose='jump')))),],pre=.2,post=2.6)
START=0; END=T[0]
for s in SHOTS:
    for a in s['cast'].values():
        for q in ('pose','mv','rot'):
            if q in a and a[q] is None and q!='rot': del a[q]
# every pop happens at the moment the narrator says it
import json; WORDS=json.load(open(film.F+'/words.json')) if os.path.exists(film.F+'/words.json') else {}
for line,W_ in WORDS.items():
    P_=[V[line]+w for w in W_ if line in V]; ev=[]
    for s in SHOTS:
        if s['line']!=line: continue
        for a in s['cast'].values():
            g=a.get('grow'); g=[] if not g else [list(g)] if not isinstance(g[0],(tuple,list)) else [list(x) for x in g]
            if g: a['grow']=g; ev+=[(s,a,x) for x in g if not(len(x)>2 and x[2]>.7)]
    for n,(s,a,x) in enumerate(ev[:len(P_)]):
        w=(P_[n]-s['t0'])/(s['t1']-s['t0'])
        w=max(.03,w) if w>-.06 else w
        if .02<w<.985:
            if s.get('hud') and x is a['grow'][0] and len(s['hud'])>2: s['hud']=(*s['hud'][:2],w,*s['hud'][3:])
            d=w-x[0]; a['k']=[(min(.98,max(0,q[0]+d)),*q[1:]) if abs(q[0]-x[0])<.14 else q for q in a.get('k',[])]; x[0]=w
        else: print('POP OUTSIDE',line,s['i'],round(w,2))
CAMS={s['i']:cam(s['set'],s['su']) for s in SHOTS}
# actors cheat: whoever talks to somebody turns a little to the camera, so that the face is always seen
for s in SHOTS:
    c=CAMS[s['i']]['p'][1]
    for a in s['cast'].values():
        if not a.pop('cheat',0) or a.get('back'): continue
        y=yaw(a['at'],c); d=(a['rot']-y+PI_)%(2*PI_)-PI_
        if abs(d)>.62: a['rot']=y+math.copysign(max(.62,min(1.45,abs(d)-.85)),d)
KEY=set(); HITS=[]
if __name__=='__main__':
    from collections import Counter; print(len(SHOTS),'shots',round(END/60,2),'min',round(END*24),'frames, average',round(END/len(SHOTS),2),'s',Counter(s['set'] for s in SHOTS)); print(len({(s['set'],s['su'],s['mood']) for s in SHOTS}),'cameras')
