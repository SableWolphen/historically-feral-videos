"""Historically Feral: furry comic characters drawn with pycairo.

Characters are original: chunky soft bodies, big fluffy heads, thin dark
outlines, flat color with one hard-edged shadow tone.
Local units: origin at the neck base, head about 210 units wide,
character faces +x (right) unless flipped.
"""
import math, random
import cairo

INK = (0.110, 0.082, 0.094)

def hexc(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

def mix(c, d, t):
    return tuple(a + (b - a) * t for a, b in zip(c, d))

def shade_of(c, amt=0.22):
    # warm, slightly purple shadow like comic cel shading
    s = mix(c, (0.30, 0.18, 0.30), amt)
    return tuple(max(0, x * (1 - amt * 0.55)) for x in s)

def col(c):
    return hexc(c) if isinstance(c, str) else c

LW = 5.0
HEAD = 1.28

def cel(ctx, path, base, shade=None, light=(-14, -12), lw=None, ink=True):
    """Fill a shape with flat color plus one hard-edged shadow, then outline."""
    base = col(base)
    shade = col(shade) if shade is not None else shade_of(base)
    ctx.save()
    path(ctx); ctx.clip()
    ctx.set_source_rgb(*shade); ctx.paint()
    ctx.translate(*light); path(ctx)
    ctx.set_source_rgb(*base); ctx.fill()
    ctx.restore()
    if ink:
        path(ctx)
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw or LW)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()

def flat(ctx, path, c, ink=True, lw=None, alpha=1.0):
    path(ctx)
    ctx.set_source_rgba(*col(c), alpha)
    if ink:
        ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw or LW)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    else:
        ctx.fill()

def line(ctx, pts, lw=None, c=INK, close=False):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if close: ctx.close_path()
    ctx.set_source_rgb(*col(c)); ctx.set_line_width(lw or LW)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def curve(ctx, p0, c1, c2, p1, lw=None, c=INK):
    ctx.move_to(*p0); ctx.curve_to(*c1, *c2, *p1)
    ctx.set_source_rgb(*col(c)); ctx.set_line_width(lw or LW)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()

def ellipse_path(cx, cy, rx, ry, rot=0):
    def p(ctx):
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(rx, ry)
        ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    return p

def poly_path(pts, smooth=False):
    def p(ctx):
        if not smooth:
            ctx.move_to(*pts[0])
            for q in pts[1:]: ctx.line_to(*q)
            ctx.close_path(); return
        n = len(pts)
        mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
        ctx.move_to(*mids[-1])
        for i in range(n):
            x0, y0 = mids[i - 1]; x1, y1 = pts[i]; x2, y2 = mids[i]
            ctx.curve_to(x0 + (x1 - x0) * 0.66, y0 + (y1 - y0) * 0.66, x2 + (x1 - x2) * 0.66, y2 + (y1 - y2) * 0.66, x2, y2)
        ctx.close_path()
    return p

def blob(cx, cy, rx, ry, n=10, jag=0.0, seed=0, rot=0):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = rot + 2 * math.pi * i / n
        r = 1 + rnd.uniform(-jag, jag)
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    return poly_path(pts, smooth=True)

def fluff_path(pts_spine, depth, n, out=1):
    """Zigzag fur edge along a polyline, closed back along the spine."""
    def p(ctx):
        ctx.move_to(*pts_spine[0])
        segs = list(zip(pts_spine[:-1], pts_spine[1:]))
        for (x0, y0), (x1, y1) in segs:
            dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L * out, dx / L * out
            for k in range(n):
                t0 = k / n; t1 = (k + 0.5) / n; t2 = (k + 1) / n
                ctx.line_to(x0 + dx * t1 + nx * depth, y0 + dy * t1 + ny * depth)
                ctx.line_to(x0 + dx * t2, y0 + dy * t2)
        ctx.close_path()
    return p

# ---------------------------------------------------------------- species
SPECIES = {
    'baboon':  dict(ears='round', snout='long', fur='#9a8452', light='#e8b8a8', hair='#7a6438', nose='#4a2a34', cheek=True),
    'fox':     dict(ears='pointy', snout='long', fur='#e2702e', light='#fbe3c4', hair='#b8441c', nose='#1c1518', cheek=True),
    'wolf':    dict(ears='pointy', snout='long', fur='#8f98a8', light='#eef0f4', hair='#5d6577', cheek=True),
    'husky':   dict(ears='pointy', snout='long', fur='#6e7f9a', light='#f4f4f6', hair='#4a5670', cheek=True),
    'shiba':   dict(ears='pointy', snout='med', fur='#d98a3d', light='#fbead2', hair='#a85f22', cheek=True),
    'coyote':  dict(ears='pointy', snout='long', fur='#b9926a', light='#f1e2cc', hair='#7c5b3f', cheek=True),
    'jackal':  dict(ears='tall', snout='long', fur='#c9a16a', light='#f2e3c8', hair='#3e2f28', cheek=True),
    'dog':     dict(ears='floppy', snout='med', fur='#c58d55', light='#f6e6cf', hair='#8b5a2b', cheek=True),
    'retriever': dict(ears='floppy', snout='med', fur='#e0b26a', light='#fbefd8', hair='#c08a3e', cheek=True),
    'bulldog': dict(ears='small', snout='flat', fur='#d9b48c', light='#f8efe2', hair='#a07a52', cheek=True, jowls=True),
    'greyhound': dict(ears='floppy', snout='long', fur='#a7a2a8', light='#ecebee', hair='#76717a', cheek=False),
    'basset':  dict(ears='longfloppy', snout='med', fur='#b97a45', light='#f8ecdc', hair='#7a4b26', cheek=True),
    'poodle':  dict(ears='floppy', snout='med', fur='#f0ebe4', light='#ffffff', hair='#d8cfc4', cheek=True, curly=True),
    'terrier': dict(ears='pointy', snout='med', fur='#7a5a44', light='#e8d4c0', hair='#4f3a2b', cheek=True, brindle=True),
    'akita':   dict(ears='pointy', snout='med', fur='#efe1c8', light='#fffaf0', hair='#d6c2a0', cheek=True),
    'lab':     dict(ears='floppy', snout='med', fur='#2f2a2e', light='#5a5257', hair='#1f1b1e', cheek=True, eye='#8a5a2b'),
    'hyena':   dict(ears='round', snout='med', fur='#c9ad7a', light='#efe3c6', hair='#5b4632', cheek=True, spots=True),
    'cat':     dict(ears='cat', snout='short', fur='#9a8f9f', light='#f2ecf2', hair='#5c5466', cheek=True, whiskers=True),
    'lynx':    dict(ears='cat', snout='short', fur='#c8a27a', light='#f5e9da', hair='#8a6a4a', cheek=True, whiskers=True, tufts=True),
    'panther': dict(ears='cat', snout='short', fur='#2b2730', light='#4a4452', hair='#1b181f', cheek=True, whiskers=True, eye='#e8b923'),
    'lion':    dict(ears='round', snout='med', fur='#dba75c', light='#f7e4c0', hair='#a85d24', cheek=False, mane=True),
    'tiger':   dict(ears='round', snout='med', fur='#e8842e', light='#fbf1e4', hair='#3b2a22', cheek=True, stripes=True),
    'cheetah': dict(ears='round', snout='short', fur='#e8c070', light='#fbf3df', hair='#9a7438', cheek=True, spots=True),
    'jag':     dict(ears='cat', snout='short', fur='#cdbfa8', light='#f5efe5', hair='#8c7f6c', cheek=True, whiskers=True),
    'bear':    dict(ears='round', snout='med', fur='#8b5a3c', light='#e0b98e', hair='#5e3a24', cheek=True),
    'polarbear': dict(ears='round', snout='med', fur='#f1f0ea', light='#ffffff', hair='#d9d6cc', cheek=True),
    'panda':   dict(ears='round', snout='short', fur='#f4f1ea', light='#ffffff', hair='#2b2730', cheek=True, panda=True),
    'badger':  dict(ears='small', snout='med', fur='#6f6e76', light='#f2f0ec', hair='#3a383f', cheek=True, badger=True),
    'raccoon': dict(ears='cat', snout='med', fur='#8d8a92', light='#ecebef', hair='#4f4c55', cheek=True, mask=True),
    'tanuki':  dict(ears='round', snout='med', fur='#a8865e', light='#efe0c8', hair='#5a4430', cheek=True, mask=True),
    'ferret':  dict(ears='small', snout='med', fur='#d8c3a2', light='#fbf3e4', hair='#7b6248', cheek=True, mask=True),
    'weasel':  dict(ears='small', snout='med', fur='#a8693c', light='#f6e7d2', hair='#6e3f1e', cheek=True),
    'otter':   dict(ears='small', snout='short', fur='#7a5a44', light='#d9c2a8', hair='#523b2b', cheek=True, whiskers=True),
    'beaver':  dict(ears='small', snout='short', fur='#8b5a3c', light='#d9b38a', hair='#5c3a24', cheek=True, teeth=True, whiskers=True),
    'mouse':   dict(ears='biground', snout='short', fur='#b8aaa4', light='#f4ece8', hair='#7d706b', cheek=True, whiskers=True, nose='#e88a95'),
    'rat':     dict(ears='biground', snout='med', fur='#8e8a8c', light='#e6e2e2', hair='#5a5658', cheek=True, whiskers=True, nose='#e88a95'),
    'hamster': dict(ears='round', snout='short', fur='#e2a868', light='#fbf0dc', hair='#b67b3c', cheek=True, nose='#e88a95', puff=True),
    'squirrel':dict(ears='tufted', snout='short', fur='#c25a2a', light='#f6e2c8', hair='#8a3a18', cheek=True),
    'rabbit':  dict(ears='long', snout='short', fur='#c9b49c', light='#f6efe6', hair='#8a735c', cheek=True, nose='#e88a95'),
    'hare':    dict(ears='long', snout='short', fur='#b08e6a', light='#f1e5d4', hair='#7a5e42', cheek=True, nose='#2b2224'),
    'goat':    dict(ears='side', snout='long', fur='#e9e2d6', light='#ffffff', hair='#c9bfae', cheek=False, horns=True, beard=True),
    'sheep':   dict(ears='side', snout='med', fur='#f3ede2', light='#ffffff', hair='#ece4d4', cheek=False, wool=True, face='#4a3f3a'),
    'deer':    dict(ears='side', snout='long', fur='#b27a48', light='#f3e2c8', hair='#7a4e2a', cheek=False),
    'moose':   dict(ears='side', snout='long', fur='#6b4a33', light='#c9a983', hair='#3f2a1c', cheek=True, antlers=True),
    'boar':    dict(ears='pointy', snout='pig', fur='#6e5444', light='#b49a85', hair='#3e2e25', cheek=True, tusks=True),
    'seal':    dict(ears='none', snout='short', fur='#7f8a96', light='#c9d1d9', hair='#56606b', cheek=False, whiskers=True),
    'walrus':  dict(ears='none', snout='flat', fur='#a8775a', light='#d9b49a', hair='#6e4a36', cheek=False, tusks=True, whiskers=True),
    'tortoise':dict(ears='none', snout='short', fur='#8da15a', light='#c9d69a', hair='#5f6e38', cheek=False),
    'owl':     dict(ears='bird', snout='beak', fur='#9c7a58', light='#efe0c8', hair='#6a4e36', cheek=False, eye='#f2b632', owl=True),
    'crane':   dict(ears='bird', snout='longbeak', fur='#f4f2ee', light='#ffffff', hair='#c62828', cheek=False),
    'pheasant':dict(ears='bird', snout='beak', fur='#c9772e', light='#f2d08a', hair='#2c6e49', cheek=False),
    'elephant':dict(ears='elephant', snout='trunk', fur='#9aa0a8', light='#c9ced5', hair='#6f757d', cheek=False),
}

def spec(sp, **over):
    d = dict(SPECIES.get(sp, SPECIES['dog']))
    d['sp'] = sp
    d.setdefault('eye', '#3d8fd1')
    d.setdefault('nose', '#1c1518')
    d.update({k: v for k, v in over.items() if v is not None})
    return d

# ---------------------------------------------------------------- head
def draw_ears(ctx, s, part):
    e = s['ears']; fur = s['fur']; inner = '#f2b4b4' if e not in ('bird', 'none') else s['light']
    dark = s.get('earcolor', fur)
    def tri(cx, cy, w, h, lean, inner_on=True):
        pts = [(cx - w, cy + 30), (cx + lean, cy - h), (cx + w, cy + 25)]
        cel(ctx, poly_path([pts[0], ((pts[0][0] + pts[1][0]) / 2 - 6, (pts[0][1] + pts[1][1]) / 2), pts[1], ((pts[1][0] + pts[2][0]) / 2 + 8, (pts[1][1] + pts[2][1]) / 2), pts[2]], smooth=True), dark)
        if inner_on:
            ip = [(cx - w * 0.55, cy + 18), (cx + lean * 0.8, cy - h * 0.72), (cx + w * 0.5, cy + 16)]
            flat(ctx, poly_path(ip, smooth=True), inner, ink=False)
            if s.get('tufts'):
                line(ctx, [(cx + lean, cy - h), (cx + lean - 6, cy - h - 34)], lw=6)
    if e in ('pointy', 'tall', 'cat', 'tufted'):
        h = {'pointy': 120, 'tall': 150, 'cat': 85, 'tufted': 95}[e]
        w = {'pointy': 38, 'tall': 34, 'cat': 40, 'tufted': 30}[e]
        if part == 'back': tri(-58, -215, w, h, -18)
        else: tri(38, -228, w * 0.9, h * 0.95, 10)
        if e == 'tufted' and part == 'front':
            flat(ctx, poly_path([(48, -330), (40, -360), (58, -335), (66, -362), (66, -330)]), s['hair'])
    elif e in ('round', 'biground', 'small'):
        r = {'round': 36, 'biground': 58, 'small': 22}[e]
        if part == 'back': cx, cy = -70, -228
        else: cx, cy = 30, -245
        if e == 'biground': cy -= 12
        cel(ctx, ellipse_path(cx, cy, r, r * 0.95), fur)
        flat(ctx, ellipse_path(cx + 3, cy + 4, r * 0.58, r * 0.55), inner, ink=False)
    elif e == 'long':
        if part == 'back':
            cel(ctx, ellipse_path(-50, -330, 30, 100, -0.25), fur)
            flat(ctx, ellipse_path(-48, -320, 15, 74, -0.25), inner, ink=False)
        else:
            cel(ctx, ellipse_path(20, -345, 32, 105, 0.12), fur)
            flat(ctx, ellipse_path(20, -335, 16, 78, 0.12), inner, ink=False)
    elif e in ('floppy', 'longfloppy'):
        L = 120 if e == 'floppy' else 175
        if part == 'back':
            cel(ctx, poly_path([(-80, -215), (-118, -150), (-120, -215 + L), (-80, -215 + L * 0.85), (-62, -160)], smooth=True), s.get('earcolor', s['hair']))
        else:
            cel(ctx, poly_path([(10, -238), (70, -225), (92, -235 + L * 0.85), (62, -232 + L), (30, -170)], smooth=True), s.get('earcolor', s['hair']))
    elif e == 'side':
        if part == 'back':
            cel(ctx, ellipse_path(-108, -190, 60, 22, 0.35), fur)
            flat(ctx, ellipse_path(-108, -190, 40, 11, 0.35), inner, ink=False)
        else:
            cel(ctx, ellipse_path(86, -212, 52, 20, -0.45), fur)
        if s.get('horns') and part == 'back':
            for hx, ph in ((-40, 0), (25, 1)):
                pts = [(hx - 16, -238), (hx - 26, -290), (hx - 60, -330), (hx - 40, -300), (hx + 14, -240)]
                cel(ctx, poly_path(pts, smooth=True), '#d9c9a8')
        if s.get('antlers') and part == 'back':
            for sx in (-1, 1):
                bx = -15 + sx * 55
                pts = [(bx, -245), (bx + sx * 40, -300), (bx + sx * 110, -310), (bx + sx * 130, -370), (bx + sx * 95, -335), (bx + sx * 80, -385), (bx + sx * 55, -330), (bx + sx * 30, -360), (bx + sx * 22, -300), (bx - sx * 10, -250)]
                cel(ctx, poly_path(pts, smooth=False), '#d8c39a')
    elif e == 'elephant':
        if part == 'back':
            cel(ctx, blob(-120, -150, 95, 120, 9, 0.1, 3), fur)
            flat(ctx, blob(-118, -150, 65, 88, 9, 0.1, 3), '#d8a8a8', ink=False)

def draw_eye(ctx, x, y, r, s, expr, far=False, blink=False):
    sx = 0.82 if far else 1.0
    if blink or expr in ('sleep',):
        curve(ctx, (x - r * sx, y), (x - r * 0.4, y + r * 0.5), (x + r * 0.4, y + r * 0.5), (x + r * sx, y), lw=6)
        return
    if expr in ('laugh', 'happy'):
        curve(ctx, (x - r * sx, y + 6), (x - r * 0.4, y - r * 0.6), (x + r * 0.4, y - r * 0.6), (x + r * sx, y + 6), lw=7)
        return
    ry = r * 1.12
    if expr == 'shock': ry = r * 1.25
    flat(ctx, ellipse_path(x, y, r * sx, ry), '#ffffff', lw=4.5)
    ir = r * (0.42 if expr == 'shock' else 0.66)
    eyec = s['eye']
    ox = r * 0.18 * s.get('_look', 1)
    ctx.save(); ellipse_path(x, y, r * sx, ry)(ctx); ctx.clip()
    flat(ctx, ellipse_path(x + ox, y + 4, ir * sx, ir * 1.1), eyec, ink=False)
    flat(ctx, ellipse_path(x + ox, y + 4 + ir * 0.35, ir * sx * 0.9, ir * 0.55), mix(hexc(eyec), (0, 0, 0), 0.25), ink=False, alpha=0.55)
    flat(ctx, ellipse_path(x + ox, y + 4, ir * 0.48 * sx, ir * 0.55), INK, ink=False)
    flat(ctx, ellipse_path(x + ox - ir * 0.35, y - ir * 0.35, ir * 0.3, ir * 0.3), '#ffffff', ink=False)
    flat(ctx, ellipse_path(x + ox + ir * 0.3, y + ir * 0.4, ir * 0.13, ir * 0.13), '#ffffff', ink=False)
    # eyelids
    lid = {'smug': 0.55, 'tired': 0.5, 'sad': 0.25, 'angry': 0.3}.get(expr, 0)
    if lid:
        ctx.rectangle(x - r * 2, y - ry - 2, r * 4, ry * 2 * lid)
        ctx.set_source_rgb(*hexc(s['fur'])); ctx.fill()
        line(ctx, [(x - r * sx, y - ry + ry * 2 * lid), (x + r * sx, y - ry + ry * 2 * lid)], lw=5)
    ctx.restore()
    ellipse_path(x, y, r * sx, ry)(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # lashes for 'lashes' characters
    if s.get('lashes'):
        line(ctx, [(x + r * sx * 0.7, y - ry * 0.7), (x + r * sx * 1.2, y - ry * 1.05)], lw=4)
        line(ctx, [(x + r * sx * 0.95, y - ry * 0.3), (x + r * sx * 1.4, y - ry * 0.5)], lw=4)

def draw_brows(ctx, s, expr, ex1, ex2, ey):
    c = s.get('browc', s['hair'])
    def brow(x, flip_tilt):
        t = {'angry': 0.45, 'determined': 0.3, 'sad': -0.4, 'worried': -0.45, 'shock': -0.15, 'smug': 0.15}.get(expr, 0) * flip_tilt
        dy = {'shock': -14, 'worried': -6, 'sad': -4}.get(expr, 0)
        L = 22
        x0, y0 = x - L, ey - 40 + dy - t * L * 0.6
        x1, y1 = x + L, ey - 40 + dy + t * L * 0.6
        line(ctx, [(x0, y0), (x1, y1)], lw=11, c=INK)
        line(ctx, [(x0 + 3, y0), (x1 - 3, y1)], lw=6, c=c)
    brow(ex1, 1); brow(ex2, -1)

def draw_mouth(ctx, s, expr, mx, my, talk=0.0):
    snout = s['snout']
    if snout in ('beak', 'longbeak', 'trunk'):
        return
    open_amt = {'grin': 0.75, 'laugh': 1.0, 'shock': 0.9, 'shout': 1.0, 'happy': 0.55, 'worried': 0.25, 'gag': 0.5}.get(expr, 0) + talk * 0.5
    if open_amt > 0.05:
        w = 62; h = 18 + 52 * open_amt
        if expr in ('shock', 'gag'):
            pth = ellipse_path(mx - 10, my + h * 0.4, 22, h * 0.55)
        else:
            def pth(ctx, w=w, h=h):
                ctx.move_to(mx - w, my - 8)
                ctx.curve_to(mx - w * 0.6, my + 4, mx + w * 0.4, my + 2, mx + 30, my - 6)
                ctx.curve_to(mx + 20, my + h * 0.9, mx - w * 0.5, my + h, mx - w, my - 8)
                ctx.close_path()
        ctx.save(); pth(ctx); ctx.clip()
        ctx.set_source_rgb(*hexc('#7a2430')); ctx.paint()
        flat(ctx, ellipse_path(mx - 16, my + h * 0.85, 30, 18), '#e8768a', ink=False)
        if expr in ('grin', 'laugh', 'happy'):
            flat(ctx, poly_path([(mx - w * 0.55, my - 6), (mx - w * 0.45, my + 16), (mx - w * 0.35, my - 4)]), '#ffffff', ink=False)
        ctx.restore()
        pth(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    else:
        if expr in ('sad', 'angry', 'tired', 'worried'):
            curve(ctx, (mx - 52, my + 6), (mx - 30, my - 8), (mx, my - 8), (mx + 18, my + 2), lw=5)
        elif expr in ('smug',):
            curve(ctx, (mx - 55, my - 14), (mx - 30, my + 8), (mx, my + 6), (mx + 22, my - 4), lw=5)
            line(ctx, [(mx - 55, my - 14), (mx - 63, my - 22)], lw=5)
        else:
            curve(ctx, (mx - 58, my - 10), (mx - 32, my + 14), (mx - 4, my + 10), (mx + 22, my - 4), lw=5)
    if s.get('teeth'):
        flat(ctx, poly_path([(mx + 8, my - 2), (mx + 30, my - 2), (mx + 28, my + 24), (mx + 10, my + 24)]), '#fffaf0', lw=3.5)
        line(ctx, [(mx + 19, my - 2), (mx + 19, my + 24)], lw=3)

def draw_head(ctx, s, expr='neutral', blink=False, talk=0.0):
    fur, light, hair = s['fur'], s['light'], s['hair']
    snout = s['snout']
    # mane / big back fluff
    if s.get('mane'):
        cel(ctx, fluff_path([(-170, -120), (-150, -260), (-60, -330), (60, -320), (140, -240), (150, -110), (60, -40), (-90, -40), (-170, -120)], 26, 2), hair)
    if s.get('wool'):
        cel(ctx, blob(-10, -200, 125, 115, 14, 0.12, 7), s['fur'])
    draw_ears(ctx, s, 'back')
    # skull
    skull_c = s.get('face', fur)
    skull = ellipse_path(-8, -165, 108, 102)
    cel(ctx, skull, skull_c)
    # markings on skull
    ctx.save(); skull(ctx); ctx.clip()
    if s.get('stripes'):
        for i, x in enumerate((-90, -55, -20)):
            flat(ctx, poly_path([(x, -268), (x + 12, -268), (x + 4, -225)]), hair, ink=False)
        for y in (-170, -140):
            flat(ctx, poly_path([(-118, y), (-118, y + 12), (-80, y + 6)]), hair, ink=False)
    if s.get('spots'):
        rnd = random.Random(5)
        for _ in range(9):
            flat(ctx, ellipse_path(rnd.uniform(-100, 40), rnd.uniform(-250, -120), 8, 7), hair, ink=False)
    if s.get('badger'):
        flat(ctx, poly_path([(-10, -270), (25, -270), (60, -120), (25, -110)]), light, ink=False)
        flat(ctx, poly_path([(-110, -230), (-60, -260), (-20, -110), (-70, -100)]), light, ink=False, alpha=0.0)
    if s.get('panda'):
        flat(ctx, ellipse_path(-15, -158, 34, 26, -0.4), hair, ink=False)
        flat(ctx, ellipse_path(58, -160, 26, 22, 0.3), hair, ink=False)
    if s.get('mask'):
        flat(ctx, poly_path([(-80, -150), (-40, -185), (20, -175), (80, -185), (95, -145), (40, -140), (-20, -125)], smooth=True), s.get('maskc', hair), ink=False)
    ctx.restore()
    # cheek fluff
    if s.get('cheek', True):
        cel(ctx, fluff_path([(-60, -110), (-120, -130), (-128, -85), (-60, -62)], 22, 1, out=-1), s.get('cheekc', light))
        cel(ctx, poly_path([(-118, -118), (-138, -95), (-112, -100), (-125, -70), (-95, -80), (-90, -55), (-62, -70), (-40, -60), (-30, -100)], smooth=False), s.get('cheekc', light))
    if s.get('puff'):
        cel(ctx, ellipse_path(-75, -105, 55, 42), light)
    draw_ears(ctx, s, 'front')
    # snout
    ex1, ex2, ey = -20, 50, -172
    if snout in ('long', 'med', 'short', 'flat', 'pig'):
        L = {'long': 175, 'med': 150, 'short': 122, 'flat': 112, 'pig': 135}[snout]
        top = {'long': -150, 'med': -148, 'short': -146, 'flat': -150, 'pig': -150}[snout]
        bot = {'long': -92, 'med': -88, 'short': -86, 'flat': -76, 'pig': -86}[snout]
        sn = poly_path([(18, top - 20), (L * 0.6, top), (L, top + 10), (L + 8, (top + bot) / 2 + 4), (L - 8, bot), (L * 0.5, bot + 6), (10, bot + 10), (-10, (top + bot) / 2)], smooth=True)
        cel(ctx, sn, s.get('snoutc', light))
        # top of snout in fur color for canids/longer snouts
        if snout in ('long', 'med') and not s.get('lightsnout'):
            ctx.save(); sn(ctx); ctx.clip()
            flat(ctx, poly_path([(0, top - 40), (L + 30, top - 10), (L + 30, top + 18), (L * 0.55, top + 22), (30, top + 26), (-20, top)], smooth=True), skull_c, ink=False)
            ctx.restore(); sn(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(LW); ctx.stroke()
        # nose
        nx, ny = L - 4, top + 12
        if snout == 'pig':
            cel(ctx, ellipse_path(L + 4, (top + bot) / 2, 22, 30), '#d99a8a')
            flat(ctx, ellipse_path(L + 8, (top + bot) / 2 - 10, 5, 8), INK, ink=False)
            flat(ctx, ellipse_path(L + 8, (top + bot) / 2 + 10, 5, 8), INK, ink=False)
        else:
            nw = {'long': 30, 'med': 32, 'short': 24, 'flat': 34}[snout]
            cel(ctx, poly_path([(nx - nw, ny - 12), (nx + 14, ny - 14), (nx + 14, ny + 10), (nx - 6, ny + 20), (nx - nw, ny + 6)], smooth=True), s['nose'], light=(-6, -6))
            flat(ctx, ellipse_path(nx - 6, ny - 6, 8, 4), '#ffffff', ink=False, alpha=0.7)
        mx, my = L * 0.55, bot - 8
        if s.get('jowls'):
            cel(ctx, blob(L * 0.55, bot + 6, 52, 26, 8, 0.05, 2), s.get('snoutc', light))
        draw_mouth(ctx, s, expr, mx, my, talk)
        if s.get('whiskers'):
            for k, dy in enumerate((-6, 8, 22)):
                line(ctx, [(L * 0.62, top + 30 + dy * 0.5), (L * 1.25, top + 10 + dy)], lw=2.5)
        if s.get('tusks'):
            flat(ctx, poly_path([(L * 0.55, bot - 4), (L * 0.62, bot + 36), (L * 0.7, bot - 2)]), '#fffaf0', lw=3.5)
        if s.get('beard'):
            cel(ctx, poly_path([(L * 0.3, bot + 4), (L * 0.55, bot + 6), (L * 0.42, bot + 70)], smooth=True), s.get('beardc', s['hair']))
    elif snout in ('beak', 'longbeak'):
        L = 90 if snout == 'beak' else 160
        cel(ctx, poly_path([(40, -175), (40 + L, -135 if snout == 'beak' else -150), (40, -118)], smooth=False), s.get('beakc', '#f2b632'))
        line(ctx, [(46, -146), (40 + L * 0.8, -144)], lw=3)
        if s.get('owl'):
            flat(ctx, ellipse_path(-20, -175, 46, 46), light, ink=True, lw=3)
            flat(ctx, ellipse_path(60, -178, 40, 42), light, ink=True, lw=3)
            ex1, ex2 = -20, 60
    elif snout == 'trunk':
        cel(ctx, poly_path([(20, -170), (120, -150), (165, -80), (180, -10), (150, -5), (130, -70), (80, -110), (20, -110)], smooth=True), fur)
        for y in (-120, -100, -80):
            line(ctx, [(95 + (y + 120) * 0.4, y), (120 + (y + 120) * 0.5, y - 8)], lw=3)
    # eyes
    look = s.get('_look', 1)
    er = 30 if snout not in ('beak',) else 30
    draw_eye(ctx, ex1, ey, er, s, expr, far=False, blink=blink)
    draw_eye(ctx, ex2, ey - 3, er * 0.9, s, expr, far=True, blink=blink)
    draw_brows(ctx, s, expr, ex1, ex2 - 4, ey)
    # blush
    if expr in ('happy', 'laugh', 'grin', 'shy'):
        flat(ctx, ellipse_path(-60, -118, 22, 10), '#f08f8f', ink=False, alpha=0.45)
    # hair tuft
    hs = s.get('hairstyle', 'tuft')
    if hs == 'tuft':
        cel(ctx, poly_path([(-95, -235), (-110, -270), (-70, -258), (-60, -300), (-25, -265), (0, -305), (20, -262), (55, -285), (45, -235), (60, -215), (20, -232), (0, -200), (-20, -238), (-48, -205), (-60, -240)]), hair)
    elif hs == 'messy':
        cel(ctx, poly_path([(-118, -205), (-140, -245), (-100, -250), (-108, -295), (-60, -275), (-40, -320), (-5, -280), (30, -318), (40, -272), (85, -290), (70, -240), (95, -225), (55, -215), (40, -190), (15, -222), (-10, -185), (-30, -225), (-62, -195), (-75, -228)]), hair)
    elif hs == 'long':
        cel(ctx, poly_path([(-120, -180), (-125, -250), (-80, -295), (0, -305), (60, -270), (70, -220), (30, -240), (-10, -215), (-50, -245), (-95, -170), (-130, -60), (-150, -40), (-140, -120)], smooth=True), hair)
    elif hs == 'bun':
        cel(ctx, ellipse_path(-60, -285, 42, 38), hair)
        cel(ctx, poly_path([(-120, -190), (-110, -260), (-40, -290), (40, -275), (60, -230), (10, -240), (-40, -225), (-85, -200)], smooth=True), hair)
    elif hs == 'slick':
        cel(ctx, poly_path([(-118, -190), (-105, -255), (-40, -290), (40, -280), (75, -245), (20, -250), (-30, -240), (-80, -215)], smooth=True), hair)
    elif hs == 'curly':
        for i, (cx, cy) in enumerate([(-100, -230), (-70, -265), (-30, -285), (15, -282), (50, -260), (-115, -190)]):
            cel(ctx, ellipse_path(cx, cy, 30, 28), hair)
    if s.get('scar'):
        line(ctx, [(-40, -215), (-5, -140)], lw=4, c='#a0505a')

# ---------------------------------------------------------------- outfits & hats
def draw_hat(ctx, s, hat, hc):
    if not hat: return
    c = hc or '#2a2638'
    if hat == 'tophat':
        cel(ctx, poly_path([(-90, -258), (-80, -400), (55, -405), (60, -262)]), c)
        flat(ctx, poly_path([(-88, -290), (58, -294), (58, -270), (-88, -268)]), '#8b2a2a', lw=4)
        cel(ctx, ellipse_path(-15, -258, 120, 22, -0.03), c)
    elif hat == 'bicorne':
        cel(ctx, poly_path([(-170, -230), (-100, -330), (0, -360), (100, -330), (170, -235), (60, -270), (-60, -270)], smooth=True), c)
        flat(ctx, ellipse_path(40, -300, 16, 16), '#c62828', lw=3)
    elif hat == 'tricorn':
        cel(ctx, poly_path([(-150, -235), (-110, -320), (0, -335), (110, -315), (140, -240), (0, -262)], smooth=True), c)
    elif hat == 'crown':
        cel(ctx, poly_path([(-80, -255), (-90, -335), (-55, -300), (-25, -350), (5, -300), (35, -350), (60, -300), (80, -340), (70, -258)]), '#f1b53a')
        for x in (-55, 5, 55): flat(ctx, ellipse_path(x, -275, 9, 9), '#c62828', lw=3)
    elif hat == 'laurel':
        for i in range(9):
            a = math.pi * (0.95 + i * 0.12)
            x, y = -10 + math.cos(a) * 112, -170 + math.sin(a) * 105
            cel(ctx, ellipse_path(x, y, 20, 10, a + 1.2), '#e0b23c')
    elif hat in ('helmet', 'brodie'):
        cel(ctx, poly_path([(-150, -215), (-100, -300), (0, -320), (100, -300), (150, -215)], smooth=True), c or '#6b7a4f')
        cel(ctx, ellipse_path(0, -215, 160, 22), c or '#6b7a4f')
    elif hat == 'roman':
        cel(ctx, poly_path([(-120, -190), (-115, -290), (-20, -320), (80, -290), (90, -200), (40, -230), (-60, -225)], smooth=True), '#c9a14a')
        cel(ctx, poly_path([(-60, -315), (-20, -400), (40, -390), (60, -310)], smooth=True), '#c62828')
    elif hat == 'cap':
        cel(ctx, poly_path([(-110, -235), (-95, -310), (0, -325), (80, -300), (95, -240)], smooth=True), c)
        cel(ctx, poly_path([(60, -245), (170, -230), (165, -215), (60, -225)], smooth=True), '#1c1518')
    elif hat == 'police':
        cel(ctx, poly_path([(-95, -240), (-100, -330), (-20, -370), (60, -330), (75, -240)], smooth=True), c or '#1f2a44')
        flat(ctx, ellipse_path(-15, -320, 12, 14), '#f1b53a', lw=3)
    elif hat == 'furhat':
        cel(ctx, blob(-15, -280, 115, 70, 12, 0.08, 4), c or '#5a4030')
    elif hat == 'bandana':
        cel(ctx, poly_path([(-120, -215), (-100, -290), (0, -310), (90, -280), (95, -235), (0, -255)], smooth=True), c or '#c62828')
        for x, y in ((-60, -270), (-20, -285), (30, -275), (60, -255)):
            flat(ctx, ellipse_path(x, y, 8, 8), '#ffffff', ink=False)
        cel(ctx, poly_path([(-120, -225), (-185, -210), (-160, -175), (-120, -200)]), c or '#c62828')
    elif hat == 'fieldhat':
        cel(ctx, ellipse_path(-10, -248, 170, 30), c or '#a88b5c')
        cel(ctx, poly_path([(-90, -250), (-80, -320), (40, -330), (70, -250)], smooth=True), c or '#a88b5c')
        flat(ctx, poly_path([(-88, -268), (68, -268), (68, -252), (-88, -252)]), '#5a4030', lw=3)
    elif hat == 'captain':
        cel(ctx, poly_path([(-100, -245), (-110, -320), (0, -345), (90, -320), (80, -245)], smooth=True), c or '#1f2a44')
        cel(ctx, poly_path([(50, -250), (150, -240), (140, -222), (50, -232)], smooth=True), '#1c1518')
        flat(ctx, ellipse_path(-15, -300, 14, 12), '#f1b53a', lw=3)
    elif hat == 'bonnet':
        cel(ctx, poly_path([(-140, -150), (-140, -270), (-40, -320), (60, -290), (80, -230), (20, -255), (-80, -220), (-100, -140)], smooth=True), c or '#f2d7e0')
    elif hat == 'wig':
        for (cx, cy) in [(-120, -120), (-125, -170), (-110, -220), (-80, -260), (-35, -280), (15, -275), (55, -255), (-130, -70)]:
            cel(ctx, ellipse_path(cx, cy, 34, 30), hc or '#f4f1ea')
    elif hat == 'goggles':
        cel(ctx, poly_path([(-120, -245), (-80, -310), (20, -320), (80, -290), (90, -240)], smooth=True), c or '#5a3a24')
        for x in (-30, 30):
            flat(ctx, ellipse_path(x, -262, 26, 22), '#8bc8e4', lw=6)
    elif hat == 'turban':
        cel(ctx, blob(-15, -265, 120, 70, 10, 0.06, 9), c or '#f4e6c8')
        line(ctx, [(-110, -260), (60, -300)], lw=3); line(ctx, [(-100, -235), (80, -270)], lw=3)
    elif hat == 'hood':
        cel(ctx, poly_path([(-150, -60), (-160, -230), (-60, -330), (60, -320), (120, -230), (80, -250), (-40, -270), (-110, -200), (-120, -60)], smooth=True), c or '#5a4a6a')
    elif hat == 'chef':
        cel(ctx, blob(-15, -310, 95, 70, 9, 0.1, 2), '#ffffff')
    elif hat == 'santa':
        cel(ctx, poly_path([(-104, -248), (-100, -330), (-30, -408), (70, -400), (142, -330), (150, -262), (112, -276), (84, -322), (74, -250)], smooth=True), '#d0303a')
        cel(ctx, poly_path([(-128, -232), (-126, -276), (-14, -292), (92, -272), (96, -230), (-14, -250)], smooth=True), '#fffaf2')
        cel(ctx, ellipse_path(146, -250, 27, 27), '#fffaf2')
    elif hat == 'shako':
        cel(ctx, poly_path([(-92, -246), (-104, -392), (74, -396), (66, -250)]), c or '#23232e')
        cel(ctx, poly_path([(20, -252), (140, -238), (132, -220), (20, -232)], smooth=True), '#15131a')
        flat(ctx, ellipse_path(-10, -326, 20, 22), '#f1b53a', lw=4); flat(ctx, ellipse_path(-14, -424, 17, 34), '#d0303a', lw=5)
    elif hat == 'puritan':
        cel(ctx, poly_path([(-78, -262), (-54, -420), (40, -424), (60, -266)]), c or '#2a2630')
        flat(ctx, poly_path([(-78, -262), (-72, -304), (56, -308), (60, -266)]), '#e8dcc8', lw=4); flat(ctx, poly_path([(-30, -312), (14, -314), (16, -262), (-28, -260)]), '#f1b53a', lw=5)
        cel(ctx, ellipse_path(-10, -258, 158, 26, -0.03), c or '#2a2630')
    elif hat == 'spacecap':
        cel(ctx, poly_path([(-134, -150), (-142, -270), (-60, -342), (50, -340), (112, -272), (104, -236), (10, -262), (-80, -236), (-104, -150)], smooth=True), '#f4f4f6')
        line(ctx, [(-8, -344), (-14, -262)], lw=7, c='#3a5a8a')
    elif hat == 'hardhat':
        cel(ctx, poly_path([(-130, -225), (-100, -310), (0, -330), (100, -305), (130, -225)], smooth=True), c or '#f1b53a')
        cel(ctx, ellipse_path(0, -225, 150, 18), c or '#f1b53a')
    elif hat == 'mortar':
        cel(ctx, poly_path([(-140, -300), (0, -345), (140, -300), (0, -265)]), c or '#1c1518')
    elif hat == 'viking':
        cel(ctx, poly_path([(-120, -200), (-110, -290), (0, -320), (100, -290), (100, -200)], smooth=True), '#9aa0a8')
        for sx in (-1, 1):
            cel(ctx, poly_path([(sx * 100 - 10, -250), (sx * 170, -300), (sx * 160, -360), (sx * 120, -280)], smooth=True), '#f4ead6')
    elif hat == 'monk':
        pass

def draw_glasses(ctx, kind='round'):
    for x, r in ((-20, 38), (50, 32)):
        ellipse_path(x, -172, r, r * 0.9)(ctx)
        ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    line(ctx, [(18, -175), (18 + 0, -175)], lw=5)
    line(ctx, [(-58, -175), (-110, -185)], lw=5)

def torso_path(w=150, top=-55, bot=520, chunk=1.0):
    def p(ctx):
        ctx.move_to(-w * 0.55, top)
        ctx.curve_to(-w * 0.95 * chunk, top + 2, -w * 1.08 * chunk, top + 40, -w * 1.06 * chunk, top + 140)
        ctx.curve_to(-w * 1.04 * chunk, top + 260, -w * 1.12 * chunk, top + 380, -w * 1.08 * chunk, bot)
        ctx.line_to(w * 1.08 * chunk, bot)
        ctx.curve_to(w * 1.12 * chunk, top + 380, w * 1.04 * chunk, top + 260, w * 1.06 * chunk, top + 140)
        ctx.curve_to(w * 1.08 * chunk, top + 40, w * 0.95 * chunk, top + 2, w * 0.55, top)
        ctx.close_path()
    return p

def draw_outfit(ctx, s, kind, c, c2, chunk):
    w = 150
    tp = torso_path(w, chunk=chunk)
    c = c or '#3b4a6b'; c2 = c2 or '#c62828'
    if kind == 'none':
        cel(ctx, tp, s['fur']); return
    base = {'toga': '#f2ece0', 'armor': '#b8873a'}.get(kind, c)
    cel(ctx, tp, base)
    ctx.save(); tp(ctx); ctx.clip()
    if kind == 'toga':
        flat(ctx, poly_path([(-w * 1.3, -10), (-w * 0.9, -60), (w * 1.3, 380), (w * 1.3, 470)]), c2, lw=4)
        for i in range(4):
            line(ctx, [(-60 + i * 40, 60), (-40 + i * 40, 520)], lw=2.5, c='#c9bfae')
    elif kind == 'robe':
        flat(ctx, poly_path([(-30, -60), (30, -60), (15, 520), (-15, 520)]), c2, lw=4)
        flat(ctx, poly_path([(-w * 1.3, 300), (w * 1.3, 300), (w * 1.3, 335), (-w * 1.3, 335)]), '#f1b53a', lw=4)
    elif kind in ('coat', 'suit', 'uniform', 'jacket', 'military'):
        # shirt V and lapels
        shirt = '#f4f1ea' if kind != 'military' else c
        flat(ctx, poly_path([(-48, -60), (48, -60), (0, 140)]), shirt, lw=4)
        if kind in ('coat', 'suit'):
            flat(ctx, poly_path([(-12, -10), (12, -10), (18, 110), (0, 140), (-18, 110)]), c2, lw=3.5)
            flat(ctx, poly_path([(-70, -55), (-48, -60), (0, 140), (-30, 160), (-95, 40)]), mix(hexc(c), (0, 0, 0), 0.18), lw=4)
            flat(ctx, poly_path([(70, -55), (48, -60), (0, 140), (30, 160), (95, 40)]), mix(hexc(c), (0, 0, 0), 0.18), lw=4)
        if kind in ('uniform', 'military', 'jacket'):
            line(ctx, [(0, 140), (0, 520)], lw=4)
            for y in (180, 250, 320, 390):
                flat(ctx, ellipse_path(-22, y, 9, 9), '#f1b53a', lw=3)
            if kind != 'jacket':
                flat(ctx, poly_path([(-w * 1.3, 380), (w * 1.3, 380), (w * 1.3, 410), (-w * 1.3, 410)]), c2, lw=4)
                flat(ctx, poly_path([(-w * 1.2, -40), (-w * 0.75, -50), (-w * 0.75, -10), (-w * 1.2, 0)]), '#f1b53a', lw=3)
        if kind == 'suit':
            pass
    elif kind == 'dress':
        flat(ctx, poly_path([(-w * 0.62, -55), (0, 40), (w * 0.62, -55), (w * 0.62, -80), (-w * 0.62, -80)]), s['light'], lw=4)
        flat(ctx, poly_path([(-w * 1.3, 280), (w * 1.3, 280), (w * 1.3, 310), (-w * 1.3, 310)]), c2, lw=4)
    elif kind == 'tunic':
        flat(ctx, poly_path([(-40, -58), (40, -58), (0, 60)]), s['light'], lw=4)
        line(ctx, [(-25, 0), (25, 20)], lw=3); line(ctx, [(-20, 30), (20, 45)], lw=3)
        flat(ctx, poly_path([(-w * 1.3, 330), (w * 1.3, 330), (w * 1.3, 365), (-w * 1.3, 365)]), c2 or '#6b4a2b', lw=4)
    elif kind == 'sweater':
        for y in range(40, 520, 55):
            line(ctx, [(-w * 1.2, y), (w * 1.2, y)], lw=2.5, c=mix(hexc(c), (0, 0, 0), 0.2))
        flat(ctx, poly_path([(-w * 0.75, -62), (w * 0.75, -62), (w * 0.6, 0), (-w * 0.6, 0)], smooth=True), c, lw=4)
    elif kind == 'armor':
        for y in (60, 150, 240, 330):
            line(ctx, [(-w * 1.2, y), (w * 1.2, y + 10)], lw=4)
        flat(ctx, ellipse_path(0, 40, 40, 40), '#d9a94a', lw=4)
        flat(ctx, poly_path([(-w * 1.2, -40), (-w * 0.7, -60), (-w * 0.6, 40), (-w * 1.2, 60)]), c2, lw=4)
    elif kind == 'apron':
        flat(ctx, poly_path([(-90, 40), (90, 40), (110, 520), (-110, 520)]), '#f4f1ea', lw=4)
        line(ctx, [(-90, 40), (-60, -50)], lw=4); line(ctx, [(90, 40), (60, -50)], lw=4)
    elif kind == 'smock':
        flat(ctx, poly_path([(-40, -58), (40, -58), (30, 40), (-30, 40)]), s['light'], lw=4)
        for x in (-60, 60):
            flat(ctx, poly_path([(x - 30, 200), (x + 30, 200), (x + 30, 260), (x - 30, 260)]), mix(hexc(c), (1, 1, 1), 0.2), lw=3)
    elif kind == 'parka':
        flat(ctx, poly_path([(-w * 1.3, -70), (w * 1.3, -70), (w * 1.2, 30), (-w * 1.2, 30)], smooth=True), '#f4efe6', lw=4)
        line(ctx, [(0, 30), (0, 520)], lw=4)
    elif kind == 'buckskin':
        flat(ctx, poly_path([(-40, -58), (40, -58), (0, 80)]), s['light'], lw=4)
        for x in range(-140, 160, 22):
            line(ctx, [(x, 110), (x + 4, 140)], lw=3)
        line(ctx, [(-w * 1.2, 110), (w * 1.2, 110)], lw=3)
    elif kind == 'kimono':
        flat(ctx, poly_path([(-50, -58), (0, 120), (50, -58), (65, -58), (0, 150), (-65, -58)]), c2, lw=4)
        flat(ctx, poly_path([(-w * 1.3, 250), (w * 1.3, 250), (w * 1.3, 320), (-w * 1.3, 320)]), c2, lw=4)
    elif kind == 'stripes':
        for y in range(-40, 520, 50):
            flat(ctx, poly_path([(-w * 1.3, y), (w * 1.3, y), (w * 1.3, y + 22), (-w * 1.3, y + 22)]), c2, ink=False)
    elif kind == 'prison':
        flat(ctx, poly_path([(-40, -58), (40, -58), (0, 60)]), s['light'], lw=4)
        flat(ctx, poly_path([(40, 120), (110, 120), (110, 160), (40, 160)]), '#f4f1ea', lw=3)
    ctx.restore()

def draw_chest_fluff(ctx, s, kind):
    if kind in ('parka', 'armor', 'sweater'):
        return
    fc = s.get('cheekc', s['light'])
    cel(ctx, poly_path([(-60, -70), (-48, -20), (-30, -45), (-18, 10), (0, -30), (16, 12), (30, -42), (48, -18), (60, -70)]), fc)

def draw_arm(ctx, s, side, pose, sleeve, chunk, hold=None):
    """side -1 = back arm (left of screen when facing right), +1 = front arm."""
    sx = 150 * 0.9 * chunk * side
    sh = (sx, 10)
    fur = s['fur']; pad = s.get('pad', '#5a3a3a')
    if pose == 'down':
        elbow = (sx + side * 25, 190); hand = (sx + side * 10, 330)
    elif pose == 'point':
        elbow = (sx + side * 90, 60) if side > 0 else (sx - 20, 190)
        hand = (sx + side * 200, -40) if side > 0 else (sx - 10, 330)
    elif pose == 'wave':
        elbow = (sx + side * 80, 70) if side > 0 else (sx - 20, 190)
        hand = (sx + side * 110, -150) if side > 0 else (sx - 10, 330)
    elif pose == 'cheer':
        elbow = (sx + side * 80, -60); hand = (sx + side * 60, -260)
    elif pose == 'hold':
        elbow = (sx + side * 30, 170); hand = (side * 45, 210)
    elif pose == 'chin':
        elbow = (sx + side * 30, 170) if side > 0 else (sx - 20, 190)
        hand = (70, -60) if side > 0 else (sx - 10, 330)
    elif pose == 'shrug':
        elbow = (sx + side * 70, 150); hand = (sx + side * 160, 40)
    elif pose == 'fist':
        elbow = (sx + side * 70, 120); hand = (sx + side * 40, -10)
    elif pose == 'cover':  # hands over face/nose
        elbow = (sx + side * 40, 150); hand = (90 + side * 25, -110)
    else:
        elbow = (sx + side * 25, 190); hand = (sx + side * 10, 330)
    def armp(ctx, w=46):
        pts = [sh, elbow, hand]
        # build a thick rounded limb as a polygon
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            if i == 0: dx, dy = pts[1][0] - x, pts[1][1] - y
            elif i == len(pts) - 1: dx, dy = x - pts[i - 1][0], y - pts[i - 1][1]
            else: dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
            L = math.hypot(dx, dy) or 1
            ww = w * (1.15 if i == 0 else 1.0 if i == 1 else 0.85)
            left.append((x - dy / L * ww, y + dx / L * ww)); right.append((x + dy / L * ww, y - dx / L * ww))
        poly_path(left + right[::-1], smooth=True)(ctx)
    cel(ctx, armp, sleeve if sleeve else fur)
    # paw
    hx, hy = hand
    paw = ellipse_path(hx, hy + 8, 40, 36)
    cel(ctx, paw, s.get('pawc', fur))
    for k in (-14, 6):
        line(ctx, [(hx + k, hy + 18), (hx + k + 2, hy + 38)], lw=3.5)
    if hold and side > 0:
        draw_held(ctx, hold, hx, hy)
    return hand

def draw_held(ctx, what, x, y):
    if what == 'pail':
        line(ctx, [(x - 70, y - 96), (x - 40, y - 176), (x + 40, y - 176), (x + 70, y - 96)], lw=8); cel(ctx, poly_path([(x - 80, y - 100), (x + 80, y - 104), (x + 58, y + 40), (x - 56, y + 44)]), '#9aa8b8'); cel(ctx, ellipse_path(x, y - 102, 80, 20), '#5ab0e0', lw=6); line(ctx, [(x - 72, y - 40), (x + 72, y - 44)], lw=5)
    elif what == 'pot':
        for q in (-1, 1): line(ctx, [(x + q * 84, y - 70), (x + q * 116, y - 70)], lw=16)
        cel(ctx, poly_path([(x - 90, y - 104), (x + 90, y - 104), (x + 80, y + 36), (x - 80, y + 36)]), '#6a7484'); cel(ctx, ellipse_path(x, y - 106, 92, 22), '#e0a050', lw=6)
        for q in (-34, 6, 44): curve(ctx, (x + q, y - 130), (x + q + 16, y - 156), (x + q - 14, y - 176), (x + q + 6, y - 206), lw=6, c='#ffffff')
    elif what == 'palette':
        cel(ctx, ellipse_path(x, y - 60, 104, 72), '#d8a870'); flat(ctx, ellipse_path(x + 50, y - 34, 20, 15), '#5a4030', lw=4)
        for i, c in enumerate(('#e84a4a', '#f0b83a', '#4a9ae0', '#5ac06a')): flat(ctx, ellipse_path(x - 62 + i * 38, y - 84 - (i in (1, 2)) * 18, 17, 14), c, lw=4)
        line(ctx, [(x + 20, y - 40), (x + 92, y - 210)], lw=13); line(ctx, [(x + 20, y - 40), (x + 92, y - 210)], lw=6, c='#c89a5a'); cel(ctx, ellipse_path(x + 98, y - 224, 12, 24, .4), '#e84a4a', lw=5)
    elif what == 'scroll':
        cel(ctx, poly_path([(x - 60, y - 140), (x + 40, y - 150), (x + 50, y + 40), (x - 50, y + 50)]), '#f4e6c0')
        for k in range(5): line(ctx, [(x - 35, y - 110 + k * 30), (x + 25, y - 115 + k * 30)], lw=3, c='#8a7a5a')
        cel(ctx, ellipse_path(x - 5, y - 150, 60, 14), '#e8d6a8'); cel(ctx, ellipse_path(x, y + 45, 60, 14), '#e8d6a8')
    elif what == 'paper' or what == 'letter':
        cel(ctx, poly_path([(x - 55, y - 120), (x + 45, y - 126), (x + 52, y + 20), (x - 48, y + 26)]), '#fbf8f0')
        for k in range(4): line(ctx, [(x - 32, y - 90 + k * 26), (x + 28, y - 94 + k * 26)], lw=3, c='#9a9a9a')
    elif what == 'newspaper':
        cel(ctx, poly_path([(x - 80, y - 150), (x + 70, y - 160), (x + 78, y + 30), (x - 72, y + 40)]), '#efe9da')
        flat(ctx, poly_path([(x - 60, y - 130), (x + 55, y - 138), (x + 56, y - 100), (x - 59, y - 92)]), '#3a3238', ink=False)
        for k in range(4): line(ctx, [(x - 55, y - 70 + k * 26), (x + 50, y - 74 + k * 26)], lw=3, c='#8a8a8a')
    elif what == 'coin' or what == 'gold':
        for k, (dx, dy) in enumerate([(-20, -10), (15, -25), (5, 5)]):
            cel(ctx, ellipse_path(x + dx, y + dy - 20, 24, 24), '#f1b53a')
    elif what == 'lamp':
        line(ctx, [(x, y), (x, y - 60)], lw=5)
        cel(ctx, poly_path([(x - 30, y - 60), (x + 30, y - 60), (x + 22, y - 130), (x - 22, y - 130)]), '#f8d048')
        ctx.set_source_rgba(1, 0.9, 0.5, 0.35); ctx.arc(x, y - 95, 90, 0, 7); ctx.fill()
    elif what == 'mug':
        line(ctx, [(x + 40, y - 86), (x + 82, y - 70), (x + 78, y - 26), (x + 40, y - 14)], lw=22); line(ctx, [(x + 40, y - 86), (x + 80, y - 70), (x + 76, y - 26), (x + 40, y - 14)], lw=11, c='#a8b0bc')
        cel(ctx, poly_path([(x - 50, y - 116), (x + 48, y - 116), (x + 42, y + 14), (x - 44, y + 14)]), '#c4ccd6')
        cel(ctx, poly_path([(x - 60, y - 110), (x - 50, y - 146), (x - 16, y - 158), (x + 20, y - 154), (x + 54, y - 138), (x + 58, y - 108), (x + 20, y - 98), (x - 16, y - 78), (x - 34, y - 100)], smooth=True), '#fff2cc')
    elif what == 'harmonica':
        cel(ctx, poly_path([(x - 82, y - 72), (x + 82, y - 84), (x + 86, y - 24), (x - 78, y - 12)]), '#c8d0da')
        for k in range(5): flat(ctx, poly_path([(x - 60 + k * 27, y - 40), (x - 44 + k * 27, y - 41), (x - 43 + k * 27, y - 22), (x - 59 + k * 27, y - 21)]), '#3a2a2a', ink=False)
        line(ctx, [(x - 66, y - 56), (x + 70, y - 66)], lw=6, c='#c8323c')
    elif what == 'bells':
        line(ctx, [(x, y + 20), (x + 6, y - 150)], lw=22); line(ctx, [(x, y + 20), (x + 6, y - 150)], lw=12, c='#8a4a2a')
        for dx, dy in ((-34, -30), (38, -50), (-32, -90), (42, -112), (6, -160)):
            cel(ctx, ellipse_path(x + dx, y + dy, 27, 27), '#f1b53a'); line(ctx, [(x + dx - 13, y + dy + 6), (x + dx + 13, y + dy + 6)], lw=5)
    elif what == 'card':
        cel(ctx, poly_path([(x - 96, y - 132), (x + 92, y - 140), (x + 96, y - 14), (x - 92, y - 6)]), '#fbf2dc')
        flat(ctx, poly_path([(x - 84, y - 120), (x + 80, y - 127), (x + 83, y - 26), (x - 81, y - 19)]), '#c9dcb4', lw=4)
        for dx, c in ((-52, '#c8323a'), (-18, '#4a6a9a'), (16, '#b8783a'), (50, '#6a4a8a')): flat(ctx, ellipse_path(x + dx, y - 56, 17, 22), c, lw=3.5); flat(ctx, ellipse_path(x + dx, y - 86, 12, 12), '#e8b888', lw=3.5)
        flat(ctx, poly_path([(x - 78, y - 44), (x + 80, y - 50), (x + 82, y - 28), (x - 78, y - 21)]), '#fffaf2', lw=3.5)
    elif what == 'wine':
        line(ctx, [(x, y + 6), (x, y - 62)], lw=9); cel(ctx, poly_path([(x - 38, y - 140), (x + 38, y - 140), (x + 30, y - 84), (x, y - 60), (x - 30, y - 84)], smooth=False), '#d8eef4'); flat(ctx, poly_path([(x - 34, y - 116), (x + 34, y - 116), (x + 27, y - 84), (x, y - 64), (x - 27, y - 84)]), '#a8203a', lw=4); cel(ctx, ellipse_path(x, y + 8, 34, 9), '#d8eef4')
    elif what == 'drumstick':
        line(ctx, [(x - 6, y + 16), (x + 10, y - 60)], lw=30); line(ctx, [(x - 6, y + 16), (x + 10, y - 60)], lw=19, c='#fbf2dc')
        for q in (-13, 5): cel(ctx, ellipse_path(x + q, y + 22, 13, 13), '#fbf2dc')
        cel(ctx, poly_path([(x - 40, y - 60), (x - 46, y - 120), (x - 6, y - 168), (x + 44, y - 156), (x + 66, y - 110), (x + 44, y - 58), (x + 8, y - 40)], smooth=True), '#c87a34')
        for a, b in ((-12, -110), (18, -132), (34, -92), (4, -76)): line(ctx, [(x + a, y + b), (x + a + 9, y + b + 5)], lw=5, c='#8a4a20')
    elif what == 'bucket':
        for a, b in ((-40, -118), (4, -138), (42, -116)): cel(ctx, ellipse_path(x + a, y + b, 34, 28), '#c87a34')
        cel(ctx, poly_path([(x - 82, y - 108), (x + 82, y - 112), (x + 62, y + 30), (x - 60, y + 34)]), '#2f8a5a'); flat(ctx, poly_path([(x - 78, y - 80), (x + 78, y - 84), (x + 74, y - 54), (x - 74, y - 50)]), '#f8d048', lw=4)
        flat(ctx, poly_path([(x + math.sin(i * math.pi / 5) * (30 if i % 2 == 0 else 13), y - 16 - math.cos(i * math.pi / 5) * (30 if i % 2 == 0 else 13)) for i in range(10)]), '#fff2cc', lw=4)
    elif what == 'gift':
        cel(ctx, poly_path([(x - 72, y - 120), (x + 72, y - 126), (x + 74, y + 12), (x - 70, y + 16)]), '#2f8a5a')
        flat(ctx, poly_path([(x - 14, y - 123), (x + 14, y - 124), (x + 16, y + 13), (x - 12, y + 14)]), '#f8d048', lw=4)
        for q in (-1, 1): cel(ctx, ellipse_path(x + q * 28, y - 142, 30, 18, q * -.35), '#f8d048')
    elif what == 'cheese':
        cel(ctx, poly_path([(x - 70, y - 60), (x + 70, y - 60), (x + 70, y + 10), (x - 70, y + 10)], smooth=False), '#f3c64a')
        cel(ctx, ellipse_path(x, y - 60, 70, 22), '#f7d878')
    elif what == 'crowbar':
        ctx.save(); ctx.translate(x, y); ctx.rotate(.35); line(ctx, [(0, 70), (0, -210), (34, -236)], lw=34); line(ctx, [(0, 70), (0, -210), (34, -236)], lw=18, c='#8a929e'); ctx.restore()
    elif what == 'crutch':
        line(ctx, [(x, y + 150), (x, y - 120)], lw=34); line(ctx, [(x, y + 150), (x, y - 120)], lw=18, c='#a87848'); line(ctx, [(x - 46, y - 126), (x + 46, y - 126)], lw=44); line(ctx, [(x - 46, y - 126), (x + 46, y - 126)], lw=28, c='#c89c60')
    elif what == 'rifle':
        ctx.save(); ctx.translate(x, y); ctx.rotate(.55); line(ctx, [(0, 30), (0, -260)], lw=26); line(ctx, [(0, 30), (0, -260)], lw=12, c='#6a7280'); line(ctx, [(0, 110), (0, -70)], lw=46); line(ctx, [(0, 110), (0, -70)], lw=30, c='#8a5a34'); ctx.restore()
    elif what == 'sword':
        cel(ctx, poly_path([(x - 8, y), (x + 8, y), (x + 6, y - 260), (x, y - 285), (x - 6, y - 260)]), '#cfd6de')
        cel(ctx, poly_path([(x - 40, y - 5), (x + 40, y - 5), (x + 40, y + 10), (x - 40, y + 10)]), '#8a6a3a')
    elif what == 'flower':
        line(ctx, [(x, y), (x + 5, y - 150)], lw=6, c='#3f7a3a')
        cel(ctx, poly_path([(x - 35, y - 150), (x - 30, y - 220), (x - 10, y - 185), (x + 5, y - 235), (x + 20, y - 185), (x + 40, y - 220), (x + 40, y - 150), (x + 5, y - 130)], smooth=True), '#e04a5a')
        for k in (-20, 0, 20): line(ctx, [(x + k, y - 150), (x + k + 3, y - 205)], lw=4, c='#ffffff')
    elif what == 'razor' or what == 'scissors':
        cel(ctx, poly_path([(x - 10, y), (x + 10, y), (x + 70, y - 120), (x + 50, y - 130)]), '#cfd6de')
    elif what == 'pen' or what == 'quill':
        cel(ctx, poly_path([(x, y), (x + 15, y - 10), (x + 90, y - 170), (x + 60, y - 160)], smooth=True), '#f4f1ea')
    elif what == 'phone':
        cel(ctx, poly_path([(x - 80, y - 112), (x + 70, y - 142), (x + 78, y - 106), (x - 72, y - 76)]), '#c8323c')
        cel(ctx, poly_path([(x - 104, y - 116), (x - 52, y - 126), (x - 40, y - 60), (x - 92, y - 48)], smooth=True), '#d84650'); cel(ctx, poly_path([(x + 44, y - 146), (x + 96, y - 156), (x + 108, y - 90), (x + 56, y - 78)], smooth=True), '#d84650')
        cel(ctx, poly_path([(x - 18, y - 88), (x + 20, y - 96), (x + 26, y + 8), (x - 20, y + 12)]), '#c8323c')
    elif what == 'mic':
        line(ctx, [(x, y), (x + 10, y - 80)], lw=10)
        cel(ctx, ellipse_path(x + 12, y - 110, 26, 34), '#8a8f99')
    elif what == 'bone':
        cel(ctx, poly_path([(x - 90, y - 20), (x - 110, y - 50), (x - 80, y - 60), (x - 70, y - 35), (x + 70, y - 35), (x + 80, y - 60), (x + 110, y - 50), (x + 90, y - 20), (x + 110, y + 10), (x + 80, y + 20), (x + 70, y - 5), (x - 70, y - 5), (x - 80, y + 20), (x - 110, y + 10)], smooth=True), '#f4ead6')
    elif what == 'token':
        cel(ctx, ellipse_path(x, y - 20, 40, 40), '#c9773a')
        line(ctx, [(x - 15, y - 30), (x + 15, y - 30)], lw=4); line(ctx, [(x - 10, y - 15), (x + 10, y - 15)], lw=4)
    elif what == 'baby':
        cel(ctx, ellipse_path(x, y - 30, 70, 55), '#f4f1ea')
        cel(ctx, ellipse_path(x + 10, y - 70, 40, 36), '#e8c9a0')
        line(ctx, [(x - 5, y - 72), (x + 5, y - 72)], lw=3); line(ctx, [(x + 18, y - 72), (x + 26, y - 72)], lw=3)
    elif what == 'glass':
        cel(ctx, poly_path([(x - 25, y - 90), (x + 25, y - 90), (x + 18, y), (x - 18, y)]), '#c9e6f0')
    elif what == 'flag':
        line(ctx, [(x, y + 20), (x, y - 260)], lw=7)
        cel(ctx, poly_path([(x, y - 260), (x + 150, y - 240), (x + 150, y - 140), (x, y - 160)]), '#1f5bb5')
        line(ctx, [(x, y - 260), (x + 150, y - 140)], lw=10, c='#ffffff'); line(ctx, [(x, y - 160), (x + 150, y - 240)], lw=10, c='#ffffff')
    elif what == 'shovel':
        line(ctx, [(x, y + 60), (x + 10, y - 220)], lw=8, c='#8a6a3a')
        cel(ctx, poly_path([(x - 30, y + 60), (x + 30, y + 60), (x + 25, y + 140), (x, y + 160), (x - 25, y + 140)]), '#9aa0a8')
    elif what == 'blueprint':
        cel(ctx, poly_path([(x - 120, y - 160), (x + 100, y - 170), (x + 110, y + 30), (x - 110, y + 40)]), '#3d7fd1')
        for k in range(4): line(ctx, [(x - 90, y - 130 + k * 40), (x + 80, y - 135 + k * 40)], lw=3, c='#d8ecff')
        line(ctx, [(x - 60, y - 140), (x - 50, y + 20)], lw=3, c='#d8ecff')
    elif what == 'painting':
        cel(ctx, poly_path([(x - 100, y - 236), (x + 92, y - 240), (x + 96, y + 26), (x - 96, y + 30)]), '#c8963c')
        in_ = poly_path([(x - 76, y - 212), (x + 68, y - 215), (x + 71, y + 3), (x - 73, y + 6)])
        flat(ctx, in_, '#8a9a5c', lw=4)
        ctx.save(); in_(ctx); ctx.clip()
        flat(ctx, poly_path([(x - 90, y - 230), (x + 90, y - 230), (x + 90, y - 140), (x + 30, y - 128), (x - 30, y - 146), (x - 90, y - 126)], smooth=True), '#b8c49a', ink=False)
        flat(ctx, poly_path([(x - 90, y - 60), (x - 50, y - 100), (x - 60, y - 40), (x - 90, y + 10)], smooth=True), '#c9a868', ink=False)
        flat(ctx, poly_path([(x - 70, y + 30), (x - 62, y - 40), (x - 34, y - 74), (x + 30, y - 74), (x + 58, y - 40), (x + 66, y + 30)], smooth=True), '#3f3a2c', lw=3.5)
        flat(ctx, poly_path([(x - 44, y - 60), (x - 46, y - 160), (x - 4, y - 196), (x + 38, y - 160), (x + 38, y - 60)], smooth=True), '#33241c', lw=3.5)
        flat(ctx, poly_path([(x - 20, y - 60), (x - 14, y - 96), (x + 10, y - 96), (x + 18, y - 60), (x, y - 44)], smooth=True), '#e6bd86', ink=False)
        flat(ctx, ellipse_path(x - 2, y - 128, 25, 36), '#e9c48e', lw=3)
        line(ctx, [(x - 14, y - 134), (x - 6, y - 134)], lw=3); line(ctx, [(x + 5, y - 134), (x + 13, y - 134)], lw=3)
        curve(ctx, (x - 10, y - 110), (x - 4, y - 106), (x + 4, y - 106), (x + 9, y - 111), lw=3)
        flat(ctx, poly_path([(x - 40, y - 14), (x + 30, y - 24), (x + 40, y - 8), (x - 30, y + 2)], smooth=True), '#e6bd86', lw=3)
        ctx.restore(); in_(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    elif what == 'beans':
        for i, a in enumerate((-.7, -.2, .35)):
            ctx.save(); ctx.translate(x, y); ctx.rotate(a); cel(ctx, blob(0, -62, 20, 74, 10, 0, i), '#6fae4a')
            for q in (-104, -72, -40): flat(ctx, ellipse_path(0, q, 11, 13), '#a4d67a', lw=3)
            ctx.restore()
    elif what == 'cash':
        for q in (0, 1, 2):
            yy = y - q * 26; cel(ctx, poly_path([(x - 78, yy), (x + 78, yy), (x + 78, yy - 46), (x - 78, yy - 46)]), '#9ac08a'); flat(ctx, poly_path([(x - 18, yy), (x + 18, yy), (x + 18, yy - 46), (x - 18, yy - 46)]), '#f4ecd4', lw=3)
    elif what == 'tartplate':
        cel(ctx, ellipse_path(x, y, 104, 20), '#c8ccd6')
        for q in (-1, 0, 1): cel(ctx, poly_path([(x + q * 62 - 30, y - 40), (x + q * 62 + 30, y - 40), (x + q * 62 + 22, y - 6), (x + q * 62 - 22, y - 6)]), '#e0a458'); cel(ctx, ellipse_path(x + q * 62, y - 42, 30, 13), '#c8284a')
    elif what == 'brush':
        cel(ctx, poly_path([(x - 8, y + 120), (x + 8, y + 120), (x + 8, y - 130), (x - 8, y - 130)]), '#8a5a3a')
        for q in range(12): a = q * math.pi / 6; line(ctx, [(x, y - 150), (x + math.cos(a) * 74, y - 150 + math.sin(a) * 60)], lw=11)
        flat(ctx, ellipse_path(x, y - 150, 26, 22), '#4a4450', lw=4)
    elif what == 'smartphone':
        cel(ctx, poly_path([(x - 40, y - 130), (x + 36, y - 132), (x + 38, y + 14), (x - 38, y + 16)]), '#2a2638')
        flat(ctx, poly_path([(x - 32, y - 118), (x + 28, y - 120), (x + 30, y - 2), (x - 30, y)]), '#a8dcf0', lw=3)
    elif what == 'headline':
        cel(ctx, poly_path([(x - 96, y - 190), (x + 88, y - 198), (x + 94, y + 36), (x - 90, y + 44)]), '#f0e9da')
        flat(ctx, poly_path([(x - 76, y - 170), (x + 70, y - 176), (x + 71, y - 140), (x - 75, y - 134)]), '#2a2638', ink=False)
        flat(ctx, poly_path([(x - 72, y - 116), (x + 4, y - 119), (x + 6, y - 40), (x - 70, y - 37)]), '#a89a9e', lw=3)
        for k in range(4): line(ctx, [(x + 20, y - 112 + k * 22), (x + 72, y - 114 + k * 22)], lw=4, c='#8a8088')
        for k in range(3): line(ctx, [(x - 66, y - 14 + k * 20), (x + 74, y - 18 + k * 20)], lw=4, c='#8a8088')
    elif what == 'redflag':
        line(ctx, [(x, y + 60), (x + 6, y - 250)], lw=15); line(ctx, [(x, y + 60), (x + 6, y - 250)], lw=7, c='#a8683c')
        cel(ctx, poly_path([(x + 6, y - 248), (x + 70, y - 262), (x + 160, y - 236), (x + 154, y - 140), (x + 74, y - 160), (x + 4, y - 146)]), '#d8323c')
    elif what == 'chicken':
        for dx in (-16, 18): line(ctx, [(x + dx, y - 20), (x + dx + 6, y + 40)], lw=13); line(ctx, [(x + dx, y - 20), (x + dx + 6, y + 40)], lw=6, c='#f0a92e')
        cel(ctx, poly_path([(x - 70, y - 60), (x - 40, y - 120), (x + 20, y - 130), (x + 60, y - 80), (x + 40, y - 20), (x - 40, y - 14)], smooth=True), '#f4bfa4')
        cel(ctx, poly_path([(x + 20, y - 110), (x + 30, y - 180), (x + 62, y - 190), (x + 60, y - 100)], smooth=True), '#f4bfa4'); cel(ctx, ellipse_path(x + 50, y - 196, 28, 26), '#f4bfa4')
        flat(ctx, poly_path([(x + 30, y - 216), (x + 36, y - 244), (x + 48, y - 224), (x + 58, y - 246), (x + 66, y - 220)], smooth=True), '#d8323c', lw=4); cel(ctx, poly_path([(x + 74, y - 204), (x + 104, y - 192), (x + 74, y - 182)]), '#f0a92e')
        flat(ctx, ellipse_path(x + 58, y - 202, 9, 10), '#ffffff', lw=3); flat(ctx, ellipse_path(x + 60, y - 202, 4, 5), INK, ink=False)
        cel(ctx, poly_path([(x - 30, y - 90), (x + 10, y - 86), (x + 4, y - 50), (x - 34, y - 56)], smooth=True), '#e8a88c')
        for dx, dy in ((-46, -84), (-20, -110), (24, -70), (-10, -30)): line(ctx, [(x + dx, y + dy), (x + dx + 5, y + dy)], lw=3, c='#c07a60')
    elif what == 'puppy':
        cel(ctx, ellipse_path(x, y - 40, 60, 45), '#efe1c8'); cel(ctx, ellipse_path(x + 30, y - 85, 38, 34), '#efe1c8')
        flat(ctx, ellipse_path(x + 62, y - 85, 8, 7), INK, ink=False)

def draw_character(ctx, s, outfit='tunic', oc=None, oc2=None, hat=None, hc=None,
                   expr='neutral', pose='down', backpose='down', blink=False, talk=0.0,
                   hold=None, glasses=False, acc=(), chunk=1.0, breathe=0.0, tail=True):
    """Draw at current origin (neck base). Character faces +x."""
    ctx.save()
    # tail behind
    if tail and s.get('ears') not in ('bird', 'none', 'elephant'):
        tc = s.get('tailc', s['fur'])
        cel(ctx, poly_path([(-120, 300), (-260, 260), (-320, 120), (-260, 60), (-230, 160), (-150, 220)], smooth=True), tc)
        if s['sp'] in ('fox', 'wolf', 'husky', 'coyote'):
            cel(ctx, poly_path([(-300, 150), (-325, 110), (-265, 60), (-250, 100), (-262, 140)], smooth=True), s['light'])
    sleeve = oc if outfit not in ('none', 'toga', 'armor') else (s['fur'] if outfit != 'toga' else '#f2ece0')
    if outfit == 'armor': sleeve = s['fur']
    if outfit in ('dress',): sleeve = s['fur']
    draw_arm(ctx, s, -1, backpose, sleeve, chunk)
    ctx.save(); ctx.scale(1, 1 + breathe * 0.012)
    draw_outfit(ctx, s, outfit, oc, oc2, chunk)
    draw_chest_fluff(ctx, s, outfit)
    if 'medals' in acc:
        for k in range(3):
            flat(ctx, poly_path([(-90 + k * 32, 60), (-75 + k * 32, 60), (-75 + k * 32, 95), (-90 + k * 32, 95)]), ('#c62828', '#3d7fd1', '#2f8a4e')[k], lw=3)
            flat(ctx, ellipse_path(-82 + k * 32, 112, 13, 13), '#f1b53a', lw=3)
    if 'sash' in acc:
        flat(ctx, poly_path([(-160, -20), (-120, -50), (170, 330), (130, 360)]), oc2 or '#c62828', lw=4)
    if 'scarf' in acc:
        cel(ctx, poly_path([(-100, -80), (100, -80), (110, -20), (-110, -20)], smooth=True), oc2 or '#c62828')
        cel(ctx, poly_path([(40, -30), (90, -30), (100, 120), (55, 120)], smooth=True), oc2 or '#c62828')
    if 'collar' in acc:
        cel(ctx, poly_path([(-90, -75), (90, -75), (95, -45), (-95, -45)], smooth=True), oc2 or '#c62828')
        flat(ctx, ellipse_path(0, -30, 16, 16), '#f1b53a', lw=3)
    if 'necklace' in acc:
        curve(ctx, (-70, -50), (-40, 40), (40, 40), (70, -50), lw=5, c='#f1b53a')
        flat(ctx, ellipse_path(0, 32, 16, 18), '#f1b53a', lw=3)
    ctx.restore()
    hand = draw_arm(ctx, s, 1, pose, sleeve, chunk, hold=hold)
    # head
    ctx.save(); ctx.translate(0, breathe * -4 - 10); ctx.scale(HEAD, HEAD); ctx.translate(0, 18)
    if hat == 'hood': draw_hat(ctx, s, hat, hc)
    draw_head(ctx, s, expr, blink=blink, talk=talk)
    if glasses: draw_glasses(ctx)
    if 'mustache' in acc:
        L = {'long': 175, 'med': 150, 'short': 122, 'flat': 112, 'pig': 135}.get(s['snout'], 140)
        cel(ctx, poly_path([(L * 0.35, -112), (L * 0.75, -122), (L * 0.95, -110), (L * 0.75, -100), (L * 0.55, -104), (L * 0.35, -90), (L * 0.2, -100)], smooth=True), s.get('mustc', s['hair']))
    if 'beard' in acc:
        cel(ctx, fluff_path([(-90, -100), (-60, -40), (20, -30), (110, -70)], 20, 3, out=1), s.get('mustc', s['hair']))
    if 'eyepatch' in acc:
        flat(ctx, ellipse_path(-20, -172, 34, 30), INK, ink=False)
        line(ctx, [(-120, -215), (90, -140)], lw=5)
    if 'sweat' in acc or expr in ('worried', 'gag'):
        flat(ctx, poly_path([(-110, -250), (-98, -215), (-110, -200), (-122, -215)], smooth=True), '#8bc8e4', lw=3.5)
    if 'tear' in acc:
        flat(ctx, poly_path([(-30, -135), (-20, -100), (-30, -88), (-40, -100)], smooth=True), '#8bc8e4', lw=3.5)
    if hat != 'hood': draw_hat(ctx, s, hat, hc)
    ctx.restore()
    if pose == 'cover':
        pass
    ctx.restore()
    return hand

# ---------------------------------------------------------------- real animals
def draw_quadruped(ctx, kind, color='#8b5a3c', light='#e0b98e', blink=False, collar=None, sash=None, expr='neutral'):
    """Simple side-view animals: horse, giraffe, elephant, dog (sitting)."""
    c = color
    if kind == 'horse':
        cel(ctx, ellipse_path(0, 0, 210, 110), c)
        for x in (-150, -90, 90, 150):
            cel(ctx, poly_path([(x - 22, 40), (x + 22, 40), (x + 18, 280), (x - 18, 280)], smooth=False), c)
            flat(ctx, poly_path([(x - 22, 260), (x + 22, 260), (x + 22, 290), (x - 22, 290)]), '#3a2a22', lw=4)
        cel(ctx, poly_path([(120, -40), (210, -230), (260, -250), (300, -160), (250, -150), (210, -60), (170, 30)], smooth=True), c)
        cel(ctx, poly_path([(220, -250), (330, -210), (350, -170), (300, -150), (240, -170)], smooth=True), c)
        flat(ctx, poly_path([(170, -60), (200, -260), (230, -270), (200, -150), (190, -40)], smooth=True), '#3a2a22', lw=4)
        cel(ctx, poly_path([(-200, -20), (-270, 40), (-260, 140), (-220, 40)], smooth=True), '#3a2a22')
        cel(ctx, poly_path([(250, -250), (240, -300), (270, -260)]), c)
        draw_eye(ctx, 268, -215, 16, dict(eye='#4a2a1a', fur=c, hair='#3a2a22'), expr, blink=blink)
    elif kind == 'giraffe':
        cel(ctx, ellipse_path(0, 0, 170, 100), c)
        for x in (-120, -70, 70, 120):
            cel(ctx, poly_path([(x - 18, 40), (x + 18, 40), (x + 14, 330), (x - 14, 330)]), c)
        cel(ctx, poly_path([(80, -30), (170, -520), (215, -520), (150, 20)], smooth=False), c)
        cel(ctx, poly_path([(160, -540), (270, -510), (285, -470), (210, -470), (170, -490)], smooth=True), c)
        for (x, y) in [(-80, -30), (-20, 10), (40, -40), (-120, 30), (60, 30), (130, -200), (150, -330), (170, -430), (110, -80)]:
            flat(ctx, blob(x, y, 26, 20, 6, 0.2, int(x + y)), '#a8642a', ink=False)
        line(ctx, [(185, -540), (180, -585)], lw=6); line(ctx, [(205, -540), (205, -585)], lw=6)
        draw_eye(ctx, 230, -500, 14, dict(eye='#4a2a1a', fur=c, hair='#7a4a2a'), expr, blink=blink)
    elif kind == 'elephant':
        cel(ctx, ellipse_path(0, 0, 230, 150), c)
        for x in (-150, -80, 80, 150):
            cel(ctx, poly_path([(x - 35, 60), (x + 35, 60), (x + 32, 300), (x - 32, 300)]), c)
        cel(ctx, ellipse_path(220, -60, 110, 100), c)
        cel(ctx, blob(160, -40, 80, 110, 8, 0.1, 4), c)
        cel(ctx, poly_path([(300, -50), (340, 60), (330, 200), (300, 200), (300, 70), (270, 10)], smooth=True), c)
        flat(ctx, poly_path([(280, 20), (330, 40), (300, 50)]), '#fffaf0', lw=3)
        draw_eye(ctx, 255, -90, 15, dict(eye='#4a2a1a', fur=c, hair='#6f757d'), expr, blink=blink)
    elif kind == 'dog':
        # sitting dog, facing right
        cel(ctx, poly_path([(-160, 260), (-170, 80), (-90, -40), (30, -60), (90, 40), (70, 260)], smooth=True), c)
        cel(ctx, poly_path([(-40, 30), (10, 20), (30, 260), (-10, 270)], smooth=True), light)
        cel(ctx, poly_path([(30, 120), (75, 120), (80, 270), (35, 270)], smooth=True), c)
        cel(ctx, ellipse_path(-180, 250, 60, 30), c)
        if collar:
            cel(ctx, poly_path([(-50, -40), (60, -60), (70, -20), (-40, -5)], smooth=True), collar)
            flat(ctx, ellipse_path(30, 0, 14, 14), '#f1b53a', lw=3)
        if sash:
            flat(ctx, poly_path([(-120, -10), (-80, -40), (60, 220), (20, 240)]), sash, lw=4)
        ctx.save(); ctx.translate(20, -40); ctx.scale(0.8, 0.8)
        draw_head(ctx, spec('dog', fur=c, light=light, hair=c, ears='pointy' if light == '#fffaf0' else 'floppy', hairstyle=None, cheek=True), expr, blink=blink)
        ctx.restore()

def draw_bird(ctx, kind='pigeon', blink=False, expr='neutral'):
    body = {'pigeon': '#9aa3b5', 'parrot': '#9aa0a8', 'eagle': '#5a3a24', 'turkey': '#6b4a33', 'stork': '#f4f2ee'}[kind]
    if kind == 'turkey':
        for i in range(7):
            a = math.pi * (1.05 + i * 0.13)
            cel(ctx, ellipse_path(-40 + math.cos(a) * 120, -20 + math.sin(a) * 120, 40, 90, a + math.pi / 2), ('#8a5a3c', '#c9773a', '#6b4a33')[i % 3])
    cel(ctx, ellipse_path(0, 0, 110, 80, 0.2), body)
    if kind == 'parrot':
        cel(ctx, ellipse_path(-70, 40, 60, 25, 0.6), '#c62828')
    cel(ctx, poly_path([(-40, -10), (40, -40), (60, 30), (-30, 50)], smooth=True), mix(hexc(body), (0, 0, 0), 0.15))
    head = {'pigeon': '#7d8799', 'parrot': '#b5bac2', 'eagle': '#ffffff', 'turkey': '#9aa3b5', 'stork': '#f4f2ee'}[kind]
    cel(ctx, ellipse_path(90, -70, 48, 44), head)
    if kind == 'pigeon':
        flat(ctx, ellipse_path(70, -30, 40, 18), '#5aa58a', ink=False, alpha=0.7)
    beak = '#f2b632' if kind != 'parrot' else '#3a3238'
    if kind == 'parrot':
        cel(ctx, poly_path([(125, -85), (170, -70), (150, -30), (125, -50)], smooth=True), beak)
    elif kind == 'turkey':
        cel(ctx, poly_path([(125, -75), (160, -65), (125, -55)]), beak)
        cel(ctx, poly_path([(130, -60), (140, -20), (125, -10), (122, -50)], smooth=True), '#c62828')
    else:
        cel(ctx, poly_path([(125, -80), (175, -65), (125, -52)]), beak)
    draw_eye(ctx, 100, -80, 14, dict(eye='#e8a020' if kind != 'pigeon' else '#e0602a', fur=head, hair=head), expr, blink=blink)
    for x in (-20, 20):
        line(ctx, [(x, 70), (x + 5, 120)], lw=6, c='#d9775a')
