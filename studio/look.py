"""FILM=x python studio/look.py lines|a01-b03 out.jpg [q,q] : small stills of these shots, room photographs included (kept in /tmp/lk_<film>). One process per place, 3 at a time."""
import os,sys,subprocess,time; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); OUT=f"/tmp/lk_{os.path.basename(os.path.abspath(os.environ['FILM']))}"; os.environ.setdefault('PHOTOS',OUT+'/ph'); os.environ.setdefault('WIDTH','640'); os.environ.setdefault('SPP','3')
import film,shots; from ep import *; import fast,photos; from PIL import Image as PI; from shots import SHOTS,V,CAMS
def want(a):
    ids=[l['id'] for l in film.LINES]; o=[]
    for p in a.split(','):
        if '-' in p and p.split('-')[0].isdigit(): o+=list(range(int(p.split('-')[0]),int(p.split('-')[1])+1))      # 39-82: shots by number
        elif '-' in p: x,y=p.split('-'); o+=ids[ids.index(x):ids.index(y)+1]
        elif p.isdigit(): o.append(int(p))
        else: o.append(p)
    return [s for s in SHOTS if s['line'] in o or s['i'] in o]
def one(st,L,qs):
    pass
    E=Ep(SHOTS,V,film.F+'/audio'); E.C=CAMS; Stage.qs=lambda T,s:[.5]; T=Stage(E,st); os.makedirs(photos.OUT,exist_ok=True); os.makedirs(OUT+'/st',exist_ok=True); W=int(os.environ['WIDTH'])
    for s in L:
        for j,x in enumerate(T.qs(s)):
            p=photos.name(st,s['su'],s['mood'],j)
            if not os.path.exists(p): q=f'/tmp/lk{os.getpid()}.png'; T.plate(s,q,res=(W*11//10,W*11//10*9//16),spp=int(os.environ['SPP']),q=x); tmp=f'{p}.{os.getpid()}.tmp'; PI.open(q).convert('RGB').save(tmp,format='JPEG',quality=92); os.replace(tmp,p)
    R=fast.Fast(T,W,W*9//16)
    for s in L:
        for q in qs:
            f=f"{OUT}/st/{s['i']:03d}_{q}.jpg"
            try: R.shot(s,[photos.name(st,s['su'],s['mood'],j) for j in range(len(T.qs(s)))]); PI.fromarray(R.frame(s,s['t0']+q*(s['t1']-s['t0'])*.999)).save(f,quality=90)
            except Exception: import traceback; print('FAIL',s['i'],s['line'],' | '.join(traceback.format_exc().splitlines()[-4:])[:700],flush=True); PI.new('RGB',(W,W*9//16),(200,40,40)).save(f)
        for k,c in T.C.items():
            if k in s['cast'] and getattr(c,'miss',0)>.12: print('SHORT ARM',s['i'],s['line'],k,round(c.miss,2),flush=True)
if __name__=='__main__':
    L=want(sys.argv[1]); qs=[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else '.5').split(',')]
    if len(sys.argv)>4: one(sys.argv[4],[s for s in L if s['set']==sys.argv[4]][int(sys.argv[5])::int(sys.argv[6])],qs); sys.stdout.flush(); os._exit(0)
    cnt={}; [cnt.__setitem__(s['set'],cnt.get(s['set'],0)+1) for s in L]; J=[(st,i,max(1,round(n/9))) for st,n in cnt.items() for i in range(max(1,round(n/9)))]; P=[]
    while J or P:
        while J and len(P)<3: st,i,n=J.pop(0); P.append(subprocess.Popen([sys.executable,__file__,sys.argv[1],sys.argv[2],','.join(map(str,qs)),st,str(i),str(n)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True))
        for p in P[:]:
            if p.poll() is not None: o=p.stdout.read(); P.remove(p); [print(l[:900]) for l in o.splitlines() if l.startswith(('FAIL','SHORT')) or 'Error' in l and 'Not freed' not in l]
        time.sleep(.3)
    from PIL import ImageDraw; F=[(s,q) for s in L for q in qs]; c=int(os.environ.get('COLS','4')); w,h=int(os.environ.get('CW','480')),int(os.environ.get('CW','480'))*9//16; W=PI.new('RGB',(w*c,h*((len(F)+c-1)//c))); d=ImageDraw.Draw(W)
    for n,(s,q) in enumerate(F):
        f=f"{OUT}/st/{s['i']:03d}_{q}.jpg"
        if os.path.exists(f): W.paste(PI.open(f).resize((w,h),PI.LANCZOS),(n%c*w,n//c*h)); d.text((n%c*w+4,n//c*h+3),f"{s['i']} {s['line']} {s['t1']-s['t0']:.1f}s",fill=(255,40,90))
    W.save(sys.argv[2],quality=92); print('LOOK',len(F))
