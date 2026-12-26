"""quick <set|all> [q] [i,j,..]  small stills | job k/n  final frames of a share of the shots, encoded one clip per shot"""
import os,sys,time,subprocess; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/../engine']
import shots; from shots import SHOTS,V,PAP
import ep; from ep import *
HERE=os.path.dirname(os.path.abspath(__file__))   # the star import above brings in the engine's own HERE
assert os.path.exists(HERE+'/audio/b03.wav'),'voices missing'
ep.PAPERS.update(PAP); E=Ep(SHOTS,{**V,'b1':shots.MARK['BHAG']+.52},HERE+'/audio',HERE+'/cams.json'); RW=int(os.environ.get('WIDTH','2560')); RH=RW*9//16
def quick(sets,q,only):
    for st in sets:
        T=Stage(E,st)
        for s in SHOTS:
            if s['set']!=st or (only and s['i'] not in only) or s.get('white'): continue
            for qq in q:
                try: T.quick(s,qq,f'/tmp/q/{s["i"]:03d}_{qq}.png')
                except Exception as x: import traceback; print('FAIL',s['i'],s['line'],repr(x),traceback.format_exc().splitlines()[-3:-1],flush=True)
        print('QDONE',st,flush=True)
def jobs(n):
    """whole shots, one set per job, balanced by what they cost"""
    cost=lambda s: 0 if s.get('white') else 15*(1 if s['cam'][0]=='pov' else 2)+round((s['t1']-s['t0'])*24); tot=sum(map(cost,SHOTS)); out=[]
    for st in('cor','bed','cls','str'):
        L=[s for s in SHOTS if s['set']==st]; k=max(1,round(n*sum(map(cost,L))/tot)); b=[[0,[]] for _ in range(k)]
        for s in sorted(L,key=cost,reverse=True): m=min(b,key=lambda q:q[0]); m[0]+=cost(s); m[1].append(s)
        out+=[(c,sorted(x,key=lambda s:s['i'])) for c,x in b if x]
    return out
def job(k,n):
    J=jobs(n)
    if k>=len(J): return
    todo=[s for s in J[k][1]]; os.makedirs('/tmp/j',exist_ok=True); os.makedirs(HERE+'/seg',exist_ok=True); st=todo[0]['set']; T=Stage(E,st); t0=time.time()
    for s in todo:
        if not s.get('white'): [T.plate(s,f'/tmp/j/p{s["i"]}_{j}.png',res=(RW*11//10,RH*11//10),spp=7,q=q) for j,q in enumerate(T.qs(s))]; print('PL',s['i'],s['line'],round(time.time()-t0),flush=True)
    T.go_live(RW,RH); enc=[]
    for s in todo:
        a,b=round(s['t0']*24),round(s['t1']*24)
        if not s.get('white'):
            T.use(s,[f'/tmp/j/p{s["i"]}_{j}.png' for j in range(len(T.qs(s)))])
            for f in range(a,b): T.frame(s,f/24,f'/tmp/j/f{f:05d}.png')
        enc.append(subprocess.Popen([sys.executable,os.path.abspath(__file__),'enc',str(s['i'])]))   # graded and packed while the next shot renders
        if len(enc)>1: assert enc.pop(0).wait()==0,'encoding failed'
        print('SHOT',s['i'],s['line'],b-a,round(time.time()-t0),flush=True)
    for p in enc: assert p.wait()==0,'encoding failed'
    print('JOBDONE',k,flush=True)
def encode(i):
    import post; s=SHOTS[i]; a,b=round(s['t0']*24),round(s['t1']*24); post.encode(s,a,b,'/tmp/j',f'{HERE}/seg/{i:03d}.mp4')
    for f in range(a,b):
        try: os.remove(f'/tmp/j/f{f:05d}.png')
        except OSError: pass
if __name__=='__main__':
    m=sys.argv[1]
    if m=='job': job(*map(int,sys.argv[2].split('/')))
    if m=='enc': encode(int(sys.argv[2]))
    if m=='jobs': J=jobs(int(sys.argv[2])); print(len(J),[c for c,_ in J])
    if m=='quick': os.makedirs('/tmp/q',exist_ok=True); quick(['cor','bed','cls','str'] if sys.argv[2]=='all' else sys.argv[2].split(','),[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else '.6').split(',')],[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None)
