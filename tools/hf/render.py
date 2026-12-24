"""Render a Historically Feral comic video from a script (comic/scripts/NN-*.md)
and a story file (tools/stories/NN.py).

usage: python3 render.py <script.md> <story.py> <out.mp4> [--preview]
"""
import sys, os, re, math, random, subprocess, importlib.util
import numpy as np
import cairo
import soundfile as sf
import draw as D
import scene as S
import voice as V
import music as M

W, H, FPS = S.W, S.H, 30
STOP = set('the a an and or but of to in on at for with from by as is are was were be been it its it\'s that this these those he she they them his her their you your we our i my so just then than there here into out up down over about all some what when who how not no yes do did does had has have'.split())

# ---------------------------------------------------------------- script parsing
def parse_script(path):
    rows = []
    meta = {}
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'- \*\*(\w[\w ]*):\*\* (.*)', ln.strip())
        if m: meta[m.group(1).lower()] = m.group(2)
        if not ln.startswith('| ') or ln.startswith('| Time') or ln.startswith('|---'):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split(' | ')]
        if len(cells) < 3: continue
        onscreen, narr = cells[1], cells[2]
        narr = narr.strip().strip('"').strip()
        def grab(label):
            mm = re.search(label + r':\s*\*\*"?(.+?)"?\*\*', onscreen)
            return mm.group(1) if mm else None
        rows.append(dict(narr=narr, tag=grab('Tag'), sfx=grab('SFX'), bubble=grab('Speech bubble'),
                         big=grab('Big text'), question=grab('On screen'), see=onscreen))
    return meta, rows

def load_story(path):
    spec_ = importlib.util.spec_from_file_location('story', path)
    mod = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(mod)
    return mod

# ---------------------------------------------------------------- cast
def make_cast(castdef):
    cast = {}
    for cid, (sp, kw) in castdef.items():
        kw = dict(kw)
        sover = {k: kw.pop(k) for k in list(kw) if k in ('fur', 'light', 'hair', 'eye', 'nose', 'hairstyle', 'cheekc', 'snoutc', 'mustc', 'earcolor', 'lashes', 'scar', 'maskc', 'face', 'tailc', 'ears', 'snout', 'pawc', 'beakc', 'browc')}
        cast[cid] = (D.spec(sp, **sover), kw)
    return cast

def parse_char(tok):
    p = tok.split(':')
    d = dict(id=p[0], expr=p[1] if len(p) > 1 and p[1] else 'neutral', pose=p[2] if len(p) > 2 and p[2] else 'down',
             hold=p[3] if len(p) > 3 and p[3] else None, face=p[4] if len(p) > 4 and p[4] else None)
    return d

# ---------------------------------------------------------------- backgrounds
def draw_bg(ctx, row, t, mood_default):
    bg = row.get('bg', 'sky:day:grass')
    parts = bg.split(':')
    kind = parts[0]
    mood = row.get('mood') or (parts[1] if kind == 'sky' and len(parts) > 1 else mood_default)
    if kind == 'sky':
        top, bot = S.SKY.get(mood, S.SKY['day'])
        S.grad(ctx, top, bot, 0, H * 0.7)
        layers = parts[2:]
        gy = H * 0.64
        if mood == 'night': S.stars(ctx)
        if 'moon' in layers: S.prop(ctx, 'moon', 800, 330, 0.9)
        if 'sun' in layers: S.prop(ctx, 'sun', 820, 360, 1.0)
        if mood in ('day', 'sunset', 'dusk', 'snow') and 'noclouds' not in layers:
            S.clouds(ctx, t, seed=len(bg), tint='#ffffff' if mood != 'sunset' else '#f8d0b0', y1=600)
        if 'snowmountains' in layers: S.mountains(ctx, gy, '#9aa8b8', snowcap=True)
        if 'mountains' in layers: S.mountains(ctx, gy, '#7e9a7a' if mood == 'day' else '#5a5070')
        if 'volcano' in layers: S.mountains(ctx, gy, '#7a7088', volcano=True)
        if 'volcanosmoke' in layers: S.mountains(ctx, gy, '#6a6070', volcano=True, smoke=1.0)
        if 'hills' in layers: S.hills(ctx, gy, '#9cc98a' if mood == 'day' else '#5a7060')
        for st in ('euro', 'roman', 'asia', 'modern'):
            if st in layers: S.buildings(ctx, gy + 10, st, seed=len(bg), mood=mood)
        ground = next((g for g in ('grass', 'sand', 'snow', 'sea', 'street', 'mud', 'ice', 'floor') if g in layers), 'grass')
        S.ground(ctx, ground, gy, mood)
        if 'trees' in layers: S.trees(ctx, gy + 30, 'round', mood=mood)
        if 'pines' in layers: S.trees(ctx, gy + 30, 'pine', mood=mood)
        if 'palms' in layers: S.trees(ctx, gy + 30, 'palm', mood=mood)
        if 'jungle' in layers:
            S.trees(ctx, gy + 30, 'jungle', n=9, mood=mood)
    elif kind == 'room':
        wall = '#' + parts[1] if len(parts) > 1 and parts[1] else '#c9a27a'
        floor = parts[2] if len(parts) > 2 and parts[2] else 'floor'
        feats = parts[3].split(',') if len(parts) > 3 and parts[3] else ()
        S.interior(ctx, wall, floor, row.get('mood', 'day'), feats)
    elif kind == 'map':
        S.map_bg(ctx, labels=row.get('labels', ()), pin=row.get('pin'), route=row.get('route'), t=t,
                 shape=parts[1] if len(parts) > 1 else 'coast', seed=len(row.get('labels', ())) + 1)
    elif kind == 'burst':
        c = parts[1] if len(parts) > 1 else 'gold'
        pal = {'gold': ('#f9cd69', '#f1b53a'), 'red': ('#d9534f', '#b8323a'), 'blue': ('#8bc8e4', '#5aa0cc'), 'night': ('#3d3650', '#2a2638'), 'sunset': ('#f5c08a', '#e4886c'), 'green': ('#a8d8a0', '#7fbf6a')}[c]
        S.sunburst(ctx, *pal, rot=t * 0.05)
    elif kind == 'plain':
        S.grad(ctx, '#' + parts[1], '#' + (parts[2] if len(parts) > 2 else parts[1]))
    elif kind == 'speed':
        c = parts[1] if len(parts) > 1 else 'e4886c'
        ctx.set_source_rgb(*D.hexc('#' + c)); ctx.paint()
        rnd = random.Random(4)
        for i in range(40):
            a = rnd.uniform(0, 2 * math.pi)
            ctx.move_to(W / 2 + math.cos(a) * 380, H * 0.45 + math.sin(a) * 380)
            ctx.line_to(W / 2 + math.cos(a) * 1600, H * 0.45 + math.sin(a) * 1600)
            ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(rnd.uniform(6, 18)); ctx.stroke()

def draw_props(ctx, row, t, front=False):
    for pr in row.get('props', ()):
        kind, x, y, s = pr[0], pr[1], pr[2], pr[3] if len(pr) > 3 else 1.0
        opt = pr[4] if len(pr) > 4 else None
        isfront = len(pr) > 5 and pr[5]
        if bool(isfront) != front: continue
        S.prop(ctx, kind, x, y, s, t, opt=opt)
    if not front:
        for q in row.get('quads', ()):
            kind, x, y, s, c = q[:5]; flip = len(q) > 5 and q[5]
            ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
            D.draw_quadruped(ctx, kind, c, blink=False)
            ctx.restore()
        for b in row.get('birds', ()):
            kind, x, y, s = b[:4]; flip = len(b) > 4 and b[4]
            ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
            D.draw_bird(ctx, kind); ctx.restore()

def draw_fx(ctx, row, t):
    for f in row.get('fx', ()):
        if f == 'snow': S.prop(ctx, 'snowfall', 0, 0, 1, t)
        elif f == 'rain': S.prop(ctx, 'rain', 0, 0, 1, t)
        elif f == 'stink': S.prop(ctx, 'stink', 560, 900, 1.2, t)
        elif f == 'notes': S.prop(ctx, 'notes', 560, 700, 1.2, t)
        elif f == 'sparkles': S.prop(ctx, 'sparkles', 540, 800, 1.3, t)
        elif f == 'fire': S.prop(ctx, 'fire', 540, 1250, 2.0, t)
        elif f == 'dark':
            ctx.set_source_rgba(0.08, 0.06, 0.16, 0.42); ctx.paint()
        elif f == 'red':
            ctx.set_source_rgba(0.9, 0.2, 0.1, 0.18); ctx.paint()
        elif f == 'sepia':
            ctx.set_source_rgba(0.85, 0.65, 0.4, 0.22); ctx.paint()
        elif f == 'flash':
            a = max(0, 1 - t * 2.5)
            ctx.set_source_rgba(1, 1, 0.9, a * 0.85); ctx.paint()

# ---------------------------------------------------------------- characters
def layout(nchars, shot):
    if shot == 'c':
        return [(W * 0.44, H * 0.53, 1.9)]
    if shot == 'x':
        return [(W * 0.56, H * 0.53, 1.9)]
    if shot == 't':
        return [(W * 0.3, H * 0.5, 1.45), (W * 0.74, H * 0.5, 1.45)]
    if nchars <= 1: return [(W * 0.5, H * 0.5, 1.4)]
    if nchars == 2: return [(W * 0.29, H * 0.52, 1.12), (W * 0.73, H * 0.52, 1.12)]
    if nchars == 3: return [(W * 0.19, H * 0.55, 0.9), (W * 0.5, H * 0.53, 0.9), (W * 0.81, H * 0.55, 0.9)]
    xs = np.linspace(0.13, 0.87, nchars)
    return [(W * x, H * (0.57 if i % 2 else 0.55), 0.74) for i, x in enumerate(xs)]

def draw_chars(ctx, cast, chars, shot, blink, t, sil=False, lower=0):
    if shot == 'p' or not chars: return []
    if shot == 'c': sel = [chars[0]]
    elif shot == 'x': sel = [chars[1] if len(chars) > 1 else chars[0]]
    elif shot == 't': sel = chars[:2]
    else: sel = chars
    pos = layout(len(sel), shot)
    if lower: pos = [(x, y + lower, s) for (x, y, s) in pos]
    heads = []
    for i, (c, (x, y, s)) in enumerate(zip(sel, pos)):
        sp, kw = cast[c['id']]
        face = c['face']
        flip = (face == 'L') if face else (x > W * 0.55 and shot != 'c')
        if shot == 'x' and not face: flip = True
        if shot == 'c' and not face: flip = False
        ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
        b = 0.5 + 0.5 * math.sin(t * 2.2 + i)
        kw2 = dict(kw); kw2['expr'] = c['expr']; kw2['pose'] = c['pose']
        if c['hold']: kw2['hold'] = c['hold']
        if sil:
            # silhouette for 'shadow' rows
            pass
        D.draw_character(ctx, sp, blink=blink, breathe=b, **kw2)
        ctx.restore()
        heads.append((x + (90 if not flip else -90) * s, y - 260 * s, s, flip))
    return heads

# ---------------------------------------------------------------- captions
def chunk_words(words):
    chunks = []; cur = []
    for w in words:
        cur.append(w)
        end = re.search(r'[.,!?;:]$', w[0]) is not None
        if len(cur) >= 4 or (end and len(cur) >= 1) or (len(cur) >= 3 and len(w[0]) > 7):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    out = []
    for ch in chunks:
        txt = [w[0] for w in ch]
        cand = [(i, re.sub(r'[^\w\'-]', '', x)) for i, x in enumerate(txt)]
        score = []
        for i, x in cand:
            sc = len(x)
            if x.lower() in STOP: sc -= 10
            if re.search(r'\d', x): sc += 6
            if x[:1].isupper() and i > 0: sc += 3
            score.append((sc, i))
        key = max(score)[1] if score and max(score)[0] >= 4 else -1
        out.append((txt, key, ch[0][1], ch[-1][2]))
    # extend each chunk to the next one's start so captions don't flicker
    res = []
    for i, (txt, key, a, b) in enumerate(out):
        nb = out[i + 1][2] if i + 1 < len(out) else b + 0.6
        res.append((txt, key, a, min(nb, b + 0.7)))
    return res

def pop(t, dur=0.22):
    if t < 0: return 0
    if t > dur: return 1
    x = t / dur
    return 1 + 0.25 * math.sin(x * math.pi) - (1 - x) * 1.0 * (1 - x)

# ---------------------------------------------------------------- main render
def build_timeline(story, rows, spans, total):
    shots = []
    for ri, (row, (a, b)) in enumerate(zip(story.ROWS, spans)):
        b2 = spans[ri + 1][0] if ri + 1 < len(spans) else total
        d = b2 - a
        chars = [parse_char(x) for x in row.get('chars', ())]
        pat = row.get('shots')
        if not pat:
            n = max(1, round(d / 3.3))
            if row.get('bg', '').startswith(('map', 'burst')) and not chars: pat = 'p' * n
            elif not chars: pat = 'p' * n
            elif len(chars) == 1: pat = ('wc' * 4)[:n]
            else: pat = ('wcxt' * 3)[:n]
        n = len(pat)
        for k, sh in enumerate(pat):
            s0 = a + d * k / n; s1 = a + d * (k + 1) / n
            if ri == 0 and k == 0: s0 = 0
            shots.append(dict(row=ri, kind=sh, t0=s0, t1=s1, chars=chars, idx=k))
    return shots

def camera_for(shot, rnd):
    kind = shot['kind']
    mode = rnd.choice(['in', 'in', 'out', 'panl', 'panr'])
    if kind in ('c', 'x'): mode = rnd.choice(['in', 'in', 'out'])
    return mode

def apply_camera(ctx, mode, u, focus=(W / 2, H * 0.45)):
    fx, fy = focus
    if mode == 'in': z = 1.0 + 0.07 * u; cx, cy = W / 2 + (fx - W / 2) * 0.3 * u, H / 2 + (fy - H / 2) * 0.3 * u
    elif mode == 'out': z = 1.08 - 0.07 * u; cx, cy = W / 2, H / 2
    elif mode == 'panl': z = 1.1; cx, cy = W / 2 + 40 - 80 * u, H / 2
    elif mode == 'panr': z = 1.1; cx, cy = W / 2 - 40 + 80 * u, H / 2
    else: z = 1.0; cx, cy = W / 2, H / 2
    ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)

def render(script_md, story_py, out_mp4, preview=False, workdir='/tmp/hfwork'):
    meta, rows = parse_script(script_md)
    story = load_story(story_py)
    assert len(story.ROWS) == len(rows), (len(story.ROWS), len(rows))
    cast = make_cast(story.CAST)
    os.makedirs(workdir, exist_ok=True)
    audio, spans, words = V.narrate([r['narr'] for r in rows], os.path.join(workdir, 'tts'))
    end_hold = 2.6
    total = len(audio) / V.SR + end_hold
    if total < 62:
        end_hold += 62 - total; total = 62
    audio = np.concatenate([audio, np.zeros(int(end_hold * V.SR), np.float32)])
    total = len(audio) / V.SR
    mus = M.make(getattr(story, 'MOOD', 'playful'), total, seed=len(meta.get('title', '')))
    # quieter music under the last line
    if len(spans) > 1:
        a0 = int(spans[-1][0] * V.SR); a1 = int(spans[-1][1] * V.SR)
        env = np.ones(len(mus), np.float32); env[a0:a1] = 0.45
        mus = mus * env
    if len(mus) < len(audio): mus = np.concatenate([mus, np.zeros(len(audio) - len(mus), np.float32)])
    mix = audio * 0.92 + mus[:len(audio)]
    mix = mix / max(1.0, np.abs(mix).max() / 0.97)
    wav = os.path.join(workdir, 'mix.wav'); sf.write(wav, mix, V.SR)
    shots = build_timeline(story, rows, spans, total)
    caps = chunk_words(words)
    rnd = random.Random(7)
    for sh in shots: sh['cam'] = camera_for(sh, rnd)
    nframes = int(total * FPS)
    if preview:
        frames = set(int(((sh['t0'] + sh['t1']) / 2) * FPS) for sh in shots)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
           '-shortest', '-movflags', '+faststart', out_mp4]
    proc = None if preview else subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cache = {}
    def layer(sh, blink):
        key = (id(sh), blink)
        if key in cache: return cache[key]
        for k in [k for k in cache if k[0] != id(sh)]: del cache[k]
        row = story.ROWS[sh['row']]
        bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(bg)
        if sh['kind'] in ('c', 'x', 't'):
            # zoomed background behind close shots
            c.save(); c.translate(W / 2, H * 0.4); c.scale(1.35, 1.35); c.translate(-W / 2, -H * 0.4)
            draw_bg(c, row, 0.0, getattr(story, 'MOOD_BG', 'day'))
            c.restore()
        else:
            draw_bg(c, row, 0.0, 'day')
            draw_props(c, row, 0.0)
        heads = draw_chars(c, cast, sh['chars'], sh['kind'], blink, 0.0, lower=row.get('lower', 260 if rows[sh['row']]['big'] else 0))
        if sh['kind'] not in ('c', 'x', 't'):
            draw_props(c, row, 0.0, front=True)
        cache[key] = (bg, heads)
        return cache[key]
    shot_i = 0
    out_preview = []
    for fi in range(nframes):
        t = fi / FPS
        while shot_i + 1 < len(shots) and t >= shots[shot_i + 1]['t0']: shot_i += 1
        sh = shots[shot_i]
        if preview and fi not in frames: continue
        row = story.ROWS[sh['row']]; rd = rows[sh['row']]
        ts = t - sh['t0']; u = min(1, ts / max(0.1, sh['t1'] - sh['t0']))
        blink = (int((t + sh['row'] * 0.7) * 10) % 37) in (0, 1)
        animated = row.get('animate', False) or row.get('bg', '').startswith(('map', 'burst')) or row.get('fx') or row.get('props_anim')
        bgsurf, heads = layer(sh, blink)
        ctx = cairo.Context(surf)
        ctx.save()
        apply_camera(ctx, sh['cam'], u, heads[0][:2] if heads else (W / 2, H * 0.45))
        if sh['kind'] == 'q':
            fx_, fy_ = row.get('focus', (W / 2, H * 0.55)); ctx.translate(fx_, fy_); ctx.scale(1.45, 1.45); ctx.translate(-fx_, -fy_)
        if animated and sh['kind'] not in ('c', 'x', 't'):
            draw_bg(ctx, row, ts, 'day'); draw_props(ctx, row, ts)
            draw_chars(ctx, cast, sh['chars'], sh['kind'], blink, t, lower=row.get('lower', 260 if rd['big'] else 0))
            draw_props(ctx, row, ts, front=True)
        else:
            ctx.set_source_surface(bgsurf, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint()
        draw_fx(ctx, row, ts)
        ctx.restore()
        # overlays (not moved by the camera)
        rs, re_ = spans[sh['row']][0], (spans[sh['row'] + 1][0] if sh['row'] + 1 < len(spans) else total)
        tr = t - rs
        if rd['tag'] and not rd['big']:
            S.tag(ctx, rd['tag'], W / 2, 250, scale=pop(tr - 0.15), rot=-0.045)
        if rd['sfx'] and tr < 2.2:
            sx = W * (0.7 if sh['row'] % 2 else 0.3)
            S.sfx(ctx, rd['sfx'], sx, 470 if rd['tag'] else 330, 170, rot=-0.12 if sh['row'] % 2 else 0.1, scale=pop(tr - 0.05), gold=sh['row'] % 3 == 1)
        if rd['big']:
            S.bigtext(ctx, rd['big'], 250, 150, scale=pop(tr - 0.2))
        if rd['bubble'] and heads and sh['kind'] in ('c', 'x', 't', 'w') and tr > 0.4:
            hx, hy, hs, flip = heads[0]
            bx = W * 0.5; by = 520 if not rd['tag'] else 640
            S.bubble(ctx, rd['bubble'], bx, by, hx, hy - 40, scale=pop(tr - 0.4))
        if sh['row'] == len(rows) - 1 and rd['question']:
            last_end = spans[-1][1]
            qt = t - (last_end - 1.2)
            if qt > 0:
                S.tag(ctx, rd['question'], W / 2, 330, size=66, rot=0.0, scale=pop(qt), fill='#ffffff')
        for (txt, key, a, b) in caps:
            if a <= t < b:
                S.caption(ctx, txt, key); break
        surf.flush()
        if preview:
            out_preview.append((t, fi))
            fn = os.path.join(workdir, f'pv_{fi:05d}.png'); surf.write_to_png(fn)
        else:
            proc.stdin.write(bytes(surf.get_data()))
    if proc:
        proc.stdin.close(); proc.wait()
    return total, out_preview

if __name__ == '__main__':
    a = sys.argv[1:]
    pv = '--preview' in a
    a = [x for x in a if x != '--preview']
    wd = os.environ.get('HF_WORK', '/tmp/hfwork_' + os.path.basename(a[2]).split('.')[0])
    tot, pvs = render(a[0], a[1], a[2], preview=pv, workdir=wd)
    print('seconds', round(tot, 1), 'preview frames', len(pvs))
