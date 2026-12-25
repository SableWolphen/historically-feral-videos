"""Accuracy pass: a plain museum hall, a log cabin, a radar scope with no map, real flags (added to paint9.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint9 as P9
from paint import *
from paint2 import BGS
from paint3 import rect, poly, tree
def bg_hall(ctx):
    grad(ctx, (0, '#f4ead8'), (.6, '#dcc4a8'), (1, '#6a4860')); glow(ctx, 540, 420, 620, '#fff8dc', .7)
    shape(ctx, rect(360, 240, 360, 560), '#a8d4f0', [(ell(540, 760, 180, 70), '#e8f0c8', .8, 30)], 9); [shape(ctx, rect(*q), '#fff8ec', [], 4) for q in ((534, 240, 14, 560), (360, 420, 360, 12), (360, 600, 360, 12))]
    for x in (110, 970): shape(ctx, rect(x - 74, 60, 148, 1130), '#fffaf0', [(ell(x - 66, 620, 40, 580), '#a888a8', .75, 26), (ell(x + 40, 600, 14, 520), '#ffffff', .8, 10)], 5); shape(ctx, rect(x - 96, 40, 192, 50), '#f0e0c8', [], 5); shape(ctx, rect(x - 96, 1170, 192, 50), '#f0e0c8', [], 5)
    for x, k in ((250, '#c87848'), (830, '#5a8a9a')): shape(ctx, rect(x - 54, 980, 108, 240), '#efe0cc', [(ell(x - 44, 1100, 24, 120), '#8a6a90', .7, 14)], 5); shape(ctx, fur([(x - 30, 980), (x - 58, 900), (x - 26, 840), (x - 30, 800), (x + 30, 800), (x + 26, 840), (x + 58, 900), (x + 30, 980)]), k, [(ell(x - 40, 910, 20, 70), '#2a1040', .7, 12), (ell(x + 24, 890, 8, 30), '#ffffff', .7, 5)], 6)
    grad_floor(ctx, '#c8a488', '#5a3858', 1215)
def bg_logs(ctx):
    grad(ctx, (0, '#5a3430'), (1, '#2c1828')); r = random.Random(3)
    for y in range(0, 1260, 96): shape(ctx, rect(-20, y, 1120, 90), r.choice(('#a86c44', '#9a603c', '#b0764c')), [(ell(540, y + 90, 620, 22), '#34142c', .75, 14), (ell(540, y + 12, 600, 9), '#f0b888', .5, 7)], 5); [tline(ctx, [(x, y + 46), (x + 40, y + 42), (x + 90, y + 48)], 4, '#6a3c30') for x in (r.uniform(0, 400), r.uniform(500, 960))]
    shape(ctx, rect(640, 300, 260, 260), '#5a3428', [], 6); ctx.save(); ctx.rectangle(662, 322, 216, 216); ctx.clip(); grad(ctx, (0, '#3a4a8a'), (1, '#8a7ab0'), y0=322, y1=538); tree(ctx, 720, 560, 170, '#3a5a6a', '#181c44', '#7a9ab8', 2); tree(ctx, 830, 570, 210, '#3a5a6a', '#181c44', '#7a9ab8', 5); ctx.restore(); [shape(ctx, rect(*q), '#5a3428', [], 0) for q in ((762, 316, 14, 230), (656, 424, 230, 14))]
    glow(ctx, 260, 900, 520, '#ffb050', .7); shape(ctx, rect(228, 960, 64, 120), '#fff0d0', [(ell(236, 1030, 14, 60), '#c08a60', .7, 9)], 5); shape(ctx, lock(260, 960, 262, 880, 30, 0), '#ffc850', [(ell(260, 940, 8, 14), '#fff8d0', .9, 4)], 4); shape(ctx, rect(150, 1078, 220, 30), '#8a5038', [], 5); grad_floor(ctx, '#8a5440', '#2c1428', 1260)
def bg_scope(ctx):
    grad(ctx, (0, '#10203c'), (.6, '#28486c'), (1, '#0e1430')); shape(ctx, ell(540, 560, 400, 400), '#0c3444', [(ell(540, 560, 300, 300), '#1f8a80', .6, 80)], 16)
    for r_ in (110, 210, 310): ctx.new_sub_path(); ctx.arc(540, 560, r_, 0, 7); ctx.set_source_rgba(.5, 1, .85, .4); ctx.set_line_width(4); ctx.stroke()
    [tline(ctx, [(540 - math.cos(a) * 384, 560 - math.sin(a) * 384), (540, 560), (540 + math.cos(a) * 384, 560 + math.sin(a) * 384)], 3, '#4ab8a0') for a in (0, 1.57)]; [glow(ctx, 540 + math.cos(-.8 + i * .05) * 190, 560 + math.sin(-.8 + i * .05) * 190, 120, '#80ffd0', .14) for i in range(12)]; tline(ctx, [(540, 560), (675, 420), (812, 280)], 8, '#a8ffe0'); [(glow(ctx, x, y, 44, '#c0ffe8', .8), fill(ctx, ell(x, y, 10, 10), '#f0fff8')) for x, y in ((640, 380), (420, 660), (700, 640))]
    shape(ctx, rect(-20, 1060, 1120, 200), '#3c5480', [(ell(540, 1260, 600, 50), '#101838', .8, 34), (ell(540, 1066, 560, 12), '#b0d8ff', .7, 10)], 6); r = random.Random(2)
    for i in range(23): c = r.choice(('#ff6a5a', '#ffd060', '#7affc8', '#e8ecff')); fill(ctx, ell(36 + i * 46, 1130, 11, 11), c)
    grad_floor(ctx, '#24345c', '#0a0c22', 1260)
BGS.update(hall=(bg_hall, 'day'), logs=(bg_logs, 'fire'), scope=(bg_scope, 'day'))
_hh = PT.held
def held(ctx, what):
    if not what.startswith('flag') or what == 'flag': return _hh(ctx, what)
    tline(ctx, [(0, 120), (2, -80), (0, -300)], 22, INKC); tline(ctx, [(0, 116), (2, -80), (0, -296)], 11, '#c89a64'); x, y, w, h = 8, -296, 250, 160; R = lambda *q: shape(ctx, rect(*q[:4]), q[4], [], 0)
    base = dict(flagca='#ffffff', flagdk='#d0303c', flagrose='#ff8a30', flagsea='#d8303c')[what]; shape(ctx, rect(x, y, w, h), base, [], 6)
    if what == 'flagca':
        R(x, y, 64, h, '#d8303c'); R(x + w - 64, y, 64, h, '#d8303c'); lx, ly = x + w / 2, y + h / 2 + 4; pts = [(0, -56), (11, -34), (24, -40), (19, -10), (36, -26), (40, -15), (56, -18), (47, 3), (54, 10), (24, 32), (27, 42), (3, 38), (3, 60)]; shape(ctx, poly(*[(lx + a, ly + b) for a, b in pts] + [(lx - a, ly + b) for a, b in pts[::-1]]), '#d8303c', [], 0)
    elif what == 'flagdk': R(x + 72, y, 28, h, '#ffffff'); R(x, y + 66, w, 28, '#ffffff')
    elif what == 'flagrose': [shape(ctx, ell(x + 125 + math.cos(a) * 26, y + 80 + math.sin(a) * 26, 22, 22), '#d8304a', [], 3) for a in (0, 1.26, 2.5, 3.8, 5.0)]; shape(ctx, ell(x + 125, y + 80, 14, 14), '#ffd060', [], 3)
    elif what == 'flagsea': shape(ctx, poly((x, y + h), (x + w, y), (x + w, y + h)), '#2a2438', [], 0); shape(ctx, poly((x, y + h - 26), (x + w - 40, y), (x + w, y), (x + w, y + 26), (x + 40, y + h), (x, y + h)), '#ffffff', [], 0)
    ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*C(INKC) if isinstance(INKC, str) else INKC); ctx.set_line_width(7); ctx.stroke()
PT.held = held

# ---------------- period-correct vehicles and hand props
from paint2 import sprite
from paint3 import place, SPR, soft_wave
import paint3 as P3
def _galley(c, sail='#f4e4c8', stripe='#c8404a', prow=False):
    c.translate(450, 520); tline(c, [(0, 20), (2, -220), (0, -440)], 24, INKC); tline(c, [(0, 20), (2, -220), (0, -440)], 13, '#8a5a44'); tline(c, [(-230, -400), (0, -412), (230, -400)], 18, INKC); tline(c, [(-230, -400), (0, -412), (230, -400)], 9, '#8a5a44')
    P = lambda q: (q.move_to(-220, -396), q.line_to(220, -396), q.curve_to(250, -280, 244, -170, 214, -110), q.curve_to(80, -150, -80, -150, -214, -110), q.curve_to(-180, -190, -180, -290, -220, -396), q.close_path())
    c.save(); P(c); c.clip(); c.set_source_rgb(*C(sail)); c.paint(); [(c.rectangle(-260 + i * 106, -440, 53, 400), c.set_source_rgb(*C(stripe)), c.fill()) for i in range(5)] if stripe else None; soft(c, ell(-150, -200, 100, 170), '#4a2a68', .4, 34); c.restore(); P(c); c.set_source_rgb(*C(INKC) if isinstance(INKC, str) else INKC); c.set_line_width(7); c.stroke()
    [tline(c, [(x, 40), (x - 40, 120), (x - 76, 190)], 11, '#5a3430') for x in range(-250, 290, 62)]
    shape(c, fur([(-400, -120), (-370, -20), (-260, 10), (270, 10), (380, -30), (420, -130), (400, 20), (300, 110), (-280, 110), (-390, 30)]), '#a8683c', [(ell(0, 110, 360, 50), '#34122c', .8, 30), (ell(0, 20, 300, 10), '#f0c080', .7, 7)], 9); [tline(c, [(-360 + y, y), (0, y + 24), (360 - y, y)], 5, '#6a3a2c') for y in (30, 58)]
    if prow: tline(c, [(410, -110), (440, -170), (410, -214)], 34, INKC); tline(c, [(410, -110), (440, -170), (410, -214)], 22, '#a8683c'); shape(c, ell(404, -218, 26, 22), '#a8683c', [], 6); [shape(c, ell(x, 26, 32, 32), k, [(ell(x - 8, 36, 18, 14), '#1a0a30', .5, 7)], 6) for x, k in zip(range(-240, 280, 68), ('#c8404a', '#e0b048', '#3f78a8') * 3)]
def _steamer(c):
    c.translate(450, 420); [(shape(c, rect(x - 32, -330, 64, 210), '#e0a848', [(ell(x - 24, -220, 14, 100), '#5a2430', .7, 10)], 7), shape(c, rect(x - 32, -330, 64, 36), '#3a2c4c', [], 5)) for x in (-130, 10, 150)]; [tline(c, [(x, -120), (x + 1, -300), (x, -400)], 11, INKC) for x in (-270, 290)]; shape(c, rect(-250, -150, 520, 90), '#fff4e4', [(ell(0, -60, 260, 20), '#8a6a90', .6, 12)], 7); [shape(c, rect(x, -126, 24, 30), '#4a5a88', [], 3) for x in range(-226, 250, 50)]
    shape(c, fur([(-400, -80), (-370, 40), (-300, 120), (330, 120), (410, -90), (200, -60), (-200, -60)]), '#3a3458', [(ell(0, 120, 380, 50), '#0c0824', .8, 30), (ell(0, -40, 340, 9), '#e8d0b0', .8, 6)], 9); [shape(c, ell(x, 10, 11, 11), '#ffe49a', [], 4) for x in range(-300, 320, 56)]
def _bomber(c):
    c.translate(400, 190); shape(c, fur([(-340, -6), (-300, -44), (190, -60), (330, -10), (240, 40), (-220, 26)]), '#5a6a70', [(ell(0, 40, 320, 34), '#141a34', .8, 24)], 8); shape(c, fur([(-340, -20), (-370, -120), (-310, -124), (-250, -36)]), '#6a7a7c', [], 7); shape(c, poly((-70, 0), (-150, 120), (-60, 126), (90, 0)), '#6a7a7c', [(ell(-70, 110, 60, 30), '#141a34', .7, 14)], 7); shape(c, ell(268, -20, 52, 28), '#a8e0f8', [], 6); [tline(c, [(q, -46), (q + 4, -20), (q, 12)], 5, INKC) for q in (246, 276)]
    for x, y in ((50, -58), (86, 40)): shape(c, fur([(x - 60, y - 20), (x + 30, y - 24), (x + 46, y), (x + 30, y + 24), (x - 60, y + 18)]), '#4a5860', [], 6); c.save(); c.translate(x + 50, y); ell(0, 0, 9, 74)(c); c.set_source_rgba(.9, .92, 1, .45); c.fill(); c.restore(); shape(c, ell(x + 50, y, 10, 12), '#e0b048', [], 4)
def _oldcar(c):
    c.translate(300, 190); shape(c, rect(-150, -150, 220, 24), '#3a2c4c', [], 7); [tline(c, [(x, -128), (x + 1, -80), (x, -20)], 9, INKC) for x in (-140, -40, 60)]; shape(c, fur([(-220, -30), (-190, -56), (70, -56), (90, -20), (230, -24), (244, 50), (-220, 50)]), '#c83c40', [(ell(0, 50, 250, 30), '#4a0a30', .8, 20), (ell(-60, -46, 120, 9), '#ffb8a8', .7, 6)], 8); shape(c, ell(250, 0, 20, 24), '#fff0a0', [], 6); tline(c, [(-240, 56), (0, 62), (250, 54)], 14, INKC)
    for x in (-150, 170): shape(c, ell(x, 72, 62, 62), '#3a2c4c', [], 7); shape(c, ell(x, 72, 44, 44), '#e8dcc0', [], 5); [tline(c, [(x - math.cos(a) * 42, 72 - math.sin(a) * 42), (x, 72), (x + math.cos(a) * 42, 72 + math.sin(a) * 42)], 5, '#8a5a44') for a in (0, .8, 1.57, 2.36)]; shape(c, ell(x, 72, 10, 10), '#e0b048', [], 4)
SPR.update(rgalley=(900, 760, lambda c: _galley(c)), longship=(900, 760, lambda c: _galley(c, '#f4ecdc', '#c8404a', True)), steamer=(900, 600, _steamer), bomber=(800, 360, _bomber), oldcar=(600, 340, _oldcar))
_pb = PT.particles
def particles(ctx, kind, t):
    if kind in ('galley', 'longship', 'steamer'):
        n = 'rgalley' if kind == 'galley' else kind; y = dict(galley=870, longship=870, steamer=960)[kind]
        if kind == 'steamer': [P3.puff(ctx, 540 - i * 60 - (t * 40) % 60, 560 - i * 34, 50 + i * 14, '#d8d0e0', '#7a6a98', max(0, .9 - i * .13)) for i in range(6)]
        place(ctx, n, 540 + t * 6, y + math.sin(t * 1.5) * 10, 1.05, math.sin(t * 1.1) * .03); soft_wave(ctx, 1080, t)
    elif kind == 'galleydeep': place(ctx, 'rgalley', 540, 1160, .95, .16)
    elif kind == 'bombers': [place(ctx, 'bomber', (i * 420 + t * 120) % 1500 - 260, y + math.sin(t * 1.6 + i) * 12, s, -.03) for i, (y, s) in enumerate(((440, .55), (640, .8), (880, .6)))]
    elif kind == 'oldcars': place(ctx, 'oldcar', (t * 170) % 1700 - 300, 1200 + math.sin(t * 18) * 2, 1.0)
    elif kind == 'claw':
        u = min(1, t / 2.2); ctx.save(); ctx.rectangle(0, 0, W, 1240); ctx.clip(); place(ctx, 'rgalley', 700, 1100 - 170 * u, .6, -.55 * u); ctx.restore(); place(ctx, 'claw', 430, 860, 1.0); soft_wave(ctx, 1240, t)
    else: _pb(ctx, kind, t)
PT.particles = particles
_hh2 = PT.held
def held(ctx, what):
    if what == 'pail': shape(ctx, poly((-84, -120), (84, -120), (62, 50), (-62, 50)), '#a8b0c4', [(ell(-60, -20, 30, 90), '#3a3a6c', .7, 16), (ell(34, -40, 12, 70), '#ffffff', .8, 8)], 6); shape(ctx, ell(0, -120, 84, 20), '#e8ecf8', [], 5.5); tline(ctx, [(-82, -122), (0, -240), (82, -122)], 9, INKC); tline(ctx, [(-76, -60), (0, -50), (76, -60)], 7, '#5a5a88')
    elif what == 'coffee':
        tline(ctx, [(50, -90), (104, -76), (96, -20), (46, -6)], 24, INKC); tline(ctx, [(50, -90), (104, -76), (96, -20), (46, -6)], 12, '#f4ecdc'); shape(ctx, fur([(-64, -120), (64, -120), (56, 0), (0, 26), (-56, 0)]), '#f4ecdc', [(ell(-50, -40, 24, 70), '#8a6a90', .6, 14)], 6); shape(ctx, ell(0, -118, 64, 17), '#5a3428', [(ell(12, -122, 26, 5), '#c88a5c', .8, 4)], 5.5); [tline(ctx, [(x, -150), (x + 14, -186), (x, -220)], 7, '#ffffff') for x in (-24, 20)]
    elif what == 'camera': shape(ctx, rect(-84, -130, 150, 130), '#4a3a4c', [(ell(-60, -60, 40, 60), '#120c28', .7, 16)], 6); shape(ctx, rect(66, -110, 34, 90), '#8a5a44', [], 5); shape(ctx, ell(106, -66, 16, 38), '#a8d8f0', [], 6); shape(ctx, rect(-30, -150, 50, 22), '#8a5a44', [], 5)
    else: _hh2(ctx, what)
PT.held = held
# the study window now looks out on summer trees unless a story asks for snow
_study, _school = BGS['study'], BGS['school']
def summer(fn):
    def f(ctx):
        g = fn.__globals__; old = g['pine']; g['pine'] = lambda c, x, y, h, *a, **k: tree(c, x, y - 40, h * 1.05, seed=int(x) % 7); s0 = g['soft']; g['soft'] = lambda c, p, col_, a, b, *r, **k: s0(c, p, '#8cc458' if col_ == '#ffffff' and a == 1 else col_, a, b, *r, **k)
        try: fn(ctx)
        finally: g['pine'] = old; g['soft'] = s0
    return f
def bg_oldoffice(ctx):   # writing desk in front of a plain wall, for stories before skyscrapers
    grad(ctx, (0, '#c8b088'), (.6, '#a07c60'), (1, '#4a3048')); [shape(ctx, rect(x, 180, 200, 620), '#b08a68', [(ell(x + 14, 500, 24, 300), '#4a2840', .55, 18)], 5) for x in (60, 310, 570, 820)]; shape(ctx, rect(330, 260, 420, 320), '#8a5a3c', [], 6); shape(ctx, rect(356, 286, 368, 268), '#a8c0a8', [(ell(540, 540, 180, 60), '#3a5a5c', .7, 26), (ell(480, 330, 120, 40), '#f4f0d0', .7, 20)], 4)
    shape(ctx, rect(-20, 1050, 1120, 220), '#8a5038', [(ell(540, 1270, 600, 60), '#34142c', .8, 36), (ell(540, 1058, 560, 12), '#ffc090', .7, 10)], 6); shape(ctx, rect(140, 900, 70, 150), '#5a78b8', [(ell(150, 980, 14, 70), '#141c4c', .7, 9)], 5); [shape(ctx, lock(176, 900, 176 + q, 760, 26, .1), '#fff8e8', [], 4) for q in (-50, 44)]; [shape(ctx, rect(790, 1000 - i * 34, 210, 34), k, [], 5) for i, k in enumerate(('#a83c44', '#3f6a88', '#c8983c'))]; grad_floor(ctx, '#6a4448', '#241430', 1270); glow(ctx, 540, 460, 620, '#ffe8b0', .4)
BGS.update(study=(summer(_study[0]), _study[1]), school=(summer(_school[0]), _school[1]), oldoffice=(bg_oldoffice, 'fire'))
_hh3 = PT.held
def held(ctx, what):
    if what != 'lantern': return _hh3(ctx, what)
    glow(ctx, 0, -110, 190, '#ffc860', .7); tline(ctx, [(-56, -190), (0, -270), (56, -190)], 11, INKC); shape(ctx, poly((-54, -196), (0, -230), (54, -196)), '#5a5a78', [], 6); shape(ctx, rect(-50, -196, 100, 160), '#ffe8a0', [(ell(0, -90, 40, 50), '#ffa040', .7, 16)], 6); shape(ctx, lock(0, -50, 4, -150, 34, 0), '#ff9030', [(ell(0, -76, 9, 20), '#fff8d0', .95, 5)], 3); [tline(ctx, [(x, -196), (x + 1, -110), (x, -36)], 8, '#5a5a78') for x in (-50, 0, 50)]; shape(ctx, rect(-62, -38, 124, 30), '#5a5a78', [], 6)
PT.held = held
