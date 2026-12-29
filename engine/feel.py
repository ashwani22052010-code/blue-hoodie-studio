"""Faces made for the moment (owner, 2026-12-29: do not only use the faces of the sheets, make the face that the situation asks for).
Wherever a shot takes f='happy' it also takes a mixture, written in words:   f='joy.6 fear.5 left'    f='sad.7 brave.6 tears'    beat=[(.4,dict(f='surprise.8 joy.4 up'))]
 feelings, each 0..1:  joy love hope relief pride calm fear worry sad anger disgust surprise awe doubt shy guilt sly effort pain tired think brave cold hungry
 where he looks:       left right up down (of the picture)        extras: tears sweat red loud (mouth open) quiet (mouth shut) shut (eyes shut) wink gulp bite
Two feelings that fight make the best faces: brave and sad, joy and fear, love and shy. A name with weight 0.3 is a trace, 0.6 is clear, 0.9 is all of him.
NAMED holds mixtures that worked, with names for shots.py."""
import re
N0=dict(ms=.55,mw=.28,bc=.9,bh=0.,ba=0.,bl=0.,br=0.,mo=0.,sk=0.,mx=0.,my=0.,oL=1.,oR=1.,lid=0.,low=0.,blush=0.,crease=0.,gloom=0.,sweat=0.,red=0.,bags=0.,tears=0.,hatch=0.,band=0.,bt=1.,ps=1.,es=1.,gx=0.,gy=0.,puff=0.,drool=0.,wob=0.,nose=0.)
_=dict
FEEL=dict(calm=_(), joy=_(ms=1.,mo=.68,mw=.43,bh=.5,bc=1.05,blush=1.), love=_(ms=.85,mw=.25,bh=.35,ba=-.3,bc=1.,blush=1.,hatch=1.,low=.6), hope=_(bh=.65,ba=-.5,bc=.8,ms=.6,mw=.25,gy=.35,ps=1.12), relief=_(bh=.4,ba=-.6,bc=.8,ms=.65,mw=.27,mo=.16,sweat=.3,oL=.10,oR=.10), pride=_(bh=.3,ba=.15,bc=.9,ms=.95,mw=.34,blush=.6,oL=.6,oR=.6),
 fear=_(bh=.85,ba=-.95,bc=.5,crease=1.,gloom=.8,sweat=.9,ms=-.7,mo=.55,mw=.30,ps=.7), worry=_(bh=.35,ba=-.85,bc=.6,crease=.5,ms=-.6,mw=.18), sad=_(bh=.30,ba=-1.05,bc=.6,ms=-.9,mw=.21,oL=.72,oR=.72,gy=-.35,blush=.4), anger=_(ba=1.2,bh=-1.2,bc=0.,bt=1.5,lid=.42,crease=1.,ms=-.75,mo=.12,mw=.30,red=.35), disgust=_(ba=.35,bh=-.55,bl=-.3,br=.55,bc=.3,ms=-.8,sk=.75,mw=.22,low=1.,crease=.9,oL=.7,oR=.8),
 surprise=_(bh=1.15,bc=1.2,ms=0.,mo=.7,mw=.16,ps=1.05), awe=_(bh=1.,bc=1.15,ms=.2,mo=.42,mw=.15,gy=.35,blush=.8,ps=1.2), doubt=_(bl=-.55,br=.95,ba=.1,bc=.8,ms=-.45,mw=.17,sk=.55,mx=.05,oL=.62,oR=1.), shy=_(ba=-.55,bh=.25,bc=.7,ms=.6,mw=.15,sk=.45,blush=1.,hatch=1.,gx=.5,gy=-.45,oL=.8,oR=.8), guilt=_(ba=-1.,bh=.35,bc=.6,ms=-.45,mw=.14,gx=-.7,gy=-.3,sweat=.45,crease=.4), sly=_(bl=-.5,br=.85,ba=.35,bc=.8,ms=.8,mw=.24,sk=.7,mx=.06,gx=.35,oL=.7,oR=.8),
 effort=_(ba=1.,bh=-.8,bc=.05,crease=1.,mw=.31,red=.5,sweat=.6,bt=1.2), pain=_(ba=-.6,bh=-.3,bc=.2,crease=1.,mw=.31,sweat=.6), tired=_(ba=-.7,bh=.3,bc=.5,bags=1.,ms=-.4,mw=.2,oL=.42,oR=.42), think=_(bl=.65,br=-.35,ba=.1,bc=.85,ms=-.45,mw=.15,mx=.06,my=.03,gx=.45,gy=.45), brave=_(ba=.75,bh=-.55,bc=.15,bt=1.25,lid=.18,ms=.45,mw=.25,sk=.2), cold=_(ba=-.7,bh=.35,bc=.5,gloom=.5,mw=.26,red=.0,puff=.5), hungry=_(bh=.5,bc=1.,ms=.8,mw=.27,gy=-.4,drool=1.,ps=1.15))
SIDE=dict(left=('gx',-1.),right=('gx',1.),up=('gy',1.),down=('gy',-1.))
FLAG={'tears','sweat','red','loud','quiet','shut','wink','gulp','bite'}
NAMED=dict(brave_smile='brave.5 joy.4 worry.4 quiet', through_tears='sad.6 joy.6 tears', holding_back='sad.6 brave.6 tears bite', nervous_laugh='joy.6 fear.6', caught='guilt.7 surprise.5 right', guilty='guilt.9', relieved='relief.9', suspicious='doubt.8 anger.3 left quiet', disgusted='disgust.9', awestruck='awe.9 up', homesick='sad.5 love.4 hope.2', jealous='anger.4 sad.4 left', plotting='sly.9 joy.2', bittersweet='sad.4 love.5 quiet', freezing='cold.9', cringe='pain.6 guilt.4', speechless='surprise.4 worry.4 quiet', heartbroken='sad.9 tears', stubborn='anger.5 brave.4 quiet', adoring='love.9 hope.3', hungry='hungry.9', gulp='fear.5 gulp', dare='brave.7 sly.5 quiet', straining='effort.9', ouch='pain.9', dawning='surprise.5 think.4 up', touched='love.6 sad.4 surprise.2 tears', fed_up='tired.5 anger.4 quiet', cocky='pride.6 sly.6', dreamy='love.4 hope.5 up')
def is_mix(k): return isinstance(k,str) and (k in NAMED or bool(re.match(r'^[a-z]+(\.\d+)?( |$)',k)) and all(re.sub(r'\.\d+$','',w) in FEEL or w in FLAG or w in SIDE for w in k.split()))
def mix(k):
    W={}; F=set(); G={}
    for w in NAMED.get(k,k).split():
        n,_d,v=w.partition('.')
        if n in SIDE: G[SIDE[n][0]]=SIDE[n][1]*.8
        elif n in FLAG: F.add(n)
        else: W[n]=float('.'+v) if v else 1.
    T=sum(W.values()) or 1.; S=max(1.,T); p={}
    for x,a in N0.items():
        v=[(w,FEEL[n][x]) for n,w in W.items() if x in FEEL[n]]
        if x in('crease','gloom','sweat','red','bags','tears','hatch','blush','puff','drool'): p[x]=max([w*y for w,y in v] or [a])      # what lies on the skin does not average away
        else: q=sum(w for w,_y in v); p[x]=a*max(0.,1-min(1.,q/max(.65,min(1.,T))))+sum(w*y for w,y in v)/max(.65,min(1.,T))/max(1.,q/max(.65,min(1.,T)))
    g=lambda *n:max(W.get(x,0) for x in n); p.update(ek=None,ekL=None,ekR=None,mk=None)
    # the eyes
    if g('surprise')>=.75 or g('fear')>=.8: p['ek']='wide'; p['es']=1.; p['ps']=.66 if g('fear')>=.6 else 1.05
    elif g('awe')>=.75: p['ek']='star'
    elif g('joy')>=.85 and not g('fear','sad','surprise'): p['ek']='happy'
    elif g('pain')>=.75: p['ek']='squeeze'
    elif g('pain')>=.5: p['ekL']='squeeze'
    elif g('sad')>=.85: p['ek']='shut'
    elif (g('sad')>=.4 and ('tears' in F or g('joy','love')>=.5)): p['ek']='gloss'
    elif g('relief')>=.7: p['ek']='closed'
    elif g('love')>=.75: p['ek']='happy'
    elif g('tired')>=.7: p['ek']='tired'
    elif g('disgust','sly')>=.6 or (g('doubt')>=.6 and g('anger')): p['ek']='half'; p['lid']=.18
    if 'shut' in F: p['ek']='closed'
    if 'wink' in F: p['ekR']='squeeze'
    # the mouth
    if g('joy')>=.4 and g('fear')>=.4: p.update(mk='grit',mw=.36,sk=.25,ms=.7)
    elif g('joy','love')>=.45 and g('sad')>=.35 and 'tears' in F: p.update(mk='tremble',mw=.30,ms=.75)
    elif 'gulp' in F: p.update(mk='gulp',mw=.12)
    elif 'bite' in F: p.update(mk='bite',mw=.22,ms=-.35)
    elif g('effort')>=.6: p.update(mk='gnash',mw=.31)
    elif g('pain')>=.5: p.update(mk='grit',mw=.31,ms=-.5,sk=.3)
    elif g('cold')>=.5: p.update(mk='chatter',mw=.24)
    elif g('disgust')>=.6: p.update(mk='snarl',mw=.24)
    elif g('sad')>=.85: p.update(mk='wail',mo=.9,mw=.30)
    elif g('fear')>=.75: p.update(mk='wail',mo=.9,mw=.31)
    elif g('surprise')>=.75: p.update(mk='yell' if 'loud' in F else 'o',mo=.95,mw=.17)
    elif g('surprise')>=.45 and g('joy')<.4: p.update(mk='o',mo=.55,mw=.13)
    elif g('awe')>=.6: p.update(mk='o',mo=.7,mw=.15)
    elif g('hungry')>=.6: p.update(mk='lick',sk=.4)
    elif g('worry')>=.6 and g('hope')<.3: p.update(mk='wavy')
    if 'quiet' in F: p['mo']=0.; p['mk']=p['mk'] if p['mk'] in('wavy','tremble','bite') else None
    if 'loud' in F and p['mk'] is None: p['mo']=max(p['mo'],.8)
    if 'tears' in F: p['tears']=1. if g('sad')>=.7 else .8
    if 'sweat' in F: p['sweat']=1.
    if 'red' in F: p['red']=.9
    p.update(G); return p
class Faces(dict):
    """the table of the sheets; whatever is not in it is mixed"""
    def __missing__(s,k):
        if not is_mix(k): raise KeyError(k)
        s[k]=v=mix(k); return v
    def __contains__(s,k): return dict.__contains__(s,k) or is_mix(k)
