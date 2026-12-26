"""Cartoon cold opens. Every video starts on the weird part, acted out in one or two clear gags (about four seconds).
usage: python3 opens.py NUM out.mp4 [--test]      gags live in gags*.py
"""
import sys, os, re, math, random, subprocess, glob, json, importlib, numpy as np, cairo, soundfile as sf
import render as RR, scene as S, rig as R, draw as D, tracks as K, songs, paint as PT, paint12, voice as V
from render import W, H, FPS, pop, ease, make_cast, load_story, light_chars, overlay, Image, ImageFilter
P_ = '/tmp/claude-0/s/372052600955/scratchpad/'; ROOT = '/home/claude/hf/'
# ---- a tiny language for gags. A key (t, dict) says "at time t start moving to this"; numbers glide, faces and poses switch.
class A:
    def __init__(s, cid, *keys, hop=0, amp=60, wob=0, z=1): s.id = cid; s.keys = keys; s.hop = hop; s.amp = amp; s.wob = wob; s.z = z
class Pr(A): pass
class Sc:
    def __init__(s, t0, bg, *things, cam=(1, 1.05), at=(.5, .45), shake=0, fx=(), back=(), txt=(), scroll=0, mood=None, soft=0): s.__dict__.update(t0=t0, bg=bg, things=things, cam=cam, at=at, shake=shake, fx=fx, back=back, txt=txt, scroll=scroll, mood=mood, soft=soft)
GAGS = {}
def gag(num, *scenes, line=None, snd=(), end=None): GAGS[num] = dict(scenes=scenes, line=line, snd=snd, end=end)
NUM = ('x', 'y', 's', 'rot', 'a')
def state(keys, t):
    cur = dict(x=.47, y=1240, s=1., rot=0., a=1., f=1, ex='happy', pose='down', hold=None, look=(0, 0), d=.24, opt=None); last = -9; first = True
    for k, ch in keys:
        if t < k and not first: break
        d = ch.get('d', .24); new = dict(cur); new.update(ch); u = min(1, max(0, (t - k) / d)) if not first else 1
        if u < 1:
            q = 1 - (1 - u) ** 3; q *= 1 + .12 * math.sin(u * math.pi)
            for n in NUM: new[n] = cur[n] + (new[n] - cur[n]) * q
        if not first: last = k
        cur = new; first = False
    return cur, t - last
_c = {}
def rigbg(bg, mood, soft):
    k = (bg, mood, soft)
    if k not in _c:
        b = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * 1.2), int(H * 1.2)); c = cairo.Context(b); c.translate(W * .1, H * .1); RR.draw_bg(c, dict(bg=bg, mood=mood) if mood else dict(bg=bg), 1.0); b.flush()
        if soft: im = Image.frombuffer('RGBA', (b.get_width(), b.get_height()), bytes(b.get_data()), 'raw', 'RGBA', 0, 1).filter(ImageFilter.GaussianBlur(soft)); b = cairo.ImageSurface.create_for_data(bytearray(im.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height)
        _c[k] = b
    return _c[k]
def frame(ctx, g, story, cast, painted, t, caps):
    sc = [s for s in g['scenes'] if s.t0 <= t][-1]; nx = [s.t0 for s in g['scenes'] if s.t0 > t]; q = t - sc.t0; dur = (nx[0] if nx else g['L']) - sc.t0; u = min(1, q / dur)
    ctx.identity_matrix(); ctx.set_source_rgb(.1, .08, .16); ctx.paint(); ctx.save(); z = sc.cam[0] + (sc.cam[1] - sc.cam[0]) * ease(u); cx, cy = sc.at[0] * W, sc.at[1] * H; ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)
    k = sum(26 * math.exp(-(q - s_) * 8) for s_ in ([sc.shake] if isinstance(sc.shake, (int, float)) and sc.shake else sc.shake or ()) if q >= s_)
    if k > .5: r = random.Random(int(t * 60)); ctx.translate(r.uniform(-k, k), r.uniform(-k, k))
    md = sc.mood or ('day' if painted else RR.mood_of(dict(bg=sc.bg)))
    if painted:
        b = PT.background(sc.bg, sc.soft or 2.5); off = -(q * sc.scroll) % (W * 2) if sc.scroll else 0
        for i in ((0,) if not sc.scroll else (-1, 0, 1, 2)):
            ctx.save()
            if sc.scroll: ctx.translate(off + (i - 1) * W + (W if i % 2 else 0), 0); ctx.scale(-1 if i % 2 else 1, 1)
            else: ctx.translate(W / 2, H * .46); ctx.scale(1.12, 1.12); ctx.translate(-W / 2, -H * .46)
            ctx.set_source_surface(b, 0, 0); ctx.paint(); ctx.restore()
        light = PT.BGS[sc.bg][1]
    elif sc.bg.startswith(('burst', 'speed')): RR.draw_bg(ctx, dict(bg=sc.bg), t)
    else:
        b = rigbg(sc.bg, sc.mood, sc.soft); off = -(q * sc.scroll) % (W * 2.4) if sc.scroll else 0
        for i in ((0,) if not sc.scroll else (-1, 0, 1, 2)):
            ctx.save()
            if sc.scroll: ctx.translate(off + (i - 1) * W * 1.2 + (W * 1.2 if i % 2 else 0), -H * .1); ctx.scale(-1 if i % 2 else 1, 1)
            else: ctx.translate(-W * .1, -H * .1)
            ctx.set_source_surface(b, 0, 0); ctx.paint(); ctx.restore()
    if painted: [PT.particles(ctx, f, t) for f in sc.back]
    for a in sorted(sc.things, key=lambda a: a.z):
        v, since = state(a.keys, q)
        if v['a'] <= .02: continue
        hop = abs(math.sin(q * a.hop * math.pi)) if a.hop else 0; y = v['y'] - hop * a.amp; rot = v['rot'] + (a.wob * math.sin(q * a.hop * math.pi) if a.hop else a.wob * math.sin(t * 9)); s = v['s']; sq = 1 + .13 * math.exp(-since * 9) * math.cos(since * 32) if since >= 0 else 1; sq *= .95 + .09 * hop if a.hop else 1
        x = S.gx(v['x'])
        if isinstance(a, Pr):
            ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(v['f'] * (2 - sq), sq)
            if v['a'] < .98: ctx.push_group()
            if a.id == 'puff':
                for i in range(7): w_ = i * .9; ctx.arc(math.cos(w_) * 110 * s, math.sin(w_) * 60 * s, 80 * s, 0, 7); ctx.set_source_rgba(1, .97, .92, .85); ctx.fill()
            elif a.id == 'quad': ctx.scale(s, s); RR.A.quadruped(ctx, *v['opt'][:2], t, v['opt'][2] if len(v['opt']) > 2 else 0, v['opt'][3] if len(v['opt']) > 3 else None)
            elif a.id == 'bird': ctx.scale(s, s); RR.A.bird(ctx, v['opt'][0], t, v['opt'][1], v['ex'])
            elif a.id == 'held': ctx.scale(s, s); (PT.held(ctx, v['opt']) if painted else D.draw_held(ctx, v['opt'], 0, 0))
            elif a.id == 'fn': ctx.scale(s, s); v['opt'](ctx, t, q)
            else: S.prop(ctx, a.id, 0, 0, s, t, opt=v['opt'])
            if v['a'] < .98: ctx.pop_group_to_source(); ctx.paint_with_alpha(v['a'])
            ctx.restore(); continue
        sp, kw = cast[a.id]; seed = sum(map(ord, a.id)) % 13; bl = 1 if (t + seed * .77) % 2.6 < .11 else 0
        if painted:
            ctx.save(); ctx.translate(x, y + 300 * s); ctx.rotate(rot); ctx.scale(v['f'] * s * (2 - sq), s * sq); ctx.translate(0, -300); PT.character(ctx, sp, kw, v['ex'], v['pose'], v['hold'], t, light, v['f'], seed, bool(bl)); ctx.restore()
        else:
            kw = dict(kw); kw['hold'] = v['hold']; kw['acc'] = v['acc'] if v.get('acc') is not None else kw.get('acc', ()); ctx.save()
            if v.get('clip'): ctx.rectangle(-W, -H, 3 * W, H + v['clip'] - hop * a.amp); ctx.clip()
            ctx.push_group(); ctx.save(); ctx.translate(x, y + 300 * s); ctx.rotate(rot); ctx.scale(v['f'] * s * (2 - sq), s * sq); ctx.translate(0, -300); R.character(ctx, sp, t=t, blink=bl, look=v['look'], seed=seed, expr=v['ex'], pose=v['pose'], **kw); ctx.restore(); gr = ctx.pop_group()
            ctx.save(); ctx.translate(-20, 14); ctx.set_source_rgba(.08, .03, .16, .3); ctx.mask(gr); ctx.restore(); ctx.set_source(gr); ctx.paint(); light_chars(ctx, gr, md); ctx.restore()
    if painted: [PT.particles(ctx, f, t) for f in sc.fx]
    elif sc.fx: RR.draw_fx(ctx, dict(fx=sc.fx), t)
    ctx.restore()
    if painted: PT.vignette(ctx)
    else: ctx.set_source_surface(overlay(md), 0, 0); ctx.paint()
    for tx in sc.txt:
        s_, t1, x, y, size, col, rot = (list(tx) + [None] * 7)[:7]; t2 = tx[7] if len(tx) > 7 else 99
        if t1 <= q < t2: S.sfx(ctx, s_, S.gx(x), y + (200 if S.WIDE else 0), size or 220, rot=(rot if rot is not None else -.08) + math.sin(t * 26) * .012, scale=pop(q - t1, .2), color=col or '#ffcd3a')
    if sc.t0 and q < .06: ctx.set_source_rgba(1, 1, 1, .4 * (1 - q / .06)); ctx.paint()
    for txt, key, a, b in caps:
        if a <= t < b: S.caption(ctx, txt, key, pop=.9 + .1 * min(1, (t - a) / .09)); break
def sound(kind):
    T = K.T; n = lambda d, s=1: np.random.default_rng(s).standard_normal(len(T(d)))
    if kind == 'step': t = T(.09); return np.sin(2 * np.pi * np.cumsum(150 + 160 * np.exp(-t * 70)) / K.SR) * np.exp(-t * 45) * .30
    if kind == 'boom': t = T(.8); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(50 + 140 * np.exp(-t * 22)) / K.SR)) * np.exp(-t * 5) * .5 + K.filt(n(.8), 700) * np.exp(-t * 7) * .25
    if kind == 'pop': t = T(.13); return np.sin(2 * np.pi * np.cumsum(260 + 2400 * t) / K.SR) * np.exp(-t * 24) * .30
    if kind == 'yoink': t = T(.3); return K.filt(np.sign(np.sin(2 * np.pi * np.cumsum(190 * 2 ** (t * 7)) / K.SR)), 1500) * np.exp(-t * 7) * .20
    if kind == 'slap': t = T(.16); return K.filt(n(.16), [700, 4200], 'band') * np.exp(-t * 38) * 1.1 + np.sin(2 * np.pi * 170 * t) * np.exp(-t * 40) * .3
    if kind == 'snip': t = T(.2); return K.filt(n(.2), [2200, 6000], 'band') * (np.exp(-t * 60) + np.exp(-np.clip(t - .09, 0, 9) * 60) * (t > .09)) * .5
    if kind == 'crash': t = T(.7); return K.filt(n(.7), [1200, 6500], 'band') * np.exp(-t * 8) * .4 + sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((1870, 14), (2630, 18), (1410, 11))) * .05
    if kind == 'splat': t = T(.25); return K.filt(n(.25), [150, 1500], 'band') * np.exp(-t * 20) * .9
    if kind == 'bell': t = T(1.1); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in ((392, 3, .16), (784, 5, .07), (1048, 7, .04)))
    if kind == 'knock': t = T(.4); return sum(np.sin(2 * np.pi * 210 * t) * np.exp(-np.clip(t - q, 0, 9) * 60) * (t >= q) for q in (0, .17)) * .4
    if kind == 'boing': t = T(.45); return np.sin(2 * np.pi * np.cumsum(170 + 60 * np.sin(2 * np.pi * 13 * t) * np.exp(-t * 6) + 80 * t) / K.SR) * np.exp(-t * 7) * .3
    if kind == 'down': t = T(.5); return np.sin(2 * np.pi * np.cumsum(520 * 2 ** (-t * 3.2)) / K.SR) * np.exp(-t * 3) * .16
    t = T(.35); return K.filt(n(.35), [500, 2600], 'band') * np.sin(np.pi * t / .35) ** 2 * .32
def find(num):
    p = f'{ROOT}tools/stories/{num}p.py'; pt = os.path.exists(p); script = glob.glob(f'{ROOT}comic/scripts/{num}-*.md')[0]; base = os.path.basename(script)[:-3]
    vid = f'{P_}xm/{num}p.mp4' if pt and os.path.exists(f'{P_}xm/{num}p.mp4') else f'{ROOT}comic/painted/{base}.mp4' if pt else f'{ROOT}comic/{base}.mp4'
    parts = f'{P_}xm/w{num}p/parts.npz' if pt else f'{P_}om/{num}/parts.npz'
    return script, p if pt else f'{ROOT}tools/stories/{num}.py', vid, parts, pt, base
def second_row(num, script, story, v):
    """When the second part of the story starts in the finished video (checked against its real voice track)."""
    f = f'{P_}op_{num}.json'
    if os.path.exists(f): return json.load(open(f))
    if not os.path.exists(f'{ROOT}tools/stories/{num}p.py') and int(num) < 189:   # the older comics were narrated with the older pacing
        wt = P_ + 'wt57/tools/hf'; code = "import sys,json,glob;sys.path.insert(0,'.');import render as R,voice as V;n,m,o,w=sys.argv[1:];_,rows=R.parse_script(glob.glob('../../comic/scripts/'+n+'-*.md')[0]);a,sp,ws=V.narrate([r['narr'] for r in rows],w,serious=m=='serious');import numpy as np;np.save(o+'.npy',np.asarray(a,np.float32));json.dump([float(sp[1][0]),[[x[0],float(x[1]),float(x[2]),int(x[3])] for x in ws if x[3]==0]],open(o,'w'))"
        subprocess.run([sys.executable, '-c', code, num, getattr(story, 'MOOD', 'playful'), f + '.t', f'{P_}om/{num}/tts'], cwd=wt, check=True); st, w = json.load(open(f + '.t')); a = np.load(f + '.t.npy'); n = min(len(a), len(v), 30 * V.SR)
        r = dict(start=st, speed=.94, match=round(float(np.corrcoef(np.abs(a[:n]), np.abs(v[:n]))[0, 1]), 3), last=w[-1][2], words=w); json.dump(r, open(f, 'w')); os.remove(f + '.t'); os.remove(f + '.t.npy'); return r
    meta, rows = RR.parse_script(script); mood = getattr(story, 'MOOD', 'playful'); base = [r['narr'] for r in rows]; wd = f'{P_}optts/{num}'; os.makedirs(wd, exist_ok=True); best = None
    if meta.get('hook'):
        ask = (rows[-1].get('question') or '').strip(); fol = 'Follow for more true history.' if mood == 'serious' else 'Like and follow for more true, weird history.'; full = base[:-1] + [base[-1] + ' ' + (ask[:1].upper() + ask[1:] + ' ' if ask else '') + fol]
        nar = lambda sp: V.narrate(full, wd, serious=mood == 'serious', speed=sp, tight=.55); a, sp_, w = nar(1.0); sp = round(max(.94, min(1.08, len(a) / V.SR / 60.9)), 2)
        if abs(sp - 1) >= .02: a, sp_, w = nar(sp)
    else: a, sp_, w = V.narrate(base, wd, serious=mood == 'serious'); sp = 1.0
    n = min(len(a), len(v), 30 * V.SR); c = float(np.corrcoef(np.abs(a[:n]), np.abs(v[:n]))[0, 1]); r = dict(start=float(sp_[1][0]), speed=sp, match=round(c, 3), last=float(w[[i for i, x in enumerate(w) if x[3] == 0][-1]][2]), words=[[x[0], float(x[1]), float(x[2]), int(x[3])] for x in w if x[3] == 0]); json.dump(r, open(f, 'w')); return r
def topline(num, script, out):
    """A short line that stays at the top after the opening, so people always know why they are watching."""
    m = re.search(r'\*\*Top line:\*\* (.*)', open(script, encoding='utf-8').read())
    if not m: return None
    b = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(b); t = m.group(1).strip().upper(); z = 58; w = S.text_width(c, t, z, 'Bangers') + 64; x0 = (W - w) / 2; r = 20
    for d, col in ((7, (.09, .07, .13, 1)), (0, (1, .97, .9, 1))):
        c.new_sub_path(); [c.arc(px, py, r + d, a0, a0 + math.pi / 2) for px, py, a0 in ((x0 + w - r, 78 + r, -math.pi / 2), (x0 + w - r, 156 - r, 0), (x0 + r, 156 - r, math.pi / 2), (x0 + r, 78 + r, math.pi))]; c.close_path(); c.set_source_rgba(*col); c.fill()
    S.text(c, t, W / 2, 137, z, '#1c1622', 'Bangers', stroke=0, shadow=False); b.flush(); b.write_to_png(out); return out
def build(num, out, test=False):
    for m in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/gags*.py')): importlib.import_module(os.path.basename(m)[:-3])
    g = dict(GAGS[num]); script, sp, vid, parts, painted, base = find(num); story = load_story(sp); cast = story.CAST if painted else make_cast(story.CAST); d = np.load(parts); v = d['voice'].astype(np.float32); fx = d['fx'].astype(np.float32); SR = V.SR; mood = getattr(story, 'MOOD', 'playful')
    r = second_row(num, script, story, v); assert r['match'] > .9, r; b0 = round((r['start'] - .1) * FPS) / FPS
    if g['line']:
        a, _, words = V.narrate([g['line']], f'{P_}optts/{num}n', serious=mood == 'serious', speed=1.0); le = words[-1][2]; a = a[:int((le + .12) * SR)]; q = v[np.abs(v) > .03]; a = a * np.sqrt((q ** 2).mean()) / np.sqrt((a[np.abs(a) > .03] ** 2).mean())
    else: words = [tuple(x) for x in r['words']]; le = r['last']; a = v[:int((le + .1) * SR)]
    tot = len(v) / SR; L = max(le + .28, g['end'] or 0, 60.8 - (tot - b0)); L = round(L * FPS) / FPS; g['L'] = L; i0 = int(b0 * SR); head = np.zeros(int(L * SR), np.float32); head[:len(a)] = a[:len(head)]
    v = np.concatenate([head, v[i0:]]); fx = np.concatenate([np.zeros(len(head), np.float32), fx[i0:]]); caps = RR.chunk_words(words); caps[-1] = (*caps[-1][:3], L)
    print(num, 'line', round(le, 2), 'opening', L, 'old', b0, 'total', round(len(v) / SR, 1), 'match', r['match'], flush=True); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); n = round(L * FPS)
    if test:
        ts = [i / 12 * L for i in range(12)]; ts[-1] = L - .1; th = []
        for t in ts: c = cairo.Context(surf); frame(c, g, story, cast, painted, t, caps); surf.flush(); th.append(Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((216, 384)))
        o = Image.new('RGB', (216 * 12, 384)); [o.paste(x, (i * 216, 0)) for i, x in enumerate(th)]; o.save(out); return
    tmp = f'{P_}opn{num}'; y = K.under(v, SR, 'feralsong', fx, level=.23, bass=.15)
    for t, kd in g['snd']: x = sound(kd); i = int(t * K.SR); q = min(len(x), len(y) - i); y[i:i + q] += x[:q, None] * .9
    sf.write(tmp + '.wav', y / max(1, np.abs(y).max() / .97), K.SR); total = len(v) / SR; br = int(9.25e6 * 8 / total / 1000 - 135)
    top = topline(num, script, tmp + 'top.png')
    enc = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', str(b0), '-i', vid, '-i', tmp + '.wav', *(['-i', top] if top else []), '-filter_complex', '[0:v]format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1' + (f"[v0];[v0][3:v]overlay=0:0:enable='gte(t,{L})',format=yuv420p[v]" if top else '[v]'), '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium']
    tail = ['-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '128k', '-t', f'{total:.2f}', '-movflags', '+faststart', out + '.part.mp4']
    p = subprocess.Popen(enc + ['-b:v', f'{br}k', '-maxrate', '2600k', '-bufsize', '4200k'] + tail, stdin=subprocess.PIPE)
    for i in range(n): c = cairo.Context(surf); frame(c, g, story, cast, painted, i / FPS, caps); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(out + '.part.mp4', out); os.remove(tmp + '.wav'); print(num, 'done', os.path.getsize(out), flush=True)
if __name__ == '__main__': import opens; opens.build(sys.argv[1], sys.argv[2], '--test' in sys.argv)
