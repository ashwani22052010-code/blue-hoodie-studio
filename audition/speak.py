"""python audition/speak.py <i>: the lines with VoxCPM2 (20 steps), the recogniser and the pitch judge every take; the best stay"""
import sys,os,re,json,glob,shutil,difflib,numpy as np,soundfile as sf,torch,librosa; sys.path.insert(0,'audition'); from voices import V,LINES,REFTX; from faster_whisper import WhisperModel
n,e,d,(lo,hi)=V[int(sys.argv[1])]; os.makedirs('r',exist_ok=True); w=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
norm=lambda s: re.sub(r'[^a-z]','',s.lower())
def judge(f,tx):
    y,_=librosa.load(f,sr=16000); s,_=w.transcribe(y,language='en',beam_size=1); r=difflib.SequenceMatcher(None,norm(' '.join(x.text for x in s)),norm(tx)).ratio(); p,v,_=librosa.pyin(y,fmin=60,fmax=420,sr=16000,hop_length=512); q=p[v]
    f0=float(np.nanmedian(q)) if len(q)>3 else 0; sp=float(np.std(12*np.log2(q/f0))) if f0 else 0; return round(r,2),round(f0),round(sp,1),round(len(y)/16000,1)
info={}
if e!='qwc':
    from voxcpm import VoxCPM; m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate
    def gen(tx,ref,seed,f): torch.manual_seed(seed); sf.write(f,m.generate(text=tx,reference_wav_path=ref,cfg_value=2.0,inference_timesteps=20),sr)
    if e=='ref': ref=d
    else:
        if e=='vox': [gen(f'({d}){REFTX}',None,41+17*s,f'r/{n}_ref{s}.wav') for s in range(3)]
        c=[(f,judge(f,REFTX)) for f in sorted(glob.glob(f'r/{n}_ref?.wav'))]; [print('REF',*x,flush=True) for x in c]; ref=max(c,key=lambda x:x[1][0]-(0 if lo<=x[1][1]<=hi else .4)+.02*min(x[1][2],5))[0]
    shutil.copy(ref,f'r/{n}_ref.wav')
    for i,how,tx in LINES: [gen(f'({how}){tx}',ref,int(i)*131+s,f'r/{n}_{i}_{s}.wav') for s in range(2)]
for i,how,tx in LINES:
    c=[(f,judge(f,tx)) for f in sorted(glob.glob(f'r/{n}_{i}_?.wav'))]; b=max(c,key=lambda x:x[1][0]-(0 if lo<=x[1][1]<=hi else .2)+.02*min(x[1][2],5)); shutil.copy(b[0],f'r/{n}_{i}.wav'); info[i]=b[1]; print('L',n,i,c,flush=True)
json.dump(info,open(f'r/{n}.json','w'))
