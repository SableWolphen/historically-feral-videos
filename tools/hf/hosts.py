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
def wavy(c, h, part):
    if part == 'back':
        flow = [lock((-20, -440), (-250, -420), (-300, -150), (-372, 130), 160, 46, 0), lock((-40, -420), (-230, -330), (-250, -60), (-330, 310), 180, 50, 1.2), lock((-40, -380), (-190, -220), (-170, 60), (-210, 390), 180, 46, 2.4),
                lock((-20, -300), (-140, -120), (-120, 80), (-84, 330), 130, 36, 3.6), lock((60, -440), (240, -420), (232, -120), (300, 100), 130, 44, .6), lock((60, -400), (210, -300), (196, -60), (214, 270), 130, 40, 2.6)]
        mass(c, flow, dip(-260, 330, h, MAG), lite(h, .22))
        mass(c, [lock((-150, -240), (-230, -100), (-214, 60), (-290, 270), 44, 48, 1.2), lock((-120, -160), (-160, 0), (-140, 120), (-150, 340), 38, 44, 2.4), lock((196, -230), (226, -90), (210, 20), (250, 180), 36, 42, .6)], MAG, '#f7a8ff', 0)
    else:
        cap = [lock((40, -462), (-90, -520), (-190, -400), (-196, -210), 150, 12, 0, .4), lock((20, -470), (110, -520), (196, -430), (196, -270), 110, 10, 1, .4)]
        mass(c, cap, h, lite(h, .3))
        bang = [lock((10, -478), (-70, -470), (-150, -360), (-138, -150), 96, 14, 0, .3), lock((14, -476), (-30, -440), (-78, -390), (-92, -268), 84, 8, 1, .3), lock((20, -478), (20, -430), (-10, -390), (-38, -330), 74, 4, 0, .3),
                lock((26, -478), (70, -440), (96, -400), (92, -338), 70, 4, 1, .3), lock((30, -476), (120, -460), (164, -400), (184, -306), 78, 6, 2, .3)]
        mass(c, bang, h, lite(h, .3))
        mass(c, [lock((-30, -462), (-120, -400), (-164, -280), (-156, -60), 40, 18, 0, .3), lock((0, -468), (-50, -420), (-96, -350), (-108, -230), 26, 8, 1, .3), lock((56, -462), (126, -436), (164, -380), (180, -300), 30, 5, 2, .3)], MAG, '#f9b4ff', 5)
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
    if part == 'front' and s.get('blush'):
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
    _neck(c, s, kind)
    if kind == 'hoodie':
        for sg, x in ((-1, -6), (1, 26)):
            cel(c, P(('M', x, 126), ('C', x + sg * 40, 90, x + sg * 120, 30, x + sg * 140, -66), ('C', x + sg * 214, -50, x + sg * 224, 20, x + sg * 180, 70), ('C', x + sg * 130, 122, x + sg * 60, 150, x, 176), ('Z',)), k, light=(10, -12), lw=OUT)
            q = ((x + sg * 52, 132), (x + sg * 60, 190), (x + sg * 50, 230), (x + sg * 56, 282)); curve(c, *q, lw=17); curve(c, *q, lw=9, c='#f4ecff')
_tail = R.tail
def tail(c, s, t):
    if not s.get('blush'): _tail(c, s, t)   # the hosts sit behind a desk
R.hair, R.outfit, R.neck, R.tail = hair, outfit, neck, tail
