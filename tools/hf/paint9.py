"""Story props, part six (added to paint8.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint8 as P8
from paint import *
from paint2 import sprite, BGS
from paint3 import rect, poly, place, SPR, soft_wave
def _mermaid(c):
    c.translate(300, 170); shape(c, fur([(-40, -50), (60, -60), (200, -10), (250, 30), (180, 50), (40, 66), (-50, 50)]), '#7a8a6c', [(ell(80, 60, 130, 34), '#1c2c3c', .7, 20)], 7); [shape(c, lock(244, 24, 290, q, 34, 0), '#7a8a6c', [], 5) for q in (-30, 80)]; [tline(c, [(x, -34), (x + 14, 0), (x, 36)], 4, '#3a4a3c') for x in range(20, 200, 30)]
    shape(c, ell(-60, 0, 64, 52), '#8a6a54', [(ell(-80, 26, 44, 26), '#34182c', .7, 14)], 7); [tline(c, [(-70, 20 * s), (-40, 70 * s), (0, 80 * s)], 16, '#8a6a54') for s in (1, -1)]; shape(c, ell(-150, -6, 54, 50), '#9a7a5c', [(ell(-168, 14, 34, 28), '#34182c', .7, 12)], 7); [shape(c, ell(-166 + q, -16, 10, 11), '#fff4d0', [], 4) for q in (0, 34)]; [fill(c, ell(-166 + q, -14, 4, 5), INKC) for q in (0, 34)]; tline(c, [(-176, 18), (-150, 26), (-124, 16)], 6, INKC)
def _potato(c): c.translate(150, 130); shape(c, fur([(-120, 10), (-90, -70), (0, -96), (90, -60), (122, 20), (80, 84), (-20, 92), (-96, 70)]), '#c89a5c', [(ell(-40, 80, 100, 44), '#5a2c34', .65, 26), (ell(30, -56, 50, 26), '#ffe8b0', .7, 14)], 7); [tline(c, [(x, y), (x + 9, y + 5), (x + 20, y)], 5, '#7a4a38') for x, y in ((-60, -20), (20, 10), (50, -40), (-20, 46), (-80, 34))]
def _skull(c):
    c.translate(170, 190); shape(c, fur([(-120, -20), (-100, -120), (0, -160), (100, -120), (120, -20), (80, 50), (70, 120), (-70, 120), (-80, 50)]), '#f4ecdc', [(ell(-90, 20, 50, 110), '#8a6a8a', .6, 26), (ell(40, -110, 50, 26), '#ffffff', .8, 12)], 8); [shape(c, ell(s * 48, -10, 32, 36), '#3a2440', [], 5) for s in (-1, 1)]; shape(c, poly((0, 30), (-16, 60), (16, 60)), '#3a2440', [], 4); [tline(c, [(x, 80), (x + 1, 98), (x, 118)], 5, '#8a6a7a') for x in (-44, -22, 0, 22, 44)]
def _starling(c):
    c.translate(170, 170); shape(c, fur([(-130, 60), (-60, -10), (10, -60), (60, -50), (80, 10), (30, 70), (-50, 70)]), '#3c4468', [(ell(-20, 60, 90, 28), '#100c2c', .8, 16), (ell(20, -20, 40, 34), '#5ac0a0', .5, 16)], 7); r = random.Random(4); [fill(c, ell(x, y, 4, 5), '#fff4d8') for x, y in [(r.uniform(-50, 60), r.uniform(-30, 50)) for _ in range(26)]]; shape(c, ell(66, -66, 36, 34), '#4a5278', [(ell(56, -52, 24, 16), '#7a4ac0', .6, 10)], 7); shape(c, poly((96, -72), (142, -58), (96, -52)), '#f0b43c', [], 5); fill(c, ell(74, -72, 7, 8), '#ffffff'); fill(c, ell(75, -71, 4, 5), INKC); [tline(c, [(x, 70), (x + 2, 96), (x + 14, 110)], 8, '#d8785a') for x in (-6, 26)]
def _stone(c):
    c.translate(230, 300); shape(c, poly((-170, -170), (-60, -250), (90, -230), (170, -140), (180, 230), (60, 250), (-180, 240)), '#5a5a72', [(ell(-140, 80, 80, 220), '#14102c', .7, 40), (ell(60, -170, 80, 40), '#c0c4e0', .5, 24)], 9); r = random.Random(3)
    for j in range(15):
        y = -170 + j * 27; x0 = -140 + max(0, 50 - j * 25) + (0 if j else 60); k = 0 if j < 5 else 1 if j < 10 else 2; x = x0
        while x < 140: w = (15, 9, 11)[k]; (tline(c, [(x, y), (x + w * .5, y + r.uniform(-9, 9)), (x + w, y + r.uniform(-4, 6))], 4 if k else 5, '#d8d4e8') if r.random() < .85 else shape(c, ell(x + 5, y, 6, 5), '#d8d4e8', [], 0)); x += w + (7, 5, 8)[k]
def _moose(c):
    c.translate(400, 470); F = '#8a5a40'; [shape(c, tube([(x, 60), (x + 4, 210), (x, 350)], [54, 36, 30])[0], F, [(ell(x - 14, 200, 10, 140), '#34142c', .8, 9)], 7) for x in (-190, -110, 90, 170)]; shape(c, fur([(-250, -60), (-120, -130), (60, -160), (200, -120), (240, 20), (180, 100), (-160, 110), (-250, 50)]), F, [(ell(0, 110, 240, 60), '#34142c', .75, 34), (ell(0, -130, 180, 26), '#e0a880', .6, 16)], 9); shape(c, fur([(160, -100), (230, -220), (300, -230), (380, -160), (370, -110), (290, -120), (240, 0)]), F, [(ell(280, -130, 70, 26), '#34142c', .6, 16)], 8); shape(c, fur([(236, -60), (260, -50), (256, 40), (240, 0)]), '#6a4030', [], 6)
    [shape(c, fur([(260, -220), (260 + s * 40, -290), (260 + s * 150, -330), (260 + s * 190, -400), (260 + s * 130, -380), (260 + s * 110, -430), (260 + s * 70, -380), (260 + s * 20, -400), (260 + s * 10, -300)]), '#e0c088', [(ell(260 + s * 80, -320, 60, 26), '#7a4a48', .6, 14)], 7) for s in (-1, .62)]; fill(c, ell(296, -190, 8, 9), INKC); [tline(c, [(x, y), (x + 14, y + 24), (x + 8, y + 40)], 5, '#d8a888') for x, y in ((-160, -60), (-60, -20), (40, -80), (130, 10), (-100, 40))]
def _mansion(c):
    c.translate(430, 420); r = random.Random(5)
    for x, y, w, h, k in ((-390, -60, 240, 400, '#e8d0a0'), (150, -100, 250, 440, '#f0d8a8'), (-190, -200, 370, 540, '#f4dcb0')):
        shape(c, rect(x, y, w, h), k, [(ell(x + 10, y + h / 2, 50, h * .5), '#8a5a88', .65, 30)], 8); shape(c, poly((x - 24, y), (x + w / 2, y - 130), (x + w + 24, y)), '#b04c4c', [(ell(x + 30, y - 10, w * .4, 40), '#4a1440', .7, 20)], 8)
        for yy in range(int(y + 40), int(y + h - 70), 104):
            for xx in range(int(x + 26), int(x + w - 50), 78): shape(c, rect(xx, yy, 44, 66), r.choice(('#ffe49a', '#5a78a8', '#ffe49a')), [], 5)
    shape(c, rect(-60, -330, 110, 150), '#f4dcb0', [], 7); shape(c, poly((-80, -326), (-5, -420), (70, -326)), '#b04c4c', [], 7); shape(c, rect(250, 60, 56, 90), '#7a4a3c', [], 6); [shape(c, rect(-150 + i * 30, 330 - i * 26, 34, 26 * (i + 1)), '#c8a888', [], 4) for i in range(5)]
def _gunboat(c, k='#8a98a8', f='#3a5ab8'):
    c.translate(400, 240); shape(c, fur([(-370, -30), (-330, 40), (-280, 80), (290, 80), (370, -50), (200, -20), (-200, -20)]), k, [(ell(0, 80, 340, 40), '#1c2450', .8, 26)], 9); shape(c, rect(-150, -120, 220, 100), '#f0f2fa', [(ell(-130, -60, 34, 60), '#6a70a0', .7, 16)], 7); [shape(c, rect(x, -100, 34, 34), '#5a78a8', [], 4) for x in (-126, -76, -26, 24)]; shape(c, rect(-60, -200, 60, 84), f, [], 6); tline(c, [(110, -20), (112, -130), (110, -220)], 11, INKC); shape(c, rect(116, -218, 70, 46), f, [], 5); shape(c, rect(190, -60, 60, 34), '#6a7890', [], 6); shape(c, rect(240, -54, 90, 12), '#6a7890', [], 5)
SPR.update(mermaid=(620, 340, _mermaid), potato=(300, 260, _potato), skull=(340, 360, _skull), starling=(340, 320, _starling), rstone=(460, 600, _stone), moose=(840, 880, _moose), mansion=(860, 820, _mansion), gun1=(800, 360, lambda c: _gunboat(c)), gun2=(800, 360, lambda c: _gunboat(c, '#a8a4b0', '#d84a50')))
_pa = PT.particles
def particles(ctx, kind, t):
    r = random.Random(15)
    if kind == 'mermaid': place(ctx, 'mermaid', 540, 820, 1.45, math.sin(t) * .03)
    elif kind == 'potatoes': [place(ctx, 'potato', r.uniform(60, W - 60), (r.uniform(-300, H) + t * r.uniform(260, 460)) % (H + 500) - 250, r.uniform(.4, .85), t * r.uniform(-2, 2) + i) for i in range(18)]
    elif kind == 'potatopile': [place(ctx, 'potato', 150 + (i % 7) * 130 + (i // 7) * 40, 1240 - (i // 7) * 84, .75, i * 1.7) for i in range(20)]
    elif kind == 'skull': place(ctx, 'skull', 540, 820, 1.5, math.sin(t) * .04)
    elif kind == 'skulls': [place(ctx, 'skull', x, 880, 1.2, math.sin(t + x) * .05) for x in (330, 750)]
    elif kind == 'starling': place(ctx, 'starling', 540, 780 - abs(math.sin(t * 3)) * 26, 1.7)
    elif kind == 'rstone': place(ctx, 'rstone', 540, 780, 1.4)
    elif kind == 'moose': place(ctx, 'moose', 540, 860, 1.05)
    elif kind == 'mansion': place(ctx, 'mansion', 540, 840, 1.15)
    elif kind in ('gunboats', 'ram'):
        u = min(1, t / 1.5) if kind == 'ram' else .35 + .05 * math.sin(t); place(ctx, 'gun1', 100 + 190 * u, 1010 + math.sin(t * 2) * 8, .85, .04 * math.sin(t * 1.7)); ctx.save(); ctx.translate(980 - 190 * u, 1070 + math.sin(t * 2 + 1) * 8); ctx.scale(-1, 1); place(ctx, 'gun2', 0, 0, .85, .04 * math.sin(t * 1.5)); ctx.restore(); soft_wave(ctx, 1100, t, 300, 700); soft_wave(ctx, 1160, t, 800, 700)
        if kind == 'ram' and t > 1.4: [tline(ctx, [(540 + math.cos(a) * 60, 1000 + math.sin(a) * 60), (540 + math.cos(a) * 110, 1000 + math.sin(a) * 110), (540 + math.cos(a) * 170, 1000 + math.sin(a) * 170)], 18, '#fff0a0') for a in [i * .7 for i in range(9)]]
    else: _pa(ctx, kind, t)
PT.particles = particles
