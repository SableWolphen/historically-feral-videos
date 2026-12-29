"""Long widescreen countdown videos for YouTube, drawn fresh at 1920x1080 from the comic stories.
usage: HF_WIDE=1 python3 long.py part KEY out.mp4 [--preview]     (settings in ../long/NAME.py, HF_LONG=NAME)"""
import os, sys, re, glob, math, json, importlib, subprocess, numpy as np, cairo, soundfile as sf
from paths import root_string
assert os.environ.get('HF_WIDE')
import render as RR, scene as S, opens as OP, maps as MP, tracks as K, voice as V, music as M
from render import W, H, FPS, pop, Image, ImageFilter
Y0, VH = 230, 1350; k_ = 1080 / VH; DX = (W - 1080) / 2; ROOT = root_string()
def surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); s.set_device_scale(k_, k_); s.set_device_offset(0, -Y0 * k_); return s
def layout(n, shot):
    q = {'c': [(.45, 1300, 1.2, 1)], 'x': [(.55, 1300, 1.2, -1)], 't': [(.22, 1290, .98, 1), (.78, 1290, .98, -1)]}.get(shot) or ([(.47, 1240, 1., 1)] if n <= 1 else [(.25, 1230, .88, 1), (.76, 1230, .88, -1)] if n == 2 else [(.47, 1330, .9, 1), (.10, 1180, .8, 1), (.92, 1180, .8, -1)] if n == 3 else [(.27, 1330, .8, 1), (.74, 1330, .8, -1), (.0, 1160, .7, 1), (1., 1160, .7, -1)])
    return [(S.gx(x), y, s, f) for x, y, s, f in q]
RR.layout = layout
_bg = RR.draw_bg
def draw_bg(ctx, row, t, layer='all'):
    _bg(ctx, row, t); p = row.get('bg', '')
    if p.startswith('room') and 'fireplace' not in p and 'clock' not in p:   # furnish the right half of a wide room too
        ctx.save(); ctx.rectangle(W / 2, -H, W * 2, H * 3); ctx.clip(); ctx.translate(W, 0); ctx.scale(-1, 1); _bg(ctx, row, t); ctx.restore()
RR.draw_bg = draw_bg
def load(n):
    for m in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'gags*.py'))): importlib.import_module(os.path.basename(m)[:-3])
    sc = glob.glob(f'{ROOT}comic/scripts/{n}-*.md')[0]; meta, rows = RR.parse_script(sc); st = RR.load_story(f'{ROOT}tools/stories/{n}.py'); return rows, st, RR.make_cast(st.CAST), dict(OP.GAGS[n])
GRADE = [None]   # creepy.grade when a script says CREEPY: yes
def paint_row(ctx, n, row, rd, sh, cast, gm, ri, t, tr, ts, u, cache, mood):
    bg = row.get('bg', ''); k = sh['kind']; close = k in 'cxt'; low = (90 if rd['bubble'] or rd['big'] else 0) if not close else 40
    if ri in gm: gm[ri].paint(ctx, tr, S.text, S.text_width)
    else:
        ctx.save(); RR.camera(ctx, sh['cam'], u, .45)
        if close: ctx.translate(W / 2, H * .5); ctx.scale(1.2, 1.2); ctx.translate(-W / 2, -H * .5)
        soft = 0 if not sh['chars'] or k in 'pq' or bg.startswith(('burst', 'speed')) else 2 if close else 1
        live = bg.startswith(('burst', 'speed')) or 'cloudsea' in bg or 'fireplace' in bg or 'clock' in bg or 'volcanosmoke' in bg or 'sea' in bg.split(':')
        if live and not soft: RR.draw_bg(ctx, row, tr)
        else:
            key = (ri, soft, int(tr * 10) if live else 0)
            if key not in cache:
                if len(cache) > 3: cache.clear()
                q = .5; b = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * 1.2 * q), int(H * 1.2 * q)) if live or soft == 2 else cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * 1.2), int(H * 1.2)); q = b.get_width() / (W * 1.2)
                c = cairo.Context(b); c.scale(q, q); c.translate(W * .1, H * .1); RR.draw_bg(c, row, tr if live else 1.0); b.flush()
                if soft: im = Image.frombuffer('RGBA', (b.get_width(), b.get_height()), bytes(b.get_data()), 'raw', 'RGBA', 0, 1).filter(ImageFilter.GaussianBlur((7 if soft == 2 else 2.5) * q)); b = cairo.ImageSurface.create_for_data(bytearray(im.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height)
                cache[key] = (b, q)
            b, q = cache[key]; ctx.translate(-W * .1, -H * .1); ctx.scale(1 / q, 1 / q); ctx.set_source_surface(b, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint()
        ctx.restore()
        sets = [p for p in row.get('props', ()) if p[0] in ('planks', 'labwall', 'barback', 'bazaar')]
        if close and sets:   # the walls stay behind the character in a close-up too
            ctx.save(); RR.camera(ctx, sh['cam'], u, .45); ctx.translate(W / 2, H * .5); ctx.scale(1.2, 1.2); ctx.translate(-W / 2 + DX, -H * .5); RR.draw_props(ctx, cast, dict(row, props=sets), tr, False); ctx.restore()
        if close and sets and row.get('mood') == 'night': ctx.set_source_rgba(.09, .06, .26, .40); ctx.paint()
        ctx.save(); RR.camera(ctx, sh['cam'], u, 1.0)
        if k == 'q': fx, fy = row.get('focus', (540, H * .55)); ctx.translate(W / 2, H * .5); ctx.scale(1.4, 1.4); ctx.translate(-fx - DX, -fy)
        def props(front): ctx.save(); ctx.translate(DX, 0); RR.draw_props(ctx, cast, row, tr, front); ctx.restore()
        if not close:
            props(False)
            if sets and row.get('mood') == 'night': ctx.set_source_rgba(.09, .06, .26, .40); ctx.paint()
        heads = []
        if sh['chars'] and k not in 'pq':
            ctx.push_group(); heads = RR.draw_chars(ctx, cast, sh['chars'], k, t, ts, sh['first'], low); g = ctx.pop_group()
            ctx.save(); ctx.translate(-22, 14); ctx.set_source_rgba(.08, .03, .16, .30); ctx.mask(g); ctx.restore(); ctx.set_source(g); ctx.paint(); RR.light_chars(ctx, g, RR.mood_of(row, mood))
        if not close: props(True)
        for f in row.get('fx', ()):
            ctx.save()
            if f in ('stink', 'sparkles'): ctx.translate(DX, 0)
            RR.draw_fx(ctx, dict(row, fx=[f]), tr); ctx.restore()
        ctx.restore(); md = RR.mood_of(row)
        if bg.startswith(('sky', 'burst')): RR.motes(ctx, md, t)
        ctx.set_source_surface(RR.overlay(md), 0, 0); ctx.paint()
        if GRADE[0]: GRADE[0](ctx, t, W, H)
        if rd['bubble'] and heads and tr > .4:
            who = row.get('bubble_char'); h = next((h for h in heads if h[4] == who), heads[0] if not who else None)
            if h: S.bubble(ctx, rd['bubble'], h[0] + (330 if h[0] < W / 2 + 1 else -330), 560, h[0], h[1] + 40, scale=pop(tr - .4))
        if row.get('say') and tr > .5 and k == 'w':
            wd, bx, by, tx, ty_ = row['say']; S.bubble(ctx, wd if int(t * 3) % 2 else wd[::-1], bx + DX, max(by, 420), tx + DX, ty_, size=96, scale=pop(tr - .5) * (1 + .04 * math.sin(t * 14)))
    flip = 1 if ri % 2 else -1
    if rd['tag']: S.tag(ctx, rd['tag'], W / 2, 350, scale=pop(tr - .15), rot=-.03 * flip, fill=('#ffcd3a', '#8fe0a0', '#ffcd3a', '#ff8f78')[ri % 4])
    if rd['sfx'] and tr < 2.8: S.sfx(ctx, rd['sfx'], W / 2 + 620 * flip, 640 if rd['tag'] else 480, 200, rot=-.07 * flip + math.sin(t * 24) * .012, scale=pop(tr - .05), color=S.SFXC[ri % 6])
    if rd['big']: S.bigtext(ctx, rd['big'], 600 if rd['tag'] else 510, scale=pop(tr - .2))
def capt(ctx, caps, t):
    for txt, key, a, b in caps:
        if a <= t < b: S.caption(ctx, txt, key, y=1492, pop=.9 + .1 * min(1, (t - a) / .09)); break
def card(ctx, num, title, t, L, col):
    ctx.identity_matrix(); S.sunburst(ctx, *col, rot=t * .15); ctx.set_source_surface(RR.overlay('day'), 0, 0); ctx.paint()
    S.bigtext(ctx, f'#{num}', 860, size=560, scale=pop(t - .02, .22) * (1 + .02 * math.sin(t * 7)), rot=-.05); S.tag(ctx, title, W / 2, 1180, size=170, scale=1.55 * pop(t - .45), rot=.02, fill='#ffffff')
def encode(out, nfr, draw, voice, fx, extra=(), song=None):
    y = K.under(voice, V.SR, 'feralsong', fx, level=.2, bass=.13)
    if song:   # the theme only plays over the number card and the cartoon intro, then fades out so the story is just the voice
        z = K.under(voice, V.SR, 'feralsong', fx, level=0, bass=0); n = min(len(y), len(z)); y, z = y[:n], z[:n]; e = np.clip(1 - (np.arange(n) / K.SR - song) / 1.6, 0, 1)[:, None]; y = y * e + z * (1 - e)
    y = y + K.filt(np.random.default_rng(3).standard_normal(len(y)), 900)[:, None] * .0035   # a touch of room tone, so pauses are never dead silent
    for t, kd in extra: x = OP.sound(kd); i = int(t * K.SR); q = min(len(x), len(y) - i); y[i:i + q] += x[:q, None] * .8
    wav = out + '.wav'; sf.write(wav, y / max(1, np.abs(y).max() / .97), K.SR); surf = surface()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1920x1080', '-r', '30', '-i', '-', '-i', wav, '-t', f'{nfr / 30:.4f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-video_track_timescale', '15360', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2', '-f', 'mov', out + '.part'], stdin=subprocess.PIPE)
    for i in range(nfr): c = cairo.Context(surf); c.identity_matrix(); draw(c, i / 30); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(out + '.part', out); os.remove(wav)
def stills(out, ts, draw):
    surf = surface(); th = []
    for t in ts: c = cairo.Context(surf); c.identity_matrix(); draw(c, t); surf.flush(); th.append(Image.frombuffer('RGBA', (1920, 1080), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((480, 270)))
    o = Image.new('RGB', (480 * 5, 270 * math.ceil(len(th) / 5))); [o.paste(x, (i % 5 * 480, i // 5 * 270)) for i, x in enumerate(th)]; o.save(out)
def chapter(cfg, idx, out, prev):
    num, n, title, say, *kw = cfg.CHAPTERS[idx]; kw = kw[0] if kw else {}; MP.YEAR = 0; rows, st, cast, g = load(n); fix = kw.get('fix', {}); mood = getattr(st, 'MOOD', 'playful')
    nar = [say, g['line'] or rows[0]['narr']] + [fix.get(i, r['narr']) for i, r in enumerate(rows) if i]
    a, sp, words = V.narrate(nar, f'{cfg.WORK}/tts', speed=.98, tight=.75); a = np.concatenate([a, np.zeros(int(.55 * V.SR), np.float32)]); total = len(a) / V.SR; nfr = int(total * FPS); T1 = sp[1][0] - .1; T2 = sp[2][0] - .1; g['L'] = T2 - T1
    if g['scenes'][-1].t0 > g['L'] - .8:   # intro line got shorter or longer: keep the gag beats inside it
        raise SystemExit(f'{n}: gag too long {g["L"]}')
    caps = RR.chunk_words([w for w in words if w[3]]); rows = [None] + rows; story_rows = [None] + list(st.ROWS); spans = sp
    shots = []
    class St: ROWS = st.ROWS[1:]
    sh_ = RR.timeline(St, rows[2:], [(s - T2, e - T2) for s, e in spans[2:]], total - T2, 2.8)
    for s in sh_: s.update(t0=s['t0'] + T2, t1=s['t1'] + T2, row=s['row'] + 1); shots.append(s)
    gm = {ri: MP.GeoMap(v) for ri, v in MP.MAPS.get(n, {}).items() if st.ROWS[ri].get('bg', '').startswith('map')}; cache = {}
    cues = [(s['t0'], 'whoosh' if s['first'] else 'tick') for s in shots] + [(spans[i + 1][0] + .12, 'pop') for i, r in enumerate(rows[1:]) if i and (r['tag'] or r['sfx'] or r['big'] or r['bubble'])]
    fx = np.zeros(len(a), np.float32); rng = np.random.default_rng(int(n))
    for t, kd in cues: c = M.cue(kd, rng); i = int(max(0, t - (.1 if kd == 'whoosh' else 0)) * V.SR); c = c[:max(0, len(a) - i)]; fx[i:i + len(c)] += c
    col = [('#ffd75e', '#f6bc3c'), ('#9ad4ea', '#6fb8d8'), ('#aedda4', '#86c480'), ('#f7a08a', '#ec7c68')][idx % 4]
    def draw(c, t):
        if t < T1: card(c, num, title, t, T1, col)
        elif t < T2: OP.frame(c, g, st, cast, False, t - T1, []); c.identity_matrix()
        else:
            s = [s for s in shots if s['t0'] <= t + 1e-6][-1]; ri = s['row']; tr = t - (spans[ri + 1][0] - .1); ts = t - s['t0']
            paint_row(c, n, st.ROWS[ri], rows[ri + 1], s, cast, gm, ri, t, tr, ts, min(1, ts / max(.1, s['t1'] - s['t0'])), cache, mood); c.identity_matrix()
        if t > T1: capt(c, caps, t)
    print(num, n, 'seconds', round(total, 1), flush=True)
    if prev: return stills(out, [T1 * .8, T1 + g['L'] * .3, T1 + g['L'] * .8] + [s['t0'] + min(1.4, (s['t1'] - s['t0']) * .7) for s in shots], draw)
    encode(out, nfr, draw, a, fx, [(.05, 'boom'), (.5, 'pop')] + [(T1 + t, kd) for t, kd in g['snd'] if t < g['L']], song=T2 - .8)
def teaser(cfg, out, prev):
    """Cold open and goodbye: spoken lines, each over one of the gags."""
    key = 'OPEN' if 'open' in os.path.basename(out) else 'END'; L = getattr(cfg, key); a, sp, words = V.narrate([x[0] for x in L], f'{cfg.WORK}/tts', speed=.98, tight=.75); a = np.concatenate([a, np.zeros(int((.35 if key == 'OPEN' else 4.5) * V.SR), np.float32)]); total = len(a) / V.SR
    caps = RR.chunk_words(words); ld = {x[1]: load(x[1]) for x in L if x[1]}; snd = []
    for i, x in enumerate(L):
        if x[1]: snd += [(sp[i][0] + t, k) for t, k in ld[x[1]][3]['snd'] if t < sp[i][1] - sp[i][0]]
    def draw(c, t):
        i = max(j for j in range(len(L)) if sp[j][0] - .1 <= t or j == 0); q = t - (sp[i][0] - .1 if i else 0); x = L[i]
        if x[1]: rows, st, cast, g = ld[x[1]]; g['L'] = (sp[i + 1][0] if i + 1 < len(L) else total) - sp[i][0]; OP.frame(c, g, st, cast, False, q, []); c.identity_matrix()
        else:
            S.sunburst(c, '#ffd75e', '#f6bc3c', rot=t * .15); c.set_source_surface(RR.overlay('day'), 0, 0); c.paint()
            if x[2]: S.bigtext(c, x[2], x[3], size=x[4], scale=pop(q, .24))
        if key == 'END' and i == len(L) - 1: S.like_follow(c, W / 2, 1180, q - .3)
        capt(c, caps, t)
    print(key, 'seconds', round(total, 1), flush=True)
    if prev: return stills(out, [total * (i + .5) / 10 for i in range(10)], draw)
    encode(out, int(total * 30), draw, a, np.zeros(len(a), np.float32), snd)
if __name__ == '__main__':
    cfg = RR.load_story(f"{ROOT}tools/long/{os.environ['HF_LONG']}.py"); os.makedirs(cfg.WORK, exist_ok=True); key, out = sys.argv[2:4]; prev = '--preview' in sys.argv
    teaser(cfg, out, prev) if key in ('open', 'end') else chapter(cfg, int(key), out, prev)
