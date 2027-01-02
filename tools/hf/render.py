"""Render a Historically Feral comic video from a script (comic/scripts/NN-*.md)
and a story file (tools/stories/NN.py).

usage: python3 render.py <script.md> <story.py> <out.mp4> [--preview]
"""
import sys, os, re, math, random, subprocess, importlib.util, tempfile
from paths import WORK
import numpy as np
import cairo
import soundfile as sf
from PIL import Image, ImageFilter
import paint, paint2, paint3, paint4, paint5, paint6, paint7, paint8, paint9, paint10, paint11, paint12, paint13, cover, draw as D, rig as R, scene as S, maps as MP, animals as A, paint as PT, voice as V, music as M

W, H, FPS = S.W, S.H, 30
HOOK_T = 3.4   # seconds the opening headline stays up
STOP = set("the a an and or but of to in on at for with from by as is are was were be been it its it's that this these those he she they them his her their you your we our i my so just then than there here into out up down over about all some what when who how not no yes do did does had has have".split())

def parse_script(path):
    rows, meta = [], {}
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'- \*\*(\w[\w ]*):\*\* (.*)', ln.strip())
        if m: meta[m.group(1).lower()] = m.group(2)
        if not ln.startswith('| ') or ln.startswith('| Time') or ln.startswith('|---'): continue
        c = [x.strip() for x in ln.strip().strip('|').split(' | ')]
        if len(c) < 3: continue
        def grab(label):
            mm = re.search(label + r':?\s*\*\*(.+?)\*\*', c[1])
            if not mm: return None
            v = mm.group(1); return v[1:-1] if v.startswith('"') and v.endswith('"') else v
        rows.append(dict(narr=c[2].strip().strip('"').strip(), tag=grab('Tag'), sfx=grab('SFX'), bubble=grab('[Ss]peech bubble') or grab('bubble'), big=grab('Big text') or grab('Text'), question=grab('On screen'), see=c[1]))
    return meta, rows

def load_story(path):
    sp = importlib.util.spec_from_file_location('story', path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m

SPEC = ('metalnose', 'mane', 'fur', 'light', 'hair', 'eye', 'nose', 'hairstyle', 'cheekc', 'snoutc', 'mustc', 'beardc', 'earcolor', 'lashes', 'scar', 'maskc', 'face', 'tailc', 'ears', 'snout', 'pawc', 'beakc', 'browc')
def make_cast(cd):
    out = {}
    for cid, (sp, kw) in cd.items():
        kw = dict(kw); so = {k: kw.pop(k) for k in list(kw) if k in SPEC}; s = D.spec(sp, **so)
        if 'hairstyle' in so and so['hairstyle'] is None: s['hairstyle'] = None
        out[cid] = (s, dict(outfit_=kw.get('outfit', 'tunic'), oc=kw.get('oc'), oc2=kw.get('oc2'), hatk=kw.get('hat'), hc=kw.get('hc'), glasses=kw.get('glasses', False), acc=kw.get('acc', ()), hold=kw.get('hold')))
    return out

def parse_char(tok):
    p = tok.split(':') + [''] * 5
    return dict(id=p[0], expr=p[1] or 'neutral', pose=p[2] or 'down', hold=p[3] or None, face=p[4] or None)

# ------------------------------------------------------------------ backgrounds
STILL = ('sky', 'room', 'plain')
def draw_bg(ctx, row, t, layer='all'):
    parts = row.get('bg', 'sky:day:grass').split(':'); kind = parts[0]
    if kind == 'sky':
        mood = parts[1]; L = parts[2:]; gy = H * .64; m = S.moody(mood)
        a, b, c = S.SKY.get(mood, S.SKY['day']); S.grad(ctx, a, c, 0, gy, b)
        if mood == 'night': S.stars(ctx, t=t)
        if 'moon' in L: S.prop(ctx, 'moon', 800, 420, .9)
        if 'sun' in L: S.prop(ctx, 'sun', 830, 420, 1.0)
        if 'noclouds' not in L: S.clouds(ctx, t, seed=len(row['bg']), tint={'day': '#ffffff', 'sunset': '#fbdcbc', 'night': '#4a4478', 'dusk': '#c88a90', 'storm': '#8a92a2', 'snow': '#f4f8fc', 'red': '#7a3038', 'gold': '#ffffff'}[mood])
        if 'snowmountains' in L: S.mountains(ctx, gy, m('#8a9cb8'), snowcap=True)
        if 'mountains' in L: S.mountains(ctx, gy, m('#b08468' if 'sand' in L else '#7e9a7a'), big=.8)
        if 'volcano' in L or 'volcanosmoke' in L: S.mountains(ctx, gy, m('#7c6470'), volcano=True, smoke=1.0 if 'volcanosmoke' in L else 0, t=t)
        if 'hills' in L: S.hills(ctx, gy + 8, m('#dcb87c' if 'sand' in L else '#e8eef4' if 'snow' in L else '#8fb070'))
        for st in ('euro', 'roman', 'asia', 'modern'):
            if st in L: S.buildings(ctx, gy + 6, st, seed=len(row['bg']), mood=mood)
        for k, tr in (('pines', 'pine'), ('palms', 'palm'), ('trees', 'round'), ('jungle', 'jungle')):
            if k in L: S.trees(ctx, gy + 14, tr, n=7 if k == 'jungle' else 6 if k == 'pines' else 4, mood=mood)
        g = next((g for g in ('grass', 'sand', 'snow', 'sea', 'street', 'mud', 'ice', 'floor', 'stage', 'cloudsea', 'soil') if g in L), 'grass'); S.ground(ctx, g, gy, mood, t)
        if 'jungle' in L:
            for k in range(int(W / 140) + 2):
                x = k * 140 - 20; S.cel(ctx, R.P(('M', x - 110, gy + 70), *R.jag([(x - 110, gy + 70), (x - 96, gy - 40), (x - 50, gy + 14), (x - 12, gy - 90), (x + 26, gy + 14), (x + 86, gy - 50), (x + 110, gy + 70)], 10), ('Z',)), m(('#5f8f4a', '#4c7c48')[k % 2]), lw=6)
    elif kind == 'room':
        S.interior(ctx, '#' + (parts[1] or 'c9a27a'), parts[2] if len(parts) > 2 and parts[2] else 'floor', row.get('mood', 'day'), parts[3].split(',') if len(parts) > 3 and parts[3] else (), t)
    elif kind == 'burst':
        pal = {'gold': ('#ffd75e', '#f6bc3c'), 'red': ('#e0605a', '#c8443f'), 'blue': ('#9ad4ea', '#6fb8d8'), 'night': ('#4a4478', '#38325f'), 'sunset': ('#f7c08a', '#ec9670'), 'green': ('#aeddA4', '#86c480')}[parts[1] if len(parts) > 1 else 'gold']
        S.sunburst(ctx, *pal, rot=t * .10)
    elif kind == 'space': S.grad(ctx, '#0e0c26', '#2f2c5c', 0, H, '#1a1838'); S.stars(ctx, t=t); S.stars(ctx, 9, 90, t)
    elif kind == 'spaceship': S.spaceship(ctx, t)
    elif kind == 'plain': S.grad(ctx, '#' + parts[1], '#' + (parts[2] if len(parts) > 2 else parts[1]))
    elif kind == 'speed':
        c = '#' + (parts[1] if len(parts) > 1 else 'e4886c'); ctx.set_source_rgb(*D.hexc(c)); ctx.paint(); rnd = random.Random(int(t * 10)); 
        for i in range(34):
            a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(420, 640); w = rnd.uniform(.012, .035)
            ctx.move_to(W / 2 + math.cos(a) * r, H * .45 + math.sin(a) * r)
            for q in (-w, w): ctx.line_to(W / 2 + math.cos(a + q) * 2200, H * .45 + math.sin(a + q) * 2200)
            ctx.close_path(); ctx.set_source_rgba(1, 1, 1, .42); ctx.fill()

BOB = ('ship', 'junk', 'lifeboat', 'raft', 'boat')
def draw_props(ctx, cast, row, t, front):
    for pr in row.get('props', ()):
        kind, x, y, s = pr[0], pr[1], pr[2], pr[3] if len(pr) > 3 else 1.0; opt = pr[4] if len(pr) > 4 else None
        if bool(len(pr) > 5 and pr[5]) != front: continue
        if kind in BOB: y += math.sin(t * 1.5 + x) * 10
        if kind in ('car', 'train', 'sled') and row.get('drive'): x += t * row['drive']
        if kind in ('painting', 'paper', 'scroll', 'medal') and y < 900 and not front:   # pictured in a little cloud
            y = max(y, 560); bp = [(x + 230 * s * (1 if i % 2 == 0 else .84) * math.cos(i * math.pi / 14 + t * .1), y - 90 * s + 230 * s * (1 if i % 2 == 0 else .84) * math.sin(i * math.pi / 14 + t * .1)) for i in range(29)]
            S.flat(ctx, R.P(('M', *bp[0]), *R.jag(bp, 4), ('Z',)), '#fff6dc', lw=7)
        S.prop(ctx, kind, x, y, s, t, opt=opt)
    if not front:
        for q in row.get('quads', ()):
            kind, x, y, s, c = q[:5]; o = q[5] if len(q) > 5 else {}
            ctx.save(); ctx.translate(x + t * o.get('drive', 0), y); ctx.scale(-s if o.get('flip') else s, s); rd = o.get('rider')
            if rd:
                ch = parse_char(rd); sp, kw = cast[ch['id']]; g = math.sin(t * o.get('gait', 0) * 2) * 9
                ctx.save(); ctx.rectangle(-900, -1400, 1800, 1400 - 10 + g); ctx.clip(); ctx.translate(-6, -330 + g); ctx.scale(.62, .62); R.character(ctx, sp, t=t, **{**kw, 'expr': ch['expr'], 'pose': ch['pose'], 'hold': ch['hold'] or kw['hold']}, lean=.07); ctx.restore()
            A.quadruped(ctx, kind, c, t, o.get('gait', 0), o.get('tack'))
            if rd:
                g = math.sin(t * o.get('gait', 0) * 2) * 9; pc = '#6a4a38'
                R.limb(ctx, ((-6, -70 + g), (52, 10 + g), (26, 118 + g)), 86, pc, w2=60); R.cel(ctx, R.P(('M', -6, 100 + g), ('L', 56, 100 + g), ('L', 60, 140 + g), ('C', 100, 146 + g, 110, 176 + g, 96, 180 + g), ('L', -8, 180 + g), ('Z',)), '#3a2a2a', lw=7)
            ctx.restore()
        for b in row.get('birds', ()):
            kind, x, y, s = b[:4]; o = b[4] if len(b) > 4 and isinstance(b[4], dict) else dict(flip=bool(len(b) > 4 and b[4]))
            fly = o.get('fly', kind in ('pigeon', 'eagle') and row.get('bg', '').startswith('sky') and y < 1000)
            if fly: x += math.sin(t * .9) * 40; y += math.sin(t * 1.7) * 30
            ctx.save(); ctx.translate(x, y); ctx.scale(-s if o.get('flip') else s, s); A.bird(ctx, kind, t, fly, o.get('ex', 'neutral'), o.get('medal', False)); ctx.restore()

def draw_fx(ctx, row, t):
    for f in row.get('fx', ()):
        if f in ('snow', 'rain'): S.prop(ctx, 'snowfall' if f == 'snow' else 'rain', 0, 0, 1, t + 3)
        elif f == 'stink': S.prop(ctx, 'stink', 560, 760, 1.25, t)
        elif f == 'sparkles': S.prop(ctx, 'sparkles', 540, 800, 2.0, t)
        elif f == 'dark': ctx.set_source_rgba(.08, .05, .22, .34); ctx.paint()
        elif f == 'red': ctx.set_source_rgba(.95, .25, .1, .10 + .05 * math.sin(t * 5)); ctx.paint()
        elif f == 'sepia': ctx.set_source_rgba(.85, .65, .4, .22); ctx.paint()
        elif f == 'flash':
            a = max(0, 1 - (t % 2.4) * 3) * (1 if t < 2.4 else .55); ctx.set_source_rgba(1, 1, .92, a * .85); ctx.paint()

# ------------------------------------------------------------------ staging, like videos 01 to 05: waist up, big in frame
def layout(n, shot):
    if shot == 'c': return [(W * .45, 1330, 1.34, 1)]
    if shot == 'x': return [(W * .55, 1330, 1.34, -1)]
    if shot == 't': return [(W * .22, 1290, .98, 1), (W * .78, 1290, .98, -1)]
    if n <= 1: return [(W * .47, 1240, 1.0, 1)]
    if n == 2: return [(W * .25, 1230, .84, 1), (W * .76, 1230, .84, -1)]
    if n == 3: return [(W * .47, 1330, .90, 1), (W * .15, 1090, .74, 1), (W * .87, 1090, .74, -1)]
    return [(W * .27, 1330, .80, 1), (W * .74, 1330, .80, -1), (W * .10, 1080, .66, 1), (W * .90, 1080, .66, -1)]

LIGHT = {'day': ('#fff2c0', .22, '#3a3a8a', .20), 'sunset': ('#ffb060', .36, '#6a2050', .30), 'night': ('#9ab4ff', .26, '#141040', .46), 'dusk': ('#ffa070', .30, '#2a1a5a', .38), 'storm': ('#c8dcf0', .16, '#1a2440', .36), 'snow': ('#f0f8ff', .24, '#4a6a9a', .24), 'gold': ('#fff0a0', .34, '#a04010', .22), 'red': ('#ffa070', .3, '#4a0a20', .34)}
def mood_of(row, default='day'):
    p = row.get('bg', '').split(':')
    if row.get('mood'): return row['mood']
    return p[1] if p[0] == 'sky' and p[1] in LIGHT else {'gold': 'gold', 'night': 'night', 'sunset': 'sunset'}.get(p[1] if len(p) > 1 else '', 'day') if p[0] == 'burst' else 'day'
def light_chars(ctx, g, mood):
    a, ka, b, kb = LIGHT.get(mood, LIGHT['day'])
    L = cairo.LinearGradient(W, H * .22, W * .1, H * 1.0); L.add_color_stop_rgba(0, *D.hexc(a), ka); L.add_color_stop_rgba(.45, *D.hexc(a), 0); L.add_color_stop_rgba(.55, *D.hexc(b), 0); L.add_color_stop_rgba(1, *D.hexc(b), kb)
    ctx.save(); ctx.push_group(); ctx.set_source(g); ctx.paint(); ctx.set_operator(cairo.OPERATOR_IN); ctx.set_source(L); ctx.paint(); ctx.pop_group_to_source(); ctx.paint(); ctx.restore()

_ov = {}
def overlay(mood):
    """Finishing layer: window light, vignette and printed comic dots in the corners."""
    if mood in _ov: return _ov[mood]
    a, ka, b, kb = LIGHT.get(mood, LIGHT['day'])
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.RadialGradient(W * .5, H * .45, H * .30, W * .5, H * .48, H * .66); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, *D.hexc(b), min(.6, kb * 1.3)); c.set_source(g); c.paint()
    st = 19
    for iy in range(0, H // st + 2):
        for ix in range(0, W // st + 2):
            x, y = ix * st + (st / 2 if iy % 2 else 0), iy * st; d = math.hypot((x - W / 2) / (W * .62), (y - H * .46) / (H * .60)); r = (d - .86) * 17
            if r > .8: c.arc(x, y, min(r, 8.2), 0, 7); c.set_source_rgba(*D.hexc(b), .26); c.fill()
    s.flush(); _ov[mood] = s; return s

_sh = {}
def shafts(mood):
    """Soft light coming in from the top right, painted behind the characters."""
    if mood in _sh: return _sh[mood]
    a, ka, b, kb = LIGHT.get(mood, LIGHT['day']); q = 6
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // q, H // q); c = cairo.Context(s); c.scale(1 / q, 1 / q)
    g = cairo.LinearGradient(W * .95, 0, W * .35, H * .66); g.add_color_stop_rgba(0, *D.hexc(a), min(.75, ka * (1.0 if mood in ('night', 'storm', 'dusk') else 1.8))); g.add_color_stop_rgba(1, *D.hexc(a), 0)
    for x0, w0 in ((560, 150), (800, 90), (960, 230)): c.move_to(x0, -20); c.line_to(x0 + w0, -20); c.line_to(x0 + w0 * 1.9 - 860, H * .78); c.line_to(x0 - 900, H * .78); c.close_path(); c.set_source(g); c.fill()
    s.flush(); im = Image.frombuffer('RGBA', (s.get_width(), s.get_height()), bytes(s.get_data()), 'raw', 'RGBA', 0, 1).filter(ImageFilter.GaussianBlur(2.6)); s = cairo.ImageSurface.create_for_data(bytearray(im.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height); _sh[mood] = s; return s

def motes(ctx, mood, t):
    rnd = random.Random(12); c = {'night': '#ffe890', 'sunset': '#ffd890', 'dusk': '#ffc890', 'gold': '#ffffff', 'red': '#ff9050'}.get(mood, '#ffffff')
    for i in range(16):
        x = (rnd.uniform(0, W) + math.sin(t * .5 + i) * 60 + t * 9) % W; y = (rnd.uniform(0, H) - t * rnd.uniform(14, 40)) % H; r = rnd.uniform(3, 7); a = .35 + .35 * math.sin(t * 1.6 + i * 2)
        ctx.set_source_rgba(*D.hexc(c), max(0, a) * .25); ctx.arc(x, y, r * 2.6, 0, 7); ctx.fill(); ctx.set_source_rgba(*D.hexc(c), max(0, a)); ctx.arc(x, y, r, 0, 7); ctx.fill()

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def draw_chars(ctx, cast, chars, shot, t, tshot, enter, low, painted=None):
    if shot in 'pq' or not chars: return []
    sel = [chars[0]] if shot == 'c' else [chars[min(1, len(chars) - 1)]] if shot == 'x' else chars[:2] if shot == 't' else chars[:4]
    pos = layout(len(sel), shot); heads = [None] * len(sel); order = list(range(len(sel)))
    if len(sel) >= 3: order = order[2:] + order[:2] if len(sel) == 4 else [1, 2, 0]
    for i in order:
        c = sel[i]; x, y, s, f = pos[i]; sp, kw = cast[c['id']]
        if painted and shot in 'cx': y += 40
        if c['face']: f = -1 if c['face'] == 'L' else 1
        y += low
        if enter:
            e = ease((tshot - i * .07) / .38); y += (1 - e) * 420; x += (1 - e) * (-160 if x < W / 2 else 160)
        if painted:
            seed = sum(map(ord, c['id'])) % 13 + i; ctx.save(); ctx.translate(x, y); ctx.scale(f * s, s); PT.character(ctx, sp, kw, c['expr'], c['pose'], c['hold'], t, painted, f, seed, t > 1 and (t + seed * .77) % 3.3 < .12); ctx.restore(); heads[i] = (x + 90 * s * f, y - 470 * s, s, f, c['id']); continue
        kw = dict(kw); kw['hold'] = c['hold'] or (kw['hold'] if c['pose'] == 'hold' else None)
        seed = sum(map(ord, c['id'])) % 13 + i; bl = (t + seed * .77) % 3.3; blink = 1.0 if bl < .11 else 0
        look = (math.sin(t * .7 + seed) * .5, math.sin(t * .5 + seed) * .25)
        ctx.save(); ctx.translate(x, y); ctx.scale(f * s, s); R.character(ctx, sp, t=t, blink=blink, look=look, seed=seed, expr=c['expr'], pose=c['pose'], **kw); ctx.restore()
        heads[i] = (x + 90 * s * f, y - 470 * s, s, f, c['id'])
    return heads

# ------------------------------------------------------------------ captions
def join_letters(words):
    out = []   # F D A -> FDA
    i = 0
    while i < len(words):
        j = i
        while j < len(words) and re.fullmatch(r"[A-Z][.,!?]?", words[j][0]) and words[j][3] == words[i][3]:
            j += 1
            if words[j - 1][0][-1] in '.,!?': break
        if j - i >= 3: out.append((''.join(w[0] for w in words[i:j]), words[i][1], words[j - 1][2], words[i][3])); i = j
        else: out.append(words[i]); i += 1
    return out
def chunk_words(words):
    words = join_letters(words)
    ch, cur = [], []
    for i, w in enumerate(words):
        cur.append(w); end = re.search(r'[.,!?;:]["\']?$', w[0]); L = sum(len(x[0]) for x in cur); nxt = len(words[i + 1][0]) if i + 1 < len(words) else 0
        if end or len(cur) >= 4 or L + nxt > 19 or (i + 1 < len(words) and words[i + 1][3] != w[3]): ch.append(cur); cur = []
    if cur: ch.append(cur)
    out = []
    for c in ch:
        sc = []
        for i, w in enumerate(c):
            x = re.sub(r"[^\w'-]", '', w[0]); v = len(x) - (10 if x.lower() in STOP else 0) + (6 if re.search(r'\d', x) else 0) + (3 if x[:1].isupper() and i else 0); sc.append((v, i))
        out.append(([w[0] for w in c], max(sc)[1] if max(sc)[0] >= 3 else -1, c[0][1], c[-1][2]))
    return [(a, k, s, min(out[i + 1][2] if i + 1 < len(out) else e + .6, e + .7)) for i, (a, k, s, e) in enumerate(out)]

def closing(meta, qrow, mood):
    """What the voice says after the story. A script with '- **Ending:** story' says nothing more: the video stops when the story does."""
    if meta.get('ending') == 'story': return ''
    ask = (qrow or '').strip(); return (ask[:1].upper() + ask[1:] + ' ' if ask else '') + ('Follow for more true history.' if mood == 'serious' else 'Like and follow for more true, weird history.')
def pop(t, d=.26):
    if t < 0: return 0
    if t > d: return 1
    x = t / d; return (1 - (1 - x) ** 3) * (1 + .22 * math.sin(x * math.pi))

def timeline(story, rows, spans, total, beat=3.4):
    out = []
    for ri, (row, (a, b)) in enumerate(zip(story.ROWS, spans)):
        a = 0 if ri == 0 else a - .1; b2 = spans[ri + 1][0] - .1 if ri + 1 < len(spans) else total; d = b2 - a
        ch = [parse_char(x) for x in row.get('chars', ())]; n = max(1, round(d / beat)); pat = row.get('shots')
        if not pat: pat = 'p' * n if not ch else ('wcwc' * 5)[:n] if len(ch) == 1 else ('wcxwt' * 4)[:n] if len(ch) == 2 else ('wcwx' * 5)[:n]
        while len(pat) > 1 and d / len(pat) < (1.7 if beat > 3 else 1.5 if beat > 2 else 1.25): pat = pat[:-1]
        if row.get('bg', '').startswith('map'): pat = pat if ch else 'p'
        for k, sh in enumerate(pat): out.append(dict(row=ri, kind=sh, t0=a + d * k / len(pat), t1=a + d * (k + 1) / len(pat), chars=ch, idx=k, first=k == 0))
    rnd = random.Random(7)
    for s in out: s['cam'] = rnd.choice(['in', 'in', 'out', 'l', 'r'] if s['kind'] in 'wpt' else ['in', 'in', 'out'])
    return out

def camera(ctx, mode, u, k=1.0, focus=None):
    z = {'in': 1.02 + .07 * u * k, 'out': 1.09 - .06 * u * k}.get(mode, 1.07); dx = {'l': 34 - 68 * u, 'r': -34 + 68 * u}.get(mode, 0) * k
    ctx.translate(W / 2 + dx, H * .48); ctx.scale(z, z); ctx.translate(-W / 2, -H * .48)

def render(script_md, story_py, out_mp4, preview=False, workdir=None):
    if workdir is None:
        WORK.mkdir(parents=True, exist_ok=True)
        workdir = tempfile.mkdtemp(prefix='render-', dir=WORK)
    meta, rows = parse_script(script_md); story = load_story(story_py); num = re.match(r'\d*', os.path.basename(story_py)).group()
    if num.isdigit() and int(num) >= 277: import props_long, props_hen, props_tale
    CR = None
    if getattr(story, 'CREEPY', False): import creepy as CR
    assert len(story.ROWS) == len(rows), (len(story.ROWS), len(rows))
    P_ = getattr(story, 'STYLE', '') == 'painted'; cast = story.CAST if P_ else make_cast(story.CAST); os.makedirs(workdir, exist_ok=True); mood = getattr(story, 'MOOD', 'playful')
    hook = meta.get('hook'); qrow = rows[-1].get('question'); outro = None
    if hook:   # hook cut: headline from frame 0, spoken question and follow line, no dead air, at least 61 seconds
        base = [r['narr'] for r in rows]; end = closing(meta, qrow, mood); fol = 'Follow for more true history.' if mood == 'serious' else 'Like and follow for more true, weird history.'
        full = base[:-1] + [(base[-1] + ' ' + end).strip()]
        nar = lambda sp: V.narrate(full, os.path.join(workdir, 'tts'), serious=mood == 'serious', speed=sp, tight=.55)
        audio, spans, words = nar(1.0); sp = round(max(.94, min(1.08, len(audio) / V.SR / 60.9)), 2)
        if meta.get('pace'): sp = float(meta['pace'])   # '- **Pace:** 0.97': keep her this calm, however long it runs
        if abs(sp - 1) >= .02: audio, spans, words = nar(sp)
        last = [i for i, w in enumerate(words) if w[3] == len(rows) - 1]; nb = len(base[-1].split()); outro = (words[last[nb]][1], words[last[-len(fol.split())]][1]) if end else None
        hold = max(.8, 61.2 - len(audio) / V.SR)
        if meta.get('pace'): hold = max(.35, 61.2 - len(audio) / V.SR)
        if meta.get('cut') == 'short': audio, spans, words = nar(1.05); hold = .12   # '- **Cut:** short': no 61 second minimum, and it ends right where it can start over
    else:
        audio, spans, words = V.narrate([r['narr'] for r in rows], os.path.join(workdir, 'tts'), serious=mood == 'serious')
        hold = max(2.8, 62.5 - len(audio) / V.SR)
    if os.environ.get('HF_STRICT_SHORTS') == '1' and meta.get('cut') != 'short':
        if len(audio) / V.SR <= 60: raise ValueError('Narration is under 60 seconds; add verified story content, not silence')
        hold = min(hold, .8)
    audio = np.concatenate([audio, np.zeros(int(hold * V.SR), np.float32)]); total = len(audio) / V.SR
    quick = meta.get('ending') == 'story'; shots = timeline(story, rows, spans, total, 2.0 if quick else 2.5 if hook else 3.4); caps = chunk_words(words); nframes = int(total * FPS)
    _y = re.search(r'\d+', (cover.load(num) or {}).get('year', '')) if P_ else None; MP.YEAR = -1 if P_ and _y and 'BC' in cover.load(num)['year'] else int(_y.group()) if _y else 0
    gmaps = {ri: MP.GeoMap(v) for ri, v in getattr(story, 'MAPS', None).items()} if getattr(story, 'MAPS', None) and rows else {ri: MP.GeoMap(v) for ri, v in MP.MAPS.get(num, {}).items() if rows and story.ROWS[ri].get('bg', '').startswith('map')}
    wav = os.path.join(workdir, 'mix.wav'); proc = None
    if not preview:
        cues = [(s['t0'], 'whoosh' if s['first'] else 'tick') for s in shots[1:]] + [(max(.05, spans[i][0] + .12), 'pop') for i, r in enumerate(rows) if r['tag'] or r['sfx'] or r['big'] or r['bubble']]
        for ri, vol in getattr(story, 'JINGLE', ()):   # "Jingle Bells" (1857, public domain) on a harmonica, under the voice
            tune = M.harmonica_jingle(V.SR); a0 = int((spans[ri][0] + .1) * V.SR); m_ = tune[:max(0, len(audio) - a0)]; audio[a0:a0 + len(m_)] += m_ * vol
        if CR:   # creepy mode: no pops, creaks and heartbeats under the normal channel song (owner, Dec 28)
            import tracks, songs; fx_ = np.zeros(len(audio), np.float32); CR.lay(fx_, V.SR, [(spans[ri][0] + dt, k_) for ri, L_ in getattr(story, 'SND', {}).items() for dt, k_ in L_]); np.savez_compressed(os.path.join(workdir, 'parts.npz'), voice=audio, fx=fx_, mood=mood); sf.write(wav, tracks.under(audio, V.SR, 'feralsong', fx_ if getattr(story, 'SND', None) else None, level=getattr(story, 'MUSIC', .23), bass=.05 if hasattr(story, 'MUSIC') else .15), tracks.SR)
        else: M.mixdown(audio, mood, total, cues, spans, wav, seed=int(num) if num.isdigit() else 0)
        proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out_mp4 + '.part.mp4'], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cache = [None, None]; out = []; si = 0
    cv = cover.load(num) if P_ and not preview or P_ and preview else None; tc = min(cover.T_COVER, shots[0]['t1'] if False else 99) if cv else 0
    if os.environ.get('HF_HEAD') and cv: nframes = int(math.ceil(tc * FPS))   # only redraw the opening
    want = {int((s['t0'] + min(1.3, (s['t1'] - s['t0']) * .6)) * FPS) for s in shots}
    for fi in range(nframes):
        t = fi / FPS
        while si + 1 < len(shots) and t >= shots[si + 1]['t0']: si += 1
        if preview and fi not in want: continue
        sh = shots[si]; ri = sh['row']; row = story.ROWS[ri]; rd = rows[ri]; ts = t - sh['t0']; u = min(1, ts / max(.1, sh['t1'] - sh['t0'])); k = sh['kind']; rs = 0 if ri == 0 else spans[ri][0] - .1; tr = t - rs
        ctx = cairo.Context(surf); ctx.identity_matrix(); bg = row.get('bg', ''); close = k in 'cxt'
        if cv and t < tc:
            cover.draw(ctx, cv, story, t); ctx.set_source_rgba(1, 1, 1, max(0, (t - tc + .12) / .12) * .3); ctx.paint(); surf.flush()
            if preview: p_ = os.path.join(workdir, f'pv_{fi:05d}.png'); surf.write_to_png(p_); out.append(p_)
            else: proc.stdin.write(bytes(surf.get_data()))
            continue
        low = row.get('lower', 130 if rd['bubble'] else 170 if rd['big'] and rd['question'] else 90 if rd['big'] else 0) if not close else (60 if rd['bubble'] or rd['big'] else 0)
        pt = P_ and ri not in gmaps
        if ri in gmaps: gmaps[ri].paint(ctx, tr, S.text, S.text_width)
        elif pt:
            name = bg; ctx.save(); camera(ctx, sh['cam'], u, .45); z = 1.36 if close else 1.10; ctx.translate(W / 2, H * .46); ctx.scale(z, z); ctx.translate(-W / 2, -H * .46); ctx.set_source_surface(PT.background(name, 9 if close else 2.5 if sh['chars'] else 0), 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
        else:
            ctx.save(); camera(ctx, sh['cam'], u, .45)
            if k == 'q': fx, fy = row.get('focus', (W / 2, H * .55)); ctx.translate(W / 2, H * .5); ctx.scale(1.5, 1.5); ctx.translate(-fx, -fy)
            live = bg.startswith(('burst', 'speed')) or 'cloudsea' in bg or 'fireplace' in bg or 'clock' in bg or 'volcanosmoke' in bg or 'sea' in bg.split(':')
            if close: ctx.translate(W / 2, H * .42); ctx.scale(1.28, 1.28); ctx.translate(-W / 2, -H * .42)
            soft = 0 if not sh['chars'] or k in 'pq' or bg.startswith(('burst', 'speed')) else 2 if close else 1
            if live and not soft: draw_bg(ctx, row, tr)
            elif live:
                q = .22 if soft == 2 else .5; b = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * 1.2 * q), int(H * 1.2 * q)); c = cairo.Context(b); c.scale(q, q); c.translate(W * .1, H * .1); draw_bg(c, row, tr); b.flush()
                ctx.translate(-W * .1, -H * .1); ctx.scale(1 / q, 1 / q); ctx.set_source_surface(b, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint()
            else:
                if cache[0] != ri: cache = [ri, {}]
                if soft not in cache[1]:
                    b = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * 1.2), int(H * 1.2)); c = cairo.Context(b); c.translate(W * .1, H * .1); draw_bg(c, row, 1.0); b.flush()
                    if soft:
                        im = Image.frombuffer('RGBA', (b.get_width(), b.get_height()), bytes(b.get_data()), 'raw', 'RGBA', 0, 1).filter(ImageFilter.GaussianBlur(9 if soft == 2 else 3)); raw = bytearray(im.tobytes()); b = cairo.ImageSurface.create_for_data(raw, cairo.FORMAT_ARGB32, im.width, im.height)
                    cache[1][soft] = b
                ctx.set_source_surface(cache[1][soft], -W * .1, -H * .1); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint()
            ctx.restore()
        if ri not in gmaps and not pt and not bg.startswith(('burst', 'speed')): ctx.save(); ctx.scale(6, 6); ctx.set_source_surface(shafts(mood_of(row)), math.sin(t * .4) * 3, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
        ctx.save(); camera(ctx, sh['cam'], u, 1.0)
        if k == 'q': fx, fy = row.get('focus', (W / 2, H * .55)); ctx.translate(W / 2, H * .5); ctx.scale(1.5, 1.5); ctx.translate(-fx, -fy)
        if not close and not pt: draw_props(ctx, cast, row, tr, False)
        if pt: [PT.particles(ctx, f_, tr) for f_ in row.get('back', ())]; [PT.particles(ctx, f_, tr) for f_ in row.get('fx', ()) if f_ in paint12.BEHIND]
        talk = sh['chars']
        if pt and rd['bubble'] and talk and .4 < tr < 2.6 and int(t * 7) % 2: talk = [dict(talk[0], expr=talk[0]['expr'] + '+' + ('smug' if PT.EXPR.get(talk[0]['expr'], 'open') in ('open', 'laugh', 'shock', 'sick') else 'happy'))] + talk[1:]
        if pt and sh['chars'] and k not in 'pq': heads = draw_chars(ctx, cast, talk, k, t, ts, sh['first'] and ri > 0, low, PT.BGS[bg][1])
        elif sh['chars'] and k not in 'pq':
            ctx.push_group(); heads = draw_chars(ctx, cast, sh['chars'], k, t, ts, sh['first'] and ri > 0, low); g = ctx.pop_group()
            ctx.save(); ctx.translate(-22, 14); ctx.set_source_rgba(.08, .03, .16, .30); ctx.mask(g); ctx.restore()
            ctx.set_source(g); ctx.paint(); light_chars(ctx, g, mood_of(row, mood))
        else: heads = []
        if not close and not pt: draw_props(ctx, cast, row, tr, True)
        if pt: [PT.particles(ctx, f_, tr) for f_ in row.get('fx', ()) if f_ not in paint12.BEHIND]
        else: draw_fx(ctx, row, tr + (1.2 if hook and ri == 0 and 'flash' in row.get('fx', ()) else 0)); ctx.restore()
        if pt: PT.vignette(ctx)
        elif ri not in gmaps:
            md = mood_of(row)
            if bg.startswith(('sky', 'burst')): motes(ctx, md, t)
            ctx.set_source_surface(overlay(md), 0, 0); ctx.paint()
        if CR: CR.grade(ctx, t, W, H, .55 if ri in gmaps else 1.)
        flip = 1 if ri % 2 else -1; ty = 250
        hk = hook and t < HOOK_T and not cv
        if hk: S.bigtext(ctx, hook, 330, size=getattr(story, 'HOOK_SIZE', 176), scale=1 + .05 * math.exp(-t * 7) if t < HOOK_T - .15 else max(0, (HOOK_T - t) / .15))
        if rd['tag'] and not hk: S.tag(ctx, rd['tag'], W / 2, ty, scale=pop(tr - .15), rot=-.04 * flip, fill='#efe6d8' if mood == 'serious' else ('#ffcd3a', '#8fe0a0', '#ffcd3a', '#ff8f78')[ri % 4])
        if rd['sfx'] and tr < 2.8 and not hk:
            wob = math.sin(t * 24) * .012; S.sfx(ctx, rd['sfx'], W * (.5 + .12 * flip), 470 if rd['tag'] else 330, 200, rot=-.07 * flip + wob, scale=pop(tr - .05), color=S.SFXC[ri % 6])
        if rd['big'] and not (outro and t > outro[0]): S.bigtext(ctx, rd['big'], 470 if rd['tag'] else 330, scale=pop(tr - .2))
        if rd['bubble'] and heads and tr > .4:
            who = row.get('bubble_char') or (sh['chars'][0]['id'] if P_ and sh['chars'] else None); h = next((h for h in heads if h[4] == who), heads[0] if not who else None)
            if h: S.bubble(ctx, rd['bubble'], W * .5 + (h[0] - W / 2) * .35, 520 if rd['tag'] or rd['sfx'] else 380, h[0], h[1] + 40, scale=pop(tr - .4))
        if row.get('say') and tr > .5 and k in 'pqw':
            wd, bx, by, tx, ty_ = row['say']; q = 1 if k != 'q' else 0
            if q: S.bubble(ctx, wd if int(t * 3) % 2 else wd[::-1], bx, by, tx, ty_, size=96, scale=pop(tr - .5) * (1 + .04 * math.sin(t * 14)))
        if outro and t > outro[0]:
            if rd['question']: S.tag(ctx, rd['question'], W / 2, 330, scale=pop(t - outro[0]), rot=.02, fill='#ffffff')
            if t > outro[1]: S.tag(ctx, 'Follow for more', W / 2, 570, scale=pop(t - outro[1]), rot=-.03, fill='#efe6d8') if mood == 'serious' else S.like_follow(ctx, W / 2, 560, t - outro[1])
        elif ri == len(rows) - 1 and rd['question'] and not outro and not quick:
            qt = t - (spans[-1][1] - .3)
            if qt > 0 and not rd['big']: S.tag(ctx, rd['question'], W / 2, 330, scale=pop(qt), rot=.02, fill='#ffffff')
            elif qt > 0: S.tag(ctx, rd['question'], W / 2, 560 if len(rd['big']) < 13 else 740, scale=pop(qt), rot=.02, fill='#ffffff')
        for (txt, key, a, b) in caps:
            if a <= t < b: S.caption(ctx, txt, key, pop=.9 + .1 * min(1, (t - a) / .09)); break
        surf.flush()
        if preview: fn = os.path.join(workdir, f'pv_{fi:05d}.png'); surf.write_to_png(fn); out.append((t, fn, ri, k))
        else: proc.stdin.write(surf.get_data())
    if proc:
        proc.stdin.close()
        if proc.wait() == 0: os.replace(out_mp4 + '.part.mp4', out_mp4)
        else: raise SystemExit('ffmpeg failed')
    return total, out

if __name__ == '__main__':
    a = sys.argv[1:]; pv = '--preview' in a; a = [x for x in a if x != '--preview']
    wd = os.environ.get('HF_WORK')
    if wd is None:
        WORK.mkdir(parents=True, exist_ok=True); wd = tempfile.mkdtemp(prefix='render-', dir=WORK)
    print('work directory:', wd)
    tot, pvs = render(a[0], a[1], a[2], preview=pv, workdir=wd); print('seconds', round(tot, 1), 'stills', len(pvs))
