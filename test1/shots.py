"""Test scene. A living street in front of the school, a real conversation on the sofa, real tears, a real palm."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../studio'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film; from film import *; from setups import cam
PI_=math.pi; GZ=.30      # height of the pavement
def Z(st,su,mood,cast,**k): return dict(set=st,su=su,mood=mood,cam=('abs',),cast=cast,lib=1,life=1,**{**dict(clock=(7,45)),**k})
S=lambda su,cast,**k: Z('str',su,'day',cast,**k); H=lambda su,cast,**k: Z('hall',su,'day',cast,**{**dict(clock=(14,35)),**k})
def W(at,to,f='neutral',mv='walk',**k): return {**dict(at=at,to=to,rot=None,ease='l',mv=mv,b='stand',k=[],f=f),**k}      # goes from here to there during the shot
def chat(a,b,A,B,mood='lively',**k): return {a:P(A,B,'smile',look=b,talk=mood,yak=(0,.55),**k),b:P(B,A,'happy',look=a,talk=mood,yak=(.55,1.),**k)}
def bus(x0,x1,y=-1.6):
    def f(T,s,u,q,t): e=1-(1-min(1,q/.62))**2.2; T.P.t.put('bus',Matrix.Translation((x0+(x1-x0)*e,y,.02*math.sin(t*23)*(q<.62))),1.)
    return f
def put(name,loc,e=(0,0,0),s=1.):
    def f(T,sh,u,q,t): T.P.t.put(name,Matrix.Translation(Vector(loc))@Euler(tuple(math.radians(x) for x in e)).to_matrix().to_4x4(),s)
    return f
G=dict(z=GZ)
# ------------------------------------------------------------------ the school gate, a quarter to eight
gate={**{'teach':P((-5.8,-15.0),PI_*.95,'warm',look='kidA',talk='warm',**G),'guard':P((6.0,-15.6),PI_*1.02,'neutral',look=(0,-6,6),**G),
 'stu0':W((-1.6,-6.4),(-.8,-17.5),'happy',look='stu3',**G),'stu3':W((.4,-6.0),(.9,-17.2),'laughing',look='stu0',talk='lively',**G),'stu5':W((3.0,5.4),(2.2,-6.6),'smile',look=(0,-19,6)),'stu2':W((-2.0,8.4),(-1.2,-3.6),'neutral',look=(0,-19,6)),
 'stu7':W((14.0,-13.4),(4.6,-13.8),'smile',look='stu4',**G),'stu4':W((13.8,-10.6),(6.0,-11.7),'happy',look='stu7',talk='lively',**G),'aunty0':P((9.0,-8.4),(7.0,-8.8),'loving',look='kidA',talk='warm',yak=(0,1),**G),'kidA':P((6.6,-9.0),(9.0,-8.4),'happy',look='aunty0',**G),
 'stu9':W((-5.6,-9.6),(-2.6,-16.6),'happy','run',look=(0,-19,6),**G)},**chat('uncle0','uncle1',(14.4,-7.4),(16.7,-7.6),**G)}
beat('t01',[(1.25,S('open',{**gate,'boy':W((7.4,9.6),(3.4,2.8),'neutral',look=(0,-19,4)),'close':W((5.0,10.0),(1.0,3.2),'happy',look='boy')},livefx=[bus(-52,-20.5)],solid=[lambda q:(-52+31.5*(1-(1-min(1,q/.62))**2.2),-1.6,22.5,7.4)])),
 (1.,S('life',{**chat('uncle2','worker',(-12.2,15.4),(-14.4,15.0),z=.30),'chai':P((-15.0,19.4),.25,'smile',z=.30,look='worker',talk='warm',yak=(.1,.7)),'aunty1':W((-4.4,14.6),(3.0,14.8),'neutral',z=.30,look=(4,14,6)),'aunty2':P((-25.4,15.0),PI_*.9,'curious',z=.30,look='shop'),'shop':P((-27.0,19.3),.2,'gentle',z=.30,look='aunty2',talk='warm'),
  'stu1':W((-3.4,12.0),(-2.4,2.0),'smile',look='stu6'),'stu6':W((-5.2,12.4),(-4.2,2.4),'laughing',look='stu1',talk='lively'),'stu8':W((9.0,8.6),(-9.0,8.0),'determined','run',look=(-20,0,6)),'boy':W((.6,3.2),(2.6,-3.0),'neutral',p=dict(ms=-.5,ba=-.5),look=(3,-9,3.4),steady=1),'close':W((-1.6,3.4),(.4,-2.8),'curious',look='boy')}))],pre=.45,post=.25)
bgw={'stu3':W((-6,-13.4),(5,-14.2),'smile',look='stu1',**G),'stu1':W((-7.6,-14.2),(3.4,-15.0),'laughing',look='stu3',talk='lively',**G),'teach':P((-5.0,-17.4),PI_*.95,'gentle',look='stu3',**G),'aunty0':P((10.6,-13.4),(8.2,-13.8),'loving',look='kidB',talk='warm',**G),'kidB':P((8.0,-13.8),(10.6,-13.4),'happy',look='aunty0',**G)}
beat('t02',[(1.,S('track',{**bgw,'boy':W((4.6,-7.6),(-2.2,-7.6),'neutral',look=(-14,-8,2.6),steady=1,p=dict(hp=.10,ms=-.55,ba=-.5),**G),'close':W((3.4,-10.3),(-3.4,-10.3),'curious',look='boy',talk='warm',yak=(.22,1.),steady=1,k=[(.55,.3,'f:worried')],**G)}))],pre=.15,post=.30)
beat('t03',[(1.,S('keshu',{'boy':P((0,-7.8),-PI_/2+.15,'worried',look=(-3.4,-9.9,7.3),look0=(-6,-8,3.0),turn=.16,yak=(.10,.62),k=[(.20,.3,'f:smile'),(.72,.4,'f:sad')],talk='shy',**G),'close':P((-1.2,-10.5),(0,-7.8),'worried',look='boy',steady=1,**G),'stu5':W((12.4,-8.9),(5.8,-8.5),'smile',look='stu2',**G),'stu2':W((13.2,-11.2),(6.8,-10.8),'happy',look='stu5',talk='lively',**G),'aunty1':W((9,-7.0),(16,-7.4),'neutral',look=(30,-7,6),**G)}))],pre=.25,post=.85)
# ------------------------------------------------------------------ home, the same afternoon
SM=(13.7,-2.1); SK=(13.5,-5.6); sit=lambda n=1.: dict(pose='sitting',empty=1,z=3.05-1.75*n)
maa=lambda f='warm',**k: P(SM,k.pop('rot',-PI_/2+.35),f,**{**sit(1.12),**k}); beta=lambda f='sad',**k: P(SK,k.pop('rot',-PI_/2-.45),f,**{**sit(1.),**k})
HOLD=dict(aL=(-.32,-1.55,4.75),aR=(.32,-1.55,4.75),kL='flat',kR='flat',dL=(.35,-.95,.0),dR=(-.35,-.95,.0),rL=PI_,rR=PI_)
cupin=[('cupbroken','R',(-.30,-.10,.16),(0,0,20),1.15)]
beat('t04',[(.8,H('sofa',dict(mother=maa('gentle',hold=[('openbook','R',(-.35,-.1,.2),(-30,0,0),.9)],p=HOLD,look='boy',look0=(10.6,-2.6,3.4),turn=.55,k=[(.62,.3,'f:curious')]),boy=W((4.4,-6.4),(9.2,-5.2),'worried',look=(12,-4,2.8),steady=1,hold=cupin,p=dict(HOLD,_arms=1))))),
 (1.35,H('beta0',dict(mother=maa('curious',look='boy',k=[(.62,.25,'f:surprised')]),boy=P((9.8,-4.9),SM,'worried',look=(13.2,-1.2,7.2),look0=(11.4,-4.4,2.4),turn=.18,yak=(.12,.88),hold=cupin,p=HOLD,k=[(.55,.35,dict(ms=-.7,ba=-.9,oL=.8,oR=.8))]))))],pre=.35,post=.45)
beat('t05',[(1.,H('maa',dict(mother=maa('worried',look='boy',yak=(.48,1.),talk='table',steady=1,k=[(.05,.3,dict(cp=.16)),(.62,.3,'f:gentle')]),boy=P((9.3,-5.8),SM,'sad',look='mother',nod=0,hold=cupin,p=HOLD))))],pre=.10,post=.40)
beat('t06',[(1.,H('beta',dict(boy=beta('sad',look='mother',look0=(11.6,-4.8,2.6),turn=.30,yak=(.02,.96),talk='shy',k=[(.22,.4,'f:tearful')],loop='sob'),mother=maa('worried',look='boy',steady=1,k=[(.5,.4,'f:gentle')]))))],pre=.15,post=.45)
beat('t07',[(1.,H('sath',dict(mother=maa('loving',rot=-PI_/2+.42,look=(12.2,-4.7,7.1),yak=(.0,.92),steady=1,k=[(.30,.5,dict(aR=(1.15,-1.30,6.05),kR='flat',dR=(.55,-.50,.60))),(.30,.5,dict(cp=.14))],p=dict(aL=(-.55,-1.30,3.2),kL='relax',dL=(.5,-.8,-.3),aR=(.55,-1.30,3.2),kR='relax',dR=(-.5,-.8,-.3))),boy=P((13.5,-5.0),-PI_/2-.42,'tearful',**sit(1.),look=(12.3,-2.4,7.7),steady=1,k=[(.55,.6,'f:gentle'),(.60,.6,dict(hl=-.22,cl=-.10))]))))],pre=.15,post=.70)
CUP=dict(aL=(-.36,-1.95,5.35),aR=(.36,-1.95,5.35),kL='flat',kR='flat',dL=(.42,-.9,.06),dR=(-.42,-.9,.06),rL=PI_,rR=PI_,cp=.10)
beat('t08',[(1.,H('palm',dict(mother=P((.2,.2),-.28,'loving',look='boy',steady=1,p=CUP,k=[(.35,.6,'f:gentle')]),boy=dict(P((0,0),-2.0,'tearful',sc=.17,look=(-1.0,.3,8.7),look0=(-3,-3,5.4),turn=.22,steady=1,k=[(.62,.5,'f:smile')]),ride=('mother','R',(-.34,-.10,0))))))],pre=.45,post=1.6)
START=0; END=T[0]; CAMS={s['i']:cam(s['set'],s['su']) for s in SHOTS}; KEY=set(); HITS=[]
for s in SHOTS:
    c=CAMS[s['i']]['p'][1]
    for a in s['cast'].values():
        if not a.pop('cheat',0): continue
        y=yaw(a['at'],c); d=(a['rot']-y+PI_)%(2*PI_)-PI_
        if abs(d)>.62: a['rot']=y+math.copysign(max(.62,min(1.45,abs(d)-.55)),d)
if __name__=='__main__': print(len(SHOTS),'shots',round(END,1),'s')
