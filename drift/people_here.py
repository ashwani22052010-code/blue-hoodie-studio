"""People, props, livefx helpers, and place shorthands for 'What If Gravity Forgot Only You?' (drift)."""
import os, sys, math, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../studio')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cine import *
import things, wonder, fx, skyworld
from wonder import M_

# Place shorthands
den, cinema, windmill, observatory = [sh(n) for n in ('den', 'cinema', 'windmill', 'observatory')]
hz = skyworld.hillz

# Extra colors & custom story props registered cleanly in things.COL / things.BUILD
things.COL.update(
    cfan_w='#8E5830',
    cfan_wd='#6B3E20',
    cfan_br='#D9A84C',
    pil_w='#FAF6EE',
    pil_s='#E6DED2',
    pop_r='#C82E3A',
    pop_w='#FBF8F0',
    pop_y='#F7DA78',
    pop_y2='#E8B848',
    shad_b='#1E5FD4',
    shad_l='#58A4FF',
    rseg='#C9A263',
    belt_l='#3A2A22',
    belt_b='#D9A84C',
    leaf_a='#E6A83A',
    leaf_b='#D86E34',
    leaf_c='#F4D058',
    fb_c='#FFE8A0',
    com_b='#2F6FB5',
    com_r='#E2523E',
    com_y='#F4C842',
)

def _cfan_fix():
    """Stationary brass ceiling canopy + downrod hanging from bedroom ceiling z=13.5 down to 11.85."""
    return [
        things.lathe([(.01, 1.35), (.55, 1.35), (.62, 1.55), (.42, 1.72), (.01, 1.72)], 'cfan_br', m=20, ol=.7),
        things.rod([(0, 0, .15), (0, 0, 1.48)], .10, 'cfan_br', .5, 12),
    ]

def _cfan_rot():
    """Spinning 4-blade ceiling fan hub + wooden blades at local z=0."""
    g = [
        things.lathe([(.01, -.22), (.45, -.20), (.68, -.05), (.70, .16), (.42, .26), (.01, .28)], 'cfan_br', m=24, ol=.8),
        things.lathe([(.01, -.36), (.22, -.34), (.26, -.22), (.01, -.22)], 'cfan_wd', m=16, ol=.5),
    ]
    for i in range(4):
        a = i * math.pi / 2
        M = things.rot(math.radians(8), 0, a)
        cx, cy = math.cos(a) * 2.15, math.sin(a) * 2.15
        g.append(things.box((.72, .24, .09), (math.cos(a) * .88, math.sin(a) * .88, .02), 'cfan_br', things.rot(0, 0, a), b=.02, ol=.4))
        g.append(things.box((2.95, .86, .08), (cx, cy, .04), 'cfan_w', M, b=.03, ol=.85))
    return g

def _pillow():
    """Plump cream bedroom pillow."""
    return [
        (things.blob((0, 0, 0), (1.35, .95, .38), None, 18, 28), 'pil_w', None, .9),
        (things.blob((0, 0, -.04), (1.40, .98, .12), None, 14, 24), 'pil_s', None, .2),
    ]

def _popcorn():
    """Classic red-and-white striped cinema popcorn bucket brimming with golden kernels."""
    g = [things.lathe([(.01, -.78), (.52, -.78), (.76, .62), (.70, .62), (.48, -.68), (.01, -.68)], 'pop_w', m=28, ol=.9)]
    for i in range(8):
        a = i * math.pi / 4
        x0, y0 = math.cos(a) * .54, math.sin(a) * .54
        x1, y1 = math.cos(a) * .76, math.sin(a) * .76
        g.append(things.rod([(x0, y0, -.72), (x1, y1, .56)], .10, 'pop_r', .25, 8))
    rng = random.Random(7)
    for i in range(18):
        rr = rng.uniform(0, .58)
        aa = rng.uniform(0, math.tau)
        zz = .58 + .26 * (1 - rr / .68) + rng.uniform(0, .14)
        g.append((things.blob((rr * math.cos(aa), rr * math.sin(aa), zz), (rng.uniform(.18, .26), rng.uniform(.16, .24), rng.uniform(.16, .22)), things.rot(rng.random(), rng.random(), rng.random()), 8, 12), 'pop_y' if i % 3 else 'pop_y2', None, .45))
    return g

def _pkern():
    return [(things.blob((0, 0, 0), (.19, .15, .16), None, 7, 10), 'pop_y', None, .35)]

def _cshadow():
    """Stylized dancing blue-hoodie silhouette projected on the cinema screen."""
    g = [
        (things.blob((0, 0, 4.9), (.95, .12, 1.05), None, 16, 22), 'shad_l', None, .2),
        (things.blob((0, -.03, 5.05), (1.05, .10, 1.15), None, 14, 20), 'shad_b', None, .2),
        things.box((2.15, .20, 2.75), (0, 0, 2.7), 'shad_b', b=.42, ex=4., ol=.4),
        things.rod([(-.52, 0, 1.35), (-.82, 0, -1.0)], .36, 'shad_b', .3, 10),
        things.rod([(.52, 0, 1.35), (.88, 0, -.9)], .36, 'shad_b', .3, 10),
        things.rod([(-1.05, 0, 3.6), (-2.35, 0, 4.8)], .32, 'shad_b', .3, 10),
        things.rod([(1.05, 0, 3.6), (2.45, 0, 4.95)], .32, 'shad_b', .3, 10),
        (things.blob((-2.45, 0, 4.95), (.34, .14, .34), None, 8, 12), 'shad_l', None, .1),
        (things.blob((2.55, 0, 5.10), (.34, .14, .34), None, 8, 12), 'shad_l', None, .1),
    ]
    return g

def _rope_seg():
    """Unit twisted rope segment along +Z (0..1)."""
    return [things.rod([(0, 0, 0), (0, 0, 1.0)], .09, 'rseg', .45, 8)]

def _belt_s():
    """Thick seat-belt strap across waist with brass buckle."""
    return [
        things.box((2.1, .28, .22), (0, 0, 0), 'belt_l', b=.04, ol=.5),
        things.box((.42, .34, .32), (0, -.06, 0), 'belt_b', b=.04, ol=.4),
    ]

def _leaf_g(c='leaf_a'):
    return [things.box((.46, .06, .24), (0, 0, 0), c, b=.08, ol=.3)]

def _comic():
    return [
        things.box((1.0, .14, 1.32), (0, 0, 0), 'com_b', b=.03, ol=.6),
        things.box((.76, .16, .42), (0, -.01, .26), 'com_y', b=.02, ol=.2),
        things.box((.52, .16, .34), (0, -.01, -.26), 'com_r', b=.02, ol=.2),
    ]

things.BUILD.update(
    cfan_fix=_cfan_fix,
    cfan_rot=_cfan_rot,
    pillow_f=_pillow,
    popcorn=_popcorn,
    pkern=_pkern,
    cshadow=_cshadow,
    rope_seg=_rope_seg,
    belt_s=_belt_s,
    leaf_a=lambda: _leaf_g('leaf_a'),
    leaf_b=lambda: _leaf_g('leaf_b'),
    leaf_c=lambda: _leaf_g('leaf_c'),
    comic=_comic,
)

# ================================================================ livefx helpers
def put(n, at, z=0., e=(0, 0, 0), s=1., win=None):
    def f(T, sh_, u, q, t):
        if win and not win[0] <= q < win[1]:
            return
        T.P.t.put(n, M_((at[0], at[1], z), e), s)
    return f

# Bedroom ceiling fan right above the bed
FAN_AT = (3.2, 5.2, 11.75)

def ceiling_fan(at=FAN_AT, speed=220., bump_q=None, s=1.0):
    """Spinning bedroom ceiling fan; wobbles slightly if bump_q is hit."""
    def f(T, sh_, u, q, t):
        wob = 0.
        if bump_q is not None and q >= bump_q:
            dt = q - bump_q
            wob = 9. * math.sin(dt * 34.) * math.exp(-dt * 4.5)
        T.P.t.put('cfan_fix', M_(at, (0, 0, 0)), s)
        T.P.t.put('cfan_rot', M_(at, (wob, wob * .6, t * speed)), s)
    return f

def drop_pillow(x=4.8, y=5.6, z0=4.2, z1=.36, q0=.10, q1=.52, rot0=(18, -14, 24)):
    """Pillow drops straight down from bed/air height onto the bedroom rug."""
    def f(T, sh_, u, q, t):
        g = max(0., min(1., (q - q0) / max(.01, q1 - q0)))
        z = z0 + (z1 - z0) * (g * g)
        if q >= q1:
            dt = q - q1
            z = z1 + .32 * abs(math.sin(dt * 16.)) * math.exp(-dt * 8.)
        T.P.t.put('pillow_f', M_((x, y, z), (rot0[0] * (1 - g), rot0[1] * (1 - g), rot0[2] + g * 12)), 1.05)
    return f

def float_props(items):
    """Gentle hovering props in bedroom (name, (x,y,z), rot, scale, amp, phase)."""
    def f(T, sh_, u, q, t):
        for n, p, e, s, amp, ph in items:
            dz = amp * math.sin(t * 1.9 + ph)
            T.P.t.put(n, M_((p[0], p[1], p[2] + dz), (e[0] + 6 * math.sin(t * 1.3 + ph), e[1], e[2] + 9 * math.cos(t * 1.1 + ph))), s)
    return f

def cinema_beam(intensity=1.7, a=.26, flicker=.06):
    """Volumetric golden projector beam streaming from South booth (0,-19.2,13.8) to screen."""
    def f(T, sh_, u, q, t):
        flk = 1. + flicker * math.sin(t * 19.) * math.cos(t * 7.3)
        T.beams.append(dict(o=(0., -19.2, 13.8), d=(0., 1., -.115), a=a * flk, c=(1., .93, .76), i=intensity * flk, fall=.008))
        T.glows.append(((0., -19.4, 13.8), (1., .92, .72), 4.2 * flk))
        # floating dust motes inside the beam
        r = random.Random(31)
        for i in range(18):
            y = r.uniform(-16., 16.)
            spread = 1.5 + (y + 19.) * .18
            x = r.uniform(-spread, spread) + .35 * math.sin(t * .9 + i)
            z = 13.4 - (y + 19.) * .115 + r.uniform(-1.8, 1.8) + .25 * math.cos(t * 1.1 + i * 1.3)
            fx.ember(T, (x, y, z), .10 + .05 * (i % 2), '#FFE9B8', .48)
    return f

def popcorn_float(center=(6.9, 2.6, 5.2), n=16, spread=3.2, speed=.7, seed=11):
    """Popcorn kernels drifting gently upward in the projector beam."""
    def f(T, sh_, u, q, t):
        r = random.Random(seed)
        for i in range(n):
            x = center[0] + r.uniform(-spread, spread) + .3 * math.sin(t * 1.6 + i)
            y = center[1] + r.uniform(-spread * .7, spread * .7) + .25 * math.cos(t * 1.3 + i)
            z = center[2] + ((t * speed + r.random() * 5.) % 6.2)
            T.P.t.put('pkern', M_((x, y, z), (t * 80 + i * 35, t * 50, i * 20)), .95 + .3 * (i % 3 == 0))
    return f

def screen_shadow(x0=-5.5, x1=5.5, z=8.8, s=1.45):
    """Giant blue-hoodie silhouette dancing happily across the movie screen."""
    def f(T, sh_, u, q, t):
        x = x0 + (x1 - x0) * (.5 + .5 * math.sin(q * math.pi * 1.4 - .4))
        bob = .75 * abs(math.sin(t * 5.2))
        sway = 14. * math.sin(t * 3.1)
        T.P.t.put('cshadow', M_((x, 18.78, z + bob), (0, sway, 0)), s)
        T.glows.append(((x, 18.4, z + 2.8), (.42, .72, 1.), 5.5))
    return f

def seat_belt(at=(6.9, 2.15, 2.95), two=True):
    """Comic double seat-belt straps buckled over the boy in row 0."""
    def f(T, sh_, u, q, t):
        T.P.t.put('belt_s', M_(at, (0, 6, 0)), 1.05)
        if two:
            T.P.t.put('belt_s', M_((at[0], at[1] - .05, at[2] + .85), (0, -8, 0)), 1.02)
    return f

def spin_sails(rate=.55):
    """Rotate the windmill wooden lattice sails smoothly in the vertical plane."""
    def f(T, sh_, u, q, t):
        if 'sails' in T.W:
            T.W['sails'].rotation_euler = (0, t * rate, 0)
    return f

def wind_leaves(n=24, seed=9, gust=1.0):
    """Golden meadow leaves swept across the hilltop windmill."""
    def f(T, sh_, u, q, t):
        r = random.Random(seed)
        cols = ('leaf_a', 'leaf_b', 'leaf_c')
        for i in range(n):
            spd = (4.5 + r.uniform(0, 4.5)) * gust
            x = -22. + ((r.uniform(0, 44.) + t * spd) % 44.)
            y = r.uniform(-10., 12.)
            z = hz(x, y) + r.uniform(1.2, 10.5) + .8 * math.sin(t * 2.7 + i)
            T.P.t.put(cols[i % 3], M_((x, y, z), (t * 140 + i * 40, t * 95, t * 110)), .95 + .4 * (i % 3 == 0))
    return f

def rope_between(k_from, k_to, off_from=(0, 0, 3.2), off_to=(0, 0, .5), sag=.8, snap_q=None):
    """Draw a real segmented rope from one character to another; snaps loose after snap_q."""
    def f(T, sh_, u, q, t):
        if k_from not in T.C or k_to not in T.C:
            return
        A = T.C[k_from].root.matrix_world.translation + Vector(off_from)
        B = T.C[k_to].root.matrix_world.translation + Vector(off_to)
        if snap_q is not None and q >= snap_q:
            dt = (q - snap_q) / max(.01, 1 - snap_q)
            A = A.lerp(B, .52 + .28 * min(1., dt)) + Vector((1.6 * dt, 0, -1.8 * dt))
            sag_ = sag * (1. + 1.8 * dt)
        else:
            sag_ = sag * (1. - .6 * math.sin(t * 2.1))
        N = 14
        pts = []
        for i in range(N + 1):
            g = i / N
            p = A.lerp(B, g)
            p.z -= sag_ * math.sin(math.pi * g)
            if snap_q is not None and q >= snap_q:
                p.x += .45 * math.sin(g * 9 + t * 14.) * (1 - g)
            pts.append(p)
        for p0, p1 in zip(pts[:-1], pts[1:]):
            d = p1 - p0
            L = d.length
            if L < .02:
                continue
            qt = d.normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4()
            M = Matrix.Translation(p0) @ qt @ Matrix.Diagonal((1., 1., L * 1.06, 1.))
            T.P.t.put('rope_seg', M, 1.0)
    return f

def moonbeam(intensity=1.2, stars=18):
    """Cool moonlight beam pouring through the open North dome slit + warm desk lamp glow."""
    def f(T, sh_, u, q, t):
        T.beams.append(dict(o=(0., 8.5, 22.0), d=(0., -.36, -.93), a=.22, c=(.68, .82, 1.0), i=intensity, fall=.005))
        T.glows.append(((7.4, 3.8, 5.2), (1., .76, .40), 2.8))
        T.glows.append(((9.6, 2.8, 5.0), (.36, .62, 1.0), 1.4))
        r = random.Random(43)
        for i in range(stars):
            x = r.uniform(-5.5, 5.5) + .2 * math.sin(t * .8 + i)
            y = r.uniform(-3.0, 9.0) + .2 * math.cos(t * .7 + i)
            z = r.uniform(3.5, 16.5) + .25 * math.sin(t * 1.1 + i * 2)
            tw = .45 + .55 * abs(math.sin(t * 2.2 + i * 1.7))
            fx.ember(T, (x, y, z), .11 + .05 * tw, '#DCEBFF', .55 * tw)
    return f

def flashlights(count=3, run_in=False):
    """Approaching warm flashlight beams arriving from the South observatory doorway."""
    def f(T, sh_, u, q, t):
        pts = [
            (-1.2, -16.8 + (3.2 * q if run_in else .4 * q), 3.4),
            (1.1, -18.2 + (2.6 * q if run_in else .2 * q), 3.6),
            (0.0, -19.5 + (2.1 * q if run_in else .1 * q), 3.3),
        ]
        for i in range(min(count, 3)):
            px, py, pz = pts[i]
            bob = .28 * abs(math.sin(t * 7.5 + i * 1.9))
            T.glows.append(((px, py, pz + bob), (1., .92, .68), 3.2 - .4 * i))
            T.beams.append(dict(o=(px, py, pz + bob), d=(-.08 * (i - 1), 1., -.08), a=.20, c=(1., .92, .70), i=1.1, fall=.02))
    return f

# ================================================================ cinema audience helper
# Row tiers directly from engine/skyworld.py:
CIN_ROWS = [
    (0.0, 1.8),
    (1.0, -3.4),
    (1.9, -7.1),
    (2.8, -10.8),
    (3.7, -14.5),
]
CIN_XS = (-15.0, -12.3, -9.6, -6.9, -4.4, 4.4, 6.9, 9.6, 12.3, 15.0)
CIN_FAM_SLOTS = {'father': (0, 4.4), 'boy': (0, 6.9), 'mother': (0, 9.6), 'sister': (0, 12.3)}

def cin_seat_pos(row_idx, x):
    z, yc = CIN_ROWS[row_idx]
    return (x, yc + .24), z, 1.825

CIN_SEAT_ARMS = dict(aL=(-1.05, -1.0, 4.55), aR=(1.05, -1.0, 4.55), kL='relax', kR='relax', _arms=1)

def cin_family(bf='happy', mf='gentle', ff='smile', sf='excited', bkw=None, mkw=None, fkw=None, skw=None, skip=()):
    C = {}
    spec = {
        'father': (ff, fkw or {}),
        'boy': (bf, bkw or {}),
        'mother': (mf, mkw or {}),
        'sister': (sf, skw or {}),
    }
    for k, (r_i, x) in CIN_FAM_SLOTS.items():
        if k in skip:
            continue
        at, z, sh_ = cin_seat_pos(r_i, x)
        fa, kw = spec[k]
        kw = dict(kw)
        at = kw.pop('at', at)
        rot = kw.pop('rot', PI_)
        z = kw.pop('z', z)
        sh_ = kw.pop('seat', sh_)
        kw.setdefault('look', (x, 19., 9.))
        if sh_ is not None:
            kw['seat'] = sh_
            if not kw.get('g') and not kw.get('loop'):
                p_ = dict(kw.get('p', {}))
                if not p_.get('_arms'):
                    kw['p'] = {**CIN_SEAT_ARMS, **p_}
        C[k] = P(at, rot, fa, z=z, **kw)
    return C

CIN_EXTRAS = [
    'stu0', 'stu1', 'stu2', 'aunty0', 'aunty1', 'uncle0', 'kidA', 'sporty',
]

def cin_crowd(seed=1, mood='watch', look_at=(0., 19., 9.5)):
    """Seated cinema audience (8 extras) in rows 0..1 near the family for fast local builds."""
    r = random.Random(seed)
    names = list(CIN_EXTRAS)
    r.shuffle(names)
    slots = []
    for ri, (z, yc) in enumerate(CIN_ROWS[:2]):
        for x in (-12.3, -9.6, -6.9, -4.4, 4.4, 6.9, 9.6, 12.3):
            if ri == 0 and x in (4.4, 6.9, 9.6, 12.3):
                continue
            slots.append((ri, x))
    r.shuffle(slots)
    C = {}
    if mood == 'cheer':
        faces = ('cheering', 'laughing', 'amazed', 'excited', 'happy')
        for k, (ri, x) in zip(names[:8], slots):
            at, z, sh_ = cin_seat_pos(ri, x)
            kw = dict(loop='clap') if r.random() < .55 else dict(g='up')
            C[k] = P(at, PI_, r.choice(faces), z=z, seat=sh_, bg=1, look=look_at, **kw)
    elif mood == 'amazed':
        faces = ('amazed', 'surprised', 'giggling', 'happy', 'curious')
        for k, (ri, x) in zip(names[:8], slots):
            at, z, sh_ = cin_seat_pos(ri, x)
            C[k] = P(at, PI_, r.choice(faces), z=z, seat=sh_, bg=1, look=look_at, p=dict(CIN_SEAT_ARMS))
    else:
        faces = ('smile', 'happy', 'curious', 'content', 'neutral', 'excited')
        for k, (ri, x) in zip(names[:8], slots):
            at, z, sh_ = cin_seat_pos(ri, x)
            C[k] = P(at, PI_, r.choice(faces), z=z, seat=sh_, bg=1, look=look_at, p=dict(CIN_SEAT_ARMS))
    return C

# Handy poses for floating characters
FLOAT_ARMS = dict(aL=(-1.65, -.8, 6.3), aR=(1.65, -.8, 6.3), kL='open', kR='open', dL=(-.4, -.3, .9), dR=(.4, -.3, .9), fL=(-.55, -.4, .9), fR=(.55, .2, 1.3), _arms=1)
BALLOON_ARMS = dict(aL=(-1.5, -.5, 5.6), aR=(1.5, -.5, 5.6), kL='relax', kR='relax', fL=(-.45, -.2, .5), fR=(.45, .3, .9), _arms=1)
SPLAY_CEIL = dict(aL=(-1.8, -.4, 7.6), aR=(1.8, -.4, 7.6), kL='flat', kR='flat', dL=(-.1, -.3, 1.), dR=(.1, -.3, 1.), fL=(-.6, -.3, .3), fR=(.6, .1, .6), _arms=1)
REACH_UP = dict(aR=(.65, -1.25, 8.1), kR='open', dR=(0., -.2, 1.), aL=(-.95, -.6, 4.4), kL='relax', _arms=1)
REACH_DOWN = dict(aR=(.75, -1.1, 2.2), kR='open', dR=(0., -.2, -1.), aL=(-1.2, -.4, 5.0), kL='open', _arms=1)
