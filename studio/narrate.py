"""FILM=x python studio/narrate.py check | say <voice id> | cut
check: do the words of say.py and script.py agree, how many credits (nothing is sent). say: the whole film in ONE request, kept as audio/full.mp3 + full.json (refuses when it is there already: credits are the owner's).
cut: the lines out of it (audio/<id>.wav, long pauses shortened, BREATH of say.py put in) and words.json, as often as you like."""
import os,sys,re,json,numpy as np; F=os.path.abspath(os.environ['FILM']); sys.path[:0]=[F,os.path.dirname(os.path.abspath(__file__))]; os.chdir(F)
from script import L,PAUSE; import say; from say import SAY; BR=getattr(say,'BREATH',{}); import eleven,soundfile as sf
nm=lambda w: re.sub(r"[^a-z0-9]",'',w.lower()); plain=lambda t: re.sub(r'\[[^\]]*\]',' ',t).split(); what=sys.argv[1]; PT=getattr(say,'PARTS',None); GR=[('audio/full'+('' if not PT else f'_{p}'),[l for l in L if not PT or l['id'][0] in p]) for p in(PT or('',))]; FT=lambda G:'\n\n'.join(SAY[l['id']] for l in G); FULL=''.join(FT(G) for _,G in GR); assert sum(len(G) for _,G in GR)==len(L)
bad=[l['id'] for l in L if [nm(w) for w in plain(SAY[l['id']])]!=[nm(w) for w in l['tx'].split()]]; assert not bad and len(SAY)==len(L),f'other words: {bad}'
if what=='check': print('OK',len(L),'lines',len(FULL),'characters, about',round(len(FULL)*.45),'credits')
if what=='say':      # long films in parts (PARTS of say.py: first letters of the line ids); a part that is there is never paid for again
    os.makedirs('audio',exist_ok=True)
    for f,G in GR:
        if len(sys.argv)>3 and not f.endswith('_'+sys.argv[3]): continue      # say <voice> a : only this part (the opening, so that the owner can hear it first)
        if os.path.exists(f+'.mp3'): print('already spoken',f); continue
        x,w,c=eleven.say(FT(G),sys.argv[2],keep=f); print('SAID',f,round(len(x)/48000,1),'s',c,'credits',len(w),'words',flush=True)
import subprocess; A={}; tot=0; RT=[]
def cut(f,L):
    global tot
    J=json.load(open(f+'.json')); W=eleven.words(J['al']); y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True,check=True).stdout,'f4').astype('f8')
    h=480; e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); on=e>max(.003,np.percentile(e,95)*.035); k=0; R=[]
    for l in L: n=len(l['tx'].split()); R.append(W[k:k+n]); k+=n
    assert k==len(W) and all([nm(a[0]) for a in r]==[nm(w) for w in l['tx'].split()] for r,l in zip(R,L)),'words do not fit'
    def gap(a,b):      # the middle of the longest silence between two words
        i,j=int(a*100),max(int(a*100)+2,int(b*100)); best=(0,(i+j)//2); s=None
        for q in range(i,j+1):
            if q<j and q<len(on) and not on[q]: s=q if s is None else s
            elif s is not None: best=max(best,(q-s,(s+q)//2)); s=None
        return best[1]
    CU=getattr(say,'CUTS',{}); C=[0]+[int(CU[l['id']]*100) if l['id'] in CU else gap(a[-1][2]-.10,b[0][1]+.06) for a,b,l in zip(R[:-1],R[1:],L[1:])]+[len(on)]
    for l,r,a,b in zip(L,R,C[:-1],C[1:]):
        ix=np.where(on[a:b])[0]+a; i,z=max(a,ix[0]-3),min(b,ix[-1]+9); mx=int(PAUSE.get(l['id'],.42)*100); keep=[]
        while i<z:
            if on[i]: keep.append(i); i+=1; continue
            j=i
            while j<z and not on[j]: j+=1
            keep+=list(range(i,j)) if j-i<=mx else list(range(i,i+mx//2))+list(range(j-mx+mx//2,j)); i=j
        for n_,sec in BR.get(l['id'],{}).items():      # a breath more after this word, in the quietest place
            m=gap(r[n_][2]-.06,r[n_+1][1]+.04); q=int(np.searchsorted(keep,m)); keep[q:q]=[-1]*int(sec*100)
        o=np.concatenate([y[q*h:(q+1)*h] if q>=0 else np.zeros(h) for q in keep]); TM=1.
        if getattr(say,'PACE',None):      # letters a second of real speech; what is quicker is slowed down without changing the pitch (owner, 2026-12-30: too fast at the start)
            sp=sum(on[q] for q in keep if q>=0)/100; cps=len(re.sub(r'[^a-zA-Z0-9]','',l['tx']))/max(.3,sp); TM=float(np.clip(say.PACE/cps,.86,1.)); RT.append((l['id'],round(cps,1),round(TM,2)))
            if TM<.985: o=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'rubberband=tempo={TM:.3f}:formant=preserved:pitchq=quality','-f','f32le','-'],input=o.astype('f4').tobytes(),capture_output=True,check=True).stdout,'f4').astype('f8').copy()
            else: TM=1.
        o[:240]*=np.linspace(0,1,240); o[-480:]*=np.linspace(1,0,480); act=np.abs(o)>.02; o=o/np.sqrt((o[act]**2).mean())*.12; sf.write(f"audio/{l['id']}.wav",np.clip(o,-1,1),48000,subtype='PCM_16')
        kk=np.array(keep); kp=np.where(kk>=0)[0]; t=lambda s: round(float(kp[min(len(kp)-1,int(np.searchsorted(kk[kp],s*100)))])/100/TM,2); A[l['id']]=[[round(max(0,t(p)-getattr(say,'LEAD',{}).get(l['id'],{}).get(n_,0)),2),t(q)] for n_,(_,p,q) in enumerate(r)]; tot+=len(o)/48000; print(l['id'],round(len(o)/48000,2),'s gap before',round((ix[0]-a)/100,2))
if what=='cut':
    [cut(*g) for g in GR if len(sys.argv)<3 or g[0].endswith('_'+sys.argv[2])]; json.dump(A,open('words.json','w')); print('CUT',round(tot,1),'s',' '.join(f'{a}:{b}:{c}' for a,b,c in RT))
