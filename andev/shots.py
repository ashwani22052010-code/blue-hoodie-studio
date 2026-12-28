"""test studio: every animal in every pose"""
from cine import *
from animals import *
import moving,waitkit,doorway
from mathutils import Matrix
stat_=lambda n,at,z=0.,r=0.,s=1.:moving.still(n,at,r,z,s)
den,town=[sh(n) for n in('den','town')]; D=dict(clock=(9,5),alone=1); H2=PI_/2; Y=-3.4
Y=1.0
CM=lambda x=0,z=2.6,d=11,l=34,h=1.2:KA((x,Y-d,z+h),(x,Y-d,z+h),(x,Y,z),None,l)
B('a1',('',den(CM(0,2.3,11,30),{},livefx=[dog_('biscuit',(-4.6,Y),-H2+.45,pose='sit',talk=1),dog_('luna',(-.2,Y),-H2-.2,pose='sit',f='sly',talk=1),dog_('biscuit',(4.4,Y),-H2+.6,pose='lie',f='sad')],**D)))
B('a2',('',den(CM(0,2.3,11,30),{},livefx=[dog_('biscuit',(-4.,Y),0,pose='walk'),dog_('luna',(1.0,Y),0,pose='run',f='happy'),dog_('pup0',(4.6,Y-1),-H2,pose='sit',f='happy'),dog_('pup1',(6.2,Y-1),-H2-.4,pose='stand'),dog_('pup3',(5.6,Y-3),-H2+.4,pose='sleep')],**D)))
B('a3',('',den(CM(0,1.9,9.5,34),{},livefx=[cat_('madam',(-3.6,Y),-H2+.3,talk=1),cat_('ginger',(-.4,Y),-H2-.2,pose='lie'),cat_('madam',(3.6,Y),.0,pose='walk')],**D)))
B('a4',('',den(CM(0,1.5,8,36),{},livefx=[bird_('pigeon0',(-3.2,Y),-H2+.5,pose='stand',talk=1),bird_('pigeon1',(-1.,Y),-H2-.5,pose='stand',f='sly'),bird_('crow',(1.6,Y),-H2+.7,pose='stand',talk=1),bird_('sparrow',(3.8,Y),-H2-.3,pose='stand'),bird_('pigeon0',(0,Y),-.6,z=3.2,pose='fly')],**D)))
B('a5',('',town(KA((0,-19,6),(0,-19,6),(0,-3,4.),None,26),{},livefx=[cow_('cow0',(-7,-3),-H2+.9,talk=1),cow_('cow1',(1.,-3),-H2+.15,f='angry'),cow_('cow2',(8.5,-3),PI_*.0,pose='walk')],alone=1)))
B('a6',('',den(CM(0,1.4,7,34),{},livefx=[fish_((-1.8,Y),talk=1,swim=0),fish_((2.0,Y),swim=.3),rat_('rat',(4.4,Y),-H2-.4,s=1.,talk=1)],**D)))
B('a7',('',town(K('ms','boy',az=-16,h=-.2,move='still',lens=32,off=.12,dz=-1.2),dict(boy=P((0,0),.4,'surprised',look=(3.,-1.2,3.5))),livefx=[dog_('biscuit',(3.2,-1.0),-H2-.5,pose='sit',look='boy',talk=1)],alone=1)))
B('a8',('',den(KA((.6,Y-5.4,4.4),(.6,Y-5.4,4.4),(0,Y,4.0),None,44),{},livefx=[dog_('biscuit',(0,Y+.4),-H2+.25,pose='sit',f='sad',look='cam')],**D)))
from hearkit import *
foy,riv,fld,lof,zo,tn=[sh(n) for n in('foyer','river','flood','loft','zoo','townn')]
B('p1',('',foy(KA((3.,-12,6.6),(3.,-12,6.6),(-.6,8,5),None,22),dict(boy=P((-4.6,-1.5),.4,'happy')),livefx=[hdoor_(0),dog_('biscuit',(0,5.4),PI_/2,look=(0,9,3)),stat_('dbowl',(3.,-2.5),0.)] ,clock=(21,0),mood='lamp')))
B('p2',('',riv(KA((-30,-14,7),(-30,-14,7),(6,22,5),None,24),dict(mia=P((-15,-.5),-.4,'happy'),boy=P((-11,-1),.2,'smile')),livefx=[dog_('luna',(-18,-2),-1.2),cow_('cow0',(2,-12),.6)],alone=1)))
B('p3',('',fld(KA((-6,-10,5),(-6,-10,5),(16,28,10),None,24),dict(boy=P((2,-1),PI_,'shocked')),livefx=[moving.rain((-26,26,-14,30),260)],mood='storm',alone=1)))
B('p4',('',lof(KA((3,-10,6),(3,-10,6),(0,4,3.6),None,24),{},livefx=[dog_('luna',(-.6,3.2),-.5,pose='lie',f='tired')]+[dog_('pup%d'%i,(1.0+.7*(i%3),1.4+.8*(i//3)),2.6,pose='sleep') for i in range(5)],mood='storm',alone=1)))
B('p5',('',zo(KA((4,-22,8),(4,-22,8),(-6,12,5),None,20),dict(boy=P((-14,-1),PI_,'smile')),livefx=[waitkit.pengu((-18,8.5),0,.4),doorway.camel_((22,12),-1.2)],alone=1)))
B('p6',('',tn(KA((-24,-16,5),(-24,-16,5),(6,8,9),None,24),{},livefx=[dog_('stray0',(-12,-3),.4,talk=1)],mood='night',alone=1)))
B('p7',('',riv(KA((40,-2,14),(40,-2,14),(0,30,2),None,24),{},livefx=[],alone=1)))
B('p8',('',den(KA((0,-8,6.4),(0,-8,6.4),(0,-2,5.4),None,34),dict(mia=P((0,-2),0,'happy')),**D)))
