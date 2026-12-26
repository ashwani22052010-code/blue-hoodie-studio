import sys; sys.argv=['x','none']; exec(open('ep1/render.py').read().split("def jobs")[0].replace("os.path.abspath(__file__)","'/home/user/blue-hoodie-studio/ep1/render.py'"))
n=0; p=0
for s in SHOTS:
    assert abs(s['t0']-p)<1e-6 or p==0,(s['i'],s['t0'],p); p=s['t1']; assert s['t1']-s['t0']>.3,(s['i'],s['line'],s['t1']-s['t0'])
    for f in range(round(s['t0']*24),round(s['t1']*24)):
        t=f/24; u=t-s['t0']; q=u/(s['t1']-s['t0']); E.cam(s,q,t); n+=1
        for k in s['cast']: E.acting(s,k,u,q,t); E.root(s,k,u,q)
print('DRY OK',n,'shortest',min((round(s['t1']-s['t0'],2),s['i']) for s in SHOTS),'longest',max((round(s['t1']-s['t0'],2),s['i'],s['line']) for s in SHOTS))
