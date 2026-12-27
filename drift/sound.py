"""Music and sound design for 'What If Gravity Forgot Only You?' (drift).
One floating theme in F major / D minor across the whole film:
- airy celesta & pizzicato bubbles in the morning bedroom
- warm swinging clarinet/brass jazz in the old cinema
- sweeping golden harp & French horn waltz on the hilltop windmill (rising to tremolo wind panic)
- crystal celesta & glass pad in the starry observatory, blooming into tender solo piano & full strings when his shoes touch the stone
- cheeky bassoon + fan bonk button gag at f02."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../studio')
from soundkit import *
from cine import WORDS

B, E_ = sh0, sh1
S_ = lambda i: B[i]
X = lambda i: E_[i]
at = lambda i, k: nth(i, k)['t0']
D_ = lambda s: s['t1'] - s['t0']
Z = lambda l, k, q: at(l, k) + q * D_(nth(l, k))

# Extra GM programs (FluidR3_GM.sf2)
FLU, HRN, TIMP, VIB, TRP, PADW, GLK, GTR, SAX = 73, 60, 47, 11, 56, 89, 9, 24, 65

# Floating Theme (F major, 3/4 waltz, 24 beats)
MEL = (
    (0, 72, 2), (2, 69, 1), (3, 77, 3), (6, 76, 1), (7, 74, 1), (8, 72, 1), (9, 74, 3),
    (12, 70, 2), (14, 74, 1), (15, 72, 2), (17, 69, 1), (18, 67, 1), (19, 69, 1), (20, 70, 1), (21, 65, 3),
)
CH = (
    (53, (65, 69, 72)), (50, (62, 65, 69)), (46, (62, 65, 70)), (46, (65, 70, 74)),
    (55, (62, 67, 70)), (53, (65, 69, 72)), (48, (64, 67, 72)), (53, (65, 69, 72)),
)
# Playful 4/4 syncopation for cinema & bedroom gags
MEL4 = (
    (0, 72, .5), (.5, 69, .5), (1, 77, 1), (2, 76, .5), (2.5, 74, .5), (3, 72, 1),
    (4, 74, 1), (5, 70, .5), (5.5, 74, .5), (6, 72, 1), (7, 69, 1),
    (8, 67, .5), (8.5, 69, .5), (9, 70, 1), (10, 74, .5), (10.5, 72, .5), (11, 69, 1),
    (12, 67, 1), (13, 72, 1), (14, 65, 1.5),
)
CH4 = (
    (53, (65, 69, 72)), (46, (62, 65, 70)), (48, (64, 67, 70)), (53, (65, 69, 72)),
)
F1, DM1, BB1, C1 = [53, 60, 69], [50, 57, 65], [46, 53, 62], [48, 55, 64]

def waltz(a, b, bpm, pr, v, tr=0, acc=None, av=30, leg=1.18, oct_=0):
    bt = 60. / bpm
    t = a
    while t < b - .25:
        for o, p, d in MEL:
            tt_ = t + o * bt
            if a - .02 <= tt_ < b - .18:
                note(pr, tt_, min(d * bt * leg, b - tt_), p + tr + 12 * oct_, v)
        if acc is not None:
            for c_i in range(8):
                r, ch = CH[c_i]
                x = t + c_i * 3 * bt
                if a - .02 <= x < b - .25:
                    note(acc, x, min(2.7 * bt, b - x), r + tr, av + 8)
                    for i in range(5):
                        px = x + (i + 1) * bt * .5
                        if px < b - .15:
                            note(acc, px, min(bt * 1.3, max(.18, b - px)), (ch[0], ch[1], ch[2], ch[1], ch[0])[i] + tr, av)
        t += 24 * bt

def swing(a, b, bpm, lead=CLAR, v=1., drums=1, tr=0, style='pizz', minor=0):
    bt = 60. / bpm
    t = a
    i = 0
    while t < b - .05:
        r, ch = CH4[(i // 4) % 4]
        r -= 3 * minor
        ch = tuple(x - 3 * minor for x in ch)
        if i % 2 == 0:
            note(BASS, t, bt * .72, r + tr - (0 if i % 4 == 0 else 5), 62 * v)
        else:
            chord(PIZ if style == 'pizz' else GTR, t, bt * .32, [x + tr for x in ch], 44 * v)
        if drums:
            hit(t, 42, 28 * v)
            hit(t + bt * .62, 42, 20 * v)
            hit(t, 36 if i % 2 == 0 else 38, (50 if i % 2 == 0 else 30) * v)
        if drums > 1:
            hit(t + .5 * bt, 70, 34 * v)
        i += 1
        t += bt
    t = a
    while t < b - .35:
        for o, p, d in MEL4:
            tt_ = t + o * bt
            if tt_ < b - .12:
                note(lead, tt_, min(d * bt * .9, b - tt_), p + tr - 3 * minor, 54 * v)
        t += 16 * bt

def ost(a, b, bpm, v=1., seq=(62, 65, 69, 65, 62, 65, 70, 65), rise=0., pr=PIZ, lo=1):
    bt = 60. / bpm / 2
    t = a
    i = 0
    span = max(.1, b - a)
    while t < b - .05:
        k = (t - a) / span
        note(pr, t, bt * .78, seq[i % len(seq)] + int(rise * k // 1), (40 + 18 * k) * v)
        if lo and i % 4 == 0:
            note(BASS, t, bt * 2.4, seq[0] - 12 + int(rise * k // 1), 52 * v)
        t += bt
        i += 1

pad = lambda a, b, ps, v=28, pr=STR: drone(a, b, ps, v, pr)

# ================================================================ SCORE
# Act A: playful weightless hook (a01..a03)
[note(CEL, S_('a01') + .12 * i, 1.5, p, 40 + 3 * i) for i, p in enumerate((65, 69, 72, 77, 81, 84))]
chord(PIZ, S_('a01') + .04, .4, [53, 65, 69, 72], 58)
note(BASS, S_('a01') + .04, .7, 41, 64)
chord(PIZ, at('a01', 1) + .02, .45, [50, 62, 65, 69], 54)
swing(S_('a02'), X('a02') - .05, 134, CEL, .78, 0)
waltz(S_('a03'), X('a03') - .15, 118, CLAR, .46, 0, PIZ, 24)
# comic accent on ceiling fan bump
note(TKO, Z('a03', 1, .35), .25, 76, 62)

# Act B: bedroom rule (b01..b04)
swing(S_('b01'), X('b02') - .05, 118, CLAR, .82, 1)
ost(S_('b03'), X('b03') - .05, 148, .92)
note(BSN, at('b03', 1) + .12, .38, 48, 52)
note(BSN, at('b03', 2) + .12, .48, 45, 52)
# panic lifts higher -> climbing tremolo, then tender calm when Mom holds hand
ost(S_('b04'), at('b04', 1) - .05, 168, .9, (62, 65, 69, 72, 74, 77), 3., STR, 0)
pad(at('b04', 1), X('b04') + .1, F1, 30)
[note(HARP, at('b04', 1) + .09 * i, 1.8, p, 36 + i * 2) for i, p in enumerate((65, 69, 72, 77, 81))]

# Act C: old cinema jazziness (c01..c05)
swing(S_('c01'), X('c01') - .05, 128, SAX, .92, 1)
[note(HARP, at('c01', 2) + .08 * i, 1.5, p, 38) for i, p in enumerate((65, 69, 72, 77, 81, 84))]
swing(S_('c02'), X('c02') - .05, 124, CLAR, .85, 1)
pad(S_('c03'), X('c03') + .05, BB1, 24)
waltz(S_('c03'), X('c03') - .1, 82, PNO, .44, 0, HARP, 26)
swing(S_('c04'), at('c04', 1) - .05, 132, CLAR, .8, 1)
# lifting off into the projector beam!
[note(HARP, at('c04', 2) + .07 * i, 1.7, p, 40 + i) for i, p in enumerate((60, 65, 69, 72, 77, 81, 84, 89))]
swing(S_('c05'), X('c05') - .05, 146, TRP, 1.0, 2)
chord(BRASS, S_('c05') + .05, 1.4, [53, 60, 65, 69, 72], 58)

# Act D: golden hilltop windmill -> sudden gust -> panic (d01..d05)
waltz(S_('d01'), X('d01') - .05, 114, HRN, .54, 0, HARP, 30)
pad(S_('d01'), X('d02') - .05, F1, 28)
waltz(S_('d02'), at('d02', 1) - .05, 122, FLU, .48, 0, HARP, 30)
# sudden gust hits
drone(at('d02', 1), X('d02'), [50, 56, 62], 32, TREM)
waltz(S_('d03'), X('d03') - .05, 134, STR, .56, 0, HARP, 32)
# rope snaps & wind rockets him upward!
drone(S_('d04'), X('d05'), [45, 51, 57, 62], 36, TREM)
ost(S_('d04'), X('d05') - .05, 178, 1.08, (62, 65, 69, 74, 72, 69, 65, 68), 5., STR, 1)
note(TIMP, at('d04', 1) + .02, 1.1, 38, 72)

# Act E: starry observatory -> tender solo piano -> full strings swell (e01..e06)
pad(S_('e01'), X('e02'), [41, 53, 60, 69], 24, PADW)
waltz(S_('e01') + .2, X('e02') - .2, 68, CEL, .36, 0, None, 20, oct_=1)
[note(VIB, S_('e02') + .4 + 1.1 * i, 3.2, p, 24) for i, p in enumerate((77, 72, 69))]
ost(S_('e03'), X('e04') - .05, 118, .72, (53, 57, 60, 65), 2., PIZ, 0)
pad(S_('e04'), X('e04'), DM1, 24)
# e05: silence breathes, then tender solo piano
waltz(S_('e05') + .15, X('e05') - .05, 66, PNO, .46, 0, None, 22)
pad(S_('e05') + .4, X('e05'), BB1, 20)
# e06: he stops kicking, takes her hand, shoes touch stone -> full lush strings & harp swell!
pad(S_('e06'), at('e06', 2), [41, 53, 60, 65, 69], 40)
waltz(S_('e06'), at('e06', 2), 68, PNO, .48, 0, HARP, 30)
q_land = at('e06', 2) + .2
[note(HARP, q_land + .06 * i, 2.2, p, 42 + i) for i, p in enumerate((53, 60, 65, 69, 72, 77, 81, 84, 89))]
pad(q_land, X('f01'), [41, 53, 60, 65, 69, 72], 54)
waltz(q_land, X('f01') - .1, 68, STR, .66, 0, HARP, 36)
waltz(q_land, X('f01') - .1, 68, CELLO, .48, -12, None, 0)

# Act F: warm landing & playful button gag (f01..f02)
note(CEL, S_('f01') + .25, 3.0, 89, 34)
note(PNO, at('f01', 1) + .1, 3.5, 65, 42)
# brief pause, then morning button gag!
q_gag = at('f02', 1)
waltz(S_('f02'), q_gag - .15, 96, PNO, .36, 0, HARP, 20)
note(BSN, q_gag + .08, .35, 48, 56)
note(BSN, q_gag + .42, .45, 43, 60)
[note(CEL, q_gag + .55 + .08 * i, 1.4, p, 46) for i, p in enumerate((72, 77, 81, 89))]
chord(PIZ, END - 1.0, .6, [53, 65, 69, 72, 77], 62)

music = render(list(ev))

# ================================================================ AMBIENCE / AIR
def birds_(n, seed=0):
    bd = np.zeros(NN)
    r = np.random.default_rng(seed)
    for _ in range(int(NN / SR / n)):
        t0 = r.uniform(0, NN / SR - 1.5)
        f = r.uniform(2600, 4600)
        for k in range(r.integers(2, 5)):
            u = tt(r.uniform(.05, .10))
            j = int((t0 + k * .12) * SR)
            m = min(len(u), NN - j)
            bd[j:j + m] += (np.sin(2 * np.pi * (f * u + r.uniform(-8000, 8000) * u * u)) * np.hanning(len(u)))[:m]
    return bd

def murmur(voices, seed, lo=1000, hi=2500):
    mur = np.zeros(NN)
    r = np.random.default_rng(seed)
    for _ in range(voices):
        t = r.uniform(0, .5)
        f0 = r.choice([125, 145, 210, 260, 300, 330])
        while t < NN / SR - .5:
            d = r.uniform(.10, .24)
            u = tt(d)
            f = f0 * r.uniform(.9, 1.2) * (1 + .12 * np.sin(u * 9))
            ph = np.cumsum(f) / SR
            y = bp(2 * (ph % 1) - 1, r.uniform(300, 700), r.uniform(lo, hi)) * np.hanning(len(u))
            j = int(t * SR)
            m = min(len(u), NN - j)
            mur[j:j + m] += y[:m] * r.uniform(.3, 1.)
            t += d * r.uniform(.8, 1.3) + (r.uniform(.3, 1.4) if r.random() < .16 else 0)
    return lp(mur, 2400)

n0 = nz(NN / SR + .01)[:NN]
ms = lambda f: mask(f, .10)

# Bedroom warm air + morning birds softly outside + subtle fan hum
air(lp(n0, 380), ms(lambda s: s['set'] == 'den'), .012)
air(birds_(1.6, 2), ms(lambda s: s['set'] == 'den'), .014, -.35)
# Soft whirring ceiling fan tone in den
t_all = np.arange(NN) / SR
fan_hum = lp(n0, 260) * (.55 + .45 * np.sin(2 * np.pi * 3.2 * t_all))
air(fan_hum, ms(lambda s: s['set'] == 'den'), .018, .15)

# Cinema cozy audience murmur + soft vintage projector click-whir
air(murmur(18, 4), ms(lambda s: s['set'] == 'cinema'), .016, .1)
proj_tick = np.zeros(NN)
for t_ in np.arange(0, NN / SR - .1, 1 / 18.):
    j = int(t_ * SR)
    m = min(int(.012 * SR), NN - j)
    if m > 0:
        proj_tick[j:j + m] += lp(rng.standard_normal(m), 3200) * np.hanning(m) * .25
air(proj_tick, ms(lambda s: s['set'] == 'cinema'), .014, -.1)

# Windmill breezy golden hill -> howling dusk wind
air(birds_(1.3, 5), ms(lambda s: s['set'] == 'windmill' and s['mood'] == 'gold'), .018, .3)
air(wind_(.45), ms(lambda s: s['set'] == 'windmill' and s['mood'] == 'gold'), .042, .1)
air(wind_(1.05), ms(lambda s: s['set'] == 'windmill' and s['mood'] == 'dusk'), .095, .2)

# Observatory cool night crickets + quiet high wind
cr = np.zeros(NN)
t_ = 0.
while t_ < NN / SR - 1:
    for k in range(4):
        i = int((t_ + k * .055) * SR)
        q = int(.03 * SR)
        cr[i:i + q] += np.sin(2 * np.pi * 4300 * np.arange(q) / SR) * np.hanning(q)
    t_ += rng.uniform(.5, .9)
air(cr, ms(lambda s: s['set'] == 'observatory'), .011, -.4)
air(wind_(.28), ms(lambda s: s['set'] == 'observatory'), .020, .0)

# ================================================================ FOLEY
for s in SHOTS:
    s['all_'] = s['cast']
    s['cast'] = {k: a for k, a in s['cast'].items() if not a.get('bg')}
people_noises()

def bonk(t, g=.55):
    """Comic hollow wooden fan bonk!"""
    put(fx, wood(260, .18), t, g * 1.1)
    put(fx, modes(540, ((1, 1, .16), (1.8, .5, .10)), .16, .25), t, g * .45)
    put(fx, lp(nz(.08), 500) * np.exp(-tt(.08) / .02), t, g * .8)

def clap(t, g=.28, p=0):
    put(fx, bp(nz(.05), 900, 4200) * np.exp(-tt(.05) / .010), t, g, p)

def cheer(t, d, g=.22):
    u = tt(d)
    put(fx, bp(nz(d), 500, 2600) * np.clip(u / .25, 0, 1) * np.exp(-u / (d * .55)), t, g)
    for _ in range(int(d * 30)):
        clap(t + rng.uniform(.1, d * .9), g * .65, rng.uniform(-.7, .7))

def meow(t, g=.22, f=580, p=0, d=.5):
    u = tt(d)
    q = u / d
    F = f * (1 + .45 * np.sin(np.pi * q) ** 1.2 - .12 * q)
    ph = np.cumsum(F) / SR
    x = 2 * (ph % 1) - 1
    put(fx, (bp(x, 700, 1500) + .65 * bp(x, 1800, 3400)) * np.sin(np.pi * q) ** .7, t, g, p)

def pop(t, g=.35, f=500):
    u = tt(.09)
    put(fx, np.sin(2 * np.pi * (f * u + 2400 * u * u)) * np.exp(-u / .025), t, g)

def snap(t, g=.65):
    """Crisp rope snap!"""
    put(fx, hp(nz(.08), 1600) * np.exp(-tt(.08) / .012), t, g * 1.6)
    whoosh(t + .02, .32, g * .6, 600, 4500, .2, .25)

def shimmer(t, g=.12):
    put(fx, modes(1568, ((1, 1, .6), (1.5, .6, .5), (2.01, .5, .4), (3.02, .3, .3)), 1.3), t, g)
    whoosh(t - .20, .6, g * 1.2, 2200, 8800, 0, .4)

def stone_step(t, g=.35):
    put(fx, lp(nz(.12), 420) * np.exp(-tt(.12) / .03), t, g * 1.2)
    put(fx, modes(180, ((1, 1, .16), (2.3, .4, .08)), .12, .25), t, g * .4)

# Hook & bedroom foley
whoosh(S_('a01') + .08, .48, .28, 300, 2600, 0, .5)
pop(at('a02', 1) + .08, .25, 520)
bonk(at('a03', 1) + .28, .68)
# falling pillow soft thump
put(fx, lp(nz(.22), 260) * np.exp(-tt(.22) / .06), S_('b01') + .48 * D_(nth('b01', 0)), .55)
# backpack, bat, cat
paper(S_('b03') + .15, .4, .18)
put(fx, wood(380, .14), at('b03', 1) + .18, .28)
meow(at('b03', 2) + .22, .24, 610, .1, .52)
whoosh(S_('b04') + .05, .65, .36, 300, 3200, 0, .45)
shimmer(at('b04', 1) + .15, .10)

# Cinema foley
whoosh(S_('c01') - .15, .45, .30, 400, 4200, 0, .5)
paper(at('c02', 1) + .18, .35, .16, .2)
[pop(at('c04', 2) + .15 + .18 * i, .16, 460 + 70 * (i % 3)) for i in range(6)]
whoosh(at('c04', 2) + .04, .75, .42, 350, 3800, 0, .4)
cheer(at('c05', 1) + .04, 2.2, .24)

# Windmill foley
whoosh(S_('d02') + .1, .55, .3, 250, 1800, -.2, .5)
whoosh(at('d02', 1) + .02, 1.1, .62, 180, 3600, .2, .35)
whoosh(S_('d04') + .02, 1.0, .68, 160, 4200, -.2, .35)
snap(at('d04', 1) + .08, .72)
whoosh(S_('d05') + .05, 1.4, .65, 220, 4800, 0, .45)
whoosh(at('d05', 1) + .05, 1.2, .55, 280, 5200, .2, .4)

# Observatory foley
shimmer(S_('e01') + .10, .10)
[stone_step(S_('e04') + .12 + .26 * i, .28) for i in range(5)]
# doorway burst / breath sigh
put(fx, bp(nz(.55), 350, 1800) * np.hanning(int(.55 * SR)), S_('e04') + .04, .22)
shimmer(at('e06', 1) + .12, .11)
# the shoes touch the stone floor!
stone_step(at('e06', 2) + .35, .52)
stone_step(at('e06', 2) + .46, .48)
shimmer(at('e06', 2) + .50, .14)

# Button gag foley
bonk(at('f02', 1) + .38, .72)
pop(at('f02', 1) + .52, .30, 620)

# Dynamic music level curve (breathes quiet under narration, blooms at cinema cheer & observatory landing)
cv = [
    (0, 1.05),
    (S_('a03'), .9),
    (S_('b04'), 1.05),
    (at('b04', 1), .82),
    (S_('c01'), 1.0),
    (S_('c03'), .75),
    (S_('c05'), 1.2),
    (S_('d01'), .95),
    (S_('d04'), 1.12),
    (S_('e01'), .78),
    (S_('e05'), .62),
    (at('e06', 2), 1.28),
    (X('f01'), 1.32),
    (S_('f02'), .70),
    (at('f02', 1), 1.0),
    (END, 1.1),
]
hall_ = lambda ids, g: {i: (hall, g) for i in ids.split()}
finish(music, .034, spec=hall_('e01 e02 e03 e04 e05 e06 f01', .065), curve=cv)
