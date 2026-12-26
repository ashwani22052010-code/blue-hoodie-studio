"""FILM=ep2 python studio/voice.py : two to five takes a line; keeps the one the recogniser understands best and whose pitch fits the speaker"""
import os,sys; F=os.path.abspath(os.environ["FILM"]); sys.path.insert(0,F); os.chdir(F)
import os,sys,time,re,json,difflib,numpy as np,soundfile as sf,torch,librosa
import script; from script import L,VOICES,PITCH; LG=getattr(script,'LANG','hi'); from voxcpm import VoxCPM; from faster_whisper import WhisperModel
os.makedirs("audio",exist_ok=True); m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate; w=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
norm=(lambda s: re.sub(r'[^a-z]','',s.lower())) if LG=='en' else lambda s: re.sub(r'[^\u0904-\u0939\u0958-\u0961]','',s.replace('ँ','').replace('ं',''))
def hear(a):
    y=librosa.resample(a.astype('f4'),orig_sr=sr,target_sr=16000); s,_=w.transcribe(y,language=LG,beam_size=1); return ' '.join(x.text for x in s),y
def f0(y): p,v,_=librosa.pyin(y,fmin=65,fmax=420,sr=16000,hop_length=512); q=p[v]; return float(np.nanmedian(q)) if v.sum()>3 else 0
def gen(tx,how,ref,seed): torch.manual_seed(seed); return m.generate(text=f'({how}){tx}',reference_wav_path=ref,cfg_value=2.0,inference_timesteps=10)
REF={k:f'audio/ref_{k}.wav' for k in 'nhkme' if os.path.exists(f'audio/ref_{k}.wav')}
for who,(desc,tx) in VOICES.items():
    f=f'audio/ref_{who}.wav'; REF[who]=f
    if not os.path.exists(f):
        best=None; lo,hi=PITCH.get(who,(60,420))
        for s in range(6):
            a=gen(tx,desc,None,41+s*17); h,y=hear(a); p=f0(y); r=difflib.SequenceMatcher(None,norm(h),norm(tx)).ratio()-(0 if lo<=p<=hi else .4); best=max(best or (-1,),(r,s),key=lambda q:q[0]); sf.write(f'audio/ref_{who}_{s}.wav',a,sr); print('REF',who,s,round(r,2),round(p),flush=True)
            if r>.86: break
        os.replace(f'audio/ref_{who}_{best[1]}.wav',f)
P={k:f0(librosa.load(v,sr=16000)[0]) for k,v in REF.items()}; print('PITCH',P,flush=True)
if os.environ.get('ONLYREF'): sys.exit()
SH=os.environ.get('SHARD'); only=[] if SH else sys.argv[1:]
ID=os.environ.get('IDS','').split()
if ID: L=[l for l in L if l['id'] in ID]
if SH: i_,n_=map(int,SH.split('/')); L=L[i_::n_]
info=json.load(open('takes.json')) if os.path.exists('takes.json') else {}
for l in L:
    if l['id'] in info and l['id'] not in only: continue
    best=None; how=l['how']; mx=len(l['tx'])/(11. if LG=='en' else 8.5)+2.2
    for k in range(5):
        a=gen(l['tx'],how,REF[l['who']],hash_:=(sum(map(ord,l['id']))*7+k*131+(900 if only else 0))); h,y=hear(a); r=difflib.SequenceMatcher(None,norm(h),norm(l['tx'])).ratio(); p=f0(y); d=abs(np.log2(max(p,50)/P[l['who']])) if p else .5; dur=len(a)/sr; sc=r-.25*max(0,d-.15)-.15*max(0,dur-mx)
        if best is None or sc>best[0]: best=(sc,r,p,dur,h); sf.write(f"audio/{l['id']}_raw.wav",a,sr)
        if k>=2 and best[0]>.80 or k>=1 and best[0]>.92 or os.environ.get('QUICK') and best[0]>.84: break
    info[l['id']]=dict(score=round(best[0],2),match=round(best[1],2),f0=round(best[2]),dur=round(best[3],2),heard=best[4]); json.dump(info,open('takes.json','w'),ensure_ascii=False,indent=0); print('V',l['id'],k+1,info[l['id']],flush=True)
print('VOICEDONE',flush=True)
