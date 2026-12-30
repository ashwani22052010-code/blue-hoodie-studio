# ================================================================ g: the planet of the nearest star
FI_=fireflies_(); GF=dict(hold=[('gflower','R','main',(0,0,0),1.05)])
B('g01',('',I(ast(KA((-6,-28,4.8),(-3,-22,4.2),(4,12,12),(4,12,13),None or 19),boyat((0,0),PI_-.2,'amazed'),livefx=[FI_,*PO('boy')],alone=1),1.1)),post=2.4)
B('g02',('',ast(KA((5,-17,2.2),(3,-14,2.4),(24,150,38),(24,150,42),30),boyat((0,0),PI_-.3,'awe.9'),livefx=[FI_],alone=1)),
 ('The trees',ast(KA((-22,-14,3.0),(-16,-13,4.0),(-14,10,13),(-6,12,14),25),{},livefx=[FI_],alone=1)),
 ('And over',ast(K('mcu','boy',az=-14,h=-.5,move='push',lens=34,dz=1.0),boyat((0,0),.15,'surprise.6 awe.8 up',look=(-4,-16,22),beat=[(.4,dict(hp=-.12))]),livefx=[FI_],alone=1)),
 ('swims',ast(KA((3,-12,3.0),(-1,-12,3.2),(-8,16,12.5),(8,16,14),23),boyat((0,-2),PI_-.1,'awe.9',look=(0,30,40)),livefx=[FI_,whale_((-34,30,24),(30,38,30),1.35)],alone=1)),
 ('and sings',ast(KA((-14,2,22),(-8,2,24),(-2,34,27),(12,36,29),24),{},livefx=[FI_,whale_((-14,34,26),(22,36,30),1.35)],alone=1)),post=1.0)
GLOW=lambda T,s,u,q,t:[fx.ember(T,(T.C['boy'].root.matrix_world.translation.x-.7*i-.2,-.2+1.1*math.sin(i*2.1),.25+.5*fx.H(i,2)),.22+.2*fx.H(i,1),('#7AF2E4','#FFD0F4','#FFF0B0')[i%3],max(0.,.95-i*.045)) for i in range(20)] and T.glows.append((tuple(T.C['boy'].root.matrix_world.translation+Vector((-1.5,0,1.))),(.4,1.,.9),2.4))
B('g03',('',ast(KA((-13,-17,2.6),(1,-17,2.6),(-9,2,5.0),(5,2,5.0),26,e='l'),dict(boy=W((-8,-1),(5,-1),'joy.9 loud',mv='run',look=(24,-22,6))),livefx=[FI_,GLOW],alone=1)),
 ('And something',ast(K(5.4,(3.6,-2.4,1.9),az=-14,h=.4,move='push',rel=0,lens=40),{},livefx=[FI_,chum_((3.6,-2.4),hop=.35,s=1.25)],alone=1,ok='CUT NONE HIDE SMALL AWAY')),
 ('has decided',ast(KA((-3,-17,4.4),(-2,-15.6,4.4),(1.8,-1,4.2),None,29),boyat((0,-1),.5,'joy.8 love.4',look=(3.2,-2,2),p=A_(cp=.30,hp=.12,aL=(-.5,-1.5,3.6),aR=(1.0,-1.5,3.6),kL='open',kR='open')),livefx=[FI_,chum_((3.5,-2.0),r=-.7,s=1.2,happy=1.,hop=1.4)],alone=1)),post=.6)
B('g04',('',ast(KA((-30,-20,16),(-22,-20,15),(6,24,12),None,20),boyat((0,0),PI_-.3,'awe.8'),livefx=[FI_,whale_((50,70,38),(10,80,42),1.3)],alone=1)),
 ('And you turn',ast(K('ms','boy',az=8,h=.0,move='push',lens=34),boyat((0,0),.1,'joy.9',look=(-6,-10,7),beat=[(.0,dict(aR=(1.9,-.5,6.8),kR='open')),(.6,dict(f='joy.5 surprise.3'))]),livefx=[FI_],alone=1)),
 ("And there's nobody",ast(KA((3,-30,9),(3,-33,11),(0,6,8),None,24),boyat((0,0),.0,'sad.5 surprise.2',p=A_(aL=(-1.2,-.3,3.9),aR=(1.2,-.3,3.9),hp=.08)),livefx=[FI_,chum_((3.0,-.6),s=1.1,hop=0.,r=.2)],alone=1,ok='SMALL')),post=1.3)
B('g05',('',ast(KA((-5,-14,3.0),(-4.2,-12.6,3.2),(.6,-1.6,2.6),None,34),boyat((0,-1),.35,'love.4 calm.5',look=(1.4,-3,1),p=A_(pz=-1.45,cp=.45,hp=.1,fL=(-.5,-.9,0),fR=(.5,.6,.15),aL=(-.9,-1.2,2.4),aR=(1.1,-1.7,1.7),kR='pinch')),livefx=[FI_,put('gflower',(1.5,-3.0),.75,(0,0,0),1.05),chum_((4.2,-2.4),s=1.,hop=.3,r=-.8)],alone=1)),
 ('For her',ast(K(4.4,(.95,-1.8,5.7),az=-6,h=.1,move='push',rel=0,lens=46),boyat((0,0),.1,'love.6 joy.3',look=(.9,-2,6.3),p=A_(aR=(.85,-1.45,4.7),aL=(-1.2,-.3,4.1)),**GF),livefx=[FI_],alone=1,ok='CUT NONE HIDE SMALL AWAY')),
 ('Next time, you',ast(K('cu','boy',az=-12,h=.0,move='push',lens=46,amt=.4),boyat((0,0),.1,'love.7 hope.4',look=(.9,-5,5.4),p=A_(aR=(.85,-1.45,4.4),aL=(-1.2,-.3,4.1)),**GF),livefx=[FI_],alone=1)),post=.6)
B('g06',('',ast(WC((0,0)),boyat((0,0),0,'calm.5',on=['watch'],p=WR),livefx=[FI_],alone=1,solid=0,clock=(19,42))),
 ('Eleven',O(ast(K('mcu','boy',az=10,h=.0,move='push',lens=42),boyat((0,0),0,'joy.6 love.4',p=A_(aR=(.95,-1.40,4.5),aL=(-1.2,-.3,4.1)),beat=[(.75,dict(f='shut joy.3'))],**GF),livefx=[FI_],alone=1),.3)),post=.4)
# ================================================================ h: home
HN=dict(mood='lamp',alone=1,clock=(19,42)); HB=(-3.4,-2.6); SBG=(-12.4,7.4); TBF=lambda:[dome_(TB,4.05),put('slice',TB,4.55,(0,0,0),1.)]
HF=lambda f='smile',rot=-.2,**k:boyat(HB,rot,f,**{**dict(look=(-9,3,6),p=A_(aR=(.95,-1.40,4.5),aL=(-1.2,-.3,4.1))),**GF,**k})
B('h01',('',I(homef(K('ms','boy',az=-8,h=.1,move='push',lens=33,amt=.3),HF('joy.7 love.3',beat=[(.45,dict(f='surprise.4 think.4')),(.8,dict(f='worry.5 think.4'))]),livefx=PO('boy',s=.8),**HN),.8)),post=1.7)
B('h02',('',homef(KA((-2.6,-10.4,7.4),(-4.4,-8.2,7.0),(-11,1.6,4.6),None,30),{},livefx=TBF(),**HN)),
 ('The wall',homef(KA((-2,-9,8.0),(-6,-9,8.0),(-8,11,8.4),(-14,11,8.4),28),{},livefx=TBF(),**HN)),
 ("And there's a girl",homef(KA((1.2,-9.6,6.6),(.2,-8.6,6.5),(-9.6,4.6,5.6),None,29),{**HF('surprise.6 worry.3',2.2),'sisb':P(SBG,PI_-.2,'calm.6',look=(-13.4,14,8))},livefx=TBF(),**HN)),
 ("She's as tall",homef(KA((-9.4,-7.0,6.4),(-9.2,-6.0,6.4),(-8.4,4,6.0),None,26),{'boy':P((-5.0,1.4),-.9,'surprise.7',look='sisb',p=A_(aR=(.95,-1.40,4.5),aL=(-1.2,-.3,4.1)),**GF),'sisb':P((-11.8,6.6),.5,'surprise.8',look='boy',hold=[('ycup','R','main',(0,0,0),1.1)],p=A_(aR=(.6,-1.4,5.0),aL=(-1.1,-.3,4.0)))},**HN)),post=.55)
B('h03',('',homef(K('mcu','sisb',az=-14,h=.0,move='push',lens=42),{'sisb':P((-11.8,6.6),.4,'speechless',look=(-4,-1,7),hold=[('ycup','R','main',(0,0,0),1.1)],p=A_(aR=(.6,-1.4,5.0),aL=(-1.1,-.3,4.0)))},**HN)),
 ('And she drops',homef(K(5.0,(-6.0,-4.6,1.4),az=-14,h=1.2,move='push',rel=0,lens=40),{'sisb':P((-6.6,-3.2),.4,'surprise.8')},livefx=[lambda T,s,u,q,t:T.P.t.put('ycup',M_((-5.7,-4.7,max(.42,6.2-30*min(q,.5)**2)),(q*360 if q<.45 else 70,20,0)),1.1) if q<.47 else T.P.t.put('cupbroken',M_((-5.7,-4.7,.05)),1.2)],ok='CUT NONE HIDE SMALL AWAY',**HN)),post=.7)
B('h04',('',homef(K('cu','sisb',az=8,h=.0,move='push',lens=46,amt=.5),{'sisb':P((-11.8,6.6),.4,'holding_back',look=(-4,-1,7),beat=[(.4,dict(f='sad.8 tears love.3'))])},**HN)),post=.9)
B('h05',('',homef(K('cu','boy',az=10,h=.0,move='push',lens=48,amt=.6),{'boy':P((-5.0,1.4),-.5,'surprise.7 worry.5',look=(-9,-5,7.4))},**HN)),
 ("isn't little",homef(KA((-8.4,-11.6,6.0),(-8.4,-10.4,6.0),(-8.4,4,5.2),None,27),{'boy':P((-5.4,3.2),-.9,'surprise.5 sad.4',look='sisb',**{k:v for k,v in GF.items()},p=A_(aR=(1.1,-.5,3.7),aL=(-1.2,-.3,3.9))),'sisb':P((-11.0,4.4),.8,'sad.6 love.4 tears',look='boy')},livefx=[],**HN)),post=.9)
B('h06',('',homef(K('mcu','boy',az=-10,h=.0,move='push',lens=42),{'boy':P((-5.4,3.2),-.4,'sad.5 surprise.5',look=(-11,4,6),beat=[(.5,dict(f='sad.6 think.4'))])},**HN)),
 ('She was five',home(K('ms','sister',az=0,h=.1,move='push',lens=34,rel=0),dict(sister=P((-11,-4),0,'joy.8 hope.4',look=(-11,-14,7),**CR)),grade='memory',mood='lamp',alone=1)),
 ("Now she's",homef(K('ms','sisb',az=0,h=.0,move='push',lens=34,rel=0),dict(sisb=P((-11,-4),0,'sad.5 love.4',look=(-11,-14,7.6))),**HN)),post=.8)
STREAK=lambda T,s,u,q,t:streak(T,np.array([[-60+150*(q*1.1-.35*k),70+30*k*0,30+26*math.sin(k*1.2+q)*.5] for k in np.linspace(1,0,26)]),1.6,1.,z=0.,t=t)
B('h07',('',homef(K('cu','boy',az=8,h=.0,move='push',lens=48,amt=.4),{'boy':P((-5.4,3.2),-.3,'think.7 sad.4',look=(-6,-6,4))},**HN)),
 ('You travelled',moon(KA((-10,-20,5),(-8,-20,6),(10,60,28),None,24),{},livefx=[STREAK],alone=1)),
 ('For you',den(K('xcu','boy',az=0,h=.0,move='still',lens=62),boyat(D0,0,'closed',steady=1,beat=[(.45,dict(f='joy.4',dur=.1))]),**NI)),
 ('For everybody',home(KA((-7.0,-6.4,7.0),(-7.6,-5.6,6.9),(-12.4,6,6.4),None,30),dict(sister=P(SS,PI_-.35,'sad.5',seat=3.5,look=(-13.4,16,10))),livefx=[put('soupb',(-9,2.0),4.02),put('slice',(-7.95,1.75),4.32,(-80,0,20),.85),moth_(LAMP)],mood='lamp',alone=1,clock=(23,30))),post=.75)
B('h08',('',moon(K('ws','boy',az=-24,h=.6,move='push',lens=26),boyat((0,0),PI_-.4,'awe.7',z=MZ),alone=1,grade='memory')),
 ('Mars:',mars(KA((-6,-24,5.4),(-4,-22,5.2),(3,6,7),None,24),boyat((0,0),.4,'joy.7'),alone=1,grade='memory')),
 ('And to that star',homef(KA((-10.4,-1.4,8.6),(-11.4,1.0,9.0),(-14.6,12,9.7),None,42),{},livefx=[STAR()],**HN)),
 ('There. And',homef(K('cu','boy',az=-8,h=.0,move='push',lens=48,amt=.5),{'boy':P((-5.4,3.2),-.3,'dawning',look=(-10,-6,10),beat=[(.4,dict(f='surprise.5 sad.7'))])},**HN)),post=.9)
B('h09',('',homef(K('mcu','mumo',az=-10,h=.0,move='push',lens=40,rel=0),dict(mumo=P((12.0,-3.0),-.3,'love.8 tears surprise.3',look=(4,-5,7),p=A_(aL=(-.35,-1.35,5.2),aR=(.35,-1.35,5.2),kL='flat',kR='flat'))),**HN)),
 ('Your dad',lane(KA((-15,-10.6,5.0),(-13.6,-9.0,5.0),(-6.8,6,5.6),None,27),dict(dado=P((-5.6,4.6),.2,'hope.5 tired.4',look=(-14,-12,7))),mood='gold',alone=1,glows=[((-4.6,7.4,8.4),(1.,.78,.42),4.2)],livefx=[put('lantern',(-3.9,6.2),7.2,(0,0,0),1.5),moth_((-3.9,6.0,8.0),1.0)])),
 ('There were eight',homef(KA((-19,-12.6,7.0),(-1,-12.6,7.0),(-17,-3,3.4),(1,-3,3.4),30,e='l'),{},livefx=[*[put('cake',(-17.5+2.55*i,-3.0),2.6,(0,0,i*20),.62) for i in range(8)],lambda T,s,u,q,t:[T.P.t.put('bench',M_((-15+5.4*i,-3.0,1.0)),1.05) for i in range(4)] and None],**HN)),
 ('Nobody blew',homef(KA((-10.6,-7.4,5.6),(-10.2,-6.4,5.2),(-9.85,-3,3.6),None,44),{},livefx=[put('cake',(-9.85,-3.0),2.6,(0,0,60),.62),lambda T,s,u,q,t:T.P.t.put('bench',M_((-9.6,-3.0,1.0)),1.05)],**HN)),post=.9)
B('h10',('',homef(KA((-7.4,-6.6,7.0),(-8.6,-4.6,6.4),(-11,1.2,4.9),None,36),{},livefx=TBF(),**HN)),
 ("It's as hard",homef(KA((-9.6,-4.0,5.8),(-10.0,-3.2,5.6),(-11,1.2,4.9),None,48),{},livefx=TBF(),**HN)),
 ('Nobody touched',homef(K('cu','boy',az=-12,h=.0,move='push',lens=48,amt=.6),{'boy':P((-6.2,.4),-.6,'holding_back',look=(-11,1.2,4.8),beat=[(.45,dict(f='sad.8 love.5 tears'))])},**HN)),post=1.5)
# ================================================================ i: the box
B('i01',('',homef(K('mcu','boy',az=10,h=.0,move='push',lens=40,amt=.5),{'boy':P((-5.4,3.2),-.2,'sad.5 think.6',look=(-6,-6,4),beat=[(.45,dict(f='dawning'))])},**HN)),
 ('Tuesday!',klas(KA((-4.4,3.4,8.6),(-5.2,6.0,9.2),(-6.0,12,10.0),None,46),{},livefx=[DT],grade='memory',**KL)),
 ('You once',klas(FR((5.5,10.5,8.6),(4.6,9.6,8.2),(0,0,5.4),27),{**LE(),**BP('confused'),**BF('laughing',look='boy')},livefx=[DT],grade='memory',**KL)),
 ('Because you',homef(K('cu','boy',az=-8,h=.0,move='push',lens=46,amt=.5),{'boy':P((-5.4,3.2),-.2,'hope.9 surprise.4',look=(-9,-6,8))},**HN)),post=.35)
FOG=lambda d=.05:dict(fog=dict(c='#D8CFE8',d=d,z0=30.,h=40.),grade='memory',mood='lamp',alone=1,clock=(19,42))
B('i02',('',homef(K('cu','boy',az=6,h=.0,move='push',lens=50,amt=.5),{'boy':P((-5.4,3.2),0,'shut effort.4')},**HN)),
 ('That evening',home(TW(26),{},**FOG(.05))),
 ('What was on',home(KA((-8.6,-6.0,7.4),(-9.4,-4.8,7.0),(-11,1.4,4.4),None,38),{},**FOG(.07))),
 ('What colour',homef(K('xcu','boy',az=-6,h=.0,move='push',lens=60),{'boy':P((-5.4,3.2),0,'shut effort.7',shake=.4)},**HN)),
 ('What was she',home(K('cu','sister',az=8,h=.4,move='push',lens=46,rel=0),SI('neutral'),**FOG(.11))),post=.4)
B('i03',('',homef(K('cu','boy',az=8,h=.0,move='push',lens=48,amt=.4),{'boy':P((-5.4,3.2),0,'speechless',look=(-6,-6,3),beat=[(.3,dict(f='sad.8 guilt.5'))])},**HN)),post=1.5)
B('i04',('',home(KA((-5.0,-9.6,7.4),(-5.8,-8.4,7.2),(-11,3,5.9),None,29),{**SI('love.6 hope.5',look='boy'),**BO('dreamy',look=(-8,-2,12)),**MU('love.5')},livefx=table_(),grade='memory',mood='lamp',alone=1,clock=(19,42))),
 ("But you weren't",home(K('mcu','boy',az=-12,h=.0,move='push',lens=42),BO('dreamy',look=(-8,-2,12)),livefx=table_(),grade='memory',mood='lamp',alone=1,clock=(19,42))),
 ('You were already',home(KA((-6.4,-6.6,7.0),(-6.9,-5.8,6.9),(-10.8,3.8,6.0),None,34),{**SI('sad.7',look=(-9,4,7)),**BO('closed')},livefx=[*table_(),gone_('boy',.22)],grade='memory',mood='lamp',alone=1,clock=(19,42))),post=1.1)
B('i05',('',homef(KA((-3,-12.6,6.8),(-4.4,-11.6,6.6),(-8,6,5.6),None,27),{'sisb':W((-10.4,5.4),(-4.6,8.6),'brave.4 sad.4'),'boy':P((-2.6,.6),-1.2,'sad.6',look='sisb')},**HN)),
 ('And she takes',homef(KA((-13.6,-7.6,7.0),(-12.6,-6.6,6.9),(-9.6,2.2,5.2),None,32),{'sisb':P((-9.4,4.2),.1,'love.5 sad.4',look=(-10.6,1.2,5),p=A_(cp=.18,aL=(-1.0,-1.6,5.0),aR=(1.0,-1.6,5.0),kL='grip',kR='grip'))},livefx=[put('dbox',(-9.6,1.3),4.05,(0,0,6),.62)],**HN)),post=.6)
WALLD=lambda n=26,s=3:[(i,-17.6+(i%7)*2.3+.2*math.sin(i*2.),1.4-.02*i,.35+.02*i,(i*47)%50-25,-88,.70) for i in range(n)]
FLO=drawings_([((i*5)%6,-14.6+(i%8)*2.35+.3*math.sin(i*3.1),-7.2+(i//8)*1.9+.25*math.cos(i*2.3),.10+.012*i,(i*53)%64-32,-89,.80) for i in range(32)])
B('i06',('',homef(KA((-9.0,-5.2,8.6),(-9.4,-4.2,8.0),(-9.7,1.4,5.4),None,40),{},livefx=[put('dbox',(-9.6,1.6),4.05,(0,0,6),.95),drawings_([(1,-12.3,.9,4.12,14,-89,.72),(3,-6.9,.6,4.14,-12,-89,.0+.001)])],**HN)),
 ('Hundreds',homef(KA((-6.5,-14.4,13.2),(-6.5,-11.8,12.8),(-6.5,-4.2,0),None,26),{},livefx=[FLO],**HN)),
 ('is the same',homef(KA((-10.6,-9.2,6.4),(-3.6,-9.2,6.4),(-10.6,-4,5.8),(-3.6,-4,5.8),38,e='l'),{},livefx=[drawings_([(k,-12.6+k*2.45,-4,5.8,0,0,.76) for k in range(6)])],**HN)),post=.7)
DP=(-8.,-3.); DZ=6.; DSC=2.8
def DRW(px,py,w,px1=None,py1=None,k=.88):      # a camera over her drawing, on this point of the picture
    q=lambda a,b:(DP[0]+(a/1200-.5)*3*DSC,DP[1],DZ+(.5-b/860)*2.15*DSC); a,b=q(px,py),q(px1 or px,py1 or py); d=w*40/36; return KA((a[0]-.3,a[1]-d,a[2]),(b[0]+.1,b[1]-d*k,b[2]),a,b,40)
DBIG=lambda:[put('draw0',DP,DZ,(0,0,0),DSC)]
B('i07',('',homef(DRW(617,655,2.7),{},livefx=DBIG(),**HN)),
 ('The spoon',homef(DRW(820,650,3.0),{},livefx=DBIG(),**HN)),
 ('The moth',homef(DRW(690,225,3.6),{},livefx=DBIG(),**HN)),
 ('Seven forty',homef(DRW(1050,215,3.2),{},livefx=DBIG(),**HN)),
 ('And a boy',homef(DRW(800,430,5.2,800,385,.62),{},livefx=DBIG(),**HN)),post=.95)
TWO=lambda fb,fs,**k:{'boy':P((-4.6,-5.4),-.75,fb,**{**dict(look='sisb'),**k.get('b',{})}),'sisb':P((-8.6,-5.2),.75,fs,**{**dict(look='boy'),**k.get('s',{})})}
B('i08',('',homef(K('cu','sisb',az=-10,h=.0,move='push',lens=46,amt=.5),{'sisb':P((-8.6,-5.2),.5,'brave.5 love.5 sad.4 tears',look=(-4,-7,7.6))},**HN)),
 ('So that',homef(K('mws',('sisb','boy'),az=0,h=.1,move='push',lens=30,rel=0),TWO('sad.7 love.5 tears','through_tears'),**HN)),post=1.0)
B('i09',('',homef(K('mcu','boy',az=8,h=.0,move='push',lens=40),{'boy':P((-4.6,-5.4),-.4,'hope.6 sad.5 love.4',look=(-8.6,-7,7.2),p=A_(aL=(-1.2,-1.75,5.2),kL='open',dL=(-.5,-1,.2),aR=(1.2,-.3,3.9)))},**HN)),post=.95)
B('i10',('',homef(K('mcu','sisb',az=-8,h=.0,move='push',lens=42,amt=.5),{'sisb':P((-8.6,-5.2),.4,'sad.5 love.6 tears',look=(-4.6,-8,7.6),beat=[(.4,dict(f='through_tears'))])},**HN)),post=1.7)
B('i11',('',homef(K('mcu','boy',az=-10,h=.0,move='push',lens=40),{'boy':P((-4.6,-5.4),0,'love.5 sad.4 think.4',look=(-4.4,-7.6,5),p=A_(cp=.08,hp=.14,aL=(-1.22,-1.5,3.9),aR=(1.22,-1.5,3.9),kL='grip',kR='grip'))},livefx=[put('draw0',(-4.6,-7.65),4.55,(-14,0,0),.88)],**HN)),
 ('At every',homef(DRW(380,640,5.4,820,420,.9),{},livefx=DBIG(),**HN)),
 ("You've never",O(homef(K('cu','boy',az=6,h=.0,move='push',lens=48,amt=.6),{'boy':P((-4.6,-5.4),0,'love.6 think.5',look=(-4.4,-7.6,5.6),beat=[(.72,dict(f='shut love.4'))])},**HN),.6)),post=.75)
# ================================================================ j: Yes
NOSE=lambda T,s,u,q,t:(lambda c:T.P.t.put('soupball',c.root.matrix_world@Matrix.Translation(Vector([float(x) for x in c.hc]))@Euler(tuple(c.head.o.rotation_euler)).to_matrix().to_4x4()@Matrix.Translation((.0,-1.0,-.13)),.30))(T.C['sister'])      # soup on her nose
JV=dict(mood='lamp',alone=1,clock=(19,42))
B('j01',('',I(home(KA((-9.0,-3.6,7.2),(-9.4,-2.8,7.4),(-11,1.2,9.1),None,40),{},livefx=[moth_(LAMP,1.3,1.25)],**JV),1.2)),post=.8)
B('j02',('',home(KA((-8.2,-2.6,8.4),(-8.5,-1.7,7.9),(-9.0,2.0,4.3),None,42),{},livefx=table_(moth=0),**JV)),
 ('Seven forty',home(KA((12,1.0,10.6),(13,3.0,11.0),(17.2,12,11.7),None,44),{},**JV)),
 ('And there she',home(KA((-8.0,-7.0,7.2),(-8.8,-6.0,7.0),(-12.2,4,6.2),None,34),{**SI('joy.5 hope.4'),**BO('surprise.5 relief.6',look='sister')},livefx=table_(),**JV)),
 ('Five years old',home(K('cu','sister',az=6,h=.1,move='push',lens=48,rel=0,amt=.4),SI('joy.7',look=(-9,-6,7)),livefx=[*table_(),NOSE],**JV)),post=.8)
B('j03',('',home(K('cu','sister',az=-6,h=.1,move='push',lens=46,rel=0,amt=.4),SI('hope.9 love.5',look=(-8,-5,8)),livefx=table_(),**JV)),post=.8)
B('j04',('',home(K('cu','boy',az=-10,h=.0,move='push',lens=48,amt=.6),BO('through_tears',look=(-12.6,1.5,6.4)),livefx=table_(),**JV)),
 ('You really',home(KA((-10.0,-3.2,6.6),(-10.8,-1.4,6.4),(-13,4,6.2),None,42),SI('hope.7 joy.4',look=(-8.6,1,7)),livefx=table_(),ok='HIDE CUT',**JV)),post=.95)
B('j05',('',home(KA((-7.2,-7.0,7.0),(-7.8,-6.0,6.9),(-11,4,6.2),None,34),{**SI('surprise.7 joy.8',beat=[(.6,dict(f='joy.9 loud'))]),**BO('love.8 joy.6',look='sister')},livefx=table_(),**JV)),post=.55)
MT={'boyk':P((-1.5,0),.10,'joy.8 love.4',z=MZ,look='sisk',p=A_(aR=(1.25,-.35,3.6),kR='grip',aL=(-1.2,-.3,4.0))),'sisk':P((2.0,-.1),-.10,'awe.9 joy.7',z=MZ,look=(10,40,24),touch=[dict(hand='L',who='boyk',at='hand',side=1,on=(0,1))])}
B('j06',('',I(moon(KA((-9,-24,7.4),(-6.6,-20.6,6.4),(3,24,14),(3,24,13.5),22),{k:dict(v) for k,v in MT.items()},livefx=PO('boyk',s=.7)+PO('sisk',s=.5),alone=1),.6)),
 ('Two pairs',moon(K(6.4,(.2,-.5,MZ+1.0),az=-14,h=1.0,move='push',rel=0,lens=42),{k:dict(v) for k,v in MT.items()},alone=1,ok='CUT NONE HIDE SMALL AWAY')),
 ('One small',moon(K(3.4,(.5,-.4,MZ+3.5),az=-6,h=.3,move='push',rel=0,lens=50),{k:dict(v) for k,v in MT.items()},alone=1,ok='CUT NONE HIDE SMALL AWAY')),
 ('There and',moon(K('mws',('boyk','sisk'),az=8,h=-.2,move='push',lens=30,rel=0,k=1.2,dz=1.5),{'boyk':dict(MT['boyk'],f='love.9 joy.5'),'sisk':dict(MT['sisk'],f='joy.9 loud',look='boyk')},alone=1)),post=.6)
B('j07',('',moon(KA((1.2,-13,6.4),(1.4,-18,7.6),(6.5,50,13.5),(6.5,50,13.5),27),{'boyk':dict(MT['boyk'],rot=PI_-.1,look=(16,150,46),p=A_(aL=(-1.25,-.35,3.6),kL='grip',aR=(1.2,-.3,4.0)),at=(-1.5,0)),'sisk':dict(P((2.2,.1),PI_+.05,'awe.9',z=MZ,look=(16,150,46)),touch=[dict(hand='R',who='boyk',at='hand',side=-1,on=(0,1))])},alone=1)),post=3.4)
JD=dict(mood='lamp',alone=1,clock=(21,5))
B('j08',('',den(K('ms','boy',az=-12,h=.1,move='push',lens=34),boyat(D0,.1,'calm.5 joy.3',p=A_(aR=(1.0,-.55,3.9),kR='pocket',aL=(-1.2,-.3,4.1)),beat=[(.45,dict(f='think.5 surprise.4',aR=(.7,-1.45,5.3),kR='pinch'))]),**JD)),
 ("It's the drawing",den(K('mcu','boy',az=10,h=.1,move='push',lens=40),boyat(D0,0,'love.6 surprise.3',look=(1.2,-6,5),p=A_(cp=.06,hp=.12,aL=(-1.22,-1.5,3.9),aR=(1.22,-1.5,3.9),kL='grip',kR='grip')),livefx=[put('draw0',(1.2,-5.45),4.55,(-14,0,0),.88)],**JD)),
 ('And on the back',den(K('cu','boy',az=-8,h=.0,move='push',lens=48,amt=.6),boyat(D0,0,'think.4 surprise.5',look=(1.2,-6,5.2),beat=[(.7,dict(f='touched'))]),**JD)),post=.35)
B('j09',('',den(KA((1.2,-11.4,6.0),(1.2,-10.6,6.0),(1.2,-5.0,6.0),None,44),{},livefx=[put('drawback',(1.2,-5.0),6.0,(0,0,-3),1.35)],**JD)),post=1.6)
B('j10',('',den(K('mcu','boy',az=-6,h=.0,move='push',lens=40),boyat(D0,.05,'joy.6 love.4',look=(1.0,-13,7),talk='lively',yak=(0,1)),**JD)),
 ('in one blink',ast(KA((-20,-24,8),(-12,-24,8),(6,24,12),None,20),{},livefx=[FI_,whale_((-30,66,34),(36,66,42),1.6)],alone=1)),
 ('And who would',den(K('mws','boy',az=10,h=.1,move='push',lens=30,off=.06),dict(boy=P(D0,-.2,'love.6 joy.5',look=(-1,-13,7)),sister=P((-2.2,-3.0),.3,'joy.8',look=(-.5,-13,7),**CR)),**JD)),post=.7)
B('j11',('',home(K('cu','sister',az=6,h=.5,move='push',lens=44,rel=0,k=1.15),SI('caught',look=(-12,-9,7),beat=[(.55,dict(f='sly.7 joy.7 wink'))]),livefx=[*table_(bread=0),put('slice',(-11.7,1.6),4.32,(-80,0,60),.34)],**{**JV,'clock':(19,44)})),post=2.4)
