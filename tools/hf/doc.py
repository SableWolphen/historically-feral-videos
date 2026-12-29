"""One-story history videos for YouTube, 1920x1080: two hosts in their study, maps, evidence boards and full scenes.
usage: HF_WIDE=1 python3 doc.py ep01 out.mp4 [--preview] [--part A B]     (episodes live in ../long/NAME.py)"""
import os, sys, math, subprocess, numpy as np, cairo, soundfile as sf
import long as LG
from long import *
import rig as R, draw as D, hosts
from paths import WORK as WORK_ROOT, directory
WORK = directory('HF_DOC_WORK', WORK_ROOT / 'doc'); os.makedirs(WORK + '/tts', exist_ok=True)
INK = '#1c1518'; TOP, BOT = 230, 1580
VOICES = dict(her=('af_heart', .97), him=('am_puck', 1.0))   # the original voices, picked by the owner Dec 27 2026
CAST = RR.make_cast({
    'him': ('husky', dict(fur='#4f94e4', light='#fbf3fa', hair='#74b8fa', eye='#2f9dff', hairstyle='fluffy', outfit='hoodie', oc='#3b3164')),
    'her': ('husky', dict(fur='#4a3a50', light='#f3d3dc', hair='#3a2940', eye='#a24ff0', hairstyle='wavy', lashes=True, outfit='cardi', oc='#8f6fd6')),
    'mac': ('fox', dict(outfit='military', oc='#b03a3a', oc2='#e0b040', hat='bicorne', hc='#1c1c2a')),
    'boy': ('fox', dict(outfit='coat', oc='#5a6a4a')),
    'sir': ('fox', dict(outfit='coat', oc='#2c2c48', hat='tophat', hc='#1c1c2a')),
    'caz': ('fox', dict(outfit='military', oc='#2f5a44', oc2='#e0b040', hat='bicorne', hc='#1c1c2a')),
    'maria': ('fox', dict(outfit='dress', oc='#e8e2f0', hat='bonnet', hc='#f4efe4', lashes=True)),
    'rob': ('fox', dict(fur='#b5502a', outfit='tunic', oc='#7a3030', hat='cap', hc='#2f4a6b', acc=('beard',))),
    'rab': ('rabbit', dict(outfit='dress', oc='#6b5a8a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'ott': ('otter', dict(outfit='coat', oc='#5a4a3a', hat='cap', hc='#3a3a44')),
    'mou': ('mouse', dict(outfit='coat', oc='#4a6a5a')), 'ham': ('hamster', dict(outfit='dress', oc='#a85a4a')),
})
CAST['her'][0].update(mz=.70, blush=1, _paw='#4a3a50'); CAST['him'][0].update(blush=1)
ease = lambda x: (lambda q: 1 - (1 - q) ** 3)(max(0, min(1, x)))
def rr(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def box(c, x, y, w, h, r, fill, lw=9, shadow=16):
    if shadow: rr(c, x + shadow, y + shadow, w, h, r); c.set_source_rgba(.07, .03, .12, .38); c.fill()
    rr(c, x, y, w, h, r); c.set_source_rgb(*D.hexc(fill)); c.fill_preserve(); c.set_source_rgb(*D.hexc(INK)); c.set_line_width(lw); c.stroke()
def txt(c, s, x, y, size, fill=INK, font='Bangers', stroke=0, align='center', rot=0): S.text(c, s, x, y, size, fill, font=font, stroke=stroke, align=align, rot=rot, shadow=False)
def who(c, cid, x, y, s, f, t, ex='neutral', pose='down', hold=None, talk=0, seed=None):
    sp, kw = CAST[cid]; seed = sum(map(ord, cid)) % 13 if seed is None else seed; kw = dict(kw); kw['hold'] = hold or (kw['hold'] if pose == 'hold' else None); bl = (t + seed * .77) % 3.7
    c.save(); c.translate(x, y); c.scale(f * s, s); R.character(c, sp, t=t, blink=1. if bl < .11 else 0, look=(math.sin(t * .6 + seed) * .4, math.sin(t * .45 + seed) * .2), seed=seed, expr=ex, pose=pose, talk=talk, **kw); c.restore()
_cache = {}
def still(key, fn, blur=0, q=1.):
    """Paint something that does not move once, then reuse it."""
    if key not in _cache:
        if len(_cache) > 8: _cache.pop(next(iter(_cache)))
        pad = 200; b = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((W + 2 * pad) * q), int((1350 + 2 * pad) * q)); c = cairo.Context(b); c.scale(q, q); c.translate(pad, pad - TOP); fn(c); b.flush()
        if blur: im = Image.frombuffer('RGBA', (b.get_width(), b.get_height()), bytes(b.get_data()), 'raw', 'RGBA', 0, 1).filter(ImageFilter.GaussianBlur(blur * q)); b = cairo.ImageSurface.create_for_data(bytearray(im.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height)
        _cache[key] = b
    return _cache[key]
def put(c, b, q=1.): c.save(); c.translate(-200, TOP - 200); c.scale(1 / q, 1 / q); c.set_source_surface(b, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
def zoom(c, u, a=1.0, b=1.05, fx=.5, fy=.5):
    z = a + (b - a) * u; X, Y = W * fx, TOP + 1350 * fy; c.translate(X, Y); c.scale(z, z); c.translate(-X, -Y)
def glow(c, md='day'): c.set_source_surface(RR.overlay(md), 0, 0); c.paint()
# ------------------------------------------------------------------ the study
def study_bg(c):
    row = dict(bg='room:5a3f78:floor:shelf'); LG.draw_bg(c, row, 1.); g = cairo.LinearGradient(0, TOP, 0, BOT); g.add_color_stop_rgba(0, .24, .08, .46, .56); g.add_color_stop_rgba(1, .2, .07, .4, .40); c.set_source(g); c.paint()
    for x in (W * .5, W * .03, W * .97): g = cairo.RadialGradient(x, 760, 30, x, 760, 760); g.add_color_stop_rgba(0, 1, .74, .46, .55); g.add_color_stop_rgba(1, 1, .7, .4, 0); c.set_source(g); c.paint()
def desk(c):
    y = 1452; S.cel(c, R.P(('M', -300, y), ('L', W + 300, y), ('L', W + 300, BOT + 260), ('L', -300, BOT + 260), ('Z',)), '#8a5636', light=(0, -26), lw=10)
    for x0, x1, yy in ((60, 640, 1510), (900, 1500, 1550), (1700, 2300, 1506)): D.line(c, [(x0, yy), ((x0 + x1) / 2, yy + 7), (x1, yy)], lw=5, c='#6d4129') if hasattr(D, 'line') else None
def lamp(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); g = cairo.RadialGradient(0, -330, 20, 0, -330, 520); g.add_color_stop_rgba(0, 1, .86, .55, .55); g.add_color_stop_rgba(1, 1, .7, .4, 0); c.set_source(g); c.arc(0, -330, 520, 0, 7); c.fill()
    S.cel(c, R.P(('M', -34, 0), ('C', -90, -60, -60, -150, -18, -200), ('L', 18, -200), ('C', 60, -150, 90, -60, 34, 0), ('Z',)), '#6a4a9a', light=(12, -8), lw=9)
    S.cel(c, R.P(('M', -150, -210), ('L', -92, -430), ('L', 92, -430), ('L', 150, -210), ('Z',)), '#ffe1a0', light=(16, -6), lw=9); c.restore()
def mug(c, x, y, col='#c88af0'):
    c.save(); c.translate(x, y); c.arc(76, -84, 40, -1.4, 1.5); c.set_source_rgb(*D.hexc(INK)); c.set_line_width(34); c.stroke(); c.arc(76, -84, 40, -1.4, 1.5); c.set_source_rgb(*D.hexc(col)); c.set_line_width(18); c.stroke()
    S.cel(c, R.P(('M', -76, -168), ('L', 76, -168), ('L', 68, 0), ('Q', 0, 18, -68, 0), ('Z',)), col, light=(14, -6), lw=9); hosts.paw(c, 0, -78, .62, '#fdeaff'); c.restore()
def study(c, t, u, amp, cam='two', board=None, ex=None, pose=None, tb=0):
    ex = ex or {}; pose = pose or {}; c.save(); z = dict(two=(1.0, 1.035, .5, .5), her=(1.0, 1.03, .5, .5), him=(1.0, 1.03, .5, .5))[cam]; zoom(c, u, *z)
    b = still('study', study_bg, 5, .5); put(c, b, .5)
    P = dict(two=dict(her=(.25, 1190, 1.06, 1), him=(.75, 1190, 1.06, -1)), her=dict(her=(.235 if board else .47, 1320, 1.24, 1)), him=dict(him=(.235 if board else .53, 1320, 1.24, 1 if board else -1)))[cam]
    c.push_group()
    for k, (x, y, s, f) in P.items(): who(c, k, W * x, y, s, f, t, ex.get(k, 'neutral'), pose.get(k, 'down'), talk=amp.get(k, 0))
    g = c.pop_group(); c.save(); c.translate(-18, 12); c.set_source_rgba(.06, .02, .14, .34); c.mask(g); c.restore(); c.set_source(g); c.paint(); RR.light_chars(c, g, 'day')
    if board:
        e = max(.01, pop(tb, .3)); c.save(); c.translate(1560, 820); c.scale(e, e); c.rotate(.012); c.translate(-1560, -820); board(c, tb); c.restore()
    if cam == 'two': desk(c); lamp(c, W * .5, 1480, .9); mug(c, W * .385, 1520); mug(c, W * .60, 1520, '#7fb6f4')
    c.restore(); glow(c)
def paper(c, x=1010, y=350, w=1180, h=940, fill='#f7ecd2'):
    box(c, x, y, w, h, 18, fill, 10, 24)
    for tx, a in ((x + 40, -.6), (x + w - 40, .6)): c.save(); c.translate(tx, y + 8); c.rotate(a); c.rectangle(-80, -26, 160, 52); c.set_source_rgba(1, .85, .45, .85); c.fill(); c.restore()
def portrait(c, cid, x, y, w, h, t, ex='smug', bg='#c9b08a', s=.62, f=1):
    box(c, x - 22, y - 22, w + 44, h + 44, 10, '#d9a441', 9, 16); c.save(); c.rectangle(x, y, w, h); c.clip(); c.set_source_rgb(*D.hexc(bg)); c.paint(); who(c, cid, x + w / 2 - 40 * f, y + h * .98 - 40, s, f, t, ex); c.restore(); c.rectangle(x, y, w, h); c.set_source_rgb(*D.hexc(INK)); c.set_line_width(8); c.stroke()
def stamp(c, s, x, y, size, t, col='#c8232c', rot=-.16):
    if t <= 0: return
    z = 1 + 1.6 * max(0, 1 - t / .14); w = S.text_width(c, s, size, 'Bangers'); c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); rr(c, -w / 2 - 40, -size * .95, w + 80, size * 1.3, 16); c.set_source_rgba(1, .97, .9, .75); c.fill_preserve(); c.set_source_rgb(*D.hexc(col)); c.set_line_width(14); c.stroke(); txt(c, s, 0, 0, size, col); c.restore()
def note(c, x, y, s, t=0):
    """A made-up Bank of Poyais dollar, drawn our way."""
    c.save(); c.translate(x, y); c.scale(s, s); box(c, -420, -210, 840, 420, 12, '#efe6c4', 9, 18); rr(c, -392, -182, 784, 364, 8); c.set_source_rgb(*D.hexc('#4f7a5a')); c.set_line_width(7); c.stroke()
    txt(c, 'BANK OF POYAIS', 0, -88, 92, '#2f5a44'); txt(c, 'ONE HARD DOLLAR', 0, 128, 62, '#2f5a44')
    for sx in (-300, 300): c.arc(sx, 20, 62, 0, 7); c.set_source_rgb(*D.hexc('#dfe8c8')); c.fill_preserve(); c.set_source_rgb(*D.hexc('#2f5a44')); c.set_line_width(6); c.stroke(); txt(c, '1', sx, 54, 100, '#2f5a44')
    c.set_source_rgb(*D.hexc('#2f5a44')); c.move_to(-64, 52); [c.line_to(px, py) for px, py in ((-74, -34), (-34, 4), (0, -52), (34, 4), (74, -34), (64, 52))]; c.close_path(); c.fill(); c.restore()
# ------------------------------------------------------------------ labels
def label(c, s, t, sub=None):
    if t <= 0: return
    e = ease(t / .4); sz = 74; w = S.text_width(c, s, sz, 'Bangers'); w2 = S.text_width(c, sub, 46, 'Comic Relief') if sub else 0; w = max(w, w2) + 90; h = 178 if sub else 118; x = 90 - (1 - e) * (w + 200); y = BOT - 90 - h
    box(c, x, y, w, h, 14, '#241a38', 7, 12); c.rectangle(x + 8, y + 14, 14, h - 28); c.set_source_rgb(*D.hexc('#ffcd3a')); c.fill(); txt(c, s, x + 50, y + 88, sz, '#ffcd3a', align='left')
    if sub: txt(c, sub, x + 50, y + 146, 46, '#ffffff', font='Comic Relief', align='left')
def flag(c, s, x, y, t, tx, ty, fill='#ffcd3a', size=78):
    if t <= 0: return
    e = max(.01, pop(t, .24)); w = S.text_width(c, s, size, 'Bangers') + 60; c.save(); c.move_to(x, y + 40); c.line_to(tx, ty); c.set_source_rgb(*D.hexc(INK)); c.set_line_width(12); c.stroke(); c.translate(x, y); c.scale(e, e); box(c, -w / 2, -size * .75, w, size * 1.4, 14, fill, 8, 12); txt(c, s, 0, size * .36, size); c.restore()
def part_card(c, n, title, t):
    g = cairo.LinearGradient(0, TOP, 0, BOT); g.add_color_stop_rgb(0, .16, .10, .27); g.add_color_stop_rgb(1, .09, .05, .16); c.set_source(g); c.paint(); e = ease(t / .5)
    txt(c, n, W / 2, 740, 100, '#ffcd3a'); c.rectangle(W / 2 - 430 * e, 790, 860 * e, 10); c.set_source_rgb(*D.hexc('#ffcd3a')); c.fill(); S.bigtext(c, title, 1040, size=250, scale=pop(t - .12, .28), rot=0, c1='#ffffff', c2='#ffffff'); glow(c, 'night')
def scene(c, t, u, row, ts, soft=0, a=1.0, b=1.06, ch=()):
    c.save(); zoom(c, u, a, b); live = any(k in row['bg'] for k in ('sea', 'burst', 'fireplace'))
    if live and not soft: LG.draw_bg(c, row, ts)
    else: put(c, still(row['bg'] + str(soft), lambda q: LG.draw_bg(q, row, 1.), soft * 3, .75 if soft else 1.), .75 if soft else 1.)
    def props(fr): c.save(); c.translate(DX, 0); RR.draw_props(c, CAST, row, ts, fr); c.restore()
    props(False)
    if ch:
        c.push_group()
        for q in ch: cid, x, y, s, f, ex, pose, *h = q; who(c, cid, W * x, y, s, f, t, ex, pose, h[0] if h else None)
        g = c.pop_group(); c.save(); c.translate(-20, 13); c.set_source_rgba(.08, .03, .16, .30); c.mask(g); c.restore(); c.set_source(g); c.paint(); RR.light_chars(c, g, RR.mood_of(row, 'day'))
    props(True)
    for f in row.get('fx', ()): RR.draw_fx(c, dict(row, fx=[f]), ts)
    c.restore(); glow(c, RR.mood_of(row))
class Map:
    def __init__(self, lon, lat, deg, labs, route=None, year=0): MP.YEAR = year; self.m = MP.GeoMap((lon, lat, deg, labs, route))
    def __call__(self, c, ts): self.m.paint(c, ts, S.text, S.text_width); glow(c)
# ------------------------------------------------------------------ sound and timing
def speak(lines):
    out = []; t = .25; spans = []; out.append(np.zeros(int(t * V.SR), np.float32)); envs = {k: [] for k in VOICES}
    for ln in lines:
        gap = ln.get('pause', .22)
        if ln['who'] is None: a = np.zeros(int(ln['len'] * V.SR), np.float32); gap = 0
        else:
            voice, sp = VOICES[ln['who']]; segs = []
            for i, s in enumerate(V.sentences(ln['say'])):
                fn = f"{WORK}/tts/{V.cache_key(s, sp, voice)}.npy"
                if not os.path.exists(fn): np.save(fn, V.synth(s, sp, voice=voice))
                if i: segs.append(np.zeros(int(.24 * V.SR), np.float32))
                segs.append(np.load(fn))
            if not segs: raise ValueError('Empty dialogue for ' + ln['who'])
            a = np.concatenate(segs); active = a[np.abs(a) > .02]
            if not len(active) or not np.isfinite(a).all(): raise ValueError('Silent or invalid dialogue for ' + ln['who'])
            a = a * (.115 / max(1e-4, np.sqrt((active ** 2).mean())))
        t0 = t; t += len(a) / V.SR; spans.append((t0, t)); out += [a, np.zeros(int(gap * V.SR), np.float32)]; t += gap
    out.append(np.zeros(int(.5 * V.SR), np.float32)); return np.concatenate(out), spans
def build(name, out, prev, part):
    ep = RR.load_story(f'{ROOT}tools/long/{name}.py'); lines = ep.script(sys.modules[__name__] if __name__ != '__main__' else sys.modules['__main__'])
    if part: lines = lines[part[0]:part[1]]
    a, sp = speak(lines); total = len(a) / V.SR; nfr = int(total * 30)
    env = {}; hop = V.SR // 30
    for k in VOICES:
        e = np.zeros(nfr + 2)
        for ln, (s0, s1) in zip(lines, sp):
            if ln['who'] == k:
                for f in range(int(s0 * 30), min(nfr, int(s1 * 30) + 1)): x = a[f * hop:(f + 1) * hop]; e[f] = min(1, math.sqrt(float((x ** 2).mean()) if len(x) else 0) / .15)
        env[k] = np.convolve(e, [.25, .5, .25], 'same')
    shots = []
    for i, ln in enumerate(lines):
        if ln.get('view'): shots.append(dict(v=ln['view'], t0=max(0, sp[i][0] - (.12 if i else .25)), i=i))
    for s, n in zip(shots, shots[1:] + [None]): s['t1'] = n['t0'] if n else total
    def draw(c, t):
        s = [s for s in shots if s['t0'] <= t + 1e-6][-1]; f = min(nfr, int(t * 30)); amp = {k: (float(env[k][f]) * .85 if env[k][f] > .12 else 0) for k in env}
        at = lambda k: t - (sp[s['i'] + k][0] if s['i'] + k < len(sp) else 1e9)   # seconds since the k-th line of this shot began
        s['v'](c, t, t - s['t0'], min(1, (t - s['t0']) / max(.1, s['t1'] - s['t0'])), amp, at); c.identity_matrix()
    print(name, 'seconds', round(total, 1), 'shots', len(shots), flush=True)
    if prev:
        ts = [s['t0'] + (s['t1'] - s['t0']) * .82 for s in shots]; surf = surface(); th = []
        for t in ts: c = cairo.Context(surf); c.identity_matrix(); draw(c, t); surf.flush(); th.append(Image.frombuffer('RGBA', (1920, 1080), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((640, 360)))
        o = Image.new('RGB', (640 * 4, 360 * math.ceil(len(th) / 4))); [o.paste(x, (i % 4 * 640, i // 4 * 360)) for i, x in enumerate(th)]; o.save(out); return
    fx = np.zeros(len(a), np.float32); rng = np.random.default_rng(5); quiet = getattr(ep, 'QUIET', ())
    for s in shots[1:]: x = M.cue('tick', rng) * .5; i = int(s['t0'] * V.SR); x = x[:max(0, len(a) - i)]; fx[i:i + len(x)] += x
    bed = K.under(a, V.SR, ep.MUSIC, fx, level=.075, bass=.05); n = len(bed); vo = K.under(a, V.SR, ep.MUSIC, fx, level=0, bass=0)[:n]; keep = np.ones(n)
    for i, ln in enumerate(lines):
        if ln.get('hush'): i0, i1 = int((sp[i][0] - .05) * K.SR), int((sp[i][1] + ln['hush']) * K.SR); keep[i0:i1] = 0
    keep = np.convolve(keep, np.ones(2400) / 2400, 'same'); y = vo + (bed - vo) * keep[:, None]
    for i, ln in enumerate(lines):
        if ln.get('theme'):
            m = np.asarray(K.TRACKS['feralsong'](ln['len'] + .2))[:int(ln['len'] * K.SR)]; m = m / max(1e-6, np.abs(m).max()) * .5; q = np.linspace(1, 0, int(.7 * K.SR)); m[-len(q):] *= q[:, None]; i0 = int(sp[i][0] * K.SR); L_ = min(len(m), n - i0); y[i0:i0 + L_] = y[i0:i0 + L_] * .1 + m[:L_]
        for dt, kd, g in ln.get('snd', ()): x = OP.sound(kd); i0 = int((sp[i][0] + dt) * K.SR); L_ = min(len(x), n - i0); y[i0:i0 + L_] += x[:L_, None] * g
    wav = out + '.wav'; sf.write(wav, y / max(1, np.abs(y).max() / .97), K.SR); surf = surface()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1920x1080', '-r', '30', '-i', '-', '-i', wav, '-t', f'{nfr / 30:.4f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-af', 'loudnorm=I=-14:TP=-1.5', '-movflags', '+faststart', '-f', 'mp4', out + '.part'], stdin=subprocess.PIPE)
    for i in range(nfr): c = cairo.Context(surf); c.identity_matrix(); draw(c, i / 30); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(out + '.part', out); os.remove(wav)
if __name__ == '__main__':
    part = None
    if '--part' in sys.argv: i = sys.argv.index('--part'); part = (int(sys.argv[i + 1]), int(sys.argv[i + 2]))
    build(sys.argv[1], sys.argv[2], '--preview' in sys.argv, part)
