"""FILM=x python studio/collide.py: nobody walks through a person, a bus or furniture. Looks at every shot of every set, many times a second.
People against people from where they stand; people against the room from the real triangles of the room."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film,shots; from shots import SHOTS,V,CAMS
from ep import *; import fast; from mathutils.bvhtree import BVHTree
E=Ep(SHOTS,V,film.F+'/audio'); E.C=CAMS; n=0; out={}
wide=lambda s,k:(PEOPLE[k]['b'].get('w',.9)*PEOPLE[k]['sc'] if k in PEOPLE else 1.)*s['cast'][k].get('sc',1)
def say(s,a,b,q,w): 
    x=out.setdefault((s['i'],s.get('su'),a,b),[q,q,w]); x[1]=q; x[2]=min(x[2],w)
for s in SHOTS:
    K=[k for k,a in s['cast'].items() if not a.get('ride')]; B=s.get('solid',[])
    for j in range(41):
        q=j/40; P={k:E.root(s,k,q*(s['t1']-s['t0']),q) for k in K}
        for i,a in enumerate(K):
            for b in K[i+1:]:
                d=math.hypot(P[a][0]-P[b][0],P[a][1]-P[b][1]); m=.86*(wide(s,a)+wide(s,b))
                if d<m and abs(P[a][2]-P[b][2])<4: say(s,a,b,q,round(d-m,2))
            for bx in B:
                x,y,w,h=bx(q); 
                if abs(P[a][0]-x)<w/2+.6 and abs(P[a][1]-y)<h/2+.6: say(s,a,'BUS',q,0)
for st in sorted({s['set'] for s in SHOTS}):
    T=Stage(E,st); R=fast.Fast(T,64,36); L=[s for s in SHOTS if s['set']==st]; SETS[st][1](T.W,L[0]['mood']); R.shot(L[0],[os.environ.get('BLK','/tmp/blk.png')]); vb=None
    bpy.context.view_layer.update(); VV=[]; FF=[]; dg=bpy.context.evaluated_depsgraph_get()
    for o in T.W['world_objs']:
        if o.type!='MESH' or 'sky' in o.name: continue
        me=o.evaluated_get(dg).to_mesh(); b=len(VV); VV+=[o.matrix_world@v.co for v in me.vertices]; FF+=[[b+i for i in f.vertices] for f in me.polygons]
    tr=BVHTree.FromPolygons(VV,FF)
    for s in L:
        for k,a in s['cast'].items():
            if a.get('ride'): continue
            sit=a.get('pose') or a.get('b','stand')!='stand'; w=wide(s,k); sc=a.get('sc',1)
            for j in range(21):
                q=j/20; x,y,z,r=E.root(s,k,q*(s['t1']-s['t0']),q)
                for h,rad in ((1.2,.30),(2.6,.42),(4.2,.62),(6.8,.80)):
                    if sit and h<5: continue
                    hit=tr.find_nearest(Vector((x,y,z+h*sc)),rad*w)
                    if hit[0] is not None: say(s,k,'ROOM z%.1f'%hit[0].z,q,round(hit[3]-rad*w,2)); break
for k,v in sorted(out.items()): print('HIT',k,'q %.2f-%.2f'%(v[0],v[1]),'deep',v[2])
print('COLLIDE',len(out),flush=True)
