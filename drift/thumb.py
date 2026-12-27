"""Thumbnail generator for 'What If Gravity Forgot Only You?' (drift).
Usage: python drift/thumb.py drift/thumb.jpg [1|2]   (FILM=drift)"""
import os, sys
sys.path[:0] = [
    os.path.dirname(os.path.abspath(__file__)),
    os.path.dirname(os.path.abspath(__file__)) + '/../studio',
]
from people_here import *
from ep import *
import fast, post
from PIL import Image as PI, ImageDraw, ImageFont, ImageFilter, ImageEnhance

n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
W_, H_ = 1920, 1080
out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)) + '/thumb.jpg'

if n == 1:
    # Hero shot: floating straight up into the glowing cinema projector beam above a cheering crowd!
    st, mood = 'cinema', 'night'
    cam = ((9.4, 9.2, 5.2), (1.8, 0.2, 8.8), 22.0)
    cast = {
        **cin_crowd(9, 'cheer', (1.5, 0., 10.)),
        **cin_family(
            bf='amazed', mf='surprised', ff='laughing', sf='cheering',
            bkw=dict(at=(2.4, 0.4), z=5.1, seat=None, noblob=1, p=FLOAT_ARMS, look=(0., 19., 9.5)),
            mkw=dict(look='boy'), fkw=dict(look='boy', g='up'), skw=dict(look='boy', g='up'),
        ),
    }
    fx_ = [cinema_beam(2.3, .38), popcorn_float((2.4, 0.6, 4.4), 22, 4.2, .9, 17)]
else:
    # Alt thumbnail: boy bumping straight into the spinning bedroom ceiling fan!
    st, mood = 'den', 'day'
    cam = ((-5.8, -5.2, 6.2), (3.2, 5.2, 10.6), 24.0)
    cast = {
        'boy': P((3.2, 5.2), -.2, 'shocked', z=3.45, noblob=1, noblink=1, p=FLOAT_ARMS, look=(-2, -4, 7)),
    }
    fx_ = [ceiling_fan(FAN_AT, 210., bump_q=.0), put('pillow_f', (5.0, 5.8), 2.85, (10, -8, 18), 1.05)]

s = dict(
    set=st, mood=mood, cam=('abs',), lib=1, life=1, cast=cast,
    line=None, i=0, t0=0., t1=2., su='th', livefx=fx_, dof=.22,
    clock=(19, 30) if st == 'cinema' else (7, 0),
)
E = Ep([s], {}, '')
E.C = {0: dict(p=[cam[0]] * 3, t=[cam[1]] * 2, l=[cam[2]] * 2, fs=8., roll=0)}
Stage.qs = lambda T, s: [.5]
T = Stage(E, st)
q = f'/tmp/drift_th_{os.getpid()}.png'
T.plate(s, q, res=(W_ * 11 // 10, H_ * 11 // 10), spp=int(os.environ.get('SPP', '12')), q=.5)
PI.open(q).convert('RGB').save(q[:-3] + 'jpg', quality=95)
R = fast.Fast(T, W_, H_)
R.shot(s, [q[:-3] + 'jpg'])
im = PI.fromarray(R.frame(s, 1.3))
im = ImageEnhance.Color(im).enhance(1.30)
im = ImageEnhance.Contrast(im).enhance(1.08)
im = ImageEnhance.Brightness(im).enhance(1.08)
im.save(out + '.raw.png')

def title_badge(im, lines, sizes, cols, pos=(70, 56)):
    S_ = 2
    L = PI.new('RGBA', (W_ * S_, H_ * S_), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    ink = (20, 14, 48)
    fnt_path = os.path.dirname(os.path.abspath(__file__)) + '/../engine/fonts/kalam-latin-700.ttf'
    x, y = pos[0] * S_, pos[1] * S_
    for tx, z, c in zip(lines, sizes, cols):
        f = ImageFont.truetype(fnt_path, z * S_)
        d.text((x + 10, y + 12), tx, font=f, fill=ink, stroke_width=22, stroke_fill=ink)
        d.text((x, y), tx, font=f, fill=c, stroke_width=18, stroke_fill=ink)
        y += int(z * S_ * 1.02)
    return PI.alpha_composite(im.convert('RGBA'), L.resize((W_, H_), PI.LANCZOS))

if n == 1:
    im = title_badge(im, ['GRAVITY FORGOT', 'ONLY YOU!'], [98, 128], [(255, 255, 255), (255, 214, 40)], pos=(68, 48))
else:
    im = title_badge(im, ['UP TO THE', 'CEILING!'], [96, 126], [(255, 255, 255), (255, 214, 40)], pos=(68, 48))

v = PI.new('L', (W_ // 8, H_ // 8), 0)
ImageDraw.Draw(v).ellipse((-30, -20, W_ // 8 + 30, H_ // 8 + 20), fill=255)
v = v.filter(ImageFilter.GaussianBlur(22)).resize((W_, H_))
im = PI.composite(im.convert('RGB'), ImageEnhance.Brightness(im.convert('RGB')).enhance(.68), v)
im.resize((1280, 720), PI.LANCZOS).save(out, quality=94)
print('Wrote', out)
