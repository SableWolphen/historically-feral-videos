"""Historically Feral character rig, in the look of comic videos 01 to 05.

Original furry comic characters: jagged fur silhouettes, long expressive
muzzles, cel shading with a mauve shadow, full bodies with jointed arms,
fingers, legs and swishing tails. Everything is a function of time, so the
characters breathe, blink, gesture and sway instead of being a still picture.

Local units: origin at the base of the neck, faces +x. Head top is about -330,
feet are at FOOT.
"""
import math, random
import cairo
from draw import (INK, hexc, mix, col, cel as _cel, flat, line, curve, ellipse_path, poly_path, blob,
                  SPECIES, draw_held)

FOOT = 760
HS = 1.0            # head scale
OUT = 8.0            # outline width
SHADOW = (0.46, 0.16, 0.36)

def shade(c, k=0.34):
    c = col(c)
    lum = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
    if lum < 0.2: return tuple(x * 0.62 for x in c)
    if lum < 0.42: k = k * (lum - 0.12) / 0.36
    return tuple(max(0, x) for x in mix(tuple(x * 0.86 for x in c), SHADOW, k))

def fold(c): return mix(shade(c, .5), (.13, .07, .16), .55)
def lite(c, k=0.18): return mix(col(c), (1, 1, 1), k)
def dark(c, k=0.2): return mix(col(c), (0.08, 0.04, 0.10), k)

def cel(ctx, path, c, light=(12, -13), lw=OUT, sh=None):
    _cel(ctx, path, col(c), shade=sh or shade(c), light=light, lw=lw)

def P(*segs):
    """Path from segments: ('M',x,y) ('L',x,y) ('C',x1,y1,x2,y2,x,y) ('Q',cx,cy,x,y) ('Z',)"""
    def p(ctx):
        for s in segs:
            k = s[0]
            if k == 'M': ctx.move_to(s[1], s[2])
            elif k == 'L': ctx.line_to(s[1], s[2])
            elif k == 'C': ctx.curve_to(*s[1:])
            elif k == 'Q':
                x0, y0 = ctx.get_current_point(); cx, cy, x, y = s[1:]
                ctx.curve_to(x0 + (cx - x0) * 2 / 3, y0 + (cy - y0) * 2 / 3, x + (cx - x) * 2 / 3, y + (cy - y) * 2 / 3, x, y)
            elif k == 'Z': ctx.close_path()
    return p

def jag(pts, bow=5):
    """Fur zigzag through pts as slightly bowed strokes (tips are every other point)."""
    out = []
    for i in range(1, len(pts)):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
        s = bow if i % 2 else -bow
        out.append(('Q', (x0 + x1) / 2 - dy / L * s, (y0 + y1) / 2 + dx / L * s, x1, y1))
    return out

def rot(x, y, a, cx=0, cy=0):
    c, s = math.cos(a), math.sin(a); x -= cx; y -= cy
    return cx + x * c - y * s, cy + x * s + y * c


# ------------------------------------------------------------------ species tuning
EYES = dict(fox='#d99a1c', wolf='#4aa3c7', husky='#4fb0e0', shiba='#8a5420', coyote='#c98a1c', jackal='#b8801c', dog='#8a5a2b',
            retriever='#7a4a22', bulldog='#7a5230', greyhound='#6a8a5a', basset='#7a4a22', poodle='#5a4632', terrier='#7a4a22',
            akita='#7a4a22', lab='#b8782c', hyena='#c9801c', cat='#5aa84a', lynx='#c9a01c', panther='#e8c023', lion='#c9801c',
            tiger='#c9a01c', cheetah='#c9801c', bear='#7a4a22', polarbear='#4a6a8a', panda='#5a3a22', badger='#4a7a9a',
            raccoon='#6a9a4a', tanuki='#8a5a2b', ferret='#6a4a2b', weasel='#5a8a4a', otter='#6a4a2b', beaver='#6a4a2b',
            mouse='#4a6ab0', rat='#a84a4a', hamster='#6a4a2b', squirrel='#4a8a5a', rabbit='#8a5ab0', hare='#8a6a2b',
            goat='#c9a01c', sheep='#6a8ab0', deer='#6a4a2b', moose='#6a4a2b', boar='#a86a2b', seal='#3a4a5a', walrus='#5a4a3a',
            tortoise='#a86a1c', owl='#e8a01c', crane='#c9801c', pheasant='#e8a01c', elephant='#5a7a9a')

SMOOTH = ('seal', 'walrus', 'tortoise', 'elephant')
SHORT = dict(cat=.86, lynx=.86, panther=.88, tiger=.92, lion=.95, cheetah=.86, jag=.86, mouse=.84, hamster=.74, squirrel=.80, rabbit=.80, hare=.84, otter=.80, beaver=.84, panda=.80, bulldog=.76, seal=.74, walrus=.80, tortoise=.72, ferret=.90, rat=.95, badger=.98, boar=.96)
OPEN = dict(grin=0.45, laugh=1.0, shock=0.75, shout=1.0, happy=0.62, worried=0.0, gag=0.8)
W2 = 7.0

def ears(ctx, s, part, tw=0.0):
    e = s['ears']; fur = s.get('earcolor', s['fur']); lum = sum(col(s['fur'])) / 3
    light = s['light']; near = part == 'front'
    def inner(tip, bl, br, by, ty):
        """pink inside with a light streak and scalloped cream tuft"""
        p = P(('M', tip[0], tip[1]), ('C', tip[0] - 22, tip[1] + 90, bl - 4, by - 110, bl + 8, by - 8), ('L', br - 4, by - 8), ('C', br + 8, by - 90, tip[0] + 46, tip[1] + 60, *tip), ('Z',))
        flat(ctx, p, '#c4646c', lw=4)
        ctx.save(); p(ctx); ctx.clip()
        flat(ctx, P(('M', tip[0] + 6, tip[1] - 10), ('C', tip[0], tip[1] + 100, bl + (br - bl) * .42, by - 120, bl + (br - bl) * .5, by), ('L', br + 40, by), ('L', br + 40, tip[1]), ('Z',)), '#f3a9a4', ink=False)
        m = br - bl
        flat(ctx, P(('M', bl + 12, by + 10), *jag([(bl + 12, by + 10), (bl + m * .20, by - ty * .72), (bl + m * .36, by - ty * .36), (bl + m * .50, by - ty), (bl + m * .60, by - ty * .4), (bl + m * .78, by - ty * .78), (br + 6, by + 10)], 4), ('Z',)), light, ink=False)
        ctx.restore()
        # scalloped bottom of the tuft
        q = [(bl + 14 + (m - 20) * i / 4) for i in range(5)]
        pp = [('M', q[0], by - 14)]
        for i in range(4): pp.append(('Q', (q[i] + q[i + 1]) / 2, by + 16, q[i + 1], by - 6))
        flat(ctx, P(*pp, ('L', q[-1], by - 26), ('L', q[0], by - 26), ('Z',)), light, ink=False)
    if e in ('pointy', 'tall', 'cat', 'tufted'):
        k = dict(pointy=1, tall=1.26, cat=.80, tufted=.80)[e]; wd = dict(pointy=1, tall=.98, cat=1.0, tufted=.8)[e]
        if near:
            ctx.save(); ctx.translate(-88, -272); ctx.rotate(tw); ctx.scale(wd, 1)
            p = P(('M', -80, -302 * k), ('C', -96, -210 * k, -98, -90, -66, -30), ('C', -46, 4, 40, 6, 72, -22), ('C', 100, -46, 84, -86, 70, -122 * k), ('C', 44, -196 * k, -16, -262 * k, -80, -302 * k), ('Z',))
            cel(ctx, p, fur, light=(16, -10), lw=OUT)
            tp = s.get('eartip')
            if tp:
                ctx.save(); p(ctx); ctx.clip()
                flat(ctx, P(('M', -140, -168 * k), ('L', 20, -214 * k), ('L', 120, -186 * k), ('L', 120, -400 * k), ('L', -140, -400 * k), ('Z',)), tp, ink=False); ctx.restore()
                p(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(OUT); ctx.stroke()
            inner((-56, -246 * k), -48, 56, -12, 128 * min(k, 1.1)); ctx.restore()
            if s.get('tufts') or e == 'tufted': cel(ctx, P(('M', -186, -272 - 262 * k), ('L', -196, -272 - 356 * k), ('L', -170, -272 - 326 * k), ('L', -154, -272 - 376 * k), ('L', -140, -272 - 318 * k), ('L', -118, -272 - 336 * k), ('L', -122, -272 - 254 * k), ('Q', -154, -272 - 282 * k, -186, -272 - 262 * k), ('Z',)), s['hair'], lw=6)
        else:
            ctx.save(); ctx.translate(140, -400); ctx.rotate(-tw)
            p = P(('M', 24, -126 * k), ('C', -10, -96 * k, -44, -50, -56, 10), ('L', 44, 40), ('C', 48, -20, 44, -70 * k, 24, -126 * k), ('Z',))
            cel(ctx, p, s.get('eartip', dark(fur, .12)), light=(8, -6))
            flat(ctx, P(('M', 18, -76 * k), ('C', -6, -56, -24, -20, -28, 14), ('L', 28, 30), ('C', 30, -10, 28, -40, 18, -76 * k), ('Z',)), '#d9868a', lw=4); ctx.restore()
    elif e in ('round', 'biground', 'small'):
        r = dict(round=62, biground=100, small=44)[e]
        if near:
            x, y = (-96, -400) if e != 'biground' else (-112, -418)
            cel(ctx, ellipse_path(x, y, r, r * 1.06), fur, light=(12, -8), lw=OUT)
            q = ellipse_path(x + 6, y + 8, r * .66, r * .70); flat(ctx, q, '#c4646c', lw=4)
            ctx.save(); q(ctx); ctx.clip(); flat(ctx, ellipse_path(x + 20, y + 2, r * .6, r * .62), '#f3a9a4', ink=False)
            flat(ctx, P(('M', x - r * .6, y + r), *jag([(x - r * .6, y + r), (x - r * .32, y + r * .05), (x - r * .1, y + r * .45), (x + r * .12, y - r * .05), (x + r * .3, y + r * .4), (x + r * .5, y + r * .1), (x + r * .7, y + r)], 3), ('Z',)), light, ink=False); ctx.restore()
        else:
            x, y = (158, -410) if e != 'biground' else (176, -440)
            cel(ctx, ellipse_path(x, y, r * .72, r * .88), dark(fur, .12)); flat(ctx, ellipse_path(x + 4, y + 4, r * .42, r * .55), '#d9868a', lw=4)
    elif e == 'long':
        if near:
            ctx.save(); ctx.translate(-80, -282); ctx.rotate(-.10 + tw)
            cel(ctx, P(('M', -30, -420), ('C', -92, -370, -96, -150, -60, -34), ('C', -40, 4, 36, 4, 58, -28), ('C', 88, -140, 60, -370, -30, -420), ('Z',)), fur, light=(16, -8), lw=OUT); inner((-26, -372), -42, 44, -16, 150); ctx.restore()
        else:
            ctx.save(); ctx.translate(132, -390); ctx.rotate(.16 - tw)
            cel(ctx, P(('M', 0, -300), ('C', -48, -260, -58, -90, -44, 10), ('L', 40, 20), ('C', 60, -90, 44, -250, 0, -300), ('Z',)), dark(fur, .12)); flat(ctx, P(('M', 0, -252), ('C', -26, -210, -28, -80, -20, 6), ('L', 20, 10), ('C', 32, -80, 24, -200, 0, -252), ('Z',)), '#d9868a', lw=4); ctx.restore()
    elif e in ('floppy', 'longfloppy'):
        c = s.get('earcolor', s['hair']); k = 1 if e == 'floppy' else 1.5
        if near:
            ctx.save(); ctx.translate(-80, -430); ctx.rotate(tw * 1.3)
            cel(ctx, P(('M', 40, -4), ('C', 0, -46, -90, -30, -140, 70), ('C', -178, 150 * k, -190, 250 * k, -140, 268 * k), ('C', -86, 284 * k, -40, 210 * k, -8, 140 * k), ('C', 20, 90, 70, 40, 40, -4), ('Z',)), c, light=(16, -8), lw=OUT)
            curve(ctx, (-18, 60), (-60, 90), (-92, 140 * k), (-100, 196 * k), lw=5.5, c=fold(c)); ctx.restore()
        else: cel(ctx, P(('M', 128, -440), ('C', 190, -430, 226, -370, 222, -300 + 60 * k), ('C', 216, -262 + 60 * k, 184, -270 + 60 * k, 170, -310), ('Z',)), dark(c, .18))
    elif e == 'side':
        if s.get('horns') and not s.get('_nohorn'):
            x = -30 if near else 110; k = 1 if near else .8
            cel(ctx, P(('M', x - 34 * k, -420), ('C', x - 50, -520, x - 110 * k, -580, x - 176 * k, -574), ('C', x - 130 * k, -520, x - 50, -470, x + 30 * k, -436), ('Z',)), '#dcc79c')
            for q in range(4): line(ctx, [(x - 40 - q * 24, -456 - q * 28), (x - 4 - q * 28, -470 - q * 22)], lw=4, c='#8a7048')
        if s.get('antlers'):
            sx = -1 if near else 1; bx = -40 if near else 120; k = 1 if near else .74
            q = [(0, 20), (36, -60), (104, -78), (230, -76), (300, -170), (226, -146), (232, -236), (168, -164), (136, -244), (104, -170), (48, -220), (50, -136), (-12, -84), (-34, 0)]
            cel(ctx, poly_path([(bx + sx * a * k, -430 + b * k) for a, b in q]), '#d2b78a')
        if near:
            ctx.save(); ctx.translate(-104, -356); ctx.rotate(tw)
            cel(ctx, P(('M', 24, -40), ('C', -40, -96, -140, -90, -186, -24), ('C', -140, 30, -50, 44, 20, 24), ('Z',)), fur, light=(8, -12), lw=OUT); flat(ctx, P(('M', 0, -18), ('C', -46, -56, -112, -54, -146, -22), ('C', -108, 10, -50, 18, 0, 8), ('Z',)), '#e8999a', lw=4); ctx.restore()
        else: cel(ctx, P(('M', 140, -390), ('C', 180, -440, 250, -440, 276, -404), ('C', 240, -366, 190, -352, 148, -360), ('Z',)), dark(fur, .12))
    elif e == 'elephant':
        if near:
            ctx.save(); ctx.translate(-70, -300); ctx.rotate(tw)
            cel(ctx, P(('M', 20, -130), ('C', -110, -220, -300, -140, -290, 30), ('C', -284, 170, -170, 230, -110, 176), ('C', -60, 140, -6, 90, 24, 40), ('Z',)), fur, light=(18, -14), lw=OUT); flat(ctx, P(('M', -22, -90), ('C', -110, -146, -234, -94, -230, 30), ('C', -226, 124, -150, 160, -112, 126), ('C', -66, 90, -36, 52, -18, 14), ('Z',)), '#d99aa2', lw=4); ctx.restore()
        else: cel(ctx, P(('M', 150, -420), ('C', 250, -470, 320, -380, 290, -270), ('C', 262, -200, 200, -210, 170, -260), ('Z',)), dark(fur, .15))
    elif e == 'bird' and s.get('owl'):
        x = -76 if near else 130; k = 1 if near else .74
        cel(ctx, P(('M', x - 56 * k, -400), ('Q', x - 60 * k, -480, x - 70 * k * (1 if near else -1), -548), ('Q', x + 10, -500, x + 54 * k, -420), ('Z',)), s['hair'])

def eye(ctx, x, y, rx, ry, s, ex, look=(0, 0), blink=0.0, near=True):
    fur = s.get('_lid', s['fur'])
    if (ex in ('happy_', 'laugh') and blink <= .85) or ex == 'sleep' or blink > .85:
        up = ex == 'laugh' and blink <= .85
        if up: curve(ctx, (x - rx, y + ry * .28), (x - rx * .5, y - ry * .55), (x + rx * .5, y - ry * .55), (x + rx, y + ry * .28), lw=8)
        else: curve(ctx, (x - rx, y + 4), (x - rx * .5, y + ry * .42), (x + rx * .5, y + ry * .42), (x + rx, y + 4), lw=8)
        return
    if ex == 'shock': rx *= 1.08; ry *= 1.1
    pth = ellipse_path(x, y, rx, ry)
    flat(ctx, pth, '#ffffff', ink=False)
    ctx.save(); pth(ctx); ctx.clip()
    ir = rx * (.42 if ex == 'shock' else .64)
    ix = x + rx * .14 + look[0] * rx * .26; iy = y + ry * .02 + look[1] * ry * .22
    c = col(s['eye'])
    glaze(ctx, x, y - ry, x, y + ry, ((0, '#6a4a8a', .45), (.34, '#6a4a8a', 0), (1, '#6a4a8a', 0)))
    ctx.save(); ctx.translate(ix, iy); ctx.scale(ir, ir * 1.24); ctx.arc(0, 0, 1, 0, 7); ctx.restore(); ctx.set_source_rgb(*dark(c, .62)); ctx.fill()
    g = cairo.RadialGradient(ix, iy + ir * .55, ir * .1, ix, iy, ir * 1.1); g.add_color_stop_rgb(0, *lite(c, .62)); g.add_color_stop_rgb(.55, *lite(c, .08)); g.add_color_stop_rgb(1, *dark(c, .34))
    ctx.save(); ctx.translate(ix, iy); ctx.scale(ir * .86, ir * 1.08); ctx.arc(0, 0, 1, 0, 7); ctx.restore(); ctx.set_source(g); ctx.fill()
    for q in range(9):
        a_ = math.pi * (.12 + .76 * q / 8); line(ctx, [(ix + math.cos(a_) * ir * .5, iy + math.sin(a_) * ir * .62), (ix + math.cos(a_) * ir * .76, iy + math.sin(a_) * ir * .94)], lw=2.2, c=lite(c, .5))
    flat(ctx, ellipse_path(ix, iy, ir * .46, ir * .66), '#140c14', ink=False)
    flat(ctx, ellipse_path(ix + ir * .36, iy - ir * .50, ir * .34, ir * .38), '#ffffff', ink=False)
    flat(ctx, ellipse_path(ix - ir * .36, iy + ir * .46, ir * .16, ir * .18), '#ffffff', ink=False)
    lid = dict(smug=.36, tired=.50, sad=.34, angry=.32, determined=.26, gag=.46, neutral=0, smile=0).get(ex, 0)
    lid = max(lid, blink); tilt = dict(angry=.30, determined=.22, sad=-.30, worried=-.1, tired=0, smug=0, gag=-.12).get(ex, 0) * ry
    if lid > 0:
        yy = y - ry + 2 * ry * lid
        flat(ctx, P(('M', x - rx * 1.5, y - ry * 1.6), ('L', x + rx * 1.5, y - ry * 1.6), ('L', x + rx * 1.5, yy + tilt), ('L', x - rx * 1.5, yy - tilt), ('Z',)), shade(fur, .22), ink=False)
        line(ctx, [(x - rx * 1.5, yy - tilt), (x + rx * 1.5, yy + tilt)], lw=8)
    ctx.restore()
    pth(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1.02, math.pi * 1.12, math.pi * 1.88); ctx.restore(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    if s.get('lashes'):
        d = -1 if near else 1
        for a, L in ((.62, 16), (.28, 15)):
            px, py = x + d * rx * math.cos(a), y - ry * math.sin(a); line(ctx, [(px, py), (px + d * L, py - L * .7)], lw=6)

def brow(ctx, x, y, L, s, ex, side):
    if ex in ('neutral', 'smile', 'sleep', 'tired', 'laugh', 'happy', 'grin', 'smug') and not s.get('_oldbrow'): return
    t = dict(angry=.50, determined=.34, sad=-.46, worried=-.42, shock=-.10, smug=.06, gag=-.3, shout=.35).get(ex, -.05)
    dy = dict(shock=-16, worried=-6, angry=12, determined=8).get(ex, 0) - (12 if ex == 'smug' and side < 0 else 0)
    c = dark(s['hair'], .25)
    ctx.save(); ctx.translate(x, y + dy); ctx.rotate(t * side)
    flat(ctx, P(('M', -L, 8), ('C', -L * .7, -12, L * .5, -20, L, 0), ('C', L * .6, 0, -L * .4, -2, -L, 8), ('Z',)), c, lw=5); ctx.restore()

FRINGE = {  # hair on top of the head: outline, then strands
    'messy': [(-150, -330), (-196, -372), (-150, -392), (-176, -452), (-104, -444), (-84, -508), (-28, -470), (38, -530), (52, -472), (122, -486), (116, -440), (176, -424), (150, -388), (160, -330), (126, -352), (108, -300), (72, -356), (46, -306), (14, -360), (-20, -316), (-50, -360), (-90, -318), (-110, -350)],
    'tuft':  [(-140, -350), (-170, -404), (-116, -414), (-120, -474), (-56, -456), (-14, -512), (20, -466), (84, -486), (92, -440), (146, -430), (132, -388), (152, -344), (112, -364), (84, -318), (54, -368), (18, -322), (-14, -370), (-56, -330), (-92, -368)],
}
def hair(ctx, s, hs, part, under_hat=False):
    h = s['hair']
    if hs in FRINGE and part == 'front':
        pts = FRINGE[hs]
        cel(ctx, P(('M', *pts[0]), *jag(pts + [pts[0]], 7), ('Z',)), h, light=(6, -22), lw=OUT)
        for a, b, c_, d in (((-70, -400), (-40, -432), (0, -436), (30, -420)), ((40, -440), (70, -430), (92, -410), (104, -384)), ((-20, -462), (4, -474), (20, -474), (36, -466))):
            curve(ctx, a, b, c_, d, lw=5, c=lite(h, .28))
        for x, y, a, L in ((-96, -396, 1.9, 60), (-60, -440, 1.5, 56), (10, -470, 1.2, 60), (74, -452, 1.0, 58), (120, -420, .9, 50)): tuft(ctx, x, y, a, L, lite(h, .16), 13)
        for a, b, c_, d in (((-46, -404), (-14, -410), (14, -390), (30, -364)), ((58, -420), (84, -404), (96, -384), (100, -362))): curve(ctx, a, b, c_, d, lw=5, c=shade(h, .7))
    elif hs in ('slick', 'bun', 'long') and part == 'front':
        cel(ctx, P(('M', 176, -326), ('C', 170, -400, 130, -470, 20, -474), ('C', -70, -476, -130, -440, -156, -360), ('C', -160, -330, -150, -300, -140, -290), ('C', -110, -330, -60, -372, 20, -384), ('C', 90, -392, 140, -366, 176, -326), ('Z',)), h, light=(2, -20), lw=OUT)
        for a, b, c_, d in (((-20, -440), (10, -432), (34, -414), (44, -394)), ((50, -448), (90, -436), (116, -410), (124, -388))): curve(ctx, a, b, c_, d, lw=5.5, c=shade(h, .7))
        for a, b, c_, d in (((-60, -440), (-20, -460), (20, -462), (50, -458)), ((76, -444), (104, -432), (124, -414), (134, -398))): curve(ctx, a, b, c_, d, lw=5, c=lite(h, .28))
    elif hs == 'curly' and part == 'front':
        L = [(-148, -318, 38), (-152, -368, 42), (-120, -418, 46), (-70, -452, 48), (-10, -466, 50), (52, -458, 48), (108, -430, 42), (146, -388, 36), (-60, -396, 40), (0, -404, 42), (58, -398, 38), (104, -376, 32)]
        for x, y, r in L: ellipse_path(x, y, r + 7, r + 7)(ctx); ctx.set_source_rgb(*INK); ctx.fill()
        for x, y, r in L: flat(ctx, ellipse_path(x, y, r, r), shade(h), ink=False)
        for x, y, r in L: flat(ctx, ellipse_path(x + 5, y - 7, r - 8, r - 8), h, ink=False)
        for x, y, r in L[1:8]: curve(ctx, (x - r * .4, y + 4), (x - r * .4, y - r * .6), (x + r * .4, y - r * .6), (x + r * .3, y + 2), lw=4.5, c=shade(h, .7))
    if part == 'back' and hs == 'long':
        cel(ctx, P(('M', -40, -460), ('C', -190, -460, -250, -300, -246, -120), ('C', -244, 0, -250, 60, -190, 120), ('C', -150, 60, -140, -20, -120, -100), ('Z',)), dark(h, .06), light=(18, -10), lw=OUT)
    if part == 'back' and hs == 'bun': cel(ctx, ellipse_path(-110, -486, 66, 60), h, lw=OUT); curve(ctx, (-146, -492), (-130, -524), (-90, -520), (-76, -492), lw=5, c=shade(h, .7))

def tuft(ctx, x, y, a, L, c, w=11, bend=.25, alpha=1.0):
    """One tapered brush stroke of fur."""
    ca, sa = math.cos(a), math.sin(a); nx, ny = -sa, ca
    ctx.move_to(x + nx * w / 2, y + ny * w / 2)
    mx, my = x + ca * L * .55 + nx * L * bend, y + sa * L * .55 + ny * L * bend
    ctx.curve_to(mx + nx * w * .3, my + ny * w * .3, mx, my, x + ca * L, y + sa * L)
    ctx.curve_to(mx - nx * w * .5, my - ny * w * .5, mx - nx * w * .5, my - ny * w * .5, x - nx * w / 2, y - ny * w / 2); ctx.close_path()
    ctx.set_source_rgba(*col(c), alpha); ctx.fill()

def glaze(ctx, x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c, a in stops: g.add_color_stop_rgba(o, *col(c), a)
    ctx.set_source(g); ctx.paint()

def fshade(c): return shade(c, .30)

def head(ctx, s, ex, t=0.0, blink=0.0, look=(0, 0), talk=0.0, tw=0.0, hs=None, hatk=None, hc=None):
    if s['snout'] in ('beak', 'longbeak'): return bird_head(ctx, s, ex, blink, look, talk, hatk, hc)
    fur, light = s['fur'], s['light']; mz = s.get('mz', SHORT.get(s['sp'], 1.0)); trunk = s['snout'] == 'trunk'
    X = lambda x: 150 + (x - 150) * mz if x > 150 else x      # shorter faces keep the same head
    face = s.get('face', fur) if s.get('wool') else fur
    o = OPEN.get(ex, 0)
    if ex in ('laugh', 'shout'): o *= .86 + .14 * math.sin(t * 9)
    o = max(o, talk); j = o * (26 if ex not in ('happy',) else 12)
    if s.get('mane'):
        pts = []
        for i in range(29):
            a = math.pi * (.30 + 1.40 * i / 28) + math.pi * .12; R = 330 if i % 2 else 266
            pts.append((0 + math.cos(a) * R * .96, -262 + math.sin(a) * R * .98))
        cel(ctx, P(('M', *pts[0]), *jag(pts, 9), ('Z',)), s['hair'], light=(22, -18), lw=OUT)
        cel(ctx, P(('M', -150, -60), *jag([(-150, -60), (-170, 60), (-110, 20), (-90, 120), (-40, 50), (0, 140), (40, 50), (90, 104), (110, 10), (160, 20), (130, -90)], 7), ('Z',)), s['hair'], light=(10, 20), lw=OUT)
    if s.get('wool'):
        L = [(-130, -190, 70), (-160, -270, 74), (-140, -360, 76), (-70, -430, 78), (20, -456, 76), (100, -424, 66), (150, -366, 46), (-60, -300, 110)]
        for x, y, r in L: ellipse_path(x, y, r + 8, r + 8)(ctx); ctx.set_source_rgb(*INK); ctx.fill()
        for x, y, r in L: flat(ctx, ellipse_path(x, y, r, r), shade(fur), ink=False); flat(ctx, ellipse_path(x + 10, y - 10, r - 12, r - 12), fur, ink=False)
        for x, y, r in L[:6]: curve(ctx, (x - r * .4, y + 6), (x - r * .3, y - r * .5), (x + r * .4, y - r * .5), (x + r * .3, y + 4), lw=4.5, c=shade(fur, .5))
    if hs: hair(ctx, s, hs, 'back')
    ears(ctx, s, 'back', tw)
    if s['_smooth']: back = [('C', -40, -76, -130, -90, -150, -180), ('C', -166, -260, -160, -330, -130, -380)]
    else:
        back = [('C', 40, -92, 0, -78, -44, -82), ('C', -74, -80, -88, -62, -110, -40), ('Q', -104, -66, -116, -88), ('Q', -140, -88, -176, -72), ('Q', -140, -110, -134, -138), ('Q', -170, -152, -214, -160), ('Q', -168, -176, -146, -196), ('C', -150, -240, -160, -300, -130, -380)]
    sk = P(('M', -130, -380), ('C', -90, -456, 60, -470, 130, -410), ('C', 166, -376, 176, -330, 172, -284), ('C', X(184), -278, X(200), -276, X(214), -274),
           ('C', X(262), -262, X(278), -220, X(268), -178 + j * .3), ('C', X(258), -138 + j, X(200), -122 + j, 146, -110 + j), ('C', 110, -102 + j * .7, 70, -92 + j * .3, 40, -90), *back, ('Z',))
    cel(ctx, sk, face, light=(0, 0), lw=OUT)
    ctx.save(); sk(ctx); ctx.clip()
    d = fshade(face)
    # hard shadow down the back of the head and under the hair
    flat(ctx, P(('M', -260, -480), ('L', -96, -480), ('C', -118, -400, -112, -300, -112, -240), ('C', -112, -190, -150, -170, -126, -134), ('C', -106, -108, -84, -120, -92, -60), ('L', -260, 0), ('Z',)), d, ink=False)
    if hs or hatk: flat(ctx, P(('M', -140, -480), ('L', 200, -480), ('L', 200, -338), ('C', 150, -364, 60, -366, 10, -350), ('C', -40, -336, -80, -320, -120, -290), ('Z',)), d, ink=False)
    if not trunk and not s.get('wool'):
        lc = s.get('snoutc', light)
        m = P(('M', X(300), -300), ('L', 150, -262), ('C', 116, -262, 96, -258, 76, -248), ('C', 30, -224, 10, -214, -14, -196), ('C', -30, -180, -20, -172, -44, -160), ('Q', -66, -150, -92, -146), ('Q', -66, -132, -54, -116), ('Q', -70, -100, -112, -92), ('L', -110, 0), ('L', X(300), 0), ('Z',))
        flat(ctx, m, lc, ink=False)
        ls = mix(col(lc), (.68, .32, .46), .46)
        # mauve crescent under the muzzle and cheek
        flat(ctx, P(('M', 2, -212), ('C', -10, -170, 6, -132, 60, -122 + j * .4), ('C', 120, -116 + j * .8, X(200), -142 + j, X(272), -196 + j * .5), ('L', X(300), -100 + j), ('L', 60, -40), ('C', 20, -92, -30, -140, 2, -212), ('Z',)), ls, ink=False)
        flat(ctx, P(('M', -110, -60), ('C', -96, -110, -70, -100, -56, -92), ('C', -30, -98, 10, -110, 50, -96), ('L', 40, -40), ('L', -110, -20), ('Z',)), ls, ink=False)
    marks(ctx, s, X, face)
    if not s.get('wool'):
        dk, lt = shade(face, .5), lite(face, .30); pi = math.pi
        for x, y, a, L in ((-104, -262, pi * .62, 46), (-86, -226, pi * .66, 52), (-60, -236, pi * .70, 44), (-98, -188, pi * .78, 40), (-34, -226, pi * .74, 34)): tuft(ctx, x, y, a, L * 1.15, dk, 9, .18)
        for x, y, a, L in ((-70, -282, pi * .60, 40), (-44, -262, pi * .66, 38), (-82, -172, pi * .80, 34), (98, -352, -.5, 30), (-14, -254, pi * .72, 28)): tuft(ctx, x, y, a, L * 1.15, lt, 7, .18)
        if not trunk:
            l2 = mix(col(s.get('snoutc', light)), (.62, .30, .44), .34)
            for x, y, a, L in ((-20, -128, pi * .78, 40), (14, -116, pi * .80, 38), (-48, -112, pi * .74, 34), (34, -150, pi * .74, 26)): tuft(ctx, x, y, a, L * 1.1, l2, 8, .18)
            for x, y in ((X(196), -196), (X(214), -186), (X(200), -178)): flat(ctx, ellipse_path(x, y, 3.6, 3.6), l2, ink=False)
        glaze(ctx, 210, -430, -120, -90, ((0, '#fff4c8', .30), (.42, '#fff4c8', 0), (.62, '#3a1450', 0), (1, '#3a1450', .20)))
    ctx.restore(); sk(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(OUT); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    s['_lid'] = face
    eye(ctx, 134, -302, 27, 41, s, ex, look, blink, near=False)
    eye(ctx, 45, -297, 38, 47, s, ex, look, blink, near=True)
    if s.get('scar'): line(ctx, [(30, -372), (52, -228)], lw=13, c='#c98a80'); line(ctx, [(30, -372), (52, -228)], lw=5, c='#8a3a3a')
    for k in ((-14, 0), (12, 0)): line(ctx, [(k[0] + 8, -192), (k[0] - 4, -174)], lw=5.5, c='#e0665a')
    if trunk:
        a = math.sin(t * 1.6) * 14
        tp = P(('M', 120, -284), ('C', 230, -290, 280, -200, 270, -80), ('C', 264, -6, 290 + a, 40, 350 + a, 34), ('L', 362 + a, 94), ('C', 250 + a, 124, 180, 60, 184, -70), ('C', 186, -130, 160, -160, 100, -166), ('Z',))
        cel(ctx, tp, fur, light=(-12, -14), lw=OUT)
        for k in range(5): line(ctx, [(200 - k * 2, -180 + k * 42), (252 + k * 3, -196 + k * 42)], lw=5, c=shade(fur, .5))
        cel(ctx, P(('M', 118, -146), ('C', 140, -60, 190, -20, 232, -26), ('C', 190, -66, 172, -100, 168, -156), ('Z',)), '#fff6e0', lw=6)
        curve(ctx, (20, -168), (44, -140), (76, -132), (108, -142), lw=7)
    else:
        mouth(ctx, s, ex, o, j, X)
        nose(ctx, s, X)
    if hs: hair(ctx, s, hs, 'front')
    brow(ctx, 142, -362, 26, s, ex, -1); brow(ctx, 44, -366, 42, s, ex, 1)
    if hatk: hat(ctx, s, hatk, hc)
    if not s.get('wool') or True: ears(ctx, s, 'front', tw)

def marks(ctx, s, X, face):
    h = s['hair']; f = lambda p, c: flat(ctx, p, c, ink=False)
    if s.get('stripes'):
        for x in (-66, 6, 78): f(P(('M', x - 14, -480), ('L', x + 18, -480), ('Q', x + 12, -400, x + 4, -352), ('Q', x - 10, -400, x - 14, -480), ('Z',)), h)
        for y in (-290, -236, -186): f(P(('M', -240, y - 14), ('Q', -130, y - 12, -76, y + 10), ('Q', -134, y + 18, -240, y + 16), ('Z',)), h)
    if s.get('spots'):
        rnd = random.Random(5)
        for _ in range(14): f(ellipse_path(rnd.uniform(-140, -30), rnd.uniform(-280, -120), rnd.uniform(8, 13), rnd.uniform(6, 11)), h)
    if s.get('badger'):
        f(P(('M', 62, -480), ('L', 120, -480), ('C', 100, -400, 104, -330, 130, -262), ('L', 60, -240), ('C', 92, -300, 70, -400, 62, -480), ('Z',)), s['light'])
        f(P(('M', -96, -480), ('L', -40, -480), ('C', -40, -380, -30, -290, -10, -210), ('L', -96, -160), ('C', -70, -260, -90, -380, -96, -480), ('Z',)), s['light'])
    if s.get('panda'): f(ellipse_path(38, -292, 66, 66, -.4), h); f(ellipse_path(140, -300, 42, 54, .3), h)
    if s.get('mask'): f(P(('M', -112, -236), ('C', -70, -330, 10, -372, 86, -352), ('C', 140, -370, 180, -340, 178, -276), ('C', 140, -256, 104, -262, 80, -256), ('C', 40, -220, -40, -190, -112, -236), ('Z',)), s.get('maskc', h))
    if s.get('brindle'):
        for x, y in ((-110, -300), (-84, -350), (-40, -390), (-120, -240), (-70, -270)): line(ctx, [(x - 20, y + 10), (x + 20, y - 8)], lw=9, c=dark(s['fur'], .4))
        f(P(('M', 78, -480), ('L', 112, -480), ('L', 116, -262), ('L', 80, -250), ('Z',)), s['light'])

def nose(ctx, s, X):
    c = s['nose']; x, y = X(228), -246; k = .92 if s['sp'] in SHORT else 1
    if s['snout'] == 'pig':
        cel(ctx, ellipse_path(x + 14, y + 10, 40, 50, -.1), '#d98f88', lw=OUT)
        for d in (-12, 14): flat(ctx, ellipse_path(x + 12 + d, y + 8, 7, 12), INK, ink=False)
        return
    c = '#3a1f26' if sum(col(c)) < .6 else '#d4707e'
    if s.get('metalnose'): c = '#f2b52c'
    elif s['sp'] in ('cat', 'lynx', 'panther', 'mouse', 'rat', 'rabbit', 'hare', 'hamster', 'poodle', 'polarbear'): c = '#d4707e'
    cel(ctx, P(('M', x - 40 * k, y - 12 * k), ('C', x - 36 * k, y - 40 * k, x + 34 * k, y - 34 * k, x + 41 * k, y + 2), ('C', x + 44 * k, y + 28 * k, x + 12 * k, y + 38 * k, x - 10 * k, y + 32 * k), ('C', x - 32 * k, y + 24 * k, x - 44 * k, y + 8 * k, x - 40 * k, y - 12 * k), ('Z',)), c, light=(4, -10), lw=OUT)
    flat(ctx, ellipse_path(x - 2, y - 17 * k, 14 * k, 6 * k, .15), '#ffffff', ink=False, alpha=.75)

def mouth(ctx, s, ex, o, j, X):
    if s.get('whiskers'):
        for dy in (-12, 6, 24): curve(ctx, (X(214), -180 + dy * .4), (X(240), -184 + dy), (X(276), -190 + dy), (X(310), -186 + dy * 1.7), lw=4)
    wr = s['_oc'] if False else '#5e1428'
    front = (X(258), -212)
    if ex == 'grin':
        p = P(('M', 70, -176), ('C', 120, -152, X(200), -152, X(254), -196), ('C', X(262), -164 + j * .4, X(230), -132 + j, 150, -122 + j), ('C', 100, -118 + j * .5, 70, -140, 70, -176), ('Z',))
        flat(ctx, p, '#fffdf8', lw=W2)
        ctx.save(); p(ctx); ctx.clip()
        for i in range(1, 7): xx = 74 + (X(254) - 74) * i / 7; line(ctx, [(xx, -210), (xx - 3, -90 + j)], lw=4)
        curve(ctx, (66, -152), (120, -130 + j * .4), (X(200), -136 + j * .4), (X(258), -174 + j * .4), lw=4); ctx.restore()
        p(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(W2); ctx.stroke(); curve(ctx, (56, -190), (58, -178), (66, -170), (78, -168), lw=6)
    elif o > .08:
        if ex in ('laugh', 'shout'):
            p = P(('M', 60, -186), ('C', 110, -164, X(200), -166, X(252), -200), ('C', X(254), -166 + j * .6, X(222), -132 + j, 150, -118 + j), ('C', 96, -114 + j * .6, 62, -146, 60, -186), ('Z',))
        elif ex in ('shock', 'gag'):
            cx = X(188); p = P(('M', cx - 44, -166), ('C', cx - 24, -184, cx + 34, -188, cx + 44, -172), ('C', cx + 48, -140 + j, cx + 20, -120 + j, cx - 8, -118 + j), ('C', cx - 40, -118 + j, cx - 56, -140, cx - 44, -166), ('Z',))
        else:
            p = P(('M', X(124), -170), ('C', X(150), -172, X(190), -176, X(216), -186), ('C', X(236), -184, X(222), -140 + j * .4, X(192), -124 + j * .5), ('C', X(168), -114 + j * .5, X(140), -122 + j * .4, X(130), -142), ('C', X(120), -156, X(116), -166, X(124), -170), ('Z',))
        ctx.save(); p(ctx); ctx.clip(); ctx.set_source_rgb(*hexc('#6a1626')); ctx.paint()
        flat(ctx, ellipse_path(X(150) if ex != 'laugh' else 140, -112 + j, 60, 30, -.15), '#ec8488', ink=False)
        if ex in ('laugh', 'shout'):
            flat(ctx, P(('M', X(212), -200), ('L', X(244), -204), ('L', X(228), -152), ('Z',)), '#fffdf8', lw=4); flat(ctx, P(('M', 86, -188), ('L', 112, -180), ('L', 98, -144), ('Z',)), '#fffdf8', lw=4)
        ctx.restore(); p(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(W2); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
        if ex in ('laugh', 'shout'): curve(ctx, (44, -196), (46, -186), (54, -180), (66, -180), lw=6)
        if ex == 'gag': cel(ctx, P(('M', X(172), -138 + j), ('C', X(168), -60 + j, X(226), -60 + j, X(222), -142 + j), ('Z',)), '#ec8488', light=(4, -4), lw=6)
        curve(ctx, (X(256), -210), (X(254), -200), (X(248), -194), (X(242), -190), lw=6)
    else:
        if ex in ('sad', 'angry', 'worried', 'gag'):
            curve(ctx, (96, -138), (130, -172), (X(200), -176), (X(248), -186), lw=W2); curve(ctx, (86, -146), (88, -134), (98, -130), (108, -132), lw=6)
        elif ex in ('tired', 'neutral', 'sleep', 'determined'):
            curve(ctx, (84, -154), (130, -148), (X(196), -158), (X(246), -182), lw=W2)
        else:
            curve(ctx, (62, -192), (104, -146), (X(190), -132), (X(248), -184), lw=W2); curve(ctx, (44, -196), (50, -206), (62, -208), (76, -208), lw=6)
            if ex == 'smug': flat(ctx, P(('M', X(206), -164), ('L', X(226), -172), ('L', X(222), -142), ('Z',)), '#fffdf8', lw=4)
        curve(ctx, (X(248), -184), (X(258), -194), (X(262), -204), (X(262), -214), lw=W2)
    if s.get('teeth'):
        x = X(232); flat(ctx, P(('M', x - 24, -178), ('L', x + 16, -190), ('L', x + 18, -146), ('L', x - 20, -136), ('Z',)), '#fff8e6', lw=5); line(ctx, [(x - 4, -184), (x - 1, -142)], lw=4)
    if s.get('tusks'):
        L = 120 if s['sp'] == 'walrus' else -54
        for x in ((X(170), X(222)) if L > 0 else (X(196),)): flat(ctx, P(('M', x - 14, -162), ('L', x + 16, -168), ('Q', x + 14, -162 + L * .7, x + (-4 if L > 0 else 22), -166 + L), ('Z',)), '#fff8e6', lw=5)
    if s.get('beard') and not s.get('_acc_beard'):
        cel(ctx, P(('M', 100, -112), *jag([(100, -112), (90, -20), (122, -44), (136, 40), (160, -36), (186, -8), (X(214), -128)], 6), ('Z',)), s.get('beardc', s['hair']), lw=7)

def bird_head(ctx, s, ex, blink, look, talk, hatk=None, hc=None):
    fur, light = s['fur'], s['light']; o = max(OPEN.get(ex, 0), talk); longb = s['snout'] == 'longbeak'
    if s['sp'] == 'pheasant':
        for a, L in ((-1.0, 130), (-.6, 160), (-.2, 130)):
            ctx.save(); ctx.translate(-40, -420); ctx.rotate(a); cel(ctx, P(('M', -20, 20), ('C', -40, -L * .6, -16, -L, 0, -L), ('C', 18, -L, 36, -L * .5, 20, 20), ('Z',)), s['hair'], lw=OUT); ctx.restore()
    ears(ctx, s, 'back')
    bk = [('C', 100, -100, 60, -84, 20, -86), ('Q', -10, -70, -40, -40), ('Q', -44, -74, -70, -88), ('Q', -100, -80, -140, -56), ('Q', -120, -104, -126, -130), ('Q', -160, -140, -200, -136), ('Q', -160, -176, -146, -210), ('C', -160, -280, -150, -350, -110, -400)] if not longb else [('C', 90, -100, 40, -84, -20, -90), ('C', -100, -100, -150, -200, -146, -280), ('C', -146, -330, -130, -380, -110, -400)]
    p = P(('M', -110, -400), ('C', -50, -466, 90, -466, 150, -396), ('C', 196, -330, 190, -200, 130, -120), *bk, ('Z',))
    cel(ctx, p, fur, light=(0, 0), lw=OUT)
    ctx.save(); p(ctx); ctx.clip()
    flat(ctx, P(('M', -240, -480), ('L', -90, -480), ('C', -112, -380, -104, -280, -108, -220), ('C', -110, -170, -60, -120, 20, -110), ('L', 140, -100), ('L', 60, 0), ('L', -240, 0), ('Z',)), fshade(fur), ink=False)
    if longb:
        flat(ctx, P(('M', -100, -480), ('L', 160, -480), ('L', 160, -400), ('Q', 20, -366, -110, -396), ('Z',)), '#c62f36', ink=False)
    elif not s.get('owl'): flat(ctx, ellipse_path(80, -290, 116, 100), light, ink=False)
    else:
        for i in range(10): x, y = -110 + (i % 5) * 54, -150 + (i // 5) * 36; curve(ctx, (x - 14, y), (x - 8, y + 16), (x + 8, y + 16), (x + 14, y), lw=5, c=s['hair'])
    ctx.restore(); p(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(OUT); ctx.stroke()
    if s.get('owl'):
        cel(ctx, ellipse_path(140, -292, 70, 84), light, light=(8, -10), lw=6); cel(ctx, ellipse_path(24, -290, 96, 94), light, light=(10, -12), lw=6)
    s['_lid'] = fur; k = 1.12 if s.get('owl') else 1
    eye(ctx, 138, -302, 28 * k, 41 * k, s, ex, look, blink, near=False); eye(ctx, 34, -298, 39 * k, 47 * k, s, ex, look, blink, near=True)
    c = s.get('beakc', '#f0a92e'); L = 330 if longb else 224; bx, by = 84, -232
    if o > .1:
        cel(ctx, P(('M', bx + 10, by + 26), ('Q', (bx + L) / 2 + 20, by + 54 + o * 50, L - 32, by + 40 + o * 46), ('Q', bx + 70, by + 92 + o * 40, bx + 10, by + 62), ('Z',)), dark(c, .12), lw=7); flat(ctx, P(('M', bx + 14, by + 22), ('L', L - 28, by + 28), ('L', L - 46, by + 42 + o * 34), ('Z',)), '#8a2438', lw=4)
    if longb: up = P(('M', bx + 40, by - 48), ('Q', 230, by - 40, L, by + 18), ('Q', 200, by + 34, bx + 40, by + 32), ('Q', bx + 26, by - 8, bx + 40, by - 48), ('Z',))
    else: up = P(('M', bx - 8, by - 34), ('C', 130, by - 74, L - 6, by - 44, L, by + 34), ('Q', L - 4, by + 54, L - 18, by + 46), ('C', 170, by + 22, 120, by + 36, bx, by + 34), ('Q', bx - 20, by, bx - 8, by - 34), ('Z',))
    cel(ctx, up, c, light=(6, -14), lw=OUT); flat(ctx, ellipse_path(bx + 56, by - 18, 8, 5), INK, ink=False)
    brow(ctx, 146, -376, 28, s, ex, -1); brow(ctx, 28, -380, 44, s, ex, 1)
    if hatk: hat(ctx, s, hatk, hc)
    if s.get('owl') and hatk not in ('wig', 'hardhat'): ears(ctx, s, 'front')

# ------------------------------------------------------------------ limbs
def limb(ctx, pts, w, c, bend=.5, w2=None):
    """Smooth jointed limb: shoulder, elbow, hand. Tapered legs use w2 well below w."""
    (x0, y0), (x1, y1), (x2, y2) = pts
    w2 = w2 or w * .78
    cx, cy = 2 * x1 - (x0 + x2) / 2, 2 * y1 - (y0 + y2) / 2
    cx = x1 + (cx - x1) * .55; cy = y1 + (cy - y1) * .55
    N = 26 if w2 > w * .78 else 90; q = [((1 - k) ** 2 * x0 + 2 * (1 - k) * k * cx + k * k * x2, (1 - k) ** 2 * y0 + 2 * (1 - k) * k * cy + k * k * y2) for k in (i / N for i in range(N + 1))]
    def body(cc, extra, k=1.0, off=(0, 0)):
        ctx.set_source_rgb(*col(cc)); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        for i, (x, y) in enumerate(q):
            r = (w + (w2 - w) * i / N) / 2 * k + extra
            a = q[max(0, i - 1)]; b = q[min(N, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
            if i < N - 2 or k < 1: ctx.new_sub_path(); ctx.arc(x + off[0], y + off[1], r, 0, 2 * math.pi)
            if i:
                p = q[i - 1]; r0 = (w + (w2 - w) * (i - 1) / N) / 2 * k + extra; e = q[max(0, i - 2)]
                nx, ny = -dy / d, dx / d
                ctx.new_sub_path(); ctx.move_to(p[0] + nx * r0 + off[0], p[1] + ny * r0 + off[1]); ctx.line_to(x + nx * r + off[0], y + ny * r + off[1]); ctx.line_to(x - nx * r + off[0], y - ny * r + off[1]); ctx.line_to(p[0] - nx * r0 + off[0], p[1] - ny * r0 + off[1]); ctx.close_path()
            ctx.fill()
    h = OUT / 2
    if w2 > w * .78:
        m = (w + w2) / 2
        for ww, cc, ox, oy in ((m + OUT, INK, 0, 0), (m - OUT, shade(c), 0, 0), (m * .80 - OUT, c, w * .07, -w * .03)):
            ctx.move_to(q[0][0] + ox, q[0][1] + oy)
            for p in q[1:]: ctx.line_to(p[0] + ox, p[1] + oy)
            ctx.set_source_rgb(*col(cc)); ctx.set_line_width(ww); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.stroke()
            ctx.arc(q[0][0] + ox, q[0][1] + oy, ww / 2, 0, 2 * math.pi); ctx.fill()
        w2 = m
    else: body(INK, h); body(shade(c), -h); body(c, -h - 1, .80, (w * .09, -w * .03))
    a, b = q[-2], q[-1]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; nx, ny = -dy / d * w2 / 2, dx / d * w2 / 2
    line(ctx, [(b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny)], lw=OUT)
    return math.atan2(dy, dx), q

def hand(ctx, x, y, a, c, kind='rest', side=1, k=1.0):
    """Chunky mitten paws. side flips the thumb."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(k, k * side)
    if kind in ('rest', 'fist'):
        q = .86 if kind == 'fist' else 1
        p = P(('M', -10, -46), ('C', 24, -66 * q, 72 * q, -72 * q, 98 * q, -60 * q), ('C', 124 * q, -52 * q, 124 * q, -34 * q, 116 * q, -26 * q), ('C', 138 * q, -16 * q, 136 * q, 8 * q, 120 * q, 12 * q), ('C', 132 * q, 28 * q, 116 * q, 44 * q, 102 * q, 42 * q), ('C', 96 * q, 66 * q, 60 * q, 66 * q, 44, 58 * q), ('C', 20, 56, 0, 52, -10, 46), ('Z',))
        cel(ctx, p, c, light=(-4, -10 * side), lw=OUT)
        line(ctx, [(80 * q, -24 * q), (104 * q, -22 * q)], lw=6); line(ctx, [(82 * q, 12 * q), (106 * q, 12 * q)], lw=6)
    else:
        if kind == 'open': segs = [(.62, 92, 42), (.18, 106, 44), (-.26, 100, 44), (-1.05, 82, 42)]
        else: segs = [(-.05, 142, 40), (.62, 56, 44), (-1.0, 58, 40)]
        def d(extra, cc, ox=0, oy=0, shrink=0):
            ctx.set_source_rgb(*col(cc)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.arc(46 + ox, oy, 46 + extra / 2 - shrink, 0, 7); ctx.fill()
            ctx.move_to(-10, -40 - extra / 2); ctx.line_to(50, -44 - extra / 2); ctx.line_to(50, 44 + extra / 2); ctx.line_to(-10, 40 + extra / 2); ctx.close_path(); ctx.fill()
            for g, l, w in segs:
                ctx.move_to(44 + math.cos(g) * 16 + ox, math.sin(g) * 16 + oy); ctx.line_to(20 + math.cos(g) * l + ox, math.sin(g) * l + oy); ctx.set_line_width(w + extra - shrink * 2); ctx.stroke()
        d(OUT * 2, INK); d(0, shade(c)); d(0, c, -3, -5 * side, 4)
        if kind == 'open':
            for g in (.40, -.04): line(ctx, [(44 + math.cos(g) * 18, math.sin(g) * 22), (44 + math.cos(g) * 42, math.sin(g) * 46)], lw=6)
        else: line(ctx, [(62, 20), (84, 24)], lw=6)
    ctx.restore()

def poses(pose, t, ph):
    """near arm (drawn over the body), far arm (behind it): elbow, wrist, hand angle, hand kind"""
    s = math.sin(t * 1.7 + ph) * 5; f = math.sin(t * 8 + ph)
    near = ((-222, 262), (-150, 432 + s), 1.42, 'rest'); far = ((236, 262), (196, 432 + s), 1.7, 'rest')
    if pose == 'wave': far = ((330, 330), (392 + f * 16, 128), -.98 + f * .16, 'open')
    elif pose == 'point': far = ((330, 320), (404, 150 + s), -.80 + s * .008, 'point')
    elif pose == 'cheer': far = ((350, 170), (366 + f * 8, -36 + f * 16), -1.35 + f * .1, 'open'); near = ((-318, 150), (-330 - f * 8, -60 + f * 16), -1.80 - f * .1, 'open')
    elif pose == 'shrug': far = ((310, 330), (420, 236 + s * 2), -.45, 'open'); near = ((-318, 320), (-400, 214 + s * 2), -2.65, 'open')
    elif pose == 'fist': far = ((330, 310), (352 + f * 4, 110 + f * 10), -1.45, 'fist')
    elif pose == 'hold': near = ((-262, 346), (-46, 392 + s), -.10, 'open')
    elif pose == 'chin': far = ((300, 300), (206, 30 + s), -2.0, 'fist'); near = ((-250, 340), (40, 330 + s), -.05, 'rest')
    elif pose == 'cover': near = ((-60, 330), (120, 16 + s), -1.05, 'open')
    return near, far

def arm(ctx, s, spec4, side, sleeve, cuff, short, far):
    (ex, ey), (wx, wy), a, kind = spec4
    sh = (-152, 92) if side < 0 else (182, 104)
    paw = s.get('pawc', s.get('_paw', s['fur'])); sl = sleeve
    g = lambda c: mix(col(c), (.36, .26, .38), .22) if far else c
    if short:
        limb(ctx, (sh, (ex, ey), (wx, wy)), 96, g(s['fur']), w2=84)
        m = ((sh[0] + ex) / 2 + (ex - sh[0]) * .22, (sh[1] + ey) / 2 + (ey - sh[1]) * .22); limb(ctx, (sh, ((sh[0] + m[0]) / 2, (sh[1] + m[1]) / 2), m), 124, g(sl), w2=122)
    else:
        limb(ctx, (sh, (ex, ey), (wx, wy)), 118, g(sl), w2=100)
        d = fold(sl)
        if not far:
            curve(ctx, (sh[0] - 46 + (ex - sh[0]) * .3, sh[1] + (ey - sh[1]) * .52), (sh[0] - 24 + (ex - sh[0]) * .3, sh[1] + (ey - sh[1]) * .62), (sh[0] + 6 + (ex - sh[0]) * .3, sh[1] + (ey - sh[1]) * .62), (sh[0] + 26 + (ex - sh[0]) * .3, sh[1] + (ey - sh[1]) * .60), lw=6, c=d)
            curve(ctx, (ex - 26, ey - 40), (ex, ey - 18), (ex + 20, ey - 16), (ex + 46, ey - 16), lw=6, c=d)
    if cuff:
        ctx.save(); ctx.translate(wx, wy); ctx.rotate(a); cel(ctx, P(('M', -18, -60), ('L', 24, -56), ('L', 24, 56), ('L', -18, 60), ('Z',)), g(cuff), light=(0, -8), lw=7); ctx.restore()
    hand(ctx, wx + math.cos(a) * 22, wy + math.sin(a) * 22, a, g(paw), kind, 1 if (side > 0) == (math.cos(a) > 0 or kind == 'rest') else -1)

def tail(ctx, s, t):
    sp = s['sp']; e = s['ears']
    if e in ('bird', 'none') or s.get('notail'): return
    c = s.get('tailc', s['fur']); a = math.sin(t * 1.8) * .05
    ctx.save(); ctx.translate(-170, 590); ctx.rotate(a); ctx.translate(170, -590)
    if sp in ('cat', 'lynx', 'panther', 'lion', 'tiger', 'cheetah', 'hyena', 'mouse', 'rat', 'greyhound', 'jag', 'elephant', 'boar'):
        w = 30 if sp in ('mouse', 'rat', 'elephant', 'boar') else 60; cc = '#d99a9a' if sp in ('mouse', 'rat') else c
        for ww, k, ox in ((w + OUT * 2, INK, 0), (w, shade(cc), 0), (w * .62, cc, 6)):
            ctx.move_to(-150 + ox, 620); ctx.curve_to(-300 + ox, 640, -380 + ox, 580, -370 + ox, 440); ctx.curve_to(-366 + ox, 380, -400 + ox, 330, -430 + ox, 290)
            ctx.set_source_rgb(*col(k)); ctx.set_line_width(ww); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        if sp == 'lion': cel(ctx, blob(-436, 262, 52, 66, 8, .16, 3), s['hair'], lw=OUT)
    elif sp in ('beaver', 'otter'):
        cel(ctx, P(('M', -150, 560), ('C', -280, 520, -430, 480, -470, 560), ('C', -480, 650, -340, 700, -150, 680), ('Z',)), dark(c, .25), lw=OUT)
        if sp == 'beaver':
            for k in range(5): line(ctx, [(-430 + k * 50, 540), (-390 + k * 50, 650)], lw=4)
    elif sp in ('rabbit', 'hare', 'sheep', 'goat', 'deer', 'bear', 'polarbear', 'panda', 'hamster', 'moose', 'bulldog'): cel(ctx, blob(-226, 590, 58, 54, 9, .1, 2), s['light'] if sp in ('rabbit', 'hare', 'deer') else c, lw=OUT)
    else:
        k = 1.12 if sp == 'squirrel' else .8 if sp in ('ferret', 'weasel', 'badger') else 1
        ctx.translate(-200, 600); ctx.scale(k, k); ctx.translate(200, -600)
        p = P(('M', -170, 690), ('C', -380, 700, -560, 550, -580, 380), ('C', -586, 262, -500, 206, -410, 135), ('C', -430, 260, -400, 420, -170, 490), ('Z',))
        cel(ctx, p, c, light=(14, -26), lw=OUT)
        ctx.save(); p(ctx); ctx.clip()
        tp = s['light'] if sp in ('fox', 'husky', 'wolf', 'coyote', 'akita', 'shiba') else s['hair']
        z = [(-620, 420), (-540, 470), (-520, 400), (-476, 440), (-456, 340), (-430, 370), (-400, 270)]
        flat(ctx, P(('M', *z[0]), *jag(z, 6), ('L', -380, 60), ('L', -620, 60), ('Z',)), tp, ink=False)
        if sp in ('raccoon', 'tanuki'):
            for q in range(3): flat(ctx, P(('M', -560 + q * 110, 700 - q * 10), ('Q', -470 + q * 100, 560, -400 + q * 90, 400 + q * 30), ('L', -360 + q * 90, 440 + q * 30), ('Q', -420 + q * 100, 580, -500 + q * 110, 720), ('Z',)), s['hair'], ink=False)
        for x, y, a, L in ((-280, 570, 3.3, 80), (-360, 540, 3.5, 84), (-430, 480, 3.9, 80), (-330, 610, 3.4, 90), (-470, 400, 4.4, 70)): tuft(ctx, x, y, a, L, shade(c, .5), 16)
        for x, y, a, L in ((-300, 530, 3.4, 70), (-390, 470, 3.8, 74), (-420, 380, 4.3, 64)): tuft(ctx, x, y, a, L, lite(c, .28), 12)
        for x, y, a, L in ((-470, 300, 4.7, 60), (-500, 340, 4.6, 56), (-440, 250, 4.8, 54)): tuft(ctx, x, y, a, L, shade(tp, .3), 12)
        ctx.restore(); p(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(OUT); ctx.stroke()
    ctx.restore()

BOT = 1500
def torso(kind):
    fl = 262 if kind == 'dress' else 226
    p = P(('M', -140, -10), ('C', -190, 10, -212, 60, -212, 140), ('C', -208, 300, -206, 420, -210, 560), ('L', -fl, BOT), ('L', fl - 6, BOT), ('L', 206, 560), ('C', 202, 420, 204, 260, 200, 130), ('C', 198, 60, 180, 10, 140, -10), ('Z',))
    return p
def folds(ctx, c, xs=(-120, -40, 70, 130), top=560):
    d = fold(c)
    for i, x in enumerate(xs): curve(ctx, (x, top + (i % 2) * 70), (x + 14, top + 200), (x + 6, top + 330), (x - 6, top + 520), lw=5.5, c=d)
def belt(ctx, c, y=470, h=66, buckle=None):
    flat(ctx, P(('M', -260, y - 6), ('Q', 0, y + 50, 260, y - 20), ('L', 260, y + h - 20), ('Q', 0, y + h + 50, -260, y + h - 6), ('Z',)), shade(c), lw=7)
    ctx.save(); P(('M', -260, y - 6), ('Q', 0, y + 50, 260, y - 20), ('L', 260, y + h - 20), ('Q', 0, y + h + 50, -260, y + h - 6), ('Z',))(ctx); ctx.clip()
    flat(ctx, P(('M', -180, y - 10), ('Q', 0, y + 44, 260, y - 24), ('L', 260, y + h - 34), ('Q', 0, y + h + 34, -180, y + h - 20), ('Z',)), c, ink=False); ctx.restore()
    if buckle: cel(ctx, P(('M', -34, y + 14), ('L', 40, y + 14), ('L', 40, y + h + 28), ('L', -34, y + h + 28), ('Z',)), buckle, light=(4, -6), lw=6)
def chest_fold(ctx, c): curve(ctx, (-110, 130), (-60, 176), (40, 176), (92, 120), lw=6, c=fold(c)); curve(ctx, (110, 260), (128, 330), (126, 390), (112, 440), lw=6, c=fold(c))

def collar(ctx, c='#f6ede0', lw=OUT):
    cel(ctx, P(('M', 118, -72), ('C', 128, -50, 134, -20, 130, 8), ('L', 56, 102), ('L', 2, 34), ('Z',)), c, light=(4, -14), lw=lw)
    cel(ctx, P(('M', -120, -66), ('C', -134, -44, -140, -20, -136, 6), ('L', -40, 106), ('L', -6, 34), ('Z',)), c, light=(16, -8), lw=lw)

def outfit(ctx, s, kind, c, c2):
    c = c or '#3b4a6b'; C2 = c2 or '#c62828'
    f = lambda p, k, lw=6.5: flat(ctx, p, k, lw=lw)
    base = {'toga': '#f3e9dc', 'armor': '#c08c3c', 'none': s['fur']}.get(kind, c)
    tp = torso(kind); cel(ctx, tp, base, light=(38, 0), lw=OUT)
    ctx.save(); tp(ctx); ctx.clip()
    both = lambda pts, k, lw=6: (f(poly_path(pts), k, lw), f(poly_path([(-x, y) for x, y in pts]), k, lw))
    dk = shade(c, .48)
    if kind == 'none':
        m = P(('M', -60, -40), ('C', -110, 200, -110, 600, -60, BOT), ('L', 130, BOT), ('C', 170, 600, 160, 200, 110, -40), ('Z',)); flat(ctx, m, s['light'], ink=False)
        for y in (260, 420, 580): curve(ctx, (-10, y), (0, y + 26), (30, y + 26), (40, y), lw=6, c=shade(s['light'], .5))
    elif kind == 'toga':
        for i, x in enumerate((-90, 0, 80, 140)): curve(ctx, (x, 300 + i * 40), (x + 6, 500), (x + 4, 700), (x - 4, 1000), lw=5.5, c=fold(base))
        f(P(('M', -230, -10), ('L', -130, -30), ('C', -20, 160, 90, 330, 230, 430), ('L', 230, 620), ('C', 60, 540, -110, 330, -230, 150), ('Z',)), C2)
        for k in (0, 1, 2): curve(ctx, (-196 + k * 26, 0 + k * 6), (-70 + k * 30, 210), (70, 420 - k * 36), (226, 560 - k * 40), lw=5.5, c=fold(C2))
    elif kind in ('robe', 'kimono'):
        folds(ctx, base)
        if kind == 'robe':
            f(P(('M', -60, -40), ('L', 66, -40), ('L', 50, BOT), ('L', -30, BOT), ('Z',)), C2)
            for y in range(60, 1400, 116): f(poly_path([(12, y), (34, y + 28), (12, y + 56), (-10, y + 28)]), lite(C2, .4), 5)
            belt(ctx, '#f0b638' if col(C2) != col('#f0b638') and col(C2) != col('#f1b53a') else '#c0402f', 470, 70)
        else:
            f(P(('M', 110, -60), ('L', 150, -50), ('L', 20, 470), ('L', -40, 470), ('Z',)), C2); f(P(('M', -110, -60), ('L', -150, -50), ('L', 30, 470), ('L', 80, 470), ('Z',)), C2); belt(ctx, C2, 430, 120)
    elif kind in ('coat', 'suit'):
        f(P(('M', -100, -20), ('L', 100, -20), ('L', 6, 476), ('Z',)), '#f6ede0')
        cel(ctx, P(('M', -32, 84), ('L', 30, 78), ('L', 26, 120), ('L', 52, 340), ('L', 6, 426), ('L', -34, 356), ('L', -22, 124), ('Z',)), C2, light=(16, 0), lw=OUT)
        f(P(('M', -150, -20), ('L', -86, 96), ('L', 0, 476), ('L', -8, 490), ('L', -118, 250), ('L', -96, 214), ('L', -150, 190), ('Z',)), dk); f(P(('M', 150, -20), ('L', 88, 90), ('L', 10, 476), ('L', 18, 490), ('L', 128, 214), ('L', 104, 158), ('L', 150, 160), ('Z',)), lite(c, .06))
        curve(ctx, (6, 490), (10, 700), (10, 900), (6, BOT), lw=6)
        for y in (530, 650): f(ellipse_path(-24, y, 12, 13), lite(c, .30), 5)
        ctx.save(); ctx.translate(118, 300); ctx.rotate(-.2); f(poly_path([(-36, -12), (36, -12), (36, 12), (-36, 12)]), '#f6ede0', 6); ctx.restore()
        curve(ctx, (150, 520), (156, 560), (150, 640), (140, 700), lw=6, c=fold(c))
    elif kind in ('uniform', 'military', 'jacket'):
        curve(ctx, (6, 90), (10, 300), (10, 600), (6, BOT), lw=6)
        for y in (160, 260, 360, 640): cel(ctx, ellipse_path(26, y, 14, 14), '#e8b23c' if kind != 'jacket' else lite(c, .35), light=(3, -4), lw=5)
        for sx in (-1, 1):
            x = -110 if sx < 0 else 116
            f(P(('M', x - 44, 236), ('L', x + 44, 230), ('L', x + 42, 336), ('Q', x, 356, x - 42, 340), ('Z',)), lite(c, .05)); f(P(('M', x - 48, 226), ('L', x + 48, 220), ('L', x + 46, 256), ('L', x, 276), ('L', x - 46, 262), ('Z',)), dk)
        if kind != 'jacket': belt(ctx, C2, 480, 64, '#e8b23c')
        else: folds(ctx, c, (-120, 120), 480)
    elif kind == 'dress':
        chest_fold(ctx, c); belt(ctx, C2 if c2 else lite(c, .55), 470, 62); folds(ctx, c, (-150, -60, 40, 130), 600)
    elif kind in ('tunic', 'buckskin', 'prison', 'smock', 'parka'):
        chest_fold(ctx, c)
        if kind == 'tunic': belt(ctx, C2 if c2 else '#7a4a2e', 470, 62, '#e8b23c' if c2 else None); folds(ctx, c, (-130, -30, 70, 140), 600)
        elif kind == 'buckskin':
            for x in range(-220, 230, 26): line(ctx, [(x, 190 + abs(x) * -.1), (x + 4, 250)], lw=5.5, c=fold(c))
            curve(ctx, (-230, 176), (-80, 206), (80, 206), (230, 170), lw=6); belt(ctx, '#7a4a2e', 480, 56, '#e8b23c')
        else:
            curve(ctx, (4, 90), (10, 300), (10, 600), (4, BOT), lw=6)
            bc = {'parka': '#7a4a2e'}.get(kind, '#ffffff')
            for y in range(150, 1200, 104): f(ellipse_path(26, y, 11, 11), bc, 5.5)
            f(P(('M', -160, 250), ('L', -76, 256), ('L', -74, 360), ('Q', -100, 386, -156, 366), ('Z',)), lite(c, .05))
            if kind == 'prison': f(poly_path([(70, 200), (160, 194), (160, 250), (70, 256)]), '#f6ede0'); [line(ctx, [(86 + i * 20, 212), (86 + i * 20, 238)], lw=5) for i in range(4)]
    elif kind == 'sweater':
        for y in range(120, 1400, 92): n = 16; line(ctx, [(-240 + 480 * i / n, y + (14 if i % 2 else -10)) for i in range(n + 1)], lw=7, c=lite(c, .30) if sum(col(c)) < 2 else dark(c, .22))
    elif kind == 'armor':
        cel(ctx, P(('M', -176, 60), ('C', -176, 220, -90, 280, 4, 250), ('C', 100, 280, 180, 220, 180, 60), ('Q', 0, -10, -176, 60), ('Z',)), lite(base, .10), light=(14, -14), lw=7)
        curve(ctx, (6, 60), (10, 130), (10, 200), (6, 460), lw=6)
        for y in (330, 400): curve(ctx, (-200, y), (-60, y + 26), (60, y + 26), (200, y), lw=6)
        belt(ctx, C2, 470, 56)
        for x in range(-220, 240, 58): f(poly_path([(x, 566), (x + 50, 566), (x + 48, 800), (x + 2, 800)]), C2 if (x // 58) % 2 else dark(C2, .15), 6)
    elif kind == 'apron':
        chest_fold(ctx, c)
        cel(ctx, P(('M', -116, 130), ('L', 128, 124), ('C', 132, 300, 170, 400, 176, 500), ('L', 190, BOT), ('L', -176, BOT), ('L', -166, 500), ('C', -160, 400, -120, 300, -116, 130), ('Z',)), '#fbf4e8', light=(20, -4), lw=7)
        line(ctx, [(-112, 132), (-104, -20)], lw=12); line(ctx, [(122, 128), (108, -20)], lw=12); f(poly_path([(-70, 540), (90, 540), (82, 690), (-62, 690)]), '#efe4d0'); curve(ctx, (-166, 480), (-60, 510), (80, 510), (174, 476), lw=7)
    elif kind == 'stripes':
        for y in range(40, 1400, 88): flat(ctx, P(('M', -260, y), ('Q', 0, y + 34, 260, y - 10), ('L', 260, y + 34), ('Q', 0, y + 78, -260, y + 44), ('Z',)), C2, ink=False)
    glaze(ctx, -230, 0, 230, 0, ((0, '#2a1040', .30), (.30, '#2a1040', 0), (.70, '#fff0c0', 0), (.93, '#fff0c0', .22), (1, '#fff0c0', .05)))
    glaze(ctx, 0, -10, 0, 200, ((0, '#2a1040', .34), (.45, '#2a1040', .10), (1, '#2a1040', 0)))
    ctx.restore()
    tp(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(OUT); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def neck(ctx, s, kind):
    light = s.get('cheekc', s['light']) if not s.get('wool') else s['fur']
    smooth = s['ears'] in ('none', 'elephant'); ls = mix(col(light), (.68, .32, .46), .46)
    if smooth: light = s['fur']; ls = shade(light)
    p = P(('M', 118, -110), ('C', 122, -70, 130, -40, 152, -10), ('L', 116, -2), ('L', 118, 50) if not smooth else ('L', 100, 30), *(jag([(118, 50), (70, 16), (18, 112), (-24, 40), (-60, 64), (-84, 14), (-120, 30)], 6) if not smooth else [('Q', 0, 90, -120, 30)]),
          *([('Q', -160, 0, -150, -16), ('Q', -168, -28, -206, -24), ('Q', -160, -64, -138, -84)] if not smooth else [('L', -120, -100)]), ('L', -110, -130), ('Z',))
    cel(ctx, p, light, light=(0, 0), lw=OUT)
    ctx.save(); p(ctx); ctx.clip()
    if not smooth and not s.get('wool'): flat(ctx, P(('M', -260, -140), ('L', -40, -140), ('C', -34, -60, -40, -20, -66, 10), ('L', -120, 60), ('L', -260, 60), ('Z',)), s['fur'], ink=False); flat(ctx, P(('M', -260, -140), ('L', -124, -140), ('C', -120, -60, -150, -30, -140, 40), ('L', -260, 60), ('Z',)), fshade(s['fur']), ink=False)
    flat(ctx, P(('M', -104, -140), ('L', 180, -140), ('L', 180, -34), ('C', 110, -20, 10, -14, -66, -44), ('Q', -100, -60, -104, -140), ('Z',)), ls if smooth or s.get('wool') else ls, ink=False)
    ctx.restore(); p(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(OUT); ctx.stroke()
    if not smooth:
        curve(ctx, (-40, 0), (-48, 16), (-46, 30), (-36, 42), lw=5.5); curve(ctx, (52, 0), (58, 12), (56, 26), (48, 36), lw=5.5)

def accessories(ctx, s, acc, c2):
    ctx.save(); ctx.scale(1.5, 1.5)
    if 'medals' in acc:
        for k in range(3):
            x = -100 + k * 34; flat(ctx, poly_path([(x, 90), (x + 22, 90), (x + 22, 128), (x, 128)]), ('#c62f36', '#3d7fd1', '#3a9a5a')[k], lw=4); cel(ctx, ellipse_path(x + 11, 144, 16, 16), '#f0b638', light=(3, -3), lw=4)
    if 'sash' in acc:
        cel(ctx, P(('M', -150, -10), ('L', -84, -36), ('C', -10, 140, 60, 260, 130, 330), ('L', 116, 400), ('C', 10, 310, -90, 150, -150, 40), ('Z',)), c2 or '#c62f36')
    if 'scarf' in acc:
        c = c2 or '#c62f36'
        cel(ctx, P(('M', 28, -20), ('L', 92, -26), ('C', 104, 60, 96, 120, 108, 180), ('L', 48, 188), ('C', 40, 110, 40, 50, 28, -20), ('Z',)), c)
        cel(ctx, P(('M', -96, -70), ('C', -40, -34, 50, -34, 98, -72), ('C', 112, -40, 108, -10, 94, 4), ('C', 40, 36, -50, 34, -96, 0), ('C', -108, -20, -108, -50, -96, -70), ('Z',)), c)
        curve(ctx, (-90, -34), (-30, 0), (40, 0), (96, -34), lw=4, c=fold(c))
    if 'collar' in acc:
        cel(ctx, P(('M', -78, -52), ('Q', 0, -8, 76, -52), ('L', 82, -18), ('Q', 0, 30, -82, -18), ('Z',)), c2 or '#c62f36'); cel(ctx, ellipse_path(4, 20, 20, 20), '#f0b638', light=(4, -4), lw=4.5)
    if 'necklace' in acc:
        for i in range(9):
            a = math.pi * i / 8; flat(ctx, ellipse_path(math.cos(a) * 86, -10 + math.sin(a) * 86, 12, 12), '#f0b638', lw=4)
        cel(ctx, ellipse_path(0, 92, 24, 28), '#c62f36', light=(4, -5), lw=5)
    ctx.restore()

# ------------------------------------------------------------------ hats, drawn in head space
def hat(ctx, s, kind, c, back=False):
    ctx.save(); ctx.translate(14, -398); ctx.scale(1.52, 1.52); ctx.rotate(-.03)
    c = c or '#2f2a3e'
    X = lambda p, k=c, **kw: cel(ctx, p, k, **kw)
    if kind == 'hood':
        if back: X(P(('M', -60, 230), ('C', -210, 150, -200, -60, -70, -96), ('C', 40, -120, 120, -70, 128, 20), ('L', 60, 230), ('Z',)), dark(c, .15))
        ctx.restore(); return
    if back: ctx.restore(); return
    if kind == 'bandage':
        cel(ctx, P(('M', -112, 30), ('C', -114, -46, -60, -76, 0, -76), ('C', 62, -76, 104, -46, 100, 10), ('Q', 0, 44, -112, 30), ('Z',)), '#f7f2e6', light=(8, -8), lw=8)
        for a, b, c_, d in (((-106, 0), (-40, 10), (40, -10), (92, -30)), ((-96, -30), (-30, -20), (40, -40), (70, -56))): curve(ctx, a, b, c_, d, lw=5, c='#c8bca8')
        ctx.restore(); return
    if kind in ('boater', 'popecap'):
        import props3; getattr(props3, kind)(ctx); ctx.restore(); return
    if kind == 'tophat':
        X(P(('M', -74, 6), ('C', -70, -60, -84, -130, -88, -166), ('Q', 0, -186, 88, -166), ('C', 82, -120, 72, -60, 76, 6), ('Z',)))
        flat(ctx, P(('M', -76, -34), ('Q', 0, -14, 74, -34), ('L', 77, 4), ('Q', 0, 24, -77, 4), ('Z',)), '#a8323c', lw=4.5)
        curve(ctx, (50, -150), (46, -110), (44, -80), (46, -50), lw=6, c=lite(c, .28))
        X(P(('M', -136, 2), ('C', -80, 26, 80, 26, 136, -2), ('C', 128, 34, 60, 46, 0, 46), ('C', -60, 46, -128, 36, -136, 2), ('Z',)))
    elif kind == 'bicorne':
        X(P(('M', -178, 26), ('C', -150, -60, -90, -128, 4, -128), ('C', 90, -128, 150, -60, 178, 20), ('C', 110, -6, 60, 10, 0, 12), ('C', -60, 14, -120, 0, -178, 26), ('Z',)))
        curve(ctx, (-160, 8), (-120, -70), (-60, -108), (4, -110), lw=7, c='#e8b23c'); curve(ctx, (4, -110), (70, -108), (124, -70), (158, 4), lw=7, c='#e8b23c')
        for r, k in ((24, '#2f56a8'), (16, '#fffaf0'), (8, '#c62f36')): flat(ctx, ellipse_path(44, -60, r, r), k, lw=4)
    elif kind == 'tricorn':
        X(P(('M', -80, 0), ('C', -76, -80, 60, -90, 80, -4), ('Z',)))
        X(P(('M', -164, -8), ('C', -120, -70, -70, -50, 0, -20), ('C', 60, -54, 120, -70, 160, -20), ('C', 120, 30, 40, 38, 0, 36), ('C', -60, 40, -130, 30, -164, -8), ('Z',)))
        curve(ctx, (-150, -10), (-110, -54), (-60, -36), (0, -8), lw=5, c='#e8b23c'); curve(ctx, (0, -8), (60, -40), (110, -56), (148, -20), lw=5, c='#e8b23c')
    elif kind == 'crown':
        X(P(('M', -80, 14), ('L', -98, -84), ('L', -52, -38), ('L', -30, -108), ('L', 6, -40), ('L', 42, -108), ('L', 58, -38), ('L', 102, -80), ('L', 82, 14), ('Q', 0, 36, -80, 14), ('Z',)), '#f0b638')
        for x, y in ((-98, -86), (-30, -110), (42, -110), (102, -82)): cel(ctx, ellipse_path(x, y, 11, 11), '#f6cf62', light=(2, -3), lw=4)
        for x, k in ((-46, '#c62f36'), (2, '#3d7fd1'), (50, '#c62f36')): flat(ctx, ellipse_path(x, 0, 12, 12), k, lw=4)
    elif kind == 'laurel':
        for i in range(8):
            a = math.pi * (1.02 + i * .135); x, y = math.cos(a) * 106, 60 + math.sin(a) * 100
            for d in (-.5, .7): cel(ctx, ellipse_path(x, y, 25, 10, a + math.pi / 2 + d), '#e0b23c', light=(3, -3), lw=4)
    elif kind == 'helmet' and c == '#b8873a':
        X(P(('M', -110, 26), ('C', -108, -50, -60, -110, -6, -150), ('C', 60, -110, 104, -50, 104, 14), ('Q', 0, 40, -110, 26), ('Z',))); flat(ctx, P(('M', -112, 4), ('Q', 0, 24, 104, -8), ('L', 106, 18), ('Q', 0, 48, -112, 30), ('Z',)), '#8a5a28', lw=4.5); cel(ctx, ellipse_path(-6, -152, 13, 13), '#e8b23c', lw=4.5)
        curve(ctx, (40, -96), (62, -70), (74, -44), (78, -22), lw=6, c=lite(c, .4))
    elif kind in ('helmet', 'brodie'):
        X(P(('M', -112, 20), ('C', -110, -70, -50, -92, 0, -92), ('C', 60, -92, 108, -70, 110, 18), ('Z',)))
        X(P(('M', -156, 16), ('C', -80, -6, 80, -6, 152, 12), ('C', 150, 34, 70, 44, 0, 44), ('C', -80, 44, -156, 40, -156, 16), ('Z',)))
        curve(ctx, (-60, -50), (-40, -68), (-10, -74), (10, -74), lw=6, c=lite(c, .35))
        if c == '#c62828': flat(ctx, P(('M', 60, -60), ('L', 104, -50), ('L', 100, 0), ('L', 62, -4), ('Z',)), '#f0b638', lw=4)
    elif kind == 'roman':
        pts = []
        for i in range(15): a = math.pi * (1.18 + .78 * i / 14); r = 168 if i % 2 else 146; pts.append((-4 + math.cos(a) * r, 60 + math.sin(a) * r))
        cel(ctx, P(('M', *pts[0]), *jag(pts, 4), ('L', 60, -10), ('L', -90, 10), ('Z',)), '#c62f36')
        X(P(('M', -118, 70), ('C', -130, -40, -60, -70, 0, -70), ('C', 60, -70, 98, -40, 100, 10), ('Q', 40, -4, -20, 6), ('L', -50, 100), ('L', -96, 130), ('Z',)), '#d0a648'); curve(ctx, (-110, 12), (-50, -10), (40, -20), (98, 0), lw=5)
    elif kind in ('cap', 'captain', 'police'):
        tall = kind != 'cap'
        X(P(('M', -96, 14), ('C', -132, -40, -110, -84 if tall else -60, -20, -92 if tall else -70), ('C', 70, -100 if tall else -66, 120, -50, 92, 6), ('Z',)))
        flat(ctx, P(('M', -96, -4), ('Q', 0, 20, 94, -10), ('L', 92, 16), ('Q', 0, 46, -94, 22), ('Z',)), dark(c, .35), lw=4.5)
        X(P(('M', 10, 20), ('C', 70, 8, 116, 14, 134, 30), ('C', 110, 36, 60, 36, 14, 34), ('Z',)), '#2a2230' if tall else c)
        if tall: cel(ctx, poly_path([(22, -66), (32, -46), (54, -44), (38, -28), (43, -6), (22, -18), (2, -6), (7, -28), (-9, -44), (12, -46)]), '#f0b638', light=(2, -3), lw=4)
    elif kind == 'furhat':
        big = 1.5 if c == '#1c1518' else 1
        pts = []
        for i in range(29): a = math.pi * 2 * i / 28; k = 1.09 if i % 2 else .96; pts.append((math.cos(a) * 116 * k, -36 * big + math.sin(a) * 66 * k * big + 8))
        X(P(('M', *pts[0]), *jag(pts, 5), ('Z',)), '#3a3240' if c == '#1c1518' else c, light=(12, -16))
    elif kind == 'bandana':
        X(P(('M', -110, 30), ('C', -110, -50, -50, -72, 0, -72), ('C', 60, -72, 100, -40, 98, 10), ('Q', 0, -8, -110, 30), ('Z',)))
        for x, y in ((-60, -20), (-16, -44), (34, -40), (66, -12), (6, -14)): flat(ctx, ellipse_path(x, y, 9, 8), '#fffaf0', ink=False)
        X(P(('M', -106, 26), ('C', -150, 10, -176, 26, -190, 54), ('L', -160, 56), ('L', -164, 92), ('C', -130, 80, -112, 60, -100, 44), ('Z',)))
    elif kind == 'fieldhat':
        X(P(('M', -82, 0), ('C', -84, -90, -50, -104, -10, -86), ('C', 40, -108, 84, -90, 82, -4), ('Z',)))
        flat(ctx, P(('M', -84, -26), ('Q', 0, -6, 83, -30), ('L', 84, 2), ('Q', 0, 24, -84, 6), ('Z',)), dark(c, .5), lw=4.5)
        X(P(('M', -166, -6), ('C', -90, 20, 90, 18, 164, -14), ('C', 160, 26, 70, 44, 0, 44), ('C', -80, 44, -160, 32, -166, -6), ('Z',)))
    elif kind == 'bonnet':
        X(P(('M', 84, -14), ('C', 90, -84, 10, -108, -60, -84), ('C', -160, -50, -164, 80, -124, 150), ('C', -96, 160, -84, 130, -88, 90), ('C', -96, 30, -40, -10, 84, -14), ('Z',)))
        curve(ctx, (64, -32), (-40, -40), (-116, 10), (-112, 110), lw=5, c='#e88fa0')
    elif kind == 'wig':
        L = [(-104, 40, 38), (-116, 92, 38), (-112, 146, 38), (-98, 196, 34), (-84, -12, 40), (-40, -42, 42), (14, -48, 42), (62, -26, 34)]
        for x, y, r in L: ellipse_path(x, y, r + 5, r + 5)(ctx); ctx.set_source_rgb(*INK); ctx.fill()
        for x, y, r in L: flat(ctx, ellipse_path(x, y, r, r), shade(c), ink=False); flat(ctx, ellipse_path(x + 5, y - 6, r - 7, r - 7), c, ink=False)
        for x, y, r in L: curve(ctx, (x - r * .4, y + 4), (x - r * .4, y - r * .6), (x + r * .5, y - r * .5), (x + r * .3, y + 4), lw=4, c=fold(c))
    elif kind == 'goggles':
        X(P(('M', -108, 40), ('C', -110, -50, -50, -72, 0, -72), ('C', 60, -72, 102, -40, 98, 8), ('Q', -20, -10, -108, 40), ('Z',)), '#7a4e30')
        line(ctx, [(-106, 6), (92, -20)], lw=16); line(ctx, [(-106, 6), (92, -20)], lw=8, c='#4a3a3a')
        for x, r in ((56, 24), (-6, 30)): cel(ctx, ellipse_path(x, -10, r, r), '#e8b23c', lw=5); flat(ctx, ellipse_path(x, -10, r - 9, r - 9), '#a8dcf0', lw=4); line(ctx, [(x - 8, -4), (x + 6, -18)], lw=4, c='#ffffff')
    elif kind == 'turban':
        X(P(('M', -112, 24), ('C', -150, -50, -80, -110, 0, -108), ('C', 80, -110, 130, -60, 100, 6), ('Q', 0, 26, -112, 24), ('Z',)))
        for a, b, d, e in (((-120, -20), (-60, -70), (20, -80), (90, -60)), ((-112, 14), (-40, -40), (40, -50), (110, -26)), ((-40, -100), (0, -60), (40, -20), (60, 14))): curve(ctx, a, b, d, e, lw=4.5, c=fold(c))
        cel(ctx, ellipse_path(36, -40, 14, 17), '#c62f36', light=(3, -3), lw=4.5)
    elif kind == 'santa':
        cel(ctx, P(('M', -96, -14), ('C', -100, -110, -40, -168, 40, -160), ('C', 120, -150, 168, -90, 172, -8), ('C', 150, -40, 128, -62, 96, -66), ('L', 92, -4), ('Q', 0, 20, -96, -14), ('Z',)), '#d0303a', light=(12, -14), lw=9)
        curve(ctx, (40, -120), (70, -110), (90, -96), (98, -66), lw=6, c='#8a1c28')
        cel(ctx, P(('M', -116, 26), ('C', -138, 0, -128, -34, -100, -34), ('Q', 0, -8, 92, -44), ('C', 122, -48, 128, -4, 106, 6), ('Q', 0, 44, -116, 26), ('Z',)), '#fffaf2', light=(4, -10), lw=8)
        cel(ctx, ellipse_path(172, 4, 31, 31), '#fffaf2', light=(6, -6), lw=7)
    elif kind == 'shako':
        c = c if c != '#2f2a3e' else '#262634'
        cel(ctx, P(('M', -16, -150), ('C', -44, -200, -20, -250, 6, -252), ('C', 34, -240, 40, -190, 22, -150), ('Z',)), '#d0303a', light=(6, -6), lw=7)
        cel(ctx, P(('M', -92, 12), ('L', -106, -150), ('Q', 0, -178, 104, -156), ('L', 92, -4), ('Q', 0, 24, -92, 12), ('Z',)), c, light=(14, -6), lw=9)
        flat(ctx, P(('M', -104, -146), ('Q', 0, -172, 104, -152), ('L', 102, -128), ('Q', 0, -148, -102, -122), ('Z',)), '#f1b53a', lw=5)
        cel(ctx, ellipse_path(20, -76, 27, 30), '#f1b53a', light=(5, -5), lw=6)
        cel(ctx, P(('M', -4, 14), ('Q', 70, 6, 92, -8), ('Q', 142, -2, 150, 18), ('Q', 80, 40, -4, 14), ('Z',)), '#15131a', lw=7)
    elif kind == 'puritan':
        c = c if c != '#2f2a3e' else '#2c2834'
        cel(ctx, P(('M', -78, 6), ('L', -56, -170), ('Q', 0, -186, 56, -172), ('L', 78, -4), ('Q', 0, 20, -78, 6), ('Z',)), c, light=(14, -6), lw=9)
        flat(ctx, P(('M', -78, 6), ('L', -72, -44), ('Q', 0, -26, 72, -50), ('L', 78, -4), ('Q', 0, 20, -78, 6), ('Z',)), '#e8dcc8', lw=6)
        for q, k in ((0, '#f1b53a'), (11, c)): flat(ctx, poly_path([(2 + q, -48 + q), (48 - q, -52 + q), (50 - q, 6 - q), (4 + q, 10 - q)]), k, lw=5)
        cel(ctx, P(('M', -168, 8), ('Q', 0, 34, 168, -8), ('C', 190, 0, 180, 24, 160, 26), ('Q', 0, 56, -160, 38), ('C', -184, 34, -188, 14, -168, 8), ('Z',)), c, light=(4, -10), lw=9)
    elif kind == 'spacecap':
        cel(ctx, P(('M', -110, 30), ('C', -124, -60, -60, -96, 0, -96), ('C', 70, -96, 112, -56, 102, 10), ('Q', 0, 34, -110, 30), ('Z',)), '#f4f4f8', light=(12, -12), lw=9)
        curve(ctx, (10, -94), (30, -60), (34, -20), (28, 20), lw=16, c='#3a5a8a'); cel(ctx, ellipse_path(-62, 4, 32, 34), '#4a5468', light=(5, -5), lw=7)
        curve(ctx, (-50, 34), (-30, 96), (40, 120), (96, 112), lw=9)
    elif kind == 'chef':
        X(P(('M', -76, 10), ('L', -80, -50), ('C', -140, -70, -120, -150, -60, -140), ('C', -30, -180, 40, -180, 60, -142), ('C', 120, -150, 134, -76, 78, -52), ('L', 76, 6), ('Q', 0, 28, -76, 10), ('Z',)), '#fffaf2')
        for x in (-36, 2, 40): line(ctx, [(x, -46), (x, -14)], lw=4, c='#c9b8c4')
    elif kind == 'hardhat':
        X(P(('M', -106, 14), ('C', -104, -70, -50, -90, 0, -90), ('C', 60, -90, 102, -60, 102, 6), ('Z',)), c if c != '#2f2a3e' else '#f0b638'); k = c if c != '#2f2a3e' else '#f0b638'
        X(P(('M', -20, -94), ('Q', 0, -106, 24, -94), ('L', 22, 4), ('L', -18, 6), ('Z',)), k); X(P(('M', -112, 8), ('C', -40, 24, 90, 18, 146, 14), ('C', 140, 36, 60, 38, 0, 40), ('C', -60, 40, -112, 34, -112, 8), ('Z',)), k)
    elif kind == 'viking':
        for sx in (1, -1): cel(ctx, P(('M', sx * 82, -10), ('C', sx * 150, -10, sx * 176, -70, sx * 158, -136), ('C', sx * 140, -80, sx * 110, -60, sx * 74, -56), ('Z',)), '#f7ecd2')
        X(P(('M', -106, 20), ('C', -104, -60, -50, -84, 0, -84), ('C', 60, -84, 100, -60, 98, 6), ('Q', 0, 24, -106, 20), ('Z',)), '#a8aeb8'); flat(ctx, P(('M', -106, -4), ('Q', 0, 14, 98, -16), ('L', 98, 10), ('Q', 0, 36, -106, 24), ('Z',)), '#d0a648', lw=4.5); line(ctx, [(4, -84), (4, 6)], lw=5)
    ctx.restore()


def hood_front(ctx, c):
    pts = []
    for i in range(33): a = math.pi * (.62 + 1.28 * i / 32); r = 1.1 if i % 2 else .94; pts.append((10 + math.cos(a) * 214 * r, -270 + math.sin(a) * 214 * r))
    inner = [(14 + math.cos(math.pi * (1.90 - 1.28 * i / 16)) * 160, -266 + math.sin(math.pi * (1.90 - 1.28 * i / 16)) * 160) for i in range(17)]
    cel(ctx, P(('M', *pts[0]), *jag(pts, 5), *[('L', *q) for q in inner], ('Z',)), '#f4e9dc', lw=OUT)

def specs(ctx):
    for x, rx, ry in ((138, 38, 50), (42, 54, 56)):
        ellipse_path(x, -296, rx, ry)(ctx); ctx.set_source_rgba(1, 1, 1, .16); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc('#d0a648')); ctx.set_line_width(4.5); ctx.stroke()
    line(ctx, [(-12, -302), (-70, -316)], lw=9)

# hats that sit over the hair; the ones that cover the ears are handled in character()
COVER = ('wig', 'hood', 'bonnet', 'furhat', 'turban')
def character(ctx, spec_, outfit_='tunic', oc=None, oc2=None, hatk=None, hc=None, expr='neutral', pose='down', t=0.0, blink=0.0,
              hold=None, glasses=False, acc=(), look=(0, 0), talk=0.0, seed=0, lean=0.0):
    s = dict(spec_); sp = s['sp']
    if s.get('eye') in ('#3d8fd1', None): s['eye'] = EYES.get(sp, '#7a4a22')
    s['_smooth'] = sp in SMOOTH; s['_oc'] = oc; s['_acc_beard'] = 'beard' in acc; s['_nohorn'] = hatk in ('furhat', 'cap', 'wig')
    if sp == 'fox': s.setdefault('_paw', '#5a2630'); s.setdefault('eartip', '#5a2630')
    if sp == 'panda': s['_paw'] = s['hair']; s['earcolor'] = s['hair']
    if sp in ('wolf', 'husky', 'coyote', 'jackal'): s.setdefault('eartip', dark(s['fur'], .3))
    if hold and pose == 'down': pose = 'hold'
    if expr == 'shrug': expr = 'smug'
    tt = t + seed * 1.37
    br = math.sin(tt * 2.2); bob = math.sin(tt * 1.9) * .026 + math.sin(tt * .83 + seed) * .018; sway = math.sin(tt * 1.25) * .014 + lean; jy = 0
    if expr == 'laugh': bob += math.sin(tt * 12) * .022; jy = -abs(math.sin(tt * 6)) * 9
    if expr in ('shock', 'gag'): bob += math.sin(tt * 28) * .005
    if pose == 'cheer': jy = -abs(math.sin(tt * 4.2)) * 20
    if expr == 'angry': bob += math.sin(tt * 20) * .004
    tilt = dict(sad=.09, tired=.05, sleep=.16, smug=-.05, laugh=-.09, shock=-.04, happy=-.02, worried=.03, gag=.07).get(expr, 0)
    tw = max(0, math.sin(tt * .9 + seed) - .94) * 1.6 * math.sin(tt * 26) + dict(sad=-.12, worried=-.08, tired=-.08, angry=-.12).get(expr, 0)
    ctx.save(); ctx.translate(0, 700); ctx.rotate(sway); ctx.translate(0, -700 + jy)
    slv = s['fur'] if outfit_ in ('none', 'toga', 'armor') else ('#f6ede0' if outfit_ == 'apron' else oc or '#3b4a6b')
    cuff = '#f6ede0' if outfit_ in ('coat', 'suit') else shade(slv, .3) if outfit_ in ('uniform', 'military', 'jacket') else '#f4e9dc' if outfit_ == 'parka' else lite(slv, .10) if outfit_ not in ('none', 'toga', 'armor', 'dress', 'tunic') else None
    short = outfit_ in ('dress', 'toga', 'armor', 'tunic', 'robe_')
    scol = {'toga': '#f3e9dc', 'armor': '#c08c3c'}.get(outfit_, slv)
    near, far = poses(pose, tt, seed)
    if 'wings' in acc:
        fl = math.sin(tt * 5) * .16
        for sx in (-1, 1):
            ctx.save(); ctx.translate(sx * 120, 130); ctx.scale(sx, 1); ctx.rotate(-.05 + fl)
            c = '#5c4a78'; wg = P(('M', 0, -30), ('C', 90, -210, 210, -340, 360, -390), ('C', 372, -300, 400, -200, 470, -110), ('Q', 380, -120, 340, -20), ('Q', 270, -60, 220, 60), ('Q', 150, 0, 90, 130), ('Q', 40, 80, 0, 150), ('Z',))
            cel(ctx, wg, c, light=(-14, -14), lw=OUT)
            for p in (((0, 0), (160, -200), (260, -320), (360, -390)), ((20, 10), (140, -140), (250, -120), (340, -20)), ((10, 30), (90, -50), (160, -20), (220, 60))): curve(ctx, *p, lw=8, c=dark(c, .45))
            ctx.restore()
    tail(ctx, s, tt)
    if pose != 'chin': arm(ctx, s, far, 1, scol, cuff, short, True)
    ctx.save(); ctx.scale(1 + br * .004, 1); outfit(ctx, s, outfit_, oc, oc2); ctx.restore()
    if hatk == 'hood': cel(ctx, P(('M', -140, 40), ('C', -330, -60, -330, -440, -110, -500), ('C', 60, -540, 220, -450, 226, -320), ('L', 150, 20), ('Z',)), dark(hc or '#3a4a6a', .12), light=(20, -14), lw=OUT)
    neck(ctx, s, outfit_)
    if outfit_ in ('coat', 'suit'): collar(ctx)
    elif outfit_ in ('uniform', 'military', 'jacket', 'smock', 'prison', 'parka'): collar(ctx, lite(oc, .08) if outfit_ != 'parka' else '#f4e9dc')
    elif outfit_ == 'sweater': cel(ctx, P(('M', -134, -50), ('C', -60, 0, 70, 0, 138, -56), ('L', 150, 18), ('C', 80, 80, -80, 84, -146, 24), ('Z',)), oc, light=(14, -10), lw=OUT)
    accessories(ctx, s, acc, oc2)
    if hold:
        ctx.save(); ctx.translate(74, 380 + math.sin(tt * 1.7 + seed) * 5); ctx.rotate(math.sin(tt * 1.3) * .02); ctx.scale(1.55, 1.55); draw_held(ctx, hold, 0, 0); ctx.restore()
    if pose not in ('cover',): arm(ctx, s, near, -1, scol, cuff, short, False)
    ctx.save(); ctx.translate(0, br * -3); ctx.translate(0, -70); ctx.rotate(tilt + bob); ctx.translate(0, 70)
    hs = s.get('hairstyle', 'tuft')
    if s.get('wool') or s.get('mane') or sp in ('tortoise', 'seal', 'walrus', 'elephant'): hs = None if hs == 'tuft' else hs
    if hatk in COVER or hatk in ('helmet', 'roman', 'viking', 'goggles', 'chef', 'brodie', 'bandana', 'hardhat', 'police', 'cap', 'captain') and hs not in ('long', 'bun'): hs = None
    if hatk and hatk not in COVER and hatk not in ('laurel', 'crown') and hs in ('tuft', 'messy'): hs = 'tuft'
    head(ctx, s, expr, tt, blink, look, talk, tw, hs, hatk if hatk != 'hood' else None, hc)
    mz = s.get('mz', SHORT.get(sp, 1.0)); X = lambda x: 150 + (x - 150) * mz if x > 150 else x
    if 'mustache' in acc:
        c = s.get('mustc', s['hair']); x = X(226); w = math.sin(tt * 3) * 2
        cel(ctx, P(('M', x + 10, -206), ('C', x - 20, -218, x - 70, -196, x - 116, -170 + w), ('C', x - 140, -160, x - 160, -178, x - 156, -198 + w), ('C', x - 186, -152, x - 140, -114, x - 90, -128), ('C', x - 46, -136, x - 14, -160, x + 10, -176), ('C', x + 40, -152, x + 66, -176, x + 58, -204), ('C', x + 44, -190, x + 24, -200, x + 10, -206), ('Z',)), c, light=(4, -9), lw=7)
    if 'beard' in acc and s['snout'] not in ('beak', 'longbeak'):
        c = s.get('mustc', s.get('beardc', s['hair'])); x = X(250)
        cel(ctx, P(('M', x - 6, -168), *jag([(x - 6, -168), (x - 20, -60), (x - 54, -84), (x - 74, 20), (x - 108, -44), (90, 60), (74, -30), (20, 40), (6, -36), (-56, 10), (-54, -56), (-104, -50), (-96, -190)], 7), ('C', -50, -190, 10, -160, 60, -140), ('C', 120, -124, X(200), -130, x - 6, -168), ('Z',)), c, light=(8, -16), lw=OUT)
        for a in ((30, -70), (90, -60), (150, -66)): curve(ctx, a, (a[0] - 2, a[1] + 14), (a[0] - 6, a[1] + 30), (a[0] - 12, a[1] + 44), lw=5.5, c=fold(c))
    if glasses: specs(ctx)
    if 'eyepatch' in acc: flat(ctx, ellipse_path(45, -297, 54, 52), '#3a3444', lw=7); line(ctx, [(-120, -350), (150, -376)], lw=9)
    if expr in ('worried', 'gag') or 'sweat' in acc:
        y = -430 + (tt * 50) % 60; flat(ctx, P(('M', 196, y), ('C', 178, y + 30, 176, y + 54, 196, y + 56), ('C', 216, y + 54, 214, y + 30, 196, y), ('Z',)), '#a8dcf4', lw=5)
    if expr == 'sad': flat(ctx, P(('M', 36, -250), ('C', 20, -222, 22, -202, 36, -202), ('C', 50, -202, 52, -222, 36, -250), ('Z',)), '#a8dcf4', lw=5)
    if hatk == 'hood': hood_front(ctx, hc)
    ctx.restore()
    if pose == 'cover': arm(ctx, s, near, -1, scol, cuff, short, False)
    if pose == 'chin': arm(ctx, s, far, 1, scol, cuff, short, False)
    ctx.restore()
