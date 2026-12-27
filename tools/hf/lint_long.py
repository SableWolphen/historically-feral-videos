"""Check a long script for names the drawing code doesn't know. HF_WIDE=1 python3 lint_long.py NAME ..."""
import sys, re
names = sys.argv[1:] if __name__ == '__main__' else []; sys.argv = ['x']
import show as Z, props_long as PL
import glob; src = open('scene.py').read() + ''.join(open(f).read() for f in sorted(glob.glob('props?.py'))); rg = open('rig.py').read()
props = set(re.findall(r"k(?:ind)? == '(\w+)'", src)) | set(PL.L_) | set(w for q in re.findall(r"k in \(([^)]*)\)", src) for w in re.findall(r"'(\w+)'", q))
fn = lambda a, b: rg[rg.index('def ' + a):rg.index('def ' + b)]
outfits = set(re.findall(r"'(\w+)'", fn('outfit(', 'neck('))) | {'none'}; hats = set(re.findall(r"'(\w+)'", fn('hat(', 'hood_front('))) | {'hood', 'none'}
HOLD = set(re.findall(r"what == '(\w+)'", open('draw.py').read())) | {w for q in re.findall(r"what in \(([^)]*)\)", open('draw.py').read()) for w in re.findall(r"'(\w+)'", q)}; bad = 0; rg_expr = set(Z.EX) | {'grin', 'gag', 'smile', 'sleep', 'shout'}; POSES = set(Z.PO) | {'down', 'cover', 'hold', 'up'}
for n in names:
    ep = Z.parse(n); w = sum(len(l['say'].split()) for l in ep['lines']); E = []; used = set(); run = 0
    for k, (sp, d) in ep['cast'].items():
        if sp not in Z.X.R.SPECIES: E.append(f'species {sp}')
        if d.get('outfit', 'tunic') not in outfits: E.append(f'outfit {d["outfit"]}')
        if d.get('hat') and d['hat'] not in hats: E.append(f'hat {d["hat"]}')
    def spec(s):
        q = [z.strip() for z in s.split('|')] + ['', '']
        for z in q[1].split(';'):
            z = z.split()
            if not z: continue
            if z[0] not in ep['cast']: E.append(f'char {z[0]} in {s[:50]}')
            used.add(z[0])
            if len(z) > 1 and z[1] not in Z.EX: E.append(f'expr {z[1]} in {s[:60]}')
            if len(z) > 2 and z[2] not in Z.PO + ('down', 'up', 'raise', 'hip'): E.append(f'pose {z[2]}')
        for z in q[2].split(';'):
            z = z.split()
            if z and z[0] not in props: E.append(f'prop {z[0]} in {s[:60]}')
    for l in ep['lines']:
        run += len(l['say'].split())
        if l.get('view') is not None:
            if run > 130: E.append(f'long view before {str(l["view"])[:50]}')
            run = 0; k, a = l['view']
            if k in ('pic', 'full'): spec(a)
            elif k == 'split': p = a.split('//'); spec(p[0]); spec(p[1])
            elif k not in ('map', 'list', 'quote', 'big', 'two', 'part'): E.append(f'view {k}')
    th = [z.strip() for z in ep.get('thumb', '').split('|')]
    print(n, w, 'words', sum(1 for l in ep['lines'] if l.get('view') is not None), 'views', 'unused:', set(ep['cast']) - used - {th[3].split()[0]} if len(th) > 3 else ''); [print('   !', e) for e in E]
if not names and __name__ == '__main__': print(sorted(props)); print(sorted(outfits)); print(sorted(hats))
