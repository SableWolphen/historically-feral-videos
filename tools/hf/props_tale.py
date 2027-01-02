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
