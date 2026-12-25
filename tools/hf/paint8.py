"""Story props, part five: space and food (added to paint7.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint7 as P7
from paint import *
from paint2 import sprite, BGS
from paint3 import rect, poly, place, SPR, clouds, field, tree
def bg_moon(ctx):
    grad(ctx, (0, '#08081e'), (.6, '#141438')); r = random.Random(4); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 1100), 2.6, 2.6), '#fff8e0', r.uniform(.3, 1)) for _ in range(170)]
    glow(ctx, 790, 380, 260, '#7ac0ff', .6); shape(ctx, ell(790, 380, 124, 124), '#3f88d8', [(ell(730, 440, 110, 90), '#0c1c58', .8, 40), (ell(840, 330, 40, 26), '#ffffff', .8, 12)], 0); [shape(ctx, fur(q), '#5ab070', [], 0) for q in ([(740, 330), (790, 310), (800, 360), (760, 390)], [(820, 400), (862, 390), (856, 440), (826, 450)])]; [soft(ctx, ell(x, y, 40, 9), '#ffffff', .9, 5) for x, y in ((770, 420), (820, 350), (760, 300))]
    shape(ctx, fur([(-60, 1090), (200, 1040), (480, 1100), (780, 1050), (1160, 1100), (1160, 2000), (-60, 2000)]), '#c4c4d8', [(ell(540, 1720, 800, 280), '#3c3a68', .75, 110), (ell(540, 1090, 600, 24), '#ffffff', .6, 16)], 0)
    [shape(ctx, ell(x, y, rr, rr * .32), '#9a9ab8', [(ell(x - rr * .2, y - rr * .1, rr * .7, rr * .2), '#4a4878', .7, 12)], 0) for x, y, rr in ((190, 1230, 90), (820, 1200, 70), (560, 1360, 130), (140, 1560, 150), (930, 1540, 170))]
def bg_launch(ctx):
    grad(ctx, (0, '#4a9ae4'), (.55, '#d8ecf8'), (1, '#fff0d8')); clouds(ctx, 8, 100, 460); field(ctx, 1170, '#a8b868', '#3c5a5c', '#e8f0a0'); shape(ctx, rect(140, 1130, 800, 60), '#b0acc0', [(ell(540, 1190, 400, 20), '#4a4470', .7, 14)], 6)
    shape(ctx, rect(780, 330, 90, 810), '#d85a48', [(ell(790, 740, 24, 400), '#5a0a34', .7, 16)], 6); [tline(ctx, [(784, y), (826, y + 34), (866, y + 68)], 8, '#6a1838') for y in range(350, 1090, 74)]; [shape(ctx, rect(640, y, 150, 18), '#d85a48', [], 5) for y in (520, 720)]
BGS.update(moon=(bg_moon, 'night'), launch=(bg_launch, 'day'))
def _rocket(c):
    c.translate(150, 420); shape(c, fur([(-60, 330), (-62, -180), (-40, -300), (0, -390), (40, -300), (62, -180), (60, 330)]), '#f4f6ff', [(ell(-54, 40, 30, 380), '#6a70a8', .75, 22), (ell(34, -40, 12, 280), '#ffffff', .9, 8)], 8); [shape(c, rect(-62, y, 124, h), '#3a3a5c', [], 4) for y, h in ((-150, 24), (60, 30), (250, 40))]; [shape(c, poly((s * 58, 220), (s * 120, 350), (s * 58, 330)), '#d84a50', [], 7) for s in (-1, 1)]; shape(c, ell(0, -230, 20, 20), '#8ad0ff', [], 6)
def _flame(c): c.translate(110, 20); [shape(c, fur([(-w, 0), (w, 0), (w * .8, h * .4), (0, h), (-w * .8, h * .4)]), k, [], 0) for w, h, k in ((70, 330, '#ff7030'), (48, 240, '#ffb840'), (26, 140, '#fff6c0'))]
def _pine(c):
    c.translate(170, 300); [shape(c, lock(0, -110, math.cos(a) * 130, -120 + math.sin(a) * 170, 56, .1), '#4aa45c', [(ell(0, -120, 50, 40), '#0c3440', .7, 16)], 5) for a in [math.pi * (1.1 + i * .1) for i in (0, 8, 1, 7, 2, 6, 3, 5, 4)]]
    shape(c, ell(0, 60, 112, 160), '#f0a838', [(ell(-60, 110, 70, 110), '#8a3a1c', .7, 34), (ell(44, -20, 34, 70), '#fff0a0', .7, 18)], 8); [tline(c, [(x, y), (x + 34, y + 38), (x + 70, y + 74)], 5, '#a8601c') for x, y in ((-100, 0), (-86, 70), (-50, -70), (0, -80), (-60, 120), (20, 90))]; [tline(c, [(x, y), (x - 34, y + 38), (x - 70, y + 74)], 5, '#a8601c') for x, y in ((100, 0), (86, 70), (50, -70), (0, -80), (60, 120), (-10, 110))]
def _lobster(c):
    c.translate(260, 250); [tline(c, [(s * 40, y), (s * 110, y - 10), (s * 140, y + 40)], 13, '#a82a30') for s in (-1, 1) for y in (-20, 16, 52)]; [tline(c, [(s * 14, -120), (s * 60, -190), (s * 130, -220)], 6, '#a82a30') for s in (-1, 1)]
    for s in (-1, 1): tline(c, [(s * 44, -60), (s * 120, -80), (s * 130, -140)], 30, INKC); tline(c, [(s * 44, -60), (s * 120, -80), (s * 130, -140)], 19, '#d83c3c'); shape(c, fur([(s * 100, -130), (s * 90, -210), (s * 130, -240), (s * 146, -190), (s * 172, -236), (s * 190, -180), (s * 160, -120)]), '#e04440', [(ell(s * 120, -160, 30, 40), '#6a0a24', .7, 14), (ell(s * 160, -190, 14, 20), '#ffb0a0', .7, 7)], 6)
    shape(c, fur([(-52, -90), (0, -126), (52, -90), (60, 0), (40, 60), (-40, 60), (-60, 0)]), '#e04440', [(ell(-40, 0, 26, 70), '#6a0a24', .75, 16), (ell(20, -60, 16, 34), '#ffb0a0', .7, 9)], 7); [shape(c, fur([(-w, y), (w, y), (w - 6, y + 32), (-w + 6, y + 32)]), '#d83c3c', [], 5) for y, w in ((54, 40), (84, 36), (114, 32))]; [shape(c, lock(0, 140, x, 210, 40, 0), '#e04440', [], 5) for x in (-60, 60, 0)]; [(shape(c, ell(s * 20, -112, 9, 9), '#ffffff', [], 3), fill(c, ell(s * 20, -112, 4, 4), INKC)) for s in (-1, 1)]
def _livelob(c):
    c.translate(260, 250); [tline(c, [(s * 40, y), (s * 110, y - 10), (s * 140, y + 40)], 13, '#4a4a34') for s in (-1, 1) for y in (-20, 16, 52)]; [tline(c, [(s * 14, -120), (s * 60, -190), (s * 130, -220)], 6, '#4a4a34') for s in (-1, 1)]
    for s in (-1, 1): tline(c, [(s * 44, -60), (s * 120, -80), (s * 130, -140)], 30, INKC); tline(c, [(s * 44, -60), (s * 120, -80), (s * 130, -140)], 19, '#6e6a44'); shape(c, fur([(s * 100, -130), (s * 90, -210), (s * 130, -240), (s * 146, -190), (s * 172, -236), (s * 190, -180), (s * 160, -120)]), '#7a744a', [(ell(s * 120, -160, 30, 40), '#1c2438', .7, 14), (ell(s * 160, -190, 14, 20), '#d8d8a0', .7, 7)], 6)
    shape(c, fur([(-52, -90), (0, -126), (52, -90), (60, 0), (40, 60), (-40, 60), (-60, 0)]), '#7a744a', [(ell(-40, 0, 26, 70), '#1c2438', .75, 16), (ell(20, -60, 16, 34), '#d8d8a0', .7, 9)], 7); [shape(c, fur([(-w, y), (w, y), (w - 6, y + 32), (-w + 6, y + 32)]), '#6e6a44', [], 5) for y, w in ((54, 40), (84, 36), (114, 32))]; [shape(c, lock(0, 140, x, 210, 40, 0), '#7a744a', [], 5) for x in (-60, 60, 0)]; [(shape(c, ell(s * 20, -112, 9, 9), '#ffffff', [], 3), fill(c, ell(s * 20, -112, 4, 4), INKC)) for s in (-1, 1)]
def _pop(c): c.translate(110, 250); shape(c, rect(-16, 90, 32, 130), '#e8c890', [], 6); shape(c, fur([(-74, 100), (-76, -120), (-50, -200), (50, -200), (76, -120), (74, 100)]), '#ff6a8a', [(ell(-60, -20, 30, 140), '#8a0a4a', .6, 20), (ell(40, -90, 16, 80), '#ffe0e8', .85, 9)], 7); [shape(c, rect(x, -140, 18, 190), '#ff94aa', [], 0) for x in (-38, 18)]
def _moth(c): c.translate(200, 150); [shape(c, fur(q), '#c8a880', [(ell(q[1][0] * .7, q[1][1] * .5, 40, 30), '#5a3448', .6, 14)], 6) for q in ([(8, 0), (60, -110), (170, -90), (130, 0), (50, 30)], [(-8, 0), (-60, -110), (-170, -90), (-130, 0), (-50, 30)], [(8, 14), (100, 30), (90, 110), (30, 80)], [(-8, 14), (-100, 30), (-90, 110), (-30, 80)])]; [shape(c, ell(s * 100, -50, 17, 17), '#5a3448', [], 4) for s in (-1, 1)]; shape(c, ell(0, 20, 19, 60), '#8a6a58', [], 5); shape(c, ell(0, -46, 22, 20), '#a8846c', [], 5); [tline(c, [(s * 8, -62), (s * 26, -96), (s * 54, -110)], 5, INKC) for s in (-1, 1)]
def _micro(c): c.translate(200, 420); shape(c, rect(-160, -380, 320, 780), '#c8ccd8', [(ell(-150, 0, 50, 400), '#4a4a80', .75, 34), (ell(110, -40, 18, 340), '#ffffff', .8, 10)], 9); shape(c, rect(-110, -320, 220, 190), '#2a3450', [(ell(0, -230, 80, 60), '#ffd070', .8, 34)], 7); [shape(c, ell(x, -70, 24, 24), '#f0f0f8', [], 6) for x in (-70, 0, 70)]; [shape(c, rect(-100, y, 200, 14), '#8a90a8', [], 4) for y in range(20, 330, 44)]
def _slinky(c, n=9):
    c.translate(300, 260)
    for i in range(26): a = math.pi * (1 - i / 25); x, y = math.cos(a) * 190, -math.sin(a) * 170; c.save(); c.translate(x, y); c.rotate(-(a - math.pi / 2)); ell(0, 0, 20, 78)(c); c.set_source_rgb(*C(INKC) if isinstance(INKC, str) else INKC); c.set_line_width(13); c.stroke(); ell(0, 0, 20, 78)(c); c.set_source_rgb(*C(('#a8b4d0', '#e8f0ff')[i % 2])); c.set_line_width(6.5); c.stroke(); c.restore()
def _doh(c, k='#f0b43c'): c.translate(120, 150); shape(c, rect(-84, -60, 168, 170), k, [(ell(-76, 30, 30, 90), '#3a1040', .55, 20), (ell(40, 0, 12, 60), '#ffffff', .7, 7)], 7); shape(c, fur([(-80, -60), (-60, -120), (0, -136), (66, -112), (80, -60)]), k, [(ell(-30, -76, 50, 20), '#3a1040', .4, 12), (ell(20, -114, 26, 9), '#ffffff', .8, 6)], 7); shape(c, rect(-84, 0, 168, 52), '#ffffff', [], 5)
SPR.update(rocket=(300, 800, _rocket), flame=(220, 370, _flame), pineapple=(340, 540, _pine), lobster=(520, 480, _lobster), livelob=(520, 480, _livelob), popsicle=(220, 490, _pop), moth=(400, 300, _moth), micro=(400, 840, _micro), slinky=(600, 380, _slinky), doh1=(240, 280, _doh), doh2=(240, 280, lambda c: _doh(c, '#e84a5a')), doh3=(240, 280, lambda c: _doh(c, '#4a8ae0')), doh4=(240, 280, lambda c: _doh(c, '#5ac070')))
_p9 = PT.particles
def particles(ctx, kind, t):
    r = random.Random(14)
    if kind == 'rocket': place(ctx, 'rocket', 540, 770, .95)
    elif kind in ('launchup', 'rocketup'):
        y = 770 - (max(0, t - .5) ** 2) * (120 if kind == 'launchup' else 26); x = 540
        if t > .3: place(ctx, 'flame', x, y + 460, 1.0 + .12 * math.sin(t * 30))
        place(ctx, 'rocket', x + math.sin(t * 30) * 2, y, .95)
        if kind == 'launchup': [P3puff(ctx, 540 + math.cos(a) * 330 * min(1, t), 1230 + math.sin(a) * 60, 110 + 60 * min(1, t)) for a in [i * .7 for i in range(9)]] if t > .3 else None
    elif kind == 'rocketzap':
        particles(ctx, 'rocketup', t); q = t % 1.6
        if q < .35:
            ctx.set_source_rgba(.9, .94, 1, .3); ctx.paint(); rr = random.Random(int(t / 1.6)); p = [(540 + rr.uniform(-80, 80), yy) for yy in range(0, 520, 90)] + [(540, 500)]
            for w_, c in ((30, '#a8b8ff'), (12, '#ffffff')): ctx.move_to(*p[0]); [ctx.line_to(*k) for k in p[1:]]; ctx.set_source_rgb(*C(c)); ctx.set_line_width(w_); ctx.stroke()
    elif kind == 'pineapple': place(ctx, 'pineapple', 540, 800, 1.5, math.sin(t) * .03)
    elif kind == 'lobsters': [place(ctx, 'livelob', x, y, s, math.sin(t * 2 + x) * .06 + a) for x, y, s, a in ((230, 1070, .9, -.2), (820, 1060, .9, .3), (520, 1130, 1.1, .05), (170, 1300, .8, .5), (880, 1310, .85, -.4))]
    elif kind == 'lobster': place(ctx, 'lobster', 540, 860, 1.7, math.sin(t * 2) * .04)
    elif kind == 'popsicles': [place(ctx, 'popsicle', r.uniform(80, W - 80), (r.uniform(-300, H) + t * r.uniform(200, 380)) % (H + 500) - 250, r.uniform(.5, .8), math.sin(t + i) * .5) for i in range(11)]
    elif kind == 'popsicle': place(ctx, 'popsicle', 540, 800, 1.6, math.sin(t * 1.5) * .06)
    elif kind == 'moth': place(ctx, 'moth', 540 + math.sin(t * 1.4) * 220, 640 + math.sin(t * 2.3) * 120, .9 + .06 * math.sin(t * 16), math.sin(t * 1.7) * .3)
    elif kind == 'mothbig': place(ctx, 'moth', 540, 760, 1.9)
    elif kind == 'micro': place(ctx, 'micro', 540, 840, 1.1)
    elif kind == 'slinky': u = (t * .8) % 1; place(ctx, 'slinky', 260 + ((t * .8) % 3) * 220, 760 + ((t * .8) % 3) * 130 - math.sin(u * math.pi) * 60, .9, u * .5)
    elif kind == 'doh': [place(ctx, f'doh{i + 1}', 190 + i * 235, 1010, 1.0) for i in range(4)]
    elif kind == 'popcorn':
        for i in range(34): v = r.uniform(700, 1300); a = r.uniform(-1.9, -1.2); tt = (t + i * .11) % 1.9; x = 540 + math.cos(a) * v * tt; y = 1000 + math.sin(a) * v * tt + 900 * tt * tt; [soft(ctx, ell(x + dx, y + dy, 17, 16), c, 1, 2) for dx, dy, c in ((0, 0, INKC), (-9, -5, '#fff8e0'), (9, -5, '#fff8e0'), (0, 7, '#ffe49a'))]
    else: _p9(ctx, kind, t)
def P3puff(ctx, x, y, s):
    import paint3 as P3; P3.puff(ctx, x, y, s, '#f4f0fa', '#a89ac8', .95)
PT.particles = particles
