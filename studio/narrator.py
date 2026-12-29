"""The narrator's voice as it leaves a good studio: full below, clear above, close, even, no hall. narr(x): mono 48 kHz in, the same length out"""
import subprocess,numpy as np
AF=('highpass=f=65,equalizer=f=120:t=q:w=1:g=2,equalizer=f=320:t=q:w=1.1:g=-2.5,equalizer=f=3400:t=q:w=1:g=2.5,treble=g=3.5:f=9000:w=.6,'
    'acompressor=threshold=-24dB:ratio=3:attack=8:release=120:knee=6:makeup=1.6,deesser=i=.35:m=.5:f=.5')
def narr(x,af=AF):
    x=np.asarray(x,'f4'); r=np.sqrt((x[np.abs(x)>.02]**2).mean()); p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',af,'-f','f32le','-ac','1','-ar','48000','-'],input=x.tobytes(),capture_output=True,check=True)
    y=np.frombuffer(p.stdout,'f4').astype('f8'); y=np.pad(y,(0,max(0,len(x)-len(y))))[:len(x)]; q=y[np.abs(y)>.02]; return y*r/np.sqrt((q**2).mean())
