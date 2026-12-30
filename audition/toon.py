"""python audition/toon.py <i> [design]: free narrators (VoxCPM2 / Qwen3-TTS, Apache 2.0) in the manner the owner likes (2026-12-30): a young man, very high energy, who plays all the people himself.
Every voice is invented from the words below; the recording he sent is only the description of the manner, it is never fed to the model. Each speaks English and Hindi."""
import sys,os,re,json,glob,shutil,difflib
REFTX="Wait, wait, wait! You will never believe what happened next! The whole class went silent. And then, boom! Everybody started screaming!"
D=[('vox',"A hyper energetic young man, twenty years old, bright high tenor voice, animated cartoon storyteller, shouting with excitement, laughing, fast talking, huge pitch swings, comedic voice actor"),
   ('vox',"A young male cartoon voice actor, playful, cheeky, loud and lively, light voice, very fast and rhythmic, exaggerated emotions, amazed, always smiling"),
   ('vox',"An excited teenage boy narrator, eighteen, clear bright voice, breathless enthusiasm, dramatic gasps, funny, theatrical, very expressive YouTube animation storyteller"),
   ('vox',"A charismatic young Indian man, energetic YouTube story narrator, bright lively voice, very dramatic and funny, fast, big emotional reactions, voice acting"),
   ('qwd',"A hyper energetic young man of twenty with a bright, light tenor voice. Comedic cartoon storyteller and voice actor: fast, loud, laughing, gasping, with huge pitch swings and exaggerated emotions.")]
V=[(d,s) for s in(0,1) for d in range(5)]          # ten machines: every description twice, with other seeds
LINES=[('1','very excited, fast, loud','en',"What if your clone went to school for you?","क्या हो अगर तुम्हारी जगह, तुम्हारा क्लोन स्कूल जाए?"),
 ('2','laughing, cheeky, quick','en',"He does the homework. He takes the test. And you? You're still in bed!","होमवर्क वो करेगा, एग्ज़ाम वो देगा। और तुम? तुम तो अभी भी बिस्तर में हो!"),
 ('3','an angry father shouting','en',"What?! Who are you? And who is that boy in the kitchen?!","क्या?! तुम कौन हो? और रसोई में वो लड़का कौन है?!"),
 ('4','whispering, scared, slow suspense','en',"You grab his arm. You look for the mark. Nothing. And then, you look at your own.","तुम उसका हाथ पकड़ते हो। निशान ढूंढते हो। कुछ नहीं। और फिर, तुम अपना हाथ देखते हो।")]
if __name__=='__main__':
    i=int(sys.argv[1]); d,s0=V[i]; e,desc=D[d]; n=f't{i}'; os.makedirs('r',exist_ok=True); import torch,soundfile as sf
    if len(sys.argv)>2:
        if e!='qwd': sys.exit()
        from qwen_tts import Qwen3TTSModel; m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.float32)
        for s in range(3): torch.manual_seed(500*s0+s); w,sr=m.generate_voice_design(text=REFTX,language='English',instruct=desc); sf.write(f'r/{n}_ref{s}.wav',w[0],sr)
        sys.exit()
    import numpy as np,librosa; from faster_whisper import WhisperModel; from voxcpm import VoxCPM
    w=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4); m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate
    norm=dict(en=lambda s: re.sub(r'[^a-z]','',s.lower()),hi=lambda s: re.sub(r'[^\u0904-\u0939\u0958-\u0961]','',s))
    def judge(f,tx,lg):
        y,_=librosa.load(f,sr=16000); t,_=w.transcribe(y,language=lg,beam_size=1); r=difflib.SequenceMatcher(None,norm[lg](' '.join(x.text for x in t)),norm[lg](tx)).ratio(); p,v,_=librosa.pyin(y,fmin=70,fmax=500,sr=16000,hop_length=512); q=p[v]; f0=float(np.median(q)) if len(q)>3 else 0
        return round(r,2),round(f0),round(float(np.ptp(np.percentile(12*np.log2(q/f0),[10,90]))),1) if f0 else 0,round(len(y)/16000,1)
    def gen(tx,ref,seed,f): torch.manual_seed(seed); sf.write(f,m.generate(text=tx,reference_wav_path=ref,cfg_value=2.0,inference_timesteps=16),sr)
    if e=='vox': [gen(f'({desc}){REFTX}',None,900*s0+31*s+5,f'r/{n}_ref{s}.wav') for s in range(3)]
    c=[(f,judge(f,REFTX,'en')) for f in sorted(glob.glob(f'r/{n}_ref?.wav'))]; [print('REF',*x,flush=True) for x in c]
    ref=max(c,key=lambda x: x[1][0]-(0 if 130<=x[1][1]<=290 else .5)+.03*min(x[1][2],14)-.02*x[1][3])[0]; info=dict(ref=[ref]+[x[1] for x in c])
    for lg,k in(('en',3),('hi',4)):
        for L in LINES:
            best=None
            for t in range(2):
                f=f'r/{n}_{lg}{L[0]}_{t}.wav'; gen(f'({L[1]}){L[k]}',ref,int(L[0])*131+t*7+s0,f); j=judge(f,L[k],lg); best=max(best or ((-1,),''),(j,f),key=lambda q:q[0][0])
                if j[0]>(.9 if lg=='en' else .75): break
            shutil.copy(best[1],f'r/{n}_{lg}{L[0]}.wav'); info[lg+L[0]]=best[0]; print('L',n,lg,L[0],best[0],flush=True); json.dump(info,open(f'r/{n}.json','w'))
