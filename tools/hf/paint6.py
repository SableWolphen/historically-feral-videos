"""Story places and props, part three (added to paint5.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint3 as P3, paint4 as P4, paint5 as P5
from paint import *
from paint2 import sprite, BGS
from paint3 import rect, poly, place, SPR, bush, soft_wave, clouds, field, tree
def bg_aurora(ctx):
    grad(ctx, (0, '#0a0c34'), (.6, '#1c3a68'), (1, '#24386a')); r = random.Random(5); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 900), 2.6, 2.6), '#fff8e0', r.uniform(.3, 1)) for _ in range(140)]
    for i, (c, x0) in enumerate((('#5affb0', 0), ('#ff6aa8', 120), ('#6ad8ff', -80), ('#5affb0', 220))):
        for x in range(-60, W + 60, 46): y = 260 + i * 70 + math.sin((x + x0) * .008 + i) * 130; soft(ctx, ell(x, y, 26, 210 - i * 18), c, .30, 22)
    [pine(ctx, x, 1160 + (i % 2) * 40, 520 - (i % 3) * 90, '#1c3a58', '#0c1438', None, i + 1) for i, x in enumerate((30, 170, 320, 780, 920, 1050))]; field(ctx, 1140, '#2c4a68', '#0c1438', '#6ab0a8')
def bg_niagara(ctx):
    grad(ctx, (0, '#4aa4ee'), (.4, '#d0ecfa'), (1, '#2a7aa8')); glow(ctx, 820, 240, 420, '#fff6c8', .9); clouds(ctx, 3, 100, 340)
    shape(ctx, fur([(-60, 640), (200, 600), (540, 640), (880, 600), (1160, 640), (1160, 1300), (-60, 1300)]), '#5a9ac8', [(ell(540, 1250, 700, 120), '#dff4ff', .8, 60)], 0); r = random.Random(3)
    for i in range(70): x = r.uniform(-20, W + 20); soft(ctx, rect(x, 640 + r.uniform(0, 60), r.uniform(6, 26), r.uniform(320, 600)), r.choice(('#ffffff', '#c8ecff', '#3a80b4')), .7, 5)
    shape(ctx, fur([(-60, 560), (120, 560), (170, 700), (130, 1000), (160, 1320), (-60, 1320)]), '#6a8a6c', [(ell(110, 960, 60, 360), '#24304c', .8, 36)], 6); shape(ctx, fur([(960, 560), (1160, 560), (1160, 1320), (940, 1320), (960, 1000), (920, 720)]), '#6a8a6c', [(ell(960, 960, 40, 360), '#24304c', .8, 30)], 6)
    ctx.rectangle(0, 1260, W, 800); g = cairo.LinearGradient(0, 1260, 0, H); g.add_color_stop_rgb(0, *C('#8ad0ec')); g.add_color_stop_rgb(1, *C('#1f5c94')); ctx.set_source(g); ctx.fill(); [soft(ctx, ell(r.uniform(0, W), 1230 + r.uniform(-40, 70), r.uniform(60, 150), r.uniform(30, 70)), '#ffffff', .8, 24) for _ in range(20)]
    [soft(ctx, ell(r.uniform(0, W), y := 1330 + r.random() * 560, 50 + (y - 1330) * .14, 6), '#e8faff', .6, 4) for _ in range(50)]
def bg_alps(ctx):
    grad(ctx, (0, '#3a8ee0'), (.6, '#cdeafa')); clouds(ctx, 5, 100, 400)
    for x, y, h, w in ((180, 1120, 640, 420), (900, 1120, 720, 460), (540, 1130, 860, 520)): shape(ctx, poly((x - w, y), (x - w * .4, y - h * .55), (x, y - h), (x + w * .36, y - h * .6), (x + w, y)), '#7a8ab8', [(ell(x - w * .5, y - h * .2, w * .5, h * .5), '#343a78', .75, 60)], 5); shape(ctx, poly((x - w * .32, y - h * .64), (x, y - h), (x + w * .3, y - h * .66), (x + w * .14, y - h * .6), (x + 10, y - h * .72), (x - w * .14, y - h * .56)), '#ffffff', [(ell(x - w * .2, y - h * .66, w * .16, h * .12), '#a8b8ec', .7, 20)], 4)
    shape(ctx, fur([(-60, 1130), (260, 1090), (560, 1140), (860, 1090), (1160, 1130), (1160, 2000), (-60, 2000)]), '#f4f8ff', [(ell(540, 1700, 800, 260), '#8a9ad8', .6, 110)], 0)
def bg_tomb(ctx):
    grad(ctx, (0, '#6a4428'), (.6, '#c08a4c'), (1, '#3a2030')); [ctx.rectangle(0, y, W, 5) for y in range(90, 1240, 140)]; ctx.set_source_rgba(.25, .1, .1, .35); ctx.fill(); r = random.Random(4)
    for j in range(5):   # invented picture-writing, not real text
        for i in range(8):
            x, y = 90 + i * 130, 170 + j * 140; k = (i * 3 + j * 5) % 6; c = ('#a8303c', '#2f6a8a', '#3a7a4c')[(i + j) % 3]
            if k == 0: shape(ctx, ell(x, y, 26, 15), '#fff0c8', [], 4); fill(ctx, ell(x, y, 9, 9), INKC)
            elif k == 1: [tline(ctx, [(x - 28, y + q), (x - 8, y + q - 12), (x + 8, y + q + 4), (x + 28, y + q - 8)], 6, c) for q in (-10, 8)]
            elif k == 2: shape(ctx, poly((x - 22, y + 24), (x, y - 30), (x + 22, y + 24)), c, [], 4)
            elif k == 3: shape(ctx, ell(x, y - 6, 20, 20), '#f0b43c', [], 4); tline(ctx, [(x - 24, y + 24), (x, y + 26), (x + 24, y + 24)], 6, c)
            elif k == 4: shape(ctx, lock(x - 10, y + 26, x + 12, y - 34, 26, .3), c, [], 4)
            else: tline(ctx, [(x, y - 28), (x + 1, y), (x, y + 28)], 8, c); tline(ctx, [(x - 18, y - 6), (x, y - 8), (x + 18, y - 6)], 8, c)
    for s, x in ((1, 90), (-1, 990)): shape(ctx, rect(x - 60, 880, 120, 370), '#f0b43c', [(ell(x - 50, 1080, 30, 180), '#7a3010', .8, 20), (ell(x + 30, 1000, 12, 120), '#fff4b0', .8, 8)], 6); [shape(ctx, rect(x - 60, y, 120, 26), '#2f5a9a', [], 4) for y in (950, 1060, 1170)]
    grad_floor(ctx, '#a87848', '#34182c', 1250); glow(ctx, 540, 760, 620, '#ffd080', .5)
BGS.update(aurora=(bg_aurora, 'night'), niagara=(bg_niagara, 'day'), alps=(bg_alps, 'day'), tomb=(bg_tomb, 'fire'))
def _soldier(c):
    c.translate(150, 330); K = '#c0906c'; DK = '#5a3048'
    shape(c, fur([(-76, -110), (76, -110), (96, 40), (84, 200), (-84, 200), (-96, 40)]), K, [(ell(-80, 60, 40, 190), DK, .75, 24), (ell(30, 0, 14, 130), '#f0d0b0', .6, 9)], 7); [tline(c, [(-80, y), (0, y + 8), (80, y)], 5, '#7a5048') for y in range(-70, 190, 44)]; [tline(c, [(x, -100), (x, 40), (x, 190)], 4, '#7a5048') for x in (-40, 0, 40)]
    [shape(c, poly((s * 20, -220), (s * 56, -290), (s * 62, -200)), K, [], 6) for s in (-1, 1)]; shape(c, ell(0, -180, 66, 70), K, [(ell(-30, -150, 34, 50), DK, .6, 16)], 7); shape(c, ell(0, -262, 26, 24), K, [], 6); shape(c, ell(0, -154, 26, 20), '#d8ac88', [], 4); [tline(c, [(s * 14, -190), (s * 24, -194), (s * 34, -190)], 6, DK) for s in (-1, 1)]; tline(c, [(-12, -140), (0, -136), (12, -140)], 5, DK)
def _halfhouse(c):
    c.translate(400, 420); shape(c, rect(-320, -160, 640, 440), '#f0dcc0', [(ell(-300, 80, 60, 240), '#8a6a98', .6, 34)], 9); shape(c, poly((-370, -150), (0, -390), (370, -150)), '#a84c50', [(ell(-180, -170, 200, 60), '#4a1440', .7, 34)], 9); shape(c, rect(-64, 60, 128, 220), '#7a4a3c', [], 7); [shape(c, rect(x, -60, 120, 120), '#a8d8f0', [], 7) for x in (-250, 130)]
    for i, k in enumerate(('#2a2438', '#f8d040', '#d83a44')): shape(c, rect(-140 + i * 22, 90, 22, 50), k, [], 3)
    for i, k in enumerate(('#d83a44', '#ffffff', '#3a5ab0')): shape(c, rect(80, 90 + i * 17, 66, 17), k, [], 3)
    [shape(c, rect(-6, y, 12, 26), '#ffffff', [], 3) for y in range(-370, 400, 44)]
def _flat(c):
    c.translate(300, 60); shape(c, tube([(-280, 0), (0, 8), (270, 0)], [54, 44, 20])[0], '#7a5a58', [(ell(0, 22, 280, 12), '#2a1838', .7, 8)], 5); shape(c, ell(-280, 0, 14, 27), '#e0b888', [], 5); [tline(c, [(x, 0), (x + 30, -26), (x + 50, -50)], 9, '#5a4048') for x in (40, 110, 180)]
def _wbarrel(c):
    c.translate(110, 140); shape(c, fur([(-74, -110), (74, -110), (92, 0), (74, 116), (-74, 116), (-92, 0)]), '#b07a48', [(ell(-64, 0, 34, 120), '#4a1c34', .75, 22), (ell(40, -20, 14, 100), '#ffd8a0', .8, 9)], 7); [tline(c, [(x, -106), (x * 1.25, 0), (x, 110)], 4, '#6a4030') for x in (-46, -16, 16, 46)]; [tline(c, [(-88, y), (0, y + 12), (88, y)], 13, '#5a5a78') for y in (-60, 60)]; shape(c, ell(0, -110, 74, 17), '#c89460', [], 6)
SPR.update(wbarrel=(220, 280, _wbarrel), soldier=(300, 580, _soldier), halfhouse=(800, 860, _halfhouse), flat=(620, 130, _flat))
_p7 = PT.particles
def particles(ctx, kind, t):
    if kind in ('rope', 'ropewalk', 'ropecarry'):
        tline(ctx, [(-20, 900), (540, 960), (1100, 900)], 16, INKC); tline(ctx, [(-20, 900), (540, 960), (1100, 900)], 8, '#e8d0a0')
        if kind != 'rope':
            x = 360 + t * 26; y = 955; ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2.2) * .05); 
            if kind == 'ropecarry': ctx.save(); ctx.translate(-70, -330); ctx.scale(.3, .3); ctx.rectangle(-500, -900, 1000, 1500); ctx.clip(); PT.character(ctx, 'badger', dict(coat='#8a6a54', coatdk='#36203c', trim='#e0a840', scarf='suit'), 'shock', 'down', None, t, 'day', 1, 4); ctx.restore()
            ctx.save(); ctx.translate(0, -200); ctx.scale(.36, .36); ctx.rectangle(-600, -900, 1200, 1200); ctx.clip(); PT.character(ctx, 'squirrel', dict(coat='#d8688c', coatdk='#54184c', trim='#fff0e8', scarf='sweater'), 'smug', 'shrug', None, t, 'day', 1, 1); ctx.restore()
            for s in (-1, 1): shape(ctx, tube([(s * 40, -100), (s * 34, -50), (s * 20, 0)], [56, 46, 40])[0], '#3f62b0', [], 6)
            shape(ctx, tube([(-420, -150), (0, -170), (420, -150)], [13, 13, 13])[0], '#c89060', [], 5); ctx.restore()
    elif kind == 'barrelfall': u = min(1, t / 2.4); y = 560 + u * u * 800; place(ctx, 'wbarrel', 540 + math.sin(t * 5) * 16, y, 1.0, t * 1.6 if u < 1 else .3 + math.sin(t * 2) * .1); [soft(ctx, ell(540 + math.cos(a) * 160 * min(1, (t - 2.3) * 2), 1330 - abs(math.sin(a * 2)) * 120, 60, 60), '#ffffff', .8, 18) for a in range(7)] if t > 2.3 else None
    elif kind == 'barrelfloat': place(ctx, 'wbarrel', 540 + t * 10, 1120 + math.sin(t * 2) * 12, 1.15, math.sin(t * 1.5) * .12)
    elif kind == 'fallentrees': r = random.Random(3); [place(ctx, 'flat', r.uniform(0, W), 1140 + i * 46, .5 + i * .05, r.uniform(-.12, .12)) for i in range(14)]
    elif kind == 'meteor':
        u = min(1, t / 1.6); x, y = 1000 - 460 * u, 120 + 500 * u
        if u < 1: [soft(ctx, ell(x + q * 40, y - q * 44, 60 - q * 4, 60 - q * 4), ('#ffffff', '#fff0a0', '#ffb040', '#ff7040')[min(3, q // 2)], .8, 16) for q in range(9, -1, -1)]
        else: k = t - 1.6; a = max(0, 1 - k / 2.4); glow(ctx, 540, 620, 300 + 900 * min(1, k * 2), '#fff6c0', a); glow(ctx, 540, 620, 200 + 500 * min(1, k * 2), '#ff9040', a)
    elif kind == 'soldiers':
        for j, (y, s, n) in enumerate(((930, .55, 7), (1040, .72, 6), (1190, .95, 4))): [place(ctx, 'soldier', 540 + (i - (n - 1) / 2) * 270 * s * 1.02, y, s) for i in range(n)]
    elif kind == 'halfhouse': place(ctx, 'halfhouse', 540, 860, 1.2)
    elif kind == 'sparks':
        r = random.Random(int(t * 9)); [tline(ctx, [(x, y), (x + r.uniform(-50, 50), y - 50), (x + r.uniform(-90, 90), y - 110)], w_, c) for x, y in [(r.uniform(200, 880), r.uniform(980, 1200)) for _ in range(5)] for w_, c in ((14, '#6ab0ff'), (6, '#ffffff'))]
    else: _p7(ctx, kind, t)
PT.particles = particles
