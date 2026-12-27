"""Props for the batch 221 to 270."""
import math, random
from rig import cel, flat, line, curve, P, jag, ellipse_path as E_, INK
from draw import poly_path
import scene as S
PP = poly_path
def T_(ctx, s, x, y, z, c='#2a2430', rot=0): S.text(ctx, s, x, y, z, c, 'Bangers', stroke=0, shadow=False, rot=rot)
BC = ('#e84a4a', '#f0b83a', '#4a9ae0', '#5ac06a', '#c86ad0', '#f8f4ea')
def balloon(ctx, x, y, r, c): cel(ctx, P(('M', x, y + r * 1.25), ('C', x - r * 1.3, y + r * .4, x - r, y - r, x, y - r), ('C', x + r, y - r, x + r * 1.3, y + r * .4, x, y + r * 1.25), ('Z',)), c, light=(r * .16, -r * .16), lw=8); flat(ctx, E_(x - r * .36, y - r * .42, r * .13, r * .24), '#ffffff', ink=False)
_LAR = None
def lawnchair(ctx, t, o):
    b = math.sin(t * 2) * 14; ctx.translate(0, b); r = random.Random(5); pts = [(r.uniform(-330, 330), -760 + r.uniform(-240, 230)) for _ in range(18)]
    for x, y in pts: line(ctx, [(x, y + 90), (x * .16, -190)], lw=4)
    for i, (x, y) in enumerate(sorted(pts, key=lambda p: p[1])): balloon(ctx, x + math.sin(t * 1.5 + i) * 8, y, 86, ('#f8f4ea', '#e8ecf4', '#f0b83a', '#f8f4ea', '#e84a4a')[i % 5])
    for q in (-1, 1): line(ctx, [(q * 130, -10), (q * -110, 150)], lw=20); line(ctx, [(q * 130, -10), (q * -110, 150)], lw=11, c='#c8ccd8')
    cel(ctx, PP([(-150, -40), (150, -40), (150, 10), (-150, 10)]), '#4a9a5a', lw=8); cel(ctx, PP([(-150, -40), (-190, -330), (-110, -330), (-90, -40)]), '#4a9a5a', lw=8)
    for i in range(5): line(ctx, [(-120 + i * 60, -38), (-120 + i * 60, 8)], lw=10, c='#f4efe0')
    if o.get('who', 1):
        global _LAR
        if _LAR is None: import render as RR; _LAR = RR.make_cast(dict(l=('dog', dict(outfit='tunic', oc='#4a7ab0'))))['l']
        import rig as RG; ctx.save(); ctx.rectangle(-400, -900, 800, 880); ctx.clip(); ctx.translate(10, -300); ctx.scale(.5, .5); RG.character(ctx, _LAR[0], t=t, expr='shock' if o.get('scared') else 'laugh', pose='cheer', seed=3, **_LAR[1]); ctx.restore()
    line(ctx, [(-150, -130), (150, -130)], lw=22); line(ctx, [(-150, -130), (150, -130)], lw=12, c='#c8ccd8'); line(ctx, [(146, -130), (146, -30)], lw=16)
def pizza1(ctx, r, seed=1, frozen=0):
    rr = random.Random(seed); cel(ctx, E_(0, 0, r, r), '#d89a4a', light=(6, -8), lw=9); flat(ctx, E_(0, 0, r * .84, r * .84), '#c8402c', lw=5); flat(ctx, E_(0, 0, r * .78, r * .78), '#f8d878', ink=False)
    for i in range(7): a = i * .9 + rr.random(); d = r * rr.uniform(.15, .62); flat(ctx, E_(math.cos(a) * d, math.sin(a) * d, r * .13, r * .1), '#b8a088' if i % 2 else '#c8402c', lw=5)
def pizza(ctx, t, o):
    if not o.get('n'): ctx.rotate(math.sin(t * 2) * .06); pizza1(ctx, 250); return
    r = random.Random(3); v = o.get('v', 700)
    for i in range(o['n']): x = r.uniform(-540, 540); y = (r.uniform(0, 1900) + t * v * r.uniform(.8, 1.2)) % 1900 - 950; ctx.save(); ctx.translate(x, y); ctx.rotate(t * r.uniform(-4, 4) + i); pizza1(ctx, 92, i); ctx.restore()
def nickel(ctx, t, o):
    k = min(1, max(0, (t - o.get('at', .5)) * 3)) if o.get('open') else 0
    def coin(c): cel(ctx, E_(0, 0, 200, 200), c, light=(10, -14), lw=11); flat(ctx, E_(0, 0, 168, 168), S.lite(c, .1) if hasattr(S, 'lite') else c, lw=5)
    ctx.save(); ctx.translate(-150 * k, 40 * k); ctx.rotate(-.2 * k); coin('#a8b0bc'); 
    if k: flat(ctx, E_(0, 0, 130, 130), '#5a6270', lw=6); cel(ctx, PP([(-52, -52), (52, -52), (52, 52), (-52, 52)]), '#2a2a34', lw=6); [T_(ctx, s, 0, -14 + i * 32, 30, '#a8f0b8') for i, s in enumerate(('20741', '88312'))]
    ctx.restore(); ctx.save(); ctx.translate(190 * k, -70 * k); ctx.rotate(.35 * k); coin('#b8c0cc'); T_(ctx, '5', -4, 66, 190, '#6a7280'); ctx.restore()
def bolt(ctx, t, o):
    if math.sin(t * 17) < -.55: return
    q = PP([(60, -900), (-150, -330), (0, -350), (-140, 60), (170, -480), (30, -460), (200, -900)]); cel(ctx, q, '#ffe45a', light=(10, 0), lw=13)
def jacks(ctx, t, o):
    n = o.get('n', 4); up = (math.sin(t * 2.4) * .5 + .5) * 26 if o.get('go', 1) else 0
    for i in range(n):
        x = (i - (n - 1) / 2) * o.get('gap', 210); cel(ctx, PP([(x - 70, 60), (x + 70, 60), (x + 42, -60), (x - 42, -60)]), '#4a5468', light=(8, -4), lw=9); cel(ctx, PP([(x - 22, -60), (x + 22, -60), (x + 22, -190 - up), (x - 22, -190 - up)]), '#b8c0cc', lw=8)
        for j in range(5): line(ctx, [(x - 22, -76 - j * 24), (x + 22, -88 - j * 24)], lw=6)
        cel(ctx, PP([(x - 58, -190 - up), (x + 58, -190 - up), (x + 58, -216 - up), (x - 58, -216 - up)]), '#c8404a', lw=8); a = t * 3; line(ctx, [(x - 70 * math.cos(a), -100), (x + 70 * math.cos(a), -100)], lw=16)
def lifthouse(ctx, t, o):
    up = min(1, t / 2.2) * 120; ctx.save(); ctx.translate(0, -190 - up * .5); w = 330
    cel(ctx, PP([(-w, 0), (w, 0), (w, -620), (-w, -620)]), '#c8705a', light=(24, 0), lw=11); cel(ctx, PP([(-w - 34, -620), (w + 34, -620), (w + 10, -680), (-w - 10, -680)]), '#e8dcc0', lw=9)
    for r_ in range(3):
        for c_ in range(4): x = -240 + c_ * 160; y = -540 + r_ * 180; cel(ctx, PP([(x - 44, y - 56), (x + 44, y - 56), (x + 44, y + 56), (x - 44, y + 56)]), '#ffe8a0' if (r_ + c_) % 3 else '#6a90b0', lw=7); line(ctx, [(x, y - 56), (x, y + 56)], lw=5)
    T_(ctx, 'HOTEL', 0, -628, 62, '#c8303a'); ctx.restore(); ctx.save(); ctx.scale(1, 1 + up / 420); jacks(ctx, t, dict(n=4, gap=170)); ctx.restore()
def airtank(ctx, t, o):
    w = math.sin(t * 5) * .035; lift = o.get('lift', 0); ctx.translate(0, -lift * (1 + math.sin(t * 3) * .1)); ctx.rotate(w); c = '#6a8450'
    for x in (-230, -115, 0, 115, 230): cel(ctx, E_(x, 20, 74, 74), '#4a4e44', lw=8); flat(ctx, E_(x, 20, 34, 34), '#8a8e80', lw=5)
    cel(ctx, P(('M', -330, -10), ('C', -380, -120, -300, -170, -240, -170), ('L', 240, -170), ('C', 320, -170, 380, -110, 330, -10), ('Q', 0, 30, -330, -10), ('Z',)), c, light=(16, -18), lw=11)
    cel(ctx, P(('M', 100, -262), ('C', 200, -300, 420, -280, 520, -290), ('C', 560, -286, 560, -236, 520, -232), ('C', 400, -226, 200, -210, 100, -226), ('Z',)), c, light=(6, -8), lw=9)
    cel(ctx, P(('M', -180, -160), ('C', -220, -340, -80, -360, 0, -356), ('C', 110, -360, 210, -300, 170, -160), ('Z',)), c, light=(16, -16), lw=11)
    for x in (-200, -70, 70, 200): curve(ctx, (x, -164), (x + 14, -110), (x + 10, -60), (x, -16), lw=5, c='#4a6238')
    cel(ctx, PP([(-352, -120), (-352, -76), (-400, -70), (-400, -126)]), '#f0b83a', lw=7)
    S.text(ctx, '★', 0, -220, 110, '#f8f4ea', 'DejaVu Sans', stroke=0, shadow=False)
def tvset(ctx, t, o):
    cel(ctx, PP([(-420, 30), (-420, -560), (420, -560), (420, 30)]), '#8a5a3a', light=(18, -10), lw=12)
    for q in (-1, 1): line(ctx, [(q * 20, -560), (q * 190, -780)], lw=12); flat(ctx, E_(q * 190, -784, 16, 16), '#c8ccd8', lw=6)
    ctx.save(); P(('M', -370, -30), ('Q', -390, -270, -370, -510), ('Q', -80, -530, 210, -510), ('Q', 230, -270, 210, -30), ('Q', -80, -10, -370, -30), ('Z',))(ctx); ctx.clip()
    if o.get('mask'):
        sh = math.sin(t * 9) * 26; ctx.set_source_rgb(.30, .36, .42); ctx.paint()
        for i in range(16): x = -700 + i * 90 + math.sin(t * 1.6) * 60; PP([(x, 0), (x + 40, 0), (x + 220, -560), (x + 180, -560)])(ctx); ctx.set_source_rgba(.62, .68, .74, .6); ctx.fill()
        ctx.translate(-80 + sh, 0); ctx.rotate(math.sin(t * 7) * .07); cel(ctx, PP([(-150, 20), (-110, -110), (110, -110), (150, 20)]), '#3a3a4a', lw=9); cel(ctx, P(('M', -120, -360), ('C', -130, -480, 130, -480, 120, -360), ('C', 124, -220, 80, -110, 0, -106), ('C', -80, -110, -124, -220, -120, -360), ('Z',)), '#f0e4d0', light=(12, -10), lw=10)
        for q in (-1, 1): flat(ctx, E_(q * 50, -320, 28, 18), '#17141d', lw=5); curve(ctx, (q * 24, -372), (q * 40, -396), (q * 70, -396), (q * 88, -376), lw=9)
        flat(ctx, P(('M', -64, -210), ('Q', 0, -190, 64, -210), ('Q', 40, -140, 0, -140), ('Q', -40, -140, -64, -210), ('Z',)), '#17141d', lw=6)
    elif o.get('txt'):
        ctx.set_source_rgb(.16, .34, .52); ctx.paint(); [T_(ctx, s, -80, -270 + i * 120, 120, '#fff6e0') for i, s in enumerate(o['txt'].split('/'))]
    else:
        ctx.set_source_rgb(.12, .12, .15); ctx.paint(); r = random.Random(int(t * 14)); 
        for _ in range(260): ctx.rectangle(r.uniform(-400, 230), r.uniform(-530, 0), r.uniform(8, 40), 7); ctx.set_source_rgba(1, 1, 1, r.uniform(.2, .8)); ctx.fill()
    ctx.restore(); line(ctx, [(-370, -30), (-385, -270), (-370, -510)], lw=9); line(ctx, [(210, -30), (222, -270), (210, -510)], lw=9)
    for y in (-420, -280): cel(ctx, E_(315, y, 52, 52), '#e8d8b0', lw=8); line(ctx, [(315, y), (315 + 30 * math.cos(y), y + 30 * math.sin(y))], lw=9)
def chessbox(ctx, t, o):
    cel(ctx, PP([(-420, 60), (420, 60), (420, -260), (-420, -260)]), '#9a6238', light=(18, -8), lw=12)
    if o.get('open'):
        flat(ctx, PP([(-380, 30), (380, 30), (380, -230), (-380, -230)]), '#2a1c24', lw=8); cel(ctx, E_(-40, -70, 110, 84), '#8a6a4a', lw=9)
        for q in (-1, 1): cel(ctx, E_(-40 + q * 54, -166, 26, 44, q * .3), '#8a6a4a', lw=8); flat(ctx, E_(-40 + q * 34, -96, 24, 27), '#ffffff', lw=6); flat(ctx, E_(-40 + q * 34 + math.sin(t * 2) * 8, -94, 11, 13), '#17141d', ink=False)
        flat(ctx, E_(-40, -56, 18, 12), '#e08a8a', lw=5); curve(ctx, (-70, -34), (-50, -14), (-30, -14), (-10, -34), lw=7); cel(ctx, PP([(200, 20), (240, 20), (240, -80), (200, -80)]), '#f4ecd8', lw=7); flat(ctx, E_(220, -104 + math.sin(t * 12) * 3, 13, 26), '#ffcd3a', lw=5)
    else:
        for x in (-210, 210):
            flat(ctx, PP([(x - 170, 30), (x + 170, 30), (x + 170, -230), (x - 170, -230)]), '#5a3a28', lw=8)
            for i, (dx, dy, r_) in enumerate(((-70, -150, 62), (50, -90, 78), (-60, -30, 44), (96, -190, 34))):
                ctx.save(); ctx.translate(x + dx, dy); ctx.rotate(t * (1.6 if i % 2 else -1.9)); cel(ctx, PP([(math.cos(a * math.pi / 8) * (r_ if a % 2 else r_ * .78), math.sin(a * math.pi / 8) * (r_ if a % 2 else r_ * .78)) for a in range(16)]), '#d8a83a', lw=6); flat(ctx, E_(0, 0, r_ * .3, r_ * .3), '#5a3a28', lw=5); ctx.restore()
    cel(ctx, PP([(-450, -260), (450, -260), (420, -310), (-420, -310)]), '#b87a48', lw=10); ctx.save(); ctx.translate(-40, -286)
    for i in range(8): flat(ctx, PP([(-160 + i * 40, 16), (-120 + i * 40, 16), (-120 + i * 40, -16), (-160 + i * 40, -16)]), ('#f4ecd8', '#3a2a2a')[i % 2], lw=3)
    ctx.restore()
    for i, x in enumerate((-160, -80, 10, 90)): c = ('#f8f0dc', '#2a2430')[i % 2]; cel(ctx, PP([(x - 20, -306), (x + 20, -306), (x + 9, -360), (x - 9, -360)]), c, lw=6); cel(ctx, E_(x, -374, 17, 17), c, lw=6)
def fairies(ctx, t, o):
    for i in range(o.get('n', 3)):
        x = (i - (o.get('n', 3) - 1) / 2) * o.get('gap', 270); y = math.sin(t * 2 + i) * (14 if not o.get('pins') else 0) - (i % 2) * 90; ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2.4 + i * 2) * .1); w = '#fbf6ea'
        for q in (-1, 1): cel(ctx, P(('M', q * 14, -80), ('C', q * 90, -230, q * 190, -190, q * 130, -80), ('C', q * 170, -20, q * 80, 20, q * 14, -40), ('Z',)), '#d8ecf4', light=(5, -6), lw=8)
        cel(ctx, P(('M', -22, -110), ('L', 22, -110), ('L', 74, 70), ('L', -74, 70), ('Z',)), ('#f4c8d8', '#d8e8b8', '#e8d8f4')[i % 3], lw=8)
        for q in (-1, 1): line(ctx, [(q * 24, 72), (q * 34, 150)], lw=13); line(ctx, [(q * 20, -96), (q * 70, -140 - 20 * math.sin(t * 3))], lw=13)
        cel(ctx, E_(0, -156, 46, 48), '#f8dcc0', lw=8); cel(ctx, P(('M', -50, -150), ('C', -60, -230, 60, -230, 50, -150), ('C', 30, -186, -30, -186, -50, -150), ('Z',)), '#8a5a3a', lw=7)
        for q in (-1, 1): flat(ctx, E_(q * 17, -152, 6, 8), '#17141d', ink=False)
        curve(ctx, (-12, -132), (-6, -122), (6, -122), (12, -132), lw=5)
        if o.get('pins'): line(ctx, [(0, 60), (0, 210)], lw=9, c='#8a94a4'); flat(ctx, E_(0, 60, 13, 13), '#e84a4a', lw=5)
        ctx.restore()
def skull(ctx, t, o):
    ctx.rotate(math.sin(t * 2) * .05); c = o.get('c', '#f0e6cc')
    cel(ctx, P(('M', -170, -190), ('C', -180, -430, 180, -430, 170, -190), ('C', 174, -110, 120, -90, 112, -60), ('L', 104, 20), ('L', -104, 20), ('L', -112, -60), ('C', -120, -90, -174, -110, -170, -190), ('Z',)), c, light=(16, -14), lw=12)
    for q in (-1, 1): flat(ctx, E_(q * 72, -180, 50, 56), '#2a2430', lw=8)
    flat(ctx, PP([(0, -130), (26, -78), (-26, -78)]), '#2a2430', lw=6)
    for x in (-60, -20, 20, 60): line(ctx, [(x, -34), (x, 18)], lw=7)
    if o.get('wig'):
        for q in (-1, 1):
            for j in range(4): cel(ctx, E_(q * 190, -260 + j * 74, 56, 40), '#f4f2ec', lw=8)
        cel(ctx, P(('M', -200, -250), ('C', -200, -500, 200, -500, 200, -250), ('C', 120, -350, -120, -350, -200, -250), ('Z',)), '#f4f2ec', lw=10)
def tablet(ctx, t, o):
    ctx.rotate(math.sin(t * 2) * .04); cel(ctx, P(('M', -210, -300), ('Q', 0, -350, 210, -300), ('Q', 250, 0, 210, 290), ('Q', 0, 340, -210, 290), ('Q', -250, 0, -210, -300), ('Z',)), '#c89a68', light=(18, -16), lw=12); r = random.Random(8)
    for j in range(9):
        for i in range(7):
            x = -160 + i * 54 + r.uniform(-6, 6); y = -240 + j * 60; a = r.choice((0, 1.57, .7)); ctx.save(); ctx.translate(x, y); ctx.rotate(a); PP([(-9, -12), (-9, 12), (20, 0)])(ctx); ctx.set_source_rgb(.45, .30, .18); ctx.fill(); line(ctx, [(10, 0), (32, 0)], lw=5, c='#73502e'); ctx.restore()
def falls(ctx, t, o):
    flat(ctx, PP([(-700, -300), (700, -300), (700, 900), (-700, 900)]), '#5ab0d8', ink=False)
    for i in range(24):
        x = -690 + i * 60; q = (t * 1.7 + i * .37) % 1
        for j in range(4): y = -300 + ((q + j / 4) % 1) * 1100; line(ctx, [(x, y), (x + 4, y + 150)], lw=20, c=('#a8dcf0', '#e4f6fc', '#7cc4e4')[i % 3])
    cel(ctx, P(('M', -720, -380), ('Q', 0, -430, 720, -380), ('L', 720, -270), ('Q', 0, -320, -720, -270), ('Z',)), '#8ad0ec', lw=10)
    for i in range(11): r_ = 90 + 26 * math.sin(t * 5 + i * 2); flat(ctx, E_(-640 + i * 128, 700, r_ * 1.3, r_), '#f4fbfe', lw=6)
def barrel2(ctx, t, o):
    ctx.rotate(t * o.get('spin', 0) + o.get('rot', 0)); ctx.translate(0, 180); ctx.scale(1.7, 1.7); S.prop(ctx, 'barrel', 0, 0, 1, t)
def rope(ctx, t, o):
    cel(ctx, PP([(-700, 60), (-480, 40), (-440, 200), (-520, 420), (-460, 900), (-700, 900)]), '#8a8078', light=(12, -8), lw=10); cel(ctx, PP([(700, 60), (480, 40), (450, 190), (530, 430), (470, 900), (700, 900)]), '#8a8078', light=(-12, -8), lw=10)
    curve(ctx, (-500, 40), (-200, 84), (200, 84), (500, 40), lw=24); curve(ctx, (-500, 40), (-200, 84), (200, 84), (500, 40), lw=13, c='#d8b070')
def stove(ctx, t, o):
    cel(ctx, PP([(-130, 100), (130, 100), (120, -60), (-120, -60)]), '#4a4e5a', light=(10, -6), lw=10); flat(ctx, PP([(-70, 60), (70, 60), (70, -10), (-70, -10)]), '#f0752c', lw=7); cel(ctx, P(('M', -120, -100), ('L', 120, -100), ('L', 100, -62), ('L', -100, -62), ('Z',)), '#2a2a34', lw=8); line(ctx, [(120, -88), (230, -110)], lw=20)
    cel(ctx, E_(0, -108, 92, 24), '#f8d850', light=(4, -5), lw=7); [curve(ctx, (x, -140), (x + 20, -170), (x - 20, -200), (x + math.sin(t * 3 + x) * 12, -240), lw=8, c='#ffffff') for x in (-40, 10, 50)]
def earjar(ctx, t, o):
    cel(ctx, P(('M', -150, -330), ('L', 150, -330), ('L', 170, 60), ('Q', 0, 100, -170, 60), ('Z',)), '#d4ecf0', light=(18, 0), lw=11); flat(ctx, P(('M', -158, -160), ('Q', 0, -140 + math.sin(t * 3) * 14, 158, -160), ('L', 168, 54), ('Q', 0, 92, -168, 54), ('Z',)), '#b8dc9a', lw=6)
    ctx.save(); ctx.translate(0, -60 + math.sin(t * 2.4) * 14); ctx.rotate(math.sin(t * 1.7) * .2); cel(ctx, P(('M', -60, 90), ('C', -110, 10, -70, -120, 10, -130), ('C', 80, -120, 90, -30, 50, 40), ('C', 30, 80, 0, 110, -60, 90), ('Z',)), '#d8a070', light=(8, -8), lw=9); curve(ctx, (-30, 50), (-60, -20), (-20, -90), (30, -70), lw=8, c='#a86a4a'); ctx.restore()
    cel(ctx, PP([(-166, -330), (166, -330), (166, -400), (-166, -400)]), '#c8404a', light=(12, 0), lw=10)
def bottle(ctx, t, o):
    c = o.get('c', '#8a5a2a'); ctx.rotate(math.sin(t * 2.2) * .05)
    if o.get('glow'): ctx.set_source_rgba(.6, 1, .4, .16 + .06 * math.sin(t * 5)); E_(0, -190, 330, 420)(ctx); ctx.fill()
    cel(ctx, P(('M', -120, 60), ('L', -120, -260), ('C', -118, -340, -50, -350, -46, -420), ('L', -46, -520), ('L', 46, -520), ('L', 46, -420), ('C', 50, -350, 118, -340, 120, -260), ('L', 120, 60), ('Z',)), c, light=(20, 0), lw=11); cel(ctx, PP([(-54, -520), (54, -520), (54, -570), (-54, -570)]), o.get('cap', '#c8404a'), lw=8)
    cel(ctx, PP([(-122, -230), (122, -230), (122, 0), (-122, 0)]), '#f8f0dc', lw=8); L = o.get('txt', 'WHISKY').split('/'); [T_(ctx, s, 0, -115 + (i - (len(L) - 1) / 2) * 76 + 26, o.get('size', 74), o.get('tc', '#c8303a')) for i, s in enumerate(L)]
def whirl(ctx, t, o):
    for i in range(8, 0, -1): r = i * 78; flat(ctx, E_(0, (8 - i) * 20, r, r * .34), ('#4a9ac8', '#3a84b4')[i % 2], lw=7)
    flat(ctx, E_(0, 150, 60, 20), '#17303f', lw=6)
    for j in range(5):
        a = t * 3 + j * 1.257; r = 520 - (t * 90 + j * 90) % 430; ctx.save(); ctx.translate(math.cos(a) * r, (1 - r / 624) * 160 + math.sin(a) * r * .34); ctx.rotate(a)
        if j % 2: cel(ctx, PP([(-60, -20), (60, -20), (44, 26), (-44, 26)]), '#8a5a3a', lw=7)
        else: line(ctx, [(-50, 0), (50, 0)], lw=26); line(ctx, [(-50, 0), (50, 0)], lw=15, c='#6a8a4a')
        ctx.restore()
def mermaid(ctx, t, o):
    ctx.rotate(math.sin(t * 1.6) * .03); c = '#8a6a4c'
    cel(ctx, P(('M', -70, -160), ('C', -90, 0, -60, 160, 60, 250), ('C', 120, 290, 200, 280, 260, 220), ('C', 200, 230, 130, 180, 100, 90), ('C', 80, 0, 80, -90, 70, -160), ('Z',)), '#7a8a6a', light=(12, -6), lw=10); cel(ctx, P(('M', 230, 236), ('L', 350, 130), ('L', 330, 230), ('L', 390, 300), ('Z',)), '#6a7a5a', lw=9)
    for j in range(5):
        for i in range(3): curve(ctx, (-50 + i * 40 + j * 12, -80 + j * 50), (-40 + i * 40 + j * 12, -60 + j * 50), (-24 + i * 40 + j * 12, -60 + j * 50), (-14 + i * 40 + j * 12, -80 + j * 50), lw=5)
    cel(ctx, PP([(-90, -150), (90, -150), (76, -300), (-76, -300)]), c, lw=10)
    for y in (-270, -230, -190): curve(ctx, (-60, y), (-20, y + 16), (20, y + 16), (60, y), lw=6)
    for i in range(6): line(ctx, [(-70 + i * 28, -166), (-60 + i * 28, -140)], lw=6, c='#2a2430')
    for q in (-1, 1): curve(ctx, (q * 76, -270), (q * 170, -240), (q * 150, -400), (q * 110, -440), lw=34); curve(ctx, (q * 76, -270), (q * 170, -240), (q * 150, -400), (q * 110, -440), lw=20, c=c)
    cel(ctx, P(('M', -96, -390), ('C', -106, -520, 106, -520, 96, -390), ('C', 90, -300, -90, -300, -96, -390), ('Z',)), c, light=(8, -8), lw=10)
    for q in (-1, 1): flat(ctx, E_(q * 40, -410, 26, 28), '#f4ecd8', lw=7); flat(ctx, E_(q * 40, -408, 8, 8), '#17141d', ink=False)
    flat(ctx, E_(0, -346, 50, 24), '#2a1c24', lw=7); [flat(ctx, PP([(x - 9, -364), (x + 9, -364), (x, -342)]), '#f8f4ea', lw=4) for x in (-28, 0, 28)]
def fort(ctx, t, o):
    for x in (-250, 250): cel(ctx, PP([(x - 80, 340), (x + 80, 340), (x + 66, -110), (x - 66, -110)]), o.get('leg', '#a8a098'), light=(16, 0), lw=11); [curve(ctx, (x - 70, y), (x - 30, y + 18), (x + 30, y + 18), (x + 70, y), lw=6, c='#7a726a') for y in (0, 110, 220)]
    cel(ctx, PP([(-430, -110), (430, -110), (400, -180), (-400, -180)]), '#8a5a44', light=(10, -6), lw=11); cel(ctx, PP([(-150, -180), (150, -180), (150, -330), (-150, -330)]), o.get('c', '#e8dcc0'), light=(16, 0), lw=10)
    for x in (-80, 0, 80): cel(ctx, PP([(x - 24, -230), (x + 24, -230), (x + 24, -290), (x - 24, -290)]), '#4a6a88', lw=7)
    line(ctx, [(300, -180), (300, -560)], lw=18); w = math.sin(t * 5) * 14; fc = o.get('flag', ('#c8303a', '#f8f4ea', '#2a2430')); 
    for i, c in enumerate(fc): flat(ctx, P(('M', 306, -556 + i * 56), ('Q', 400, -590 + i * 56 + w, 500, -556 + i * 56), ('L', 500, -500 + i * 56), ('Q', 400, -534 + i * 56 + w, 306, -500 + i * 56), ('Z',)), c, lw=6)
    if o.get('txt'): T_(ctx, o['txt'], 0, -196, 40, '#c8303a')
def flagpole(ctx, t, o):
    line(ctx, [(0, 60), (0, -620)], lw=22); line(ctx, [(0, 60), (0, -620)], lw=11, c='#d8d0c0'); w = math.sin(t * 5) * 20; k = o.get('k', 'ca')
    F = lambda x0, x1, y0, y1, c: flat(ctx, P(('M', x0, y0 + w * x0 / 420), ('L', x1, y0 + w * x1 / 420), ('L', x1, y1 + w * x1 / 420), ('L', x0, y1 + w * x0 / 420), ('Z',)), c, lw=6)
    if k == 'ca': F(8, 110, -610, -360, '#d8303a'); F(110, 310, -610, -360, '#f8f4ea'); F(310, 420, -610, -360, '#d8303a'); cel(ctx, PP([(210, -580 + w / 2), (228, -540 + w / 2), (270, -548 + w / 2), (250, -490 + w / 2), (270, -450 + w / 2), (214, -440 + w / 2), (214, -400 + w / 2), (206, -400 + w / 2), (206, -440 + w / 2), (150, -450 + w / 2), (170, -490 + w / 2), (150, -548 + w / 2), (192, -540 + w / 2)]), '#d8303a', lw=5)
    elif k == 'dk': F(8, 420, -610, -360, '#d8303a'); F(130, 180, -610, -360, '#f8f4ea'); F(8, 420, -510, -460, '#f8f4ea')
    else: [F(8, 420, -610 + i * 84, -526 + i * 84, c) for i, c in enumerate(o.get('c', ('#2a5ab0', '#f8f4ea', '#d8303a')))]
def cod(ctx, t, o):
    for i in range(o.get('n', 5)):
        x = ((i * 263 + t * o.get('v', 160)) % 1300) - 650; y = (i % 3) * 170 - 160 + math.sin(t * 4 + i) * 18; ctx.save(); ctx.translate(x, y); c = ('#8a9a78', '#a89a6a', '#7a8a94')[i % 3]
        cel(ctx, PP([(-110, 0), (-190, -60), (-176, 0), (-190, 60)]), c, lw=8); cel(ctx, P(('M', -120, 0), ('C', -60, -90, 90, -84, 140, 0), ('C', 90, 70, -60, 74, -120, 0), ('Z',)), c, light=(8, -12), lw=9); flat(ctx, E_(92, -16, 15, 16), '#ffffff', lw=5); flat(ctx, E_(95, -15, 7, 7), '#17141d', ink=False); curve(ctx, (136, 12), (120, 22), (104, 22), (92, 16), lw=6); ctx.restore()
def cuttent(ctx, t, o):
    cel(ctx, PP([(-430, 80), (-300, -260), (330, -230), (440, 80)]), '#8a7a4a', light=(14, -12), lw=11); cel(ctx, P(('M', -80, -200), ('C', 20, -120, -60, -60, 40, 50), ('L', 110, 30), ('C', 60, -60, 90, -120, 10, -210), ('Z',)), '#1c1620', lw=9); line(ctx, [(-300, -260), (-430, 80)], lw=9)
    for x in range(-500, 520, 110): flat(ctx, E_(x, 92, 90, 34), '#eef4fa', lw=6)
def tracks_(ctx, t, o):
    for i in range(9): x = math.sin(i * .9) * 60 + (i % 2) * 70 - 40; y = -i * 92 + 300; s = 1.2 - i * .075; ctx.save(); ctx.translate(x * s, y); ctx.scale(s, s * .7); flat(ctx, E_(0, 0, 32, 50), '#8aa4c0', lw=6); [flat(ctx, E_(-26 + j * 17, -58, 8, 11), '#8aa4c0', lw=4) for j in range(4)]; ctx.restore()
def coffin(ctx, t, o): cel(ctx, PP([(-130, 90), (-210, -210), (-120, -420), (120, -420), (210, -210), (130, 90)]), o.get('c', '#8a94a4'), light=(18, -10), lw=12); T_(ctx, o.get('txt', 'LEAD'), 0, -150, 92, '#2a2430'); [flat(ctx, E_(x, y, 11, 11), '#c8d0dc', lw=5) for x, y in ((-110, -380), (110, -380), (-180, -210), (180, -210), (-110, 60), (110, 60))]
def ironbar(ctx, t, o): ctx.rotate(o.get('rot', -.9)); cel(ctx, PP([(-430, -20), (330, -30), (440, 0), (330, 30), (-430, 20)]), '#6a7484', light=(4, -10), lw=10)
def satellite(ctx, t, o):
    ctx.rotate(math.sin(t * 1.3) * .08 + o.get('rot', 0)); cel(ctx, PP([(-320, -90), (200, -90), (200, 90), (-320, 90)]), '#e8e4d8', light=(8, -18), lw=11); cel(ctx, PP([(200, -90), (330, -50), (330, 50), (200, 90)]), '#c8ccd8', lw=9); flat(ctx, PP([(-200, -90), (-120, -90), (-120, 90), (-200, 90)]), '#d8a83a', lw=7)
    for a in (-.5, .5, 2.64, 3.64): ctx.save(); ctx.translate(120, 0); ctx.rotate(a); cel(ctx, PP([(110, -44), (420, -44), (420, 44), (110, 44)]), '#3a5a98', lw=8); [line(ctx, [(x, -44), (x, 44)], lw=4) for x in (190, 270, 350)]; ctx.restore()
    if o.get('fire'): 
        for i in range(7): flat(ctx, PP([(-320, -90 + i * 28), (-520 - 90 * abs(math.sin(t * 13 + i)), -80 + i * 28), (-320, -60 + i * 28)]), ('#ffcd3a', '#f0752c')[i % 2], lw=5)
def gascloud(ctx, t, o):
    for i in range(14): x = -620 + i * 96; r_ = 120 + 30 * math.sin(i * 2.3); flat(ctx, E_(x + math.sin(t * .9 + i) * 40, math.sin(t * 1.3 + i * 1.7) * 26 + (i % 3) * 40, r_ * 1.2, r_ * .7), ('#dfe6e2', '#eef2ee', '#d0dad6')[i % 3], lw=6)
def moosehead(ctx, t, o):
    cel(ctx, PP([(-210, 120), (210, 120), (210, -120), (-210, -120)]), '#c89a5a', light=(14, -8), lw=11); [line(ctx, [(-200, y), (200, y)], lw=7, c='#8a6a3a') for y in (-40, 40)]
    for q in (-1, 1): cel(ctx, P(('M', q * 40, -120), ('C', q * 80, -260, q * 160, -240, q * 230, -210), ('L', q * 290, -330), ('L', q * 260, -390), ('L', q * 210, -310), ('L', q * 170, -410), ('L', q * 130, -300), ('L', q * 70, -360), ('L', q * 80, -260), ('C', q * 40, -230, q * 20, -180, q * 14, -120), ('Z',)), '#b8946a', light=(8, -8), lw=10)
    T_(ctx, 'TO PARIS', 0, 26, 74, '#c8303a')
def bee(ctx, t, o):   # mosquito
    ctx.translate(math.sin(t * 7) * 30, math.cos(t * 9) * 22); [cel(ctx, E_(q * 60 - 10, -120, 34, 110, q * .5 + math.sin(t * 50) * .1), '#d8ecf4', lw=7) for q in (-1, 1)]; [line(ctx, [(-40 + i * 40, 10), (-80 + i * 50, 90), (-70 + i * 50, 170)], lw=8) for i in range(4)]
    cel(ctx, E_(-60, 10, 130, 40, -.2), '#6a5a5a', lw=9); cel(ctx, E_(80, -20, 50, 46), '#5a4a4a', lw=9); flat(ctx, E_(98, -30, 18, 20), '#e84a4a', lw=5); line(ctx, [(120, 0), (220, 60)], lw=9)
def subm(ctx, t, o):
    ctx.translate(0, math.sin(t * 1.8) * 12); cel(ctx, P(('M', -430, 0), ('C', -400, -120, -200, -130, 0, -130), ('L', 240, -130), ('C', 380, -124, 440, -60, 440, 0), ('C', 420, 80, 200, 100, 0, 100), ('C', -220, 100, -400, 80, -430, 0), ('Z',)), '#5a6470', light=(14, -18), lw=12)
    cel(ctx, PP([(-90, -128), (-60, -290), (100, -290), (120, -128)]), '#6a7480', light=(12, 0), lw=10); line(ctx, [(20, -290), (20, -400), (70, -400)], lw=22); line(ctx, [(20, -290), (20, -400), (70, -400)], lw=11, c='#9aa4b0'); S.text(ctx, '★', 16, -176, 80, '#d8404a', 'DejaVu Sans', stroke=0, shadow=False)
    for i in range(4): flat(ctx, E_(-250 + i * 160, -30, 30, 30), '#ffe8a0', lw=8)
    for q in (-1, 1): cel(ctx, PP([(-430, 0), (-520, q * 90), (-470, q * 100), (-390, 0)]), '#8a5a3a', lw=8)
    for x in (-300, -100, 90): line(ctx, [(x, 60), (x + 60, 70)], lw=7, c='#a8603a')
def bats(ctx, t, o):
    r = random.Random(6)
    for i in range(o.get('n', 8)):
        x = r.uniform(-430, 430) + math.sin(t * 1.7 + i * 2) * 70; y = r.uniform(-430, 330) + math.cos(t * 2.1 + i) * 60; s = r.uniform(.6, 1.15); f = math.sin(t * 16 + i * 1.3) * 46; ctx.save(); ctx.translate(x, y); ctx.scale(s, s); c = ('#5a4a6a', '#6a5060', '#4a4460')[i % 3]
        for q in (-1, 1): cel(ctx, P(('M', q * 20, -10), ('C', q * 60, -70 - f, q * 130, -60 - f, q * 170, -10 - f), ('Q', q * 130, -6 - f * .4, q * 120, 30 - f * .3), ('Q', q * 84, 4, q * 66, 40), ('Q', q * 40, 16, q * 16, 34), ('Z',)), c, light=(4, -5), lw=7)
        cel(ctx, E_(0, 6, 34, 44), c, lw=7)
        for q in (-1, 1): cel(ctx, PP([(q * 6, -30), (q * 30, -66), (q * 32, -22)]), c, lw=6); flat(ctx, E_(q * 13, -8, 9, 10), '#ffffff', lw=4); flat(ctx, E_(q * 13, -7, 4, 5), '#17141d', ink=False)
        for q in (-1, 1): flat(ctx, PP([(q * 10 - 4, 14), (q * 10 + 4, 14), (q * 10, 26)]), '#ffffff', lw=3)
        ctx.restore()
def pigeon(ctx, t, o):
    k = abs(math.sin(t * 9)) if o.get('peck') else math.sin(t * 2) * .12; ctx.save()
    for x in (-30, 40): line(ctx, [(x, 150), (x, 250)], lw=17); line(ctx, [(x, 150), (x, 250)], lw=9, c='#e8806a'); line(ctx, [(x - 34, 254), (x, 246), (x + 38, 254)], lw=12, c='#e8806a')
    cel(ctx, PP([(-150, 40), (-300, 90), (-290, 130), (-130, 120)]), '#5a6478', lw=10); cel(ctx, P(('M', 60, -60), ('C', 150, 0, 140, 170, 0, 176), ('C', -140, 180, -200, 90, -170, 20), ('C', -140, -50, -20, -90, 60, -60), ('Z',)), '#9aa4b8', light=(16, -16), lw=11)
    cel(ctx, P(('M', -20, 0), ('C', -120, -10, -190, 60, -230, 110), ('C', -140, 140, -20, 120, 10, 60), ('Z',)), '#7a8498', light=(6, -8), lw=9); [curve(ctx, (-60 - j * 40, 20 + j * 14), (-80 - j * 40, 50 + j * 14), (-90 - j * 40, 70 + j * 12), (-120 - j * 36, 84 + j * 12), lw=6) for j in range(3)]
    ctx.translate(70 + k * 60, -80 + k * 60); ctx.rotate(k * .5); cel(ctx, P(('M', -70, 70), ('C', -90, -40, -70, -190, 20, -190), ('C', 110, -190, 120, -90, 80, -30), ('C', 60, 20, 70, 60, 40, 90), ('Z',)), '#6a9a8a', light=(8, -10), lw=10); cel(ctx, P(('M', -66, -90), ('C', -60, -200, 110, -200, 104, -100), ('C', 60, -60, -20, -60, -66, -90), ('Z',)), '#7a8498', light=(8, -8), lw=9)
    cel(ctx, PP([(96, -126), (190, -96), (100, -78)]), '#e8b03a', lw=8); flat(ctx, E_(92, -128, 16, 13), '#f8f4ea', lw=6)
    if o.get('goggles'): line(ctx, [(-62, -140), (96, -140)], lw=22); line(ctx, [(-62, -140), (96, -140)], lw=12, c='#8a5a3a'); cel(ctx, E_(38, -136, 46, 44), '#c8a04a', lw=9); flat(ctx, E_(38, -136, 32, 30), '#d8f0f8', lw=6)
    flat(ctx, E_(40, -136, 22 if not o.get('goggles') else 18, 22 if not o.get('goggles') else 18), '#f0904a', lw=6); flat(ctx, E_(44, -136, 9, 9), '#17141d', ink=False); ctx.restore()
def chutecap(ctx, t, o):
    ctx.rotate(math.sin(t * 1.4) * .08)
    for x in (-250, -90, 90, 250): line(ctx, [(x, -330), (x * .22, 40)], lw=6)
    cel(ctx, P(('M', -300, -320), ('C', -290, -620, 290, -620, 300, -320), ('Q', 225, -370, 150, -320), ('Q', 75, -370, 0, -320), ('Q', -75, -370, -150, -320), ('Q', -225, -370, -300, -320), ('Z',)), '#f08a3a', light=(20, -14), lw=11)
    for x in (-150, 0, 150): curve(ctx, (x, -322), (x * .9, -430), (x * .5, -520), (0, -545), lw=6)
    cel(ctx, PP([(-90, 200), (90, 200), (54, 30), (-54, 30)]), '#e8ecf4', light=(12, 0), lw=10); cel(ctx, E_(0, 112, 36, 36), '#5a90b8', lw=8); cel(ctx, PP([(-98, 200), (98, 200), (84, 236), (-84, 236)]), '#6a7484', lw=8)
P5 = dict(chutecap=chutecap, bats=bats, pigeon=pigeon, subm=subm, lawnchair=lawnchair, pizza=pizza, nickel=nickel, bolt=bolt, jacks=jacks, lifthouse=lifthouse, airtank=airtank, tvset=tvset, chessbox=chessbox, fairies=fairies, skull=skull, tablet=tablet, falls=falls, barrel2=barrel2, rope=rope, stove=stove, earjar=earjar, bottle=bottle, whirl=whirl, mermaid=mermaid, fort=fort, flagpole=flagpole, cod=cod, cuttent=cuttent, footprints=tracks_, coffin=coffin, ironbar=ironbar, station=satellite, gas=gascloud, moosebox=moosehead, mosquito=bee)
