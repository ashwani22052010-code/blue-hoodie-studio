"""python audition/qwen.py <i>: the part of a voice that Qwen3-TTS makes"""
import sys,os,torch,soundfile as sf; sys.path.insert(0,'audition'); from voices import V,LINES,REFTX; from qwen_tts import Qwen3TTSModel
n,e,d,_=V[int(sys.argv[1])]; os.makedirs('r',exist_ok=True); T=2
load=lambda k: Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-'+k,device_map='cpu',dtype=torch.float32)
if e=='qwd':
    m=load('VoiceDesign')
    for s in range(3): torch.manual_seed(11+s); w,sr=m.generate_voice_design(text=REFTX,language='English',instruct=d); sf.write(f'r/{n}_ref{s}.wav',w[0],sr); print('Q',n,s,round(len(w[0])/sr,1),flush=True)
else:
    m=load('CustomVoice')
    for i,how,tx in LINES:
        for s in range(T): torch.manual_seed(int(i)*31+s); w,sr=m.generate_custom_voice(text=tx,language='English',speaker=d,instruct='Cinematic storyteller. '+how); sf.write(f'r/{n}_{i}_{s}.wav',w[0],sr); print('Q',n,i,s,round(len(w[0])/sr,1),flush=True)
