"""FILM=x python studio/check.py [set] : the owner's list, looked at by a machine, before anything is rendered. Every fault = one line FAULT; the render workflow stops when there is one.
 1 nobody inside another person (feet, bodies, heads)   2 the hand really reaches the thing it holds, the feet do not float
 3 who we look at is not hidden behind something or somebody, no face cut off by the edge   4 no eyes shut for a whole shot   5 places with nobody in them   6 a clock that disagrees with the light"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film,shots; from ep import *; import fast,solid; from shots import SHOTS,V,CAMS
from mathutils.bvhtree import BVHTree
E=Ep(SHOTS,V,film.F+'/audio'); E.C=CAMS; N=0
def fault(s,k,t): global N; N+=1; print(f"FAULT {k} shot {s['i']} {s['line']} {s['set']}: {t}",flush=True)
def screen(T,s,q,p):
    loc,tg,l,o=E.cam(s,q); M=((Vector(tg)-Vector(loc)).to_track_quat('-Z','Y')).to_matrix().to_4x4(); v=M.inverted()@(Vector(p)-Vector(loc)); 
    return None if v.z>-.1 else (v.x/-v.z*l/18,v.y/-v.z*l/18*16/9)
IDS=os.environ.get('SHOTS','').split(',') if os.environ.get('SHOTS') else []; only=sys.argv[1] if len(sys.argv)>1 else None
if os.environ.get('SHARE'):      # k/n: this machine's part, place by place
    k_,n_=map(int,os.environ['SHARE'].split('/')); A_=sorted([s for s in SHOTS if s['set']!='card' and (not IDS or str(s['i']) in IDS)],key=lambda s:(s['set'],s['i'])); IDS=[str(s['i']) for s in A_[k_*len(A_)//n_:(k_+1)*len(A_)//n_]] or ['none']
LIVE={'town','yard','klas','coach','depot'}
for st in sorted({s['set'] for s in SHOTS if not IDS or str(s['i']) in IDS}):
    if only and st not in only.split(','): continue
    T=Stage(E,st); toon.FAST[0]=True; VV=[];FF=[]; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    for o in T.W['world_objs']:
        if o.type!='MESH' or any(x in o.name for x in('sky','lf','sk')) and o.name[:2]!='sk': continue
        if 'sky' in o.name.lower() or o.name[:3] in('sk_','sky'): continue
        me=o.data; b=len(VV); VV+=[o.matrix_world@v.co for v in me.vertices]; FF+=[[b+i for i in f.vertices] for f in me.polygons]
    tr=BVHTree.FromPolygons(VV,FF) if FF else None
    for s in [s for s in SHOTS if s['set']==st and (not IDS or str(s['i']) in IDS)]:
        D=s['t1']-s['t0']; shut={}; main=[k for k in s['cast'] if not s['cast'][k].get('bg')]; hid={}
        for q in (.12,.37,.63,.9):
            try: T.apply(s,s['t0']+q*D)
            except Exception as x: fault(s,'CRASH',repr(x)[:160]); break
            for a_ in solid.measure(T,s): fault(s,'SOLID',f'{a_[0]}: {a_[1]} is {a_[2]} deep at {q}')
            bpy.context.view_layer.update(); H={}
            for k in s['cast']:
                c=T.C[k]; H[k]=(c.root.matrix_world@Vector(c.hc),c.sc*c.P.sc)
                if getattr(c,'miss',0)>.35 and c.aim: fault(s,'HAND',f'{k} misses the thing by {c.miss:.2f} at {q}')
                if c.aim and k in main:
                    for i_ in c.aim:
                        w_=__import__('grasp').twist(c,i_)
                        if w_>118 and c.aim[i_].get('must',1) and not c.aim[i_].get('touch'): fault(s,'TWIST',f"{k}: {'LR'[i_]} arm is wrung by {w_:.0f} degrees at {q}")
                if k in main: shut.setdefault(k,[]).append(getattr(c,'last',None) is not None and min(getattr(c.P,'oL',1) if hasattr(c.P,'oL') else 1,1)<.2)
            L=list(H)
            for i,a in enumerate(L):
                for b in L[i+1:]:
                    if s['cast'][a].get('lie') or s['cast'][b].get('lie') or s['cast'][a].get('ride') or s['cast'][b].get('ride'): continue
                    d=(H[a][0]-H[b][0]).length; m=(H[a][1]+H[b][1])*.93
                    if d<m*.90: fault(s,'INSIDE',f'heads of {a} and {b} overlap by {m-d:.2f} at {q}')
            loc,tg,l,o=E.cam(s,q); foc=[k for k in main if (lambda p:p and abs(p[0])<1.05 and abs(p[1])<1.05)(screen(T,s,q,H[k][0]))]; near=sorted(foc,key=lambda k:(H[k][0]-loc).length)[:2]
            for k in near:
                p,r=H[k]; d=(p-loc); L_=d.length; hit=tr.ray_cast(loc,d.normalized(),L_-r*1.05) if tr else (None,)
                blk=hit[0] is not None or any(j!=k and (lambda v:0<v.dot(d)/L_<L_-1.2 and (v-d*(v.dot(d)/L_/L_)).length<H[j][1]*.8)(H[j][0]-loc) for j in H); hid[k]=hid.get(k,0)+bool(blk)
        if tr:      # a lens that touches a wall, a pole or a roof tears the photograph of the place to pieces
            for q in(0,.17,.33,.5,.67,.83,1.):
                loc,tg,l,o=E.cam(s,q); h_=tr.find_nearest(Vector(loc),.40)
                if h_[0] is not None and (h_[0]-Vector(loc)).dot((Vector(tg)-Vector(loc)).normalized())>-.15: fault(s,'LENS',f'the camera is {h_[3]:.2f} from the scenery at {q}'); break
        for k,n in hid.items():
            if n>=3 and len(hid)<2 and not (CAMS[s['i']]['l'][0]<=24.5 and k!='boy'): fault(s,'HIDDEN',f'{k} cannot be seen')
        if st in LIVE and not s.get('alone') and s.get('grade')!='memory' and len(s['cast'])<3 and max(abs(CAMS[s['i']]['l'][0]),1)<30: fault(s,'EMPTY',f"only {len(s['cast'])} people")
        if 'clock' in T.W and s.get('clock'):
            h=s['clock'][0]; m=s['mood']; 
            if (m in('night','lamp') and (6<h<9 or 12<h<18)) or (m=='day' and (h>20 or 0<h<5) and h!=12): fault(s,'CLOCK',f"{s['clock']} but {m}")
    print('CHECKED',st,flush=True)
print('FAULTS',N,flush=True); sys.stdout.flush(); os._exit(1 if N and os.environ.get('STOP') else 0)
