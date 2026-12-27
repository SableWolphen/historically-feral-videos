"""The two hosts of the long videos: a dark-haired wolf in a purple cardigan and a blue husky in a paw-print hoodie. Adults, everyday clothes."""
import math, cairo, rig as R
from rig import P, cel, flat, curve, line, ellipse_path, shade, lite, dark, fold, mix, col, INK, OUT
def paw(c, x, y, s, k):
    c.save(); c.translate(x, y); c.scale(s, s)
    for px, py, rx, ry in ((0, 22, 40, 32), (-46, -22, 15, 20), (-17, -46, 16, 22), (17, -46, 16, 22), (46, -22, 15, 20)): flat(c, ellipse_path(px, py, rx, ry), k, ink=False)
    c.restore()
def lock(a, b, c_, d, w, wig=0, ph=0, full=.25):
    """A tapered lock of hair along a bezier, as a polygon."""
    L, Rr = [], []
    for i in range(23):
        u = i / 22; v = 1 - u; x, y = (v ** 3 * a[k] + 3 * v * v * u * b[k] + 3 * v * u * u * c_[k] + u ** 3 * d[k] for k in (0, 1))
        dx, dy = (3 * v * v * (b[k] - a[k]) + 6 * v * u * (c_[k] - b[k]) + 3 * u * u * (d[k] - c_[k]) for k in (0, 1)); n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n
        o = math.sin(u * 7.5 + ph) * wig * u; q = w / 2 * (min(1, .55 + u / full * .45) if u < full else (1 - (u - full) / (1 - full)) ** .75); x += nx * o; y += ny * o
        L.append((x + nx * q, y + ny * q)); Rr.append((x - nx * q, y - ny * q))
    return L + Rr[::-1]
def path(c, pts):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
def mass(c, locks, fill, shine=None, lw=OUT):
    """Locks drawn as one shape: a single outline around all of them, then each one filled, with thin inner lines."""
    c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.new_path()
    for q in locks: path(c, q); c.set_source_rgb(*INK); c.set_line_width(lw * 2); c.stroke()
    for q in locks:
        path(c, q); c.set_source(fill) if isinstance(fill, cairo.Pattern) else c.set_source_rgb(*col(fill)); c.fill_preserve(); c.set_source_rgba(.08, .02, .12, .42); c.set_line_width(3.5); c.stroke()
        if shine:
            m = len(q) // 2; mid = [((q[i][0] * .72 + q[-1 - i][0] * .28), (q[i][1] * .72 + q[-1 - i][1] * .28)) for i in range(3, m - 5)]
            c.move_to(*mid[0]); [c.line_to(*p) for p in mid[1:]]; c.set_source_rgba(*col(shine), .55); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
def dip(y0, y1, a, b):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *col(a)); g.add_color_stop_rgb(.45, *mix(col(a), col(b), .35)); g.add_color_stop_rgb(1, *col(b)); return g
_hair, _outfit, _neck = R.hair, R.outfit, R.neck
MAG = '#d93af0'
def shape(c, p, fill, lw=OUT):
    p(c); c.set_source(fill) if isinstance(fill, cairo.Pattern) else c.set_source_rgb(*col(fill)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def wavy(c, h, part):
    """Long soft waves: one clean shape behind the head, side-swept bangs in front, magenta fading in toward the ends."""
    sh, hi = mix(col(h), (.05, .0, .10), .45), mix(col(h), (.72, .50, .92), .42)
    if part == 'back':
        g = cairo.LinearGradient(0, -190, 0, 270); g.add_color_stop_rgb(0, *col(h)); g.add_color_stop_rgb(.42, *mix(col(h), col('#8a2fb0'), .55)); g.add_color_stop_rgb(.78, *col('#c23ae0')); g.add_color_stop_rgb(1, *col('#ee6cf5'))
        p = P(('M', 20, -512), ('C', -150, -540, -244, -440, -236, -320), ('C', -232, -256, -300, -210, -290, -128), ('C', -284, -70, -232, -50, -262, 16), ('C', -286, 66, -346, 90, -326, 176), ('C', -318, 214, -340, 236, -372, 240), ('C', -330, 280, -270, 272, -244, 236),
              ('C', -246, 282, -218, 316, -168, 330), ('C', -186, 292, -176, 262, -150, 236), ('C', -112, 190, -146, 130, -112, 70), ('C', -90, 20, -112, -40, -96, -120), ('L', 136, -128), ('C', 150, -50, 122, -10, 152, 50), ('C', 178, 104, 150, 150, 176, 196), ('C', 186, 220, 180, 244, 164, 262),
              ('C', 214, 256, 252, 222, 250, 178), ('C', 272, 190, 300, 184, 318, 162), ('C', 284, 156, 280, 126, 284, 96), ('C', 292, 40, 236, 6, 254, -54), ('C', 268, -108, 292, -150, 264, -214), ('C', 246, -250, 256, -290, 250, -330), ('C', 236, -452, 166, -512, 20, -512), ('Z',))
        shape(c, p, g); c.save(); p(c); c.clip()
        for q in (((-172, -220), (-240, -130), (-150, -60), (-196, 20)), ((-196, 20), (-250, 90), (-200, 130), (-240, 226)), ((-120, -120), (-164, -30), (-120, 20), (-160, 90)), ((-160, 90), (-190, 140), (-160, 190), (-180, 236)), ((206, -220), (240, -120), (180, -50), (208, 20)), ((208, 20), (238, 80), (206, 130), (226, 180))): curve(c, *q, lw=6.5, c=mix(col('#5a1f7a'), sh, .4))
        for q in (((-222, -270), (-262, -200), (-262, -150), (-256, -110)), ((-250, 60), (-300, 100), (-296, 140), (-298, 190)), ((230, -190), (256, -150), (238, -100), (230, -60))): curve(c, *q, lw=9, c='#b98ae6')
        c.restore()
    else:
        left = P(('M', 76, -496), ('C', -30, -536, -166, -494, -178, -366), ('C', -186, -292, -206, -240, -190, -168), ('C', -184, -136, -194, -112, -206, -92), ('C', -160, -100, -132, -132, -130, -180), ('C', -128, -240, -112, -286, -78, -318), ('C', -70, -300, -62, -292, -50, -286), ('C', -48, -318, -28, -336, 0, -350), ('C', 10, -336, 22, -328, 38, -324), ('C', 40, -348, 54, -366, 72, -378), ('C', 78, -366, 86, -358, 98, -354), ('C', 100, -410, 96, -456, 76, -496), ('Z',))
        right = P(('M', 70, -498), ('C', 150, -500, 212, -440, 212, -350), ('C', 213, -320, 220, -300, 230, -286), ('C', 204, -286, 186, -300, 176, -326), ('C', 168, -318, 160, -314, 146, -312), ('C', 142, -340, 134, -352, 122, -362), ('C', 122, -410, 104, -460, 70, -498), ('Z',))
        g = cairo.LinearGradient(0, -330, 0, -110); g.add_color_stop_rgb(0, *col(h)); g.add_color_stop_rgb(.5, *mix(col(h), col('#a433cc'), .7)); g.add_color_stop_rgb(1, *col('#e05af2'))
        shape(c, right, h); shape(c, left, g)
        c.save(); left(c); c.clip()
        c.save(); c.rectangle(-400, -330, 800, 600); c.clip()
        flat(c, P(('M', 50, -506), ('C', -60, -470, -128, -400, -140, -290), ('C', -146, -230, -160, -180, -176, -130), ('L', -150, -120), ('C', -128, -190, -128, -250, -108, -300), ('C', -84, -384, -30, -440, 62, -480), ('Z',)), '#d64af0', ink=False)
        c.restore()
        curve(c, (56, -478), (-40, -440), (-60, -390), (-52, -300), lw=5, c=sh); curve(c, (62, -474), (20, -440), (-2, -410), (-6, -372), lw=5, c=sh)
        c.restore(); c.save(); right(c); c.clip(); curve(c, (84, -476), (150, -440), (176, -390), (178, -334), lw=5, c=sh); c.restore()
        for q in (((-140, -424), (-110, -466), (-64, -488), (-14, -490)), ((126, -466), (160, -444), (180, -412), (188, -376))): curve(c, *q, lw=9, c=hi)
def fluffy(c, h, part):
    if part == 'back':   # soft shaggy fluff down the back of the head and neck
        mass(c, [lock((-60, -420), (-150, -440), (-196, -380), (-196, -316), 110, 0), lock((-70, -350), (-160, -350), (-200, -280), (-206, -214), 110, 0), lock((-70, -270), (-150, -250), (-186, -180), (-198, -112), 100, 0), lock((-60, -200), (-120, -160), (-150, -90), (-176, -34), 84, 0)], shade(h, .16), None); return
    top = [lock((0, -430), (-90, -480), (-160, -470), (-196, -410), 120, 0), lock((10, -430), (-50, -510), (-120, -530), (-164, -500), 110, 0), lock((20, -430), (10, -530), (-50, -560), (-92, -548), 104, 0), lock((40, -430), (60, -520), (30, -560), (-6, -574), 96, 0), lock((50, -430), (110, -500), (150, -510), (184, -486), 100, 0), lock((60, -420), (130, -450), (174, -430), (198, -380), 96, 0)]
    mass(c, top, h, lite(h, .5))
    bang = [lock((-10, -500), (-110, -480), (-166, -400), (-150, -262), 116, 0, 0, .34), lock((0, -506), (-70, -470), (-104, -400), (-72, -290), 108, 0, 0, .34), lock((14, -508), (0, -460), (-30, -400), (16, -318), 100, 0, 0, .34), lock((30, -508), (80, -470), (70, -400), (106, -334), 96, 0, 0, .34), lock((44, -500), (134, -480), (170, -410), (192, -318), 92, 0, 0, .34)]
    mass(c, bang, h, lite(h, .55))
def hair(c, s, hs, part, under_hat=False):
    if hs == 'wavy': wavy(c, s['hair'], part)
    elif hs == 'fluffy': fluffy(c, s['hair'], part)
    else: _hair(c, s, hs, part, under_hat)
    if part == 'front' and s.get('blush') and not s.get('host'):
        for x0, x1, w in ((6, 82, 17), (118, 162, 13)): curve(c, (x0, -362), (x0 + (x1 - x0) * .3, -384), (x0 + (x1 - x0) * .7, -384), (x1, -366), lw=w, c='#1d1226')
        for x, y, r in ((22, -232, 40), (150 if s.get('mz') else 164, -240, 26)):
            g = cairo.RadialGradient(x, y, 2, x, y, r); g.add_color_stop_rgba(0, 1, .35, .5, .5); g.add_color_stop_rgba(1, 1, .35, .5, 0); c.set_source(g); c.save(); c.translate(x, y); c.scale(1, .62); c.translate(-x, -y); c.new_path(); c.arc(x, y, r, 0, 7); c.fill(); c.restore()
def outfit(c, s, kind, k, k2):
    if kind == 'hoodie':
        _outfit(c, s, '_plain', k, k2); tp = R.torso('_plain'); c.save(); tp(c); c.clip(); paw(c, 14, 268, 1.35, '#c9b8f4'); curve(c, (-170, 560), (-120, 470), (130, 470), (180, 560), lw=7, c=fold(k)); c.restore()
    elif kind == 'cardi':
        _outfit(c, s, '_plain', '#2c2136', k2); tp = R.torso('_plain'); c.save(); tp(c); c.clip()
        for sg in (-1, 1):
            cel(c, P(('M', sg * 300, -60), ('L', sg * 128, -40), ('C', sg * 120, 120, sg * 86, 260, sg * 78, 480), ('L', sg * 74, 1500), ('L', sg * 300, 1500), ('Z',)), k, light=(12, -6), lw=OUT)
            curve(c, (sg * 158, -30), (sg * 150, 140), (sg * 112, 270), (sg * 106, 520), lw=6, c=fold(k))
            for y in range(40, 520, 64): line(c, [(sg * 172, y), (sg * 214, y - 6)], lw=5, c=lite(k, .22))
        c.restore(); tp(c); c.set_source_rgb(*INK); c.set_line_width(OUT); c.stroke()
    else: _outfit(c, s, kind, k, k2)
def neck(c, s, kind):
    if kind == 'hoodie':
        k = s['_oc']; cel(c, P(('M', -150, 40), ('C', -250, 0, -260, -110, -170, -150), ('L', 170, -150), ('C', 250, -110, 240, 0, 160, 40), ('Z',)), dark(k, .12), light=(16, -10), lw=OUT)
    if kind == 'cardi': flat(c, P(('M', -120, -140), ('L', 160, -140), ('L', 160, 60), ('L', -120, 60), ('Z',)), '#2c1c36', ink=False); c.save(); c.translate(16, 0); c.scale(.80, 1); _neck(c, s, kind); c.restore()
    else: _neck(c, s, kind)
    if kind == 'hoodie':
        for sg, x in ((-1, -6), (1, 26)):
            cel(c, P(('M', x, 126), ('C', x + sg * 40, 90, x + sg * 120, 30, x + sg * 140, -66), ('C', x + sg * 214, -50, x + sg * 224, 20, x + sg * 180, 70), ('C', x + sg * 130, 122, x + sg * 60, 150, x, 176), ('Z',)), k, light=(10, -12), lw=OUT)
            q = ((x + sg * 52, 132), (x + sg * 60, 190), (x + sg * 50, 230), (x + sg * 56, 282)); curve(c, *q, lw=17); curve(c, *q, lw=9, c='#f4ecff')

# ------------------------------------------------------------------ their own faces: short muzzle, big bright eyes, fluffy ears
def heye(c, x, y, rx, ry, s, lid, look, shut=None, near=True, wide=1.):
    k = s['eye']; sg = 1 if near else -1
    if shut:
        d = -1 if shut == 'happy' else 1; curve(c, (x - rx, y + 4 * d), (x - rx * .5, y + ry * .62 * d), (x + rx * .5, y + ry * .62 * d), (x + rx, y + 4 * d), lw=11)
        if s.get('lashes'): [line(c, [(x - sg * rx * a, y + ry * .34 * d * b), (x - sg * rx * (a + .34), y + ry * .34 * d * b + 14)], lw=7) for a, b in ((.92, .3), (.62, .9))]
        return
    ry *= wide; top = y - ry + 2 * ry * lid
    p = P(('M', x - rx, y + ry * .10), ('C', x - rx * .86, y - ry * .74, x - rx * .2, y - ry * 1.02, x + rx * .22, y - ry), ('C', x + rx * .8, y - ry * .92, x + rx * 1.06, y - ry * .3, x + rx, y + ry * .22), ('C', x + rx * .8, y + ry * .92, x - rx * .5, y + ry * 1.04, x - rx, y + ry * .10), ('Z',))
    flat(c, p, '#ffffff', ink=False); c.save(); p(c); c.clip(); c.rectangle(x - rx * 2, y - ry * 2, rx * 4, ry * .95); c.set_source_rgba(.36, .2, .52, .20); c.fill()
    ix, iy, ir, ih = x + rx * .10 + look[0] * rx * .2, y + ry * .06 + look[1] * ry * .12, rx * (.70 if wide <= 1 else .54), ry * (.86 if wide <= 1 else .62)
    flat(c, ellipse_path(ix, iy, ir, ih), dark(k, .62), ink=False); g = cairo.LinearGradient(0, iy - ih, 0, iy + ih); g.add_color_stop_rgb(0, *dark(k, .45)); g.add_color_stop_rgb(.5, *col(k)); g.add_color_stop_rgb(1, *lite(k, .66)); ellipse_path(ix, iy, ir * .87, ih * .89)(c); c.set_source(g); c.fill()
    flat(c, ellipse_path(ix, iy - ih * .04, ir * .40, ih * .46), '#150c1e', ink=False); flat(c, ellipse_path(ix + ir * .36, iy - ih * .42, ir * .30, ih * .24), '#ffffff', ink=False); flat(c, ellipse_path(ix - ir * .36, iy + ih * .48, ir * .17, ih * .13), '#ffffff', ink=False)
    if lid > .02: c.rectangle(x - rx * 2, y - ry * 2, rx * 4, top - y + ry * 2); c.set_source_rgb(*shade(s['_face'], .2)); c.fill()
    c.restore()
    ty = max(y - ry, top); c.set_source_rgb(*INK); c.move_to(x - rx * 1.10, y + ry * (.12 if lid < .3 else .2)); c.curve_to(x - rx * .9, ty - ry * .02 + (y - ty) * .22, x - rx * .3, ty - 6, x + rx * .2, ty - 5); c.curve_to(x + rx * .8, ty - 2, x + rx * 1.08, ty + (y - ty) * .5, x + rx * 1.08, y + ry * .16)
    c.curve_to(x + rx * .92, ty + (y - ty) * .7, x + rx * .6, ty + 13, x + rx * .2, ty + 11); c.curve_to(x - rx * .3, ty + 11, x - rx * .72, ty + (y - ty) * .55 + 8, x - rx * 1.10, y + ry * .12); c.close_path(); c.fill()
    curve(c, (x - rx * .55, y + ry * .90), (x - rx * .2, y + ry * 1.04), (x + rx * .4, y + ry * 1.0), (x + rx * .76, y + ry * .66), lw=5)
    if s.get('lashes'):
        ex_ = x - rx * 1.02 if near else x + rx * 1.02
        for q, (dx, dy) in enumerate(((30, 12), (30, 30), (20, 42))): bx, by = ex_ + sg * q * rx * .30, y + ry * .06 - q * ry * .30 + (ty - y + ry) * .5; c.move_to(bx, by - 6); c.line_to(bx - sg * dx, by - dy); c.line_to(bx + sg * 9, by + 6); c.close_path(); c.set_source_rgb(*INK); c.fill()
def ear(c, x, y, a, w, h, outer, inner, tw):
    c.save(); c.translate(x, y); c.rotate(a + tw); cel(c, P(('M', -w, 26), ('C', -w * 1.02, -h * .46, -w * .42, -h * .9, 0, -h), ('C', w * .5, -h * .84, w * 1.02, -h * .4, w, 26), ('Z',)), outer, light=(9, -8), lw=OUT)
    flat(c, P(('M', -w * .60, 16), ('C', -w * .64, -h * .38, -w * .26, -h * .68, 2, -h * .80), ('C', w * .34, -h * .64, w * .66, -h * .34, w * .62, 16), ('Z',)), inner, lw=5)
    q = [(-w * .74, 34), (-w * .58, -h * .30), (-w * .38, -h * .12), (-w * .26, -h * .50), (-w * .04, -h * .18), (w * .12, -h * .46), (w * .30, -h * .12), (w * .50, -h * .28), (w * .72, 34)]
    flat(c, P(('M', *q[0]), *R.jag(q, 8), ('Z',)), '#fff4f8', lw=5); c.restore()
_head = R.head
def head(c, s, ex, t=0., blink=0., look=(0, 0), talk=0., tw=0., hs=None, hatk=None, hc=None):
    if not s.get('host'): return _head(c, s, ex, t, blink, look, talk, tw, hs, hatk, hc)
    fur, light, h = s['fur'], s['light'], s['hair']; her = s['host'] == 'her'; s['_face'] = s['face_'] = light; ls = mix(col(light), (.62, .34, .60), .34)
    hair(c, s, hs, 'back'); ear(c, 118, -424, .30, 62, 170, dark(fur, .12) if not her else '#2b1f33', '#f0a8bc', -tw)
    J = [(-96, -96), (-150, -84), (-124, -124), (-182, -134), (-142, -168), (-196, -196), (-150, -224)]
    if her: J = [(-92, -98), (-132, -100), (-120, -132), (-150, -150), (-142, -200), (-150, -224)]
    o = max(talk, dict(happy=.34, laugh=.95, shock=.7, shout=.9).get(ex, 0)); j = o * 30
    sk = P(('M', -150, -224), ('C', -172, -330, -146, -470, 10, -478), ('C', 126, -480, 186, -410, 190, -318), ('C', 192, -290, 196, -270, 206, -254), ('C', 228, -240, 232, -212, 214, -194), ('C', 204, -160 + j * .5, 176, -128 + j, 128, -112 + j), ('C', 84, -98 + j * .6, 20, -84, -30, -86), ('Q', -62, -92, -96, -96), *R.jag(J, 7), ('Z',))
    if her: sk = P(('M', -138, -250), ('C', -160, -340, -136, -470, 10, -478), ('C', 126, -480, 184, -410, 188, -318), ('C', 190, -290, 194, -270, 203, -254), ('C', 220, -240, 222, -214, 206, -196), ('C', 196, -160 + j * .5, 168, -124 + j, 126, -108 + j), ('C', 92, -96 + j * .6, 58, -92, 24, -100), ('C', -30, -114, -84, -142, -104, -176), ('Q', -132, -172, -156, -160), ('Q', -140, -196, -138, -250), ('Z',))
    cel(c, sk, fur, light=(0, 0), lw=OUT); c.save(); sk(c); c.clip()
    flat(c, P(('M', -260, -600), ('L', -120, -600), ('C', -150, -400, -130, -260, -120, -190), ('L', -90, -60), ('L', -260, 0), ('Z',)), shade(fur, .34), ink=False)
    m = [(-34, -400), (-58, -330), (-84, -300), (-74, -262), (-112, -232), (-88, -200), (-122, -166), (-84, -152), (-92, -118), (-50, -40)] if not her else [(-34, -400), (-70, -330), (-104, -290), (-112, -240), (-116, -196), (-104, -160), (-96, -124), (-60, -40)]   # pale face, darker fur around it
    flat(c, P(('M', *m[0]), *R.jag(m, 7), ('L', 320, 0), ('L', 320, -300), ('C', 236, -330, 200, -390, 178, -420), ('C', 120, -380, 30, -370, -34, -400), ('Z',)), light, ink=False)
    flat(c, P(('M', -60, -470), ('L', 240, -470), ('L', 240, -350), ('C', 150, -386, 40, -384, -80, -330), ('Z',)), mix(col(light), (.42, .22, .5), .42), ink=False)
    flat(c, P(('M', -70, -90), ('C', 20, -124, 110, -124 + j, 214, -194 + j * .3), ('L', 240, -40), ('L', -70, -20), ('Z',)), ls, ink=False)
    for x, y, r, al in ((6, -212, 58, .62), (188, -226, 34, .5)):
        g = cairo.RadialGradient(x, y, 2, x, y, r); g.add_color_stop_rgba(0, 1, .36, .52, al); g.add_color_stop_rgba(1, 1, .36, .52, 0); c.save(); c.translate(x, y); c.scale(1, .56); c.translate(-x, -y); c.new_path(); c.arc(x, y, r, 0, 7); c.set_source(g); c.fill(); c.restore()
    for q in (-14, 6, 26): line(c, [(q, -220), (q - 9, -202)], lw=5, c='#e0567a')
    c.restore(); sk(c); c.set_source_rgb(*INK); c.set_line_width(OUT); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    lid = max(dict(smug=.34, tired=.5, sad=.3, angry=.26, determined=.2, worried=0., neutral=.10 if her else .06, happy=.08).get(ex, 0), min(blink, .8)); shut = 'happy' if ex == 'laugh' else 'down' if blink > .85 or ex == 'sleep' else None; wide = 1.12 if ex == 'shock' else 1.
    heye(c, 156, -286, 30, 52, s, lid, look, shut, False, wide); heye(c, 58, -284, 47, 58, s, lid, look, shut, True, wide)
    bt = dict(worried=-16, sad=-18, angry=20, determined=14, shock=-6, smug=4).get(ex, 0); by = -22 if ex in ('shock', 'laugh', 'happy') else 0; bk = '#2c1e3c' if her else '#20304e'
    for x0, x1, w, d in ((16, 98, 19 if not her else 14, 1), (132, 180, 15 if not her else 11, -1)):
        ya, yb = -358 + by - bt * d * .5 * (1 if d > 0 else -1) * -1, -362 + by + bt * .5 * d; c.move_to(x0 - 6, ya + 8); c.curve_to(x0 + (x1 - x0) * .3, ya - 22, x0 + (x1 - x0) * .75, yb - 18, x1 + 4, yb + 2); c.curve_to(x0 + (x1 - x0) * .7, yb - 18 + w, x0 + (x1 - x0) * .3, ya - 22 + w * 1.3, x0 - 6, ya + 8); c.close_path(); c.set_source_rgb(*col(bk)); c.fill()
    nx, ny = 206, -250; flat(c, P(('M', nx - 21, ny - 6), ('C', nx - 14, ny - 21, nx + 16, ny - 21, nx + 21, ny - 5), ('C', nx + 18, ny + 10, nx + 8, ny + 19, nx, ny + 19), ('C', nx - 9, ny + 18, nx - 20, ny + 7, nx - 21, ny - 6), ('Z',)), '#1d1424', lw=5); flat(c, ellipse_path(nx - 2, ny - 9, 8, 4), '#8d7a98', ink=False)
    if o > .08:
        w = 1 if ex in ('laugh', 'shout') else .8 if ex != 'shock' else .55; xl = 178 - 92 * w
        mp = P(('M', xl, -196), ('C', xl + 30, -180, 168, -178, 204, -208), ('C', 208, -178 + j, 180, -150 + j * 1.25, 146, -146 + j * 1.2), ('C', xl + 28, -148 + j, xl + 4, -168 + j * .5, xl, -196), ('Z',)); mp(c); c.set_source_rgb(*col('#5c1230')); c.fill(); c.save(); mp(c); c.clip(); flat(c, ellipse_path(150, -140 + j, 44, 24, -.15), '#f07a94', ink=False); flat(c, P(('M', 184, -206), ('L', 204, -212), ('L', 192, -178), ('Z',)), '#fffdf8', lw=3)
        c.restore(); mp(c); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    elif ex in ('sad', 'worried', 'angry'): curve(c, (112, -166), (138, -186), (172, -186), (204, -178), lw=7.5)
    else:
        curve(c, (nx, ny + 18), (nx, ny + 34), (nx - 8, ny + 48), (nx - 20, ny + 52), lw=6); a = 20 if ex == 'smug' else 0; curve(c, (100, -204 - a), (116, -176), (156, -174), (186, -198), lw=7.5); curve(c, (92, -208 - a), (98, -200 - a), (104, -198 - a), (112, -200 - a), lw=6)
        if ex == 'smug' or not her: flat(c, P(('M', 158, -184), ('L', 174, -190), ('L', 169, -166), ('Z',)), '#fffdf8', lw=4)
    ear(c, -66, -436, -.30, 78, 214, dark(fur, .12) if not her else '#2b1f33', '#f0a8bc', tw); hair(c, s, hs, 'front')
R.head = head
_tail = R.tail
def tail(c, s, t):
    if not s.get('blush'): _tail(c, s, t)   # the hosts sit behind a desk
R.hair, R.outfit, R.neck, R.tail = hair, outfit, neck, tail
