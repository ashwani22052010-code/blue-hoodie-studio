"""Gives the colours of all things their material (see tiles.py). Import it last in the kit of a film: from mats import *"""
import things
from things import COL,MATS
# tile, size, relief, gloss, shine, wear, turn
KIND=dict(
 wood=('wood',2.6,.035,.25,.16,.5,0),woodv=('wood',2.6,.035,.25,.16,.5,1),plank=('plank',4.2,.06,.2,.12,.5,0),plankv=('plank',4.2,.06,.2,.12,.5,1),
 paint=('paint',3.2,.014,.62,.40,.7,0),worn=('worn',3.4,.02,.50,.30,.9,0),car=('gloss',5.,.004,.90,.62,.5,0),steel=('steel',1.8,.010,.62,.80,.6,0),chrome=('steel',3.,.003,.95,1.0,.5,0),cast=('cast',1.6,.03,.35,.35,.8,0),rust=('rust',2.2,.05,.15,.08,.5,0),
 rubber=('rubber',1.2,.014,.28,.18,.3,0),plastic=('plastic',1.4,.006,.75,.42,.35,0),leather=('leather',1.3,.03,.40,.26,.6,0),cloth=('cloth',1.5,.022,.12,.05,.2,0),canvas=('cloth',2.4,.04,.10,.04,.3,0),velvet=('velvet',1.6,.01,.10,.12,.1,0),
 card=('card',2.2,.02,.10,.05,.5,0),brick=('brick',3.4,.08,.12,.05,.4,0),stone=('stone',5.,.14,.15,.07,.6,0),plaster=('plaster',3.,.02,.10,.04,.3,0),concrete=('concrete',3.2,.03,.12,.06,.6,0),bone=('bone',3.2,.05,.35,.22,.5,0),marble=('marble',4.,.0,.85,.45,.4,0),terr=('terr',4.,.12,.2,.10,.5,0),paper=('grain',1.,.004,.1,.03,.2,0),gold=('steel',2.4,.006,.85,1.0,.6,0),glass=('plastic',6.,.0,.97,.9,.2,0),clay=('plaster',1.4,.02,.35,.2,.4,0))
def give(m,*keys,size=1.):
    for k in keys:
        a=KIND[m]; MATS[k]=(a[0],a[1]*size,*a[2:])
give('wood','wood','wood2','brown','brown2'); give('steel','steel','steel2','iron','iron2'); give('chrome','chrome'); give('rubber','rubber','rubber2','black'); give('gold','gold','brass'); give('bone','bone'); give('leather','seatb','seatd','bagb','bagb2'); give('canvas','canv'); give('paint','red','teal','teal2','orange','blue','white','cream','pip'); give('rust','rusty'); give('brick','brk')
give('car','hwht','hblu','trkb','bus'); give('plaster','hs1'); give('terr','hs2'); give('paint','hs4'); give('cast','ironc')
def new(name,col,mat,size=1.,**k):
    """new('dogr','#C8382E','worn'): a colour with a material"""
    COL[name]=col; give(mat,name,size=size); a=list(MATS[name])
    for i,x in enumerate(('tile','size','relief','gloss','shine','wear','turn')):
        if x in k: a[i]=k[x]
    MATS[name]=tuple(a); return name
__all__=['KIND','give','new','MATS']
