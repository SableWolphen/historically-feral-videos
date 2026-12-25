"""Dark true stories: fog, graveyards, a sick ward, arsenic wallpaper, a lighthouse, a snowy pass, a crater lake, glowing paint, plague mask (added to paint10.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, paint3 as P3
from paint import *
from paint2 import BGS, HATS, SP
from paint3 import rect, poly, tree, place, SPR, soft_wave
def bare(c, x, y, h, col='#1a1838', seed=1):
    r = random.Random(seed)
    def br(x, y, a, l, w):
        x2, y2 = x + math.cos(a) * l, y + math.sin(a) * l; tline(c, [(x, y), ((x + x2) / 2 + r.uniform(-9, 9), (y + y2) / 2), (x2, y2)], w, col)
        if w > 5: [br(x2, y2, a + q + r.uniform(-.15, .15), l * .68, w * .62) for q in ((-.55, .5) if w < 26 else (-.6, .05, .62))]
    br(x, y, -1.57 + r.uniform(-.08, .08), h * .34, h * .055)
def moon(c, x, y, r): glow(c, x, y, r * 3.6, '#d8e8ff', .55); shape(c, ell(x, y, r, r), '#f0f4e0', [(ell(x - r * .4, y + r * .3, r * .5, r * .5), '#a8b0c8', .6, r * .2), (ell(x + r * .3, y - r * .2, r * .2, r * .2), '#b8c0d0', .6, r * .1)], 0)
def fogbank(c, y, col, a, h=90, seed=1):
    r = random.Random(seed); [soft(c, ell(r.uniform(-50, 1130), y + r.uniform(-h, h) * .5, r.uniform(200, 340), h), col, a, h * .5) for _ in range(6)]
def bg_graves(c):
    grad(c, (0, '#141a48'), (.45, '#3c4a80'), (.62, '#5a6a8a'), (1, '#141a30')); moon(c, 800, 300, 84); [bare(c, x, 960, h, k, s) for x, h, k, s in ((80, 800, '#1c2248', 4), (1010, 700, '#20284e', 9))]
    shape(c, fur([(-20, 940), (300, 900), (700, 930), (1100, 890), (1100, H), (-20, H)]), '#34506a', [(ell(540, 1500, 700, 400), '#0c1230', .7, 120), (ell(700, 920, 400, 18), '#a8d0e0', .5, 14)], 0); fogbank(c, 930, '#b8d0e8', .35)
    for x, y, s, k in ((150, 1010, .8, 1), (420, 980, .66, 0), (680, 990, .7, 1), (930, 1030, .9, 0), (300, 1160, 1.1, 0), (800, 1180, 1.15, 1)):
        c.save(); c.translate(x, y); c.scale(s, s)
        if k: shape(c, lambda q: (q.move_to(-60, 40), q.line_to(-60, -90), q.curve_to(-60, -170, 60, -170, 60, -90), q.line_to(60, 40), q.close_path()), '#8a98b0', [(ell(-56, -20, 26, 110), '#28305c', .7, 16), (ell(34, -110, 14, 40), '#e8f4ff', .6, 9)], 7); [tline(c, [(-30, q), (0, q + 2), (30, q)], 5, '#4a5578') for q in (-84, -58, -32)]
        else: shape(c, poly((-16, 40), (-16, -60), (-60, -60), (-60, -94), (-16, -94), (-16, -150), (18, -150), (18, -94), (60, -94), (60, -60), (18, -60), (18, 40)), '#8a98b0', [(ell(-30, -30, 24, 110), '#28305c', .7, 14)], 7)
        c.restore()
    fogbank(c, 1240, '#a8c0e0', .3, seed=5)
def bg_moor(c):
    grad(c, (0, '#0c1a38'), (.45, '#1f4a5c'), (.62, '#3a7a6c'), (1, '#0a1a28')); moon(c, 240, 290, 70); glow(c, 540, 860, 760, '#6af0b0', .28); [bare(c, x, 1010, h, k, s) for x, h, k, s in ((40, 900, '#0e1c34', 3), (330, 560, '#1c3c4c', 6), (760, 600, '#1c3c4c', 8), (1040, 940, '#0e1c34', 12))]
    shape(c, fur([(-20, 1000), (320, 960), (720, 1000), (1100, 950), (1100, H), (-20, H)]), '#1f4a4c', [(ell(540, 1600, 700, 440), '#04101c', .8, 120)], 0); fogbank(c, 1000, '#a8f0d0', .28); fogbank(c, 1160, '#80d0c0', .22, seed=7)
def bg_smogtown(c):
    grad(c, (0, '#5a5030'), (.5, '#a8904c'), (1, '#3c3428')); r = random.Random(5)
    for lay, (k, dk, a) in enumerate((('#8a7a48', '#6a5c38', .0), ('#5c5038', '#2c2430', .2))):
        x = -40
        while x < 1100:
            w = r.uniform(130, 210); h = r.uniform(420, 640) - lay * 60; y = 1160 - h; shape(c, rect(x, y, w, h + 60), k, [(ell(x + 10, y + h / 2, 40, h / 2), dk, .7, 26)], 0); [shape(c, rect(x + w * q, y - 54, 26, 60), k, [], 0) for q in (.2, .66)]
            for wy in range(int(y + 60), 1080, 120): [fill(c, rect(x + w * q, wy, 34, 54), '#f0c860' if r.random() < .3 else dk, .8) for q in (.2, .6)]
            x += w + 4
        fogbank(c, 900 + lay * 120, '#d0b868', .5, 180, lay + 2)
    for x in (150, 930): tline(c, [(x, 1260), (x + 1, 900), (x, 560)], 24, '#201c2c'); glow(c, x, 500, 330, '#ffe08a', .85); shape(c, poly((x - 34, 450), (x + 34, 450), (x + 24, 556), (x - 24, 556)), '#fff0b0', [], 7); shape(c, poly((x - 46, 450), (x, 404), (x + 46, 450)), '#2c2638', [], 5)
    shape(c, rect(-20, 1236, 1120, 720), '#4a4038', [(ell(540, 1900, 760, 380), '#1a1420', .8, 130)], 0); shape(c, rect(-20, 1226, 1120, 34), '#8a7a58', [], 0); [fill(c, ell((i * 137 + (i // 9) * 60) % 1120, 1300 + (i // 9) * 70, 46, 15), '#5e523f', .55) for i in range(81)]; fogbank(c, 1180, '#d8c47c', .5, 130, 9)
def bg_greenroom(c):
    grad(c, (0, '#2f9a5c'), (.6, '#1f7a4c'), (1, '#0c3428'))
    for iy, y in enumerate(range(40, 1240, 150)):
        for x in range(-60 + (iy % 2) * 75, 1140, 150): [shape(c, ell(x + math.cos(a) * 24, y + math.sin(a) * 24, 17, 17), '#7ae08a', [], 0) for a in (0, 1.26, 2.51, 3.77, 5.03)]; fill(c, ell(x, y, 12, 12), '#f0f4a0'); tline(c, [(x, y + 34), (x + 12, y + 66), (x, y + 100)], 6, '#14603c'); [fill(c, ell(x + q, y + 72, 18, 9), '#14603c') for q in (-14, 26)]
    glow(c, 540, 460, 640, '#c8ffa0', .35); shape(c, rect(-20, 1010, 1120, 250), '#6a4030', [(ell(540, 1250, 620, 60), '#241028', .8, 34), (ell(540, 1020, 580, 10), '#e0a878', .7, 8)], 7); [shape(c, rect(x, 1060, 220, 160), '#7a4c38', [(ell(x + 10, 1140, 24, 80), '#30142c', .7, 14)], 5) for x in (20, 290, 570, 840)]
    shape(c, rect(380, 260, 320, 400), '#c8963c', [(ell(390, 460, 30, 200), '#5a2424', .7, 16)], 7); shape(c, rect(414, 294, 252, 332), '#3a4a68', [(ell(540, 560, 90, 90), '#8a6a7c', .9, 26), (ell(540, 420, 48, 56), '#e8c8a8', .9, 12)], 5); grad_floor(c, '#5a3830', '#1c1024', 1260)
def bg_ward(c):
    grad(c, (0, '#c8dce0'), (.55, '#9ab8c4'), (1, '#4a5a78')); [ (shape(c, rect(x, 180, 200, 480), '#fff6d8', [(ell(x + 100, 620, 110, 60), '#c8e0b0', .7, 26)], 8), [shape(c, rect(*q), '#e8f0f0', [], 3) for q in ((x + 94, 180, 12, 480), (x, 410, 200, 12))]) for x in (90, 440, 790)]; glow(c, 540, 420, 700, '#fffbe0', .4)
    for x in (-60, 300, 660):
        shape(c, rect(x, 860, 26, 330), '#e8f0f4', [], 6); shape(c, rect(x + 300, 940, 24, 250), '#e8f0f4', [], 6); shape(c, rect(x + 10, 1000, 300, 110), '#f8f8f4', [(ell(x + 150, 1110, 160, 22), '#6a7aa0', .7, 14)], 6); shape(c, fur([(x + 110, 996), (x + 300, 1004), (x + 312, 1080), (x + 100, 1086)]), '#7ab0c8', [(ell(x + 200, 1084, 110, 18), '#2a4a78', .7, 12)], 5); shape(c, fur([(x + 26, 960), (x + 110, 968), (x + 108, 1010), (x + 28, 1008)]), '#ffffff', [(ell(x + 60, 1008, 40, 9), '#8a9ac0', .7, 7)], 5)
    grad_floor(c, '#a8bcc0', '#3c4868', 1200)
def bg_snowpass(c):
    grad(c, (0, '#0a1238'), (.5, '#2c4478'), (1, '#5a78a8')); r = random.Random(8); [fill(c, ell(r.uniform(0, W), r.uniform(0, 640), *(r.choice((2, 3, 4)),) * 2), '#ffffff', r.uniform(.4, 1)) for _ in range(70)]
    shape(c, fur([(-40, 900), (180, 560), (420, 420), (640, 520), (900, 700), (1120, 860), (1120, 1100), (-40, 1100)]), '#8aa8d0', [(ell(160, 820, 260, 230), '#26407a', .8, 60), (ell(520, 500, 160, 60), '#f0f8ff', .9, 30)], 0)
    shape(c, fur([(-20, 1010), (300, 930), (700, 960), (1100, 860), (1100, H), (-20, H)]), '#c8dcf4', [(ell(300, 1500, 600, 400), '#4a68a8', .75, 130), (ell(780, 930, 340, 20), '#ffffff', .9, 14)], 0); [P3.pine(c, x, y, h, '#2c4a68', '#101c44', '#e8f4ff', s) if hasattr(P3, 'pine') else PT.pine(c, x, y, h, '#2c4a68', '#101c44', '#e8f4ff', s) for x, y, h, s in ((60, 1180, 420, 2), (990, 1120, 460, 3), (880, 1080, 300, 5))]
def bg_lake(c):
    grad(c, (0, '#5a9ad8'), (.4, '#c8e4f0'), (1, '#2c5a4c')); glow(c, 780, 260, 420, '#fff8d0', .8); shape(c, fur([(-30, 760), (170, 540), (380, 640), (600, 520), (840, 600), (1110, 500), (1110, 1000), (-30, 1000)]), '#5a9a6c', [(ell(200, 800, 240, 160), '#1f4a5c', .7, 50), (ell(840, 610, 200, 30), '#c8e890', .7, 20)], 0)
    shape(c, ell(540, 910, 640, 150), '#3f88b8', [(ell(540, 990, 560, 60), '#143c78', .7, 36), (ell(600, 850, 360, 26), '#d8f4ff', .8, 16)], 0); shape(c, fur([(-20, 1040), (300, 1000), (760, 1020), (1100, 980), (1100, H), (-20, H)]), '#6aa850', [(ell(540, 1600, 700, 440), '#143c3c', .75, 130)], 0); [tree(c, x, y, h, seed=s) for x, y, h, s in ((40, 1090, 330, 2), (1030, 1070, 380, 4))]
def bg_isle(c):
    grad(c, (0, '#1c2444'), (.5, '#4a5a80'), (1, '#1c3450')); fogbank(c, 340, '#8a98b8', .5, 110, 3); fogbank(c, 560, '#2c3860', .5, 120, 4)
    shape(c, fur([(150, 1160), (200, 960), (300, 860), (520, 830), (760, 850), (900, 980), (960, 1160)]), '#4a5468', [(ell(260, 1060, 130, 160), '#141838', .8, 40), (ell(560, 850, 220, 16), '#8ac088', .9, 9)], 6)
    glow(c, 560, 380, 420, '#d8e0ff', .16); shape(c, poly((490, 850), (516, 440), (604, 440), (630, 850)), '#f0f0ec', [(ell(506, 660, 26, 210), '#6a7098', .8, 18)], 7); shape(c, rect(500, 400, 120, 44), '#3a3c5c', [], 6); shape(c, rect(520, 320, 80, 84), '#6a7898', [], 6); shape(c, poly((506, 324), (560, 262), (614, 324)), '#3a3c5c', [], 6); shape(c, rect(650, 760, 150, 90), '#e0e0dc', [(ell(660, 800, 24, 50), '#6a7098', .7, 14)], 6)
    shape(c, fur([(-20, 1120), (140, 1080), (300, 1130), (480, 1076), (680, 1130), (860, 1080), (1100, 1120), (1100, H), (-20, H)]), '#2f6a88', [(ell(540, 1600, 760, 420), '#0c1c48', .8, 130), (ell(420, 1112, 300, 12), '#e8f8ff', .8, 9)], 0)
BGS.update(graves=(bg_graves, 'night'), moor=(bg_moor, 'night'), smogtown=(bg_smogtown, 'fire'), greenroom=(bg_greenroom, 'fire'), ward=(bg_ward, 'day'), snowpass=(bg_snowpass, 'night'), lake=(bg_lake, 'day'), isle=(bg_isle, 'night'))
# ---------------- props
def _candy(c, k='#f8f4ec', st='#e8606a'):
    c.translate(150, 110); [shape(c, fur([(s * 62, 0), (s * 120, -52), (s * 134, -6), (s * 122, 46)][::s]), st, [], 6) for s in (-1, 1)]; shape(c, ell(0, 0, 74, 60), k, [(ell(-20, 34, 60, 30), '#8a6a90', .6, 14), (ell(24, -26, 24, 12), '#ffffff', .95, 6)], 7); [tline(c, [(x - 12, -46), (x + 8, 0), (x - 12, 46)], 11, st) for x in (-34, 8, 46)]
def _bottle(c, k='#5a8a5c', lab='#f8ecc8', liq=None):
    c.translate(150, 260); shape(c, rect(-32, -236, 64, 40), '#a87850', [], 6); shape(c, lambda q: (q.move_to(-28, -200), q.line_to(28, -200), q.line_to(28, -130), q.curve_to(90, -100, 96, -70, 96, -30), q.line_to(96, 190), q.curve_to(96, 220, -96, 220, -96, 190), q.line_to(-96, -30), q.curve_to(-96, -70, -90, -100, -28, -130), q.close_path()), k, [(ell(-80, 60, 34, 170), '#0c1c38', .7, 20), (ell(66, 40, 10, 130), '#ffffff', .8, 7)], 8); shape(c, rect(-88, -20, 176, 130), lab, [(ell(-70, 50, 30, 70), '#b08a70', .6, 14)], 5); [tline(c, [(-56, y), (0, y + 2), (56, y)], 8, '#5a3848') for y in (14, 44, 74)]
def _core(c):
    c.translate(240, 240); shape(c, ell(0, 60, 190, 130), '#8a94a8', [(ell(-60, 130, 150, 60), '#28305c', .8, 30), (ell(70, 20, 60, 20), '#ffffff', .7, 12)], 8); shape(c, ell(0, 20, 150, 60), '#4a5470', [], 6); shape(c, ell(0, -14, 92, 92), '#b8c4d8', [(ell(-30, 34, 70, 50), '#3a4a80', .8, 22), (ell(30, -50, 26, 18), '#ffffff', .95, 8)], 7)
def _glowjar(c):
    c.translate(180, 220); glow(c, 0, 0, 210, '#7aff9a', .7); shape(c, rect(-74, -120, 148, 40), '#c89a4c', [], 6); shape(c, fur([(-90, -80), (90, -80), (100, 60), (80, 120), (-80, 120), (-100, 60)]), '#a8ffb8', [(ell(-70, 40, 40, 90), '#1f8a6c', .6, 20), (ell(56, -10, 12, 70), '#ffffff', .9, 7)], 7); [tline(c, [(40, -100), (70, -160), (104, -210)], 14, INKC)]; tline(c, [(40, -100), (70, -160), (104, -210)], 7, '#a86a44')
def _tent(c):
    c.translate(420, 330); shape(c, poly((-360, 150), (-250, -120), (230, -130), (370, 150)), '#8a7a50', [(ell(-250, 60, 130, 140), '#2c2444', .75, 40), (ell(120, -110, 200, 20), '#f0e8c8', .8, 14)], 9); shape(c, fur([(-40, -40), (70, -70), (110, 40), (80, 130), (-10, 120), (-60, 40)]), '#141430', [(ell(30, 40, 40, 60), '#3a3460', .7, 20)], 6); [tline(c, [(x, y), ((x + x2) / 2, (y + y2) / 2 + 4), (x2, y2)], 5, '#3a3048') for x, y, x2, y2 in ((-250, -120, -400, 170), (230, -130, 404, 170))]; shape(c, fur([(-400, 150), (-200, 120), (0, 150), (240, 124), (410, 156), (400, 210), (-400, 210)]), '#e8f4ff', [(ell(0, 206, 380, 20), '#6a88c0', .7, 14)], 0)
def _loaf(c):
    c.translate(200, 130); shape(c, fur([(-170, 20), (-150, -60), (-60, -92), (60, -92), (150, -60), (172, 20), (140, 70), (-140, 70)]), '#d89048', [(ell(0, 74, 170, 40), '#5a2030', .75, 24), (ell(20, -70, 90, 16), '#ffe0a0', .85, 10)], 8); [tline(c, [(x - 22, -66), (x, -30), (x + 26, 10)], 13, '#f8dca0') for x in (-84, 0, 84)]
def _coffin(c):
    c.translate(230, 360); shape(c, poly((-90, -320), (90, -320), (170, -160), (100, 320), (-100, 320), (-170, -160)), '#6a4038', [(ell(-130, 60, 50, 280), '#1c0c28', .8, 30), (ell(100, -100, 20, 180), '#e0a080', .6, 12)], 10); shape(c, rect(-14, -230, 28, 170), '#e0b048', [], 5); shape(c, rect(-54, -190, 108, 28), '#e0b048', [], 5)
def _lhouse(c):
    c.translate(200, 380); glow(c, 0, -230, 200, '#ffe89a', .6); shape(c, poly((-86, 330), (-54, -160), (54, -160), (86, 330)), '#f4f0e8', [(ell(-66, 120, 30, 250), '#6a6090', .8, 18)], 8); shape(c, rect(-76, -200, 152, 44), '#4a3a5c', [], 7); shape(c, rect(-46, -286, 92, 88), '#ffe89a', [], 7); shape(c, poly((-64, -284), (0, -360), (64, -284)), '#c8404a', [], 7)
def _dress(c):
    c.translate(240, 330); shape(c, fur([(-60, -270), (60, -270), (74, -120), (50, -60), (200, 260), (0, 296), (-200, 260), (-50, -60), (-74, -120)]), '#3fc06c', [(ell(-120, 150, 70, 190), '#0c4a3c', .75, 40), (ell(80, 60, 20, 170), '#d0ffb0', .7, 14)], 8); [shape(c, fur([(s * 58, -266), (s * 130, -230), (s * 120, -150), (s * 66, -160)][::s]), '#3fc06c', [], 7) for s in (-1, 1)]; shape(c, rect(-54, -84, 108, 30), '#f0e0a0', [], 5); [tline(c, [(x, -40), (x * 1.8, 100), (x * 2.6, 262)], 6, '#1f7a4c') for x in (-34, 0, 34)]
def _beak(c):
    c.translate(190, 200); shape(c, fur([(-110, -60), (-40, -130), (70, -120), (110, -50), (120, 40), (40, 90), (-90, 80)]), '#c89a64', [(ell(-60, 60, 90, 40), '#4a2430', .75, 24), (ell(20, -100, 60, 16), '#ffe0b0', .7, 10)], 8); shape(c, fur([(70, -60), (150, -30), (210, 60), (232, 150), (140, 90), (70, 60)]), '#b8864c', [(ell(140, 90, 60, 24), '#4a2430', .8, 14)], 8); shape(c, ell(30, -30, 38, 38), '#3a2c44', [], 7); shape(c, ell(30, -30, 27, 27), '#c83c44', [(ell(38, -40, 9, 7), '#ffffff', .95, 3)], 5)
SPR.update(candy=(300, 220, _candy), poison=(300, 520, _bottle), radbottle=(300, 520, lambda c: _bottle(c, '#a8743c', '#fff4d0')), elixir=(300, 520, lambda c: _bottle(c, '#c83c58', '#fff4d0')), core=(480, 460, _core), glowjar=(380, 440, _glowjar), tent=(840, 560, _tent), loaf=(400, 230, _loaf), coffin=(460, 720, _coffin), lhouse=(400, 740, _lhouse), greendress=(480, 660, _dress), beak=(440, 380, _beak))
def h_plague(c):   # wide hat over a beaked leather mask
    c.save(); c.translate(6, 0); shape(c, fur([(-70, -84), (40, -110), (124, -70), (140, 10), (96, 74), (-10, 92), (-76, 40)]), '#c89a64', [(ell(-30, 60, 90, 36), '#4a2430', .75, 22), (ell(30, -90, 60, 14), '#ffe0b0', .7, 9)], 6.5)
    shape(c, fur([(84, -40), (170, -20), (250, 50), (300, 150), (190, 110), (90, 84), (60, 40)]), '#b8864c', [(ell(170, 104, 90, 24), '#4a2430', .8, 14), (ell(180, 0, 50, 9), '#ffe0b0', .7, 7)], 6.5); [fill(c, ell(180 + i * 22, 60 + i * 18, 5, 5), '#3a1c2c') for i in range(3)]
    shape(c, ell(44, -26, 42, 42), '#3a2c44', [], 6); shape(c, ell(44, -26, 31, 31), '#d8465a', [(ell(34, -10, 18, 14), '#5a0c30', .7, 7), (ell(56, -40, 9, 8), '#ffffff', .95, 3)], 4); tline(c, [(-70, -10), (-120, 6), (-160, 0)], 16, '#6a4030')
    c.translate(-16, -112); c.rotate(-.05); shape(c, fur([(-100, 0), (-96, -120), (-20, -150), (90, -130), (104, -4)]), '#2c2844', [(ell(-80, -50, 40, 70), '#08061c', .8, 20), (ell(50, -100, 24, 30), '#8a88c0', .5, 14)], 6.5); shape(c, fur([(-230, 20), (-100, -26), (110, -34), (236, 0), (130, 30), (-110, 44)]), '#2c2844', [(ell(-120, 36, 110, 14), '#08061c', .8, 10), (ell(110, -20, 80, 8), '#8a88c0', .6, 7)], 6.5); c.restore()
HATS['plague'] = h_plague
d = dict
SP['bluebear'] = d(SP['bear'], fur='#5a8ad8', dk='#26387c', hi='#b8dcff', light='#c8dcf8', ldk='#7a90c8', hair='#6a4a3c', hdk='#2c1830', hhi='#b88a68'); SP['bluecat'] = d(SP['cat'], fur='#6a9ae0', dk='#2c4088', hi='#c8e4ff', light='#d0e4fa', ldk='#7a94cc', hair='#7a5238', hdk='#36182e', hhi='#c89a68')
# ---------------- moving things
_pb = PT.particles
def _rain(c, n, t, k, cnt, seed):
    r = random.Random(seed)
    for i in range(cnt): x, y0, v, s = r.uniform(40, 1040), r.uniform(-200, 1800), r.uniform(120, 260), r.uniform(.34, .6) * k; y = (y0 + t * v) % 2100 - 150; (y < 1150 and (x < 260 or x > 800 or y < 520)) and place(c, n, x, y, s, math.sin(t * 1.4 + i) * .5 + i)
def particles(c, kind, t):
    if kind == 'candies': _rain(c, 'candy', t, .8, 11, 4)
    elif kind == 'loaves': _rain(c, 'loaf', t, .7, 9, 6)
    elif kind in ('fog', 'smog', 'gas'):
        k, a, y = dict(fog=('#c8d8e8', .20, 1080), smog=('#d8c070', .33, 900), gas=('#f0f8ff', .42, 1060))[kind]
        for i in range(9): x = (i * 230 + t * (46 + i % 3 * 22)) % 1700 - 300; glow(c, x, y + math.sin(i * 2.1) * 130 + math.sin(t + i) * 14, 330, k, a)
    elif kind == 'glowdust':
        r = random.Random(3)
        for i in range(46): x = (r.uniform(0, W) + math.sin(t + i) * 26) % W; y = (r.uniform(0, 1500) + t * r.uniform(-34, 20)) % 1500; q = r.uniform(3, 8); a = .55 + .4 * math.sin(t * 2.4 + i * 1.7); glow(c, x, y, q * 5, '#7aff9a', max(0, a) * .6); fill(c, ell(x, y, q, q), '#d8ffe0', max(0, a))
    elif kind == 'bluedust':
        r = random.Random(5)
        for i in range(46): x = (r.uniform(0, W) + math.sin(t + i) * 26) % W; y = (r.uniform(0, 1500) + t * r.uniform(-34, 20)) % 1500; q = r.uniform(3, 8); a = .55 + .4 * math.sin(t * 2.4 + i * 1.7); glow(c, x, y, q * 5, '#4aa8ff', max(0, a) * .7); fill(c, ell(x, y, q, q), '#d8f0ff', max(0, a))
    elif kind == 'blueflash': a = max(0, 1 - abs(t - .5) * 1.6); glow(c, 540, 700, 1500, '#4ab0ff', min(1, a * 1.1)); c.set_source_rgba(.5, .8, 1, a * .35); c.paint()
    elif kind == 'shards':
        r = random.Random(9)
        for i in range(14): x, y = r.uniform(30, 1050), (r.uniform(-100, 1500) + t * r.uniform(60, 130)) % 1600 - 80; s = r.uniform(16, 38); c.save(); c.translate(x, y); c.rotate(t * r.uniform(-1, 1) + i); shape(c, poly((-s, s * .5), (s * .2, -s), (s, s * .7)), '#d8f4ff', [(ell(0, 0, s * .4, s * .3), '#ffffff', .9, 5)], 4); c.restore()
    elif kind == 'beam':
        a = math.sin(t * .8) * .5; c.save(); c.translate(560, 360); c.rotate(a); g = cairo.LinearGradient(0, 0, 900, 0); g.add_color_stop_rgba(0, 1, .95, .7, .6); g.add_color_stop_rgba(1, 1, .95, .7, 0); c.move_to(0, -14); c.line_to(900, -170); c.line_to(900, 170); c.line_to(0, 14); c.close_path(); c.set_source(g); c.fill(); c.restore(); glow(c, 560, 362, 130, '#fff0b0', .9)
    elif kind == 'wave': u = min(1, t / 1.6); y = 1300 - 560 * u; shape(c, fur([(-60, H), (-60, y + 200), (160, y + 40), (420, y - 60), (700, y - 90), (900, y - 20), (980, y + 90), (860, y + 60), (900, y + 260), (1140, y + 420), (1140, H)]), '#2f6a98', [(ell(300, y + 420, 420, 260), '#0c1c54', .7, 90), (ell(640, y - 40, 260, 34), '#ffffff', .95, 16)], 8)
    elif kind == 'skullup': place(c, 'skull', 540, 590 + math.sin(t * 1.6) * 10, .85, math.sin(t) * .04)
    elif kind in ('jet', 'jetmid'): jx = 860 if kind == 'jet' else 505; h = 560 * min(1, t / 1.2); [glow(c, jx + math.sin(i * 3 + t * 9) * (6 + i * 1.6), 930 - h * i / 16, 60 + i * 4, '#ffffff', .75) for i in range(17)]; [fill(c, ell(jx + math.sin(i * 5 + t) * (40 + i * 6), 930 - h + ((i * 47 + t * 420) % max(60, h)), 7, 9), '#e8f8ff', .9) for i in range(20)]
    elif kind in SPR and kind in ('core', 'glowjar', 'tent', 'coffin', 'poison', 'radbottle', 'elixir', 'greendress', 'beak', 'loaf', 'candy'):
        x, y, s = dict(core=(540, 600, .95), tent=(540, 930, 1.05), coffin=(540, 620, .8), greendress=(540, 760, 1.15), glowjar=(540, 760, 1.2), beak=(540, 600, 1.0), loaf=(540, 800, 1.5), candy=(540, 760, 1.8)).get(kind, (540, 640, .8)); kind in ('core', 'glowjar', 'radbottle') and glow(c, x, y, 620, dict(core='#5ab8ff', glowjar='#7aff9a', radbottle='#a8ff7a')[kind], .5 + .15 * math.sin(t * 3)); place(c, kind, x, y + math.sin(t * 1.6) * 12, s, math.sin(t * 1.1) * .03 if kind != 'tent' else 0)
    else: _pb(c, kind, t)
PT.particles = particles
_hh = PT.held
def held(c, what):
    if what in ('candy', 'loaf', 'beak'): n = SPR[what]; c.save(); c.translate(0, -120); k = 270 / n[0]; c.scale(k, k); c.translate(-n[0] / 2, -n[1] / 2); n[2](c); c.restore()
    elif what in ('poison', 'radbottle', 'elixir'): n = SPR[what]; c.save(); c.translate(0, -70); c.scale(.52, .52); c.translate(-n[0] / 2, -n[1] / 2); n[2](c); c.restore()
    elif what == 'glowbrush': c.save(); c.translate(0, -30); c.scale(1.45, 1.45); tline(c, [(-6, 90), (6, -60), (20, -210)], 20, INKC); tline(c, [(-6, 90), (6, -60), (20, -210)], 11, '#c8844c'); glow(c, 24, -240, 120, '#7aff9a', .95); shape(c, lock(20, -200, 30, -280, 26, .1), '#b8ffc8', [], 4); c.restore()
    elif what == 'fork': tline(c, [(0, 110), (2, -40), (0, -170)], 22, INKC); tline(c, [(0, 110), (2, -40), (0, -170)], 12, '#c8d0e0'); [(tline(c, [(0, -170), (x, -210), (x, -320)], 19, INKC), tline(c, [(0, -170), (x, -210), (x, -320)], 9, '#e8ecf8')) for x in (-32, 32)]
    elif what == 'screwdriver': tline(c, [(0, -60), (2, -150), (0, -270)], 20, INKC); tline(c, [(0, -60), (2, -150), (0, -270)], 10, '#d8e0f0'); shape(c, fur([(-28, -70), (28, -70), (34, 60), (0, 80), (-34, 60)]), '#c83c44', [(ell(-20, 10, 14, 60), '#4a0a30', .7, 9)], 6)
    else: _hh(c, what)
PT.held = held
