"""Painted style: airbrushed shading, layered locks of fur and warm light. All characters are original.

Each character is painted once per pose as layers (tail, arms, body, head) and the layers are moved every frame."""
import sys, math, random, cairo
from PIL import Image, ImageFilter
from brush import C, sh, lt, cr, ell, fill, stroke, tline, tube, fur, lick
W, H = 1080, 1920; INKC = '#3a1238'

def soft(ctx, path, c, a, blur, clip=None, q=4):
    """Airbrush: fill path, blur it, lay it down (inside clip)."""
    T = ctx.get_target(); W, H = T.get_width(), T.get_height(); m = ctx.get_matrix(); s = cairo.ImageSurface(cairo.FORMAT_A8, W // q, H // q); k = cairo.Context(s); k.scale(1 / q, 1 / q); k.transform(m); k.set_source_rgba(1, 1, 1, 1); path(k); k.fill(); s.flush()
    im = Image.frombuffer('L', (s.get_stride(), H // q), bytes(s.get_data()), 'raw', 'L', 0, 1).filter(ImageFilter.GaussianBlur(blur / q)); s2 = cairo.ImageSurface.create_for_data(bytearray(im.tobytes()), cairo.FORMAT_A8, W // q, H // q, s.get_stride())
    ctx.save()
    if clip: clip(ctx); ctx.clip()
    ctx.identity_matrix(); ctx.scale(q, q); ctx.set_source_rgba(*C(c), a); ctx.mask_surface(s2, 0, 0); ctx.restore()

def shape(ctx, p, c, shades=(), lines=5.5, ink=INKC):
    fill(ctx, p, c)
    for (path, cc, a, b) in shades: soft(ctx, path, cc, a, b, p)
    if lines: stroke(ctx, p, ink, lines)

def lock(x0, y0, x1, y1, w, bend=0.0):
    """A leaf-shaped lock of hair or fur from base to tip."""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux; f = lambda u, v: (x0 + ux * L * u + nx * v, y0 + uy * L * u + ny * v); b = bend * L
    def p(ctx): ctx.move_to(*f(0, -w * .35)); ctx.curve_to(*f(.30, -w * .75 + b * .6), *f(.72, -w * .55 + b), (x1), (y1)); ctx.curve_to(*f(.80, w * .35 + b * .9), *f(.38, w * .85 + b * .5), *f(0, w * .35)); ctx.close_path()
    return p
def hair(ctx, x0, y0, x1, y1, w, bend, c, dk, hi):
    p = lock(x0, y0, x1, y1, w, bend); mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    shape(ctx, p, c, [(ell(x0, y0, w * 1.1, w * 1.1), dk, .75, 22), (lock(x0 - w * .2, y0 + w * .75, x1, y1 + w * .7, w * .7, bend), dk, .55, 14), (lock(mx, my - w * .3, x1 * .8 + x0 * .2, y1 * .8 + y0 * .2, w * .22, bend), hi, .8, 7)], 5)

def bg_hearth(ctx, t=0.0):
    g = cairo.LinearGradient(0, 0, W, 0); [g.add_color_stop_rgb(a, *C(c)) for a, c in ((0, '#1c1a30'), (.45, '#3a1f2a'), (1, '#6a2f1c'))]; ctx.set_source(g); ctx.paint(); rnd = random.Random(4)
    # window with snow
    ctx.rectangle(300, 90, 360, 560); ctx.set_source_rgb(*C('#4a2a20')); ctx.fill(); ctx.rectangle(326, 116, 308, 508); g = cairo.LinearGradient(0, 116, 0, 624); g.add_color_stop_rgb(0, *C('#1b2a56')); g.add_color_stop_rgb(1, *C('#4a6a9c')); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.rectangle(326, 116, 308, 508); ctx.clip()
    for i in range(46): x = rnd.uniform(326, 634); y = 116 + (rnd.uniform(0, 508) + t * rnd.uniform(30, 70)) % 508; soft(ctx, ell(x, y, 5, 5), '#ffffff', .8, 3) if i < 12 else fill(ctx, ell(x, y, rnd.uniform(2, 4), rnd.uniform(2, 4)), '#eaf4ff', .75)
    fill(ctx, ell(480, 640, 240, 40), '#e8f2ff'); ctx.restore()
    for r in ((470, 116, 18, 508), (326, 350, 308, 18)): ctx.rectangle(*r); ctx.set_source_rgb(*C('#4a2a20')); ctx.fill()
    # stone chimney and fireplace
    for y in range(-40, 1900, 92):
        x = 690 + (y // 92 % 2) * -46
        while x < 1130:
            w = rnd.uniform(90, 140); c = rnd.choice(('#7a4a36', '#8a5a40', '#6a4038', '#945f42')); p = fur([(x + 8, y + 10), (x + w / 2, y + 4), (x + w - 8, y + 10), (x + w - 5, y + 46), (x + w - 10, y + 82), (x + w / 2, y + 86), (x + 9, y + 82), (x + 4, y + 46)])
            if x + w > 706: shape(ctx, p, c, [(ell(x + w * .7, y + 74, w * .5, 26), '#2a1220', .6, 16), (ell(x + w * .35, y + 26, w * .28, 13), '#ffb070', .35, 12)], 0)
            x += w
    ar = lambda c: (c.move_to(790, 1700), c.line_to(790, 1160), c.curve_to(800, 960, 1130, 960, 1140, 1160), c.line_to(1140, 1700), c.close_path()); fill(ctx, ar, '#1c0c10')
    for r, a in ((330, .5), (220, .6), (130, .7)): soft(ctx, ell(970, 1420, r, r * 1.1), '#ff7a20', a, 70)
    for q, (w, h, c) in enumerate(((150, 420, '#f0561c'), (110, 330, '#ff9a2a'), (66, 220, '#ffe07a'))):
        for d in (-1, 0, 1):
            x = 975 + d * w * .62; hh = h * (1 - .28 * abs(d)) * (1 + .07 * math.sin(t * 8 + d * 2 + q)); soft(ctx, lambda c_, x=x, hh=hh, w=w: (c_.move_to(x - w * .5, 1640), c_.curve_to(x - w * .8, 1640 - hh * .5, x + w * .1, 1640 - hh * .6, x + math.sin(t * 7 + d) * 16, 1640 - hh), c_.curve_to(x + w * .2, 1640 - hh * .6, x + w * .8, 1640 - hh * .4, x + w * .5, 1640), c_.close_path()), c, .95, 9)
    ctx.rectangle(660, 800, 480, 74); ctx.set_source_rgb(*C('#5a2f20')); ctx.fill(); soft(ctx, ell(900, 806, 260, 12), '#ffb870', .6, 10)
    for i in range(60): x = 650 + i * 8; a = rnd.uniform(-2.8, -.3) if i % 2 else rnd.uniform(.3, 2.8); lick(ctx, x, 800, a, rnd.uniform(30, 58), 6, rnd.choice(('#1f5a3a', '#2f7a48', '#184a34')), .1)
    for x in (740, 860, 980): shape(ctx, lambda c, x=x: c.rectangle(x - 17, 690, 34, 96), '#fff0c8', [(ell(x - 12, 760, 14, 60), '#e08a50', .7, 9)], 0); soft(ctx, ell(x, 660, 60, 60), '#ffc050', .55, 26); soft(ctx, lock(x, 692, x + math.sin(t * 9 + x) * 3, 640, 12), '#fff2b0', 1, 3)
    for x, c in ((760, '#b8283a'), (930, '#2f7a4a')):
        p = lambda k, x=x: (k.move_to(x - 44, 876), k.line_to(x + 44, 876), k.line_to(x + 42, 1000), k.curve_to(x + 70, 1030, x + 60, 1086, x + 8, 1084), k.curve_to(x - 50, 1090, x - 96, 1080, x - 92, 1044), k.curve_to(x - 86, 1016, x - 44, 1016, x - 44, 980), k.close_path()); shape(ctx, p, c, [(ell(x - 40, 1040, 50, 70), '#2a0820', .65, 20), (ell(x + 26, 950, 14, 60), '#ffa060', .55, 14)], 0)
        shape(ctx, fur([(x - 54, 866), (x, 858), (x + 54, 866), (x + 56, 896), (x, 906), (x - 56, 896)], [(0, 6, 14, 9, 0)], 3), '#fff4e4', [(ell(x - 40, 900, 40, 20), '#a86a80', .6, 10)], 0)
    # tree with soft lights
    for q, (y, w) in enumerate(((420, 180), (640, 260), (880, 340), (1140, 420), (1420, 500), (1720, 560))):
        for i in range(46): x = rnd.uniform(-60, w); lick(ctx, x, y - 160 + abs(x) * .45 + rnd.uniform(-60, 60), rnd.uniform(.5, 1.3), rnd.uniform(90, 170), 16, rnd.choice(('#0f3a30', '#17503c', '#0c2c2a', '#1f6044')), .12)
    for i in range(34):
        y = rnd.uniform(330, 1880); x = rnd.uniform(-10, (y - 200) * .30); r = rnd.uniform(13, 27); c = rnd.choice(('#ffd060', '#ffe9a8', '#ff8a5a', '#ffd060', '#8ad0ff')); a = .55 + .3 * math.sin(t * 2.4 + i * 1.7); soft(ctx, ell(x, y, r * 2.2, r * 2.2), c, a * .5, 24); soft(ctx, ell(x, y, r, r), c, a + .15, 5)
    for x, y, c in ((70, 700, '#c8323c'), (210, 1010, '#e0a030'), (60, 1240, '#7a4ac8'), (250, 1400, '#c8323c')): shape(ctx, ell(x, y, 42, 42), c, [(ell(x - 18, y + 18, 34, 30), '#1a0830', .7, 14), (ell(x + 14, y - 14, 10, 10), '#ffffff', .8, 5)], 0)
    soft(ctx, ell(1080, 1300, 520, 760), '#ff8a30', .28, 150)


SP = {
 'wolf':     dict(fur='#4fb8b4', dk='#234a8a', hi='#c8fff0', light='#fff2dc', ldk='#b48ac0', hair='#ff7a5c', hdk='#9a2a6a', hhi='#ffd8a0', mark='#2f6fae', nose='#3a1a3a', inner='#ff9aa0', iris=('#7a2a10', '#f0901c', '#ffe27a'), ear='pointy', sn=1.0),
 'fox':      dict(fur='#f28038', dk='#a0304e', hi='#ffe0a0', light='#fff4e2', ldk='#c890b4', hair='#c8402e', hdk='#6a1a4a', hhi='#ffb070', mark='#5a2a48', nose='#3a1a3a', inner='#ffb0a0', iris=('#0a4a3a', '#2fb87a', '#c8ffa0'), ear='pointy', sn=1.0),
 'squirrel': dict(fur='#d0703c', dk='#7a2a50', hi='#ffd090', light='#fff0d8', ldk='#c88ab0', hair='#8a3030', hdk='#4a1444', hhi='#e88a5a', mark='#8a3a3a', nose='#4a2038', inner='#ffb0a0', iris=('#5a2a10', '#c8842c', '#ffe08a'), ear='tuft', sn=.60),
 'goat':     dict(fur='#e6deee', dk='#8a78b4', hi='#ffffff', light='#ffffff', ldk='#b0a0cc', hair='#b0a4cc', hdk='#6a5a94', hhi='#f4f0ff', mark='#6a5a80', nose='#6a4a64', inner='#ffc0c4', iris=('#6a3a10', '#d8a030', '#fff0a0'), ear='side', sn=1.02, horns=True, beard=True),
 'badger':   dict(fur='#7a84a4', dk='#363060', hi='#d0dcf4', light='#fbf4f6', ldk='#a898c4', hair='#4a4468', hdk='#241c44', hhi='#9aa0c8', mark='#3c3454', nose='#2a1a34', inner='#f0a8b0', iris=('#1a2a5a', '#4a8ae0', '#c8f0ff'), ear='round', sn=.95, stripe=True),
 'weasel':   dict(fur='#c4803e', dk='#6a2a50', hi='#ffdca0', light='#fff4de', ldk='#c894b0', hair='#7a3428', hdk='#3e1440', hhi='#d8885a', mark='#7a3a34', nose='#4a2038', inner='#ffb8a8', iris=('#3a1a5a', '#9a5ad8', '#f0c8ff'), ear='round', sn=.74),
 'raccoon':  dict(fur='#9a98b4', dk='#4a4078', hi='#e8ecff', light='#fff8f4', ldk='#b0a0cc', hair='#5a5478', hdk='#2c2450', hhi='#a8a8d0', mark='#3e3658', nose='#2a1a34', inner='#f0a8b8', iris=('#0a4a3a', '#3ab88a', '#c8ffb8'), ear='round', sn=.84, mask=True),
}
LIGHTS = {  # rim colors (outer, inner), tint
 'fire': ('#ff9a3c', '#fff0b0', '#ff8a40', .07), 'night': ('#6ab4ff', '#dcf4ff', '#28308a', .20), 'day': ('#ffd890', '#ffffff', '#ffd8a0', .04), 'dawn': ('#ff9a5a', '#ffe8b0', '#e0607a', .11), 'gold': ('#ffc040', '#fffbe0', '#ffb030', .05)}
RED, REDK = '#d02a3c', '#5a0a3a'

def ear(ctx, P, far):
    k = P['ear']; ctx.save()
    if k == 'side':
        ctx.translate(*((92, -96) if far else (-150, -96))); ctx.rotate(.5 if far else -.55); ctx.scale(.7 if far else 1, 1); sx = 1 if far else -1
        o = fur([(0, -34), (sx * 70, -62), (sx * 150, -44), (sx * 186, 0), (sx * 130, 34), (sx * 60, 42), (0, 34)][::sx]); shape(ctx, o, P['fur'], [(ell(sx * 20, 20, 70, 50), P['dk'], .8, 22)], 6); shape(ctx, fur([(sx * 20, -14), (sx * 80, -34), (sx * 150, -20), (sx * 120, 12), (sx * 60, 18)][::sx]), P['inner'], [(ell(sx * 40, 10, 40, 22), '#8a2a6a', .5, 12)], 0); ctx.restore(); return
    if k == 'round':
        ctx.translate(*((84, -158) if far else (-128, -138))); ctx.scale(.78 if far else 1, 1); shape(ctx, fur([(0, -82), (58, -58), (76, 0), (54, 60), (-54, 60), (-76, 0), (-58, -58)], [(5, 6.4, 3, 14, .3)], 3), P['fur'], [(ell(-50, 30, 44, 70), P['dk'], .8, 20), (ell(20, -70, 40, 14), P['hi'], .7, 10)], 6)
        i = ell(2, 2, 44, 46); shape(ctx, i, P['inner'], [(ell(-20, 10, 26, 44), '#8a2a6a', .7, 14)], 3.5); shape(ctx, lock(-24, 54, -4, -16, 24, .1), P['light'], [(ell(-24, 50, 24, 24), P['ldk'], .7, 10)], 3); ctx.restore(); return
    ctx.translate(*((70, -150) if far else (-104, -136))); ctx.rotate(.34 if far else -.30); 
    if far: ctx.scale(.78, .94)
    if k == 'tuft': ctx.scale(.84, .74); [shape(ctx, lock(q, -230, q * 2.2, -380, 24, .06), P['mark'], [(ell(q, -240, 24, 40), P['dk'], .8, 12)], 5) for q in (-22, 22, 0)]
    o = fur([(-70, 60), (-84, -50), (-60, -170), (-14, -268), (10, -266), (50, -176), (74, -70), (70, 56), (0, 90)], [(.1, 1.3, 3, 20, -.6), (6.2, 7.2, 3, 16, .6)], 3)
    shape(ctx, o, P['fur'], [(ell(-70, 20, 60, 160), P['dk'], .75, 30), (ell(0, -240, 70, 74), P['mark'], .95, 16), (ell(50, -60, 20, 100), P['hi'], .6, 16)], 6)
    shape(ctx, fur([(-34, 46), (-44, -50), (-24, -146), (2, -204), (30, -144), (46, -50), (44, 40), (0, 70)]), P['inner'], [(ell(-30, -40, 34, 140), '#8a2a6a', .75, 22), (ell(30, 0, 18, 80), '#ffe0c0', .7, 16)], 3.5)
    for a in ((-46, 60, -20, -90, 22), (-22, 74, 0, -64, 22), (46, 56, 22, -84, 22), (20, 74, 12, -44, 20)): shape(ctx, lock(*a, .08), P['light'], [(ell(a[0], a[1], 30, 40), P['ldk'], .7, 16)], 3)
    ctx.restore()

def eye(ctx, P, X, far, ex, blink):
    """ex: open, laugh, shock, angry, smug, tired, sad, worried"""
    x0, x1, cy = (118, 166, -56) if far else (-38, 64, -44); m = (x0 + x1) / 2
    if blink or ex == 'laugh':
        d = 1 if blink else -1; b = cy + (12 if blink else 14); tline(ctx, [(x0 - 6, b), (m - (x1 - x0) * .2, b + d * 24), (m + (x1 - x0) * .22, b + d * 24), (x1 + 6, b)], 17 if not far else 14, INKC)
    else:
        up = 10 if ex == 'shock' else 0
        if far: p = lambda c: (c.move_to(118, -34), c.curve_to(116, -82 - up, 142, -98 - up, 164, -80 - up), c.curve_to(168, -56, 160, -30, 146, -22), c.curve_to(134, -20, 124, -24, 118, -34), c.close_path()); ix, iy, r, sx = 145, -54, 31, .66
        else: p = lambda c: (c.move_to(-38, -26), c.curve_to(-26, -78 - up * 1.6, 36, -92 - up * 1.6, 64, -42), c.curve_to(60, -12, 34, -2, 8, -4), c.curve_to(-12, -6, -28, -14, -38, -26), c.close_path()); ix, iy, r, sx = 22, -42, 40, .92
        if ex == 'shock': r *= .66
        fill(ctx, p, '#fffaf2'); ctx.save(); p(ctx); ctx.clip(); ctx.save(); ctx.translate(ix, iy); ctx.scale(sx, 1); g = cairo.LinearGradient(0, -r, 0, r); [g.add_color_stop_rgb(a, *C(c)) for a, c in zip((0, .5, 1), P['iris'])]; ctx.arc(0, 0, r, 0, 7); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*C(P['iris'][0])); ctx.set_line_width(4); ctx.stroke(); fill(ctx, ell(0, 0, r * .42, r * .52), '#1c0a1c'); ctx.restore()
        fill(ctx, ell(ix - 9 * sx, iy - 13, 9 * sx, 10), '#ffffff'); fill(ctx, ell(ix + 12 * sx, iy + 12, 4.5, 5), '#ffffff', .9)
        lid = {'angry': (-88, -52) if not far else (-54, -84), 'smug': (-54, -54), 'tired': (-46, -46), 'sad': (-52, -76) if not far else (-78, -58), 'worried': (-60, -84) if not far else (-84, -64)}.get(ex)
        ctx.restore(); soft(ctx, lambda c: c.rectangle(ix - 90, iy - 74, 180, 40), '#5a2a7a', .55, 12, p)
        if lid:
            ctx.save(); p(ctx); ctx.clip(); c_ = P['mark'] if P.get('mask') or P.get('stripe') else P['fur']; ctx.move_to(x0 - 14, -160); ctx.line_to(x1 + 14, -160); ctx.line_to(x1 + 14, lid[1]); ctx.line_to(x0 - 14, lid[0]); ctx.close_path(); ctx.set_source_rgb(*mix_(c_, P['dk'], .3)); ctx.fill(); ctx.restore(); tline(ctx, [(x0 - 8, lid[0]), (m, (lid[0] + lid[1]) / 2 - 4), (x1 + 8, lid[1])], 15, INKC)
        elif far: tline(ctx, [(114, -30), (116, -76 - up), (142, -97 - up), (168, -82 - up)], 13, INKC)
        else: tline(ctx, [(-54, -20), (-30, -64 - up * 1.4), (16, -81 - up * 1.4), (54, -62 - up), (68, -34)], 17, INKC)
        if far: tline(ctx, [(122, -28), (138, -20), (152, -24)], 6, INKC)
        else: tline(ctx, [(-26, -11), (8, -1), (46, -9)], 6, INKC)

def brow(ctx, P, ex):
    c = P['hdk']; h = {'shock': -26, 'angry': 16, 'laugh': -10, 'smug': 2, 'tired': 6}.get(ex, 0); a = {'angry': 20, 'sad': -18, 'worried': -20}.get(ex, 0)
    tline(ctx, [(-44, -112 + h - a), (6, -132 + h), (56, -112 + h + a)], 19, c); tline(ctx, [(116, -112 + h + a), (142, -128 + h), (172, -108 + h - a)], 15, c)

def mix_(a, b, t): return tuple(x + (y - x) * t for x, y in zip(C(a), C(b)))

def hats(ctx, kind, c=None):
    if kind == 'santa':
        end = lock(-60, -330, -330, -120, 120, -.34); shape(ctx, end, RED, [(lock(-90, -270, -330, -120, 70, -.30), REDK, .8, 22), (lock(-90, -340, -250, -260, 24, -.2), '#ff9a70', .7, 14)], 6)
        shape(ctx, lambda k: (k.move_to(-158, -132), k.curve_to(-180, -300, -40, -390, 40, -330), k.curve_to(110, -290, 130, -210, 122, -150), k.curve_to(40, -210, -80, -200, -158, -132), k.close_path()), RED, [(ell(-150, -200, 80, 120), REDK, .8, 34), (ell(60, -290, 60, 40), '#ff9a60', .75, 24)], 6)
        shape(ctx, fur([(-330, -156), (-294, -134), (-290, -92), (-326, -68), (-362, -90), (-364, -134)], [(0, 6, 15, 13, .1)], 2), '#fff6ea', [(ell(-350, -86, 40, 34), '#9a7ac0', .75, 14)], 5)
        shape(ctx, fur([(-172, -150), (-90, -208), (20, -220), (120, -180), (140, -136), (110, -124), (20, -164), (-80, -150), (-150, -102)], [(0, 3.4, 15, 15, .2), (5, 8.4, 13, 13, .1)], 4), '#fff6ea', [(ell(-130, -120, 80, 44), '#9a7ac0', .8, 20), (ell(110, -160, 40, 20), '#ffd0a0', .8, 14)], 5)
    elif kind == 'shako':
        ctx.save(); ctx.translate(-18, -156); ctx.rotate(-.05); B, K = '#34345a', '#12102c'
        shape(ctx, fur([(4, -270), (34, -330), (26, -390), (0, -404), (-28, -380), (-30, -322)], [(0, 6, 14, 10, .2)], 2), RED, [(ell(-20, -330, 22, 60), REDK, .8, 12)], 5.5)
        shape(ctx, lambda k: (k.move_to(-128, 10), k.line_to(-142, -230), k.curve_to(-60, -276, 70, -276, 138, -236), k.line_to(134, -10), k.curve_to(60, -50, -60, -46, -128, 10), k.close_path()), B, [(ell(-130, -110, 60, 150), K, .9, 34), (ell(80, -140, 26, 110), '#8a90d0', .7, 22)], 6.5)
        shape(ctx, lambda k: (k.move_to(-142, -230), k.curve_to(-60, -276, 70, -276, 138, -236), k.line_to(138, -198), k.curve_to(70, -238, -60, -238, -140, -192), k.close_path()), '#f0b43c', [(ell(-120, -210, 50, 30), '#7a3010', .8, 14), (ell(70, -250, 40, 10), '#fffbe0', .8, 8)], 5)
        shape(ctx, fur([(34, -178), (66, -140), (62, -96), (34, -72), (6, -96), (2, -140)]), '#f0b43c', [(ell(14, -90, 24, 34), '#7a3010', .8, 12), (ell(46, -150, 10, 14), '#fffbe0', .9, 6)], 5); tline(ctx, [(34, -156), (34, -124), (34, -92)], 7, '#a86a1c')
        shape(ctx, lambda k: (k.move_to(10, -30), k.curve_to(80, -46, 120, -34, 140, -8), k.curve_to(190, 6, 206, 28, 190, 36), k.curve_to(130, 26, 60, 6, 10, -30), k.close_path()), '#1c1a34', [(ell(130, -4, 50, 8), '#a8b0f0', .9, 8)], 5.5); ctx.restore()
    elif kind == 'bicorne':
        ctx.save(); ctx.translate(-10, -150); shape(ctx, lambda k: (k.move_to(-250, 40), k.curve_to(-210, -120, -100, -230, 10, -230), k.curve_to(120, -226, 220, -110, 250, 24), k.curve_to(170, -40, 80, -58, 0, -52), k.curve_to(-90, -50, -180, -20, -250, 40), k.close_path()), '#2c2e54', [(ell(-190, 0, 120, 90), '#0e0c28', .9, 34), (ell(90, -160, 70, 34), '#8088c8', .7, 24)], 6.5)
        tline(ctx, [(-232, 24), (-150, -120), (10, -206), (160, -120), (232, 8)], 14, '#f0b43c'); shape(ctx, ell(60, -120, 30, 30), RED, [(ell(48, -106, 20, 20), REDK, .7, 8)], 5); fill(ctx, ell(60, -120, 12, 12), '#fff6ea'); ctx.restore()

def horn_rings(ctx, x, w):
    p = lock(x, -150, x - 150 * w, -330, 58, -.24); ctx.save(); p(ctx); ctx.clip()
    for q in range(5): u = .16 + q * .15; cx, cy = x - 150 * w * u, -150 - 180 * u; tline(ctx, [(cx - 50, cy + 22), (cx, cy + 10), (cx + 50, cy - 26)], 5, '#8a6048')
    ctx.restore(); stroke(ctx, p, INKC, 6)
def head(ctx, P, ex='open', hat=None, blink=False, glasses=False):
    ex, _, mo = ex.partition('+'); mo = mo or ex; k = P['sn']; X = lambda x: 96 + (x - 96) * k if x > 96 else x; F = lambda pts: [(X(x), y) for x, y in pts]
    if P.get('horns'):
        for x, w in ((62, .8), (-56, 1)): shape(ctx, lock(x, -150, x - 150 * w, -330, 58, -.24), '#c8a878', [(lock(x - 10, -130, x - 150 * w, -326, 40, -.2), '#5a3050', .8, 16)], 6); horn_rings(ctx, x, w)
    if hat != 'bicorne' or P['ear'] == 'side': ear(ctx, P, True)
    ear(ctx, P, False)
    for a in ((-120, 60, -290, 96, 50, .10), (-130, 90, -270, 176, 52, .10), (-110, 110, -216, 236, 52, .10), (-80, 120, -140, 262, 50, .08), (-40, 120, -62, 266, 46, .06)): shape(ctx, lock(*a), P['light'], [(ell(a[0], a[1], 90, 90), P['ldk'], .85, 26), (lock(a[0], a[1] + 24, a[2], a[3] + 16, 24, .1), P['ldk'], .6, 10)], 5)
    sp = fur(F([(-20, -192), (76, -160), (128, -96), (172, -28), (236, 6), (262, 50), (240, 92), (178, 120), (112, 158), (20, 176), (-96, 150), (-186, 84), (-206, -30), (-140, -146)]), [(9.4, 11.0, 4, 40, -.7), (11.0, 12.2, 3, 44, -.6)], 7)
    light = fur(F([(96, -20), (150, -8), (236, 6), (300, 40), (290, 130), (120, 230), (-300, 260), (-300, 60), (-190, 40), (-120, 34), (-50, 40), (20, 30), (66, 8)]), [(7.4, 10.0, 6, 34, -.5)], 5)
    ctx.save(); fill(ctx, sp, P['fur'])
    for q, c, a, b in ((ell(-190, -60, 90, 180), P['dk'], .85, 40), (ell(20, 190, 240, 50), P['dk'], .5, 34), (ell(40, -120, 90, 40), P['hi'], .55, 30), (ell(-120, -40, 50, 34), P['mark'], .5, 14)): soft(ctx, q, c, a, b, sp)
    sp(ctx); ctx.clip(); fill(ctx, light, P['light'])
    if P.get('stripe'):
        fill(ctx, fur(F([(70, -210), (110, -110), (130, -40), (150, 10), (-300, 60), (-300, -210)])), P['light']); soft(ctx, ell(-170, -60, 90, 170), P['ldk'], .8, 40)
        q = fur(F([(200, 6), (150, -84), (80, -108), (-20, -116), (-130, -110), (-230, -90), (-230, 10), (-120, 16), (-10, 16), (80, 14)]), [(5.2, 6, 3, 20, 0)], 3); fill(ctx, q, P['mark']); soft(ctx, ell(-150, -40, 100, 70), '#1a1030', .7, 26, q); soft(ctx, ell(60, -90, 80, 16), '#8a80b0', .6, 14, q)
    if P.get('mask'):
        q = fur(F([(176, -70), (150, -100), (100, -84), (40, -106), (-50, -96), (-130, -30), (-180, 60), (-100, 48), (-20, 26), (60, 20), (110, -6), (150, -14)]), [(5, 7, 4, 30, .3)], 3); fill(ctx, q, P['mark']); soft(ctx, ell(-110, 20, 90, 50), '#1a1030', .6, 20, q); soft(ctx, ell(10, -92, 80, 12), '#8a80b0', .6, 12, q)
    for q, c, a, b in ((ell(-150, 130, 130, 70), P['ldk'], .85, 34), (ell(110, 176, 170, 44), P['ldk'], .9, 24), (ell(X(150), 30, 70, 20), '#ffffff', .8, 18), (ell(6, 70, 46, 24), '#ff7a80', .50, 18), (ell(90, 10, 30, 40), P['ldk'], .28, 18)): soft(ctx, q, c, a, b, light)
    ctx.restore()
    for a in ((-150, 60, -196, 104), (-120, 84, -160, 132), (-90, 104, -118, 150)): tline(ctx, [(a[0], a[1]), ((a[0] + a[2]) / 2 + 8, (a[1] + a[3]) / 2 + 8), (a[2], a[3])], 5, mix_(P['ldk'], P['dk'], .3))
    stroke(ctx, sp, INKC, 6.5)
    if P.get('beard'):
        for a in ((40, 150, 10, 250, 44, .1), (76, 150, 60, 292, 50, .06), (110, 146, 112, 260, 44, -.06)): shape(ctx, lock(*a), P['light'], [(ell(a[0], a[1], 60, 40), P['ldk'], .9, 18)], 5)
    # mouth
    L = lambda pts, w: tline(ctx, F(pts), w, INKC)
    if mo in ('open', 'laugh', 'shock', 'sick'):
        D = {'open': 0, 'laugh': 22, 'shock': 30, 'sick': 10}[mo]
        if mo == 'shock': m = lambda c: (c.move_to(X(100), 92), c.curve_to(X(130), 104, X(186), 104, X(214), 88), c.curve_to(X(214), 140 + D, X(170), 150 + D, X(142), 146 + D), c.curve_to(X(106), 142 + D, X(94), 116 + D * .5, X(100), 92), c.close_path())
        else: m = lambda c: (c.move_to(62, 78), c.curve_to(X(100), 104, X(170), 106, X(222), 82), c.curve_to(X(206), 122 + D, X(160), 146 + D, X(122), 142 + D), c.curve_to(90, 138 + D, 68, 112 + D * .5, 62, 78), c.close_path())
        fill(ctx, m, '#7a1a3a'); soft(ctx, ell(X(136), 142 + D, 48, 24 + D * .3), '#ff7a88', 1, 6, m); ctx.save(); m(ctx); ctx.clip(); fill(ctx, lambda c: (c.move_to(X(184), 94), c.line_to(X(202), 88), c.line_to(X(192), 112), c.close_path()), '#fffaf0'); ctx.restore(); stroke(ctx, m, INKC, 5.5)
        if mo != 'shock': L([(50, 58), (58, 76), (84, 94)], 8)
        L([(84, 94), (150, 106), (222, 84), (250, 64)], 8)
    elif mo in ('angry', 'sad', 'worried', 'tired'): L([(58, 122), (84, 98), (150, 98), (222, 84), (250, 64)], 9)
    else: L([(44, 56), (62, 86), (110, 106), (170, 104), (224, 84), (250, 64)], 9)
    for x, y in ((150, 62), (174, 70), (166, 48), (194, 58)): fill(ctx, ell(X(x), y, 4, 4), mix_(P['ldk'], P['dk'], .5))
    ctx.save(); ctx.translate(X(262) - 262, 0); shape(ctx, lambda c: (c.move_to(212, -4), c.curve_to(232, -16, 270, -6, 276, 14), c.curve_to(280, 36, 262, 50, 248, 48), c.curve_to(228, 44, 208, 22, 212, -4), c.close_path()), P['nose'], [(ell(240, 2, 18, 7), '#ffe8f0', .9, 5), (ell(268, 30, 8, 14), '#ff8a50', .5, 6)], 5); ctx.restore()
    eye(ctx, P, X, True, ex, blink); eye(ctx, P, X, False, ex, blink)
    if ex == 'sad' and not blink: shape(ctx, lambda c: (c.move_to(20, -2), c.curve_to(2, 26, 6, 48, 20, 48), c.curve_to(36, 48, 38, 26, 20, -2), c.close_path()), '#a8e0ff', [(ell(14, 38, 8, 8), '#4a8ad0', .7, 4)], 4)
    if ex in ('worried', 'sick'): shape(ctx, lambda c: (c.move_to(-96, -96), c.curve_to(-118, -60, -112, -36, -96, -36), c.curve_to(-78, -36, -76, -60, -96, -96), c.close_path()), '#a8e0ff', [(ell(-102, -46, 10, 8), '#4a8ad0', .7, 4)], 4)
    if glasses:
        for x, rx in ((14, 62), (143, 34)): ell(x, -44, rx, 58)(ctx); ctx.set_source_rgba(1, 1, 1, .13); ctx.fill_preserve(); ctx.set_source_rgb(*C('#7a4a14')); ctx.set_line_width(12); ctx.stroke_preserve(); ctx.set_source_rgb(*C('#f0c050')); ctx.set_line_width(6); ctx.stroke()
        tline(ctx, [(76, -52), (92, -62), (110, -54)], 9, '#c08a28'); tline(ctx, [(-48, -52), (-100, -62), (-150, -66)], 9, '#c08a28')
    hats(ctx, hat)
    fr = ((-96, -150, -150, -10, 46, .16), (-60, -160, -96, -36, 46, .12), (104, -146, 150, -92, 28, -.2), (60, -156, 116, -72, 40, -.22), (-10, -164, 60, -58, 54, -.22), (-36, -160, -14, -52, 50, -.10))
    if hat in ('shako', 'bicorne'): fr = ((-104, -140, -152, -20, 40, .16), (-70, -146, -110, -52, 38, .12), (66, -164, 116, -108, 28, -.22), (0, -166, 52, -104, 36, -.22), (-34, -160, -14, -96, 36, -.10))
    if not hat: fr = ((-110, -160, -190, -40, 54, .16), (-40, -190, -150, -250, 60, .2), (0, -196, -60, -290, 58, .16), (50, -184, 60, -286, 54, -.1)) + fr
    if not P.get('horns'):
        if not hat:
            for a in fr[:4]: hair(ctx, *a, P['hair'], P['hdk'], P['hhi'])
            fr = fr[4:]
        cap = fur([(-128, -128), (-96, -172), (-20, -196), (60, -180), (118, -140), (104, -96), (0, -128), (-90, -96)]); fill(ctx, cap, P['hair']); soft(ctx, ell(-60, -120, 110, 26), P['hdk'], .5, 16, cap)
        for a in fr: hair(ctx, *a, P['hair'], P['hdk'], P['hhi'])
    if ex not in ('open', 'laugh') or P.get('horns'): brow(ctx, P, ex)

def tail(ctx, P):
    if P['ear'] == 'side': return
    big = 1.18 if P['ear'] == 'tuft' else .84 if P['ear'] == 'round' else 1; ctx.save(); ctx.translate(-100, 700); ctx.scale(big, big); ctx.translate(100, -700)
    p = fur([(-90, 860), (-260, 850), (-390, 740), (-440, 570), (-410, 400), (-330, 280), (-230, 250), (-180, 310), (-220, 350), (-250, 440), (-200, 560), (-110, 640)], [(.8, 5.0, 9, 64, .8), (8.0, 10.6, 5, 40, .5)], 21)
    shape(ctx, p, P['fur'], [(ell(-420, 640, 110, 260), P['dk'], .8, 60), (ell(-160, 800, 160, 100), P['dk'], .8, 50), (ell(-290, 620, 34, 130), P['hi'], .55, 34)], 7); ctx.save(); p(ctx); ctx.clip()
    if P.get('mask'):
        for q in range(4): z = fur([(-560 + q * 70, 640 - q * 130), (-300 + q * 10, 700 - q * 130), (-120, 660 - q * 120), (-120, 610 - q * 120), (-300 + q * 10, 640 - q * 130), (-560 + q * 70, 570 - q * 130)], [(0, 2, 6, 20, 0)], q); fill(ctx, z, P['mark'])
    else:
        z = fur([(-600, 520), (-440, 500), (-380, 440), (-300, 450), (-220, 400), (-140, 380), (-140, 160), (-600, 160)], [(.4, 4.6, 8, -60, .2)], 5); fill(ctx, z, P['light'] if P['ear'] == 'pointy' else P['hair']); soft(ctx, ell(-420, 380, 70, 130), P['ldk'] if P['ear'] == 'pointy' else P['hdk'], .85, 34, z)
    ctx.restore(); stroke(ctx, p, INKC, 7); ctx.restore()

def coat(ctx, P, col_, dk, trim=RED, scarf=True, kind='military'):
    p = fur([(-90, 190), (100, 180), (220, 226), (276, 340), (250, 520), (226, 720), (270, 1480), (-290, 1480), (-236, 720), (-262, 520), (-286, 350), (-216, 236)])
    shape(ctx, p, col_, [(ell(-270, 560, 120, 420), dk, .85, 60), (ell(0, 250, 240, 60), dk, .8, 40), (ell(200, 520, 34, 300), '#ffb070', .45, 30), (ell(-40, 520, 60, 260), lt(col_, .45), .5, 46), (ell(0, 1140, 320, 320), dk, .7, 80)], 7); tline(ctx, [(40, 280), (62, 520), (56, 760), (70, 1480)], 9, mix_(dk, '#100828', .4))
    for y in range(340, 1400, 104):
        for dx in (0, 1): x = 4 + dx * 112; shape(ctx, ell(x, y, 19, 19), '#f0b43c', [(ell(x - 8, y + 9, 13, 12), '#7a3010', .8, 5), (ell(x + 6, y - 6, 6, 5), '#fffbe0', .95, 3)], 4)
        tline(ctx, [(24, y), (60, y + 7), (98, y)], 9, '#f3ead8')
    tk = mix_(trim, '#200838', .62)
    if not scarf:
        for s_, x in ((-1, -200), (1, 200)): shape(ctx, fur([(x - 70, 250), (x, 216), (x + 70, 250), (x + 74, 292), (x, 280), (x - 74, 292)], [(3.0, 5.0, 8, 34, 0)], 3), '#f0b43c', [(ell(x - 30, 290, 60, 26), '#7a3010', .7, 14), (ell(x + 20, 236, 30, 10), '#fffbe0', .8, 8)], 5)
    c = lambda k: (k.move_to(-128, 190), k.curve_to(-60, 270, 70, 270, 140, 180), k.line_to(158, 240), k.curve_to(80, 340, -80, 340, -150, 250), k.close_path()); shape(ctx, c, trim, [(ell(-110, 260, 80, 50), tk, .8, 20), (ell(100, 230, 40, 20), lt(trim, .5), .7, 14)], 6)
    if scarf:
        shape(ctx, lambda k: (k.move_to(-86, 270), k.line_to(-14, 292), k.curve_to(-20, 400, -30, 480, -36, 560), k.line_to(-120, 540), k.curve_to(-104, 440, -96, 360, -86, 270), k.close_path()), trim, [(ell(-110, 420, 34, 160), tk, .8, 20), (ell(-40, 400, 10, 100), lt(trim, .5), .5, 10)], 6); [tline(ctx, [(-116 + i * 18, 546 + i * 4), (-120 + i * 18, 566 + i * 4), (-120 + i * 18, 588 + i * 4)], 8, tk) for i in range(5)]
    for a in ((-70, 150, -110, 268, 44, .08), (90, 150, 130, 262, 44, -.08), (-30, 160, -46, 306, 50, .05), (56, 160, 76, 304, 50, -.05), (10, 160, 16, 330, 56, 0)): shape(ctx, lock(*a), P['light'], [(ell(a[0], a[1] + 10, 90, 70), P['ldk'], .95, 24)], 5)

def arm(ctx, a, b, d, w0, w1, col_, CD, trim):
    md = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); p1, _ = tube([a, md(a, b), b], [w0, w0, w1]); p2, _ = tube([b, md(b, d), d], [w1, w1, w1 * .84]); e1, e2 = ell(*a, w0 / 2, w0 / 2), ell(*b, w1 / 2, w1 / 2); hi = lt(col_, .5)
    for p in (p1, p2, e1, e2): stroke(ctx, p, INKC, 13)
    ctx.push_group(); [fill(ctx, p, col_) for p in (e1, p1, e2, p2)]; ctx.set_operator(cairo.OPERATOR_ATOP)
    soft(ctx, tube([(a[0] - w0 * .5, a[1]), (b[0] - w1 * .45, b[1] + w1 * .45), (d[0], d[1] + w1 * .55)], [w0 * .5, w1 * .7, w1 * .5])[0], CD, .7, 30); soft(ctx, ell(a[0] + 12, a[1] + 60, 28, 110), hi, .6, 28); soft(ctx, tube([(b[0], b[1] - w1 * .3), ((b[0] + d[0]) / 2, (b[1] + d[1]) / 2 - w1 * .3), (d[0], d[1] - w1 * .3)], [16, 22, 16])[0], hi, .5, 14)
    ctx.set_operator(cairo.OPERATOR_OVER); ctx.pop_group_to_source(); ctx.paint(); ang = math.atan2(d[1] - b[1], d[0] - b[0]); ux, uy = math.cos(ang), math.sin(ang)
    for f in (.2, .45, .7): L = math.hypot(d[0] - b[0], d[1] - b[1]) * f; g = lambda u, v: (b[0] + ux * (L + u) - uy * v, b[1] + uy * (L + u) + ux * v); tline(ctx, [g(-4, -w1 * .42), g(12, -w1 * .2), g(10, w1 * .05)], 7, mix_(CD, '#100828', .25))
    ctx.save(); ctx.translate(*d); ctx.rotate(ang); w = w1 * .52; shape(ctx, lambda c: (c.move_to(-34, -w), c.line_to(16, -w - 5), c.curve_to(26, 0, 26, 0, 16, w + 5), c.line_to(-34, w), c.curve_to(-24, 0, -24, 0, -34, -w), c.close_path()), trim, [(ell(-10, w, 60, 26), mix_(trim, '#200838', .6), .8, 12)], 6); ctx.restore(); return ang

def fingers(ctx, P, rows, x0=-60):
    for y, L, a in rows:
        ctx.save(); ctx.translate(x0, y); ctx.rotate(a); L -= x0; p = lambda c: (c.move_to(0, -21), c.curve_to(40, -26, L - 20, -26, L - 4, -10), c.curve_to(L + 8, 6, L - 6, 21, L - 26, 20), c.curve_to(60, 22, 20, 20, 0, 18), c.close_path()); shape(ctx, p, P['mark'], [(ell(20, 14, 60, 14), P['dk'], .9, 10), (ell(L - 40, -12, 26, 6), P['hi'], .75, 6)], 5); ctx.restore()
def paw(ctx, P, x, y, a, kind='open', flip=1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(1, flip)
    if kind == 'open': fingers(ctx, P, ((-34, 96, -.30), (-4, 112, -.04), (28, 100, .22)), 40); fingers(ctx, P, ((44, 40, 1.05),), 10)
    elif kind == 'point': fingers(ctx, P, ((-22, 136, -.04),), 40); fingers(ctx, P, ((14, 70, .3), (36, 62, .5)), 30)
    shape(ctx, fur([(-20, -46), (40, -58), (92, -44), (108, 0), (90, 46), (36, 58), (-20, 46)]), P['mark'], [(ell(20, 44, 80, 30), P['dk'], .9, 18), (ell(50, -36, 34, 10), P['hi'], .55, 10)], 6)
    if kind == 'fist': [tline(ctx, [(70, q), (96, q + 3), (112, q + 1)], 7, INKC) for q in (-18, 14)]
    ctx.restore()

def held(ctx, what):
    if what == 'mug':
        CD = '#2f2a5e'; shape(ctx, lambda c: (c.new_sub_path(), c.arc(92, 6, 50, -1.5, 1.6), c.arc_negative(88, 6, 28, 1.6, -1.5), c.close_path()), '#c8d0e0', [(ell(110, 40, 40, 30), CD, .7, 12)], 5.5)
        shape(ctx, lambda c: (c.move_to(-86, -76), c.line_to(88, -76), c.curve_to(88, 10, 84, 60, 74, 92), c.curve_to(30, 108, -30, 108, -74, 92), c.curve_to(-84, 60, -86, 10, -86, -76), c.close_path()), '#c8d0e0', [(ell(-80, 20, 50, 110), CD, .75, 24), (ell(60, 0, 14, 80), '#ffc890', .9, 10), (ell(-20, 0, 20, 90), '#ffffff', .6, 14)], 6); tline(ctx, [(-84, 62), (0, 80), (82, 62)], 7, '#4a4a78')
        shape(ctx, fur([(-98, -70), (-84, -110), (-40, -132), (10, -146), (60, -128), (98, -100), (100, -68), (50, -52), (0, -46), (-50, -34), (-80, -50)]), '#fff2d0', [(ell(-70, -60, 60, 40), '#c88a70', .7, 18), (ell(30, -118, 40, 14), '#ffffff', .9, 10)], 5.5)
        for i in range(16): r = random.Random(i); fill(ctx, ell(r.uniform(-60, 70), r.uniform(-116, -70), 3, 3), '#a85a30')
    elif what == 'scroll':
        shape(ctx, lambda c: (c.move_to(-110, -230), c.line_to(110, -240), c.curve_to(100, -100, 118, 40, 106, 130), c.line_to(-104, 140), c.curve_to(-120, 20, -100, -110, -110, -230), c.close_path()), '#fbeccb', [(ell(-110, -20, 60, 200), '#a86a70', .7, 30), (ell(60, -120, 40, 100), '#ffffff', .6, 26)], 6)
        for y in range(-180, 90, 36): tline(ctx, [(-72, y), (0, y - 4), (74 - (y % 5) * 9, y - 3)], 7, '#9a6a5a')
        for y in (-236, 136): shape(ctx, lambda c, y=y: (c.move_to(-126, y - 20), c.line_to(126, y - 26), c.line_to(126, y + 16), c.line_to(-126, y + 22), c.close_path()), '#e8cf9c', [(ell(-60, y + 16, 110, 14), '#8a4a50', .8, 9)], 5.5)
        shape(ctx, ell(66, 84, 25, 25), RED, [(ell(56, 94, 18, 16), REDK, .8, 6)], 4.5)

ARMS = {  # pose: near (elbow, wrist, paw angle, paw kind), far (same)
 'down':  (((-262, 590), (-196, 800), 1.4, 'fist'), ((318, 560), (262, 770), 1.75, 'fist')),
 'hold':  (((-250, 600), (-20, 566), None, 'grip'), ((318, 560), (262, 770), 1.75, 'fist')),
 'point': (((-262, 590), (-196, 800), 1.4, 'fist'), ((356, 520), (420, 330), -1.15, 'point')),
 'cheer': (((-370, 420), (-374, 170), -1.6, 'open'), ((390, 400), (400, 160), -1.5, 'open')),
 'fist':  (((-262, 590), (-196, 800), 1.4, 'fist'), ((372, 470), (376, 250), -1.5, 'fist')),
 'shrug': (((-360, 540), (-430, 400), -2.4, 'open'), ((370, 540), (440, 400), -.75, 'open')),
 'cover': (((-150, 560), (70, 260), -.9, 'fist'), ((318, 560), (262, 770), 1.75, 'fist')),
}
CW, CH, CS, OX, OY = 1360, 2580, 1.22, 660, 760
_cache = {}
def layer(fn, light, flip):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW, CH); c = cairo.Context(s); c.translate(OX, OY); c.scale(CS, CS); fn(c); s.flush(); a, b, tint, k = LIGHTS[light]
    o = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW, CH); c = cairo.Context(o); c.set_source_surface(s); c.paint(); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*C(tint), k); c.paint()
    if light == 'night': c.set_source_rgba(.05, .04, .22, .16); c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    for off, cc, al in (((-13, 5), a, .7), ((-6, 2), b, .8)):
        r = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW, CH); k_ = cairo.Context(r); k_.set_source_rgba(*C(cc), al); k_.mask_surface(s, 0, 0); k_.set_operator(cairo.OPERATOR_DEST_OUT); k_.set_source_rgb(0, 0, 0); k_.mask_surface(s, off[0] * flip, off[1]); c.set_source_surface(r); c.paint()
    o.flush(); return o

def sprites(kind, kw, ex, pose, hold, light, flip):
    key = (kind, repr(sorted(kw.items())), ex, pose, hold, light, flip)
    if key in _cache: _cache[key] = _cache.pop(key); return _cache[key]
    P = SP[kind]; cc, cd, tr = kw.get('coat', '#7a86a8'), kw.get('coatdk', '#2f2a5e'), kw.get('trim', RED); near, far = ARMS[pose]
    def do_far(c):
        e, w, a, k = far; paw(c, P, w[0] + math.cos(a) * 14, w[1] + math.sin(a) * 14, a, k); arm(c, (212, 320), e, w, 140, 116, cc, cd, tr)
    def do_near(c):
        e, w, a, k = near
        if k == 'grip':
            arm(c, (-196, 340), e, w, 158, 126, cc, cd, tr); c.save(); c.translate(110, 520); held(c, hold or 'mug'); c.translate(4, 16)
            shape(c, fur([(-140, 20), (-120, -44), (-60, -58), (-20, -40), (-10, 20), (-30, 70), (-90, 84), (-132, 66)]), P['mark'], [(ell(-120, 50, 60, 50), P['dk'], .9, 20)], 6); fingers(c, P, ((-42, 74, 0), (-6, 84, 0), (30, 80, 0), (64, 64, 0))); c.restore()
        else: paw(c, P, w[0] + math.cos(a) * 14, w[1] + math.sin(a) * 14, a, k, -1); arm(c, (-196, 340), e, w, 158, 126, cc, cd, tr)
    hd = lambda b: (lambda c: head(c, P, ex, kw.get('hat'), b, kw.get('glasses', False)))
    L = lambda f: layer(f, light, flip); r = dict(tail=L(lambda c: tail(c, P)), far=L(do_far), body=L(lambda c: coat(c, P, cc, cd, tr, kw.get('scarf', True))), near=L(do_near), head=L(hd(False)), blink=L(hd(True)))
    _cache[key] = r
    while len(_cache) > 8: _cache.pop(next(iter(_cache)))
    return r

EXPR = {'happy': 'open', 'grin': 'open', 'laugh': 'laugh', 'shock': 'shock', 'angry': 'angry', 'smug': 'smug', 'smile': 'smug', 'tired': 'tired', 'sad': 'sad', 'worried': 'worried', 'determined': 'angry', 'gag': 'sick', 'neutral': 'smile'}
def character(ctx, kind, kw, expr, pose, hold, t, light, flip, seed=0, blink=False):
    """Neck-base origin like rig.py, faces right; the caller flips."""
    ex = '+'.join(EXPR.get(q, 'open') for q in expr.split('+')); r = sprites(kind, kw, ex, pose if pose in ARMS else 'down', hold, light, flip); tt = t + seed * 1.37; br = math.sin(tt * 2.2) * 4; quick = pose in ('cheer', 'fist'); sw = math.sin(tt * (9 if quick else 1.6)); bounce = abs(math.sin(tt * 5)) * 10 if ex.startswith('laugh') or pose == 'cheer' else 0
    ctx.save(); ctx.scale(.92, .92); ctx.translate(0, -190 - bounce)
    def put(n, px=0, py=0, a=0, dy=0): ctx.save(); ctx.translate(px, py + dy); ctx.rotate(a); ctx.translate(-px, -py); ctx.scale(1 / CS, 1 / CS); ctx.translate(-OX, -OY); ctx.set_source_surface(r[n]); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
    put('tail', -120, 760, math.sin(tt * 1.8) * .055); put('far', 212, 320, sw * (.07 if quick else .02)); put('body'); put('blink' if blink and not ex.startswith('laugh') else 'head', 0, 150, .015 + math.sin(tt * 1.5) * .025 + (math.sin(tt * 10) * .015 if ex.startswith('laugh') else 0), br); put('near', -196, 340, -sw * (.07 if pose == 'cheer' else .012), br * .7)
    ctx.restore()

# ------------------------------------------------------------------ painted backgrounds
def grad(ctx, *stops, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1); [g.add_color_stop_rgb(a, *C(c)) for a, c in stops]; ctx.set_source(g); ctx.paint()
def glow(ctx, x, y, r, c, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *C(c), a); g.add_color_stop_rgba(1, *C(c), 0); ctx.set_source(g); ctx.paint()
def pine(ctx, x, y, h, c, dk, snow=None, seed=1):
    r = random.Random(seed)
    for q in range(6):
        w = h * (.12 + .062 * q); yy = y - h + h * (.17 * (q + 1)); p = fur([(x, yy - h * .24), (x + w * .5, yy - h * .08), (x + w, yy), (x, yy + h * .03), (x - w, yy), (x - w * .5, yy - h * .08)], [(2.0, 4.0, 7, h * .05, 0)], q + seed); shape(ctx, p, c, [(ell(x - w * .5, yy, w * .7, h * .07), dk, .8, h * .03)] + ([(ell(x + w * .3, yy - h * .07, w * .5, h * .03), snow, .85, h * .012)] if snow else []), 0)
def bg_study(ctx):
    grad(ctx, (0, '#6a4a62'), (.6, '#8a5a5a'), (1, '#4a2c40')); rnd = random.Random(3)
    for x in range(0, W, 120): soft(ctx, lambda c, x=x: c.rectangle(x, 0, 40, 1200), '#a8706a', .25, 10)
    ctx.rectangle(520, 170, 440, 720); ctx.set_source_rgb(*C('#5a3228')); ctx.fill(); ctx.rectangle(550, 200, 380, 660); g = cairo.LinearGradient(0, 200, 0, 860); g.add_color_stop_rgb(0, *C('#8ac8f0')); g.add_color_stop_rgb(1, *C('#fff0d0')); ctx.set_source(g); ctx.fill(); ctx.save(); ctx.rectangle(550, 200, 380, 660); ctx.clip()
    for i in range(3): pine(ctx, 600 + i * 140, 880, 300 + i % 2 * 80, '#5a90a0', '#3a5a8a', '#ffffff', i)
    soft(ctx, ell(740, 880, 300, 50), '#ffffff', 1, 14); ctx.restore()
    for r_ in ((728, 200, 24, 660), (550, 510, 380, 22)): ctx.rectangle(*r_); ctx.set_source_rgb(*C('#5a3228')); ctx.fill()
    for s_, x in ((1, 470), (-1, 1010)): p = fur([(x - 70, 120), (x + 70, 120), (x + 60, 500), (x + 90, 960), (x - 90, 960), (x - 60, 500)]); shape(ctx, p, '#a8303c', [(ell(x - 40, 540, 20, 440), REDK, .8, 16), (ell(x + 30, 540, 12, 440), REDK, .7, 12), (ell(x, 540, 10, 440), '#ff9a70', .6, 10)], 0)
    for y in range(180, 1100, 230):
        ctx.rectangle(-10, y + 180, 390, 26); ctx.set_source_rgb(*C('#4a2620')); ctx.fill(); x = 4
        while x < 350: w = rnd.choice((30, 38, 46)); h = rnd.uniform(120, 168); c = rnd.choice(('#8a3040', '#2f5a7a', '#3a6a4a', '#a87a34', '#5a3a6a')); shape(ctx, lambda k, x=x, h=h, w=w: k.rectangle(x, y + 180 - h, w, h), c, [(ell(x + 4, y + 130, 14, 90), '#1a0828', .7, 8)], 0); ctx.rectangle(x + 5, y + 196 - h, w - 10, 7); ctx.set_source_rgb(*C('#f0c860')); ctx.fill(); x += w + 3
    grad_floor(ctx, '#7a4434', '#3a1c30'); soft(ctx, lambda c: (c.move_to(560, 860), c.line_to(930, 860), c.line_to(640, 1920), c.line_to(60, 1920), c.close_path()), '#ffe8b8', .30, 50); glow(ctx, 740, 500, 620, '#ffe8c0', .35)
def grad_floor(ctx, a, b, y=1240):
    g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgb(0, *C(a)); g.add_color_stop_rgb(1, *C(b)); ctx.rectangle(0, y, W, H); ctx.set_source(g); ctx.fill()
    for i in range(-7, 14): tline(ctx, [(540 + (i - 3) * 90, y), (540 + (i - 3) * 190, y + 340), (540 + (i - 3) * 300, H)], 6, mix_(b, '#100620', .3))
def bg_barracks(ctx, broken=False):
    grad(ctx, (0, '#1c1838'), (.7, '#4a3050'), (1, '#1c1230'))
    for x in range(-20, W, 108): shape(ctx, lambda c, x=x: c.rectangle(x, 0, 102, 1240), '#5a3c50', [(ell(x + 6, 600, 16, 700), '#1a0c30', .8, 12), (ell(x + 70, 500, 10, 600), '#a87078', .4, 12)], 0)
    ctx.rectangle(560, 210, 420, 640); ctx.set_source_rgb(*C('#6a4438')); ctx.fill(); ctx.save(); ctx.rectangle(592, 242, 356, 576); ctx.clip(); g = cairo.LinearGradient(0, 240, 0, 820); g.add_color_stop_rgb(0, *C('#18245a')); g.add_color_stop_rgb(1, *C('#4a78b8')); ctx.set_source(g); ctx.paint(); glow(ctx, 860, 360, 200, '#fff4c8', .8); fill(ctx, ell(860, 360, 56, 56), '#fff6d8'); r = random.Random(3); [fill(ctx, ell(r.uniform(592, 948), r.uniform(242, 818), 4, 4), '#ffffff', .85) for _ in range(50)]
    if broken:
        for a in range(16): th = a * .3927 + r.uniform(-.1, .1); d0, d1 = r.uniform(80, 130), 520; q = lambda c, th=th, d0=d0: (c.move_to(760 + math.cos(th) * d0, 540 + math.sin(th) * d0 * 1.2), c.line_to(760 + math.cos(th - .19) * d1, 540 + math.sin(th - .19) * d1 * 1.2), c.line_to(760 + math.cos(th + .16) * d1, 540 + math.sin(th + .16) * d1 * 1.2), c.close_path()); fill(ctx, q, '#c8ecff', .42); stroke(ctx, q, '#f4fcff', 3.5)
    ctx.restore()
    if not broken: [(ctx.rectangle(*q), ctx.set_source_rgb(*C('#6a4438')), ctx.fill()) for q in ((758, 242, 24, 576), (592, 510, 356, 22))]
    soft(ctx, lambda c: c.rectangle(550, 850, 440, 34), '#8a5a44', 1, 3); shape(ctx, lambda c: c.rectangle(130, 420, 250, 830), '#6a4030', [(ell(140, 830, 50, 440), '#1c0c28', .8, 24), (ell(340, 700, 20, 340), '#d8906a', .4, 20)], 6); [shape(ctx, lambda c, y=y: c.rectangle(170, y, 170, 300), '#7a4c38', [(ell(180, y + 150, 24, 160), '#2a1030', .7, 14)], 4) for y in (460, 830)]; fill(ctx, ell(352, 850, 15, 15), '#f0b43c')
    grad_floor(ctx, '#6a4040', '#1c1028'); shape(ctx, lambda c: (c.move_to(440, 330), c.line_to(520, 330), c.line_to(506, 440), c.line_to(454, 440), c.close_path()), '#ffd878', [], 6); glow(ctx, 480, 390, 460, '#ffb050', .55)
def bg_river(ctx):
    grad(ctx, (0, '#0e1240'), (.45, '#2c4a94'), (.62, '#5a86c0'), (1, '#10204a')); r = random.Random(5); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 900), r.uniform(1.5, 4), r.uniform(1.5, 4)), '#fff8e0', r.uniform(.4, 1)) for _ in range(130)]
    glow(ctx, 760, 380, 520, '#fff0c0', .6); shape(ctx, ell(760, 380, 120, 120), '#fff4d0', [(ell(700, 440, 90, 80), '#d8b0c0', .6, 40)], 0)
    for y, c, d, a in ((980, '#2f4888', '#1c2860', 60), (1080, '#e8f0ff', '#7a90d0', 50)):
        p = fur([(-60, y), (180, y - a * 2.4), (420, y - a), (680, y - a * 2.8), (900, y - a), (1160, y - a * 2.2), (1160, y + 300), (-60, y + 300)]); shape(ctx, p, c, [(ell(100, y + 120, 600, 90), d, .7, 60)], 0)
        for i in range(7): pine(ctx, 40 + i * 165 + (y % 50), y - 20 + (i % 3) * 18, 210 - (i % 2) * 60, '#2a5a70', '#14204a', '#cfe4ff', i)
    ctx.rectangle(0, 1190, W, 800); g = cairo.LinearGradient(0, 1190, 0, H); g.add_color_stop_rgb(0, *C('#5a8ad0')); g.add_color_stop_rgb(1, *C('#101a4a')); ctx.set_source(g); ctx.fill()
    for i in range(70): y = 1210 + r.random() ** 1.6 * 680; x = r.gauss(760, 60 + (y - 1190) * .4) if i % 2 else r.uniform(0, W); w = 30 + (y - 1190) * .2; soft(ctx, ell(x, y, w, 4 + (y - 1190) * .008), '#fff0c0' if i % 2 else '#9ac4ff', .5, 4)
def bg_dawn(ctx):
    grad(ctx, (0, '#5a5ab0'), (.3, '#e07a9a'), (.52, '#ffc890'), (1, '#e8d0f0')); glow(ctx, 260, 860, 620, '#fff0b0', .9); fill(ctx, ell(260, 880, 90, 90), '#fffbe0')
    r = random.Random(4); [soft(ctx, ell(r.uniform(0, W), r.uniform(120, 620), r.uniform(120, 260), r.uniform(18, 40)), '#ffd0c0', .55, 22) for _ in range(9)]
    shape(ctx, lambda c: c.rectangle(430, 520, 700, 560), '#8a5a70', [(ell(440, 800, 90, 300), '#ffb080', .7, 50), (ell(1000, 800, 200, 400), '#4a2a68', .7, 80)], 0); shape(ctx, lambda c: (c.move_to(390, 540), c.line_to(520, 420), c.line_to(1100, 420), c.line_to(1100, 540), c.close_path()), '#f4f0ff', [(ell(900, 540, 400, 30), '#9a88c8', .8, 18)], 0)
    for i in range(3):
        for j in range(2): x, y = 500 + i * 200, 600 + j * 230; ctx.rectangle(x, y, 120, 160); ctx.set_source_rgb(*C('#2a1c48')); ctx.fill(); ctx.save(); ctx.rectangle(x, y, 120, 160); ctx.clip(); [fill(ctx, lambda c, a=a: (c.move_to(x + 60 + math.cos(a) * 34, y + 80 + math.sin(a) * 44), c.line_to(x + 60 + math.cos(a - .3) * 160, y + 80 + math.sin(a - .3) * 160), c.line_to(x + 60 + math.cos(a + .2) * 160, y + 80 + math.sin(a + .2) * 160), c.close_path()), '#ffd8c0', .7) for a in (.2, 1.3, 2.6, 3.7, 5.2)]; ctx.restore(); ctx.rectangle(x, y, 120, 160); ctx.set_source_rgb(*C('#f4e4e8')); ctx.set_line_width(10); ctx.stroke()
    p = fur([(-60, 1090), (240, 1040), (560, 1080), (860, 1040), (1160, 1090), (1160, 2000), (-60, 2000)]); shape(ctx, p, '#f8f0ff', [(ell(300, 1100, 300, 40), '#ffd8b0', .8, 34), (ell(800, 1300, 500, 80), '#b0a0e0', .6, 70), (ell(300, 1700, 600, 160), '#a898dc', .7, 100)], 0); pine(ctx, 90, 1180, 620, '#4a7a90', '#3a3878', '#fff4f0', 2); pine(ctx, 1030, 1210, 540, '#4a7090', '#3a3878', '#fff4f0', 5)
def bg_gold(ctx):
    grad(ctx, (0, '#ff9a3c'), (.5, '#ffd060'), (1, '#f0703c')); glow(ctx, 540, 760, 900, '#fffbe0', .8); r = random.Random(6)
    for i in range(46): x, y, q = r.uniform(0, W), r.uniform(0, H), r.uniform(16, 74); soft(ctx, ell(x, y, q, q), r.choice(('#fff4c0', '#ff8a5a', '#fffbe8', '#ffb8a0')), r.uniform(.3, .6), 7)
BGS = dict(hearth=(bg_hearth, 'fire'), study=(bg_study, 'day'), barracks=(bg_barracks, 'night'), broken=(lambda c: bg_barracks(c, True), 'night'), river=(bg_river, 'night'), dawn=(bg_dawn, 'dawn'), gold=(bg_gold, 'gold'))
_bg = {}
def background(name, blur=0):
    if (name, blur) not in _bg:
        if (name, 0) not in _bg: s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); BGS[name][0](cairo.Context(s)); s.flush(); _bg[(name, 0)] = s
        s = _bg[(name, 0)]
        if blur: im = Image.frombuffer('RGBA', (W, H), bytes(s.get_data()), 'raw', 'RGBA', 0, 1).filter(ImageFilter.GaussianBlur(blur)); _bg[(name, blur)] = cairo.ImageSurface.create_for_data(bytearray(im.tobytes()), cairo.FORMAT_ARGB32, W, H)
    return _bg[(name, blur)]
_dot = {}
def dot(c, r):
    if (c, r) not in _dot: n = int(r * 4) + 8; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, n, n); k = cairo.Context(s); g = cairo.RadialGradient(n / 2, n / 2, 0, n / 2, n / 2, n / 2); g.add_color_stop_rgba(0, *C(c), 1); g.add_color_stop_rgba(.4, *C(c), .8); g.add_color_stop_rgba(1, *C(c), 0); k.set_source(g); k.paint(); _dot[(c, r)] = s
    return _dot[(c, r)]
def particles(ctx, kind, t):
    r = random.Random(8)
    if kind == 'snow':
        for i in range(80): q = r.choice((4, 6, 9, 14)); s = dot('#ffffff', q); x = (r.uniform(0, W) + math.sin(t * .8 + i) * 40 - t * q * 5) % (W + 60) - 30; y = (r.uniform(0, H) + t * (50 + q * 22)) % (H + 60) - 30; ctx.set_source_surface(s, x, y); ctx.paint_with_alpha(.85)
    elif kind in ('embers', 'motes'):
        for i in range(34): s = dot('#ffb050' if kind == 'embers' else '#fff4c8', r.choice((3, 4, 6))); x = (r.uniform(0, W) + math.sin(t + i) * 40) % W; y = (r.uniform(0, H) - t * r.uniform(20, 80)) % H; ctx.set_source_surface(s, x, y); ctx.paint_with_alpha(.5 + .4 * math.sin(t * 3 + i))
    elif kind == 'glass':
        for i in range(26 if t < 2.4 else 0): u = min(1, t / r.uniform(1.0, 2.2)); a = r.uniform(-2.8, -.2); v = r.uniform(300, 900); x = 740 + math.cos(a) * v * u; y = 560 + math.sin(a) * v * u + 1500 * u * u; z = r.uniform(14, 44); ctx.save(); ctx.translate(x, y); ctx.rotate(t * r.uniform(-6, 6) + i); p = lambda c: (c.move_to(-z, z * .5), c.line_to(z * .2, -z), c.line_to(z, z * .4), c.close_path()); (u < 1) and (fill(ctx, p, '#c8f0ff', .55), stroke(ctx, p, '#ffffff', 3)); ctx.restore()
_v = None
def vignette(ctx):
    global _v
    if _v is None: _v = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(_v); g = cairo.RadialGradient(560, 900, 620, 540, 960, 1300); g.add_color_stop_rgba(0, .08, 0, .10, 0); g.add_color_stop_rgba(1, .08, 0, .14, .58); c.set_source(g); c.paint()
    ctx.set_source_surface(_v, 0, 0); ctx.paint()
