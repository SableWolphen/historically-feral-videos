"""Everyday places, weather and big props for the painted style (added to paint2.py)."""
import math, random, cairo
import paint as PT, paint2 as P2, draw as DR
from paint import *
from paint2 import sprite, houses, BGS, HATS
INK3 = INKC
def rect(x, y, w, h): return lambda c: c.rectangle(x, y, w, h)
def poly(*p):
    def f(c):
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
    return f
def clouds(ctx, seed=3, y0=120, y1=560, n=5, c='#ffffff', a=.95, sh_='#a8b8e8'):
    r = random.Random(seed)
    for i in range(n):
        x, y, s = i * 1080 / n + r.uniform(-60, 120), r.uniform(y0, y1), r.uniform(.7, 1.3)
        for dx, dy, rr in ((-90, 14, 52), (-30, -22, 74), (46, -12, 64), (108, 16, 46), (10, 24, 100)): soft(ctx, ell(x + dx * s, y + dy * s + 16 * s, rr * s, rr * .62 * s), sh_, a * .7, 14)
        for dx, dy, rr in ((-90, 10, 50), (-30, -28, 72), (46, -18, 62), (108, 10, 44), (10, 14, 92)): soft(ctx, ell(x + dx * s, y + dy * s, rr * s, rr * .58 * s), c, a, 9)
def bush(ctx, x, y, s, c, dk, hi, seed=1):
    r = random.Random(seed)
    for dx, dy, q in ((0, 0, 1), (-.62, .22, .72), (.62, .2, .76), (-.25, -.42, .7), (.3, -.38, .66)): soft(ctx, ell(x + dx * s, y + dy * s, q * s * .78, q * s * .66), dk, 1, 5)
    for dx, dy, q in ((.04, -.1, .9), (-.58, .1, .6), (.62, .08, .62), (-.22, -.5, .56), (.32, -.46, .54)): soft(ctx, ell(x + dx * s, y + dy * s, q * s * .7, q * s * .54), c, .95, 9)
    for _ in range(int(16 * max(.6, s / 90))): a, q = r.uniform(0, 6.3), r.uniform(.2, .8); soft(ctx, ell(x + math.cos(a) * q * s, y - .25 * s + math.sin(a) * q * s * .6, s * .13, s * .08), hi, .55, 4)
def tree(ctx, x, y, h, c='#4f9a4a', dk='#1f4a4c', hi='#c8e070', seed=1):
    shape(ctx, tube([(x, y), (x - h * .02, y - h * .3), (x + h * .02, y - h * .6)], [h * .13, h * .09, h * .06])[0], '#7a4c38', [(ell(x - h * .04, y - h * .2, h * .03, h * .3), '#34183a', .8, 9)], 0)
    bush(ctx, x, y - h * .72, h * .36, c, dk, hi, seed)
def field(ctx, y, c, dk, hi, seed=5):
    shape(ctx, fur([(-60, y + 20), (260, y - 20), (560, y + 18), (860, y - 22), (1160, y + 16), (1160, 2000), (-60, 2000)]), c, [(ell(540, 1800, 800, 300), dk, .75, 120), (ell(620, y + 40, 460, 34), hi, .7, 30)], 0); r = random.Random(seed)
    for _ in range(170):
        yy = y + 40 + r.random() ** 1.3 * (H - y); k = .4 + (yy - y) / 900; xx = r.uniform(0, W); tline(ctx, [(xx, yy), (xx + 5 * k, yy - 20 * k), (xx + 13 * k, yy - 34 * k)], 6 * k, r.choice((hi, dk)))
def sea(ctx, y, a, b, foam='#eafaff', seed=2):
    ctx.rectangle(0, y, W, H - y); g = cairo.LinearGradient(0, y, 0, H); g.add_color_stop_rgb(0, *C(a)); g.add_color_stop_rgb(1, *C(b)); ctx.set_source(g); ctx.fill(); r = random.Random(seed)
    for _ in range(80): yy = y + 14 + r.random() ** 1.4 * (H - y); k = .4 + (yy - y) / 500; soft(ctx, ell(r.uniform(0, W), yy, 60 * k, 5 * k), foam, .5, 4)
def bg_sunny(ctx):
    grad(ctx, (0, '#4aa4ee'), (.5, '#c0e6fa'), (.62, '#fff2cc')); glow(ctx, 850, 260, 420, '#fff6c8', .95); clouds(ctx, 3)
    shape(ctx, fur([(-60, 1010), (240, 900), (520, 980), (800, 880), (1160, 980), (1160, 1300), (-60, 1300)]), '#8ac49a', [(ell(300, 1100, 500, 90), '#4a7a9a', .6, 50)], 0)
    for i, x in enumerate((30, 180, 330, 770, 900, 1040)): tree(ctx, x, 1130 + (i % 2) * 26, 420 - (i % 3) * 80, seed=i)
    field(ctx, 1130, '#8cc458', '#2c6a52', '#e4f08a')
def bg_beach(ctx):
    grad(ctx, (0, '#5ab0ea'), (.45, '#d8ecf4'), (.5, '#f4f0e0')); glow(ctx, 240, 280, 420, '#fff4cc', .8); clouds(ctx, 6, 120, 460); shape(ctx, fur([(620, 960), (760, 760), (900, 700), (1160, 660), (1160, 1000), (620, 1000)]), '#5f9478', [(ell(780, 950, 260, 60), '#2a4c6c', .7, 40)], 0)
    sea(ctx, 940, '#4aa0c8', '#2a6a9c'); [soft(ctx, ell(540, y, 760, 12), '#ffffff', .9, 7) for y in (1090, 1140)]
    shape(ctx, fur([(-60, 1170), (260, 1150), (560, 1180), (860, 1150), (1160, 1176), (1160, 2000), (-60, 2000)]), '#f0d49c', [(ell(540, 1700, 800, 240), '#a06a7a', .6, 110), (ell(540, 1190, 600, 26), '#fff6dc', .8, 20)], 0); r = random.Random(4); [fill(ctx, ell(r.uniform(0, W), r.uniform(1220, H), 5, 3), r.choice(('#b88a6a', '#fff4d4')), .7) for _ in range(150)]
def bg_sea(ctx):
    grad(ctx, (0, '#3f98e4'), (.5, '#cdeaf8'), (.58, '#fff4d8')); glow(ctx, 800, 300, 420, '#fff6c8', .9); clouds(ctx, 9); sea(ctx, 1010, '#3f9ccc', '#123f7c')
def bg_storm(ctx):
    grad(ctx, (0, '#181c40'), (.5, '#46527c'), (1, '#2a3460')); clouds(ctx, 4, 60, 420, 7, '#4a5480', .95, '#1a1c40'); clouds(ctx, 8, 200, 560, 6, '#646e98', .8, '#242850')
    for y, c, d_ in ((980, '#3c5c8a', '#1a2a5c'), (1100, '#2f4c7c', '#121e4c'), (1260, '#24406e', '#0c1440')):
        shape(ctx, fur([(-80, y + 40), (120, y - 60), (330, y + 50), (560, y - 70), (780, y + 40), (980, y - 60), (1180, y + 40), (1180, 2000), (-80, 2000)]), c, [(ell(540, y + 420, 800, 260), d_, .7, 90)], 0); [soft(ctx, ell(x, y - 44, 70, 9), '#dce8ff', .7, 6) for x in (130, 560, 970)]
def bg_sky(ctx):
    grad(ctx, (0, '#2f7ed8'), (.6, '#9ad4f8'), (1, '#fdf0d8')); glow(ctx, 860, 300, 460, '#fff6c8', .9); clouds(ctx, 12, 160, 760, 5); clouds(ctx, 15, 1350, 1850, 6)
def bg_desert(ctx):
    grad(ctx, (0, '#4aa2dc'), (.45, '#fbe2b0'), (.6, '#ffd08c')); glow(ctx, 800, 300, 460, '#fff2b8', 1)
    for y, c, d_ in ((980, '#e8b070', '#a05a5c'), (1080, '#f0c080', '#b0686a')): shape(ctx, fur([(-60, y), (180, y - 90), (420, y), (700, y - 110), (980, y - 10), (1160, y - 70), (1160, 2000), (-60, 2000)]), c, [(ell(300, y + 60, 280, 60), d_, .6, 40)], 0)
    shape(ctx, fur([(-60, 1180), (300, 1150), (640, 1186), (1160, 1150), (1160, 2000), (-60, 2000)]), '#f6cf90', [(ell(540, 1720, 800, 240), '#a85a60', .65, 110)], 0); [tline(ctx, [(60 + (y % 5) * 40, y), (420, y - 14), (980, y + 8)], 5, '#d09a70') for y in range(1240, 1880, 74)]
def bg_egypt(ctx):
    bg_desert(ctx)
    for x, y, s in ((250, 1090, 1), (760, 1110, 1.35)):
        shape(ctx, poly((x - 260 * s, y), (x, y - 380 * s), (x + 260 * s, y)), '#eec07c', [(ell(x - 170 * s, y - 60 * s, 150 * s, 260 * s), '#8a4a5a', .75, 40), (ell(x + 60 * s, y - 220 * s, 60 * s, 150 * s), '#fff0b8', .6, 30)], 6); [tline(ctx, [(x - k * 260 * s, y - (1 - k) * 380 * s), (x, y - (1 - k) * 380 * s + 3), (x + k * 260 * s, y - (1 - k) * 380 * s)], 3.5, '#b07a58') for k in (.2, .35, .5, .65, .8, .92)]
    shape(ctx, fur([(-60, 1130), (300, 1096), (640, 1136), (1160, 1100), (1160, 2000), (-60, 2000)]), '#f6cf90', [(ell(540, 1720, 800, 240), '#a85a60', .65, 110)], 0)
def bg_temple(ctx):
    grad(ctx, (0, '#3f94dc'), (.6, '#cfeaf8'), (1, '#fff0d0')); glow(ctx, 540, 380, 560, '#fff4c8', .8); clouds(ctx, 5, 100, 400, 4)
    shape(ctx, poly((40, 520), (540, 300), (1040, 520)), '#f6e8d0', [(ell(300, 500, 300, 50), '#a07a98', .7, 34)], 6); shape(ctx, rect(60, 520, 960, 74), '#fff4e0', [(ell(540, 594, 500, 20), '#a07a98', .7, 14)], 6)
    for i in range(6): x = 90 + i * 162; shape(ctx, rect(x, 594, 92, 590), '#fbeed8', [(ell(x + 4, 880, 28, 320), '#94709a', .8, 20), (ell(x + 62, 860, 12, 280), '#ffffff', .7, 9)], 5); [soft(ctx, rect(x + q, 600, 7, 580), '#c8a8b8', .7, 4) for q in (26, 48, 70)]
    [shape(ctx, rect(-20, y, 1120, 46), '#f0dcc0', [(ell(540, y + 46, 600, 14), '#906a90', .7, 12)], 5) for y in (1184, 1230)]; grad_floor(ctx, '#dcc0a0', '#6a4468', 1276)
def bg_village(ctx, lit=False):
    grad(ctx, (0, '#5cb0ec'), (.5, '#d0ecfa'), (1, '#fff0d0')); glow(ctx, 820, 260, 420, '#fff6c8', .9); clouds(ctx, 7, 100, 380); r = random.Random(3); x = -70
    while x < 1140:
        w = r.uniform(210, 280); h = r.uniform(320, 480); c = r.choice(('#f4e0bc', '#e8c49c', '#f0d4c4', '#dcd0b4')); y = 1150; rf = r.choice(('#c05a44', '#a84c50', '#8a5468')); shape(ctx, rect(x, y - h, w, h), c, [(ell(x + 10, y - h / 2, 60, h * .6), '#7a5a88', .7, 34)], 5)
        for q in (x + 14, x + w - 14): tline(ctx, [(q, y - h), (q + 1, y - h / 2), (q, y)], 14, '#7a4a3c')
        tline(ctx, [(x, y - h * .5), (x + w / 2, y - h * .5 + 2), (x + w, y - h * .5)], 13, '#7a4a3c')
        for i in range(2): wx = x + 44 + i * (w - 146); shape(ctx, rect(wx, y - h * .86, 58, 80), '#86b8dc', [(ell(wx + 10, y - h * .86 + 60, 30, 30), '#3a5488', .7, 12)], 5); tline(ctx, [(wx + 29, y - h * .86), (wx + 30, y - h * .86 + 40), (wx + 29, y - h * .86 + 80)], 5, '#7a4a3c')
        shape(ctx, rect(x + w / 2 - 36, y - 130, 72, 130), '#8a4c3a', [(ell(x + w / 2 - 28, y - 60, 16, 70), '#34142c', .8, 9)], 5); shape(ctx, poly((x - 26, y - h + 14), (x + w / 2, y - h - 150), (x + w + 26, y - h + 14)), rf, [(ell(x + 20, y - h, w * .5, 60), '#4a1a48', .75, 30), (ell(x + w * .62, y - h - 60, 40, 30), '#ffb890', .6, 16)], 5); x += w + 10
    grad_floor(ctx, '#d8b890', '#6a4868', 1150); r = random.Random(9); [shape(ctx, ell(r.uniform(0, W), y := 1190 + r.random() ** 1.2 * 700, 34 * (.5 + (y - 1190) / 500), 13 * (.5 + (y - 1190) / 500)), r.choice(('#e4c8a4', '#c8a488')), [], 0) for _ in range(90)]
def bg_city(ctx):
    grad(ctx, (0, '#58a8e8'), (.5, '#d4ecfa'), (1, '#fff0d4')); glow(ctx, 240, 260, 420, '#fff6c8', .9); clouds(ctx, 10, 100, 380); r = random.Random(12)
    for y, hh, cols, d_ in ((1120, 640, ('#a8c0dc', '#b8b4d4', '#9cb8cc'), '#6a7ab4'), (1190, 480, ('#e0b088', '#c88874', '#d8c49c', '#b87a70'), '#5a3a6c')):
        x = -30
        while x < 1100:
            w = r.uniform(150, 230); h = hh * r.uniform(.6, 1.05); c = r.choice(cols); shape(ctx, rect(x, y - h, w, h + 40), c, [(ell(x + 10, y - h / 2, 56, h * .6), d_, .7, 28)], 4 if y > 1150 else 0); shape(ctx, rect(x - 8, y - h - 12, w + 16, 24), mix_(c, '#ffffff', .3), [], 4 if y > 1150 else 0)
            for wy in range(int(y - h + 40), int(y - 60), 78):
                for wx in range(int(x + 22), int(x + w - 40), 54): ctx.rectangle(wx, wy, 30, 46); ctx.set_source_rgb(*C('#e8f6ff' if r.random() < .3 else d_)); ctx.fill()
            x += w + 6
    grad_floor(ctx, '#9a94a8', '#3a3458', 1190); shape(ctx, rect(-20, 1190, 1120, 34), '#d8d0d4', [], 4); [shape(ctx, poly((x, 1500), (x + 130, 1500), (x + 110, 1530), (x - 24, 1530)), '#ffe08a', [], 0) for x in range(-40, 1100, 260)]
def bg_lab(ctx):
    grad(ctx, (0, '#cfe0ec'), (.6, '#9cb8d0'), (1, '#4a5a8a')); shape(ctx, rect(80, 240, 560, 420), '#3a6c60', [(ell(340, 640, 300, 60), '#143844', .7, 50)], 9); r = random.Random(4)
    for i in range(6): tline(ctx, [(130, 310 + i * 56), (260, 300 + i * 56), (330 + r.uniform(0, 240), 312 + i * 56)], 7, '#dff4e8')
    ctx.new_sub_path(); ctx.arc(520, 380, 56, 0, 7); ctx.set_source_rgb(*C('#ffe08a')); ctx.set_line_width(7); ctx.stroke()
    [shape(ctx, rect(700, y, 320, 20), '#8a5c4c', [], 5) for y in (420, 640)]
    for i, (x, y, c) in enumerate(((730, 420, '#e0604c'), (810, 420, '#5ac090'), (890, 420, '#f0b848'), (970, 420, '#7a78d8'), (750, 640, '#5ab0e0'), (860, 640, '#e088b0'), (960, 640, '#8ad060'))): shape(ctx, poly((x - 12, y - 110), (x + 12, y - 110), (x + 12, y - 66), (x + 32, y), (x - 32, y), (x - 12, y - 66)), '#e8f4ff', [], 5); fill(ctx, poly((x - 21, y - 38), (x + 21, y - 38), (x + 29, y - 4), (x - 29, y - 4)), c); glow(ctx, x, y - 20, 50, c, .4)
    shape(ctx, rect(-20, 1060, 1120, 210), '#e8ecf4', [(ell(540, 1270, 600, 60), '#5a6494', .8, 36)], 6); grad_floor(ctx, '#7c88a8', '#2a2c54', 1270); glow(ctx, 540, 300, 700, '#ffffff', .4)
def bg_court(ctx):
    grad(ctx, (0, '#e0b888'), (.6, '#b07a58'), (1, '#4a2840')); [shape(ctx, rect(x, 0, 90, 1180), '#8a5440', [(ell(x + 4, 600, 26, 620), '#34142c', .8, 20), (ell(x + 62, 560, 10, 560), '#e0a078', .6, 9)], 5) for x in (20, 320, 670, 970)]
    shape(ctx, ell(540, 330, 96, 96), '#f0b43c', [(ell(500, 370, 70, 60), '#7a3010', .7, 26)], 6); tline(ctx, [(540, 270), (542, 330), (540, 396)], 11, '#7a3010'); tline(ctx, [(484, 300), (540, 286), (596, 300)], 9, '#7a3010'); [shape(ctx, lambda c, x=x: (c.arc(x, 312, 26, 0, math.pi), c.close_path()), '#7a3010', [], 0) for x in (484, 596)]
    shape(ctx, rect(210, 780, 660, 420), '#9a5c40', [(ell(540, 1190, 340, 90), '#3a1430', .8, 50), (ell(540, 800, 320, 20), '#f0b080', .7, 14)], 7); [shape(ctx, rect(x, 850, 170, 260), '#7c4634', [(ell(x + 10, 980, 30, 130), '#2c1028', .7, 20)], 5) for x in (240, 455, 670)]; grad_floor(ctx, '#a8604a', '#381838', 1200)
def bg_cave(ctx):
    grad(ctx, (0, '#1c1434'), (.6, '#3a2848'), (1, '#1a1030')); shape(ctx, fur([(140, 1250), (110, 640), (280, 330), (560, 240), (830, 350), (970, 660), (940, 1250)]), '#c08a60', [(ell(200, 900, 160, 420), '#4a2444', .85, 80), (ell(860, 900, 140, 420), '#4a2444', .75, 80)], 0); glow(ctx, 540, 760, 460, '#ffc070', .55)
    for x, y, s in ((360, 620, 1), (640, 520, 1.15), (560, 800, .85)):   # simple cave-wall animals of our own
        g = lambda p: [(x + a * s, y + b * s) for a, b in p]; tline(ctx, g([(-90, 0), (0, -26), (90, -6)]), 34 * s, '#7a2c1c'); [tline(ctx, g([(q, 0), (q - 4, 40), (q + 4, 78)]), 11 * s, '#7a2c1c') for q in (-76, -48, 54, 80)]; tline(ctx, g([(88, -10), (126, -40), (150, -26)]), 20 * s, '#7a2c1c'); [tline(ctx, g([(126, -44), (120 + q, -90), (150 + q, -110)]), 7 * s, '#7a2c1c') for q in (0, 22)]
    for i in range(9): x = i * 136; h = 120 + (i * 77) % 170; shape(ctx, poly((x - 66, -10), (x + 66, -10), (x + 6, h)), '#2c1c40', [(ell(x - 20, 40, 30, h * .6), '#0e0820', .7, 16)], 0)
    grad_floor(ctx, '#6a4854', '#1c1030', 1240)
def bg_train(ctx):
    bg_sunny(ctx); shape(ctx, rect(0, 1130, W, 90), '#a89088', [(ell(540, 1220, 600, 40), '#4a345c', .7, 26)], 0); [shape(ctx, rect(x, 1136, 34, 74), '#6a4438', [], 3) for x in range(10, W, 90)]; [shape(ctx, rect(-10, y, 1100, 13), '#c8ccdc', [], 4) for y in (1146, 1188)]
    shape(ctx, rect(850, 560, 26, 580), '#e8ecf4', [(ell(852, 850, 8, 300), '#5a5a94', .8, 6)], 5); shape(ctx, poly((640, 590), (862, 590), (862, 650), (640, 650)), '#e03c40', [(ell(740, 650, 110, 16), '#6a0a34', .7, 12)], 6); shape(ctx, rect(680, 590, 30, 60), '#ffffff', [], 0); shape(ctx, ell(900, 620, 30, 30), '#5ad07a', [(ell(892, 634, 20, 14), '#0a5a3a', .7, 8)], 5); field(ctx, 1240, '#8cc458', '#2c6a52', '#e4f08a')
def bg_sub(ctx):
    grad(ctx, (0, '#28404c'), (.6, '#4a6c70'), (1, '#182434'))
    for x in (60, 380, 700, 1020): shape(ctx, rect(x - 28, 0, 56, 1270), '#5c7c80', [(ell(x - 24, 640, 16, 640), '#142638', .8, 12)], 5); [fill(ctx, ell(x, y, 6, 6), '#22383f') for y in range(40, 1250, 70)]
    for y, c in ((150, '#c8743c'), (220, '#8aa8a0'), (900, '#b8483c')): shape(ctx, tube([(-30, y), (400, y + 6), (1110, y - 4)], [40, 40, 40])[0], c, [(ell(540, y + 20, 700, 12), '#1a1030', .7, 10), (ell(540, y - 14, 700, 5), '#ffe8d0', .6, 4)], 5)
    for x, y, r_ in ((220, 480, 90), (540, 420, 74), (860, 500, 96)): shape(ctx, ell(x, y, r_, r_), '#e8e0c8', [(ell(x - 20, y + 30, r_ * .8, r_ * .5), '#8a6a7a', .6, 20)], 11); [tline(ctx, [(x + math.cos(a) * r_ * .72, y + math.sin(a) * r_ * .72), (x + math.cos(a) * r_ * .8, y + math.sin(a) * r_ * .8), (x + math.cos(a) * r_ * .88, y + math.sin(a) * r_ * .88)], 5, INK3) for a in [i * .52 for i in range(12)]]; tline(ctx, [(x, y), (x + r_ * .3, y - r_ * .3), (x + r_ * .5, y - r_ * .5)], 8, '#d8303c')
    for x in (130, 930): ctx.new_sub_path(); ctx.arc(x, 760, 64, 0, 7); ctx.set_source_rgb(*C(INK3) if isinstance(INK3, str) else INK3); ctx.set_line_width(30); ctx.stroke(); ctx.new_sub_path(); ctx.arc(x, 760, 64, 0, 7); ctx.set_source_rgb(*C('#d8404a')); ctx.set_line_width(18); ctx.stroke(); [tline(ctx, [(x - math.cos(a) * 60, 760 - math.sin(a) * 60), (x, 760), (x + math.cos(a) * 60, 760 + math.sin(a) * 60)], 9, '#d8404a') for a in (.5, 1.55, 2.6)]
    grad_floor(ctx, '#3a5058', '#0e1422', 1270); glow(ctx, 540, 300, 620, '#ffe0a0', .35)
def bg_jungle(ctx):
    grad(ctx, (0, '#1c5a5c'), (.5, '#5aa878'), (1, '#1c4a44')); glow(ctx, 560, 480, 560, '#f0ffb0', .75); r = random.Random(3)
    for i, x in enumerate((60, 260, 860, 1040)): tree(ctx, x, 1260, 1050 + (i % 2) * 160, '#3a8a54', '#123c44', '#b8e070', i + 3)
    for i in range(16):
        x = i * 74 - 20; q = r.uniform(130, 230); s_ = r.choice((-1, 1)); shape(ctx, lock(x, 1300, x + s_ * 120, 1300 - q, 70, .3 * s_), r.choice(('#4aa45c', '#2f8452', '#76bc58')), [(ell(x, 1280, 60, 40), '#0c3440', .8, 18)], 4)
    field(ctx, 1270, '#4a9050', '#123c40', '#b0d868')
def bg_office(ctx):
    grad(ctx, (0, '#d8c8a8'), (.6, '#b09478'), (1, '#4a3450')); shape(ctx, rect(110, 220, 420, 480), '#7a4a38', [], 6); ctx.save(); ctx.rectangle(134, 244, 372, 432); ctx.clip(); bg = cairo.LinearGradient(0, 244, 0, 676); bg.add_color_stop_rgb(0, *C('#7ac0f0')); bg.add_color_stop_rgb(1, *C('#f4f4e8')); ctx.set_source(bg); ctx.paint(); [shape(ctx, rect(x, 676 - h, 90, h), c, [], 0) for x, h, c in ((140, 210, '#a8a0c4'), (236, 290, '#c89888'), (330, 180, '#a8b8c8'), (420, 250, '#d0a884'))]; ctx.restore(); [shape(ctx, rect(*q), '#7a4a38', [], 0) for q in ((310, 240, 18, 440), (130, 450, 380, 16))]
    shape(ctx, rect(640, 210, 340, 520), '#8a5c44', [(ell(660, 480, 40, 280), '#3a1838', .8, 24)], 6)
    r = random.Random(6)
    for j in range(4):
        x = 660
        while x < 940: w = r.uniform(22, 44); h = r.uniform(74, 104); shape(ctx, rect(x, 332 + j * 128 - h, w, h), r.choice(('#c8404c', '#3f78a8', '#e0a848', '#4a8a68', '#8a5aa0')), [(ell(x + 4, 300 + j * 128, 8, 60), '#200a34', .6, 6)], 3.5); x += w + 2
    shape(ctx, rect(-20, 1050, 1120, 220), '#8a5038', [(ell(540, 1270, 600, 60), '#34142c', .8, 36), (ell(540, 1058, 560, 12), '#ffc090', .7, 10)], 6); grad_floor(ctx, '#6a4448', '#241430', 1270); glow(ctx, 320, 460, 560, '#fff4c8', .4)
def bg_kitchen(ctx):
    grad(ctx, (0, '#f4dcb0'), (.6, '#e0a878'), (1, '#6a3c50')); [shape(ctx, rect(x, 560 + j * 90, 86, 86), '#f8f0e4' if (x // 90 + j) % 2 else '#8ab8c8', [], 0) for x in range(0, W, 90) for j in range(6)]
    tline(ctx, [(60, 250), (540, 256), (1020, 250)], 16, '#5a4048')
    for x, r_, c in ((180, 70, '#c87444'), (360, 88, '#8a8ca8'), (560, 64, '#d8884c'), (740, 92, '#c87444'), (920, 70, '#8a8ca8')): tline(ctx, [(x, 254), (x + 1, 300), (x, 340)], 12, '#4a3440'); shape(ctx, ell(x, 340 + r_, r_, r_), c, [(ell(x - r_ * .4, 350 + r_ * 1.3, r_ * .8, r_ * .6), '#3a143c', .8, 22), (ell(x + r_ * .3, 330 + r_ * .6, r_ * .3, r_ * .2), '#fff0d0', .8, 9)], 6)
    shape(ctx, rect(-20, 1050, 1120, 220), '#a8603c', [(ell(540, 1270, 600, 60), '#401430', .8, 36), (ell(540, 1058, 560, 12), '#ffd0a0', .8, 10)], 6); grad_floor(ctx, '#9a6850', '#38183a', 1270); glow(ctx, 540, 500, 700, '#fff0c0', .35)
def bg_road(ctx):
    bg_sunny(ctx); shape(ctx, poly((470, 1120), (620, 1120), (1240, 2000), (-160, 2000)), '#8a849c', [(ell(540, 1800, 800, 260), '#342c58', .7, 100)], 5); [shape(ctx, poly((545 - k * 9, y), (545 + k * 9, y), (545 + k * 12, y + 50 * k), (545 - k * 12, y + 50 * k)), '#fff0b0', [], 0) for y, k in ((1160, .6), (1230, 1), (1340, 1.5), (1500, 2.2), (1720, 3))]
def bg_night(ctx):
    grad(ctx, (0, '#0e1038'), (.6, '#34407c'), (1, '#5a5a94')); r = random.Random(5); [fill(ctx, ell(r.uniform(0, W), r.uniform(0, 900), 2.8, 2.8), '#fff8e0', r.uniform(.3, 1)) for _ in range(140)]; glow(ctx, 820, 300, 300, '#fff0c0', .7); fill(ctx, ell(820, 300, 82, 82), '#fff6d4')
    for i, x in enumerate((30, 190, 340, 780, 920, 1050)): tree(ctx, x, 1140 + (i % 2) * 26, 460 - (i % 3) * 80, '#2f5a68', '#10183c', '#7a9ac8', i)
    field(ctx, 1140, '#3a5a6c', '#101a40', '#7a9ab8')
def bg_stage(ctx):
    P2.bg_curtain(ctx); [glow(ctx, x, 220, 340, '#fff0b0', .5) for x in (200, 540, 880)]; shape(ctx, rect(-20, 1230, 1120, 60), '#c88a54', [(ell(540, 1290, 600, 20), '#4a1a34', .8, 16)], 6)
BGS.update(sunny=(bg_sunny, 'day'), beach=(bg_beach, 'day'), sea=(bg_sea, 'day'), storm=(bg_storm, 'night'), sky=(bg_sky, 'day'), desert=(bg_desert, 'day'), egypt=(bg_egypt, 'day'), temple=(bg_temple, 'day'), village=(bg_village, 'day'), city=(bg_city, 'day'), lab=(bg_lab, 'day'), court=(bg_court, 'fire'), cave=(bg_cave, 'fire'), train=(bg_train, 'day'), sub=(bg_sub, 'day'), jungle=(bg_jungle, 'day'), office=(bg_office, 'day'), kitchen=(bg_kitchen, 'fire'), road=(bg_road, 'day'), night=(bg_night, 'night'), stage=(bg_stage, 'fire'))

# ---------------- big props, drawn once and moved
def _whale(c):
    c.translate(520, 260); b = fur([(-480, 60), (-470, -110), (-330, -210), (-80, -214), (170, -140), (340, -30), (430, 0), (420, 60), (250, 110), (0, 170), (-300, 176), (-440, 140)]); shape(c, b, '#6a7a9c', [(ell(-120, 170, 460, 90), '#241c50', .8, 60), (ell(-220, -170, 260, 40), '#c8d8f4', .7, 34)], 9)
    shape(c, fur([(380, 0), (450, -110), (500, -130), (480, -20), (510, 80), (440, 70)]), '#5a688c', [(ell(420, 40, 60, 40), '#1c1444', .7, 20)], 8); tline(c, [(-470, 80), (-330, 104), (-200, 70)], 11, INK3); [tline(c, [(-230 + q, 20), (-216 + q, 34), (-202 + q, 48)], 9, INK3) for q in (0, 1)]; tline(c, [(-202, 20), (-216, 34), (-230, 48)], 9, INK3); shape(c, fur([(-100, 100), (0, 96), (40, 190), (-40, 200)]), '#54628a', [], 7)
def _sub(c):
    c.translate(520, 240); shape(c, fur([(-480, 20), (-400, -70), (-100, -96), (300, -86), (470, -10), (480, 30), (300, 100), (-120, 110), (-400, 90)]), '#6c8088', [(ell(0, 110, 480, 60), '#161c40', .85, 40), (ell(0, -80, 380, 18), '#d8f0ec', .6, 14)], 9); shape(c, poly((-90, -90), (-70, -210), (110, -210), (130, -90)), '#7a9098', [(ell(-70, -140, 34, 70), '#1c2448', .8, 20)], 8); tline(c, [(20, -210), (22, -260), (20, -232)], 16, INK3); [shape(c, ell(x, 0, 24, 24), '#ffe49a', [], 7) for x in (-240, -60, 120, 290)]; [shape(c, lock(-460, 10, -520, q, 36, 0), '#c88a3c', [], 6) for q in (-70, 90)]
def _chair(c):
    r = random.Random(3); c.translate(400, 560)
    for i in range(24): x, y = r.uniform(-280, 280), r.uniform(-480, -170); tline(c, [(x, y), (x * .4, y * .4), (0, 60)], 3, '#e8e0f0')
    for i in range(24): x, y = (i % 6 - 2.5) * 108 + r.uniform(-14, 14), -190 - (i // 6) * 92 + r.uniform(-18, 18); cc = r.choice(('#f4f0ff', '#ffe4d8', '#e0ecff', '#fff4cc')); shape(c, ell(x, y, 62, 70), cc, [(ell(x - 20, y + 30, 50, 40), '#8a78c0', .6, 20), (ell(x + 20, y - 28, 16, 12), '#ffffff', .9, 5)], 6)
    [tline(c, p, 13, '#d8dce8') for p in ([(-80, 60), (-74, 160), (-84, 270)], [(80, 60), (84, 160), (78, 270)], [(-90, 170), (0, 176), (92, 170)])]; [shape(c, rect(-76, y, 154, 24), q, [], 5) for y, q in ((70, '#58b088'), (100, '#fff4e0'), (130, '#58b088'), (160, '#fff4e0'))]
def _loco(c):
    c.translate(520, 300); shape(c, rect(-300, -120, 420, 190), '#2f7a68', [(ell(-90, 70, 240, 50), '#0c2440', .8, 34), (ell(-90, -110, 200, 14), '#b8f0d0', .7, 12)], 8); shape(c, rect(110, -240, 240, 320), '#c83c40', [(ell(120, -60, 40, 160), '#4a0a34', .8, 24)], 8); shape(c, rect(90, -270, 290, 36), '#3a2c4c', [], 7); shape(c, rect(160, -190, 140, 110), '#ffe8a8', [], 7); shape(c, poly((-250, -120), (-268, -240), (-160, -240), (-180, -120)), '#3a2c4c', [], 7); shape(c, ell(-40, -130, 46, 34), '#f0b43c', [], 7); shape(c, poly((-300, 40), (-400, 130), (-290, 130)), '#c83c40', [], 7)
    for x, r_ in ((-220, 56), (-80, 56), (70, 56), (240, 76)): shape(c, ell(x, 100, r_, r_), '#f0b43c', [], 9); shape(c, ell(x, 100, r_ * .62, r_ * .62), '#3a2c4c', [], 6); fill(c, ell(x, 100, 10, 10), '#f0b43c')
def _wheel(c):
    c.translate(330, 330); shape(c, ell(0, 0, 290, 290), '#f0c04c', [(ell(-120, 160, 240, 180), '#8a4a2c', .7, 70), (ell(90, -140, 120, 80), '#fff4b8', .8, 50)], 10); r = random.Random(5); [shape(c, ell(r.uniform(-190, 190), r.uniform(-190, 190), q, q * .9), '#c8883c', [], 4) for q in (34, 26, 40, 22, 30, 18, 28)]
def _painting(c):
    c.translate(300, 360); shape(c, rect(-270, -330, 540, 660), '#e0a63c', [(ell(-250, 0, 40, 340), '#6a2c10', .7, 24)], 9); shape(c, rect(-210, -270, 420, 540), '#7a9a78', [], 6)
def _pot(c, x=0): pass
SPR = dict(whale=(1100, 520, _whale), sub=(1080, 480, _sub), chair=(800, 860, _chair), loco=(1040, 520, _loco), cheese=(660, 660, _wheel))
_part3 = PT.particles
def place(ctx, n, x, y, s, a=0, w=None):
    w_, h_, fn = SPR[n]; ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s); ctx.set_source_surface(sprite('p3' + n, w_, h_, fn), -w_ / 2, -h_ / 2); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
def particles(ctx, kind, t):
    if kind == 'whale': place(ctx, 'whale', 540, 1080, .98)
    elif kind == 'subsea': place(ctx, 'sub', 480 + t * 12, 1040 + math.sin(t * 1.4) * 12, .95, math.sin(t) * .012); soft_wave(ctx, 1120, t)
    elif kind == 'subs':
        for i, (x, y, s) in enumerate(((760, 1010, .42), (300, 1080, .55), (780, 1200, .72), (320, 1380, .95))): place(ctx, 'sub', x + t * 8, y + math.sin(t * 1.4 + i) * 8, s); soft_wave(ctx, y + 60 * s, t + i, x, 560 * s)
    elif kind == 'subdeep':
        for i in range(24): u = (t * .22 + i / 24) % 1; ctx.set_source_rgba(.85, .97, 1, .7 * (1 - u)); ctx.arc(260 + (i * 97) % 560 + math.sin(t * 2 + i) * 16, 1100 - u * 1000, 6 + i % 5 * 4, 0, 7); ctx.set_line_width(4); ctx.stroke()
        place(ctx, 'sub', 540, 960 + t * 14, 1.0, .05)
    elif kind == 'chair': place(ctx, 'chair', 540 + math.sin(t * .8) * 24, 960 - t * 16, 1.25, math.sin(t * 1.1) * .03)
    elif kind == 'balloons': place(ctx, 'chair', 540 + math.sin(t * .8) * 10, 420, 1.5, math.sin(t * 1.1) * .02)
    elif kind == 'loco':
        x = 1250 - t * 150; place(ctx, 'loco', x, 1040 + math.sin(t * 22) * 2, .95)
        for i in range(8): u = (t * .5 + i / 8) % 1; s = dot('#f0ecf8', 30); ctx.save(); ctx.translate(x - 210 + u * 260, 800 - u * 330); ctx.scale(1 + u * 2, 1 + u * 2); ctx.set_source_surface(s, -64, -64); ctx.paint_with_alpha((1 - u) * .8); ctx.restore()
    elif kind == 'bigcheese': place(ctx, 'cheese', 540, 900, 1.15, math.sin(t * .7) * .04)
    elif kind == 'rain':
        r = random.Random(1); ctx.set_source_rgba(.8, .88, 1, .55); ctx.set_line_width(3.5)
        for i in range(120): x = (r.uniform(0, W + 200) - t * 260) % (W + 200) - 60; y = (r.uniform(0, H) + t * r.uniform(1300, 1900)) % H; ctx.move_to(x, y); ctx.line_to(x - 11, y + 52)
        ctx.stroke()
    elif kind == 'confetti':
        r = random.Random(2)
        for i in range(60):
            x = (r.uniform(0, W) + math.sin(t * 2 + i) * 40) % W; y = (r.uniform(0, H) + t * r.uniform(120, 260)) % H; ctx.save(); ctx.translate(x, y); ctx.rotate(t * 3 + i); ctx.scale(1, abs(math.sin(t * 4 + i)) + .15); ctx.rectangle(-9, -14, 18, 28); ctx.set_source_rgb(*C(('#ff5a5a', '#ffd050', '#5ac8ff', '#7ae090', '#e08aff')[i % 5])); ctx.fill(); ctx.restore()
    elif kind == 'papers':
        r = random.Random(3)
        for i in range(16): x = (r.uniform(0, W) + t * 60) % (W + 100) - 50; y = (r.uniform(0, H) + t * r.uniform(90, 170)) % H; ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 1.4 + i) * .8); ctx.rectangle(-34, -44, 68, 88); ctx.set_source_rgb(*C('#fff8e8')); ctx.fill_preserve(); ctx.set_source_rgb(*C('#4a3458')); ctx.set_line_width(4); ctx.stroke(); [ctx.rectangle(-22, y_, 44, 4) for y_ in (-24, -8, 8)]; ctx.set_source_rgb(*C('#a898b8')); ctx.fill(); ctx.restore()
    elif kind == 'boom':
        u = min(1, t / .5); q = 1 - (1 - u) ** 3; a = max(0, 1 - max(0, t - .9) / 1.6); r = random.Random(4)
        for i in range(26):
            an = r.uniform(3.3, 6.1); d_ = r.uniform(200, 900) * q; col_ = ('#fff0a0', '#ffb040', '#ff7040', '#8a7a98')[i % 4]; s = dot(col_, 40); ctx.save(); ctx.translate(540 + math.cos(an) * d_, 1120 + math.sin(an) * d_ + t * t * 40); k = 1 + 1.6 * q; ctx.scale(k, k); ctx.set_source_surface(s, -84, -84); ctx.paint_with_alpha(a * .8); ctx.restore()
        for i in range(34): an = r.uniform(3.3, 6.1); v = r.uniform(500, 1300); x = 540 + math.cos(an) * v * t * .8; y = 1120 + math.sin(an) * v * t + 520 * t * t; fill(ctx, ell(x, y, 10 + i % 4 * 6, 9 + i % 3 * 6), ('#8a5a78', '#c88a90', '#5a4a70')[i % 3]) if y < 2000 else None
    elif kind == 'vortex':
        for i in range(9): q = 1 - i / 9; ctx.save(); ctx.translate(540, 1330); ctx.scale(1, .36); ctx.rotate(t * (1.4 + i * .3) + i); ctx.new_sub_path(); ctx.arc(0, 0, 560 * q, 0, 4.9); ctx.set_source_rgb(*C(mix_('#7ac8e8', '#0c1c4c', i / 9))); ctx.set_line_width(62); ctx.stroke(); ctx.restore()
        ctx.save(); ctx.translate(540, 1330); ctx.scale(1, .36); ctx.arc(0, 0, 80, 0, 7); ctx.restore(); ctx.set_source_rgb(*C('#060a2a')); ctx.fill()
        place(ctx, 'loco', 0, -900, .1) if 0 else None
        ctx.save(); ctx.translate(540 + math.cos(t * 1.4) * 340, 1300 + math.sin(t * 1.4) * 120); ctx.scale(.34, .34); ctx.rotate(math.sin(t * 2) * .2); ctx.set_source_surface(sprite('boat', 1120, 400, P2._boat), -560, -190); ctx.paint(); ctx.restore()
    elif kind == 'flood':
        for k, y in enumerate((1330, 1460)): ctx.move_to(0, H); [ctx.line_to(x, y + math.sin(x * .012 + t * 3 + k * 2) * 22) for x in range(0, W + 20, 20)]; ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgba(*C(('#5ab0e0', '#2f78b8')[k]), .85); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, .6); ctx.set_line_width(6); ctx.stroke()
    elif kind == 'lightning':
        if t % 2.3 < .3:
            ctx.set_source_rgba(.9, .94, 1, .25); ctx.paint(); r = random.Random(int(t / 2.3)); x = r.uniform(300, 780); p = [(x + r.uniform(-90, 90), y) for y in range(0, 1100, 130)]; 
            for w_, c in ((30, '#a8b8ff'), (12, '#ffffff')): ctx.move_to(*p[0]); [ctx.line_to(*q) for q in p[1:]]; ctx.set_source_rgb(*C(c)); ctx.set_line_width(w_); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    else: _part3(ctx, kind, t)
def soft_wave(ctx, y, t, x=540, w=1200):
    for i in range(int(w // 60)): ctx.save(); ctx.translate(x - w / 2 + i * 60 + math.sin(t * 2 + i) * 10, y + math.sin(t * 3 + i * 1.7) * 6); ctx.scale(1, .35); ctx.arc(0, 0, 40, 0, 7); ctx.restore(); ctx.set_source_rgba(.92, .98, 1, .8); ctx.fill()
PT.particles = particles

# a few more species, recoloured from the same rig
d = dict
SP.update({
 'panda':  d(SP['bear'], fur='#f4f0f8', dk='#8a84b4', hi='#ffffff', light='#ffffff', ldk='#b4acd4', hair='#4a4460', hdk='#1c183a', hhi='#8a84a8', mark='#38324e'),
 'skunk':  d(SP['squirrel'], fur='#4a4664', dk='#16142e', hi='#a8a4d0', light='#ffffff', ldk='#b0a8d8', hair='#f4f0ff', hdk='#a49cc8', hhi='#ffffff', mark='#2a2644'),
 'tiger':  d(SP['cat'], fur='#f09a48', dk='#94343c', hi='#ffe0a0', light='#fff6e8', ldk='#d8a0a8', hair='#c85c2c', hdk='#5a1c30', hhi='#ffc070', mark='#4a2034', iris=('#4a3a0a', '#c8a02c', '#fff0a0'), sn=.6),
 'lynx':   d(SP['cat'], fur='#d8b088', dk='#7a4a5c', hi='#fff0d0', light='#fffaf0', ldk='#c8a4b8', hair='#a87854', hdk='#523044', hhi='#f0cc9c', mark='#6a4644', iris=('#1a4a1a', '#7ab03a', '#f0ffb0')),
 'polar':  d(SP['bear'], fur='#eef4ff', dk='#8a9ad0', hi='#ffffff', light='#ffffff', ldk='#b0bce4', hair='#d0dcf8', hdk='#7a8ac4', hhi='#ffffff', mark='#a8b8e4'),
 'rat':    d(SP['mouse'], fur='#8a7a80', dk='#3a2a4a', hi='#d8c8c8', light='#e8dcd4', ldk='#a48ca8', hair='#6a5a64', hdk='#2c1e3a', hhi='#a898a0'),
 'monkey': d(SP['tanuki'] if 'tanuki' in SP else SP['raccoon'], fur='#9a7a54', dk='#46283c', hi='#e4c890', light='#f0d8b8', ldk='#c09a90', hair='#6a4c34', hdk='#2e1a28', hhi='#b8905c', mark='#c8a07c', ear='round'),
})

# ---------------- second pass: homes, shops, streets, sunset, deep water, a real baboon
def bg_home(ctx):
    grad(ctx, (0, '#e8c8a0'), (.6, '#c8906c'), (1, '#5a3048')); [soft(ctx, rect(x, 0, 40, 1240), '#fff0c8', .3, 8) for x in range(10, W, 110)]
    shape(ctx, rect(610, 230, 340, 440), '#7a4a38', [], 6); ctx.save(); ctx.rectangle(634, 254, 292, 392); ctx.clip(); g = cairo.LinearGradient(0, 254, 0, 646); g.add_color_stop_rgb(0, *C('#7ac4f4')); g.add_color_stop_rgb(1, *C('#f4f4dc')); ctx.set_source(g); ctx.paint(); tree(ctx, 700, 680, 240, seed=2); tree(ctx, 860, 700, 300, seed=4); ctx.restore(); [shape(ctx, rect(*q), '#7a4a38', [], 0) for q in ((772, 250, 16, 400), (630, 440, 300, 14))]
    for s_, x in ((1, 580), (-1, 980)): shape(ctx, fur([(x - 50, 200), (x + 50, 200), (x + 44, 440), (x + 60, 730), (x - 60, 730), (x - 44, 440)]), '#4a8a78', [(ell(x - 30, 480, 20, 250), '#123048', .8, 14)], 5)
    shape(ctx, rect(100, 250, 260, 200), '#c88a4c', [], 6); shape(ctx, rect(122, 272, 216, 156), '#9ac8b0', [(ell(230, 410, 120, 40), '#3a6a6c', .7, 18)], 4)
    shape(ctx, fur([(40, 1240), (30, 860), (90, 760), (420, 760), (480, 860), (470, 1240)]), '#b84a54', [(ell(80, 1100, 70, 220), '#4a1040', .8, 40), (ell(260, 790, 160, 26), '#ff9a8a', .6, 16)], 7); grad_floor(ctx, '#a8684c', '#38183a', 1240); glow(ctx, 780, 440, 600, '#fff4c8', .4)
def bg_store(ctx):
    grad(ctx, (0, '#f0d8a8'), (.6, '#d09a70'), (1, '#5a3048')); r = random.Random(8)
    for j in range(4):
        y = 330 + j * 170; x = 70
        while x < 1000: w = r.uniform(44, 86); h = r.uniform(80, 130); c = r.choice(('#c8404c', '#3f78a8', '#e0a848', '#4a8a68', '#8a5aa0', '#e8dcc0')); shape(ctx, rect(x, y - h, w, h), c, [(ell(x + 6, y - h / 2, 12, h * .6), '#200a34', .5, 8)], 4); shape(ctx, rect(x + 6, y - h * .65, w - 12, h * .3), '#fff4dc', [], 0); x += w + r.uniform(4, 22)
        shape(ctx, rect(40, y, 1000, 24), '#8a5038', [(ell(540, y + 24, 500, 10), '#34142c', .7, 7)], 5)
    shape(ctx, rect(-20, 1040, 1120, 230), '#a8603c', [(ell(540, 1270, 600, 60), '#401430', .8, 36), (ell(540, 1050, 560, 14), '#ffd0a0', .8, 10)], 6); grad_floor(ctx, '#8a5048', '#34182e', 1270); glow(ctx, 540, 500, 700, '#fff0c0', .35)
def bg_street(ctx):
    grad(ctx, (0, '#5cb0ec'), (.5, '#d0ecfa'), (1, '#fff0d0')); glow(ctx, 240, 260, 420, '#fff6c8', .9); clouds(ctx, 10, 100, 380); r = random.Random(12); x = -30
    while x < 1100:
        w = r.uniform(210, 290); h = r.uniform(420, 600); y = 1180; c = r.choice(('#d8a080', '#c88874', '#d8c49c', '#b87a70', '#a8b0a0')); shape(ctx, rect(x, y - h, w, h), c, [(ell(x + 10, y - h / 2, 56, h * .6), '#5a3a6c', .7, 28)], 5); shape(ctx, rect(x - 10, y - h - 26, w + 20, 40), mix_(c, '#ffffff', .35), [(ell(x + w / 2, y - h + 12, w * .5, 8), '#5a3a6c', .6, 7)], 5); n = 3
        for j in range(2 + (h > 500)):
            for i in range(n): wx, wy = x + 24 + i * (w - 48) / n, y - h + 44 + j * 112; shape(ctx, rect(wx, wy, 42, 74), '#4a5a88', [(ell(wx + 30, wy + 16, 14, 18), '#c8e0f8', .7, 7)], 4)
        shape(ctx, rect(x + 14, y - 130, w - 28, 130), '#5a4060', [], 5); shape(ctx, rect(x + 26, y - 116, (w - 60) * .6, 90), '#f0d8a0', [], 4)
        for q in range(int(x + 4), int(x + w - 10), 40): shape(ctx, poly((q, y - 172), (q + 40, y - 172), (q + 44, y - 128), (q - 4, y - 128)), '#fff4e0' if (q // 40) % 2 else r.choice(('#c8404c', '#3f8a78')), [], 3.5)
        x += w + 6
    grad_floor(ctx, '#c8a888', '#5a3c60', 1180); shape(ctx, rect(-20, 1180, 1120, 30), '#e0d0c0', [], 4)
def bg_sunset(ctx):
    grad(ctx, (0, '#5a4a9c'), (.3, '#d8688c'), (.52, '#ffb878'), (.62, '#ffe0a0')); glow(ctx, 540, 960, 700, '#fff0b0', .9); fill(ctx, ell(540, 960, 110, 110), '#fffbe0'); clouds(ctx, 13, 200, 620, 5, '#ffc0a0', .7, '#8a4a90')
    shape(ctx, fur([(-60, 1060), (240, 960), (520, 1040), (800, 950), (1160, 1040), (1160, 1300), (-60, 1300)]), '#8a5a8c', [(ell(540, 1010, 300, 40), '#ffb890', .7, 30)], 0); [tree(ctx, x, 1170, h, '#8a5a70', '#3a1c50', '#ffb878', i) for i, (x, h) in enumerate(((60, 420), (230, 330), (880, 340), (1030, 440)))]; field(ctx, 1160, '#a8705c', '#3a1c50', '#ffc880')
def bg_deep(ctx):
    grad(ctx, (0, '#2a8ab0'), (.5, '#17507e'), (1, '#0a1a3e')); [soft(ctx, poly((x, -40), (x + 90, -40), (x + 260, 1300), (x + 20, 1300)), '#b0f0ff', .22, 24) for x in (120, 420, 760)]; r = random.Random(3)
    shape(ctx, fur([(-60, 1560), (200, 1500), (520, 1570), (860, 1500), (1160, 1560), (1160, 2000), (-60, 2000)]), '#2c5470', [(ell(540, 1800, 800, 200), '#081432', .8, 90)], 0)
    for i in range(12): x = r.uniform(0, W); h = r.uniform(160, 380); tline(ctx, [(x, 1620), (x + 34, 1620 - h / 2), (x - 10, 1620 - h)], 22, '#2f8a78')
    [fill(ctx, ell(r.uniform(0, W), r.uniform(0, H), 3, 3), '#d0f4ff', .5) for _ in range(90)]
BGS.update(home=(bg_home, 'fire'), store=(bg_store, 'fire'), street=(bg_street, 'day'), sunset=(bg_sunset, 'dawn'), deep=(bg_deep, 'day'))
SP['monkey'] = d(SP['bear'], fur='#a08a58', dk='#4a3040', hi='#e8d498', light='#d8a8a0', ldk='#8a5470', hair='#8a7444', hdk='#3a2834', hhi='#d8bc78', mark='#b08a5c', nose='#3a1a30', inner='#d8a090', iris=('#3a1a08', '#b8701c', '#ffd880'), ear='side' if False else 'round', sn=1.12, thin=True)
_p4 = PT.particles
def _puff(q, c, dk):
    q.translate(160, 160); B_ = [(0, 0, 92)] + [(math.cos(i * .785 + .2) * 78, math.sin(i * .785 + .2) * 74, 46 + (i * 37) % 20) for i in range(8)]
    [fill(q, ell(x, y, r_ + 7, r_ + 7), INKC) for x, y, r_ in B_]; [fill(q, ell(x, y, r_, r_), c) for x, y, r_ in B_]
    q.push_group(); [fill(q, ell(x, y, r_, r_), c) for x, y, r_ in B_]; q.set_operator(cairo.OPERATOR_ATOP); soft(q, ell(-40, 66, 120, 70), dk, .8, 30); soft(q, ell(44, -66, 60, 40), '#ffffff', .6, 18); [soft(q, ell(x - 10, y + 14, r_ * .6, r_ * .5), dk, .25, 10) for x, y, r_ in B_[1:]]; q.pop_group_to_source(); q.paint()
def puff(ctx, x, y, r_, c, dk, a=1):
    k = ('puff', c, dk)
    s = sprite(str(k), 320, 320, lambda q: _puff(q, c, dk))
    ctx.save(); ctx.translate(x, y); ctx.scale(r_ / 130, r_ / 130); ctx.set_source_surface(s, -160, -160); ctx.paint_with_alpha(a); ctx.restore()
def particles(ctx, kind, t):
    if kind == 'boom':
        u = 1 - (1 - min(1, t / .55)) ** 3; a = max(0, min(1, 2.8 - t)); r = random.Random(4)
        if t < .12: ctx.set_source_rgba(1, 1, .9, .8); ctx.paint()
        for i in range(30):
            an = math.pi * (1.12 + .76 * r.random()); d_ = r.uniform(80, 980) * u; c, dk = (('#ffe27a', '#d86a2c'), ('#ff9a4a', '#a82c3c'), ('#e8c890', '#8a5a6a'), ('#a89ab8', '#4a3a68'))[i % 4]; puff(ctx, 540 + math.cos(an) * d_ * .75, 1180 + math.sin(an) * d_ + max(0, t - .5) * 60, r.uniform(70, 170) * (.4 + .8 * u), c, dk, a)
        chunks(ctx, t, True)
    elif kind == 'chunks': chunks(ctx, t, False)
    elif kind == 'rocks': chunks(ctx, t, False, 2)
    elif kind in ('chair', 'balloons'):
        x = 540 + math.sin(t * .8) * 24; y = (960 - t * 16) if kind == 'chair' else 900; place(ctx, 'chair', x, y, 1.25)
        ctx.save(); ctx.rectangle(0, 0, W, y + 330); ctx.clip(); ctx.translate(x + 2, y + 260); ctx.scale(.36, .36); PT.character(ctx, 'raccoon', dict(coat='#3f8a64', coatdk='#123040', trim='#fff0d8', scarf='sweater'), 'shock' if t < 2 else 'laugh', 'cheer', None, t, 'day', 1, 3); ctx.restore()
    else: _p4(ctx, kind, t)
def chunks(ctx, t, up, k0=0):
    r = random.Random(7)
    for i in range(26):
        x = r.uniform(40, W - 40); q = r.uniform(24, 64); v = r.uniform(500, 1000)
        if up: x = 540 + (x - 540) * min(1.4, t * .9); y = 1180 - r.uniform(900, 1900) * t + 700 * t * t
        else: y = (r.uniform(-H, 0) + t * v) % (H + 400) - 200
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * r.uniform(-4, 4) + i); ctx.scale(q / 60, q / 60); ctx.set_source_surface(sprite('chunk%d' % (k0 + i % 2), 180, 180, lambda c, i=k0 + i % 2: (c.translate(90, 90), shape(c, fur([(-62, -20), (-20, -56), (44, -44), (64, 14), (20, 54), (-44, 44)]), ('#6a7a9c', '#e8a0a8', '#8a92a8', '#a89a8c')[i], [(ell(-24, 28, 44, 30), ('#241c50', '#8a3a60', '#241c50', '#3a2448')[i], .7, 14), (ell(20, -26, 26, 14), '#ffffff', .6, 8)], 7))), -90, -90); ctx.paint(); ctx.restore()
PT.particles = particles
_heldp = PT.held
def held(ctx, what):
    if what == 'soda': shape(ctx, tube([(20, -150), (34, -230), (70, -262)], [13, 13, 13])[0], '#ffffff', [], 5); shape(ctx, poly((-62, -150), (66, -150), (48, 56), (-44, 56)), '#3f78c8', [(ell(-46, -40, 26, 100), '#101c5c', .7, 14), (ell(34, -60, 10, 70), '#c8e4ff', .7, 7)], 6); shape(ctx, poly((-57, -90), (60, -90), (54, -20), (-51, -20)), '#ffffff', [], 0); shape(ctx, ell(2, -152, 72, 17), '#f4f8ff', [], 5.5)
    elif what == 'sandwich':
        for y, c, h in ((10, '#e8b870', 34), (-22, '#7ac05a', 16), (-38, '#e8607a', 18), (-56, '#ffd85a', 14), (-90, '#e8b870', 40)): shape(ctx, fur([(-100, y), (-90, y - h), (90, y - h), (100, y), (90, y + h * .3), (-90, y + h * .3)]), c, [(ell(-60, y, 50, h * .5), '#5a2040', .5, 9)], 5)
    else: _heldp(ctx, what)
PT.held = held
