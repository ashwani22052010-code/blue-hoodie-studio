"""FILM=x python studio/farmlook.py <share>/<machines> <shots or 'all'> <moments>: the part of one machine of the coloured drafts of a whole film (workflow look.yml, go/look.txt). Pictures: /tmp/lk_<film>/st"""
import os,sys,subprocess,time,collections; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import film,shots; from shots import SHOTS; import look
k,n=map(int,sys.argv[1].split('/')); ids=sys.argv[2] if sys.argv[2] not in('','all') else f'0-{len(SHOTS)-1}'; qs=sys.argv[3]; L=look.want(ids)
cnt=collections.Counter(s['set'] for s in L); big={'elm':70,'musea':60,'square':50,'town':40,'townn':40,'river':50}; J=[]
for st,c in cnt.items():
    m=max(1,-(-c//7))
    for i in range(m): J.append((big.get(st,30)+13*len(range(i,c,m)),st,i,m))
J.sort(reverse=True); B=[[0,[]] for _ in range(n)]
for w,st,i,m in J: b=min(B,key=lambda b:b[0]); b[0]+=w; b[1].append((st,i,m))
Q=list(B[k][1]); R=[]; t0=time.time(); print('JOBS',Q,flush=True)
while Q or R:
    R=[r for r in R if r[0].poll() is None]
    while Q and len(R)<3: st,i,m=Q.pop(0); R.append((subprocess.Popen([sys.executable,H+'/look.py',ids,'x',qs,st,str(i),str(m)]),st))
    time.sleep(.5)
print('DONE',round(time.time()-t0),'s')
