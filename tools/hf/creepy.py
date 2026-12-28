"""Creepy mode: dark, foggy, flickering pictures, glowing eyes, and a slow music box version of the channel song.
Shorts: put CREEPY = True in the story file (and SND = {row: [(seconds, 'creak'), ...]}).   Long videos: put CREEPY: yes in the script."""
import math, random, numpy as np, cairo
from PIL import Image, ImageFilter
import scene as S, rig as R, tracks as K
from rig import P, cel, flat, curve, line, ellipse_path, poly_path, OUT, INK
from props_long import pr, box
ON = [False]; _s = {}
def _surf(a): a = np.ascontiguousarray(a.astype(np.uint8)); return cairo.ImageSurface.create_for_data(bytearray(a.tobytes()), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
def _get(W, H):
    if (W, H) in _s: return _s[W, H]
    r = np.random.default_rng(4); d = {}
    q = 4; w, h = W * 2 // q, H // q; n = sum(np.asarray(Image.fromarray((r.random((h // k + 2, w // k + 2)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), float) * g for k, g in ((90, .55), (40, .3), (16, .15))) / 255
    x = np.arange(w); f = np.clip(np.minimum(x, w - 1 - x) / (w * .12), 0, 1); n = n * f + np.roll(n, w // 2, 1) * (1 - f); y = np.linspace(0, 1, h)[:, None]; al = np.clip((n - .42) * 2.6, 0, 1) * np.clip((y - .25) * 1.5, 0, 1) * 105
    d['fog'] = (_surf(np.stack([al * .86, al * .80, al * .70, al], 2)), q)
    d['grain'] = []
    for _ in range(4): g = r.normal(0, 1, (H // 3, W // 3)); a = np.clip(np.abs(g) * 13, 0, 60); v = (g > 0) * a; d['grain'].append(_surf(np.stack([v, v, v, a], 2)))
    q = 6; yy, xx = np.mgrid[0:H // q, 0:W // q]; e = np.sqrt(((xx * q - W / 2) / (W * .62)) ** 2 + ((yy * q - H * .47) / (H * .50)) ** 2); a = np.clip((e - .62) * 1.45, 0, .82) * 255; d['vig'] = _surf(np.stack([a * .05, a * .02, a * .02, a], 2))
    _s[W, H] = d; return d
def grade(ctx, t, W, H, k=1., grain=True):
    """Goes on after the picture and before the words."""
    d = _get(W, H); ctx.save(); ctx.identity_matrix()
    if grain: ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.set_source_rgb(.5, .5, .5); ctx.paint_with_alpha(.24 * k)   # slow, so the long videos skip it
    ctx.set_operator(cairo.OPERATOR_MULTIPLY); ctx.set_source_rgb(1 - .20 * k, 1 - .13 * k, 1 - .06 * k); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
    fs, q = d['fog']; off = (t * 26) % (W * 2)
    for i in (0, 1): ctx.save(); ctx.translate(-off + i * W * 2, 0); ctx.scale(q, q); ctx.set_source_surface(fs, 0, 0); ctx.paint_with_alpha(.75 * k); ctx.restore()
    fl = .03 + .04 * math.sin(t * 7.3) * math.sin(t * 3.1); c = t % 5.3; fl += .34 if 3.9 < c < 3.96 or 4.05 < c < 4.13 else 0   # a light about to go out
    ctx.set_source_rgba(0, 0, .02, max(0, fl)); ctx.paint()
    ctx.save(); ctx.scale(6, 6); ctx.set_source_surface(d['vig'], 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
    if not grain: ctx.restore(); return
    ctx.save(); ctx.scale(3, 3); ctx.set_source_surface(d['grain'][int(t * 12) % 4], 0, 0); ctx.get_source().set_filter(cairo.FILTER_NEAREST); ctx.paint_with_alpha(.55); ctx.restore(); ctx.restore()
# ------------------------------------------------------------------ things to draw (x, y = middle of the bottom)
def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); q = R.col(col); g.add_color_stop_rgba(0, *q, a); g.add_color_stop_rgba(1, *q, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def eyepair(c, x, y, s, t, col='#f6e27a', seed=0, look=0.):
    b = (t + seed * 1.37) % 4.1; o = .08 if b < .13 else 1.
    for k in (-1, 1):
        ex = x + k * 46 * s; glow(c, ex, y, 95 * s, col, .40); flat(c, ellipse_path(ex, y, 30 * s, 23 * s * o), col, ink=False)
        if o > .5: flat(c, ellipse_path(ex + look * 10 * s, y, 6.5 * s, 19 * s), '#120c10', ink=False)
@pr
def eyes(c, t, o):
    n = int(o or 1); r = random.Random(5)
    for i in range(n):
        x, y, s = (0, -120, 1.25) if i == 0 else (r.uniform(-430, 430), r.uniform(-560, 40), r.uniform(.4, .8))
        if t > i * .35: eyepair(c, x, y, s, t, seed=i, look=math.sin(t * .8 + i))
@pr
def shadow(c, t, o):   # somebody standing very still
    b = math.sin(t * .9) * 6; k = '#07060d'
    flat(c, P(('M', -210, 0), ('C', -230, -260, -200, -430, -110, -500 + b), ('C', -150, -560 + b, -160, -640 + b, -140, -700 + b), ('L', -172, -850 + b), ('L', -70, -770 + b), ('Q', 0, -790 + b, 70, -770 + b), ('L', 172, -850 + b), ('L', 140, -700 + b), ('C', 160, -640 + b, 150, -560 + b, 110, -500 + b), ('C', 200, -430, 230, -260, 210, 0), ('Z',)), k, ink=False)
    if o != 'noeyes': eyepair(c, 0, -655 + b, 1.05, t, '#ff5a3a' if o == 'red' else '#f6e27a')
@pr
def hatch(c, t, o):   # square hole in the ceiling. o: shut, eyes, legs
    box(c, -260, -300, 520, 300, '#5a4636', 9); flat(c, poly_path([(-214, -258), (214, -258), (214, -42), (-214, -42)]), '#050409', lw=7)
    if o == 'shut': box(c, -206, -250, 412, 200, '#7a5e46', 7); [line(c, [(-200, -200 + i * 50), (200, -200 + i * 50)], lw=5, c='#4a3628') for i in range(3)]; c.new_sub_path(); c.arc(0, -92, 24, 0, 7); c.set_source_rgb(*R.col(INK)); c.set_line_width(10); c.stroke(); return
    if o == 'legs':
        q = min(1, t / 2.6); y = 420 - 330 * q
        c.save(); c.rectangle(-900, -250, 1800, 1400); c.clip()
        for k in (-1, 1): w = math.sin(t * 7 + k) * 26; cel(c, P(('M', k * 78 - 52, -262), ('L', k * 78 + 52, -262), ('L', k * 78 + 44 + w, y - 40), ('L', k * 78 - 44 + w, y - 40), ('Z',)), '#4a4652', light=(8, 0), lw=9); cel(c, ellipse_path(k * 78 + 18 + w, y - 14, 84, 40), '#2c2228', light=(6, -6), lw=9)
        c.restore(); return
    if o == 'empty': return
    eyepair(c, 0, -160, 1.15, t, look=math.sin(t))
    for k in (-1, 1): [cel(c, ellipse_path(k * (82 + i * 33), -40, 14, 34), '#8a8290', light=(4, -4), lw=6) for i in range(4)]
def _person(c, s, t, seed=0, wide=True, col='#c8a882', cl='#6a7a5a'):
    c.save(); c.scale(s, s); [cel(c, P(('M', k * 40, -112), ('L', k * 46, -176), ('L', k * 8, -136), ('Z',)), col, light=(4, -4), lw=6) for k in (-1, 1)]; cel(c, P(('M', -34, 78), ('L', -46, -40), ('Q', 0, -62, 46, -40), ('L', 34, 78), ('Z',)), cl, light=(6, -6), lw=6); cel(c, ellipse_path(0, -92, 44, 50), col, light=(6, -6), lw=6)
    for k in (-1, 1): flat(c, ellipse_path(k * 17, -96, 11, 12), '#fffdf0', lw=4); flat(c, ellipse_path(k * 17 + 2 * math.sin(t + seed), -95, 4.6, 5.5), '#0c0a10', ink=False)
    line(c, [(-12, -66), (12, -66)], lw=5); [cel(c, ellipse_path(k * 19, 88, 17, 12), '#1c1820', light=(2, -2), lw=5) for k in (-1, 1)]; c.restore()
CL = ('#6a7a5a', '#7a5a5a', '#5a6a86', '#8a7a4a', '#6a5a7a')
def _coffin(c, x, y, s, t, i, opened):
    c.save(); c.translate(x, y); c.scale(s, s); sh = P(('M', -46, -122), ('L', 46, -122), ('L', 66, -62), ('L', 42, 122), ('L', -42, 122), ('L', -66, -62), ('Z',)); cel(c, sh, '#8a6244', light=(8, -8), lw=8)
    if opened: flat(c, P(('M', -34, -108), ('L', 34, -108), ('L', 50, -60), ('L', 32, 108), ('L', -32, 108), ('L', -50, -60), ('Z',)), '#1c1216', lw=5); c.save(); c.translate(0, 20); _person(c, .74, t, i, cl=CL[i % 5]); c.restore()
    else: line(c, [(0, -80), (0, 70)], lw=6, c='#5a3a28'); line(c, [(-26, -46), (26, -46)], lw=6, c='#5a3a28'); [flat(c, ellipse_path(a, b, 5, 5), '#e0c060', lw=2) for a in (-32, 32) for b in (-100, 100)]
    c.restore()
@pr
def coffins(c, t, o):   # two rows of eight and one on top. o=open shows who is inside
    flat(c, P(('M', -520, 30), ('C', -600, -420, -430, -860, 0, -900), ('C', 430, -860, 600, -420, 520, 30), ('Z',)), '#0a080e', lw=OUT)
    for j in range(2): [_coffin(c, (i - 3.5) * 118, -120 - j * 262, .84, t, i + j * 8, o == 'open') for i in range(8)]
    if t > .9 or o == 'open': _coffin(c, 0, -648, .84, t, 16, o == 'open')
@pr
def coffin1(c, t, o):   # one of them, up close; the lid slides away
    c.save(); c.translate(0, -420); c.scale(3.1, 3.1); _coffin(c, 0, 0, 1, t, 2, True); q = max(0, min(1, (t - .7) / .8)) if o != 'open' else 1; q = q * q * (3 - 2 * q)
    if q < 1 or o != 'open': c.translate(q * 170, q * 46); c.rotate(q * .5); _coffin(c, 0, 0, 1.02, t, 0, False)
    c.restore()
@pr
def doll(c, t, o): c.save(); c.translate(0, -330); c.rotate(.03 * math.sin(t * 1.7)); _person(c, 3.1, t); c.restore()
@pr
def bellgrave(c, t, o):   # a grave with a bell on a post. o=still: not ringing
    flat(c, ellipse_path(20, 0, 400, 54), '#3a2c28', lw=8); cel(c, P(('M', -300, 0), ('L', -300, -330), ('C', -300, -500, 0, -500, 0, -330), ('L', 0, 0), ('Z',)), '#8a8a96', light=(12, -8), lw=OUT); S.text(c, 'R.I.P.', -150, -290, 104, '#4a4a58', font='Bangers', stroke=0, shadow=False)
    line(c, [(220, 6), (220, -560)], lw=36); line(c, [(220, 0), (220, -556)], lw=20, c='#6a4a34'); line(c, [(214, -540), (72, -540)], lw=32); line(c, [(220, -540), (76, -540)], lw=17, c='#6a4a34')
    a = 0 if o == 'still' else math.sin(t * 13) * .5 * (1 if t % 2.6 < 1.5 else .15); c.save(); c.translate(96, -524); c.rotate(a); cel(c, P(('M', -20, 0), ('L', 20, 0), ('C', 56, 24, 52, 84, 82, 118), ('L', -82, 118), ('C', -52, 84, -56, 24, -20, 0), ('Z',)), '#d8a838', light=(8, -8), lw=9); flat(c, ellipse_path(-a * 40, 128, 17, 17), '#6a4a20', lw=6); c.restore()
    curve(c, (96, -400), (110 + a * 60, -260), (84 - a * 60, -130), (96, 4), lw=7, c='#d8ccb0')
@pr
def glassgrave(c, t, o):   # the grave with a window. o=cloudy: only fog behind the glass
    cel(c, P(('M', -440, 40), ('C', -420, -60, -300, -110, 0, -116), ('C', 300, -110, 420, -60, 440, 40), ('Z',)), '#4e5e46', light=(12, -10), lw=OUT); c.save(); c.translate(0, -330); box(c, -250, -250, 500, 500, '#9a9aa4'); flat(c, poly_path([(-196, -196), (196, -196), (196, 196), (-196, 196)]), '#0b0d14', lw=8)
    if o != 'cloudy': c.save(); c.rectangle(-192, -192, 384, 384); c.clip(); c.translate(0, 110 + 60 * max(0, 1 - t / 1.6)); _person(c, 2.3, t, cl='#3a3a4a'); c.restore()
    c.rectangle(-192, -192, 384, 384); c.set_source_rgba(.75, .82, .86, .80 if o == 'cloudy' else .16); c.fill(); line(c, [(-150, 150), (-20, -170)], lw=16, c='#ffffff') if o != 'cloudy' else [curve(c, (x, -170), (x + 40, -60), (x - 50, 60), (x + 10, 170), lw=12, c='#b8c4c8') for x in (-110, 0, 110)]; c.restore()
@pr
def funhouse(c, t, o):
    box(c, -470, -760, 940, 760, '#5a2a4a'); [box(c, -470 + i * 188, -760, 94, 760, '#7a3a3a', 6) for i in range(5)]; cel(c, P(('M', -130, 0), ('L', -130, -250), ('C', -130, -410, 130, -410, 130, -250), ('L', 130, 0), ('Z',)), '#06040a', light=(0, 0), lw=OUT)
    if t > 1.2: eyepair(c, 0, -210, .8, t, '#ff7a3a')
    box(c, -430, -720, 860, 220, '#1c1424'); S.text(c, 'LAFF IN THE DARK', 0, -574, 118, '#ffce4a' if (t % 1.7) > .12 else '#5a4a2a', font='Bangers', stroke=0, shadow=False); [flat(c, ellipse_path(-400 + i * 100, -748, 15, 15), '#ffe28a' if (i + int(t * 3)) % 3 else '#6a4a2a', lw=5) for i in range(9)]
@pr
def dummy(c, t, o):   # the glowing figure in the funhouse. o=arm: the arm has come off
    k = '#ff7a3a'; glow(c, 0, -420, 520, k, .34 + .08 * math.sin(t * 5)); a = .035 * math.sin(t * 1.1); c.save(); c.rotate(a)
    for x in (-52, 52): cel(c, P(('M', x - 38, -330), ('L', x + 38, -330), ('L', x + 26, -10), ('L', x - 26, -10), ('Z',)), '#c8542c', light=(6, 0), lw=9)
    cel(c, P(('M', -128, -610), ('Q', 0, -660, 128, -610), ('L', 96, -300), ('L', -96, -300), ('Z',)), '#d8602f', light=(12, -6), lw=OUT); [curve(c, (-66, -560 + i * 52), (-20, -540 + i * 52), (20, -540 + i * 52), (66, -560 + i * 52), lw=8, c='#7a2a18') for i in range(4)]
    cel(c, P(('M', -120, -606), ('L', -176, -560), ('L', -196, -330), ('L', -150, -326), ('L', -128, -500), ('Z',)), '#c8542c', light=(6, 0), lw=9)
    if o == 'arm':
        flat(c, ellipse_path(132, -570, 34, 26), '#f0e6cc', lw=7); flat(c, ellipse_path(136, -570, 13, 10), '#8a3a3a', lw=4); q = min(1, t / .5) ** 2; c.save(); c.translate(240, -540 + 500 * q); c.rotate(1.5 * q); box(c, -26, -20, 52, 230, '#c8542c', 9); line(c, [(0, -76), (0, -14)], lw=30); line(c, [(0, -76), (0, -14)], lw=17, c='#f0e6cc'); c.restore()
    else: cel(c, P(('M', 120, -606), ('L', 176, -560), ('L', 196, -330), ('L', 150, -326), ('L', 128, -500), ('Z',)), '#c8542c', light=(6, 0), lw=9)
    [cel(c, P(('M', k * 88, -820), ('L', k * 118, -965), ('L', k * 22, -870), ('Z',)), '#d8602f', light=(8, -6), lw=OUT) for k in (-1, 1)]
    cel(c, P(('M', -92, -800), ('C', -96, -900, 96, -900, 92, -800), ('C', 92, -730, 54, -668, 0, -662), ('C', -54, -668, -92, -730, -92, -800), ('Z',)), '#e87a44', light=(10, -8), lw=OUT)
    for x in (-38, 38): flat(c, ellipse_path(x, -790, 25, 30), '#1a0a0c', lw=6); glow(c, x, -790, 30, '#ffe08a', .5)
    flat(c, P(('M', -46, -712), ('Q', 0, -690, 46, -712), ('L', 40, -700), ('Q', 0, -672, -40, -700), ('Z',)), '#1a0a0c', lw=5); [line(c, [(x, -716), (x, -684)], lw=5, c='#f0e6cc') for x in (-24, -8, 8, 24)]; c.restore()
@pr
def beast(c, t, o):   # huge, low, shaggy, and looking at you
    b = math.sin(t * 1.6) * 9; k = '#0c0a12' if o != 'day' else '#5a3022'; k2 = '#1e1a28' if o != 'day' else '#7a4632'; st = '#000004' if o != 'day' else '#1c0e0c'
    tl = [(-400, -390 + b), (-520, -400), (-620, -330), (-660, -230), (-690, -110), (-640, -130), (-630, -70), (-580, -120), (-560, -80), (-520, -170), (-470, -240), (-400, -270)]; flat(c, poly_path(tl), k, lw=8)
    for x, h in ((-330, 250), (-230, 230), (150, 270), (270, 260)): flat(c, P(('M', x - 56, -h), ('L', x + 56, -h), ('L', x + 30, -120), ('L', x + 34, -30), ('L', x + 74, 0), ('L', x - 34, 0), ('L', x - 26, -40), ('L', x - 22, -120), ('Z',)), k, lw=6); [line(c, [(x - 10 + i * 28, 0), (x + 2 + i * 28, 22)], lw=9, c='#d8d0c0') for i in range(3)]
    pts = [(-450, -250), (-440, -400)] + [(-420 + i * 58, -420 - (62 if i % 2 else 8) - 13 * i + b) for i in range(13)] + [(350, -520 + b), (330, -250), (260, -190), (60, -200), (-120, -250), (-300, -200)]
    flat(c, poly_path(pts), k, lw=8); line(c, [(-410 + i * 58, -404 - 13 * i + b) for i in range(12)], lw=22, c=st)
    hx, hy = 330, -560 + b; ruff = [(hx - 40 + (250 if i % 2 else 200) * math.cos(a), hy + 60 + (240 if i % 2 else 190) * math.sin(a)) for i, a in enumerate(j * math.pi / 11 for j in range(22))]; flat(c, poly_path(ruff), k, lw=8)
    j = 26 + 20 * math.sin(t * 2.2)   # long wolf face: ears back, muzzle forward, jaw open
    flat(c, P(('M', hx - 30, hy + 90), ('L', hx + 250, hy + 116 + j), ('L', hx + 236, hy + 150 + j), ('C', hx + 120, hy + 190 + j, hx, hy + 190, hx - 60, hy + 130), ('Z',)), k2, lw=8); flat(c, P(('M', hx + 20, hy + 84), ('L', hx + 250, hy + 78), ('L', hx + 236, hy + 124 + j), ('L', hx + 20, hy + 120), ('Z',)), '#6a1422', lw=5)
    flat(c, P(('M', hx - 140, hy + 60), ('L', hx - 130, hy - 60), ('L', hx - 220, hy - 190), ('L', hx - 80, hy - 128), ('L', hx - 40, hy - 226), ('L', hx + 24, hy - 110), ('C', hx + 80, hy - 70, hx + 110, hy - 20, hx + 260, hy - 6), ('C', hx + 304, hy + 6, hx + 300, hy + 70, hx + 260, hy + 84), ('L', hx + 10, hy + 96), ('C', hx - 60, hy + 110, hx - 120, hy + 100, hx - 140, hy + 60), ('Z',)), k2, lw=8)
    flat(c, ellipse_path(hx + 272, hy + 8, 28, 22), '#050408', ink=False)
    for i in range(6): x = hx + 60 + i * 34; flat(c, poly_path([(x, hy + 80), (x + 24, hy + 80), (x + 12, hy + 112 + (14 if i in (0, 4) else 0))]), '#f4ecd8', lw=3); i < 5 and flat(c, poly_path([(x + 14, hy + 124 + j * (.35 + i * .13)), (x + 34, hy + 126 + j * (.35 + i * .13)), (x + 24, hy + 98 + j * (.35 + i * .13))]), '#f4ecd8', lw=3)
    for x, z in ((hx - 50, 1.), (hx + 46, .86)): glow(c, x, hy - 30, 120 * z, '#ff4a1a', .5); flat(c, P(('M', x - 36 * z, hy - 44), ('Q', x + 6, hy - 48, x + 36 * z, hy - 14), ('Q', x, hy + 4, x - 36 * z, hy - 44), ('Z',)), '#ffb03a', ink=False); flat(c, ellipse_path(x + 4, hy - 27, 6, 13), '#1a0606', ink=False)
@pr
def seance(c, t, o):   # the table everybody sits around, with a candle. o=float: it lifts
    u = (40 + 26 * math.sin(t * 2)) if o == 'float' else 0; c.save(); c.translate(0, -u); c.rotate(.05 * math.sin(t * 1.4) if u else 0); line(c, [(0, -30), (0, -210)], lw=74); line(c, [(0, -30), (0, -210)], lw=54, c='#5a3a2c'); cel(c, ellipse_path(0, -22, 170, 30), '#4a2e24', lw=8); cel(c, ellipse_path(0, -236, 460, 84), '#7a4e36', light=(0, -14), lw=OUT)
    box(c, -26, -400, 52, 150, '#f0e6cc', 8); f = 1 + .15 * math.sin(t * 11); glow(c, 0, -450, 330, '#ffb04a', .42 * f); flat(c, P(('M', 0, -408), ('C', -40, -440, -16, -480, 0, -520 * (.98 + .02 * f)), ('C', 16, -480, 40, -440, 0, -408), ('Z',)), '#ffc04a', lw=6); c.restore()
@pr
def ghost(c, t, o):   # a tall pale woman with holes for eyes
    y = 20 * math.sin(t * 1.1); sw = 16 * math.sin(t * .7); c.push_group(); glow(c, 0, -440 + y, 560, '#a8e0f0', .42)
    w = [(-210 + i * 42, (20 if i % 2 else -70) + 14 * math.sin(t * 2.4 + i) + y) for i in range(11)]
    flat(c, P(('M', *w[0]), *[('L', *q) for q in w[1:]], ('C', 190, -260 + y, 150, -480 + y, 96, -560 + y), ('L', -96, -560 + y), ('C', -150, -480 + y, -190, -260 + y, *w[0]), ('Z',)), '#d4e4ea', lw=7)
    for k in (-1, 1):   # long arms reaching out
        flat(c, P(('M', k * 90, -540 + y), ('C', k * 210, -470 + y, k * 240, -360 + y, k * 250 + sw, -250 + y), ('L', k * 196 + sw, -250 + y), ('C', k * 180, -350 + y, k * 150, -420 + y, k * 80, -450 + y), ('Z',)), '#c4d6de', lw=7); [line(c, [(k * 222 + sw + (i - 1.5) * 16, -256 + y), (k * 222 + sw + (i - 1.5) * 25, -176 + y + 6 * math.sin(t * 3 + i))], lw=11, c='#dfeaee') for i in range(4)]
    flat(c, P(('M', -120, -430 + y), ('C', -170, -600 + y, -130, -850 + y, 0, -856 + y), ('C', 130, -850 + y, 170, -600 + y, 120, -430 + y), ('L', 84, -470 + y), ('L', 60, -410 + y), ('L', -60, -410 + y), ('L', -84, -470 + y), ('Z',)), '#1a1a26', lw=7)
    flat(c, P(('M', -78, -690 + y), ('C', -84, -800 + y, 84, -800 + y, 78, -690 + y), ('C', 76, -610 + y, 40, -540 + y, 0, -536 + y), ('C', -40, -540 + y, -76, -610 + y, -78, -690 + y), ('Z',)), '#eaf2f4', lw=6)
    for x in (-34, 34): flat(c, ellipse_path(x, -690 + y, 21, 29), '#06070c', ink=False); line(c, [(x, -664 + y), (x + 3, -620 + y)], lw=7, c='#20222e')
    flat(c, ellipse_path(0, -596 + y, 17, 30 + 10 * math.sin(t * 1.8)), '#06070c', ink=False); [curve(c, (x, -800 + y), (x * 1.5, -760 + y), (x * 1.2, -700 + y), (x * 1.6 + sw * .4, -600 + y), lw=9, c='#1a1a26') for x in (-46, -14, 40)]
    c.pop_group_to_source(); c.paint_with_alpha(.78 + .14 * math.sin(t * 2.3))
# ------------------------------------------------------------------ sound
def snd(kind):
    T = K.T; SR = K.SR; r = np.random.default_rng(7); n = lambda d: r.standard_normal(len(T(d)))
    if kind == 'sting': t = T(1.9); return (sum(np.sin(2 * np.pi * f * t * (1 + .002 * np.sin(31 * t))) for f in (466, 494, 523, 740, 784, 1109)) * .055 + K.filt(n(1.9), [300, 2500], 'band') * .25 * np.exp(-t * 7) + np.sin(2 * np.pi * np.cumsum(45 + 80 * np.exp(-t * 9)) / SR) * .8 * np.exp(-t * 2.4)) * np.exp(-t * 1.8) * .8
    if kind == 'heart': t = T(1.7); return sum(np.sin(2 * np.pi * np.cumsum(46 + 34 * np.exp(-np.clip(t - q, 0, 9) * 26)) / SR) * np.exp(-np.clip(t - q, 0, 9) * 12) * (t >= q) * g for q, g in ((0, .7), (.24, .5), (.95, .7), (1.19, .5)))
    if kind == 'creak': t = T(1.5); f = 95 + 60 * np.sin(2.1 * t) + 22 * np.sin(9 * t); p = np.cumsum(f) / SR; return K.filt(((p % 1) < .07).astype(float) - .07, [380, 2300], 'band') * np.sin(np.pi * t / 1.5) ** .6 * .75
    if kind == 'steps': t = T(2.4); return sum((np.sin(2 * np.pi * 72 * t) * .6 + K.filt(n(2.4), 500) * .5) * np.exp(-np.clip(t - q, 0, 9) * 30) * (t >= q) for q in (0, .62, 1.24, 1.86)) * .62
    if kind == 'knock': t = T(1.4); return sum((np.sin(2 * np.pi * 165 * t) + .5 * np.sin(2 * np.pi * 390 * t)) * np.exp(-np.clip(t - q, 0, 9) * 48) * (t >= q) for q in (0, .33, .66)) * .5
    if kind == 'bell': t = T(2.6); return sum(sum(np.sin(2 * np.pi * f * (t - q)) * np.exp(-np.clip(t - q, 0, 9) * d) * a for f, d, a in ((1180, 4, .16), (2360, 6, .07), (3190, 9, .05))) * (t >= q) for q in (0, .27, .54, .81, 1.08))
    if kind == 'snap': t = T(.4); return K.filt(n(.4), [500, 5000], 'band') * (np.exp(-t * 70) + .5 * np.exp(-np.clip(t - .06, 0, 9) * 60) * (t > .06)) * 1.1
    if kind == 'growl': t = T(1.9); return K.filt(np.sign(np.sin(2 * np.pi * np.cumsum(52 + 10 * np.sin(5 * t)) / SR)) * (1 + .7 * np.sin(2 * np.pi * 23 * t)) + n(1.9) * .7, 430) * np.sin(np.pi * t / 1.9) ** .7 * .42
    if kind == 'whisper': t = T(1.6); return K.filt(n(1.6), [2600, 7000], 'band') * np.clip(np.sin(2 * np.pi * 3.1 * t) + .3 * np.sin(2 * np.pi * 7 * t), 0, 1) * np.sin(np.pi * t / 1.6) * .22
    raise KeyError(kind)
def creepy(sec):
    """The channel song's tune on a broken music box: half speed, a little out of tune, over a low hum and wind."""
    M = K.Mix(sec); st = 60 / 62 / 4; bar = 16 * st; r = np.random.default_rng(13)
    H = [[(0, 76), (2, 76), (4, 79), (6, 76), (8, 74), (10, 72), (12, 74)], [(0, 74), (2, 74), (4, 76), (6, 74), (8, 71), (10, 69), (12, 67)], [(0, 72), (2, 72), (4, 76), (6, 72), (8, 77), (12, 76)], [(0, 76), (2, 76), (4, 74), (6, 71), (8, 69)]]
    for b in range(int(sec / bar) + 1):
        k = b % 4; run = 0
        if b % 8 != 7: [M.add(K.musicbox(m + r.normal(0, .10) - (.35 if b % 8 == 6 else 0), 1), b * bar + (q + (r.uniform(0, .5) if q > 7 else 0)) * st, .30 * r.uniform(.6, 1), r.uniform(-.4, .4), .9) for q, m in H[k]]
        for q, g in ((0, 1.), (1.3, .6)): M.add(K.thump(), b * bar + q * st, g, 0, .1); M.add(K.thump(), b * bar + (8 + q) * st, g * .9, 0, .1)
        [M.add(K.saws(m, bar * 1.08, 420, 1.2), b * bar, .16, p, .5) for m, p in ((33, 0), (45.12, -.3), (46 if k == 3 else 45, .3))]
        if b % 4 == 2: M.add(K.saws(88.5, bar * .9, 5000, 1.5) * .3, b * bar, .06, .5, .9)
    t = K.T(sec + .5); w = K.filt(np.random.default_rng(3).standard_normal(len(t)), [180, 900], 'band') * (.5 + .5 * np.sin(2 * np.pi * t / 7.3) * np.sin(2 * np.pi * t / 4.1)); M.add(w, 0, .16, 0, .4)
    return M.out(2.8)
K.TRACKS['creepy'] = creepy
def lay(fx, sr, items):
    """drop sounds into the effects track: items = [(seconds, name)]"""
    from scipy.signal import resample_poly
    for t, k in items:
        x = resample_poly(snd(k), 1, K.SR // sr); i = max(0, int(t * sr)); x = x[:max(0, len(fx) - i)]; fx[i:i + len(x)] += x.astype(fx.dtype) * .8
@pr
def book(c, t, o):   # an old open book
    c.save(); c.translate(0, -150); c.rotate(-.04)
    for k in (-1, 1): cel(c, P(('M', 0, 90), ('C', k * 60, 50, k * 190, 50, k * 250, 84), ('L', k * 250, -150), ('C', k * 190, -186, k * 60, -186, 0, -140), ('Z',)), '#efe2c4', light=(8, -8), lw=OUT); [curve(c, (k * 40, -110 + i * 38), (k * 90, -130 + i * 38), (k * 160, -130 + i * 38), (k * 214, -112 + i * 38), lw=6, c='#a8926a') for i in range(5)]
    c.restore()
