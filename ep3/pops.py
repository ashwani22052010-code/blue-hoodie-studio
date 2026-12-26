"""after studio/words.py: the pops, exactly where the sound of them starts -> words.json"""
import json,os,sys,soundfile as sf,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from script import L; A=json.load(open(H+'/words.json')); T={l['id']:l['tx'] for l in L}
def seg(i):
    y,sr=sf.read(f'{H}/audio/{i}.wav'); h=sr//100; e=np.array([np.sqrt((y[k:k+h]**2).mean()) for k in range(0,len(y)-h,h)]); v=e>.09*np.percentile(e,97); S=[];k=0
    while k<len(v):
        if v[k]:
            j=k
            while j<len(v) and v[j:j+9].any(): j+=1
            S.append((k/100,j/100)); k=j
        else: k+=1
    return [s[0] for s in S if s[1]-s[0]>.05]
for i in list(A):
    if not os.path.exists(f'{H}/audio/{i}.wav'): continue
    if T[i].count('पॉप')==1 and T[i].rstrip('।!').endswith('पॉप'): A[i]=[seg(i)[-1]]
A['c09']=seg('c09'); A['i05']=[.03]; A['l04']=[.03]; A['h04']=[4.70]; A['e13']=[1.6,3.61,5.57]; A.pop('f10',None); json.dump(A,open(H+'/words.json','w')); print(A)
if len(sys.argv)>1: print(sys.argv[1],seg(sys.argv[1]))
