"""The narrator from ElevenLabs. The key never stands in a file: the owner saved it for this environment and the network adds it (header xi-api-key), so this runs in the session, not on GitHub.
say(text, voice, ...) -> (mono 48 kHz, [(word, start, end)], credits). Tags such as [whispers] [excited] [pause] direct the voice (eleven_v4) and are left out of the words."""
import json,re,base64,subprocess,time,urllib.request,urllib.error,numpy as np
API='https://api.elevenlabs.io/v1/text-to-speech/'; MODEL='eleven_v4'
VOICES=dict(channel='2sHDtJ9vNUL5hWA3s9kc',knox='fcIq3w0vHfdGR6gA3DHr',brian='nPczCjzI2devNBz1zQrb',adam='pNInz6obpgDQGcFmaJgB',liam='TX3LPaxmHKxFdv7VOQHJ',callum='N2lVS1w4EtoT3dr4eOWO',will='bIHbv24MWmeRgasZHmpp',chris='iP95p4xoKVk53GoZ742B',george='JBFqnCBsd6RMkjVDRZzb',bill='pqHfZKP75CvOlQylNhV4',charlie='IKne3meq5aSn9XLyUdCD')
def words(al):
    out=[]; w=''; a=b=0; tag=0
    for c,s,e in zip(al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']):
        if c=='[': tag=1
        if tag or c.isspace():
            if w: out.append((w,round(a,3),round(b,3))); w=''
            if c==']': tag=0
            continue
        if not w: a=s
        w+=c; b=e
    return out+([(w,round(a,3),round(b,3))] if w else [])
def say(text,voice,seed=7,stability=.35,similarity=.8,model=MODEL,tries=3,keep=None):
    """keep='path': the answer is written to path.mp3 and path.json at once, so what was paid for is never lost"""
    body=dict(text=text,model_id=model,seed=seed,voice_settings=dict(stability=stability,similarity_boost=similarity)); u=API+VOICES.get(voice,voice)+'/with-timestamps?output_format=mp3_44100_192'
    for k in range(tries):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,json.dumps(body).encode(),{'Content-Type':'application/json'}),timeout=120); d=json.load(r); cost=int(r.headers.get('character-cost') or 0); break
        except urllib.error.HTTPError as e:
            t=e.read().decode()[:300]
            if e.code not in(429,500,502,503) or k==tries-1: raise RuntimeError(f'{e.code} {t}')
            time.sleep(4*(k+1))
    if keep: open(keep+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); json.dump(dict(voice=voice,model=model,seed=seed,cost=cost,text=text,al=d.get('alignment') or d['normalized_alignment']),open(keep+'.json','w'))
    p=subprocess.run(['ffmpeg','-v','error','-i','-','-f','f32le','-ac','1','-ar','48000','-'],input=base64.b64decode(d['audio_base64']),capture_output=True,check=True)
    return np.frombuffer(p.stdout,'f4').astype('f8'),words(d.get('alignment') or d['normalized_alignment']),cost
