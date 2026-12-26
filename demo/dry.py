import film
from film import *
class S_: pass
film.C={k:S_() for k in['friend','fut','hero']+[k[0] for k in KIDS]}
for c in film.C.values(): c.fc={}
film.W=dict(clock=Vector((3,-23.7,13.7)))
n_=0
for i in range(round(S['title'][0]*24)):
    t=i/24; n,u,q=shot_at(t); cam(n,q,t); act(n,u,q,t); ball(n,t) if n!='smash' else ball(n,t); flick_state(t); p_hand(u)
    for k in who(n):
        if k not in('hero','fut'): others(k,n,u,q,t)
        if k=='fut': fut(u,t)
    n_+=1
print('DRY OK',n_)
for i in range(404,420,2): p=others('friend','friend',*shot_at(i/24)[1:],i/24); print(i,p.get('eye'),round(p['mo'],2),round(p['ms'],2),round(p.get('oL',1),2))
bad=[]
for i in range(round(S['title'][0]*24)):
    t=i/24; n,u,q=shot_at(t); ps=([act(n,u,q,t)] if 'hero' in who(n) else [])+[others(k,n,u,q,t) for k in who(n) if k not in('hero','fut')]+([fut(u,t)] if 'fut' in who(n) else [])
    if any(p.get('gloom',0)>0 and (p.get('oL',1)<1 or abs(p.get('lid',0))>.01) for p in ps): bad.append(i)
open('bad.txt','w').write(' '.join('frames/%04d.png'%i for i in bad)); print('BAD',len(bad),bad)
