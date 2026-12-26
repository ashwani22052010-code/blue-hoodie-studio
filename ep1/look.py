"""python ep1/look.py film.mp4 : shots with a large flat black patch (a thing that lost its colours). Dark rooms can be false alarms: look at them."""
import subprocess,numpy as np,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shots import SHOTS; from scipy.ndimage import label
p=subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-vf','scale=320:180','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True); a=np.frombuffer(p.stdout,np.uint8).reshape(-1,180,320); bad=[]
for s in SHOTS:
    n=0
    for f in range(round(s['t0']*24)+2,round(s['t1']*24)-1,4):
        l,k=label(a[f]<6)
        if k: c=np.bincount(l.ravel())[1:]; b=c.max(); ys,xs=np.where(l==c.argmax()+1); n+=b>250 and b/((np.ptp(ys)+1)*(np.ptp(xs)+1))>.55
    if n>1: bad.append((s['i'],s['set'],s.get('mood'),int(n)))
print('LOOK AT',bad)
