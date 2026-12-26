"""FILM=ep2 python studio/cut.py : tight edges, long inner pauses shortened, same loudness for everyone"""
import os,sys; F=os.path.abspath(os.environ["FILM"]); sys.path.insert(0,F); os.chdir(F)
import glob,json,numpy as np,librosa,soundfile as sf; from script import L,SPEED as SP,PAUSE as K; tot=0
for l in L:
    f=f"audio/{l['id']}_raw.wav"
    if not os.path.exists(f): print('missing',l['id']); continue
    y,sr=librosa.load(f,sr=48000); h=480; en=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); q=en>max(.005,np.percentile(en,95)*.05); ix=np.where(q)[0]; a,b=max(0,ix[0]-2),min(len(q),ix[-1]+8); mx=int(K.get(l['id'],.40)*100); keep=[]; i=a
    while i<b:
        if q[i]: keep.append(i); i+=1; continue
        j=i
        while j<b and not q[j]: j+=1
        n=j-i; keep+=list(range(i,j)) if n<=mx else list(range(i,i+mx//2))+list(range(j-mx+mx//2,j)); i=j
    z=np.concatenate([y[k*h:(k+1)*h] for k in keep]); z=librosa.effects.time_stretch(z,rate=SP[l['who']]) if SP[l['who']]!=1 else z; n=240; z[:n]*=np.linspace(0,1,n); z[-n*2:]*=np.linspace(1,0,n*2); act=np.abs(z)>.02; z=z/np.sqrt((z[act]**2).mean())*.12; sf.write(f"audio/{l['id']}.wav",np.clip(z,-1,1),48000,subtype='PCM_16'); tot+=len(z)/48000
print('voice total',round(tot,1))
