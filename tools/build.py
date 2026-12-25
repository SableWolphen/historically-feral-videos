"""Turn a batch text file (tools/batches/*.txt) into scripts (comic/scripts/NN-*.md) and painted scenes (tools/stories/NNp.py)."""
import sys, re, os, pprint
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
COL = dict(red=('#c8343c', '#54103a', '#f0c040'), blue=('#3f62b0', '#141c58', '#f0b43c'), navy=('#34487c', '#10163c', '#d03a44'), green=('#3f8a64', '#123040', '#fff0d8'), brown=('#8a6a54', '#36203c', '#e0a840'),
 tan=('#d0a878', '#6a3c50', '#8a4a3c'), grey=('#7a86a8', '#2f2a5e', '#d03a44'), purple=('#6a4aa8', '#241450', '#f0b43c'), teal=('#2f8a94', '#0c2c50', '#fff0d8'), white=('#e8ecf8', '#7a80b0', '#3f78c0'), black=('#3c3a5c', '#121030', '#d03a44'),
 pink=('#d8688c', '#54184c', '#fff0e8'), yellow=('#f0b04c', '#843440', '#ffffff'), orange=('#e07a3c', '#6a2038', '#fff0d8'), olive=('#6a7a5c', '#20303c', '#d0a040'), cream=('#f0dcb8', '#96648a', '#c8343c'), sky=('#5a94c8', '#20285c', '#fff0d8'))
FIT = {'mil': False, 'milscarf': True, 'suit': 'suit', 'sweater': 'sweater', 'robe': 'robe', 'puritan': 'puritan', 'space': 'space'}
for _k in ('lab', 'gown', 'tunic', 'toga', 'armor', 'doublet', 'shirt', 'vest', 'knit'): FIT[_k] = _k
YEARS = {}
for _l in open(f'{ROOT}/tools/covers.txt', encoding='utf-8'):
    _q = [x.strip() for x in _l.split('|')]
    if len(_q) > 5: _m = re.search(r'\d+', _q[1].replace(',', '')) or re.match('300', '300'); YEARS[_q[0]] = (-1 if 'BC' in _q[1] else 1) * int(_m.group())
YEARS['126'] = 60; YEARS['187'] = -300
MODERN = {'122': 'arc web', '124': 'eng', '125': '', '126': 'man', '129': 'hel ann sci fis', '130': 'jim sve mar cus', '140': 'his', '154': 'his tou', '155': 'arc arc2', '156': 'exp', '158': 'tou pro', '159': 'wri', '162': 'tea kid tou mam', '172': 'caw nur gma doc', '183': 'his', '118': 'sci', '105': '', '103': ''}
HATFIX = {('123', 'gua'): 'viking', ('123', 'gua2'): 'viking', ('124', 'mar'): 'viking', ('124', 'sol'): 'viking', ('159', 'spa'): 'tricorn', ('161', 'eng'): 'bicorne', ('157', 'cop'): 'shako', ('165', 'she'): 'shako', ('180', 'cop'): 'tophat'}
LAB = 'sci sci2 sc1 sc2 lab doc dna cow fle flo hea che cyr sac eng2 vet'.split()
def dress(num, k, fit, col_, hats):
    y = YEARS.get(num, 1950); mod = k in MODERN.get(num, '').split() or y >= 1960; seed = sum(map(ord, num + k))
    if fit == 'robe':
        if k in LAB and col_ == 'white': return 'lab'
        if k.startswith('jud'): return 'gown'
        if 'crown' in hats and y > 0 or k in ('gho', 'pope'): return 'robe'
        return 'toga' if -400 < y < 300 and (k in ('jul', 'sul', 'per', 'ner', 'tac', 'sen', 'arc', 'cae', 'era', 'her') or 'laurel' in hats) else 'tunic'
    if fit in ('mil', 'milscarf') and not mod and y < 1500: return 'armor'
    if fit == 'suit' and not mod and y < 1840: return ('robe' if 'crown' in hats else 'tunic') if y < 1600 else 'doublet'
    if fit == 'sweater':
        if mod: return 'knit'
        if y < 1700: return 'tunic'
        return ('vest', 'shirt')[seed % 2] if y < 1915 else ('shirt', 'knit', 'vest')[seed % 3]
    return fit
def cast(s, num=''):
    out = {}
    for x in s.split():
        k, v = x.split('='); a = v.split('.'); a[1] = dress(num, k, a[1], a[2], a[3:]); a[3:] = [HATFIX[(num, k)] if (num, k) in HATFIX and q == 'officer' else q for q in a[3:]]; c = COL[a[2]]; kw = dict(coat=c[0], coatdk=c[1], trim=c[2], scarf=FIT[a[1]])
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
        py = f"STYLE = 'painted'\nMOOD = {h[3]!r}\nHOOK_SIZE = {int(h[4]) if len(h) > 4 else 132}\nCAST = " + pprint.pformat(cast(M['cast'], num), width=200) + '\n' + (f'MAPS = {maps!r}\n' if maps else '') + 'ROWS = [\n' + ''.join(f'    {r!r},\n' for r, _, _ in rows) + ']\n'
        open(f'{ROOT}/tools/stories/{num}p.py', 'w', encoding='utf-8').write(py); wc = sum(len(n.split()) for _, _, n in rows); done.append(num); print(num, slug, wc, 'words')
    return done
if __name__ == '__main__': build(sys.argv[1])
