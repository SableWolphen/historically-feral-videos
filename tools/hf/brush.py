"""Brush helpers for the painted style, plus an early character study:
eyes, layered fur, paws with fingers and pads, soft light with a bright rim.

All characters are original. Head units: origin in the middle of the head, facing right,
y down, skull about 400 wide. Everything takes a time t so it can move.
"""
import math, random
import cairo
from draw import col, mix

LINE = '#2a1626'
def C(c): return col(c)
def sh(c, k=.36, tint=(.33, .10, .38)): return tuple(max(0, x) for x in mix(tuple(v * .82 for v in C(c)), tint, k))
def lt(c, k=.3): return mix(C(c), (1, .97, .9), k)
def ink(c): return mix(tuple(v * .28 for v in C(c)), (.14, .05, .14), .55)

# ---------------------------------------------------------------- paths
def cr(p, u, closed=True):
    n = len(p); i = int(math.floor(u)); f = u - i
    g = (lambda k: p[k % n]) if closed else (lambda k: p[max(0, min(n - 1, k))])
    a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
    return tuple(.5 * (2 * b[k] + (c[k] - a[k]) * f + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * f * f + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * f ** 3) for k in (0, 1))

def fur(ctrl, tufts=(), seed=1, wind=0.0):
    """Closed outline through ctrl (clockwise). tufts: (from, to, count, length, lean) in control-point units."""
    n = len(ctrl); rnd = random.Random(seed); segs = []; u = 0.0; T = sorted(tufts); 
    for a, b, k, L, lean in T:
        while u < a - 1e-6: u = min(a, u + .125); segs.append(('l', cr(ctrl, u)))
        cuts = [0]; 
        for _ in range(k): cuts.append(cuts[-1] + rnd.uniform(.7, 1.3))
        for q in range(k):
            u0 = a + (b - a) * cuts[q] / cuts[-1]; u1 = a + (b - a) * cuts[q + 1] / cuts[-1]; A = cr(ctrl, u0); B = cr(ctrl, u1)
            dx, dy = B[0] - A[0], B[1] - A[1]; d = math.hypot(dx, dy) or 1; tx, ty = dx / d, dy / d; nx, ny = ty, -tx
            e = L * (.62 + .5 * math.sin(math.pi * (q + .5) / k)) * rnd.uniform(.82, 1.15); ln = lean + wind
            tip = ((A[0] + B[0]) / 2 + nx * e + tx * e * ln, (A[1] + B[1]) / 2 + ny * e + ty * e * ln); s = 1 if ln >= 0 else -1
            o = (A[0] + nx * e * .62 + tx * e * .12 * s, A[1] + ny * e * .62 + ty * e * .12 * s) if s > 0 else (A[0] + nx * e * .16 - tx * 0, A[1] + ny * e * .16)
            i_ = (B[0] + nx * e * .16, B[1] + ny * e * .16) if s > 0 else (B[0] + nx * e * .62 + tx * e * -.12 * s * -1, B[1] + ny * e * .62)
            segs.append(('q', o, tip)); segs.append(('q', i_, B))
        u = b
    while u < n - 1e-6: u = min(n, u + .125); segs.append(('l', cr(ctrl, u)))
    def p(ctx):
        ctx.move_to(*cr(ctrl, 0))
        for s in segs:
            if s[0] == 'l': ctx.line_to(*s[1])
            else:
                x0, y0 = ctx.get_current_point(); (cx, cy), (x, y) = s[1:]
                ctx.curve_to(x0 + (cx - x0) * .66, y0 + (cy - y0) * .66, x + (cx - x) * .66, y + (cy - y) * .66, x, y)
        ctx.close_path()
    return p

def ell(x, y, rx, ry, r=0):
    def p(ctx): ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 7); ctx.close_path(); ctx.restore()
    return p

def fill(ctx, p, c, a=1): p(ctx); ctx.set_source_rgba(*C(c), a); ctx.fill()
def stroke(ctx, p, c, w): p(ctx); ctx.set_source_rgb(*C(c)); ctx.set_line_width(w); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def body(ctx, p, c, off=(-16, -20), lw=6.5, box=(-300, -300, 300, 300), k=.36, inner=None, outline=True):
    """Fill, hard-edged shadow, soft light from the top and optional details clipped inside, then a colored line."""
    ctx.save(); p(ctx); ctx.clip(); ctx.set_source_rgb(*sh(c, k)); ctx.paint()
    ctx.save(); ctx.translate(*off); p(ctx); ctx.set_source_rgb(*C(c)); ctx.fill(); ctx.restore()
    x0, y0, x1, y1 = box; g = cairo.LinearGradient(x0, y0, x0 + (x1 - x0) * .35, y1)
    g.add_color_stop_rgba(0, 1, .95, .80, .30); g.add_color_stop_rgba(.45, 1, .9, .8, 0); g.add_color_stop_rgba(.6, .25, .06, .4, 0); g.add_color_stop_rgba(1, .20, .05, .36, .34); ctx.set_source(g); ctx.paint()
    if inner: inner(ctx)
    ctx.restore()
    if outline: stroke(ctx, p, ink(c), lw)

def lick(ctx, x, y, a, L, w, c, bend=.25, alpha=1):
    """One tapered brush stroke of fur."""
    ca, sa = math.cos(a), math.sin(a); f = lambda u, v: (x + ca * u - sa * v, y + sa * u + ca * v)
    ctx.move_to(*f(0, 0)); ctx.curve_to(*f(L * .3, -w + bend * L * .3), *f(L * .7, -w * .5 + bend * L * .7), *f(L, bend * L)); ctx.curve_to(*f(L * .7, w * .8 + bend * L * .6), *f(L * .3, w * .9 + bend * L * .15), *f(0, 0)); ctx.set_source_rgba(*C(c), alpha); ctx.fill()

def tline(ctx, pts, w, c=LINE):
    """Tapered ink line through points."""
    N = 26; q = [cr(pts, i / N * (len(pts) - 1), False) for i in range(N + 1)]; L, R = [], []
    for i, (x, y) in enumerate(q):
        a, b = q[max(0, i - 1)], q[min(N, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; r = w / 2 * (math.sin(math.pi * min(1, max(0, i / N))) ** .6) + .6
        nx, ny = -(b[1] - a[1]) / d * r, (b[0] - a[0]) / d * r; L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
    ctx.move_to(*L[0]); [ctx.line_to(*p) for p in L[1:] + R[::-1]]; ctx.close_path(); ctx.set_source_rgb(*C(c)); ctx.fill()

# ---------------------------------------------------------------- the characters
PAL = {
    'fox': dict(fur='#ee7a2e', light='#fff0da', hair='#d2561f', tip='#3b2233', paw='#43283a', iris='#2fae8a', nose='#2a1822', ear=1.0, inner='#f0a08c', brow='#8a3418'),
    'husky': dict(fur='#64769f', light='#f6f8ff', hair='#4a5985', tip='#4a5985', paw='#f0f3fc', iris='#4fb6ee', nose='#23202e', ear=.86, inner='#eaa6b4', brow='#f6f8ff', mask=True),
}

def ear(ctx, pal, far, tw):
    ctx.save(); s = pal['ear']
    if far: ctx.translate(118, -138); ctx.rotate(.20 + tw); ctx.scale(.86, s)
    else: ctx.translate(-112, -128); ctx.rotate(-.24 - tw)
    if not far: ctx.scale(1, s)
    o = [(-74, 50), (-86, -60), (-54, -176), (-16, -262), (6, -262), (44, -180), (76, -70), (84, 40), (0, 80)]
    def det(c):
        z = [(-140, -168), (-60, -152), (-40, -118), (-20, -160), (0, -112), (22, -156), (40, -120), (62, -164), (140, -170), (140, -320), (-140, -320)]
        c.move_to(*z[0]); [c.line_to(*q) for q in z[1:]]; c.close_path(); c.set_source_rgb(*C(pal['tip'])); c.fill()
    body(ctx, fur(o, [(0, 1.2, 3, 22, -.7), (6.4, 7.6, 3, 18, .7)], 3), pal['fur'], (-12, -10), box=(-90, -270, 90, 80), inner=det)
    i = fur([(-40, 40), (-48, -50), (-26, -146), (-4, -206), (6, -204), (28, -140), (48, -50), (52, 36), (0, 60)]); fill(ctx, i, sh(pal['inner'], .3)); ctx.save(); i(ctx); ctx.clip(); ctx.translate(14, 18); fill(ctx, i, pal['inner']); ctx.restore()
    for x, y, a, L, w in ((-50, 40, -1.35, 150, 20), (-30, 56, -1.45, 128, 20), (-6, 62, -1.55, 104, 18), (58, 30, -1.85, 128, 18), (36, 54, -1.80, 96, 18)): lick(ctx, x, y, a, L, w, pal['light'], .12 if x < 20 else -.12)
    for x, y, a, L in ((-36, 40, -1.4, 96), (50, 30, -1.8, 80)): lick(ctx, x, y, a, L, 5, sh(pal['light'], .3), .1)
    ctx.restore()

def eye(ctx, x, y, rx, ry, pal, mode, look, far, blink):
    if blink: mode = 'shut'
    if mode in ('happy', 'shut'):
        d = -1 if mode == 'happy' else .7; tline(ctx, [(x - rx * 1.1, y + 10 - d * -8), (x - rx * .5, y + d * ry * .40), (x + rx * .45, y + d * ry * .42), (x + rx * 1.1, y + 8)], 17)
        if mode == 'happy': tline(ctx, [(x - rx * 1.1, y + 4), (x - rx * 1.45, y - 6), (x - rx * 1.7, y - 10)], 8)
        return
    top = {'wide': -1.0, 'open': -.92, 'smug': -.42}[mode]
    p = lambda c: (c.move_to(x - rx, y + 6), c.curve_to(x - rx * .9, y + ry * top * 1.12, x + rx * .6, y + ry * top * 1.25, x + rx, y - 4), c.curve_to(x + rx * .9, y + ry * .86, x - rx * .55, y + ry * .96, x - rx, y + 6), c.close_path())
    fill(ctx, p, '#ffffff'); ctx.save(); p(ctx); ctx.clip()
    ix, iy = x + look[0] * rx * .3 + rx * .10, y + look[1] * ry * .25 + 2; r = ry * .74; irx = r * (.80 if far else .92)
    ctx.save(); ctx.translate(ix, iy); ctx.scale(irx / r, 1); g = cairo.LinearGradient(0, -r, 0, r); g.add_color_stop_rgb(0, *sh(pal['iris'], .55, (.03, .05, .2))); g.add_color_stop_rgb(.55, *C(pal['iris'])); g.add_color_stop_rgb(1, *lt(pal['iris'], .55)); ctx.arc(0, 0, r, 0, 7); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*ink(pal['iris'])); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgb(.09, .03, .10); ctx.save(); ctx.scale(.82, 1); ctx.arc(0, 1, r * .52, 0, 7); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, .5); ctx.arc(0, r * .55, r * .30, 0, 7); ctx.fill(); ctx.set_source_rgb(1, 1, 1); ctx.arc(-r * .34, -r * .40, r * .27, 0, 7); ctx.fill(); ctx.arc(r * .36, r * .22, r * .12, 0, 7); ctx.fill(); ctx.restore()
    g = cairo.LinearGradient(0, y - ry, 0, y - ry * .1); g.add_color_stop_rgba(0, .3, .1, .4, .55); g.add_color_stop_rgba(1, .3, .1, .4, 0); ctx.set_source(g); ctx.paint(); ctx.restore()
    tline(ctx, [(x - rx * 1.22, y + 14), (x - rx * .80, y + ry * top * .66), (x, y + ry * top * .98), (x + rx * .72, y + ry * top * .66), (x + rx * 1.12, y + 2)], 19); tline(ctx, [(x - rx * .7, y + ry * .60), (x, y + ry * .76), (x + rx * .7, y + ry * .56)], 6)
    if mode == 'smug': tline(ctx, [(x - rx * .8, y - ry * .78), (x, y - ry * .90), (x + rx * .8, y - ry * .74)], 7, ink(pal['fur']))
    for a, L in (((-2.75, 34), (-2.45, 32)) if not far else ((-.30, 22),)): lick(ctx, x + (-rx if not far else rx) * .98, y - ry * .18, a, L, 6, LINE, 0)

def head(ctx, pal, mood='open', mouth='grin', t=0.0, look=(0, 0), blink=False, brow=0.0):
    tw = math.sin(t * 2.1) * .02 + (.10 * max(0, math.sin(t * 1.3)) ** 24); w = math.sin(t * 1.6) * .10
    ear(ctx, pal, True, tw); ear(ctx, pal, False, tw)
    skull = [(-10, -186), (96, -172), (170, -92), (190, 4), (164, 96), (104, 158), (20, 182), (-84, 170), (-172, 118), (-212, 28), (-190, -92), (-106, -166)]
    sp = fur(skull, [(.25, 1.0, 2, 20, .8), (2.7, 4.6, 4, 50, .75), (4.6, 5.4, 2, 24, .3), (7.1, 9.5, 6, 84, -.72), (9.5, 10.4, 3, 34, -.7)], 5, w)
    def face(c):
        L = pal['light']
        if pal.get('mask'): m = [(58, -20), (84, -84), (128, -118), (172, -84), (196, -10), (250, 40), (260, 240), (-300, 260), (-262, 74), (-140, 34), (-118, -48), (-62, -106), (10, -86)]; tf = [(8.0, 9.0, 5, 36, -.5), (4, 5, 2, 24, .5)]
        else: m = [(36, 2), (92, 20), (148, 44), (178, 26), (250, 10), (260, 250), (-300, 260), (-270, 36), (-170, 22), (-112, 64), (-46, 40), (2, 8)]; tf = [(7.0, 9.0, 6, 38, -.5), (3.0, 4.0, 2, 26, .5)]
        q = fur(m, tf, 8); fill(c, q, sh(L, .30)); c.save(); q(c); c.clip(); c.translate(-14, -26); fill(c, q, L); c.restore()
        c.save(); sp(c); c.clip(); g = cairo.RadialGradient(-30, -60, 130, -10, 0, 300); g.add_color_stop_rgba(0, .3, .06, .4, 0); g.add_color_stop_rgba(.72, .3, .06, .4, .05); g.add_color_stop_rgba(1, .28, .05, .42, .42); c.set_source(g); c.paint(); c.restore()
        for x, y, a, L_, k in ((-168, -50, 2.0, 64, 0), (-186, -4, 2.0, 58, 0), (-140, -86, 2.1, 54, 0), (-150, -20, 1.95, 60, 1), (-120, -58, 2.0, 46, 1), (150, -76, 1.2, 44, 0), (164, -34, 1.25, 40, 0)): lick(c, x, y, a, L_, 7, sh(pal['fur'], .5) if not k else lt(pal['fur'], .45), .16 if x < 0 else -.16)
        for x, y, a, L_ in ((-190, 90, 2.3, 70), (-160, 120, 2.2, 66), (-126, 146, 2.0, 58), (-150, 84, 2.25, 60), (140, 92, .9, 44), (120, 120, 1.0, 40)): lick(c, x, y, a, L_, 7, sh(pal['light'], .42), .16 if x < 0 else -.16)
        for bx in (-96, 156): g = cairo.RadialGradient(bx, 52, 0, bx, 52, 56); g.add_color_stop_rgba(0, 1, .36, .36, .50); g.add_color_stop_rgba(1, 1, .36, .36, 0); c.set_source(g); c.paint()
        for q_ in range(3): tline(c, [(-116 + q_ * 20, 62), (-122 + q_ * 20, 74), (-126 + q_ * 20, 82)], 5, '#e0565a')
    body(ctx, sp, pal['fur'], (-10, -14), lw=8, box=(-220, -200, 220, 220), inner=face)
    # mouth, drawn under the muzzle
    if mouth in ('grin', 'laugh'):
        d = 1.0 if mouth == 'laugh' else .66; wob = 1 + .06 * math.sin(t * 9) * (mouth == 'laugh'); D = 104 * d * wob
        p = lambda c: (c.move_to(-26, 90), c.curve_to(-6, 104, 40, 112, 66, 102), c.curve_to(94, 112, 124, 104, 140, 84), c.curve_to(144, 104 + D * .7, 104, 112 + D, 58, 112 + D), c.curve_to(6, 112 + D, -26, 104 + D * .5, -26, 90), c.close_path())
        fill(ctx, p, '#6e1530'); ctx.save(); p(ctx); ctx.clip(); g = cairo.LinearGradient(0, 90, 0, 112 + D); g.add_color_stop_rgba(0, .1, 0, .1, .6); g.add_color_stop_rgba(1, .1, 0, .1, 0); ctx.set_source(g); ctx.paint()
        fill(ctx, ell(62, 120 + D * .92, 58, 46), '#f0707e'); fill(ctx, ell(54, 112 + D * .84, 30, 14), '#ffa0a4'); tline(ctx, [(64, 100 + D * .62), (63, 112 + D * .8), (62, 118 + D)], 5, '#b83e56')
        for x, r in ((-2, 13), (118, 12)): ctx.move_to(x - r, 92); ctx.curve_to(x - r * .6, 118, x - 2, 128, x, 134); ctx.curve_to(x + 5, 126, x + r * .8, 114, x + r, 94); ctx.close_path(); ctx.set_source_rgb(1, 1, .97); ctx.fill_preserve(); ctx.set_source_rgb(*C(LINE)); ctx.set_line_width(4); ctx.stroke()
        ctx.restore(); stroke(ctx, p, LINE, 6.5)
    # muzzle: two soft pads and a nose
    mz = fur([(34, -22), (64, -30), (96, -20), (126, 24), (150, 62), (136, 100), (100, 112), (66, 102), (28, 114), (-22, 102), (-38, 66), (-10, 24)], [(9.3, 10.3, 2, 16, -.5)], 4)
    L = pal['light']; ctx.save(); mz(ctx); ctx.clip(); ctx.set_source_rgb(*sh(L, .26)); ctx.paint(); ctx.translate(-6, -20); fill(ctx, mz, L)
    ctx.restore()
    tline(ctx, [(-40, 70), (-26, 104), (26, 116), (64, 102)], 9); tline(ctx, [(64, 102), (102, 116), (138, 100), (148, 70)], 9); tline(ctx, [(65, 66), (66, 86), (65, 103)], 7)
    if mouth != 'play': tline(ctx, [(-40, 68), (-50, 58), (-54, 46)], 7)
    tline(ctx, [(8, 8), (-6, 26), (-14, 38)], 4.5, sh(L, .55)); tline(ctx, [(114, 8), (126, 26), (132, 38)], 4.5, sh(L, .55))
    for x, y in ((-4, 78), (14, 88), (10, 70), (106, 86), (122, 76), (112, 70)): fill(ctx, ell(x, y, 3.4, 3.4), sh(L, .7))
    for x0, y0, x1, y1, x2, y2 in ((-6, 74, -90, 70, -176, 92), (-4, 84, -84, 98, -160, 130), (116, 72, 176, 64, 226, 76), (114, 82, 170, 90, 214, 112)): tline(ctx, [(x0, y0), (x1, y1), (x2, y2 + math.sin(t * 3) * 3)], 4, '#ffffff'); 
    n = lambda c: (c.move_to(26, 22), c.curve_to(38, 4, 92, 4, 104, 20), c.curve_to(112, 40, 84, 66, 66, 68), c.curve_to(46, 66, 18, 42, 26, 22), c.close_path())
    fill(ctx, n, pal['nose']); ctx.save(); n(ctx); ctx.clip(); fill(ctx, ell(62, 66, 40, 20), lt(pal['nose'], .16)); fill(ctx, ell(54, 22, 20, 8, -.1), '#ffffff', .85); fill(ctx, ell(84, 26, 6, 5), '#ffffff', .6); ctx.restore(); stroke(ctx, n, LINE, 5)
    # eyes
    eye(ctx, -52, -30, 47, 60, pal, mood, look, False, blink); eye(ctx, 132, -34, 33, 56, pal, mood, look, True, blink)
    b = brow; bc = pal['brow'] if not pal.get('mask') else ink(pal['fur'])
    tline(ctx, [(-106, -96 + b * 10), (-60, -122 - b * 18), (-14, -108 - b * 8)], 17, bc); tline(ctx, [(104, -112 - b * 2), (134, -124 - b * 14), (164, -100)], 14, bc)
    # hair
    h = [(-86, -168), (-48, -214), (20, -232), (92, -206), (122, -160), (108, -120), (70, -146), (40, -120), (10, -150), (-28, -122), (-52, -152)]
    def hd(c):
        for x, y, a, L_ in ((-20, -206, 1.0, 74), (20, -214, .95, 78), (58, -204, .95, 62)): lick(c, x, y, a, L_, 8, lt(pal['hair'], .38), .14)
        for x, y, a, L_ in ((-40, -190, 1.15, 60), (2, -204, 1.0, 76), (44, -206, 1.0, 74)): lick(c, x, y, a, L_, 6, sh(pal['hair'], .5), .14)
    body(ctx, fur(h, [(.2, 3.0, 5, 40, .9), (4.4, 6.0, 3, 34, -.4), (6.0, 8.0, 3, 32, -.3), (8.0, 10.2, 3, 30, -.3)], 11, w), pal['hair'], (-8, -10), box=(-90, -260, 130, -100), inner=hd)

def tail(ctx, pal, t):
    a = math.sin(t * 2.2) * .07; ctx.save(); ctx.translate(-60, 760); ctx.rotate(a); ctx.translate(60, -760)
    c_ = [(-40, 860), (-190, 880), (-340, 800), (-430, 650), (-440, 480), (-380, 330), (-300, 250), (-270, 380), (-230, 500), (-150, 600), (-50, 660)]
    p = fur(c_, [(0.6, 4.6, 9, 62, .8), (6.4, 9.2, 6, 40, .5)], 21, math.sin(t * 2) * .1)
    def d(c):
        z = fur([(-560, 560), (-430, 520), (-370, 470), (-310, 450), (-220, 430), (-200, 120), (-560, 120)], [(0.4, 3.8, 6, -60, .2)], 5); fill(c, z, sh(pal['light'], .28)); c.save(); z(c); c.clip(); c.translate(-26, -20); fill(c, z, pal['light']); c.restore()
        for x, y, a_, L in ((-150, 800, 3.3, 110), (-240, 760, 3.7, 110), (-300, 690, 4.0, 110), (-220, 680, 3.6, 90), (-160, 720, 3.4, 90)): lick(c, x, y, a_, L, 11, sh(pal['fur'], .5), .12)
        for x, y, a_, L in ((-250, 640, 4.1, 96), (-300, 610, 4.4, 86), (-180, 660, 3.8, 80)): lick(c, x, y, a_, L, 9, lt(pal['fur'], .42), .12)
        for x, y, a_, L in ((-350, 430, 4.8, 90), (-390, 470, 4.6, 80), (-310, 400, 4.9, 80)): lick(c, x, y, a_, L, 8, sh(pal['light'], .42), .1)
    body(ctx, p, pal['fur'], (18, -26), lw=8, box=(-450, 240, -40, 880), inner=d); ctx.restore()

def tube(pts, ws):
    N = 40; m = len(pts) - 1; q = [cr(pts, i / N * m, False) for i in range(N + 1)]; L, R = [], []
    for i, (x, y) in enumerate(q):
        a, b = q[max(0, i - 1)], q[min(N, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; f = i / N * (len(ws) - 1); j = min(int(f), len(ws) - 2); g = f - j; g = g * g * (3 - 2 * g); r = (ws[j] * (1 - g) + ws[j + 1] * g) / 2
        nx, ny = -(b[1] - a[1]) / d * r, (b[0] - a[0]) / d * r; L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
    def p(ctx): ctx.move_to(*L[0]); [ctx.line_to(*k) for k in L[1:] + R[::-1]]; ctx.close_path()
    return p, q

SUIT = '#cfd6e6'
def sleeve(ctx, pts, ws, c=SUIT):
    """Shoulder, elbow, wrist. Drawn as two rounded pieces that merge at the elbow."""
    (sx, sy), (ex, ey), (wx, wy) = pts; m1 = ((sx + ex) / 2 - (ey - sy) * .06, (sy + ey) / 2 + (ex - sx) * .06); m2 = ((ex + wx) / 2, (ey + wy) / 2)
    p1, q1 = tube([(sx, sy), m1, (ex, ey)], [ws[0], ws[0] * 1.02, ws[1]]); p2, q = tube([(ex, ey), m2, (wx, wy)], [ws[1], ws[1] * 1.04, ws[2]]); r1, r2 = ws[0] / 2, ws[1] / 2
    parts = (p1, p2, ell(sx, sy, r1, r1), ell(ex, ey, r2, r2)); ic = ink(c); bx = (min(sx, ex, wx) - 70, min(sy, ey, wy) - 70, max(sx, ex, wx) + 70, max(sy, ey, wy) + 70)
    for p in parts: stroke(ctx, p, ic, 15)
    def paint(ctx_, cc):
        for p in parts: fill(ctx_, p, cc)
    ctx.push_group(); paint(ctx, sh(c)); ctx.set_operator(cairo.OPERATOR_ATOP); ctx.save(); ctx.translate(-13, -15); 
    for p in parts: p(ctx); ctx.set_source_rgb(*C(c)); ctx.fill()
    ctx.restore(); g = cairo.LinearGradient(bx[0], bx[1], bx[0], bx[3]); g.add_color_stop_rgba(0, 1, 1, 1, .25); g.add_color_stop_rgba(.5, .3, .1, .4, 0); g.add_color_stop_rgba(1, .25, .08, .4, .34); ctx.set_source(g); ctx.paint()
    d = sh(c, .62); ux, uy = wx - ex, wy - ey; L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L; nx, ny = -uy, ux
    for f, w, k in ((.10, .9, 1), (.26, .7, -1), (.46, .5, 1), (.80, .62, -1), (.90, .5, 1)):
        x, y = ex + ux * L * f, ey + uy * L * f; r = ws[1] * .5 * k; tline(ctx, [(x + nx * r, y + ny * r), (x + nx * r * (1 - w * .5) + ux * 12, y + ny * r * (1 - w * .5) + uy * 12), (x + nx * r * (1 - w), y + ny * r * (1 - w))], 8, d)
    k = 1 if nx * (sx - ex) + ny * (sy - ey) > 0 else -1; a_ = lambda f, g: (ex + ux * L * f + nx * r2 * k * g, ey + uy * L * f + ny * r2 * k * g); tline(ctx, [a_(.96, 1), a_(.62, 1.02), a_(.36, .96), a_(.18, .62)], 13, ic)
    x, y = (sx * 2 + ex) / 3, (sy * 2 + ey) / 3; tline(ctx, [(x - r1 * .9, y), (x - r1 * .3, y + 20), (x + r1 * .2, y + 16)], 8, d)
    ctx.set_operator(cairo.OPERATOR_OVER); ctx.pop_group_to_source(); ctx.paint()
    (x, y), (x0, y0) = q[-1], q[-4]; a = math.atan2(y - y0, x - x0); ctx.save(); ctx.translate(x, y); ctx.rotate(a); w = ws[-1] / 2 + 8
    r = lambda c_: (c_.move_to(-16, -w), c_.line_to(16, -w + 3), c_.curve_to(26, -w * .4, 26, w * .4, 16, w - 3), c_.line_to(-16, w), c_.curve_to(-6, w * .4, -6, -w * .4, -16, -w), c_.close_path()); body(ctx, r, '#4a74c8', (-3, -14), lw=6.5, box=(-30, -w, 30, w)); ctx.restore(); return x, y, a

def finger(ctx, x, y, a, L, w, c, claw=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    p = lambda c_: (c_.move_to(-6, -w * .46), c_.curve_to(L * .4, -w * .62, L * .8, -w * .56, L, -w * .16), c_.curve_to(L * 1.05, w * .2, L * .9, w * .5, L * .6, w * .54), c_.curve_to(L * .3, w * .56, L * .1, w * .5, -6, w * .46), c_.close_path())
    body(ctx, p, c, (-3, -6), lw=5.5, box=(0, -w, L, w)); 
    if claw: ctx.move_to(L * .90, -w * .30); ctx.curve_to(L * 1.12, -w * .30, L * 1.22, -w * .02, L * 1.24, w * .18); ctx.curve_to(L * 1.12, w * .16, L * 1.0, w * .20, L * .96, w * .10); ctx.close_path(); ctx.set_source_rgb(*C('#fff4e6') if C(c)[0] < .5 else C('#4a4250')); ctx.fill_preserve(); ctx.set_source_rgb(*C(LINE)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def palm(ctx, x, y, a, c, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(k, k)
    body(ctx, fur([(-6, -52), (50, -58), (98, -44), (112, 0), (96, 46), (48, 58), (-6, 50), (-14, 0)], [(6.2, 7.0, 2, 26, -.4), (7.0, 7.9, 2, 26, .3)], 7), c, (-6, -10), lw=6.5, box=(0, -60, 110, 60)); ctx.restore()

def torso(ctx, pal, t):
    p = fur([(-70, 176), (70, 172), (178, 214), (214, 330), (190, 520), (204, 720), (236, 1100), (-236, 1100), (-206, 720), (-196, 520), (-216, 330), (-180, 220)])
    def d(c):
        tline(c, [(10, 240), (18, 500), (14, 760), (18, 1100)], 9, sh(SUIT, .7)); tline(c, [(22, 250), (30, 500), (26, 760), (30, 1100)], 4, lt(SUIT, .7))
        for y in range(300, 1100, 26): fill(c, ell(16, y, 5, 4), '#8a94ac')
        for s in (-1, 1):
            c.move_to(s * 60, 180); c.curve_to(s * 96, 330, s * 100, 480, s * 70, 640); c.line_to(s * 96, 640); c.curve_to(s * 128, 480, s * 122, 320, s * 88, 180); c.close_path(); c.set_source_rgb(*C('#4a74c8')); c.fill_preserve(); c.set_source_rgb(*ink('#4a74c8')); c.set_line_width(5); c.stroke()
        for y, x0, x1 in ((560, -200, -110), (600, -204, -120), (540, 110, 200), (585, 120, 200)): tline(c, [(x0, y), ((x0 + x1) / 2, y + 18), (x1, y + 8)], 7, sh(SUIT, .6))
        body(c, ell(-142, 372, 40, 40), '#f0b63c', (-4, -6), lw=5.5, box=(-180, 330, -100, 410)); fill(c, ell(-142, 372, 27, 27), '#23306a'); c.move_to(-164, 384); c.curve_to(-146, 372, -130, 364, -122, 352); c.set_source_rgb(1, .4, .35); c.set_line_width(6); c.stroke(); fill(c, ell(-150, 364, 4, 4), '#ffffff')
        for k, cc in enumerate(('#e84a4a', '#6ac07a', '#8bc8f0')): body(c, ell(140, 340 + k * 44, 15, 15), cc, (-3, -4), lw=5, box=(120, 320, 160, 460))
        g = cairo.LinearGradient(0, 170, 0, 380); g.add_color_stop_rgba(0, .2, .05, .35, .55); g.add_color_stop_rgba(1, .2, .05, .35, 0); c.set_source(g); c.paint()
    body(ctx, p, SUIT, (-20, -6), lw=8, box=(-230, 170, 230, 1000), inner=d)
    r = lambda c: (c.save(), c.translate(4, 196), c.scale(150, 46), c.new_sub_path(), c.arc(0, 0, 1, 0, 7), c.restore()); body(ctx, r, '#4a74c8', (-6, -10), lw=7.5, box=(-150, 150, 150, 240)); fill(ctx, ell(4, 188, 128, 32), '#1c1830')

def ruff(ctx, pal, t):
    p = fur([(-96, 130), (100, 124), (150, 166), (132, 214), (70, 262), (8, 292), (-60, 262), (-124, 214), (-140, 166)], [(1.6, 4.5, 5, 48, .4), (4.5, 5.5, 2, 46, 0), (5.5, 8.2, 5, 50, -.4)], 13, math.sin(t * 1.6) * .06)
    def d(c):
        for x, y, a, L in ((-80, 190, 1.9, 66), (-40, 210, 1.75, 70), (0, 214, 1.6, 76), (44, 208, 1.4, 70), (84, 190, 1.2, 60)): lick(c, x, y, a, L, 8, sh(pal['light'], .42), .05)
        g = cairo.LinearGradient(0, 130, 0, 236); g.add_color_stop_rgba(0, .35, .06, .35, .75); g.add_color_stop_rgba(1, .35, .06, .35, 0); c.set_source(g); c.paint()
    body(ctx, p, pal['light'], (-10, -16), lw=7, box=(-150, 120, 150, 300), inner=d, k=.26)

def harmonica(ctx, k=1.0):
    ctx.save(); ctx.scale(k, k); q = lambda x, y, w, h, r: (lambda c: (c.new_sub_path(), c.arc(x + w - r, y + r, r, -1.571, 0), c.arc(x + w - r, y + h - r, r, 0, 1.571), c.arc(x + r, y + h - r, r, 1.571, 3.142), c.arc(x + r, y + r, r, 3.142, 4.712), c.close_path()))
    body(ctx, q(-130, -34, 260, 68, 18), '#d4dbe8', (-4, -12), lw=7, box=(-130, -40, 130, 40)); body(ctx, q(-122, -10, 244, 22, 5), '#a8382e', (0, -5), lw=5, box=(-130, -10, 130, 12))
    for i in range(9): fill(ctx, q(-108 + i * 25, -6, 15, 14, 2), '#2a1420')
    fill(ctx, q(-104, -28, 150, 7, 3), '#ffffff', .9); ctx.restore()

def bells(ctx, t):
    ctx.save(); ctx.rotate(math.sin(t * 16) * .10); p, _ = tube([(0, 70), (6, -60), (0, -210)], [34, 32, 36]); body(ctx, p, '#a8442e', (-8, 0), lw=7, box=(-20, -210, 20, 70))
    for i, (x, y) in enumerate(((-38, -60), (40, -84), (-40, -132), (40, -158), (0, -214))):
        x += math.sin(t * 22 + i) * 3; body(ctx, ell(x, y, 35, 35), '#f5b932', (-7, -9), lw=6.5, box=(x - 35, y - 35, x + 35, y + 35)); tline(ctx, [(x - 32, y + 4), (x, y + 13), (x + 32, y + 2)], 7); fill(ctx, ell(x, y + 21, 5, 5), LINE); fill(ctx, ell(x - 12, y - 15, 10, 6, -.6), '#fffbe0')
    ctx.restore()

def rim(ctx, g, W, H, warm=('#ffd9a0', .0), cool=('#8fd8ff', .85), off=(-9, 7)):
    """Bright edge light: the part of the figure that a slightly shifted copy doesn't cover."""
    ctx.push_group(); ctx.set_source_rgba(*C(cool[0]), cool[1]); ctx.mask(g); ctx.set_operator(cairo.OPERATOR_DEST_OUT); ctx.save(); ctx.translate(*off); ctx.set_source_rgba(0, 0, 0, 1); ctx.mask(g); ctx.restore(); r = ctx.pop_group(); ctx.set_source(r); ctx.paint()

def player(ctx, kind, act, t=0.0, blink=False):
    """Head at the origin, body below. act: 'harmonica' or 'bells'."""
    pal = PAL[kind]; br = math.sin(t * 2.4) * 4
    tail(ctx, pal, t)
    if act == 'harmonica':
        torso(ctx, pal, t); ruff(ctx, pal, t); ctx.save(); ctx.translate(0, br); ctx.rotate(.05 + math.sin(t * 3.4) * .035); head(ctx, pal, 'smug', 'play', t, (.35, -.1), blink, 1.0)
        ctx.save(); ctx.translate(68, 122); ctx.rotate(-.04)
        for (x, a, m) in ((-120, -.9, 1), (124, -2.2, -1)): palm(ctx, x - m * 26, 70, a, pal['paw'], .94)
        harmonica(ctx, 1.06)
        for (x, a, m) in ((-150, -.38, 1), (152, math.pi + .38, -1)):
            for i in range(4): ctx.save(); ctx.translate(x + m * i * 4, 40 - i * 23); ctx.scale(1, 1); ctx.scale(m, 1); finger(ctx, 0, 0, -.12 + i * .02, 74 - abs(i - 1.5) * 8, 34, pal['paw']); ctx.restore()
        ctx.restore(); ctx.restore()
        sleeve(ctx, [(176, 286), (318, 452), (236, 244 + br)], [122, 112, 88]); sleeve(ctx, [(-160, 286), (-268, 476), (-96, 244 + br)], [138, 122, 92])
    else:
        torso(ctx, pal, t); ruff(ctx, pal, t); ctx.save(); ctx.translate(0, br); ctx.rotate(-.10 + math.sin(t * 5) * .03); head(ctx, pal, 'open', 'laugh', t, (.2, .1), blink, .7); ctx.restore()
        wb = math.sin(t * 16) * 9
        x, y, a = sleeve(ctx, [(-160, 296), (-322, 420), (-306 + wb * .4, 190)], [138, 122, 92])
        ctx.save(); ctx.translate(x + 6, y - 74); palm(ctx, -2, 62, -1.5, pal['paw'], 1.0); bells(ctx, t)
        for i in range(4): finger(ctx, 48, 40 - i * 25, math.pi + .10, 82 - abs(i - 1.5) * 6, 34, pal['paw'], False)
        ctx.restore()
        # other paw held out, open, showing the pads
        x, y, a = sleeve(ctx, [(170, 296), (268, 500), (400, 400)], [124, 114, 90]); ctx.save(); ctx.translate(x, y); ctx.rotate(-1.15)
        for a_, L in ((-.62, 62), (-.20, 74), (.20, 72), (1.15, 56)): finger(ctx, 74 * math.cos(a_ * .8), 60 * math.sin(a_ * .9), a_, L, 38, pal['paw'])
        palm(ctx, 8, 0, 0, pal['paw'], 1.0); fill(ctx, ell(68, 4, 27, 30), '#e88a98'); fill(ctx, ell(62, -4, 15, 14), '#f8aeb6')
        for a_, L in ((-.62, 62), (-.20, 74), (.20, 72), (1.15, 56)): fill(ctx, ell(74 * math.cos(a_ * .8) + math.cos(a_) * L * .72, 60 * math.sin(a_ * .9) + math.sin(a_) * L * .72, 12, 10, a_), '#e88a98')
        ctx.restore()

# ---------------------------------------------------------------- the capsule window
def cabin(ctx, W, H, t=0.0):
    g = cairo.LinearGradient(0, 0, W, H); [g.add_color_stop_rgb(a, *C(c)) for a, c in ((0, '#2c3560'), (.5, '#3a4676'), (1, '#1c1e40'))]; ctx.set_source(g); ctx.paint(); rnd = random.Random(5)
    for x in (0, 270, 540, 810): 
        for y in range(1100, 1920, 205):
            r = lambda c, x=x, y=y: c.rectangle(x + 12, y + 12, 246, 181); body(ctx, r, '#46548a', (-6, -8), lw=6, box=(x, y, x + 260, y + 200))
            for i in range(3):
                for j in range(2):
                    q = rnd.random(); cx, cy = x + 60 + i * 74, y + 64 + j * 74
                    if q < .4: ctx.arc(cx, cy, 34, 0, 7); c = rnd.choice(('#ff6a5a', '#ffd05a', '#6ae0a0', '#6ac8ff')); gg = cairo.RadialGradient(cx, cy, 2, cx, cy, 34); gg.add_color_stop_rgba(0, *C(c), .7); gg.add_color_stop_rgba(1, *C(c), 0); ctx.set_source(gg); ctx.fill(); body(ctx, ell(cx, cy, 13, 13), c, (-3, -4), lw=4.5, box=(cx - 13, cy - 13, cx + 13, cy + 13))
                    elif q < .8: body(ctx, ell(cx, cy, 29, 29), '#f4ecd8', (-3, -4), lw=5, box=(cx - 30, cy - 30, cx + 30, cy + 30)); tline(ctx, [(cx, cy), (cx + math.cos(q * 40) * 12, cy + math.sin(q * 40) * 12), (cx + math.cos(q * 40) * 22, cy + math.sin(q * 40) * 22)], 7, '#d8323c')
                    else: tline(ctx, [(cx, cy + 14), (cx + 3, cy - 4), (cx + 8, cy - 24)], 18, '#c8d2e8')
    cx, cy, R = 540, 560, 500
    ctx.save(); ctx.arc(cx, cy, R, 0, 7); ctx.clip(); g = cairo.LinearGradient(0, 60, 0, 1060); [g.add_color_stop_rgb(a, *C(c)) for a, c in ((0, '#0c0a2a'), (.5, '#231a5a'), (1, '#46328a'))]; ctx.set_source(g); ctx.paint()
    for x, y, r, c, a in ((250, 330, 330, '#c04ab0', .34), (800, 480, 340, '#3a7ae0', .34), (520, 180, 260, '#6a4ae0', .30)): g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *C(c), a); g.add_color_stop_rgba(1, *C(c), 0); ctx.set_source(g); ctx.paint()
    for i in range(150): r = rnd.choice((1.6, 2.2, 3, 4)); ctx.set_source_rgba(1, 1, .95, (.5 + .5 * math.sin(t * 3 + i)) * .5 + .4); ctx.arc(rnd.uniform(40, 1040), rnd.uniform(60, 900), r, 0, 7); ctx.fill()
    for i in range(9):
        x, y = rnd.uniform(90, 990), rnd.uniform(100, 700); r = rnd.uniform(12, 24)
        for a in (0, 1.571): lick(ctx, x - math.cos(a) * r, y - math.sin(a) * r, a, r * 2, 2.5, '#ffffff', 0)
    # moon and the sleigh in front of it
    mx, my = 610, 300; g = cairo.RadialGradient(mx, my, 100, mx, my, 330); g.add_color_stop_rgba(0, 1, .95, .75, .55); g.add_color_stop_rgba(1, 1, .9, .7, 0); ctx.set_source(g); ctx.paint()
    body(ctx, ell(mx, my, 158, 158), '#fff3cc', (-16, -18), box=(mx - 160, my - 160, mx + 160, my + 160), outline=False, k=.16)
    for x, y, r in ((-60, -50, 30), (54, 30, 36), (-20, 80, 24), (70, -70, 18), (-96, 30, 16)): fill(ctx, ell(mx + x, my + y, r, r * .9), '#ecd9a4')
    santa(ctx, 470 + math.sin(t * .6) * 14, 345 + math.sin(t * 1.7) * 8, .80, t)
    # the Earth's edge
    for r, a in ((790, .10), (764, .18), (742, .30)): fill(ctx, ell(540, 1500, r, r), '#7ad0ff', a)
    body(ctx, ell(540, 1500, 720, 720), '#3a94dc', (0, 26), outline=False, box=(0, 780, 1080, 1100)); ctx.save(); ell(540, 1500, 720, 720)(ctx); ctx.clip()
    for pts, s in (([(120, 900), (260, 840), (380, 850), (420, 910), (340, 980), (200, 1010)], 2), ([(640, 830), (760, 812), (900, 880), (940, 960), (800, 960), (700, 900)], 4)): fill(ctx, fur(pts, [(0, 2, 5, 14, .2), (3, 5, 5, 14, -.2)], s), '#6ac088')
    for x, y, w in ((330, 822, 130), (600, 880, 170), (850, 850, 90), (480, 960, 150)): fill(ctx, ell(x, y, w, 13), '#ffffff', .85); fill(ctx, ell(x + 40, y + 16, w * .6, 9), '#ffffff', .6)
    ctx.restore(); ctx.restore()
    for r, w, c in ((R + 34, 78, '#1c1a38'), (R + 34, 62, '#8692ba'), (R + 26, 40, '#a8b4d8')): ctx.new_sub_path(); ctx.arc(cx, cy, r, 0, 7); ctx.set_source_rgb(*C(c)); ctx.set_line_width(w); ctx.stroke()
    for i in range(20): a = i * math.pi / 10 + .1; x, y = cx + math.cos(a) * (R + 32), cy + math.sin(a) * (R + 32); body(ctx, ell(x, y, 12, 12), '#5a6694', (-2, -3), lw=4, box=(x - 12, y - 12, x + 12, y + 12))
    ctx.save(); ctx.arc(cx, cy, R, 0, 7); ctx.clip(); ctx.set_source_rgba(1, 1, 1, .08); ctx.move_to(60, 700); ctx.line_to(560, 40); ctx.line_to(700, 40); ctx.line_to(160, 860); ctx.close_path(); ctx.fill(); ctx.restore()

def santa(ctx, x, y, s, t):
    """A polar bear Santa in a sleigh with two reindeer, seen from the side."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-.10); g_ = math.sin(t * 9) * 12
    for n, (dx, dy) in enumerate(((330, -58), (190, -24))):
        ctx.save(); ctx.translate(dx, dy); f = '#a8683a'
        for lx, k in ((-40, 1), (-22, -1)): p, _ = tube([(lx, 20), (lx - 24 + g_ * k, 56), (lx - 52 + g_ * k, 76)], [24, 16, 11]); body(ctx, p, sh(f, .25), (-3, -3), lw=4, box=(-60, 0, 60, 80))
        for lx, k in ((36, 1), (50, -1)): p, _ = tube([(lx, 14), (lx + 34 + g_ * k, 40), (lx + 20 + g_ * k, 72)], [24, 16, 11]); body(ctx, p, f, (-3, -3), lw=4, box=(-60, 0, 60, 80))
        body(ctx, fur([(-62, -18), (0, -30), (44, -36), (66, -10), (50, 26), (0, 30), (-54, 26), (-74, 4)], [(3.2, 4.2, 3, 16, .4)], 2), f, (-4, -8), lw=5, box=(-70, -40, 70, 30)); fill(ctx, ell(-72, -14, 14, 9, .5), '#fff0da')
        body(ctx, fur([(34, -34), (52, -92), (84, -112), (128, -98), (136, -80), (100, -70), (80, -30), (60, 0)], [(5.6, 7, 3, 14, .4)], 3), f, (-4, -6), lw=5, box=(30, -110, 130, 0))
        for a in ((64, -104, 44, -150, 60, -190), (80, -108, 88, -150, 116, -178)): tline(ctx, [a[:2], a[2:4], a[4:]], 11, '#5a3622')
        for a in ((52, -140, 28, -152, 20, -172), (88, -146, 70, -168, 74, -186)): tline(ctx, [a[:2], a[2:4], a[4:]], 9, '#5a3622')
        body(ctx, ell(54, -98, 20, 9, .5), f, (-2, -3), lw=4, box=(40, -110, 70, -90)); fill(ctx, ell(96, -94, 5, 7), LINE); fill(ctx, ell(136, -90, 11, 10), '#ff4a3c' if n == 0 else LINE); 
        body(ctx, lambda c: (c.move_to(44, -46), c.line_to(86, -30), c.line_to(82, -14), c.line_to(38, -32), c.close_path()), '#d8303c', (-2, -3), lw=4, box=(30, -50, 90, -10)); fill(ctx, ell(66, -24, 6, 6), '#ffd05a'); ctx.restore()
    tline(ctx, [(20, -50), (150, -60), (380, -92)], 6, '#6a3a22')
    body(ctx, fur([(-240, -60), (-216, -164), (-160, -196), (-108, -150), (-100, -40), (-160, 0)]), '#8a5636', (-6, -10), lw=6, box=(-240, -200, -100, 0)); tline(ctx, [(-184, -178), (-160, -168), (-136, -180)], 9, '#ffd05a')
    body(ctx, fur([(-120, -40), (-118, -120), (-80, -146), (-36, -122), (-20, -40), (-70, 0)]), '#d8303c', (-6, -8), lw=6, box=(-120, -150, -20, 0))
    body(ctx, fur([(-108, -176), (-80, -204), (-46, -196), (-22, -166), (-6, -150), (-16, -132), (-50, -126), (-94, -136)], [(6.6, 7.6, 3, 14, -.4)], 4), '#f6f2ec', (-4, -6), lw=5, box=(-110, -210, 0, -120)); fill(ctx, ell(-8, -152, 9, 7), LINE); fill(ctx, ell(-46, -170, 5, 7), LINE); body(ctx, ell(-100, -186, 13, 13), '#f6f2ec', (-2, -3), lw=4.5, box=(-112, -200, -88, -170))
    body(ctx, fur([(-86, -146), (-34, -140), (-20, -118), (-40, -84), (-70, -90), (-92, -116)], [(1.6, 4.6, 5, 16, .2)], 6), '#ffffff', (-3, -6), lw=4.5, box=(-90, -146, -20, -80), k=.2)
    body(ctx, fur([(-100, -190), (-86, -240), (-120, -262), (-150, -240), (-140, -270), (-90, -280), (-46, -236), (-36, -192)]), '#d8303c', (-3, -5), lw=5, box=(-150, -280, -30, -190)); body(ctx, ell(-68, -194, 44, 12, .03), '#ffffff', (-2, -4), lw=4.5, box=(-110, -206, -24, -182)); body(ctx, ell(-150, -240, 14, 14), '#ffffff', (-2, -3), lw=4.5, box=(-164, -254, -136, -226))
    p, _ = tube([(-70, -100), (-30, -76), (10, -66)], [34, 28, 24]); body(ctx, p, '#d8303c', (-3, -5), lw=5, box=(-70, -110, 20, -50)); body(ctx, ell(18, -64, 15, 13), '#3a2a34', (-2, -3), lw=4, box=(0, -80, 34, -50))
    p = lambda c: (c.move_to(-262, -112), c.curve_to(-270, 0, -220, 40, -130, 40), c.line_to(-10, 40), c.curve_to(40, 34, 64, -10, 52, -64), c.curve_to(66, -92, 34, -104, 28, -78), c.curve_to(20, -36, -20, -36, -80, -38), c.curve_to(-160, -40, -210, -50, -224, -104), c.curve_to(-224, -140, -262, -140, -262, -112), c.close_path()); body(ctx, p, '#c0203a', (-6, -12), lw=6.5, box=(-260, -130, 60, 40)); tline(ctx, [(-236, -70), (-190, -14), (-80, -8), (10, -12), (40, -50)], 8, '#ffd05a')
    for x_ in (-160, -20): tline(ctx, [(x_, 40), (x_ - 4, 56), (x_ - 4, 72)], 12, '#d89a2a')
    tline(ctx, [(-260, 60), (-160, 76), (0, 74), (90, 60), (106, 24)], 14, '#ffc23c'); ctx.restore()
    for i in range(16): r = random.Random(i); q = (t * .5 + i / 16) % 1; ctx.set_source_rgba(1, .9, .5, 1 - q); ctx.arc(x - 200 * s - q * 260, y + 30 + q * 60 + r.uniform(-26, 26), 5 * (1 - q) + 1.5, 0, 7); ctx.fill()

def frame(ctx, W, H, t=0.0):
    cabin(ctx, W, H, t)
    for kind, act, x, y, s, f, sd in (('husky', 'bells', 728, 960, .98, -1, 0), ('fox', 'harmonica', 316, 1130, 1.04, 1, 1.4)):
        ctx.push_group(); ctx.save(); ctx.translate(x, y); ctx.scale(f * s, s); player(ctx, kind, act, t + sd, (t + sd) % 3.1 < .12 and t > 0); ctx.restore(); g = ctx.pop_group()
        ctx.save(); ctx.translate(-20, 18); ctx.set_source_rgba(.05, .01, .16, .42); ctx.mask(g); ctx.restore()
        for dx, dy in ((-5, 0), (5, 0), (0, -5), (0, 5), (-3.5, -3.5), (3.5, 3.5), (-3.5, 3.5), (3.5, -3.5)): ctx.save(); ctx.translate(dx, dy); ctx.set_source_rgb(*C(LINE)); ctx.mask(g); ctx.restore()
        ctx.set_source(g); ctx.paint(); ctx.save(); ctx.rectangle(0, 0, W - 10, H); ctx.clip(); rim(ctx, g, W, H); ctx.restore()
    g = cairo.RadialGradient(540, 860, 620, 540, 960, 1240); g.add_color_stop_rgba(0, .05, .0, .16, 0); g.add_color_stop_rgba(1, .05, 0, .16, .6); ctx.set_source(g); ctx.paint()

if __name__ == '__main__':
    import sys
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); frame(cairo.Context(s), 1080, 1920, float(sys.argv[2]) if len(sys.argv) > 2 else 0.6); s.write_to_png(sys.argv[1])
