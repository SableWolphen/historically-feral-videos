"""Openings for video 221 and up. They are written inside each story sheet (tools/specs) and turned into scenes here."""
import glob, os, re, runpy
from gags8 import *
from make import bg_
CO = dict(R=R, Y=Y, G=G, W='#ffffff', B='#7fd4ff')
def chars(tok, t0, two, prop):
    out = []; n = len(tok); X = {1: [.36 if prop else .5], 2: [.27, .75], 3: [.18, .5, .83]}[min(3, n)] if n else []
    for i, c in enumerate(tok):
        hop = c.endswith('!'); c = c.rstrip('!'); seq = c.split('>'); h = seq[0].split(':') + [None] * 4; cid, _, x = h[0].partition('@'); x = float(x) if x else X[i]; s = {1: 1.12, 2: .98, 3: .86}[min(3, n)] * (.92 if prop and n == 1 else 1)
        ks = []
        for j, q in enumerate(seq[1:]): q = q.split(':') + [None] * 3; d = dict(ex=q[0]); q[1] and d.update(pose=q[1]); q[2] and d.update(hold=q[2]); ks.append((.8 + .7 * j, d))
        out.append(a(cid, x, 1250, s, -1 if x > .55 else 1, h[1] or 'happy', h[2] or 'down', h[3] or None, *ks, z=2, **(dict(hop=2.4, amp=44) if hop else {})))
    return out
def props(ps):
    out = []
    for q in ps:
        k, x, y, s, o = (list(q) + [None] * 5)[:5]; mv = q[5] if len(q) > 5 else {}; ks = [(mv.get('t', .1), dict({kk: vv for kk, vv in mv.items() if kk in ('x', 'y', 's', 'rot')}, d=mv.get('d', 1.2)))] if mv else []
        out.append(p(k, x, y, s, o, *ks, z=mv.get('z', 1)))
    return out
for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/../stories/2[2-9][0-9].py')):
    num = os.path.basename(f)[:-3]
    if int(num) < 221: continue
    m = runpy.run_path(f)
    if 'GAG' not in m: continue
    T0 = m.get('T0', 2.0); scs = []; snd = []
    for i, g in enumerate(m['GAG']):
        q = [x.strip() for x in g[0].split('|')] + ['', '']; bg, mood = bg_(q[0]); t0 = i * T0; L = g[1]; w = len(L); size = 300 if w <= 6 else 240 if w <= 9 else 205 if w <= 12 else 175 if w <= 15 else 150
        scs.append(Sc(t0, bg, *chars(q[1].split(), t0, len(m['GAG']) > 1, bool(g[4:])), *props(g[4:]), txt=[(L, -.3 if i == 0 else .15, .5, 335, size, CO[g[2]])], cam=(1.0, 1.08), shake=[.05, .8], fx=[f for f in q[2].split() if i or f != 'flash'], mood=mood))
        for j, k in enumerate(g[3].split()): snd.append((t0 + .05 + j * .55, k))
        if i: snd.append((t0, 'whoosh'))
    gag(num, *scs, line=m['LINE'], snd=snd)
