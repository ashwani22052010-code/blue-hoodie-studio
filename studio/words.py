"""FILM=ep3 python studio/words.py पॉप : when a word is spoken inside each sentence (seconds from the start of its wav) -> <film>/words.json"""
import os,sys,json,re,numpy as np,librosa; F=os.path.abspath(os.environ['FILM']); sys.path.insert(0,F); from script import L; from faster_whisper import WhisperModel
w=sys.argv[1]; P=F+'/words.json'; A=json.load(open(P)) if os.path.exists(P) else {}; T=[l for l in L if w in l['tx'] and l['id'] not in A and os.path.exists(f"{F}/audio/{l['id']}.wav")]; m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
for l in T:
    y,_=librosa.load(f"{F}/audio/{l['id']}.wav",sr=16000); s,_=m.transcribe(np.concatenate([np.zeros(6000,'f4'),y]),language='hi',beam_size=1,word_timestamps=True,initial_prompt=l['tx']); W=[(x.word.strip(' ,.!?।…'),max(0,x.start-.375),x.end-.375) for q in s for x in q.words]
    # onset: the loud start inside the word
    out=[]
    for t,a,b in W:
        if not re.match('^(पॉप|पाप|पप|पोप|पॉब|पौप)',t): continue
        i,j=int(a*16000),int(max(b,a+.1)*16000); e=np.array([np.sqrt((y[k:k+160]**2).mean()) for k in range(i,min(j,len(y)-160),160)] or [0]); k=int(np.argmax(e>.35*e.max())); out.append(round(a+k*.01,2))
    A[l['id']]=out; json.dump(A,open(P,'w')); print(l['id'],l['tx'].count(w),out,flush=True)
print('WORDSDONE')
