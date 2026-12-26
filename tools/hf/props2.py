"""Extra props: emus, a machine gun, wheat, a wooden pail, falling meat, vultures, a palace, a glass vial."""
import math, random
from rig import cel, flat, line, curve, P, jag, shade, dark, lite, ellipse_path
from draw import poly_path
def text(*a, **k):
    import scene; scene.text(*a, **k)
W, H = 1080, 1920
def emu(ctx, t, gait=0., ex='neutral', c='#6e5a4a'):
    b = abs(math.sin(t * gait)) * 26 if gait else math.sin(t * 2) * 5; ph = t * gait
    for far in (True, False):   # legs
        a = math.sin(ph + (math.pi if far else 0)) * .75 if gait else (.06 if far else -.06); kn = max(0, math.sin(ph + (math.pi if far else 0) + 1.2)) * 1.1 if gait else 0
        lc = '#5a4c44' if far else '#77675a'; x0, y0 = (30 if far else -14), 90 - b; x1, y1 = x0 + math.sin(a) * 150, y0 + math.cos(a) * 150; a2 = a - kn; x2, y2 = x1 + math.sin(a2) * 170, y1 + math.cos(a2) * 170
        line(ctx, [(x0, y0), (x1, y1), (x2, y2)], lw=40); line(ctx, [(x0, y0), (x1, y1), (x2, y2)], lw=26, c=lc)
        for dx in (-34, 14, 54): line(ctx, [(x2, y2), (x2 + dx, y2 + 20)], lw=26); line(ctx, [(x2, y2), (x2 + dx, y2 + 20)], lw=13, c=lc)
        cel(ctx, ellipse_path(x0 + math.sin(a) * 46, y0 + math.cos(a) * 46, 52, 78, -a), dark(c, .12) if far else c, lw=7)
    ctx.save(); ctx.translate(0, -b)
    sway = math.sin(t * (gait or 2.) + .6) * (.07 if gait else .03)
    ctx.save(); ctx.translate(150, -60); ctx.rotate(sway)   # neck and head
    cel(ctx, P(('M', -70, 40), ('C', -10, -60, -4, -190, 20, -330), ('L', 76, -330), ('C', 70, -200, 74, -60, 40, 60), ('Z',)), '#8fa6bc', light=(8, -6))
    fr = [(-64, 36), (-30, -30), (-44, -60), (-12, -90), (-24, -124), (2, -150), (22, -112), (40, -150), (50, -100), (72, -70), (58, -30), (76, 6), (40, 62)]; cel(ctx, P(('M', *fr[0]), *jag(fr, 4), ('Z',)), c, light=(8, -8), lw=7)
    cel(ctx, P(('M', 4, -330), ('C', -14, -420, 60, -450, 116, -410), ('C', 140, -390, 138, -340, 100, -322), ('C', 60, -306, 20, -300, 4, -330), ('Z',)), '#54606e', light=(6, -8))
    o = .5 + .5 * math.sin(t * 9) if ex == 'shout' else 0
    cel(ctx, P(('M', 112, -398), ('C', 170, -400, 206, -380, 222, -356), ('L', 118, -352), ('Z',)), '#3a3640', lw=7); cel(ctx, P(('M', 112, -352), ('L', 206, -348 + o * 34), ('C', 180, -326 + o * 30, 130, -326 + o * 10, 104, -330), ('Z',)), '#4a4450', lw=7)
    cr = [(0, -350), (-34, -380), (-4, -392), (-22, -436), (16, -424), (22, -474), (48, -434), (76, -470), (84, -424), (112, -440), (108, -404), (60, -412), (20, -380)]; cel(ctx, P(('M', *cr[0]), *jag(cr, 4), ('Z',)), '#2c2630', light=(5, -5), lw=7)
    bl = (t * .41) % 1 > .95
    if bl: line(ctx, [(62, -378), (98, -376)], lw=9)
    else:
        flat(ctx, ellipse_path(80, -380, 25, 25), '#f08a2c', lw=7); flat(ctx, ellipse_path(87, -379, 11, 12), '#1c1518', ink=False); flat(ctx, ellipse_path(91, -385, 4, 4), '#ffffff', ink=False)
        if ex in ('angry', 'shout'): line(ctx, [(52, -412), (112, -394)], lw=13)
    ctx.restore()
    pts = [(190, -30), (170, -120), (110, -150), (60, -196), (10, -168), (-50, -204), (-90, -160), (-150, -170), (-170, -116), (-226, -100), (-216, -50), (-262, -14), (-226, 16), (-244, 66), (-186, 68), (-176, 116), (-120, 98), (-84, 146), (-40, 108), (10, 148), (46, 102), (96, 122), (116, 74), (164, 60), (160, 14), (190, -30)]
    cel(ctx, P(('M', *pts[0]), *jag(pts, 7), ('Z',)), c, light=(14, -16), lw=8)
    for x, y in ((-140, -70), (-60, -100), (30, -90), (-100, 0), (-10, -10), (80, -20), (-50, 70), (40, 60)): curve(ctx, (x - 34, y + 18), (x - 10, y - 8), (x + 14, y - 4), (x + 34, y + 12), lw=6, c=shade(c, .5))
    ctx.restore()
def extra(ctx, k, t, opt):
    if k == 'emu': o = opt or {}; emu(ctx, t + o.get('ph', 0), o.get('gait', 0), o.get('ex', 'neutral'), o.get('c', '#6e5a4a'))
    elif k == 'lewisgun':
        j = math.sin(t * 40) * 5 if opt == 'fire' else 0
        for x in (-70, 60): line(ctx, [(0, -40), (x, 130)], lw=24); line(ctx, [(0, -40), (x, 130)], lw=12, c='#5a5866')
        ctx.translate(j, 0); cel(ctx, poly_path([(-330, -70), (-180, -96), (-170, -20), (-250, -14), (-330, 10)]), '#8a5a3c'); cel(ctx, poly_path([(-184, -100), (60, -100), (60, -24), (-184, -24)]), '#5c5a68', light=(6, -8)); cel(ctx, poly_path([(50, -112), (330, -104), (330, -24), (50, -14)]), '#777484', light=(6, -10)); cel(ctx, poly_path([(330, -82), (396, -80), (396, -46), (330, -44)]), '#43414e')
        cel(ctx, ellipse_path(-50, -118, 116, 30), '#4a4856', light=(6, -6)); line(ctx, [(-150, -24), (-168, 44)], lw=26); line(ctx, [(-150, -24), (-168, 44)], lw=14, c='#8a5a3c')
        if opt == 'fire' and int(t * 12) % 2: s = 1 + .3 * math.sin(t * 50); cel(ctx, poly_path([(400 + (150 if i % 2 == 0 else 62) * s * math.cos(i * math.pi / 6), -62 + (96 if i % 2 == 0 else 42) * s * math.sin(i * math.pi / 6)) for i in range(12)]), '#ffd23c', light=(4, -4))
    elif k == 'wheat':
        rnd = random.Random(4)
        for r in range(3):
            for i in range(26):
                x = -600 + i * 48 + rnd.uniform(-14, 14); y = r * 70; h = rnd.uniform(230, 310) - r * 30; s = math.sin(t * 1.7 + i * .5 + r) * 16; c = ('#c8963c', '#dcae50', '#ecc468')[r]
                line(ctx, [(x, y), (x + s * .5, y - h * .6), (x + s, y - h)], lw=13); line(ctx, [(x, y), (x + s * .5, y - h * .6), (x + s, y - h)], lw=6, c=c)
                for q in range(4): cel(ctx, ellipse_path(x + s + (9 if q % 2 else -9), y - h - q * 20, 12, 18, .5 if q % 2 else -.5), c, light=(3, -3), lw=4)
        flat(ctx, poly_path([(-640, 130), (640, 130), (640, 700), (-640, 700)]), '#dcae50', ink=False)
    elif k == 'pail':
        ctx.rotate(math.sin(t * 2.2) * .04); curve(ctx, (-128, -200), (-120, -400), (120, -400), (128, -200), lw=20); curve(ctx, (-128, -200), (-120, -400), (120, -400), (128, -200), lw=9, c='#8a8794')
        cel(ctx, poly_path([(-140, -210), (140, -210), (108, 60), (-108, 60)]), '#a8703e', light=(16, -8), lw=9)
        for x in (-76, -24, 28, 80): line(ctx, [(x * 1.06, -206), (x * .8, 58)], lw=5, c='#6e4526')
        for y, w in ((-150, 134), (4, 116)): cel(ctx, poly_path([(-w, y), (w, y), (w - 5, y + 32), (-w + 5, y + 32)]), '#77748a', light=(5, -5), lw=6)
        cel(ctx, ellipse_path(0, -210, 141, 34), '#c08a54', lw=8); flat(ctx, ellipse_path(0, -206, 112, 22), '#4a2e20', lw=5)
        if opt == 'stand': cel(ctx, poly_path([(-190, 70), (190, 70), (220, 420), (-220, 420)]), '#e8dcc6', light=(12, -10), lw=9); cel(ctx, poly_path([(-220, 50), (220, 50), (220, 104), (-220, 104)]), '#f4ecd8', lw=8)
    elif k == 'well':
        for x in (-150, 150): cel(ctx, poly_path([(x - 18, -120), (x - 18, -460), (x + 18, -460), (x + 18, -120)]), '#8a5a3c')
        cel(ctx, poly_path([(-230, -440), (0, -590), (230, -440)]), '#a8483c', light=(8, -12), lw=9); cel(ctx, poly_path([(-190, -130), (190, -130), (170, 110), (-170, 110)]), '#b0a8a4', light=(14, -10), lw=9)
        for y in (-70, 0, 60): line(ctx, [(-176, y), (176, y)], lw=5, c='#7e767c')
        cel(ctx, ellipse_path(0, -134, 196, 44), '#c8c0ba', lw=8); flat(ctx, ellipse_path(0, -130, 150, 28), '#3a3444', lw=5); line(ctx, [(0, -500), (0, -140)], lw=8, c='#6e4526')
    elif k == 'meat':
        cel(ctx, P(('M', -70, 20), ('C', -96, -50, -30, -84, 20, -66), ('C', 84, -70, 96, 0, 60, 40), ('C', 20, 76, -50, 66, -70, 20), ('Z',)), '#c8404c', light=(8, -9), lw=8); curve(ctx, (-50, 6), (-20, -30), (20, 24), (54, -18), lw=11, c='#f6c8c0')
    elif k == 'meatfall':
        rnd = random.Random(5)
        for i in range(opt or 15):
            x = rnd.uniform(-500, 500); v = rnd.uniform(620, 900); y = (rnd.uniform(0, 2100) + t * v) % 2100 - 1050; ctx.save(); ctx.translate(x, y); ctx.rotate(t * rnd.uniform(-5, 5) + i); s = rnd.uniform(.55, 1.05); ctx.scale(s, s); extra(ctx, 'meat', t, None); ctx.restore()
    elif k == 'vulture':
        fl = math.sin(t * 6 + (opt or 0)); ctx.translate(0, fl * -14)
        for sgn in (-1, 1):
            ctx.save(); ctx.scale(sgn, 1); ctx.rotate(-.16 - fl * .22); w = [(30, -10), (120, -84), (260, -96), (390, -40), (352, -22), (372, 14), (316, 6), (322, 46), (262, 24), (258, 64), (200, 34), (180, 66), (130, 36), (60, 40)]; cel(ctx, P(('M', *w[0]), *jag(w, 6), ('Z',)), '#3e3640', light=(6, -10)); ctx.restore()
        cel(ctx, ellipse_path(0, 16, 62, 92), '#4c424e'); cel(ctx, poly_path([(-40, 90), (40, 90), (54, 150), (0, 134), (-54, 150)]), '#3e3640'); cel(ctx, ellipse_path(0, -74, 62, 24), '#e8dcd0', lw=7); cel(ctx, ellipse_path(8, -108, 36, 38), '#d8707a'); cel(ctx, poly_path([(30, -122), (76, -104), (66, -78), (34, -92)]), '#f0dcb0', lw=6)
        flat(ctx, ellipse_path(18, -118, 11, 11), '#ffffff', lw=5); flat(ctx, ellipse_path(20, -117, 5, 5), '#1c1518', ink=False)
    elif k == 'palace':
        hit = opt == 'hit'; ctx.rotate(math.sin(t * 30) * .004 if hit else 0)
        cel(ctx, poly_path([(-440, 0), (-440, -430), (440, -430), (440, 0)]), '#f0e6d4', light=(18, -10), lw=9); cel(ctx, poly_path([(-470, -430), (0, -540), (470, -430)]), '#b8584a', light=(10, -10), lw=9)
        for y in (-400, -270, -140):
            cel(ctx, poly_path([(-470, y), (470, y), (470, y + 22), (-470, y + 22)]), '#d8c4a4', lw=7)
            for x in range(-400, 401, 100): line(ctx, [(x, y + 22), (x, y + 126)], lw=14); line(ctx, [(x, y + 22), (x, y + 126)], lw=6, c='#ffffff'); flat(ctx, poly_path([(x + 26, y + 46), (x + 74, y + 46), (x + 74, y + 126), (x + 26, y + 126)]) if x < 400 else ellipse_path(0, 0, 0.1, .1), '#5a7486', lw=5)
        line(ctx, [(0, -540), (0, -740)], lw=18); line(ctx, [(0, -540), (0, -740)], lw=8, c='#d8c4a4'); w = math.sin(t * 5) * 14; cel(ctx, P(('M', 6, -736), ('C', 60, -760 + w, 110, -710 - w, 170, -734 + w), ('L', 170, -630 + w), ('C', 110, -610 - w, 60, -654 + w, 6, -632), ('Z',)), '#c8323a', lw=7)
        if hit:
            for i, (x, y) in enumerate(((-230, -260), (180, -330), (40, -120))):
                q = (t * 1.2 + i * .37) % 1; s = .4 + q; ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
                if q < .75: cel(ctx, poly_path([(math.cos(j * math.pi / 8 + i) * (170 if j % 2 == 0 else 92), math.sin(j * math.pi / 8 + i) * (170 if j % 2 == 0 else 92)) for j in range(16)]), '#ff9a3c', light=(4, -4)); flat(ctx, poly_path([(math.cos(j * math.pi / 6 + i) * (92 if j % 2 == 0 else 48), math.sin(j * math.pi / 6 + i) * (92 if j % 2 == 0 else 48)) for j in range(12)]), '#ffe27a', ink=False)
                ctx.restore()
    elif k == 'vial':
        cel(ctx, poly_path([(-120, -60), (120, -60), (120, -600), (-120, -600)]), '#d8ecf0', light=(18, -6), lw=9); flat(ctx, poly_path([(-108, -72), (108, -72), (108, -480), (-108, -480)]), '#ecd8a0', ink=False); ctx.save(); ctx.translate(0, -210 + math.sin(t * 1.6) * 16); ctx.rotate(math.sin(t) * .2); extra(ctx, 'meat', t, None); ctx.restore()
        cel(ctx, poly_path([(-94, -590), (94, -590), (104, -690), (-104, -690)]), '#a8703e'); line(ctx, [(-84, -540), (-84, -120)], lw=14, c='#ffffff'); cel(ctx, poly_path([(-116, -470), (116, -470), (116, -350), (-116, -350)]), '#fff6dc', lw=6); text(ctx, 'OLYMPIA', 0, -418, 50, '#4a2c20', font='Bangers', stroke=0, shadow=False); text(ctx, 'SPRINGS', 0, -366, 50, '#4a2c20', font='Bangers', stroke=0, shadow=False)
    elif k == 'apples':
        for x, y in ((-90, 0), (0, 10), (92, -2), (-44, -70), (50, -72)): cel(ctx, ellipse_path(x, y, 52, 48), '#a8683c' if (x + y) % 4 else '#c8504a', light=(6, -8), lw=7); line(ctx, [(x, y - 44), (x + 8, y - 66)], lw=9); flat(ctx, ellipse_path(x + 14, y + 8, 12, 9), '#5a3a28', ink=False)
        for i in range(3): curve(ctx, (-60 + i * 60, -140), (-90 + i * 60, -180), (-30 + i * 60, -200 - 10 * math.sin(t * 4 + i)), (-60 + i * 60, -250), lw=9, c='#8aa84a')
    else: return False
    return True
_x = extra
def head(ctx, t, c='#8d8a92', kind='rat', roll=0):
    """A lumpy papier-mache fake head lying on a pillow."""
    ctx.save(); ctx.rotate(roll)
    ears = {'rat': [(-70, -170, 58, 58), (70, -178, 58, 58)], 'coyote': []}[kind]
    for x, y, a, b in ears: cel(ctx, ellipse_path(x, y, a, b), c); flat(ctx, ellipse_path(x, y + 6, a * .6, b * .6), '#e0a8a8', lw=5)
    if kind == 'coyote':
        for s in (-1, 1): cel(ctx, poly_path([(s * 24, -170), (s * 92, -280), (s * 116, -120)]), c)
    pts = [(math.cos(i * math.pi / 9) * (138 + 9 * math.sin(i * 5.3)), -60 + math.sin(i * math.pi / 9) * (124 + 9 * math.cos(i * 4.1))) for i in range(18)]; cel(ctx, poly_path(pts), c, light=(12, -14))
    cel(ctx, ellipse_path(14, -14, 74, 50), '#e8dcc8', light=(6, -6), lw=7); flat(ctx, ellipse_path(16, -46, 25, 17), '#2a2024', lw=5); curve(ctx, (-22, 8), (0, 22), (30, 22), (54, 4), lw=8)
    for x in (-54, 62): curve(ctx, (x - 30, -86), (x - 12, -70), (x + 12, -70), (x + 30, -86), lw=11)
    for a, b, d, e in ((-104, -110, -70, -60), (-90, -6, -50, 20), (88, -120, 112, -80)): line(ctx, [(a, b), ((a + d) / 2 + 8, (b + e) / 2), (d, e)], lw=5, c=shade(c, .6))
    hr = [(-96, -150), (-76, -196), (-52, -164), (-30, -214), (-6, -170), (20, -218), (40, -170), (72, -200), (84, -146), (30, -138), (-40, -138), (-96, -150)]; cel(ctx, P(('M', *hr[0]), *jag(hr, 5), ('Z',)), '#4a3228', light=(5, -5), lw=7); ctx.restore()
def extra(ctx, k, t, opt):
    if k == 'dummy': o = opt or {}; head(ctx, t, o.get('c', '#8d8a92'), o.get('k', 'rat'), o.get('roll', 0) + math.sin(t * 2) * .02)
    elif k == 'bed':   # head on a pillow, blanket pulled up; opt = the head
        o = opt or {}; u = min(1, max(0, (t - o['fall']) / .5)) if 'fall' in o else 0
        cel(ctx, poly_path([(-330, 60), (430, 60), (430, 130), (-330, 130)]), '#6a6876', lw=9)
        for x in (-300, 400): cel(ctx, poly_path([(x - 16, 130), (x + 16, 130), (x + 16, 250), (x - 16, 250)]), '#55535f', lw=7)
        cel(ctx, P(('M', -320, 60), ('C', -350, -40, -300, -70, -190, -62), ('C', -90, -70, -30, -40, -50, 60), ('Z',)), '#f4f0ea', light=(6, -10))
        cel(ctx, P(('M', -70, 64), ('C', -90, -90, 40, -150, 180, -128), ('C', 320, -120, 420, -60, 430, 64), ('Z',)), '#7a8a6a', light=(10, -14))
        for x in (60, 200, 330): curve(ctx, (x, -110), (x + 18, -60), (x + 4, 0), (x + 20, 56), lw=6, c='#5a6a4e')
        ctx.save(); ctx.translate(-186 - u * 170, -40 + u * u * 330 - math.sin(u * math.pi) * 60); ctx.scale(.86, .86); head(ctx, t, o.get('c', '#8d8a92'), o.get('k', 'rat'), -.25 - u * 4.6); ctx.restore()
    elif k == 'spoon': ctx.rotate(.6 + math.sin(t * 16) * .06); cel(ctx, poly_path([(-16, -20), (16, -20), (12, 330), (-12, 330)]), '#b8bcc8', light=(4, 0)); cel(ctx, ellipse_path(0, -90, 62, 92), '#ccd0da', light=(10, -12)); flat(ctx, ellipse_path(4, -88, 40, 66), '#a4a8b6', ink=False)
    elif k == 'vent':
        cel(ctx, poly_path([(-250, -190), (250, -190), (250, 190), (-250, 190)]), '#a8a4aa', light=(10, -10), lw=9); r = random.Random(3); h = [(math.cos(i * math.pi / 11) * r.uniform(170, 214), math.sin(i * math.pi / 11) * r.uniform(120, 158)) for i in range(22)]; cel(ctx, poly_path(h), '#1c1822', light=(0, 0), lw=9)
        for a, b in ((-226, -150), (214, 150), (-210, 156), (220, -140)): line(ctx, [(a, b), (a * .8, b * .84)], lw=6, c='#6a6670')
        for i in range(8): q = (t * .9 + i * .13) % 1; flat(ctx, ellipse_path(-120 + i * 36, 150 + q * 300, 11 - q * 5, 9 - q * 4), '#c8c4ca', lw=4)
    elif k == 'coat':
        cel(ctx, P(('M', -60, -210), ('L', 60, -210), ('L', 190, -120), ('L', 226, 110), ('L', 150, 124), ('L', 126, -20), ('L', 140, 230), ('L', -140, 230), ('L', -126, -20), ('L', -150, 124), ('L', -226, 110), ('L', -190, -120), ('Z',)), '#e8c23c', light=(14, -12)); line(ctx, [(0, -200), (0, 226)], lw=8, c='#a8842a')
        for y in (-120, -30, 60, 150): flat(ctx, ellipse_path(20, y, 11, 11), '#6a4a34', lw=4)
    elif k == 'concertina':
        s = 90 + 60 * math.sin(t * 5)
        for i in range(7): x = -s + i * s / 3; cel(ctx, poly_path([(x - 14, -108), (x + 14, -92), (x + 14, 92), (x - 14, 108)]), ('#c8323a', '#a8282f')[i % 2], light=(4, 0), lw=6)
        for sg in (-1, 1): cel(ctx, poly_path([(sg * (s + 16), -120), (sg * (s + 86), -100), (sg * (s + 86), 100), (sg * (s + 16), 120)]), '#7a4a30', light=(5, -5)); [flat(ctx, ellipse_path(sg * (s + 52), y, 11, 11), '#f4ecd8', lw=4) for y in (-50, 0, 50)]
    elif k == 'wallet':
        ctx.rotate(math.sin(t * 1.4) * .06); cel(ctx, poly_path([(-150, -100), (150, -100), (150, 100), (-150, 100)]), '#7a4a30', light=(8, -8), lw=9); cel(ctx, poly_path([(60, -40), (170, -40), (170, 40), (60, 40)]), '#8e5a3c'); flat(ctx, ellipse_path(100, 0, 14, 14), '#e0b040', lw=5)
        ctx.set_source_rgba(.85, .95, 1, .35); poly_path([(-190, -140), (200, -140), (190, 150), (-200, 140)])(ctx); ctx.fill_preserve(); ctx.set_source_rgba(.4, .55, .65, .8); ctx.set_line_width(6); ctx.stroke()
    elif k == 'paddle': ctx.rotate(1.2 + math.sin(t * 1.2) * .05); cel(ctx, poly_path([(-16, -300), (16, -300), (16, 160), (-16, 160)]), '#a8703e'); cel(ctx, poly_path([(-70, 130), (70, 130), (56, 340), (-56, 340)]), '#c08a54', light=(8, -6)); [flat(ctx, ellipse_path(x, y, 8, 8), '#5a5866', ink=False) for x, y in ((-30, 170), (30, 170), (0, 210))]
    else: return _x(ctx, k, t, opt)
    return True
