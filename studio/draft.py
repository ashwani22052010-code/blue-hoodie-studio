"""FILM=ep3 PHOTOS=/tmp/ph3 python studio/draft.py <set> <q,q> <out folder> [ids]: small stills of the shots with the fast renderer, from the (small) photo library"""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film,shots; from shots import SHOTS,V,CAMS
from ep import *; import fast,photos
from PIL import Image as PI
st,qs,OUTD=sys.argv[1:4]; ids=[int(x) for x in sys.argv[4].split(",")] if len(sys.argv)>4 else None
E=Ep(SHOTS,V,film.F+'/audio'); E.C=CAMS; L=[s for s in SHOTS if s['set']==st and (not ids or s['i'] in ids)]; os.makedirs(OUTD,exist_ok=True)
if L:
    T=Stage(E,st); R=fast.Fast(T,640,360); SETS[st][1](T.W,L[0]['mood'])
    for s in L:
        try:
            R.shot(s,[photos.name(st,s['su'],s['mood'],j) for j in range(len(T.qs(s)))])
            for q in qs.split(','): PI.fromarray(R.frame(s,s['t0']+float(q)*(s['t1']-s['t0'])*.999)).save(f'{OUTD}/{s["i"]:03d}_{s["line"]}_{q}.jpg',quality=90)
        except Exception as x: import traceback; print('FAIL',s['i'],s['line'],s['su'],traceback.format_exc().splitlines()[-3:],flush=True)
print('DRAFT',st,len(L),flush=True)
