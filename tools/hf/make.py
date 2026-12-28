"""One story sheet in, script + scene file out.   python3 make.py b1 [b2 ...]     sheets live in tools/specs/
row: ('T:TAG' | 'B:BUBBLE' | 'S:SOUND WORD' | 'Q:QUESTION', 'what she says', 'background | who:face:pose:hold ... | effects', props...)
gag: [('background | who@x:face:pose:hold>face:pose ... | effects', 'BIG WORDS', 'R/Y/G/W/B', 'sound sound', props...), second scene]"""
import sys, os, re, glob, importlib.util, pprint
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
BG = dict(street='sky:day:street:euro', nstreet='sky:night:street:euro:moon', city='sky:day:street:modern', ncity='sky:night:street:modern:moon', field='sky:day:grass:hills', trees='sky:day:grass:trees', ntrees='sky:night:grass:trees:moon', sea='sky:day:sea', nsea='sky:night:sea:moon', storm='sky:storm:sea', stormland='sky:storm:grass:hills', sunset='sky:sunset:sea:sun', dusk='sky:sunset:grass:hills:sun', snow='sky:day:snow:mountains', nsnow='sky:night:snow:mountains', desert='sky:day:sand:hills', asia='sky:day:street:asia', roman='sky:day:street:roman', room='room:c9a27a:floor:window', blue='room:a8bcc8:floor:window', office='room:a8987a:floor:window,shelf', lib='room:8a7058:floor:shelf', court='room:c9b8a0:floor:columns', hall='room:7a5a7a:floor:columns,curtain', dark='room:4a4658:floor:stone', gold='burst:gold', red='burst:red', bluex='burst:blue', green='burst:green', palace='room:d8c8a0:floor:columns,curtain')
SCREEN = dict(T='Tag', B='Speech bubble', S='SFX', Q='On screen')
def bg_(s):
    s = s.strip(); mood = None
    if s.startswith('N '): mood, s = 'night', s[2:].strip()
    return BG.get(s, s), mood
def row_(sc, props, screen):
    p = [x.strip() for x in sc.split('|')] + ['', '']; bg, mood = bg_(p[0]); d = dict(bg=bg); ch = p[1].split()
    if mood: d['mood'] = mood
    if ch: d['chars'] = ch
    if props: d['props'] = list(props)
    if p[2]: d['fx'] = p[2].split()
    if screen[0] == 'B' and ch: d['bubble_char'] = ch[0].split(':')[0]
    if not bg.startswith('map'): d['shots'] = 'pp' if not ch else 'wcw' if len(ch) == 1 else 'wcxw'
    return d
V = []
def video(**k): V.append(k)
def write(v):
    n, old, slug = v['n'], v['old'], v['slug']; rows = v['rows']; assert len(rows) >= 10, (n, len(rows)); chk = v.get('chk') or re.search(r'\*\*Checked against:\*\* (.*)', open(glob.glob(f'{R}comic/scripts/{old}-*.md')[0]).read()).group(1)
    t = f"# {n} · {v['title']}\n\n- **Video file:** comic/{n}-{slug}.mp4\n- **Title:** {v['title']}\n- **Hook:** {v['hook']}\n- **Caption:** {v['cap']} {v['poll'][0]}\n- **Hashtags:** #history #historytok #storytime {v['tags']}\n- **Tone:** {v['mood']}\n- **Top line:** {v['top']}\n" + ('- **Ending:** story\n' if v.get('end') == 'story' else '') + f"- **Poll:** {' / '.join(v['poll'])}\n- **Checked against:** {chk}\n- **Replaces:** {v.get('note') or f'the painted video {old}, which was never posted'}\n\n| Time | On screen | Narrator |\n|---|---|---|\n"
    rows = list(rows)
    for i, r in enumerate(rows, 1): t += f'| {i} | {SCREEN[r[0][0]]}: **{r[0][2:]}** | "{r[1]}" |\n'
    open(f'{R}comic/scripts/{n}-{slug}.md', 'w').write(t); used = set(re.findall(r'\b([a-z0-9]+)[@:]', ' '.join(r[2].split('|')[1] for r in rows if '|' in r[2]) + ' ' + ' '.join(g[0].split('|')[1] for g in v['gag'] if '|' in g[0])))
    miss = [c for r in rows if r[2].count('|') for c in r[2].split('|')[1].split() if c.split(':')[0] not in v['cast']]; assert not miss, (n, miss)
    s = f"MOOD = {v['mood']!r}\nCAST = {v['cast']!r}\nMAPS = {v.get('maps', {})!r}\nROWS = [\n" + ''.join(f'    {row_(r[2], r[3:], r[0])!r},\n' for r in rows) + f"]\nGAG = {v['gag']!r}\nT0 = {v.get('t0', 2.0)!r}\nLINE = {rows[0][1]!r}\n"
    open(f'{R}tools/stories/{n}.py', 'w').write(s); w = sum(len(r[1].split()) for r in rows); print(n, slug, w, 'words', '' if 168 <= w <= 222 else '<<<<< LENGTH')
    assert all(len(x) <= 20 for x in v['poll'][1:]), v['poll']
def load(name):
    V.clear(); sp = importlib.util.spec_from_file_location('spec_' + name, f'{R}tools/specs/{name}.py'); m = importlib.util.module_from_spec(sp); m.video = video; sp.loader.exec_module(m); return list(V)
if __name__ == '__main__':
    for b in sys.argv[1:]: [write(v) for v in load(b)]
