"""FILM=x python studio/frame.py [lines|numbers] : does every picture show what it should? A machine looks at each shot at three moments (small, without the room photographs, seconds a shot) and says
 CUT     a face we look at is cut off by the edge      HIDE  something or somebody is in front of it
 AWAY    everybody turns his back to us the whole time WALL  one thing fills more than half of the picture (a door, a sleeve before the lens)
 SMALL   the person the camera frames is tiny          DARK/NONE nobody of the cast can be seen
A shot may allow it: ok='AWAY CUT' in the shot. SHARE=k/n one machine's part. OUT=dir saves the grey pictures. The three moments are .15 .5 .85"""
import os,sys,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film,shots; from ep import *; import fast,numpy as np; from PIL import Image as PI; from shots import SHOTS,V,CAMS
W,H=480,270; GREY='/tmp/grey_photo.jpg'; PI.new('RGB',(528,297),(150,150,156)).save(GREY)
want=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='all' else None; L=[s for s in SHOTS if s['set']!='card' and (not want or str(s['i']) in want or s['line'] in want or any('-' in w and s['line'] and w.split('-')[0]<=s['line']<=w.split('-')[1] for w in want))]; L.sort(key=lambda s:(s['set'],s['i']))
if os.environ.get('SHARE'): k,n=map(int,os.environ['SHARE'].split('/')); L=L[k*len(L)//n:(k+1)*len(L)//n]
E=Ep(SHOTS,V,film.F+'/audio'); E.C=CAMS; Stage.qs=lambda T,s:[.5]; N=0
def say(s,k,t):
    global N
    if k in s.get('ok','').split(): return
    N+=1; print(f"FRAME {k} shot {s['i']} {s['line']} {s['set']}: {t}",flush=True)
for st in dict.fromkeys(s['set'] for s in L):
    T=Stage(E,st); R=fast.Fast(T,W,H)
    for s in [s for s in L if s['set']==st]:
        try: R.shot(s,[GREY])
        except Exception as x: say(s,'CRASH',repr(x)[:140]); continue
        D=s['t1']-s['t0']; res={}; wall=0; seen=0; mains=[k for k in s['cast'] if not s['cast'][k].get('bg')]; w_=CAMS[s['i']].get('who') or mains
        for q in(.15,.5,.85):
            try: im=R.frame(s,s['t0']+q*D*.999)
            except Exception as x: say(s,'CRASH',f'{q}: '+repr(x)[:140]); break
            if os.environ.get('OUT'): os.makedirs(os.environ['OUT'],exist_ok=True); PI.fromarray(im).save(f"{os.environ['OUT']}/{s['i']:03d}_{q}.jpg",quality=80)
            a=np.frombuffer(R.gt.read(),'f4').reshape(H*2,W*2,4)[::-1,:,0]; who=R.who; pid=np.floor(a/4096).astype(int); kind=np.floor((a%4096)/256).astype(int); inv={v:k for k,v in who.items()}
            loc,tg,l,o=E.cam(s,q,s['t0']+q*D); cm=T.W['cam'].matrix_world; Mi=cm.inverted(); f=l/36*W*2
            c_=np.bincount(pid[(kind==8)|(kind==3)|(kind==2)].ravel(),minlength=2); c_[0]=0; j=int(c_.argmax()); wall=max(wall,c_[j]/a.size if not (len(mains)<=1 and inv.get(j) in s['cast']) else 0)
            if len(mains)==0 and (pid>0).any(): seen+=1
            for k in mains:
                c=T.C[k]
                if not hasattr(c,'hc'): continue
                p=c.root.matrix_world@Vector(c.hc); r=c.sc*c.P.sc; v=Mi@p
                if v.z>-.3: res.setdefault(k,[]).append((0,0,0,0)); continue
                x,y,rr=W+v.x/-v.z*f,H-v.y/-v.z*f,r/-v.z*f; Y,X=np.ogrid[:H*2,:W*2]; disc=(X-x)**2+(Y-y)**2<(rr*.92)**2; on=disc.sum(); full=math.pi*(rr*.92)**2; vis=((pid==who.get(k,-1))&((kind==1)|(kind==9))&disc).sum() if on else 0
                Mh=(c.root.matrix_world.to_3x3()@Euler((c.P.hp,c.P.hl,c.P.ht)).to_matrix()); fd=(Mh@Vector((0,-1,0))).normalized().dot((cm.translation-p).normalized()); res.setdefault(k,[]).append((on/full,vis/max(1,on),rr/H,fd)); seen+=bool(vis)
        if not res and mains: continue
        look=[k for k in mains if k in res and (k in w_ or len(mains)<=2)]; cu=CAMS[s['i']].get('size') in('cu','xcu')
        for k in look:
            m=res[k]; big=max(x[2] for x in m)
            if big<.045: continue
            if sum(x[0]<(.45 if cu else .72) for x in m)>=2 and any(x[0]>0 for x in m): say(s,'CUT',f"{k} head {[round(float(x[0]),2) for x in m]} in the picture")
            if sum(x[1]<.60 for x in m if x[0]>.3)>=2: say(s,'HIDE',f"{k} face seen {[round(float(x[1]),2) for x in m]}")
        if look and all(max(x[3] for x in res[k])<.12 for k in look): say(s,'AWAY',f"{look} {[round(float(max(x[3] for x in res[k])),2) for k in look]}")
        if wall>.52: say(s,'WALL',f'{wall:.2f}')
        if not seen and not s.get('livefx') and mains or (mains and not seen): say(s,'NONE','nobody is seen')
        if look and max(max(x[2] for x in res[k]) for k in look)<.022 and not s.get('wide'): say(s,'SMALL',f'{look}')
    R.c.release()
print('FRAMES',len(L),'notes',N,flush=True); sys.stdout.flush(); os._exit(0)
