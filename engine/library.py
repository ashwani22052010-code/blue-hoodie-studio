"""The picture catalogue of everything already built: python engine/library.py [people faces gestures props cls cor bed str]  -> library/*.jpg
Run it again whenever a person, place, thing, gesture or expression is added, so that the next film can find it."""
import os,sys,math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); want=sys.argv[1:]; sys.argv=['x']
import ep; from ep import *; from PIL import Image as PImage,ImageDraw as PDraw,ImageFont as PFont
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../library'; TMP='/tmp/lib'; os.makedirs(OUT,exist_ok=True); os.makedirs(TMP,exist_ok=True); FT=PFont.truetype(HERE+'/fonts/kalam-latin-700.ttf',24)
MOODS=dict(cls=('day','dim','black','door'),cor=('day','dim'),bed=('lamp','dark'),str=('day','gold'))
VIEWS=dict(cls=[((-3,-15,8.5),(-2,4,4.5),24),((13,-14,9),(-4,4,4),24),((0,9,8),(-1,-22,6.5),24)],cor=[((0,-34,7),(0,10,5.6),26),((3.5,18,6.5),(-3,-14,5.2),24)],bed=[((8,-10,8.5),(-3,3,3.5),23),((-8.6,-9,7.5),(5,5,4),23)],str=[((-14,-9,7),(20,14,6),24),((0,12,6.5),(2,-20,8),22),((30,2,9),(-20,6,5),26)])
def who(k,at=(0,-8),**a): return {k:dict(dict(at=at,rot=0,f='neutral',b='stand',k=[]),**a)}
def shot(i,st,cam,cast,mood='day',**kw): return dict(dict(set=st,cam=cam,cast=cast,mood=mood,t0=i*2.,t1=i*2.+2,i=i,line=None),**kw)
def ab(l,t,n): return ('abs',l,l,t,t,n)
FULL=lambda x=0:ab((x+3.2,-22,6.4),(x,-8,4.6),36); BUST=ab((1.1,-16.4,7.4),(0,-8,7.0),62)
def sheet(name,shots,labels,cols,w=360,h=270):
    st=shots[0]['set']; E=Ep(shots,{},''); T=Stage(E,st); ims=[]
    for s in shots:
        p=f'{TMP}/{name}{s["i"]}.png'; T.quick(s,.5,p,res=(w*3//2,h*3//2)); ims.append(p)
    W=PImage.new('RGB',(cols*w,-(-len(ims)//cols)*(h+34)),(250,246,232)); d=PDraw.Draw(W)
    for n,(p,l) in enumerate(zip(ims,labels)): x,y=n%cols*w,n//cols*(h+34); W.paste(PImage.open(p).convert('RGB').resize((w,h),PImage.LANCZOS),(x,y)); d.text((x+8,y+h),l,font=FT,fill=(28,48,140))
    W.save(f'{OUT}/{name}.jpg',quality=88); print('LIB',name,len(ims),flush=True)
def people(): K=list(CAST); sheet('people',[shot(i,'cor',FULL(),who(k)) for i,k in enumerate(K)],K,6,300,300)
def faces(): K=list(F); sheet('faces',[shot(i,'cor',BUST,who('hero',f=k)) for i,k in enumerate(K)],K,7,260,220)
def gestures():
    K=[('g',k) for k in G]+[('b',k) for k in B]; sheet('gestures',[shot(i,'cor',FULL(),who('hero',**({'g':k} if a=='g' else {'b':k}))) for i,(a,k) in enumerate(K)],[f'{a}:{k}' for a,k in K],8,240,240)
def props():
    K=['ball','balloon','cyc','spec','truck','shoes','coins','pen']; Z=dict(ball=(2.2,.6),balloon=(6,1.6),cyc=(11,2),spec=(3,.6),truck=(38,5),shoes=(4.5,.6),coins=(3,.4),pen=(4,.9)); L=[]
    for i,k in enumerate(K):
        r,z=Z[k]
        L.append(shot(i,'str',ab((14,-5.5,5.6),(-3,3,5.0),20) if k=='truck' else ab((r*.55,-3-r*1.15,z+r*.45),(0,-3,z*.8),34),{},props=[lambda T,s,u,q,t,k=k,z=z: T.P.put(getattr(T.P,k),(0,4 if k=='truck' else -3,{'ball':.42,'balloon':2.2,'spec':.7,'pen':.1}.get(k,.05)),(0,0,-.5 if k=='cyc' else 0))]))
    sheet('props',L,['ball','balloon','cyc (cycle)','spec (glasses)','truck','shoes','coins','pen'],4,420,280)
def place(st): L=[(m,v) for m in MOODS[st] for v in VIEWS[st]]; sheet('place_'+st,[shot(i,st,ab(*v),{},m) for i,(m,v) in enumerate(L)],[f'{st} / {m}' for m,_ in L],len(VIEWS[st]),640,360)
for x in want or ['people','faces','gestures','props','cls','cor','bed','str']: globals()[x]() if x in('people','faces','gestures','props') else place(x)
