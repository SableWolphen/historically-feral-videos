"""Long history videos that SHOW the story: full-screen colour scenes acted out like the Shorts, a new picture every few seconds.
usage: HF_WIDE=1 python3 tale.py SCRIPT OUT.mp4 [--sheet]     scripts: tools/long/tales/NAME.txt
A scene line:  {background | id:face:pose:hold id2:... | prop x y size opt ; prop ... | T:label or B:speech or S:sound or G:BIG WORDS | flags}
   x goes from 0 (left) to 1 (right). flags: run, dark, red, flash, snow, rain, stink, night, shots=wcx
{two} shows both hosts. {title | words} is the title card. H: and M: lines are what the hosts say."""
import os, sys, re, math, subprocess, numpy as np, cairo, soundfile as sf
import show as SH, doc as X, long as LG, props_long, creepy
from doc import S, V, K, M, RR, MP, W, H
from PIL import Image
from paths import root_string
import host_icons
from speech_motion import speaker_envelopes
FPS = 30 if SH.HOST_STYLE in ('expressive','artwork') else 24; POP = {}; DARK = (('#5a1c2a', '#40121e'), ('#2a3a5a', '#1c2842'), ('#2c4a40', '#1c342c'), ('#4a3060', '#342046'))   # burst colours for creepy stories
BG = dict(hospital='room:cfe0dc:floor:window', lab='room:a8c0b8:floor', saloon='room:8a5432:floor', home='room:c8a078:floor:window', office='room:b0906a:floor:shelf', hall='room:c8b898:floor:columns', club='room:7a2a3a:floor:curtain', jail='room:8a8e98:floor:stone,bars', city='sky:day:street:modern', ncity='sky:night:street:modern:moon', dusk='sky:dusk:street:modern', field='sky:day:grass:hills', grave='sky:storm:grass:hills', study='room:5a3f78:floor:shelf', factory='room:9a8a78:floor:stone', court='room:a87a4a:floor:columns', church='room:b8a890:floor:stone,columns', palace='room:c89a5a:floor:columns,curtain', cave='room:5a5048:floor:stone', cabin='room:8a5a34:floor:cabin', deck='sky:day:sea', sea='sky:day:sea', nsea='sky:night:sea:moon', egypt='room:c8a870:floor:columns', ndesert='sky:night:sand:moon', ndeck='sky:night:sea:moon', storm='sky:storm:sea', snow='sky:snow:snow', nsnow='sky:night:snow:mountains', desert='sky:day:sand:mountains', forest='sky:day:grass:pines', nforest='sky:night:grass:pines:moon', jungle='sky:day:jungle', town='sky:day:street:euro', ntown='sky:night:street:euro:moon', beach='sky:day:sand:palms', nfield='sky:night:grass:hills:moon', stormfield='sky:storm:grass:hills')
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
HUT = 0   # 1 when 'cabin' rooms in this story are log cabins, not ships
DEF = dict(paper=(.5, 1330, 2.2), crowd=(.5, 1500, 1.), capitol=(.5, 1420, 1.15), hospitalbed=(.5, 1500, 1.1), barback=(.5, 1290, 1.), labwall=(.5, 1290, 1.), blast=(.5, 1250, 1.2), smoke=(.5, 1330, 1.1), protest=(.5, 1060, 1.2), ship=(.5, 1330, 1.), xmastree=(.82, 1330, 1.))
def prop(z):
    z = z.split(); n = dict(boat='lifeboat', tower='watertower', statue='hero').get(z[0], z[0]); fr = 'front' in z; r = [q for q in z[1:] if q not in ('front', '-')]; num = []
    while r and re.fullmatch(r'-?\d*\.?\d+', r[0]) and len(num) < 3 and not (len(num) == 1 and float(r[0]) > 1700): num.append(float(r.pop(0)))
    x, y, k = DEF.get(n, (.5, 1330, .95))
    if num: x = num[0]
    if len(num) == 3: y, k = num[1:]
    elif len(num) == 2: (y, k) = (num[1], k) if num[1] > 20 else (y, num[1] * (2 if n == 'paper' else 1))
    if n == 'paper' and len(num) == 3: k *= 1.5
    return (n, x * W - LG.DX, y, k, r[0] if r else None, fr)
def scene(bg, ch, pr, tx, fl, prev=None):
    """one full-screen picture"""
    if bg == '=': bg = prev['bg0']; fl = fl + (' night' if prev['row'].get('mood') == 'night' and 'day' not in fl.split() else '')
    f = fl.split(); extra = []
    if ' +' in bg: bg, *q = bg.split(' +'); f += [z.strip() for z in q]
    row = dict(bg=BG.get(bg, bg.replace(':dawn:', ':gold:')), props=[]); cab = ':cabin' in row['bg']; baz = ':street:asia' in row['bg']; row['bg'] = re.sub(r':cabin.*', '', row['bg']).replace(':street:asia', ':street'); s = dict(kind='scene', row=row, bg0=bg, run='run' in f, shots=next((z[6:] for z in f if z.startswith('shots=')), None))
    if re.fullmatch(r'sky:\w+:(snow|ice)', row['bg']): row['bg'] += ':mountains'
    if ch: row['chars'] = ch
    if bg in ('lab', 'saloon'): row['props'].append(prop(dict(lab='labwall', saloon='barback')[bg]))
    if baz: row['props'].insert(0, ('bazaar', 540, 1248, 1., 'night' if ':night' in row['bg'] else None, False))
    if cab: row['props'].insert(0, ('planks', 540, 1290, 1., 'logs' if bg == 'cabin' or HUT else 'ship', False))
    row['props'] += [prop(z) for z in pr if z.strip()]
    if 'night' in f: row['mood'] = 'night'
    row['fx'] = [z for z in f if z in ('dark', 'red', 'flash', 'snow', 'rain', 'stink', 'sparkles')]; rd = dict(tag='', sfx='', big='', bubble='')
    for z in tx.split('//'):
        z = z.strip()
        if z: rd[dict(T='tag', S='sfx', G='big', B='bubble')[z[0]]] = z[2:].strip()
    s['rd'] = rd
    if rd['bubble']: assert ch, tx; row['bubble_char'] = ch[0].split(':')[0]
    return s
norm = lambda x: re.sub(r'[^a-z0-9 ]', '', x.lower()).split()
def pic(a, cap=1):
    q = [z.strip() for z in a.split('|')] + ['', '', '']; ch = []
    for z in q[1].split(';'):
        z = z.split()
        if z and not any(w.split(':')[0] == z[0] for w in ch): ch.append(':'.join([z[0], z[1] if len(z) > 1 else 'neutral', z[2] if len(z) > 2 else 'down'] + (['hold', z[3]] if 0 else [])))
    return scene(q[0], ch, q[2].split(';'), 'T:' + q[3] if q[3] and cap and len(q[3]) < 34 else '', '')
def load(name):
    """the checked long script (tools/long/scripts) plus its board of extra scenes (tools/long/tales/NAME.board): START OF A SENTENCE :: scene"""
    global HUT; HUT = name[:2] in ('06', '07', '08', '11', '17', '18', '19'); ep = SH.parse(name); T = root_string() + 'tools/long/'; bd = []
    for ln in open(f'{T}tales/{name}.board', encoding='utf8'):
        ln = ln.strip()
        if ln.startswith('CAST:'):
            n, sp, *kw = ln[5:].split(); ep['cast'][n] = (sp, {q.split('=')[0]: (tuple(q.split('=')[1].split(',')) if q[:3] == 'acc' else True if q.endswith('=yes') else q.split('=')[1]) for q in kw}); continue
        if ln and ln[0] != '#': a, b = ln.split('::', 1); bd.append((norm(a), b.strip(), a.strip()))
    sc = []; L = []; ptr = 0; last = [None]; late = None; bursts = ['red', 'blue', 'gold', 'green']; nb = 0
    def add(s):
        sc.append(s)
        if s['kind'] == 'scene': last[0] = s
    for l in ep['lines']:
        v = l.get('view'); late = None
        if v:
            k, a = v
            if k == 'part': n, t = (a.split('|') + [''])[:2]; add(dict(kind='title', text=f'{n.strip()} / {t.strip()}', part=1)); L.append(dict(who=None, say='', len=2.8, sc=len(sc) - 1, part=1)); continue
            if k in ('pic', 'full'): add(pic(a))
            elif k == 'big': q = [z.strip() for z in a.split('|')] + ['']; add(dict(kind='big', q=q)); nb += 1
            elif k == 'split': a_, b_, *cp = a.split('//'); cp = (cp[0].split('|') if cp else []) + ['', '']; s1, late = pic(a_), pic(b_); s1['rd']['tag'], late['rd']['tag'] = cp[0].strip(), cp[1].strip(); add(s1)
            elif k == 'two': add(dict(kind='two'))
            else: add(dict(kind=k, q=[z.strip() for z in a.split('|')]))
        parts = [z for z in re.split(r'(?<=[.!?])\s+(?=[A-Z"\'0-9])|(?<=[.!?]["\'])\s+(?=[A-Z"0-9])', l['say'].strip()) if z]; cur = []
        def flush():
            if cur: L.append({**{k: l.get(k) for k in ('who', 'ex', 'pose', 'hush')}, 'say': ' '.join(cur), 'sc': len(sc) - 1, 'beat': l.get('pause', 0) > .4 and not L or False}); cur.clear()
        for i, s in enumerate(parts):
            hit = next((q for q in range(ptr, min(ptr + 7, len(bd))) if norm(s)[:len(bd[q][0])] == bd[q][0]), None)
            if hit is not None:
                for q in range(ptr, hit): print('   ! not found:', bd[q][2], flush=True)
                ptr = hit
                flush(); q = [z.strip() for z in bd[ptr][1].split('|')] + [''] * 5; add(dict(kind='two') if q[0] == 'two' else scene(q[0], q[1].split(), q[2].split(';'), q[3], q[4], last[0])); ptr += 1; late = None
            elif late and i: flush(); add(late); late = None
            cur.append(s)
        flush()
    if ptr < len(bd): print('   ! board stuck at:', bd[ptr][2], '|', len(bd) - ptr, 'left', flush=True)
    use = sorted({l['sc'] for l in L}); m = {o: n for n, o in enumerate(use)}; sc = [sc[o] for o in use]
    for l in L: l['sc'] = m[l['sc']]
    for a, b in zip(L, L[1:] + [None]): a['pause'] = .23 + (.22 if a.get('hush') else 0) + (.1 if b and b['who'] != a['who'] else 0) + (.3 if b and b['who'] is None else 0)
    return ep, sc, L
def check(name):
    import lint_long as Q
    ep, sc, L = load(name); E = []; EXP = set(Q.rg_expr); cast = ep['cast']
    for s in sc:
        if s['kind'] != 'scene': continue
        for z in s['row'].get('chars', ()):
            z = z.split(':')
            if z[0] not in cast: E.append('who? ' + z[0])
            if len(z) > 1 and z[1] not in EXP: E.append('face? ' + z[1])
            if len(z) > 3 and z[3] not in Q.HOLD: E.append('hold? ' + z[3])
            if len(z) > 2 and z[2] not in Q.POSES: E.append('pose? ' + z[2])
        if s['bg0'] not in BG and not re.match(r'(sky|burst|room|two)\b', s['bg0']): E.append('bg? ' + s['bg0'])
        for z in s['row']['props']:
            if z[0] not in Q.props: E.append('prop? ' + z[0])
    w = [sum(len(l['say'].split()) for l in L if l['sc'] == j) for j in range(len(sc))]; print(name, len(sc), 'scenes', sum(w), 'words'); [print('   !', e) for e in E]
    for j, k in enumerate(w):
        if k > 36: print('   long', k, 'words:', next(l['say'] for l in L if l['sc'] == j)[:70])
def caps_of(lines, sp):   # words share out each sentence by how long they are
    ws = []
    for i, (l, (a, b)) in enumerate(zip(lines, sp)):
        if not l['who']: continue
        w = l['say'].split(); z = [len(re.sub(r'\W', '', q)) + 1.6 + (3.2 if q[-1] in '.!?' else 1.2 if q[-1] == ',' else 0) for q in w]; tot = sum(z) - (3.2 if w[-1][-1] in '.!?' else 0); t = a
        for q, k in zip(w, z): d = (b - a) * k / tot; ws.append((q, t, min(b, t + d), i)); t += d
    return RR.chunk_words(ws)
def paper(c, t, x0, y0, w, h, tint='#fff6dc'):
    c.save(); c.translate(W / 2, y0 + h / 2); c.rotate(-.012 + .004 * math.sin(t * 1.3)); k = RR.pop(t, .3); c.scale(k, k); c.rectangle(-w / 2 + 20, -h / 2 + 24, w, h); c.set_source_rgba(.07, .03, .12, .38); c.fill(); c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*X.D.hexc(tint)); c.fill_preserve(); c.set_source_rgb(*X.D.hexc(X.INK)); c.set_line_width(11); c.stroke()
def build(name, out, sheet, a0=0, a1=1e9):
    full = not os.path.exists(name)
    if full: ep, sc, L = load(name); cast = ep['cast']; music = ep['music']
    else: meta, cast, sc, L = parse(name); music = (meta.get('music') or ['sneaky'])[0].split()
    CR = None
    if full and ep.get('creepy'): import creepy as CR; LG.GRADE[0] = lambda c, t, w, h: CR.grade(c, t, w, h, 1., False)
    cast = RR.make_cast(cast); a, sp = X.speak(L); total = len(a) / V.SR; caps = caps_of(L, sp); nfr = int(total * FPS); hop = V.SR // FPS; gm = {}
    for j, s in enumerate(sc): i = [i for i, l in enumerate(L) if l['sc'] == j]; s['t0'] = 0 if j == 0 else sp[i[0]][0] - .1
    for s, q in zip(sc, sc[1:] + [None]): s['t1'] = q['t0'] if q else total
    shots = []
    for j, s in enumerate(sc):
        d = s['t1'] - s['t0']; ch = [RR.parse_char(z) for z in s['row'].get('chars', ())] if s['kind'] == 'scene' else []; n = max(1, round(d / 2.6)); pat = s.get('shots') or ('p' * n if not ch else ('wc' * 20)[:n] if len(ch) == 1 else ('wcx' * 20)[:n] if len(ch) == 2 else ('wcwx' * 20)[:n])
        if s['kind'] != 'scene': pat = 'p'
        while len(pat) > 1 and d / len(pat) < 1.3: pat = pat[:-1]
        for k, z in enumerate(pat): shots.append(dict(sc=j, kind=z, t0=s['t0'] + d * k / len(pat), t1=s['t0'] + d * (k + 1) / len(pat), chars=ch, first=k == 0 and j > 0, cam=('in', 'out', 'l', 'in', 'r')[(j + k) % 5]))
    print(os.path.basename(name), f'{total / 60:.2f} min', len(sc), 'scenes', len(shots), 'shots', sum(len(l['say'].split()) for l in L), 'words', 'longest', round(max(s['t1'] - s['t0'] for s in sc), 1), flush=True)
    amp = speaker_envelopes(a, sp, [line['who'] for line in L], FPS, V.SR)
    cache = {}; starts = [s['t0'] for s in shots]; lst = [x[0] - .1 for x in sp]; import bisect
    def pop_him(c, l, i, t, f):
        if SH.HOST_STYLE=='expressive': return
        if l['who'] == 'him' and t < sp[i][1] + .25: c.save(); c.translate(0, LG.Y0); c.scale(1.25, 1.25); SH.host(c, 'him', 1660, t, l['ex'], l['pose'], float(amp['him'][f]), True, .66, t - sp[i][0] + .1); c.restore()
    def draw(c, t):
        s = shots[max(0, bisect.bisect_right(starts, t + 1e-6) - 1)]; j = s['sc']; S_ = sc[j]; tr = t - S_['t0']; ts = t - s['t0']; i = max(0, bisect.bisect_right(lst, t) - 1); l = L[i]; f = min(nfr, int(t * FPS)); c.identity_matrix(); k = S_['kind']; cap = True; pal = (DARK if LG.GRADE[0] else (('#ffd75e', '#f6bc3c'), ('#9ad4ea', '#6fb8d8'), ('#aedda4', '#86c480'), ('#f7a08a', '#ec7c68')))[j % 4]
        if k == 'title':
            S.sunburst(c, *(DARK[0] if LG.GRADE[0] else ('#ffd75e', '#f6bc3c')), rot=t * .15); c.set_source_surface(RR.overlay('gold'), 0, 0); c.paint(); LG.GRADE[0] and LG.GRADE[0](c, t, W, H); z = [w.strip() for w in S_['text'].split('/')]; big = z[-1]; ls = S.wrap(c, big.upper(), 250, W * .74) if len(big) > 13 else [big.upper()]
            if len(z) > 1: S.tag(c, z[0], W / 2, 560 if len(ls) > 1 else 640, size=130, scale=1.3 * RR.pop(tr - .05), rot=-.03, fill='#ffffff')
            for q, w in enumerate(ls): S.bigtext(c, w, 960 + (q - (len(ls) - 1) / 2) * 270, size=300 if len(ls) == 1 else 230, scale=RR.pop(tr - .25 - q * .15), rot=-.03)
            return
        if k == 'two' and SH.HOST_STYLE=='expressive':
            from expressive_duo import paint
            end=lst[i+1] if i+1<len(lst) else total
            paint(c,t,{role:float(amp[role][f]) for role in ('her','him')},l['who'],l.get('ex') or 'neutral',max(0,t-lst[i]),min(1,max(0,t-lst[i])/max(.1,end-lst[i])))
        elif k == 'two':
            c.save(); RR.camera(c, 'in', min(1, tr / 8), .4); X.put(c, X.still('study', lambda q: LG.draw_bg(q, dict(bg=BG['study']), 1.), 3, .75), .75); c.restore(); c.set_source_surface(RR.overlay('day'), 0, 0); c.paint(); c.save(); c.translate(0, LG.Y0); c.scale(1.25, 1.25); w = l['who'] or 'her'; rx = dict(laugh='happy', shock='worried', worried='worried', sad='sad', angry='worried').get(l.get('ex'), 'neutral')
            for q, x, fl in (('her', 520, False), ('him', 1400, True)): SH.host(c, q, x, t, (l.get('ex') or 'neutral') if q == w else rx, (l.get('pose') or 'down') if q == w else 'down', float(amp[q][f]), fl, .98, t-lst[i] if os.getenv('HF_HOST_STYLE')=='artwork' else tr)
            c.restore()
        elif k == 'big':
            S.sunburst(c, *pal, rot=t * .15); c.set_source_surface(RR.overlay('day'), 0, 0); c.paint(); q = S_['q']; z = min(520, 520 * 1700 / max(1, S.text_width(c, q[0].upper(), 520, 'Bangers'))); S.bigtext(c, q[0].upper(), 900 if q[1] else 1000, size=z, scale=RR.pop(tr - .05) * (1 + .015 * math.sin(t * 6)), rot=-.03)
            if q[1]: S.tag(c, q[1], W / 2, 1210, scale=1.35 * RR.pop(tr - .5), rot=.015, fill='#ffffff')
            pop_him(c, l, i, t, f)
        elif k == 'map':
            if j not in gm:
                gm.clear(); q = S_['q']; lon, lat, deg = [z if z == 'polar' else float(z) for z in q[0].split(',')]; labs = []
                for z in q[1].split(';'): n, x, y = [w.strip() for w in z.split(',')]; labs.append((n.rstrip('*'), float(x), float(y), 1 if n.endswith('*') else 0))
                rt = [tuple(map(float, z.split(','))) for z in q[2].split('>')] if len(q) > 2 and q[2] else None; MP.YEAR = 0; gm[j] = MP.GeoMap((lon, lat, deg, labs, rt)); S_['cap'] = q[3] if len(q) > 3 else ''
            c.save(); gm[j].paint(c, tr, S.text, S.text_width); c.restore(); c.set_source_surface(RR.overlay('day'), 0, 0); c.paint()
            if S_['cap']: S.tag(c, S_['cap'], W / 2, 350, scale=RR.pop(tr - .6), rot=-.02)
            pop_him(c, l, i, t, f)
        elif k == 'list':
            S.sunburst(c, *pal, rot=t * .1); c.set_source_surface(RR.overlay('day'), 0, 0); c.paint(); q = S_['q']; it = q[1:]; paper(c, tr, 0, 330, 1420, 1060); S.text(c, q[0].upper(), 0, -390, min(130, 130 * 1300 / max(1, S.text_width(c, q[0].upper(), 130, 'Bangers'))), '#c8232c', font='Bangers', stroke=0, shadow=False); gap = min(165, 720 / max(1, len(it))); d = S_['t1'] - S_['t0']
            for n, z in enumerate(it):
                u = tr - .5 - n * min(1.8, d * .6 / len(it))
                if u > 0: zz = min(84, 84 * 1240 / max(1, S.text_width(c, z, 84, 'Bangers'))); kk = RR.pop(u); c.save(); c.translate(-620, -250 + n * gap); c.scale(kk, kk); S.text(c, z, 0, 0, zz, '#2a1c18', font='Bangers', stroke=0, align='left', shadow=False); c.restore()
            c.restore(); pop_him(c, l, i, t, f)
        elif k == 'quote':
            S.sunburst(c, *pal, rot=t * .1); c.set_source_surface(RR.overlay('day'), 0, 0); c.paint(); q = S_['q'] + ['']; z = 104 if len(q[0]) < 110 else 84 if len(q[0]) < 190 else 70; ls = S.wrap(c, '“' + q[0] + '”', z, 1480); h = len(ls) * z * 1.16 + 260; paper(c, tr, 0, 860 - h / 2, 1640, h, '#ffffff')
            for n, w in enumerate(ls): S.text(c, w, 0, -h / 2 + 60 + z * .9 + n * z * 1.16, z, '#2a1c18', font='Bangers', stroke=0, shadow=False)
            S.text(c, '— ' + q[1], 0, h / 2 - 60, min(74, 74 * 1500 / max(1, S.text_width(c, '— ' + q[1], 74, 'Bangers'))), '#c8232c', font='Bangers', stroke=0, shadow=False); c.restore(); cap = False; pop_him(c, l, i, t, f)
        else:
            RUN[0] = S_['run']; row = S_['row']; bc = row.get('bubble_char')
            for v in cast.values(): v[1].pop('talk', None)
            if bc and .4 < tr < 3: cast[bc][1]['talk'] = abs(math.sin(t * 11)) * .8
            LG.paint_row(c, 'x', row, S_['rd'], s, cast, {}, j, t, tr, ts, min(1, ts / max(.1, s['t1'] - s['t0'])), cache, 'day'); c.identity_matrix(); pop_him(c, l, i, t, f)
        if cap: LG.capt(c, caps, t)
        if not (SH.HOST_STYLE=='expressive' and k=='two'):
            c.save(); c.translate(0, LG.Y0); c.scale(1.25, 1.25); host_icons.draw(c, l['who'], l.get('ex','neutral'), float(amp[l['who']][f]) if l['who'] else 0,t-lst[i],t=t,progress=min(1,max(0,t-lst[i])/max(.1,(lst[i+1] if i+1<len(lst) else total)-lst[i]))); c.restore()
    if sheet:
        ts = [s['t0'] + min(1.6, (s['t1'] - s['t0']) * .75) if s['kind'] == 'scene' else s['t0'] + (s['t1'] - s['t0']) * .85 for s in sc]; surf = LG.surface(); th = []
        for t in ts: c = cairo.Context(surf); draw(c, t); surf.flush(); th.append(Image.frombuffer('RGBA', (1920, 1080), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((256, 144)))
        o = Image.new('RGB', (256 * 9, 144 * math.ceil(len(th) / 9))); [o.paste(x, (i % 9 * 256, i // 9 * 144)) for i, x in enumerate(th)]; o.save(out, quality=88); return
    fx = np.zeros(len(a), np.float32); r2 = np.random.default_rng(5)
    def put(z, t): p = max(0, int(t * V.SR)); z = z[:max(0, len(fx) - p)]; fx[p:p + len(z)] += z
    for s in shots[1:]: put(M.cue('whoosh' if s['first'] else 'tick', r2) * (.4 if s['first'] else .55), s['t0'] - .08)
    for s in sc:
        if s['kind'] == 'scene' and any(s['rd'].values()): put(M.cue('pop', r2), s['t0'] + .25)
    sn = f'{root_string()}tools/long/tales/{name}.snd'
    if CR and os.path.exists(sn):   # the monster: one line per sound, quieter while somebody is talking
        import monsters as MO; from scipy.signal import resample_poly; mv = {f.__name__: resample_poly(MO.make(f), 1, 2) for _, f in MO.VOICES}; mon = np.zeros(len(a) + V.SR * 9); p0 = 0; k_ = int(.15 * V.SR)
        for ln in open(sn, encoding='utf8'):
            if ln.strip() and ln[0] != '#':
                key, w = ln.split('::'); nm, lv, wait = w.split(); i = next((i for i in range(p0, len(L)) if norm(L[i]['say'])[:len(norm(key))] == norm(key)), None)
                if i is None: print('   ! no such sentence:', key); continue
                p0 = i + 1; x = mv[nm]; x = np.tanh(x / np.sqrt((x[np.abs(x) > .05] ** 2).mean()) * .14) * float(lv); q = int((sp[i][0] + float(wait)) * V.SR); mon[q:q + len(x)] += x
        talk = np.convolve((np.abs(a) > .02).astype(float), np.ones(k_) / k_, 'same').clip(0, 1); fx += (mon[:len(a)] * (1 - .45 * talk)).astype(np.float32)
    if CR:   # knocks, growls and creaks go with the sound words on screen
        KEY = (('KNOCK', 'knock'), ('RAP', 'knock'), ('GRR', 'growl'), ('GROWL', 'growl'), ('CREAK', 'creak'), ('CRACK', 'snap'), ('SNAP', 'snap'), ('GASP', 'sting'), ('AAH', 'sting'), ('BANG', 'snap'), ('THUMP', 'heart'), ('STEP', 'steps'), ('PSST', 'whisper'))
        CR.lay(fx, V.SR, [(s['t0'] + .2, next((v for k_, v in KEY if k_ in s['rd']['sfx'].upper()), None)) for s in sc if s['kind'] == 'scene' and any(k_ in s['rd']['sfx'].upper() for k_, v in KEY if v != 'growl' or not os.path.exists(sn))])
    cut = sorted({0, len(L)} | {i for i, l in enumerate(L) if l.get('part')}); tmp = out + '.part'; wav = out + '.wav'; W_ = sf.SoundFile(wav, 'w', K.SR, 2, subtype='PCM_16')
    for q, (i0, i1) in enumerate(zip(cut, cut[1:])):   # new music for each part
        s0 = 0 if i0 == 0 else int(sp[i0][0] * V.SR); s1 = len(a) if i1 == len(L) else int(sp[i1][0] * V.SR); y = K.under(a[s0:s1], V.SR, music[q % len(music)], fx[s0:s1], level=.10, bass=.06); need = int(s1 / V.SR * K.SR) - int(s0 / V.SR * K.SR); y = y[:need] if len(y) >= need else np.pad(y, ((0, need - len(y)), (0, 0))); W_.write(np.clip(y * .9, -1, 1))
    W_.close()
    if '--sound' in sys.argv:   # new sound on a finished video; the picture is not touched
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-t', f'{nfr / FPS:.3f}', '-c:a', 'aac', '-b:a', '112k', '-ar', '48000', '-af', 'loudnorm=I=-14:TP=-1.5', '-movflags', '+faststart', '-f', 'mp4', tmp], check=True); os.replace(tmp, out); os.remove(wav); print('new sound', out); return
    if full: b = out[:-4]; SH.srt(L, sp, b + '.srt'); SH.describe(ep, [{**l, 'view': ('part', sc[l['sc']].get('text', '').replace('/', '|'))} for l in L], sp, b + '.txt'); X.CAST.update(cast); SH.cover({**ep, 'look': 'story'}, b + '.jpg')
    surf = LG.surface(); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-i', wav, '-t', f'{nfr / FPS:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', *(['-crf','18'] if SH.HOST_STYLE in ('expressive','artwork') and os.getenv('HF_LONG_COMPACT')!='1' else ['-crf','26','-maxrate',f'{min(740, int(94e6 * 8 / (nfr / FPS) / 1000 - 116))}k','-bufsize','4M']), '-tune', 'animation', '-pix_fmt', 'yuv420p', '-g', '240', '-c:a', 'aac', '-b:a', '112k', '-ar', '48000', '-af', 'loudnorm=I=-14:TP=-1.5', '-movflags', '+faststart', '-f', 'mp4', tmp], stdin=subprocess.PIPE)
    for i in range(nfr): c = cairo.Context(surf); draw(c, i / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, out); os.remove(wav); print(os.path.basename(name), 'done', os.path.getsize(out) // 1000000, 'MB', flush=True)
if __name__ == '__main__':
    if sys.argv[1] == 'check': [check(n) for n in sys.argv[2:]]
    else: build(sys.argv[1], sys.argv[2], '--sheet' in sys.argv)

