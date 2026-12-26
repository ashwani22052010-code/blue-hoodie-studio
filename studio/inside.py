"""FILM=ep2 python studio/inside.py: who stands in or walks through furniture. Add the furniture of a new place to O"""
import os,sys,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film,shots
def box(x,y,r,w,d): return (x,y,r,w/2+.75,d/2+.75)
O=dict(mela=[box(-10.5,-9,.5,6,2),box(10.5,-9,-.5,6,2)]+[box(x,y,0,.4,.4) for x,y in((-14,-16),(14,-16),(-14,-2),(14,-2),(-13,16),(13,16))]+[box(x,y,r,9.4,4.6) for x,y,r in((-19,8,.62),(-24,-6,1.2),(19,8,-.62),(24,-6,-1.2))],
 hall=[box(3.2,6.6,0,5.4,3.6),box(-.6,6.4,0,1.7,1.8),box(7,6.4,0,1.7,1.8),box(14.4,-3.6,0,3.6,11),box(-10.4,9.8,0,8,2),box(15,8.6,0,2.6,2.6)],roof=[box(-10.5,1.5,0,5.2,8.8),box(-9.5,10.6,0,.3,.3),box(6.5,10.6,0,.3,.3),box(14.4,9,0,9,8)])
for s in shots.SHOTS:
    for k,a in s['cast'].items():
        for u in range(11):
            x,y=a['at']; D=(s['t1']-s['t0'])*u/10
            if a.get('v'): x+=a['v'][0]*D; y+=a['v'][1]*D
            for X,Y,r,w,d in O.get(s['set'],[]):
                dx,dy=x-X,y-Y
                if abs(dx*math.cos(r)+dy*math.sin(r))<w and abs(-dx*math.sin(r)+dy*math.cos(r))<d: print('INSIDE',s['i'],k,u/10,(round(x,1),round(y,1)),'object at',(X,Y))
