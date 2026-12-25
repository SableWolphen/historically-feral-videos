"""Story props, part two: ships, rafts, forts, gears, TVs, fairies, trees of spaghetti (added to paint4.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint3 as P3, paint4 as P4
from paint import *
from paint2 import sprite, BGS
from paint3 import rect, poly, place, SPR, bush, soft_wave
def _ship(c):
    c.translate(430, 640)
    for x, h, w in ((-210, 420, 190), (10, 540, 240), (230, 400, 180)):
        tline(c, [(x, 0), (x + 2, -h / 2), (x, -h)], 18, INKC); tline(c, [(x, 0), (x + 2, -h / 2), (x, -h)], 9, '#8a5a44')
        for a, b, k in ((.18, .52, 1), (.56, .84, .74)): ww = w * k / 2; shape(c, lambda q, x=x, a=a, b=b, ww=ww, h=h: (q.move_to(x - ww, -h * b), q.line_to(x + ww, -h * b), q.curve_to(x + ww + 26, -h * (a + b) / 2, x + ww + 20, -h * a, x + ww + 6, -h * a), q.curve_to(x + ww * .3, -h * a - 20, x - ww * .3, -h * a - 20, x - ww + 6, -h * a), q.curve_to(x - ww + 26, -h * (a + b) / 2, x - ww + 20, -h * b, x - ww, -h * b), q.close_path()), '#fff4e0', [(ell(x - ww * .5, -h * (a + b) / 2, ww * .6, h * .14), '#a08ac0', .55, 20)], 6)
        shape(c, poly((x, -h), (x + 70, -h - 18), (x + 60, -h + 8), (x + 72, -h + 30), (x, -h + 24)), '#4a7ac8', [], 4.5)
    shape(c, fur([(-380, -130), (-330, -20), (300, -10), (390, -90), (360, 60), (280, 130), (-260, 130), (-350, 40)]), '#a8603c', [(ell(0, 130, 380, 60), '#34122c', .8, 34), (ell(0, 0, 330, 14), '#f0b43c', .9, 8)], 9); [shape(c, rect(x, 36, 36, 34), '#3a1c30', [], 5) for x in range(-250, 260, 78)]
def _raft(c):
    c.translate(300, 90); [shape(c, rect(-250 + i * 84, -50, 80, 90), '#b88858', [(ell(-220 + i * 84, 34, 40, 16), '#3a1c30', .7, 10)], 6) for i in range(6)]; [shape(c, rect(-262, y, 524, 18), '#8a5a3c', [], 5) for y in (-40, 14)]
def _fort(c):
    c.translate(400, 500); [shape(c, rect(x - 62, -150, 124, 560), '#b8b4c0', [(ell(x - 50, 120, 36, 300), '#4a4078', .75, 26), (ell(x + 34, 100, 12, 280), '#ffffff', .5, 9)], 8) for x in (-190, 190)]; shape(c, rect(-350, -210, 700, 64), '#8a8498', [(ell(0, -146, 340, 18), '#2c2450', .7, 12)], 8); shape(c, rect(-150, -350, 300, 142), '#e8e0d0', [(ell(-130, -270, 40, 80), '#7a6a98', .7, 20)], 7); [shape(c, rect(x, -310, 50, 50), '#5a78a8', [], 5) for x in (-116, -26, 64)]
    tline(c, [(240, -210), (241, -330), (240, -450)], 14, INKC); shape(c, poly((244, -446), (376, -420), (244, -360)), '#d8404a', [], 6); tline(c, [(256, -432), (300, -410), (350, -418)], 12, '#ffffff')
def _platform(c):
    c.translate(400, 420); [shape(c, rect(x - 13, -60, 26, 420), '#98a0b4', [], 6) for x in (-270, -135, 0, 135, 270)]; shape(c, rect(-340, -110, 680, 56), '#e8dcc4', [(ell(0, -54, 330, 16), '#8a6a88', .7, 12)], 8); shape(c, rect(-240, -250, 480, 140), '#fff4e4', [(ell(-210, -180, 50, 80), '#b088a8', .6, 20)], 7); [shape(c, rect(x, -215, 60, 70), '#5ab0d8', [], 5) for x in (-200, -90, 30, 140)]; [shape(c, poly((x, -250), (x + 60, -250), (x + 64, -214), (x - 4, -214)), '#ff8a5a' if (x // 60) % 2 else '#ffffff', [], 4) for x in range(-240, 240, 60)]
    tline(c, [(280, -110), (281, -240), (280, -360)], 14, INKC); shape(c, poly((284, -356), (404, -340), (396, -260), (284, -270)), '#ff9a3c', [], 6); [shape(c, ell(338 + math.cos(a) * 16, -308 + math.sin(a) * 16, 13, 13), '#e03a5a', [], 3) for a in (0, 1.26, 2.5, 3.8, 5.0)]
def _gear(c, n=18, r_=150, col_='#c89a4c'):
    pts = []
    for i in range(n * 2): a = i * math.pi / n; q = r_ if i % 2 else r_ * 1.16; pts += [(math.cos(a - .05) * q, math.sin(a - .05) * q), (math.cos(a + .05) * q, math.sin(a + .05) * q)]
    shape(c, poly(*pts), col_, [(ell(-60, 80, 120, 90), '#3a5a4c', .7, 40), (ell(50, -70, 70, 50), '#fff0a8', .7, 26)], 7); shape(c, ell(0, 0, r_ * .72, r_ * .72), mix_(col_, '#3a2a30', .25), [], 5)
    for i in range(4): a = i * math.pi / 2; tline(c, [(math.cos(a) * 20, math.sin(a) * 20), (math.cos(a) * r_ * .4, math.sin(a) * r_ * .4), (math.cos(a) * r_ * .74, math.sin(a) * r_ * .74)], 26, col_)
    shape(c, ell(0, 0, 26, 26), '#f0d070', [], 5)
def _tv(c):
    c.translate(400, 330); shape(c, fur([(-350, -230), (350, -230), (366, 0), (350, 240), (-350, 240), (-366, 0)]), '#8a5a44', [(ell(0, 240, 360, 60), '#2c1028', .8, 34), (ell(0, -226, 320, 14), '#f0b080', .7, 9)], 9); shape(c, fur([(-300, -180), (170, -180), (186, 0), (170, 190), (-300, 190), (-314, 0)]), '#142c44', [(ell(-60, 0, 200, 150), '#4ac0d0', .55, 60)], 8); [tline(c, [(-296, y), (-60, y + 2), (170, y)], 4, '#8af0ff') for y in range(-160, 190, 26)]; [shape(c, ell(268, y, 36, 36), '#e8d8b8', [], 6) for y in (-110, 0)]; [shape(c, rect(222, y, 92, 10), '#4a2838', [], 0) for y in (90, 116, 142, 168)]; [tline(c, [(0, -230), (s * 60, -290), (s * 130, -326)], 9, INKC) for s in (-1, 1)]
def _fairy(c, col_='#ff9ac8'):
    c.translate(150, 170)
    for s in (-1, 1): shape(c, fur([(s * 10, 0), (s * 60, -110), (s * 128, -100), (s * 110, -20), (s * 50, 14)]), '#e8f4ff', [(ell(s * 90, -30, 40, 30), '#b08aff', .5, 16)], 5); shape(c, fur([(s * 10, 10), (s * 80, 20), (s * 90, 80), (s * 40, 80)]), '#fff0f8', [(ell(s * 70, 70, 30, 20), '#ff9ad0', .5, 12)], 5)
    shape(c, fur([(-20, -20), (20, -20), (50, 90), (0, 104), (-50, 90)]), col_, [(ell(-30, 70, 24, 40), '#7a205a', .5, 12)], 5); [tline(c, [(x, 100), (x + 4, 124), (x + 12, 146)], 9, '#f8d0b0') for x in (-14, 12)]; shape(c, ell(0, -48, 34, 34), '#f0c890', [(ell(-14, -32, 20, 18), '#a05a50', .5, 9)], 5); [shape(c, poly((s * 12, -74), (s * 34, -110), (s * 34, -62)), '#d89850', [], 4.5) for s in (-1, 1)]; [fill(c, ell(s * 12, -48, 4.5, 6), INKC) for s in (-1, 1)]; tline(c, [(-8, -32), (0, -28), (8, -32)], 4, INKC)
def _sptree(c):
    c.translate(300, 600); shape(c, tube([(0, 0), (-10, -170), (10, -330)], [60, 44, 30])[0], '#7a4c38', [(ell(-22, -140, 16, 170), '#34183a', .8, 9)], 6); bush(c, 0, -400, 210, '#4f9a4a', '#1f4a4c', '#c8e070', 4); r = random.Random(5)
    for i in range(24): x, y = r.uniform(-190, 190), r.uniform(-470, -330); L_ = r.uniform(110, 210); [tline(c, [(x + q, y), (x + q + 7, y + L_ / 2), (x + q - 4, y + L_)], w_, k) for w_, k in ((13, INKC), (7, '#ffe49a')) for q in (0, 12, 24)]
def _turk(c):
    c.translate(400, 420); shape(c, rect(-330, 40, 660, 330), '#8a4e34', [(ell(0, 370, 330, 60), '#2c1028', .8, 34)], 9); [shape(c, rect(x, 80, 180, 250), '#a8643c', [(ell(x + 20, 210, 24, 120), '#4a1c30', .7, 16)], 6) for x in (-290, -90, 110)]; [shape(c, ell(x, 205, 13, 13), '#f0b43c', [], 4) for x in (-130, 70, 270)]
    [shape(c, poly((-150 + i * 40 + j * 0, -8 + j * 14), (-110 + i * 40, -8 + j * 14), (-110 + i * 40, 6 + j * 14), (-150 + i * 40, 6 + j * 14)), '#fff4e0' if (i + j) % 2 else '#4a2438', [], 0) for i in range(8) for j in range(4)]; shape(c, rect(-160, -14, 330, 62), '#00000000' if 0 else '#8a4e34', [], 0) if 0 else None
    for x, k in ((-120, '#fff4e0'), (-40, '#c8303c'), (40, '#fff4e0'), (110, '#c8303c')): shape(c, fur([(x - 14, 26), (x - 8, -10), (x, -30), (x + 8, -10), (x + 14, 26)]), k, [], 5)
def _book(c):
    c.translate(400, 300); [shape(c, lambda q, s=s: (q.move_to(0, -200), q.curve_to(s * 100, -260, s * 250, -250, s * 340, -210), q.line_to(s * 340, 200), q.curve_to(s * 250, 160, s * 100, 150, 0, 210), q.close_path()), '#f4e0b0', [(ell(s * 40, 0, 50, 210), '#a06a58', .55, 30)], 8) for s in (-1, 1)]; r = random.Random(6)
    for s in (-1, 1):
        for j in range(8 if s > 0 else 3): x = s * 60 if s > 0 else -300; y = -170 + j * 42; tline(c, [(x + q * 22, y + r.uniform(-9, 9)) if q % 2 else (x + q * 22, y + r.uniform(-9, 9)) for q in range(3)], 6, '#6a3a30'); [tline(c, [(x + q * 34, y), (x + q * 34 + 12, y + r.choice((-14, 12))), (x + q * 34 + 22, y)], 5, '#6a3a30') for q in range(7)]
    tline(c, [(-190, 160), (-176, 60), (-190, -30)], 13, '#4a8a4a'); [shape(c, ell(-190 + math.cos(a) * 44, -40 + math.sin(a) * 44, 30, 30), k, [], 5) for a, k in zip((0, 1.26, 2.5, 3.8, 5), ('#5a8ad8', '#c84a5a') * 3)]; shape(c, ell(-190, -40, 24, 24), '#f0c040', [], 5); [shape(c, lock(-180, 90, -180 + s * 80, 40, 40, .2 * s), '#5aa05a', [], 5) for s in (-1, 1)]
def _carrot(c):
    c.translate(120, 200); [shape(c, lock(0, -80, q, -180, 34, 0), '#5ab04a', [], 5) for q in (-50, 50, 0)]; shape(c, fur([(-52, -80), (52, -80), (40, 40), (0, 170), (-40, 40)]), '#ff8a30', [(ell(-40, 20, 26, 120), '#a8301c', .7, 16), (ell(24, -40, 12, 50), '#ffe0a0', .8, 8)], 6); [tline(c, [(x, y), (x + 20, y + 3), (x + 34, y)], 5, '#c84a1c') for x, y in ((-40, -30), (6, 10), (-26, 50))]
SPR.update(ship=(860, 800, _ship), raft=(600, 180, _raft), fort=(800, 920, _fort), platform=(820, 800, _platform), tv=(800, 660, _tv), sptree=(620, 640, _sptree), turk=(800, 840, _turk), book=(800, 600, _book), carrot=(240, 400, _carrot),
 fairy=(300, 340, _fairy), fairy2=(300, 340, lambda c: _fairy(c, '#8ad0ff')), fairy3=(300, 340, lambda c: _fairy(c, '#c0f080')), gear=(380, 380, lambda c: (c.translate(190, 190), _gear(c))), gear2=(380, 380, lambda c: (c.translate(190, 190), _gear(c, 12, 140, '#8ab09a'))))
_p6 = PT.particles
def particles(ctx, kind, t):
    r = random.Random(12)
    if kind == 'ship': place(ctx, 'ship', 540 + t * 6, 860 + math.sin(t * 1.5) * 10, 1.0, math.sin(t * 1.1) * .03); soft_wave(ctx, 1060, t)
    elif kind == 'shipsink':
        ctx.save(); ctx.rectangle(0, 0, W, 1200); ctx.clip(); u = min(1, t / 5); place(ctx, 'ship', 540, 860 + u * 300, 1.0, .1 + u * .5); ctx.restore(); soft_wave(ctx, 1200, t)
    elif kind == 'shipdeep': place(ctx, 'ship', 540, 1130, .95, .16)
    elif kind in ('raft', 'raftman'):
        y = 1180 + math.sin(t * 1.4) * 16
        ctx.save(); ctx.translate(560, y - 60); ctx.scale(.5, .5); ctx.rectangle(-600, -900, 1200, 900); ctx.clip(); ctx.translate(0, -330); PT.character(ctx, 'otter', dict(coat='#5a94c8', coatdk='#20285c', trim='#fff0d8', scarf='sweater'), 'tired', 'down', None, t, 'day', 1, 2); ctx.restore(); place(ctx, 'raft', 540, y, 1.25, math.sin(t * 1.2) * .03); soft_wave(ctx, y + 90, t, 540, 900)
    elif kind == 'fort': place(ctx, 'fort', 540, 940, 1.15); soft_wave(ctx, 1290, t)
    elif kind == 'platform': place(ctx, 'platform', 540, 930, 1.2); soft_wave(ctx, 1290, t)
    elif kind == 'platformboom': particles(ctx, 'platform', t); _p6(ctx, 'boom', t)
    elif kind == 'gears':
        for x, y, s, n, v in ((540, 700, 2.1, 'gear', .3), (250, 1120, 1.15, 'gear2', -.55), (800, 1130, 1.3, 'gear', -.48), (860, 420, .9, 'gear2', -.7), (190, 440, .8, 'gear', -.8)): place(ctx, n, x, y, s, t * v)
    elif kind == 'tv': place(ctx, 'tv', 540, 860, 1.2)
    elif kind == 'static':
        for i in range(26): y = (i * 83 + int(t * 14) * 137) % H; ctx.rectangle(0, y, W, 5 + (i * 7) % 22); ctx.set_source_rgba(*C(('#ffffff', '#8af0ff', '#ff6ab0')[i % 3]), .16 if i % 4 else .4); ctx.fill()
    elif kind == 'fairies':
        for i, (x, y, s) in enumerate(((200, 620, 1.0), (520, 470, 1.15), (860, 640, 1.0), (350, 900, .8))): place(ctx, ('fairy', 'fairy2', 'fairy3')[i % 3], x + math.sin(t * 1.3 + i) * 24, y + math.sin(t * 2 + i * 2) * 20, s, math.sin(t * 1.5 + i) * .1); glow(ctx, x, y, 200, '#fff0b0', .12)
    elif kind == 'sptrees': [place(ctx, 'sptree', x, y, s, math.sin(t + x) * .01) for x, y, s in ((230, 900, .8), (860, 900, .85), (540, 960, 1.1))]
    elif kind == 'turk': place(ctx, 'turk', 540, 1080, 1.1)
    elif kind == 'book': place(ctx, 'book', 540, 800, 1.2, math.sin(t * .8) * .015)
    elif kind == 'carrots': [place(ctx, 'carrot', r.uniform(60, W - 60), (r.uniform(-300, H) + t * r.uniform(260, 480)) % (H + 500) - 250, r.uniform(.5, .95), t * r.uniform(-2, 2) + i) for i in range(18)]
    else: _p6(ctx, kind, t)
PT.particles = particles
