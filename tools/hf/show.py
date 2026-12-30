"""The long history show: two hosts in front of old pictures, maps, notes and quotes. One story per script (tools/long/scripts/NAME.txt).
usage: HF_WIDE=1 python3 show.py NAME [--sheet] [--thumb]     output: scratch show/NAME.mp4, NAME.srt, NAME.jpg, NAME.txt (description)"""
import os, sys, re, math, hashlib, subprocess, numpy as np, cairo, soundfile as sf
from PIL import Image, ImageFilter
import doc as X
from doc import S, V, K, M, RR, MP, W
import props_long
import host_icons
from speech_motion import speaker_envelopes
from paths import ROOT, WORK, directory
OUT = directory('HF_OUT', WORK / 'show'); SPR = OUT + 'sprites/'; os.makedirs(SPR, exist_ok=True)
TINTS = [None, ('#2a1a14', '#c8a07a'), ('#10282a', '#7ab0a8'), ('#281434', '#a987c8'), ('#2c1420', '#c88a94'), ('#1a2414', '#a0b080')]
HOST_STYLE = os.getenv('HF_HOST_STYLE','expressive')
FPS = 30 if HOST_STYLE in ('expressive','artwork') else 24; rng = np.random.default_rng(3)
def hx(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def noise(a, w, h): return np.asarray(Image.fromarray((rng.random((h // a + 2, w // a + 2)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), float) / 255
def vign(w, h, k=.55): y, x = np.mgrid[0:h, 0:w]; return np.clip(1 - (((x - w / 2) / (w * .65)) ** 2 + ((y - h / 2) / (h * .70)) ** 2) * k, 0, 1)
def raw(fn, w=1920, h=1080):
    s = X.surface(); c = cairo.Context(s); fn(c); s.flush(); im = Image.frombuffer('RGBA', (1920, 1080), bytes(s.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB'); return im if (w, h) == (1920, 1080) else im.resize((w, h), Image.LANCZOS)
def surf(im):
    a = np.asarray(im.convert('RGBA'), np.uint16).copy(); al = a[..., 3:]; a[..., :3] = a[..., :3] * al // 255; a = a[..., [2, 1, 0, 3]].astype(np.uint8).copy(); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, im.width, im.height); return s
PAR = {}
def parch(w, h):
    if (w, h) not in PAR: n = noise(max(60, w // 8), w, h) * .5 + noise(50, w, h) * .3 + noise(5, w, h) * .12 + noise(2, w, h) * .08; PAR[(w, h)] = np.clip(np.array([240, 222, 182.])[None, None] * (.84 + .28 * n)[..., None] * (.62 + .38 * vign(w, h))[..., None], 0, 255)
    return PAR[(w, h)]
def engraving(im):
    w, h = im.size; y, x = np.mgrid[0:h, 0:w]; g = np.clip((np.asarray(im.convert('L'), float) / 255 - .05) / .9, 0, 1); wb = noise(110, w, h) * 22; per = 6.0
    l1 = .5 + .5 * np.sin((y + x * .12 + wb) * 2 * math.pi / per); l2 = .5 + .5 * np.sin((y * .7 - x * .72 + wb) * 2 * math.pi / per)
    ink = np.maximum(np.maximum(np.clip((l1 - (g * 1.25 - .02)) * 3.2, 0, 1), np.clip((l2 - (g * 1.9 - .05)) * 3.2, 0, 1)), np.clip((.26 - g) * 9, 0, 1))[..., None] * .9; return Image.fromarray(np.clip(parch(w, h) * (1 - ink) + np.array([56, 34, 24.]) * ink, 0, 255).astype('uint8'))
def photo(im):
    w, h = im.size; g = np.asarray(im.convert('L'), float) / 255; g = np.clip((g - .08) * 1.12, 0, 1) ** 1.05; g = np.clip(g + (noise(2, w, h) - .5) * .09 + (noise(70, w, h) - .5) * .08, 0, 1) * (.55 + .45 * vign(w, h, .8)); q = g[..., None]; return Image.fromarray(np.clip(np.array([44, 28, 24.]) * (1 - q) + np.array([242, 226, 194.]) * q, 0, 255).astype('uint8'))
def tint(im, dark, lite, blur, k=.9):
    g = np.asarray(im.convert('L').resize((480, 270)).filter(ImageFilter.GaussianBlur(blur)).resize((1920, 1080), Image.BICUBIC), float)[..., None] / 255; return Image.fromarray(np.clip((np.array(hx(dark), float) * (1 - g) + np.array(hx(lite), float) * g) * k * (.5 + .55 * vign(1920, 1080)[..., None]), 0, 255).astype('uint8'))
# ------------------------------------------------------------------ hosts, drawn once per face and reused
_sp = {}
def sprite(who, ex, pose, mouth, blink):
    k = hashlib.sha256(repr((who, ex, pose, mouth, blink, X.CAST[who])).encode()).hexdigest()
    if k in _sp: return _sp[k]
    fn = SPR + k + '.png'
    if not os.path.exists(fn):
        def d(c):
            sp, kw = X.CAST[who]; c.save(); c.translate(1200, 1300); c.scale(1.22, 1.22); X.R.character(c, sp, t=2., blink=1. if blink else 0, look=(.35, 0), seed=1, expr=ex, pose=pose, talk=(0, .3, .6, .92)[mouth], **{**kw, 'hold': None}); c.restore()
        s = X.surface(); c = cairo.Context(s); d(c); s.flush(); a = np.asarray(Image.frombuffer('RGBA', (1920, 1080), bytes(s.get_data()), 'raw', 'BGRA', 0, 1), float); al = a[..., 3:] / 255; im = Image.fromarray(np.clip(np.concatenate([np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0), a[..., 3:]], 2), 0, 255).astype('uint8'))
        A = im.split()[3]; big = A.filter(ImageFilter.GaussianBlur(6)).point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.GaussianBlur(1.3)); sh = big.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .55)); o = Image.new('RGBA', im.size, (0, 0, 0, 0))
        for m, col, off in ((sh, (8, 4, 14, 255), (12, 12)), (big, (255, 255, 255, 255), (0, 0))): L = Image.new('RGBA', im.size, col[:3] + (0,)); q = Image.new('L', im.size, 0); q.paste(m, off); L.putalpha(q); o = Image.alpha_composite(o, L)
        o = Image.alpha_composite(o, im).crop((460, 60, 1500, 1080)); o.save(fn + '.tmp.png'); os.replace(fn + '.tmp.png', fn)
    _sp[k] = surf(Image.open(fn)); return _sp[k]
def host(c, who, x, t, ex='neutral', pose='down', amp=0, flip=False, scale=1., tin=9, y=1080):
    if HOST_STYLE in ('expressive','artwork'):
        host_icons.artwork_host(c,who,x,y,t,ex,amp,scale,9 if HOST_STYLE=='expressive' else tin); return
    if HOST_STYLE=='legacy':
        m = 0 if amp < .12 else 1 if amp < .36 else 2 if amp < .66 else 3; sd = 0 if who == 'her' else 1.6; s = sprite(who, ex, pose, m, (t + sd) % 3.9 < .12)
        e = 1 - (1 - min(1, tin / .3)) ** 3; c.save(); c.translate(x, y + (1 - e) * 260 + math.sin(t * 1.9 + sd) * 3); c.rotate((math.sin(t * 1.1 + sd) * .007 + amp * .010) * (1 if flip else -1)); c.scale(-scale if flip else scale, scale * (1 + math.sin(t * 2.2 + sd) * .003)); c.set_source_surface(s, -505, -1012); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
        return
    from host_motion import performance
    a=performance(who,t,ex,pose,amp,tin)
    sp,kw=X.CAST[who]; sp={**sp,'host':who}; kw={**kw,'hold':None}
    c.save(); c.translate(x,y+a['entry']+a['bob']); c.scale(-scale if flip else scale,scale)
    c.translate(0,-155); c.scale(1.22,1.22)
    X.R.character(c, sp,t=t,blink=a['blink'],look=a['look'],seed=0 if who=='her' else 3,expr=a['expression'],pose=a['pose'],talk=a['mouth'],lean=a['lean'],**kw)
    c.restore()
# ------------------------------------------------------------------ words
def anton(c, s, x, y, z, col='#ffffff', al='c', a=1., rot=0, font='Anton', w=.17, maxw=None):
    c.select_font_face(font); c.set_font_size(z); e = c.text_extents(s)
    if maxw and e.x_advance > maxw: z *= maxw / e.x_advance; c.set_font_size(z); e = c.text_extents(s)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(a, a); c.move_to(-e.x_advance * {'l': 0, 'c': .5, 'r': 1}[al], 0); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.05, .03, .07); c.set_line_width(z * w)
    if w: c.stroke_preserve()
    c.set_source_rgb(*[v / 255 for v in hx(col)]); c.fill(); c.restore()
def plain(c, s, x, y, z, col, font, al='l', it=False, maxw=None):
    c.select_font_face(font, cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL); c.set_font_size(z); e = c.text_extents(s)
    if maxw and e.x_advance > maxw: c.set_font_size(z * maxw / e.x_advance); e = c.text_extents(s)
    c.move_to(x - e.x_advance * {'l': 0, 'c': .5, 'r': 1}[al], y); c.set_source_rgb(*[v / 255 for v in hx(col)]); c.show_text(s); c.new_path(); return e.x_advance
def wrap(c, s, z, font, w, it=False):
    c.select_font_face(font, cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL); c.set_font_size(z); o = ['']
    for q in s.split():
        if o[-1] and c.text_extents(o[-1] + ' ' + q).x_advance > w: o.append(q)
        else: o[-1] = (o[-1] + ' ' + q).strip()
    return o
def pop(t, d=.26): u = max(0, min(1, t / d)); return max(.01, 1 + 1.9 * (u - 1) ** 3 + .9 * (u - 1) ** 2)
def capt(c, s, x, t, al='c', acc='#ffce3a', y=1010, maxw=1000):
    if t > 0 and s: anton(c, s.upper(), x, y, 88, acc, al, pop(t), maxw=maxw)
# ------------------------------------------------------------------ the script
POS = {1: [(.5, 1380, 1.16, 1)], 2: [(.29, 1380, 1.04, 1), (.71, 1380, 1.04, -1)], 3: [(.20, 1390, .92, 1), (.5, 1400, .94, 1), (.80, 1390, .92, -1)], 4: [(.15, 1390, .84, 1), (.38, 1410, .86, 1), (.62, 1410, .86, -1), (.85, 1390, .84, -1)]}
def scene(spec):
    """bg | char expr pose hold ; char ... | prop x y s opt ; ...      e.g. sky:dusk:sea | smalls determined point | ship .7 1200 1.1"""
    q = [z.strip() for z in spec.split('|')] + ['', '', '']; bg = q[0].replace(':dawn:', ':gold:'); fx = [f for f in ('rain', 'snow', 'dark') if ' +' + f in bg]; bg = bg.split(' +')[0].strip(); ch = [z.split() for z in q[1].split(';') if z.strip()]; pr = []
    for z in q[2].split(';'):
        z = z.split()
        if z: pr.append((z[0], float(z[1]) * W - X.DX, float(z[2]), float(z[3]) if len(z) > 3 else 1., *([z[4]] if len(z) > 4 else [])))
    bg = bg + ':mountains' if re.fullmatch(r'sky:\w+:(snow|ice)', bg) and len(ch) > 0 else bg; row = dict(bg=bg, props=pr, fx=fx); cs = [(z[0], *POS[min(4, len(ch))][i], z[1] if len(z) > 1 else 'neutral', z[2] if len(z) > 2 else 'down', *([z[3]] if len(z) > 3 else [])) for i, z in enumerate(ch[:4])]
    cs = [(z[0], z[1], z[2], z[3], z[4], *z[5:]) for z in cs]
    return (lambda c: X.scene(c, 3., .25, row, 3., soft=0, ch=cs)), q[3]
def parse(name):
    ep = dict(cast={}, lines=[], name=name, look='engraving', accent='#ffce3a', dark='#1d1230', lite='#a58cc8', music=['sneaky', 'haunted', 'ticking', 'sneaky', 'haunted'], sources=[], tags='', desc=''); cur = None; view = None
    for ln in open(ROOT / 'tools' / 'long' / 'scripts' / f'{name}.txt', encoding='utf8'):
        ln = ln.strip()
        if not ln or ln.startswith('#'): continue
        m = re.match(r'(TITLE|THUMB|LOOK|ACCENT|DARK|LITE|MUSIC|DESC|TAGS|SOURCE|CAST|YEAR|SAY|CREEPY|CREDIT): *(.*)', ln)
        if m:
            k, v = m[1].lower(), m[2]
            if k == 'cast':
                n, sp, *kw = v.split(); d = {}
                for z in kw: a, b = z.split('='); d[a] = tuple(b.split(',')) if a == 'acc' else True if b == 'yes' else None if b == 'none' else b
                ep['cast'][n] = (sp, d)
            elif k == 'say': a, b = v.split('='); V.SAY = {a.strip(): b.strip(), **V.SAY}
            elif k == 'source': ep['sources'].append(v)
            elif k == 'music': ep['music'] = v.split()
            else: ep[k] = v
        elif ln.startswith('=='): ep['lines'].append(dict(who=None, say='', len=2.6, view=('part', ln.strip('= ')), part=1)); view = None
        elif ln.startswith('['): view = tuple(ln[1:-1].split(' ', 1)) if ' ' in ln else (ln[1:-1], '')
        else:
            m = re.match(r'(H|M)(?:\(([^)]*)\))?: *(.*)', ln); assert m, ln; tg = (m[2] or '').split()
            ep['lines'].append(dict(who='her' if m[1] == 'H' else 'him', say=m[3], ex=next((q for q in tg if q in EX), 'neutral'), pose=next((q for q in tg if q in PO), 'down'), pause=.55 if 'beat' in tg else .24, hush=.6 if 'hush' in tg else 0, view=view)); view = None
    return ep
EX = ('neutral', 'smug', 'happy', 'laugh', 'shock', 'worried', 'sad', 'angry', 'determined', 'tired'); PO = ('point', 'shrug', 'chin', 'cheer', 'fist', 'wave')
class View:
    """One picture on screen. layout: picture and host, whole picture, map, note, quote, big words, both hosts."""
    last = None
    def __init__(s, ep, v, i):
        s.k, s.a = v if v else ('two', ''); s.ep = ep; s.side = i % 2; q = [z.strip() for z in s.a.split('|')]; old = photo if ep['look'] == 'photo' else engraving; s.cap = ''; base = View.last; s.q = q; s.full = None
        if s.k in ('pic', 'full'):
            fn, s.cap = scene(s.a); im = raw(fn); View.last = im; s.full = surf(old(im.resize((2080, 1170), Image.LANCZOS))); s.fr = surf(old(im.resize((1130, 636), Image.LANCZOS))); base = im
        elif s.k == 'split':
            a, b, *cp = s.a.split('//'); f1, _ = scene(a); f2, _ = scene(b); s.cap = cp[0].strip() if cp else ''; s.two = [surf(old(raw(f).resize((900, 506), Image.LANCZOS))) for f in (f1, f2)]; base = raw(f1)
        elif s.k == 'map':
            lon, lat, deg = [z if z == 'polar' else float(z) for z in q[0].split(',')]; labs = []
            for z in q[1].split(';'):
                n, x, y = [w.strip() for w in z.split(',')]; labs.append((n.rstrip('*'), float(x), float(y), 1 if n.endswith('*') else 0))
            rt = [tuple(map(float, z.split(','))) for z in q[2].split('>')] if len(q) > 2 and q[2] else None; s.cap = q[3] if len(q) > 3 else ''; MP.YEAR = 0; s.map = MP.GeoMap((lon, lat, deg, labs, rt)); s.stills = {}
            im = raw(lambda c: s.map.paint(c, 9, S.text, S.text_width)); base = im; s.m0 = None
        bg = base if base is not None else raw(lambda c: X.LG.draw_bg(c, dict(bg='room:5a3f78:floor:shelf'), 1.)); tn = TINTS[ep.get('partno', 0) % len(TINTS)] or (ep['dark'], ep['lite']); s.bg = surf(tint(bg, *tn, 7)); View.last = base if base is not None else bg
    def bgpaint(s, c, u, z0=1.02, z1=1.10): z = z0 + (z1 - z0) * u; c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); c.set_source_surface(s.bg, 0, 0); c.paint(); c.restore()
    def picfull(s, c, u, li): z = 1.0 + .055 * u; dx = (-1) ** li * 26 * (u - .5); c.save(); c.translate(960 + dx, 540); c.scale(z, z); c.set_source_surface(s.full, -1040, -585); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
    def draw(s, c, t, tv, u, ln, li, tl, ul, amp):
        """tv, u: time and progress in this view. li, tl, ul: which line in the view, time and progress in it."""
        acc = s.ep['accent']; w = ln.get('who') or 'her'; ex, po = ln.get('ex', 'neutral'), ln.get('pose', 'down'); a = amp.get(w, 0); hx_ = 1590 if s.side else 330; f = bool(s.side); tin = tl if os.getenv('HF_HOST_STYLE')=='artwork' or (li and ln.get('sw')) else tv
        if s.k == 'part':
            c.set_source_rgb(*[v / 255 for v in hx(s.ep['dark'])]); c.paint(); s.bgpaint(c, u); c.set_source_rgba(0, 0, 0, .45); c.paint(); n, ti = (s.a.split('|') + [''])[:2]; e = min(1, tv / .5); plain(c, n.strip().upper(), 960, 430, 64, acc, 'Anton', 'c'); c.rectangle(960 - 300 * e, 470, 600 * e, 7); c.fill(); anton(c, ti.strip().upper(), 960, 660, 170, '#ffffff', 'c', pop(tv - .12, .3), maxw=1700); return
        if s.k == 'two':
            if HOST_STYLE=='expressive':
                from expressive_duo import paint
                paint(c,t,amp,ln.get('who'),ex,tl,ul); return
            s.bgpaint(c, u); o = 'him' if w == 'her' else 'her'; rx = dict(laugh='happy', shock='shock', worried='worried', sad='sad', angry='worried').get(ex, 'happy' if w=='her' else 'smug')
            for k, x, fl in (('her', 500, False), ('him', 1420, True)): host(c, k, x, t, ex if k == w else rx, po if k == w else 'down', amp.get(k, 0), fl, .98, tl if os.getenv('HF_HOST_STYLE')=='artwork' else tv)
            return
        if s.k == 'full' or (s.k == 'pic' and li % 3 == 1 and not ln.get('sw')):
            s.picfull(c, ul if s.k == 'pic' else u, li); capt(c, s.cap, 960, tv - .5, 'c', acc, 1005, 1700); return
        if s.k == 'pic':
            s.bgpaint(c, u); x = 690 if s.side else 1230; e = pop(tv, .3); z = e * (1 + .02 * u); c.save(); c.translate(x, 470); c.rotate(.012 * (1 if s.side else -1)); c.scale(z, z); c.rectangle(-585 + 14, -338 + 16, 1170, 676); c.set_source_rgba(0, 0, 0, .4); c.fill(); c.rectangle(-585, -338, 1170, 676); c.set_source_rgb(.97, .94, .88); c.fill(); c.set_source_surface(s.fr, -565, -318); c.paint(); c.restore(); capt(c, s.cap, x, tv - .45, 'c', acc, 965, 1120); host(c, w, hx_, t, ex, po, a, f, .95, tin); return
        if s.k == 'split':
            s.bgpaint(c, u)
            for i, x in enumerate((490, 1430)): e = pop(tv - i * .5, .3); c.save(); c.translate(x, 470); c.rotate(.014 * (-1) ** i); c.scale(e, e); c.rectangle(-466, -270, 932, 546); c.set_source_rgb(.97, .94, .88); c.fill(); c.set_source_surface(s.two[i], -450, -253); c.paint(); c.restore()
            cp = (s.cap.split('|') + [''])[:2]; capt(c, cp[0], 490, tv - .4, 'c', acc, 900, 860); capt(c, cp[1], 1430, tv - .9, 'c', '#ffffff', 900, 860); return
        if s.k == 'map':
            if s.m0 is None:
                im = raw(lambda q: s.map.paint(q, 0.0, lambda *a, **k: 0, S.text_width)); g = np.asarray(im.convert('L'), float)[..., None] / 255; s.m0 = surf(Image.fromarray(np.clip(parch(1920, 1080) * (.40 + .72 * g), 0, 255).astype('uint8')))
            z = 1.0 + .05 * u; k = int(min(tv, 4.2) * FPS)
            if k not in s.stills:   # the map with its pin and red line, tinted like old paper
                if len(s.stills) > 2: s.stills.clear()
                im = np.asarray(raw(lambda q: s.map.paint(q, min(tv, 4.2), S.text, S.text_width)), float); g = im.mean(2, keepdims=True) / 255; red = ((im[..., 0] > 150) & (im[..., 1] < 95) & (im[..., 2] < 105))[..., None]; s.stills[k] = surf(Image.fromarray(np.where(red, np.array([190, 34, 32.]), np.clip(parch(1920, 1080) * (.36 + .78 * g), 0, 255)).astype('uint8')))
            c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-960, -540); c.set_source_surface(s.stills[k], 0, 0); c.paint(); c.restore(); right = 'left' not in s.q[0:1]; hxx = 1640 if s.hostright else 280; capt(c, s.cap, 720 if s.hostright else 1200, tv - 1., 'c', acc, 1015, 1050); host(c, w, hxx, t, ex, po, a, s.hostright, .80, tin); return
        if s.k == 'list':
            s.bgpaint(c, u); x = 690 if s.side else 1230; e = pop(tv, .3); c.save(); c.translate(x, 520); c.rotate(-.012); c.scale(e, e); c.rectangle(-540, -430, 1100, 900); c.set_source_rgba(0, 0, 0, .4); c.fill(); c.rectangle(-560, -450, 1100, 900); c.set_source_rgb(.96, .92, .82); c.fill(); plain(c, s.q[0].upper(), -10, -320, 84, '#8a1f1f', 'Anton', 'c', maxw=960); c.rectangle(-470, -285, 920, 6); c.fill(); it = s.q[1:]; gap = min(150, 640 / max(1, len(it)))
            for i, z in enumerate(it):
                if tv > .5 + i * min(2.2, s.dur * .7 / len(it)): zz = 56 if len(z) <= 31 else 46; ls = wrap(c, z, zz, 'Special Elite', 960); [plain(c, l_, -470, -170 + i * gap + (k_ - (len(ls) - 1) * .5) * zz * 1.05, zz, '#2a1a18', 'Special Elite', maxw=970) for k_, l_ in enumerate(ls)]
            c.restore(); host(c, w, hx_, t, ex, po, a, f, .95, tin); return
        if s.k == 'quote':
            s.bgpaint(c, u); c.set_source_rgba(0, 0, 0, .35); c.paint(); x0 = 130 if s.side else 640; z = 74 if len(s.q[0]) < 120 else 60; L = wrap(c, '“' + s.q[0] + '”', z, 'IM FELL English', 1130, True); y = 500 - len(L) * z * .62; e = min(1, tv / .5); c.push_group()
            for i, l in enumerate(L): plain(c, l, x0, y + i * z * 1.28, z, '#fff3dc', 'IM FELL English', it=True)
            plain(c, s.q[1].upper() if len(s.q) > 1 else '', x0, y + len(L) * z * 1.28 + 40, 46, acc, 'Anton', maxw=1130); c.pop_group_to_source(); c.paint_with_alpha(e); host(c, w, hx_, t, ex, po, a, f, .95, tin); return
        if s.k == 'big':
            s.bgpaint(c, u); x = 700 if s.side else 1220; anton(c, s.q[0].upper(), x, 560, 330, acc, 'c', pop(tv, .28), -.02, maxw=1130)
            if len(s.q) > 1: anton(c, s.q[1].upper(), x, 730, 104, '#ffffff', 'c', pop(tv - .25, .28), maxw=1130)
            host(c, w, hx_, t, ex, po, a, f, .95, tin); return
        raise SystemExit('view? ' + s.k)
def build(name, sheet=False, thumb=False):
    ep = parse(name); X.CAST.update(RR.make_cast(ep['cast'])); L = ep['lines']; nm = OUT + name
    if thumb or not sheet: cover(ep, nm + '.jpg')
    if thumb: return
    a, sp = X.speak(L); n_ = len(a) / V.SR; nfr = int(n_ * FPS); hop = V.SR // FPS; views = []; cnt = 0
    for i, ln in enumerate(L):
        if ln.get('view') or not views: views.append(dict(v=ln.get('view') or ('two', ''), i=i, t0=max(0, sp[i][0] - .1)))
        elif views[-1]['v'][0] == 'part': views.append(dict(v=('two', ''), i=i, t0=sp[i][0] - .1))
        ln['vi'] = len(views) - 1; ln['li'] = i - views[-1]['i']; ln['sw'] = bool(ln['li'] and L[i - 1]['who'] != ln['who'])
    for p, q in zip(views, views[1:] + [None]): p['t1'] = q['t0'] if q else n_
    print(name, f'{n_ / 60:.1f} min', len(views), 'views', sum(len((l["say"] or "").split()) for l in L), 'words', 'longest view', round(max(v['t1'] - v['t0'] for v in views)), flush=True)
    amp = speaker_envelopes(a, sp, [line['who'] for line in L], FPS, V.SR)
    obj = {}
    def view(j):
        if j not in obj:
            for k in [k for k in obj if k < j - 1]: del obj[k]
            ep['partno'] = sum(1 for q in views[:j + 1] if q['v'][0] == 'part'); o = obj[j] = View(ep, views[j]['v'], j); o.dur = views[j]['t1'] - views[j]['t0']
            if o.k == 'map': p = next((o.map.xy(q[1], q[2]) for q in o.map.labels if q[3]), (0, 0)); o.hostright = p[0] < W / 2
        return obj[j]
    def draw(c, t):
        j = next(k for k in range(len(views) - 1, -1, -1) if views[k]['t0'] <= t + 1e-6 or k == 0) if not hasattr(draw, 'j') else draw.j
        while j + 1 < len(views) and views[j + 1]['t0'] <= t + 1e-6: j += 1
        draw.j = j; v = views[j]; i = v['i']
        while i + 1 < len(L) and L[i + 1]['vi'] == j and sp[i + 1][0] - .1 <= t: i += 1
        ln = L[i]; t0 = max(v['t0'], sp[i][0] - .1); t1 = sp[i + 1][0] - .1 if i + 1 < len(L) else n_; f = min(nfr, int(t * FPS)); view(j).draw(c, t, t - v['t0'], min(1, (t - v['t0']) / max(.1, v['t1'] - v['t0'])), ln, ln['li'], t - t0, min(1, (t - t0) / max(.1, t1 - t0)), {k: float(x[f]) for k, x in amp.items()})
        c.identity_matrix()
        if not (HOST_STYLE=='expressive' and v['v'][0]=='two'):
            host_icons.draw(c, ln['who'], ln.get('ex','neutral'), float(amp[ln['who']][f]) if ln['who'] else 0,t-t0,t=t,progress=min(1,(t-t0)/max(.1,t1-t0)))
    if sheet:
        th = []
        for j, v in enumerate(views):
            if v['v'][0] == 'part': continue
            s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); draw.j = j; draw(c, v['t0'] + min(4.5, (v['t1'] - v['t0']) * .85)); s.flush(); th.append(Image.frombuffer('RGBA', (1920, 1080), bytes(s.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((384, 216), Image.LANCZOS))
        o = Image.new('RGB', (384 * 6, 216 * math.ceil(len(th) / 6))); [o.paste(x, (i % 6 * 384, i // 6 * 216)) for i, x in enumerate(th)]; o.save(nm + '_sheet.jpg', quality=88); return
    # ---- sound: voices, a quiet bed that changes with each part, small sounds on changes
    cut = [0] + [i for i, l in enumerate(L) if l.get('part')] + [len(L)]; cut = sorted(set(cut)); wav = sf.SoundFile(nm + '.wav', 'w', K.SR, 2, subtype='PCM_16'); r2 = np.random.default_rng(5)
    for q, (i0, i1) in enumerate(zip(cut, cut[1:])):
        s0 = 0 if i0 == 0 else int(sp[i0][0] * V.SR); s1 = len(a) if i1 == len(L) else int(sp[i1][0] * V.SR); x = a[s0:s1]; fx = np.zeros(len(x), np.float32)
        for v in views:
            if i0 <= v['i'] < i1: z = M.cue('tick' if v['v'][0] != 'part' else 'whoosh', r2) * .4; p = max(0, int(v['t0'] * V.SR) - s0); z = z[:max(0, len(x) - p)]; fx[p:p + len(z)] += z
        tr = ep['music'][q % len(ep['music'])]; bed = K.under(x, V.SR, tr, fx, level=.07, bass=.045); vo = K.under(x, V.SR, tr, fx, level=0, bass=0); n = min(len(bed), len(vo)); keep = np.ones(n)
        for i in range(i0, i1):
            if L[i].get('hush'): keep[max(0, int((sp[i][0] - .1) * K.SR) - int(s0 / V.SR * K.SR)):int((sp[i][1] + 1.6) * K.SR) - int(s0 / V.SR * K.SR)] = 0
        keep = np.convolve(keep, np.ones(6000) / 6000, 'same'); y = vo[:n] + (bed[:n] - vo[:n]) * keep[:, None]; need = int(s1 / V.SR * K.SR) - int(s0 / V.SR * K.SR); y = y[:need] if len(y) >= need else np.pad(y, ((0, need - len(y)), (0, 0))); wav.write(np.clip(y * .9, -1, 1))
    wav.close(); srt(L, sp, nm + '.srt'); describe(ep, L, sp, nm + '.txt')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-i', nm + '.wav', '-t', f'{nfr / FPS:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', *(['-crf','18'] if HOST_STYLE in ('expressive','artwork') and os.getenv('HF_LONG_COMPACT')!='1' else ['-crf','25','-maxrate','580k','-bufsize','3M']), '-tune', 'animation', '-pix_fmt', 'yuv420p', '-g', '240', '-c:a', 'aac', '-b:a', '112k', '-ar', '48000', '-af', 'loudnorm=I=-14:TP=-1.5', '-movflags', '+faststart', '-f', 'mp4', nm + '.part'], stdin=subprocess.PIPE)
    if hasattr(draw, 'j'): del draw.j
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080)
    for i in range(nfr): c = cairo.Context(s); draw(c, i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(nm + '.part', nm + '.mp4'); os.remove(nm + '.wav'); print(name, 'done', os.path.getsize(nm + '.mp4') // 1000000, 'MB', flush=True)
def srt(L, sp, fn):
    ts = lambda t: f'{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(t % 1 * 1000):03d}'; o = []; n = 1
    for l, (s0, s1) in zip(L, sp):
        if not l['who']: continue
        w = l['say'].split(); ch = [w[i:i + 11] for i in range(0, len(w), 11)]; tot = sum(len(' '.join(q)) for q in ch); t = s0
        for q in ch: d = (s1 - s0) * len(' '.join(q)) / tot; o.append(f'{n}\n{ts(t)} --> {ts(t + d)}\n{" ".join(q)}\n'); n += 1; t += d
    open(fn, 'w', encoding='utf8').write('\n'.join(o))
def describe(ep, L, sp, fn):
    o = [ep.get('title', ''), '', ep['desc'], '', '0:00 ' + 'The story']
    for l, (s0, _) in zip(L, sp):
        if l.get('part'): o.append(f'{int(s0 // 60)}:{int(s0 % 60):02d} ' + l['view'][1].split('|')[-1].strip())
    open(fn, 'w', encoding='utf8').write('\n'.join(o + ['', 'Where the facts come from:'] + ep['sources'] + (['', ep['credit']] if ep.get('credit') else []) + ['', ep['tags']]) + '\n')
def cover(ep, fn):
    """THUMB: small line | BIG LINE | host expr | character expr | background scene"""
    l1, l2, h, ch, bg = [z.strip() for z in ep['thumb'].split('|', 4)]; im0 = raw(scene(bg.replace('/', '|'))[0]); bgi = im0.filter(ImageFilter.GaussianBlur(3)) if ep['look'] == 'story' else tint(im0, ep['dark'], ep['lite'], 4, 1.0); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); c.set_source_surface(surf(bgi), 0, 0); c.paint()
    def cutout(surface, x=None, y=None, box=None):   # white edge and shadow around one thing
        a = np.asarray(Image.frombuffer('RGBA', (1920, 1080), bytes(surface.get_data()), 'raw', 'BGRA', 0, 1), float); al = a[..., 3:] / 255; im = Image.fromarray(np.clip(np.concatenate([np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0), a[..., 3:]], 2), 0, 255).astype('uint8')); bb = im.getbbox(); im = im.crop(bb); k = min(box[0] / im.width, box[1] / im.height); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); o = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); o.paste(im, (int(x - im.width / 2), int(y - im.height)))
        A = o.split()[3]; e = A.filter(ImageFilter.GaussianBlur(7)).point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.GaussianBlur(1.5))
        for m, col in ((e.filter(ImageFilter.GaussianBlur(20)).point(lambda v: int(v * .6)), (8, 4, 14)), (e, (255, 250, 225))): z = Image.new('RGBA', o.size, col + (0,)); z.putalpha(m); c.set_source_surface(surf(z), 0, 0); c.paint()
        c.set_source_surface(surf(o), 0, 0); c.paint()
    pz = bg.replace('/', '|').split('|')[2].split(';')[0].split()
    if pz and pz[0] not in ('dustwall',): t_ = X.surface(); q = cairo.Context(t_); big = pz[0] in ('ship', 'iceship', 'wreck', 'factory', 'fort', 'temple', 'church', 'blast'); S.prop(q, pz[0], W * .5, 1300, .8 if big else 1.2, 1., opt=pz[4] if len(pz) > 4 else None); t_.flush(); cutout(t_, 905, 700, (500, 470))
    n, e, *p = ch.split(); lay = X.surface(); q = cairo.Context(lay); X.who(q, n, W * .775, 1130, 1.2, -1, 3., e, p[0] if p else 'down', p[1] if len(p) > 1 else None); lay.flush(); a = np.asarray(Image.frombuffer('RGBA', (1920, 1080), bytes(lay.get_data()), 'raw', 'BGRA', 0, 1), float); al = a[..., 3:] / 255; im = Image.fromarray(np.clip(np.concatenate([np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0), a[..., 3:]], 2), 0, 255).astype('uint8')); A = im.split()[3]
    for m, col in ((A.filter(ImageFilter.GaussianBlur(44)).point(lambda v: min(255, int(v * 1.5))), hx(ep['accent'])), (A.filter(ImageFilter.GaussianBlur(8)).point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.GaussianBlur(1.5)), (255, 250, 225))): z = Image.new('RGBA', im.size, col + (0,)); z.putalpha(m); c.set_source_surface(surf(z), 0, 0); c.paint()
    c.set_source_surface(surf(im), 0, 0); c.paint(); hh, he, *hp = h.split(); host(c, hh, 330, 0.4, he, hp[0] if hp else 'down', 0, False, 1.06); anton(c, l1.upper(), 1310, 846, 150, '#ffffff', 'c', maxw=1050); anton(c, l2.upper(), 1300, 1036, 210, ep['accent'], 'c', maxw=1130); s.flush(); Image.frombuffer('RGBA', (1920, 1080), bytes(s.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((1280, 720), Image.LANCZOS).save(fn, quality=92)
if __name__ == '__main__': build(sys.argv[1], '--sheet' in sys.argv, '--thumb' in sys.argv)

