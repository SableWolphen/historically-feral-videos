"""Story props, part four: Rome, inventions, monuments, sharks (added to paint6.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint6 as P6
from paint import *
from paint2 import sprite, BGS, HATS
from paint3 import rect, poly, place, SPR, soft_wave, clouds
def _helm(c, horns=False):
    c.save(); c.translate(-10, -150)
    if horns: [shape(c, lock(s * 120, -20, s * 210, -190, 70, -.3 * s), '#f4e8d0', [(ell(s * 130, -30, 40, 50), '#a07a8a', .7, 16)], 6) for s in (-1, 1)]
    shape(c, fur([(-140, 20), (-120, -80), (-50, -140), (40, -146), (110, -90), (140, 10), (0, 30)]), '#a8b0c8', [(ell(-100, -20, 60, 80), '#3a3a6c', .8, 24), (ell(40, -100, 50, 26), '#ffffff', .8, 12)], 6.5); tline(c, [(-140, 14), (0, 34), (140, 6)], 26, '#c8923c'); tline(c, [(0, -140), (6, -60), (4, 20)], 18, '#c8923c'); c.restore()
def _laurel(c):
    c.save(); c.translate(-4, -140); [shape(c, lock(x, y, x + 34 * s, y - 40, 24, .2 * s), '#6ab04a', [(ell(x, y, 16, 12), '#1f4a3c', .6, 6)], 4) for s in (-1, 1) for x, y in ((s * 150, 60), (s * 140, 26), (s * 120, -4), (s * 90, -28), (s * 56, -44), (s * 22, -52))]; c.restore()
HATS.update(viking=lambda c: _helm(c), horns=lambda c: _helm(c, True), laurel=_laurel)
def _liberty(c, col_='#c87a4c', dk='#5a2038', hi='#ffd0a0'):
    c.translate(260, 850); shape(c, rect(-190, -170, 380, 190), '#e0d0b8', [(ell(-170, -70, 60, 100), '#7a5a88', .7, 26)], 8); shape(c, rect(-150, -250, 300, 84), '#f0e0c8', [], 7)
    shape(c, tube([(56, -560), (92, -640), (96, -720)], [44, 34, 28])[0], col_, [], 6); shape(c, fur([(-80, -250), (-96, -420), (-74, -560), (0, -590), (74, -560), (92, -420), (86, -250)]), col_, [(ell(-80, -400, 44, 170), dk, .75, 24), (ell(40, -440, 16, 130), hi, .7, 10)], 7); [tline(c, [(x, -540), (x + 10, -400), (x - 4, -256)], 5, dk) for x in (-46, -10, 30, 60)]
    shape(c, rect(-104, -470, 60, 96), col_, [], 6); shape(c, ell(0, -622, 36, 42), col_, [(ell(-16, -606, 20, 26), dk, .6, 10)], 6); [shape(c, lock(math.cos(a) * 30, -650 + math.sin(a) * 12, math.cos(a) * 84, -650 + math.sin(a) * 70, 14, 0), col_, [], 4) for a in [math.pi * (1.08 + i * .14) for i in range(7)]]
    shape(c, poly((78, -716), (116, -716), (110, -742), (84, -742)), col_, [], 5); shape(c, fur([(80, -742), (74, -776), (98, -816), (120, -776), (112, -742)]), '#ffd060', [(ell(98, -752, 14, 14), '#ff7a30', .8, 6)], 5)
def _eiffel(c):
    c.translate(300, 860); K = '#a8684c'; [shape(c, lambda q, s=s: (q.move_to(s * 250, 0), q.curve_to(s * 170, -160, s * 90, -420, s * 16, -760), q.line_to(0, -760), q.line_to(0, -560), q.curve_to(s * 40, -300, s * 90, -120, s * 130, 0), q.close_path()), K, [(ell(s * 190, -90, 60, 130), '#3a1838', .7, 30)], 7) for s in (-1, 1)]
    [shape(c, rect(-w, y, 2 * w, 30), '#c8845c', [], 6) for y, w in ((-170, 180), (-380, 96))]; shape(c, lambda q: (q.arc(0, -40, 104, math.pi, 0), q.arc_negative(0, -40, 78, 0, math.pi), q.close_path()), '#c8845c', [], 5)
    for y0, y1, w0, w1 in ((-10, -160, 200, 130), (-200, -370, 116, 60), (-400, -560, 54, 28)): [tline(c, [(s * w0, y0), (s * (w0 + w1) / 2 * .72, (y0 + y1) / 2), (s * w1 * .5, y1)], 5, '#5a2c3c') for s in (-1, 1)]
    shape(c, rect(-22, -790, 44, 34), '#c8845c', [], 5); tline(c, [(0, -790), (1, -820), (0, -850)], 10, INKC)
def _tablet(c):
    c.translate(200, 280); shape(c, fur([(-140, -230), (130, -236), (150, 0), (140, 236), (-134, 230), (-152, 0)]), '#d0a070', [(ell(-120, 120, 80, 160), '#5a2c3c', .7, 40), (ell(40, -160, 90, 50), '#ffe4b8', .6, 24)], 9); r = random.Random(7)
    for j in range(11):
        for i in range(8): x, y = -112 + i * 32, -190 + j * 38; k = r.random(); shape(c, poly((x, y), (x + 15, y + 3), (x + 4, y + 16)), '#7a4a3c', [], 0); tline(c, [(x + 4, y + 8), (x + 12 + 8 * k, y + 14), (x + 18, y + 20 * k)], 4, '#7a4a3c')
def _claw(c):
    c.translate(420, 420); tline(c, [(-300, 300), (-200, -100), (-20, -300)], 60, INKC); tline(c, [(-300, 300), (-200, -100), (-20, -300)], 44, '#a8703c'); tline(c, [(-20, -300), (140, -330), (270, -290)], 50, INKC); tline(c, [(-20, -300), (140, -330), (270, -290)], 34, '#a8703c'); tline(c, [(262, -290), (264, -180), (262, -80)], 14, INKC); [tline(c, [(262, -90), (262 + s * 70, -50), (262 + s * 40, 30)], 26, INKC) for s in (-1, 1)]; [tline(c, [(262, -90), (262 + s * 70, -50), (262 + s * 40, 30)], 13, '#98a4c0') for s in (-1, 1)]
def _shark(c):
    c.translate(360, 180); shape(c, fur([(-330, 10), (-220, -60), (0, -90), (200, -50), (330, 10), (180, 66), (-60, 76), (-240, 44)]), '#7a90b4', [(ell(0, 80, 320, 44), '#e8f0ff', .9, 24), (ell(-40, -80, 200, 14), '#d0e4ff', .6, 9)], 8); shape(c, poly((-30, -80), (30, -170), (90, -74)), '#6a80a4', [], 7); shape(c, poly((-310, 0), (-356, -120), (-250, -36)), '#6a80a4', [], 7); shape(c, poly((-310, 10), (-350, 90), (-256, 36)), '#6a80a4', [], 7); fill(c, ell(232, -14, 11, 12), INKC); tline(c, [(210, 44), (262, 36), (300, 18)], 7, INKC); [shape(c, poly((x, 40 - (x - 214) * .22), (x + 14, 37 - (x - 214) * .22), (x + 8, 58 - (x - 214) * .22)), '#ffffff', [], 2.5) for x in (220, 240, 260)]; [tline(c, [(x, -20), (x - 8, 6), (x, 30)], 5, INKC) for x in (120, 140, 160)]
def _melon(c):
    c.translate(200, 200); shape(c, ell(0, 0, 160, 150), '#e8c878', [(ell(-70, 80, 120, 80), '#8a4a3c', .65, 40), (ell(50, -70, 60, 40), '#fff8d0', .7, 20)], 9); r = random.Random(3); [tline(c, [(x, y), (x + r.uniform(-24, 24), y + 18), (x + r.uniform(-34, 34), y + 38)], 4, '#b89858') for x, y in [(r.uniform(-110, 110), r.uniform(-110, 80)) for _ in range(40)]]; [shape(c, ell(*q), '#5aa88a', [(ell(q[0] - 6, q[1] + 6, q[2] * .6, q[3] * .5), '#e4fff0', .8, 7)], 4) for q in ((-50, -30, 46, 36), (10, 10, 34, 28), (-10, -70, 26, 20))]
def _torpedo(c):
    c.translate(400, 110); shape(c, fur([(-330, 0), (-300, -44), (260, -50), (350, 0), (260, 50), (-300, 44)]), '#5c9a8a', [(ell(0, 50, 330, 30), '#0c2c44', .8, 18), (ell(0, -40, 260, 9), '#d0fff0', .7, 7)], 8); [shape(c, poly((-300, s * 30), (-370, s * 90), (-240, s * 44)), '#c84a50', [], 6) for s in (-1, 1)]; shape(c, rect(150, -50, 26, 100), '#f0b43c', [], 5)
def _urn(c):
    c.translate(200, 300); shape(c, fur([(-110, -150), (110, -150), (140, 0), (90, 180), (-90, 180), (-140, 0)]), '#c87848', [(ell(-110, 20, 50, 160), '#4a1838', .75, 30), (ell(56, -60, 18, 80), '#ffe0b0', .7, 10)], 8); shape(c, rect(-130, -190, 260, 44), '#e0985c', [], 7); shape(c, rect(-34, -204, 68, 14), '#3a1c30', [], 4); shape(c, ell(0, -250, 34, 34), '#f0c040', [(ell(-12, -236, 18, 14), '#8a4a10', .7, 7)], 6); [tline(c, [(x, -20), (x + 26, -40), (x + 52, -20)], 8, '#4a2038') for x in (-90, -26, 38)]; shape(c, tube([(100, 90), (150, 96), (156, 130)], [26, 24, 20])[0], '#98a4c0', [], 6); tline(c, [(156, 140), (158, 190), (156, 240)], 16, '#7ad0f0')
def _steam(c):
    c.translate(250, 300); shape(c, rect(-130, 90, 260, 100), '#a8684c', [(ell(0, 190, 130, 30), '#3a1430', .8, 16)], 7); [tline(c, [(s * 100, 90), (s * 104, 20), (s * 78, -40)], 20, INKC) for s in (-1, 1)]; shape(c, ell(0, -50, 86, 86), '#e0a850', [(ell(-34, -16, 50, 44), '#7a3010', .7, 20), (ell(30, -84, 26, 20), '#fff8d0', .8, 9)], 7); shape(c, tube([(0, -136), (4, -166), (40, -176)], [22, 20, 18])[0], '#e0a850', [], 6); shape(c, tube([(0, 36), (-4, 60), (-40, 70)], [22, 20, 18])[0], '#e0a850', [], 6)
SPR.update(liberty=(520, 890, _liberty), liberty2=(520, 890, lambda c: _liberty(c, '#8accb0', '#2a5a78', '#e8fff0')), eiffel=(600, 900, _eiffel), tablet=(400, 560, _tablet), claw=(840, 840, _claw), shark=(720, 330, _shark), melon=(400, 400, _melon), torpedo=(800, 220, _torpedo), urn=(400, 560, _urn), steam=(500, 520, _steam))
_p8 = PT.particles
def particles(ctx, kind, t):
    if kind in ('liberty', 'liberty2'): place(ctx, kind, 540, 740, 1.2)
    elif kind == 'libertyfade': a = min(1, max(0, t - .6) / 2.2); place(ctx, 'liberty', 540, 740, 1.2); ctx.push_group(); place(ctx, 'liberty2', 540, 740, 1.2); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    elif kind == 'eiffel': place(ctx, 'eiffel', 540, 760, 1.12)
    elif kind == 'tablet': place(ctx, 'tablet', 540, 760, 1.35, math.sin(t) * .02)
    elif kind == 'claw':
        u = min(1, t / 2.2); ctx.save(); ctx.rectangle(0, 0, W, 1240); ctx.clip(); place(ctx, 'ship', 700, 1130 - 170 * u, .55, -.55 * u); ctx.restore(); place(ctx, 'claw', 430, 860, 1.0); soft_wave(ctx, 1240, t)
    elif kind == 'fins':
        for i, (y, s_, v) in enumerate(((1010, .8, 60), (1090, 1.15, 95), (1050, .95, -75))):
            x = (i * 470 + 120 + t * v) % 1500 - 200; d = 1 if v > 0 else -1; ctx.save(); ctx.translate(x, y + math.sin(t * 2 + i * 2) * 8); ctx.scale(s_ * d, s_)
            shape(ctx, fur([(-90, 0), (-50, -70), (30, -150), (44, -140), (36, -70), (60, 0)]), '#6a7a9c', [(ell(-50, -10, 60, 60), '#241c50', .7, 18), (ell(10, -110, 14, 34), '#ffffff', .6, 8)], 8)
            shape(ctx, fur([(-140, 2), (-70, -14), (0, -4), (70, -14), (120, 2), (60, 16), (-70, 16)]), '#e4f4ff', [], 0); ctx.restore()
    elif kind == 'sharks': [place(ctx, 'shark', (i * 520 + t * v) % 1700 - 300, y, s, math.sin(t * 2 + i) * .04) for i, (y, s, v) in enumerate(((520, .7, 90), (820, 1.0, 130), (1120, .8, 70)))]
    elif kind == 'melon': place(ctx, 'melon', 540, 900, 1.6)
    elif kind == 'torpedo': place(ctx, 'torpedo', 480 + t * 26, 860 + math.sin(t * 2) * 14, 1.1, .03); [(ctx.arc(120 + (i * 53) % 260 - t * 20 % 90, 860 + math.sin(t * 5 + i) * 50, 7 + i % 4 * 4, 0, 7), ctx.set_source_rgba(.85, .97, 1, .7), ctx.set_line_width(4), ctx.stroke()) for i in range(12)]
    elif kind == 'urn': place(ctx, 'urn', 540, 850, 1.5)
    elif kind == 'steam':
        place(ctx, 'steam', 540, 900, 1.5); [soft(ctx, ell(600 + math.cos(t * 4) * 0 + u * 260, 620 - u * 160, 30 + u * 60, 24 + u * 44), '#ffffff', .7 * (1 - u), 14) for u in [((t * .9 + i / 6) % 1) for i in range(6)]]; [soft(ctx, ell(480 - u * 260, 1010 + u * 60, 30 + u * 60, 24 + u * 44), '#ffffff', .7 * (1 - u), 14) for u in [((t * .9 + i / 6) % 1) for i in range(6)]]
    elif kind == 'fire':
        r = random.Random(5)
        for i in range(30): x = r.uniform(0, W); h = r.uniform(140, 420) * (.8 + .3 * math.sin(t * 7 + i * 2)); y = 1290; [shape(ctx, lock(x, y, x + math.sin(t * 5 + i) * 40, y - h * k, 110 * k, .1), c, [], 0) for k, c in ((1, '#ff5a30'), (.68, '#ffa040'), (.38, '#fff0a0'))]
        glow(ctx, 540, 1200, 800, '#ff7030', .4)
    else: _p8(ctx, kind, t)
PT.particles = particles
