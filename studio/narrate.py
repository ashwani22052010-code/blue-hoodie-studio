"""FILM=x python studio/narrate.py check | say <voice id> | cut
check: do the words of say.py and script.py agree, how many credits (nothing is sent). say: the whole film in ONE request, kept as audio/full.mp3 + full.json (refuses when it is there already: credits are the owner's).
cut: the lines out of it (audio/<id>.wav, long pauses shortened, BREATH of say.py put in) and words.json, as often as you like."""
import os,sys,re,json,numpy as np; F=os.path.abspath(os.environ['FILM']); sys.path[:0]=[F,os.path.dirname(os.path.abspath(__file__))]; os.chdir(F)
from script import L,PAUSE; import say; from say import SAY; BR=getattr(say,'BREATH',{}); import eleven,soundfile as sf
nm=lambda w: re.sub(r"[^a-z0-9]",'',w.lower()); plain=lambda t: re.sub(r'\[[^\]]*\]',' ',t).split(); FULL='\n\n'.join(SAY[l['id']] for l in L); what=sys.argv[1]
bad=[l['id'] for l in L if [nm(w) for w in plain(SAY[l['id']])]!=[nm(w) for w in l['tx'].split()]]; assert not bad and len(SAY)==len(L),f'other words: {bad}'
if what=='check': print('OK',len(L),'lines',len(FULL),'characters, about',round(len(FULL)*.45),'credits')
if what=='say':
    assert not os.path.exists('audio/full.mp3'),'already spoken: audio/full.mp3'; os.makedirs('audio',exist_ok=True); x,w,c=eleven.say(FULL,sys.argv[2],keep='audio/full'); print('SAID',round(len(x)/48000,1),'s',c,'credits',len(w),'words')
if what=='cut':
    import subprocess; J=json.load(open('audio/full.json')); W=eleven.words(J['al']); y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','audio/full.mp3','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True,check=True).stdout,'f4').astype('f8')
    h=480; e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); on=e>max(.003,np.percentile(e,95)*.035); k=0; R=[]
    for l in L: n=len(l['tx'].split()); R.append(W[k:k+n]); k+=n
    assert k==len(W) and all([nm(a[0]) for a in r]==[nm(w) for w in l['tx'].split()] for r,l in zip(R,L)),'words do not fit'
    def gap(a,b):      # the middle of the longest silence between two words
        i,j=int(a*100),max(int(a*100)+2,int(b*100)); best=(0,(i+j)//2); s=None
        for q in range(i,j+1):
            if q<j and q<len(on) and not on[q]: s=q if s is None else s
            elif s is not None: best=max(best,(q-s,(s+q)//2)); s=None
        return best[1]
    C=[0]+[gap(a[-1][2]-.10,b[0][1]+.06) for a,b in zip(R[:-1],R[1:])]+[len(on)]; A={}; tot=0
    for l,r,a,b in zip(L,R,C[:-1],C[1:]):
        ix=np.where(on[a:b])[0]+a; i,z=max(a,ix[0]-3),min(b,ix[-1]+9); mx=int(PAUSE.get(l['id'],.42)*100); keep=[]
        while i<z:
            if on[i]: keep.append(i); i+=1; continue
            j=i
            while j<z and not on[j]: j+=1
            keep+=list(range(i,j)) if j-i<=mx else list(range(i,i+mx//2))+list(range(j-mx+mx//2,j)); i=j
        for n_,sec in BR.get(l['id'],{}).items():      # a breath more after this word, in the quietest place
            m=gap(r[n_][2]-.06,r[n_+1][1]+.04); q=int(np.searchsorted(keep,m)); keep[q:q]=[-1]*int(sec*100)
        o=np.concatenate([y[q*h:(q+1)*h] if q>=0 else np.zeros(h) for q in keep]); o[:240]*=np.linspace(0,1,240); o[-480:]*=np.linspace(1,0,480); act=np.abs(o)>.02; o=o/np.sqrt((o[act]**2).mean())*.12; sf.write(f"audio/{l['id']}.wav",np.clip(o,-1,1),48000,subtype='PCM_16')
        kk=np.array(keep); kp=np.where(kk>=0)[0]; t=lambda s: round(float(kp[min(len(kp)-1,int(np.searchsorted(kk[kp],s*100)))])/100,2); A[l['id']]=[[round(max(0,t(p)-getattr(say,'LEAD',{}).get(l['id'],{}).get(n_,0)),2),t(q)] for n_,(_,p,q) in enumerate(r)]; tot+=len(o)/48000; print(l['id'],round(len(o)/48000,2),'s gap before',round((ix[0]-a)/100,2))
    json.dump(A,open('words.json','w')); print('CUT',round(tot,1),'s')
