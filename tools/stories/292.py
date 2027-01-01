"""Mercy Brown, told one moment at a time. One short line, one new picture. Nothing is explained until the end."""
import math, creepy, scene as S, rig as R
from props_long import pr, box
from rig import P, cel, flat, line, curve, ellipse_path, poly_path, OUT
CREEPY = True; MOOD = 'serious'; HOOK_SIZE = 236
def flame(c, x, y, s, t, k=0):
    for q, col in ((1, '#f0752c'), (.68, '#ffcd3a'), (.36, '#fff3c0')): w = math.sin(t * 11 + k) * 16; flat(c, P(('M', x - 70 * s * q, y), ('C', x - 110 * s * q, y - 120 * s * q, x - 20 * s * q + w, y - 150 * s * q, x + w, y - 290 * s * q), ('C', x + 30 * s * q, y - 160 * s * q, x + 110 * s * q, y - 120 * s * q, x + 70 * s * q, y), ('Z',)), col, lw=6, ink=q == 1)
def heartshape(c, x, y, s, col, beat=0.):
    s *= 1 + beat; cel(c, P(('M', x, y + 120 * s), ('C', x - 190 * s, y - 10 * s, x - 130 * s, y - 170 * s, x - 10 * s, y - 88 * s), ('C', x + 90 * s, y - 180 * s, x + 190 * s, y - 20 * s, x, y + 120 * s), ('Z',)), col, light=(14, -10), lw=10)
    for dx, tx, ty in ((-34, -74, -170), (16, 30, -196)):   # the tubes on top
        for w, k in ((54, R.INK if hasattr(R, 'INK') else '#1c1230'), (32, col)): curve(c, (x + dx * s, y - 84 * s), (x + dx * s, y - 130 * s), (x + tx * s, y - 130 * s), (x + tx * s, y + ty * s), lw=w * s, c=k)
@pr
def heartfire(c, t, o):
    for i in range(5): flame(c, -200 + i * 100, -130, 1.15 + .3 * (i % 2), t, i * 2)
    heartshape(c, 0, -300, 1.25, '#7a2430'); [flame(c, x, -140, .8, t * 1.2, x) for x in (-130, 20, 150)]
    cel(c, P(('M', -380, 60), ('L', -330, -110), ('L', -120, -165), ('L', 140, -150), ('L', 340, -96), ('L', 390, 60), ('Z',)), '#6a6674', light=(18, -12), lw=OUT); line(c, [(-150, -60), (-60, -20), (-90, 30)], lw=7)
@pr
def bloodheart(c, t, o):
    b = .05 * max(0, math.sin(t * 5)) ** 4; creepy.glow(c, 0, -330, 520, '#ff3a3a', .34 + b * 2); heartshape(c, 0, -330, 2.3, '#a8283a', b)
    for i, x in enumerate((-70, 20, 96)): y = (t * 190 + i * 130) % 420; flat(c, ellipse_path(x, -60 + y, 15, 24), '#a8283a', lw=6)
@pr
def ashcup(c, t, o):
    for i in range(16): x = -60 + (i * 53) % 130; y = ((t * 260 + i * 61) % 520); flat(c, ellipse_path(x, -980 + y, 9, 7), '#4a4650', ink=False)
    cel(c, P(('M', -250, -430), ('L', -200, 0), ('L', 200, 0), ('L', 250, -430), ('Z',)), '#b8b0a4', light=(24, -10), lw=OUT); line(c, [(250, -350), (360, -320), (350, -150), (222, -130)], lw=34); line(c, [(250, -350), (360, -320), (350, -150), (222, -130)], lw=18, c='#b8b0a4')
    cel(c, ellipse_path(0, -430, 250, 70), '#8a8478', lw=OUT); flat(c, ellipse_path(0, -424, 214, 50), '#4c4a54', lw=6)
    for i in range(2): a = t * 2.4 + i * 3.1; curve(c, (math.cos(a) * 150, -424 + math.sin(a) * 30), (math.cos(a + .6) * 120, -424 + math.sin(a + .6) * 26), (math.cos(a + 1.2) * 90, -424 + math.sin(a + 1.2) * 20), (math.cos(a + 1.8) * 40, -424 + math.sin(a + 1.8) * 10), lw=8, c='#8a8892')
@pr
def pit(c, t, o):   # an open grave, seen from the edge. o: bones, mercy, shut
    cel(c, ellipse_path(0, -40, 470, 120), '#5a4636', light=(14, -10), lw=OUT); cel(c, poly_path([(-330, -60), (-250, -600), (250, -600), (330, -60)]), '#140e12', lw=OUT); cel(c, poly_path([(-250, -90), (-190, -560), (190, -560), (250, -90)]), '#6a4a34', light=(10, -8), lw=9); flat(c, poly_path([(-204, -120), (-156, -530), (156, -530), (204, -120)]), '#1c1418', lw=6)
    if o == 'shut': cel(c, poly_path([(-250, -90), (-190, -560), (190, -560), (250, -90)]), '#7a563c', light=(10, -8), lw=9); [line(c, [(x * 1.25, -96), (x, -554)], lw=5, c='#4a3424') for x in (-100, 0, 100)]
    if o == 'bones':
        [cel(c, ellipse_path(q * 34, -532, 15, 50, q * .18), '#e8dcc0', light=(4, -4), lw=7) for q in (-1, 1)]; cel(c, ellipse_path(0, -446, 62, 66), '#e8dcc0', light=(6, -6), lw=8); [flat(c, ellipse_path(q * 25, -450, 16, 19), '#1c1418', ink=False) for q in (-1, 1)]; line(c, [(-20, -400), (20, -400)], lw=6)
        line(c, [(0, -376), (0, -210)], lw=20, c='#e8dcc0'); [curve(c, (-70 + i * 4, -340 + i * 38), (-30, -362 + i * 38), (30, -362 + i * 38), (70 - i * 4, -340 + i * 38), lw=13, c='#e8dcc0') for i in range(4)]; [line(c, [(q * 26, -210), (q * 62, -134)], lw=17, c='#e8dcc0') for q in (-1, 1)]
@pr
def stone(c, t, o):   # a gravestone with a name on it
    cel(c, ellipse_path(0, 10, 300, 52), '#4a4038', lw=9); cel(c, P(('M', -190, 6), ('L', -190, -330), ('C', -190, -520, 190, -520, 190, -330), ('L', 190, 6), ('Z',)), '#a29eae', light=(22, -12), lw=OUT); line(c, [(110, -410), (84, -350), (124, -310)], lw=7, c='#6a6478')
    ls = o.split('/'); [S.text(c, l, 0, -300 + i * 92 + (46 if len(ls) == 1 else 0), 84 if len(l) < 6 else 72, '#3a3448', 'Bangers', stroke=0, shadow=False) for i, l in enumerate(ls)]
@pr
def inbox(c, t, o):   # the inside of a coffin, behind her
    cel(c, poly_path([(-330, 700), (-500, -420), (-250, -1000), (250, -1000), (500, -420), (330, 700)]), '#5a3e2c', light=(16, -10), lw=OUT); flat(c, poly_path([(-270, 700), (-428, -410), (-212, -930), (212, -930), (428, -410), (270, 700)]), '#c8bccb', lw=8); [line(c, [(x, -900), (x * 1.5, 640)], lw=5, c='#a89cb0') for x in (-160, -60, 60, 160)]
def rab(oc, **k): return ('rabbit', dict(outfit='dress', oc=oc, lashes=True, **k))
CAST = {'mer': rab('#8a9ac8', hairstyle='long'), 'mom': rab('#6a5a7a', hat='bonnet'), 'ann': rab('#8a6a5a', hairstyle='long', hair='#5a3a2a'), 'ed': ('rabbit', dict(outfit='tunic', oc='#7a8a6a')), 'dad': ('goat', dict(outfit='suit', oc='#4a3a34', hat='fieldhat', hc='#3a2e2a')),
        'n1': ('bulldog', dict(outfit='coat', oc='#5a3a3a', oc2='#3a2428', hat='cap', hc='#2e2a34')), 'n2': ('sheep', dict(outfit='dress', oc='#5a4a6a', lashes=True, hat='bonnet')), 'doc': ('owl', dict(outfit='suit', oc='#4a5a6a', glasses=True))}
G = 'sky:night:grass:trees:moon'; D = 'sky:dusk:grass:trees'; W = 'sky:night:snow:trees'; B = 'room:5a4a46:floor:window,curtain'; K = 'room:4a3a36:floor:window'; F = 'room:3a2a2c:floor:fireplace'
r = lambda bg, chars=(), props=(), shots='w', **k: dict(bg=bg, chars=list(chars), props=list(props), shots=shots, mood=k.pop('mood', 'night'), **k)
name = lambda txt, s=1.5, x=540, y=1400: [('stone', x, y, s, txt)]
cup = lambda s=.95, x=540, y=1660: [('ashcup', x, y, s, None, True)]
ROWS = [
    r(F, ['ed:worried:down'], cup(), shots='ww'), r(B, ['ed:sad:down', 'mom:tired:cover'], shots='cx'), r(G, props=name('MOM'), shots='p'),
    r(B, ['ann:tired:cover'], shots='cw'), r(D, props=name('MOM', .9, 290, 1330) + name('SISTER', 1.2, 740, 1440), shots='p', mood='dusk'), r(K, ['mer:tired:cover'], shots='wc'),
    r(B, ['ed:tired:cover'], shots='cw'), r(F, ['n1:angry:down', 'n2:worried:cover'], shots='w'), r(F, ['n1:angry:point'], shots='c'),
    r(G, props=[('pit', 540, 1480, 1.25, 'shut')], shots='p'), r(B, ['ed:sleep:down'], [('shadow', 800, 1500, 1.0, 'red')], shots='ww', fx=['dark']),
    r(F, ['dad:angry:down'], shots='c'), r(B, ['dad:sad:down', 'ed:tired:down'], shots='wc'),
    r(G, props=[('pit', 540, 1480, 1.35, 'bones')], shots='p'), r(D, props=[('pit', 540, 1480, 1.35, 'bones')], shots='q', mood='dusk', focus=(540, 1000)),
    r(W, ['n1:shock:cover', 'n2:shock:cover'], shots='w', fx=['snow']), r('plain:1c1016', ['mer:sleep:down'], [('inbox', 540, 1250, 1.0)], shots='ww'), r('plain:1c1016', props=[('bloodheart', 540, 1180, 1.1)], shots='p', fx=['red']),
    r(W, ['doc:determined:shrug', 'n1:angry:down'], shots='cwc', fx=['snow']), r(W, ['n1:angry:point', 'n2:angry:point'], shots='w', fx=['snow', 'red']),
    r(G, props=[('heartfire', 540, 1330, 1.35)], shots='pq', focus=(540, 1000)), r(F, props=[('ashcup', 510, 1420, 1.35)], shots='p'), r(F, ['n1:determined:point', 'ed:shock:down'], shots='w'), r(F, ['ed:sad:down'], cup(1.05, 540, 1600), shots='w'),
    r(G, props=name('EDWIN/1892'), shots='p'), r(G, props=name('MERCY/BROWN/1892', 1.6), shots='pq', focus=(540, 1050)), r(K, ['doc:sad:point', 'mer:tired:cover'], shots='cxw'), r(D, props=name('MERCY/BROWN/1892', 1.6), shots='pp', mood='dusk')]
SND = {0: [(.1, 'sting')], 2: [(.4, 'bell')], 4: [(.1, 'bell')], 7: [(.1, 'knock')], 10: [(.3, 'whisper'), (1.9, 'heart')], 13: [(.1, 'creak'), (1.6, 'sting')], 15: [(.2, 'creak')], 17: [(.1, 'heart'), (1.5, 'heart')], 23: [(.1, 'heart'), (.9, 'sting')], 24: [(.3, 'bell')], 27: [(3.0, 'bell')]}
