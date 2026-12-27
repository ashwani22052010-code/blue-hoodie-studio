"""a thing that stands somewhere"""
import math
from mathutils import Matrix,Euler
def put(n,at,z=0.,e=(0,0,0),s=1.,win=None):
    def f(T,sh_,u,q,t):
        if win and not win[0]<=q<win[1]: return
        T.P.t.put(n,Matrix.Translation((*at,z))@Euler([math.radians(x) for x in e]).to_matrix().to_4x4(),s/1.1)
    return f
