from shots import CAMS,SHOTS
_c={s['su']:CAMS[s['i']] for s in SHOTS}
def cam(st,n): return _c[n]
