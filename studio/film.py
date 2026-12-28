"""What every film's shots.py starts from: beats that follow the voices, people, cards."""
import os,sys,math; F=os.path.abspath(os.environ.get('FILM','ep2')); R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[F,R_+'/engine',R_+'/studio']
import cv2      # before bpy: afterwards it does not load any more
import bpy; from mathutils import Vector,Matrix,Euler; from script import L as LINES
WHO={l['id']:l['who'] for l in LINES}; TX={l['id']:l['tx'] for l in LINES}; FPS=24; SHOTS=[]; V={}; MARK={}; T=[0.]; CASTOF={}
def dur(i):
    f=f'{F}/audio/{i}.wav'
    if os.path.exists(f): import soundfile as sf; return sf.info(f).duration
    return len(TX[i])/13.5+.2
Q=lambda x: round(x*FPS)/FPS
def beat(line,shots,pre=.16,post=.40,d=None,mark=None):
    """the line is spoken across its shots; numbers are their share of the time. line=None with d= seconds: no voice"""
    t0=T[0]
    if line: V[line]=Q(t0+pre); L=pre+dur(line)+post
    else: L=d
    L=max(L,.6*len(shots)); w=sum(x[0] for x in shots); t=t0
    if mark: MARK[mark]=t0
    for i,(k,s) in enumerate(shots):
        t1=Q(t0+L) if i==len(shots)-1 else Q(t+L*k/w); s=dict(s); s.update(t0=Q(t),t1=t1,cast={a:dict(b) for a,b in s['cast'].items()},i=len(SHOTS),line=line)
        if line:
            for n in CASTOF.get(WHO[line],()):
                if n in s['cast']: s['cast'][n].setdefault('say',line)
        SHOTS.append(s); t=t1
    T[0]=t
def yaw(a,b): return math.atan2(b[0]-a[0],-(b[1]-a[1]))
def P(at,rot=0,f=None,**k): r=dict(at=at,rot=rot if not isinstance(rot,tuple) else yaw(at,rot),b='stand',k=[]); r.update({'f':f} if f else {}); r.update({'cheat':1} if isinstance(rot,tuple) else {}); r.update(k); return r
def go(at,v,mv='walk',**k): r=dict(at=at,v=v,rot=None,mv=mv,b='stand',k=[]); r.update(k); return r
def X(st,mood,cam,cast,c=None,**kw): return dict(set=st,mood=mood,cam=cam if isinstance(cam,tuple) else (cam,20,5,0,40),cast=cast,cx=c or {},**kw)
def card(lines): return dict(set='card',card=lines,cam=('abs',),cast={},mood='day')
C=lambda size,move,az=None: dict(size=size,move=move,**({} if az is None else dict(az=az)))
