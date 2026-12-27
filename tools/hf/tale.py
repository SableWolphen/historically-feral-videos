"""Long history videos that SHOW the story: full-screen colour scenes acted out like the Shorts, a new picture every few seconds.
usage: HF_WIDE=1 python3 tale.py SCRIPT OUT.mp4 [--sheet]     scripts: tools/long/tales/NAME.txt
A scene line:  {background | id:face:pose:hold id2:... | prop x y size opt ; prop ... | T:label or B:speech or S:sound or G:BIG WORDS | flags}
   x goes from 0 (left) to 1 (right). flags: run, dark, red, flash, snow, rain, stink, night, shots=wcx
{two} shows both hosts. {title | words} is the title card. H: and M: lines are what the hosts say."""
import os, sys, re, math, subprocess, numpy as np, cairo, soundfile as sf
import show as SH, doc as X, long as LG, props_long
from doc import S, V, K, M, RR, W, H
from PIL import Image
FPS = 24; POP = {}
BG = dict(hospital='room:cfe0dc:floor:window', lab='room:a8c0b8:floor', saloon='room:8a5432:floor', home='room:c8a078:floor:window', office='room:b0906a:floor:shelf', hall='room:c8b898:floor:columns', club='room:7a2a3a:floor:curtain', jail='room:8a8e98:stone:bars', city='sky:day:street:modern', ncity='sky:night:street:modern:moon', dusk='sky:dusk:street:modern', field='sky:day:grass:hills', grave='sky:storm:grass:hills', study='room:5a3f78:floor:shelf')
RUN = [0.]; _dc = RR.draw_chars
def draw_chars(ctx, cast, chars, shot, t, tshot, enter, low, painted=None): return _dc(ctx, cast, chars, shot, t + (t * 1.2 if RUN[0] else 0), tshot, enter, low - (abs(math.sin(t * 9)) * 70 if RUN[0] else 0), painted)
RR.draw_chars = draw_chars
def parse(fn):
    cast = {}; sc = []; lines = []; meta = {}
    for ln in open(fn, encoding='utf8'):
        ln = ln.strip()
        if not ln or ln[0] == '#': continue
        m = re.match(r'(CAST|SAY|TITLE|MUSIC|DESC|SOURCE|TAGS): *(.*)', ln)
        if m and m[1] == 'CAST':
            n, sp, *kw = m[2].split(); d = {}
            for z in kw: a, b = z.split('='); d[a] = tuple(b.split(',')) if a == 'acc' else True if b == 'yes' else b
            cast[n] = (sp, d)
        elif m and m[1] == 'SAY': a, b = m[2].split('='); V.SAY = {a.strip(): b.strip(), **V.SAY}
        elif m: meta.setdefault(m[1].lower(), []).append(m[2])
        elif ln[0] == '{':
            q = [z.strip() for z in ln[1:-1].split('|')] + [''] * 5; s = dict(kind='scene')
            if q[0] in ('two', 'title'): s = dict(kind=q[0], text=q[1])
            else:
                fl = q[4].split(); row = dict(bg=BG.get(q[0], q[0]), props=[]); s['row'] = row; s['run'] = 'run' in fl; s['shots'] = next((f[6:] for f in fl if f.startswith('shots=')), None)
                if q[1]: row['chars'] = q[1].split()
                for z in q[2].split(';'):
                    z = z.split()
                    if z: row['props'].append((z[0], float(z[1]) * W - LG.DX, float(z[2]), float(z[3]), z[4] if len(z) > 4 and z[4] not in ('front', '-') else None, 'front' in z))
                if q[0] in ('lab', 'saloon'): row['props'].insert(0, (dict(lab='labwall', saloon='barback')[q[0]], 540, 1290, 1.0, None, False))
                if 'night' in fl: row['mood'] = 'night'
                row['fx'] = [f for f in fl if f in ('dark', 'red', 'flash', 'snow', 'rain', 'stink')]
                rd = dict(tag='', sfx='', big='', bubble='')
                for z in q[3].split('//'):
                    z = z.strip()
                    if z: rd[dict(T='tag', S='sfx', G='big', B='bubble')[z[0]]] = z[2:].strip()
                s['rd'] = rd
                if rd['bubble']: row['bubble_char'] = row['chars'][0].split(':')[0]
            sc.append(s)
            if s['kind'] == 'title': lines.append(dict(who=None, say='', len=2.8, sc=len(sc) - 1))
        else:
            m = re.match(r'(H|M)(?:\(([^)]*)\))?: *(.*)', ln); assert m, ln; tg = (m[2] or '').split()
            lines.append(dict(who='her' if m[1] == 'H' else 'him', say=m[3], ex=next((q for q in tg if q in SH.EX), 'neutral'), pose=next((q for q in tg if q in SH.PO), 'down'), hush='hush' in tg, beat='beat' in tg, sc=len(sc) - 1))
    for a, b in zip(lines, lines[1:] + [None]): a['pause'] = .16 + (.55 if b and b.get('beat') else 0) + (.25 if a.get('hush') else 0)
    return meta, cast, sc, lines
def caps_of(lines, sp):   # words share out each sentence by how long they are
    ws = []
    for i, (l, (a, b)) in enumerate(zip(lines, sp)):
        if not l['who']: continue
        w = l['say'].split(); z = [len(re.sub(r'\W', '', q)) + 1.6 + (3.2 if q[-1] in '.!?' else 1.2 if q[-1] == ',' else 0) for q in w]; tot = sum(z) - (3.2 if w[-1][-1] in '.!?' else 0); t = a
        for q, k in zip(w, z): d = (b - a) * k / tot; ws.append((q, t, min(b, t + d), i)); t += d
    return RR.chunk_words(ws)
def build(fn, out, sheet):
    meta, cast, sc, L = parse(fn); cast = RR.make_cast(cast); a, sp = X.speak(L); total = len(a) / V.SR; caps = caps_of(L, sp); nfr = int(total * FPS); hop = V.SR // FPS
    for j, s in enumerate(sc): i = [i for i, l in enumerate(L) if l['sc'] == j]; s['t0'] = 0 if j == 0 else sp[i[0]][0] - .1
    for s, q in zip(sc, sc[1:] + [None]): s['t1'] = q['t0'] if q else total
    shots = []
    for j, s in enumerate(sc):
        d = s['t1'] - s['t0']; ch = [RR.parse_char(z) for z in s['row'].get('chars', ())] if s['kind'] == 'scene' else []; n = max(1, round(d / 2.6)); pat = s.get('shots') or ('p' * n if not ch else ('wcwcwc')[:n] if len(ch) == 1 else ('wcxwcx')[:n] if len(ch) == 2 else 'wcwxwc'[:n])
        if s['kind'] != 'scene': pat = 'p'
        for k, z in enumerate(pat): shots.append(dict(sc=j, kind=z, t0=s['t0'] + d * k / len(pat), t1=s['t0'] + d * (k + 1) / len(pat), chars=ch, first=k == 0 and j > 0, cam=('in', 'out', 'l', 'in', 'r')[(j + k) % 5]))
    print(f'{total / 60:.2f} min', len(sc), 'scenes', len(shots), 'shots', sum(len(l['say'].split()) for l in L), 'words', 'longest', round(max(s['t1'] - s['t0'] for s in sc), 1), flush=True)
    amp = {k: np.zeros(nfr + 3) for k in ('her', 'him')}
    for l, (s0, s1) in zip(L, sp):
        if l['who']:
            for f in range(int(s0 * FPS), min(nfr, int(s1 * FPS) + 1)): x = a[f * hop:(f + 1) * hop]; amp[l['who']][f] = min(1, math.sqrt(float((x ** 2).mean()) if len(x) else 0) / .15)
    cache = {}
    def draw(c, t):
        s = [s for s in shots if s['t0'] <= t + 1e-6][-1]; j = s['sc']; S_ = sc[j]; tr = t - S_['t0']; ts = t - s['t0']; i = max([i for i in range(len(L)) if sp[i][0] - .1 <= t] or [0]); l = L[i]; f = min(nfr, int(t * FPS)); c.identity_matrix()
        if S_['kind'] == 'title':
            S.sunburst(c, '#ffd75e', '#f6bc3c', rot=t * .15); c.set_source_surface(RR.overlay('gold'), 0, 0); c.paint(); z = S_['text'].split('/')
            for k, w in enumerate(z): S.bigtext(c, w.strip(), 905 + (k - (len(z) - 1) / 2) * 330, size=300 if k == len(z) - 1 else 190, scale=RR.pop(tr - .1 - k * .35), rot=-.03)
            return
        if S_['kind'] == 'two':
            c.save(); RR.camera(c, 'in', min(1, tr / 8), .4); X.put(c, X.still('study', lambda q: LG.draw_bg(q, dict(bg=BG['study']), 1.), 3, .75), .75); c.restore(); c.set_source_surface(RR.overlay('day'), 0, 0); c.paint(); c.save(); c.translate(0, LG.Y0); c.scale(1.25, 1.25); w = l['who'] or 'her'
            for k, x, fl in (('her', 520, False), ('him', 1400, True)): SH.host(c, k, x, t, l.get('ex', 'neutral') if k == w else 'neutral', l.get('pose', 'down') if k == w else 'down', float(amp[k][f]), fl, .98, tr)
            c.restore()
        else:
            RUN[0] = S_['run']; row = S_['row']; bc = row.get('bubble_char')
            for k, v in cast.items(): v[1].pop('talk', None)
            if bc and .4 < tr < 3: cast[bc][1]['talk'] = abs(math.sin(t * 11)) * .8
            LG.paint_row(c, 'x', row, S_['rd'], s, cast, {}, j, t, tr, ts, min(1, ts / max(.1, s['t1'] - s['t0'])), cache, 'day'); c.identity_matrix()
            if l['who'] == 'him' and t < sp[i][1] + .25: c.save(); c.translate(0, LG.Y0); c.scale(1.25, 1.25); SH.host(c, 'him', 1660, t, l['ex'], l['pose'], float(amp['him'][f]), True, .66, t - sp[i][0] + .1); c.restore()
        if S_['kind'] != 'scene' or not S_['rd']['big'] or True: LG.capt(c, caps, t)
    if sheet: LG.stills(out, [s['t0'] + min(1.5, (s['t1'] - s['t0']) * .75) for s in shots], draw); return
    fx = np.zeros(len(a), np.float32); r2 = np.random.default_rng(5)
    for s in shots[1:]:
        z = M.cue('whoosh' if s['first'] else 'tick', r2) * .7; p = max(0, int((s['t0'] - .08) * V.SR)); z = z[:max(0, len(fx) - p)]; fx[p:p + len(z)] += z
    for s in sc:
        if s['kind'] == 'scene' and any(s['rd'].values()): z = M.cue('pop', r2); p = int((s['t0'] + .25) * V.SR); z = z[:max(0, len(fx) - p)]; fx[p:p + len(z)] += z
    y = K.under(a, V.SR, (meta.get('music') or ['sneaky'])[0].split()[0], fx, level=.10, bass=.06); wav = out + '.wav'; sf.write(wav, np.clip(y * .9, -1, 1), K.SR); surf = LG.surface()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-i', wav, '-t', f'{nfr / FPS:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-af', 'loudnorm=I=-14:TP=-1.5', '-movflags', '+faststart', '-f', 'mp4', out + '.part'], stdin=subprocess.PIPE)
    for i in range(nfr): c = cairo.Context(surf); draw(c, i / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(out + '.part', out); os.remove(wav); print('done', os.path.getsize(out) // 1000000, 'MB')
if __name__ == '__main__': build(sys.argv[1], sys.argv[2], '--sheet' in sys.argv)
