"""Three brand-new places for 'What If Gravity Forgot Only You?' (film 'drift'):
cinema (old velvet movie theatre with glowing screen and projector booth),
windmill (golden hilltop meadow with a stone-and-timber windmill and spinning sails),
observatory (circular stone dome open to the stars with a giant brass telescope)."""
from kitbox import *
from kitbox import _lamp, _finish
import kitbox, random, land, math
from coast import rocky, worn, slabs, field, tufts, treer, nz2
from land import _add, _pick, _set, _bg

# ================================================================ 1. old cinema
def screen_pic():
    """painted cartoon night-desert adventure frame on the giant movie screen"""
    im = grad([(0, (24, 48, 108)), (.55, (72, 118, 184)), (1, (244, 186, 128))], 1280, 720)
    d = ImageDraw.Draw(im)
    d.ellipse((900, 90, 1060, 250), fill=(255, 240, 190))
    d.polygon([(0, 520), (240, 340), (490, 520)], fill=(58, 74, 124))
    d.polygon([(360, 520), (660, 290), (980, 520)], fill=(44, 58, 104))
    d.polygon([(820, 520), (1120, 350), (1280, 480), (1280, 540)], fill=(52, 66, 116))
    d.rectangle((0, 510, 1280, 720), fill=(198, 126, 78))
    d.polygon([(0, 540), (420, 500), (880, 560), (1280, 515), (1280, 720), (0, 720)], fill=(214, 146, 90))
    # tiny silhouetted rocket/ship on the ridge
    d.polygon([(632, 232), (660, 170), (688, 232)], fill=(255, 238, 200))
    d.rectangle((644, 232, 676, 290), fill=(238, 116, 78))
    d.polygon([(644, 270), (620, 296), (644, 290)], fill=(210, 82, 54))
    d.polygon([(676, 270), (700, 296), (676, 290)], fill=(210, 82, 54))
    for i in range(42):
        r = random.Random(i + 19)
        x, y = r.randrange(1280), r.randrange(290)
        d.ellipse((x, y, x + 4, y + 4), fill=(255, 250, 232))
    return im

def cin_seat(x, y, z, col='#A81F32', wood='#5A3320', arm='#6E4226'):
    """one plush velvet cinema seat facing +Y (toward the movie screen)"""
    vc = pt(col, .85, .90)
    wdm = wd(wood, arm)
    br = fl('#E2B54C', .28, spec=.7)
    # base pedestal
    box('csb', (1.85, 1.35, .55), fl('#261A20', .7), (x, y, z + .275), bev=.04)
    # seat cushion
    box('csc', (2.0, 1.75, .55), vc, (x, y + .12, z + 1.55), bev=.16)
    # pedestal legs
    for q in (-1, 1):
        box('csl', (.26, .4, 1.15), fl('#2B1D24', .6), (x + q * .86, y, z + .85), bev=.03)
    # tall velvet backrest (tilted slightly back toward -Y)
    b = box('csbk', (2.05, .52, 2.95), vc, (x, y - .68, z + 2.85), bev=.16)
    b.rotation_euler = (.12, 0, 0)
    # wood cap trim
    c = box('csw', (2.12, .22, .22), wdm, (x, y - .86, z + 4.30), bev=.05)
    c.rotation_euler = (.12, 0, 0)
    # armrests with brass front caps
    for q in (-1, 1):
        box('csa', (.30, 1.55, .28), wdm, (x + q * 1.06, y + .05, z + 2.38), bev=.06)
        box('csap', (.24, .28, .85), fl('#3A2320', .6), (x + q * 1.06, y + .45, z + 1.85), bev=.04)
        sphere('csbr', .11, br, None, (x + q * 1.06, y + .82, z + 2.38), seg=10)

def cinema():
    W = {}
    # warm deep carpet, wood-paneled side walls, dark navy-plum upper walls
    carp = parquet('cincarp', '#6E1828', '#521020', .9, 2.8, .92, .3)
    wall_up = pt('#2C2240', .92, .85)
    wall_lo = wd('#5E3622', '#7C4B30', 'X', .55)
    ceil_m = pt('#1C162A', .95, .92)
    gold = fl('#D9A844', .30, spec=.65)
    velvet = pt('#96192C', .82, .92)
    bulb = M('cbulb', flat, (1., .84, .50), .3, 6.)
    pwin = M('cpwin', flat, (1., .92, .74), .15, 16.)

    # tiered floor steps (row 0 front clear at y=6..18, steps rise toward -Y)
    box('cf0', (40, 26, .4), carp, (0, 8, -.2), bev=0)
    tiers = [(0, 1.0, -3.5), (1, 1.9, -7.2), (2, 2.8, -10.9), (3, 3.7, -14.6), (4, 4.6, -18.3)]
    for i, z, yc in tiers:
        box('cst', (40, 3.8, z + .2), carp, (0, yc, (z - .2) / 2), bev=.02)
        # glowing aisle step lights on both sides of the central walkway (x = -3.4, +3.4)
        for s in (-1, 1):
            box('cslp', (.45, .14, .18), bulb, (s * 3.3, yc + 1.88, z - .18), bev=.02)
    # ceiling & coffered beams
    box('cceil', (42, 46, .4), ceil_m, (0, 0, 17.2), bev=0)
    for y in (-14, -7, 0, 7, 14):
        box('cbeam', (40, .8, 1.1), wall_lo, (0, y, 16.5), bev=.06)
    # walls: N (screen), S (projector booth), E, W
    box('cwN', (42, .8, 18), pt('#1A1324', .95), (0, 20.4, 8.6), bev=0)
    box('cwS', (42, .8, 18), wall_up, (0, -20.4, 8.6), bev=0)
    for s in (-1, 1):
        box('cwEW', (.8, 42, 11.8), wall_up, (s * 19.6, 0, 11.2), bev=0)
        box('cdado', (1.0, 42, 5.4), wall_lo, (s * 19.4, 0, 2.7), bev=0)
        box('cmld', (1.2, 42, .35), gold, (s * 19.25, 0, 5.45), bev=.04)
        # wall pilasters + warm art-deco sconces
        for y in (-14, -6, 2, 10):
            box('cpil', (.9, 1.1, 16.8), wd('#4B2A1A', '#6A3D26'), (s * 19.0, y, 8.4), bev=.05)
            box('csc', (.45, .75, 1.3), gold, (s * 18.4, y, 9.6), bev=.06)
            box('cscg', (.35, .55, .95), bulb, (s * 18.3, y, 9.75), bev=.04)
            # velvet wall drape panels between sconces
            if y < 10:
                for k in range(5):
                    yy = y + 2.0 + k * .95
                    c = box('cwd', (.26, .82, 9.0), velvet, (s * 19.0, yy, 10.6), bev=.08)
                    c.rotation_euler = (0, 0, .06 * (k % 2 - .5))

    # stage platform & giant movie screen on North wall
    box('cstg', (38, 4.6, 1.1), wd('#4D2B1B', '#6B3E28'), (0, 17.8, .55), bev=.06)
    box('cscrF', (28.4, .9, 15.0), fl('#1A121C', .5), (0, 19.55, 9.4), bev=.06)
    box('cscrG', (29.2, .7, 15.6), gold, (0, 19.65, 9.4), bev=.06)
    scr_mat = picture('cscr_pic', screen_pic(), emit=1.25)
    W['screen_mat'] = scr_mat
    W['screen_obj'] = face_quad('cscr_q', (0, 19.02, 9.4), 26.8, 13.6, 'S', scr_mat)

    # pleated crimson curtains flanking the screen + scalloped valance
    for s in (-1, 1):
        for i in range(9):
            xx = s * (13.3 + i * .68)
            box('ccur', (.66, .85, 16.2), velvet, (xx, 18.5 + .16 * math.sin(i * 1.4), 8.8), bev=.16)
    for i in range(28):
        xx = -16.8 + i * 1.24
        box('cval', (1.18, .9, 2.2 + .35 * math.sin(i * 1.2)), velvet, (xx, 18.2, 16.1), bev=.18)
    box('cvalG', (35.5, .4, .32), gold, (0, 17.7, 16.85), bev=.04)

    # exit door glows near stage left/right
    for s in (-1, 1):
        box('cex', (2.6, .35, 6.2), wd('#3A1F18', '#542D22'), (s * 17.2, 19.8, 4.2), bev=.05)
        box('cexs', (1.4, .22, .55), M('cexm', flat, (.95, .20, .20), .3, 5.), (s * 17.2, 19.6, 7.9), bev=.03)

    # rows of plush red velvet cinema seats (leaving center aisle -3.2..3.2 wide open!)
    # row 0 on flat floor at y=1.4 so family sits clearly in front, plus 4 stepped rows behind
    for z, yc in [(0., 1.8), (1.0, -3.4), (1.9, -7.1), (2.8, -10.8), (3.7, -14.5)]:
        for x in (-15.0, -12.3, -9.6, -6.9, -4.4, 4.4, 6.9, 9.6, 12.3, 15.0):
            cin_seat(x, yc, z)

    # projector booth window on South wall
    box('cpfr', (5.4, .6, 3.0), gold, (0, -19.9, 13.8), bev=.05)
    box('cpgl', (4.4, .3, 2.2), pwin, (0, -19.8, 13.8), bev=0)
    # velvet rope posts near front aisle edges
    for s in (-1, 1):
        box('crp', (.28, .28, 2.8), gold, (s * 3.1, 14.2, 1.4), bev=.06)
        sphere('crpk', .22, gold, None, (s * 3.1, 14.2, 2.95), seg=12)

    # warm theatre lighting: cool screen bounce from North + warm sconce fill + projector point
    _lamp(W, 'scr_l', 'AREA', (0, 17.2, 9.4), (math.radians(-78), 0, 0), 980, (.78, .86, 1.0), (22, 10))
    _lamp(W, 'warmL', 'POINT', (-15.8, -2, 10.0), (0, 0, 0), 480, (1., .72, .40), (1.2,))
    _lamp(W, 'warmR', 'POINT', (15.8, -2, 10.0), (0, 0, 0), 480, (1., .72, .40), (1.2,))
    _lamp(W, 'proj', 'SPOT', (0, -18.5, 13.6), (math.radians(82), 0, 0), 1800, (1., .92, .74), (1.0,))
    W['proj'].data.spot_size = math.radians(52)
    W['proj'].data.spot_blend = .55
    _lamp(W, 'aisle', 'POINT', (0, 5.5, 11.5), (0, 0, 0), 520, (.90, .78, 1.), (2.5,))
    return _finish(W, (.24, .18, .32), .48)

def l_cinema(W, m):
    if m == 'bright':
        _set(W, 'aisle', 950, (1., .90, .74))
        _set(W, 'warmL', 680, (1., .80, .52))
        _set(W, 'warmR', 680, (1., .80, .52))
    else:
        _set(W, 'scr_l', 1100, (.78, .88, 1.0))
        _set(W, 'aisle', 520, (.90, .78, 1.))
        _set(W, 'warmL', 480, (1., .72, .40))
        _set(W, 'warmR', 480, (1., .72, .40))

# ================================================================ 2. hilltop windmill
def hillz(x, y):
    """gentle green hilltop centred at (0, 4), sloping down smoothly toward the horizon"""
    r = math.hypot(x * .85, (y - 3.) * .9)
    return max(-14., 4.2 * math.exp(-(r / 42.) ** 2) - 4.2 + .55 * nz2(x * .08, y * .08) * min(1., r / 18.))

def wm_sails_obj(cx=0, cy=10.6, cz=18.2):
    """four wooden lattice sails returning an empty root we can rotate smoothly in livefx"""
    e = empty('wmsails')
    e.location = (cx, cy, cz)
    hub = wd('#4A2E1A', '#6B4428')
    beam = wd('#6A4224', '#8B5B35')
    cloth = pt('#F5EAD2', .92, .88)
    # central hub cap
    hub_m = revolve('wmhub', [(.001, -1.2), (1.1, -1.0), (1.3, 0.), (1.1, .9), (.001, 1.1)], hub, e, 20)
    hub_m.rotation_euler = (math.radians(90), 0, 0)
    for k in range(4):
        ang = k * math.pi / 2 + math.pi / 4
        arm = empty(f'wma{k}')
        arm.parent = e
        arm.rotation_euler = (0, ang, 0)
        # main spar going up along +Z
        box('wmsp', (.48, .42, 16.5), beam, (0, -.25, 8.6), arm, .05)
        # sail cloth panel offset slightly to one side
        box('wmcl', (2.8, .12, 12.2), cloth, (1.65, -.08, 10.6), arm, .03)
        # wooden lattice bars across the sail
        for zz in np.linspace(4.6, 16.4, 9):
            box('wmlt', (3.3, .18, .18), beam, (1.55, -.20, zz), arm, .02)
        for xx in (.35, 1.65, 2.95):
            box('wmlv', (.16, .18, 12.4), beam, (xx, -.20, 10.6), arm, .02)
    return e

def windmill():
    W = {}
    r = random.Random(17)
    gr = rocky('wmgr', '#3E6E28', '#5E9A3C', '#9EC44C', .42, .95, .35)
    field('wmfl', hillz, -120, 120, -90, 120, 84, 84, gr)
    # grass tufts & golden wildflowers across the hilltop foreground
    tufts('wmtf', hillz, (-36, 36, -24, 24), 4800, M('wmg1', paint, hx('#4D8C34'), hx('#B5C84A'), .82, .9), (.35, 1.0), 11, lambda x, y: math.hypot(x, y - 14) > 5.8 and not (-3.2 < x < 3.2 and -12 < y < 8))
    # stone path winding up to the windmill door
    st = rocky('wmst', '#807668', '#ABA08E', '#CFC5B2', .7, .92, .8)
    for i in range(13):
        yy = -14 + i * 1.9
        xx = 1.6 * math.sin(i * .48)
        zz = hillz(xx, yy) + .04
        sphere('wmpth', 1, st, None, (xx, yy, zz), (1.35 + .25 * r.random(), .95 + .15 * r.random(), .18), 10)

    # wildflower dots
    fcols = [fl(c, .55) for c in ('#F4C842', '#F26A7E', '#FAF6EA', '#E88A38')]
    for i in range(95):
        fx_, fy_ = r.uniform(-28, 28), r.uniform(-16, 18)
        if abs(fx_) < 3.6 and -12 < fy_ < 9: continue
        if math.hypot(fx_, fy_ - 14) < 6.4: continue
        fz_ = hillz(fx_, fy_)
        sphere('wmfw', .22 + .1 * r.random(), fcols[i % 4], None, (fx_, fy_, fz_ + .28), (1., 1., .6), 7)

    # the stone-and-timber windmill tower at (0, 14)
    cx, cy = 0., 14.
    bz = hillz(cx, cy) - .6
    plaster = worn('wmpl', '#EFE3C8', '#C6B090', .65, .7, .88)
    wood_d = wd('#4E311D', '#6E472C')
    roof_m = slabs('wmrf', '#8A3F2B', '#6A2E20', .75, 1.1)
    warm = M('wmwarm', flat, (1., .72, .30), .35, 4.2)
    # stone base frustum (z = bz .. bz+6.5)
    revolve('wmbas', [(.001, bz), (5.8, bz), (5.4, bz + 3.0), (4.85, bz + 6.5), (4.95, bz + 6.7), (.001, bz + 6.7)], st, None, 16).location = (cx, cy, 0)
    # cream plaster upper tower (z = bz+6.5 .. bz+18.5)
    revolve('wmtow', [(.001, bz + 6.4), (4.7, bz + 6.5), (3.8, bz + 12.5), (3.15, bz + 18.6), (.001, bz + 18.6)], plaster, None, 16).location = (cx, cy, 0)
    # timber collar & conical roof cap
    revolve('wmcol', [(3.05, bz + 18.3), (3.65, bz + 18.6), (3.65, bz + 19.2), (3.05, bz + 19.2)], wood_d, None, 16).location = (cx, cy, 0)
    revolve('wmcap', [(3.95, bz + 19.0), (3.4, bz + 20.6), (2.1, bz + 22.8), (.001, bz + 24.4)], roof_m, None, 18).location = (cx, cy, 0)
    # timber vertical bands around the waist (offset by pi/8 so none bisect the south window or door)
    for i in range(8):
        a = i * math.pi / 4 + math.pi / 8
        tube('wmtb', [(cx + 4.65 * math.cos(a), cy + 4.65 * math.sin(a), bz + 6.6), (cx + 3.22 * math.cos(a), cy + 3.22 * math.sin(a), bz + 18.5)], .18, wood_d)
    # warm arched doorway facing camera (-Y)
    box('wmdrf', (3.3, .7, 5.8), st, (cx, cy - 5.20, bz + 2.95), bev=.08)
    box('wmdr', (2.6, .5, 5.2), wood_d, (cx, cy - 5.42, bz + 2.7), bev=.08)
    box('wmdrg', (1.15, .20, 1.25), warm, (cx, cy - 5.66, bz + 3.9), bev=.04)
    sphere('wmdrk', .12, fl('#D9A844', .28, spec=.75), None, (cx + .85, cy - 5.72, bz + 2.45), seg=10)
    # warm round loft window
    wfr = revolve('wmwr', [(.9, -.2), (1.15, -.2), (1.15, .35), (.9, .35)], wood_d, None, 16)
    wfr.location = (cx, cy - 4.0, bz + 12.6); wfr.rotation_euler = (math.radians(90), 0, 0)
    sphere('wmwg', .88, warm, None, (cx, cy - 3.92, bz + 12.6), (1., .25, 1.), 14)

    # static sail hub shaft pointing south (-Y), extended so spinning sails clear stone base & doorway
    box('wmshf', (1.4, 4.2, 1.4), wood_d, (cx, cy - 4.2, bz + 18.6), bev=.08)
    W['sails_anchor'] = (cx, cy - 6.0, bz + 18.6)
    W['sails'] = wm_sails_obj(*W['sails_anchor'])

    # wooden split-rail fence across the hill shoulder + fluttering bunting
    for s in (-1, 1):
        xs = np.linspace(s * 6.5, s * 28.0, 7)
        for i, xx in enumerate(xs):
            yy = 6.5 + .9 * math.sin(xx * .18)
            zz = hillz(xx, yy)
            box('wfp', (.36, .36, 3.3), wood_d, (xx, yy, zz + 1.4), bev=.04)
            if i < len(xs) - 1:
                x2, y2 = xs[i + 1], 6.5 + .9 * math.sin(xs[i + 1] * .18)
                z2 = hillz(x2, y2)
                for hh in (1.2, 2.4):
                    tube('wfr', [(xx, yy, zz + hh), (x2, y2, z2 + hh)], .12, wood_d)

    # two framing trees with real leaf clusters on the flanks
    treer(-20, 8, hillz(-20, 8) - .2, 1.45, 7, 0., ('#366E2E', '#589A3C', '#86B846', '#D4C250'), leaves=3800)
    treer(22, 10, hillz(22, 10) - .2, 1.35, 13, 0., ('#2E6A2C', '#4D943A', '#7FB446', '#C8BC4C'), leaves=3600)

    # distant rolling hills
    for i, (x, y, z, s, c) in enumerate(((-82, 98, -28, 62, '#6B828E'), (10, 118, -32, 78, '#5F7488'), (92, 95, -26, 58, '#728290'))):
        sphere('wmhil', 1, pt(c, .92), None, (x, y, z), (s * 1.65, s * .65, s * .72), 32)

    W['skies'] = dict(
        gold=skydome('wmgld', [(0, (68, 76, 152)), (.48, (238, 132, 102)), (.78, (255, 194, 116)), (1, (255, 228, 154))], 1.15, (255, 214, 150), 10, R=185, z1=145),
        day=skydome('wmday', [(0, (54, 136, 228)), (1, (206, 234, 252))], 1.1, (255, 252, 236), 12, R=185, z1=145),
        dusk=skydome('wmdsk', [(0, (24, 34, 92)), (.55, (148, 86, 128)), (1, (238, 146, 112))], 1.0, (255, 180, 140), 6, R=185, z1=145),
    )
    sun(W, (-.58, .55, -.42), 5.6, (1., .76, .48), .05)
    _lamp(W, 'wml', 'POINT', (cx, cy - 6.6, bz + 4.2), (0, 0, 0), 180, (1., .74, .40), (.6,))
    return _finish(W, (.72, .56, .66), .85)

def l_windmill(W, m):
    _pick(W, m if m in W['skies'] else 'gold')
    if m == 'dusk':
        _set(W, 'sun', 2.6, (1., .56, .40)); _bg(W, (.36, .30, .54), .60)
    elif m == 'day':
        _set(W, 'sun', 6.0, (1., .95, .86)); _bg(W, (.64, .76, .96), .95)
    else:
        _set(W, 'sun', 5.2, (1., .72, .42)); _bg(W, (.74, .56, .58), .85)

# ================================================================ 3. starry observatory
def dome_with_slit(R=15.0, z0=10.5, slit_w=5.2):
    """hemispherical observatory dome with a wide viewing slit facing North (+Y)"""
    V = []; F = []
    nu, nv = 32, 10
    mat = pt('#243052', .90, .75)
    rib_m = fl('#4D5A7E', .45, spec=.4)
    for j in range(nv):
        p0 = j / nv * (math.pi / 2)
        p1 = (j + 1) / nv * (math.pi / 2)
        r0, r1 = R * math.cos(p0), R * math.cos(p1)
        zz0, zz1 = z0 + R * math.sin(p0), z0 + R * math.sin(p1)
        for i in range(nu):
            a0 = i / nu * 2 * math.pi
            a1 = (i + 1) / nu * 2 * math.pi
            am = (a0 + a1) / 2
            xm, ym = (r0 + r1) / 2 * math.cos(am), (r0 + r1) / 2 * math.sin(am)
            # cut open a viewing slit on the North side (+Y)
            if ym > 1.5 and abs(xm) < slit_w: continue
            k = len(V)
            V += [(r0 * math.cos(a0), r0 * math.sin(a0), zz0),
                  (r0 * math.cos(a1), r0 * math.sin(a1), zz0),
                  (r1 * math.cos(a1), r1 * math.sin(a1), zz1),
                  (r1 * math.cos(a0), r1 * math.sin(a0), zz1)]
            F.append((k, k + 1, k + 2, k + 3))
    mesh('obsdome', V, F, mat, None, False)
    # framing steel arch ribs along both sides of the open slit
    for s in (-1, 1):
        pts = [(s * slit_w, math.sqrt(max(0.2, (R * math.cos(t)) ** 2 - slit_w ** 2)), z0 + R * math.sin(t)) for t in np.linspace(0, 1.18, 12)]
        tube('obsrib', pts, .36, rib_m)

def observatory():
    W = {}
    R = 15.0
    stone = rocky('obsst', '#3F465C', '#5D6680', '#848CA4', .65, .90, .85)
    flr = checker('obsfl', '#2C3450', '#3F496B', 2.8, .35)
    wood_d = wd('#5C3922', '#7E5030')
    brass = fl('#D9A84C', .22, spec=.85)
    brass_d = fl('#A67830', .28, spec=.75)
    iron = fl('#3B425A', .38, spec=.55)
    warm = M('obswm', flat, (1., .80, .44), .25, 10.)

    # circular stone floor + inlaid brass compass ring
    revolve('obsf', [(.001, -.3), (R + 1, -.3), (R + 1, 0.), (.001, 0.)], flr, None, 36)
    tube('obsring', [(9.8 * math.cos(a), 9.8 * math.sin(a), .03) for a in np.linspace(0, 6.283, 49)[:-1]], .12, brass, None, True)
    tube('obsring2', [(4.6 * math.cos(a), 4.6 * math.sin(a), .03) for a in np.linspace(0, 6.283, 37)[:-1]], .09, brass, None, True)

    # circular drum wall (leaving doorway opening on the South wall around x=0, y=-R)
    nu = 36
    V = []; F = []
    for i in range(nu):
        a0 = i / nu * 2 * math.pi
        a1 = (i + 1) / nu * 2 * math.pi
        am = (a0 + a1) / 2
        if math.sin(am) < -.92 and abs(math.cos(am)) < .20:
            # doorway header above z=7.8
            k = len(V)
            V += [(R * math.cos(a0), R * math.sin(a0), 7.8), (R * math.cos(a1), R * math.sin(a1), 7.8), (R * math.cos(a1), R * math.sin(a1), 10.6), (R * math.cos(a0), R * math.sin(a0), 10.6)]
            F.append((k, k + 1, k + 2, k + 3))
            continue
        k = len(V)
        V += [(R * math.cos(a0), R * math.sin(a0), 0.), (R * math.cos(a1), R * math.sin(a1), 0.), (R * math.cos(a1), R * math.sin(a1), 10.6), (R * math.cos(a0), R * math.sin(a0), 10.6)]
        F.append((k, k + 1, k + 2, k + 3))
    mesh('obswall', V, F, stone, None, False)
    # wooden dado trim ring at z=3.6 and upper cornice at z=10.5
    tube('obsdado', [(14.7 * math.cos(a), 14.7 * math.sin(a), 3.6) for a in np.linspace(-math.pi / 2 + .22, 1.5 * math.pi - .22, 46)], .22, wood_d)
    tube('obscor', [(14.6 * math.cos(a), 14.6 * math.sin(a), 10.4) for a in np.linspace(0, 6.283, 49)[:-1]], .42, iron, None, True)

    # open domed ceiling + starry sky dome outside
    dome_with_slit(R, 10.5, 5.4)
    # arched wooden doorway frame on South wall (-Y)
    box('obdfL', (.7, 1.0, 8.2), wood_d, (-2.8, -14.8, 4.1), bev=.05)
    box('obdfR', (.7, 1.0, 8.2), wood_d, (2.8, -14.8, 4.1), bev=.05)
    box('obdfT', (6.4, 1.1, .9), wood_d, (0, -14.8, 8.2), bev=.06)
    # dark stairwell hallway behind door so it reads as deep
    box('obhw', (8.0, 7.0, 9.0), pt('#232940', .9), (0, -19.2, 4.5), bev=0)
    box('obhd', (4.8, .3, 7.7), wood_d, (-4.2, -16.8, 3.85), bev=.05)  # door swung open inward/side

    # giant brass refracting telescope on a heavy cast-iron pier at (0, 2.2)
    e = empty('obscope')
    e.location = (0., 2.2, 0.)
    revolve('obpier', [(.001, 0.), (2.1, 0.), (1.7, .6), (1.05, 1.2), (.92, 6.8), (1.35, 7.1), (.001, 7.2)], iron, e, 20)
    # cast-iron equatorial fork yoke cradling the brass tube
    box('obykb', (3.4, 1.1, .55), iron, (0., 0., 7.1), e, .08)
    for s in (-1, 1):
        box('obyka', (.48, .95, 1.9), iron, (s * 1.48, 0., 7.95), e, .06)
        sphere('obykn', .28, brass_d, e, (s * 1.72, 0., 8.4), (.35, 1., 1.), 12)
    # equatorial yoke tilting North (+Y) and up
    piv = empty('obpiv')
    piv.parent = e
    piv.location = (0., 0., 8.4)
    piv.rotation_euler = (math.radians(-42), 0, math.radians(-8))
    # brass main tube, lens ring, dew shield, eyepiece
    revolve('obtub', [(1.05, -5.2), (1.05, -4.4), (1.25, -4.2), (1.25, 3.8), (1.42, 4.0), (1.42, 6.2), (1.18, 6.2), (1.18, 4.0), (.48, -5.2), (.48, -6.4), (.62, -6.5)], brass, piv, 24).rotation_euler = (math.radians(90), 0, 0)
    for yy in (-3.2, -1.0, 1.2, 3.4):
        rg = revolve('obrg', [(1.25, -.14), (1.40, -.14), (1.40, .14), (1.25, .14)], brass_d, piv, 24)
        rg.location = (0, yy, 0); rg.rotation_euler = (math.radians(90), 0, 0)
    # small brass finder scope parallel on top
    fnd = revolve('obfnd', [(.20, -2.6), (.22, 1.8), (.28, 2.1)], brass_d, piv, 14)
    fnd.location = (1.15, -.2, 1.0); fnd.rotation_euler = (math.radians(90), 0, 0)
    # spoked brass handwheel
    sphere('obwh', .85, brass_d, piv, (-1.45, -1.2, 0.), (.12, 1., 1.), 16)

    # astronomer's desk + warm glowing brass lamp + celestial globe on the East side (x=8.4, y=2.6)
    table(8.6, 3.2, 5.2, 3.0, 3.8, wood_d, None, 'obtb')
    # banker's desk lamp
    revolve('oblmb', [(.001, 0), (.55, 0), (.42, .2), (.12, .35), (.08, 1.6), (.001, 1.6)], brass, None, 14).location = (7.4, 3.8, 3.8)
    box('oblms', (1.2, .75, .52), M('obgrn', flat, (.18, .66, .42), .25, 2.5), (7.4, 3.8, 5.5), bev=.12)
    sphere('oblmb2', .22, warm, None, (7.4, 3.8, 5.15), seg=10)
    # glowing celestial globe
    revolve('obglb', [(.001, 0), (.45, 0), (.12, .2), (.12, .55), (.001, .55)], brass, None, 12).location = (9.6, 2.8, 3.8)
    sphere('obglbs', .72, M('obglbm', flat, (.24, .44, .78), .25, 1.4), None, (9.6, 2.8, 4.95), seg=18)
    grg = tube('obglbr', [(.82 * math.cos(a), .82 * math.sin(a), 0) for a in np.linspace(0, 6.283, 25)[:-1]], .06, brass, None, True)
    grg.location = (9.6, 2.8, 4.95); grg.rotation_euler = (math.radians(65), 0, math.radians(25))
    # bookcase against the West wall (-X)
    bc = bookcase(-11.2, 3.6, 5.4, 8.6, 4, 21, wood_d, 1.4)
    # glowing coiled rope lying near pier base (story continuity prop)
    for k in range(3):
        tube('obrp', [(-3.0 + (.55 + k * .22) * math.cos(a), -2.4 + (.55 + k * .22) * math.sin(a), .10 + k * .04) for a in np.linspace(0, 6.283, 21)[:-1]], .09, pt('#D2A86E', .85, .9), None, True)

    # deep starry sky + glowing moon visible straight through the open dome slit! (no opaque night clouds)
    W['skies'] = dict(
        night=skydome('obsngt', [(0, (6, 10, 34)), (.55, (18, 28, 72)), (1, (36, 48, 106))], 1.15, None, 10, R=120, z1=90, stars=True),
        dawn=skydome('obsdwn', [(0, (30, 44, 102)), (.55, (116, 114, 164)), (1, (238, 178, 138))], 1.0, None, 8, R=120, z1=90, stars=True),
    )
    # moonlight streaming through the open slit + warm desk lamp + soft doorway bounce
    _lamp(W, 'moonl', 'AREA', (0, 8.5, 22.0), (math.radians(-22), 0, 0), 1400, (.68, .82, 1.0), (8, 10))
    _lamp(W, 'deskl', 'POINT', (7.4, 3.2, 6.2), (0, 0, 0), 460, (1., .76, .42), (1.0,))
    _lamp(W, 'doorl', 'POINT', (0, -13.5, 6.0), (0, 0, 0), 280, (1., .72, .38), (1.2,))
    _lamp(W, 'fill', 'POINT', (-6.0, -3.5, 9.0), (0, 0, 0), 440, (.72, .80, 1.0), (2.5,))
    return _finish(W, (.20, .24, .46), .50)

def l_observatory(W, m):
    _pick(W, 'dawn' if m == 'dawn' else 'night')
    if m == 'dawn':
        _set(W, 'moonl', 1500, (.96, .84, .74)); _bg(W, (.38, .34, .54), .60)
    else:
        _set(W, 'moonl', 1400, (.68, .82, 1.0)); _bg(W, (.20, .24, .46), .50)

_add('cinema', cinema, l_cinema)
_add('windmill', windmill, l_windmill, -.05, 1)
_add('observatory', observatory, l_observatory)
