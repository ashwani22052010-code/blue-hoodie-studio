"""The photo library of a film's cameras. FILM=ep3 python studio/photos.py k/n : a share of the photographs (jpg, quality 96) into <film>/photos ; list : how many ; W= width of the film"""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film,shots; from shots import SHOTS
import ep; from ep import *
from setups import cam
F=film.F; OUT=os.environ.get('PHOTOS',F+'/photos'); RW=int(os.environ.get('WIDTH','1920')); SPP=int(os.environ.get('SPP','9'))
ONE=os.environ.get('SHOTS','').replace(',',' ').split()   # only the cameras of these shots
def name(st,su,mood,j): return f'{OUT}/{st}_{su}_{mood}_{j}.jpg'
def todo():
    """[(set, setup, mood)] that the shots really use"""
    return list(dict.fromkeys((s['set'],s['su'],s['mood']) for s in SHOTS if s.get('su') and (not ONE or str(s['i']) in ONE)))
def have(st,su,mood): return os.path.exists(name(st,su,mood,0))
def one(T,E,st,su,m):
    """one camera's photographs, made where they are missing (a photo machine that hung must not stop the render)"""
    s=dict(set=st,mood=m,cam=('abs',),cast={},t0=0.,t1=1.,i=-1,line=None,lib=1); E.C[-1]=cam(st,su); q=T.qs(s); os.makedirs(OUT,exist_ok=True); t0=time.time()
    for j,x in enumerate(q): p=f'/tmp/ph{os.getpid()}.png'; T.plate(s,p,res=(RW*11//10,RW*11//10*9//16),spp=SPP,q=x); PI.open(p).convert('RGB').save(name(st,su,m,j),quality=96,subsampling=0)
    print('PHOTO made here',st,su,m,round(time.time()-t0),flush=True)
def main(k,n):
    L=sorted(todo()); E=Ep([],{},'' ); os.makedirs(OUT,exist_ok=True); L=L[k*len(L)//n:(k+1)*len(L)//n]; t0=time.time()
    for st in dict.fromkeys(a for a,_,_ in L):
        T=Stage(E,st)
        for i,(a,su,m) in enumerate(L):
            if a!=st: continue
            s=dict(set=st,mood=m,cam=('abs',),cast={},t0=0.,t1=1.,i=i,line=None,lib=1); E.C[i]=cam(st,su); q=T.qs(s)
            if all(os.path.exists(name(st,su,m,j)) for j in range(len(q))): continue
            for j,x in enumerate(q): p=f'/tmp/ph{os.getpid()}.png'; T.plate(s,p,res=(RW*11//10,RW*11//10*9//16),spp=SPP,q=x); PI.open(p).convert('RGB').save(name(st,su,m,j),quality=96,subsampling=0)
            print('PHOTO',st,su,m,len(q),round(time.time()-t0),flush=True)
    print('PHOTOSDONE',k,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='list': print(len(todo()),todo())
    else: main(*map(int,sys.argv[1].split('/')))
