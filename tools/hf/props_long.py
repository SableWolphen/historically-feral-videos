"""Extra things to draw for the long history videos. Origin: x,y is the middle of the bottom. s is size."""
import math, random, cairo, scene as S, rig as R
from rig import P, cel, flat, curve, line, ellipse_path, poly_path, jag, OUT, INK
L_ = {}
def pr(f): L_[f.__name__] = f; return f
box = lambda c, x, y, w, h, k, lw=OUT: cel(c, poly_path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)]), k, light=(10, -8), lw=lw)
@pr
def fort(c, t, o):
    box(c, -420, -210, 840, 230, '#b89a84'); [box(c, -420 + i * 105, -262, 62, 56, '#c4a892', 7) for i in range(8)]
    for r in (0, 1): [flat(c, P(('M', -372 + i * 124, -40 - r * 84), ('L', -372 + i * 124, -76 - r * 84), ('C', -372 + i * 124, -104 - r * 84, -324 + i * 124, -104 - r * 84, -324 + i * 124, -76 - r * 84), ('L', -324 + i * 124, -40 - r * 84), ('Z',)), '#3a2c34', lw=6) for i in range(6)]
    line(c, [(0, -260), (0, -470)], lw=12); cel(c, P(('M', 4, -466), ('Q', 70, -490 + 8 * math.sin(t * 3), 150, -456), ('L', 146, -372), ('Q', 70, -400, 4, -376), ('Z',)), '#c8584a', light=(6, -6), lw=7)
@pr
def whiteflag(c, t, o): line(c, [(-120, 0), (-120, -560)], lw=16); cel(c, P(('M', -112, -556), ('C', -20, -600, 90, -500, 240, -560), ('L', 232, -300), ('C', 90, -250, -20, -350, -112, -300), ('Z',)), '#ffffff', light=(-10, -10), lw=OUT); [curve(c, (x, -540), (x + 16, -470), (x - 10, -400), (x + 8, -320), lw=5, c='#b8b0c0') for x in (-30, 70, 160)]
@pr
def tent(c, t, o): cel(c, P(('M', -260, 0), ('L', 0, -330), ('L', 260, 0), ('Z',)), o or '#d8c49a', light=(16, -8), lw=OUT); flat(c, P(('M', -60, 0), ('L', 0, -250), ('L', 60, 0), ('Z',)), '#4a3a34', lw=7); line(c, [(0, -330), (0, -372)], lw=9)
@pr
def grave(c, t, o): cel(c, P(('M', -90, 0), ('L', -90, -170), ('C', -90, -280, 90, -280, 90, -170), ('L', 90, 0), ('Z',)), '#b8b4b8', light=(10, -8), lw=OUT); line(c, [(0, -210), (0, -110)], lw=9); line(c, [(-32, -178), (32, -178)], lw=9); cel(c, P(('M', -140, 10), ('Q', 0, -44, 140, 10), ('Z',)), '#8a7a5a', lw=7)
@pr
def sack(c, t, o): cel(c, P(('M', -130, 0), ('C', -190, -120, -130, -230, -60, -250), ('L', -90, -300), ('L', 90, -300), ('L', 60, -250), ('C', 140, -220, 190, -110, 130, 0), ('Z',)), '#c8a672', light=(14, -8), lw=OUT); line(c, [(-64, -252), (64, -252)], lw=12, c='#7a4a2e'); S.text(c, (o or '').upper(), 0, -100, 62, '#4a2e1c', font='Bangers', stroke=0, shadow=False)
@pr
def potatoes(c, t, o):
    r = random.Random(4)
    for j, n in enumerate((6, 5, 3, 1)): [cel(c, ellipse_path((i - (n - 1) / 2) * 96 + r.uniform(-8, 8), -36 - j * 58, 56, 42, r.uniform(-.4, .4)), ('#c49a62', '#b88a52', '#d0a870')[(i + j) % 3], light=(6, -6), lw=7) for i in range(n)]
@pr
def saltpile(c, t, o): cel(c, P(('M', -300, 0), ('C', -170, -60, -90, -250, 0, -260), ('C', 90, -250, 170, -60, 300, 0), ('Z',)), '#f6f2f6', light=(16, -10), lw=OUT); [flat(c, ellipse_path(x, y, 5, 5), '#b0a8b8', ink=False) for x, y in ((-120, -40), (-40, -120), (60, -70), (130, -40), (10, -190), (-200, -20), (180, -16))]
@pr
def cup(c, t, o):
    c.set_line_width(44); c.set_source_rgb(*R.col(INK)); c.new_sub_path(); c.arc(140, -110, 56, -1.4, 1.5); c.stroke(); c.set_line_width(24); c.set_source_rgb(*R.col('#f2ead8')); c.new_sub_path(); c.arc(140, -110, 56, -1.4, 1.5); c.stroke()
    cel(c, P(('M', -140, -210), ('L', 140, -210), ('C', 140, -70, 90, 0, 0, 0), ('C', -90, 0, -140, -70, -140, -210), ('Z',)), '#f2ead8', light=(14, -8), lw=OUT); flat(c, ellipse_path(0, -210, 140, 34), '#4a2a1c', lw=7)
    for x in (-50, 0, 50): curve(c, (x, -260), (x + 24 * math.sin(t * 2 + x), -310), (x - 24 * math.sin(t * 2 + x), -360), (x, -410), lw=9, c='#e8e0e8')
@pr
def factory(c, t, o):
    box(c, -380, -230, 760, 230, '#a8705a'); [cel(c, P(('M', -380 + i * 190, -228), ('L', -380 + i * 190, -330), ('L', -190 + i * 190, -228), ('Z',)), '#8a5a4a', lw=8) for i in range(4)]; [box(c, x, -560, 74, 300, '#8a5a4a') for x in (180, 290)]
    [flat(c, poly_path([(-340 + i * 92, -150), (-284 + i * 92, -150), (-284 + i * 92, -70), (-340 + i * 92, -70)]), '#f0d890', lw=6) for i in range(8)]
    for x in (217, 327): [flat(c, ellipse_path(x + 30 * i + 10 * math.sin(t + i), -590 - i * 54, 40 + i * 14, 32 + i * 10), '#8a8490', lw=6) for i in range(3)]
@pr
def wagon(c, t, o):
    cel(c, P(('M', -260, -160), ('C', -290, -420, 290, -420, 260, -160), ('Z',)), '#f0e6d0', light=(14, -10), lw=OUT); [curve(c, (x, -164), (x - 6, -260), (x - 4, -320), (x, -352), lw=6, c='#a89880') for x in (-130, 0, 130)]; cel(c, P(('M', -290, -170), ('L', 290, -170), ('L', 250, -80), ('L', -250, -80), ('Z',)), '#8a5a3a', lw=OUT)
    for x, r in ((-180, 88), (180, 88)): c.new_sub_path(); c.arc(x, -r + 8, r, 0, 7); c.set_source_rgb(*R.col(INK)); c.set_line_width(28); c.stroke(); c.new_sub_path(); c.arc(x, -r + 8, r, 0, 7); c.set_source_rgb(*R.col('#a87848')); c.set_line_width(13); c.stroke(); [line(c, [(x, -r + 8), (x + math.cos(a * .785 + .2) * r, -r + 8 + math.sin(a * .785 + .2) * r)], lw=8) for a in range(8)]
@pr
def cabin(c, t, o):
    box(c, -230, -220, 460, 220, '#9a6a44'); [line(c, [(-226, -44 - i * 44), (226, -44 - i * 44)], lw=5, c='#5a3a24') for i in range(4)]; cel(c, P(('M', -280, -210), ('L', 0, -390), ('L', 280, -210), ('Z',)), o or '#6a4a34', lw=OUT); flat(c, poly_path([(-46, 0), (-46, -140), (46, -140), (46, 0)]), '#4a2e1c', lw=7); flat(c, poly_path([(100, -160), (170, -160), (170, -96), (100, -96)]), '#f0d890', lw=6)
@pr
def church(c, t, o): box(c, -200, -260, 330, 260, '#d8ccb8'); box(c, 60, -440, 150, 440, '#cbbea8'); cel(c, P(('M', 40, -436), ('L', 135, -640), ('L', 230, -436), ('Z',)), '#6a5a68', lw=OUT); line(c, [(135, -640), (135, -720)], lw=10); line(c, [(108, -690), (162, -690)], lw=10); cel(c, P(('M', -230, -256), ('L', -80, -360), ('L', 70, -256), ('Z',)), '#6a5a68', lw=8); [flat(c, P(('M', x, -80), ('L', x, -150), ('C', x, -190, x + 50, -190, x + 50, -150), ('L', x + 50, -80), ('Z',)), '#8ac0d8', lw=6) for x in (-160, -70)]
@pr
def cannon(c, t, o): cel(c, P(('M', -190, -190), ('L', 250, -240), ('L', 262, -150), ('L', -180, -86), ('C', -230, -100, -230, -180, -190, -190), ('Z',)), '#5a5a68', light=(6, -12), lw=OUT); c.new_sub_path(); c.arc(-40, -84, 84, 0, 7); c.set_source_rgb(*R.col(INK)); c.set_line_width(30); c.stroke(); c.new_sub_path(); c.arc(-40, -84, 84, 0, 7); c.set_source_rgb(*R.col('#a87848')); c.set_line_width(14); c.stroke(); [line(c, [(-40, -84), (-40 + math.cos(a) * 84, -84 + math.sin(a) * 84)], lw=8) for a in [i * .785 for i in range(8)]]
@pr
def crowngold(c, t, o): cel(c, P(('M', -170, 0), ('L', -200, -190), ('L', -100, -90), ('L', 0, -240), ('L', 100, -90), ('L', 200, -190), ('L', 170, 0), ('Z',)), '#f0b638', light=(10, -10), lw=OUT); [cel(c, ellipse_path(x, y, 22, 22), k, lw=6) for x, y, k in ((-200, -200, '#f6d060'), (0, -252, '#f6d060'), (200, -200, '#f6d060'), (-90, -36, '#c8323a'), (0, -40, '#3a78c8'), (90, -36, '#c8323a'))]
@pr
def newspaper(c, t, o): c.save(); c.rotate(-.05); cel(c, poly_path([(-230, -330), (230, -330), (230, 0), (-230, 0)]), '#f2ead6', light=(8, -8), lw=OUT); S.text(c, (o or 'EXTRA').replace('_', ' ').upper(), 0, -236, min(92, 760 / max(4, len(o or 'EXTRA'))), '#2a1a18', font='Bangers', stroke=0, shadow=False); line(c, [(-200, -206), (200, -206)], lw=6); [line(c, [(x, -170 + i * 30), (x + 180, -170 + i * 30)], lw=6, c='#a89c88') for x in (-200, 20) for i in range(5)]; c.restore()
@pr
def bottle(c, t, o): cel(c, P(('M', -62, 0), ('L', -62, -210), ('C', -62, -270, -26, -270, -26, -330), ('L', -26, -400), ('L', 26, -400), ('L', 26, -330), ('C', 26, -270, 62, -270, 62, -210), ('L', 62, 0), ('Z',)), '#5a8a5a', light=(10, -4), lw=OUT); flat(c, poly_path([(-58, -190), (58, -190), (58, -70), (-58, -70)]), '#f2ead6', lw=6); S.text(c, (o or 'XXX').upper(), 0, -108, 56, '#8a1f1f', font='Bangers', stroke=0, shadow=False)
@pr
def pyramid(c, t, o): cel(c, P(('M', -420, 0), ('L', 0, -520), ('L', 420, 0), ('Z',)), '#e0bc7a', light=(60, 0), lw=OUT); [line(c, [(-420 + i * 74, -92 * i), (420 - i * 74, -92 * i)], lw=5, c='#a8824a') for i in range(1, 5)]
@pr
def temple(c, t, o):
    for j, (w, y) in enumerate(((900, 0), (660, -170), (420, -340))): box(c, -w / 2, y - 150, w, 150, ('#d8b27a', '#e0bc86', '#e8c894')[j]); [flat(c, poly_path([(x, y), (x + 34, y), (x + 34, y - 116), (x, y - 116)]), '#7a5a44', lw=5) for x in range(int(-w / 2) + 30, int(w / 2) - 40, 72)]
    cel(c, P(('M', -60, 10), ('L', -34, -340), ('L', 34, -340), ('L', 60, 10), ('Z',)), '#f0d8a8', lw=8)
@pr
def bulb(c, t, o):
    g = cairo.RadialGradient(0, -260, 20, 0, -260, 330); g.add_color_stop_rgba(0, 1, .92, .5, .7); g.add_color_stop_rgba(1, 1, .9, .5, 0); c.set_source(g); c.arc(0, -260, 330, 0, 7); c.fill(); cel(c, P(('M', -54, -96), ('C', -60, -170, -140, -190, -140, -290), ('C', -140, -470, 140, -470, 140, -290), ('C', 140, -190, 60, -170, 54, -96), ('Z',)), '#ffe9a0', light=(12, -10), lw=OUT); box(c, -52, -96, 104, 84, '#8a8490'); [line(c, [(-52, -72 + i * 26), (52, -72 + i * 26)], lw=5) for i in range(3)]; curve(c, (-40, -100), (-60, -330), (60, -330), (40, -100), lw=8, c='#c86a1c')
@pr
def powerpole(c, t, o): line(c, [(0, 10), (0, -760)], lw=40); line(c, [(0, 10), (0, -760)], lw=24, c='#8a5a3a'); [(line(c, [(-190, y), (190, y)], lw=30), line(c, [(-190, y), (190, y)], lw=16, c='#8a5a3a'), [curve(c, (x, y - 14), (x + 300, y + 70), (x + 600, y + 70), (x + 1100, y - 40), lw=6) for x in (-170, 0, 170)]) for y in (-700, -580)]
@pr
def wreck(c, t, o):
    c.save(); c.rotate(.24); S.prop(c, 'ship', 0, -60, 1.0, 0, opt=o or '#d8ccb8'); c.restore(); cel(c, P(('M', -420, 40), *jag([(-420, 40), (-330, -30), (-240, 0), (-120, -56), (0, -6), (130, -50), (250, 0), (330, -36), (420, 40)], 8), ('Z',)), '#7a7480', lw=8)
@pr
def iceship(c, t, o): c.save(); c.rotate(-.10); S.prop(c, 'ship', 0, -40, 1.0, 0, opt='#e8e4ee'); c.restore(); cel(c, P(('M', -520, 60), *jag([(-520, 60), (-440, -50), (-350, -8), (-250, -90), (-160, -20), (-40, -70), (80, -12), (180, -96), (270, -10), (380, -66), (520, 60)], 8), ('Z',)), '#dcecf4', light=(8, -10), lw=OUT)
@pr
def hut(c, t, o): cel(c, P(('M', -230, 0), ('L', -230, -130), ('L', 0, -290), ('L', 230, -130), ('L', 230, 0), ('Z',)), '#8a6a4a', lw=OUT); cel(c, P(('M', -270, -110), ('L', 0, -310), ('L', 270, -110), ('L', 230, -90), ('L', 0, -262), ('L', -230, -90), ('Z',)), '#e8f0f4', light=(6, -8), lw=8); flat(c, poly_path([(-40, 0), (-40, -120), (40, -120), (40, 0)]), '#3a2a24', lw=7)
@pr
def polarflag(c, t, o): line(c, [(0, 0), (0, -520)], lw=14); k = dict(norway=('#c83a44', '#2a3f7a'), britain=('#2a3f7a', '#c83a44')).get(o, ('#c83a44', '#ffffff')); cel(c, P(('M', 6, -514), ('Q', 140, -550 + 10 * math.sin(t * 3), 290, -510), ('L', 286, -320), ('Q', 140, -360, 6, -326), ('Z',)), k[0], light=(6, -6), lw=8); line(c, [(8, -420), (286, -416)], lw=44, c='#ffffff'); line(c, [(100, -520), (100, -338)], lw=44, c='#ffffff'); line(c, [(8, -420), (286, -416)], lw=20, c=k[1]); line(c, [(100, -520), (100, -338)], lw=20, c=k[1])
@pr
def dustwall(c, t, o):
    for j, k in enumerate(('#6a5040', '#7e6048', '#947254')): [flat(c, ellipse_path(-1100 + i * 250 + j * 80 + 14 * math.sin(t + i), -330 + j * 150 + 40 * math.sin(i * 2.1 + j), 230, 200), k, lw=6) for i in range(10)]
@pr
def still(c, t, o): cel(c, P(('M', -210, 0), ('L', -210, -170), ('C', -210, -300, 10, -300, 10, -170), ('L', 10, 0), ('Z',)), '#c87a44', light=(14, -8), lw=OUT); curve(c, (-100, -270), (-90, -430), (120, -420), (170, -220), lw=34); curve(c, (-100, -270), (-90, -430), (120, -420), (170, -220), lw=18, c='#d8905a'); S.prop(c, 'barrel', 200, 0, .7, t)
@pr
def bones(c, t, o): [S.prop(c, 'bone', x, y, z, t) for x, y, z in ((-90, 0, 1.0), (60, -20, .9), (0, -60, .8))]
@pr
def letter(c, t, o): c.save(); c.rotate(-.06); cel(c, poly_path([(-190, -280), (190, -280), (190, 0), (-190, 0)]), '#f4e8c8', light=(8, -8), lw=OUT); [curve(c, (-150, -230 + i * 36), (-60, -240 + i * 36), (40, -220 + i * 36), (150 - (i % 3) * 50, -230 + i * 36), lw=6, c='#6a5244') for i in range(6)]; cel(c, ellipse_path(120, -30, 28, 28), '#c8323a', lw=6); c.restore()
@pr
def cans(c, t, o): [(box(c, x - 58, y - 130, 116, 130, '#b8b4b8'), flat(c, ellipse_path(x, y - 130, 58, 16), '#d8d4d8', lw=6), flat(c, poly_path([(x - 56, y - 96), (x + 56, y - 96), (x + 56, y - 34), (x - 56, y - 34)]), '#c8584a', lw=5)) for x, y in ((-130, 0), (0, 0), (130, 0), (-65, -132), (65, -132))]
@pr
def goat(c, t, o):
    k = o or '#e8e0d4'; [box(c, x, -130, 34, 130, k, 7) for x in (-150, -90, 70, 120)]; cel(c, P(('M', -190, -190), ('C', -200, -330, 120, -330, 150, -250), ('C', 190, -140, 130, -110, 60, -110), ('L', -130, -110), ('C', -190, -110, -200, -150, -190, -190), ('Z',)), k, light=(14, -10), lw=OUT); cel(c, P(('M', 110, -250), ('L', 170, -400), ('C', 200, -440, 260, -420, 330, -350), ('C', 350, -320, 310, -296, 260, -300), ('L', 200, -200), ('Z',)), k, light=(8, -10), lw=OUT)
    for d in (0, 26): curve(c, (196 + d, -412), (180 + d, -500), (120 + d, -520), (90 + d, -490), lw=22); curve(c, (196 + d, -412), (180 + d, -500), (120 + d, -520), (90 + d, -490), lw=10, c='#a89070')
    flat(c, ellipse_path(252, -372, 12, 12), '#1c1518', ink=False); cel(c, P(('M', 286, -300), ('L', 300, -230), ('L', 262, -298), ('Z',)), '#c8bca8', lw=6); cel(c, P(('M', 176, -392), ('L', 100, -400), ('L', 160, -352), ('Z',)), k, lw=6)
@pr
def blast(c, t, o):
    for r, k in ((420, '#c8442f'), (310, '#f0902c'), (190, '#ffd75e'), (90, '#fff6d0')): pts = [(math.cos(i * math.pi / 14) * r * (1 if i % 2 else .74), -300 + math.sin(i * math.pi / 14) * r * (1 if i % 2 else .74)) for i in range(28)]; flat(c, poly_path(pts), k, lw=8 if r == 420 else 0)
@pr
def walls(c, t, o):
    for x in range(-1000, 1100, 420): box(c, x, -430, 150, 430, '#b89a7a'); [box(c, x - 8 + i * 58, -486, 44, 60, '#c4a888', 6) for i in range(3)]; box(c, x + 150, -300, 270, 300, '#c4a888'); [box(c, x + 160 + i * 66, -346, 42, 50, '#ccb294', 6) for i in range(4)]
_old = S.prop
def prop(ctx, kind, x, y, s=1.0, t=0.0, mood='day', opt=None):
    if kind in L_: ctx.save(); ctx.translate(x, y); ctx.scale(s, s); L_[kind](ctx, t, opt); ctx.restore()
    else: _old(ctx, kind, x, y, s, t, mood, opt)
S.prop = prop
@pr
def lantern(c, t, o):
    g = cairo.RadialGradient(0, -120, 10, 0, -120, 300); g.add_color_stop_rgba(0, 1, .85, .4, .8); g.add_color_stop_rgba(1, 1, .8, .4, 0); c.set_source(g); c.arc(0, -120, 300, 0, 7); c.fill(); curve(c, (-60, -210), (-60, -310), (60, -310), (60, -210), lw=9); box(c, -62, -200, 124, 170, '#ffe28a'); box(c, -80, -34, 160, 34, '#6a5a5a'); box(c, -74, -226, 148, 32, '#6a5a5a'); [line(c, [(x, -196), (x, -34)], lw=7) for x in (-24, 24)]
@pr
def mast(c, t, o):
    for a, b in (((-90, 0), (-10, -760)), ((90, 0), (10, -760)), ((-150, 0), (-90, 0)), ((90, 0), (150, 0))): line(c, [a, b], lw=16)
    for i in range(8): w0, w1 = 90 - i * 10, 80 - i * 10; y0, y1 = -i * 95, -(i + 1) * 95; line(c, [(-w0, y0), (w1, y1)], lw=8); line(c, [(w0, y0), (-w1, y1)], lw=8); line(c, [(-w1, y1), (w1, y1)], lw=8)
    [curve(c, (0, -750), (d * 160, -500), (d * 300, -240), (d * 420, 0), lw=5) for d in (-1, 1)]
    for r in (70, 130, 190):
        for q in (0, math.pi): c.new_sub_path(); c.arc(0, -770, r + 8 * math.sin(t * 4), q - .55, q + .55); c.set_source_rgb(*R.col('#ffd23a')); c.set_line_width(13); c.stroke()
    cel(c, ellipse_path(0, -770, 24, 24), '#e8443a', lw=7)
@pr
def dustwall(c, t, o):   # a rolling black wall of dirt with a solid base
    r = random.Random(7); flat(c, poly_path([(-1350, 60), (-1350, -420), (1350, -420), (1350, 60)]), '#3a2a22', ink=False)
    for j, k in enumerate(('#2e211b', '#3a2a22', '#463329', '#523d31')):
        for i in range(22): x = -1350 + i * 128 + r.uniform(-40, 40); y = -470 + j * 145 + r.uniform(-60, 50); q = r.uniform(80, 165); flat(c, ellipse_path(x + 10 * math.sin(t + i), y, q, q * .86), k, lw=0 if j % 2 else 5, ink=not j % 2); curve(c, (x - q * .5, y - q * .2), (x - q * .2, y - q * .6), (x + q * .3, y - q * .55), (x + q * .45, y - q * .1), lw=4, c='#6a5040')
# ---- drawings for the test Shorts (277 to 286)
@pr
def meteor(c, t, o):
    for r, k in () if o == 'rock' else ((1.0, '#e8542f'), (.72, '#f59a34'), (.44, '#ffe07a')): flat(c, P(('M', -70 * r, -90), ('C', 40, -260 * r - 40, 230 * r, -470 * r - 60 + 14 * math.sin(t * 20), 420 * r, -640 * r), ('C', 330 * r, -420 * r, 240 * r, -170 * r, 90 * r, -20), ('Z',)), k, lw=8 if r == 1 else 0, ink=r == 1)
    cel(c, poly_path([(-120, -60), (-90, -150), (-10, -186), (80, -150), (112, -60), (70, 20), (-20, 44), (-100, 10)]), '#5a5058', light=(12, -10), lw=OUT); [flat(c, ellipse_path(x, y, a, a * .8), '#3e363e', lw=5) for x, y, a in ((-40, -90, 26), (40, -40, 20), (30, -120, 14), (-50, -10, 16))]
@pr
def pants(c, t, o):   # hanging on a line; o='fire' when they go up
    line(c, [(-420, -560), (420, -560)], lw=9)
    if o == 'fire': L_['blast'](c, t, None)
    cel(c, P(('M', -130, -556), ('L', 130, -556), ('L', 168, -60), ('L', 40, -50), ('L', 4, -380), ('L', -36, -50), ('L', -168, -60), ('Z',)), '#6a5a3a' if o == 'fire' else '#5a7a9a', light=(12, -8), lw=OUT); line(c, [(-134, -510), (134, -510)], lw=8); [flat(c, poly_path([(x - 12, -600), (x + 12, -600), (x + 12, -536), (x - 12, -536)]), '#e0b878', lw=6) for x in (-90, 90)]
    if o == 'fire': [flat(c, P(('M', x - 40, -60), ('Q', x - 60, -190, x, -270 + 20 * math.sin(t * 11 + x)), ('Q', x + 60, -170, x + 40, -60), ('Z',)), k, lw=6) for x, k in ((-100, '#f59a34'), (100, '#e8542f'), (0, '#ffd75e'))]
@pr
def xraybox(c, t, o): box(c, -210, -640, 420, 640, '#a86a3e', OUT); box(c, -240, -690, 480, 64, '#8a5230'); flat(c, ellipse_path(0, -660, 92, 26), '#8af0a0', lw=8); box(c, -150, -170, 300, 150, '#3a2a24'); [flat(c, ellipse_path(x, -40, 54, 26), '#c87a5a', lw=6) for x in (-66, 66)]; S.text(c, 'X-RAY', 0, -430, 104, '#ffe07a', font='Bangers', stroke=8, shadow=False); S.text(c, 'SHOE FITTER', 0, -340, 58, '#ffffff', font='Bangers', stroke=6, shadow=False)
@pr
def footbones(c, t, o):   # what you see in the little window
    flat(c, ellipse_path(0, -380, 430, 380), '#123a24', lw=16)
    for d in (-1, 1):
        c.save(); c.translate(d * 170, -360); c.scale(d, 1)
        flat(c, P(('M', -96, -190), ('C', -110, 60, -100, 230, 0, 250), ('C', 90, 230, 96, 60, 90, -120), ('C', 80, -250, -80, -270, -96, -190), ('Z',)), '#2a7a48', lw=7)
        for i, x in enumerate((-66, -28, 8, 42, 72)): q = 14 * math.sin(t * 7 + i); h = (0, 8, 22, 44, 70)[i]; [line(c, [(x * .9, y0 + h + (q if y0 < -120 else 0)), (x, y1 + h + (q if y0 < -120 else 0))], lw=20 - i, c='#b8ffc8') for y0, y1 in ((-216, -184), (-168, -128), (-112, -10))]
        flat(c, ellipse_path(0, 60, 58, 44), '#b8ffc8', lw=0, ink=False); flat(c, ellipse_path(0, 170, 48, 60), '#b8ffc8', lw=0, ink=False); c.restore()
@pr
def lift(c, t, o):   # an elevator car on its cables; o='snap' when they go
    for x in (-60, -20, 20, 60): curve(c, (x, -620), (x + (40 * math.sin(t * 9 + x) if o == 'snap' else 0), -760), (x + (90 if x > 0 else -90 if o == 'snap' else 0) * (o == 'snap'), -900), (x, -1500 if o != 'snap' else -980), lw=9)
    box(c, -230, -620, 460, 620, '#c8a058', OUT); box(c, -190, -560, 380, 540, '#e8d8a8'); line(c, [(0, -560), (0, -20)], lw=9); [flat(c, poly_path([(x, -500), (x + 90, -500), (x + 90, -330), (x, -330)]), '#8ac0d8', lw=7) for x in (-140, 50)]
    if o == 'snap': [line(c, [(x, 60), (x, 260 + 60 * math.sin(t * 13 + x))], lw=10, c='#ffffff') for x in (-190, -90, 10, 110, 200)]
@pr
def gauge(c, t, o):
    c.new_sub_path(); cel(c, ellipse_path(0, -330, 330, 330), '#2a2a34', light=(0, 0), lw=16); c.new_sub_path(); c.arc(0, -330, 260, math.pi * 1.15, math.pi * 1.85); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.stroke(); S.text(c, 'E', -210, -330, 120, '#ff5a4a', font='Bangers', stroke=0, shadow=False); S.text(c, 'F', 210, -330, 120, '#8af0a0', font='Bangers', stroke=0, shadow=False); a = math.pi * 1.17 + .03 * math.sin(t * 14); line(c, [(0, -300), (240 * math.cos(a), -300 + 240 * math.sin(a))], lw=20, c='#ff5a4a'); flat(c, ellipse_path(0, -300, 34, 34), '#ffffff', lw=8); S.text(c, 'FUEL', 0, -140, 110, '#ffffff', font='Bangers', stroke=0, shadow=False)
@pr
def bolts(c, t, o):
    for x, w, k, l in ((-190, 62, '#a8b0bc', 'RIGHT'), (190, 48, '#c88a5a', 'WRONG')): cel(c, poly_path([(x - w * 1.7, -560), (x + w * 1.7, -560), (x + w * 1.7, -460), (x - w * 1.7, -460)]), k, light=(8, -6), lw=OUT); cel(c, poly_path([(x - w, -460), (x + w, -460), (x + w, -120), (x, -70), (x - w, -120)]), k, light=(8, -6), lw=OUT); [line(c, [(x - w, -430 + i * 46), (x + w, -410 + i * 46)], lw=7) for i in range(7)]; S.text(c, l, x, 30, 96, '#ffffff', font='Bangers', stroke=8, shadow=False)
@pr
def cell(c, t, o): cel(c, P(('M', -330, 0), ('L', -330, -220), ('C', -330, -430, 330, -430, 330, -220), ('L', 330, 0), ('Z',)), '#9a9088', light=(16, -10), lw=OUT); [line(c, [(x, y), (x + 90, y)], lw=5, c='#6a625c') for x, y in ((-250, -120), (120, -200), (-200, -260), (170, -90), (-60, -330))]; flat(c, P(('M', -90, 0), ('L', -90, -170), ('C', -90, -250, 90, -250, 90, -170), ('L', 90, 0), ('Z',)), '#241c20', lw=9); [line(c, [(x, 0), (x, -214)], lw=13, c='#5a5a68') for x in (-50, 0, 50)]
@pr
def twotrains(c, t, o): g = 0 if o == 'boom' else max(0, 260 - 120 * t); c.save(); c.translate(-300 - g, 0); c.scale(.8, .8); S.prop(c, 'train', 0, 0, 1, t); c.restore(); c.save(); c.translate(300 + g, 0); c.scale(-.8, .8); S.prop(c, 'train', 0, 0, 1, t); c.restore(); (L_['blast'](c, t, None) if o == 'boom' else None)
@pr
def bigcloud(c, t, o):
    r = random.Random(3); k = ('#3a3038', '#4a3c44', '#5c4a50') if o != 'snow' else ('#b8c8dc', '#d0dcea', '#eaf2fa')
    for j in range(3): [flat(c, ellipse_path(-620 + i * 175 + r.uniform(-30, 30) + 12 * math.sin(t * 1.5 + i), -820 + j * 250 + r.uniform(-60, 60), r.uniform(150, 230), r.uniform(130, 200)), k[j], lw=6) for i in range(8)]
@pr
def airliner(c, t, o):   # whole plane, nose to the right; o='army' for the old green bomber, 'slide' nose down
    if o == 'slide': c.rotate(.16)
    g = o == 'army'; b, w = ('#6a7a4a', '#4e5c36') if g else ('#f2f4f8', '#b8c0cc')
    cel(c, poly_path([(-60, -20), (60, -20), (-130, -190), (-190, -190)]), w, lw=OUT)
    cel(c, poly_path([(-400, -30), (-300, -30), (-390, -250), (-470, -250)]), '#d84a4a' if not g else w, lw=OUT)
    cel(c, P(('M', -450, -40), ('C', -300, -90, 200, -92, 330, -78), ('C', 440, -64, 470, -20, 420, 14), ('C', 330, 60, -200, 66, -450, -10), ('Z',)), b, light=(0, -16), lw=OUT)
    if not g: line(c, [(-420, 2), (430, 2)], lw=12, c='#d84a4a')
    [flat(c, ellipse_path(x, -38, 13, 16), '#8ac0d8', lw=5) for x in range(-250, 280, 54)]; flat(c, poly_path([(345, -66), (398, -56), (424, -26), (350, -26)]), '#8ac0d8', lw=7)
    cel(c, poly_path([(-40, 6), (110, 6), (-90, 190), (-190, 190)]), w, light=(0, -10), lw=OUT); cel(c, ellipse_path(20, 92, 78, 34), '#8a929e' if not g else '#3e4a2c', lw=OUT)
    if g: flat(c, ellipse_path(100, 92, 12, 30 + 70 * abs(math.sin(t * 25))), '#e0e0e0', lw=5)
@pr
def pilotout(c, t, o):   # the front of the plane, seen from the side, with the captain folded back over the roof
    f = 10 * math.sin(t * 22)
    cel(c, P(('M', -700, -360), ('L', 40, -360), ('C', 250, -350, 470, -190, 470, -60), ('C', 460, 60, 240, 120, 40, 120), ('L', -700, 120), ('Z',)), '#f2f4f8', light=(0, -22), lw=OUT); line(c, [(-700, 10), (440, 10)], lw=26, c='#d84a4a')
    [flat(c, P(('M', x - 34, -70), ('C', x - 34, -170, x + 34, -170, x + 34, -70), ('C', x + 34, -30, x - 34, -30, x - 34, -70), ('Z',)), '#8ac0d8', lw=8) for x in (-460, -330, -200)]
    flat(c, poly_path([(70, -330), (190, -300), (170, -170), (70, -170)]), '#2a2438', lw=11); flat(c, poly_path([(215, -290), (340, -190), (330, -160), (205, -170)]), '#8ac0d8', lw=9)
    R.limb(c, ((110, -230), (80, -370), (-20, -420 + f * .4)), 128, '#2a3a5a', w2=118); R.limb(c, ((-20, -430 + f * .4), (-150, -470 + f), (-300, -440 + f * 2)), 58, '#2a3a5a', w2=46); R.limb(c, ((-20, -400), (-140, -400 + f), (-270, -372 + f * 2)), 58, '#2a3a5a', w2=46)
    [flat(c, ellipse_path(x, y + f * 2, 34, 28), '#b87a4a', lw=8) for x, y in ((-312, -440), (-282, -372))]
    cel(c, ellipse_path(-110, -520 + f, 92, 82), '#b87a4a', lw=OUT); cel(c, ellipse_path(-196, -506 + f, 58, 40), '#f4e4cc', lw=OUT); flat(c, ellipse_path(-250, -516 + f, 20, 16), '#2a2438', lw=5); cel(c, P(('M', -70, -590 + f), ('C', 20, -640 + f * 3, 90, -600 + f * 3, 110, -560 + f * 4), ('C', 40, -540 + f * 2, -10, -520 + f, -50, -520 + f), ('Z',)), '#8a5230', lw=OUT)
    flat(c, ellipse_path(-140, -552 + f, 22, 24), '#ffffff', lw=7); flat(c, ellipse_path(-146, -552 + f, 8, 9), '#2a2438', lw=0, ink=False); flat(c, ellipse_path(-190, -476 + f, 22, 16), '#8a2a3a', lw=6)
    [line(c, [(x + 160 - (t * 900 + x * 3) % 300, y), (x - (t * 900 + x * 3) % 300, y)], lw=9, c='#ffffff') for x, y in ((-300, -640), (300, -480), (-480, -560), (420, -360), (100, -700))]
@pr
def pithouse(c, t, o):   # the hall cut open: upstairs, downstairs, and what was underneath; o='fall' when the floors go
    box(c, -400, -700, 800, 700, '#c8b090', OUT); cel(c, poly_path([(-460, -690), (0, -960), (460, -690)]), '#a8503a', lw=OUT); box(c, -350, -650, 700, 290, '#5a4a5a'); box(c, -350, -320, 700, 290, '#4a3c4a')
    flat(c, P(('M', -470, 0), ('L', 470, 0), ('L', 470, 360), ('L', -470, 360), ('Z',)), '#6a4a34', lw=OUT); flat(c, P(('M', -330, 0), ('L', 330, 0), ('C', 330, 330, -330, 330, -330, 0), ('Z',)), '#2e2018', lw=10); flat(c, P(('M', -318, 90), ('Q', -160, 60 + 14 * math.sin(t * 3), 0, 90), ('Q', 160, 120 - 14 * math.sin(t * 3), 318, 90), ('C', 280, 320, -280, 320, -318, 90), ('Z',)), '#7a6a2a', lw=9)
    if o == 'fall': [cel(c, poly_path([(a, b), (a2, b2), (a2, b2 + 34), (a, b + 34)]), '#8a5a34', lw=9) for a, b, a2, b2 in ((-350, -360, -60, -230), (350, -360, 60, -230), (-350, -40, -80, 60), (350, -40, 80, 60))]
    else: [cel(c, poly_path([(-350, y), (350, y), (350, y + 36), (-350, y + 36)]), '#8a5a34', lw=9) for y in (-362, -36)]
    for i, k in enumerate(('#4a6a4a', '#7a4a8a', '#3a5a8a', '#a87a3a', '#8a3a4a', '#4a7a8a')):
        x = -260 + i * 104; y = -366 if o != 'fall' else -560 + ((t * 620 + i * 137) % 700)
        c.save(); c.translate(x, y); c.rotate(math.sin(t * 6 + i) * .7 if o == 'fall' else 0); cel(c, P(('M', -36, 0), ('L', -28, -110), ('L', 28, -110), ('L', 36, 0), ('Z',)), k, lw=8); hc = ('#c89a6a', '#e8dcc8', '#8a6a5a')[i % 3]; [cel(c, poly_path([(q * 34, -140), (q * 40, -206), (q * 6, -168)]), hc, lw=8) for q in (-1, 1)]; cel(c, ellipse_path(0, -138, 36, 34), hc, lw=8); [flat(c, ellipse_path(q, -142, 6, 8), '#2a2438', lw=0, ink=False) for q in (-12, 12)]; c.restore()
@pr
def school(c, t, o):   # a little prairie school made of dirt bricks; o='off' when the wind takes the roof
    box(c, -300, -330, 600, 330, '#8a6a48', OUT); [line(c, [(x + (30 if j % 2 else 0), -300 + j * 60), (x + 60 + (30 if j % 2 else 0), -300 + j * 60)], lw=6, c='#6a4e34') for j in range(5) for x in range(-280, 200, 110)]
    box(c, -60, -220, 120, 220, '#4a3428', 9); [box(c, x, -230, 100, 90, '#ffe8a0', 9) for x in (-220, 120)]; c.save()
    if o == 'off': c.translate(-60 + 30 * math.sin(t * 3), -200 + 20 * math.sin(t * 5)); c.rotate(.3 + .12 * math.sin(t * 6))
    cel(c, poly_path([(-360, -320), (0, -500), (360, -320), (330, -290), (-330, -290)]), '#7a5a3a', lw=OUT); c.restore()
@pr
def weeds(c, t, o):
    for i, x in enumerate((-190, -70, 60, 190)): h = (330, 420, 360, 300)[i]; q = 12 * math.sin(t * 2 + i); curve(c, (x, 0), (x, -h * .4), (x + q, -h * .7), (x + q, -h), lw=16); [flat(c, ellipse_path(x + q + dx, -h + dy, 34, 34), '#ffd23e', lw=7) for dx, dy in ((-44, 10), (44, 10), (0, -34), (0, 30))]; [flat(c, ellipse_path(x + dx, -h * .4, 40, 16), '#5a8a3a', lw=6) for dx in (-36, 36)]
@pr
def bat(c, t, o): c.rotate(.25 + .35 * math.sin(t * 9)); cel(c, P(('M', -16, 40), ('L', -20, -190), ('C', -52, -300, -56, -430, 0, -450), ('C', 56, -430, 52, -300, 20, -190), ('L', 16, 40), ('Z',)), '#d8a45c', light=(12, -6), lw=OUT); cel(c, ellipse_path(0, 44, 30, 18), '#b8843c', lw=8); [line(c, [(-18, y), (18, y - 12)], lw=6, c='#7a4a2a') for y in (20, -10, -40, -70)]
@pr
def capitol(c, t, o):
    box(c, -760, -300, 1520, 300, '#f0ece4', OUT); [box(c, x, -262, 40, 230, '#ffffff', 7) for x in range(-700, 700, 104)]; box(c, -800, -340, 1600, 46, '#d8d0c4', 9); cel(c, poly_path([(-250, -336), (0, -450), (250, -336)]), '#ffffff', lw=OUT); box(c, -190, -580, 380, 150, '#f0ece4', OUT); [box(c, x, -560, 26, 116, '#ffffff', 6) for x in range(-160, 170, 54)]
    cel(c, P(('M', -180, -580), ('C', -180, -800, -60, -860, 0, -870), ('C', 60, -860, 180, -800, 180, -580), ('Z',)), '#f8f6f0', light=(16, -8), lw=OUT); [curve(c, (x, -580), (x * .95, -740), (x * .5, -830), (0, -866), lw=6) for x in (-90, 0, 90)]; box(c, -34, -940, 68, 76, '#f0ece4', 9); line(c, [(0, -940), (0, -1010)], lw=12); [cel(c, poly_path([(-820 - q * 30, -30 + q * 30), (820 + q * 30, -30 + q * 30), (820 + q * 30, q * 30), (-820 - q * 30, q * 30)]), '#c8c0b4', lw=7) for q in (0, 1)]
@pr
def hospitalbed(c, t, o):   # opt: blanket colour
    [line(c, [(x, -330 if x < 0 else -210), (x, 0)], lw=26, c='#8a98a8') for x in (-430, 430)]; box(c, -430, -190, 860, 70, '#dfe8ee', OUT); cel(c, ellipse_path(-300, -222, 130, 52), '#ffffff', lw=OUT); y = 6 * math.sin(t * 2)
    cel(c, P(('M', -190, -180), ('C', -150, -330 + y, 60, -300 + y, 180, -262), ('C', 300, -290, 380, -260, 420, -180), ('L', 420, -120), ('L', -190, -120), ('Z',)), '#' + (o or '7aa8c8'), light=(0, -14), lw=OUT)
@pr
def protest(c, t, o):   # a sign on a stick; opt: words with _ for spaces
    c.rotate(.05 * math.sin(t * 5)); box(c, -14, -330, 28, 330, '#b8843c', 9); box(c, -230, -620, 460, 300, '#fff6dc', OUT); w = (o or 'NO').replace('_', ' ').split('/'); [S.text(c, z, 0, -470 + (i - (len(w) - 1) / 2) * 110 + 34, 104, '#c8232c', font='Bangers', stroke=0, shadow=False) for i, z in enumerate(w)]
def _shelf(c, wood, dark, cols, lab):
    r = random.Random(4)
    for y in (-760, -520): box(c, -900, y, 1800, 26, wood, 9); x = -870
    for y in (-760, -520):
        x = -860
        while x < 840:
            w = r.uniform(34, 52); h = r.uniform(120, 176); k = r.choice(cols)
            if lab: cel(c, P(('M', x, y), ('L', x + w * .32, y - h * .55), ('L', x + w * .32, y - h), ('L', x + w * .9, y - h), ('L', x + w * .9, y - h * .55), ('L', x + w * 1.22, y), ('Z',)), '#e4f2f4', lw=7); flat(c, poly_path([(x + 8, y - 6), (x + w * .28, y - h * .4), (x + w * .94, y - h * .4), (x + w * 1.12, y - 6)]), k, lw=0, ink=False)
            else: cel(c, P(('M', x, y), ('L', x, y - h * .6), ('Q', x + w * .3, y - h * .7, x + w * .34, y - h), ('L', x + w * .66, y - h), ('Q', x + w * .7, y - h * .7, x + w, y - h * .6), ('L', x + w, y), ('Z',)), k, light=(5, 0), lw=7); box(c, x + 4, y - h * .42, w - 8, h * .22, '#fff3d6', 4)
            x += w + r.uniform(26, 46)
@pr
def barback(c, t, o): box(c, -960, -1010, 1920, 600, '#6a3c22', OUT); _shelf(c, '#8a5430', 0, ('#4a8a4a', '#c87a2a', '#8a3a2a', '#d8b04a', '#3a6a5a'), 0); box(c, -1100, -330, 2200, 330, '#7a4628', OUT); box(c, -1140, -380, 2280, 60, '#a8683c', OUT); [box(c, x, -270, 220, 210, '#8a5230', 7) for x in range(-1050, 1000, 290)]
@pr
def labwall(c, t, o): _shelf(c, '#b8c8c8', 0, ('#6ac87a', '#5aa8d8', '#d86a8a', '#e8c04a', '#a87ad8'), 1); box(c, -1100, -300, 2200, 300, '#c8d4d4', OUT); box(c, -1140, -350, 2280, 56, '#8aa0a4', OUT)
@pr
def crowd(c, t, o):   # rows of heads; opt sick = worried faces
    r = random.Random(8); C = ('#c8784a', '#8a6a5a', '#e8d4b8', '#6a6a78', '#d89a5a', '#a88a6a', '#4a3e44')
    for j in range(4):
        for i in range(13):
            x = -1080 + i * 180 + (90 if j % 2 else 0); y = -520 + j * 170 + 8 * math.sin(t * 5 + i * 1.7 + j); k = r.choice(C); u = r.random(); cel(c, P(('M', x - 86, y + 210), ('C', x - 80, y + 90, x + 80, y + 90, x + 86, y + 210), ('Z',)), r.choice(('#5a7a9a', '#a84a5a', '#6a8a5a', '#8a6a9a', '#c89a4a')), lw=8)
            for q in (-1, 1): (cel(c, poly_path([(x + q * 62, y), (x + q * 66, y - 104), (x + q * 14, y - 56)]), k, lw=8) if u < .6 else cel(c, ellipse_path(x + q * 52, y - 50, 27, 27), k, lw=8))
            cel(c, ellipse_path(x, y, 72, 66), k, light=(8, -6), lw=8); flat(c, ellipse_path(x, y + 24, 32, 23), '#f4e6d2', lw=5); flat(c, ellipse_path(x, y + 12, 10, 7), '#2a2028', lw=0, ink=False)
            for q in (-1, 1): flat(c, ellipse_path(x + q * 27, y - 12, 14, 16), '#ffffff', lw=5); flat(c, ellipse_path(x + q * 27 + 3 * math.sin(t + i), y - 10, 6, 7), '#2a2028', lw=0, ink=False)
            (curve(c, (x - 12, y + 41), (x - 5, y + 30), (x + 5, y + 30), (x + 12, y + 41), lw=5) if o == 'sick' else flat(c, ellipse_path(x, y + 36, 11, 8), '#8a2a3a', lw=4))
@pr
def watertower(c, t, o): [line(c, [(x, 0), (x * .62, -520)], lw=22, c='#7a828e') for x in (-190, 190)]; [line(c, [(-170 + j * 14, -60 - j * 170), (150 - j * 14, -210 - j * 170)], lw=9) for j in range(3)]; line(c, [(0, 0), (0, -520)], lw=18, c='#8a929e'); cel(c, P(('M', -230, -860), ('L', 230, -860), ('L', 230, -600), ('C', 200, -480, -200, -480, -230, -600), ('Z',)), '#e8ecf0', light=(14, -8), lw=OUT); cel(c, poly_path([(-262, -850), (0, -1000), (262, -850)]), '#c84a3a', lw=OUT); (S.text(c, (o or '').replace('_', ' '), 0, -660, 130, '#2a3a6a', font='Bangers', stroke=0, shadow=False) if o else None)
@pr
def hero(c, t, o): box(c, -190, -220, 380, 220, '#a8a49c', OUT); box(c, -220, -250, 440, 44, '#b8b4ac', 9); cel(c, P(('M', -110, -250), ('L', -90, -560), ('C', -60, -620, 60, -620, 90, -560), ('L', 110, -250), ('Z',)), '#8a9a8a', light=(12, -6), lw=OUT); cel(c, poly_path([(70, -560), (230, -720), (262, -690), (110, -500)]), '#8a9a8a', lw=OUT); [cel(c, poly_path([(q * 66, -690), (q * 76, -790), (q * 18, -740)]), '#8a9a8a', lw=8) for q in (-1, 1)]; cel(c, ellipse_path(0, -690, 78, 72), '#9aaa9a', light=(10, -8), lw=OUT); line(c, [(-30, -700), (-14, -700)], lw=8); line(c, [(14, -700), (30, -700)], lw=8); curve(c, (-18, -660), (-8, -652), (8, -652), (18, -660), lw=7)
@pr
def planks(c, t, o):   # inside of a ship or a log cabin: opt ship adds round windows
    k = ('#8a6038', '#9a6c42', '#82582f')
    for i in range(9): box(c, -1400, -1290 + i * 100, 2800, 104, k[i % 3], 7); [line(c, [(x + (i * 370) % 640, -1290 + i * 100), (x + (i * 370) % 640, -1190 + i * 100)], lw=6) for x in range(-1300, 1300, 640)]
    for x in (-1080, -360, 360, 1080): box(c, x - 34, -1290, 68, 910, '#6a4526', OUT)
    if o == 'ship': [(cel(c, ellipse_path(x, -850, 122, 122), '#c8a058', lw=OUT), flat(c, ellipse_path(x, -850, 88, 88), '#7ab8d8', lw=8), curve(c, (x - 70, -830), (x - 30, -860), (x + 30, -810), (x + 70, -835), lw=7, c='#ffffff')) for x in (-720, 0, 720)]
    else: [(box(c, x - 120, -970, 240, 230, '#6a4526', OUT), box(c, x - 94, -944, 188, 178, '#9accdc', 7), line(c, [(x, -944), (x, -766)], lw=9), line(c, [(x - 94, -855), (x + 94, -855)], lw=9)) for x in (-720, 720)]
@pr
def bazaar(c, t, o):   # a street of flat-roofed houses, arches and domes; opt night = lit windows
    r = random.Random(6); K = ('#e8cfa0', '#dcb888', '#f0dcb8', '#d8a878') if o != 'night' else ('#6a5a78', '#5c4e70', '#766480', '#64506c'); W_ = '#ffd870' if o == 'night' else '#7a5a48'; x = -1260
    for tx in (-900, 720): box(c, tx, -640, 74, 640, K[2], OUT); box(c, tx - 16, -520, 106, 30, K[1], 8); cel(c, poly_path([(tx - 12, -640), (tx + 37, -790), (tx + 86, -640)]), '#4a8a8a', lw=OUT)
    i = 0
    while x < 1240:
        w = r.uniform(210, 320); h = r.uniform(250, 420); k = K[i % 4]
        if i % 3 == 1: cel(c, P(('M', x + 20, -h), ('C', x + 10, -h - 130, x + w * .4, -h - 150, x + w / 2, -h - 210), ('C', x + w * .6, -h - 150, x + w - 10, -h - 130, x + w - 20, -h), ('Z',)), '#5a9a98' if o != 'night' else '#3e5a78', light=(12, -8), lw=OUT)
        box(c, x, -h, w, h, k, OUT); box(c, x - 8, -h - 22, w + 16, 28, K[(i + 1) % 4], 8)
        cel(c, P(('M', x + w / 2 - 44, 0), ('L', x + w / 2 - 44, -110), ('C', x + w / 2 - 44, -160, x + w / 2 - 10, -176, x + w / 2, -194), ('C', x + w / 2 + 10, -176, x + w / 2 + 44, -160, x + w / 2 + 44, -110), ('L', x + w / 2 + 44, 0), ('Z',)), '#6a3e2e', lw=8)
        for q in (.22, .78): cel(c, P(('M', x + w * q - 20, -h + 110), ('L', x + w * q - 20, -h + 60), ('Q', x + w * q, -h + 22, x + w * q + 20, -h + 60), ('L', x + w * q + 20, -h + 110), ('Z',)), W_, lw=6)
        x += w + 4; i += 1
@pr
def bigwave(c, t, o):   # a huge curling wave of water
    cel(c, P(('M', -560, 20), ('C', -420, -260, -240, -560, 60, -590), ('C', 260, -600, 380, -470, 330, -380), ('C', 250, -450, 130, -400, 130, -270), ('C', 140, -130, 300, -30, 520, 20), ('Z',)), '#3f8fc0', light=(18, -14), lw=OUT)
    for k in range(4): curve(c, (-400 + k * 90, -40), (-300 + k * 80, -200), (-180 + k * 60, -340), (-20 + k * 40, -430 + k * 22), lw=9, c='#8fd0ec')
    cel(c, P(('M', -60, -560), ('C', 40, -660, 300, -660, 380, -520), ('C', 420, -440, 380, -350, 320, -350), ('C', 330, -420, 270, -470, 210, -450), ('C', 160, -520, 60, -520, 0, -510), ('C', -50, -500, -90, -530, -60, -560), ('Z',)), '#f4fbff', light=(8, -8), lw=OUT)
    for i in range(7): cel(c, ellipse_path(360 + 40 * math.sin(i * 2.1 + t * 3) + i * 14, -560 + i * 62 + 12 * math.cos(t * 5 + i), 15 - i, 15 - i), '#f4fbff', lw=6)
@pr
def subnet(c, t, o):   # steel net with floats across a harbour
    for x in range(-560, 561, 80): line(c, [(x, -60), (x, 320)], lw=9, c='#5a5a68')
    for y in range(20, 321, 75): line(c, [(-560, y), (560, y)], lw=9, c='#5a5a68')
    line(c, [(-600, -60), (600, -60)], lw=14)
    for x in range(-520, 521, 130): cel(c, ellipse_path(x, -70 + 5 * math.sin(t * 2 + x), 40, 34), '#c8584a', light=(8, -8), lw=OUT)
@pr
def rubble(c, t, o):   # broken boards and bricks
    r = random.Random(4)
    for i in range(16):
        x = r.uniform(-280, 200); y = -r.uniform(0, 190) * (1 - abs(x) / 340); c.save(); c.translate(x, y); c.rotate(r.uniform(-.7, .7)); w = r.choice((90, 190, 240)); box(c, -w / 2, -34, w, 40 if w > 100 else 54, r.choice(('#8a5a3a', '#a8704a', '#b8564a', '#9a9098')), 8); c.restore()
@pr
def bigclock(c, t, o):   # opt HH.MM
    h, m = (o or '9.04').split('.'); h = int(h); m = int(m); cel(c, ellipse_path(0, -260, 260, 260), '#d8a848', light=(14, -12), lw=OUT); cel(c, ellipse_path(0, -260, 214, 214), '#fffaf0', lw=OUT)
    for i in range(12): a = i * math.pi / 6; line(c, [(math.sin(a) * 180, -260 - math.cos(a) * 180), (math.sin(a) * 200, -260 - math.cos(a) * 200)], lw=12 if i % 3 == 0 else 7)
    for a, l, w in (((h % 12 + m / 60) * math.pi / 6, 110, 20), (m * math.pi / 30, 160, 13)): line(c, [(0, -260), (math.sin(a) * l, -260 - math.cos(a) * l)], lw=w)
    cel(c, ellipse_path(0, -260, 16, 16), '#c8584a', lw=6)
@pr
def coconuts(c, t, o):
    for x, y in ((-130, -62), (0, -62), (130, -62), (-66, -165), (66, -165), (0, -262)):
        cel(c, ellipse_path(x, y, 70, 64), '#7a4a2c', light=(12, -10), lw=OUT); [flat(c, ellipse_path(x + a, y + b, 9, 9), '#2c1810', lw=0) for a, b in ((-14, -14), (14, -14), (0, 10))]
@pr
def icon(c, t, o):   # an old holy picture in a gold frame
    box(c, -150, -400, 300, 400, '#d8a83a'); box(c, -118, -368, 236, 336, '#e8c860', 7); cel(c, ellipse_path(0, -240, 84, 84), '#ffe9a0', lw=7); cel(c, P(('M', -84, -34), ('C', -90, -170, -60, -300, 0, -306), ('C', 60, -300, 90, -170, 84, -34), ('Z',)), '#3a4a8a', light=(10, -8), lw=7); cel(c, ellipse_path(0, -232, 38, 48), '#c89a6a', lw=6)
@pr
def pigeon(c, t, o):   # a white pigeon
    k = 6 * math.sin(t * 5); line(c, [(-14, -40), (-14, 0)], lw=10, c='#d8705a'); line(c, [(26, -40), (26, 0)], lw=10, c='#d8705a')
    cel(c, P(('M', -230, -70), ('L', -110, -150), ('C', -60, -230, 40, -230, 60, -250 + k), ('C', 60, -330 + k, 160, -340 + k, 160, -260 + k), ('C', 160, -120, 110, -30, 0, -30), ('C', -70, -30, -110, -60, -230, -70), ('Z',)), '#f8f8ff', light=(12, -10), lw=OUT)
    cel(c, P(('M', -130, -110), ('C', -60, -210, 20, -190, 40, -150), ('C', 10, -80, -60, -70, -130, -110), ('Z',)), '#d8dcec', light=(8, -8), lw=8)
    cel(c, poly_path([(156, -286 + k), (206, -266 + k), (154, -250 + k)]), '#e8a040', lw=7); flat(c, ellipse_path(118, -282 + k, 12, 13), INK, lw=0); flat(c, ellipse_path(122, -286 + k, 4, 4), '#ffffff', lw=0)
@pr
def zap(c, t, o):   # electric sparks
    r = random.Random(int(t * 12)); 
    for a in range(-4, 5):
        x = y = 0; L = [(0, -300)]
        for i in range(1, 5): L.append((a * 34 * i + r.uniform(-34, 34), -300 - i * 60 + abs(a) * 26 * i / 2 + r.uniform(-30, 30)))
        line(c, L, lw=22, c='#5a8af0'); line(c, L, lw=9, c='#f4fbff')
@pr
def falls(c, t, o):   # a big waterfall
    cel(c, P(('M', -420, 0), ('L', -400, -420), ('L', 400, -420), ('L', 440, 0), ('Z',)), '#6a7a5a', light=(14, -10), lw=OUT); cel(c, P(('M', -250, 20), ('L', -240, -426), ('Q', 0, -460, 240, -426), ('L', 260, 20), ('Z',)), '#6ab4dc', light=(12, -8), lw=OUT)
    for i in range(8): y = (t * 260 + i * 83) % 330; x = -205 + i * 58; line(c, [(x, -400 + y), (x, -330 + y)], lw=11, c='#e8f8ff')
    for i in range(7): cel(c, ellipse_path(-270 + i * 90, 12 + 8 * math.sin(t * 4 + i), 62, 42), '#f4fbff', lw=7)
@pr
def obelisk(c, t, o):   # tall stone needle with a gold tip
    cel(c, poly_path([(-70, 0), (-48, -720), (48, -720), (70, 0)]), '#d8b078', light=(12, -8), lw=OUT); cel(c, poly_path([(-48, -720), (0, -800), (48, -720)]), '#ffd450', light=(8, -6), lw=OUT); box(c, -110, -30, 220, 40, '#c89c64', OUT)
    for i, k in enumerate((0, 1, 2, 0, 3, 1, 2, 3)): glyph(c, 0, -90 - i * 76, .62, k)
def glyph(c, x, y, s, k):
    c.save(); c.translate(x, y); c.scale(s, s); q = '#7a4a2a'
    if k == 0: cel(c, ellipse_path(0, -30, 30, 18), '#f0dcb0', lw=6); flat(c, ellipse_path(0, -30, 9, 9), q, lw=0)
    elif k == 1: cel(c, ellipse_path(0, -52, 14, 18), '#f0dcb0', lw=6); line(c, [(0, -34), (0, 6)], lw=9, c=q); line(c, [(-26, -24), (26, -24)], lw=9, c=q)
    elif k == 2: [line(c, [(-34, -8 - j * 20), (-17, -18 - j * 20), (0, -8 - j * 20), (17, -18 - j * 20), (34, -8 - j * 20)], lw=7, c=q) for j in range(3)]
    else: cel(c, ellipse_path(0, -32, 24, 24), '#e0a040', lw=6)
    c.restore()
@pr
def templewall(c, t, o):   # carved wall; opt gone = the figure has been chiselled out
    box(c, -430, -640, 860, 640, '#dcb882'); box(c, -460, -690, 920, 60, '#c89c64', OUT)
    for r in range(3):
        for i in range(3): glyph(c, -340 + i * 78, -430 + r * 170, 1.05, (r * 2 + i) % 4); glyph(c, 186 + i * 78, -430 + r * 170, 1.05, (r + i * 3 + 1) % 4)
    fig = P(('M', -76, -40), ('L', -56, -250), ('L', -96, -330), ('L', -52, -380), ('C', -62, -440, -60, -560, 0, -580), ('C', 60, -560, 62, -440, 52, -380), ('L', 96, -330), ('L', 56, -250), ('L', 76, -40), ('Z',))
    if o == 'gone': cel(c, fig, '#a87e50', light=(-10, 10), lw=OUT); r = random.Random(3); [line(c, [(x, y), (x + 16, y + 20)], lw=5, c='#7a5634') for x, y in ((r.uniform(-50, 34), r.uniform(-540, -80)) for _ in range(22))]
    else: cel(c, fig, '#e8a848', light=(12, -10), lw=OUT); line(c, [(-26, -480), (-8, -480)], lw=9); line(c, [(12, -480), (30, -480)], lw=9); cel(c, poly_path([(-14, -424), (14, -424), (8, -350), (-8, -350)]), '#4a6ac0', lw=7)
@pr
def mummy(c, t, o):   # a wrapped mummy lying down
    cel(c, P(('M', -300, 0), ('C', -340, -60, -300, -120, -230, -110), ('C', -180, -130, 200, -120, 290, -90), ('L', 300, -10), ('Z',)), '#e8dcc0', light=(12, -10), lw=OUT); [line(c, [(x, -112 + abs(x) * .03), (x + 34, -4)], lw=6, c='#b8a884') for x in range(-190, 260, 52)]; [flat(c, ellipse_path(x, -72, 9, 7), INK, lw=0) for x in (-276, -246)]
@pr
def tooth(c, t, o): cel(c, P(('M', -110, -300), ('C', -130, -180, -100, -150, -90, -90), ('C', -84, -20, -60, 10, -46, -20), ('C', -30, -90, -20, -130, 0, -130), ('C', 20, -130, 40, -110, 46, -76), ('L', 70, -96), ('C', 100, -150, 130, -180, 110, -300), ('C', 90, -360, 30, -340, 0, -326), ('C', -30, -340, -90, -360, -110, -300), ('Z',)), '#fff8e8', light=(16, -12), lw=OUT)
@pr
def kingstatue(c, t, o):   # stone statue of a pharaoh
    k = '#d8b88a'; box(c, -130, -70, 260, 80, '#c0a070'); cel(c, P(('M', -80, -70), ('L', -70, -300), ('L', -104, -390), ('L', -40, -420), ('L', 40, -420), ('L', 104, -390), ('L', 70, -300), ('L', 80, -70), ('Z',)), k, light=(12, -10), lw=OUT); line(c, [(-86, -380), (50, -270)], lw=22); line(c, [(86, -380), (-50, -270)], lw=22); line(c, [(-86, -380), (50, -270)], lw=9, c='#e8b83a'); line(c, [(86, -380), (-50, -270)], lw=9, c='#4a6ac0')
    cel(c, P(('M', -96, -410), ('C', -90, -560, -70, -610, 0, -610), ('C', 70, -610, 90, -560, 96, -410), ('Z',)), '#e8c060', light=(10, -8), lw=OUT); cel(c, ellipse_path(0, -500, 52, 64), k, lw=8); [flat(c, ellipse_path(x, -512, 9, 7), INK, lw=0) for x in (-20, 20)]; curve(c, (-16, -474), (0, -464), (10, -466), (20, -478), lw=6); cel(c, poly_path([(-14, -440), (14, -440), (9, -370), (-9, -370)]), '#4a6ac0', lw=7)
@pr
def stonedoor(c, t, o): box(c, -170, -540, 340, 540, '#c89c64'); box(c, -210, -580, 420, 60, '#b8884e', OUT); box(c, -110, -470, 220, 470, '#7a5636', OUT); line(c, [(0, -470), (0, 0)], lw=8); cel(c, ellipse_path(26, -230, 14, 14), '#e8b83a', lw=6)
@pr
def cow(c, t, o):   # a dairy cow, side on
    for x in (-190, -110, 90, 160): box(c, x, -130, 46, 130, '#f4ece0', 8); box(c, x, -26, 46, 28, '#4a3a34', 6)
    cel(c, P(('M', -240, -300), ('C', -230, -350, 160, -350, 210, -310), ('C', 240, -220, 220, -130, 180, -110), ('L', -200, -110), ('C', -250, -140, -260, -240, -240, -300), ('Z',)), '#f8f2e8', light=(14, -12), lw=OUT)
    for x, y, a, b in ((-140, -260, 62, 46), (20, -210, 78, 54), (120, -290, 40, 26)): cel(c, ellipse_path(x, y, a, b), '#6a4632', lw=6)
    cel(c, ellipse_path(-30, -104, 46, 26), '#f0a8a0', lw=7); curve(c, (-240, -290), (-300, -240), (-290, -180), (-300, -130), lw=12)
    cel(c, P(('M', 170, -330), ('C', 180, -430, 320, -430, 330, -350), ('L', 350, -280), ('C', 350, -230, 230, -230, 220, -270), ('Z',)), '#f8f2e8', light=(10, -8), lw=OUT); cel(c, ellipse_path(296, -262, 60, 36), '#f0b8a8', lw=7); [flat(c, ellipse_path(x, -262, 8, 8), INK, lw=0) for x in (276, 316)]; [flat(c, ellipse_path(x, -346, 11, 14), INK, lw=0) for x in (236, 296)]
    for x, d in ((196, -1), (316, 1)): cel(c, P(('M', x, -404), ('Q', x + d * 34, -430, x + d * 26, -466), ('Q', x + d * 4, -440, x - d * 20, -412), ('Z',)), '#e8dcc0', lw=7)
@pr
def walrus(c, t, o):   # a big walrus lying on the ice
    cel(c, P(('M', -330, 0), ('C', -300, -120, -140, -250, 40, -290), ('C', 100, -380, 240, -360, 250, -250), ('C', 260, -140, 230, -40, 210, 0), ('Z',)), '#a8785a', light=(16, -14), lw=OUT); cel(c, P(('M', -330, 0), ('L', -410, -70), ('L', -360, 10), ('L', -410, 40), ('Z',)), '#8a5e44', lw=OUT)
    cel(c, P(('M', 20, -100), ('C', 60, -90, 60, -10, 10, 10), ('L', -50, 6), ('C', -30, -30, -10, -70, 20, -100), ('Z',)), '#8a5e44', lw=8)
    for x in (170, 226): cel(c, poly_path([(x - 14, -210), (x + 14, -210), (x + 2, -50)]), '#fff8e4', lw=8)
    cel(c, ellipse_path(164, -226, 44, 34), '#d0a084', lw=7); cel(c, ellipse_path(232, -226, 40, 34), '#d0a084', lw=7); flat(c, ellipse_path(198, -254, 20, 13), INK, lw=0); [flat(c, ellipse_path(x, -300, 10, 12), INK, lw=0) for x in (150, 220)]
@pr
def tusks(c, t, o):   # a pile of ivory tusks
    for i, (x, y, a) in enumerate(((-150, 0, .1), (-60, -6, -.1), (40, 0, .12), (140, -4, -.06), (-100, -60, 0), (10, -64, .06), (100, -58, -.1), (-30, -118, .04), (60, -120, -.05))):
        c.save(); c.translate(x, y); c.rotate(a); cel(c, P(('M', -130, 0), ('C', -60, -80, 60, -90, 150, -30), ('C', 60, -44, -20, -30, -110, 26), ('Z',)), '#fff6e0', light=(8, -8), lw=8); c.restore()
@pr
def chessman(c, t, o):   # little ivory chess king with a worried face
    box(c, -110, -50, 220, 54, '#e8d8b0'); cel(c, P(('M', -92, -50), ('C', -110, -200, -80, -290, 0, -300), ('C', 80, -290, 110, -200, 92, -50), ('Z',)), '#f4e8c8', light=(12, -10), lw=OUT); cel(c, ellipse_path(0, -330, 74, 80), '#f4e8c8', light=(8, -8), lw=OUT); cel(c, poly_path([(-70, -384), (-78, -470), (-36, -430), (0, -480), (36, -430), (78, -470), (70, -384)]), '#e0cc98', lw=OUT)
    for x in (-28, 28): cel(c, ellipse_path(x, -340, 20, 22), '#ffffff', lw=6); flat(c, ellipse_path(x, -338, 8, 9), INK, lw=0); line(c, [(x - 22, -368 + (8 if x < 0 else -8)), (x + 22, -368 + (-8 if x < 0 else 8))], lw=7)
    curve(c, (-24, -284), (-10, -300), (10, -300), (24, -284), lw=8); line(c, [(-60, -180), (40, -120)], lw=18); line(c, [(-60, -180), (40, -120)], lw=8, c='#e0cc98')
@pr
def turfhouse(c, t, o):   # low stone house with grass on the roof
    box(c, -260, -170, 520, 170, '#9a9088'); r = random.Random(5); [cel(c, ellipse_path(x, y, 34, 20), '#aea49c', lw=5) for x, y in ((-210 + i * 70 + (j % 2) * 30, -140 + j * 44) for j in range(3) for i in range(7)) if x < 230 and not -70 < x < 70]
    cel(c, P(('M', -310, -160), ('C', -240, -330, 240, -330, 310, -160), ('Z',)), '#6a9a4a', light=(12, -10), lw=OUT); [line(c, [(x, -170 - 130 * math.cos(x / 210)), (x + 8, -196 - 130 * math.cos(x / 210))], lw=7, c='#3e6a2e') for x in range(-240, 250, 36)]; box(c, -56, -150, 112, 150, '#6a4632', OUT); cel(c, ellipse_path(30, -74, 8, 8), '#e8b83a', lw=5)
@pr
def polarbear(c, t, o):   # small white bear cub sitting
    cel(c, ellipse_path(0, -110, 120, 112), '#f8fbff', light=(12, -12), lw=OUT); [cel(c, ellipse_path(x, -16, 46, 28), '#f8fbff', lw=8) for x in (-70, 70)]; [cel(c, ellipse_path(x, -326, 32, 32), '#e8eef8', lw=8) for x in (-74, 74)]; cel(c, ellipse_path(0, -254, 102, 88), '#f8fbff', light=(10, -10), lw=OUT); cel(c, ellipse_path(0, -226, 44, 32), '#e8eef8', lw=6); flat(c, ellipse_path(0, -240, 18, 12), INK, lw=0); [flat(c, ellipse_path(x, -276, 10, 12), INK, lw=0) for x in (-40, 40)]; curve(c, (-14, -218), (-4, -210), (4, -210), (14, -218), lw=6)
@pr
def tractor(c, t, o):   # 1920s farm tractor with steel wheels
    box(c, -60, -250, 250, 130, '#c8583a', OUT); box(c, 120, -330, 22, 90, '#4a4a58', 8); [cel(c, ellipse_path(136 + i * 26, -360 - i * 44 + 6 * math.sin(t * 4 + i), 18 + i * 8, 16 + i * 7), '#b8b4c0', lw=6) for i in range(3)]; box(c, -190, -190, 140, 40, '#8a4030', 8); box(c, -190, -290, 26, 110, '#4a3a34', 8); line(c, [(-60, -250), (-100, -310)], lw=12); cel(c, ellipse_path(-108, -314, 34, 12), '#4a4a58', lw=7)
    for x, r in ((-120, 130), (150, 76)):
        for i in range(12): a = i * math.pi / 6 + t * 1.2; line(c, [(x + math.cos(a) * (r - 6), -r + math.sin(a) * (r - 6)), (x + math.cos(a) * (r + 14), -r + math.sin(a) * (r + 14))], lw=16)
        cel(c, ellipse_path(x, -r, r, r), '#8a8a98', lw=OUT); cel(c, ellipse_path(x, -r, r * .74, r * .74), '#d8b888', lw=8); [line(c, [(x, -r), (x + math.cos(i * math.pi / 4 + t * 1.2) * r * .74, -r + math.sin(i * math.pi / 4 + t * 1.2) * r * .74)], lw=9, c='#6a6a78') for i in range(8)]; cel(c, ellipse_path(x, -r, r * .18, r * .18), '#c8583a', lw=7)
@pr
def buffalo(c, t, o):   # an American bison
    for x in (-190, -130, 60, 120): box(c, x, -110, 40, 110, '#5a3a28', 8)
    cel(c, P(('M', -260, -230), ('C', -200, -290, -60, -270, 20, -350), ('C', 90, -420, 200, -390, 230, -290), ('C', 250, -200, 200, -90, 120, -90), ('L', -220, -100), ('C', -270, -130, -280, -200, -260, -230), ('Z',)), '#7a5034', light=(14, -12), lw=OUT); curve(c, (-256, -220), (-310, -190), (-300, -140), (-306, -110), lw=11)
    cel(c, P(('M', 60, -330), ('C', 180, -370, 310, -310, 320, -210), ('C', 324, -120, 260, -70, 220, -40), ('C', 200, -80, 100, -90, 70, -160), ('C', 30, -220, 30, -290, 60, -330), ('Z',)), '#4a2e20', light=(10, -8), lw=OUT); cel(c, P(('M', 214, -300), ('Q', 266, -320, 262, -376), ('Q', 230, -350, 190, -322), ('Z',)), '#f0e4c8', lw=7); flat(c, ellipse_path(250, -220, 13, 14), '#ffffff', lw=5); flat(c, ellipse_path(254, -220, 6, 7), INK, lw=0); cel(c, ellipse_path(296, -150, 28, 20), '#2e1c14', lw=6)
@pr
def guitar(c, t, o):
    c.save(); c.rotate(.5); cel(c, P(('M', -90, 0), ('C', -150, -80, -100, -150, -70, -170), ('C', -100, -230, -60, -290, 0, -290), ('C', 60, -290, 100, -230, 70, -170), ('C', 100, -150, 150, -80, 90, 0), ('C', 50, 30, -50, 30, -90, 0), ('Z',)), '#d89a4a', light=(14, -10), lw=OUT); cel(c, ellipse_path(0, -170, 40, 40), '#4a2e1c', lw=7); box(c, -22, -560, 44, 380, '#6a4028', 8); box(c, -34, -640, 68, 90, '#4a2e1c', 8); [line(c, [(x, -620), (x, -60)], lw=3, c='#f4ecd8') for x in (-12, -4, 4, 12)]; box(c, -50, -66, 100, 20, '#4a2e1c', 6); c.restore()
@pr
def roots(c, t, o):   # short grass on top, very deep roots under it
    box(c, -420, -260, 840, 330, '#8a5a3a'); box(c, -420, -290, 840, 40, '#5a9a4a', OUT); r = random.Random(7)
    for i in range(22):
        x = -400 + i * 38; [line(c, [(x, -286), (x + d, -340)], lw=8, c='#4a8a3a') for d in (-12, 0, 12)]; y = -250; q = x; p = [(q, y)]
        while y < 40: y += 48; q += r.uniform(-13, 13); p.append((q, y))
        line(c, p, lw=6, c='#ecd8a8')
@pr
def tallgrass(c, t, o):   # a waving clump of prairie grass
    r = random.Random(9)
    for i in range(34):
        x = r.uniform(-240, 240); h = r.uniform(120, 260); s = 26 * math.sin(t * 2 + x * .01) + r.uniform(-14, 14); k = ('#5a9a3e', '#7ab04a', '#9ab850', '#4a8436')[i % 4]
        cel(c, P(('M', x - 18, 0), ('Q', x - 9 + s * .3, -h * .6, x + s, -h), ('Q', x + 17 + s * .3, -h * .5, x + 18, 0), ('Z',)), k, lw=3.5)
