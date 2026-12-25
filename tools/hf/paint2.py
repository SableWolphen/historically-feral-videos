"""More painted animals, outfits, held things and backgrounds (added to paint.py)."""
import math, random, cairo
import paint as PT, brush as B
from paint import *
from paint import _dot
d = dict
SP.update({
 'husky':     d(fur='#7486b0', dk='#2f3a74', hi='#e0f0ff', light='#ffffff', ldk='#a8a8d8', hair='#5a6c9c', hdk='#26305e', hhi='#a8c4ec', mark='#46568a', nose='#26203c', inner='#ffb0c0', iris=('#0a2a6a', '#3a9af0', '#c8f4ff'), ear='pointy', sn=.96),
 'otter':     d(fur='#9a6a4c', dk='#4a2448', hi='#f0c8a0', light='#fbe8cc', ldk='#c08aa4', hair='#6a3c30', hdk='#341434', hhi='#c88a5c', mark='#6a4038', nose='#3a1a30', inner='#f0a090', iris=('#3a1a10', '#b86a2c', '#ffd88a'), ear='round', sn=.56),
 'retriever': d(fur='#eab45c', dk='#a04c50', hi='#fff0b8', light='#fff6e0', ldk='#d09ab0', hair='#d88a3c', hdk='#8a3448', hhi='#ffe09a', mark='#b8643c', nose='#3a1a30', inner='#ffb8a0', iris=('#4a200c', '#a85a24', '#ffc870'), ear='floppy', sn=.92),
 'cat':       d(fur='#a894c8', dk='#4a3484', hi='#f0e4ff', light='#fdf4ff', ldk='#b49cd8', hair='#6a4a9c', hdk='#301a5c', hhi='#c0a0ec', mark='#5c428c', nose='#e0708a', inner='#ffb4cc', iris=('#0a4a4a', '#2cc0a8', '#d0ffe0'), ear='pointy', sn=.46),
 'bear':      d(fur='#a8683c', dk='#542048', hi='#ffc890', light='#f8dcb4', ldk='#c48c98', hair='#7a4028', hdk='#3e1438', hhi='#d08850', mark='#6a3630', nose='#2e1428', inner='#f0a088', iris=('#2a1408', '#8a5020', '#ffc060'), ear='round', sn=.70),
 'mouse':     d(fur='#c8b4bc', dk='#6a4a80', hi='#fff0f4', light='#fff8f6', ldk='#c0a4cc', hair='#a08098', hdk='#543468', hhi='#e8d0dc', mark='#e8a0a8', nose='#e8708a', inner='#ffb0bc', iris=('#2a1a5a', '#6a6ae0', '#d8e0ff'), ear='big', sn=.52, thin=True),
 'hamster':   d(fur='#f0a850', dk='#a04850', hi='#fff0b0', light='#fff8ea', ldk='#d8a0b0', hair='#d07a34', hdk='#86303c', hhi='#ffd88a', mark='#c06c3c', nose='#e8788a', inner='#ffb8b0', iris=('#3a1810', '#8a4a2c', '#ffc890'), ear='round', sn=.40, thin=True),
 'boar':      d(fur='#8a6458', dk='#40204a', hi='#e0b8a0', light='#e8cdb8', ldk='#b08098', hair='#4a2c34', hdk='#220e28', hhi='#9a6a64', mark='#54343c', nose='#e88a90', inner='#e8948c', iris=('#4a1a08', '#d0782c', '#ffe08a'), ear='pointy', sn=.90, tusk=True, thin=True),
 'lion':      d(fur='#e8a848', dk='#943c48', hi='#fff0a8', light='#fff2d4', ldk='#d09aa0', hair='#b8502c', hdk='#5e1a3a', hhi='#f09a54', mark='#a8542c', nose='#5a2434', inner='#ffb090', iris=('#4a2a08', '#e0a024', '#fff09a'), ear='round', sn=.82, mane=True),
 'greyhound': d(fur='#a8a4bc', dk='#4a4070', hi='#f0f0ff', light='#f8f4fa', ldk='#b0a4c8', hair='#7a748c', hdk='#383052', hhi='#c4c0dc', mark='#5e5878', nose='#28203a', inner='#f0b0b8', iris=('#2a3a4a', '#6a9ab0', '#e0f8ff'), ear='floppy', sn=1.05),
 'rabbit':    d(fur='#e0c0a4', dk='#8a5880', hi='#fff4e0', light='#fffaf2', ldk='#c8a4c4', hair='#c09070', hdk='#6c3c5c', hhi='#f0d0b0', mark='#b88870', nose='#e87088', inner='#ffb4c0', iris=('#4a1a5a', '#a05ad0', '#f4d0ff'), ear='long', sn=.48),
})
_ear = PT.ear
def ear(ctx, P, far):
    k = P['ear']
    if k not in ('floppy', 'big', 'long'): return _ear(ctx, P, far)
    ctx.save()
    if k == 'big':
        ctx.translate(*((110, -200) if far else (-150, -180))); s = .82 if far else 1.0; ctx.scale(s * (.8 if far else 1), s); shape(ctx, ell(0, 0, 118, 122), P['fur'], [(ell(-70, 50, 70, 100), P['dk'], .75, 28), (ell(40, -80, 50, 24), P['hi'], .8, 16)], 6); shape(ctx, ell(4, 6, 82, 88), P['inner'], [(ell(-50, 20, 40, 80), '#a83a7a', .6, 22), (ell(30, 40, 30, 40), '#ffe0d8', .7, 18)], 4)
    elif k == 'long':
        ctx.translate(*((66, -150) if far else (-90, -140))); ctx.rotate(.16 if far else -.20); ctx.scale(.8 if far else 1, 1); shape(ctx, fur([(-54, 40), (-74, -120), (-52, -270), (0, -350), (46, -270), (66, -120), (54, 40), (0, 60)]), P['fur'], [(ell(-60, -80, 40, 240), P['dk'], .7, 26), (ell(40, -120, 16, 150), P['hi'], .7, 14)], 6); shape(ctx, fur([(-26, 20), (-40, -120), (-24, -240), (2, -296), (24, -240), (36, -120), (28, 20)]), P['inner'], [(ell(-30, -80, 20, 180), '#a83a7a', .6, 16)], 3.5)
    else:
        if far: ctx.translate(118, -130); ctx.scale(-.62, .9)
        else: ctx.translate(-120, -130)
        ctx.rotate(.10); shape(ctx, fur([(-10, -46), (40, -30), (44, 40), (30, 130), (-10, 214), (-70, 226), (-112, 160), (-112, 60), (-70, -20)], [(4, 6.4, 5, 24, .3)], 3), P['mark'], [(ell(-100, 130, 50, 120), P['dk'], .8, 26), (ell(-20, 20, 24, 70), P['hi'], .45, 20)], 6)
    ctx.restore()
PT.ear = ear
_head = PT.head
def head(ctx, P, ex='open', hat=None, blink=False, glasses=False):
    if P.get('mane'):
        for i in range(17): a = 1.0 + i * .27; r0, r1 = 150, 300 + 24 * (i % 2); hair(ctx, math.cos(a) * r0 - 30, math.sin(a) * r0 - 10, math.cos(a + .1) * r1 - 40, math.sin(a + .1) * r1, 62, .10, P['hair'], P['hdk'], P['hhi'])
    over = P['ear'] == 'floppy'
    if over: PT.ear, sv = (lambda c, p, f: ear(c, p, f) if f else None), PT.ear
    _head(ctx, P, ex, None if hat in HATS else hat, blink, glasses)
    if over: PT.ear = sv; ear(ctx, P, False)
    k = P['sn']; X = lambda x: 96 + (x - 96) * k
    if P.get('tusk'):
        for x in (150, 206): shape(ctx, lock(X(x), 108, X(x) + 16, 44, 22, -.2), '#fff4dc', [(ell(X(x), 104, 16, 14), '#c890a0', .7, 6)], 4.5)
    if hat in HATS: HATS[hat](ctx)
PT.head = head
_tail = PT.tail
def tail(ctx, P):
    if not P.get('thin') and not P.get('mane'): return _tail(ctx, P)
    p, _ = tube([(-100, 800), (-300, 830), (-400, 660), (-360, 480), (-430, 360)], [44, 40, 32, 24, 14]); shape(ctx, p, P['mark'] if P.get('thin') else P['fur'], [(ell(-330, 800, 160, 50), P['dk'], .7, 24)], 6)
    if P.get('mane'): shape(ctx, fur([(-430, 270), (-390, 330), (-400, 420), (-440, 440), (-480, 400), (-476, 320)], [(0, 6, 10, 22, .4)], 3), P['hair'], [(ell(-460, 390, 40, 60), P['hdk'], .8, 16)], 6)
PT.tail = tail

def h_puritan(ctx):
    ctx.save(); ctx.translate(-16, -150); ctx.rotate(-.05); c, k = '#3a3452', '#120e28'
    shape(ctx, lambda q: (q.move_to(-112, 0), q.line_to(-84, -240), q.curve_to(-30, -262, 40, -262, 82, -244), q.line_to(112, -16), q.close_path()), c, [(ell(-100, -110, 46, 150), k, .9, 28), (ell(60, -140, 22, 100), '#8c84c0', .7, 18)], 6.5)
    shape(ctx, lambda q: (q.move_to(-112, 0), q.line_to(-104, -62), q.curve_to(-30, -36, 50, -44, 104, -74), q.line_to(112, -16), q.close_path()), '#f0e2c4', [(ell(-90, -20, 50, 40), '#8a5a80', .7, 14)], 5); shape(ctx, lambda q: (q.move_to(2, -62), q.line_to(62, -68), q.line_to(66, -4), q.line_to(4, 2), q.close_path()), '#f0b43c', [(ell(10, -8, 24, 18), '#7a3010', .8, 8)], 5); ctx.rectangle(20, -48, 28, 30); ctx.set_source_rgb(*C(c)); ctx.fill()
    shape(ctx, lambda q: (q.move_to(-228, 20), q.curve_to(-110, -20, 110, -40, 226, -16), q.curve_to(250, 0, 230, 26, 200, 26), q.curve_to(90, 10, -90, 30, -190, 62), q.curve_to(-236, 66, -254, 34, -228, 20), q.close_path()), c, [(ell(-150, 50, 110, 22), k, .9, 14), (ell(110, -20, 90, 10), '#8c84c0', .8, 10)], 6.5); ctx.restore()
def h_crown(ctx):
    ctx.save(); ctx.translate(-14, -170); shape(ctx, lambda q: (q.move_to(-126, 10), q.line_to(-150, -130), q.line_to(-84, -66), q.line_to(-54, -170), q.line_to(0, -78), q.line_to(56, -170), q.line_to(86, -70), q.line_to(148, -138), q.line_to(126, -4), q.curve_to(50, -34, -50, -30, -126, 10), q.close_path()), '#f4b83c', [(ell(-110, -20, 60, 70), '#8a3414', .8, 20), (ell(60, -90, 50, 40), '#fffbd0', .7, 16)], 6)
    for x, y, c in ((-150, -136, '#d02a3c'), (-54, -176, '#3a8ae0'), (56, -176, '#d02a3c'), (148, -144, '#3a8ae0'), (0, -44, '#d02a3c'), (-66, -28, '#3a8ae0'), (68, -34, '#3a8ae0')): shape(ctx, ell(x, y, 15, 15), c, [(ell(x + 5, y - 5, 5, 5), '#ffffff', .9, 3)], 4)
    ctx.restore()
def h_officer(ctx):
    ctx.save(); ctx.translate(-14, -158); ctx.rotate(-.05); shape(ctx, lambda q: (q.move_to(-124, 6), q.curve_to(-200, -60, -180, -130, -90, -146), q.curve_to(0, -164, 130, -160, 176, -110), q.curve_to(190, -70, 150, -30, 122, -14), q.close_path()), '#3f5f9c', [(ell(-150, -60, 60, 60), '#141a4a', .8, 24), (ell(70, -120, 70, 24), '#a8c4ff', .7, 18)], 6.5)
    shape(ctx, lambda q: (q.move_to(-124, 8), q.line_to(-122, -42), q.curve_to(-40, -60, 60, -64, 126, -54), q.line_to(126, -8), q.curve_to(50, -30, -50, -26, -124, 8), q.close_path()), '#1f2c5c', [], 5); shape(ctx, fur([(34, -140), (70, -100), (34, -50), (-2, -100)]), '#f0b43c', [(ell(20, -74, 20, 20), '#7a3010', .8, 8), (ell(44, -116, 10, 10), '#fffbe0', .9, 5)], 5)
    shape(ctx, lambda q: (q.move_to(20, -28), q.curve_to(90, -44, 130, -30, 150, -4), q.curve_to(200, 8, 214, 30, 196, 36), q.curve_to(130, 28, 60, 8, 20, -28), q.close_path()), '#1c1a34', [(ell(140, 0, 50, 8), '#a8b0f0', .9, 8)], 5.5); ctx.restore()
def h_headset(ctx):
    ctx.save(); ctx.new_sub_path(); ctx.arc(-10, -40, 170, 3.5, 5.6); ctx.set_source_rgb(*C(INKC)); ctx.set_line_width(26); ctx.stroke(); ctx.new_sub_path(); ctx.arc(-10, -40, 170, 3.5, 5.6); ctx.set_source_rgb(*C('#dfe6f6')); ctx.set_line_width(14); ctx.stroke()
    shape(ctx, fur([(-150, -46), (-104, -40), (-92, 10), (-110, 56), (-156, 56), (-172, 6)]), '#dfe6f6', [(ell(-160, 40, 40, 40), '#6a5a98', .7, 14)], 5.5); tline(ctx, [(-120, 50), (-40, 130), (110, 142)], 13, INKC); shape(ctx, ell(116, 142, 20, 14), '#5a5a80', [], 5); ctx.restore()
def h_tricorn(ctx):
    ctx.save(); ctx.translate(-10, -150); shape(ctx, lambda q: (q.move_to(-236, 20), q.curve_to(-170, -110, -90, -170, 0, -160), q.curve_to(100, -170, 180, -110, 240, 0), q.curve_to(150, -30, 90, -20, 30, 20), q.curve_to(-50, -20, -140, -20, -236, 20), q.close_path()), '#34345a', [(ell(-170, 0, 110, 60), '#100e2c', .9, 28), (ell(90, -110, 70, 30), '#8a90cc', .7, 20)], 6.5); tline(ctx, [(-220, 8), (-130, -40), (-40, -34), (30, 4), (100, -36), (220, -10)], 13, '#f0b43c'); ctx.restore()
HATS = d(puritan=h_puritan, crown=h_crown, officer=h_officer, headset=h_headset, tricorn=h_tricorn)

_coat = PT.coat
BODY = [(-90, 190), (100, 180), (220, 226), (276, 340), (250, 520), (226, 720), (270, 1480), (-290, 1480), (-236, 720), (-262, 520), (-286, 350), (-216, 236)]
def ruff(ctx, P):
    for a in ((-70, 150, -110, 268, 44, .08), (90, 150, 130, 262, 44, -.08), (-30, 160, -46, 306, 50, .05), (56, 160, 76, 304, 50, -.05), (10, 160, 16, 330, 56, 0)): shape(ctx, lock(*a), P['light'], [(ell(a[0], a[1] + 10, 90, 70), P['ldk'], .95, 24)], 5)
def coat(ctx, P, col_, dk, trim=RED, scarf=True):
    kind, scarf = (scarf, True) if isinstance(scarf, str) else ('military', scarf)
    if kind == 'military': return _coat(ctx, P, col_, dk, trim, scarf)
    p = fur(BODY); tk = mix_(trim, '#200838', .62); shape(ctx, p, col_, [(ell(-270, 560, 120, 420), dk, .85, 60), (ell(0, 250, 240, 60), dk, .7, 40), (ell(200, 520, 34, 300), '#ffb070', .35, 30), (ell(-40, 520, 60, 260), lt(col_, .5), .5, 46), (ell(0, 1140, 320, 320), dk, .7, 80)], 7); ctx.save(); p(ctx); ctx.clip()
    if kind == 'space':
        for s_ in (-1, 1): q = tube([(s_ * 90 + 10, 180), (s_ * 116 + 10, 420), (s_ * 100 + 10, 760), (s_ * 110 + 10, 1480)], [40, 38, 38, 40])[0]; shape(ctx, q, trim, [(ell(s_ * 90 - 6, 700, 18, 600), tk, .7, 10)], 5)
        tline(ctx, [(20, 260), (34, 520), (30, 800), (34, 1480)], 13, dk); tline(ctx, [(32, 260), (46, 520), (42, 800), (46, 1480)], 5, '#ffffff'); [fill(ctx, ell(34, y, 6, 5), '#f0f4ff') for y in range(300, 1400, 30)]
        shape(ctx, ell(-168, 400, 46, 46), '#23306a', [(ell(-184, 420, 30, 26), '#0a0a34', .8, 12)], 5.5); tline(ctx, [(-200, 414), (-168, 398), (-136, 376)], 9, '#ff5a4c'); fill(ctx, ell(-178, 384, 5, 5), '#ffffff'); fill(ctx, ell(-150, 416, 4, 4), '#ffffff')
        for i, cc in enumerate(('#e84a4a', '#6ad08a', '#7ac8ff')): shape(ctx, ell(190, 380 + i * 50, 17, 17), cc, [(ell(196, 372 + i * 50, 6, 6), '#ffffff', .9, 3)], 4.5)
    elif kind == 'sweater':
        for y in range(330, 1440, 128):
            for x in range(-300, 300, 60): tline(ctx, [(x, y), (x + 30, y - 26), (x + 60, y)], 11, trim); 
            for x in range(-270, 300, 120): fill(ctx, lambda c, x=x, y=y: (c.move_to(x, y + 26), c.line_to(x + 20, y + 48), c.line_to(x, y + 70), c.line_to(x - 20, y + 48), c.close_path()), trim)
    elif kind in ('suit', 'puritan', 'robe'):
        if kind == 'suit':
            fill(ctx, lambda c: (c.move_to(-110, 170), c.line_to(130, 170), c.line_to(36, 620), c.close_path()), '#fdf6ee'); soft(ctx, ell(-20, 300, 50, 120), '#a894c8', .6, 24); shape(ctx, lambda c: (c.move_to(-8, 262), c.line_to(50, 258), c.line_to(40, 312), c.line_to(70, 520), c.line_to(32, 580), c.line_to(-10, 524), c.line_to(8, 312), c.close_path()), trim, [(ell(-6, 430, 20, 150), tk, .8, 12)], 5.5)
            for s_, q in ((-1, [(-150, 180), (-100, 190), (30, 620), (10, 640), (-150, 420), (-116, 380), (-196, 350)]), (1, [(170, 180), (120, 190), (36, 620), (54, 640), (190, 420), (156, 380), (226, 350)])): z = lambda c, q=q: ([(c.line_to if i else c.move_to)(*v) for i, v in enumerate(q)], c.close_path()); shape(ctx, z, lt(col_, .10), [(ell(-150 if s_ < 0 else 60, 400, 60, 180), dk, .7, 24)], 5.5)
        elif kind == 'puritan':
            tline(ctx, [(20, 300), (34, 600), (30, 900), (34, 1480)], 9, '#100c24'); [shape(ctx, ell(8, y, 13, 13), '#8a84a8', [], 4) for y in range(480, 1400, 84)]
            for s_ in (-1, 1): shape(ctx, lambda c, s_=s_: (c.move_to(16, 230), c.line_to(16 + s_ * 170, 190), c.line_to(16 + s_ * 200, 330), c.line_to(16 + s_ * 20, 440), c.close_path()), '#fffaf4', [(ell(16 + s_ * 40, 260, 120, 60), '#a894c8', .7, 24)], 6)
        else:
            shape(ctx, tube([(20, 180), (30, 600), (26, 1000), (30, 1480)], [150, 150, 170, 180])[0], '#fff6e6', [(ell(-40, 700, 30, 600), '#a88ac0', .7, 20)], 5.5); r = random.Random(3); [fill(ctx, B.lock if False else ell(r.uniform(-30, 90), y, 7, 13), '#2a2038') for y in range(330, 1450, 46)]
            shape(ctx, fur([(-230, 230), (16, 190), (262, 230), (292, 330), (240, 372), (130, 366), (16, 380), (-100, 366), (-212, 372), (-262, 330)], [(3, 9, 15, 24, .1)], 4), '#fff6e6', [(ell(16, 380, 260, 26), '#a88ac0', .7, 18), (ell(-230, 310, 60, 50), '#a88ac0', .7, 20)], 6); [fill(ctx, ell(x, y, 7, 13), '#2a2038') for x, y in ((-190, 300), (-130, 330), (-70, 300), (110, 300), (170, 330), (226, 300))]
    ctx.restore(); stroke(ctx, p, INKC, 7)
    if kind == 'sweater': shape(ctx, lambda k: (k.move_to(-128, 180), k.curve_to(-60, 270, 70, 270, 140, 170), k.line_to(158, 250), k.curve_to(80, 350, -80, 350, -150, 260), k.close_path()), col_, [(ell(-110, 260, 80, 50), dk, .8, 20), (ell(100, 240, 40, 20), lt(col_, .5), .7, 14)], 6)
    elif kind == 'space': shape(ctx, lambda k: (k.move_to(-150, 190), k.curve_to(-60, 262, 80, 262, 164, 180), k.line_to(176, 236), k.curve_to(90, 330, -80, 330, -164, 250), k.close_path()), trim, [(ell(-120, 270, 90, 40), tk, .8, 18), (ell(110, 226, 40, 14), '#ffffff', .8, 10)], 6)
    elif kind == 'puritan': return
    ruff(ctx, P)
PT.coat = coat

_held = PT.held
def held(ctx, what):
    if what == 'gift':
        shape(ctx, lambda c: (c.move_to(-120, -130), c.line_to(116, -146), c.line_to(110, 96), c.line_to(-108, 104), c.close_path()), '#2f9a6a', [(ell(-110, 20, 60, 130), '#0a2a4a', .8, 28), (ell(60, -100, 60, 30), '#b0ffd0', .6, 18)], 6); shape(ctx, lambda c: (c.move_to(-24, -136), c.line_to(22, -140), c.line_to(20, 100), c.line_to(-20, 102), c.close_path()), '#ffd050', [(ell(-20, 0, 12, 120), '#a84a1c', .7, 9)], 5)
        for s_ in (-1, 1): shape(ctx, fur([(0, -146), (s_ * 40, -214), (s_ * 92, -212), (s_ * 90, -160), (s_ * 40, -138)][::s_]), '#ffd050', [(ell(s_ * 30, -150, 40, 24), '#a84a1c', .7, 12)], 5.5)
        shape(ctx, ell(0, -150, 21, 19), '#ffd050', [], 5)
    elif what == 'phone':
        q = tube([(-110, -70), (-20, -130), (90, -110), (140, -20)], [40, 44, 44, 40])[0]; shape(ctx, q, '#d83a44', [(ell(-40, -90, 90, 20), REDK, .7, 14)], 6)
        for x, y, a in ((-118, -46, -.5), (142, 4, .3)): ctx.save(); ctx.translate(x, y); ctx.rotate(a); shape(ctx, fur([(-44, -30), (40, -34), (54, 10), (36, 34), (-36, 34), (-54, 8)]), '#d83a44', [(ell(-30, 20, 40, 26), REDK, .8, 12), (ell(16, -20, 20, 7), '#ffc0b0', .9, 5)], 6); ctx.restore()
        q = tube([(-20, -100), (0, 0), (-10, 90)], [44, 40, 40])[0]
    elif what == 'harmonica': ctx.save(); ctx.translate(40, 0); ctx.rotate(-.1); B.harmonica(ctx, 1.15); ctx.restore()
    elif what == 'bells': ctx.save(); ctx.translate(-10, 60); ctx.scale(1.15, 1.15); B.bells(ctx, 0); ctx.restore()
    elif what == 'mic':
        shape(ctx, tube([(-10, 110), (0, 0), (6, -90)], [30, 34, 40])[0], '#4a4a78', [(ell(-14, 0, 12, 120), '#14102c', .8, 9)], 6); shape(ctx, ell(8, -130, 52, 58), '#b8bcd8', [(ell(-16, -110, 36, 40), '#4a3a78', .8, 14), (ell(24, -156, 14, 12), '#ffffff', .9, 6)], 6); [tline(ctx, [(-40, y), (8, y + 9), (56, y)], 4, '#6a6490') for y in (-156, -134, -112)]
    else: _held(ctx, what)
PT.held = held

# ---------------- backgrounds
def bg_cabin(ctx): B.cabin(ctx, W, H, .5); 
def bg_orbit(ctx):
    grad(ctx, (0, '#0a0828'), (.6, '#2a1c66'), (1, '#4a3494')); glow(ctx, 200, 300, 520, '#b04ac0', .4); glow(ctx, 900, 640, 560, '#3a7af0', .45); r = random.Random(3); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 1500), q, q), '#fff8e8', r.uniform(.4, 1)) for q in [r.choice((1.6, 2.4, 3.6)) for _ in range(190)]]
    for q, a in ((1050, .12), (1010, .2), (980, .35)): soft(ctx, ell(540, 2230, q, q), '#7ad0ff', a, 26)
    shape(ctx, ell(540, 2230, 950, 950), '#3a96e0', [(ell(540, 2500, 900, 900), '#1a2a7a', .8, 90), (ell(700, 1320, 300, 30), '#d8f8ff', .8, 26)], 0); ctx.save(); ell(540, 2230, 950, 950)(ctx); ctx.clip()
    for pts, s in (([(80, 1480), (240, 1400), (420, 1410), (470, 1510), (360, 1620), (170, 1640)], 2), ([(620, 1380), (800, 1370), (980, 1460), (1010, 1600), (800, 1580), (680, 1500)], 4)): q = B.fur(pts, [(0, 2, 5, 18, .2), (3, 5, 5, 18, -.2)], s); shape(ctx, q, '#58c088', [(ell(pts[0][0] + 60, pts[3][1], 180, 60), '#1a6a7a', .7, 34)], 0)
    for x, y, w in ((300, 1340, 190), (660, 1420, 240), (900, 1360, 140), (460, 1560, 260)): soft(ctx, ell(x, y, w, 18), '#ffffff', .9, 7)
    ctx.restore()
def capsule(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y + math.sin(t * 1.3 + x) * 14); ctx.scale(s, s); ctx.rotate(-.12 + math.sin(t * .7 + x) * .04)
    B.body(ctx, lambda c: (c.move_to(-250, -170), c.line_to(-250, 170), c.line_to(-150, 190), c.line_to(-150, -190), c.close_path()), '#f8f6ff', (10, -24), lw=7, box=(-250, -190, -150, 190)); B.body(ctx, lambda c: (c.move_to(-150, -190), c.line_to(-150, 190), c.line_to(190, 84), c.line_to(190, -84), c.close_path()), '#4a5280', (10, -40), lw=7, box=(-150, -190, 190, 190)); B.body(ctx, lambda c: (c.move_to(190, -84), c.line_to(190, 84), c.line_to(300, 64), c.line_to(300, -64), c.close_path()), '#6a78b0', (6, -24), lw=7, box=(190, -84, 300, 84))
    for q in range(5): tline(ctx, [(-140, -140 + q * 70), (20, -100 + q * 50), (184, -62 + q * 31)], 6, '#1e2048')
    for s_ in (-1, 1): B.body(ctx, lambda c: (c.move_to(0, s_ * 22), c.line_to(84, s_ * 22), c.line_to(84, s_ * 72), c.line_to(0, s_ * 96), c.close_path()), '#ffe08a', (-4, -6), lw=6, box=(0, -96, 84, 96))
    ctx.restore()
def bg_control(ctx):
    grad(ctx, (0, '#141a40'), (.6, '#2c3a74'), (1, '#141430'))
    for i, (x, y, w, h) in enumerate(((60, 160, 440, 420), (560, 160, 460, 420), (60, 640, 300, 260), (410, 640, 260, 260), (720, 640, 300, 260))):
        shape(ctx, lambda c: c.rectangle(x, y, w, h), '#10284c', [(ell(x + w / 2, y + h / 2, w * .5, h * .4), '#2a8aa0', .6, 50)], 7); ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); r = random.Random(i)
        if i < 2: [tline(ctx, [(x + q * w / 24, y + h * .5 + math.sin(q * .52 + k) * h * .28) for q in range(25)], 7, cc) for k, cc in ((0, '#7affc8'), (1.4, '#ffd060'))]; fill(ctx, ell(x + w * .6, y + h * .4, 13, 13), '#ff6a5a')
        else: [(ctx.rectangle(x + 24 + q * w / 8, y + h - 30 - (v := r.uniform(40, h - 70)), w / 12, v), ctx.set_source_rgb(*C(r.choice(('#7affc8', '#ffd060', '#6ac8ff')))), ctx.fill()) for q in range(7)]
        ctx.restore(); glow(ctx, x + w / 2, y + h / 2, w * .7, '#4affd0', .12)
    shape(ctx, lambda c: c.rectangle(-20, 1010, 1120, 260), '#4a5c9c', [(ell(540, 1270, 600, 60), '#141440', .8, 40), (ell(540, 1020, 560, 16), '#c8e0ff', .7, 12)], 6); r = random.Random(9)
    for i in range(46): x, y = 40 + (i % 23) * 45, 1080 + (i // 23) * 80; c = r.choice(('#ff6a5a', '#ffd060', '#7affc8', '#6ac8ff', '#e8ecff')); fill(ctx, ell(x, y, 11, 11), c); glow(ctx, x, y, 40, c, .5)
    grad_floor(ctx, '#2a3060', '#0c0c24', 1270)
def bg_museum(ctx):
    grad(ctx, (0, '#e8dcf4'), (.6, '#c8b4dc'), (1, '#7a6aa0'))
    for x in (40, 1040): shape(ctx, lambda c, x=x: c.rectangle(x - 80, 60, 160, 1220), '#fbf4ff', [(ell(x - 80, 660, 50, 640), '#8a78b8', .8, 34)], 0); [soft(ctx, lambda c, q=q, x=x: c.rectangle(x + q, 60, 10, 1220), '#a894cc', .6, 5) for q in (-40, 0, 40)]
    grad_floor(ctx, '#b49ccc', '#4a3870'); shape(ctx, lambda c: c.rectangle(210, 330, 660, 480), '#fffaf0', [(ell(540, 800, 340, 60), '#c8a8b8', .7, 40)], 7); glow(ctx, 540, 420, 460, '#fff4c0', .7); ctx.save(); ctx.translate(400, 570); ctx.rotate(-.12); B.harmonica(ctx, 1.15); ctx.restore(); ctx.save(); ctx.translate(710, 650); ctx.scale(1.2, 1.2); ctx.rotate(.14); B.bells(ctx, 0); ctx.restore()
def bg_radar(ctx):
    grad(ctx, (0, '#10203c'), (.6, '#28486c'), (1, '#0e1430')); shape(ctx, lambda c: c.rectangle(70, 180, 940, 800), '#0c3444', [(ell(540, 580, 480, 380), '#1f8a80', .6, 80)], 9)
    for q in range(1, 8): ctx.rectangle(70 + q * 117, 180, 3, 800); ctx.rectangle(70, 180 + q * 100, 940, 3); ctx.set_source_rgba(.4, 1, .85, .25); ctx.fill()
    q = B.fur([(180, 330), (420, 290), (700, 320), (900, 300), (860, 480), (760, 640), (700, 760), (600, 700), (430, 760), (380, 640), (230, 520)], [(1, 4, 9, 14, 0), (5, 9, 10, 14, 0)], 3); shape(ctx, q, '#3aa890', [(ell(400, 680, 260, 80), '#0c4a58', .7, 50), (ell(560, 380, 260, 40), '#b0ffd8', .5, 34)], 0); stroke(ctx, q, '#a8ffe0', 4)
    for r_ in (110, 230, 350): ctx.new_sub_path(); ctx.arc(540, 580, r_, 0, 7); ctx.set_source_rgba(.6, 1, .85, .35); ctx.set_line_width(3); ctx.stroke()
    shape(ctx, lambda c: c.rectangle(-20, 1060, 1120, 200), '#3c5480', [(ell(540, 1260, 600, 50), '#101838', .8, 34), (ell(540, 1066, 560, 12), '#b0d8ff', .7, 10)], 6); r = random.Random(2)
    for i in range(23): c = r.choice(('#ff6a5a', '#ffd060', '#7affc8', '#e8ecff')); fill(ctx, ell(36 + i * 46, 1130, 11, 11), c); glow(ctx, 36 + i * 46, 1130, 40, c, .5)
    grad_floor(ctx, '#24345c', '#0a0c22', 1260)
def bg_radarsanta(ctx): bg_radar(ctx); glow(ctx, 540, 590, 330, '#ffe080', .5); B.santa(ctx, 470, 610, .92, .4)
def bg_curtain(ctx):
    grad(ctx, (0, '#5a0e34'), (1, '#2a0824'))
    for x in range(-40, 1140, 108): shape(ctx, fur([(x, -20), (x + 60, -30), (x + 118, -20), (x + 122, 700), (x + 116, 1320), (x + 58, 1340), (x, 1320), (x - 6, 700)]), '#b82440', [(ell(x + 8, 640, 24, 800), '#4a0830', .9, 20), (ell(x + 70, 560, 14, 700), '#ff8a6a', .55, 14)], 0)
    grad_floor(ctx, '#8a4a3c', '#2c1024', 1300); glow(ctx, 540, 640, 760, '#ffdca0', .35)
def houses(ctx, y, lit, cols, dk, seed=2):
    r = random.Random(seed); x = -60
    while x < 1140:
        w = r.uniform(190, 260); h = r.uniform(300, 480); c = r.choice(cols); shape(ctx, lambda k: k.rectangle(x, y - h, w, h), c, [(ell(x + 10, y - h / 2, 60, h * .6), dk, .7, 34)], 0)
        for i in range(2):
            for j in range(int(h // 130)):
                wx, wy = x + 34 + i * (w - 120), y - h + 50 + j * 124; ctx.rectangle(wx, wy, 56, 74); ctx.set_source_rgb(*C('#ffd870' if lit and r.random() < .8 else '#4a5a8a')); ctx.fill()
                if lit: glow(ctx, wx + 28, wy + 37, 90, '#ffc050', .35)
                ctx.rectangle(wx + 25, wy, 6, 74); ctx.rectangle(wx, wy + 34, 56, 6); ctx.set_source_rgb(*C(mix_(c, dk, .5))); ctx.fill()
        shape(ctx, lambda k: (k.move_to(x - 24, y - h + 12), k.line_to(x + w / 2, y - h - 130), k.line_to(x + w + 24, y - h + 12), k.close_path()), '#eef4ff', [(ell(x + 20, y - h, w * .5, 40), '#7a86cc', .8, 26)], 0); x += w + 14
def bg_snowtown(ctx):
    grad(ctx, (0, '#6ab0ec'), (.5, '#c4e4fa'), (1, '#f4f0ff')); glow(ctx, 820, 280, 460, '#fff8d8', .9); houses(ctx, 1130, False, ('#b8705c', '#c89464', '#8a7090', '#a85a5c'), '#4a3070'); p = fur([(-60, 1100), (260, 1070), (560, 1110), (840, 1070), (1160, 1110), (1160, 2000), (-60, 2000)]); shape(ctx, p, '#ffffff', [(ell(300, 1500, 600, 200), '#a8b8ec', .6, 90), (ell(800, 1160, 300, 40), '#c0ccf4', .8, 30)], 0); pine(ctx, 70, 1230, 640, '#4a9088', '#2c4a80', '#ffffff', 3); pine(ctx, 1030, 1240, 560, '#4a9088', '#2c4a80', '#ffffff', 6)
def bg_nighttown(ctx, sl=False):
    grad(ctx, (0, '#10123e'), (.5, '#343a86'), (1, '#6a5aa8')); r = random.Random(5); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 800), 2.6, 2.6), '#fff8e0', r.uniform(.4, 1)) for _ in range(120)]
    if sl: glow(ctx, 640, 430, 480, '#fff0c0', .7); shape(ctx, ell(640, 430, 210, 210), '#fff4cc', [(ell(560, 540, 160, 130), '#e0b8b0', .6, 50)], 0); [fill(ctx, ell(640 + a, 430 + b, q, q * .9), '#f0dca4') for a, b, q in ((-70, -60, 36), (60, 50, 44), (90, -90, 22), (-110, 60, 20))]
    houses(ctx, 1160, True, ('#5a4a80', '#6a4a70', '#4a4a88', '#7a5070'), '#1c1448'); p = fur([(-60, 1130), (260, 1100), (560, 1140), (840, 1100), (1160, 1140), (1160, 2000), (-60, 2000)]); shape(ctx, p, '#b8c4f4', [(ell(540, 1700, 700, 300), '#3a3a8a', .8, 110), (ell(500, 1170, 420, 30), '#ffe0a0', .55, 30)], 0)
def bg_throne(ctx):
    grad(ctx, (0, '#5a1c4a'), (.6, '#94304c'), (1, '#3a1434')); [shape(ctx, lambda c, x=x: c.rectangle(x - 74, 40, 148, 1240), '#f0dcc8', [(ell(x - 70, 640, 46, 640), '#7a4a78', .8, 30), (ell(x + 40, 600, 16, 560), '#fff8d8', .6, 14)], 0) for x in (70, 1010)]
    shape(ctx, fur([(300, 1290), (290, 420), (360, 270), (540, 190), (720, 270), (790, 420), (780, 1290)]), '#e8a838', [(ell(300, 780, 70, 500), '#7a2c1c', .8, 40), (ell(700, 400, 60, 160), '#fff0a0', .6, 34)], 6); shape(ctx, fur([(360, 1290), (352, 450), (410, 340), (540, 280), (670, 340), (728, 450), (720, 1290)]), '#c02848', [(ell(370, 800, 60, 460), '#4a0834', .8, 40), (ell(620, 520, 70, 200), '#ff8a78', .5, 40)], 5); grad_floor(ctx, '#7a3444', '#280c28', 1290); glow(ctx, 540, 560, 700, '#ffd890', .35)
def bg_school(ctx):
    grad(ctx, (0, '#e8c88c'), (.65, '#c88c64'), (1, '#6a3a4c')); shape(ctx, lambda c: c.rectangle(90, 260, 560, 400), '#2f6a58', [(ell(360, 640, 300, 60), '#12343c', .7, 50), (ell(260, 340, 120, 50), '#8ad0b0', .4, 40)], 0); ctx.rectangle(90, 260, 560, 400); ctx.set_source_rgb(*C('#7a4430')); ctx.set_line_width(22); ctx.stroke()
    [tline(ctx, [(140, y), (340, y - 5), (560 - (y % 3) * 40, y)], 9, '#e8f8ec') for y in (360, 430, 500, 570)]; ctx.rectangle(720, 250, 290, 440); ctx.set_source_rgb(*C('#7a4430')); ctx.fill(); ctx.save(); ctx.rectangle(744, 274, 242, 392); ctx.clip(); grad(ctx, (0, '#9ad0f8'), (1, '#f4f8ff'), y0=274, y1=666); pine(ctx, 800, 680, 250, '#5a98a0', '#3a5a8a', '#ffffff', 1); pine(ctx, 930, 690, 300, '#5a98a0', '#3a5a8a', '#ffffff', 2); ctx.restore(); ctx.rectangle(856, 274, 18, 392); ctx.rectangle(744, 460, 242, 16); ctx.set_source_rgb(*C('#7a4430')); ctx.fill()
    grad_floor(ctx, '#a86a4c', '#40203c'); [shape(ctx, lambda c, x=x, y=y, k=k: c.rectangle(x, y, 330 * k, 46 * k), '#8a4e34', [(ell(x + 160 * k, y + 46 * k, 160 * k, 16), '#3a1430', .8, 12)], 5) for x, y, k in ((60, 1010, .9), (420, 1010, .9), (770, 1010, .9))]; glow(ctx, 860, 470, 620, '#fff4d0', .4)
BGS.update(cabin=(bg_cabin, 'night'), orbit=(bg_orbit, 'night'), control=(bg_control, 'night'), museum=(bg_museum, 'day'), radar=(bg_radar, 'day'), radarsanta=(bg_radarsanta, 'gold'), curtain=(bg_curtain, 'fire'), snowtown=(bg_snowtown, 'day'), nighttown=(bg_nighttown, 'fire'), sleightown=(lambda c: bg_nighttown(c, True), 'night'), throne=(bg_throne, 'fire'), school=(bg_school, 'day'))
_part = PT.particles
def particles(ctx, kind, t):
    if kind == 'capsules': capsule(ctx, 400 + t * 10, 640, 1.15, t); capsule(ctx, 780 - t * 8, 1040, .72, t + 2)
    elif kind.startswith('sleigh'): y = dict(sleigh=760, sleightop=700, sleighbig=700)[kind]; k = dict(sleigh=1.05, sleightop=.95, sleighbig=1.25)[kind]; B.santa(ctx, 430 + t * 16, y + math.sin(t * 1.6) * 18, k, t)
    elif kind == 'notes':
        for i in range(6):
            u = (t * .28 + i / 6) % 1; x = 540 + math.sin(i * 2.3 + t) * 330; y = 1000 - u * 760; a = math.sin(u * math.pi); ctx.push_group(); ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2 + i) * .2); 
            for w_, c in ((16, INKC), (7, '#ffd860')): ctx.move_to(22, 0); ctx.line_to(24, -92); ctx.curve_to(40, -70, 62, -70, 58, -36); ctx.set_source_rgb(*C(c)); ctx.set_line_width(w_); ctx.stroke()
            shape(ctx, ell(0, 4, 27, 20, -.3), '#ffd860', [], 5); ctx.restore(); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    else: _part(ctx, kind, t)
PT.particles = particles

# ---------------- holiday extras: comic props with painted shading, river boats, New York and the ball
import draw as DR
_held2 = PT.held
def held(ctx, what):
    if what in ('mug', 'scroll', 'gift', 'phone', 'harmonica', 'bells', 'mic'): return _held2(ctx, what)
    if what == 'saber':
        shape(ctx, tube([(6, 60), (14, -160), (50, -400)], [22, 24, 4])[0], '#e8ecf8', [(ell(-4, -160, 10, 260), '#6a6aa8', .8, 7)], 5.5); shape(ctx, tube([(-80, 40), (0, 62), (76, 34)], [18, 24, 18])[0], '#f0b43c', [(ell(-30, 72, 60, 12), '#7a3010', .7, 7)], 5.5); return
    if what == 'spyglass':
        for a, b, w, c in ((-120, 0, 54, '#f0b43c'), (-6, 90, 66, '#a8643c'), (84, 170, 78, '#f0b43c')): shape(ctx, lambda k, a=a, b=b, w=w: (k.move_to(a, -w / 2 - 40), k.line_to(b, -w / 2 - 44), k.line_to(b, w / 2 - 36), k.line_to(a, w / 2 - 40), k.close_path()), c, [(ell((a + b) / 2, w / 2 - 40, 60, 16), '#4a1430', .8, 9)], 6)
        return
    ctx.push_group(); ctx.save(); ctx.translate(0, 20); ctx.scale(1.42, 1.42); DR.draw_held(ctx, what, 0, 0); ctx.restore(); ctx.set_operator(cairo.OPERATOR_ATOP); soft(ctx, ell(-80, 30, 70, 150), '#3a1050', .45, 34); soft(ctx, ell(60, -130, 60, 50), '#fff4d0', .45, 24); ctx.set_operator(cairo.OPERATOR_OVER); ctx.pop_group_to_source(); ctx.paint()
PT.held = held

def bg_woods(ctx):
    grad(ctx, (0, '#141842'), (.45, '#3a4688'), (.62, '#7a86c4'), (1, '#8a94d0')); r = random.Random(7); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 700), 2.4, 2.4), '#fff8e0', r.uniform(.3, 1)) for _ in range(90)]
    for y, h, c in ((960, 420, '#3a5488'), (1060, 600, '#2a4670')): [pine(ctx, -20 + i * 140 + (y % 70), y + (i % 3) * 26, h - (i % 2) * 110, c, '#141c48', '#b4c4f0', i + 1) for i in range(9)]
    shape(ctx, fur([(-60, 1070), (260, 1030), (560, 1080), (860, 1030), (1160, 1070), (1160, 2000), (-60, 2000)]), '#d4dcfa', [(ell(400, 1600, 700, 260), '#5a62b0', .7, 100)], 0)
def bg_harbor(ctx):
    grad(ctx, (0, '#5ab0f0'), (.55, '#d4ecfa'), (1, '#4a90c8')); r = random.Random(4); [soft(ctx, ell(r.uniform(0, W), r.uniform(140, 620), r.uniform(90, 190), r.uniform(26, 50)), '#ffffff', .9, 18) for _ in range(9)]
    shape(ctx, fur([(420, 1170), (560, 980), (760, 900), (980, 930), (1160, 890), (1160, 1240), (420, 1240)]), '#7ab884', [(ell(620, 1160, 260, 70), '#2a5a78', .7, 44)], 0)
    shape(ctx, lambda c: c.rectangle(690, 640, 230, 320), '#e8c8a0', [(ell(700, 800, 60, 180), '#8a5a78', .8, 30)], 5); [(ctx.rectangle(x, 740, 50, 90), ctx.set_source_rgb(*C('#5a6a9a')), ctx.fill()) for x in (730, 830)]; shape(ctx, lambda c: (c.move_to(660, 650), c.line_to(805, 530), c.line_to(950, 650), c.close_path()), '#a84c4c', [(ell(720, 640, 90, 40), '#4a1440', .7, 20)], 5)
    tline(ctx, [(805, 540), (806, 400), (805, 250)], 16, INKC); shape(ctx, ell(805, 330, 56, 56), '#d83a44', [(ell(785, 355, 44, 38), REDK, .8, 14), (ell(822, 310, 13, 11), '#ffd0c0', .9, 6)], 6)
    ctx.rectangle(0, 1190, W, 800); g = cairo.LinearGradient(0, 1190, 0, H); g.add_color_stop_rgb(0, *C('#5ab4e0')); g.add_color_stop_rgb(1, *C('#1a4a8a')); ctx.set_source(g); ctx.fill(); [soft(ctx, ell(r.uniform(0, W), y := 1210 + r.random() * 690, 40 + (y - 1190) * .2, 5), '#e4f8ff', .6, 4) for _ in range(60)]
def bg_nyc(ctx, dark=False):
    grad(ctx, (0, '#0c0e34'), (.5, '#2a2a70' if not dark else '#181a48'), (1, '#5a3a78' if not dark else '#20204a')); r = random.Random(8); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 700), 2.4, 2.4), '#fff8e0', r.uniform(.3, 1)) for _ in range(90)]
    for y, hh, c, d_ in ((1160, 700, '#3a3678', '#1a1648'), (1230, 520, '#5a4078' if not dark else '#2c2a5c', '#1c1240')):
        x = -30
        while x < 1100:
            w = r.uniform(130, 210); h = hh * r.uniform(.6, 1.08)
            if y == 1160 and 400 < x + w / 2 < 680: h *= .6
            shape(ctx, lambda k: k.rectangle(x, y - h, w, h + 60), c, [(ell(x + 10, y - h / 2, 50, h * .6), d_, .7, 26)], 0); q = 0
            for wy in range(int(y - h + 30), int(y - 20), 62):
                for wx in range(int(x + 20), int(x + w - 34), 44):
                    on = r.random() < (.62 if not dark else .05); ctx.rectangle(wx, wy, 24, 36); ctx.set_source_rgb(*C('#ffd870' if on else d_)); ctx.fill()
            x += w + 8
        if not dark: soft(ctx, ell(540, y, 700, 60), '#ffb050', .35, 40)
    ctx.rectangle(0, 1240, W, 700); ctx.set_source_rgb(*C('#4a3868' if not dark else '#1c1a40')); ctx.fill(); soft(ctx, ell(540, 1300, 620, 90), '#ffc870' if not dark else '#2a2a5a', .5, 60)
    for i in range(26): x = i * 44 + r.uniform(-10, 10); y = 1270 + (i % 3) * 22; c = r.choice(('#2a2050', '#3a2458', '#241c48')); fill(ctx, ell(x, y, 30, 34), c); fill(ctx, ell(x, y + 70, 48, 60), c); [fill(ctx, lambda k, s_=s_: (k.move_to(x + s_ * 26, y - 10), k.line_to(x + s_ * 22, y - 52), k.line_to(x + s_ * 4, y - 26), k.close_path()), c) for s_ in (-1, 1)]
def bg_asia(ctx):
    bg_nighttown(ctx); 
    for i, x in enumerate((70, 230, 850, 1010)): y = 560 + (i % 2) * 90; tline(ctx, [(x, 380), (x + 2, y - 90), (x, y - 60)], 6, '#2a1838'); glow(ctx, x, y, 210, '#ff7a4a', .6); shape(ctx, ell(x, y, 54, 66), '#ff5a48', [(ell(x - 24, y + 20, 34, 50), '#8a1440', .7, 16), (ell(x + 8, y, 22, 40), '#ffd890', .8, 16)], 5); [shape(ctx, lambda c, q=q: c.rectangle(x - 26, y + q, 52, 13), '#3a1c34', [], 3) for q in (-74, 60)]
def bg_shop(ctx):
    grad(ctx, (0, '#f0c890'), (.6, '#d89068'), (1, '#6a3448')); [soft(ctx, lambda c, x=x: c.rectangle(x, 0, 50, 1240), '#fff0c8', .35, 8) for x in range(20, W, 130)]
    shape(ctx, lambda c: c.rectangle(90, 210, 900, 230), '#c8303c', [(ell(540, 430, 460, 50), REDK, .7, 34), (ell(400, 240, 300, 24), '#ff9a78', .6, 16)], 7)
    for i in range(3): x = 230 + i * 310; ctx.save(); ctx.translate(x, 385); ctx.scale(.95, .95); DR.draw_held(ctx, ('drumstick', 'bucket', 'drumstick')[i], 0, 0); ctx.restore()
    for x in range(90, 990, 100): shape(ctx, lambda c, x=x: (c.move_to(x, 470), c.line_to(x + 100, 470), c.line_to(x + 100, 560), c.curve_to(x + 90, 610, x + 10, 610, x, 560), c.close_path()), '#fff4e4' if (x // 100) % 2 else '#d83a44', [(ell(x + 50, 480, 60, 14), '#5a1a40', .4, 10)], 5)
    shape(ctx, lambda c: c.rectangle(-20, 1040, 1120, 230), '#a85a40', [(ell(540, 1270, 600, 60), '#4a1838', .8, 36), (ell(540, 1050, 560, 14), '#ffd0a0', .8, 10)], 6); grad_floor(ctx, '#8a5048', '#34182e', 1270); glow(ctx, 540, 600, 700, '#fff0c0', .35)
def bg_dawn2(ctx):
    grad(ctx, (0, '#5a5ab0'), (.3, '#e07a9a'), (.52, '#ffc890'), (1, '#e8d0f0')); glow(ctx, 540, 860, 700, '#fff0b0', .9); fill(ctx, ell(540, 900, 100, 100), '#fffbe0')
    [pine(ctx, x, 1120 + (i % 2) * 40, 560 - (i % 3) * 90, '#5a7a9a', '#3a3878', '#fff4f0', i + 1) for i, x in enumerate((40, 190, 330, 780, 920, 1050))]
    shape(ctx, fur([(-60, 1090), (240, 1050), (560, 1090), (860, 1050), (1160, 1090), (1160, 2000), (-60, 2000)]), '#f8f0ff', [(ell(540, 1110, 340, 40), '#ffd8b0', .8, 34), (ell(400, 1600, 700, 200), '#a898dc', .7, 100)], 0)
BGS.update(dawn2=(bg_dawn2, 'dawn'), woods=(bg_woods, 'night'), harbor=(bg_harbor, 'day'), nyc=(bg_nyc, 'fire'), nycdark=(lambda c: bg_nyc(c, True), 'night'), asia=(bg_asia, 'fire'), shop=(bg_shop, 'day'))
_sp = {}
def sprite(name, w, h, fn):
    if name not in _sp: s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); fn(cairo.Context(s)); s.flush(); _sp[name] = s
    return _sp[name]
def _ball(c):
    c.translate(260, 260); glow(c, 0, 0, 258, '#ffe070', .75); shape(c, ell(0, 0, 150, 150), '#ffc84a', [(ell(-60, 70, 110, 90), '#a84a1c', .7, 36), (ell(50, -60, 60, 50), '#fffbe0', .8, 26)], 7)
    for w_ in (50, 105): ell(0, 0, w_, 150)(c); c.set_source_rgb(*C('#8a4a1c')); c.set_line_width(5); c.stroke()
    for y in (-85, 0, 85): x = math.sqrt(150 ** 2 - y * y); tline(c, [(-x, y), (0, y), (x, y)], 6, '#8a4a1c')
    for a in range(-3, 4):
        for b in range(-3, 4):
            x, y = a * 40 + (20 if b % 2 else 0), b * 40
            if x * x + y * y < 138 ** 2: glow(c, x, y, 26, '#ffffff', .8); fill(c, ell(x, y, 9, 9), '#fffdf0')
def _boat(c):
    c.translate(560, 190); shape(c, lambda k: (k.move_to(-520, -110), k.curve_to(-480, 40, -380, 130, -330, 140), k.line_to(330, 140), k.curve_to(400, 120, 480, 40, 520, -110), k.curve_to(300, -30, -300, -30, -520, -110), k.close_path()), '#8a5a48', [(ell(0, 130, 460, 60), '#2a1038', .85, 34), (ell(0, -40, 420, 18), '#f0b890', .7, 14)], 8)
    for y in (10, 56): tline(c, [(-460 + y, y - 30), (0, y + 34), (460 - y, y - 30)], 7, '#4a2434')
    for x, s_ in ((-300, 1), (280, -1)): shape(c, tube([(x + 60 * s_, -170), (x, -20), (x - 90 * s_, 170)], [18, 20, 26])[0], '#c89060', [(ell(x - 14, 0, 12, 170), '#5a2a3a', .7, 9)], 6)
def _card(c):
    c.translate(430, 330); shape(c, lambda k: k.rectangle(-400, -290, 800, 580), '#fff4dc', [(ell(-380, 200, 120, 200), '#c090a0', .6, 60)], 9); shape(c, lambda k: k.rectangle(-350, -245, 700, 390), '#a8c89a', [(ell(0, 140, 360, 60), '#3a6a68', .7, 40), (ell(0, -200, 300, 50), '#fff0b8', .7, 36)], 6)
    for x, cc, f in ((-240, '#c8323c', '#c88a5c'), (-90, '#4a6ab0', '#e8a45c'), (90, '#8a5aa8', '#a89cc0'), (240, '#3a8a68', '#d8783c')):
        shape(c, fur([(x - 62, 130), (x - 58, 10), (x, -26), (x + 58, 10), (x + 62, 130)]), cc, [(ell(x - 50, 90, 34, 70), '#1a0a3a', .5, 18)], 5); [shape(c, lock(x + s_ * 26, -90, x + s_ * 44, -146, 30, 0), f, [], 5) for s_ in (-1, 1)]; shape(c, ell(x, -60, 48, 46), f, [(ell(x - 24, -40, 30, 34), '#5a2040', .5, 14)], 5); shape(c, ell(x, -42, 25, 19), '#fff4e4', [], 0); [fill(c, ell(x + q, -68, 5, 7), INKC) for q in (-16, 16)]; fill(c, ell(x, -50, 7, 5), INKC)
        shape(c, lambda k: (k.move_to(x + 46, -140), k.line_to(x + 88, -140), k.line_to(x + 68, -86), k.close_path()), '#c02848', [(ell(x + 60, -134, 14, 6), '#ffd0d0', .7, 4)], 4.5); tline(c, [(x + 67, -88), (x + 66, -60), (x + 60, -20)], 8, INKC)
    x = 0; shape(c, fur([(-44, 150), (-40, 66), (0, 44), (40, 66), (44, 150)]), '#ff9ab0', [(ell(-34, 120, 26, 40), '#8a2050', .6, 14)], 5); [shape(c, ell(s_ * 34, -12, 20, 20), '#c8b4bc', [], 5) for s_ in (-1, 1)]; shape(c, ell(0, 18, 38, 36), '#d8c4cc', [(ell(-20, 32, 22, 24), '#7a4a80', .5, 10)], 5); [fill(c, ell(q, 12, 4.5, 6), INKC) for q in (-12, 12)]; fill(c, ell(0, 26, 6, 4.5), '#e8708a'); shape(c, lambda k: (k.move_to(24, 8), k.line_to(58, 4), k.line_to(44, 46), k.close_path()), '#c02848', [], 4.5)
    ell(8, 66, 104, 112)(c); c.set_source_rgb(*C('#ff3040')); c.set_line_width(13); c.stroke(); DR.line(c, [(-250, 218), (250, 214)], lw=12, c='#a86a78')
_part2 = PT.particles
def particles(ctx, kind, t):
    if kind.startswith('ball'):
        y = 430 + (min(1, t / 3.0) * 250 if kind == 'balldrop' else math.sin(t * 1.2) * 14); tline(ctx, [(540, 60), (541, 700), (540, 1180)], 24, INKC); tline(ctx, [(540, 64), (541, 700), (540, 1176)], 11, '#a8b0d8'); ctx.set_source_surface(sprite('ball', 520, 520, _ball), 280, y - 260); ctx.paint()
    elif kind == 'fireworks':
        for q, (x, y, c) in enumerate(((220, 420, '#ff8f78'), (820, 330, '#ffd75e'), (520, 640, '#8fffb8'), (930, 660, '#8bd0ff'), (120, 720, '#e0a0ff'), (560, 260, '#ffb0d0'))):
            f = (t * .5 + q * .19) % 1; R_ = 40 + 240 * (1 - (1 - f) ** 2); a = max(0, 1 - f ** 2); s = dot(c, 7)
            for i in range(18):
                an = i * math.pi / 9 + q
                for k in (1, .82, .64): ctx.set_source_surface(s, x + math.cos(an) * R_ * k - 18, y + math.sin(an) * R_ * k + f * f * 60 - 18); ctx.paint_with_alpha(a * k)
    elif kind == 'boats':
        for x, y, k in ((640, 1000, .34), (240, 1090, .46), (800, 1210, .66), (330, 1420, 1.0)): ctx.save(); ctx.translate(x + math.sin(t * .6 + y) * 26, y + math.sin(t * 1.7 + x) * 9); ctx.scale(k, k); ctx.rotate(math.sin(t * 1.4 + x) * .03); ctx.set_source_surface(sprite('boat', 1120, 400, _boat), -560, -190); ctx.paint(); ctx.restore()
    elif kind == 'boatfront': ctx.save(); ctx.translate(540, 1690 + math.sin(t * 1.6) * 12); ctx.scale(1.16, 1.16); ctx.rotate(math.sin(t * 1.3) * .02); ctx.set_source_surface(sprite('boat', 1120, 400, _boat), -560, -190); ctx.paint(); ctx.restore()
    elif kind == 'floes':
        for i in range(8): x = (i * 197 + t * (26 + i * 5)) % 1400 - 160; y = 1250 + (i * 83) % 560; k = .5 + (y - 1200) / 700; ctx.save(); ctx.translate(x, y); ctx.scale(k, k * .4); fill(ctx, ell(0, 10, 118, 80), '#6a8ad0'); fill(ctx, ell(0, 0, 118, 76), '#f4faff'); ctx.restore()
    elif kind == 'smoke':
        for i in range(12): u = (t * .22 + i / 12) % 1; s = dot('#8a86a8', 40); ctx.save(); ctx.translate(180 + (i % 3) * 330 + u * 80, 1100 - u * 760); ctx.scale(1 + u * 1.6, 1 + u * 1.6); ctx.set_source_surface(s, -84, -84); ctx.paint_with_alpha((1 - u) * .5); ctx.restore()
    elif kind == 'bigcard': k = 1.12 * (1 + .015 * math.sin(t * 2)); ctx.save(); ctx.translate(540, 800); ctx.scale(k, k); ctx.rotate(math.sin(t * 1.2) * .015); ctx.set_source_surface(sprite('card', 860, 660, _card), -430, -330); ctx.paint(); ctx.restore()
    else: _part2(ctx, kind, t)
PT.particles = particles
def h_tophat(ctx):
    ctx.save(); ctx.translate(-16, -150); ctx.rotate(-.05); shape(ctx, lambda q: (q.move_to(-108, 0), q.line_to(-122, -270), q.curve_to(-50, -300, 60, -300, 118, -274), q.line_to(108, -16), q.close_path()), '#3a3a62', [(ell(-110, -120, 46, 180), '#100e2c', .9, 28), (ell(60, -160, 20, 120), '#9aa0dc', .7, 16)], 6.5); shape(ctx, lambda q: (q.move_to(-110, 0), q.line_to(-112, -64), q.curve_to(-40, -40, 60, -46, 111, -76), q.line_to(108, -16), q.close_path()), RED, [(ell(-90, -20, 50, 40), REDK, .8, 14)], 5)
    shape(ctx, lambda q: (q.move_to(-196, 16), q.curve_to(-100, -20, 100, -36, 194, -14), q.curve_to(220, 0, 200, 24, 176, 24), q.curve_to(80, 8, -80, 28, -166, 54), q.curve_to(-206, 58, -222, 30, -196, 16), q.close_path()), '#3a3a62', [(ell(-130, 44, 100, 20), '#100e2c', .9, 12), (ell(100, -18, 80, 9), '#9aa0dc', .8, 9)], 6.5); ctx.restore()
HATS['tophat'] = h_tophat
SP.update({
 'tanuki': d(SP['raccoon'], fur='#b08a5c', dk='#5a2c50', hi='#f4dcac', light='#fbecd0', ldk='#c49aa4', hair='#7a5238', hdk='#36182e', hhi='#c89a68', mark='#4a3038', iris=('#3a1a08', '#b8741c', '#ffe08a')),
 'shiba':  d(SP['fox'], fur='#e8a050', dk='#94404e', hair='#c87834', hdk='#6e2c3c', hhi='#ffd08a', mark='#a85c34', iris=('#3a1a08', '#8a4a1c', '#ffc870'), sn=.72),
 'poodle': d(SP['retriever'], fur='#f0dcf0', dk='#9470b4', hi='#ffffff', light='#ffffff', ldk='#c0a8dc', hair='#e0bce4', hdk='#7c5a9c', hhi='#fff0ff', mark='#c8a4d4', nose='#5a3454', iris=('#3a1a5a', '#8a5ac8', '#f0d0ff')),
 'hare':   d(SP['rabbit'], fur='#b8865c', dk='#6a3850', hi='#f8dcb0', hair='#8a5638', hdk='#40202e', hhi='#d8a070', mark='#7a4a34', iris=('#1a3a1a', '#5a9a3a', '#e0ffa0')),
 'seal':   d(SP['otter'], fur='#8494b4', dk='#34386c', hi='#e0ecff', light='#f0f4ff', ldk='#a0a8d4', hair='#6a7aa0', hdk='#282c5c', hhi='#a8bce0', mark='#4c5884', nose='#1c1a34', iris=('#0a1a3a', '#2a5a9a', '#b8e8ff')),
 'walrus': d(SP['bear'], fur='#b07a68', dk='#5a2848', hi='#f0c8a8', light='#f0d4c0', ldk='#c090a0', hair='#6a3c3c', hdk='#341430', hhi='#b87a68', tusk=True, thin=True),
})
