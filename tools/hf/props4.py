"""Props for the batch 209 to 220: whale, blubber, lighthouse, grave, toilet, levers, rats, stamp, rising water, glass cracks, auction sign."""
import math, random
from rig import cel, flat, line, curve, P, jag, ellipse_path as E_, INK
from draw import poly_path
import scene as S
def whale(ctx, t, o):
    b = math.sin(t * 1.4) * 4
    cel(ctx, P(('M', 420, 20), ('C', 520, -40, 560, -150, 640, -190), ('C', 610, -110, 640, -60, 720, -50), ('C', 640, 10, 560, 60, 440, 70), ('Z',)), '#6a7488', light=(6, -14), lw=9)
    cel(ctx, P(('M', -520, 60), ('C', -540, -190 + b, -380, -290 + b, -160, -280 + b), ('C', 120, -270 + b, 340, -140, 470, 0), ('C', 500, 60, 440, 96, 300, 104), ('L', -440, 110), ('C', -500, 108, -518, 90, -520, 60), ('Z',)), '#7e889c', light=(14, -26), lw=11)
    flat(ctx, P(('M', -512, 40), ('C', -380, 20, -240, 34, -150, 66), ('C', -240, 110, -400, 112, -470, 108), ('C', -500, 104, -514, 84, -512, 40), ('Z',)), '#c8ccd8', lw=6)
    for i in range(6): line(ctx, [(-440 + i * 44, 44), (-430 + i * 44, 66)], lw=6, c='#f8f4ea')
    cel(ctx, P(('M', -60, 70), ('C', -20, 120, 60, 170, 120, 150), ('C', 100, 110, 60, 70, 30, 50), ('Z',)), '#6a7488', light=(4, -6), lw=8)
    for q in (-1, 1): line(ctx, [(-190 - 22, -20 - 22 * q), (-190 + 22, -20 + 22 * q)], lw=11)
    for i in range(5): flat(ctx, E_(-120 + i * 90, -190 + i * i * 9, 14 + i % 2 * 8, 9), '#6a7488', ink=False)
    if o.get('tnt'):
        for i in range(7):
            x = -330 + i * 100; cel(ctx, poly_path([(x - 26, 40), (x + 26, 40), (x + 26, 130), (x - 26, 130)]), '#d8404a', light=(6, 0), lw=7); S.text(ctx, 'TNT', x, 98, 26, '#fff6e0', 'Bangers', stroke=0, shadow=False)
            f = math.sin(t * 20 + i) * 6; curve(ctx, (x, 40), (x + 6, 20), (x + 16, 14), (x + 22, 0), lw=6); flat(ctx, E_(x + 24, -6, 13 + f, 15 + f), '#ffcd3a', lw=5)
def chunks(ctx, t, o):
    r = random.Random(o.get('seed', 3)); n = o.get('n', 26); v = o.get('v', 700)
    for i in range(n):
        x = r.uniform(-560, 560); y = (r.uniform(0, 2000) + t * v * r.uniform(.7, 1.3)) % 2000 - 1000; s = r.uniform(.5, 1.6); ctx.save(); ctx.translate(x, y); ctx.rotate(t * r.uniform(-5, 5) + i); ctx.scale(s, s)
        cel(ctx, P(('M', -44, -20), ('C', -30, -50, 30, -46, 46, -14), ('C', 56, 20, 20, 44, -10, 36), ('C', -46, 34, -58, 6, -44, -20), ('Z',)), ('#e8a0a4', '#8a94a8', '#f0c0b8')[i % 3], light=(5, -7), lw=7); ctx.restore()
def lighthouse(ctx, t, o):
    if o.get('on'):
        a = math.sin(t * .9) * .5
        for q in (-1, 1): ctx.save(); ctx.translate(0, -640); ctx.rotate(a * q); P(('M', 0, 0), ('L', q * 900, -150), ('L', q * 900, 150), ('Z',))(ctx); ctx.set_source_rgba(1, .93, .6, .34); ctx.fill(); ctx.restore()
    cel(ctx, P(('M', -420, 90), ('C', -330, -40, -180, -20, -130, -60), ('L', 140, -60), ('C', 220, -10, 330, -30, 430, 90), ('Z',)), '#6a6478', light=(12, -14), lw=10)
    cel(ctx, poly_path([(-120, -50), (-84, -540), (84, -540), (120, -50)]), '#f4efe4', light=(26, 0), lw=10)
    for y in (() if o.get('plain', 0) else (-140, -330)): k = lambda yy: 120 - (yy + 50) / -490 * 36; flat(ctx, poly_path([(-k(y), y), (k(y), y), (k(y - 80), y - 80), (-k(y - 80), y - 80)]), '#c8404a', lw=6)
    cel(ctx, poly_path([(-120, -540), (120, -540), (120, -570), (-120, -570)]), '#4a4458', lw=8)
    cel(ctx, poly_path([(-70, -570), (70, -570), (70, -700), (-70, -700)]), '#ffe89a' if o.get('on') else '#3a4a68', lw=9)
    for x in (-24, 24): line(ctx, [(x, -570), (x, -700)], lw=7)
    cel(ctx, P(('M', -96, -700), ('Q', 0, -830, 96, -700), ('Z',)), '#c8404a', light=(10, -8), lw=9); cel(ctx, poly_path([(-34, -50), (-34, -130), (34, -130), (34, -50)]), '#5a3a2a', lw=7)
def grave(ctx, t, o):
    cel(ctx, E_(0, 14, 250, 46), '#5a4a3a', lw=8)
    cel(ctx, P(('M', -150, 10), ('L', -150, -300), ('C', -150, -440, 150, -440, 150, -300), ('L', 150, 10), ('Z',)), '#a8a4b4', light=(20, -10), lw=11)
    for i, l in enumerate(o.get('txt', 'MERCY').split('/')): S.text(ctx, l, 0, -250 + i * 74, 62, '#4a4458', 'Bangers', stroke=0, shadow=False)
    line(ctx, [(70, -360), (50, -310), (84, -280)], lw=6, c='#6a6478')
    for x in (-190, -160, 170, 200): curve(ctx, (x, 20), (x - 6, -20), (x + 6, -40), (x + math.sin(t * 2 + x) * 8, -70), lw=9, c='#6a8a4a')
def toilet(ctx, t, o):
    j = math.sin(t * 40) * o.get('shake', 0); ctx.translate(j, 0)
    for i, c in enumerate(('#c8404a', '#e0a83a', '#4a8a5a')):   # far too many valves
        x = -190 + i * 190; line(ctx, [(x, -640), (x, -400)], lw=34); line(ctx, [(x, -640), (x, -400)], lw=20, c='#9aa4b4'); ctx.save(); ctx.translate(x, -520); ctx.rotate(t * (1.5 if o.get('spin') == i else 0) * 4); cel(ctx, E_(0, 0, 66, 66), c, light=(5, -6), lw=8); flat(ctx, E_(0, 0, 34, 34), '#e8e4dc', lw=6); line(ctx, [(-60, 0), (60, 0)], lw=11); line(ctx, [(0, -60), (0, 60)], lw=11); ctx.restore()
    cel(ctx, poly_path([(-150, -400), (150, -400), (140, -210), (-140, -210)]), '#eef2f4', light=(20, -4), lw=10)
    cel(ctx, P(('M', -190, -190), ('L', 190, -190), ('C', 180, -40, 110, 10, 80, 40), ('L', 100, 130), ('L', -100, 130), ('L', -80, 40), ('C', -110, 10, -180, -40, -190, -190), ('Z',)), '#f8fafa', light=(20, -8), lw=10); cel(ctx, E_(0, -196, 206, 44), '#dfe6ea', lw=9); flat(ctx, E_(0, -194, 150, 27), '#4aa0d8', lw=6)
    if o.get('burst'):
        for i in range(26):
            q = (t * 1.6 + i * .13) % 1; a = -math.pi / 2 + (i * 37 % 23 / 23 - .5) * 1.7; flat(ctx, E_(math.cos(a) * 640 * q, -200 + math.sin(a) * 760 * q + 620 * q * q, 24 * (1.2 - q), 30 * (1.2 - q)), ('#6ac0ec', '#a8e0f8')[i % 2], lw=5)
def levers(ctx, t, o):
    cel(ctx, poly_path([(-260, 40), (260, 40), (230, -60), (-230, -60)]), '#4a4458', light=(8, -6), lw=9)
    for i in range(4):
        x = -165 + i * 110; a = math.sin(t * 3 + i * 1.8) * .35 if o.get('go') else (-.25 if i % 2 else .2); ctx.save(); ctx.translate(x, -40); ctx.rotate(a); line(ctx, [(0, 0), (0, -290)], lw=30); line(ctx, [(0, 0), (0, -290)], lw=16, c='#b8c0cc'); cel(ctx, E_(0, -300, 32, 32), ('#d8404a', '#e8b83a', '#4a9a5a', '#4a7ac8')[i], light=(4, -5), lw=8); ctx.restore()
def rats(ctx, t, o):
    n = o.get('n', 4); run = o.get('run', 0); r = random.Random(o.get('seed', 1))
    for i in range(n):
        x = (r.uniform(-560, 560) + t * run * r.uniform(.7, 1.2) + 640) % 1280 - 640 if run else (i - (n - 1) / 2) * o.get('gap', 230); y = (i % 3) * 96 - 60; h = abs(math.sin(t * 11 + i * 1.3)) * (26 if run else 6); c = ('#8a8494', '#a08a78', '#74788c')[i % 3]
        ctx.save(); ctx.translate(x, y - h); ctx.scale(o.get('s', 1), o.get('s', 1))
        if o.get('tail', 0): curve(ctx, (-90, 20), (-150, 40), (-170, -40 + math.sin(t * 6 + i) * 20), (-230, -10), lw=20); curve(ctx, (-90, 20), (-150, 40), (-170, -40 + math.sin(t * 6 + i) * 20), (-230, -10), lw=11, c='#e8a0a0')
        else: cel(ctx, poly_path([(-104, 2), (-70, -8), (-70, 30), (-104, 24)]), '#fff6e8', lw=6); line(ctx, [(-98, 4), (-78, 24)], lw=5, c='#d8404a')
        for q in (-40, 30): line(ctx, [(q, 40), (q + math.sin(t * 16 + q) * 14 * bool(run), 66)], lw=16)
        cel(ctx, P(('M', -92, 30), ('C', -96, -50, -10, -70, 40, -40), ('C', 90, -46, 130, -10, 140, 14), ('C', 120, 40, 60, 48, -30, 48), ('C', -70, 48, -90, 44, -92, 30), ('Z',)), c, light=(6, -9), lw=8); cel(ctx, E_(46, -50, 26, 28), '#e8a8a8', lw=7); flat(ctx, E_(84, -8, 10, 13), '#ffffff', lw=5); flat(ctx, E_(87, -6, 5, 7), INK, ink=False); flat(ctx, E_(142, 14, 9, 8), '#d8788a', lw=5); ctx.restore()
def stamp(ctx, t, o):
    ctx.rotate(-.08 + math.sin(t * 2) * .03); pts = []
    for (x0, y0), (x1, y1) in (((-210, -260), (210, -260)), ((210, -260), (210, 260)), ((210, 260), (-210, 260)), ((-210, 260), (-210, -260))):
        for i in range(8): u = i / 8; pts += [(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u), (x0 + (x1 - x0) * (u + .06) + (y1 - y0) / 520 * -16, y0 + (y1 - y0) * (u + .06) + (x1 - x0) / 420 * 16)]
    cel(ctx, poly_path(pts), '#fff8ea', lw=9); flat(ctx, poly_path([(-160, -210), (160, -210), (160, 210), (-160, 210)]), '#c8404a', lw=7); S.text(ctx, o.get('txt', '15¢'), 0, 40, 170, '#fff8ea', 'Bangers', stroke=0, shadow=False); S.text(ctx, 'U.S. MAIL', 0, 170, 56, '#ffe0a0', 'Bangers', stroke=0, shadow=False)
def water(ctx, t, o):
    y = -min(o.get('max', 700), t * o.get('v', 160)); pts = [(x, y + math.sin(x * .012 + t * 4) * 18) for x in range(-700, 701, 50)]
    P(('M', -700, 900), ('L', *pts[0]), *jag(pts, 0) if False else [('L', *q) for q in pts], ('L', 700, 900), ('Z',))(ctx); ctx.set_source_rgba(.28, .62, .86, .72); ctx.fill(); line(ctx, pts, lw=12, c='#d8f2fc')
def cracks(ctx, t, o):
    r = random.Random(4)
    for i in range(9):
        a = i / 9 * 6.283 + .3; x = y = 0; q = [(0, 0)]
        for k in range(5): d = r.uniform(50, 105); a += r.uniform(-.4, .4); x += math.cos(a) * d; y += math.sin(a) * d; q.append((x, y))
        m = max(2, int(min(1, t * o.get('v', 3)) * 5) + 1); line(ctx, q[:m], lw=15, c='#3a5a78'); line(ctx, q[:m], lw=7, c='#ffffff')
def sign(ctx, t, o):
    ctx.rotate(math.sin(t * 2.2) * .04); line(ctx, [(0, 0), (0, 460)], lw=34); line(ctx, [(0, 0), (0, 460)], lw=20, c='#a8703e'); cel(ctx, poly_path([(-250, -150), (250, -150), (250, 120), (-250, 120)]), o.get('c', '#fff2d0'), light=(10, -8), lw=11)
    for i, l in enumerate(o.get('txt', 'FOR SALE').split('/')): S.text(ctx, l, 0, -30 + i * 104, o.get('size', 104), '#c8303a', 'Bangers', stroke=0, shadow=False)
def coal(ctx, t, o): pass
P4 = dict(whale=whale, chunks=chunks, lighthouse=lighthouse, grave=grave, toilet=toilet, levers=levers, rats=rats, stamp=stamp, water=water, cracks=cracks, sign=sign)
