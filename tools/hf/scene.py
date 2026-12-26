"""Backgrounds, props, text and effects for Historically Feral videos."""
import math, random
import cairo
from draw import (hexc, mix, cel, flat, line, curve, ellipse_path, poly_path, blob, INK, col,
                  spec, draw_held)
from rig import P, jag, shade, lite, dark, fold
import rig as R

def cel(ctx, path, base, shade=None, light=(14, -10), lw=None, ink=True):
    R._cel(ctx, path, col(base), shade=shade or R.shade(base), light=light, lw=lw or 5, ink=ink)

import os
WIDE = bool(os.environ.get('HF_WIDE'))   # widescreen: same drawing height, wider world, seen through a 16:9 window (long.py)
W, H = (2400, 1920) if WIDE else (1080, 1920)
gx = lambda x: W / 2 + (x - .5) * 1080 * (1.3 if WIDE else 1)
SKY = {'day': ('#8bc8e4', '#a9d9ea', '#c9e8f0'), 'sunset': ('#e4886c', '#f0a478', '#f7c896'), 'night': ('#25224a', '#2f2c5c', '#433c70'),
       'dusk': ('#5d4a7c', '#a0607c', '#e08a70'), 'storm': ('#474f62', '#5b6478', '#78818f'), 'snow': ('#a9c4d8', '#c4d8e6', '#e0ecf4'),
       'red': ('#7a2a34', '#a83c3c', '#d9604a'), 'gold': ('#f1b53a', '#f5c456', '#f9cd69')}

def grad(ctx, top, bot, y0=0, y1=H, mid=None):
    """Flat bands of color, like cel painted skies."""
    m = mid or mix(col(top), col(bot), .5)
    for c, a, b in ((top, y0 - H, y0 + (y1 - y0) * .46), (m, y0 + (y1 - y0) * .46, y0 + (y1 - y0) * .76), (bot, y0 + (y1 - y0) * .76, y1 + H)):
        ctx.set_source_rgb(*col(c)); ctx.rectangle(-W, a, W * 3, b - a + 1); ctx.fill()

def sunburst(ctx, c1='#f9cd69', c2='#f1b53a', cx=W / 2, cy=H * 0.62, n=24, rot=0.0):
    ctx.set_source_rgb(*col(c1)); ctx.rectangle(-W, -H, W * 3, H * 3); ctx.fill()
    ctx.set_source_rgb(*col(c2))
    for i in range(n):
        a0 = rot + 2 * math.pi * i / n; a1 = a0 + math.pi / n
        ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a0) * 3000, cy + math.sin(a0) * 3000)
        ctx.line_to(cx + math.cos(a1) * 3000, cy + math.sin(a1) * 3000); ctx.close_path(); ctx.fill()

def cloud(ctx, x, y, s, tint='#ffffff'):
    L = ((-150, 0, 34), (-96, -26, 48), (-20, -46, 62), (62, -30, 52), (130, -4, 36))
    for dy, c in ((14, shade(tint, .2)), (0, tint)):
        ctx.set_source_rgb(*col(c))
        ctx.save(); ctx.translate(x, y + dy * s); ctx.scale(s, s)
        for a, b, r in L: ctx.new_sub_path(); ctx.save(); ctx.translate(a, b); ctx.scale(1.35, .82); ctx.arc(0, 0, r, 0, 7); ctx.restore(); ctx.fill()
        ctx.rectangle(-170, -18, 330, 36); ctx.fill(); ctx.restore()

def clouds(ctx, t, seed=1, tint='#ffffff', n=4, y0=150, y1=760):
    rnd = random.Random(seed)
    for i in range(n):
        s = rnd.uniform(.7, 1.25); x = (i * (W + 500) / n + rnd.uniform(-90, 90) + t * (9 + i * 3)) % (W + 500) - 250
        cloud(ctx, x, y0 + (y1 - y0) * ((i * .37 + rnd.uniform(0, .25)) % 1), s, tint)

def stars(ctx, seed=3, n=60, t=0.0):
    rnd = random.Random(seed)
    for i in range(n):
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H * .55), rnd.uniform(2, 5)
        ctx.set_source_rgba(1, 1, .88, .55 + .4 * math.sin(t * 2 + i)); ctx.arc(x, y, r, 0, 7); ctx.fill()
        if i % 11 == 0: line(ctx, [(x - 12, y), (x + 12, y)], lw=3, c='#fff8dc'); line(ctx, [(x, y - 12), (x, y + 12)], lw=3, c='#fff8dc')

def moody(mood):
    """Tint for scenery so everything sits in the same light."""
    k = {'night': ('#1e1a44', .56), 'storm': ('#3a4058', .40), 'dusk': ('#4a2c58', .34), 'sunset': ('#a84848', .16), 'red': ('#4a1424', .45), 'snow': ('#c4d4e4', .22)}.get(mood)
    return (lambda c: mix(col(c), col(k[0]), k[1])) if k else (lambda c: col(c))

def ground(ctx, kind, y, mood='day', t=0.0):
    d = moody(mood); R_ = lambda y0, c: (ctx.set_source_rgb(*col(c)), ctx.rectangle(-W, y0, W * 3, H * 2), ctx.fill())
    base = {'grass': '#a6bf7c', 'sand': '#ecd49c', 'snow': '#f3f6fa', 'street': '#c6baac', 'floor': '#9a7350', 'mud': '#86684c', 'ice': '#dcecf4', 'sea': '#4e96b8', 'stage': '#7a4a34', 'cloudsea': '#f7d4a8', 'soil': '#8a6444'}[kind]
    c = d(base); R_(y, c)
    rnd = random.Random(7)
    if kind == 'cloudsea':
        for i in range(34): yy = y - 30 + (i / 34) ** 1.1 * (H - y + 160); cloud(ctx, (rnd.uniform(-100, W + 100) + t * (6 + i)) % (W + 500) - 250, yy, 1.0 + i / 16, mix(col('#fff2dc'), col('#f0a888'), rnd.uniform(0, .5)))
        return
    if kind == 'soil':
        for i, k in enumerate(('#7fa85c', '#a87a50', '#94683f', '#b08a5e', '#7a5638')):
            yy = y + (0, 34, 220, 400, 580)[i]; flat(ctx, P(('M', -W, yy), ('C', 200, yy - 26 * (i > 1), 700, yy + 34 * (i > 1), 2 * W, yy), ('L', 2 * W, 2 * H), ('L', -W, 2 * H), ('Z',)), k, lw=6)
            for q in range(16): x_, y_ = rnd.uniform(0, W), yy + rnd.uniform(40, 160); (flat(ctx, ellipse_path(x_, y_, 15, 9), lite(k, .2), lw=4) if q % 3 else flat(ctx, P(('M', x_, y_ - 16), ('Q', x_ + 14, y_ + 8, x_, y_ + 12), ('Q', x_ - 14, y_ + 8, x_, y_ - 16), ('Z',)), '#8cc8e4', lw=4)) if i else None
        return
    if kind == 'sea':
        for i, k in enumerate(('#58a2c2', '#4a8fb2', '#3f82a6')): R_(y + i * 190 + 30, d(k))
        for i in range(26):
            yy = y + 24 + (i / 26) ** 1.3 * (H - y); x = (rnd.uniform(-60, W) + t * (14 + i)) % (W + 200) - 100; w = 34 + i * 3
            for q in (0, 1): curve(ctx, (x + q * w, yy), (x + q * w + w * .3, yy - 14), (x + q * w + w * .7, yy - 14), (x + q * w + w, yy), lw=5, c=d('#b4dce8'))
        return
    line(ctx, [(-W, y), (2 * W, y)], lw=6)
    if kind in ('street', 'floor', 'stage'):
        ln = shade(c, .42)
        for k in range(-9, 10): line(ctx, [(W / 2 + k * 120, y + 4), (W / 2 + k * 420, H + 400)], lw=5, c=ln)
        if kind != 'street':
            for i in range(30): 
                yy = y + (i / 30) ** 1.6 * (H - y) + 20; x = rnd.uniform(0, W); 
        else:
            R0 = lambda yy, h, k: (ctx.set_source_rgb(*col(k)), ctx.rectangle(-W, yy, 3 * W, h), ctx.fill())
            R0(y + 3, 26, shade(c, .2)); line(ctx, [(-W, y + 30), (2 * W, y + 30)], lw=5)
    elif kind == 'grass':
        R_(y + 230, d('#97b36c'))
        for i in range(34):
            yy = y + 40 + (i / 34) ** 1.2 * (H - y); x = rnd.uniform(0, W); s = .7 + i / 34
            for dx in (-10, 0, 10): line(ctx, [(x + dx * s, yy), (x + dx * 1.7 * s, yy - 22 * s)], lw=5, c=d('#728f4e'))
    elif kind in ('sand', 'mud', 'snow', 'ice'):
        k2 = shade(c, .18); 
        flat(ctx, P(('M', -W, y + 260), ('C', 200, y + 180, 500, y + 330, W + 300, y + 210), ('L', 2 * W, H * 2), ('L', -W, H * 2), ('Z',)), mix(col(c), col(k2), .5), ink=False)
        for i in range(20):
            yy = y + 40 + (i / 20) ** 1.2 * (H - y); x = rnd.uniform(0, W); w = rnd.uniform(30, 90)
            if kind == 'ice': line(ctx, [(x, yy), (x + w, yy + 24), (x + w * .8, yy + 60), (x + w * 1.7, yy + 90)], lw=4, c=d('#9cc4d8'))
            else: curve(ctx, (x, yy), (x + w * .3, yy - 9), (x + w * .7, yy - 9), (x + w, yy), lw=5, c=shade(c, .32))

def mountains(ctx, y, c='#7e9a7a', snowcap=False, seed=2, big=1.0, volcano=False, smoke=0.0, t=0.0):
    if volcano:
        cx = W / 2
        if smoke > 0:
            for k in range(15):
                r = 84 + k * 17; sx = math.sin(k * 1.9) * (30 + k * 11) + math.sin(t * .8 + k) * 8
                flat(ctx, ellipse_path(cx + sx, y - 640 * big - k * 48, r, r * .84), lite('#4c4256', .03 * (k % 4)), lw=6)
        cel(ctx, P(('M', -260, y), ('C', 60, y - 90, 240, y - 480 * big, cx - 120, y - 640 * big), ('Q', cx - 60, y - 610 * big, cx, y - 612 * big), ('Q', cx + 60, y - 610 * big, cx + 110, y - 645 * big), ('C', 820, y - 480 * big, 1040, y - 90, W + 280, y), ('Z',)), c, light=(40, 0), lw=6)
        if smoke > 0:
            for k in range(9):
                a = -math.pi / 2 + (k - 4) * .16; r = ((t * 1.1 + k * .37) % 1) * 420
                flat(ctx, ellipse_path(cx + math.cos(a) * r, y - 650 * big + math.sin(a) * r + r * r / 900, 18, 18), ('#f8a03c', '#f26a2c', '#fbd05a')[k % 3], lw=5)
            cel(ctx, P(('M', cx - 100, y - 636 * big), ('Q', cx, y - 600 * big, cx + 100, y - 636 * big), ('L', cx + 60, y - 470 * big), ('L', cx + 30, y - 540 * big), ('L', cx - 6, y - 380 * big), ('L', cx - 40, y - 530 * big), ('L', cx - 66, y - 480 * big), ('Z',)), '#f26a2c', lw=5)
        return
    rnd = random.Random(seed)
    for row, (k, sc, off) in enumerate(((lite(c, .28), 1.0, 0), (c, .72, 130))):
        for i in range(-1, 5):
            cx = i * 300 + off + rnd.uniform(-40, 40); h = rnd.uniform(430, 600) * big * sc; w = 290
            m = P(('M', cx - w, y), ('L', cx - w * .42, y - h * .62), ('L', cx - w * .3, y - h * .58), ('L', cx, y - h), ('L', cx + w * .36, y - h * .56), ('L', cx + w * .5, y - h * .60), ('L', cx + w, y), ('Z',))
            cel(ctx, m, k, light=(60, 0), lw=5)
            if snowcap: flat(ctx, P(('M', cx, y - h), ('L', cx + w * .24, y - h * .72), ('L', cx + w * .12, y - h * .76), ('L', cx + w * .04, y - h * .64), ('L', cx - w * .06, y - h * .76), ('L', cx - w * .16, y - h * .70), ('L', cx - w * .15, y - h * .78), ('Z',)), '#fbfdff', lw=5)

def hills(ctx, y, c='#9cc98a', seed=1):
    cel(ctx, P(('M', -300, y + 60), ('C', -60, y - 250, 260, y - 260, 520, y - 60), ('C', 760, y - 330, 1040, y - 260, 1400, y + 60), ('Z',)), lite(c, .16), light=(30, 12), lw=5)
    cel(ctx, P(('M', -300, y + 60), ('C', 100, y - 60, 300, y - 130, 620, y - 40), ('C', 900, y + 20, 1000, y - 110, 1400, y + 60), ('Z',)), c, light=(30, 12), lw=5)

def buildings(ctx, y, style='euro', seed=4, mood='day', n=6):
    rnd = random.Random(seed); d = moody(mood); lit = mood in ('night', 'storm', 'dusk'); x = -70; i = 0
    pal = {'roman': ('#ead2a8', '#dcae7c', '#f0dfc2', '#cf9464'), 'asia': ('#e4cda2', '#c98f62', '#efe0c0', '#b87a5a'), 'modern': ('#a84c42', '#c08254', '#96504c', '#b8604a', '#8a98a8'), 'euro': ('#b85c48', '#c98a58', '#d8b888', '#a86a58', '#c4a07c')}[style]
    while x < W + 60:
        w = rnd.uniform(200, 290); h = {'roman': rnd.uniform(300, 520), 'asia': rnd.uniform(230, 380), 'modern': rnd.uniform(480, 860), 'euro': rnd.uniform(420, 680)}[style]
        c = d(pal[(i + seed) % len(pal)]); i += 1; roof = d({'roman': '#b4553c', 'asia': '#4a5470', 'euro': '#7a3c38', 'modern': '#6e3430'}[style])
        cel(ctx, P(('M', x, y), ('L', x, y - h), ('L', x + w, y - h), ('L', x + w, y), ('Z',)), c, light=(24, 0), lw=6)
        if style == 'euro':
            if rnd.random() < .7: cel(ctx, P(('M', x + w * .7, y - h - 60), ('L', x + w * .7, y - h - 190), ('L', x + w * .85, y - h - 190), ('L', x + w * .85, y - h - 30), ('Z',)), c, light=(10, 0))
            cel(ctx, P(('M', x - 16, y - h), ('L', x + w * .5, y - h - 150), ('L', x + w + 16, y - h), ('Z',)), roof, light=(30, 6), lw=6)
        elif style == 'roman':
            cel(ctx, P(('M', x - 20, y - h + 6), ('L', x + 24, y - h - 62), ('L', x + w - 24, y - h - 62), ('L', x + w + 20, y - h + 6), ('Z',)), roof, light=(8, -14), lw=6)
            for k in range(1, 7): line(ctx, [(x + w * k / 7, y - h - 58), (x + w * k / 7, y - h + 2)], lw=4, c=fold(roof))
        elif style == 'asia':
            cel(ctx, P(('M', x - 58, y - h - 6), ('Q', x + 10, y - h - 30, x + 40, y - h - 110), ('L', x + w - 40, y - h - 110), ('Q', x + w - 10, y - h - 30, x + w + 58, y - h - 6), ('Q', x + w / 2, y - h + 26, x - 58, y - h - 6), ('Z',)), roof, light=(8, -16), lw=6)
            for k in range(1, 8): line(ctx, [(x + 34 + (w - 68) * k / 8, y - h - 104), (x + w * k / 8, y - h + 4)], lw=4, c=fold(roof))
        else: cel(ctx, P(('M', x - 12, y - h), ('L', x - 12, y - h - 34), ('L', x + w + 12, y - h - 34), ('L', x + w + 12, y - h), ('Z',)), roof, light=(10, -8), lw=6)
        cols = 3 if w > 240 else 2; ww = 46; gap = (w - cols * ww) / (cols + 1); top = y - h + 50; arch = style == 'roman'
        r = 0
        while top + r * 122 < y - 250 + (90 if style in ('asia',) else 0):
            for q in range(cols):
                wx, wy = x + gap + q * (ww + gap), top + r * 122
                wc = ('#f6cf62' if rnd.random() < .45 else '#3a3866') if lit else d('#bfdde2')
                pth = P(('M', wx, wy + 72), ('L', wx, wy + 20), ('Q', wx, wy, wx + ww / 2, wy), ('Q', wx + ww, wy, wx + ww, wy + 20), ('L', wx + ww, wy + 72), ('Z',)) if arch else P(('M', wx, wy), ('L', wx + ww, wy), ('L', wx + ww, wy + 72), ('L', wx, wy + 72), ('Z',))
                cel(ctx, pth, wc, light=(6, 6), lw=4.5)
                if not arch: line(ctx, [(wx, wy + 36), (wx + ww, wy + 36)], lw=4)
            r += 1
        # shop front
        if style in ('euro', 'modern'):
            ac = rnd.choice(('#d84a48', '#4a78b8', '#8a5aa0', '#4a9a6a'))
            aw = w - 40; cel(ctx, P(('M', x + 30, y), ('L', x + 30, y - 104), ('L', x + w - 30, y - 104), ('L', x + w - 30, y), ('Z',)), '#f6cf62' if lit else d('#8a6a5c'), light=(8, 8))
            pth = P(('M', x + 26, y - 168), ('L', x + w - 26, y - 168), ('L', x + w - 10, y - 98), ('L', x + 10, y - 98), ('Z',)); ctx.save(); pth(ctx); ctx.clip()
            for k in range(8): flat(ctx, poly_path([(x + 26 + (w - 52) * k / 8, y - 170), (x + 26 + (w - 52) * (k + 1) / 8, y - 170), (x + 10 + (w - 20) * (k + 1) / 8, y - 96), (x + 10 + (w - 20) * k / 8, y - 96)]), d(ac) if k % 2 else d('#f6ecdc'), ink=False)
            ctx.restore(); pth(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        else: cel(ctx, P(('M', x + w * .38, y), ('L', x + w * .38, y - 130), ('Q', x + w * .5, y - 170, x + w * .62, y - 130), ('L', x + w * .62, y), ('Z',)), d('#6a4030'), light=(8, 0))
        x += w - 3
    if style in ('euro', 'modern'):
        lx = 900; line(ctx, [(lx, y + 60), (lx, y - 470)], lw=22); line(ctx, [(lx, y + 60), (lx, y - 470)], lw=11, c='#4a5a62')
        if lit: ctx.set_source_rgba(1, .85, .4, .25); ctx.arc(lx, y - 500, 130, 0, 7); ctx.fill()
        cel(ctx, ellipse_path(lx, y - 500, 46, 50), '#fbe08a' if lit else '#f6ede0', lw=7)

def trees(ctx, y, kind='round', seed=5, n=5, mood='day'):
    rnd = random.Random(seed); d = moody(mood)
    items = sorted([(rnd.uniform(-.1, .5) if i % 2 else 0, i) for i in range(n)])
    for z, i in items:
        x = (i + .5) * W / n + rnd.uniform(-60, 60); s = 1.05 + rnd.uniform(-.1, .35)
        if kind == 'pine':
            cel(ctx, P(('M', x - 16 * s, y), ('L', x - 12 * s, y - 80 * s), ('L', x + 12 * s, y - 80 * s), ('L', x + 16 * s, y), ('Z',)), d('#6e4a36'))
            for k in range(3):
                w = (130 - k * 32) * s; yy = y - (60 + k * 110) * s
                cel(ctx, P(('M', x - w, yy), *jag([(x - w, yy), (x - w * .5, yy - 24 * s), (x - w * .3, yy + 14 * s), (x, yy - 18 * s), (x + w * .3, yy + 14 * s), (x + w * .5, yy - 24 * s), (x + w, yy)], 4), ('Q', x + w * .3, yy - 90 * s, x, yy - 190 * s), ('Q', x - w * .3, yy - 90 * s, x - w, yy), ('Z',)), d('#4f7a58'), light=(16, 0), lw=6)
        elif kind in ('palm', 'jungle'):
            h = (430 if kind == 'palm' else 520) * s * .9; bx = x + 40 * s * (1 if i % 2 else -1)
            for w, c in ((44 * s, INK), (31 * s, d('#8a6242'))):
                ctx.move_to(x, y + 10); ctx.curve_to(x, y - h * .4, bx, y - h * .7, bx, y - h); ctx.set_source_rgb(*col(c)); ctx.set_line_width(w); ctx.stroke()
            for a in (-2.9, -2.35, -1.8, -1.3, -.75, -.2):
                L = 210 * s; ex, ey = bx + math.cos(a) * L, y - h + math.sin(a) * L * .55 + 80 * s; mx, my = bx + math.cos(a) * L * .55, y - h + math.sin(a) * L * .62 - 30 * s
                pts = [(ex, ey)]
                cel(ctx, P(('M', bx, y - h), ('Q', mx, my - 34 * s, ex, ey), ('Q', mx, my + 44 * s, bx, y - h + 10), ('Z',)), d('#5f8f4a' if kind == 'palm' else '#4c7c48'), light=(6, -12), lw=6)
                curve(ctx, (bx, y - h), (mx, my), (mx, my), ((mx + ex) / 2, (my + ey) / 2), lw=4, c=d('#38583a'))
        else:
            cel(ctx, P(('M', x - 20 * s, y), ('L', x - 14 * s, y - 170 * s), ('L', x + 14 * s, y - 170 * s), ('L', x + 20 * s, y), ('Z',)), d('#7a5440'))
            cel(ctx, P(('M', x - 130 * s, y - 170 * s), ('C', x - 190 * s, y - 250 * s, x - 120 * s, y - 330 * s, x - 70 * s, y - 330 * s), ('C', x - 40 * s, y - 410 * s, x + 70 * s, y - 400 * s, x + 84 * s, y - 330 * s), ('C', x + 170 * s, y - 320 * s, x + 170 * s, y - 210 * s, x + 120 * s, y - 170 * s), ('C', x + 60 * s, y - 130 * s, x - 70 * s, y - 130 * s, x - 130 * s, y - 170 * s), ('Z',)), d('#76a05c'), light=(20, -18), lw=6)
            curve(ctx, (x - 60 * s, y - 250 * s), (x - 30 * s, y - 280 * s), (x, y - 280 * s), (x + 20 * s, y - 260 * s), lw=5, c=d('#52744a'))
    if kind == 'jungle':
        for k in range(12):
            x = k * 100 - 20; cel(ctx, P(('M', x - 90, y + 50), *jag([(x - 90, y + 50), (x - 80, y - 70), (x - 40, y - 10), (x - 10, y - 120), (x + 20, y - 10), (x + 70, y - 80), (x + 90, y + 50)], 9), ('Z',)), d(('#4c7c48', '#5f8f4a', '#3f6a44')[k % 3]), light=(12, -8), lw=6)

def interior(ctx, wall='#c9a27a', floor='floor', mood='day', features=(), t=0.0):
    fy = H * .62; w = col(wall)
    ctx.set_source_rgb(*w); ctx.rectangle(-W, -H, W * 3, H * 3); ctx.fill()
    if 'stone' in features:
        for r in range(13):
            for q in range(-1, 6):
                x = q * 230 + (115 if r % 2 else 0); y = r * 98 - 30
                cel(ctx, P(('M', x + 6, y + 6), ('L', x + 222, y + 6), ('L', x + 222, y + 92), ('L', x + 6, y + 92), ('Z',)), mix(w, (0, 0, 0), .04 * ((r * 3 + q * 5) % 4)), light=(8, -8), lw=4.5)
    elif 'cabin' in features:
        cel(ctx, P(('M', -W, -40), ('L', 2 * W, -40), ('L', 2 * W, 250), ('Q', W / 2, 300, -W, 250), ('Z',)), lite(wall, .3), light=(0, -14), lw=7)
        for x in range(-40, W + 200, 270):
            cel(ctx, P(('M', x, 520), ('C', x, 440, x + 170, 440, x + 170, 520), ('L', x + 170, 690), ('C', x + 170, 770, x, 770, x, 690), ('Z',)), lite(wall, .4), light=(8, -8), lw=7)
            pp = P(('M', x + 26, 530), ('C', x + 26, 474, x + 144, 474, x + 144, 530), ('L', x + 144, 680), ('C', x + 144, 736, x + 26, 736, x + 26, 680), ('Z',)); flat(ctx, pp, '#a9c4d8', lw=6)
            ctx.save(); pp(ctx); ctx.clip(); cloud(ctx, x + 90, 680, .5); ctx.restore()
        for x in range(-120, W + 200, 330): cel(ctx, P(('M', x, fy + 40), ('L', x + 10, fy - 230), ('C', x + 16, fy - 330, x + 214, fy - 330, x + 220, fy - 230), ('L', x + 230, fy + 40), ('Z',)), '#c87a3a', light=(14, -14), lw=8); cel(ctx, P(('M', x + 36, fy - 200), ('L', x + 36, fy - 296), ('Q', x + 115, fy - 326, x + 194, fy - 296), ('L', x + 194, fy - 200), ('Z',)), '#f0e6d4', lw=6)
    elif 'curtain' in features and 'window' not in features or 'stage' in features:
        for k in range(14): cel(ctx, P(('M', k * 84 - 20, -40), ('C', k * 84 + 10, 400, k * 84 - 40, 800, k * 84 - 10, fy + 6), ('L', k * 84 + 74, fy + 6), ('C', k * 84 + 50, 800, k * 84 + 90, 400, k * 84 + 64, -40), ('Z',)), '#a8323c', light=(26, 0), lw=5)
    else:
        for k in range(9): ctx.set_source_rgb(*mix(w, (1, 1, 1), .07)); ctx.rectangle(k * 130 + 10, -40, 56, fy); ctx.fill()
        cel(ctx, P(('M', -50, fy - 190), ('L', W + 50, fy - 190), ('L', W + 50, fy), ('L', -50, fy), ('Z',)), shade(wall, .22), light=(0, -14), lw=6)
        for k in range(7): cel(ctx, P(('M', k * 160 + 16, fy - 150), ('L', k * 160 + 140, fy - 150), ('L', k * 160 + 140, fy - 36), ('L', k * 160 + 16, fy - 36), ('Z',)), shade(wall, .16), light=(7, -7), lw=4)
    for f in features:
        if f == 'window':
            x0, y0, x1, y1 = 600, 330, 900, 780
            cel(ctx, poly_path([(x0 - 26, y0 - 26), (x1 + 26, y0 - 26), (x1 + 26, y1 + 26), (x0 - 26, y1 + 26)]), '#e8d8be', light=(6, -6), lw=6)
            pp = poly_path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); ctx.save(); pp(ctx); ctx.clip()
            sk = SKY['night' if mood == 'night' else 'day']; grad(ctx, sk[0], sk[2], y0, y1, sk[1])
            if mood == 'night': stars(ctx, 8, 90); flat(ctx, ellipse_path(820, 440, 40, 40), '#f6efd4', ink=False)
            else: cloud(ctx, 700, 520, .7); cloud(ctx, 860, 660, .5)
            ctx.restore(); pp(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            for w_ in (14, 5): line(ctx, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], lw=w_, c=INK if w_ == 14 else '#e8d8be'); line(ctx, [(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], lw=w_, c=INK if w_ == 14 else '#e8d8be')
            cel(ctx, poly_path([(x0 - 50, y1 + 26), (x1 + 50, y1 + 26), (x1 + 50, y1 + 58), (x0 - 50, y1 + 58)]), '#e8d8be', light=(0, -8), lw=6)
        elif f == 'curtain' and 'window' in features:
            for x0, k in ((540, 1), (960, -1)):
                cel(ctx, P(('M', x0 - 60 * k, 270), ('L', x0 + 110 * k, 270), ('C', x0 + 90 * k, 500, x0 + 40 * k, 640, x0 - 10 * k, 700), ('C', x0 + 20 * k, 780, x0 + 20 * k, 840, x0 + 24 * k, 900), ('L', x0 - 66 * k, 900), ('Z',)), '#b04450', light=(14 * k, -6), lw=6); curve(ctx, (x0 + 20 * k, 280), (x0 + 24 * k, 460), (x0, 600), (x0 - 26 * k, 690), lw=5, c=fold('#b04450'))
            cel(ctx, poly_path([(440, 246), (1060, 246), (1060, 276), (440, 276)]), '#c8963c', lw=6)
        elif f == 'shelf':
            for x0 in (30, 560):
                cel(ctx, poly_path([(x0, 170), (x0 + 490, 170), (x0 + 490, fy), (x0, fy)]), '#7a4e38', light=(10, 0), lw=7); rnd = random.Random(x0)
                for r in range(5):
                    y = 200 + r * 198; flat(ctx, poly_path([(x0 + 24, y), (x0 + 466, y), (x0 + 466, y + 170), (x0 + 24, y + 170)]), '#4a2e28', lw=5); x = x0 + 30
                    while x < x0 + 430:
                        bw = rnd.choice((26, 32, 38)); bh = rnd.uniform(110, 150); cel(ctx, poly_path([(x, y + 170), (x, y + 170 - bh), (x + bw, y + 170 - bh), (x + bw, y + 170)]), rnd.choice(('#b8404a', '#4a6a9a', '#4a8a6a', '#d8a440', '#7a4a7a', '#e0d0b0')), light=(6, 0), lw=4)
                        line(ctx, [(x + 5, y + 190 - bh), (x + bw - 5, y + 190 - bh)], lw=4, c='#f0dca0'); x += bw + 2
        elif f == 'columns':
            for x in (90, 990):
                cel(ctx, poly_path([(x - 66, 130), (x + 66, 130), (x + 60, fy), (x - 60, fy)]), '#f0e6d4', light=(22, 0), lw=7)
                for k in (-28, 4, 34): line(ctx, [(x + k, 190), (x + k, fy - 60)], lw=5, c='#c4b0a8')
                for a, b in ((60, 140), (fy - 60, fy + 4)): cel(ctx, poly_path([(x - 92, a), (x + 92, a), (x + 84, b), (x - 84, b)]), '#f0e6d4', light=(14, -10), lw=7)
        elif f == 'fireplace':
            cel(ctx, poly_path([(610, 620), (1060, 620), (1040, fy), (630, fy)]), '#a87860', light=(12, -10), lw=7); cel(ctx, poly_path([(570, 560), (1100, 560), (1090, 626), (580, 626)]), '#8a5a44', light=(6, -10), lw=7)
            flat(ctx, P(('M', 700, fy), ('L', 700, 850), ('Q', 835, 740, 970, 850), ('L', 970, fy), ('Z',)), '#2a1c22', lw=7)
            for q, k, c in ((0, 1, '#f0752c'), (0, .62, '#f8c048')):
                h = (230 + math.sin(t * 9) * 18) * k; flat(ctx, P(('M', 835 - 104 * k, fy - 24), ('Q', 835 - 120 * k, fy - h * .5, 835 - 50 * k, fy - h * .8), ('Q', 835 - 46 * k, fy - h * .5, 835 - 10 * k, fy - h), ('Q', 835 + 30 * k, fy - h * .5, 835 + 66 * k, fy - h * .76), ('Q', 835 + 120 * k, fy - h * .4, 835 + 100 * k, fy - 24), ('Z',)), c, lw=5 if k == 1 else 3)
            for a in (-1, 1): line(ctx, [(740 + 20, fy - 14 + a * 10), (920, fy - 14 - a * 10)], lw=32); line(ctx, [(760, fy - 14 + a * 10), (920, fy - 14 - a * 10)], lw=20, c='#7a4e38')
        elif f == 'onair':
            ctx.set_source_rgba(1, .3, .25, .25); ctx.arc(540, 540, 260, 0, 7); ctx.fill()
            cel(ctx, poly_path([(340, 470), (740, 470), (740, 610), (340, 610)]), '#d8323c', light=(6, -8), lw=8); text(ctx, 'ON AIR', 540, 574, 100, '#fff4d8', font='Bangers', stroke=0)
        elif f == 'clock':
            cel(ctx, ellipse_path(820, 420, 120, 120), '#f6ede0', light=(8, -8), lw=10); a = t * 1.8
            for k in range(12): line(ctx, [(820 + math.sin(k * .5236) * 90, 420 - math.cos(k * .5236) * 90), (820 + math.sin(k * .5236) * 104, 420 - math.cos(k * .5236) * 104)], lw=7)
            line(ctx, [(820, 420), (820 + math.sin(a) * 80, 420 - math.cos(a) * 80)], lw=9); line(ctx, [(820, 420), (820 + math.sin(a / 12 + 2) * 52, 420 - math.cos(a / 12 + 2) * 52)], lw=11)
    if not set(features) & {'shelf', 'stone', 'curtain', 'fireplace', 'onair', 'bars', 'clock', 'columns', 'cabin'}:
        cel(ctx, poly_path([(120, 420), (400, 412), (404, 640), (124, 648)]), '#c8963c', light=(6, -8), lw=6); flat(ctx, poly_path([(148, 446), (374, 440), (377, 614), (152, 620)]), '#a9d9ea', lw=5)
        ctx.save(); poly_path([(148, 446), (374, 440), (377, 614), (152, 620)])(ctx); ctx.clip(); flat(ctx, P(('M', 120, 580), ('Q', 230, 500, 400, 590), ('L', 400, 700), ('L', 120, 700), ('Z',)), '#8fb06c', lw=4); ctx.restore()
    ground(ctx, floor, fy, 'day')
    if 'bars' in features:
        for x in range(30, W + 60, 150): cel(ctx, poly_path([(x, -40), (x + 34, -40), (x + 34, fy + 10), (x, fy + 10)]), '#9aa0ac', light=(10, 0), lw=6)
        cel(ctx, poly_path([(-40, 560), (W + 40, 560), (W + 40, 604), (-40, 604)]), '#9aa0ac', light=(0, -10), lw=6)
    if mood == 'night': ctx.set_source_rgba(.09, .06, .26, .40); ctx.rectangle(-W, -H, 3 * W, 3 * H); ctx.fill()

# ---------------------------------------------------------------- text
def text(ctx, s, x, y, size, fill='#ffffff', font='Comic Relief', bold=True, stroke=10, stroke_c=INK, align='center', rot=0.0, shadow=True):
    ctx.save(); ctx.set_font_options(_fo)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    ctx.translate(x, y); ctx.rotate(rot)
    ox = {'center': -ext.width / 2 - ext.x_bearing, 'left': -ext.x_bearing, 'right': -ext.width - ext.x_bearing}[align]
    if shadow and stroke:
        ctx.move_to(ox + 4, 6); ctx.text_path(s); ctx.set_source_rgba(0, 0, 0, 0.28)
        ctx.set_line_width(stroke * 2); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.fill()
    ctx.move_to(ox, 0); ctx.text_path(s)
    if stroke:
        ctx.set_source_rgb(*col(stroke_c)); ctx.set_line_width(stroke * 2); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(*col(fill)); ctx.fill()
    ctx.restore()
    return ext.width

_mctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8)); _fo = cairo.FontOptions(); _fo.set_hint_metrics(cairo.HINT_METRICS_OFF); _fo.set_hint_style(cairo.HINT_STYLE_NONE); _mctx.set_font_options(_fo); _tw = {}
def text_width(ctx, s, size, font='Comic Relief', bold=True):
    """Measured on its own canvas, so a label never re-wraps while it moves."""
    k = (s, size, font, bold)
    if k not in _tw: _mctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); _mctx.set_font_size(size); _tw[k] = _mctx.text_extents(s).x_advance
    return _tw[k]

def wrap(ctx, s, size, maxw, font='Bangers'):
    words = s.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if text_width(ctx, t, size, font) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur: lines.append(cur)
    return lines

def caption(ctx, words, keyidx, y=H * .797, size=80, pop=1.0):
    total = sum(text_width(ctx, w + ' ', size) for w in words) - text_width(ctx, ' ', size); maxw = W * .84
    if total > maxw: size = size * maxw / total; total = maxw
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(pop, pop); x = -total / 2
    for i, w in enumerate(words):
        wid = text_width(ctx, w, size); text(ctx, w, x + wid / 2, 0, size, '#ffd03c' if i == keyidx else '#ffffff', stroke=12, shadow=False); x += wid + text_width(ctx, ' ', size)
    ctx.restore()

def tag(ctx, s, x, y, size=104, rot=-0.045, scale=1.0, fill='#ffcd3a'):
    if scale < .03: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale); s = s.upper()
    size = size if len(s) < 16 else 88 if len(s) < 24 else 74
    lines = wrap(ctx, s, size, W * .76, 'Bangers'); wmax = max(text_width(ctx, l, size, 'Bangers') for l in lines); lh = size * 1.0; h = lh * len(lines)
    x0, x1, y0, y1 = -wmax / 2 - 36, wmax / 2 + 40, -h / 2 - 22, h / 2 + 22
    flat(ctx, poly_path([(x0 + 14, y0 + 16), (x1 + 14, y0 + 10), (x1 + 18, y1 + 16), (x0 + 12, y1 + 20)]), INK, ink=False)
    flat(ctx, poly_path([(x0, y0 + 6), (x1, y0 - 4), (x1 + 5, y1), (x0 + 4, y1 + 6)]), fill, lw=8)
    for i, l in enumerate(lines): text(ctx, l, 0, -h / 2 + lh * (i + .84), size, '#1c1518', font='Bangers', stroke=0, shadow=False)
    ctx.restore()

SFXC = ('#ffffff', '#ffcd3a', '#8fe0a0', '#ff6a5c', '#a8dcff', '#c8a4f0')
def sfx(ctx, s, x, y, size=190, rot=-.10, scale=1.0, color='#ffffff'):
    if scale < .03: return
    size = min(size, size * (W * .84) / max(1, text_width(ctx, s, size, 'Bangers'))); half = text_width(ctx, s, size, 'Bangers') / 2 + 30; x = min(max(x, half), W - half)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    text(ctx, s, 9, 11, size, INK, font='Bangers', stroke=16, shadow=False); text(ctx, s, 0, 0, size, color, font='Bangers', stroke=15, shadow=False); ctx.restore()

def bubble(ctx, s, x, y, tx, ty, size=72, scale=1.0):
    if scale < .03: return
    lines = wrap(ctx, s, size, 640, 'Bangers'); wmax = max(text_width(ctx, l, size, 'Bangers') for l in lines); lh = size * 1.04; hh = lh * len(lines)
    rx, ry = wmax / 2 * 1.16 + 46, hh / 2 * 1.2 + 34; x = min(max(x, rx + 30), W - rx - 30)
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    dx, dy = tx - x, ty - y; L = math.hypot(dx, dy) or 1; tl = max(ry + 60, min(L * .74, ry + 330)); dx, dy = dx / L * tl, dy / L * tl
    for ph in (0, 1):
        for q in (0, 1):
            pth = ellipse_path(0, 0, rx, ry) if q else P(('M', dx * .25 - 40, ry * .55), ('Q', dx * .5 - 10, dy * .8, dx, dy), ('Q', dx * .6 + 30, dy * .6, dx * .25 + 44, ry * .55), ('Z',))
            pth(ctx)
            if ph: ctx.set_source_rgb(1, 1, 1); ctx.fill()
            else: ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    for i, l in enumerate(lines): text(ctx, l, 0, -hh / 2 + lh * (i + .84), size, '#1c1518', font='Bangers', stroke=0, shadow=False)
    ctx.restore()

def bigtext(ctx, s, y=H * .2, size=230, scale=1.0, c1='#ffffff', c2='#ffcd3a', rot=-.04):
    if scale < .03: return
    lines = wrap(ctx, s.upper(), size, W * .9, 'Bangers')
    if len(lines) > 2: size *= .78; lines = wrap(ctx, s.upper(), size, W * .9, 'Bangers')
    ctx.save(); ctx.translate(W / 2, y); ctx.rotate(rot); ctx.scale(scale, scale)
    for i, l in enumerate(lines):
        sz = min(size, size * W * .88 / max(1, text_width(ctx, l, size, 'Bangers'))); yy = i * size * .95
        text(ctx, l, 10, yy + 12, sz, INK, font='Bangers', stroke=17, shadow=False); text(ctx, l, 0, yy, sz, c1 if i % 2 == 0 and len(lines) > 1 else c2, font='Bangers', stroke=16, shadow=False)
    ctx.restore()

# ---------------------------------------------------------------- props
def prop(ctx, kind, x, y, s=1.0, t=0.0, mood='day', opt=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    k = kind
    import props2
    if props2.extra(ctx, k, t, opt): ctx.restore(); return
    import props3
    if props3.extra(ctx, k, t, opt): ctx.restore(); return
    if k == 'ship' and opt == '#c8323a':      # viking longship
        ctx.rotate(math.sin(t * 1.3) * .025)
        cel(ctx, P(('M', -10, -40), ('L', -10, -470), ('L', 12, -470), ('L', 12, -40), ('Z',)), '#7a5038'); sail = P(('M', -230, -440), ('L', 230, -440), ('C', 262, -330, 262, -210, 236, -110), ('Q', 0, -60, -236, -110), ('C', -200, -210, -200, -330, -230, -440), ('Z',))
        ctx.save(); sail(ctx); ctx.clip(); ctx.set_source_rgb(*hexc('#f6ecdc')); ctx.paint()
        for xx in range(-260, 280, 110): flat(ctx, P(('M', xx, -460), ('L', xx + 55, -460), ('Q', xx + 80, -260, xx + 55, -50), ('L', xx, -50), ('Q', xx + 25, -260, xx, -460), ('Z',)), opt, ink=False)
        ctx.restore(); sail(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); line(ctx, [(-250, -442), (250, -442)], lw=16); line(ctx, [(-250, -442), (250, -442)], lw=7, c='#7a5038')
        cel(ctx, P(('M', -370, -150), ('C', -410, -60, -330, 90, -160, 100), ('L', 170, 100), ('C', 320, 90, 380, -20, 372, -150), ('C', 400, -210, 440, -190, 452, -160), ('C', 470, -220, 420, -270, 366, -240), ('C', 320, -200, 330, -90, 250, -40), ('Q', 0, 0, -260, -40), ('C', -320, -70, -330, -110, -320, -160), ('Z',)), '#9a6440', lw=6)
        for xx in range(-210, 250, 84): cel(ctx, ellipse_path(xx, -14, 36, 36), ('#c8963c', '#4a6a9a', '#b8404a')[(xx // 84) % 3], light=(5, -5)); flat(ctx, ellipse_path(xx, -14, 10, 10), '#e8d8be', lw=4)
    elif k == 'ship' and opt == 'steam':
        for i in range(5): flat(ctx, ellipse_path(-20 - i * 60 - (t * 20) % 60, -370 - i * 38, 40 + i * 13, 32 + i * 9), '#8a8894', lw=5)
        for xx in (-90, 40): cel(ctx, poly_path([(xx - 36, -330), (xx + 36, -330), (xx + 40, -150), (xx - 40, -150)]), '#c8503c'); flat(ctx, poly_path([(xx - 36, -330), (xx + 36, -330), (xx + 37, -290), (xx - 37, -290)]), '#2a2638', lw=5)
        cel(ctx, poly_path([(-260, -150), (200, -150), (220, -50), (-280, -50)]), '#f0e6d4')
        for xx in range(-230, 210, 60): flat(ctx, ellipse_path(xx, -100, 15, 15), '#8bc8e4', lw=4)
        cel(ctx, P(('M', -400, -60), ('L', 430, -80), ('L', 350, 110), ('L', -340, 110), ('Z',)), '#4a5470', lw=6); flat(ctx, poly_path([(-352, 78), (366, 74), (350, 110), (-340, 110)]), '#b8404a', lw=5)
    elif k == 'ship':                          # square rigged sailing ship
        ctx.rotate(math.sin(t * 1.2) * .025); sc = opt if opt else '#f6ecdc'; sc = '#e8dcc6' if opt == '#d9cfc0' else sc
        for mx, h in ((-190, 470), (10, 560), (200, 440)):
            cel(ctx, poly_path([(mx - 9, 0), (mx - 6, -h), (mx + 6, -h), (mx + 9, 0)]), '#7a5038')
            for f, w in ((.92, 78), (.64, 100), (.36, 116)):
                y0 = -h * f; hh = h * .25; b = 26 + math.sin(t * 1.5 + mx) * 5
                cel(ctx, P(('M', mx - w, y0), ('L', mx + w, y0), ('Q', mx + w + b, y0 + hh * .5, mx + w + 10, y0 + hh), ('Q', mx + 10, y0 + hh - 22, mx - w + 12, y0 + hh), ('Q', mx - w + b, y0 + hh * .5, mx - w, y0), ('Z',)), sc, light=(14, -4), lw=5.5)
            flat(ctx, P(('M', mx, -h - 4), ('L', mx + 70 + math.sin(t * 5) * 8, -h - 24), ('L', mx, -h - 44), ('Z',)), '#c8323a', lw=4.5)
        line(ctx, [(300, -60), (470, -150)], lw=16); line(ctx, [(300, -60), (470, -150)], lw=7, c='#7a5038')
        cel(ctx, P(('M', -370, -120), ('L', -270, -110), ('C', -200, -40, 160, -30, 350, -90), ('C', 330, 20, 270, 100, 190, 110), ('L', -260, 110), ('C', -330, 80, -360, -30, -370, -120), ('Z',)), '#8a5438', lw=6)
        curve(ctx, (-346, -20), (-200, 30), (140, 34), (316, -10), lw=12, c='#e0b860'); 
        for xx in range(-250, 230, 76): flat(ctx, poly_path([(xx, 44), (xx + 30, 44), (xx + 30, 72), (xx, 72)]), '#3a2428', lw=4)
    elif k == 'junk':
        ctx.rotate(math.sin(t * 1.2) * .03)
        for mx, h, w in ((-180, 400, 120), (10, 520, 160), (200, 380, 110)):
            line(ctx, [(mx, 0), (mx, -h - 30)], lw=18); line(ctx, [(mx, 0), (mx, -h - 30)], lw=8, c='#7a5038')
            cel(ctx, P(('M', mx - w * .7, -h * .86), ('Q', mx + 10, -h - 40, mx + w * .7, -h * .94), ('Q', mx + w * 1.15, -h * .5, mx + w, -70), ('L', mx - w * .8, -60), ('Q', mx - w * .6, -h * .4, mx - w * .7, -h * .86), ('Z',)), '#c8403c', light=(16, -8), lw=6)
            for q in range(1, 5): y = -h * .9 + (h * .9 - 70) * q / 5; line(ctx, [(mx - w * .70, y), (mx + w * 1.0, y - 8)], lw=5)
        cel(ctx, P(('M', -360, -110), ('L', -250, -100), ('L', -240, -40), ('C', -80, 0, 120, 0, 260, -40), ('L', 380, -100), ('C', 350, 20, 280, 100, 180, 110), ('L', -230, 110), ('C', -320, 90, -350, -10, -360, -110), ('Z',)), '#8a5438', lw=6); curve(ctx, (-330, 0), (-180, 50), (140, 50), (300, 10), lw=9, c='#e0b860')
        flat(ctx, ellipse_path(300, -10, 20, 20), '#fffaf0', lw=5); flat(ctx, ellipse_path(304, -10, 8, 8), INK, ink=False)
    elif k == 'boat':
        cel(ctx, poly_path([(-180, 0), (180, 0), (140, 70), (-140, 70)], smooth=True), '#9a6a3a')
    elif k == 'sub':
        pass
    elif k == 'house':
        cel(ctx, poly_path([(-190, 0), (-190, -270), (190, -270), (190, 0)]), opt or '#d8b888', light=(22, 0), lw=6)
        cel(ctx, poly_path([(110, -330), (110, -470), (160, -470), (160, -300)]), '#a86a58'); cel(ctx, P(('M', -236, -262), ('L', 0, -450), ('L', 236, -262), ('Z',)), '#8a4038', light=(24, 6), lw=6)
        cel(ctx, P(('M', -46, 0), ('L', -46, -130), ('Q', 0, -170, 46, -130), ('L', 46, 0), ('Z',)), '#6a4030')
        for xx in (-124, 124): cel(ctx, poly_path([(xx - 36, -210), (xx + 36, -210), (xx + 36, -130), (xx - 36, -130)]), '#bfdde2', light=(5, 5)); line(ctx, [(xx, -210), (xx, -130)], lw=4.5)
    elif k == 'tower':
        ang, n = opt if isinstance(opt, tuple) else (opt or 0.0, 7); ctx.rotate(ang); st = '#f4ece0'; done = n >= 7
        cel(ctx, poly_path([(-124, 0), (124, 0), (124, -130), (-124, -130)]), st, light=(34, 0), lw=6)
        for q in range(5): curve(ctx, (-110 + q * 46, -10), (-110 + q * 46, -120), (-74 + q * 46, -120), (-74 + q * 46, -10), lw=5, c='#8a7884')
        for i in range(1, n):
            y = -130 - (i - 1) * 104; cel(ctx, poly_path([(-108, y), (108, y), (108, y - 100), (-108, y - 100)]), st, light=(34, 0), lw=6)
            for q in range(6): x = -96 + q * 34; flat(ctx, P(('M', x, y - 8), ('L', x, y - 58), ('Q', x + 12, y - 80, x + 24, y - 58), ('L', x + 24, y - 8), ('Z',)), '#7a6878', lw=4)
            cel(ctx, poly_path([(-120, y + 8), (120, y + 8), (120, y - 8), (-120, y - 8)]), st, light=(12, -4), lw=5)
        if not done:
            y = -130 - (n - 1) * 104
            for xx in (-150, 150): line(ctx, [(xx, 0), (xx, y - 110)], lw=17); line(ctx, [(xx, 0), (xx, y - 110)], lw=8, c='#b07a4a')
            for q in range(1, n + 2): yy = -q * 104 + 40; line(ctx, [(-176, yy), (-108, yy)], lw=17); line(ctx, [(-176, yy), (-108, yy)], lw=8, c='#b07a4a'); line(ctx, [(108, yy), (176, yy)], lw=17); line(ctx, [(108, yy), (176, yy)], lw=8, c='#b07a4a')
            for xx in (-70, -10, 50): cel(ctx, poly_path([(xx, y - 4), (xx, y - 34 - (xx % 40)), (xx + 44, y - 34 - (xx % 40)), (xx + 44, y - 4)]), st, light=(8, -4))
            ctx.restore(); return
        y = -130 - (n - 1) * 104; cel(ctx, poly_path([(-120, y + 8), (120, y + 8), (120, y - 10), (-120, y - 10)]), st); cel(ctx, poly_path([(-80, y - 10), (80, y - 10), (80, y - 110), (-80, y - 110)]), st, light=(26, 0), lw=6)
        for q in range(3): x = -60 + q * 46; flat(ctx, P(('M', x, y - 16), ('L', x, y - 66), ('Q', x + 14, y - 92, x + 28, y - 66), ('L', x + 28, y - 16), ('Z',)), '#7a6878', lw=4)
        cel(ctx, poly_path([(-90, y - 110), (90, y - 110), (90, y - 126), (-90, y - 126)]), st)
    elif k == 'jar':
        cel(ctx, P(('M', -130, 0), ('C', -250, -140, -250, -320, -120, -400), ('L', -132, -446), ('L', 132, -446), ('L', 120, -400), ('C', 250, -320, 250, -140, 130, 0), ('Z',)), '#c8764a', light=(26, -16), lw=8); cel(ctx, ellipse_path(0, -446, 136, 32), '#a85c38', lw=7); flat(ctx, ellipse_path(0, -444, 104, 21), '#3a2028', lw=5)
        for y in (-300, -120): curve(ctx, (-212, y), (-90, y + 36), (90, y + 36), (212, y), lw=9, c='#8a4430')
    elif k == 'chest':
        cel(ctx, P(('M', -200, -170), ('C', -200, -330, 200, -330, 200, -170), ('Z',)), '#7a4e38', light=(16, -14), lw=7)
        for xx, yy in ((-120, -190), (-60, -214), (0, -222), (60, -212), (120, -190), (-90, -180), (-30, -196), (30, -196), (90, -180)): cel(ctx, ellipse_path(xx, yy, 34, 30), '#f4c03c', light=(4, -5))
        cel(ctx, poly_path([(-200, 0), (-200, -170), (200, -170), (200, 0)]), '#9a6440', light=(18, -8), lw=7)
        for xx in (-150, 150): cel(ctx, poly_path([(xx - 18, 0), (xx - 18, -170), (xx + 18, -170), (xx + 18, 0)]), '#d8a440', light=(6, 0))
        cel(ctx, poly_path([(-34, -130), (34, -130), (34, -60), (-34, -60)]), '#d8a440'); flat(ctx, ellipse_path(0, -98, 9, 14), INK, ink=False)
    elif k == 'coins':
        rnd = random.Random(2)
        for r in range(6):
            for q in range(9 - r): x = -230 + r * 27 + q * 56 + rnd.uniform(-8, 8); cel(ctx, ellipse_path(x, -r * 34 + rnd.uniform(-5, 5), 36, 27), '#f4c03c', light=(4, -5)); flat(ctx, ellipse_path(x, -r * 34, 18, 12), '#d8982c', ink=False)
    elif k == 'desk':
        cel(ctx, poly_path([(-330, 0), (330, 0), (330, 60), (-330, 60)]), '#8a5a3a')
        cel(ctx, poly_path([(-310, 60), (-270, 60), (-270, 400), (-310, 400)]), '#6b4a33')
        cel(ctx, poly_path([(270, 60), (310, 60), (310, 400), (270, 400)]), '#6b4a33')
    elif k == 'radio':
        cel(ctx, P(('M', -200, 0), ('L', -200, -230), ('C', -200, -420, 200, -420, 200, -230), ('L', 200, 0), ('Z',)), '#a8643c', light=(18, -14), lw=7)
        cel(ctx, P(('M', -140, -150), ('L', -140, -230), ('C', -140, -350, 140, -350, 140, -230), ('L', 140, -150), ('Z',)), '#e8c888', lw=6)
        for xx in (-90, -45, 0, 45, 90): line(ctx, [(xx, -156), (xx, -300)], lw=8, c='#8a5438')
        cel(ctx, poly_path([(-110, -120), (110, -120), (110, -70), (-110, -70)]), '#ffe49a', lw=5); xx = math.sin(t * 1.4) * 80; line(ctx, [(xx, -116), (xx, -74)], lw=6, c='#c8323a')
        for xx in (-140, 140): cel(ctx, ellipse_path(xx, -40, 26, 26), '#e8c888', lw=5)
        for q in range(3): 
            r = 60 + ((t * 90 + q * 60) % 180); ctx.set_source_rgba(1, .85, .3, max(0, .8 - r / 260)); ctx.set_line_width(9)
            for a in (-1, 1): ctx.new_sub_path(); ctx.arc(a * 210, -250, r, -.6 if a > 0 else math.pi - .6, .6 if a > 0 else math.pi + .6); ctx.stroke()
    elif k == 'telescope':
        for a in (-150, 0, 150): line(ctx, [(0, -130), (a, 230)], lw=26); line(ctx, [(0, -130), (a, 230)], lw=13, c='#7a5038')
        ctx.save(); ctx.translate(0, -150); ctx.rotate(-.62); cel(ctx, poly_path([(-330, -44), (60, -56), (60, 56), (-330, 44)]), '#d8a440', light=(0, -18), lw=7); cel(ctx, poly_path([(40, -76), (340, -88), (340, 88), (40, 76)]), '#d8a440', light=(0, -24), lw=7); cel(ctx, ellipse_path(340, 0, 22, 88), '#a8dcf0', lw=7); cel(ctx, poly_path([(-390, -30), (-330, -34), (-330, 34), (-390, 30)]), '#5a3a30', lw=6); ctx.restore()
    elif k == 'moon':
        ctx.set_source_rgba(1, .97, .78, .13); ctx.arc(0, 0, 210, 0, 7); ctx.fill(); ctx.arc(0, 0, 178, 0, 7); ctx.fill()
        cel(ctx, ellipse_path(0, 0, 140, 140), '#f6efd0', light=(20, -18), lw=6)
        for (xx, yy, r) in ((-46, -40, 30), (56, 18, 24), (-14, 66, 20), (40, -70, 15), (-86, 26, 14)): flat(ctx, ellipse_path(xx, yy, r, r * .92), '#dccfa8', ink=False)
    elif k == 'sun':
        for r, a in ((230, .16), (180, .25)): ctx.set_source_rgba(1, .9, .5, a); ctx.arc(0, 0, r, 0, 7); ctx.fill()
        cel(ctx, ellipse_path(0, 0, 120, 120), '#ffd458', light=(12, -12), lw=6)
    elif k == 'tree':
        cel(ctx, poly_path([(-20, 0), (-14, -220), (14, -220), (20, 0)]), '#7a5a3a')
        cel(ctx, blob(0, -300, 170, 150, 10, 0.12, 3), '#5e9a4e')
    elif k == 'ball':
        gl = .24 + .06 * math.sin(t * 5)
        for r_ in (330, 260): ctx.set_source_rgba(1, .92, .5, gl * 1.1); ctx.arc(0, 0, r_, 0, 7); ctx.fill()
        line(ctx, [(0, -900), (0, 700)], lw=26); line(ctx, [(0, -900), (0, 700)], lw=14, c='#9aa0ac')
        cel(ctx, ellipse_path(0, 0, 180, 180), '#e0a83c', light=(20, -22), lw=9)
        for w_ in (60, 125): ellipse_path(0, 0, w_, 180)(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        for y_ in (-100, 0, 100): line(ctx, [(-math.sqrt(180 ** 2 - y_ * y_), y_), (math.sqrt(180 ** 2 - y_ * y_), y_)], lw=6)
        for q in range(-3, 4):
            for p_ in range(-3, 4):
                x_, y_ = q * 48 + (24 if p_ % 2 else 0), p_ * 48
                if x_ * x_ + y_ * y_ < 165 ** 2:
                    on = math.sin(t * 6 + q * 2.1 + p_ * 3.3) > -.5; ctx.set_source_rgba(1, .9, .4, .45 if on else .1); ctx.arc(x_, y_, 25, 0, 7); ctx.fill(); flat(ctx, ellipse_path(x_, y_, 13, 13), '#fffbe0' if on else '#f0cc60', lw=3)
    elif k == 'fireworks':
        for q, (x_, y_, c_) in enumerate(((-280, 40, '#ff8f78'), (240, -60, '#ffd75e'), (0, 200, '#8fe0a0'), (330, 260, '#8bc8f4'), (-300, 330, '#d8a0ff'))):
            f_ = (t * .55 + q * .23) % 1; r_ = 40 + 190 * (1 - (1 - f_) ** 2); a_ = max(0, 1 - f_ ** 2)
            for i in range(14):
                an = i * math.pi / 7 + q; ctx.set_source_rgba(*hexc(c_), a_); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(x_ + math.cos(an) * r_ * .55, y_ + math.sin(an) * r_ * .55); ctx.line_to(x_ + math.cos(an) * r_, y_ + math.sin(an) * r_ + f_ * 24); ctx.stroke()
    elif k == 'bigcard':
        ctx.scale(5, 5); draw_held(ctx, 'card', 0, 0)
        for x_ in (-52, -18, 16, 50): line(ctx, [(x_ + 12, -62), (x_ + 14, -98)], lw=4); flat(ctx, poly_path([(x_ + 9, -112), (x_ + 19, -112), (x_ + 14, -99)]), '#a8203a', lw=2)
        flat(ctx, ellipse_path(0, -50, 12, 14), '#f0b8c8', lw=3); flat(ctx, ellipse_path(0, -68, 9, 9), '#e8b888', lw=3); flat(ctx, poly_path([(6, -72), (17, -72), (12, -59)]), '#a8203a', lw=2); line(ctx, [(12, -59), (12, -50)], lw=3)
        r_ = 27 + math.sin(t * 5) * 2; ellipse_path(3, -60, r_, r_)(ctx); ctx.set_source_rgb(*hexc('#e8323c')); ctx.set_line_width(4); ctx.stroke()
    elif k == 'floes':
        for q in range(7):
            x_ = ((q * 211 + t * (30 + q * 4)) % 1500) - 750; y_ = (q % 3) * 90 - 60; cel(ctx, blob(x_, y_, 120 + q % 3 * 24, 34, 8, .14, q), '#e8f4fa', light=(4, -10), lw=6)
    elif k == 'durham':
        ctx.rotate(math.sin(t * 1.5) * .025); cel(ctx, P(('M', -470, -96), ('Q', -440, 40, -330, 84), ('L', 330, 84), ('Q', 440, 40, 470, -96), ('Q', 0, 0, -470, -96), ('Z',)), '#5a4238', light=(10, -18), lw=9)
        for y_ in (6, 42): curve(ctx, (-420, y_ - 26), (-150, y_ + 12), (150, y_ + 12), (420, y_ - 26), lw=6)
        for x_, s_ in ((-300, 1), (260, -1)): r_ = math.sin(t * 2.2) * 40; line(ctx, [(x_, -60), (x_ - 90 * s_ + r_, 170)], lw=22); line(ctx, [(x_, -60), (x_ - 90 * s_ + r_, 170)], lw=12, c='#a8784c')
    elif k == 'capsule':
        ctx.rotate(-.10 + .03 * math.sin(t)); cel(ctx, poly_path([(-250, -170), (-250, 170), (-150, 190), (-150, -190)]), '#f4f4f6', light=(8, -14), lw=8)
        cel(ctx, poly_path([(-150, -190), (-150, 190), (190, 84), (190, -84)]), '#3a3e4c', light=(10, -26), lw=8); cel(ctx, poly_path([(190, -84), (190, 84), (300, 66), (300, -66)]), '#5a6070', light=(6, -14), lw=8)
        for q in range(5): line(ctx, [(-140, -140 + q * 70), (184, -62 + q * 31)], lw=5, c='#23252f')
        cel(ctx, poly_path([(0, -96), (84, -72), (84, -22), (0, -22)]), '#a9d9ea', light=(6, -6), lw=7); cel(ctx, poly_path([(0, 22), (84, 22), (84, 72), (0, 96)]), '#a9d9ea', light=(6, -6), lw=7)
    elif k == 'earth':
        ctx.set_source_rgba(.55, .8, 1, .25); ctx.arc(0, 0, 940, 0, 7); ctx.fill(); cel(ctx, ellipse_path(0, 0, 880, 880), '#4a9ac8', light=(30, -40), lw=9); ctx.save(); ellipse_path(0, 0, 874, 874)(ctx); ctx.clip()
        for (xx, yy, w_, h_) in ((-320, -560, 260, 150), (240, -640, 300, 120), (520, -330, 180, 190), (-620, -260, 170, 210)): cel(ctx, blob(xx, yy, w_, h_, 9, .16, int(w_)), '#7ab070', lw=6)
        for (xx, yy) in ((-120, -700), (330, -470), (-480, -420), (80, -420)): flat(ctx, ellipse_path(xx + t * 6, yy, 170, 26), '#f4faff', ink=False)
        ctx.restore()
    elif k == 'sleigh':
        ctx.translate(0, math.sin(t * 2) * 16); c_ = '#2a2244' if opt == 'shadow' else None
        for q in range(2):
            x_ = 190 + q * 190; y_ = -40 - q * 26; g_ = math.sin(t * 9 + q) * 22; b_ = c_ or '#a8713c'
            for lx, k_ in ((-46, 1), (-28, -1), (44, 1), (60, -1)): line(ctx, [(x_ + lx, y_), (x_ + lx + g_ * k_, y_ + 92)], lw=20); line(ctx, [(x_ + lx, y_), (x_ + lx + g_ * k_, y_ + 88)], lw=11, c=b_)
            cel(ctx, ellipse_path(x_, y_ - 20, 84, 42), b_, lw=6); cel(ctx, poly_path([(x_ + 46, y_ - 30), (x_ + 80, y_ - 116), (x_ + 120, y_ - 110), (x_ + 90, y_ - 10)], smooth=True), b_, lw=6); cel(ctx, ellipse_path(x_ + 116, y_ - 118, 42, 24, .2), b_, lw=6)
            flat(ctx, ellipse_path(x_ + 156, y_ - 112, 11, 11), c_ or '#d0303a', lw=4)
            for a_ in (-1, 1): line(ctx, [(x_ + 92, y_ - 138), (x_ + 92 + a_ * 26, y_ - 190), (x_ + 92 + a_ * 46, y_ - 214)], lw=9, c=c_ or '#5a3a24'); line(ctx, [(x_ + 92 + a_ * 26, y_ - 190), (x_ + 92 + a_ * 8, y_ - 218)], lw=8, c=c_ or '#5a3a24')
        line(ctx, [(-40, -70), (190, -70), (380, -96)], lw=7, c='#5a3a24')
        curve(ctx, (-330, 40), (-200, 66), (-20, 66), (70, 0), lw=16, c=c_ or '#c8963c'); 
        cel(ctx, ellipse_path(-236, -170, 92, 86), c_ or '#8a5a3c', lw=7); cel(ctx, ellipse_path(-120, -170, 66, 74), c_ or '#d0303a', lw=7); cel(ctx, ellipse_path(-108, -262, 46, 44), c_ or '#f0ebe4', lw=6)
        if not c_:
            cel(ctx, ellipse_path(-78, -252, 25, 17), '#ffffff', lw=5); flat(ctx, ellipse_path(-56, -258, 9, 8), INK, ink=False); cel(ctx, ellipse_path(-150, -286, 15, 15), '#f0ebe4', lw=5)
            for x_ in (-112, -86): flat(ctx, ellipse_path(x_, -274, 6, 8), INK, ink=False)
            cel(ctx, poly_path([(-146, -248), (-120, -240), (-92, -236), (-66, -234), (-72, -198), (-96, -176), (-124, -188), (-144, -214)], smooth=True), '#ffffff', lw=6)
        cel(ctx, poly_path([(-156, -282), (-140, -340), (-100, -356), (-64, -286)], smooth=True), c_ or '#d0303a', lw=6); cel(ctx, ellipse_path(-160, -330, 16, 16), c_ or '#fffaf2', lw=5)
        cel(ctx, P(('M', -320, -190), ('C', -330, -60, -290, 20, -190, 20), ('L', -30, 20), ('C', 20, 0, 40, -60, 24, -120), ('C', -20, -60, -60, -80, -130, -86), ('C', -220, -90, -260, -110, -320, -190), ('Z',)), c_ or '#b8283a', light=(10, -14), lw=8)
    elif k == 'bigmap':
        cel(ctx, poly_path([(-420, 20), (-420, -640), (420, -640), (420, 20)]), '#4a5468', light=(10, -12), lw=9); flat(ctx, poly_path([(-384, -14), (-384, -606), (384, -606), (384, -14)]), '#173a40', lw=6)
        for q in range(1, 6): line(ctx, [(-384 + q * 128, -606), (-384 + q * 128, -14)], lw=3, c='#2f6a68')
        for q in range(1, 5): line(ctx, [(-384, -606 + q * 118), (384, -606 + q * 118)], lw=3, c='#2f6a68')
        flat(ctx, P(('M', -270, -470), ('C', -120, -520, 60, -490, 210, -500), ('C', 290, -430, 250, -330, 170, -260), ('C', 150, -190, 120, -160, 90, -140), ('C', 20, -190, -80, -150, -120, -120), ('C', -190, -210, -290, -330, -270, -470), ('Z',)), '#2f7a68', lw=5)
        if opt: ctx.save(); ctx.translate(-60 + math.sin(t * .8) * 90, -330 - t * 5); ctx.scale(.52, .52); prop(ctx, 'sleigh', 0, 0, 1, t); ctx.restore()
        a_ = t * 1.6; ctx.set_source_rgba(.5, 1, .8, .5); ctx.set_line_width(8); ctx.move_to(0, -310); ctx.line_to(math.cos(a_) * 285, -310 + math.sin(a_) * 285); ctx.stroke()
    elif k == 'brokenwindow':
        cel(ctx, poly_path([(-190, 20), (-190, -520), (190, -520), (190, 20)]), '#e8d8be', light=(6, -8), lw=8); flat(ctx, poly_path([(-150, -20), (-150, -480), (150, -480), (150, -20)]), '#1e1a44', lw=6)
        for (x_, y_) in ((-150, -480), (4, -480), (-150, -246), (4, -246)):
            cel(ctx, poly_path([(x_, y_), (x_ + 146, y_), (x_ + 146, y_ + 60), (x_ + 100, y_ + 30), (x_ + 82, y_ + 96), (x_ + 48, y_ + 44), (x_ + 22, y_ + 150), (x_, y_ + 130)]), '#bfe0ec', light=(5, 5), lw=4)
        for w_ in (16, 7): line(ctx, [(0, -480), (0, -20)], lw=w_, c=INK if w_ == 16 else '#e8d8be'); line(ctx, [(-150, -250), (150, -250)], lw=w_, c=INK if w_ == 16 else '#e8d8be')
        for q in range(9):
            u_ = (t * .9 + q / 9) % 1; x_ = -170 + q * 42 + u_ * (q - 4) * 26; y_ = -240 + u_ * u_ * 420; ctx.save(); ctx.translate(x_, y_); ctx.rotate(t * 3 + q); cel(ctx, poly_path([(-16, 12), (2, -24), (18, 10)]), '#d8f0f8', lw=4); ctx.restore()
    elif k == 'xmastree':
        cel(ctx, poly_path([(-20, 40), (-20, -20), (20, -20), (20, 40)]), '#7a4e38')
        for (y_, w_, h_) in ((0, 134, 140), (-90, 108, 130), (-180, 78, 130)): cel(ctx, P(('M', -w_, y_), ('Q', -w_ * .35, y_ - h_ * .4, 0, y_ - h_), ('Q', w_ * .35, y_ - h_ * .4, w_, y_), ('Q', 0, y_ + 26, -w_, y_), ('Z',)), '#2f7a4e', light=(10, -6))
        flat(ctx, poly_path([(math.sin(i * math.pi / 5) * (34 if i % 2 == 0 else 14), -322 - math.cos(i * math.pi / 5) * (34 if i % 2 == 0 else 14)) for i in range(10)]), '#f8d048', lw=5)
        for (xx, yy, c) in ((-40, -60, '#f8d048'), (30, -120, '#e04a5a'), (-10, -200, '#8bc8e4'), (50, -40, '#f8d048')):
            ctx.set_source_rgba(1, 0.9, 0.4, 0.4); ctx.arc(xx, yy, 30, 0, 7); ctx.fill()
            flat(ctx, ellipse_path(xx, yy, 12, 12), c, lw=3)
    elif k == 'bars':
        for xx in range(-400, 420, 110):
            cel(ctx, poly_path([(xx, -900), (xx + 26, -900), (xx + 26, 300), (xx, 300)]), '#8a8f99')
        cel(ctx, poly_path([(-440, -880), (440, -880), (440, -840), (-440, -840)]), '#8a8f99')
    elif k == 'map_pin':
        cel(ctx, poly_path([(0, 0), (-38, -60), (-30, -100), (0, -118), (30, -100), (38, -60)], smooth=True), '#c8323a')
        flat(ctx, ellipse_path(0, -80, 14, 14), '#ffffff', lw=3)
    elif k == 'barrel':
        body = P(('M', -80, 0), ('C', -112, -70, -112, -150, -80, -220), ('Q', 0, -240, 80, -220), ('C', 112, -150, 112, -70, 80, 0), ('Q', 0, 20, -80, 0), ('Z',)); cel(ctx, body, '#a8683c', light=(18, 0), lw=7)
        ctx.save(); body(ctx); ctx.clip()
        for q in (-54, -18, 18, 54): curve(ctx, (q, 10), (q * 1.3, -80), (q * 1.3, -140), (q, -230), lw=4.5, c='#6a3c28')
        for yy in (-52, -190): flat(ctx, P(('M', -120, yy), ('Q', 0, yy + 24, 120, yy), ('L', 120, yy + 22), ('Q', 0, yy + 46, -120, yy + 22), ('Z',)), '#6a6878', lw=5)
        ctx.restore(); body(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    elif k == 'vat':
        body = P(('M', -270, 0), ('L', -300, -640), ('Q', 0, -700, 300, -640), ('L', 270, 0), ('Q', 0, 50, -270, 0), ('Z',)); cel(ctx, body, '#a8683c', light=(44, 0), lw=8)
        ctx.save(); body(ctx); ctx.clip()
        for q in range(-5, 6): line(ctx, [(q * 54, 40), (q * 60, -700)], lw=5, c='#6a3c28')
        for yy in (-80, -290, -500): flat(ctx, P(('M', -320, yy), ('Q', 0, yy + 56, 320, yy), ('L', 320, yy + 42), ('Q', 0, yy + 98, -320, yy + 42), ('Z',)), '#6a6878', lw=6)
        ctx.restore(); body(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke(); cel(ctx, ellipse_path(0, -644, 300, 42), '#8a5030', lw=7)
    elif k == 'wave':
        c = opt or '#a8602c'; w = math.sin(t * 1.6) * 24
        cel(ctx, P(('M', -760, 700), ('L', -760, -80), ('C', -560, -160, -460, -330, -250, -400 + w), ('C', -40, -470 + w, 240, -430 + w, 330, -240 + w), ('C', 240, -300 + w, 130, -270 + w, 120, -180), ('C', 130, -60, 340, 0, 800, 10), ('L', 800, 700), ('Z',)), c, light=(20, -34), lw=9)
        foam = '#fff4da' if c == '#a8602c' else '#b8824e' if c == '#4a2418' else '#e4f4fa'
        L = [(-250, -400), (-160, -430), (-60, -440), (40, -430), (140, -400), (230, -350), (300, -280), (336, -214)]
        L2 = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(L, L[1:])] + L
        for x, y in L2: ellipse_path(x, y + w, 62, 52)(ctx); ctx.set_source_rgb(*INK); ctx.fill()
        for x, y in L2: flat(ctx, ellipse_path(x, y + w, 53, 43), shade(foam, .16), ink=False)
        for x, y in L2: flat(ctx, ellipse_path(x + 4, y + w - 8, 46, 32), foam, ink=False)
        for q in range(4): curve(ctx, (-560 + q * 120, 60 + q * 30), (-440 + q * 110, -130), (-300 + q * 90, -250 + q * 20), (-160 + q * 70, -300 + q * 40), lw=9, c=lite(c, .3))
        for q in range(7): flat(ctx, ellipse_path(400 + q * 44, -330 + abs(math.sin(t * 3 + q)) * -90 + q * 30, 15, 17), foam, lw=5)
    elif k == 'fire':
        for layer, (c, k2) in enumerate((('#d8452c', 1.0), ('#f0752c', .78), ('#f8c048', .5))):
            for i in range(-3, 4):
                hh = (330 + 70 * math.sin(i * 2.1) + math.sin(t * 7 + i * 1.7 + layer) * 34) * k2; x = i * 92 + (layer % 2) * 30; w = 74
                flat(ctx, P(('M', x - w, 20), ('C', x - w, -hh * .4, x - w * .2, -hh * .5, x - w * .1 + math.sin(t * 6 + i) * 12, -hh), ('C', x + w * .6, -hh * .6, x + w, -hh * .3, x + w, 20), ('Z',)), c, lw=6 if layer == 0 else 0.1)
    elif k == 'smoke':
        for i in range(8, -1, -1):
            r = 60 + i * 17; yy = -i * 92 - (t * 36) % 92; flat(ctx, ellipse_path(math.sin(i * 1.7 + t * .6) * (16 + i * 9), yy, r, r * .84), lite('#5a5266', .05 * (i % 3)), lw=6)
    elif k == 'snowfall':
        rnd = random.Random(9)
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for _ in range(90):
            xx = rnd.uniform(-x, W - x); yy = (rnd.uniform(-y, H - y) + t * rnd.uniform(60, 140)) % H - y
            ctx.arc(xx, yy, rnd.uniform(3, 8), 0, 7); ctx.fill()
    elif k == 'rain':
        rnd = random.Random(9)
        ctx.set_source_rgba(0.8, 0.9, 1, 0.6); ctx.set_line_width(3)
        for _ in range(120):
            xx = rnd.uniform(-x, W - x); yy = (rnd.uniform(-y, H - y) + t * 900) % H - y
            ctx.move_to(xx, yy); ctx.line_to(xx - 12, yy + 40); ctx.stroke()
    elif k == 'stink':
        for i in range(5):
            x = -360 + i * 180; pts = [(x + math.sin(t * 2.6 + j * .9 + i) * 26, 60 - j * 44 - (t * 30) % 60) for j in range(8)]
            ctx.move_to(*pts[0])
            for a, b in zip(pts, pts[1:]): ctx.curve_to(a[0], (a[1] + b[1]) / 2, b[0], (a[1] + b[1]) / 2, *b)
            p_ = ctx.copy_path(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(.25, .36, .1, .85); ctx.set_line_width(22); ctx.stroke(); ctx.append_path(p_); ctx.set_source_rgba(.66, .8, .3, .95); ctx.set_line_width(11); ctx.stroke()
    elif k == 'notes':
        for i in range(4):
            xx = -200 + i * 140 + math.sin(t * 2 + i) * 20; yy = -i * 50 - (t * 40 % 120)
            flat(ctx, ellipse_path(xx, yy, 24, 18, -0.3), '#f8d048', lw=4)
            line(ctx, [(xx + 20, yy), (xx + 20, yy - 80), (xx + 50, yy - 60)], lw=6, c='#f8d048')
    elif k == 'sparkles':
        for i in range(6):
            a = i * 1.05 + t; r = 160 + 30 * math.sin(t * 3 + i)
            xx, yy = math.cos(a) * r, math.sin(a) * r * 0.6
            sc = 0.6 + 0.4 * abs(math.sin(t * 4 + i))
            flat(ctx, poly_path([(xx, yy - 30 * sc), (xx + 8 * sc, yy - 8 * sc), (xx + 30 * sc, yy), (xx + 8 * sc, yy + 8 * sc), (xx, yy + 30 * sc), (xx - 8 * sc, yy + 8 * sc), (xx - 30 * sc, yy), (xx - 8 * sc, yy - 8 * sc)]), '#fff6c0', lw=3)
    elif k == 'trench':
        flat(ctx, poly_path([(-700, 0), (700, 0), (700, 400), (-700, 400)]), '#6b5038', ink=False)
        for xx in range(-600, 700, 120):
            cel(ctx, poly_path([(xx, 0), (xx + 110, 0), (xx + 100, -50), (xx + 10, -55)], smooth=True), '#c9b98a')
        for xx in range(-640, 700, 160):
            line(ctx, [(xx, -60), (xx + 40, -130), (xx + 80, -60)], lw=4, c='#4a4048')
    elif k == 'crater':
        cel(ctx, ellipse_path(0, 0, 300, 70), '#6b5038')
        flat(ctx, ellipse_path(0, -10, 220, 40), '#3a2a20', ink=False)
        ctx.set_source_rgba(0.6, 1, 0.6, 0.35 + 0.2 * math.sin(t * 4)); ctx.arc(0, -40, 200, 0, 7); ctx.fill()
    elif k == 'tripod':
        sw = math.sin(t * 1.4) * 14; ctx.set_source_rgba(.6, 1, .5, .22); ctx.move_to(30, -600); ctx.line_to(-420, 330); ctx.line_to(-120, 330); ctx.close_path(); ctx.fill()
        for a in (-250, -40, 230):
            for w, c in ((36, INK), (22, '#6a6a80')): line(ctx, [(0, -560), (a * .75, -270 + sw), (a + sw, 330)], lw=w, c=c)
            cel(ctx, ellipse_path(a * .75, -270 + sw, 22, 22), '#8a8aa0')
        cel(ctx, P(('M', -210, -560), ('C', -200, -720, 200, -720, 210, -560), ('C', 160, -500, -160, -500, -210, -560), ('Z',)), '#8a8aa0', light=(12, -18), lw=8); cel(ctx, ellipse_path(0, -580, 70, 44), '#a8ff8a', lw=7); flat(ctx, ellipse_path(math.sin(t * 2) * 24, -580, 20, 24), '#2a5a2a', ink=False)
    elif k == 'statue':
        pass
    elif k == 'painting':
        draw_held(ctx, 'painting', 0, 0)
    elif k in ('harmonica', 'bells'):
        draw_held(ctx, k, 0, 0)
    elif k == 'cheese':
        draw_held(ctx, 'cheese', 0, 0)
    elif k == 'paper':
        draw_held(ctx, 'newspaper', 0, 0)
    elif k == 'scroll':
        draw_held(ctx, 'scroll', 0, 0)
    elif k == 'bone':
        draw_held(ctx, 'bone', 0, 0)
    elif k == 'flower':
        draw_held(ctx, 'flower', 0, 0)
    elif k == 'blueprint':
        draw_held(ctx, 'blueprint', 0, 0)
    elif k == 'stone':
        cel(ctx, P(('M', -240, 0), ('L', -250, -150), ('Q', -240, -180, -200, -182), ('L', 206, -190), ('Q', 246, -186, 246, -150), ('L', 240, 0), ('Z',)), '#c4ae90', light=(16, -16), lw=7)
        for xx in (-200, 200): line(ctx, [(xx, -110), (xx, -86)], lw=14, c='#4a4454'); ellipse_path(xx, -64, 22, 26)(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        for a, b in (((-120, -60), (-90, -56)), ((60, -120), (100, -116)), ((-40, -140), (-14, -136)), ((110, -50), (134, -52))): line(ctx, [a, b], lw=5, c='#8a7464')
        if opt == 'broken': flat(ctx, P(('M', 30, -200), ('L', 60, -130), ('L', 34, -90), ('L', 64, -40), ('L', 44, 10), ('L', 66, 10), ('L', 88, -44), ('L', 58, -88), ('L', 84, -134), ('L', 58, -200), ('Z',)), '#3a2c34', lw=5)
    elif k == 'screen':
        cel(ctx, poly_path([(-360, 10), (-370, -470), (370, -470), (360, 10)]), '#5a6470', light=(12, -14), lw=8); on = opt and math.sin(t * 7) > -.3
        flat(ctx, P(('M', -316, -46), ('Q', -330, -240, -318, -424), ('Q', 0, -444, 318, -424), ('Q', 330, -240, 316, -46), ('Q', 0, -30, -316, -46), ('Z',)), '#7a1c24' if on else '#3a1218', lw=7)
        for yy in range(-410, -50, 24): line(ctx, [(-308, yy), (308, yy)], lw=3, c='#5a141c')
        if opt: text(ctx, opt, 0, -190, 170 if len(opt) < 8 else 110, '#ffd0c0' if on else '#c84a4a', font='Bangers', stroke=0, shadow=False)
        for q in range(5): flat(ctx, ellipse_path(-120 + q * 60, -12, 12, 12), ('#e84a3c', '#f4c03c', '#6ac07a')[int(q + t * 3) % 3], lw=4.5)
    elif k == 'car':
        c = opt or '#8a3a34'; b = math.sin(t * 22) * 3; ctx.translate(0, b)
        cel(ctx, P(('M', -230, -30), ('L', -240, -170), ('C', -230, -210, -90, -210, -90, -170), ('L', -80, -110), ('L', 90, -110), ('L', 110, -170), ('L', 230, -160), ('L', 240, -30), ('Z',)), c, light=(14, -14), lw=7)
        cel(ctx, P(('M', -220, -150), ('C', -200, -190, -100, -190, -100, -150), ('L', -96, -100), ('L', -214, -100), ('Z',)), '#5a3a30'); line(ctx, [(70, -110), (30, -230)], lw=14); line(ctx, [(70, -110), (30, -230)], lw=6, c='#e0b040'); cel(ctx, ellipse_path(26, -236, 16, 46, -.35), '#4a4454')
        cel(ctx, ellipse_path(236, -130, 26, 30), '#ffe49a', lw=6)
        ctx.translate(0, -b)
        for xx in (-150, 160):
            cel(ctx, ellipse_path(xx, -20, 78, 78), '#3a3444', lw=7); flat(ctx, ellipse_path(xx, -20, 56, 56), '#e8dcc6', lw=5)
            for q in range(5): a = t * 5 + q * 1.257; line(ctx, [(xx, -20), (xx + math.cos(a) * 54, -20 + math.sin(a) * 54)], lw=6)
            flat(ctx, ellipse_path(xx, -20, 13, 13), '#e0b040', lw=5)
    elif k == 'bicycle':
        for xx in (-150, 150):
            for w, c in ((22, INK), (9, '#8a8894')): ctx.new_sub_path(); ctx.arc(xx, 0, 108, 0, 7); ctx.set_source_rgb(*col(c)); ctx.set_line_width(w); ctx.stroke()
            for q in range(6): a = t * 4 + q * .5236; line(ctx, [(xx - math.cos(a) * 100, -math.sin(a) * 100), (xx + math.cos(a) * 100, math.sin(a) * 100)], lw=3, c='#5a5664')
        fr = [(-150, 0), (-50, -170), (110, -170), (0, 0), (-150, 0)]
        for w, c in ((26, INK), (13, '#d8323c')): line(ctx, fr, lw=w, c=c); line(ctx, [(-50, -170), (0, 0)], lw=w, c=c); line(ctx, [(150, 0), (104, -220), (150, -250)], lw=w, c=c); line(ctx, [(-50, -170), (-62, -214)], lw=w, c=c)
        cel(ctx, ellipse_path(-66, -222, 52, 18), '#4a3a34', lw=6)
    elif k == 'plane':
        cel(ctx, poly_path([(-260, 0), (200, -30), (260, 0), (200, 30)], smooth=True), '#c9ced5')
        cel(ctx, poly_path([(-40, -10), (80, -10), (-20, -150), (-80, -150)]), '#9aa0a8')
        cel(ctx, poly_path([(-230, -10), (-170, -10), (-230, -90), (-260, -90)]), '#9aa0a8')
    elif k == 'train':
        for i in range(5): flat(ctx, ellipse_path(190 - i * 80 - (t * 40) % 80, -400 - i * 30, 44 + i * 12, 36 + i * 9), '#e4e0e8', lw=5)
        c = opt or '#3a5a4a'
        cel(ctx, poly_path([(-360, -40), (-360, -300), (-150, -300), (-150, -40)]), c, light=(16, 0), lw=6); cel(ctx, poly_path([(-384, -330), (-130, -330), (-130, -296), (-384, -296)]), '#b8404a', lw=6); flat(ctx, poly_path([(-320, -260), (-200, -260), (-200, -170), (-320, -170)]), '#bfdde2', lw=5)
        cel(ctx, P(('M', -150, -220), ('L', 260, -220), ('Q', 300, -150, 260, -60), ('L', -150, -60), ('Z',)), c, light=(0, -26), lw=6); cel(ctx, poly_path([(160, -220), (150, -350), (234, -350), (222, -220)]), '#2a2638'); cel(ctx, ellipse_path(20, -224, 44, 34), '#e0b040')
        cel(ctx, poly_path([(260, -60), (370, 40), (240, 40)]), '#b8404a'); flat(ctx, ellipse_path(286, -170, 22, 26), '#ffe49a', lw=5)
        for xx, r in ((-300, 56), (-190, 56), (-50, 70), (100, 70), (220, 44)):
            cel(ctx, ellipse_path(xx, 40 - r + 26, r, r), '#4a4454', lw=7); a = t * 5
            for q in range(4): line(ctx, [(xx - math.cos(a + q * .785) * r * .8, 66 - r - math.sin(a + q * .785) * r * .8), (xx + math.cos(a + q * .785) * r * .8, 66 - r + math.sin(a + q * .785) * r * .8)], lw=5, c='#c8a868')
    elif k == 'sled':
        for y, c in ((26, INK), (14, '#a8683c')): curve(ctx, (-330, 40), (-100, 50), (200, 50), (330, -40), lw=y, c=c)
        for xx in (-240, -80, 80, 220): line(ctx, [(xx, 40), (xx + 10, -40)], lw=22); line(ctx, [(xx, 40), (xx + 10, -40)], lw=12, c='#a8683c')
        cel(ctx, poly_path([(-300, -30), (260, -30), (280, -62), (-300, -62)]), '#a8683c', lw=6); cel(ctx, poly_path([(-250, -62), (190, -62), (180, -200), (-240, -200)]), '#e8dcc6', light=(16, -14), lw=7)
        for xx in (-150, 90): line(ctx, [(xx, -62), (xx, -200)], lw=14, c='#7a5038')
        cel(ctx, ellipse_path(-30, -132, 48, 48), '#fffaf2', lw=5); flat(ctx, poly_path([(-42, -166), (-18, -166), (-18, -144), (4, -144), (4, -120), (-18, -120), (-18, -98), (-42, -98), (-42, -120), (-64, -120), (-64, -144), (-42, -144)]), '#d8323c', lw=4)
    elif k == 'raft':
        ctx.rotate(math.sin(t * 1.6) * .03); cel(ctx, P(('M', -260, -40), ('C', -300, 10, -280, 80, -210, 86), ('L', 210, 86), ('C', 280, 80, 300, 10, 260, -40), ('Q', 0, 0, -260, -40), ('Z',)), '#7a8a96', light=(10, -18), lw=7)
        for xx in range(-200, 220, 80): line(ctx, [(xx, -16), (xx + 8, 78)], lw=6); [line(ctx, [(xx - 8, y), (xx + 14, y)], lw=4) for y in (10, 34, 58)]
    elif k == 'gavel':
        cel(ctx, poly_path([(-120, -40), (60, -40), (60, 30), (-120, 30)]), '#6b4a33')
    elif k == 'lifeboat':
        ctx.rotate(math.sin(t * 1.8) * .05); cel(ctx, P(('M', -330, -60), ('Q', 0, 40, 330, -60), ('C', 310, 60, 220, 120, 160, 124), ('L', -160, 124), ('C', -220, 120, -310, 60, -330, -60), ('Z',)), '#f0e2c8', light=(12, -20), lw=7); curve(ctx, (-318, 0), (-150, 70), (150, 70), (318, 0), lw=7); curve(ctx, (-290, 50), (-150, 100), (150, 100), (290, 50), lw=5, c='#a8907c')
    elif k == 'dino':
        b = '#f2e6cc'
        def bone(pts, w=20):
            line(ctx, pts, lw=w + 12); line(ctx, pts, lw=w, c=b)
        n = 22; sp_ = [(-430 + i * 38, -150 - 130 * math.sin(max(0, min(1, (i - 1) / 17)) * math.pi) - (max(0, i - 15) ** 1.7) * 8) for i in range(n)]
        for i in range(7, 15): x, y = sp_[i]; curve(ctx, (x, y), (x - 26, y + 60), (x - 22, y + 110), (x + 6, y + 140), lw=20); curve(ctx, (x, y), (x - 26, y + 60), (x - 22, y + 110), (x + 6, y + 140), lw=9, c=b)
        for x, y in ((-150, -240), (110, -270)): bone([(x, y), (x + 30, y + 130), (x - 10, y + 240)], 26); bone([(x - 24, y + 246), (x + 50, y + 246)], 20)
        for i, (x, y) in enumerate(sp_): cel(ctx, ellipse_path(x, y, 16 + 10 * math.sin(i / n * math.pi), 14 + 8 * math.sin(i / n * math.pi)), b, light=(3, -4), lw=5)
        x, y = sp_[-1]; cel(ctx, P(('M', x - 26, y - 34), ('C', x + 40, y - 74, x + 120, y - 40, x + 170, y - 6), ('L', x + 160, y + 22), ('L', x + 20, y + 34), ('Z',)), b, light=(4, -8), lw=6); flat(ctx, ellipse_path(x + 44, y - 18, 16, 14), '#3a2a34', lw=4)
        for q in range(5): flat(ctx, poly_path([(x + 60 + q * 20, y + 28), (x + 74 + q * 20, y + 26), (x + 67 + q * 20, y + 46)]), '#ffffff', lw=3.5)
    elif k == 'wire':
        for xx in (-520, -180, 180, 520):
            cel(ctx, poly_path([(xx - 14, 40), (xx + 14, 40), (xx + 10, -560), (xx - 10, -560)]), '#8a5a3c', light=(8, 0), lw=6); cel(ctx, poly_path([(xx - 76, -520), (xx + 76, -520), (xx + 76, -496), (xx - 76, -496)]), '#8a5a3c', lw=6)
            for q in (-60, 60): cel(ctx, ellipse_path(xx + q, -534, 11, 15), '#a8dcf0', lw=5)
        for q in (-60, 60):
            for a in (-860, -520, -180, 180, 520): curve(ctx, (a + q, -540), (a + q + 110, -470), (a + q + 230, -470), (a + q + 340, -540), lw=5)
        sx = ((t * 620) % 1500) - 750; ctx.translate(sx, -510); ctx.rotate(t * 9)
        for r, c in ((56, '#f8a03c'), (34, '#fff4a8')): flat(ctx, poly_path([(math.cos(i * .628) * (r if i % 2 else r * .42), math.sin(i * .628) * (r if i % 2 else r * .42)) for i in range(10)]), c, lw=5 if r > 40 else .1)
    elif k == 'medal':
        flat(ctx, poly_path([(-30, -120), (30, -120), (30, -40), (-30, -40)]), '#c62828', lw=4)
        flat(ctx, ellipse_path(0, 0, 60, 60), '#f1b53a', lw=5)
        flat(ctx, poly_path([(0, -35), (10, -10), (35, -8), (15, 8), (22, 32), (0, 18), (-22, 32), (-15, 8), (-35, -8), (-10, -10)]), '#f8d878', lw=3)
    elif k == 'clock':
        flat(ctx, ellipse_path(0, 0, 140, 140), '#fbf8f0', lw=10)
        a = t * 2
        line(ctx, [(0, 0), (math.sin(a) * 100, -math.cos(a) * 100)], lw=8); line(ctx, [(0, 0), (math.sin(a / 12) * 60, -math.cos(a / 12) * 60)], lw=10)
    elif k == 'ruins':
        for i, (xx, hh) in enumerate(((-420, 260), (-250, 160), (-70, 330), (120, 210), (290, 380), (440, 200))):
            cel(ctx, P(('M', xx - 86, 10), ('L', xx - 86, -hh), ('L', xx - 50, -hh - 44), ('L', xx - 24, -hh + 6), ('L', xx + 16, -hh - 30), ('L', xx + 44, -hh + 30), ('L', xx + 86, -hh - 8), ('L', xx + 86, 10), ('Z',)), ('#6a5a62', '#7c6a6c')[i % 2], light=(16, -8), lw=6); flat(ctx, P(('M', xx - 24, -hh * .35), ('L', xx - 24, -hh * .6), ('Q', xx, -hh * .75, xx + 24, -hh * .6), ('L', xx + 24, -hh * .35), ('Z',)), '#3a2a34', lw=5)
    elif k == 'island':
        cel(ctx, P(('M', -460, 20), ('C', -380, -70, -260, -90, -210, -170), ('L', -130, -150), ('L', -60, -270), ('L', 20, -210), ('L', 90, -240), ('C', 160, -120, 320, -90, 460, 20), ('Z',)), '#7c7488', light=(24, -10), lw=7)
        for a in (((-60, -240), (-80, -120)), ((30, -190), (50, -90)), ((-200, -140), (-220, -60)), ((150, -100), (180, -30))): line(ctx, a, lw=6, c='#4a4258')
    elif k == 'iceblock':
        cel(ctx, P(('M', -320, 0), ('L', -290, -170), ('L', -170, -270), ('L', -60, -210), ('L', 40, -300), ('L', 190, -200), ('L', 310, 0), ('Z',)), '#eaf6fc', shade='#9cc8e0', light=(26, -14), lw=7); line(ctx, [(-170, -260), (-150, -150), (-200, -60)], lw=5, c='#8cbcd8'); line(ctx, [(40, -290), (60, -160), (20, -50)], lw=5, c='#8cbcd8')
    elif k == 'hydrant':
        cel(ctx, poly_path([(-40, 0), (-40, -120), (40, -120), (40, 0)], smooth=False), '#c62828')
        cel(ctx, ellipse_path(0, -125, 48, 28), '#c62828')
    elif k == 'ballot':
        cel(ctx, poly_path([(-160, 0), (-160, -200), (160, -200), (160, 0)]), '#efe6d6')
        flat(ctx, poly_path([(-80, -200), (80, -200), (80, -185), (-80, -185)]), INK, ink=False)
    elif k == 'phone':
        cel(ctx, P(('M', -130, 0), ('C', -130, -90, -80, -120, -70, -130), ('L', 70, -130), ('C', 80, -120, 130, -90, 130, 0), ('Z',)), '#c8323c', light=(12, -12), lw=7); cel(ctx, ellipse_path(0, -58, 48, 44), '#f6ede0', lw=5); flat(ctx, ellipse_path(0, -58, 18, 16), '#c8323c', lw=4)
        for q in range(8): flat(ctx, ellipse_path(math.cos(q * .785) * 33, -58 + math.sin(q * .785) * 30, 6, 6), '#4a4454', ink=False)
        cel(ctx, P(('M', -150, -130), ('C', -160, -190, -90, -190, -80, -160), ('L', 80, -160), ('C', 90, -190, 160, -190, 150, -130), ('L', 90, -128), ('L', 76, -142), ('L', -76, -142), ('L', -90, -128), ('Z',)), '#d84650', light=(8, -10), lw=7)
    elif k == 'post':
        cel(ctx, P(('M', -95, 420), ('L', -90, -330), ('Q', 0, -372, 95, -330), ('L', 100, 420), ('Z',)), '#a8784c', light=(26, -6), lw=8); cel(ctx, ellipse_path(2, -338, 92, 26), '#c89a68', lw=6)
        for a in ((-50, -280, 300), (30, -200, 380), (62, -300, 200)): curve(ctx, (a[0], a[1]), (a[0] + 12, a[1] + 100), (a[0] - 10, a[1] + 220), (a[0] + 4, a[2]), lw=5, c='#7a5234')
        for q, ch in enumerate(opt or ''): text(ctx, ch, 0, -236 + q * 78, 84, '#3a2018', font='Bangers', stroke=0, shadow=False)
    elif k == 'rock':
        cel(ctx, P(('M', -250, 0), ('C', -270, -90, -210, -190, -110, -200), ('L', 20, -230), ('L', 160, -190), ('C', 250, -140, 260, -60, 240, 0), ('Z',)), '#9a90a0', light=(20, -18), lw=7)
        for a in (((-120, -160), (-60, -110), (-80, -60)), ((60, -180), (90, -120), (150, -110)), ((-10, -90), (40, -50))): line(ctx, a, lw=6, c='#6a6078')
    elif k == 'eiffel':
        c = opt or '#9a7456'
        cel(ctx, P(('M', -250, 0), ('C', -170, -260, -66, -440, -36, -880), ('L', 36, -880), ('C', 66, -440, 170, -260, 250, 0), ('L', 142, 0), ('C', 110, -190, -110, -190, -142, 0), ('Z',)), c, light=(16, 0), lw=8)
        prof = lambda y: 36 + 214 * (1 - y / 880) ** 2.3
        ctx.save(); P(('M', -250, 0), ('C', -170, -260, -66, -440, -36, -880), ('L', 36, -880), ('C', 66, -440, 170, -260, 250, 0), ('L', 142, 0), ('C', 110, -190, -110, -190, -142, 0), ('Z',))(ctx); ctx.clip()
        for q in range(15):
            y0, y1 = q * 60, q * 60 + 60; a, b = prof(min(880, y0)), prof(min(880, y1)); line(ctx, [(-a, -y0), (b, -y1)], lw=6, c=shade(c, .5)); line(ctx, [(a, -y0), (-b, -y1)], lw=6, c=shade(c, .5))
        ctx.restore()
        for y, w_ in ((236, 160), (460, 98), (846, 54)): cel(ctx, poly_path([(-w_, -y), (w_, -y), (w_ - 10, -y - 34), (-w_ + 10, -y - 34)]), lite(c, .14), light=(0, -8), lw=7)
        cel(ctx, P(('M', -26, -880), ('Q', 0, -960, 26, -880), ('Z',)), c, lw=6); line(ctx, [(0, -920), (0, -1010)], lw=8)
    elif k == 'parachute':
        ctx.rotate(math.sin(t * 1.4) * .09)
        for x_ in (-250, -90, 90, 250): line(ctx, [(x_, -330), (0, 10)], lw=5)
        cel(ctx, P(('M', -290, -330), ('C', -290, -640, 290, -640, 290, -330), ('Q', 220, -376, 148, -330), ('Q', 74, -376, 0, -330), ('Q', -74, -376, -148, -330), ('Q', -220, -376, -290, -330), ('Z',)), '#e8dcc4', light=(20, -26), lw=8)
        for x_ in (-148, 0, 148): curve(ctx, (x_, -332), (x_ * .9, -450), (x_ * .5, -540), (0, -560), lw=5, c='#a89a88')
        R.limb(ctx, ((-14, 120), (-34, 180), (-26, 236)), 40, '#2a2a36', w2=30); R.limb(ctx, ((18, 120), (44, 170), (64, 220)), 40, '#2a2a36', w2=30)
        cel(ctx, P(('M', -46, 10), ('L', 46, 10), ('L', 42, 140), ('L', -42, 140), ('Z',)), '#2a2a36', light=(8, -6), lw=7); flat(ctx, P(('M', -8, 14), ('L', 10, 14), ('L', 6, 80), ('L', -4, 80), ('Z',)), '#14141c', lw=3)
        cel(ctx, ellipse_path(0, -26, 42, 42), '#3a3440', light=(8, -8), lw=7)
        for q in (-1, 1): cel(ctx, P(('M', q * 38, -44), ('L', q * 36, -88), ('L', q * 8, -64), ('Z',)), '#3a3440', lw=6); flat(ctx, ellipse_path(q * 15, -30, 8, 10), '#f2c23c', lw=4)
        cel(ctx, P(('M', 50, 90), ('C', 120, 80, 140, 190, 90, 206), ('C', 40, 210, 20, 140, 50, 90), ('Z',)), '#c8b48a', light=(8, -8), lw=6); text(ctx, '$', 80, 172, 60, '#3a6a3a', font='Bangers', stroke=0, shadow=False)
    elif k == 'bunny':
        o = opt or {}; c = o.get('c', '#d8b890'); ph = t * o.get('sp', 7) + o.get('ph', 0); h = max(0, math.sin(ph)); ctx.translate(0, -h * 90); ctx.rotate(-.18 * math.cos(ph) if o.get('sp', 7) else 0)
        if o.get('flip'): ctx.scale(-1, 1)
        cel(ctx, ellipse_path(-118, -60, 30, 28), '#fff8ec', lw=6); cel(ctx, ellipse_path(-66, -8, 58, 24), c, lw=6)
        cel(ctx, P(('M', -120, -30), ('C', -130, -130, -20, -140, 40, -100), ('C', 80, -60, 70, 0, 20, 6), ('L', -80, 6), ('Q', -116, 0, -120, -30), ('Z',)), c, light=(8, -12), lw=7)
        for x_, a_ in ((40, -.34), (70, -.08)): ctx.save(); ctx.translate(x_, -150); ctx.rotate(a_ - h * .3); cel(ctx, ellipse_path(0, -56, 20, 66), c, lw=6); flat(ctx, ellipse_path(2, -52, 9, 44), '#f0a8a8', ink=False); ctx.restore()
        cel(ctx, ellipse_path(70, -112, 62, 54), c, light=(8, -10), lw=7); flat(ctx, ellipse_path(100, -92, 30, 24), '#fff4e2', ink=False)
        flat(ctx, ellipse_path(84, -126, 12, 15), INK, ink=False); flat(ctx, ellipse_path(88, -131, 4, 5), '#ffffff', ink=False); flat(ctx, ellipse_path(128, -108, 9, 7), '#e07a86', lw=4); line(ctx, [(74, -152), (102, -144)], lw=6)
        cel(ctx, ellipse_path(40, 2, 30, 16), c, lw=6)
    elif k == 'bunnies':
        rnd = random.Random(4); cs = ('#d8b890', '#a8866a', '#f0e4d0', '#8a8690', '#c89a68')
        L_ = sorted([(rnd.uniform(-560, 560), rnd.uniform(-60, 520), i) for i in range(opt or 22)], key=lambda v: v[1])
        for x_, y_, i in L_: prop(ctx, 'bunny', x_, y_, .8 + (y_ + 60) / 900, t, opt=dict(c=cs[i % 5], ph=i * 1.7, flip=i % 3 == 0, sp=8))
    elif k == 'steeltank':
        c = '#8a5a44'; body = P(('M', -330, 0), ('L', -330, -640), ('L', 330, -640), ('L', 330, 0), ('Z',)); cel(ctx, body, c, light=(50, 0), lw=9)
        ctx.save(); body(ctx); ctx.clip()
        for q in range(1, 6): line(ctx, [(-340, -q * 108), (340, -q * 108)], lw=6, c=shade(c, .5)); [flat(ctx, ellipse_path(-316 + r * 42, -q * 108 + 14, 5, 5), shade(c, .5), ink=False) for r in range(16)]
        for q in range(6):
            for r in range(3): line(ctx, [(-330 + r * 220 + (110 if q % 2 else 0), -q * 108), (-330 + r * 220 + (110 if q % 2 else 0), -q * 108 - 108)], lw=5, c=shade(c, .5))
        if opt == 'leak':
            for x_, y_, L in ((-180, -432, 210), (60, -540, 300), (210, -324, 180), (-60, -216, 130)):
                e = L * (.75 + .25 * math.sin(t * .8 + x_)); flat(ctx, P(('M', x_ - 14, -(-y_)), ('L', x_ + 14, y_), ('L', x_ + 11, y_ + e), ('C', x_ + 22, y_ + e + 34, x_ - 22, y_ + e + 34, x_ - 11, y_ + e), ('Z',)), '#3a1c14', lw=4)
        ctx.restore(); cel(ctx, P(('M', -350, -640), ('Q', 0, -770, 350, -640), ('Z',)), dark(c, .12), light=(20, -12), lw=9)
    elif k == 'jet':
        ctx.rotate(-.06); 
        cel(ctx, P(('M', -420, -60), ('L', -520, -270), ('L', -430, -270), ('L', -290, -90), ('Z',)), '#c8323a', light=(8, -6), lw=8)
        cel(ctx, P(('M', -450, -20), ('C', -300, -100, 200, -110, 360, -90), ('C', 460, -76, 500, -30, 500, -6), ('C', 480, 40, 300, 60, 100, 60), ('L', -260, 56), ('Q', -400, 30, -450, -20), ('Z',)), '#e8ecf2', light=(6, -30), lw=9)
        flat(ctx, P(('M', -430, -8), ('L', 490, -14), ('L', 494, 6), ('L', -404, 14), ('Z',)), '#c8323a', ink=False)
        for q in range(15): flat(ctx, ellipse_path(-240 + q * 42, -44, 11, 14), '#ffe49a', lw=4)
        flat(ctx, P(('M', 400, -76), ('L', 456, -52), ('L', 430, -36), ('L', 392, -44), ('Z',)), '#5a7a9a', lw=5)
        cel(ctx, P(('M', 60, 30), ('L', -160, 190), ('L', -80, 196), ('L', 190, 40), ('Z',)), '#b8c0cc', light=(6, -8), lw=8); cel(ctx, P(('M', -330, -86), ('L', -180, -96), ('L', -180, -42), ('L', -330, -36), ('Z',)), '#c8d0da', lw=7)
        cel(ctx, P(('M', -330, 44), ('L', -290, 50), ('L', -410, 180), ('L', -450, 166), ('Z',)), '#8a93a2', lw=7)
        for q in range(4): line(ctx, [(-344 - q * 28, 74 + q * 28), (-312 - q * 28, 80 + q * 28)], lw=5)
    elif k == 'cash':
        for i, (x_, y_) in enumerate(((-190, 0), (10, 0), (210, 0), (-90, -86), (110, -86), (10, -172))):
            cel(ctx, poly_path([(x_ - 96, y_), (x_ + 96, y_), (x_ + 96, y_ - 78), (x_ - 96, y_ - 78)]), '#9ac08a', light=(8, -10), lw=7)
            for q in range(1, 5): line(ctx, [(x_ - 90, y_ - q * 15), (x_ + 90, y_ - q * 15)], lw=3, c='#6a9060')
            flat(ctx, poly_path([(x_ - 26, y_), (x_ + 26, y_), (x_ + 26, y_ - 78), (x_ - 26, y_ - 78)]), '#f4ecd4', lw=5); text(ctx, '$', x_, y_ - 18, 58, '#3a6a3a', font='Bangers', stroke=0, shadow=False)
    elif k == 'cake':
        for w_, y_, h_ in ((170, 0, 110), (124, -110, 100), (80, -210, 90)):
            cel(ctx, poly_path([(-w_, y_), (w_, y_), (w_, y_ - h_), (-w_, y_ - h_)]), '#fff4e6', light=(20, -8), lw=7)
            flat(ctx, P(('M', -w_, y_ - h_), ('L', w_, y_ - h_), *[('Q', w_ - (q + .5) * w_ / 3, y_ - h_ + 56, w_ - (q + 1) * w_ / 3, y_ - h_ + 14) for q in range(6)], ('Z',)), '#f4a8b8', lw=5)
        flat(ctx, ellipse_path(0, -322, 24, 24), '#d8323c', lw=6)
    elif k == 'tarts':
        cel(ctx, ellipse_path(0, 10, 330, 46), '#c8ccd6', light=(8, -10), lw=8)
        for r, n_ in ((0, 5), (1, 4), (2, 3), (3, 2)):
            for q in range(n_): x_ = (q - (n_ - 1) / 2) * 118; y_ = -r * 66; cel(ctx, P(('M', x_ - 58, y_ - 44), ('L', x_ + 58, y_ - 44), ('L', x_ + 42, y_), ('L', x_ - 42, y_), ('Z',)), '#e0a458', light=(6, -5), lw=6); cel(ctx, ellipse_path(x_, y_ - 46, 58, 20), '#c8284a', light=(5, -5), lw=6)
    elif k == 'note':
        ctx.rotate(-.05); cel(ctx, poly_path([(-400, -220), (400, -220), (400, 220), (-400, 220)]), '#ecdcb0', light=(8, -10), lw=9); pp = poly_path([(-370, -190), (370, -190), (370, 190), (-370, 190)]); pp(ctx); ctx.set_source_rgb(*hexc('#5a7a5a')); ctx.set_line_width(8); ctx.stroke()
        for q, (w_, sz) in enumerate(opt or (('BANK OF POYAIS', 100), ('ONE DOLLAR', 130))): text(ctx, w_, 0, -70 + q * 150, sz, '#3a5a44', font='Bangers', stroke=0, shadow=False)
        for x_ in (-320, 320): flat(ctx, ellipse_path(x_, 150, 26, 26), '#c8a040', lw=5)
    elif k == 'badge':
        cel(ctx, ellipse_path(0, 0, 330, 330), '#c8323a', light=(16, -16), lw=10); cel(ctx, ellipse_path(0, 0, 280, 280), '#f4ecdc', lw=8)
        b_ = '#6a4430'
        for q in (-1, 1): cel(ctx, ellipse_path(q * 80 - 50, -176, 36, 36), b_, lw=8)
        R.limb(ctx, ((-90, 110), (-110, 170), (-120, 220)), 74, b_, w2=60); R.limb(ctx, ((0, 110), (30, 170), (30, 220)), 74, b_, w2=60)
        cel(ctx, ellipse_path(-50, 60, 116, 124), b_, light=(10, -12), lw=9); cel(ctx, ellipse_path(-50, -110, 108, 92), b_, light=(10, -10), lw=9); cel(ctx, ellipse_path(0, -86, 52, 40), '#d8b08a', lw=7); flat(ctx, ellipse_path(34, -104, 17, 13), INK, ink=False); flat(ctx, ellipse_path(-30, -136, 10, 13), INK, ink=False); flat(ctx, ellipse_path(16, -140, 9, 12), INK, ink=False)
        ctx.save(); ctx.translate(90, 30); ctx.rotate(.35); cel(ctx, P(('M', -44, 130), ('L', -44, -60), ('C', -44, -130, -10, -170, 0, -186), ('C', 10, -170, 44, -130, 44, -60), ('L', 44, 130), ('Z',)), '#d8a440', light=(12, 0), lw=8); line(ctx, [(-44, 80), (44, 80)], lw=7); line(ctx, [(-44, -50), (44, -50)], lw=7); ctx.restore()
        R.limb(ctx, ((-40, 20), (40, 90), (130, 60)), 60, b_, w2=54)
    elif k == 'bigstar':
        r_ = 1 + .06 * math.sin(t * 3)
        for q, a_ in ((230, .14), (160, .22)): ctx.set_source_rgba(1, .95, .7, a_); ctx.arc(0, 0, q * r_, 0, 7); ctx.fill()
        cel(ctx, poly_path([(math.sin(i * math.pi / 8) * (170 if i % 4 == 0 else 96 if i % 2 == 0 else 44) * r_, -math.cos(i * math.pi / 8) * (170 if i % 4 == 0 else 96 if i % 2 == 0 else 44) * r_) for i in range(16)]), '#fff2b0', light=(5, -5), lw=6)
    elif k == 'pit':
        cel(ctx, ellipse_path(0, 0, 250, 66), '#7a5a40', lw=8); flat(ctx, ellipse_path(0, 8, 210, 48), '#2a1a18', lw=6)
    elif k == 'mooring':
        for x_ in (-300, 0, 300): cel(ctx, poly_path([(x_ - 130, 0), (x_, -190), (x_ + 130, 0)]), opt or '#e8dcc0', light=(14, -6), lw=7); flat(ctx, poly_path([(x_ - 36, 0), (x_, -100), (x_ + 36, 0)]), '#5a4a44', lw=5)
    elif k == 'door':
        cel(ctx, poly_path([(-230, 0), (-230, -860), (230, -860), (230, 0)]), '#f0e6d4', light=(16, -10), lw=8); cel(ctx, poly_path([(-180, 0), (-180, -800), (180, -800), (180, 0)]), '#2f6e5a', light=(14, -10), lw=8)
        for x_ in (-92, 92):
            for y_ in (-60, -430): flat(ctx, poly_path([(x_ - 62, y_), (x_ + 62, y_), (x_ + 62, y_ - 300), (x_ - 62, y_ - 300)]), '#265a4a', lw=6)
        flat(ctx, ellipse_path(130, -390, 18, 18), '#e0b040', lw=6); text(ctx, '54', 0, -745, 90, '#f4d078', font='Bangers', stroke=5, shadow=False)
        q = abs(math.sin(t * 9)) if t % 1.8 < .8 else 0; cel(ctx, ellipse_path(0, -560 + q * 26, 34, 40), '#e0b040', lw=7)
    elif k == 'poster':
        cel(ctx, poly_path([(-330, -520), (330, -540), (344, 420), (-320, 440)]), '#ecd6a4', light=(10, -10), lw=9)
        for q, (w_, sz) in enumerate((('WANTED', 190), ('YOUNG, SKINNY,', 96), ('WIRY FELLOWS', 96), ('ORPHANS PREFERRED', 84))): text(ctx, w_, 6, -340 + (0, 160, 270, 390)[q], sz, '#4a2c20', font='Bangers', stroke=0, shadow=False)
        for q in range(3): line(ctx, [(-220, 130 + q * 52), (230, 122 + q * 52)], lw=9, c='#a88a5c')
        p_ = min(1, max(0, (t - 2.4) / .18))
        if p_ > 0: ctx.save(); ctx.translate(20, 190); ctx.rotate(-.2); ctx.scale(2 - p_, 2 - p_); cel(ctx, poly_path([(-310, -80), (310, -80), (310, 80), (-310, 80)]), '#d8323c', light=(5, -6), lw=9); text(ctx, 'PROBABLY FAKE', 0, 40, 112, '#fff4e0', font='Bangers', stroke=0, shadow=False); ctx.restore()
    elif k == 'ruler':
        cel(ctx, poly_path([(-60, 0), (-60, -760), (60, -760), (60, 0)]), '#e8b860', light=(14, 0), lw=7)
        for q in range(1, 25): line(ctx, [(60, -q * 30), (60 - (60 if q % 4 == 0 else 28), -q * 30)], lw=5)
        for q in range(1, 7): text(ctx, str(q), -24, -q * 120 + 22, 62, '#3a2018', font='Bangers', stroke=0, shadow=False)
    elif k == 'perch':
        for w, c in ((34, INK), (20, '#a8683c')): line(ctx, [(0, 0), (0, 420)], lw=w, c=c); line(ctx, [(-190, 0), (190, 0)], lw=w, c=c)
        cel(ctx, ellipse_path(0, 430, 130, 30), '#8a5030', lw=7)
    elif k == 'speech':
        for q in range(3): cel(ctx, poly_path([(-250 + q * 14, -420 + q * 12), (190 + q * 14, -440 + q * 12), (214 + q * 14, 190 + q * 12), (-226 + q * 14, 210 + q * 12)]), '#f8f0de', light=(8, -8), lw=7)
        for q in range(9): line(ctx, [(-180, -330 + q * 54), (180 - (q % 3) * 50, -344 + q * 54)], lw=8, c='#a89aa0')
        for r, c in ((66, '#6a4a3a'), (46, '#c89a68'), (34, '#241a20')): flat(ctx, blob(20, -80, r, r, 9, .16, 4), c, lw=5)
        cel(ctx, P(('M', 60, 120), ('C', 60, 60, 340, 40, 360, 100), ('C', 380, 170, 350, 220, 220, 226), ('C', 100, 232, 60, 190, 60, 120), ('Z',)), '#7a8a9a', light=(10, -14), lw=8); curve(ctx, (66, 130), (160, 150), (270, 140), (360, 112), lw=6); flat(ctx, blob(230, 170, 24, 22, 8, .2, 2), '#241a20', lw=6)
    ctx.restore()

def map_bg(ctx, labels=(), pin=None, route=None, t=0.0, water='#7bbed3', land='#e9d19e', seed=1, shape='coast'):
    flat(ctx, lambda c: c.rectangle(-W, -H, W * 3, H * 3), water, ink=False)
    rnd = random.Random(seed)
    if shape == 'coast':
        pts = [(-100, -100), (700, -100), (620, 300), (720, 600), (560, 900), (640, 1250), (480, 1600), (560, 2100), (-100, 2100)]
        cel(ctx, poly_path(pts, smooth=True), land, light=(0, 0))
        pts2 = [(1200, 400), (900, 520), (860, 900), (960, 1300), (880, 1700), (1200, 1900)]
        cel(ctx, poly_path(pts2, smooth=True), land, light=(0, 0))
    elif shape == 'island':
        cel(ctx, blob(W / 2, H / 2, 300, 420, 12, 0.18, seed), land, light=(0, 0))
    elif shape == 'continent':
        cel(ctx, blob(W / 2, H / 2, 620, 900, 16, 0.15, seed), land, light=(0, 0))
        for i in range(4):
            flat(ctx, blob(rnd.uniform(200, 880), rnd.uniform(400, 1500), 60, 40, 8, 0.2, i), water, lw=4)
    elif shape == 'sea':
        cel(ctx, poly_path([(-100, -100), (1180, -100), (1180, 300), (700, 450), (300, 380), (-100, 500)], smooth=True), land, light=(0, 0))
        cel(ctx, poly_path([(-100, 1500), (400, 1400), (800, 1550), (1180, 1450), (1180, 2100), (-100, 2100)], smooth=True), land, light=(0, 0))
    # light paper texture lines
    for i in range(6):
        line(ctx, [(rnd.uniform(0, W), rnd.uniform(0, H)), (rnd.uniform(0, W), rnd.uniform(0, H))], lw=2, c=mix(hexc(land), (0, 0, 0), 0.08))
    if route:
        (x0, y0), (x1, y1) = route
        prog = min(1, t / 2.0)
        xm, ym = x0 + (x1 - x0) * prog, y0 + (y1 - y0) * prog
        ctx.set_dash([24, 18]); line(ctx, [(x0, y0), (xm, ym)], lw=9, c='#c8323a'); ctx.set_dash([])
    for (s, x, y) in labels:
        sz = min(66, 66 * (W * 0.7) / max(1, text_width(ctx, s.upper(), 66, 'Bangers')))
        xx = min(max(x, text_width(ctx, s.upper(), sz, 'Bangers') / 2 + 90), W - text_width(ctx, s.upper(), sz, 'Bangers') / 2 - 90)
        text(ctx, s.upper(), xx, y, sz, '#6b5038', font='Bangers', stroke=0, shadow=False)
    if pin:
        bounce = abs(math.sin(min(t, 1.2) * 5)) * 30 * max(0, 1 - t)
        prop(ctx, 'map_pin', pin[0], pin[1] - bounce, 1.4)


def spaceship(ctx, t=0.0):
    """Inside a small 1960s space capsule: two windows onto the stars and a wall of dials."""
    grad(ctx, '#5a6478', '#343b4c', 0, H, '#49536a')
    for x0 in (70, 590):
        for g_, c in ((30, '#8a94a6'), (0, '#141230')):
            q = P(('M', x0 - g_, 420 - g_), ('Q', x0 + 210, 360 - g_, x0 + 420 + g_, 420 - g_), ('L', x0 + 380 + g_, 800 + g_), ('Q', x0 + 210, 840 + g_, x0 + 40 - g_, 800 + g_), ('Z',))
            if g_: cel(ctx, q, c, light=(8, -10), lw=9)
            else:
                ctx.save(); q(ctx); ctx.clip(); grad(ctx, '#141230', '#2f2c5c', 380, 840); stars(ctx, 5, 160); flat(ctx, ellipse_path(540, 1500, 900, 800), '#4a9ac8', lw=7); flat(ctx, ellipse_path(400 + x0 * .4, 790, 120, 40), '#7ab070', lw=5); ctx.restore(); q(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    cel(ctx, poly_path([(-40, 930), (W + 40, 930), (W + 40, H + 40), (-40, H + 40)]), '#6a7488', light=(0, -12), lw=9); rnd = random.Random(4)
    for r in range(6):
        for c in range(9):
            x, y = 70 + c * 118, 1010 + r * 130; k = rnd.random()
            if k < .4: cel(ctx, ellipse_path(x, y, 38, 38), '#f4ecd8', lw=6); line(ctx, [(x, y), (x + math.cos(c + r) * 26, y + math.sin(c + r) * 26)], lw=6, c='#c8323a')
            elif k < .7: cel(ctx, ellipse_path(x, y, 20, 20), rnd.choice(('#e84a3c', '#f4c03c', '#6ac07a')), lw=6)
            else: cel(ctx, poly_path([(x - 30, y - 24), (x + 30, y - 24), (x + 30, y + 24), (x - 30, y + 24)]), '#2a3040', lw=6); line(ctx, [(x, y), (x + 8, y - 34)], lw=12, c='#e8ecf2')
    for x in (30, 540, 1050):
        for y in range(60, 900, 120): flat(ctx, ellipse_path(x, y, 9, 9), '#2e3444', ink=False)


def like_follow(ctx, x, y, t):
    """End card: a beating heart that fills in, then a follow button that gets tapped."""
    def pp(u): u = max(0, min(1, u / .28)); return (1 - (1 - u) ** 3) * (1 + .25 * math.sin(u * math.pi))
    liked, done = t > .55, t > 1.35; k = pp(t) * (1 + (.22 * math.exp(-(t - .55) * 6) * math.cos((t - .55) * 14) if liked else 0) + .03 * math.sin(t * 9))
    if k > 0:
        ctx.save(); ctx.translate(x - 325, y); ctx.scale(k * 1.02, k * 1.02); h = P(('M', 0, 82), ('C', -150, -10, -96, -104, -34, -84), ('C', -12, -76, 0, -58, 0, -48), ('C', 0, -58, 12, -76, 34, -84), ('C', 96, -104, 150, -10, 0, 82), ('Z',))
        h(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(34); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke(); cel(ctx, h, '#ff3f5e' if liked else '#ffffff', light=(8, -10), lw=6)
        if liked: flat(ctx, ellipse_path(-38, -48, 17, 11, -.6), '#ffc4cc', ink=False)
        ctx.restore()
        if liked and t < 1.6:
            for i in range(8): a = i * math.pi / 4 + .3; r = 100 + 150 * (1 - math.exp(-(t - .55) * 4)); ctx.set_source_rgba(1, .45, .55, max(0, 1 - (t - .55))); ctx.arc(x - 325 + math.cos(a) * r, y + math.sin(a) * r, 11, 0, 7); ctx.fill()
    k = pp(t - .3) * (1 - .12 * math.exp(-((t - 1.35) / .09) ** 2))
    if k > 0:
        ctx.save(); ctx.translate(x + 118, y); ctx.scale(k, k); q = lambda c: (c.new_sub_path(), c.arc(222, 0, 74, -math.pi / 2, math.pi / 2), c.arc(-222, 0, 74, math.pi / 2, 3 * math.pi / 2), c.close_path())
        q(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.stroke(); cel(ctx, q, '#3cc47c' if done else '#ff3f5e', light=(4, -10), lw=6); text(ctx, ('SUBSCRIBED!' if done else 'SUBSCRIBE') if WIDE else 'FOLLOWED!' if done else '+ FOLLOW', 0, 36 - 6 * WIDE, 86 if WIDE else 104, '#ffffff', font='Bangers', stroke=0, shadow=False); ctx.restore()
