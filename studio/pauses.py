"""FILM=x python studio/pauses.py : when every word is spoken, without a speech model. The breaths of the voice are matched to the commas and full stops of the text, the words between two breaths share the time by their letters -> words.json.
Good to about a tenth of a second at the start of a phrase (cut there). align.py is finer, but needs its model from the internet."""
import os,sys,json,numpy as np,soundfile as sf; F=os.path.abspath(os.environ['FILM']); sys.path.insert(0,F); from script import L
wt=lambda w: len(''.join(c for c in w if c.isalnum()))+1.3; O={}
for l in L:
    f=f"{F}/audio/{l['id']}.wav"
    if not os.path.exists(f): continue
    y,sr=sf.read(f); h=sr//100; e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); e=np.convolve(e,np.ones(3)/3,'same'); q=e<max(.004,np.percentile(e,90)*.10); D=len(y)/sr; S=[]; i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>=7 and i>8 and j<len(q)-8: S.append((i/100,j/100))
            i=j
        else: i+=1
    W=l['tx'].split(); c=np.cumsum([0]+[wt(w) for w in W]); B=[i+1 for i,w in enumerate(W[:-1]) if w[-1] in '.,?!']; sil=sum(b-a for a,b in S); T=D-sil
    n,m=len(B),len(S); C=np.full((n+1,m+1),1e9); C[0]=0; P={}      # every comma looks for its breath; both may stay alone
    for i in range(1,n+1):
        for j in range(m+1):
            best=(C[i-1][j]+.30,'skip'); 
            if j:
                ex=c[B[i-1]]/c[-1]*T+sum(b-a for a,b in S[:j-1]); k=C[i-1][j-1]+(ex-S[j-1][0])**2*3-min(.4,S[j-1][1]-S[j-1][0])*.8+(.0 if W[B[i-1]-1][-1] in '.?!' else .03); best=min(best,(k,'take')); best=min(best,(C[i][j-1]+.02,'left'))
            C[i][j],P[i,j]=best
    i,j=n,int(np.argmin(C[n])); A=[]
    while i>0:
        a=P[i,j]
        if a=='take': A.append((B[i-1],*S[j-1])); i-=1; j-=1
        elif a=='skip': i-=1
        else: j-=1
    A=[(0,0.,.02)]+A[::-1]+[(len(W),D-.03,D)]; o=[]
    for (a,_,t0),(b,t1,_) in zip(A[:-1],A[1:]): k=c[a:b+1]; o+=[[round(t0+(t1-t0)*(k[x]-k[0])/(k[-1]-k[0]),2),round(t0+(t1-t0)*(k[x+1]-k[0])/(k[-1]-k[0]),2)] for x in range(b-a)]
    O[l['id']]=o; print(l['id'],round(D,2),' '.join(f"{w}@{t[0]}" for w,t in zip(W,o) if 1)[:330])
json.dump(O,open(F+'/words.json','w'))
