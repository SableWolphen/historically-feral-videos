"""Props for the remakes 195 to 206: penguin, headless chicken, balloons, straw hat, stone giant, dead pope, Berlin Wall, axe, microphones."""
import math, random
from rig import cel, flat, line, curve, P, jag, shade, dark, lite, ellipse_path
from draw import poly_path
E_ = ellipse_path
from props4 import P4
from props5 import P5; P4.update(P5)
def _bs():
    import draw as D
    return D.spec('beaver')
def penguin(ctx, t, o):
    g = o.get('gait', 0); a = math.sin(t * g) * .09 if g else math.sin(t * 1.8) * .015; ctx.rotate(a); sal = o.get('salute')
    for x in (-62, 62):
        up = max(0, math.sin(t * g + (0 if x < 0 else math.pi))) * 26 if g else 0
        cel(ctx, P(('M', x - 56, 322 - up), ('C', x - 50, 280 - up, x + 40, 280 - up, x + 66, 322 - up), ('Z',)), '#4a4450', light=(4, -5), lw=8)
    cel(ctx, P(('M', -120, 260), ('L', -200, 330), ('L', -70, 306), ('Z',)), '#3a4458')
    cel(ctx, P(('M', 0, -250), ('C', 130, -240, 190, -40, 176, 120), ('C', 168, 260, 100, 312, 0, 312), ('C', -110, 312, -178, 260, -182, 120), ('C', -190, -40, -120, -240, 0, -250), ('Z',)), '#5a6a86', light=(16, -14), lw=9)
    flat(ctx, P(('M', 34, -170), ('C', 130, -130, 158, 0, 146, 130), ('C', 136, 250, 80, 296, 14, 296), ('C', -60, 290, -96, 220, -92, 100), ('C', -88, -40, -50, -150, 34, -170), ('Z',)), '#fbf6ea', lw=6)
    flat(ctx, P(('M', 24, -172), ('C', 90, -170, 128, -110, 140, -40), ('C', 90, -90, 0, -100, -66, -70), ('C', -50, -130, -20, -166, 24, -172), ('Z',)), '#f8c34a', ink=False)
    # wings
    cel(ctx, P(('M', -150, -90), ('C', -230, -10, -240, 110, -216, 190), ('C', -180, 170, -140, 80, -128, -10), ('Z',)), '#4a5872', lw=8)
    if sal: cel(ctx, P(('M', 140, -80), ('C', 230, -60, 270, -180, 150, -330), ('C', 120, -330, 116, -310, 134, -290), ('C', 180, -210, 170, -150, 116, -130), ('Z',)), '#4a5872', lw=8)
    else: cel(ctx, P(('M', 146, -90), ('C', 226, -10, 236, 110, 212, 190), ('C', 176, 170, 140, 80, 126, -10), ('Z',)), '#4a5872', lw=8)
    # head
    cel(ctx, P(('M', -96, -250), ('C', -120, -390, -40, -450, 40, -440), ('C', 120, -430, 150, -350, 126, -270), ('C', 100, -210, -80, -200, -96, -250), ('Z',)), '#2e2c3c', light=(12, -12), lw=9)
    flat(ctx, P(('M', -70, -262), ('C', -96, -330, -60, -390, -26, -384), ('C', -10, -340, -24, -280, -10, -240), ('C', -34, -232, -58, -240, -70, -262), ('Z',)), '#f8a83a', lw=6)
    tk = .5 + .5 * math.sin(t * 9) if o.get('ex') == 'shout' else 0
    cel(ctx, P(('M', 104, -352), ('C', 170, -356, 230, -330, 262, -296), ('C', 210, -310, 150, -308, 112, -306), ('Z',)), '#2e2c3c', lw=7)
    cel(ctx, P(('M', 110, -306), ('C', 160, -308, 204, -304, 240, -288 + tk * 30), ('C', 190, -280 + tk * 34, 140, -276 + tk * 12, 108, -282), ('Z',)), '#f08a4a', lw=6)
    if (t * .37) % 1 > .95 or o.get('ex') == 'proud': curve(ctx, (34, -350), (46, -372), (78, -372), (90, -350), lw=9, c='#fbf6ea')
    else: flat(ctx, E_(62, -352, 27, 30), '#ffffff', lw=6); flat(ctx, E_(71, -350, 13, 17), '#1c1518', ink=False); flat(ctx, E_(76, -357, 5, 5), '#ffffff', ink=False)
    if o.get('medal', 1):   # his badge, worn on the flipper
        flat(ctx, poly_path([(-212, 40), (-152, 22), (-146, 66), (-206, 86)]), '#c62f36', lw=6); cel(ctx, E_(-180, 54, 19, 19), '#f1b53a', light=(3, -3), lw=5)
    if o.get('stars'):
        for i in range(2): x, y = 60 + i * 52, 40; cel(ctx, poly_path([(x + math.cos(k * math.pi / 5 - math.pi / 2) * (26 if k % 2 == 0 else 11), y + math.sin(k * math.pi / 5 - math.pi / 2) * (26 if k % 2 == 0 else 11)) for k in range(10)]), '#f1b53a', light=(2, -2), lw=5)
def hchicken(ctx, t, o):
    g = o.get('gait', 0); b = abs(math.sin(t * g)) * 22 if g else math.sin(t * 2.2) * 5; ph = t * g; hd = o.get('head')
    for far in (1, 0):
        a = math.sin(ph + (math.pi if far else 0)) * .6 if g else (.08 if far else -.08); x0, y0 = (46 if far else -6), 110 - b; x1, y1 = x0 + math.sin(a) * 150, y0 + math.cos(a) * 150
        line(ctx, [(x0, y0), (x1, y1)], lw=32); line(ctx, [(x0, y0), (x1, y1)], lw=18, c='#e8a53a')
        for dx in (-36, 16, 52): line(ctx, [(x1, y1), (x1 + dx, y1 + 24)], lw=24); line(ctx, [(x1, y1), (x1 + dx, y1 + 24)], lw=12, c='#e8a53a')
    ctx.save(); ctx.translate(0, -b); w = '#f6efe2'
    for i, (x, y) in enumerate(((-290, -190), (-330, -120), (-310, -40))): cel(ctx, P(('M', -120, -30), ('C', -190, y, x + 60, y - 50, x, y), ('C', x + 30, y + 50, -190, y + 90, -110, 40), ('Z',)), ('#3a3440', '#4e4654', '#3a3440')[i], lw=8)
    cel(ctx, P(('M', 150, -190), ('C', 170, -90, 200, 0, 150, 80), ('C', 100, 160, -60, 170, -140, 100), ('C', -220, 20, -190, -80, -110, -80), ('C', -30, -70, 40, -100, 60, -200), ('Z',)), w, light=(16, -16), lw=9)
    for i in range(12): x = -110 + (i % 4) * 66 + (i // 4) * 16; y = -30 + (i // 4) * 50; curve(ctx, (x - 24, y), (x - 14, y + 22), (x + 14, y + 22), (x + 24, y), lw=6, c='#2e2a36')
    fl = math.sin(t * 13) * .28 if g else 0
    ctx.save(); ctx.translate(-10, -20); ctx.rotate(fl); cel(ctx, P(('M', 60, -10), ('C', 20, -60, -90, -50, -150, 20), *jag([(-150, 20), (-120, 40), (-130, 74), (-88, 76), (-80, 106), (-40, 90), (-10, 106), (20, 74)], 6), ('Q', 70, 40, 60, -10), ('Z',)), '#ded2c0', lw=8); ctx.restore()
    # neck ruff, nothing above it
    r = [(44, -196), (52, -236), (74, -214), (92, -250), (110, -216), (134, -244), (142, -210), (170, -220), (164, -176), (110, -160), (56, -168)]
    cel(ctx, P(('M', *r[0]), *jag(r, 5), ('Z',)), w, light=(6, -6), lw=8)
    if hd:
        ctx.save(); ctx.translate(108, -250); cel(ctx, E_(0, -20, 60, 66), w, lw=8)
        cel(ctx, P(('M', -40, -70), ('C', -60, -130, -20, -130, -10, -100), ('C', 0, -150, 40, -140, 30, -96), ('C', 60, -120, 70, -80, 44, -58), ('Z',)), '#d8323a', lw=7)
        cel(ctx, P(('M', 48, -30), ('L', 112, -10), ('L', 50, 14), ('Z',)), '#f0a83a', lw=7); cel(ctx, E_(48, 36, 16, 28), '#d8323a', lw=6)
        flat(ctx, E_(22, -28, 14, 17), '#1c1518', ink=False); flat(ctx, E_(27, -34, 5, 5), '#ffffff', ink=False); ctx.restore()
    ctx.restore()
BC = ('#e0484a', '#4a90d8', '#f4c542', '#5ab86a', '#f08a3a', '#c86ac8', '#fbf6ea')
def balloon(ctx, x, y, r, c, st=True):
    if st: curve(ctx, (x, y + r * 1.2), (x + 8, y + r * 1.5), (x - 8, y + r * 1.8), (x + 2, y + r * 2.2), lw=max(3, r * .07), c='#4a4450')
    flat(ctx, P(('M', x - r * .18, y + r * 1.3), ('L', x, y + r * 1.08), ('L', x + r * .18, y + r * 1.3), ('Z',)), c, lw=max(3, r * .1))
    cel(ctx, P(('M', x, y - r * 1.1), ('C', x + r * 1.1, y - r * 1.1, x + r * 1.1, y + r * .5, x, y + r * 1.16), ('C', x - r * 1.1, y + r * .5, x - r * 1.1, y - r * 1.1, x, y - r * 1.1), ('Z',)), c, light=(r * .12, -r * .12), lw=max(4, r * .13))
    flat(ctx, E_(x + r * .3, y - r * .5, r * .13, r * .22, .5), '#ffffff', ink=False)
def boater(ctx):
    cel(ctx, P(('M', -96, 6), ('L', -90, -84), ('Q', 0, -100, 90, -88), ('L', 96, 2), ('Q', 0, 22, -96, 6), ('Z',)), '#f0d58a', light=(10, -8), lw=8)
    flat(ctx, P(('M', -94, -40), ('Q', 0, -22, 93, -44), ('L', 96, 2), ('Q', 0, 22, -96, 6), ('Z',)), '#c8323a', lw=6)
    for y in (-74, -58): curve(ctx, (-80, y), (-30, y + 10), (30, y + 10), (80, y - 2), lw=3, c='#c8a85a')
    cel(ctx, P(('M', -176, 6), ('Q', 0, 34, 176, -4), ('C', 190, 4, 184, 26, 168, 28), ('Q', 0, 56, -168, 36), ('C', -190, 30, -190, 12, -176, 6), ('Z',)), '#f0d58a', light=(4, -8), lw=8)
def popecap(ctx):
    cel(ctx, P(('M', -88, 8), ('C', -96, -70, -50, -160, 0, -180), ('C', 52, -160, 96, -70, 86, 2), ('Q', 0, 24, -88, 8), ('Z',)), '#fbf6ea', light=(10, -8), lw=8)
    flat(ctx, P(('M', -90, -26), ('Q', 0, -8, 88, -32), ('L', 86, 2), ('Q', 0, 24, -88, 8), ('Z',)), '#f1b53a', lw=6)
def giant(ctx, t, o):
    c = '#b4b0aa'; M = lambda p, **k: cel(ctx, p, c, light=(8, -14), lw=9, **k)
    M(P(('M', 130, -10), ('C', 260, -70, 420, -50, 560, -20), ('C', 620, -60, 640, -20, 626, 30), ('L', 560, 40), ('C', 420, 60, 260, 70, 130, 60), ('Z',)))
    M(P(('M', 120, 20), ('C', 240, -20, 400, 10, 520, 40), ('C', 590, 0, 604, 50, 588, 96), ('L', 516, 96), ('C', 400, 110, 240, 112, 110, 100), ('Z',)))
    M(P(('M', -250, -70), ('C', -140, -120, 60, -110, 170, -40), ('C', 190, 40, 160, 100, 120, 110), ('C', -20, 120, -160, 120, -250, 80), ('Z',)))
    M(P(('M', -230, 0), ('C', -150, -40, -60, -20, 30, 20), ('C', 70, 30, 70, 70, 30, 70), ('C', -60, 70, -150, 70, -220, 60), ('Z',)))
    M(P(('M', -250, 30), ('C', -300, 130, -500, 120, -520, 10), ('C', -530, -100, -420, -160, -330, -130), ('C', -270, -120, -240, -50, -250, 30), ('Z',)))
    curve(ctx, (-440, -56), (-424, -44), (-404, -44), (-390, -58), lw=9, c='#6a665f'); curve(ctx, (-360, -66), (-344, -54), (-324, -54), (-312, -68), lw=9, c='#6a665f')
    curve(ctx, (-396, -40), (-380, 0), (-376, 14), (-350, 8), lw=8, c='#6a665f'); curve(ctx, (-420, 46), (-396, 60), (-360, 58), (-334, 40), lw=9, c='#6a665f')
    r = random.Random(4)
    for i in range(26): x, y = r.uniform(-480, 560), r.uniform(-70, 70); flat(ctx, E_(x, y, r.uniform(3, 7), r.uniform(3, 5)), '#8a867f', ink=False)
def deadpope(ctx, t, o):
    wob = math.sin(t * 2.1) * .035 + o.get('tilt', 0)
    cel(ctx, P(('M', -230, 420), ('L', -230, -300), ('Q', 0, -470, 230, -300), ('L', 230, 420), ('Z',)), '#8a4a34', light=(14, -12), lw=10)
    cel(ctx, P(('M', -180, 420), ('L', -180, -270), ('Q', 0, -400, 180, -270), ('L', 180, 420), ('Z',)), '#c8323a', lw=8)
    for x in (-230, 230): cel(ctx, E_(x, -310, 36, 36), '#f1b53a', lw=8)
    if o.get('empty'): return
    cel(ctx, P(('M', -70, -90), ('C', -190, -60, -200, 160, -210, 420), ('L', 210, 420), ('C', 200, 160, 190, -60, 70, -90), ('Z',)), '#fbf3e0', light=(14, -12), lw=9)
    flat(ctx, P(('M', -40, -96), ('L', 40, -96), ('L', 52, 420), ('L', -52, 420), ('Z',)), '#e0a83a', lw=7)
    for y in (20, 160, 300): line(ctx, [(0, y - 30), (0, y + 34)], lw=12, c='#b8322e'); line(ctx, [(-24, y - 10), (24, y - 10)], lw=12, c='#b8322e')
    for sx in (-1, 1):
        cel(ctx, P(('M', sx * 120, -10), ('C', sx * 210, 60, sx * 240, 150, sx * 220, 220), ('L', sx * 140, 226), ('C', sx * 150, 150, sx * 130, 90, sx * 96, 60), ('Z',)), '#f4ead2', lw=8)
        for k in range(3): line(ctx, [(sx * (160 + k * 20), 224), (sx * (158 + k * 24), 262)], lw=17); line(ctx, [(sx * (160 + k * 20), 224), (sx * (158 + k * 24), 262)], lw=8, c='#f7f0dc')
    ctx.save(); ctx.translate(0, -90); ctx.rotate(wob); B = '#f3ead2'   # a silly fox skull with sleepy eyes
    for sx in (-1, 1): cel(ctx, P(('M', sx * 40, -190), ('L', sx * 116, -270), ('L', sx * 112, -140), ('Z',)), '#c87a4a', lw=8)
    cel(ctx, P(('M', -108, -110), ('C', -112, -220, 112, -220, 108, -110), ('C', 104, -60, 60, -40, 46, 0), ('L', -46, 0), ('C', -60, -40, -104, -60, -108, -110), ('Z',)), B, light=(10, -10), lw=9)
    for sx in (-1, 1): flat(ctx, E_(sx * 48, -112, 30, 34), '#3a2c34', lw=6); line(ctx, [(sx * 48 - 14, -126), (sx * 48 + 14, -98)], lw=8, c=B); line(ctx, [(sx * 48 + 14, -126), (sx * 48 - 14, -98)], lw=8, c=B)
    flat(ctx, P(('M', -14, -62), ('L', 14, -62), ('L', 0, -42), ('Z',)), '#3a2c34', lw=4)
    for x in (-24, -8, 8, 24): line(ctx, [(x, -24), (x, 0)], lw=5, c='#8a7a64')
    ctx.save(); ctx.translate(0, -188); popecap(ctx); ctx.restore(); ctx.restore()
def bwall(ctx, t, o):
    gap = o.get('gap', 0); r = random.Random(5); cols = ('#e0484a', '#4a90d8', '#f4c542', '#5ab86a', '#f08a3a', '#c86ac8')
    for i in range(-3, 4):
        x = i * 230
        if gap and i == 0: continue
        cel(ctx, poly_path([(x - 113, -330), (x + 113, -330), (x + 113, 330), (x - 113, 330)]), '#c4c0b8', light=(8, -8), lw=9); cel(ctx, E_(x, -330, 116, 34), '#b0aca4', lw=8)
        for k in range(3): c = cols[(i * 2 + k) % 6]; xx, yy = x + r.uniform(-60, 60), -180 + k * 170; curve(ctx, (xx - 50, yy), (xx - 20, yy - 70), (xx + 20, yy + 70), (xx + 50, yy - 10), lw=22, c=c)
        if i in (-2, 1): c = cols[i % 6]; flat(ctx, P(('M', x, 40), ('C', x - 100, -40, x - 50, -110, x, -60), ('C', x + 50, -110, x + 100, -40, x, 40), ('Z',)), c, lw=6)
def extra(ctx, k, t, opt):
    o = opt if isinstance(opt, dict) else {}
    if k == 'penguin': penguin(ctx, t, o)
    elif k == 'hchicken': hchicken(ctx, t, o)
    elif k == 'boater': ctx.rotate(o.get('rot', 0) + t * o.get('spin', 0)); boater(ctx)
    elif k == 'balloons':   # opt v = up/down speed, n = how many
        r = random.Random(o.get('seed', 3)); v = o.get('v', 160)
        for i in range(o.get('n', 60)):
            z = .4 + .6 * i / o.get('n', 60); x = r.uniform(-620, 620) + math.sin(t * 1.1 + i) * 16; y = (r.uniform(0, 2300) - t * v * z * r.uniform(.8, 1.2)) % 2300 - 1150
            balloon(ctx, x, y, 62 * z, BC[i % 7])
    elif k == 'fallen':
        r = random.Random(8)
        for i in range(o.get('n', 40)): z = .5 + .5 * i / o.get('n', 40); balloon(ctx, r.uniform(-600, 600), -170 + 520 * z * z + math.sin(t * 1.6 + i) * 7, 58 * z, BC[i % 7], False)
    elif k == 'bunch':
        r = random.Random(2)
        for i in range(o.get('n', 9)): a = i * 2.4; q = 34 * math.sqrt(i); balloon(ctx, math.cos(a) * q * 1.5 + math.sin(t * 1.5 + i) * 6, math.sin(a) * q * 1.6, 62, BC[i % 7])
    elif k == 'netting':
        r = random.Random(6)
        for i in range(90): balloon(ctx, r.uniform(-420, 420), r.uniform(-250, 210) + math.sin(t * 2 + i) * 5, 44, BC[i % 7], False)
        for x in range(-460, 461, 115): line(ctx, [(x, -300), (x, 300)], lw=6, c='#5a5464')
        for y in range(-300, 301, 100): line(ctx, [(-460, y), (460, y)], lw=6, c='#5a5464')
        for x in (-470, 470): cel(ctx, poly_path([(x - 20, -340), (x + 20, -340), (x + 20, 420), (x - 20, 420)]), '#a8a4aa')
    elif k == 'galley':   # Roman galley: long hull, curved stern, one square sail, a row of oars
        ctx.translate(0, math.sin(t * 1.5) * 10)
        for i in range(9): x = -250 + i * 58; a = math.sin(t * 2.4) * 34; line(ctx, [(x, 60), (x - 40 + a, 170)], lw=15); line(ctx, [(x, 60), (x - 40 + a, 170)], lw=7, c='#c89a5a')
        line(ctx, [(20, 20), (20, -400)], lw=24); line(ctx, [(20, 20), (20, -400)], lw=12, c='#a8703e'); line(ctx, [(-200, -360), (240, -360)], lw=20); line(ctx, [(-200, -360), (240, -360)], lw=9, c='#a8703e')
        b = 26 + 8 * math.sin(t * 2); cel(ctx, P(('M', -186, -354), ('L', 226, -354), ('C', 226 + b, -260, 226 + b, -160, 206, -70), ('Q', 20, -40 + b, -166, -70), ('C', -170 + b, -160, -170 + b, -260, -186, -354), ('Z',)), '#fbf3e0', light=(12, -10), lw=9)
        for x in (-96, 20, 136): line(ctx, [(x, -350), (x + b * .5, -64)], lw=16, c='#c8463a')
        cel(ctx, P(('M', -330, -10), ('C', -400, -60, -420, -170, -340, -220), ('C', -350, -140, -320, -70, -250, -30), ('L', 300, -30), ('L', 350, -90), ('L', 372, -30), ('L', 440, 70), ('L', 330, 70), ('C', 300, 110, -230, 120, -330, -10), ('Z',)), '#a8703e', light=(10, -12), lw=10)
        line(ctx, [(-262, 6), (340, 6)], lw=12, c='#e0b040'); flat(ctx, E_(318, 2, 20, 14), '#ffffff', lw=6); flat(ctx, E_(323, 2, 8, 8), '#1c1518', ink=False)
    elif k == 'recordbox':
        for i, (x, a) in enumerate(((-150, -.2), (-80, .05), (-10, -.06), (60, .1), (130, .24))):
            ctx.save(); ctx.translate(x, -100); ctx.rotate(a); cel(ctx, poly_path([(-44, -110), (44, -110), (44, 120), (-44, 120)]), '#a8703e', lw=7); flat(ctx, poly_path([(-30, -94), (30, -94), (30, 100), (-30, 100)]), '#3a3034', lw=4)
            for y in range(-76, 80, 22): line(ctx, [(-22, y), (12 + (y * 7 % 13), y)], lw=4, c='#e8d8b0')
            ctx.restore()
        cel(ctx, poly_path([(-230, -40), (230, -40), (212, 180), (-212, 180)]), '#8a5a34', light=(12, -10), lw=10)
        for y in (30, 105): line(ctx, [(-222, y), (222, y)], lw=6, c='#5a3a24')
        cel(ctx, poly_path([(-34, -20), (34, -20), (34, 50), (-34, 50)]), '#d0a648', lw=7)
    elif k == 'popehat': ctx.rotate(math.sin(t * 1.4) * .16 - .15); popecap(ctx)
    elif k == 'lantern':
        ctx.translate(0, math.sin(t * 1.3 + (opt or 0 if not o else 0)) * 8); flat(ctx, E_(0, 120, 190, 26), '#f8d890', ink=False)
        cel(ctx, poly_path([(-80, -110), (80, -110), (92, 100), (-92, 100)]), '#ffe0a0', light=(0, 0), lw=8); flat(ctx, E_(0, 20, 44, 62), '#fff6d8', ink=False)
        for x in (-80, 0, 80): line(ctx, [(x, -110), (x * 1.15, 100)], lw=6, c='#8a5a34')
        cel(ctx, poly_path([(-110, 96), (110, 96), (96, 126), (-96, 126)]), '#8a5a34', lw=7)
    elif k == 'giant': giant(ctx, t, o)
    elif k == 'deadpope': deadpope(ctx, t, o)
    elif k == 'bwall': bwall(ctx, t, o)
    elif k == 'axe':
        ctx.rotate(o.get('rot', .5)); cel(ctx, poly_path([(-15, -200), (15, -200), (19, 300), (-19, 300)]), '#a8703e', lw=8); cel(ctx, P(('M', -20, -200), ('L', 20, -200), ('C', 70, -210, 110, -240, 130, -260), ('C', 164, -190, 160, -110, 128, -50), ('C', 100, -80, 60, -100, 20, -104), ('L', -20, -104), ('Z',)), '#b8bcc8', light=(5, -8), lw=8)
    elif k == 'mics':
        for i, x in enumerate((-150, -60, 40, 140)):
            line(ctx, [(x * 1.3, 200), (x, 0)], lw=22); line(ctx, [(x * 1.3, 200), (x, 0)], lw=10, c='#8a8694'); cel(ctx, E_(x, -30, 34, 52, x * .001), ('#3a3644', '#5a5464')[i % 2], lw=7); flat(ctx, poly_path([(x - 34, 10), (x + 34, 10), (x + 30, 44), (x - 30, 44)]), ('#e0484a', '#4a90d8', '#f4c542', '#5ab86a')[i], lw=6)
    elif k == 'dropper':
        ctx.rotate(.5); cel(ctx, poly_path([(-20, -60), (20, -60), (18, 110), (6, 170), (-6, 170), (-18, 110)]), '#d8ecf4', lw=7); flat(ctx, poly_path([(-16, 20), (16, 20), (15, 104), (-15, 104)]), '#fffaf0', ink=False); cel(ctx, E_(0, -100, 36, 50), '#c8323a', lw=7)
        ctx.rotate(-.5); q = (t * 1.1) % 1; flat(ctx, E_(-84, 170 + q * 160, 12, 17), '#fffaf0', lw=5)
    elif k == 'vesuvius':
        u = o.get('u', 1); r = random.Random(9)
        for i in range(24): a = i * 2.4; q = math.sqrt(i / 24.); y = -700 - 260 * (i % 6) / 5 + math.sin(t + i) * 10; x = math.cos(a) * 420 * q * u; cel(ctx, E_(x, y * u + 100 * (1 - u), 150, 110), ('#6a6070', '#7c7080', '#5a5060')[i % 3], light=(8, -14), lw=8)
        for i in range(9): y = -230 - i * 62 * u; cel(ctx, E_(math.sin(i * 2 + t * 1.4) * 26, y, 90 + i * 12, 66), ('#6a6070', '#84788a')[i % 2], light=(8, -12), lw=8)
        cel(ctx, P(('M', -560, 300), ('C', -340, 160, -200, -60, -110, -230), ('L', -50, -200), ('L', 0, -236), ('L', 60, -204), ('L', 110, -230), ('C', 200, -60, 340, 160, 560, 300), ('Z',)), '#7a6a5e', light=(20, -14), lw=10)
        flat(ctx, P(('M', -108, -228), ('L', -50, -200), ('L', 0, -236), ('L', 60, -204), ('L', 108, -228), ('C', 60, -170, -60, -170, -108, -228), ('Z',)), '#f08a3a', lw=6)
        for i in range(12): q = (t * .7 + r.random()) % 1; a = -math.pi * (.2 + .6 * r.random()); flat(ctx, E_(math.cos(a) * 520 * q, -230 + math.sin(a) * 520 * q + 500 * q * q, 13, 13), '#f8b83a', lw=5)
    elif k == 'beaverbox':          # a wooden box on a parachute, beaver peeking out. opt: chute, open, ex, hat
        import rig as R
        o = opt if isinstance(opt, dict) else {}
        ctx.rotate(math.sin(t * 1.6) * (.10 if o.get('chute', 1) else 0))
        if o.get('chute', 1):
            for x_ in (-250, -90, 90, 250): line(ctx, [(x_, -420), (x_ * .5, 0)], lw=6)
            cel(ctx, P(('M', -300, -410), ('C', -300, -760, 300, -760, 300, -410), ('Q', 226, -460, 150, -410), ('Q', 76, -460, 0, -410), ('Q', -76, -460, -150, -410), ('Q', -226, -460, -300, -410), ('Z',)), o.get('c', '#f2e6cc'), light=(20, -26), lw=9)
            for x_ in (-150, 0, 150): curve(ctx, (x_, -412), (x_ * .9, -550), (x_ * .5, -650), (0, -672), lw=6, c='#a89a88')
        ctx.save(); ctx.rectangle(-500, -900, 1000, 905); ctx.clip(); ctx.translate(0, 120 - 26 * abs(math.sin(t * 3))); ctx.scale(.62, .62); R.character(ctx, _bs(), outfit_='none', t=t, expr=o.get('ex', 'shock'), pose=o.get('pose', 'down'), hatk=o.get('hat')); ctx.restore()
        cel(ctx, poly_path([(-190, 0), (190, 0), (174, 190), (-174, 190)]), '#b07a44', light=(12, -10), lw=10)
        for y in (62, 126): line(ctx, [(-184, y), (184, y)], lw=6, c='#6a4426')
        for x in (-110, 0, 110): flat(ctx, E_(x, 95, 15, 15), '#4a2e1c', lw=5)
    elif k == 'pigs':               # real pigs. opt: n small ones, sow, gait, hat
        import animals as AN
        o = opt if isinstance(opt, dict) else {}; g = o.get('gait', 0)
        if o.get('sow', 1): ctx.save(); ctx.translate(0, -300); AN.quadruped(ctx, 'pig', '#e8a0a0', t, g); ctx.restore()
        for i in range(o.get('n', 0)):
            ctx.save(); ctx.translate((i - (o['n'] - 1) / 2) * o.get('gap', 150), o.get('dy', 90) + (i % 2) * 60); ctx.scale(.36, .36); ctx.translate(0, -300 - abs(math.sin(t * 5 + i * 1.7)) * o.get('jump', 30)); AN.quadruped(ctx, 'pig', ('#f2b4b0', '#eaa49c', '#f6c0b8')[i % 3], t + i * .6, g); ctx.restore()
    elif k == 'dam':                # beaver dam and pond
        cel(ctx, E_(120, 60, 620, 110), '#7ab8d8', light=(10, -14), lw=8)
        r_ = random.Random(4)
        for i in range(46):
            x = r_.uniform(-420, 260); h = 150 * (1 - abs(x + 80) / 420); y = 40 - r_.uniform(0, max(10, h)); a = r_.uniform(-.5, .5)
            line(ctx, [(x - 90 * math.cos(a), y - 90 * math.sin(a)), (x + 90 * math.cos(a), y + 90 * math.sin(a))], lw=30); line(ctx, [(x - 90 * math.cos(a), y - 90 * math.sin(a)), (x + 90 * math.cos(a), y + 90 * math.sin(a))], lw=19, c=('#a8703e', '#8a5a34', '#bd8650')[i % 3])
    elif k in P4: P4[k](ctx, t, opt if isinstance(opt, dict) else {})
    else: return False
    return True
