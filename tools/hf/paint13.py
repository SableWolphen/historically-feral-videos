"""New Year stories: Babylon's blue gate, a midnight square with a clock tower, grapes and calendar pages (added to paint12.py)."""
import math, random
import paint as PT, paint3 as P3, paint11 as P11
from paint import *
from paint2 import BGS
from paint3 import rect, poly, place, SPR
def bg_babylon(c):
    grad(c, (0, '#f8c878'), (.5, '#f0a060'), (1, '#7a4a48')); glow(c, 820, 260, 420, '#fff0b0', .8); r = random.Random(4)
    shape(c, rect(60, 240, 960, 960), '#2f62b8', [(ell(80, 760, 130, 480), '#0c1c5c', .7, 60), (ell(900, 420, 90, 260), '#6aa8f0', .5, 50)], 8)
    for iy, y in enumerate(range(250, 1190, 44)): tline(c, [(64, y), (540, y + 1), (1016, y)], 3, '#1f4690'); [tline(c, [(x, y), (x, y + 22), (x + .5, y + 44)], 3, '#1f4690') for x in range(90 + (iy % 2) * 40, 1010, 80)]
    for x in range(60, 1020, 120): shape(c, poly((x, 240), (x, 180), (x + 30, 180), (x + 30, 140), (x + 78, 140), (x + 78, 180), (x + 108, 180), (x + 108, 240)), '#2f62b8', [(ell(x + 14, 220, 24, 40), '#0c1c5c', .6, 10)], 6)
    shape(c, lambda q: (q.move_to(330, 1200), q.line_to(330, 700), q.curve_to(330, 420, 750, 420, 750, 700), q.line_to(750, 1200), q.close_path()), '#e0a840', [(ell(350, 900, 30, 300), '#7a3418', .7, 18)], 8); shape(c, lambda q: (q.move_to(376, 1200), q.line_to(376, 710), q.curve_to(376, 480, 704, 480, 704, 710), q.line_to(704, 1200), q.close_path()), '#3a2438', [(ell(540, 1100, 140, 160), '#c87838', .7, 60)], 6)
    for y in (330, 1130): shape(c, rect(60, y, 960, 40), '#e0a840', [], 5) if y < 400 else None
    for x, y in ((190, 480), (890, 480), (190, 700), (890, 700), (190, 920), (890, 920)): [shape(c, ell(x + math.cos(a) * 34, y + math.sin(a) * 34, 20, 20), '#fff4dc', [], 3.5) for a in [i * math.pi / 4 for i in range(8)]]; shape(c, ell(x, y, 22, 22), '#e0a840', [], 4)
    shape(c, rect(-20, 1200, 1120, 760), '#d09a60', [(ell(540, 1900, 760, 420), '#4a2038', .8, 130)], 0)
def bg_clocksquare(c):
    grad(c, (0, '#0a1038'), (.6, '#2c2c68'), (1, '#1a1434')); r = random.Random(6); [fill(c, ell(r.uniform(0, W), r.uniform(0, 600), *(r.choice((2, 3)),) * 2), '#ffffff', r.uniform(.4, 1)) for _ in range(60)]
    shape(c, rect(-20, 640, 1120, 580), '#c88a5c', [(ell(60, 960, 260, 300), '#4a2048', .7, 80), (ell(900, 700, 300, 40), '#ffd8a0', .6, 30)], 7); [[shape(c, rect(x, y, 74, 130), '#ffe49a', [(ell(x + 14, y + 100, 20, 50), '#d88a40', .6, 12)], 6) for x in range(30, 1060, 130) if abs(x + 37 - 540) > 120] for y in (720, 940)]
    shape(c, rect(400, 330, 280, 890), '#d89a68', [(ell(420, 800, 50, 420), '#4a2048', .7, 30)], 8); shape(c, poly((380, 334), (540, 170), (700, 334)), '#5a3a5c', [], 8); shape(c, ell(540, 480, 106, 106), '#fff8e0', [(ell(500, 540, 80, 50), '#d8b890', .6, 24)], 10)
    for i in range(12): a = i * math.pi / 6; fill(c, ell(540 + math.cos(a) * 84, 480 + math.sin(a) * 84, 6, 6), '#3a2438')
    tline(c, [(540, 480), (540.5, 440), (541, 404)], 13, '#3a2438'); tline(c, [(540, 480), (536, 452), (532, 426)], 17, '#3a2438'); glow(c, 540, 480, 300, '#ffe8a0', .5)
    shape(c, rect(-20, 1214, 1120, 740), '#4a3a5c', [(ell(540, 1900, 760, 400), '#0c0820', .8, 130)], 0); glow(c, 540, 1230, 640, '#ffb860', .25)
BGS.update(babylon=(bg_babylon, 'fire'), clocksquare=(bg_clocksquare, 'night'))
def _grapes(c):
    c.translate(170, 150); tline(c, [(0, -60), (8, -100), (30, -130)], 14, '#6a4a34'); shape(c, fur([(10, -92), (70, -130), (120, -100), (90, -60), (40, -66)]), '#6ac05a', [(ell(40, -66, 50, 18), '#1f5a4c', .7, 10)], 6)
    for y, xs in ((-40, (-72, -24, 24, 72)), (6, (-48, 0, 48)), (52, (-24, 24)), (98, (0,))): [shape(c, ell(x, y, 32, 32), '#9ad860', [(ell(x - 10, y + 14, 22, 16), '#2c7a4c', .7, 8), (ell(x + 9, y - 12, 9, 7), '#ffffff', .95, 3)], 6) for x in xs]
def _page(c):
    c.translate(170, 180); shape(c, rect(-120, -120, 240, 260), '#fffaf0', [(ell(-100, 120, 90, 60), '#b0a0cc', .6, 26)], 8); shape(c, rect(-120, -140, 240, 74), '#d8404a', [(ell(-100, -80, 90, 24), '#5a0c34', .6, 14)], 8); [shape(c, ell(x, -142, 12, 18), '#c8d0e0', [], 5) for x in (-60, 60)]
    for iy in range(4): [fill(c, rect(-92 + ix * 48, -34 + iy * 42, 30, 26), '#c0b8d8') for ix in range(4)]
SPR.update(grapes=(340, 330, _grapes), page=(340, 360, _page))
_pb = PT.particles
def particles(c, kind, t):
    if kind == 'grapesfall': P11._rain(c, 'grapes', t, .8, 10, 5)
    elif kind == 'pages': P11._rain(c, 'page', t, .8, 10, 7)
    elif kind == 'slap': a = max(0, 1 - t * 2.2); [tline(c, [(540 + math.cos(q) * 300, 700 + math.sin(q) * 300), (540 + math.cos(q) * 420, 700 + math.sin(q) * 420), (540 + math.cos(q) * (440 + 120 * a), 700 + math.sin(q) * (440 + 120 * a))], 18, '#ffd050') for q in [i * .52 for i in range(12)]] if a > 0 else None
    else: _pb(c, kind, t)
PT.particles = particles
_hh = PT.held
def held(c, what):
    if what == 'grapes': c.save(); c.translate(0, -110); c.scale(.62, .62); c.translate(-170, -150); _grapes(c); c.restore()
    else: _hh(c, what)
PT.held = held
