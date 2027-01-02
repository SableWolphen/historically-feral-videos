"""Things to draw for the one-person, one-moment-at-a-time stories (293 and up)."""
import math, creepy, scene as S
from props_long import pr, box
from rig import P, cel, flat, line, curve, ellipse_path, poly_path, OUT
@pr
def stone(c, t, o):
    cel(c, ellipse_path(0, 10, 300, 52), '#4a4038', lw=9); cel(c, P(('M', -190, 6), ('L', -190, -330), ('C', -190, -520, 190, -520, 190, -330), ('L', 190, 6), ('Z',)), '#a29eae', light=(22, -12), lw=OUT); ls = o.split('/')
    [S.text(c, l, 0, -300 + i * 92 + (46 if len(ls) == 1 else 0), 84 if len(l) < 6 else 72, '#3a3448', 'Bangers', stroke=0, shadow=False) for i, l in enumerate(ls)]
@pr
def planeseat(c, t, o):   # she is buckled into this (goes behind her); wind lines rush up
    for i in range(14): x = -520 + i * 80; y = (-t * 2600 + i * 431) % 2200 - 1500; line(c, [(x, y), (x, y + 240)], lw=9, c='#dfe8f2')
    box(c, -300, -900, 600, 900, '#4a6aa0', 11); box(c, -230, -1060, 460, 210, '#5a7cb4', 11)
@pr
def belt(c, t, o):
    box(c, -360, -60, 720, 76, '#2a2a34', 9); box(c, -70, -82, 140, 120, '#c8ccd4', 9)
    for q in (-1, 1): box(c, q * 350 - 50, -150, 100, 330, '#3a5488', 9)
@pr
def woodbox(c, t, o):
    c.rotate(math.sin(t * 2) * .05); box(c, -190, -230, 380, 230, '#a87848', 11); box(c, -210, -290, 420, 74, '#c08e58', 11); box(c, -26, -250, 52, 60, '#e0b84a', 7)
    if o == 'note': c.save(); c.translate(0, -400); c.rotate(-.08); box(c, -130, -110, 260, 190, '#fff6dc', 9); [line(c, [(-90, -66 + i * 42), (90, -66 + i * 42)], lw=7, c='#8a8074') for i in range(3)]; c.restore()
@pr
def eel(c, t, o):
    w = lambda k: math.sin(t * 6 + k) * 60; pts = ((-330, -200 + w(0)), (-120, -430 + w(1)), (110, 20 + w(2)), (330, -240 + w(3))); curve(c, *pts, lw=104); curve(c, *pts, lw=78, c='#5a7a4a')
    x, y = pts[3]; cel(c, ellipse_path(x, y, 74, 58), '#5a7a4a', light=(8, -8), lw=9); flat(c, ellipse_path(x + 22, y - 16, 14, 14), '#fffbe6', lw=5); flat(c, ellipse_path(x + 26, y - 15, 6, 7), '#15101e', ink=False)
@pr
def feast(c, t, o):   # table of food. o=empty: only bones and crumbs
    r = ('pie', 'pie', 'ham', 'milk', 'pie', 'ham') if o != 'empty' else ('bone',) * 6
    for i, k in enumerate(r):
        x = -400 + i * 160; y = -250 - 30 * (i % 2)
        if k == 'pie': cel(c, ellipse_path(x, y - 10, 110, 34), '#d8d4cc', lw=8); cel(c, P(('M', x - 96, y - 16), ('C', x - 90, y - 120, x + 90, y - 120, x + 96, y - 16), ('Z',)), '#d8944a', light=(8, -8), lw=9); line(c, [(x - 20, y - 80), (x + 10, y - 60)], lw=7)
        if k == 'ham': cel(c, ellipse_path(x, y - 60, 96, 66), '#c8604a', light=(10, -10), lw=9); line(c, [(x + 80, y - 90), (x + 130, y - 130)], lw=26); line(c, [(x + 80, y - 90), (x + 130, y - 130)], lw=12, c='#fff3dc')
        if k == 'milk': box(c, x - 56, y - 190, 112, 190, '#f4f2ec', 9)
        if k == 'bone': line(c, [(x - 50, y - 16), (x + 50, y - 40)], lw=26); line(c, [(x - 50, y - 16), (x + 50, y - 40)], lw=12, c='#fff3dc')
    box(c, -560, -250, 1120, 90, '#9a6a42', 11); [box(c, q * 440 - 40, -160, 80, 260, '#7a5234', 9) for q in (-1, 1)]
@pr
def key(c, t, o):   # the telegraph key, tapping
    d = 16 if math.sin(t * 15) * math.sin(t * 4.3) > 0 else 0; box(c, -420, -70, 840, 90, '#7a5234', 11); box(c, -60, -150, 120, 84, '#c89a3a', 9); c.save(); c.translate(0, -160); c.rotate(.03 + d * .004); box(c, -330, -28, 620, 46, '#d8ac48', 10); c.restore(); cel(c, ellipse_path(-310, -190 + d * 2, 92, 34), '#2a2430', light=(6, -6), lw=10)
    if d: [line(c, [(-310 + q * 120, -250), (-310 + q * 170, -300)], lw=12, c='#ffcd3a') for q in (-1, 0, 1)]
@pr
def fireship(c, t, o):
    for i in range(7): x = -300 + i * 100; h = 300 + 90 * math.sin(t * 9 + i * 2); flat(c, P(('M', x - 80, -230), ('Q', x - 60, -230 - h * .6, x + 10 * math.sin(t * 7 + i), -230 - h), ('Q', x + 70, -230 - h * .5, x + 80, -230), ('Z',)), ('#f0752c', '#ffcd3a')[i % 2], lw=8)
    for i in range(6): a = (t * .5 + i / 6) % 1; flat(c, ellipse_path(-60 + 190 * a + 40 * math.sin(i * 2), -480 - a * 620, 100 + 130 * a, 84 + 100 * a), '#3a3640', ink=False)
    box(c, 60, -360, 150, 150, '#d8d0c0', 10); cel(c, P(('M', -460, -230), ('L', 470, -230), ('L', 380, 20), ('L', -370, 20), ('Z',)), '#4a3a44', light=(14, -12), lw=OUT); line(c, [(-430, -130), (440, -130)], lw=12, c='#a8483a')
@pr
def chimneyhouse(c, t, o):   # a farmhouse in the snow. o=smoke
    if o == 'smoke': [flat(c, ellipse_path(210 + 130 * a + 20 * math.sin(t * 2 + i), -760 - a * 480, 46 + 74 * a, 40 + 56 * a), '#a8a4b0', ink=False) for i in range(6) for a in [((t * .22 + i / 6) % 1)]]
    box(c, 160, -760, 100, 260, '#7a5248', 10); box(c, -420, -380, 840, 390, '#8a7a6a', OUT); cel(c, poly_path([(-490, -360), (-250, -650), (250, -650), (490, -360)]), '#d8dce8', light=(14, -12), lw=OUT); box(c, -70, -250, 140, 260, '#3a2a24', 9)
    for x in (-330, 190): box(c, x, -280, 140, 130, '#e8b04a' if o == 'smoke' else '#1c1a28', 9); line(c, [(x + 70, -280), (x + 70, -150)], lw=7)
@pr
def trail(c, t, o):   # footprints in the snow going up to the door
    for i in range(9): k = 1 - i / 11; y = 40 - i * 62 * k - i * 14; flat(c, ellipse_path((-1) ** i * 62 * k, y, 46 * k, 70 * k), '#5a6488', lw=6)
@pr
def trail(c, t, o):   # footprints in the snow going up to the door
    y = 60.
    for i in range(8): k = .86 ** i; x = (-1) ** i * 74 * k; flat(c, ellipse_path(x, y, 40 * k, 62 * k), '#56608a', lw=5); flat(c, ellipse_path(x, y + 74 * k, 30 * k, 26 * k), '#56608a', lw=5); y -= 120 * k
@pr
def plaindoor(c, t, o):
    box(c, -210, -720, 420, 730, o or '#5a3f30', OUT); [box(c, x, y, 140, 250, '#6e4e3c', 8) for x in (-165, 25) for y in (-660, -350)]; flat(c, ellipse_path(160, -360, 20, 20), '#d8ac48', lw=7)
@pr
def barshelf(c, t, o):   # bottles behind the bar
    for j in range(2):
        y = -330 - j * 330; box(c, -480, y, 960, 40, '#7a5234', 9)
        for i in range(9): x = -430 + i * 107; h = 130 + 40 * ((i * 7 + j) % 3); k = ('#5a8a5a', '#b8743a', '#7a4a5a', '#5a7a9a', '#c8a84a')[(i * 3 + j) % 5]; box(c, x - 30, y - h, 60, h, k, 8); box(c, x - 12, y - h - 46, 24, 50, k, 7)
@pr
def taxi(c, t, o):
    b = abs(math.sin(t * 16)) * 8; [line(c, [(-640 - i * 30, -120 - i * 70), (-470, -120 - i * 70)], lw=12, c='#fff6dc') for i in range(3)]
    cel(c, P(('M', -420, -70 - b), ('L', -420, -210 - b), ('L', -250, -230 - b), ('L', -190, -400 - b), ('L', 130, -400 - b), ('L', 190, -230 - b), ('L', 420, -200 - b), ('L', 430, -70 - b), ('Z',)), '#f0b92c', light=(14, -12), lw=OUT); box(c, -150, -366 - b, 120, 124, '#cfe2ec', 8); box(c, 0, -366 - b, 110, 124, '#cfe2ec', 8)
    for i in range(10): flat(c, poly_path([(-400 + i * 80, -170 - b), (-360 + i * 80, -170 - b), (-360 + i * 80, -140 - b), (-400 + i * 80, -140 - b)]), '#2a2430', ink=False)
    for x in (-250, 260): cel(c, ellipse_path(x, -40, 88, 88), '#2a2430', light=(6, -6), lw=10); flat(c, ellipse_path(x, -40, 38, 38), '#c8ccd4', lw=7)
@pr
def trash(c, t, o):
    cel(c, poly_path([(-160, -330), (160, -330), (130, 10), (-130, 10)]), '#7a828e', light=(14, -8), lw=OUT); [line(c, [(x, -300), (x * .84, -16)], lw=7) for x in (-90, 0, 90)]; cel(c, ellipse_path(0, -330, 176, 40), '#8e96a4', lw=10)
    line(c, [(-80, -350), (-130, -450)], lw=30); line(c, [(-80, -350), (-130, -450)], lw=14, c='#fff3dc'); cel(c, ellipse_path(40, -380, 64, 44), '#c8d84a', light=(6, -6), lw=8)
@pr
def rooster(c, t, o):   # a big proud rooster. o=egg: standing over the egg
    b = math.sin(t * 2.2) * 6; h = math.sin(t * 1.3) * .06
    for q in (-46, 40): line(c, [(q, -110), (q - 4, 0)], lw=24); line(c, [(q, -110), (q - 4, 0)], lw=12, c='#e8a83a'); [line(c, [(q - 4, -2), (q + d, 16)], lw=14, c='#15101e') or line(c, [(q - 4, -2), (q + d, 16)], lw=6, c='#e8a83a') for d in (-34, 8, 46)]
    for i, (x, y, col) in enumerate(((-330, -470, '#2a5a5a'), (-370, -380, '#2f7a5a'), (-350, -290, '#245060'), (-300, -540, '#3a8a6a'))):
        w = math.sin(t * 1.8 + i) * 10; cel(c, P(('M', -120, -250), ('C', -180, y - 90, x - 10, y - 90 + w, x, y + 60 + w), ('C', x + 70, y - 10, -170, -130, -110, -170), ('Z',)), col, light=(10, -8), lw=9)
    cel(c, P(('M', -170, -260 + b), ('C', -170, -60, 130, -50, 170, -230 + b), ('C', 190, -360, 150, -440, 90, -470 + b), ('C', 40, -380, -60, -350, -170, -260 + b), ('Z',)), '#b8502a', light=(18, -12), lw=OUT)
    cel(c, P(('M', -110, -250 + b), ('C', -90, -120, 40, -110, 70, -230 + b), ('C', 20, -290, -50, -300, -110, -250 + b), ('Z',)), '#7a2f24', light=(10, -8), lw=9)
    c.save(); c.translate(110, -440 + b); c.rotate(h)
    cel(c, P(('M', -60, 90), ('C', -70, -40, -50, -150, 20, -160), ('C', 100, -165, 120, -80, 96, 0), ('C', 90, 60, 50, 110, 0, 120), ('Z',)), '#e8963a', light=(14, -10), lw=OUT)
    cel(c, P(('M', -40, -130), ('C', -70, -220, -20, -230, -6, -190), ('C', 0, -260, 50, -250, 50, -190), ('C', 80, -230, 120, -200, 90, -130), ('Z',)), '#d8323a', light=(8, -8), lw=9)
    cel(c, P(('M', 92, -84), ('L', 176, -56), ('L', 94, -30), ('Z',)), '#f2c84a', lw=9); cel(c, P(('M', 70, -24), ('C', 50, 60, 110, 70, 104, -20), ('Z',)), '#d8323a', lw=8)
    flat(c, ellipse_path(50, -84, 26, 28), '#fffbe6', lw=7); flat(c, ellipse_path(58, -82, 11, 14), '#15101e', ink=False); c.restore()
    if o == 'egg': _egg(c, -290, 10, .8)
def _egg(c, x, y, s, a=0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); cel(c, P(('M', 0, 0), ('C', -120, 0, -110, -230, 0, -240), ('C', 110, -230, 120, 0, 0, 0), ('Z',)), '#f6ead0', light=(16, -12), lw=OUT); flat(c, ellipse_path(-34, -150, 14, 26), '#fffdf4', ink=False); c.restore()
@pr
def egg(c, t, o):   # o=number of eggs in a row; o='toad': a toad is sitting on it
    n = o if isinstance(o, int) else 1
    for i in range(n): _egg(c, (i - (n - 1) / 2) * 250, 0, 1, math.sin(t * 3 + i) * .05)
    if o == 'toad':
        p = math.sin(t * 3) * 8; cel(c, P(('M', -200, -190), ('C', -230, -340, -120, -400 - p, 0, -400 - p), ('C', 120, -400 - p, 230, -340, 200, -190), ('C', 120, -240, -120, -240, -200, -190), ('Z',)), '#7a9a4a', light=(16, -12), lw=OUT)
        for q in (-1, 1): cel(c, ellipse_path(q * 90, -410 - p, 50, 50), '#8aaa56', lw=9); flat(c, ellipse_path(q * 90, -412 - p, 26, 28), '#f2d84a', lw=6); flat(c, ellipse_path(q * 90, -412 - p, 8, 20), '#15101e', ink=False)
        curve(c, (-90, -300 - p), (-40, -270), (40, -270), (90, -300 - p), lw=10)
@pr
def cockatrice(c, t, o):   # the monster everybody was scared of: rooster head, snake body
    w = math.sin(t * 2) * 30; pts = ((-340, 0), (-500 + w, -420), (420 - w, -60), (20, -520)); curve(c, *pts, lw=170); curve(c, *pts, lw=136, c='#4a7a4a')
    for q in (-1, 1): cel(c, P(('M', q * 40, -360), ('C', q * 200, -640 - w, q * 420, -600 - w, q * 470, -420), ('L', q * 350, -440), ('L', q * 300, -340), ('L', q * 210, -390), ('L', q * 130, -290), ('Z',)), '#5a3a6a', light=(12, -10), lw=OUT)
    c.save(); c.translate(20, -560); cel(c, ellipse_path(0, 0, 130, 125), '#c8502a', light=(14, -12), lw=OUT); cel(c, P(('M', -90, -90), ('C', -120, -220, -50, -210, -30, -150), ('C', -20, -250, 40, -240, 44, -150), ('C', 80, -210, 130, -180, 90, -80), ('Z',)), '#d8323a', lw=9)
    cel(c, P(('M', -46, 20), ('L', 46, 20), ('L', 0, 120), ('Z',)), '#f2c84a', lw=9)
    for q in (-1, 1): flat(c, ellipse_path(q * 58, -16, 34, 34), '#fff06a', lw=7); flat(c, ellipse_path(q * 58, -16, 9 + 3 * math.sin(t * 7), 26), '#c81e2a', ink=False); line(c, [(q * 20, -44), (q * 100, -74)], lw=14)
    c.restore()
@pr
def bonfire(c, t, o):   # a pile of sticks. o=lit
    if o == 'lit':
        for i, (x, h, col) in enumerate(((-120, 330, '#e8642a'), (110, 360, '#e8642a'), (0, 470, '#f08a2a'), (-50, 280, '#f8c84a'), (60, 260, '#f8c84a'))): w = math.sin(t * 9 + i * 2) * 34; cel(c, P(('M', x - 100, -40), ('C', x - 130, -h * .5, x + w - 20, -h * .6, x + w, -h), ('C', x + w + 30, -h * .6, x + 130, -h * .5, x + 100, -40), ('Z',)), col, lw=9)
    for i in range(7): a = -.5 + i * .17; c.save(); c.translate(-210 + i * 70, -36); c.rotate(a); box(c, -190, -26, 380, 52, ('#8a5a34', '#7a4c2c')[i % 2], 9); c.restore()
@pr
def cradle(c, t, o):   # o: None baby asleep, 'over' tipped and empty
    c.rotate(-1.15 if o == 'over' else math.sin(t * 1.6) * .05)
    cel(c, P(('M', -250, -330), ('C', -300, -430, -170, -470, -120, -330), ('Z',)), '#8a5a34', lw=9)
    if o != 'over':
        cel(c, ellipse_path(-120, -270, 92, 86), '#e8c8a0', light=(10, -10), lw=9); [cel(c, P(('M', -120 + q * 40, -340), ('L', -120 + q * 92, -400), ('L', -120 + q * 88, -310), ('Z',)), '#d8b08a', lw=8) for q in (-1, 1)]
        for q in (-1, 1): curve(c, (-120 + q * 38 - 18, -272), (-120 + q * 38 - 8, -258), (-120 + q * 38 + 8, -258), (-120 + q * 38 + 18, -272), lw=8)
        curve(c, (-136, -236), (-126, -226), (-114, -226), (-104, -236), lw=7); cel(c, P(('M', -60, -210), ('C', 0, -330, 190, -310, 250, -210), ('Z',)), '#8ab0d8', light=(12, -10), lw=9)
    cel(c, P(('M', -290, -240), ('L', 290, -240), ('L', 230, -40), ('L', -230, -40), ('Z',)), '#a87044', light=(14, -10), lw=OUT); [line(c, [(x, -226), (x * .84, -52)], lw=8, c='#7a4c2c') for x in (-190, -95, 0, 95, 190)]
    curve(c, (-290, -20), (-120, 50), (120, 50), (290, -20), lw=44); curve(c, (-290, -20), (-120, 50), (120, 50), (290, -20), lw=24, c='#8a5a34')
@pr
def snake(c, t, o):   # o=dead: belly up, x eyes
    w = 0 if o == 'dead' else math.sin(t * 3) * 30; col = '#6a8a3a'; A = ((-420, -20), (-300, -260 + w), (-180, 140), (0, -60)); B = ((0, -60), (150, -240), (250, 120 - w), (360, -70))
    for lw, k in ((110, None), (82, col)):
        for s in (A, B): curve(c, *s, lw=lw, **({'c': k} if k else {}))
    cel(c, ellipse_path(380, -90, 92, 66), col, light=(10, -10), lw=9)
    if o == 'dead': [line(c, [(400 - 20, -104 - d), (400 + 20, -104 + d)], lw=10) for d in (-20, 20)]; curve(c, (464, -70), (500, -40), (490, -10), (520, 0), lw=12, c='#d83a4a')
    else: flat(c, ellipse_path(400, -110, 20, 20), '#f2e04a', lw=6); flat(c, ellipse_path(404, -110, 6, 16), '#15101e', ink=False); curve(c, (466, -80), (500, -80), (520, -100), (540, -96), lw=11, c='#d83a4a')
@pr
def dogwell(c, t, o):   # the old well, filled in with stones. o='gone': dug up
    import random; R = random.Random(4)
    for x, y in ((-230, -40), (-120, -10), (0, 0), (120, -10), (230, -40), (-175, -110), (-60, -90), (60, -90), (175, -110)): cel(c, ellipse_path(x, y, 76, 54), '#9a96a2', light=(10, -10), lw=9)
    if o == 'gone': flat(c, ellipse_path(0, -190, 210, 70), '#1a1420', lw=OUT)
    else: [cel(c, ellipse_path(x, y, 70 + R.random() * 20, 50), '#b0acb8', light=(10, -10), lw=9) for x, y in ((-150, -190), (150, -190), (-40, -180), (60, -185), (-90, -260), (20, -270), (100, -250), (0, -330))]
@pr
def stumps(c, t, o):   # trees that got cut down and set on fire
    for i, x in enumerate((-330, -60, 250)):
        h = 110 + 30 * (i % 2); box(c, x - 60, -h, 120, h, '#7a5236', OUT); cel(c, ellipse_path(x, -h, 62, 22), '#d8b07a', lw=9)
        for j, (dx, hh, col) in enumerate(((-20, 210, '#e8642a'), (24, 170, '#f8c84a'))): w = math.sin(t * 9 + i + j) * 22; cel(c, P(('M', x + dx - 44, -h), ('C', x + dx - 60, -h - hh * .5, x + dx + w, -h - hh * .6, x + dx + w, -h - hh), ('C', x + dx + w + 10, -h - hh * .6, x + dx + 60, -h - hh * .5, x + dx + 44, -h), ('Z',)), col, lw=8)
def _leg(c, x, y, sw, col, L=230, w=74):
    c.save(); c.translate(x, y); c.rotate(sw); cel(c, P(('M', -w / 2, -30), ('L', -w * .38, L), ('L', w * .62, L), ('L', w / 2, -30), ('Z',)), col, lw=10); c.restore()
@pr
def bigtiger(c, t, o):   # a real-sized tiger, side on. o: None walk, 'run', 'kid' (carrying the boy), 'man' (kid, and Jamrach hanging on), 'sign'
    v = 9 if o in ('run', 'kid', 'man') else 3; A = .5 if v == 9 else .22; b = abs(math.sin(t * v)) * (34 if v == 9 else 8); O = '#e88a34'; c.translate(0, -b)
    for x, p in ((-210, .6), (210, 2.2)): _leg(c, x, -240, math.sin(t * v + p) * A, '#c06a24')
    w = math.sin(t * 3) * 50; T = ((-300, -360), (-470, -380), (-460, -640 + w), (-570, -600 + w)); curve(c, *T, lw=74); curve(c, *T, lw=50, c=O)
    cel(c, P(('M', -330, -300), ('C', -360, -470, -160, -470, 0, -440), ('C', 140, -430, 260, -480, 320, -380), ('C', 350, -230, 220, -170, 60, -190), ('C', -100, -160, -300, -150, -330, -300), ('Z',)), O, light=(18, -14), lw=OUT)
    for x in (-250, -170, -90, -10, 70, 150): cel(c, P(('M', x - 18, -446), ('L', x + 22, -446), ('L', x + 6, -310), ('Z',)), '#231a24', lw=4)
    for x, p in ((-250, 0), (170, 1.6)): _leg(c, x, -240, math.sin(t * v + p) * A, O)
    c.save(); c.translate(360, -430); c.rotate(math.sin(t * 2) * .05)
    for q in (-90, 60): cel(c, ellipse_path(q, -120, 46, 46), O, lw=9)
    cel(c, ellipse_path(0, 0, 165, 145), O, light=(16, -14), lw=OUT); cel(c, ellipse_path(80, 50, 104, 74), '#fbf0e0', lw=9); cel(c, P(('M', 104, -4), ('L', 166, -4), ('L', 136, 34), ('Z',)), '#3a2428', lw=6)
    for a in (-70, -10, 50): cel(c, P(('M', a - 14, -138 + abs(a) * .2), ('L', a + 18, -138 + abs(a) * .2), ('L', a + 2, -70), ('Z',)), '#231a24', lw=4)
    flat(c, ellipse_path(40, -40, 30, 30), '#f8e46a', lw=7); flat(c, ellipse_path(48, -38, 11, 17), '#15101e', ink=False); line(c, [(6, -76), (74, -64)], lw=12)
    if o in ('kid', 'man'):
        c.translate(120, 96); c.rotate(math.sin(t * 9) * .15); cel(c, P(('M', -20, -20), ('L', 90, 10), ('L', 70, 170), ('L', -60, 150), ('Z',)), '#5a7aa8', lw=9)
        for q, a in ((-34, .2), (40, -.2)): line(c, [(q, 150), (q + 20 * math.sin(t * 12 + q), 250)], lw=34); line(c, [(q, 150), (q + 20 * math.sin(t * 12 + q), 250)], lw=20, c='#4a4450')
        cel(c, ellipse_path(120, -30, 72, 66), '#b89a86', light=(8, -8), lw=9); [cel(c, ellipse_path(120 + q, -104, 32, 32), '#c8a896', lw=8) for q in (-50, 56)]
        for q in (100, 146): flat(c, ellipse_path(q, -40, 15, 17), '#fffbf0', lw=5); flat(c, ellipse_path(q + 2, -38, 5, 7), '#15101e', ink=False)
        flat(c, ellipse_path(124, 4, 14, 16), '#5a1e2a', lw=5)
    c.restore()
    if o == 'pet':   # the boy standing right in front of it with his hand up
        c.save(); c.translate(690, b)
        for q in (-34, 34): line(c, [(q, -90), (q, 0)], lw=46); line(c, [(q, -90), (q, 0)], lw=30, c='#4a4450')
        y = -250 + math.sin(t * 5) * 10; line(c, [(-40, -210), (-150, y)], lw=46); line(c, [(-40, -210), (-150, y)], lw=30, c='#5a7aa8'); cel(c, ellipse_path(-158, y, 26, 26), '#b89a86', lw=8)
        cel(c, P(('M', -66, -250), ('L', 66, -250), ('L', 84, -70), ('L', -84, -70), ('Z',)), '#5a7aa8', light=(10, -8), lw=OUT)
        for q in (-76, 76): cel(c, ellipse_path(q, -410, 50, 50), '#9a92a2', lw=9); flat(c, ellipse_path(q, -408, 28, 28), '#f0a8b0', lw=6)
        cel(c, ellipse_path(0, -330, 98, 92), '#9a92a2', light=(10, -10), lw=OUT); cel(c, ellipse_path(-60, -306, 52, 38), '#f0e8ec', lw=8); flat(c, ellipse_path(-108, -318, 16, 14), '#e87a90', lw=6)
        for q in (-50, 14): flat(c, ellipse_path(q, -356, 20, 24), '#fffbf0', lw=6); flat(c, ellipse_path(q - 6, -354, 8, 11), '#15101e', ink=False)
        curve(c, (-90, -286), (-70, -270), (-50, -270), (-34, -290), lw=8); c.restore()
    if o == 'man':
        c.save(); c.translate(-60, -500 + math.sin(t * 9) * 16); cel(c, P(('M', -230, 20), ('L', 60, -60), ('L', 90, 60), ('L', -210, 110), ('Z',)), '#4a3a5a', light=(10, -8), lw=OUT); line(c, [(60, 0), (230, 20)], lw=58); line(c, [(60, 0), (230, 20)], lw=38, c='#4a3a5a')
        for q in (-1, 1): cel(c, P(('M', 80 + q * 24, -180), ('C', 80 + q * 30, -250, 80 + q * 60, -270, 80 + q * 84, -270), ('C', 80 + q * 70, -230, 80 + q * 60, -210, 80 + q * 56, -170), ('Z',)), '#c8a878', lw=8); cel(c, ellipse_path(80 + q * 112, -120, 44, 20), '#f0ece4', lw=8)
        cel(c, P(('M', 50, -50), ('L', 110, -50), ('L', 80, 30), ('Z',)), '#c8c0b0', lw=8); cel(c, ellipse_path(80, -110, 88, 84), '#f6f2ea', light=(10, -10), lw=OUT); flat(c, ellipse_path(86, -88, 18, 12), '#3a2428', lw=5)
        for q in (64, 116): flat(c, ellipse_path(q, -124, 17, 19), '#fffbf0', lw=6); flat(c, ellipse_path(q + 3, -122, 6, 8), '#15101e', ink=False)
        line(c, [(66, -70), (124, -70)], lw=10); c.restore()
@pr
def crate(c, t, o):   # big wooden crate. o: None eyes inside, 'push' boards bulging, 'open' broken and empty
    k = math.sin(t * 16) * 10 if o == 'push' else 0; c.translate(k, 0); box(c, -330, -520, 660, 520, '#2a1e24', OUT)
    if o != 'open':
        for q in (-70, 70): flat(c, ellipse_path(q, -280, 34, 26), '#f8e46a', lw=6); flat(c, ellipse_path(q, -280, 9, 22), '#15101e', ink=False)
    for i in range(6):
        if o == 'open' and i in (1, 2, 3, 4): continue
        c.save(); c.translate(-275 + i * 110, -260); c.rotate((.1 * math.sin(t * 16 + i) if o == 'push' else 0) + (.2 if o == 'open' else 0)); box(c, -28, -256, 56, 512, '#b07c48', 9); c.restore()
    for y in (-520, -60): box(c, -350, y, 700, 62, '#9a6a3a', OUT)
    if o == 'open': [(c.save(), c.translate(x, 30), c.rotate(a), box(c, -130, -24, 260, 48, '#b07c48', 9), c.restore()) for x, a in ((-300, .3), (40, -.2), (320, .5))]
@pr
def rocks(c, t, o):   # a little wall of rocks. o=how many rows
    n = o or 2
    for j in range(n):
        for i in range(6 - j): cel(c, ellipse_path(-300 + i * 120 + j * 60, -40 - j * 84, 74, 54), ('#9a9288', '#aaa296', '#8a847c')[(i + j) % 3], light=(10, -10), lw=10)
@pr
def rhino(c, t, o):   # o: None charging, 'hole' stuck in the sewer
    v = 8; col = '#8a8c98'; b = abs(math.sin(t * v)) * 22
    if o == 'hole': flat(c, ellipse_path(0, 0, 560, 110), '#1a1420', lw=OUT); c.save(); c.rectangle(-700, -900, 1400, 945); c.clip(); c.translate(-180, 230); b = 0
    c.translate(0, -b)
    for x, p in ((-200, .6), (170, 2.2)): _leg(c, x, -190, math.sin(t * v + p) * .4, '#70727e', 180, 96)
    cel(c, P(('M', -350, -300), ('C', -380, -520, -120, -560, 40, -500), ('C', 180, -520, 300, -460, 300, -330), ('C', 290, -150, 120, -130, 0, -140), ('C', -160, -120, -330, -140, -350, -300), ('Z',)), col, light=(18, -14), lw=OUT)
    for x, p in ((-250, 0), (120, 1.6)): _leg(c, x, -190, math.sin(t * v + p) * .4, col, 180, 96)
    c.save(); c.translate(300, -380); c.rotate(.1 + math.sin(t * 4) * .05); [cel(c, P(('M', q, -100), ('L', q - 16, -190), ('L', q + 50, -120), ('Z',)), col, lw=9) for q in (-70, 0)]
    cel(c, P(('M', -120, -90), ('C', -40, -160, 120, -90, 250, 0), ('C', 290, 60, 230, 130, 140, 120), ('C', 40, 130, -100, 110, -120, -90), ('Z',)), '#9698a4', light=(16, -12), lw=OUT)
    cel(c, P(('M', 170, -50), ('C', 200, -120, 260, -200, 320, -230), ('C', 310, -130, 290, -50, 250, 0), ('Z',)), '#efe6d2', lw=9); cel(c, P(('M', 70, -96), ('L', 120, -180), ('L', 140, -66), ('Z',)), '#efe6d2', lw=8)
    flat(c, ellipse_path(40, -20, 24, 24), '#fffbe6', lw=7); flat(c, ellipse_path(48, -18, 9, 11), '#15101e', ink=False); line(c, [(6, -54), (76, -40)], lw=12); curve(c, (130, 80), (170, 70), (200, 70), (230, 50), lw=9); c.restore()
    if o == 'hole': c.restore()
@pr
def cages(c, t, o):   # a row of cages with sleeping animals. o=open: empty
    for i, (x, col) in enumerate(((-360, '#e8b04a'), (0, '#e88a34'), (360, '#8a6a4a'))):
        box(c, x - 165, -460, 330, 460, '#3a3644', OUT)
        if o != 'open':
            b = math.sin(t * 1.6 + i) * 8
            if i == 0: cel(c, ellipse_path(x, -130, 132, 120), '#a8642a', lw=9)
            cel(c, ellipse_path(x, -120, 96, 84 + b * .4), col, light=(10, -10), lw=9); [cel(c, ellipse_path(x + q * 62, -196, 28, 28), col, lw=8) for q in (-1, 1)]
            [curve(c, (x + q * 38 - 18, -130), (x + q * 38 - 8, -116), (x + q * 38 + 8, -116), (x + q * 38 + 18, -130), lw=8) for q in (-1, 1)]; cel(c, ellipse_path(x, -94, 20, 14), '#3a2428', lw=5)
        for k in range(5):
            if o == 'open' and k in (1, 2, 3): continue
            line(c, [(x - 140 + k * 70, -456), (x - 140 + k * 70, -4)], lw=20); line(c, [(x - 140 + k * 70, -456), (x - 140 + k * 70, -4)], lw=10, c='#b8bcc8')
@pr
def paybook(c, t, o):
    c.rotate(-.06 + math.sin(t * 2) * .03); box(c, -230, -620, 460, 620, '#a8804a', OUT); box(c, -196, -586, 392, 552, '#c89c60', 7); S.text(c, 'PAY BOOK', 0, -470, 84, '#3a2428', 'Bangers', stroke=0, shadow=False); S.text(c, 'PRIVATE', 0, -330, 72, '#3a2428', 'Bangers', stroke=0, shadow=False); S.text(c, 'JACKIE', 0, -230, 104, '#8a2a34', 'Bangers', stroke=0, shadow=False); line(c, [(-150, -130), (150, -130)], lw=8, c='#3a2428')
@pr
def board(c, t, o):   # a wooden sign on a post: LINE/LINE
    box(c, -36, -420, 72, 430, '#7a5236', OUT); box(c, -330, -640, 660, 320, '#b8834e', OUT); box(c, -300, -612, 600, 264, '#d8a870', 7); ls = o.split('/')
    [S.text(c, l, 0, -520 + i * 112 + (50 if len(ls) == 1 else 0), 110 if len(l) < 9 else 92, '#3a2428', 'Bangers', stroke=0, shadow=False) for i, l in enumerate(ls)]
def _head(c, x, y, s, col, ex='worried', ear='round'):   # small simple head for cutaway pictures
    c.save(); c.translate(x, y); c.scale(s, s)
    for q in (-1, 1):
        if ear == 'flop': cel(c, P(('M', q * 60, -80), ('C', q * 150, -90, q * 150, 60, q * 100, 70), ('C', q * 70, 30, q * 70, -20, q * 50, -50), ('Z',)), '#8a5a34', lw=9)
        else: cel(c, ellipse_path(q * 74, -76, 36, 36), col, lw=9)
    cel(c, ellipse_path(0, 0, 104, 98), col, light=(10, -10), lw=OUT); cel(c, ellipse_path(0, 40, 56, 40), '#fbf0e0', lw=7); flat(c, ellipse_path(0, 18, 18, 13), '#2a1a22', lw=5)
    for q in (-38, 38): flat(c, ellipse_path(q, -26, 22, 25), '#fffbf0', lw=6); flat(c, ellipse_path(q, -22, 8, 11), '#15101e', ink=False); line(c, [(q - 22, -64 + (6 if q < 0 else -8)), (q + 22, -64 + (-8 if q < 0 else 6))], lw=9)
    curve(c, (-22, 62), (-8, 50 if ex == 'worried' else 74), (8, 50 if ex == 'worried' else 74), (22, 62), lw=8); c.restore()
@pr
def regbox(c, t, o):   # the crate cut open so you can see the man curled up inside. o: None, 'up' upside down, 'shut' closed with a label
    k = math.sin(t * 2) * .02; c.translate(0, -320); c.rotate((math.pi if o == 'up' else 0) + k); c.translate(0, 320)
    box(c, -400, -640, 800, 640, '#c89a62', OUT)
    if o == 'shut':
        for y in (-640, -430, -215, -2): line(c, [(-396, y), (396, y)], lw=9)
        for q in (-330, 270): box(c, q, -640, 60, 640, '#a87a48', 9)
        box(c, -210, -500, 420, 250, '#fff6dc', 9); S.text(c, 'TO: PERTH', 0, -410, 84, '#3a2428', 'Bangers', stroke=0, shadow=False); S.text(c, 'PAINT', 0, -310, 76, '#c8323a', 'Bangers', stroke=0, shadow=False) if False else S.text(c, 'AUSTRALIA', 0, -310, 84, '#c8323a', 'Bangers', stroke=0, shadow=False); return
    box(c, -350, -590, 700, 540, '#4a3428', 9); [line(c, [(x, -586), (x, -54)], lw=6, c='#3a281e') for x in (-230, -110, 10, 130, 250)]
    col = '#d8a468'; line(c, [(150, -120), (250, -330), (80, -130)], lw=92); line(c, [(150, -120), (250, -330), (80, -130)], lw=68, c='#4a5a7a')
    cel(c, P(('M', -190, -70), ('C', -270, -250, -210, -400, -90, -400), ('C', 40, -390, 110, -200, 110, -70), ('Z',)), '#c8503c', light=(12, -10), lw=OUT); line(c, [(-60, -300), (120, -230), (230, -280)], lw=60); line(c, [(-60, -300), (120, -230), (230, -280)], lw=38, c='#c8503c')
    _head(c, -100, -450, .95, col, ear='flop')
    for i, cc in enumerate(('#c83a3a', '#d8c43a')): box(c, 200 + i * 66, -126, 56, 72, cc, 7)
@pr
def belly(c, t, o):   # a furry middle with a hole you can see into. o: None, 'string' meat on a string going in, 'plug'
    cel(c, P(('M', -420, 300), ('C', -360, 0, -400, -400, -330, -760), ('L', 330, -760), ('C', 400, -400, 360, 0, 420, 300), ('Z',)), '#b88a5a', light=(24, -14), lw=OUT); cel(c, P(('M', -230, 300), ('C', -270, -100, -250, -500, -170, -758), ('L', 170, -758), ('C', 250, -500, 270, -100, 230, 300), ('Z',)), '#f2e2c8', lw=9)
    for x, y in ((-330, -560), (330, -500), (-350, -200), (345, -120)): line(c, [(x, y), (x + 22, y + 34)], lw=8); line(c, [(x + 30, y - 6), (x + 50, y + 28)], lw=8)
    cel(c, ellipse_path(0, -330, 150, 128), '#e8a0a0', lw=OUT)
    if o == 'plug': cel(c, ellipse_path(0, -330, 120, 100), '#fbf6ea', light=(10, -10), lw=10); [line(c, [(x, -400 + abs(x) * .3), (x + 14, -262 - abs(x) * .3)], lw=6, c='#c8beaa') for x in (-60, -20, 20, 60)]
    else:
        flat(c, ellipse_path(0, -330, 116, 96), '#5a1e2a', lw=9); c.save(); ellipse_path(0, -330, 116, 96)(c); c.clip(); w = math.sin(t * 2.4) * 8; flat(c, P(('M', -130, -290 + w), ('C', -60, -320 + w, 40, -260 - w, 130, -290 + w), ('L', 130, -200), ('L', -130, -200), ('Z',)), '#d8b43a', lw=7); [flat(c, ellipse_path(-50 + i * 48, -262 - (t * 30 + i * 20) % 44, 9, 9), '#f2dc7a', lw=4) for i in range(3)]; c.restore()
    if o == 'string':
        y = -560 + 190 * (.5 - .5 * math.cos(t * 1.4)); curve(c, (190, -1100), (160, -900), (30, y - 120), (0, y - 40), lw=14); curve(c, (190, -1100), (160, -900), (30, y - 120), (0, y - 40), lw=6, c='#fbf6ea'); cel(c, P(('M', -62, y - 40), ('C', -40, y - 76, 60, y - 70, 70, y - 20), ('C', 66, y + 50, -40, y + 54, -66, y + 14), ('Z',)), '#a8483a', light=(8, -8), lw=9); curve(c, (-34, y - 14), (-10, y - 34), (20, y + 10), (40, y - 10), lw=8, c='#f0c8b0')
@pr
def opmirror(c, t, o):   # a hand mirror; everything in it is flipped
    c.rotate(math.sin(t * 1.8) * .05); line(c, [(0, -120), (0, 260)], lw=70); line(c, [(0, -120), (0, 260)], lw=46, c='#a8702e'); cel(c, ellipse_path(0, -430, 340, 340), '#c89a4a', light=(14, -10), lw=OUT); cel(c, ellipse_path(0, -430, 284, 284), '#cfe6ee', lw=9)
    c.save(); ellipse_path(0, -430, 284, 284)(c); c.clip(); cel(c, ellipse_path(0, -300, 330, 230), '#f2e2c8', lw=9); [line(c, [(-100 + i * 50, -380 + i * 26), (-80 + i * 50, -370 + i * 26)], lw=12, c='#c8323a') for i in range(5)]; c.save(); c.translate(0, -560); c.scale(-1, 1); S.text(c, 'BACKWARDS', 0, 0, 92, '#3a4a6a', 'Bangers', stroke=0, shadow=False); c.restore(); line(c, [(-180, -600), (-80, -680)], lw=18, c='#ffffff'); c.restore()
@pr
def optools(c, t, o):   # a tray of doctor's tools under a lamp
    cel(c, P(('M', -420, 0), ('L', -360, -190), ('L', 360, -190), ('L', 420, 0), ('Z',)), '#c8d0da', light=(12, -10), lw=OUT); cel(c, P(('M', -370, -24), ('L', -326, -166), ('L', 326, -166), ('L', 370, -24), ('Z',)), '#8ac0c8', lw=8)
    for i, x in enumerate((-240, -120, 0)): line(c, [(x, -44), (x + 22, -150)], lw=26); line(c, [(x, -44), (x + 22, -150)], lw=13, c='#eef2f6')
    for q in (-1, 1): line(c, [(130, -100), (236, -100 + q * 44)], lw=20); line(c, [(130, -100), (236, -100 + q * 44)], lw=9, c='#eef2f6'); cel(c, ellipse_path(112, -100 + q * 26, 24, 20), '#eef2f6', lw=8)
@pr
def stitches(c, t, o):   # sewn up
    cel(c, P(('M', -600, 300), ('L', -600, -700), ('L', 600, -700), ('L', 600, 300), ('Z',)), '#f2e2c8', lw=OUT); curve(c, (-220, -380), (-60, -300), (60, -180), (200, -60), lw=18, c='#c8605a')
    n = 3 + int(min(4, t * 2)); [line(c, [(-190 + i * 62 - 44, -340 + i * 44 + 50), (-190 + i * 62 + 44, -340 + i * 44 - 50)], lw=15) for i in range(min(n, 7))]
@pr
def gunfire(c, t, o):   # two rifles pointed the same way; o='bang'
    for j, y in enumerate((-430, -190)):
        line(c, [(-420, y + 60), (-220, y)], lw=96); line(c, [(-420, y + 60), (-220, y)], lw=70, c='#8a5a34'); line(c, [(-240, y), (270, y)], lw=46); line(c, [(-240, y), (270, y)], lw=26, c='#6a7280'); line(c, [(-160, y + 30), (-160, y + 74)], lw=16)
        if o == 'bang': k = 1 + .2 * math.sin(t * 30 + j); cel(c, poly_path([(290 + math.cos(a * math.pi / 8) * (150 if a % 2 else 70) * k + 60, y + math.sin(a * math.pi / 8) * (150 if a % 2 else 70) * k) for a in range(16)]), '#f8c84a', lw=10); flat(c, ellipse_path(350, y, 46 * k, 46 * k), '#fff6d0', ink=False)
@pr
def bullet(c, t, o):   # one big bullet with a mark scratched in it
    c.rotate(.12 + math.sin(t * 2) * .05); box(c, -110, -330, 220, 330, '#d8a43a', OUT); cel(c, P(('M', -100, -330), ('C', -100, -520, -40, -620, 0, -640), ('C', 40, -620, 100, -520, 100, -330), ('Z',)), '#b8805a', light=(14, -10), lw=OUT); line(c, [(-110, -40), (110, -40)], lw=10); [line(c, [(-40, -220 - d), (40, -220 + d)], lw=16, c='#5a2a1a') for d in (-44, 44)]
@pr
def liner(c, t, o):   # the big ship at night. o: None level, 'tip' going down, 'end' only the back end
    a = dict(tip=.2, end=.75).get(o, 0) + math.sin(t) * .01; c.save(); c.rectangle(-900, -1400, 1800, 1400); c.clip(); c.translate(0, 40 + (160 if o == 'tip' else 330 if o == 'end' else 0)); c.rotate(a)
    for i, x in enumerate((-250, -90, 70, 230)): cel(c, P(('M', x - 42, -290), ('L', x - 30, -520), ('L', x + 50, -520), ('L', x + 38, -290), ('Z',)), '#d88a3a', light=(8, -6), lw=9); box(c, x - 32, -528, 84, 50, '#1e1a26', 8)
    box(c, -400, -300, 780, 90, '#f2ecdf', 9); cel(c, P(('M', -520, -215), ('L', 560, -215), ('L', 520, 60), ('L', -460, 60), ('Z',)), '#26222e', light=(8, -6), lw=OUT); line(c, [(-515, -196), (552, -196)], lw=10, c='#f2ecdf')
    for y in (-258, -150, -95): [flat(c, ellipse_path(x, y, 11, 11), '#ffe27a', lw=4) for x in range(-430 if y > -200 else -370, 500 if y > -200 else 360, 56)]
    c.restore(); [curve(c, (-900, 10 + j * 50), (-300, -30 + j * 50 + 14 * math.sin(t * 2 + j)), (300, 50 + j * 50), (900, 10 + j * 50), lw=14, c='#8ab8d8') for j in range(4)]
@pr
def chairs(c, t, o):   # deck chairs floating
    for i, (x, y) in enumerate(((-300, -40), (20, -190), (300, -20), (-60, 120))):
        c.save(); c.translate(x, y + math.sin(t * 2 + i) * 12); c.rotate(-.25 + i * .2 + math.sin(t * 1.6 + i) * .06); line(c, [(-110, 20), (90, 20), (170, -110)], lw=42); line(c, [(-110, 20), (90, 20), (170, -110)], lw=24, c='#c88a4a'); [line(c, [(q, -6), (q, 46)], lw=12) for q in (-80, -30, 20, 70)]; c.restore(); curve(c, (x - 190, y + 60), (x - 60, y + 40), (x + 60, y + 80), (x + 190, y + 60), lw=12, c='#a8d0e8')
@pr
def upboat(c, t, o):   # an upside-down lifeboat with men standing on it
    c.translate(0, math.sin(t * 1.5) * 10)
    for i, x in enumerate((-230, -115, 0, 115, 230)): box(c, x - 48, -350 - 20 * (i % 2), 96, 210, ('#3a4a6a', '#5a3a3a', '#3a5a4a')[i % 3], 9); _head(c, x, -410 - 20 * (i % 2), .58, ('#b89a7a', '#8a8a96', '#d8a468')[i % 3])
    cel(c, P(('M', -440, 0), ('C', -380, -190, -180, -210, 0, -210), ('C', 180, -210, 380, -190, 440, 0), ('Z',)), '#f2ecdf', light=(14, -10), lw=OUT); line(c, [(-400, -60), (400, -60)], lw=9); line(c, [(-320, -130), (320, -130)], lw=9)
    [curve(c, (-600, 20 + j * 54), (-200, -20 + j * 54), (200, 60 + j * 54), (600, 20 + j * 54), lw=14, c='#8ab8d8') for j in range(3)]
