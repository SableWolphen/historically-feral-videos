"""Side view animals that move: horse, giraffe, elephant, pig, moose, and birds."""
import math
from rig import P, jag, cel, flat, line, curve, ellipse_path, blob, limb, shade, lite, dark, eye, INK, col, OUT
import cairo

def _legs(ctx, xs, y0, y1, w, c, hoof, t, gait, far):
    for i, x in enumerate(xs):
        ph = t * gait + (i * math.pi if len(xs) == 2 else 0) + (math.pi / 2 if far else 0)
        a = math.sin(ph) * (0 if not gait else 1)
        lift = max(0, math.cos(ph)) * (26 if gait else 0)
        if gait == -1: a = 0; lift = max(0, math.sin(t * 7)) * 90 if i and not far else 0   # tapping one hoof
        fx, fy = x + a * (w * 1.5), y1 - lift
        kx, ky = x + a * w * .55 + (10 if i else -6), (y0 + y1) / 2 - lift * .6
        cc = dark(c, .18) if far else c
        limb(ctx, ((x, y0), (kx, ky), (fx, fy)), w, cc, w2=w * .62)
        cel(ctx, P(('M', fx - w * .36, fy - 14), ('L', fx + w * .36, fy - 14), ('L', fx + w * .5, fy + 16), ('L', fx - w * .42, fy + 16), ('Z',)), hoof, light=(4, -4), lw=5)

def quadruped(ctx, kind, c, t=0.0, gait=0.0, tack=None):
    bl = 1.0 if (t * .37) % 1 > .96 else 0
    b = math.sin(t * 2) * 3 if not gait else math.sin(t * gait * 2) * 9
    es = dict(fur=c, hair='#2a1a18', eye='#5a3018')
    if kind == 'horse':
        mane = '#2e1c1a'
        a = math.sin(t * (gait or 1.6)) * .16
        ctx.save(); ctx.translate(-190, -50 + b); ctx.rotate(a + (.5 if gait > 0 else 0))
        cel(ctx, P(('M', 20, -26), ('C', -70, -50, -110, 40, -96, 130), *jag([(-96, 130), (-80, 200), (-62, 160), (-44, 220), (-30, 150), (-8, 170)], 5), ('C', -20, 90, -30, 50, 24, 16), ('Z',)), mane); ctx.restore()
        _legs(ctx, (-118, 128), 40, 300, 62, c, '#3a2a28', t, gait, True)
        body = P(('M', -196, -50 + b), ('C', -176, -124 + b, -90, -112 + b, -20, -92 + b), ('C', 40, -76 + b, 70, -100 + b, 104, -136 + b), ('C', 140, -190 + b, 166, -260 + b, 208, -300 + b),
                 ('C', 236, -322 + b, 276, -312 + b, 292, -284 + b), ('C', 316, -246 + b, 356, -214 + b, 380, -188 + b), ('C', 400, -164 + b, 384, -132 + b, 352, -136 + b), ('C', 312, -140 + b, 292, -164 + b, 264, -172 + b),
                 ('C', 246, -140 + b, 236, -80 + b, 212, -20 + b), ('C', 196, 44 + b, 160, 82 + b, 104, 86 + b), ('C', 20, 104 + b, -70, 100 + b, -130, 86 + b), ('C', -204, 72 + b, -222, 10 + b, -196, -50 + b), ('Z',))
        cel(ctx, body, c, light=(8, -20))
        _legs(ctx, (-150, 150), 46, 304, 66, c, '#3a2a28', t, gait, False)
        ctx.save(); body(ctx); ctx.clip(); flat(ctx, P(('M', 268, -330 + b), ('C', 300, -270 + b, 350, -230 + b, 390, -200 + b), ('L', 366, -170 + b), ('C', 320, -200 + b, 280, -250 + b, 262, -300 + b), ('Z',)), '#f6ead8', ink=False)
        flat(ctx, ellipse_path(-150, 60 + b, 74, 60), c, ink=False); flat(ctx, ellipse_path(150, 50 + b, 60, 60), c, ink=False); ctx.restore()
        cel(ctx, P(('M', 218, -300 + b), ('L', 222, -358 + b), ('L', 252, -308 + b), ('Z',)), c, light=(4, -4))
        cel(ctx, P(('M', 262, -306 + b), *jag([(262, -306 + b), (252, -268 + b), (226, -290 + b), (206, -230 + b), (190, -252 + b), (166, -170 + b), (150, -200 + b), (120, -116 + b), (92, -132 + b)], 6), ('C', 130, -210 + b, 170, -300 + b, 220, -326 + b), ('Q', 250, -330 + b, 262, -306 + b), ('Z',)), mane)
        eye(ctx, 286, -246 + b, 13, 16, es, 'neutral', (.4, 0), bl)
        flat(ctx, ellipse_path(372, -166 + b, 6, 8), INK, ink=False); curve(ctx, (364, -142 + b), (346, -146 + b), (334, -154 + b), (326, -164 + b), lw=5)
        if tack:
            cel(ctx, P(('M', -70, -100 + b), ('Q', 0, -70 + b, 66, -104 + b), ('L', 80, 10 + b), ('Q', 0, 40 + b, -84, 10 + b), ('Z',)), tack)
            for r in (0, .5, 1):
                x, y = 128 + r * 78, 10 - r * 40 + b
            for i in range(7):
                a = i / 6; flat(ctx, ellipse_path(108 + a * 122, -128 + math.sin(a * math.pi) * 96 + a * 20 + b, 13, 13), ('#c62f36', '#f0b638', '#3d7fd1')[i % 3], lw=4)
    elif kind == 'pig':
        _legs(ctx, (-120, 110), 110, 296, 62, c, '#7a4a44', t, gait, True)
        body = P(('M', -236, 20 + b), ('C', -240, -130 + b, -110, -170 + b, 20, -160 + b), ('C', 110, -156 + b, 150, -176 + b, 210, -166 + b), ('C', 296, -150 + b, 330, -90 + b, 330, -40 + b), ('C', 326, 40 + b, 260, 70 + b, 200, 90 + b), ('C', 130, 190 + b, -120, 196 + b, -190, 140 + b), ('C', -226, 110 + b, -236, 70 + b, -236, 20 + b), ('Z',))
        cel(ctx, body, c, light=(8, -22))
        _legs(ctx, (-150, 146), 120, 300, 68, c, '#7a4a44', t, gait, False)
        ctx.save(); body(ctx); ctx.clip(); flat(ctx, ellipse_path(-150, 110, 80, 66), c, ink=False); flat(ctx, ellipse_path(140, 104, 74, 60), c, ink=False)
        for x, y, r in ((-90, -90, 46), (20, 30, 40), (-180, 20, 30)): flat(ctx, blob(x, y + b, r, r * .8, 8, .12, x), shade(c, .34), ink=False)
        ctx.restore()
        cel(ctx, P(('M', 316, -96 + b), ('C', 360, -100 + b, 384, -80 + b, 384, -40 + b), ('C', 384, 0 + b, 356, 14 + b, 316, 6 + b), ('C', 300, -30 + b, 300, -70 + b, 316, -96 + b), ('Z',)), lite(c, .16), light=(5, -8))
        for y in (-62, -24): flat(ctx, ellipse_path(364, y + b, 7, 11), '#5a2a30', ink=False)
        cel(ctx, P(('M', 170, -150 + b), ('L', 176, -246 + b), ('C', 230, -236 + b, 262, -190 + b, 250, -140 + b), ('Q', 210, -120 + b, 170, -150 + b), ('Z',)), dark(c, .1), light=(6, -6))
        eye(ctx, 270, -84 + b, 14, 17, es, 'neutral', (.4, 0), bl)
        m = abs(math.sin(t * 7)) * 8; curve(ctx, (316, 24 + b), (290, 44 + b + m), (260, 40 + b + m), (244, 24 + b), lw=6)
        w = math.sin(t * 6) * 10; curve(ctx, (-234, -10 + b), (-300, -40 + w), (-250, -90 + w), (-286, -100 + w), lw=18); curve(ctx, (-234, -10 + b), (-300, -40 + w), (-250, -90 + w), (-286, -100 + w), lw=8, c=c)
    elif kind == 'moose':
        ant = '#d8b07a'
        def antler(k):
            cel(ctx, P(('M', 262, -330 + b), ('C', 250 + k, -390 + b, 180 + k, -400 + b, 120 + k, -420 + b), *jag([(120 + k, -420 + b), (70 + k, -520 + b), (116 + k, -490 + b), (110 + k, -580 + b), (166 + k, -510 + b), (190 + k, -600 + b), (220 + k, -508 + b), (276 + k, -570 + b), (272 + k, -470 + b)], 6), ('C', 290 + k, -420 + b, 296, -370 + b, 286, -330 + b), ('Z',)), dark(ant, .16) if k else ant, light=(6, -8))
        antler(120)
        _legs(ctx, (-126, 104), 40, 330, 56, c, '#2a1c18', t, gait, True)
        body = P(('M', -210, -30 + b), ('C', -196, -120 + b, -100, -120 + b, -20, -130 + b), ('C', 40, -190 + b, 110, -210 + b, 150, -210 + b), ('C', 180, -260 + b, 210, -330 + b, 270, -340 + b), ('C', 330, -336 + b, 360, -270 + b, 400, -230 + b), ('C', 440, -200 + b, 440, -140 + b, 400, -132 + b), ('C', 360, -126 + b, 320, -160 + b, 290, -180 + b), ('C', 270, -130 + b, 250, -60 + b, 210, 0 + b), ('C', 190, 70 + b, 130, 96 + b, 60, 92 + b), ('C', -30, 110 + b, -120, 106 + b, -160, 96 + b), ('C', -206, 80 + b, -214, 30 + b, -210, -30 + b), ('Z',))
        cel(ctx, body, c, light=(8, -18))
        _legs(ctx, (-158, 140), 46, 334, 62, lite(c, .1), '#2a1c18', t, gait, False)
        ctx.save(); body(ctx); ctx.clip(); flat(ctx, ellipse_path(-150, 40, 74, 66), c, ink=False); flat(ctx, ellipse_path(130, 40, 70, 62), c, ink=False)
        flat(ctx, P(('M', 372, -260 + b), ('C', 420, -220 + b, 450, -120 + b, 380, -120 + b), ('C', 340, -150 + b, 350, -220 + b, 372, -260 + b), ('Z',)), lite(c, .2), ink=False); ctx.restore(); body(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        cel(ctx, P(('M', 262, -176 + b), ('C', 250, -120 + b, 268, -80 + b, 278, -60 + b), ('C', 296, -90 + b, 300, -140 + b, 296, -170 + b), ('Z',)), dark(c, .2), light=(4, -4))
        cel(ctx, P(('M', 236, -320 + b), ('C', 190, -340 + b, 150, -320 + b, 140, -296 + b), ('C', 170, -270 + b, 214, -276 + b, 240, -290 + b), ('Z',)), lite(c, .08)); antler(0)
        eye(ctx, 308, -274 + b, 13, 16, es, 'neutral', (.4, 0), bl); flat(ctx, ellipse_path(406, -196 + b, 9, 11), INK, ink=False); curve(ctx, (424, -152 + b), (396, -146 + b), (372, -156 + b), (356, -172 + b), lw=6)
    elif kind == 'giraffe':
        _legs(ctx, (-96, 88), 40, 356, 50, c, '#5a3a2a', t, gait, True)
        sw = math.sin(t * 1.1) * 12
        body = P(('M', -160, 10), ('C', -166, -60, -90, -82, 0, -90), ('C', 60, -96, 90, -130, 110, -200), ('L', 158 + sw, -530), ('L', 224 + sw, -520), ('C', 216, -360, 216, -200, 190, -60), ('C', 190, 40, 140, 90, 60, 92), ('C', -40, 100, -154, 100, -160, 10), ('Z',))
        cel(ctx, body, c, light=(8, -14))
        ctx.save(); body(ctx); ctx.clip()
        for i, (x, y, r) in enumerate([(-116, -20, 30), (-60, 24, 34), (-50, -50, 28), (10, -20, 34), (30, 60, 32), (80, -60, 32), (92, 24, 30), (146, 0, 30), (150, -90, 28), (110, -140, 22), (164, -170, 26), (140, -230, 22), (186, -260, 22), (156, -310, 22), (194, -350, 18), (164, -400, 18), (204, -440, 16), (174, -484, 15), (-100, 66, 26), (-20, 84, 24)]):
            flat(ctx, blob(x + sw * max(0, -y / 530), y, r, r * .9, 6, .16, i), '#a65f28', ink=False)
        ctx.restore()
        _legs(ctx, (-128, 124), 46, 360, 54, c, '#5a3a2a', t, gait, False)
        ctx.save(); ctx.translate(188 + sw, -540); ctx.rotate(math.sin(t * 1.3) * .05)
        for x in (-10, 18): line(ctx, [(x, -40), (x - 4, -92)], lw=20); line(ctx, [(x, -40), (x - 4, -92)], lw=9, c=c); flat(ctx, ellipse_path(x - 4, -96, 13, 12), '#5a3a2a', lw=5)
        cel(ctx, P(('M', -26, -26), ('C', -70, -60, -104, -40, -110, -22), ('C', -80, 0, -50, 4, -24, 0), ('Z',)), c)
        cel(ctx, P(('M', -40, -20), ('C', -34, -64, 20, -70, 50, -46), ('C', 90, -24, 130, -10, 146, 8), ('C', 160, 30, 140, 46, 110, 44), ('C', 60, 44, 0, 50, -30, 30), ('Q', -46, 10, -40, -20), ('Z',)), c, light=(6, -10))
        flat(ctx, P(('M', 86, -20), ('C', 126, -8, 152, 6, 146, 24), ('C', 140, 46, 110, 44, 90, 43), ('Q', 74, 10, 86, -20), ('Z',)), '#f7e6c4', ink=False)
        eye(ctx, 30, -14, 13, 17, dict(es, lashes=True), 'neutral', (.4, 0), bl)
        flat(ctx, ellipse_path(134, 6, 5, 6), INK, ink=False); curve(ctx, (134, 30), (110, 34), (90, 32), (74, 22), lw=5); ctx.restore()
        line(ctx, [(-150, -20), (-178, 60)], lw=16); line(ctx, [(-150, -20), (-178, 60)], lw=7, c=c); cel(ctx, ellipse_path(-180, 78, 13, 24), '#5a3a2a', lw=5)
    elif kind == 'elephant':
        _legs(ctx, (-130, 116), 60, 300, 100, c, '#e8dcc8', t, gait, True)
        sw = math.sin(t * 1.5) * 16
        body = P(('M', -246, 50 + b), ('C', -280, -130 + b, -140, -204 + b, 0, -186 + b), ('C', 70, -176 + b, 110, -196 + b, 160, -212 + b), ('C', 256, -238 + b, 330, -170 + b, 326, -90 + b),
                 ('C', 330, 10, 326, 90, 346 + sw, 150), ('C', 356 + sw, 186, 392 + sw, 180, 396 + sw, 146), ('L', 424 + sw, 154), ('C', 424 + sw, 236, 330 + sw, 250, 300 + sw * .6, 180), ('C', 276, 110, 276, 60, 250, 10),
                 ('C', 226, 60, 190, 60, 160, 56), ('C', 110, 130 + b, -100, 134 + b, -176, 118 + b), ('C', -226, 118 + b, -240, 90 + b, -246, 50 + b), ('Z',))
        cel(ctx, body, c, light=(10, -22))
        _legs(ctx, (-168, 150), 66, 306, 106, c, '#e8dcc8', t, gait, False)
        ctx.save(); body(ctx); ctx.clip(); flat(ctx, ellipse_path(-160, 60, 90, 80), c, ink=False); flat(ctx, ellipse_path(140, 60, 80, 70), c, ink=False); ctx.restore()
        cel(ctx, P(('M', 262, 0 + b), ('C', 280, 50, 330, 70, 380, 40), ('C', 340, 40, 310, 10, 300, -20 + b), ('Z',)), '#fff6e0')
        f = math.sin(t * 2.4) * .06
        ctx.save(); ctx.translate(170, -130 + b); ctx.rotate(f)
        cel(ctx, P(('M', 20, -40), ('C', -60, -90, -130, -30, -120, 60), ('C', -112, 150, -40, 170, -10, 120), ('C', 20, 90, 40, 40, 36, 0), ('Z',)), lite(c, .06))
        flat(ctx, P(('M', 0, -20), ('C', -50, -50, -92, -10, -86, 56), ('C', -80, 110, -40, 124, -18, 92), ('C', 4, 60, 14, 30, 14, 4), ('Z',)), '#c99aa4', ink=False); ctx.restore()
        eye(ctx, 254, -126 + b, 13, 16, es, 'neutral', (.4, 0), bl); curve(ctx, (236, -152 + b), (246, -160 + b), (264, -160 + b), (274, -152 + b), lw=5)
        for k in range(5): line(ctx, [(284 + k * 6, -10 + k * 32), (322 + k * 4, -16 + k * 32)], lw=4, c=shade(c, .5))
        line(ctx, [(-250, 0 + b), (-280, 90)], lw=15); line(ctx, [(-250, 0 + b), (-280, 90)], lw=6, c=c)
        if tack:
            cel(ctx, P(('M', -130, -176 + b), ('Q', -20, -200 + b, 80, -170 + b), ('L', 90, 40 + b), ('Q', -20, 70 + b, -140, 40 + b), ('Z',)), tack)
            flat(ctx, P(('M', -138, 10 + b), ('Q', -20, 40 + b, 89, 10 + b), ('L', 90, 40 + b), ('Q', -20, 70 + b, -140, 40 + b), ('Z',)), '#f0b638', lw=5)

BIRD = dict(pigeon=('#8e9ab4', '#6b7894', '#c6cede'), parrot=('#a4abb8', '#7e8694', '#dfe3ea'), eagle=('#5e3c28', '#42281c', '#6e4a34'), turkey=('#6a4430', '#4a2c22', '#8a5c3c'))
def bird(ctx, kind, t=0.0, fly=False, ex='neutral', medal=False):
    c, w, l = BIRD.get(kind, BIRD['pigeon'])
    fl = math.sin(t * 15) if fly else 0
    dy = fl * 12 + (math.sin(t * 2.2) * 4 if not fly else 0)
    ctx.save(); ctx.translate(0, dy)
    if fly: ctx.rotate(-.12)
    def wing(k, far=False):
        ctx.save(); ctx.translate(10 if far else -6, -20); ctx.rotate(-.2 - k * .75 if not far else -.1 - k * .75)
        up = P(('M', 60, 10), ('C', 40, -70, -30, -170, -120, -220), *jag([(-120, -220), (-116, -176), (-160, -180), (-140, -134), (-176, -120), (-140, -90), (-160, -60), (-110, -44), (-110, -10), (-40, 10)], 6), ('Q', 10, 30, 60, 10), ('Z',))
        cel(ctx, up, dark(w, .2) if far else w); 
        for a in ((-90, -160), (-104, -110), (-84, -60)): line(ctx, [(20, -10), a], lw=4, c=shade(w, .6))
        ctx.restore()
    if kind == 'turkey':
        for r, pal in ((230, ('#7a4a30', '#a8622c')), (170, ('#4a2c22', '#6a3c28'))):
            for i in range(13):
                a = math.pi * (.98 + i * .087); x, y = -70 + math.cos(a) * r * .62, -30 + math.sin(a) * r * .62
                ctx.save(); ctx.translate(-70, -20); ctx.rotate(a + math.pi / 2)
                cel(ctx, P(('M', -16, 0), ('C', -40, -r * .5, -42, -r, 0, -r - 14), ('C', 42, -r, 40, -r * .5, 16, 0), ('Z',)), pal[i % 2], light=(5, -4), lw=5)
                flat(ctx, P(('M', -30, -r + 26), ('Q', 0, -r + 44, 30, -r + 26), ('L', 24, -r + 6), ('Q', 0, -r + 22, -24, -r + 6), ('Z',)), '#f3dfb8', ink=False); ctx.restore()
    if fly: wing(fl, True)
    if not fly:
        for x in (-14, 34): line(ctx, [(x, 90), (x + 6, 150)], lw=15); line(ctx, [(x, 90), (x + 6, 150)], lw=6, c='#e0705a')
        for x in (-14, 34):
            if medal and x > 0: cel(ctx, P(('M', x - 10, 96), ('L', x + 18, 96), ('L', x + 14, 160), ('L', x - 4, 160), ('Z',)), '#a86a3a', lw=5); continue
            for dx in (-18, 6, 30): line(ctx, [(x + 6, 150), (x + dx, 164)], lw=14); line(ctx, [(x + 6, 150), (x + dx, 164)], lw=6, c='#e0705a')
    tailc = '#c62f36' if kind == 'parrot' else '#fffaf0' if kind == 'eagle' else w
    cel(ctx, P(('M', -90, 10), ('L', -236, 30), *jag([(-236, 30), (-214, 54), (-240, 74), (-204, 86), (-214, 110), (-90, 76)], 3), ('Z',)), tailc)
    hc = {'pigeon': '#6a7898', 'parrot': '#c4cad4', 'eagle': '#fffaf0', 'turkey': '#8fb0cc'}[kind]
    cel(ctx, P(('M', -130, 30), ('C', -100, -60, 0, -70, 60, -110), ('C', 100, -130, 150, -80, 140, -20), ('C', 130, 80, 40, 116, -30, 104), ('C', -90, 96, -140, 70, -130, 30), ('Z',)), c, light=(6, -16))
    if kind == 'pigeon':
        flat(ctx, P(('M', 62, -84), ('C', 90, -60, 130, -50, 138, -30), ('C', 120, 10, 70, 0, 44, -40), ('Z',)), '#58a890', ink=False); flat(ctx, P(('M', 54, -50), ('C', 80, -20, 110, -10, 130, -4), ('C', 110, 30, 60, 10, 40, -24), ('Z',)), '#9a6ab0', ink=False)
    if kind == 'turkey': cel(ctx, P(('M', 70, -40), ('C', 80, -90, 80, -120, 90, -150), ('L', 130, -140), ('C', 130, -90, 140, -60, 130, -10), ('Z',)), '#c8505a')
    hx, hy = (112, -150) if kind == 'turkey' else (104, -120)
    if kind == 'eagle': cel(ctx, P(('M', 44, -90), *jag([(44, -90), (36, -30), (60, -46), (72, 0), (90, -36), (118, 6), (126, -30), (150, -20), (150, -90)], 4), ('Z',)), hc)
    cel(ctx, ellipse_path(hx, hy, 60, 56), hc)
    bk = {'parrot': '#2f2a36', 'pigeon': '#4a4654'}.get(kind, '#f0a92e'); o = .5 + .5 * math.sin(t * 16) if ex in ('shout', 'laugh') else 0
    if kind in ('parrot', 'eagle'):
        if o > .05: cel(ctx, P(('M', hx + 40, hy + 14), ('L', hx + 84, hy + 26 + o * 20), ('L', hx + 44, hy + 40 + o * 10), ('Z',)), dark(bk, .1), lw=5)
        cel(ctx, P(('M', hx + 34, hy - 28), ('C', hx + 80, hy - 44, hx + 116, hy - 14, hx + 104, hy + 44), ('C', hx + 92, hy + 18, hx + 66, hy + 14, hx + 40, hy + 18), ('Q', hx + 28, hy - 4, hx + 34, hy - 28), ('Z',)), bk, light=(4, -6))
    else:
        cel(ctx, P(('M', hx + 48, hy - 18), ('Q', hx + 90, hy - 10, hx + 110, hy + 6), ('Q', hx + 80, hy + 22, hx + 46, hy + 18), ('Z',)), bk, light=(3, -5)); line(ctx, [(hx + 50, hy + 4), (hx + 92, hy + 6)], lw=3.5)
        if kind == 'pigeon': flat(ctx, ellipse_path(hx + 56, hy - 18, 12, 9), '#f4eee6', lw=4)
    if kind == 'turkey': cel(ctx, P(('M', hx + 50, hy - 24), ('C', hx + 74, hy - 20, hx + 80, hy + 40, hx + 66, hy + 70), ('C', hx + 50, hy + 60, hx + 54, hy + 10, hx + 40, hy - 10), ('Z',)), '#d43c44')
    s = dict(fur=hc, hair='#3a2a2a', eye={'pigeon': '#e8782a', 'parrot': '#e8d02a', 'eagle': '#e8b02a', 'turkey': '#6a3a1a'}[kind])
    eye(ctx, hx + 12, hy - 12, 19, 21, s, 'determined' if kind == 'eagle' and ex == 'neutral' else 'neutral' if ex in ('shout',) else ex, (.4, 0), 1.0 if (t * .31) % 1 > .965 else 0)
    if not fly: 
        cel(ctx, P(('M', 60, -36), ('C', 20, -80, -60, -40, -130, 40), *jag([(-130, 40), (-170, 60), (-120, 66), (-140, 92), (-80, 84), (-60, 92)], 4), ('C', 20, 90, 70, 40, 60, -36), ('Z',)), w)
        for a in ((-70, 50), (-40, 66)): curve(ctx, (30, 0), (0, 30), (a[0] + 40, a[1]), a, lw=4, c=shade(w, .6))
    else: wing(fl)
    if medal:
        flat(ctx, P(('M', 92, -56), ('L', 122, -58), ('L', 118, -14), ('L', 96, -14), ('Z',)), '#3a9a5a', lw=4.5); cel(ctx, ellipse_path(108, 6, 24, 24), '#f0b638', light=(3, -4), lw=5)
    ctx.restore()
