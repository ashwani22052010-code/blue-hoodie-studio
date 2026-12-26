"""FILM=x python studio/align.py k/n : when every written word is spoken -> <film>/words_k.json ; with 'join' all parts -> words.json"""
import os,sys,json,re,glob,numpy as np,librosa,difflib; F=os.path.abspath(os.environ['FILM']); sys.path.insert(0,F); import script; from script import L
if sys.argv[1]=='join':
    A=json.load(open(F+'/words.json')) if os.path.exists(F+'/words.json') else {}; [A.update(json.load(open(f))) for f in glob.glob(F+'/words_*.json')]; json.dump(A,open(F+'/words.json','w')); [os.remove(f) for f in glob.glob(F+'/words_*.json')]; print('words',len(A),'of',len(L)); sys.exit()
from faster_whisper import WhisperModel
ON=os.environ.get('IDS','').split(); k,n=map(int,sys.argv[1].split('/')); T=[l for l in L if (not ON or l['id'] in ON) and os.path.exists(f"{F}/audio/{l['id']}.wav")][k::n]; m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2); A={}; nm=lambda w:re.sub(r'[^a-z0-9\u0900-\u097f]','',w.lower())
for l in T:
    y,_=librosa.load(f"{F}/audio/{l['id']}.wav",sr=16000); s,_=m.transcribe(np.concatenate([np.zeros(4800,'f4'),y]),language=getattr(script,'LANG','hi'),beam_size=1,word_timestamps=True,initial_prompt=l['tx']); H=[(nm(x.word),max(0,x.start-.3),max(.05,x.end-.3)) for q in s for x in q.words]; W=[nm(w) for w in l['tx'].split()]; d=len(y)/16000; O=[None]*len(W)
    for a,b,c in difflib.SequenceMatcher(None,W,[h[0] for h in H],autojunk=False).get_matching_blocks():
        for j in range(c): O[a+j]=[round(H[b+j][1],2),round(H[b+j][2],2)]
    P=[(-1,0.)]+[(i,o[0]) for i,o in enumerate(O) if o]+[(len(W),d)]
    for i in range(len(W)):
        if O[i] is None: a=max(p for p in P if p[0]<i); b=min(p for p in P if p[0]>i); t=a[1]+(b[1]-a[1])*(i-a[0])/(b[0]-a[0]); O[i]=[round(t,2),round(min(d,t+.2),2)]
    A[l['id']]=O; print(l['id'],round(np.mean([w in [h[0] for h in H] for w in W]),2),' '.join(h[0] for h in H)[:90],flush=True)
json.dump(A,open(F+f'/words_{k}.json','w'))
