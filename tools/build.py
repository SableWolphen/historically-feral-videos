"""Turn a batch text file (tools/batches/*.txt) into scripts (comic/scripts/NN-*.md) and painted scenes (tools/stories/NNp.py)."""
import sys, re, os, pprint
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
COL = dict(red=('#c8343c', '#54103a', '#f0c040'), blue=('#3f62b0', '#141c58', '#f0b43c'), navy=('#34487c', '#10163c', '#d03a44'), green=('#3f8a64', '#123040', '#fff0d8'), brown=('#8a6a54', '#36203c', '#e0a840'),
 tan=('#d0a878', '#6a3c50', '#8a4a3c'), grey=('#7a86a8', '#2f2a5e', '#d03a44'), purple=('#6a4aa8', '#241450', '#f0b43c'), teal=('#2f8a94', '#0c2c50', '#fff0d8'), white=('#e8ecf8', '#7a80b0', '#3f78c0'), black=('#3c3a5c', '#121030', '#d03a44'),
 pink=('#d8688c', '#54184c', '#fff0e8'), yellow=('#f0b04c', '#843440', '#ffffff'), orange=('#e07a3c', '#6a2038', '#fff0d8'), olive=('#6a7a5c', '#20303c', '#d0a040'), cream=('#f0dcb8', '#96648a', '#c8343c'), sky=('#5a94c8', '#20285c', '#fff0d8'))
FIT = {'mil': False, 'milscarf': True, 'suit': 'suit', 'sweater': 'sweater', 'robe': 'robe', 'puritan': 'puritan', 'space': 'space'}
def cast(s):
    out = {}
    for x in s.split():
        k, v = x.split('='); a = v.split('.'); c = COL[a[2]]; kw = dict(coat=c[0], coatdk=c[1], trim=c[2], scarf=FIT[a[1]])
        for q in a[3:]: kw.update(glasses=True) if q == 'glasses' else kw.update(hat=q)
        out[k] = (a[0], kw)
    return out
def build(path):
    done = []
    for blk in re.split(r'^### ', open(path, encoding='utf-8').read(), flags=re.M)[1:]:
        L = [x for x in blk.strip().split('\n') if x.strip()]; h = [x.strip() for x in L[0].split('|')]; num, slug = h[0].split(' ', 1); M, rows, maps = {}, [], {}
        for ln in L[1:]:
            if ln.startswith('- '):
                bg, ch, ex, words, nar = [x.strip() for x in ln[2:].split(' | ')]; r = dict(bg=bg); 
                if ch and ch != '.': r['chars'] = ch.split()
                for e in ex.split():
                    if e == '.': continue
                    k, v = e.split('='); r[k] = v.split(',') if k in ('fx', 'back') else int(v) if k == 'lower' else v
                rows.append((r, dict(re.findall(r'(\w): ([^;]+)', words)) if words != '.' else {}, nar))
            elif ln.startswith('map'):
                k, v = ln.split(':', 1); p = [q.strip() for q in v.split(';')]; a = [float(q) for q in p[0].split(',')]; lab = []
                for q in p[1:]:
                    if q.startswith('route'): continue
                    n, lo, la, f = q.rsplit(',', 3); lab.append((n.strip(), float(lo), float(la), int(f)))
                rt = next((q for q in p[1:] if q.startswith('route')), None); maps[int(k[3:])] = (*a, lab, [tuple(float(z) for z in w.split(',')) for w in rt[6:].split()] if rt else None)
            else: k, v = ln.split(':', 1); M[k] = v.strip()
        assert len(rows) >= 7, num
        at = [i for i, (r, _, _) in enumerate(rows) if r['bg'] == 'map']; assert len(at) <= len(maps), (num, at, list(maps)); maps = dict(zip(at, [maps[k] for k in sorted(maps)]))   # maps go with the map scenes, in order
        md = [f'# {num} · {h[1]}', '', f'- **Video file:** comic/painted/{num}-{slug}.mp4', f'- **Title:** {h[1]}', f'- **Hook:** {h[2]}', f"- **Caption:** {M['caption']}", f"- **Hashtags:** {M['tags']}", f"- **Tone:** {h[3]}", f"- **Checked against:** {M['src']}", '', '| Time | On screen | Narrator |', '|---|---|---|']
        for i, (r, w, nar) in enumerate(rows):
            see = f"Scene: {r['bg']}."
            for k, n in (('T', 'Tag'), ('S', 'SFX'), ('B', 'Speech bubble'), ('Q', 'On screen')):
                if k in w: v = w[k].strip(); see += f' {n}: **"{v}"**.' if k == 'B' else f' {n}: **{v}**.'
            md.append(f'| {i + 1} | {see} | "{nar}" |')
        open(f'{ROOT}/comic/scripts/{num}-{slug}.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
        py = f"STYLE = 'painted'\nMOOD = {h[3]!r}\nHOOK_SIZE = {int(h[4]) if len(h) > 4 else 132}\nCAST = " + pprint.pformat(cast(M['cast']), width=200) + '\n' + (f'MAPS = {maps!r}\n' if maps else '') + 'ROWS = [\n' + ''.join(f'    {r!r},\n' for r, _, _ in rows) + ']\n'
        open(f'{ROOT}/tools/stories/{num}p.py', 'w', encoding='utf-8').write(py); wc = sum(len(n.split()) for _, _, n in rows); done.append(num); print(num, slug, wc, 'words')
    return done
if __name__ == '__main__': build(sys.argv[1])
