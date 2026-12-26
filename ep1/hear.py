import json,re,difflib,subprocess,librosa,sys
from faster_whisper import WhisperModel; from script import L
V=json.load(open('/tmp/V.json')); S0=V.pop('_start'); m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4); norm=lambda s: re.sub(r'[^\u0904-\u0939\u0958-\u0961]','',s.replace('ँ','').replace('ं','')); y,sr=librosa.load('/tmp/ep_mix.wav',sr=16000); bad=0
for l in [q for q in L if len(sys.argv)<2 or q['id'] in sys.argv]:
    a,d=V[l['id']]; x=y[int(max(0,a-S0-.1)*sr):int((a-S0+d+.25)*sr)]; h=' '.join(q.text for q in m.transcribe(x,language='hi',beam_size=1)[0]); r=difflib.SequenceMatcher(None,norm(h),norm(l['tx'])).ratio()
    if r<.8: bad+=1; print('H',l['id'],round(r,2),l['tx'],'|',h,flush=True)
print('HEARD',len(L)-bad,'of',len(L),flush=True)
