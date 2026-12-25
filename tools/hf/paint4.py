"""Story props: bats, pizzas, barrels, cars, balloon tanks, planes, pigeons (added to paint3.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint3 as P3
from paint import *
from paint2 import sprite, BGS
from paint3 import rect, poly, place, SPR
def _bat(c):
    c.translate(130, 90); [shape(c, fur([(s * 10, -10), (s * 60, -60), (s * 118, -30), (s * 96, 4), (s * 80, -6), (s * 60, 22), (s * 40, 4), (s * 16, 26)]), '#5a4470', [(ell(s * 70, 10, 50, 24), '#1a0e30', .8, 12)], 5) for s in (-1, 1)]
    [shape(c, poly((s * 6, -30), (s * 22, -62), (s * 26, -24)), '#6a5480', [], 4) for s in (-1, 1)]; shape(c, ell(0, 0, 30, 36), '#7a6290', [(ell(-12, 14, 18, 20), '#2a1a44', .7, 9)], 5); [(fill(c, ell(s * 11, -8, 8, 9), '#ffffff'), fill(c, ell(s * 11, -7, 4, 5), INKC)) for s in (-1, 1)]; fill(c, poly((-6, 10), (6, 10), (0, 20)), '#ffffff')
def _pizza(c):
    c.translate(110, 110); shape(c, ell(0, 0, 98, 98), '#e0a050', [(ell(-40, 50, 70, 50), '#7a3420', .7, 20)], 6); shape(c, ell(0, 0, 78, 78), '#ffd864', [(ell(-30, 36, 50, 40), '#e07a3c', .6, 18)], 3); r = random.Random(3); [shape(c, ell(math.cos(i) * 48 * (i % 2 + .3) , math.sin(i * 1.1) * 50, 15, 11, i), '#f4e8d4', [(ell(math.cos(i) * 48 * (i % 2 + .3), math.sin(i * 1.1) * 50 + 5, 8, 4), '#8a5a4a', .7, 3)], 3) for i in range(8)]
def _barrel(c):
    c.translate(110, 140); shape(c, fur([(-74, -110), (74, -110), (92, 0), (74, 116), (-74, 116), (-92, 0)]), '#d8dce8', [(ell(-64, 0, 34, 120), '#5a5a90', .75, 22), (ell(40, -20, 14, 100), '#ffffff', .8, 9)], 7); [tline(c, [(-88, y), (0, y + 12), (88, y)], 9, '#6a6a98') for y in (-60, 60)]; shape(c, ell(0, -110, 74, 17), '#f0f4ff', [], 6)
def _car(c):
    c.translate(300, 170); shape(c, fur([(-270, 60), (-264, -10), (-150, -30), (-90, -120), (90, -120), (160, -30), (264, -10), (270, 60)]), '#d84a50', [(ell(0, 60, 280, 40), '#4a0a34', .8, 24), (ell(-20, -100, 120, 14), '#ffc0b0', .7, 9)], 8)
    for p in (poly((-126, -34), (-78, -100), (-6, -100), (-6, -34)), poly((14, -34), (14, -100), (78, -100), (128, -34))): shape(c, p, '#a8d8f0', [], 6)
    for x in (-160, 160): shape(c, ell(x, 66, 54, 54), '#3a2c4c', [], 7); shape(c, ell(x, 66, 26, 26), '#e8ecf8', [], 5)
    shape(c, ell(258, 10, 14, 18), '#fff0a0', [], 5)
def _tank(c):
    c.translate(400, 230); shape(c, fur([(-330, 40), (-300, -40), (300, -40), (340, 40), (300, 130), (-300, 130)]), '#4a5a4c', [(ell(0, 130, 320, 50), '#141a2c', .85, 30)], 9); [shape(c, ell(x, 60, 46, 46), '#7a8a64', [(ell(x - 14, 76, 26, 20), '#22303c', .7, 10)], 6) for x in range(-240, 260, 96)]
    shape(c, fur([(-290, -40), (-250, -96), (260, -96), (310, -40)]), '#8a9a6c', [(ell(-100, -46, 220, 20), '#2c3c44', .6, 14), (ell(60, -86, 160, 9), '#e4f0b0', .6, 7)], 8); shape(c, fur([(-130, -96), (-110, -180), (90, -186), (130, -96)]), '#94a474', [(ell(-80, -110, 80, 34), '#2c3c44', .65, 18), (ell(20, -170, 60, 9), '#ecf4c0', .7, 7)], 8); shape(c, rect(110, -156, 260, 28), '#94a474', [], 7); shape(c, ell(0, -140, 26, 26), '#ffffff', [], 5)
    tline(c, [(-330, 90), (-380, 120), (-396, 180)], 12, '#2a2440'); shape(c, ell(-344, 84, 16, 16), '#ffb040', [], 5)
def _plane(c):
    c.translate(360, 170); shape(c, fur([(-320, -10), (-300, -50), (200, -56), (300, -10), (200, 40), (-240, 30)]), '#8494ac', [(ell(0, 40, 300, 34), '#24285c', .8, 24), (ell(0, -50, 220, 10), '#e4f0ff', .7, 8)], 8); shape(c, poly((-320, -20), (-350, -140), (-290, -140), (-230, -40)), '#d84a50', [], 7); shape(c, poly((-60, -6), (-140, 130), (-50, 130), (90, -6)), '#6a7a98', [(ell(-60, 110, 60, 30), '#1c2050', .7, 14)], 7); shape(c, ell(214, -26, 44, 20), '#a8e0f8', [], 6); [shape(c, ell(x, -16, 12, 12), '#c8ecff', [], 5) for x in (-160, -110, -60, -10, 40, 90)]
def _pigeon(c):
    c.translate(130, 130); shape(c, fur([(-110, 20), (-60, -10), (0, -40), (40, -30), (70, 20), (30, 60), (-30, 56), (-70, 40)]), '#94a0bc', [(ell(-10, 54, 80, 24), '#34386c', .75, 14)], 6); shape(c, ell(62, -52, 32, 30), '#6a7aa0', [(ell(52, -36, 22, 14), '#3a8a78', .8, 8)], 6); shape(c, poly((90, -56), (120, -46), (90, -40)), '#f0b43c', [], 5); fill(c, ell(68, -58, 9, 9), '#ff8a4a'); fill(c, ell(68, -58, 5, 5), INKC); shape(c, fur([(-60, 10), (-10, -20), (30, 6), (-10, 34)]), '#5a688c', [], 5); [tline(c, [(x, 56), (x + 2, 76), (x + 10, 90)], 7, '#e8788a') for x in (-10, 20)]
def _house(c):
    c.translate(330, 420); shape(c, rect(-250, -330, 500, 560), '#c8785c', [(ell(-240, -40, 60, 300), '#4a1c44', .75, 34)], 9); shape(c, rect(-276, -372, 552, 56), '#f0d8b8', [], 8)
    for j in range(3):
        for i in range(4): shape(c, rect(-214 + i * 114, -280 + j * 128, 66, 92), '#ffe49a' if (i + j) % 3 else '#5a6a98', [], 6)
    shape(c, rect(-60, 100, 120, 130), '#5a3448', [], 7); shape(c, rect(-280, 230, 560, 34), '#8a5a44', [], 7); [(shape(c, rect(x - 13, 264, 26, 96), '#a8b0c4', [], 6), [tline(c, [(x - 13, y), (x, y - 4), (x + 13, y - 8)], 5, '#3a3458') for y in range(286, 356, 18)]) for x in range(-230, 260, 92)]
def _bomb(c):
    c.translate(150, 330); shape(c, fur([(-74, 160), (-84, -40), (-50, -160), (0, -210), (50, -160), (84, -40), (74, 160)]), '#7a8a98', [(ell(-70, 10, 40, 180), '#20284c', .8, 24), (ell(36, -40, 14, 130), '#e4f0ff', .7, 9)], 8); [shape(c, poly((s * 60, 130), (s * 130, 250), (s * 40, 250), (s * 20, 160)), '#d84a50', [], 7) for s in (-1, 1)]; [shape(c, ell(x, -110 + abs(x) * .3, 20, 20), '#a8e0f8', [], 6) for x in (-34, 0, 34)]
SPR.update(bat=(260, 180, _bat), pizza=(220, 220, _pizza), barrel=(220, 280, _barrel), car=(600, 320, _car), tank=(800, 440, _tank), plane=(720, 340, _plane), pigeon=(260, 260, _pigeon), house=(660, 820, _house), bomb=(300, 660, _bomb))
_p5 = PT.particles
def particles(ctx, kind, t):
    r = random.Random(11)
    if kind == 'bats':
        for i in range(22): v = r.uniform(120, 320); s = r.uniform(.4, 1.1); x = (r.uniform(0, W) + t * v * (1 if i % 2 else -1)) % (W + 300) - 150; y = r.uniform(140, 1100) + math.sin(t * 3 + i) * 50; ctx.save(); ctx.translate(x, y); ctx.scale(1, .55 + .45 * abs(math.sin(t * 11 + i))); place(ctx, 'bat', 0, 0, s, math.sin(t * 4 + i) * .2); ctx.restore()
    elif kind == 'pizzas':
        for i in range(26): place(ctx, 'pizza', r.uniform(60, W - 60), (r.uniform(-300, H) + t * r.uniform(420, 760)) % (H + 400) - 200, r.uniform(.6, 1.25), t * r.uniform(-3, 3) + i)
    elif kind == 'pizzapile':
        for i in range(44): row_ = i // 9; place(ctx, 'pizza', 100 + (i % 9) * 112 + (row_ % 2) * 40, 1380 - row_ * 62, .95, i * 1.3)
    elif kind == 'barrels':
        for j, n in ((0, 6), (1, 5), (2, 4)):
            for i in range(n): place(ctx, 'barrel', 540 + (i - (n - 1) / 2) * 190, 1130 - j * 205, .9)
    elif kind == 'cars':
        for i, (y, s, v) in enumerate(((1190, .5, 260), (1290, .75, -330), (1450, 1.1, 300))):
            x = (i * 500 + t * v) % 1900 - 400; ctx.save(); ctx.translate(x, y); ctx.scale(1 if v > 0 else -1, 1); place(ctx, 'car', 0, math.sin(t * 20 + i) * 2, s); ctx.restore()
    elif kind == 'tank': place(ctx, 'tank', 540, 1030, 1.2 * (1 + .015 * math.sin(t * 3)))
    elif kind == 'tanklift':
        y = 1000 - 330 * min(1, max(0, t - .4) / 1.6) + math.sin(t * 5) * 6; place(ctx, 'tank', 540, y, 1.05, math.sin(t * 2) * .05)
    elif kind == 'tanks': [place(ctx, 'tank', x, y, s) for x, y, s in ((820, 1080, .36), (420, 1100, .4), (160, 1160, .5), (740, 1200, .62), (300, 1340, .85))]
    elif kind == 'plane': place(ctx, 'plane', (t * 210) % 1700 - 300, 560 + math.sin(t * 1.6) * 20, .95, -.04)
    elif kind == 'pigeons':
        for i in range(5): place(ctx, 'pigeon', 150 + i * 195, 1010 - 26 * abs(math.sin(t * 5 + i)), .95)
    elif kind == 'house': place(ctx, 'house', 540, 900 - 90 * min(1, t / 3.5), 1.25)
    elif kind == 'bomb': place(ctx, 'bomb', 540 + math.sin(t * 2) * 14, 760, 1.35, .06 * math.sin(t * 2))
    elif kind == 'bombs': [place(ctx, 'bomb', x, (y + t * 340) % 2100 - 200, .5, math.pi) for x, y in ((240, 200), (560, 700), (860, 1300))]
    else: _p5(ctx, kind, t)
PT.particles = particles
def bg_cavern(ctx):
    grad(ctx, (0, '#1c1434'), (.6, '#3a3458'), (1, '#1a1030')); shape(ctx, fur([(140, 1250), (110, 640), (280, 330), (560, 240), (830, 350), (970, 660), (940, 1250)]), '#7a7098', [(ell(200, 900, 160, 420), '#2a2048', .85, 80), (ell(860, 900, 140, 420), '#2a2048', .75, 80)], 0); glow(ctx, 540, 760, 460, '#ffd8a0', .4)
    for i in range(9): x = i * 136; h = 160 + (i * 77) % 240; shape(ctx, poly((x - 66, -10), (x + 66, -10), (x + 6, h)), '#3a3058', [(ell(x - 20, 40, 30, h * .6), '#120c28', .7, 16)], 5)
    for i, (x, h) in enumerate(((60, 340), (230, 190), (850, 220), (1010, 380))): shape(ctx, poly((x - 80, 1260), (x + 80, 1260), (x + 6, 1260 - h)), '#5a5080', [(ell(x - 34, 1220, 34, h * .7), '#1a1238', .75, 20)], 6)
    grad_floor(ctx, '#5a5078', '#161028', 1240)
BGS.update(cavern=(bg_cavern, 'fire'))
