"""FILM=ep2 python studio/render.py  quick <set|all> [q,q] [i,j]  small stills into /tmp/q | job k/n  a share of the final frames | jobs n | clips  names and lengths"""
import os,sys,time,subprocess,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film,shots; from shots import SHOTS,V
import ep; from ep import *
F=film.F; HERE=os.path.dirname(os.path.abspath(__file__)); ep.PAPERS.update(getattr(shots,'PAP',{})); E=Ep(SHOTS,V,F+'/audio',F+'/cams.json'); RW=int(os.environ.get('WIDTH','2560')); RH=RW*9//16; SEG=F+'/seg'; J_=f'/tmp/j_{os.path.basename(F)}'
PART=os.environ.get('PART') or 'all'; HAVE=lambda s: not s['line'] or os.path.exists(f"{F}/audio/{s['line']}.wav")   # part=voiced: every shot whose sentence is already spoken
MINE=[s for s in SHOTS if HAVE(s)] if PART=='voiced' else [s for s in SHOTS if PART=='all' or PART!='list' and (PART=='silent')==(not s['line']) or str(s['i']) in os.environ.get('ALSO','').split(',')]   # silent shots have a fixed length: they can be made before the voices exist
miss=[] if PART in('silent','voiced') else [l['id'] for l in film.LINES if not os.path.exists(f"{F}/audio/{l['id']}.wav")]
def quick(sets,q,only):
    for st in sets:
        T=Stage(E,st)
        for s in SHOTS:
            if s['set']!=st or (only and s['i'] not in only): continue
            for qq in q:
                try: T.quick(s,qq,f'/tmp/q/{s["i"]:03d}_{qq}.png')
                except Exception: import traceback; print('FAIL',s['i'],s['line'],traceback.format_exc().splitlines()[-4:],flush=True)
        print('QDONE',st,flush=True)
def jobs(n):
    """whole shots, one place per job, balanced by what they cost"""
    cost=lambda s: 0 if s.get('card') else 24+round((s['t1']-s['t0'])*24); LV=[s for s in MINE if not s.get('card')]; tot=sum(map(cost,LV)); st_=list(dict.fromkeys(s['set'] for s in LV))
    if not LV: return [(0,MINE)]
    share={st:n*sum(cost(s) for s in LV if s['set']==st)/tot for st in st_}; k={st:max(1,int(v)) for st,v in share.items()}
    while sum(k.values())<n: st=max(st_,key=lambda q:share[q]/k[q]); k[st]+=1
    out=[]
    for st in st_:
        b=[[0,[]] for _ in range(k[st])]
        for s in sorted([s for s in LV if s['set']==st],key=cost,reverse=True): m=min(b,key=lambda q:q[0]); m[0]+=cost(s); m[1].append(s)
        out+=[(c,sorted(x,key=lambda s:s['i'])) for c,x in b if x]
    out[0][1].extend(s for s in MINE if s.get('card')); return out
px=lambda p: np.asarray(PI.open(p).convert('RGB')).astype('f4')
def job(k,n,ids=None):
    assert not miss,('voices missing',miss); J=jobs(n)
    if k>=len(J): return
    todo=J[k][1] if not ids else [s for s in SHOTS if s['i'] in ids]; os.makedirs(J_,exist_ok=True); os.makedirs(SEG,exist_ok=True); live=[s for s in todo if not s.get('card')]; T=Stage(E,live[0]['set']) if live else None; t0=time.time(); enc=[]
    for s in live: [T.plate(s,f'{J_}/p{s["i"]}_{j}.png',res=(RW*11//10,RH*11//10),spp=9,q=q) for j,q in enumerate(T.qs(s))]; print('PL',s['i'],s['line'],round(time.time()-t0),flush=True)
    if live: T.go_live(RW,RH,12)
    for s in todo:
        a,b=round(s['t0']*24),round(s['t1']*24); fr=lambda f:f'{J_}/f{f:05d}.png'
        if not s.get('card'):
            T.use(s,[f'{J_}/p{s["i"]}_{j}.png' for j in range(len(T.qs(s)))]); R_=bpy.context.scene.render
            for f in range(a,b): T.frame(s,f/24,fr(f))
            # the machine checks itself: some frames once more with a renderer that remembers nothing; if anything differs, the whole shot again that way
            R_.use_persistent_data=False; bad=0
            for f in {a+1,(a+b)//2,b-1}: T.frame(s,f/24,f'{J_}/chk.png'); d=np.abs(px(f'{J_}/chk.png')-px(fr(f))).mean(2); bad=max(bad,float((d>30).mean()*100))
            if bad>.02:
                print('REDO',s['i'],round(bad,3),flush=True)
                for f in range(a,b): T.frame(s,f/24,fr(f))
            R_.use_persistent_data=True
        enc.append(subprocess.Popen([sys.executable,os.path.abspath(__file__),'enc',str(s['i'])]))
        if len(enc)>1: assert enc.pop(0).wait()==0,'encoding failed'
        print('SHOT',s['i'],s['line'],b-a,round(time.time()-t0),flush=True)
    for p in enc: assert p.wait()==0,'encoding failed'
    print('JOBDONE',k,flush=True)
def job_lib(k,n,ids=None):
    """a film with a photo library (setups.py): only the live picture is made here, with the fast renderer. Photos: <film>/photos"""
    import fast,photos,shots; E.C=shots.CAMS; L=[s for s in MINE if not ids or s['i'] in ids]; gone={(s['set'],s['su'],s['mood']) for s in L if not photos.have(s['set'],s['su'],s['mood'])}; assert len(gone)<=40,('photographs missing',len(gone)); cost=lambda s: 14+round((s['t1']-s['t0'])*24*(1+len(s['cast'])*.25))+(110 if (s['set'],s['su'],s['mood']) in gone else 0)
    if not ids:
        L.sort(key=lambda s:(s['set'],s['mood'],s['i'])); tot=sum(map(cost,L)); acc=0; mine=[]
        for s in L:
            if k*tot/n<=acc+cost(s)/2<(k+1)*tot/n: mine.append(s)
            acc+=cost(s)
        L=mine
    os.makedirs(SEG,exist_ok=True); t0=time.time()
    for st in dict.fromkeys(s['set'] for s in L):
        T=Stage(E,st); [photos.one(T,E,*c) for c in dict.fromkeys((s['set'],s['su'],s['mood']) for s in L if s['set']==st) if c in gone and not photos.have(*c)]; R=fast.Fast(T,RW,RH); SETS[st][1](T.W,'day'); print('STAGE',st,round(time.time()-t0),flush=True)
        for s in L:
            if s['set']!=st: continue
            R.shot(s,[photos.name(st,s['su'],s['mood'],j) for j in range(len(T.qs(s)))]); fast_shot(R,s,f"{SEG}/{s['i']:03d}.mp4"); open(f"{SEG}/done_{s['i']:03d}",'w').close(); print('SHOT',s['i'],s['line'],round((s['t1']-s['t0'])*24),round(time.time()-t0),flush=True)
        R.c.release()
    print('JOBDONE',k,flush=True)
def fast_shot(R,s,out):
    """the live frames of one shot with the fast renderer; grading and encoding run beside it"""
    import solid; solid.track(R.T,s)
    import post,queue,threading; a,b=round(s['t0']*24),round(s['t1']*24); Q=queue.Queue(6); err=[]
    def work():
        try: post.encode(s,a,b,None,out,src=lambda f:Q.get())
        except BaseException as x: err.append(x)
    th=threading.Thread(target=work,daemon=True); th.start()
    for f in range(a,b):
        if err: raise err[0]
        Q.put(R.frame(s,f/24))
    th.join(); assert not err,err
def encode(i):
    import post; s=SHOTS[i]; a,b=round(s['t0']*24),round(s['t1']*24); post.encode(s,a,b,J_,f'{SEG}/{i:03d}.mp4')
    for f in range(a,b):
        try: os.remove(f'{J_}/f{f:05d}.png')
        except OSError: pass
if __name__=='__main__':
    m=sys.argv[1]
    if m=='job': (job_lib if hasattr(shots,'CAMS') else job)(*map(int,sys.argv[2].split('/')),[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None)
    if m=='enc': encode(int(sys.argv[2]))
    if m=='missing':      # missing <folder>: the shots of this order that no machine has finished (no done_<shot> there), as a list of lists for up to 20 machines
        import json; D=sys.argv[2]; L=[s for s in MINE if not s.get('card') and not os.path.exists(f"{D}/done_{s['i']:03d}")]; c_=lambda s:20+(s['t1']-s['t0'])*24*(1+.5*len(s['cast'])+.25*len(s.get('livefx',[]))); n=min(20,len(L)); B_=[[0.,[]] for _ in range(n)]
        for s in sorted(L,key=c_,reverse=True): b=min(B_,key=lambda b:b[0]); b[0]+=c_(s); b[1].append(s['i'])
        print('MISSING',json.dumps([' '.join(map(str,sorted(b[1]))) for b in B_]),flush=True)
    if m=='jobs': J=jobs(int(sys.argv[2])); print(len(J),[c for c,_ in J])
    if m=='quick': os.makedirs('/tmp/q',exist_ok=True); quick(list(dict.fromkeys(s['set'] for s in SHOTS if s['set']!='card')) if sys.argv[2]=='all' else sys.argv[2].split(','),[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else '.6').split(',')],[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None)
