import subprocess,sys,glob,os
from concurrent.futures import ThreadPoolExecutor
def f(p):
    n=int(subprocess.run(['ffprobe','-v','error','-show_entries','stream=nb_frames','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().strip(',')); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-vf',f'select=eq(n\\,{int(n*.7)}),scale=384:216','-frames:v','1','/tmp/out/'+os.path.basename(p)[:-4]+'.png']); return os.path.basename(p)[:-4],n
r=dict(ThreadPoolExecutor(4).map(f,sorted(glob.glob('/tmp/out/seg/*.mp4'))))
sys.path.insert(0,'ep1'); from shots import SHOTS
print('clips',len(r),'wrong length or missing',[(s['i'],round((s['t1']-s['t0'])*24),r.get('%03d'%s['i'])) for s in SHOTS if r.get('%03d'%s['i'])!=round(s['t1']*24)-round(s['t0']*24)])
