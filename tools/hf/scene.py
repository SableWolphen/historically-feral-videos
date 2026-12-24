"""Backgrounds, props, text and effects for Historically Feral videos."""
import math, random
import cairo
from draw import (hexc, mix, cel, flat, line, curve, ellipse_path, poly_path, blob, INK, col,
                  draw_character, draw_quadruped, draw_bird, spec, shade_of, draw_held)

W, H = 1080, 1920
SKY = {'day': ('#8bc8e4', '#b9e0f0'), 'sunset': ('#e4886c', '#f5c08a'), 'night': ('#2a2638', '#3d3650'),
       'dusk': ('#6a5a8a', '#e4886c'), 'storm': ('#4a5260', '#7a8492'), 'snow': ('#c9d6e2', '#eef3f7'),
       'red': ('#b8323a', '#d9534f'), 'gold': ('#f1b53a', '#f9cd69')}

def grad(ctx, top, bot, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *col(top)); g.add_color_stop_rgb(1, *col(bot))
    ctx.set_source(g); ctx.rectangle(-W, y0, W * 3, y1 - y0); ctx.fill()

def sunburst(ctx, c1='#f9cd69', c2='#f1b53a', cx=W / 2, cy=H * 0.62, n=24, rot=0.0):
    ctx.set_source_rgb(*col(c1)); ctx.rectangle(-W, -H, W * 3, H * 3); ctx.fill()
    ctx.set_source_rgb(*col(c2))
    for i in range(n):
        a0 = rot + 2 * math.pi * i / n; a1 = a0 + math.pi / n
        ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a0) * 3000, cy + math.sin(a0) * 3000)
        ctx.line_to(cx + math.cos(a1) * 3000, cy + math.sin(a1) * 3000); ctx.close_path(); ctx.fill()

def clouds(ctx, t, seed=1, tint='#ffffff', n=4, y0=120, y1=700):
    rnd = random.Random(seed)
    for i in range(n):
        x = (rnd.uniform(-200, W) + t * rnd.uniform(8, 20)) % (W + 400) - 200
        y = rnd.uniform(y0, y1); s = rnd.uniform(0.7, 1.3)
        def cp(ctx, x=x, y=y, s=s):
            for dx, dy, r in ((-70, 10, 45), (-20, -20, 60), (45, -5, 50), (95, 15, 38), (10, 25, 55)):
                ctx.new_sub_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
        ctx.save(); cp(ctx); ctx.set_source_rgb(*col(tint)); ctx.fill(); ctx.restore()

def stars(ctx, seed=3, n=60):
    rnd = random.Random(seed)
    ctx.set_source_rgba(1, 1, 0.9, 0.85)
    for _ in range(n):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, H * 0.55), rnd.uniform(1.5, 4), 0, 7); ctx.fill()

def ground(ctx, kind, y, mood='day'):
    dark = mood in ('night', 'storm')
    def dim(c): return mix(hexc(c), hexc('#2a2638'), 0.55) if dark else hexc(c)
    if kind == 'grass':
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, H)), dim('#7fbf6a'), ink=False)
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, 14)), dim('#5ea050'), ink=False)
    elif kind == 'sand':
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, H)), dim('#e9d19e'), ink=False)
    elif kind == 'snow':
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, H)), dim('#f4f8fb'), ink=False)
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, 10)), dim('#d0dde8'), ink=False)
    elif kind == 'sea':
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, H)), dim('#4f8fc0'), ink=False)
        for k in range(8):
            yy = y + 40 + k * 60
            line(ctx, [(60 + (k % 2) * 140, yy), (180 + (k % 2) * 140, yy)], lw=5, c=dim('#8bc0e4'))
            line(ctx, [(560 + (k % 2) * 140, yy + 20), (700 + (k % 2) * 140, yy + 20)], lw=5, c=dim('#8bc0e4'))
    elif kind == 'street' or kind == 'floor':
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, H)), dim('#b8a58a' if kind == 'street' else '#9a7a5a'), ink=False)
        for k in range(0, 1400, 140):
            line(ctx, [(k - 100, y), (k - 300, H)], lw=3, c=dim('#8a7a62'))
    elif kind == 'mud':
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, H)), dim('#7a5e44'), ink=False)
    elif kind == 'ice':
        flat(ctx, lambda c: (c.rectangle(-W, y, W * 3, H)), dim('#dcecf5'), ink=False)
        for k in range(6):
            line(ctx, [(k * 200, y + 40), (k * 200 + 120, y + 160), (k * 200 + 60, y + 300)], lw=3, c=dim('#a8c8dc'))

def mountains(ctx, y, c='#7e9a7a', snowcap=False, seed=2, big=1.0, volcano=False, smoke=0.0):
    rnd = random.Random(seed)
    if volcano:
        pts = [(-100, y), (300, y - 520 * big), (420, y - 560 * big), (540, y - 560 * big), (660, y - 520 * big), (1180, y)]
        cel(ctx, poly_path(pts), c)
        if smoke > 0:
            for k in range(6):
                r = 60 + k * 35 * smoke
                flat(ctx, ellipse_path(480 + math.sin(k) * 40 * smoke, y - 600 * big - k * 90 * smoke, r, r * 0.8), '#4a4450', ink=True, lw=4)
        return
    xs = [-150, 150, 420, 700, 950, 1250]
    for i in range(len(xs) - 1):
        cx = (xs[i] + xs[i + 1]) / 2; h = rnd.uniform(320, 520) * big
        cel(ctx, poly_path([(xs[i] - 120, y), (cx, y - h), (xs[i + 1] + 120, y)]), c)
        if snowcap:
            flat(ctx, poly_path([(cx - h * 0.18, y - h * 0.8), (cx, y - h), (cx + h * 0.18, y - h * 0.8), (cx + 20, y - h * 0.84), (cx - 10, y - h * 0.78)]), '#f4f8fb', lw=4)

def hills(ctx, y, c='#9cc98a', seed=1):
    cel(ctx, poly_path([(-200, y + 60), (-50, y - 120), (300, y - 60), (650, y - 170), (1000, y - 80), (1300, y + 60)], smooth=True), c)

def buildings(ctx, y, style='euro', seed=4, mood='day', n=6):
    rnd = random.Random(seed)
    dark = mood in ('night',)
    x = -60
    while x < W + 60:
        w = rnd.uniform(150, 240); h = rnd.uniform(260, 520)
        if style == 'roman':
            c = rnd.choice(['#e9c9a0', '#d9a978', '#f0dcc0', '#c98a5a'])
        elif style == 'asia':
            c = rnd.choice(['#d8b48a', '#c98a5a', '#e9d6b8'])
        elif style == 'modern':
            c = rnd.choice(['#9aa6b8', '#b8c2d0', '#7d8a9e'])
        else:
            c = rnd.choice(['#c9a27a', '#b8866a', '#d9c2a0', '#a8a0b0', '#c4b29a'])
        if dark: c = mix(hexc(c), hexc('#2a2638'), 0.55)
        cel(ctx, poly_path([(x, y), (x, y - h), (x + w, y - h), (x + w, y)]), c)
        if style in ('euro', 'asia'):
            roof = '#8a3a2a' if style == 'euro' else '#3a4a5a'
            if dark: roof = mix(hexc(roof), hexc('#2a2638'), 0.5)
            cel(ctx, poly_path([(x - 14, y - h), (x + w / 2, y - h - 90), (x + w + 14, y - h)]), roof)
        for wy in range(int(y - h + 50), int(y - 60), 95):
            for wx in (x + 30, x + w - 70):
                wc = '#f8d048' if dark and rnd.random() < 0.6 else ('#3a4660' if not dark else '#2a2638')
                flat(ctx, poly_path([(wx, wy), (wx + 40, wy), (wx + 40, wy + 55), (wx, wy + 55)]), wc, lw=4)
        x += w - 4

def trees(ctx, y, kind='round', seed=5, n=5, mood='day'):
    rnd = random.Random(seed)
    for i in range(n):
        x = rnd.uniform(-50, W + 50); s = rnd.uniform(0.7, 1.2)
        c = '#5e9a4e' if kind != 'jungle' else '#3e7a3e'
        if mood == 'night': c = mix(hexc(c), hexc('#2a2638'), 0.6)
        cel(ctx, poly_path([(x - 14 * s, y), (x - 10 * s, y - 150 * s), (x + 10 * s, y - 150 * s), (x + 14 * s, y)]), '#7a5a3a')
        if kind == 'pine':
            cel(ctx, poly_path([(x - 90 * s, y - 100 * s), (x, y - 380 * s), (x + 90 * s, y - 100 * s)]), c)
        elif kind == 'palm' or kind == 'jungle':
            for a in range(6):
                ang = -math.pi / 2 + (a - 2.5) * 0.5
                cel(ctx, ellipse_path(x + math.cos(ang) * 90 * s, y - 160 * s + math.sin(ang) * 50 * s - 20, 100 * s, 26 * s, ang), c)
        else:
            cel(ctx, blob(x, y - 230 * s, 120 * s, 110 * s, 10, 0.12, i + seed), c)

def interior(ctx, wall='#c9a27a', floor='floor', mood='day', features=()):
    flat(ctx, lambda c: c.rectangle(-W, -H, W * 3, H * 3), wall, ink=False)
    # wainscot
    flat(ctx, lambda c: c.rectangle(-W, H * 0.6, W * 3, 30), mix(hexc(wall), (0, 0, 0), 0.2), ink=False)
    for f in features:
        if f == 'window':
            sky = '#8bc8e4' if mood != 'night' else '#2a2638'
            flat(ctx, poly_path([(620, 260), (960, 260), (960, 760), (620, 760)]), sky, lw=10)
            line(ctx, [(790, 260), (790, 760)], lw=8); line(ctx, [(620, 510), (960, 510)], lw=8)
            if mood == 'night': stars(ctx, 8, 6)
        elif f == 'curtain':
            for x0 in (560, 960):
                cel(ctx, poly_path([(x0 - 40, 200), (x0 + 60, 200), (x0 + 40, 820), (x0 - 50, 820)], smooth=True), '#8a2a3a')
        elif f == 'shelf':
            for row in range(4):
                yy = 280 + row * 170
                flat(ctx, poly_path([(40, yy + 130), (420, yy + 130), (420, yy + 145), (40, yy + 145)]), '#6b4a33', lw=4)
                for k in range(9):
                    flat(ctx, poly_path([(50 + k * 40, yy + 30 + (k % 3) * 8), (84 + k * 40, yy + 30 + (k % 3) * 8), (84 + k * 40, yy + 130), (50 + k * 40, yy + 130)]), ('#b8323a', '#3d7fd1', '#2f8a4e', '#f1b53a', '#6b3a5a')[k % 5], lw=3)
        elif f == 'columns':
            for x in (120, 960):
                cel(ctx, poly_path([(x - 55, 120), (x + 55, 120), (x + 55, 1300), (x - 55, 1300)]), '#efe6d6')
                for k in (-25, 0, 25): line(ctx, [(x + k, 160), (x + k, 1260)], lw=3, c='#c9bfae')
        elif f == 'fireplace':
            flat(ctx, poly_path([(700, 700), (1040, 700), (1040, 1160), (700, 1160)]), '#8a6a5a', lw=6)
            flat(ctx, poly_path([(760, 800), (980, 800), (980, 1160), (760, 1160)]), '#2a2026', lw=6)
            flat(ctx, blob(870, 1080, 80, 70, 7, 0.25, 3), '#f1863a', lw=4)
        elif f == 'bars':
            for x in range(40, W, 120):
                cel(ctx, poly_path([(x, -10), (x + 26, -10), (x + 26, H), (x, H)]), '#8a8f99')
        elif f == 'stone':
            for yy in range(0, int(H * 0.6), 110):
                off = 0 if (yy // 110) % 2 else 90
                for xx in range(-90 + off, W, 180):
                    line(ctx, [(xx, yy), (xx + 170, yy)], lw=3, c=mix(hexc(wall), (0, 0, 0), 0.3))
                    line(ctx, [(xx, yy), (xx, yy + 110)], lw=3, c=mix(hexc(wall), (0, 0, 0), 0.3))
        elif f == 'desk':
            pass
        elif f == 'onair':
            flat(ctx, poly_path([(380, 200), (700, 200), (700, 300), (380, 300)], smooth=False), '#c62828', lw=6)
            text(ctx, 'ON AIR', 540, 268, 64, '#ffffff', font='Luckiest Guy', stroke=0)
        elif f == 'clock':
            flat(ctx, ellipse_path(820, 330, 90, 90), '#fbf8f0', lw=8)
            line(ctx, [(820, 330), (820, 270)], lw=7); line(ctx, [(820, 330), (865, 350)], lw=7)
    ground(ctx, floor, H * 0.62, mood)
    if mood == 'night':
        ctx.set_source_rgba(0.1, 0.08, 0.2, 0.35); ctx.paint()

# ---------------------------------------------------------------- text
def text(ctx, s, x, y, size, fill='#ffffff', font='Nunito', bold=True, stroke=10, stroke_c=INK, align='center', rot=0.0, shadow=True):
    ctx.save()
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    ctx.translate(x, y); ctx.rotate(rot)
    ox = {'center': -ext.width / 2 - ext.x_bearing, 'left': -ext.x_bearing, 'right': -ext.width - ext.x_bearing}[align]
    if shadow and stroke:
        ctx.move_to(ox + 4, 6); ctx.text_path(s); ctx.set_source_rgba(0, 0, 0, 0.28)
        ctx.set_line_width(stroke * 2); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.fill()
    ctx.move_to(ox, 0); ctx.text_path(s)
    if stroke:
        ctx.set_source_rgb(*col(stroke_c)); ctx.set_line_width(stroke * 2); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(*col(fill)); ctx.fill()
    ctx.restore()
    return ext.width

def text_width(ctx, s, size, font='Nunito', bold=True):
    ctx.save(); ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size); w = ctx.text_extents(s).x_advance; ctx.restore(); return w

def wrap(ctx, s, size, maxw, font='Luckiest Guy'):
    words = s.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if text_width(ctx, t, size, font) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    if cur: lines.append(cur)
    return lines

def caption(ctx, words, keyidx, y=H * 0.665, size=80):
    """White extra bold rounded caption, thick outline, one key word in gold."""
    total = sum(text_width(ctx, w + ' ', size) for w in words) - text_width(ctx, ' ', size)
    maxw = W * 0.8
    if total > maxw:
        size = size * maxw / total; total = maxw
    x = W / 2 - total / 2 - 40  # keep away from right edge buttons
    x = max(60, x)
    for i, w in enumerate(words):
        wid = text_width(ctx, w, size)
        text(ctx, w, x + wid / 2, y, size, '#f8d048' if i == keyidx else '#ffffff', font='Nunito', stroke=9)
        x += wid + text_width(ctx, ' ', size)

def tag(ctx, s, x, y, size=78, rot=-0.05, scale=1.0, fill='#f6d24c'):
    if scale < 0.03: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    lines = wrap(ctx, s, size, W * 0.78)
    wmax = max(text_width(ctx, l, size, 'Luckiest Guy') for l in lines)
    hgt = len(lines) * size * 1.05
    pad = 26
    flat(ctx, poly_path([(-wmax / 2 - pad + 12, -size * 0.95 - pad + 12), (wmax / 2 + pad + 12, -size * 0.95 - pad + 12), (wmax / 2 + pad + 12, hgt - size * 0.95 + pad * 0.6 + 12), (-wmax / 2 - pad + 12, hgt - size * 0.95 + pad * 0.6 + 12)]), INK, ink=False)
    flat(ctx, poly_path([(-wmax / 2 - pad, -size * 0.95 - pad), (wmax / 2 + pad, -size * 0.95 - pad), (wmax / 2 + pad, hgt - size * 0.95 + pad * 0.6), (-wmax / 2 - pad, hgt - size * 0.95 + pad * 0.6)]), fill, lw=6)
    for i, l in enumerate(lines):
        text(ctx, l, 0, i * size * 1.05, size, '#1c1518', font='Luckiest Guy', stroke=0, shadow=False)
    ctx.restore()

def sfx(ctx, s, x, y, size=150, rot=-0.12, scale=1.0, gold=False):
    if scale < 0.03: return
    size = min(size, size * (W * 0.8) / max(1, text_width(ctx, s, size, 'Luckiest Guy')))
    half = text_width(ctx, s, size, 'Luckiest Guy') / 2 + 40
    x = min(max(x, half), W - half)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    text(ctx, s, 0, 0, size, '#f8d048' if gold else '#ffffff', font='Luckiest Guy', stroke=11)
    ctx.restore()

def bubble(ctx, s, x, y, tx, ty, size=62, scale=1.0):
    if scale < 0.03: return
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    lines = wrap(ctx, s, size, 560, 'Nunito')
    wmax = max(text_width(ctx, l, size, 'Nunito') for l in lines)
    hh = len(lines) * size * 1.15
    rx, ry = wmax / 2 + 50, hh / 2 + 40
    def bp(c):
        c.save(); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.move_to(-30, ry * 0.8); c.line_to(tx - x, ty - y); c.line_to(30, ry * 0.85)
    ctx.save(); bp(ctx); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    ctx.save(); ctx.scale(rx - 3, ry - 3); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    for i, l in enumerate(lines):
        text(ctx, l, 0, -hh / 2 + size * 0.95 + i * size * 1.15, size, '#1c1518', font='Nunito', stroke=0, shadow=False)
    ctx.restore()

def bigtext(ctx, s, y=H * 0.2, size=170, scale=1.0, c1='#ffffff', c2='#c8323a'):
    if scale < 0.03: return
    lines = wrap(ctx, s.upper(), size, W * 0.86)
    if len(lines) > 3:
        size *= 0.75; lines = wrap(ctx, s.upper(), size, W * 0.86)
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(scale, scale)
    for i, l in enumerate(lines):
        sz = min(size, size * W * 0.88 / max(1, text_width(ctx, l, size, 'Luckiest Guy')))
        text(ctx, l, 0, i * size * 1.0, sz, c1 if i % 2 == 0 else c2, font='Luckiest Guy', stroke=12)
    ctx.restore()

# ---------------------------------------------------------------- props
def prop(ctx, kind, x, y, s=1.0, t=0.0, mood='day', opt=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    k = kind
    if k == 'ship':
        cel(ctx, poly_path([(-300, 0), (300, 0), (240, 110), (-240, 110)]), '#8a5a3a')
        line(ctx, [(-280, 30), (280, 30)], lw=4)
        line(ctx, [(0, 0), (0, -460)], lw=10)
        sail = poly_path([(-200, -420), (200, -420), (215, -80), (-215, -80)], smooth=False)
        ctx.save(); sail(ctx); ctx.clip()
        ctx.set_source_rgb(*hexc('#f4ead6')); ctx.paint()
        for xx in range(-200, 220, 80):
            flat(ctx, poly_path([(xx, -440), (xx + 40, -440), (xx + 40, -60), (xx, -60)]), opt or '#c8323a', ink=False)
        ctx.restore(); sail(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    elif k == 'junk':
        cel(ctx, poly_path([(-300, 0), (300, -40), (240, 110), (-240, 110)], smooth=True), '#6b4a33')
        for xx, h in ((-90, 380), (90, 330)):
            line(ctx, [(xx, 0), (xx, -h)], lw=8)
            cel(ctx, poly_path([(xx - 10, -h + 20), (xx + 150, -h + 40), (xx + 140, -40), (xx - 10, -40)]), '#c8323a')
            for yy in range(-h + 80, -40, 60): line(ctx, [(xx - 10, yy), (xx + 145, yy + 10)], lw=3)
    elif k == 'boat':
        cel(ctx, poly_path([(-180, 0), (180, 0), (140, 70), (-140, 70)], smooth=True), '#9a6a3a')
    elif k == 'sub':
        pass
    elif k == 'house':
        cel(ctx, poly_path([(-160, 0), (-160, -240), (160, -240), (160, 0)]), opt or '#c9a27a')
        cel(ctx, poly_path([(-190, -240), (0, -380), (190, -240)]), '#8a3a2a')
        flat(ctx, poly_path([(-40, 0), (-40, -120), (40, -120), (40, 0)]), '#5a3a24', lw=5)
    elif k == 'tower':
        ang = opt if opt is not None else 0.0
        ctx.rotate(ang)
        for i in range(8):
            yy = -i * 110
            cel(ctx, poly_path([(-110, yy), (110, yy), (110, yy - 110), (-110, yy - 110)]), '#f4efe2')
            for xx in (-70, -20, 30, 80):
                flat(ctx, poly_path([(xx - 14, yy - 25), (xx + 14, yy - 25), (xx + 14, yy - 90), (xx - 14, yy - 90)], smooth=False), '#c9bfae', lw=3)
            line(ctx, [(-120, yy), (120, yy)], lw=6)
        cel(ctx, poly_path([(-80, -880), (80, -880), (80, -960), (-80, -960)]), '#f4efe2')
    elif k == 'jar':
        cel(ctx, poly_path([(-150, 0), (-190, -160), (-120, -320), (120, -320), (190, -160), (150, 0)], smooth=True), '#c9773a')
        flat(ctx, ellipse_path(0, -310, 110, 30), '#2a2026', lw=5)
    elif k == 'chest':
        cel(ctx, poly_path([(-160, 0), (-160, -150), (160, -150), (160, 0)]), '#8a5a3a')
        cel(ctx, poly_path([(-160, -150), (-150, -230), (150, -230), (160, -150)], smooth=True), '#9a6a3a')
        for xx, yy in ((-80, -200), (-20, -215), (40, -205), (90, -195), (0, -185)):
            flat(ctx, ellipse_path(xx, yy, 30, 30), '#f1b53a', lw=4)
    elif k == 'coins':
        rnd = random.Random(2)
        for i in range(14):
            flat(ctx, ellipse_path(rnd.uniform(-180, 180), rnd.uniform(-60, 20), 28, 16), '#f1b53a', lw=4)
    elif k == 'desk':
        cel(ctx, poly_path([(-330, 0), (330, 0), (330, 60), (-330, 60)]), '#8a5a3a')
        cel(ctx, poly_path([(-310, 60), (-270, 60), (-270, 400), (-310, 400)]), '#6b4a33')
        cel(ctx, poly_path([(270, 60), (310, 60), (310, 400), (270, 400)]), '#6b4a33')
    elif k == 'radio':
        cel(ctx, poly_path([(-170, 0), (-170, -260), (-120, -320), (120, -320), (170, -260), (170, 0)], smooth=True), '#8a5a3a')
        flat(ctx, ellipse_path(0, -170, 100, 90), '#c9a27a', lw=5)
        for yy in range(-240, -100, 25): line(ctx, [(-80, yy), (80, yy)], lw=3, c='#8a6a4a')
        flat(ctx, ellipse_path(-90, -40, 22, 22), '#f1b53a', lw=4); flat(ctx, ellipse_path(90, -40, 22, 22), '#f1b53a', lw=4)
    elif k == 'telescope':
        cel(ctx, poly_path([(-260, 0), (300, -330), (340, -280), (-220, 40)], smooth=False), '#c9a14a')
        line(ctx, [(0, -150), (-80, 200)], lw=8); line(ctx, [(0, -150), (90, 200)], lw=8)
    elif k == 'moon':
        flat(ctx, ellipse_path(0, 0, 140, 140), '#f4efd8', lw=6)
        for (xx, yy, r) in ((-40, -30, 26), (50, 20, 20), (-10, 60, 16)):
            flat(ctx, ellipse_path(xx, yy, r, r), '#ddd5b5', ink=False)
    elif k == 'sun':
        ctx.set_source_rgba(1, 0.9, 0.5, 0.35); ctx.arc(0, 0, 200, 0, 7); ctx.fill()
        flat(ctx, ellipse_path(0, 0, 120, 120), '#f8d048', lw=6)
    elif k == 'tree':
        cel(ctx, poly_path([(-20, 0), (-14, -220), (14, -220), (20, 0)]), '#7a5a3a')
        cel(ctx, blob(0, -300, 170, 150, 10, 0.12, 3), '#5e9a4e')
    elif k == 'xmastree':
        cel(ctx, poly_path([(-120, 0), (0, -300), (120, 0)]), '#2f6e49')
        for (xx, yy, c) in ((-40, -60, '#f8d048'), (30, -120, '#e04a5a'), (-10, -200, '#8bc8e4'), (50, -40, '#f8d048')):
            ctx.set_source_rgba(1, 0.9, 0.4, 0.4); ctx.arc(xx, yy, 30, 0, 7); ctx.fill()
            flat(ctx, ellipse_path(xx, yy, 12, 12), c, lw=3)
    elif k == 'bars':
        for xx in range(-400, 420, 110):
            cel(ctx, poly_path([(xx, -900), (xx + 26, -900), (xx + 26, 300), (xx, 300)]), '#8a8f99')
        cel(ctx, poly_path([(-440, -880), (440, -880), (440, -840), (-440, -840)]), '#8a8f99')
    elif k == 'map_pin':
        cel(ctx, poly_path([(0, 0), (-38, -60), (-30, -100), (0, -118), (30, -100), (38, -60)], smooth=True), '#c8323a')
        flat(ctx, ellipse_path(0, -80, 14, 14), '#ffffff', lw=3)
    elif k == 'barrel':
        cel(ctx, poly_path([(-70, 0), (-85, -90), (-70, -180), (70, -180), (85, -90), (70, 0)], smooth=True), '#9a6a3a')
        line(ctx, [(-80, -40), (80, -40)], lw=5); line(ctx, [(-80, -140), (80, -140)], lw=5)
    elif k == 'vat':
        cel(ctx, poly_path([(-260, 0), (-280, -700), (280, -700), (260, 0)]), '#8a5a3a')
        for yy in (-120, -300, -480, -640):
            cel(ctx, poly_path([(-285, yy - 14), (285, yy - 14), (285, yy + 14), (-285, yy + 14)]), '#5a5a62')
    elif k == 'wave':
        cel(ctx, poly_path([(-700, 300), (-700, -60), (-400, -320), (-100, -380), (200, -300), (400, -160), (300, -100), (500, 0), (700, 80), (700, 300)], smooth=True), opt or '#5a3418')
        for xx in (-450, -150, 150):
            curve(ctx, (xx, -250), (xx + 60, -330), (xx + 140, -330), (xx + 180, -250), lw=6, c='#f4ead6')
    elif k == 'fire':
        for i in range(5):
            ph = t * 6 + i
            hh = 260 + math.sin(ph) * 30
            flat(ctx, poly_path([(-200 + i * 100, 0), (-160 + i * 100, -hh), (-120 + i * 100, -hh * 0.6), (-90 + i * 100, -hh * 1.15), (-40 + i * 100, 0)], smooth=True), '#f1863a', lw=4)
            flat(ctx, poly_path([(-170 + i * 100, 0), (-145 + i * 100, -hh * 0.6), (-110 + i * 100, -hh * 0.75), (-80 + i * 100, 0)], smooth=True), '#f8d048', ink=False)
    elif k == 'smoke':
        for i in range(5):
            r = 80 + i * 30
            flat(ctx, ellipse_path(math.sin(i + t) * 30, -i * 110 - t * 20, r, r * 0.8), '#5a5560', lw=4, alpha=0.95)
    elif k == 'snowfall':
        rnd = random.Random(9)
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for _ in range(90):
            xx = rnd.uniform(-x, W - x); yy = (rnd.uniform(-y, H - y) + t * rnd.uniform(60, 140)) % H - y
            ctx.arc(xx, yy, rnd.uniform(3, 8), 0, 7); ctx.fill()
    elif k == 'rain':
        rnd = random.Random(9)
        ctx.set_source_rgba(0.8, 0.9, 1, 0.6); ctx.set_line_width(3)
        for _ in range(120):
            xx = rnd.uniform(-x, W - x); yy = (rnd.uniform(-y, H - y) + t * 900) % H - y
            ctx.move_to(xx, yy); ctx.line_to(xx - 12, yy + 40); ctx.stroke()
    elif k == 'stink':
        for i in range(4):
            off = i * 90
            pts = [(-200 + off + math.sin(t * 3 + j) * 25, -j * 60 - i * 20) for j in range(6)]
            line(ctx, pts, lw=10, c='#8aa83a')
    elif k == 'notes':
        for i in range(4):
            xx = -200 + i * 140 + math.sin(t * 2 + i) * 20; yy = -i * 50 - (t * 40 % 120)
            flat(ctx, ellipse_path(xx, yy, 24, 18, -0.3), '#f8d048', lw=4)
            line(ctx, [(xx + 20, yy), (xx + 20, yy - 80), (xx + 50, yy - 60)], lw=6, c='#f8d048')
    elif k == 'sparkles':
        for i in range(6):
            a = i * 1.05 + t; r = 160 + 30 * math.sin(t * 3 + i)
            xx, yy = math.cos(a) * r, math.sin(a) * r * 0.6
            sc = 0.6 + 0.4 * abs(math.sin(t * 4 + i))
            flat(ctx, poly_path([(xx, yy - 30 * sc), (xx + 8 * sc, yy - 8 * sc), (xx + 30 * sc, yy), (xx + 8 * sc, yy + 8 * sc), (xx, yy + 30 * sc), (xx - 8 * sc, yy + 8 * sc), (xx - 30 * sc, yy), (xx - 8 * sc, yy - 8 * sc)]), '#fff6c0', lw=3)
    elif k == 'trench':
        flat(ctx, poly_path([(-700, 0), (700, 0), (700, 400), (-700, 400)]), '#6b5038', ink=False)
        for xx in range(-600, 700, 120):
            cel(ctx, poly_path([(xx, 0), (xx + 110, 0), (xx + 100, -50), (xx + 10, -55)], smooth=True), '#c9b98a')
        for xx in range(-640, 700, 160):
            line(ctx, [(xx, -60), (xx + 40, -130), (xx + 80, -60)], lw=4, c='#4a4048')
    elif k == 'crater':
        cel(ctx, ellipse_path(0, 0, 300, 70), '#6b5038')
        flat(ctx, ellipse_path(0, -10, 220, 40), '#3a2a20', ink=False)
        ctx.set_source_rgba(0.6, 1, 0.6, 0.35 + 0.2 * math.sin(t * 4)); ctx.arc(0, -40, 200, 0, 7); ctx.fill()
    elif k == 'tripod':
        for sx in (-1, 0, 1):
            line(ctx, [(0, -500), (sx * 260, 300)], lw=14, c='#3a3a44')
        cel(ctx, ellipse_path(0, -520, 160, 70), '#5a5a66')
        flat(ctx, ellipse_path(40, -520, 30, 20), '#8cff7a', lw=4)
    elif k == 'statue':
        pass
    elif k == 'painting':
        draw_held(ctx, 'painting', 0, 0)
    elif k == 'cheese':
        draw_held(ctx, 'cheese', 0, 0)
    elif k == 'paper':
        draw_held(ctx, 'newspaper', 0, 0)
    elif k == 'scroll':
        draw_held(ctx, 'scroll', 0, 0)
    elif k == 'bone':
        draw_held(ctx, 'bone', 0, 0)
    elif k == 'flower':
        draw_held(ctx, 'flower', 0, 0)
    elif k == 'blueprint':
        draw_held(ctx, 'blueprint', 0, 0)
    elif k == 'stone':
        cel(ctx, poly_path([(-200, 0), (-210, -150), (200, -160), (210, 0)], smooth=False), '#b8a58a')
        if opt == 'broken':
            line(ctx, [(-20, -160), (10, -80), (-10, 0)], lw=7)
    elif k == 'screen':
        cel(ctx, poly_path([(-300, 0), (-300, -400), (300, -400), (300, 0)]), '#1f2a30')
        flat(ctx, poly_path([(-270, -30), (-270, -370), (270, -370), (270, -30)]), '#2a1515' if opt else '#123018', lw=4)
        if opt:
            text(ctx, opt, 0, -170, 110 if len(opt) < 8 else 70, '#ff4a4a', font='Luckiest Guy', stroke=0, shadow=False)
    elif k == 'car':
        cel(ctx, poly_path([(-220, -40), (-200, -160), (60, -170), (120, -80), (230, -70), (230, -10), (-220, -10)], smooth=False), opt or '#6b3a2a')
        for xx in (-140, 150):
            flat(ctx, ellipse_path(xx, 0, 55, 55), '#2a2026', lw=5)
            flat(ctx, ellipse_path(xx, 0, 18, 18), '#c9a14a', lw=3)
        line(ctx, [(60, -170), (40, -240)], lw=6)
    elif k == 'bicycle':
        for xx in (-110, 110):
            ellipse_path(xx, 0, 80, 80)(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        line(ctx, [(-110, 0), (-20, -110), (110, 0), (60, -110), (-20, -110), (0, 0), (-110, 0)], lw=7, c='#3d7fd1')
    elif k == 'plane':
        cel(ctx, poly_path([(-260, 0), (200, -30), (260, 0), (200, 30)], smooth=True), '#c9ced5')
        cel(ctx, poly_path([(-40, -10), (80, -10), (-20, -150), (-80, -150)]), '#9aa0a8')
        cel(ctx, poly_path([(-230, -10), (-170, -10), (-230, -90), (-260, -90)]), '#9aa0a8')
    elif k == 'train':
        cel(ctx, poly_path([(-300, 0), (-300, -220), (100, -220), (100, -320), (220, -320), (220, -160), (300, -140), (300, 0)]), opt or '#2f4a6a')
        for xx in (-200, -60, 100, 230):
            flat(ctx, ellipse_path(xx, 10, 50, 50), '#2a2026', lw=5)
    elif k == 'sled':
        cel(ctx, poly_path([(-200, 0), (180, 0), (240, -40), (220, 10), (-200, 20)], smooth=True), '#8a5a3a')
        cel(ctx, poly_path([(-160, -10), (120, -10), (120, -90), (-160, -90)]), '#c9a27a')
    elif k == 'raft':
        cel(ctx, poly_path([(-220, 0), (220, 0), (200, 50), (-200, 50)], smooth=True), '#d9a43a')
    elif k == 'gavel':
        cel(ctx, poly_path([(-120, -40), (60, -40), (60, 30), (-120, 30)]), '#6b4a33')
    elif k == 'lifeboat':
        cel(ctx, poly_path([(-260, 0), (260, 0), (200, 90), (-200, 90)], smooth=True), '#f4ead6')
    elif k == 'dino':
        for i in range(9):
            flat(ctx, ellipse_path(-300 + i * 70, -100 - 40 * math.sin(i * 0.5), 28, 18), '#efe6d0', lw=4)
        for i in range(6):
            line(ctx, [(-200 + i * 60, -100), (-210 + i * 60, 0)], lw=10, c='#efe6d0'); line(ctx, [(-200 + i * 60, -100), (-210 + i * 60, 0)], lw=4, c=INK)
        cel(ctx, poly_path([(260, -150), (360, -170), (380, -120), (280, -100)], smooth=True), '#efe6d0')
    elif k == 'wire':
        for xx in (-450, -150, 150, 450):
            cel(ctx, poly_path([(xx - 12, 0), (xx + 12, 0), (xx + 8, -520), (xx - 8, -520)]), '#7a5a3a')
            line(ctx, [(xx - 50, -490), (xx + 50, -490)], lw=8)
        curve(ctx, (-600, -470), (-300, -420), (0, -420), (300, -470), lw=4)
        curve(ctx, (300, -470), (450, -440), (550, -440), (700, -470), lw=4)
        sx = ((t * 600) % 1300) - 650
        ctx.set_source_rgba(1, 0.95, 0.4, 0.9); ctx.arc(sx, -440 - 20 * math.sin(sx / 300), 22, 0, 7); ctx.fill()
    elif k == 'medal':
        flat(ctx, poly_path([(-30, -120), (30, -120), (30, -40), (-30, -40)]), '#c62828', lw=4)
        flat(ctx, ellipse_path(0, 0, 60, 60), '#f1b53a', lw=5)
        flat(ctx, poly_path([(0, -35), (10, -10), (35, -8), (15, 8), (22, 32), (0, 18), (-22, 32), (-15, 8), (-35, -8), (-10, -10)]), '#f8d878', lw=3)
    elif k == 'clock':
        flat(ctx, ellipse_path(0, 0, 140, 140), '#fbf8f0', lw=10)
        a = t * 2
        line(ctx, [(0, 0), (math.sin(a) * 100, -math.cos(a) * 100)], lw=8); line(ctx, [(0, 0), (math.sin(a / 12) * 60, -math.cos(a / 12) * 60)], lw=10)
    elif k == 'ruins':
        for i, (xx, hh) in enumerate(((-350, 220), (-150, 140), (80, 260), (300, 160))):
            cel(ctx, poly_path([(xx - 70, 0), (xx - 70, -hh), (xx - 20, -hh - 30), (xx + 30, -hh + 10), (xx + 70, -hh - 20), (xx + 70, 0)]), '#8a8078')
        smoke = True
    elif k == 'island':
        cel(ctx, poly_path([(-400, 0), (-250, -120), (0, -180), (250, -110), (400, 0)], smooth=True), '#8a8a78')
    elif k == 'iceblock':
        cel(ctx, poly_path([(-300, 0), (-260, -200), (-60, -260), (120, -220), (300, 0)]), '#e6f2f8')
        line(ctx, [(-150, -180), (-120, -60)], lw=3, c='#a8c8dc')
    elif k == 'hydrant':
        cel(ctx, poly_path([(-40, 0), (-40, -120), (40, -120), (40, 0)], smooth=False), '#c62828')
        cel(ctx, ellipse_path(0, -125, 48, 28), '#c62828')
    elif k == 'ballot':
        cel(ctx, poly_path([(-160, 0), (-160, -200), (160, -200), (160, 0)]), '#efe6d6')
        flat(ctx, poly_path([(-80, -200), (80, -200), (80, -185), (-80, -185)]), INK, ink=False)
    elif k == 'phone':
        cel(ctx, poly_path([(-90, 0), (-90, -80), (90, -80), (90, 0)], smooth=True), '#c62828')
        cel(ctx, poly_path([(-110, -90), (110, -90), (100, -130), (-100, -130)], smooth=True), '#c62828')
    ctx.restore()

def map_bg(ctx, labels=(), pin=None, route=None, t=0.0, water='#7bbed3', land='#e9d19e', seed=1, shape='coast'):
    flat(ctx, lambda c: c.rectangle(-W, -H, W * 3, H * 3), water, ink=False)
    rnd = random.Random(seed)
    if shape == 'coast':
        pts = [(-100, -100), (700, -100), (620, 300), (720, 600), (560, 900), (640, 1250), (480, 1600), (560, 2100), (-100, 2100)]
        cel(ctx, poly_path(pts, smooth=True), land, light=(0, 0))
        pts2 = [(1200, 400), (900, 520), (860, 900), (960, 1300), (880, 1700), (1200, 1900)]
        cel(ctx, poly_path(pts2, smooth=True), land, light=(0, 0))
    elif shape == 'island':
        cel(ctx, blob(W / 2, H / 2, 300, 420, 12, 0.18, seed), land, light=(0, 0))
    elif shape == 'continent':
        cel(ctx, blob(W / 2, H / 2, 620, 900, 16, 0.15, seed), land, light=(0, 0))
        for i in range(4):
            flat(ctx, blob(rnd.uniform(200, 880), rnd.uniform(400, 1500), 60, 40, 8, 0.2, i), water, lw=4)
    elif shape == 'sea':
        cel(ctx, poly_path([(-100, -100), (1180, -100), (1180, 300), (700, 450), (300, 380), (-100, 500)], smooth=True), land, light=(0, 0))
        cel(ctx, poly_path([(-100, 1500), (400, 1400), (800, 1550), (1180, 1450), (1180, 2100), (-100, 2100)], smooth=True), land, light=(0, 0))
    # light paper texture lines
    for i in range(6):
        line(ctx, [(rnd.uniform(0, W), rnd.uniform(0, H)), (rnd.uniform(0, W), rnd.uniform(0, H))], lw=2, c=mix(hexc(land), (0, 0, 0), 0.08))
    if route:
        (x0, y0), (x1, y1) = route
        prog = min(1, t / 2.0)
        xm, ym = x0 + (x1 - x0) * prog, y0 + (y1 - y0) * prog
        ctx.set_dash([24, 18]); line(ctx, [(x0, y0), (xm, ym)], lw=9, c='#c8323a'); ctx.set_dash([])
    for (s, x, y) in labels:
        sz = min(66, 66 * (W * 0.7) / max(1, text_width(ctx, s.upper(), 66, 'Luckiest Guy')))
        xx = min(max(x, text_width(ctx, s.upper(), sz, 'Luckiest Guy') / 2 + 90), W - text_width(ctx, s.upper(), sz, 'Luckiest Guy') / 2 - 90)
        text(ctx, s.upper(), xx, y, sz, '#6b5038', font='Luckiest Guy', stroke=0, shadow=False)
    if pin:
        bounce = abs(math.sin(min(t, 1.2) * 5)) * 30 * max(0, 1 - t)
        prop(ctx, 'map_pin', pin[0], pin[1] - bounce, 1.4)
