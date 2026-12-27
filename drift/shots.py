"""What If Gravity Forgot Only You? — 56 dynamic shots across 25 lines (a01..f02).
Four worlds: den (morning bedroom), cinema (old velvet theatre), windmill (golden hilltop), observatory (starry stone dome)."""
from people_here import *

# Shorthands for recurring environments
DM = dict(mood='day', clock=(7, 0))
DM1 = dict(mood='day', clock=(7, 2))
DM2 = dict(mood='day', clock=(7, 5))
DNEXT = dict(mood='day', clock=(7, 0))
CIN = dict(mood='night', clock=(19, 30))
WMG = dict(mood='gold')
WMD = dict(mood='dusk', wind=1.)
OBS = dict(mood='night')

FAN_FX = [ceiling_fan(FAN_AT, 210.)]
FAN_BUMP = [ceiling_fan(FAN_AT, 210., bump_q=.38)]
DEN_PROPS = float_props([
    ('comic', (-2.4, 2.2, 6.2), (14, -10, 22), 1.05, .30, .4),
    ('phone1', (-5.4, 4.0, 5.4), (-12, 8, -18), 1.0, .24, 1.7),
])
ROOM_STILL_PROPS = [
    put('comic', (-2.8, 3.8), 4.05, (0, 0, 18), 1.05),
    put('phone1', (9.6, 2.2), 3.05, (-90, 0, 24), 1.05),
]
# ================================================================ Act A: The Hook
B('a01',
  ('', den(
      KA((-8.2, -9.8, 4.8), (-6.4, -7.8, 6.8), (3.2, 5.2, 9.2), (3.2, 5.2, 10.0), 22),
      dict(boy=P((3.2, 5.2), -.2, 'shocked', z=2.45, zto=2.82, noblink=1, noblob=1,
                 p=FLOAT_ARMS, look=(-2, -4, 5), k=[(.35, .20, 'f:amazed')])),
      livefx=FAN_FX + [put('pillow_f', (4.6, 6.6), 2.85, (0, 0, 15), 1.05)],
      alone=1, **DM)),
  ('forgot', den(
      K('mcu', 'boy', az=-24, h=.4, move='orbit', lens=36, amt=18),
      dict(boy=P((3.2, 5.2), -.3, 'confused', z=2.65, zto=2.85, noblob=1,
                 p=BALLOON_ARMS, look=(3.2, 5.2, 12.2), k=[(.4, .2, 'f:shocked')])),
      livefx=FAN_FX,
      alone=1, **DM)),
  pre=.10, post=.32)

B('a02',
  ('', den(
      KA((7.2, -1.6, 4.2), (8.0, -.4, 4.0), (9.6, 2.2, 3.2), (9.6, 2.2, 3.4), 38),
      dict(boy=P((3.2, 5.2), -.1, 'confused', z=2.55, noblob=1, p=BALLOON_ARMS, look=(9.6, 2.2, 3.2))),
      livefx=FAN_FX + [put('phone1', (9.6, 2.2), 3.05, (-90, 0, 24), 1.15)],
      alone=1, **DM)),
  ('popcorn', cinema(
      KA((5.6, 6.4, 5.2), (6.0, 5.6, 4.8), (6.9, 2.8, 3.6), (6.9, 2.8, 3.5), 32),
      {**cin_crowd(2, 'watch'), **cin_family(bf='happy', mf='smile', ff='smile', sf='excited')},
      livefx=[cinema_beam(1.1, .20), put('popcorn', (6.9, 2.8), 3.15, (0, 0, 12), 1.12)],
      **CIN)),
  ('Just you', den(
      K('mws', 'boy', az=28, h=-.8, move='pull', lens=26, amt=.28),
      dict(boy=P((3.2, 5.2), -.2, 'startled', z=2.55, zto=2.88, noblob=1,
                 p=FLOAT_ARMS, look=(3.2, -2., 2.))),
      livefx=FAN_FX + [put('pillow_f', (5.0, 6.2), 2.85, (0, 0, -12), 1.05)],
      alone=1, **DM)),
  post=.30)

B('a03',
  ('', den(
      KA((-3.8, .2, 7.6), (-2.4, 1.4, 8.6), (-.2, 7.2, 9.2), (2.6, 5.4, 10.2), 22),
      dict(boy=P((2.8, 5.2), -.1, 'sleepy', z=1.5, zto=2.65, noblob=1,
                 p=dict(aL=(-1.3, -.7, 7.2), aR=(1.3, -.7, 7.2), kL='open', kR='open', _arms=1),
                 look=(3.2, 5.2, 12.0), k=[(.45, .2, 'f:surprised')])),
      livefx=FAN_FX,
      alone=1, **DM)),
  ('bump', den(
      KA((-5.4, -4.2, 7.2), (-4.2, -3.2, 7.8), (3.2, 5.2, 10.8), (3.2, 5.2, 11.2), 26),
      dict(boy=P((3.2, 5.2), -.15, 'shocked', z=2.35, zto=2.85, noblob=1,
                 p=dict(aL=(-1.55, -.5, 6.4), aR=(1.55, -.5, 6.4), kL='claw', kR='claw', _arms=1),
                 look=(3.2, 5.2, 12.4), k=[(.35, .10, 'f:dizzy')])),
      livefx=FAN_BUMP + [put('pillow_f', (5.4, 6.5), 2.85, (8, -6, 18), 1.05)],
      alone=1, **DM)),
  post=.42)

# ================================================================ Act B: The Rule
B('b01',
  ('', den(
      KA((-8.4, -7.8, 5.2), (-6.8, -6.2, 4.8), (3.8, 5.4, 6.8), (4.0, 5.4, 5.4), 19),
      dict(boy=P((3.0, 5.4), -.3, 'confused', z=2.55, zto=2.75, noblob=1,
                 p=BALLOON_ARMS, look=(4.8, 5.6, 1.0))),
      livefx=FAN_FX + [drop_pillow(4.9, 5.2, 4.4, .38, .08, .50)],
      alone=1, **DM1)),
  ('hang there', den(
      K('mws', 'boy', az=-34, h=-1.4, move='push', lens=24, amt=.26),
      dict(boy=P((3.2, 5.2), -.2, 'unimpressed', z=2.65, zto=2.85, noblob=1,
                 p=SPLAY_CEIL, look=(-2, -5, 4))),
      livefx=FAN_FX + [put('pillow_f', (4.9, 5.2), .38, (0, 0, 26), 1.05)],
      alone=1, **DM1)),
  post=.36)

B('b02',
  ('', den(
      KA((.2, 1.6, 10.8), (1.2, .6, 10.0), (9.4, -1.2, 5.2), (9.4, -1.2, 4.8), 24),
      dict(boy=P((3.2, 5.2), 1.1, 'panicked', z=2.65, noblob=1,
                 p=BALLOON_ARMS, look=(9.4, -1.2, 4.8), k=[(.35, .15, 'f:shout')]),
           mother=P((9.4, -1.2), -PI_/2, 'shout', z=0., talk='lively',
                    look='boy', p=dict(aR=(.95, -1.3, 6.8), kR='open', aL=(-1.1, -.6, 4.4), _arms=1))),
      livefx=FAN_FX + [put('pillow_f', (4.9, 5.2), .38, (0, 0, 26), 1.05)],
      **DM1)),
  ('Breakfast', den(
      K('mws', 'boy', az=-18, h=-.8, move='push', lens=22, amt=.18),
      dict(boy=P((3.2, 5.2), .4, 'worried', z=2.75, noblob=1,
                 p=SPLAY_CEIL, look=(9.4, -1.2, 4.8))),
      livefx=FAN_FX + [put('pillow_f', (4.9, 5.2), .38, (0, 0, 26), 1.05)],
      alone=1, **DM1)),
  post=.34)

B('b03',
  ('', den(
      K('ms', 'boy', az=-20, h=.2, move='push', lens=32, amt=.22),
      dict(boy=P((1.4, 2.4), -.2, 'determined', z=.7, zto=1.05, noblob=1,
                 hold=[('satchel', 'L', 'main', (0, 0, 0), 1.05), ('book', 'R', 'main', (0, 0, 0), 1.0)],
                 look=(1.4, .5, 3.5))),
      livefx=FAN_FX + [put('book', (2.6, 1.8), 3.6, (25, 10, -20), 1.0),
                       put('book', (.1, 1.6), 4.1, (-18, 12, 30), .98)],
      alone=1, **DM1)),
  ('cricket bat', den(
      K('mws', 'boy', az=26, h=.3, move='orbit', lens=28, amt=18),
      dict(boy=P((1.6, 2.4), -.1, 'confident', z=1.15, zto=1.45, noblob=1,
                 hold=[('satchel', 'L', 'main', (0, 0, 0), 1.08), ('bat', 'R', 'main', (0, 0, 0), 1.05)],
                 look=(1.6, -2.0, 2.0), k=[(.55, .18, 'f:confused')])),
      livefx=FAN_FX + [put('comic', (-.2, 2.8), 5.2, (12, -16, 25), .95)],
      alone=1, **DM1)),
  ('confused cat', den(
      K('mcu', 'boy', az=-14, h=.1, move='push', lens=38, amt=.18),
      dict(boy=P((1.8, 2.4), -.15, 'embarrassed', z=1.35, zto=1.55, noblob=1,
                 hold=[('kitten', 'LR', ('main', 'other'), (0, 0, 0), .95)],
                 look=(1.8, 1.0, 5.8))),
      livefx=FAN_FX + [put('satchel', (.2, 2.2), 3.2, (12, 6, -14), 1.08),
                       put('bat', (3.1, 2.4), 3.9, (22, -18, 30), 1.0)],
      alone=1, **DM1)),
  post=.36)

B('b04',
  ('', den(
      KA((-5.4, -7.8, 4.4), (-4.4, -6.4, 7.2), (2.4, 4.4, 6.2), (2.8, 4.8, 9.8), 24),
      dict(boy=P((2.8, 4.8), -.2, 'panicked', z=1.0, zto=2.80, noblob=1,
                 p=FLOAT_ARMS, look=(2.8, 0., 2.0), k=[(.4, .18, 'f:scared')])),
      livefx=FAN_FX,
      alone=1, **DM2)),
  ('Holding', den(
      K('mws', ('boy', 'mother'), az=-10, h=.1, move='push', lens=28, rel=0, amt=.16),
      dict(boy=P((.4, -.6), PI_/2, 'worried', z=1.15, zto=.15, noblob=1,
                 look='mother', k=[(.55, .22, 'f:content')]),
           mother=P((3.6, -.8), -PI_/2, 'loving', z=0., look='boy',
                    touch=[dict(hand='R', who='boy', at='hand', on=(.05, 1.), t=.35)])),
      livefx=FAN_FX,
      **DM2)),
  post=.45)

# ================================================================ Act C: The Old Cinema
B('c01',
  ('', cinema(
      KA((-4.2, -15.5, 10.5), (-3.0, -5.5, 6.6), (0., 12., 9.5), (0., 18.0, 9.2), 20),
      {**cin_crowd(1, 'watch'), **cin_family(bf='amazed', mf='happy', ff='smile', sf='excited')},
      livefx=[cinema_beam(1.0, .20)],
      **CIN)),
  ('Red velvet', cinema(
      KA((-12.5, 8.8, 5.2), (12.0, 8.6, 5.0), (-4.0, -3.5, 3.6), (7.5, -2.0, 3.8), 26),
      {**cin_crowd(3, 'watch'), **cin_family(bf='excited', mf='smile', ff='happy', sf='excited')},
      livefx=[cinema_beam(1.0, .20)],
      **CIN)),
  ('projector beam', cinema(
      KA((-5.8, -14.2, 10.5), (-4.2, -12.0, 9.6), (0., 12., 9.5), (0., 14., 9.5), 22),
      {**cin_crowd(4, 'watch'), **cin_family(bf='amazed', mf='happy', ff='smile', sf='happy')},
      livefx=[cinema_beam(1.0, .20), popcorn_float((0., -4.0, 7.2), 14, 4.5, .5, 19)],
      **CIN)),
  post=.36)

B('c02',
  ('', cinema(
      KA((4.2, 8.6, 5.4), (5.0, 7.6, 5.0), (6.0, 2.0, 4.2), (6.6, 2.0, 4.0), 30),
      {**cin_crowd(5, 'watch'),
       **cin_family(bf='nervous', ff='determined', mf='gentle', sf='giggling',
                    fkw=dict(rot=PI_ - .35, look='boy',
                             p=dict(aR=(.9, -1.6, 4.4), kR='grip', _arms=1)),
                    bkw=dict(look='father'))},
      livefx=[cinema_beam(1.5, .24), seat_belt((6.9, 2.25, 3.0), two=True)],
      **CIN)),
  ('hands you', cinema(
      K('ms', ('father', 'boy'), az=16, h=.4, move='push', lens=34, rel=1, amt=.18),
      {**cin_crowd(5, 'watch'),
       **cin_family(bf='happy', ff='laughing', mf='smile', sf='excited',
                    fkw=dict(rot=PI_ - .3, look='boy', hold=[('popcorn', 'R', 'main', (0, 0, 0), 1.05)]),
                    bkw=dict(look='father', p=dict(aL=(-.9, -1.5, 4.1), aR=(.9, -1.5, 4.1), _arms=1)))},
      livefx=[cinema_beam(1.5, .24), seat_belt((6.9, 2.25, 3.0), two=True)],
      **CIN)),
  post=.34)

B('c03',
  ('', cinema(
      KA((10.6, 8.4, 5.6), (9.8, 7.4, 5.3), (8.2, 2.2, 5.2), (7.9, 2.2, 5.2), 34),
      {**cin_crowd(6, 'watch'),
       **cin_family(bf='worried', mf='loving', ff='gentle', sf='curious',
                    mkw=dict(rot=PI_ + .30, look='boy', talk='warm'),
                    bkw=dict(look='mother', k=[(.5, .25, 'f:warm')]))},
      livefx=[cinema_beam(1.5, .22), seat_belt((6.9, 2.25, 3.0), two=True),
              put('popcorn', (6.9, 2.75), 3.15, (0, 0, 12), 1.0)],
      **CIN)),
  ('takes your hand', cinema(
      K('mcu', ('boy', 'mother'), az=10, h=.2, move='push', lens=38, rel=1, amt=.16),
      {**cin_crowd(6, 'watch'),
       **cin_family(bf='content', mf='loving', ff='smile', sf='smile',
                    mkw=dict(rot=PI_ + .35, look='boy',
                             touch=[dict(hand='L', who='boy', at='arm', on=(.05, 1.), t=.35)]),
                    bkw=dict(rot=PI_ - .2, look='mother'))},
      livefx=[cinema_beam(1.5, .22), seat_belt((6.9, 2.25, 3.0), two=True)],
      **CIN)),
  post=.42)

B('c04',
  ('', cinema(
      K('mcu', 'sister', az=14, h=.2, move='push', lens=40, amt=.18),
      {**cin_crowd(7, 'watch'),
       **cin_family(bf='happy', mf='smile', ff='smile', sf='mischievous',
                    skw=dict(rot=PI_ + .38, talk='lively', look='boy'))},
      livefx=[cinema_beam(1.5, .22)],
      **CIN)),
  ('laugh', cinema(
      K('ms', 'boy', az=-18, h=.4, move='rise', lens=30, amt=.32),
      {**cin_crowd(7, 'amazed'),
       **cin_family(bf='laughing', mf='surprised', ff='shocked', sf='laughing',
                    bkw=dict(z=0.35, zto=3.8, seat=None, noblob=1, p=FLOAT_ARMS, look=(6.9, 12., 10.)),
                    mkw=dict(look='boy', p=dict(aL=(-.9, -1.2, 6.2), kL='open', _arms=1)))},
      livefx=[cinema_beam(1.85, .30), popcorn_float((6.9, 2.4, 3.8), 20, 2.8, 1.3, 21)],
      **CIN)),
  ('drift into', cinema(
      KA((10.8, 10.6, 3.6), (8.2, 8.2, 7.6), (5.8, 2.0, 6.8), (1.8, -1.0, 11.4), 22),
      {**cin_crowd(8, 'amazed', (2., 0., 11.)),
       **cin_family(bf='giddy', mf='worried', ff='shocked', sf='excited',
                    bkw=dict(at=(6.9, 2.05), to=(1.2, -.5), z=3.4, zto=6.2, seat=None, noblob=1,
                             p=FLOAT_ARMS, look=(0., 19., 9.5)),
                    mkw=dict(look='boy'), fkw=dict(look='boy'), skw=dict(look='boy'))},
      livefx=[cinema_beam(2.15, .36), popcorn_float((3.8, 1.0, 5.5), 24, 4.2, 1.1, 29)],
      **CIN)),
  post=.36)

B('c05',
  ('', cinema(
      KA((-3.2, -14.8, 10.2), (-1.8, -9.6, 9.0), (0., 18.8, 9.4), (0., 18.8, 9.6), 20),
      {**cin_crowd(9, 'amazed', (0., 19., 9.5)),
       **cin_family(bf='hyped', mf='amazed', ff='laughing', sf='cheering',
                    bkw=dict(at=(1.0, -.8), to=(-1.4, -1.2), z=5.8, zto=6.4, seat=None, noblob=1,
                             p=FLOAT_ARMS, look=(0., 19., 9.5)))},
      livefx=[cinema_beam(.85, .18), screen_shadow(-5.2, 5.2, 6.4, 1.65),
              popcorn_float((0., 1.0, 6.2), 20, 6.0, .9, 33)],
      **CIN)),
  ('Everybody cheers', cinema(
      KA((-13.4, 9.2, 6.2), (12.8, 9.0, 6.4), (-3.0, -5.2, 4.8), (4.5, -5.2, 4.8), 22),
      {**cin_crowd(10, 'cheer', (0., 19., 10.)),
       **cin_family(bf='cheering', mf='laughing', ff='cheering', sf='cheering',
                    bkw=dict(at=(.4, -1.2), z=6.1, seat=None, noblob=1, p=FLOAT_ARMS))},
      livefx=[cinema_beam(2.0, .32), screen_shadow(-4.5, 4.5, 6.6, 1.65)],
      **CIN)),
  ('three D', cinema(
      K('ms', ('father', 'mother'), az=14, h=-.3, move='push', lens=32, rel=1, amt=.20),
      {**cin_crowd(10, 'cheer', (0., 19., 10.)),
       **cin_family(bf='giddy', mf='laughing', ff='proud', sf='cheering',
                    fkw=dict(look=(0., -1., 12.), g='up', loop='clap'),
                    mkw=dict(look=(0., -1., 12.)),
                    skw=dict(look=(0., -1., 12.), g='up'))},
      livefx=[cinema_beam(1.8, .28)],
      **CIN)),
  post=.45)

# ================================================================ Act D: The Hilltop Windmill
B('d01',
  ('', windmill(
      KA((-28.0, -24.0, 14.5), (-18.0, -17.0, 10.5), (0., 12.0, 11.5), (0., 10.0, 10.5), 22),
      dict(father=W((-4.2, -10.5), (-2.6, -5.2), 'happy', z=hz(-4.2, -10.5)),
           mother=W((-1.4, -11.2), (.2, -5.6), 'smile', z=hz(-1.4, -11.2)),
           boy=W((1.6, -10.2), (2.4, -4.6), 'excited', z=hz(1.6, -10.2)),
           sister=W((4.0, -11.4), (4.6, -5.8), 'giddy', z=hz(4.0, -11.4))),
      livefx=[spin_sails(.52), wind_leaves(16, 5, .7)],
      **WMG)),
  ('Dad drives', windmill(
      KA((-16.5, -17.5, 7.6), (15.5, -16.0, 8.2), (.4, -3.6, 6.0), (.4, -3.6, 7.0), 22),
      dict(father=P((-4.8, -4.4), .35, 'content', z=hz(-4.8, -4.4), g='hips', look=(0., 14., 16.)),
           mother=P((-1.2, -3.6), .2, 'happy', z=hz(-1.2, -3.6), look=(0., 14., 16.)),
           boy=P((2.4, -4.2), -.2, 'smile', z=hz(2.4, -4.2) + .45, zto=hz(2.4, -4.2) + .95, noblob=1,
                 p=BALLOON_ARMS, look=(0., 14., 16.)),
           sister=P((5.6, -3.6), -.45, 'excited', z=hz(5.6, -3.6), look='boy')),
      livefx=[spin_sails(.55), wind_leaves(18, 7, .8)],
      **WMG)),
  post=.36)

B('d02',
  ('', windmill(
      KA((-12.5, -10.5, 5.2), (-6.2, -8.2, 6.4), (0., 10.5, 19.5), (0., 10.5, 17.5), 22),
      dict(boy=P((2.0, -4.4), 0., 'amazed', z=hz(2.0, -4.4) + .8, noblob=1, look=(0., 10., 19.)),
           sister=P((4.8, -4.0), -.3, 'excited', z=hz(4.8, -4.0), look=(0., 10., 19.))),
      livefx=[spin_sails(.58), wind_leaves(20, 9, .85)],
      **WMG)),
  ('sudden gust', windmill(
      K('mws', ('father', 'mother'), az=0, h=.3, move='hand', lens=28, rel=0),
      dict(father=P((-3.6, -3.8), -.15, 'surprised', z=hz(-3.6, -3.8), look=(2., -12., 8.),
                    p=dict(aR=(1.2, -1.0, 6.4), kR='open', _arms=1)),
           mother=P((1.2, -3.8), .15, 'worried', z=hz(1.2, -3.8), look=(-1., -12., 9.),
                    p=dict(aL=(-1.1, -.8, 6.8), kL='open', _arms=1))),
      livefx=[spin_sails(1.05), wind_leaves(36, 13, 1.8)],
      wind=.9, **WMG)),
  post=.30)

B('d03',
  ('', windmill(
      KA((-14.5, -16.2, 6.6), (-11.0, -13.6, 7.8), (1.8, -3.6, 10.2), (1.8, -3.6, 11.4), 22),
      dict(sister=P((6.4, -4.2), -.55, 'excited', z=hz(6.4, -4.2),
                    p=dict(aR=(1.2, -.8, 4.9), kR='grip', aL=(-1.1, -.8, 4.8), kL='grip', _arms=1),
                    look='boy'),
           boy=P((2.4, -3.0), -.25, 'giddy', z=hz(2.4, -3.0) + 5.8, zto=hz(2.4, -3.0) + 7.2, noblob=1,
                 p=FLOAT_ARMS, look='sister'),
           father=P((-5.6, -5.0), .4, 'laughing', z=hz(-5.6, -5.0), look='boy'),
           mother=P((-3.0, -5.4), .3, 'worried', z=hz(-3.0, -5.4), look='boy')),
      livefx=[spin_sails(.68), wind_leaves(22, 15, 1.1),
              rope_between('sister', 'boy', (0, 0, 2.7), (0, 0, .5), sag=.7)],
      **WMG)),
  ('Higher', windmill(
      K('mcu', 'sister', az=14, h=-.4, move='push', lens=36, amt=.20),
      dict(sister=P((6.4, -4.2), -.5, 'cheering', z=hz(6.4, -4.2),
                    p=dict(aR=(1.1, -.8, 5.2), kR='grip', aL=(-.9, -.8, 5.4), kL='open', _arms=1),
                    look=(2.4, -3.0, 14.), k=[(.25, .15, 'f:shout')]),
           boy=P((2.4, -3.0), -.25, 'happy', z=hz(2.4, -3.0) + 6.8, noblob=1, p=FLOAT_ARMS)),
      livefx=[spin_sails(.75), wind_leaves(24, 17, 1.25),
              rope_between('sister', 'boy', (0, 0, 2.7), (0, 0, .5), sag=.5)],
      **WMG)),
  post=.32)

B('d04',
  ('', windmill(
      KA((-13.2, -15.6, 7.8), (-9.8, -12.6, 9.0), (1.6, -3.4, 11.4), (1.4, -2.8, 12.6), 22),
      dict(sister=P((6.4, -4.2), -.5, 'shocked', z=hz(6.4, -4.2),
                    p=dict(aR=(1.35, -1.0, 5.8), kR='open', aL=(-1.1, -.8, 5.2), kL='open', _arms=1),
                    look='boy'),
           boy=P((2.2, -3.0), -.4, 'scared', z=hz(2.2, -3.0) + 7.2, zto=hz(2.2, -3.0) + 9.8, noblob=1,
                 p=FLOAT_ARMS, look='sister'),
           mother=P((-3.2, -5.2), .3, 'panicked', z=hz(-3.2, -5.2), look='boy'),
           father=P((-5.8, -4.8), .4, 'shocked', z=hz(-5.8, -4.8), look='boy')),
      livefx=[spin_sails(1.35), wind_leaves(42, 23, 2.2),
              rope_between('sister', 'boy', (0, 0, 3.0), (0, 0, .5), sag=.35, snap_q=.55)],
      **WMD)),
  ('snaps', windmill(
      K('mws', 'sister', az=14, h=.1, move='hand', lens=30, amt=.24),
      dict(sister=P((5.8, -4.4), -.5, 'terror', z=hz(5.8, -4.4),
                    p=dict(aR=(1.35, -1.3, 6.2), kR='open', aL=(-1.2, -1.1, 5.6), kL='open', _arms=1),
                    look=(1.6, -3.0, 18.)),
           boy=P((1.6, -3.0), -.4, 'panicked', z=hz(1.6, -3.0) + 9.2, zto=hz(1.6, -3.0) + 12.6, noblob=1,
                 p=FLOAT_ARMS)),
      livefx=[spin_sails(1.45), wind_leaves(46, 25, 2.4),
              rope_between('sister', 'boy', (0, 0, 3.2), (0, 0, .5), sag=.9, snap_q=.10)],
      **WMD)),
  post=.32)

B('d05',
  ('', windmill(
      KA((-10.4, -12.8, 9.6), (-7.2, -10.8, 15.8), (0., 6.0, 17.5), (0., 4.0, 24.5), 21),
      dict(boy=P((.2, 4.2), -.2, 'panicked', z=hz(.2, 4.2) + 11.2, zto=hz(.2, 4.2) + 17.8, noblob=1,
                 p=FLOAT_ARMS, look=(0., -10., 6.), k=[(.45, .20, 'f:terror')])),
      livefx=[spin_sails(1.55), wind_leaves(48, 29, 2.6)],
      **WMD)),
  ('faster', windmill(
      KA((-24.0, -24.0, 11.0), (-29.0, -28.0, 13.5), (0., 4.0, 18.0), (0., 2.0, 27.0), 20),
      dict(boy=P((-.4, 3.2), -.3, 'scared', z=hz(-.4, 3.2) + 18.0, zto=hz(-.4, 3.2) + 27.0, noblob=1,
                 p=FLOAT_ARMS),
           father=P((-3.8, -4.8), .4, 'worried', z=hz(-3.8, -4.8), look=(0., 3., 24.)),
           mother=P((-1.6, -5.0), .3, 'scared', z=hz(-1.6, -5.0), look=(0., 3., 24.)),
           sister=P((4.2, -4.6), -.4, 'tearful', z=hz(4.2, -4.6), look=(0., 3., 24.))),
      livefx=[spin_sails(1.55), wind_leaves(44, 31, 2.4)],
      **WMD)),
  post=.45)

# ================================================================ Act E: The Starry Observatory
def _three_flashes(T, sh_, u, q, t):
    """Three distinct warm flashlight dots advancing inside the South hallway (staggered 1 -> 2 -> 3)."""
    specs = [
        (0.00, -1.1, -18.2, 3.4, 2.9),
        (0.24,  1.0, -18.8, 3.7, 2.7),
        (0.48,  0.0, -19.0, 3.2, 2.4),
    ]
    for q0, x, y0, z, spd in specs:
        if q < q0:
            continue
        f = min(1., (q - q0) / max(.01, 1. - q0))
        y = y0 + spd * f
        bob = .24 * abs(math.sin(t * 8. + x * 2.))
        p = (x, y, z + bob)
        T.glows.append((p, (1., .95, .74), 2.4))
        fx.ember(T, (x, y + .25, z + bob), .42, '#FFF8DC', .98)
        T.beams.append(dict(o=p, d=(-x * .06, 1., -.06), a=.22, c=(1., .93, .72), i=1.4, fall=.02))

B('e01',
  ('', observatory(
      KA((-7.2, -11.4, 4.6), (-5.8, -9.8, 5.8), (-1.8, 0.2, 9.4), (-1.6, 0.8, 11.0), 20),
      dict(boy=P((-4.2, -1.8), -.15, 'amazed', z=5.4, zto=4.9, noblob=1,
                 p=BALLOON_ARMS, look=(0., 12., 18.))),
      livefx=[moonbeam(1.3, 24)],
      alone=1, **OBS)),
  ('above', observatory(
      KA((6.2, -10.4, 5.8), (4.4, -8.4, 7.8), (-2.4, -0.4, 10.0), (-2.4, -0.2, 11.0), 22),
      dict(boy=P((-4.2, -1.8), .2, 'worried', z=4.9, zto=4.5, noblob=1,
                 p=BALLOON_ARMS, look=(0., 12., 20.))),
      livefx=[moonbeam(1.4, 24)],
      alone=1, **OBS)),
  post=.42)

B('e02',
  ('', observatory(
      KA((-4.8, -10.6, 2.8), (-3.6, -8.8, 4.4), (-1.6, 1.8, 14.2), (-1.2, 3.8, 17.6), 20),
      dict(boy=P((-4.4, -1.6), .15, 'thoughtful', z=4.7, noblob=1,
                 p=BALLOON_ARMS, look=(0., 12., 20.))),
      livefx=[moonbeam(1.5, 28)],
      alone=1, **OBS)),
  ('Brass telescope', observatory(
      KA((8.8, -7.8, 5.4), (5.6, -9.4, 6.2), (-1.0, 0.8, 7.6), (-0.4, 1.0, 7.4), 22),
      dict(boy=P((-4.4, -1.6), -.25, 'curious', z=4.4, noblob=1,
                 p=BALLOON_ARMS, look=(0., 2.2, 7.6))),
      livefx=[moonbeam(1.25, 22)],
      alone=1, **OBS)),
  post=.40)

B('e03',
  ('', observatory(
      KA((-4.6, 5.6, 6.6), (-2.8, 2.8, 6.0), (0., -14.8, 4.2), (0., -15.6, 3.8), 24),
      dict(boy=P((-3.8, -1.4), -.1, 'surprised', z=3.8, noblob=1,
                 p=BALLOON_ARMS, look=(0., -14.8, 3.8))),
      livefx=[moonbeam(1.1, 18), flashlights(1, run_in=True)],
      alone=1, **OBS)),
  ('Then two', observatory(
      KA((3.2, -2.8, 4.8), (1.8, -5.6, 4.6), (0., -15.4, 4.0), (0., -16.0, 3.8), 26),
      {},
      livefx=[moonbeam(1.0, 14), _three_flashes],
      alone=1, **OBS)),
  post=.36)

B('e04',
  ('', observatory(
      KA((5.6, -3.2, 4.8), (4.6, -4.8, 5.2), (0., -11.6, 4.6), (0., -8.6, 4.6), 22),
      dict(mother=W((0., -14.6), (0., -7.2), 'worried', 'run', z=0., pant=1,
                    look=(-1.8, -2.6, 10.2)),
           boy=P((-1.8, -2.6), -.5, 'tearful', z=3.6, noblob=1, p=BALLOON_ARMS, look='mother')),
      livefx=[moonbeam(1.15, 18), flashlights(2, run_in=False)],
      **OBS)),
  ('ignores', observatory(
      KA((-9.2, -10.8, 3.4), (-7.6, -8.8, 4.2), (-2.8, -2.6, 4.6), (-2.6, -2.6, 5.8), 21),
      dict(mother=W((-4.8, -7.8), (-4.8, -3.2), 'determined', 'walk', stop=1, z=0.,
                    look=(-1.8, -2.6, 10.0)),
           boy=P((-1.8, -2.6), -PI_/2, 'tearful', z=3.1, zto=2.6, noblob=1,
                 p=BALLOON_ARMS, look='mother')),
      livefx=[moonbeam(1.2, 18)],
      **OBS)),
  post=.36)

B('e05',
  ('', observatory(
      K('mws', ('mother', 'boy'), az=8, h=-.2, move='push', lens=26, rel=0, amt=.14),
      dict(mother=P((-4.6, -2.6), PI_/2, 'loving', z=0.,
                    p=REACH_UP, look='boy'),
           boy=P((-1.8, -2.6), -PI_/2, 'tearful', z=2.55, zto=2.05, noblob=1,
                 p=REACH_DOWN, look='mother')),
      livefx=[moonbeam(1.3, 20)],
      **OBS)),
  ('fight it', observatory(
      K('ms', ('mother', 'boy'), az=-12, h=-.3, move='push', lens=32, rel=0, amt=.14),
      dict(mother=P((-4.6, -2.6), PI_/2, 'warm', z=0.,
                    p=REACH_UP, look='boy', talk='warm',
                    k=[(.4, .25, 'f:loving')]),
           boy=P((-1.8, -2.6), -PI_/2, 'tearful', z=2.05, noblob=1,
                 p=REACH_DOWN, look='mother')),
      livefx=[moonbeam(1.35, 22)],
      **OBS)),
  post=.45)

B('e06',
  ('', observatory(
      K('mws', ('mother', 'boy'), az=0, h=.2, move='push', lens=26, rel=0, amt=.14),
      dict(mother=P((-4.6, -2.6), PI_/2, 'loving', z=0., p=REACH_UP, look='boy'),
           boy=P((-1.4, -2.6), -PI_/2, 'tearful', z=2.0, zto=1.45, noblob=1,
                 p=REACH_DOWN, look='mother', k=[(.45, .3, 'f:content')])),
      livefx=[moonbeam(1.35, 22)],
      **OBS)),
  ('take her hand', observatory(
      K('ms', ('mother', 'boy'), az=0, h=.2, move='push', lens=34, rel=0, amt=.14),
      dict(mother=P((-4.2, -2.6), PI_/2, 'loving', z=0., look='boy',
                    p=dict(aR=(1.15, -1.0, 4.7), kR='open', dR=(0, -1, 0), _arms=1)),
           boy=P((-1.8, -2.6), -PI_/2, 'content', z=1.4, zto=.32, noblob=1,
                 look='mother', p=dict(aL=(-1.15, -1.0, 4.7), kL='open', dL=(0, -1, 0), _arms=1),
                 k=[(.55, .3, 'f:warm')])),
      livefx=[moonbeam(1.4, 24)],
      **OBS)),
  ('shoes touch', observatory(
      KA((-1.8, -8.4, 1.4), (-1.8, -7.4, 1.0), (-2.4, -2.6, 1.2), (-1.8, -2.6, .55), 34),
      dict(mother=P((-4.2, -2.6), PI_/2, 'loving', z=0., look='boy',
                    p=dict(aR=(1.15, -1.0, 4.7), kR='open', _arms=1)),
           boy=P((-1.8, -2.6), -PI_/2, 'content', z=.38, zto=.0,
                 look='mother', p=dict(aL=(-1.15, -1.0, 4.7), kL='open', _arms=1))),
      livefx=[moonbeam(1.35, 20)],
      **OBS)),
  post=.55)

# ================================================================ Act F: Heart & Button Gag
B('f01',
  ('', observatory(
      K('ms', ('mother', 'boy'), az=0, h=.2, move='push', lens=34, rel=0, amt=.14),
      dict(mother=P((-4.2, -2.6), PI_/2, 'loving', z=0., look='boy',
                    p=dict(aR=(1.15, -1.0, 4.7), kR='open', _arms=1)),
           boy=P((-1.8, -2.6), -PI_/2, 'warm', z=0., look='mother',
                 p=dict(aL=(-1.15, -1.0, 4.7), kL='open', _arms=1),
                 k=[(.45, .35, 'f:smile')]),
           father=P((1.8, -9.2), -.25, 'gentle', z=0., look='boy'),
           sister=P((4.2, -8.8), -.4, 'happy', z=0., look='boy')),
      livefx=[moonbeam(1.4, 26)],
      **OBS)),
  ('let yourself', observatory(
      K('ws', ('mother', 'boy'), az=0, h=.6, move='pull', lens=22, rel=0, amt=.24),
      dict(mother=P((-4.2, -2.6), PI_/2, 'loving', z=0., look='boy',
                    p=dict(aR=(1.15, -1.0, 4.7), kR='open', _arms=1)),
           boy=P((-1.8, -2.6), -PI_/2, 'happy', z=0., look='mother',
                 p=dict(aL=(-1.15, -1.0, 4.7), kL='open', _arms=1)),
           father=P((1.8, -9.2), -.25, 'warm', z=0., look='boy'),
           sister=P((4.2, -8.8), -.4, 'smile', z=0., look='boy')),
      livefx=[moonbeam(1.5, 30)],
      **OBS)),
  post=.65)

B('f02',
  ('', den(
      KA((-7.4, -8.2, 4.6), (-5.8, -6.6, 4.8), (2.2, 4.2, 5.2), (2.6, 4.6, 5.4), 24),
      dict(boy=P((1.6, 2.2), -.3, 'content', z=0.,
                 hold=[('phone1', 'R', 'main', (0, 0, 180), 1.0)],
                 look=(1.6, 0., 4.6))),
      livefx=FAN_FX + [put('pillow_f', (5.4, 6.8), 2.85, (0, 0, 10), 1.05)],
      alone=1, **DNEXT)),
  ('little sister', den(
      KA((-7.8, -8.8, 5.0), (-6.8, -7.4, 6.8), (1.0, 3.6, 6.8), (1.4, 4.2, 9.6), 20),
      dict(boy=P((-1.6, 2.0), -.2, 'shocked', z=0., look=(3.2, 5.2, 11.2),
                 p=dict(aL=(-1.3, -.8, 6.0), aR=(1.3, -.8, 6.0), kL='open', kR='open', _arms=1)),
           sister=P((3.2, 5.2), -.1, 'shocked', z=5.8, zto=6.55, noblob=1,
                    p=FLOAT_ARMS, look=(3.2, 5.2, 12.2), k=[(.38, .12, 'f:laughing')])),
      livefx=FAN_BUMP,
      **DNEXT)),
  post=.75)

START = 0; END = T[0]; KEY = set(); HITS = []
if __name__ == '__main__':
    print(len(SHOTS), 'shots', round(END, 1), 's')
