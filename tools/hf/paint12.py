"""Quality pass: clothes that fit the period, better horns and tusks, full hair, effects that stay behind the characters (added to paint11.py)."""
import math, random, cairo
import paint as PT, paint2 as P2
from paint import *
from paint2 import BODY, ruff, HATS
from paint3 import rect, poly
_c12 = PT.coat
KINDS = ('lab', 'gown', 'tunic', 'toga', 'armor', 'doublet', 'shirt', 'vest', 'knit')
def collar(c, col_, dk, h=1): shape(c, lambda k: (k.move_to(-128, 180), k.curve_to(-60, 270, 70, 270, 140, 170), k.line_to(150, 170 + 60 * h), k.curve_to(80, 262 + 60 * h, -80, 262 + 60 * h, -142, 180 + 66 * h), k.close_path()), col_, [(ell(-110, 250, 80, 40), dk, .7, 18)], 6)
def lapels(c, col_, dk, y1=560, w=1.0):
    for s_ in (-1, 1): z = lambda k, s_=s_: (k.move_to(16 + s_ * 150, 178), k.line_to(16 + s_ * 96, 190), k.line_to(16 + s_ * 14, y1), k.line_to(16 + s_ * 120 * w, 430), k.line_to(16 + s_ * 100 * w, 392), k.line_to(16 + s_ * 172 * w, 346), k.close_path()); shape(c, z, col_, [(ell(16 + s_ * 150, 400, 50, 150), dk, .6, 22)], 5.5)
def folds(c, dk, seed=1):
    r = random.Random(seed)
    for x, y, l, b in ((-150, 600, 250, 26), (-70, 760, 300, -20), (90, 640, 260, 22), (170, 800, 260, -16), (-200, 960, 280, 14), (130, 1050, 260, 12)): tline(c, [(x, y), (x + b, y + l / 2), (x + b * .3, y + l)], 7, mix_(dk, '#100828', .12))
def coat(c, P, col_, dk, trim=RED, scarf=True):
    if scarf not in KINDS: return _c12(c, P, col_, dk, trim, scarf)
    kind = scarf; p = fur(BODY); tk = mix_(trim, '#200838', .62); W1, WD = '#fbf6f0', '#a894c8'; base = dict(vest=W1, armor='#a8b2c8').get(kind, col_); bd = dict(vest=WD, armor='#343c6c').get(kind, dk)
    shape(c, p, base, [(ell(-270, 560, 120, 420), bd, .85, 60), (ell(0, 250, 240, 60), bd, .6, 40), (ell(200, 520, 34, 300), '#ffb070', .3, 30), (ell(-40, 520, 60, 260), lt(base, .5), .5, 46), (ell(0, 1140, 320, 320), bd, .7, 80)], 7); c.save(); p(c); c.clip()
    if kind == 'lab':
        fill(c, poly((-104, 170), (136, 170), (52, 700), (20, 1480), (12, 1480), (4, 700)), '#7ab0d8'); soft(c, ell(-20, 320, 50, 150), '#2a4a90', .5, 24); shape(c, poly((-6, 262), (44, 258), (36, 312), (60, 560), (28, 610), (-6, 560), (8, 312)), '#34487c', [(ell(-4, 440, 18, 150), '#10163c', .8, 12)], 5)
        lapels(c, col_, dk, 660, 1.05); tline(c, [(18, 660), (24, 1000), (20, 1480)], 7, INKC); [shape(c, ell(46, y, 12, 12), '#c8d0e4', [], 4) for y in (740, 880, 1020)]; shape(c, rect(120, 560, 104, 110), mix_(col_, dk, .10), [], 5); [tline(c, [(142 + i * 24, 520), (142 + i * 24, 560), (142 + i * 24, 590)], 9, k) for i, k in enumerate(('#d03a44', '#3f62b0'))]
    elif kind == 'gown':
        folds(c, dk, 2); [tline(c, [(x, 330), (x * 1.12, 800), (x * 1.24, 1480)], 8, mix_(dk, '#100828', .2)) for x in (-150, -60, 100, 190)]
        for s_ in (-1, 1): shape(c, poly((16 + s_ * 4, 250), (16 + s_ * 52, 246), (16 + s_ * 66, 500), (16 + s_ * 12, 508)), W1, [(ell(16 + s_ * 20, 380, 14, 120), WD, .7, 10)], 5)
    elif kind in ('tunic', 'toga'):
        folds(c, dk); shape(c, poly((-70, 180), (100, 180), (20, 420)), P['light'], [(ell(-20, 240, 60, 60), P['ldk'], .7, 20)], 5); [tline(c, [(-70 + s_, 190), (-30 + s_ * .8, 300), (20 + s_ * .1, 420)], 15, trim) for s_ in (-6,)]; tline(c, [(106, 190), (66, 300), (22, 420)], 15, trim)
        shape(c, fur([(-300, 930), (-100, 960), (120, 960), (300, 930), (300, 1000), (100, 1032), (-100, 1032), (-300, 1000)]), '#7a4a34', [(ell(0, 1030, 260, 16), '#2c1028', .7, 12)], 6); shape(c, rect(-6, 946, 70, 98), '#e0b048', [(rect(12, 966, 34, 58), '#7a4a34', 1, 1)], 5)
        if kind == 'toga':
            shape(c, fur([(120, 170), (240, 190), (290, 330), (120, 760), (-120, 1100), (-320, 1300), (-330, 980), (-160, 760), (20, 460)]), trim if col_ in ('#e8ecf8', '#fbf6f0') else W1, [(ell(-60, 900, 160, 180), tk if col_ in ('#e8ecf8', '#fbf6f0') else WD, .6, 50)], 6.5); [tline(c, [(200 - i * 30, 260 + i * 30), (60 - i * 40, 640 + i * 30), (-220 - i * 10, 1040 + i * 50)], 7, mix_(dk, '#100828', .1)) for i in range(3)]
    elif kind == 'armor':
        shape(c, fur([(-170, 300), (0, 250), (200, 290), (236, 460), (190, 760), (20, 830), (-170, 770), (-220, 470)]), '#c4ccdc', [(ell(-160, 560, 80, 260), '#343c6c', .75, 40), (ell(90, 440, 60, 120), '#ffffff', .9, 26)], 7); tline(c, [(20, 262), (34, 540), (22, 826)], 7, '#4a5480'); [shape(c, ell(x, y, 10, 10), '#e0b048', [], 4) for x, y in ((-140, 350), (170, 340), (-140, 700), (160, 690))]
        [shape(c, fur([(-250, 860 + i * 110), (0, 890 + i * 110), (250, 860 + i * 110), (256, 960 + i * 110), (0, 1000 + i * 110), (-256, 960 + i * 110)]), '#aab4c8', [(ell(-200, 940 + i * 110, 90, 40), '#343c6c', .7, 20)], 6) for i in range(5)]
        for s_, x in ((-1, -210), (1, 214)): shape(c, ell(x, 290, 92, 66), col_, [(ell(x - 40, 320, 60, 40), dk, .8, 20), (ell(x + 20, 262, 40, 14), '#ffffff', .5, 9)], 7)
    elif kind == 'doublet':
        lapels(c, lt(col_, .10), dk, 760, 1.0); fill(c, poly((-70, 220), (104, 220), (40, 740), (0, 740)), trim); soft(c, ell(-10, 480, 40, 220), tk, .6, 18); [shape(c, ell(20, y, 13, 13), '#f0c860', [], 4) for y in range(520, 740, 62)]; tline(c, [(18, 760), (24, 1100), (20, 1480)], 8, INKC); [shape(c, ell(66, y, 16, 16), '#f0b43c', [(ell(60, y + 6, 9, 8), '#7a3010', .8, 4)], 4) for y in range(800, 1400, 110)]
        [shape(c, fur([(-50 - i * 6, 250 + i * 62), (18, 236 + i * 62), (86 + i * 6, 250 + i * 62), (76, 330 + i * 62), (18, 350 + i * 62), (-40, 330 + i * 62)], [(0, 6.2, 9, 12, 0)], i + 2), W1, [(ell(-20, 330 + i * 62, 60, 16), WD, .7, 10)], 5) for i in (2, 1, 0)]
    elif kind == 'shirt':
        folds(c, dk, 3); tline(c, [(18, 300), (28, 700), (22, 1480)], 8, mix_(dk, '#100828', .3)); [shape(c, ell(38, y, 11, 11), '#f4ecdc', [], 4) for y in range(390, 1400, 128)]
        for x in (-140, 168): shape(c, tube([(x, 220), (x * .92, 700), (x * .96, 1480)], [40, 38, 40])[0], trim, [(ell(x - 14, 800, 12, 600), tk, .6, 8)], 5.5)
        shape(c, rect(-168, 640, 58, 54), '#e0b048', [], 5); shape(c, rect(134, 640, 58, 54), '#e0b048', [], 5)
    elif kind == 'vest':
        [shape(c, poly((16 + s_ * 176, 186), (16 + s_ * 100, 196), (16 + s_ * 8, 640), (16 + s_ * 8, 1480), (16 + s_ * 330, 1480), (16 + s_ * 210, 720), (16 + s_ * 196, 420)), col_, [(ell(16 + s_ * 170, 800, 90, 500), dk, .75, 46), (ell(16 + s_ * 70, 700, 24, 260), lt(col_, .45), .5, 22)], 6.5) for s_ in (-1, 1)]; [shape(c, ell(44, y, 15, 15), '#f0c860', [(ell(38, y + 5, 8, 7), '#7a3010', .8, 4)], 4) for y in range(700, 1400, 110)]
        shape(c, fur([(18, 292), (-56, 256), (-72, 318), (18, 312)]), trim, [(ell(-50, 306, 30, 14), tk, .8, 8)], 5); shape(c, fur([(18, 292), (92, 256), (108, 318), (18, 312)]), trim, [(ell(80, 306, 30, 14), tk, .8, 8)], 5); shape(c, ell(18, 298, 20, 22), trim, [], 5)
    elif kind == 'knit':
        for y in range(330, 1480, 36): tline(c, [(-300, y), (0, y + 12), (300, y)], 5, mix_(col_, dk, .28))
        for y0 in (470,): shape(c, fur([(-320, y0), (0, y0 + 26), (320, y0), (320, y0 + 84), (0, y0 + 110), (-320, y0 + 84)]), trim, [(ell(-220, y0 + 60, 120, 40), tk, .6, 20)], 5)
    c.restore(); stroke(c, p, INKC, 7)
    if kind == 'knit': collar(c, mix_(col_, dk, .15), dk, 1.2)
    elif kind == 'shirt': [shape(c, poly((18, 262), (18 + s_ * 110, 196), (18 + s_ * 150, 262), (18 + s_ * 70, 372)), lt(col_, .18), [(ell(18 + s_ * 90, 330, 60, 30), dk, .5, 16)], 6) for s_ in (-1, 1)]
    elif kind == 'gown': collar(c, col_, dk, .8)
    ruff(c, P)
PT.coat = coat
# ---- sleeves: a vest shows shirt sleeves, armor shows metal ones
_sp = PT.sprites
_arm = PT.arm
_mode = [None]
def arm(c, a, b, d, w0, w1, col_, CD, trim):
    if _mode[0] == 'vest': col_, CD, trim = '#fbf6f0', '#8a78b4', '#fbf6f0'
    elif _mode[0] == 'armor': col_, CD, trim = '#a8b2c8', '#343c6c', '#8a5a44'
    elif _mode[0] == 'lab': trim = col_
    return _arm(c, a, b, d, w0, w1, col_, CD, trim)
PT.arm = arm
def sprites(kind, kw, ex, pose, hold, light, flip): _mode[0] = kw.get('scarf'); return _sp(kind, kw, ex, pose, hold, light, flip)
PT.sprites = sprites
# ---- animals: boar tusks from the lower jaw, walrus tusks hanging down
def tusks(c, P, X):
    if P['tusk'] == 'walrus':
        for x, w, L in ((206, 21, 96), (156, 25, 116)): shape(c, lock(X(x), 92, X(x) - 12, 92 + L, w, .10), '#fff4dc', [(ell(X(x), 96, 18, 16), '#c890a0', .7, 7), (ell(X(x) - 10, 150, 5, 34), '#c8a0a0', .6, 5)], 5)
        for x, y, rx, ry in ((214, 74, 36, 30), (160, 80, 50, 36)): shape(c, ell(X(x), y, rx, ry), P['light'], [(ell(X(x) - 6, y + 30, rx, 14), P['ldk'], .8, 10), (ell(X(x) + 4, y - 16, rx * .5, 8), '#ffffff', .7, 6)], 5.5)
        [fill(c, ell(X(x), y, 4, 4), mix_(P['ldk'], P['dk'], .5)) for x, y in ((146, 76), (166, 70), (160, 90), (180, 86), (216, 70), (224, 84))]
    else:
        for x, y, w, L in ((112, 106, 17, 52),): shape(c, lock(X(x), y, X(x) - 16, y - L, w, .22), '#fff4dc', [(ell(X(x), y, 14, 12), '#c890a0', .7, 6)], 4.5)
P2.SP['walrus']['tusk'] = 'walrus'
P2.tusks = tusks
BEHIND = {'popsicles', 'popcorn', 'fire', 'rocks', 'grapesfall', 'pages', 'slap', 'papers', 'carrots', 'potatoes', 'shards', 'candies', 'loaves', 'bats', 'fog', 'smog', 'gas', 'fairies'}
