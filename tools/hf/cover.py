"""The opening cover: one painted character up close, the story's scene dark and tinted, its prop floating, a year and one glowing word."""
import math, random, os, re, cairo
import paint as PT, scene as S
from paint import *
from paint2 import sprite
from paint3 import SPR
T_COVER = 3.4
TINT = dict(orange=('#ff8a30', '#4a1808'), blue=('#4a9aff', '#081a4c'), gold=('#ffc030', '#46240a'), green=('#5aea6a', '#06341c'), red=('#ff4a4a', '#48060e'), sky=('#6ad4ff', '#0a2c4c'), teal=('#3ae8d0', '#053640'), purple=('#b87aff', '#260a52'), pink=('#ff7ac0', '#480a34'))
def load(num):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'covers.txt')
    for ln in open(p, encoding='utf-8'):
        q = [x.strip() for x in ln.split('|')]
        if q[0] == str(num): return dict(year=q[1], line=q[2], word=q[3], tint=TINT[q[4]], char=q[5].split(':')[0], ex=q[5].split(':')[1], prop=q[6] if len(q) > 6 else '')
_c = {}
def back(cv, bg):
    k = id(cv)
    if k not in _c:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); hi, lo = cv['tint']; c.save(); c.translate(W / 2, H * .5); c.scale(1.25, 1.25); c.translate(-W / 2, -H * .52); c.set_source_surface(PT.background(bg if bg in PT.BGS else 'night', 7), 0, 0); c.paint(); c.restore()
        c.set_operator(cairo.OPERATOR_HSL_COLOR); c.set_source_rgb(*C(hi)); c.paint_with_alpha(.82); c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgb(*C(mix_(lo, hi, .30))); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
        glow(c, W / 2, 640, 900, hi, .50); g = cairo.RadialGradient(W / 2, 680, 380, W / 2, 760, 1250); g.add_color_stop_rgba(0, *C(lo), 0); g.add_color_stop_rgba(.55, *C(mix_(lo, '#000008', .45)), .72); g.add_color_stop_rgba(1, *C('#030208'), .97); c.set_source(g); c.paint(); s.flush(); _c[k] = s
    return _c[k]
def one(ctx, name, x, y, size, a, tint):
    if name.startswith('h:'):
        sn = sprite('cov' + name, 460, 560, lambda c: (c.translate(230, 400), PT.held(c, name[2:]))); w, h = 460, 560; k = size / 400
    else: w, h, fn = SPR[name]; sn = sprite('p3' + name, w, h, fn); k = size / max(w, h)
    glow(ctx, x, y, size * .72, tint, .42); ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(k, k); ctx.set_source_surface(sn, -w / 2, -h / 2); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
SPOTS = ((880, 330, 330, .14), (190, 420, 290, -.16), (935, 760, 250, -.1), (130, 800, 240, .18), (650, 190, 200, .05), (340, 200, 200, -.12))
def fit(ctx, s, size, wmax): return min(size, size * wmax / max(1, S.text_width(ctx, s, size, 'Bangers')))
def draw(ctx, cv, story, t):
    hi, lo = cv['tint']; bg = story.ROWS[0].get('bg', 'night'); ctx.set_source_surface(back(cv, bg), 0, 0); ctx.paint()
    ctx.save(); ctx.translate(W / 2, 660); ctx.rotate(t * .05)
    for i in range(18):
        a = i * math.pi / 9; ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 1700, math.sin(a) * 1700); ctx.line_to(math.cos(a + .15) * 1700, math.sin(a + .15) * 1700); ctx.close_path()
    g = cairo.RadialGradient(0, 0, 150, 0, 0, 1100); g.add_color_stop_rgba(0, *C(hi), .30); g.add_color_stop_rgba(1, *C(hi), 0); ctx.set_source(g); ctx.fill(); ctx.restore()
    name, _, n = cv['prop'].partition('*'); n = int(n or 1)
    pop = 1 + .10 * math.exp(-t * 6)
    if name and n > 1:
        for i, (x, y, sz, a) in enumerate(SPOTS[:n]): one(ctx, name, x + math.sin(t * 1.2 + i) * 14, y + math.sin(t * 1.7 + i * 2) * 20 - 20 * t, sz, a + math.sin(t * 1.3 + i) * .06, hi)
    elif name: big = name in ('whale', 'ship', 'longship', 'rgalley', 'steamer', 'mansion', 'moose', 'house', 'halfhouse', 'tank', 'chair', 'eiffel', 'liberty', 'rocket', 'loco', 'sub', 'fort', 'platform', 'gun1', 'mermaid', 'torpedo', 'tv', 'book', 'cheese', 'sptree', 'raft', 'lhouse', 'coffin', 'tent', 'greendress', 'beak'); one(ctx, name, (835 if big else 870) + math.sin(t) * 10, 340 + math.sin(t * 1.6) * 16, 560 if big else 400, .06 + math.sin(t * 1.2) * .04, hi)
    kind, kw = story.CAST[cv['char']]; z = 1.86 + .045 * t; ctx.save(); ctx.translate(W * (.46 if name and n == 1 else .5), 1120 + 14 * t); ctx.scale(z, z); PT.character(ctx, kind, kw, cv['ex'], 'down', None, t, 'night' if hi in ('#4a9aff', '#b87aff', '#6ad4ff', '#3ae8d0') else 'fire', 1, 5, 1.55 < t < 1.68); ctx.restore()
    g = cairo.LinearGradient(0, 930, 0, H); g.add_color_stop_rgba(0, .01, .01, .04, 0); g.add_color_stop_rgba(.22, *C(mix_(lo, '#000008', .7)), .72); g.add_color_stop_rgba(.55, *C(mix_(lo, '#000008', .85)), .93); g.add_color_stop_rgba(1, .01, .01, .03, 1); ctx.set_source(g); ctx.rectangle(0, 900, W, H - 900); ctx.fill()
    r = random.Random(9); [fill(ctx, ell((r.uniform(0, W) + math.sin(t + i) * 20) % W, (r.uniform(0, H) - t * r.uniform(20, 70)) % H, *(r.choice((2.5, 3.5, 5)),) * 2), mix_(hi, '#ffffff', .6), r.uniform(.25, .8)) for i in range(60)]
    line, word = cv['line'].upper(), cv['word'].upper(); s1 = fit(ctx, line, 104, W * .88); s2 = fit(ctx, word, 330, W * .90); yb = 1545
    S.text(ctx, cv['year'], W / 2, yb - s2 * .86 - s1 * 1.12, 78, '#ffd050', font='Bangers', stroke=13, shadow=False)
    S.text(ctx, line, W / 2, yb - s2 * .86, s1, '#ffffff', font='Bangers', stroke=14, shadow=False)
    pul = .75 + .25 * math.sin(t * 4 + 1.2)
    for rr, a in ((s2 * .95, .34), (s2 * .6, .30)): ctx.save(); ctx.translate(W / 2, yb - s2 * .36); ctx.scale(min(1.9, 1.05 * S.text_width(ctx, word, s2, 'Bangers') / (2 * rr) + .3), 1); glow(ctx, 0, 0, rr, hi, a * pul); ctx.restore()
    ctx.save(); ctx.translate(W / 2, yb - s2 * .36); ctx.scale(pop, pop); ctx.translate(-W / 2, -(yb - s2 * .36)); S.text(ctx, word, W / 2 + 6, yb + 10, s2, '#05040c', font='Bangers', stroke=20, shadow=False); S.text(ctx, word, W / 2, yb, s2, mix_c(hi, .30), font='Bangers', stroke=13, shadow=False); ctx.restore()
def mix_c(a, t): return '#%02x%02x%02x' % tuple(int(255 * v) for v in mix_(a, '#ffffff', t))
