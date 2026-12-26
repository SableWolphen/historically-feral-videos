"""Original background songs played on recorded instruments (FluidR3 GM by Frank Wen, MIT license).
Every song opens on its hook, changes every 8 bars, and drops back in after a breakdown."""
import os, subprocess, tempfile, numpy as np, mido, soundfile as sf
import tracks as K
from tracks import SR, filt, T
SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
class Song:
    def __init__(s, bpm, sec, seed=1): s.st = 60 / bpm / 4; s.sec = sec; s.parts = {}; s.r = np.random.default_rng(seed); s.kicks = []; s.extra = []
    def part(s, name, prog, gain=1., pan=0., rev=.18, hp=0, lp=0, duck=0.): s.parts[name] = dict(prog=prog, gain=gain, pan=pan, rev=rev, hp=hp, lp=lp, duck=duck, notes=[]); return s
    def n(s, name, step, m, l, v=90, hum=1.): s.parts[name]['notes'].append((max(0, step * s.st + s.r.normal(0, .0035) * hum), l * s.st, int(m), int(np.clip(v + s.r.normal(0, 5), 20, 127))))
    def line(s, name, notes, at, v=90, up=0, sw=0, cut=1.):
        for st, m, l in notes: s.n(name, at + st + (sw if st % 4 == 2 else 0), m + up, l * cut, v + (6 if st % 8 == 0 else 0))
    def chord(s, name, ms, at, l, v=70, strum=0.): [s.n(name, at + j * strum, m, l, v) for j, m in enumerate(ms)]
    def hit(s, d, step, v=100): s.n('drums', step, d, 1, v, .5); d in (35, 36) and s.kicks.append(step * s.st)
    def synth(s, x, step, g, pan=0., rev=.1): s.extra.append((x, step * s.st, g, pan, rev))
    def play(s, p):
        mf = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); ch = 9 if p['prog'] == 'drums' else 0
        if ch == 0: tr.append(mido.Message('program_change', channel=0, program=p['prog']))
        ev = sorted([(t, 1, m, v) for t, l, m, v in p['notes'] if t < s.sec] + [(t + max(.03, l), 0, m, 0) for t, l, m, v in p['notes'] if t < s.sec]); last = 0
        for t, on, m, v in ev: k = int(round(t * 1920)); tr.append(mido.Message('note_on' if on else 'note_off', channel=ch, note=m, velocity=v, time=max(0, k - last))); last = max(last, k)
        with tempfile.TemporaryDirectory() as d:
            mf.save(d + '/a.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-R', '0', '-C', '0', '-g', '.7', '-r', str(SR), '-F', d + '/a.wav', SF2, d + '/a.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); x, _ = sf.read(d + '/a.wav')
        return x
    def out(s, room=1.2):
        N = int(s.sec * SR); dry = np.zeros((N, 2)); wet = np.zeros((N, 2)); env = np.ones(N)
        for k in s.kicks:
            i = int(k * SR)
            if i < N: L = min(N - i, int(.24 * SR)); env[i:i + L] = np.minimum(env[i:i + L], 1 - .75 * np.exp(-np.arange(L) / SR * 13))
        for name, p in s.parts.items():
            if not p['notes']: continue
            x = s.play(p)[:N]; x = np.pad(x, ((0, N - len(x)), (0, 0)))
            if p['hp']: x = np.stack([filt(x[:, c], p['hp'], 'high') for c in (0, 1)], 1)
            if p['lp']: x = np.stack([filt(x[:, c], p['lp']) for c in (0, 1)], 1)
            loud = np.sqrt((x[np.abs(x).max(1) > 1e-3] ** 2).mean()) + 1e-9; x = x / loud * .1 * p['gain'] * np.array([1 - max(0, p['pan']), 1 + min(0, p['pan'])])   # every part starts equally loud
            if p['duck']: x = x * (1 - p['duck'] * (1 - env))[:, None]
            dry += x; wet += x * p['rev']
        for x, t, g, pan, rev in s.extra:
            i = int(t * SR)
            if i < N: x = x[:N - i, None] * g * np.array([1 - max(0, pan), 1 + min(0, pan)]); dry[i:i + len(x)] += x; wet[i:i + len(x)] += x * rev
        t = T(room); r = np.random.default_rng(9); ir = np.stack([filt(filt(r.standard_normal(len(t)), 5500), 250, 'high') * np.exp(-t * 6.9 / room) for _ in 'lr'], 1); ir /= np.sqrt((ir ** 2).sum(0)); y = dry + np.stack([K.fftconvolve(wet[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
        y = np.stack([filt(y[:, c], 38, 'high') + .25 * filt(y[:, c], 3500, 'high') for c in (0, 1)], 1); e = np.sqrt(filt((y ** 2).mean(1), 6, o=1).clip(1e-8)); y *= (np.maximum(e, np.median(e)) / np.median(e))[:, None] ** -.45; y /= np.sqrt((y ** 2).mean()) / .12; return np.tanh(y * 1.15) / 1.15
def bars(s): return int(s.sec / (16 * s.st)) + 1

def swing(sec):
    """Electro swing: sneaky clarinet hook, walking bass, four on the floor."""
    s = Song(124, sec); w = .62
    s.part('drums', 'drums', 1.0, 0, .06).part('bass', 32, .75, 0, .03, duck=.4).part('clar', 71, .72, -.1, .2, hp=180).part('mute', 59, .5, .3, .22, hp=200).part('pizz', 45, .62, -.35, .25).part('gtr', 24, .42, .35, .12, hp=220, duck=.5).part('piano', 0, .38, -.3, .15, hp=250, duck=.5).part('brass', 61, .5, .1, .25, hp=200).part('bsn', 70, .55, .15, .2)
    H = [[(0, 74, 2), (2, 77, 2), (4, 81, 2), (6, 80, 2), (8, 81, 2), (10, 77, 2), (12, 74, 3)], [(2, 69, 2), (4, 74, 2), (6, 77, 2), (8, 76, 2), (10, 74, 2), (12, 69, 3)], [(0, 79, 2), (2, 82, 2), (4, 86, 2), (6, 85, 2), (8, 86, 2), (10, 82, 2), (12, 79, 3)], [(2, 81, 2), (4, 79, 2), (6, 76, 2), (8, 73, 2), (10, 76, 2), (12, 69, 3)],
         [(0, 74, 2), (2, 77, 2), (4, 81, 2), (6, 80, 2), (8, 81, 2), (10, 77, 2), (12, 74, 3)], [(0, 74, 2), (2, 77, 2), (4, 82, 2), (6, 81, 2), (8, 82, 2), (10, 77, 2), (12, 74, 3)], [(0, 73, 2), (2, 76, 2), (4, 79, 2), (6, 81, 2), (8, 82, 2), (10, 81, 2), (12, 79, 2), (14, 76, 2)], [(0, 74, 2), (4, 69, 2), (6, 68, 1), (8, 69, 2), (12, 74, 2)]]
    B = [[(0, 62, 2), (2, 65, 1), (6, 64, 1), (8, 62, 3)], [(2, 57, 2), (4, 62, 2), (8, 65, 3)], [(0, 67, 2), (2, 70, 1), (6, 69, 1), (8, 67, 3)], [(2, 64, 2), (4, 61, 2), (8, 57, 3)], [(0, 62, 2), (2, 65, 1), (6, 64, 1), (8, 62, 3)], [(0, 58, 2), (4, 62, 2), (8, 65, 3)], [(0, 64, 2), (4, 67, 2), (8, 70, 2), (12, 69, 2)], [(0, 62, 2), (8, 62, 2)]]
    C = [(62, 65, 69), (62, 65, 69), (62, 67, 70), (61, 64, 67), (62, 65, 69), (62, 65, 70), (61, 64, 67), (62, 65, 69)]
    bs = [(38, 41, 45, 44), (43, 41, 40, 41), (43, 46, 50, 46), (45, 43, 40, 37), (38, 41, 45, 48), (46, 50, 53, 50), (45, 49, 52, 49), (38, 45, 38, 37)]
    for b in range(bars(s)):
        a = b * 16; k = b % 8; q = b // 8; low = q % 4 == 2; big = q % 4 in (1, 3)
        if not low: s.line('clar', H[k], a, 92, 0, w, .8); big and s.line('mute', H[k], a, 84, 0 if q % 4 == 1 else -12, w, .7)
        else: s.line('bsn', B[k], a, 88, 0, w, .6); s.line('pizz', B[k], a + 8, 88, 12, w)
        for j, m in enumerate(bs[k]): s.n('bass', a + j * 4, m, 3.4, 95)
        for j in (0, 1, 2, 3):
            if b >= 1 and not low: s.hit(36, a + j * 4, 112)
            if b >= 2 or j % 2: s.hit(42, a + j * 4 + 2 + w, 70); (j % 2) and s.hit(42, a + j * 4, 45)
            if not low: s.chord('gtr', C[k], a + j * 4 + 2 + w, .9, 76, .06); big and s.chord('piano', [m + 12 for m in C[k]], a + j * 4 + 2 + w, .7, 70)
        for j in (4, 12): s.hit(39, a + j, 88); s.synth(K.snap(), a + j, .10, .2, .3); not low and b >= 4 and s.hit(38, a + j, 74)
        if not low and k in (1, 3, 5): s.line('pizz', [(14, C[k][0] + 24, 1), (15, C[k][1] + 24, 1)], a, 88)
        if q % 4 == 3 and k % 2 == 0: s.chord('brass', [m for m in C[k]], a, 1.5, 100); s.chord('brass', [m for m in C[k]], a + 6 + w, 1., 100)
        if k == 7 and not low: s.synth(K.riser(8 * s.st), a + 8, .08); [s.hit(38, a + 12 + j, 60 + j * 14) for j in range(4)]
        if k == 0 and b and not low: s.hit(49, a, 88)
    return s.out(.9)

def sunny(sec):
    """Ukulele, whistle and claps."""
    s = Song(126, sec, 2)
    s.part('drums', 'drums', .95, 0, .08).part('bass', 32, .7, 0, .03, duck=.3).part('uke', 24, .62, -.3, .1, hp=260).part('whis', 78, .5, .08, .3, hp=400).part('glock', 9, .34, .35, .3).part('mar', 12, .55, .3, .18).part('acc', 21, .3, -.15, .2, hp=300, duck=.4).part('tpt', 56, .42, .2, .22, hp=250).part('pizz', 45, .5, -.35, .2)
    H = [[(0, 79, 2), (3, 79, 2), (6, 81, 2), (8, 79, 3), (12, 84, 4)], [(0, 83, 3), (4, 79, 3), (8, 74, 6)], [(0, 76, 2), (3, 76, 2), (6, 79, 2), (8, 81, 3), (12, 84, 4)], [(0, 81, 3), (4, 77, 3), (8, 79, 3), (12, 81, 3)], [(0, 79, 2), (3, 79, 2), (6, 81, 2), (8, 79, 3), (12, 84, 4)], [(0, 83, 3), (4, 86, 3), (8, 83, 3), (12, 79, 3)], [(0, 81, 2), (3, 84, 2), (6, 86, 2), (8, 84, 3), (12, 81, 3)], [(0, 79, 3), (4, 83, 3), (8, 84, 6)]]
    P = [(0, 0), (2, 1), (3, 2), (6, 1), (8, 3), (10, 2), (12, 1), (14, 2)]
    C = [(60, 64, 67, 72), (59, 62, 67, 71), (57, 64, 69, 72), (57, 65, 69, 72), (60, 64, 67, 72), (59, 62, 67, 71), (57, 65, 69, 72), (59, 62, 67, 71)]; R = [36, 43, 45, 41, 36, 43, 41, 43]
    for b in range(bars(s)):
        a = b * 16; k = b % 8; q = b // 8; low = q % 4 == 2; big = q % 4 in (1, 3)
        for j, v in ((0, 92), (4, 84), (6, 66), (10, 74), (12, 88), (14, 66)): s.chord('uke', [m + 12 for m in (C[k] if j % 4 == 0 else C[k][::-1])], a + j, 1.8, v, .09)
        if not low: s.line('whis', H[k], a, 92, 0, 0, .9); big and s.line('glock', H[k], a, 80, 12); q % 4 == 3 and s.line('tpt', H[k], a, 82, -12, 0, .7)
        s.line('mar', [(st, C[k][i] + 12, 2) for st, i in P], a, 84) if low or big else None
        s.line('pizz', [(0, R[k] + 24, 1), (4, R[k] + 31, 1), (8, R[k] + 24, 1), (12, R[k] + 31, 1)], a, 84)
        if b >= 1: s.n('bass', a, R[k], 3, 98); s.n('bass', a + 6, R[k] + 7, 1.6, 84); s.n('bass', a + 8, R[k], 3, 94); s.n('bass', a + 14, R[k] + 7, 1.6, 84)
        if big: s.chord('acc', C[k], a, 15, 64)
        for j in (4, 12): s.hit(39, a + j, 104); b >= 4 and not low and s.hit(38, a + j, 66); s.synth(K.clap(), a + j, .10, -.2, .25)
        for j in range(0, 16, 2): b >= 1 and s.hit(54, a + j, 62 if j % 4 == 0 else 42)
        if b >= 2 and not low: s.hit(36, a, 108); s.hit(36, a + 8, 104); s.hit(36, a + 6, 74)
        if k == 7: [s.hit(38, a + 12 + j, 56 + j * 14) for j in range(4)]
        if k == 0 and b and not low: s.hit(49, a, 80)
    return s.out(.9)

def royal(sec):
    """A harpsichord from the 1700s over a modern trap beat."""
    s = Song(146, sec, 3)
    s.part('drums', 'drums', .8, 0, .05).part('harp', 6, .85, -.08, .2, hp=170, duck=.25).part('left', 6, .45, .2, .15, duck=.35).part('pizz', 45, .55, .35, .25).part('str', 48, .5, 0, .35, hp=220, duck=.45).part('flute', 73, .45, .2, .3).part('choir', 52, .42, 0, .4, hp=200, duck=.4)
    H = [[(0, 81, 2), (2, 80, 2), (4, 81, 2), (6, 76, 2), (8, 84, 2), (10, 83, 2), (12, 81, 2), (14, 76, 2)], [(0, 77, 2), (2, 76, 2), (4, 77, 2), (6, 72, 2), (8, 81, 2), (10, 79, 2), (12, 77, 2), (14, 72, 2)], [(0, 77, 2), (2, 76, 2), (4, 77, 2), (6, 74, 2), (8, 81, 2), (10, 79, 2), (12, 77, 2), (14, 74, 2)], [(0, 76, 2), (2, 75, 2), (4, 76, 2), (6, 71, 2), (8, 80, 2), (10, 78, 2), (12, 76, 2), (14, 80, 2)]]
    F = [[(0, 88, 6), (6, 86, 2), (8, 84, 8)], [(0, 84, 6), (6, 83, 2), (8, 81, 8)], [(0, 86, 6), (6, 84, 2), (8, 81, 8)], [(0, 83, 8), (8, 80, 4), (12, 83, 4)]]
    C = [(57, 60, 64), (57, 60, 65), (57, 62, 65), (56, 59, 64)]; R = [33, 29, 38, 28]; KP = [(0, 6, 11), (0, 10), (0, 6, 11), (0, 3, 10)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; e = b % 8; q = b // 8; low = q % 4 == 2; big = q % 4 in (1, 3)
        if not low or e >= 4: s.line('harp', H[k], a, 96, 0, 0, .95)
        else: s.line('pizz', [(st, m, l) for st, m, l in H[k] if st % 4 == 0], a, 92)
        big and s.line('pizz', H[k], a, 84, 0); [s.n('left', a + j, m - 12, 3, 80) for j in (0, 8) for m in C[k]]
        if big or low: s.chord('str', C[k], a, 15.6, 78); 
        if q % 4 == 3: s.line('flute', F[k], a, 88); s.chord('choir', [m + 12 for m in C[k]], a, 15.6, 80)
        if low: s.chord('choir', C[k], a, 15.6, 76)
        if b >= 1 and (not low or e >= 4):
            for i, j in enumerate(KP[k]): s.hit(36, a + j, 112); s.synth(K.b808(R[k] if j < 11 else R[k] + 12, min(5, 16 - j) * s.st), a + j, .21, 0, 0)
            s.hit(39, a + 8, 108); s.synth(K.clap(), a + 8, .12, 0, .2); s.hit(38, a + 8, 80)
            for j in range(0, 16, 2): s.synth(K.hat(), a + j, .075 if j % 4 == 0 else .05, .2, .03)
            if k in (1, 3): [s.synth(K.hat(), a + 12 + j * (2 / 3), .035 + .006 * j, .2, .03) for j in range(6)]
            if k == 2: [s.synth(K.hat(), a + 6 + j * .5, .04 + .008 * j, -.2, .03) for j in range(4)]
        if e == 7: s.synth(K.riser(8 * s.st), a + 8, .10)
        if e == 0 and b and not low: s.hit(49, a, 92)
    return s.out(1.1)

def waltz(sec):
    """A haunted music box waltz that grows into an orchestra."""
    s = Song(144, sec, 4)
    s.part('drums', 'drums', .6, 0, .2).part('box', 10, .9, .1, .45).part('cel', 8, .45, -.2, .4).part('pizz', 45, .55, -.3, .3).part('cb', 43, .6, 0, .15).part('vc', 42, .6, .25, .35).part('trem', 44, .4, 0, .45, hp=200).part('choir', 52, .5, 0, .5, hp=200).part('vln', 40, .42, -.2, .4).part('bsn', 70, .4, .25, .25).part('bell', 14, .4, 0, .5)
    M = [[(0, 76, 4), (4, 81, 4), (8, 84, 4)], [(0, 83, 6), (6, 84, 2), (8, 80, 4)], [(0, 81, 4), (4, 83, 4), (8, 84, 4)], [(0, 83, 4), (4, 80, 4), (8, 76, 4)], [(0, 86, 4), (4, 84, 4), (8, 81, 4)], [(0, 84, 4), (4, 83, 4), (8, 81, 4)], [(0, 80, 4), (4, 83, 4), (8, 89, 4)], [(0, 88, 8), (8, 81, 4)]]
    V = [[(0, 57, 12)], [(0, 56, 8), (8, 59, 4)], [(0, 60, 12)], [(0, 59, 8), (8, 56, 4)], [(0, 62, 8), (8, 65, 4)], [(0, 64, 8), (8, 60, 4)], [(0, 59, 8), (8, 62, 4)], [(0, 60, 8), (8, 57, 4)]]
    C = [(57, 60, 64), (56, 59, 64), (57, 60, 64), (56, 59, 64), (57, 62, 65), (57, 60, 64), (56, 59, 62), (57, 60, 64)]; R = [45, 40, 45, 40, 38, 45, 40, 45]
    for b in range(int(sec / (12 * s.st)) + 1):
        a = b * 12; k = b % 8; q = b // 8; low = q % 5 == 3; big = q % 5 in (2, 4)
        s.line('box', M[k], a, 96); (k == 7 or low) and s.line('cel', [(0, C[k][0] + 24, 2), (2, C[k][1] + 24, 2), (4, C[k][2] + 24, 2), (6, C[k][0] + 36, 2), (8, C[k][2] + 24, 2), (10, C[k][1] + 24, 2)], a, 74)
        if not low: s.n('cb', a, R[k], 4, 96); [s.chord('pizz', C[k], a + j, 1, 72) for j in (4, 8)]
        if q >= 1: s.line('vc', V[k], a, 84, -12 if low else 0); not low and [s.chord('bsn', C[k][:2], a + j, 1.4, 62) for j in (4, 8)]
        if q >= 1 or b >= 4: s.synth(K.thump(), a, .34, 0, .1); s.synth(K.thump(), a + 2.4, .2, 0, .1)
        if big or low: s.chord('trem', C[k], a, 11.8, 80)
        if big: s.line('vln', M[k], a, 88, 0, 0, .95); s.chord('choir', C[k], a, 11.8, 84); [s.hit(54, a + j, 46) for j in (4, 8)]; k % 2 == 0 and s.hit(36, a, 90)
        if k == 0 and b: s.n('bell', a, 57, 12, 90)
        if k == 7: s.synth(K.riser(8 * s.st), a + 4, .07, 0, .3)
    return s.out(2.2)

def chase(sec):
    """Ticking clock, racing strings and big drums."""
    s = Song(120, sec, 5)
    s.part('drums', 'drums', .75, 0, .15).part('vc', 42, .7, -.25, .15, duck=.2).part('vla', 48, .5, .25, .2, hp=160, duck=.25).part('pizz', 45, .5, .3, .22).part('pno', 0, .72, 0, .3).part('box', 8, .32, .25, .4).part('vln', 48, .55, -.1, .35, hp=250, duck=.2).part('choir', 52, .4, 0, .45, hp=200, duck=.25).part('low', 58, .5, 0, .25, lp=900).part('taiko', 116, .7, 0, .25).part('cb', 43, .5, 0, .1, duck=.3)
    M = [[(0, 74, 3), (3, 76, 3), (6, 77, 6), (12, 76, 4)], [(0, 74, 3), (3, 76, 3), (6, 77, 6), (12, 81, 4)], [(0, 82, 3), (3, 81, 3), (6, 79, 6), (12, 77, 4)], [(0, 76, 6), (6, 77, 2), (8, 76, 4), (12, 73, 4)]]
    O = [(0, 0, 3, 0, 7, 0, 6, 7), (0, 0, 4, 0, 7, 0, 11, 7), (0, 0, 3, 0, 7, 0, 5, 7), (0, 0, 4, 0, 7, 0, 10, 7)]; R = [50, 46, 43, 45]; C = [(62, 65, 69), (58, 62, 65), (58, 62, 67), (57, 61, 64)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; e = b % 8; q = b // 8; low = q % 4 == 2; big = q % 4 in (1, 3)
        for j in range(16):
            m = R[k] + O[k][j // 2]; acc = j % 4 == 0 or j == 6
            if not low: s.n('vc', a + j, m, .7, 104 if acc else 70); j % 2 == 0 and s.n('pizz', a + j, m + 12, .7, 92 if acc else 66); big and s.n('vla', a + j, m + 12, .7, 92 if acc else 62)
            elif j % 4 == 0: s.n('pizz', a + j, m + 12, .7, 84)
        for j in range(4): s.hit(76 if j % 2 == 0 else 77, a + j * 4, 66); s.synth(K.tick(j % 2 == 0), a + j * 4, .09, .3, .25)
        s.line('pno', M[k], a, 92, 0); s.line('pno', M[k], a, 74, -12); s.line('box', M[k], a, 72, 12)
        s.n('cb', a, R[k] - 12, 15, 90)
        if big: s.line('vln', M[k], a, 90); s.chord('choir', C[k], a, 15.6, 80)
        if low: s.chord('choir', C[k], a, 15.6, 82)
        if b >= 1 and not low:
            for j, v in ((0, 110), (3, 70), (6, 92), (8, 104), (11, 74), (14, 88)): s.n('taiko', a + j, 45 if v > 90 else 50, 2, v)
            s.hit(36, a, 108); s.hit(36, a + 6, 86); s.hit(36, a + 8, 100)
        if big: s.hit(39, a + 4, 84); s.hit(39, a + 12, 92); [s.hit(42, a + j, 52 if j % 4 else 66) for j in range(0, 16, 2)]
        if e == 0: s.chord('low', (R[k] - 12, R[k] - 5), a, 12, 112); b and s.hit(49, a, 90)
        if e == 7: s.synth(K.riser(16 * s.st), a, .11, 0, .3); [s.n('taiko', a + 8 + j, 45, 1, 66 + j * 6) for j in range(8)]
    return s.out(1.6)
def theme(sec):
    """The Historically Feral theme: one tune for every story. Music box and tiptoeing strings (curious, a bit eerie),
    then harpsichord over a modern beat (fun), a ticking breakdown (tense), and everything together for the ending."""
    s = Song(140, sec, 7)
    s.part('drums', 'drums', .75, 0, .06).part('box', 10, .62, .12, .4).part('harp', 6, .8, -.08, .2, hp=170, duck=.22).part('arp', 6, .34, .3, .15, hp=250, duck=.35).part('pizz', 45, .72, -.3, .25).part('clar', 71, .5, .2, .22, hp=180).part('str', 48, .42, 0, .35, hp=220, duck=.45).part('vc', 42, .5, -.2, .18, duck=.25).part('choir', 52, .34, 0, .45, hp=220, duck=.4).part('brass', 61, .42, .1, .25, hp=200).part('cb', 43, .5, 0, .08, duck=.3)
    H = [[(0, 81, 3), (3, 84, 3), (6, 83, 2), (8, 76, 4), (14, 80, 2)], [(0, 81, 3), (3, 84, 3), (6, 83, 2), (8, 77, 4), (14, 80, 2)], [(0, 81, 3), (3, 86, 3), (6, 84, 2), (8, 77, 3), (12, 81, 3)], [(0, 83, 3), (3, 80, 3), (6, 76, 2), (8, 80, 2), (10, 83, 2), (12, 88, 4)],
         [(0, 81, 3), (3, 84, 3), (6, 83, 2), (8, 76, 4), (14, 80, 2)], [(0, 81, 3), (3, 84, 3), (6, 88, 2), (8, 86, 3), (12, 84, 3)], [(0, 86, 3), (3, 84, 3), (6, 81, 2), (8, 83, 2), (10, 84, 2), (12, 86, 3)], [(0, 83, 3), (3, 80, 3), (6, 83, 2), (8, 81, 6)]]
    C = [(57, 60, 64), (57, 60, 65), (57, 62, 65), (56, 59, 64)] * 2; R = [33, 29, 38, 28] * 2; KP = [(0, 6, 11), (0, 10), (0, 6, 11), (0, 3, 10)]
    for b in range(bars(s)):
        a = b * 16; k = b % 8; q = b // 8; low = q % 4 == 2; full = q % 4 == 3; soft = q == 0 and b < 4; c2 = C[0] if k == 7 else C[k]
        s.line('box', H[k], a, 96 if soft or low else 74, 0 if soft or low else 12)
        if soft or low: s.line('pizz', H[k], a, 82, -12, 0, .5); [s.synth(K.tick(j % 2 == 0), a + j * 4, .10, .3, .25) for j in range(4)]
        else:
            s.line('harp', H[k], a, 98); s.line('harp', H[k], a, 78, -12)
            s.line('arp', [(j, ((C[k] if j < 8 else c2) + ((C[k] if j < 8 else c2)[0] + 12,))[(0, 1, 2, 3, 2, 1, 2, 1)[j // 2]] + 12, 2) for j in range(0, 16, 2)], a, 76)
            s.line('pizz', [(j, (C[k] if j < 8 else c2)[i], 1) for j, i in ((2, 1), (4, 2), (6, 1), (10, 1), (12, 2), (14, 1))], a, 80, 12)
        if q % 4 == 1 and b >= 8 or full: s.line('clar', H[k], a, 86, -12, 0, .75)
        if low or full: s.chord('choir', C[k], a, 7.8, 80); s.chord('choir', c2, a + 8, 7.8, 78)
        if full or q % 4 == 1: s.chord('str', C[k], a, 7.8, 78); s.chord('str', c2, a + 8, 7.8, 76)
        if low or full: [s.n('vc', a + j, (R[k] if j < 8 else c2[0] - 24) + (24 if R[k] < 34 else 12) + (0, 0, 7, 0)[j // 2 % 4], 1.4, 98 if j % 8 == 0 else 72) for j in range(0, 16, 2)]
        if full and k % 2 == 0: s.chord('brass', C[k], a, 2, 104); s.chord('brass', C[k], a + 6, 1.5, 98)
        s.n('cb', a, R[k] + (12 if R[k] < 34 else 0), 7, 88)
        if soft: b >= 2 and [s.hit(39, a + j, 70) for j in (8,)]; [s.synth(K.snap(), a + 8, .12, .2, .3)]
        elif low: s.synth(K.thump(), a, .36, 0, .1); s.synth(K.thump(), a + 3, .22, 0, .1); s.synth(K.snap(), a + 8, .12, .2, .3)
        else:
            for j in KP[k % 4]: s.hit(36, a + j, 112); s.synth(K.b808(R[k] if j < 11 else R[k] + 12, min(5, 16 - j) * s.st), a + j, .17, 0, 0)
            s.hit(39, a + 8, 108); s.hit(38, a + 8, 82); s.synth(K.clap(), a + 8, .11, 0, .2)
            for j in range(0, 16, 2): s.synth(K.hat(), a + j, .07 if j % 4 == 0 else .045, .2, .03)
            if k % 2: [s.synth(K.hat(), a + 12 + j * (2 / 3), .032 + .006 * j, .2, .03) for j in range(6)]
            if full: [s.hit(54, a + j, 50) for j in (4, 12)]
        if (q == 0 and b == 3) or k == 7: s.synth(K.riser(8 * s.st), a + 8, .10); [s.hit(38, a + 12 + j, 54 + j * 15) for j in range(4)]
        if b == 4 or (k == 0 and b and not low): s.hit(49, a, 92)
    return s.out(1.2)
_hey = {}
def hey(word='Hey!'):
    """A little crowd shouting, made from the narrator model's other voices."""
    if word not in _hey:
        import voice as V; k = V.kokoro(); out = np.zeros(int(.75 * SR)); r = np.random.default_rng(2)
        for i, vo in enumerate(('am_michael', 'am_fenrir', 'af_bella', 'am_puck', 'af_nicole', 'am_adam', 'af_sarah', 'bm_george')):
            try: x, sr = k.create(word, voice=vo, speed=1.15, lang='en-us')
            except Exception as e: continue
            x = V.trim(np.asarray(x, float)); q = r.uniform(.97, 1.06) * sr / SR; x = np.interp(np.arange(0, len(x) - 1, q), np.arange(len(x)), x)[:int(.5 * SR)]; f = min(len(x), int(.08 * SR)); x[-f:] *= np.linspace(1, 0, f); j = int(r.uniform(0, .018) * SR); out[j:j + len(x)] += x / (np.abs(x).max() + 1e-6)
        out = filt(filt(out, 300, 'high'), 6000); _hey[word] = np.tanh(out / np.abs(out).max() * 2.2) * .8
    return _hey[word]
def _groove(s, a, b, R2, trap=True):
    """Kick, clap, hats and an 808 that follows the chords. R2 is the root for each half bar."""
    for j in ((0, 3, 8, 11) if b % 2 == 0 else (0, 3, 6, 10)): s.hit(36, a + j, 112); s.synth(K.b808(R2[j // 8], 2.6 * s.st), a + j, .19, 0, 0)
    for j in (4, 12): s.hit(39, a + j, 110); s.hit(38, a + j, 78); s.synth(K.clap(), a + j, .13, 0, .2)
    for j in range(0, 16, 2): s.synth(K.hat(), a + j, .07 if j % 4 else .045, .2, .03)
    if b % 4 == 3: [s.synth(K.hat(), a + 14 + j * .5, .04 + .01 * j, .2, .03) for j in range(4)]
def _fill(s, a): s.synth(K.riser(8 * s.st), a + 8, .10); [s.hit(38, a + 12 + j, 60 + j * 15) for j in range(4)]
def stomp(sec):
    """Five note strut everybody can hum, answered by a crowd."""
    s = Song(104, sec, 11)
    s.part('drums', 'drums', .85, 0, .06).part('pizz', 45, .9, -.15, .18).part('harp', 6, .72, .12, .16, hp=170, duck=.2).part('bari', 67, .5, .1, .12, hp=90, duck=.2).part('tpt', 59, .55, .2, .2, hp=220).part('gtr', 24, .4, .35, .1, hp=240, duck=.4).part('box', 10, .42, -.2, .35).part('str', 48, .42, 0, .3, hp=240, duck=.45).part('cb', 32, .5, 0, .04, duck=.3)
    A = [(0, 69, 1.4), (2, 72, 1), (3, 76, 2.4), (6, 74, 1.4), (8, 76, 3)]; H = [A, [(0, 72, 1.4), (2, 74, 1), (3, 72, 2.4), (6, 69, 1.4), (8, 67, 1.6), (10, 69, 3)], A, [(0, 72, 1.4), (2, 74, 1), (3, 72, 2.4), (6, 71, 1.4), (8, 68, 1.6), (10, 69, 3)]]
    C = [((57, 60, 64),) * 2, ((57, 60, 65), (55, 60, 64)), ((57, 60, 64),) * 2, ((56, 59, 64), (57, 60, 64))]; R = [(33, 33), (29, 36), (33, 33), (28, 33)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; q = b // 8; low = q % 3 == 1 and b % 8 < 4 and b >= 8; full = q % 3 == 2 or (q % 3 == 1 and b % 8 >= 4)
        s.line('pizz', H[k], a, 100); s.line('pizz', H[k], a, 84, 12)
        if not low: s.line('harp', H[k], a, 96, 12); s.line('bari', H[k], a, 92, -24, 0, .8)
        else: s.line('box', H[k], a, 92, 12)
        if full: s.line('tpt', H[k], a, 92, 0, 0, .8); [s.chord('str', C[k][h], a + h * 8, 7.8, 78) for h in (0, 1)]
        for j in (2, 6, 10, 14): not low and s.chord('gtr', [m + 12 for m in C[k][j // 8]], a + j, .8, 78, .05)
        if low: [s.synth(K.snap(), a + j, .16, .1, .25) for j in (4, 12)]; [s.n('cb', a + j, R[k][j // 8] + 12, 3, 92) for j in (0, 8)]; [s.synth(K.tick(j % 8 == 0), a + j, .09, .3, .2) for j in range(0, 16, 4)]
        else: _groove(s, a, b, R[k])
        if k in (0, 2) and (b >= 2): s.synth(hey(), a + 12, .17 if not low else .10, 0, .3)
        if b % 8 == 7 or (low and b % 8 == 3): _fill(s, a)
        if b % 8 == 0 and b: s.hit(49, a, 88)
    return s.out(.9)
def hum(sec):
    """A tune you can whistle after hearing it once."""
    s = Song(112, sec, 12)
    s.part('drums', 'drums', .85, 0, .06).part('whis', 78, .7, .05, .28, hp=400).part('pizz', 45, .62, -.3, .2).part('uke', 24, .5, .3, .1, hp=260, duck=.35).part('harp', 6, .5, -.15, .16, hp=200, duck=.2).part('tuba', 58, .55, 0, .06, duck=.2).part('clar', 71, .5, .2, .2, hp=180).part('box', 10, .42, -.2, .35).part('str', 48, .4, 0, .3, hp=240, duck=.4)
    A = [(0, 76, 2), (2, 76, 1.6), (4, 79, 2), (6, 76, 2), (8, 74, 2), (10, 72, 2), (12, 74, 3)]; H = [A, [(0, 74, 2), (2, 74, 1.6), (4, 76, 2), (6, 74, 2), (8, 71, 2), (10, 69, 2), (12, 67, 3)], A[:4] + [(8, 81, 4), (12, 79, 3)], [(0, 76, 2), (2, 76, 1.6), (4, 74, 2), (6, 71, 2), (8, 69, 6)]]
    C = [((57, 60, 64),) * 2, ((55, 59, 62),) * 2, ((57, 60, 65),) * 2, ((56, 59, 64), (57, 60, 64))]; R = [(33, 33), (31, 31), (29, 29), (28, 33)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; q = b // 8; low = q % 3 == 1 and b % 8 < 4 and b >= 8; full = q % 3 == 2 or (q % 3 == 1 and b % 8 >= 4)
        s.line('box' if low else 'whis', H[k], a, 94, 12 if low else 0, 0, .92); s.line('pizz', H[k], a, 84, 0)
        for j in range(0, 16, 4): [s.n('tuba', a + j, R[k][j // 8] + (12 if j % 8 == 0 else 19), 1.6, 94)]; s.chord('uke', [m + 12 for m in C[k][j // 8]], a + j + 2, 1., 82, .07)
        if full or (q == 0 and b >= 4): s.line('harp', H[k], a, 90)
        if full: s.line('clar', H[k], a, 86, -12); [s.chord('str', C[k][h], a + h * 8, 7.8, 76) for h in (0, 1)]
        if low: [s.synth(K.snap(), a + j, .16, .1, .25) for j in (4, 12)]
        else: _groove(s, a, b, R[k])
        if k in (1, 3): s.synth(hey(), a + 14 if k == 1 else a + 14, .15, 0, .3)
        if b % 8 == 7 or (low and b % 8 == 3): _fill(s, a)
        if b % 8 == 0 and b: s.hit(49, a, 84)
    return s.out(.9)
def bounce(sec):
    """Fast harpsichord dance riff with an off beat bass."""
    s = Song(126, sec, 13)
    s.part('drums', 'drums', .85, 0, .05).part('harp', 6, .9, -.05, .16, hp=170, duck=.25).part('pizz', 45, .55, .3, .2).part('sax', 65, .45, .15, .18, hp=200).part('bass', 38, .62, 0, .02, lp=1800, duck=.6).part('str', 48, .45, 0, .3, hp=240, duck=.65).part('box', 10, .45, -.2, .35).part('brass', 61, .45, .1, .2, hp=220, duck=.3)
    A = [(0, 81, 1.4), (2, 81, 1), (3, 84, 2.4), (6, 81, 1.4), (8, 79, 1.4), (10, 79, 1), (11, 81, 2.4), (14, 76, 1.6)]; H = [A, [(0, 81, 1.4), (2, 81, 1), (3, 84, 2.4), (6, 86, 1.4), (8, 84, 1.6), (10, 81, 1.6), (12, 79, 3)], A, [(0, 77, 1.4), (2, 77, 1), (3, 81, 2.4), (6, 80, 1.4), (8, 76, 1.6), (10, 80, 1.6), (12, 83, 3)]]
    C = [((57, 60, 64),) * 2, ((57, 60, 64), (55, 60, 64)), ((57, 60, 65),) * 2, ((57, 60, 65), (56, 59, 64))]; R = [(45, 45), (45, 48), (41, 41), (41, 40)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; q = b // 8; low = q % 3 == 1 and b % 8 < 4 and b >= 8; full = q % 3 == 2 or (q % 3 == 1 and b % 8 >= 4)
        s.line('box' if low else 'harp', H[k], a, 98); not low and s.line('harp', H[k], a, 82, -12); s.line('pizz', H[k], a, 84, -12 if low else 0)
        if full: s.line('sax', H[k], a, 88, -12, 0, .8); s.chord('brass', C[k][0], a, 1.4, 104); s.chord('brass', C[k][1], a + 11, 1.4, 98)
        if not low: [s.chord('str', C[k][h], a + h * 8, 7.8, 78) for h in (0, 1)]
        for j in range(0, 16, 4):
            if not low: s.hit(36, a + j, 116); s.n('bass', a + j + 2, R[k][j // 8], 1.6, 104); s.synth(K.hat(1), a + j + 2, .07, .2, .03); s.synth(K.hat(), a + j, .03, .2, .03); s.synth(K.hat(), a + j + 3, .03, -.2, .03)
            else: s.n('bass', a + j, R[k][j // 8], 1.2, 88)
        for j in (4, 12): s.synth(K.snap(), a + j, .14, .1, .25) if low else (s.hit(39, a + j, 110), s.synth(K.clap(), a + j, .13, 0, .2))
        if k in (1, 3) and b >= 1: s.synth(hey(), a + 14, .15, 0, .3)
        if b % 8 == 7 or (low and b % 8 == 3): _fill(s, a)
        if b % 8 == 0 and b: s.hit(49, a, 84)
    return s.out(.8)
def feral(sec):
    """The Historically Feral theme: the whistle tune over the harpsichord dance beat."""
    s = Song(122, sec, 21)
    s.part('drums', 'drums', .85, 0, .05).part('whis', 78, .74, .05, .28, hp=400).part('harp', 6, .74, -.12, .16, hp=170, duck=.25).part('pizz', 45, .55, .3, .2).part('uke', 24, .36, .35, .1, hp=260, duck=.45).part('bass', 38, .6, 0, .02, lp=1800, duck=.6).part('str', 48, .42, 0, .3, hp=240, duck=.6).part('box', 10, .55, -.1, .38).part('sax', 65, .4, .15, .18, hp=200).part('brass', 61, .42, .1, .2, hp=220, duck=.3).part('choir', 52, .34, 0, .4, hp=220, duck=.3)
    A = [(0, 76, 2), (2, 76, 1.6), (4, 79, 2), (6, 76, 2), (8, 74, 2), (10, 72, 2), (12, 74, 3)]; H = [A, [(0, 74, 2), (2, 74, 1.6), (4, 76, 2), (6, 74, 2), (8, 71, 2), (10, 69, 2), (12, 67, 3)], A[:4] + [(8, 81, 4), (12, 79, 3)], [(0, 76, 2), (2, 76, 1.6), (4, 74, 2), (6, 71, 2), (8, 69, 6)]]
    rf = lambda *m: [(t, n, l) for (t, l), n in zip(((0, 1.4), (2, 1), (3, 2.4), (6, 1.4), (8, 1.6), (10, 1.6), (12, 3)), m)]
    F = [rf(81, 81, 84, 81, 88, 84, 81), rf(79, 79, 83, 79, 86, 83, 79), rf(77, 77, 81, 77, 84, 81, 77), rf(76, 76, 80, 83, 81, 81, 81)[:5]]
    C = [((57, 60, 64),) * 2, ((55, 59, 62),) * 2, ((57, 60, 65),) * 2, ((56, 59, 64), (57, 60, 64))]; R = [(45, 45), (43, 43), (41, 41), (40, 45)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; e = b % 16; low = b >= 8 and e in (8, 9, 10, 11); riff = e in (4, 5, 6, 7); full = b >= 12 and not low and not riff
        # tune, answer, quiet, everything
        if low: s.line('box', H[k], a, 98, 12); s.line('pizz', H[k], a, 80, 0); s.chord('choir', C[k][0], a, 7.8, 80); s.chord('choir', C[k][1], a + 8, 7.8, 80); [s.synth(K.tick(j % 8 == 0), a + j, .10, .3, .2) for j in range(0, 16, 4)]
        elif riff: s.line('harp', F[k], a, 98); s.line('harp', F[k], a, 84, -12); s.line('sax', F[k], a, 84, -12, 0, .8)
        else: s.line('whis', H[k], a, 96, 0, 0, .92); s.line('pizz', H[k], a, 84); s.line('harp', F[k] if full else H[k], a, 80 if full else 86, -12 if full else 0)
        if not low: [s.chord('str', C[k][h], a + h * 8, 7.8, 78 if full or riff else 62) for h in (0, 1)]; [s.chord('uke', [m + 12 for m in C[k][j // 8]], a + j + 2, 1., 80, .07) for j in range(0, 16, 4)]
        if full or riff: s.chord('brass', C[k][0], a, 1.4, 104); full and s.chord('brass', C[k][1], a + 8, 1.4, 98)
        for j in range(0, 16, 4):
            if not low: s.hit(36, a + j, 116); s.n('bass', a + j + 2, R[k][j // 8], 1.6, 104); s.synth(K.hat(1), a + j + 2, .065, .2, .03); s.synth(K.hat(), a + j, .03, .2, .03); s.synth(K.hat(), a + j + 3, .03, -.2, .03)
            else: s.n('bass', a + j, R[k][j // 8], 1.2, 88)
        for j in (4, 12): s.synth(K.snap(), a + j, .15, .1, .25) if low else (s.hit(39, a + j, 110), s.synth(K.clap(), a + j, .13, 0, .2))
        if k in (1, 3) and not low: s.synth(hey(), a + 14, .15, 0, .3)
        if k == 3: _fill(s, a)
        if k == 0 and b and not low: s.hit(49, a, 84)
    return s.out(.9)
_C = [((57, 60, 64),) * 2, ((55, 59, 62),) * 2, ((57, 60, 65),) * 2, ((56, 59, 64), (57, 60, 64))]
def tiptoe(sec):
    """Soft and bouncy: marimba and plucked strings over finger snaps and a round bass. The beat eases in."""
    s = Song(116, sec, 31); w = .3
    s.part('drums', 'drums', .55, 0, .05).part('mar', 12, .95, -.12, .16).part('pizz', 45, .7, .25, .2).part('bass', 32, .85, 0, .03, duck=.25).part('box', 10, .5, .15, .35, lp=5000).part('gtr', 24, .4, -.35, .1, hp=220, duck=.4).part('harp', 6, .42, .1, .14, hp=170, lp=4500, duck=.2).part('ep', 4, .4, 0, .2, hp=160, duck=.4).part('clar', 71, .34, -.2, .22, lp=3500)
    # a two bar question and answer in the middle of the keyboard; the same rhythm every time
    Q_ = lambda m: [(t, n, l) for (t, l), n in zip(((0, 1.5), (3, 1.5), (6, 1.5), (8, 1.5), (11, 1.5), (14, 1.5)), m)]
    H = [Q_((69, 72, 76, 74, 72, 69)), Q_((67, 71, 74, 72, 71, 67)), Q_((65, 69, 72, 71, 69, 65)), [(0, 64, 1.5), (3, 68, 1.5), (6, 71, 1.5), (8, 69, 5)]]
    N = [[(0, 76, 2), (4, 79, 2), (6, 76, 2), (8, 74, 2), (12, 72, 3)], [(0, 74, 2), (4, 76, 2), (6, 74, 2), (8, 71, 5)], [(0, 72, 2), (4, 76, 2), (6, 72, 2), (8, 69, 2), (12, 72, 3)], [(0, 71, 2), (4, 72, 2), (6, 71, 2), (8, 69, 6)]]
    R = [(45, 45), (43, 43), (41, 41), (40, 45)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; e = b % 16; low = b >= 8 and e in (8, 9, 10, 11); top = e in (4, 5, 6, 7, 12, 13, 14, 15)
        s.line('mar', H[k], a, 98 if not top else 84, 0, w); s.line('pizz', H[k], a, 86, 0 if low else 12, w, .6)
        if top or low: s.line('box', N[k], a, 88, 0 if low else 12, w)
        if top and b >= 8: s.line('harp', H[k], a, 84, 0, w); s.line('clar', N[k], a, 78, -12, w, .9)
        for j, o, v in ((0, 0, 100), (3, 0, 76), (6, 7, 88), (8, 0, 98), (11, 0, 74), (14, 7, 84)): (j in (0, 6, 8, 14) or not low) and s.n('bass', a + j, R[k][j // 8] + o, 1.9, v)
        for j in (4, 12): s.synth(K.snap(), a + j, .17, .12, .25); (b >= 4 and not low) and s.synth(K.clap(), a + j, .05, -.1, .25)
        if b >= 2 and not low: [s.chord('gtr', _C[k][j // 8], a + j + 2 + w, .9, 72, .06) for j in range(0, 16, 4)]; [s.synth(K.shaker(), a + j + (w if j % 4 == 2 else 0), .10 if j % 4 else .06, .3, .03) for j in range(0, 16, 2)]
        if b >= 4 and not low: [s.synth(K.kick(), a + j, .34) or s.kicks.append((a + j) * s.st) for j in (0, 4, 8, 12)]; s.chord('ep', _C[k][0], a, 7.6, 70); s.chord('ep', _C[k][1], a + 8, 7.6, 70)
        if k == 3 and (b == 3 or low): s.synth(K.riser(6 * s.st), a + 10, .05)
    return s.out(.9)
def pocket(sec):
    """Laid back head nodder: warm keys, kalimba hook, deep bass and snaps."""
    s = Song(94, sec, 32); w = .35
    s.part('drums', 'drums', .5, 0, .05).part('ep', 4, .8, 0, .22, hp=140, duck=.45).part('kal', 108, .85, .12, .28).part('box', 10, .4, -.2, .35, lp=5000).part('pizz', 45, .6, -.3, .22).part('bass', 32, .45, 0, .03, duck=.3).part('gtr', 24, .4, .35, .14, hp=200).part('str', 48, .26, 0, .35, hp=240, lp=4000, duck=.4)
    H = [[(0, 76, 1.5), (3, 76, 1), (4, 74, 1.5), (6, 72, 1.5), (8, 69, 2), (11, 72, 1), (12, 74, 2)], [(0, 74, 1.5), (3, 74, 1), (4, 72, 1.5), (6, 71, 1.5), (8, 67, 4)], [(0, 76, 1.5), (3, 76, 1), (4, 74, 1.5), (6, 72, 1.5), (8, 69, 2), (11, 72, 1), (12, 76, 2)], [(0, 74, 1.5), (3, 72, 1), (4, 71, 1.5), (6, 68, 1.5), (8, 69, 5)]]
    V = [(57, 60, 64, 67), (55, 59, 62, 64), (53, 57, 60, 64), (56, 59, 62, 64)]; R = [33, 31, 29, 28]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; e = b % 12; low = b >= 8 and e in (8, 9); full = b >= 4 and not low
        s.line('kal', H[k], a, 96, 0, w); s.line('pizz', [(t, m, l) for t, m, l in H[k] if t % 4 == 0], a, 82, -12, w); full and (e >= 4) and s.line('box', H[k], a, 78, 12, w)
        s.chord('ep', V[k], a, 6.5, 80, .12); s.chord('ep', V[k] if k < 3 else (57, 60, 64, 67), a + 8 + w * 2, 5, 66, .1)
        for j in (4, 12): s.synth(K.snap(), a + j, .17, .12, .3); full and s.synth(K.clap(), a + j, .06, -.1, .25)
        if b >= 1 and not low:
            for j in ((0, 7, 10) if b % 2 == 0 else (0, 3, 10)): s.synth(K.kick(), a + j, .36); s.kicks.append((a + j) * s.st); s.synth(K.b808(R[k] if (k < 3 or j < 8) else 33, 3.4 * s.st), a + j, .17, 0, 0); s.n('bass', a + j, (R[k] if (k < 3 or j < 8) else 33) + 12, 3, 84)
            [s.synth(K.hat(), a + j + (w if j % 4 == 2 else 0), .045 if j % 4 else .03, .2, .04) for j in range(0, 16, 2)]
        if full: [s.n('gtr', a + j + (w if j % 4 == 2 else 0), V[k][i] + 12, 1.6, 64) for j, i in ((2, 0), (6, 2), (10, 1), (14, 3))]; e >= 4 and s.chord('str', V[k][:3], a, 15.5, 70)
    return s.out(1.1)
def sub(m, d):
    """Deep bass with enough edge to be heard on a phone."""
    t = T(d); f = K.hz(m); ph = 2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-t * 55))) / SR; x = np.sin(ph) * np.exp(-t * .9); return (np.tanh(2.6 * x) * .75 + .18 * filt(np.tanh(6 * x), [180, 900], 'band')) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .06).clip(0)
_GH = [[(0, 67, 1.6), (3, 70, 1.6), (6, 74, 1.6), (8, 73, 1.6), (11, 74, 1.6), (14, 70, 1.6)], [(0, 67, 1.6), (3, 70, 1.6), (6, 75, 1.6), (8, 74, 2.5), (12, 70, 2.5)], [(0, 67, 1.6), (3, 70, 1.6), (6, 74, 1.6), (8, 73, 1.6), (11, 74, 1.6), (14, 79, 1.6)], [(0, 78, 1.6), (3, 74, 1.6), (6, 72, 1.6), (8, 69, 2.5), (12, 66, 2.5)]]
_GC = [(55, 58, 62), (55, 58, 63), (55, 58, 62), (54, 57, 62)]; _GR = [31, 27, 31, 26]
def _low(m): return m if m >= 29 else m + 12
def lurk(sec, lead='pluck'):
    """Slow dark beat, very deep bass, and one small sneaky tune that keeps coming back."""
    s = Song(136, sec, 41)
    s.part('drums', 'drums', .4, 0, .05).part('pizz', 45, .85, -.12, .22).part('box', 10, .42, .18, .38, lp=5500).part('harp', 6, .5 if lead == 'pluck' else .8, .1, .16, hp=170, lp=5000, duck=.2).part('mar', 12, .45, -.25, .2).part('choir', 52, .3, 0, .45, hp=200, lp=2500, duck=.45).part('str', 48, .3, 0, .35, hp=220, lp=3000, duck=.45).part('vc', 42, .4, .25, .22, lp=2500).part('clar', 71, .36, .2, .25, lp=3500)
    KP = [(0, 7, 11), (0, 6, 14), (0, 7, 11), (0, 3, 10)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; e = b % 16; low = b >= 8 and e in (8, 9); q = b // 4; B2 = q % 4 == 1; full = b >= 12 and not low; H = _GH[k]; r = _low(_GR[k])
        main, other = ('pizz', 'harp') if lead == 'pluck' else ('harp', 'pizz')
        s.line(main, H, a, 98); (q % 2 == 1 or low) and s.line('box', H, a, 80, 12); full and s.line(other, H, a, 84, -12 if lead == 'pluck' else 0); B2 and s.line('mar', H, a, 82, 12 if lead == 'pluck' else 0)
        if full and k in (1, 3): s.line('clar', [(8, H[-2][1], 3), (12, H[-1][1], 4)], a, 82)
        if b >= 2 or low: s.chord('choir' if B2 or low else 'str', _GC[k], a, 15.4, 74)
        if q % 4 >= 2: [s.n('vc', a + j, _GC[k][0] - 12, 1.3, 92 if j == 0 else 74) for j in (0, 3, 6, 8, 11, 14)]
        if low: s.synth(sub(r, 15 * s.st), a, .62, 0, 0); [s.synth(K.tick(j == 0), a + j, .09, .3, .2) for j in (0, 4, 8, 12)]
        else:
            for i, j in enumerate(KP[k]):
                nx = (KP[k] + (16,))[i + 1]; s.synth(sub(r + (12 if (k == 3 and i == 2) else 0), min(7, nx - j) * s.st * .98), a + j, .78, 0, 0)
                if b >= 2: s.synth(K.kick(), a + j, .62); s.kicks.append((a + j) * s.st)
            if b >= 2: s.synth(K.clap(), a + 8, .30, 0, .22); s.synth(K.snare(), a + 8, .16, 0, .15)
            else: s.synth(K.snap(), a + 8, .20, .1, .3)
            if b >= 2: [s.synth(K.hat(), a + j, .055 if j % 4 == 0 else .032, .2, .04) for j in range(0, 16, 2)]
            if b >= 4 and k in (1, 3): [s.synth(K.hat(), a + 12 + j * (2 / 3), .022 + .005 * j, .2, .04) for j in range(6)]
        if b % 8 == 7: s.synth(K.riser(6 * s.st), a + 10, .06)
    return s.out(1.2)
def creep(sec): return lurk(sec, 'harp')
def dash(sec):
    """Fast dance beat with the harpsichord riff first and the hummable tune answering on marimba and clarinet."""
    s = Song(136, sec, 51)
    s.part('drums', 'drums', .8, 0, .05).part('harp', 6, .85, -.1, .15, hp=170, lp=6000, duck=.22).part('mar', 12, .8, .2, .16).part('pizz', 45, .6, .3, .18).part('clar', 71, .42, -.15, .2, lp=4000).part('uke', 24, .36, .35, .1, hp=260, duck=.45).part('bass', 38, .75, 0, .02, lp=1500, duck=.55).part('str', 48, .4, 0, .28, hp=220, lp=5000, duck=.6).part('box', 10, .5, -.1, .35, lp=5500).part('brass', 61, .36, .1, .2, hp=200, duck=.3)
    rf = lambda *m: [(t, n, l) for (t, l), n in zip(((0, 1.3), (2, 1), (3, 2), (6, 1.3), (8, 1.4), (10, 1.4), (12, 2.4)), m)]
    F = [rf(69, 69, 72, 69, 76, 72, 69), rf(67, 67, 71, 67, 74, 71, 67), rf(65, 65, 69, 65, 72, 69, 65), rf(64, 64, 68, 71, 69, 69, 69)[:5]]
    H = [[(0, 76, 2), (2, 76, 1.6), (4, 79, 2), (6, 76, 2), (8, 74, 2), (10, 72, 2), (12, 74, 3)], [(0, 74, 2), (2, 74, 1.6), (4, 76, 2), (6, 74, 2), (8, 71, 2), (10, 69, 2), (12, 67, 3)], [(0, 72, 2), (2, 72, 1.6), (4, 76, 2), (6, 72, 2), (8, 77, 3), (12, 76, 3)], [(0, 76, 2), (2, 76, 1.6), (4, 74, 2), (6, 71, 2), (8, 69, 6)]]
    R = [(45, 45), (43, 43), (41, 41), (40, 45)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; e = b % 16; low = b >= 8 and e in (8, 9); tune = e in (4, 5, 6, 7, 12, 13, 14, 15); full = b >= 12 and not low
        s.line('harp', F[k], a, 98); s.line('pizz', F[k], a, 86, 12)
        if tune: s.line('mar', H[k], a, 98); s.line('clar', H[k], a, 82, -12, 0, .85)
        if low or full: s.line('box', H[k] if tune or low else F[k], a, 80, 12 if not (tune or low) else 0)
        for j in range(0, 16, 4):
            s.n('bass', a + j + 2, R[k][j // 8], 1.6, 106)
            if not low: s.hit(36, a + j, 114); s.synth(K.hat(1), a + j + 2, .055, .2, .03); s.synth(K.hat(), a + j + 3, .025, -.2, .03); s.synth(K.hat(), a + j, .025, .2, .03); s.chord('uke', [m + 12 for m in _C[k][j // 8]], a + j + 2, 1., 80, .06)
        for j in (4, 12): s.synth(K.snap(), a + j, .12, .1, .25); not low and b >= 1 and s.synth(K.clap(), a + j, .17, 0, .2)
        if b >= 4 and not low: [s.chord('str', _C[k][h], a + h * 8, 7.8, 74) for h in (0, 1)]
        if full and k % 2 == 0: s.chord('brass', _C[k][0], a, 1.4, 100)
        if b % 8 == 7 or (b == 3): [s.hit(38, a + 12 + j, 48 + j * 12) for j in range(4)]
    return s.out(.8)
def journey(sec, order=None):
    """The channel song: the fast dance hook, then a big singalong chorus, a sneaky tiptoe part with the beat gone, a build,
    the hook with a new answer, and the chorus again one step higher. No section comes back the same way."""
    s = Song(136, sec, 51)
    s.part('drums', 'drums', .8, 0, .05).part('harp', 6, .85, -.1, .15, hp=170, lp=6000, duck=.22).part('mar', 12, .85, .2, .16).part('pizz', 45, .62, .3, .18).part('clar', 71, .46, -.15, .2, lp=4000).part('uke', 24, .38, .35, .1, hp=260, duck=.45).part('bass', 38, .75, 0, .02, lp=1500, duck=.55).part('upr', 32, .9, 0, .05).part('str', 48, .42, 0, .28, hp=220, lp=5000, duck=.6).part('box', 10, .5, -.1, .35, lp=5500).part('brass', 61, .42, .1, .2, hp=200, duck=.3).part('bsn', 70, .7, -.2, .18).part('piano', 0, .5, -.3, .14, hp=200, duck=.35).part('trom', 57, .4, .25, .2, hp=150)
    rf = lambda *m: [(t, n, l) for (t, l), n in zip(((0, 1.3), (2, 1), (3, 2), (6, 1.3), (8, 1.4), (10, 1.4), (12, 2.4)), m)]
    F = [rf(69, 69, 72, 69, 76, 72, 69), rf(67, 67, 71, 67, 74, 71, 67), rf(65, 65, 69, 65, 72, 69, 65), rf(64, 64, 68, 71, 69, 69, 69)[:5]]
    H = [[(0, 76, 2), (2, 76, 1.6), (4, 79, 2), (6, 76, 2), (8, 74, 2), (10, 72, 2), (12, 74, 3)], [(0, 74, 2), (2, 74, 1.6), (4, 76, 2), (6, 74, 2), (8, 71, 2), (10, 69, 2), (12, 67, 3)], [(0, 72, 2), (2, 72, 1.6), (4, 77, 2), (6, 72, 2), (8, 77, 3), (12, 72, 3)], [(0, 76, 2), (2, 76, 1.6), (4, 74, 2), (6, 71, 2), (8, 69, 6)]]
    # running answer for the second time round
    G = [[(j, m, .9) for j, m in zip(range(0, 16, 1), p) if m] for p in ([69, 0, 72, 76, 0, 72, 69, 0, 81, 0, 79, 76, 0, 72, 74, 76], [67, 0, 71, 74, 0, 71, 67, 0, 79, 0, 77, 74, 0, 71, 72, 74], [65, 0, 69, 72, 0, 69, 65, 0, 77, 0, 76, 72, 0, 69, 71, 72], [68, 0, 71, 76, 0, 74, 71, 0, 69, 0, 72, 0, 76, 0, 0, 0])]
    BR = [[(0, 69, 1), (3, 69, 1), (6, 72, 1.6)], [(0, 67, 1), (3, 67, 1), (6, 71, 1.6)], [(0, 65, 1), (3, 65, 1), (6, 69, 1.6)], [(0, 68, 1), (3, 68, 1), (6, 71, 1.4), (8, 69, 1.4), (12, 69, 1)]]
    R = [(45, 45), (43, 43), (41, 41), (40, 45)]
    # chorus: C  G  Am  F  C  G  F  E
    CC = [(60, 64, 67), (59, 62, 67), (60, 64, 69), (60, 65, 69), (60, 64, 67), (59, 62, 67), (60, 65, 69), (59, 64, 68)]; CR = [48, 43, 45, 41, 48, 43, 41, 40]
    CH = [[(0, 79, 2.6), (3, 76, 1), (4, 72, 1.8), (6, 76, 1.8), (8, 79, 3.6), (12, 72, 1.4), (14, 74, 1.6)], [(0, 74, 2.6), (3, 71, 1), (4, 67, 1.8), (6, 71, 1.8), (8, 74, 5)], [(0, 76, 2.6), (3, 72, 1), (4, 69, 1.8), (6, 72, 1.8), (8, 76, 3.6), (12, 74, 1.4), (14, 72, 1.6)], [(0, 69, 1.6), (2, 72, 1.6), (4, 77, 3), (8, 76, 1.6), (10, 74, 1.6), (12, 72, 2.6)],
          [(0, 79, 2.6), (3, 76, 1), (4, 72, 1.8), (6, 76, 1.8), (8, 79, 1.8), (10, 81, 1.8), (12, 84, 3)], [(0, 83, 2.6), (3, 79, 1), (4, 74, 1.8), (6, 79, 1.8), (8, 83, 5)], [(0, 81, 1.6), (2, 77, 1.6), (4, 72, 1.6), (6, 77, 1.6), (8, 81, 1.6), (10, 79, 1.6), (12, 77, 2.6)], [(0, 76, 1.6), (2, 80, 1.6), (4, 83, 3)]]
    # tiptoe: Dm Am E Am Dm F
    TH = [[(0, 62, 1.2), (2, 65, 1.2), (4, 69, 1.4), (10, 68, 1), (11, 69, 1)], [(0, 57, 1.2), (2, 60, 1.2), (4, 64, 1.4), (10, 63, 1), (11, 64, 1)], [(0, 56, 1.2), (2, 59, 1.2), (4, 64, 1.4), (8, 62, 1.2), (10, 59, 1.2), (12, 56, 2)], [(0, 57, 1.4), (4, 60, 1.4), (6, 59, 1), (8, 57, 3)], [(0, 62, 1.2), (2, 65, 1.2), (4, 69, 1.4), (10, 70, 1), (11, 69, 1)], [(0, 65, 1.2), (2, 69, 1.2), (4, 72, 1.4), (8, 71, 1.2), (10, 69, 1.2), (12, 65, 2)]]
    TA = [[(6, 81, 1), (8, 77, 2), (13, 81, 2)], [(6, 76, 1), (8, 72, 2), (13, 76, 2)], [(6, 76, 1), (14, 80, 1.4)], [(10, 76, 1), (12, 81, 3)], [(6, 81, 1), (8, 77, 2), (13, 82, 2)], [(6, 77, 1), (14, 81, 1.4)]]; TR = [38, 45, 40, 45, 38, 41]
    def beat(a, k, lift, clap=True, fill=False):
        for j in range(0, 16, 4):
            if not (fill and j == 12): s.hit(36, a + j, 114)
            s.synth(K.hat(1), a + j + 2, .055, .2, .03); s.synth(K.hat(), a + j + 3, .025, -.2, .03); s.synth(K.hat(), a + j, .025, .2, .03)
            if lift: s.hit(70, a + j + 1, 46); s.hit(70, a + j + 3, 58)
        for j in (4, 12): clap and s.synth(K.clap(), a + j, .17, 0, .2); s.synth(K.snap(), a + j, .1, .1, .25)
        if fill: [s.hit(38, a + 10 + j, 44 + j * 10) for j in range(6)]
    for b in range(bars(s)):
        a = b * 16; O_ = order or [0, 1, 6, 7, *range(8, 40)]; q = O_[b] if b < len(O_) else 40 + b - len(O_); c = q if q < 40 else 24 + (q - 40) % 8; up = 2 if q >= 32 else 0   # short opening: two bars of riff, two with the tune
        if c < 8 or 24 <= c < 32:                                     # hook
            k = c % 4; two = c >= 24; lo = 0 if two else -12; tune = c in (4, 5, 6, 7) or c >= 28
            s.line('harp', F[k] if not two or c >= 28 else G[k], a, 96, up + lo); s.line('pizz', F[k] if not two else G[k], a, 84, up)
            if tune: s.line('mar', H[k], a, 98, up + lo); s.line('clar', H[k], a, 84, up - 12, 0, .85)
            if two: s.line('trom', BR[k], a, 104, up); s.line('brass', BR[k], a, 90, up - 12); two and tune and s.line('box', H[k], a, 80, up + 12)
            for j in range(0, 16, 4): s.n('bass', a + j + 2, R[k][j // 8] + up, 1.6, 106); two and s.n('bass', a + j + 3, R[k][j // 8] + 12 + up, .8, 88); s.chord('uke', [m + 12 + up for m in _C[k][j // 8]], a + j + 2, 1., 80, .06)
            if c >= 4: [s.chord('str', [m + up for m in _C[k][h]], a + h * 8, 7.8, 72) for h in (0, 1)]
            beat(a, k, two, b >= 1, c in (3, 7, 27, 31))
        elif c < 16 or c >= 32:                                       # chorus
            k = c % 8; hi = c >= 32; ch = [m + up for m in CC[k]]; stop = k == 7
            s.line('clar', CH[k], a, 96, up - 12, 0, .92); s.line('mar', CH[k], a, 98, up); s.line('piano', CH[k], a, 88, up - 12); hi and s.line('trom', CH[k], a, 98, up - 12, 0, .9)
            if hi: s.line('box', CH[k], a, 84, up); s.line('pizz', F[[0, 1, 0, 2, 0, 1, 2, 3][k]], a, 70, up) if k in (2, 3, 7) else None
            if not stop:
                s.chord('str', ch, a, 15.6, 84); s.chord('brass', ch, a, 1.3, 98); s.chord('brass', ch, a + 6, 1.2, 84); hi and s.chord('brass', ch, a + 11, 1.2, 88)
                for j in range(0, 16, 4): s.n('bass', a + j, CR[k] + up, 1.4, 104); s.n('bass', a + j + 2, CR[k] + up + (12 if CR[k] < 45 else 7), 1.4, 98); s.chord('uke', [m + 12 for m in ch], a + j + 2, 1., 88, .06); s.chord('piano', ch, a + j + 2, .9, 70)
                beat(a, k, True, True, k == 3)
            else:                                                     # everybody stops, then a wink
                for j in (0, 2, 4): s.chord('brass', ch, a + j, 1.3 if j < 4 else 3, 108); s.hit(36, a + j, 112); s.synth(K.clap(), a + j, .2, 0, .25); s.n('bass', a + j, CR[k] + up, 1.3 if j < 4 else 3, 108)
                for j, m in ((10, 64), (12, 62), (14, 59)): c < 16 and s.n('bsn', a + j, m, 1.2, 104)
                c >= 32 and [s.hit(38, a + 8 + j, 50 + j * 8) for j in range(8)]
        elif c < 22:                                                  # tiptoe, no dance beat
            k = c - 16; s.line('bsn', TH[k], a, 104, -12 if TH[k][0][1] > 62 else 0); s.line('pizz', TH[k], a, 98); s.line('box', TA[k], a, 92); s.line('mar', TA[k], a, 80, -12)
            s.n('upr', a, TR[k], 3, 104); s.n('upr', a + 8, TR[k] + 7 if TR[k] < 45 else 40, 3, 92)
            for j in (4, 12): s.synth(K.snap(), a + j, .16, .1, .3)
            for j in range(2, 16, 4): s.synth(K.hat(), a + j, .03, .2, .05)
            if k >= 4: [s.hit(37, a + j, 50 + 6 * (k - 4)) for j in range(0, 16, 2)]
        else:                                                         # build
            k = c - 22; ch = (59, 64, 68); s.chord('str', ch, a, 15.6 if k == 0 else 11, 80 + 14 * k)
            for j in range(0, 16 if k == 0 else 12, 4 if k == 0 else 2): s.n('harp', a + j, (64, 68, 71, 76, 80, 83)[(j // 2) % 6] if k else (64, 64, 68, 68)[j // 4], 1.2, 92); s.n('bass', a + j, 40, 1.2, 96); s.hit(36, a + j, 96)
            for j in range(0, 16 if k == 0 else 12, 2 if k == 0 else 1): s.hit(38, a + j, 42 + (j + 16 * k) * 2)
            if k == 0: s.synth(K.riser(26 * s.st), a + 2, .045)
            else: s.synth(K.snap(), a + 12, .2, 0, .3); s.synth(K.snap(), a + 14, .2, 0, .3)
    x = s.out(.8); g = np.interp(np.arange(len(x)) / SR / (16 * s.st), (18, 19.9, 20, 1e4), (1, .9, .8, .8))   # the fuller second half stays under the voice
    return x * g[:, None]
def journey_big(sec): return journey(sec, [*range(8, 40)])                                                  # straight in on the chorus
def journey_sneak(sec): return journey(sec, [16, 17, 18, 23, *range(8, 16), *range(24, 32), *range(20, 24), *range(32, 40)])   # tiptoe first, then it drops
def earworm(sec):
    """One short tune anybody can hum, with clap gaps to join in on. The tune stays, everything around it changes every four bars."""
    s = Song(130, sec, 77)
    s.part('drums', 'drums', .8, 0, .05).part('mar', 12, .95, .1, .15).part('pizz', 45, .7, -.25, .18).part('clar', 71, .5, -.1, .2, lp=4000).part('piano', 0, .5, -.3, .12, hp=180, duck=.35).part('uke', 24, .42, .35, .1, hp=260, duck=.4).part('bass', 38, .72, 0, .02, lp=1500, duck=.5).part('upr', 32, .95, 0, .05).part('trom', 57, .42, .2, .2, hp=150).part('brass', 61, .4, .1, .2, hp=200, duck=.3).part('str', 48, .4, 0, .28, hp=220, lp=5000, duck=.55).part('box', 10, .5, -.1, .35, lp=5000).part('bsn', 70, .75, -.15, .16)
    H = [[(0, 67, 1.6), (2, 67, .9), (3, 69, 1.7), (5, 67, 2.4), (8, 64, 1.7), (10, 60, 3)], [(0, 62, 1.6), (2, 62, .9), (3, 64, 1.7), (5, 62, 2.4), (8, 60, 3)], [(0, 67, 1.6), (2, 67, .9), (3, 69, 1.7), (5, 67, 2.4), (8, 72, 1.7), (10, 69, 3)], [(0, 67, 1.6), (2, 64, .9), (3, 62, 1.7), (5, 64, 2.4), (8, 60, 3)]]
    HC = [[(60, 64, 67)] * 2, [(59, 62, 67), (60, 64, 67)], [(60, 65, 69)] * 2, [(59, 62, 67), (60, 64, 67)]]; HR = [(36, 36), (43, 36), (41, 41), (43, 36)]
    V = [[(0, 72, 1.4), (3, 72, 1.4), (6, 71, 1.6), (8, 69, 4)], [(0, 69, 1.4), (3, 69, 1.4), (6, 67, 1.6), (8, 65, 4)], [(0, 67, 1.4), (3, 67, 1.4), (6, 65, 1.6), (8, 64, 4)], [(0, 62, 1.6), (2, 64, 1.6), (4, 65, 1.6), (6, 67, 1.6), (8, 71, 3)]]
    VC = [(57, 60, 64), (57, 60, 65), (60, 64, 67), (59, 62, 67)]; VR = [45, 41, 36, 43]
    claps = {1: (12, 14), 3: (12, 13, 14)}
    # what plays when: h = the tune, v = the other tune; then how it is dressed
    plan = ['h0', 'h1', 'v1', 'h2', 'hq', 'v2', 'h3', 'v3', 'h4', 'h1']
    for b in range(bars(s)):
        p = plan[(b // 4) % len(plan)]; a = b * 16; k = b % 4; up = 2 if b >= 24 else 0; kind, d = p[0], p[1]; quiet = d == 'q'; n = 0 if quiet else int(d)
        if kind == 'h':
            L = H[k]
            if quiet: s.line('bsn', L, a, 104, up - 12); s.line('pizz', L, a, 96, up)
            else:
                s.line('mar', L, a, 104, up); s.line('pizz', L, a, 92, up); n >= 1 and s.line('clar', L, a, 88, up, 0, .9); n >= 2 and s.line('trom', L, a, 104, up - 12, 0, .85); n >= 3 and s.line('box', L, a, 84, up + 12); n >= 4 and s.line('piano', L, a, 92, up + 12)
            for j in claps.get(k, ()): s.synth(K.clap(), a + j, .26 if not quiet else .0, 0, .22); s.synth(K.snap(), a + j, .22 if quiet else .1, .15, .3)
            for h in (0, 1):
                ch = [m + up for m in HC[k][h]]; r = HR[k][h] + up
                if quiet: s.n('upr', a + h * 8, r + 12 if r < 40 else r, 3, 104); s.n('upr', a + h * 8 + 4, r + 7, 2, 84); continue
                if k in claps and h: s.n('bass', a + 8, r, 2.4, 108); s.chord('uke', [m + 12 for m in ch], a + 8, 1.6, 84, .06); n >= 2 and s.chord('brass', ch, a + 8, 1.6, 100); continue   # everybody stops for the claps
                for j in (0, 4): s.n('bass', a + h * 8 + j, r, 1.5, 106); s.n('bass', a + h * 8 + j + 2, r + (7 if j else 12), 1.3, 94); s.chord('uke', [m + 12 for m in ch], a + h * 8 + j + 2, 1., 84, .06)
                n >= 2 and s.chord('str', ch, a + h * 8, 7.6, 74); n >= 3 and s.chord('brass', ch, a + h * 8 + 3, 1.2, 92)
        else:
            ch = [m + up for m in VC[k]]; r = VR[k] + up
            s.line('clar', V[k], a, 100, up); s.line('piano', V[k], a, 92, up - 12); s.line('mar', V[k], a, 84, up - 12); n >= 2 and s.line('trom', V[k], a, 100, up - 12); n >= 3 and s.line('box', V[k], a, 84, up + 12)
            if k < 3: s.line('pizz', [(12, V[k][3][1], .9), (13, V[k][3][1] + 3 - (k == 1), .9), (14, V[k][3][1], 1.4)], a, 92, up)
            s.chord('str', ch, a, 15.6 if k < 3 else 11, 80)
            for j in range(0, 16 if k < 3 else 10, 4): s.n('bass', a + j, r, 1.5, 106); s.n('bass', a + j + 2, r + 12, 1.2, 90); s.chord('uke', [m + 12 for m in ch], a + j + 2, 1., 84, .06)
        if not quiet:                                                 # beat
            stop = (kind == 'h' and k in claps) or (kind == 'v' and k == 3)
            for j in range(0, 12 if stop else 16, 4):
                s.hit(36, a + j, 114); s.synth(K.hat(1), a + j + 2, .05, .2, .03); s.synth(K.hat(), a + j + 3, .022, -.2, .03); (n >= 2 or kind == 'v') and (s.hit(70, a + j + 1, 44), s.hit(70, a + j + 3, 56))
            for j in (4,) if stop else (4, 12): s.synth(K.clap(), a + j, .15, 0, .2); s.synth(K.snap(), a + j, .08, .1, .25)
            if kind == 'v' and k == 3: [s.hit(38, a + 11 + j, 56 + j * 10) for j in range(4)]
        else:
            for j in (4,) if k in claps else (4, 12): s.synth(K.snap(), a + j, .14, .1, .3)
            for j in range(2, 16, 4): s.synth(K.hat(), a + j, .028, .2, .05)
    return s.out(.8)
_PB = {}
def _pbass(m, d, wob=0., slide=0.):
    """Round, growly party bass with enough middle in it to be heard on a phone."""
    key = (m, round(d, 4), wob, slide)
    if key not in _PB:
        t = T(d); f = K.hz(m) * 2 ** (slide * np.exp(-t * 38) / 12); ph = np.cumsum(f) / SR
        saw = sum(np.sin(2 * np.pi * h * ph) / h for h in range(1, 26) if K.hz(m) * h < 5000); sq = sum(np.sin(2 * np.pi * h * ph * 1.004) / h for h in range(1, 20, 2) if K.hz(m) * h < 5000)
        x = saw + .7 * sq; dark = filt(x, 260); mid = filt(filt(x, 1500), 190, 'high', 1); op = (.5 - .5 * np.cos(2 * np.pi * wob * t)) if wob else np.exp(-t * 7)
        y = np.tanh(1.5 * (.45 * dark * (1 - .5 * op) + mid * (.35 + .75 * op))) + .22 * np.sin(2 * np.pi * ph)
        _PB[key] = y * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .02).clip(0)
    return _PB[key]
def _boom(d=1.5): t = T(d); return np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(34 + 95 * np.exp(-t * 3.2)) / SR)) * np.exp(-t * 2.1)
def party(sec):
    """Party song: a short tune you can hum, a build, everything stops, and the bass drops. Three drops, each one different."""
    s = Song(128, sec, 91); st = s.st
    s.part('drums', 'drums', .85, 0, .04).part('mar', 12, .9, .1, .14).part('pizz', 45, .7, -.25, .18).part('brass', 62, .5, .1, .14, hp=180, lp=4500, duck=.3).part('trom', 57, .4, .25, .16, hp=150).part('lead', 81, .3, -.1, .16, hp=200, lp=3200, duck=.35).part('piano', 0, .5, -.3, .12, hp=180, duck=.4).part('str', 48, .42, 0, .28, hp=220, lp=4500, duck=.6).part('bsn', 70, .75, -.15, .16).part('upr', 32, .9, 0, .05).part('box', 10, .45, -.1, .35, lp=5000)
    H = [[(0, 69, 1.6), (2, 69, .9), (3, 72, 1.7), (5, 69, 2.4), (8, 67, 1.7), (10, 64, 3)], [(0, 64, 1.6), (2, 64, .9), (3, 67, 1.7), (5, 64, 2.4), (8, 69, 3)], [(0, 69, 1.6), (2, 69, .9), (3, 72, 1.7), (5, 69, 2.4), (8, 74, 1.7), (10, 72, 3)], [(0, 72, 1.6), (2, 69, .9), (3, 67, 1.7), (5, 64, 2.4), (8, 69, 3)]]
    C = [[(57, 60, 64)] * 2, [(55, 60, 64), (57, 60, 64)], [(57, 60, 65)] * 2, [(55, 59, 62), (57, 60, 64)]]; R = [(33, 33), (36, 33), (29, 29), (31, 33)]
    CL = {1: (12, 14), 3: (12, 13, 14)}
    #       4 tune  8 drop  4 quiet  2 build  8 drop  4 quiet  2 build  8 drop
    P = ['t'] * 3 + ['T'] + ['a'] * 8 + ['q'] * 4 + ['b', 'B'] + ['w'] * 8 + ['q'] * 2 + ['b', 'B'] + ['z'] * 8
    start = {}; [start.setdefault(i, i) for i in range(len(P))]; seen = 0
    for b in range(bars(s)):
        p = P[b] if b < len(P) else 'a'; new = b == 0 or p != (P[b - 1] if b - 1 < len(P) else 'a'); seen = 0 if new and not (p in 'TB') else seen + 1; k = seen % 4; a = b * 16; up = 2 if b >= 30 else 0
        if p in 'tT':                                                 # the tune, nice and simple
            L = [x for x in H[k] if p == 't' or x[0] < 8]; s.line('mar', L, a, 104, up); s.line('pizz', L, a, 92, up); s.line('brass', L, a, 74, up - 12, 0, .7)
            for j in ((0, 4, 8) if k not in CL else (0, 4)): s.hit(36, a + j, 108); s.synth(_pbass(R[k][j // 8] + 12, 1.5 * st), a + j + 2, .13)
            s.synth(K.snap(), a + 4, .12, .1, .25)
            if p == 't':
                for j in CL.get(k, ()): s.synth(K.clap(), a + j, .26, 0, .22)
                k not in CL and s.synth(K.clap(), a + 12, .15, 0, .2)
            else: [s.hit(38, a + 8 + j, 60 + j * 9) for j in range(5)]; s.synth(K.riser(12 * st), a, .05)
        elif p in 'bB':                                               # build, then silence
            n = 16 if p == 'b' else 12; g = 1 if p == 'B' else 2
            for j in range(0, n, g): s.hit(38, a + j, 46 + (j + (16 if p == 'B' else 0)) * 2)
            for j in range(0, n, 4): s.hit(36, a + j, 100); s.synth(K.clap(), a + j, .13, 0, .2)
            m = (69, 69, 72, 69) if p == 'b' else (72, 72, 74, 74); [s.n('brass', a + j, m[(j // 2) % 4] + up - 12, 1.2, 84 + j) for j in range(0, n, 2)]; [s.n('mar', a + j, m[(j // 2) % 4] + up, 1.2, 96) for j in range(0, n, 2)]
            s.chord('str', [x + up for x in (57, 62, 67)], a, n - .5, 84)
            if p == 'b': s.synth(K.riser(28 * st), a, .05)
            else: s.synth(K.snap(), a + 13, .2, .1, .3); s.synth(K.snap(), a + 14, .24, -.1, .3)
        elif p == 'q':                                                # tiptoe with the party next door
            s.line('bsn', H[k], a, 104, up - 12); s.line('pizz', H[k], a, 98, up); s.line('box', H[k], a, 70, up + 12) if k > 1 else None
            for h in (0, 1): s.n('upr', a + h * 8, R[k][h] + 12 + up, 3, 104)
            for j in CL.get(k, (4, 12)): s.synth(K.snap(), a + j, .2, .1, .3)
            for j in range(0, 16, 4): s.synth(K.hat(), a + j + 2, .026, .2, .05)
        else:                                                         # THE DROP
            if new: s.synth(_boom(), a, .3); s.hit(49, a, 92)
            top = seen >= 4 or p == 'z'
            s.line('brass', H[k], a, 112, up - 12, 0, .8); s.line('mar', H[k], a, 112, up); s.line('pizz', H[k], a, 96, up); s.line('lead', H[k], a, 80, up, 0, .7)
            if top: s.line('trom', H[k], a, 104, up - 12, 0, .8); s.line('lead', H[k], a, 92, up, 0, .8)
            if p == 'z': s.line('piano', H[k], a, 92, up + 12); s.line('lead', H[k], a, 84, up - 12, 0, .8)
            fill = k == 3
            for j in range(0, 12 if fill else 16, 4):
                r = R[k][j // 8] + up; s.hit(36, a + j, 118); s.synth(K.hat(1), a + j + 2, .055, .2, .03); s.synth(K.hat(), a + j + 3, .022, -.2, .03)
                if p == 'a': s.synth(_pbass(r + 12, 1.7 * st, 0, 7), a + j + 2, .34); s.synth(_pbass(r + 12, .8 * st), a + j + 1, .2)             # bouncy offbeat bass
                elif p == 'w': s.synth(_pbass(r + 12, 3.2 * st, (1, 2, 1, 3)[(j // 4 + k) % 4] / (2 * st * 1.0) / 2), a + j + .8, .33)                                   # wobble bass
                else: [s.synth(_pbass(r + o, l * st, 0, 5), a + j + q, g) for q, o, l, g in ((1, 12, .8, .24), (2, 12, .9, .34), (3, 24, .8, .22))]          # galloping bass
                s.chord('str', [m + up for m in C[k][j // 8]], a + j + 1, 2.8, 70)
            for j in (4,) if fill else (4, 12): s.synth(K.clap(), a + j, .24, 0, .2); s.hit(38, a + j, 62)
            if k == 1: s.synth(K.clap(), a + 14, .2, .1, .2)
            if fill: [s.synth(K.clap(), a + j, .24, 0, .2) for j in (12, 13, 14)]; [s.synth(_pbass(33 + up + o, .9 * st, 0, 5), a + j, .3) for j, o in ((12, 12), (13, 12), (14, 24))]
    return s.out(.6)
# THE channel song, picked Dec 25 2026: do not change
def feralsong(sec):
    """The channel song: the fast dance hook, then a big singalong chorus, a sneaky tiptoe part with the beat gone, a build,
    the hook with a new answer, and the chorus again one step higher. No section comes back the same way."""
    s = Song(136, sec, 51)
    s.part('drums', 'drums', .8, 0, .05).part('harp', 6, .85, -.1, .15, hp=170, lp=6000, duck=.22).part('mar', 12, .85, .2, .16).part('pizz', 45, .62, .3, .18).part('clar', 71, .46, -.15, .2, lp=4000).part('uke', 24, .38, .35, .1, hp=260, duck=.45).part('bass', 38, .75, 0, .02, lp=1500, duck=.55).part('upr', 32, .9, 0, .05).part('str', 48, .42, 0, .28, hp=220, lp=5000, duck=.6).part('box', 10, .5, -.1, .35, lp=5500).part('brass', 61, .42, .1, .2, hp=200, duck=.3).part('bsn', 70, .7, -.2, .18).part('piano', 0, .5, -.3, .14, hp=200, duck=.35).part('trom', 57, .4, .25, .2, hp=150)
    rf = lambda *m: [(t, n, l) for (t, l), n in zip(((0, 1.3), (2, 1), (3, 2), (6, 1.3), (8, 1.4), (10, 1.4), (12, 2.4)), m)]
    F = [rf(69, 69, 72, 69, 76, 72, 69), rf(67, 67, 71, 67, 74, 71, 67), rf(65, 65, 69, 65, 72, 69, 65), rf(64, 64, 68, 71, 69, 69, 69)[:5]]
    H = [[(0, 76, 2), (2, 76, 1.6), (4, 79, 2), (6, 76, 2), (8, 74, 2), (10, 72, 2), (12, 74, 3)], [(0, 74, 2), (2, 74, 1.6), (4, 76, 2), (6, 74, 2), (8, 71, 2), (10, 69, 2), (12, 67, 3)], [(0, 72, 2), (2, 72, 1.6), (4, 76, 2), (6, 72, 2), (8, 77, 3), (12, 76, 3)], [(0, 76, 2), (2, 76, 1.6), (4, 74, 2), (6, 71, 2), (8, 69, 6)]]
    # running answer for the second time round
    G = [[(j, m, .9) for j, m in zip(range(0, 16, 1), p) if m] for p in ([69, 0, 72, 76, 0, 72, 69, 0, 81, 0, 79, 76, 0, 72, 74, 76], [67, 0, 71, 74, 0, 71, 67, 0, 79, 0, 77, 74, 0, 71, 72, 74], [65, 0, 69, 72, 0, 69, 65, 0, 77, 0, 76, 72, 0, 69, 71, 72], [68, 0, 71, 76, 0, 74, 71, 0, 69, 0, 72, 0, 76, 0, 0, 0])]
    BR = [[(0, 69, 1), (3, 69, 1), (6, 72, 1.6)], [(0, 67, 1), (3, 67, 1), (6, 71, 1.6)], [(0, 65, 1), (3, 65, 1), (6, 69, 1.6)], [(0, 68, 1), (3, 68, 1), (6, 71, 1.4), (8, 69, 1.4), (12, 69, 1)]]
    R = [(45, 45), (43, 43), (41, 41), (40, 45)]
    # chorus: C  G  Am  F  C  G  F  E
    CC = [(60, 64, 67), (59, 62, 67), (60, 64, 69), (60, 65, 69), (60, 64, 67), (59, 62, 67), (60, 65, 69), (59, 64, 68)]; CR = [48, 43, 45, 41, 48, 43, 41, 40]
    CH = [[(0, 79, 2.6), (3, 76, 1), (4, 72, 1.8), (6, 76, 1.8), (8, 79, 3.6), (12, 72, 1.4), (14, 74, 1.6)], [(0, 74, 2.6), (3, 71, 1), (4, 67, 1.8), (6, 71, 1.8), (8, 74, 5)], [(0, 76, 2.6), (3, 72, 1), (4, 69, 1.8), (6, 72, 1.8), (8, 76, 3.6), (12, 74, 1.4), (14, 72, 1.6)], [(0, 69, 1.6), (2, 72, 1.6), (4, 77, 3), (8, 76, 1.6), (10, 74, 1.6), (12, 72, 2.6)],
          [(0, 79, 2.6), (3, 76, 1), (4, 72, 1.8), (6, 76, 1.8), (8, 79, 1.8), (10, 81, 1.8), (12, 84, 3)], [(0, 83, 2.6), (3, 79, 1), (4, 74, 1.8), (6, 79, 1.8), (8, 83, 5)], [(0, 81, 1.6), (2, 77, 1.6), (4, 72, 1.6), (6, 77, 1.6), (8, 81, 1.6), (10, 79, 1.6), (12, 77, 2.6)], [(0, 76, 1.6), (2, 80, 1.6), (4, 83, 3)]]
    # tiptoe: Dm Am E Am Dm F
    TH = [[(0, 62, 1.2), (2, 65, 1.2), (4, 69, 1.4), (10, 68, 1), (11, 69, 1)], [(0, 57, 1.2), (2, 60, 1.2), (4, 64, 1.4), (10, 63, 1), (11, 64, 1)], [(0, 56, 1.2), (2, 59, 1.2), (4, 64, 1.4), (8, 62, 1.2), (10, 59, 1.2), (12, 56, 2)], [(0, 57, 1.4), (4, 60, 1.4), (6, 59, 1), (8, 57, 3)], [(0, 62, 1.2), (2, 65, 1.2), (4, 69, 1.4), (10, 70, 1), (11, 69, 1)], [(0, 65, 1.2), (2, 69, 1.2), (4, 72, 1.4), (8, 71, 1.2), (10, 69, 1.2), (12, 65, 2)]]
    TA = [[(6, 81, 1), (8, 77, 2), (13, 81, 2)], [(6, 76, 1), (8, 72, 2), (13, 76, 2)], [(6, 76, 1), (14, 80, 1.4)], [(10, 76, 1), (12, 81, 3)], [(6, 81, 1), (8, 77, 2), (13, 82, 2)], [(6, 77, 1), (14, 81, 1.4)]]; TR = [38, 45, 40, 45, 38, 41]
    def beat(a, k, lift, clap=True, fill=False):
        for j in range(0, 16, 4):
            if not (fill and j == 12): s.hit(36, a + j, 114)
            s.synth(K.hat(1), a + j + 2, .055, .2, .03); s.synth(K.hat(), a + j + 3, .025, -.2, .03); s.synth(K.hat(), a + j, .025, .2, .03)
            if lift: s.hit(70, a + j + 1, 46); s.hit(70, a + j + 3, 58)
        for j in (4, 12): clap and s.synth(K.clap(), a + j, .17, 0, .2); s.synth(K.snap(), a + j, .1, .1, .25)
        if fill: [s.hit(38, a + 10 + j, 44 + j * 10) for j in range(6)]
    for b in range(bars(s)):
        a = b * 16; q = (0, 1, 6, 7)[b] if b < 4 else b + 4; c = q if q < 40 else 24 + (q - 40) % 8; up = 2 if q >= 32 else 0   # short opening: two bars of riff, two with the tune
        if c < 8 or 24 <= c < 32:                                     # hook
            k = c % 4; two = c >= 24; tune = c in (4, 5, 6, 7) or c >= 28
            s.line('harp', F[k] if not two or c >= 28 else G[k], a, 96, up); s.line('pizz', F[k] if not two else G[k], a, 84, 12 if not two else up)
            if tune: s.line('mar', H[k], a, 98, up); s.line('clar', H[k], a, 84, up - 12, 0, .85)
            if two: s.line('trom', BR[k], a, 104, up); s.line('brass', BR[k], a, 90, up - 12); two and tune and s.line('box', H[k], a, 80, up + 12)
            for j in range(0, 16, 4): s.n('bass', a + j + 2, R[k][j // 8] + up, 1.6, 106); two and s.n('bass', a + j + 3, R[k][j // 8] + 12 + up, .8, 88); s.chord('uke', [m + 12 + up for m in _C[k][j // 8]], a + j + 2, 1., 80, .06)
            if c >= 4: [s.chord('str', [m + up for m in _C[k][h]], a + h * 8, 7.8, 72) for h in (0, 1)]
            beat(a, k, two, b >= 1, c in (3, 7, 27, 31))
        elif c < 16 or c >= 32:                                       # chorus
            k = c % 8; hi = c >= 32; ch = [m + up for m in CC[k]]; stop = k == 7
            s.line('clar', CH[k], a, 96, up - 12, 0, .92); s.line('mar', CH[k], a, 98, up); s.line('piano', CH[k], a, 88, up - 12); hi and s.line('trom', CH[k], a, 98, up - 12, 0, .9)
            if hi: s.line('box', CH[k], a, 84, up); s.line('pizz', F[[0, 1, 0, 2, 0, 1, 2, 3][k]], a, 70, up) if k in (2, 3, 7) else None
            if not stop:
                s.chord('str', ch, a, 15.6, 84); s.chord('brass', ch, a, 1.3, 98); s.chord('brass', ch, a + 6, 1.2, 84); hi and s.chord('brass', ch, a + 11, 1.2, 88)
                for j in range(0, 16, 4): s.n('bass', a + j, CR[k] + up, 1.4, 104); s.n('bass', a + j + 2, CR[k] + up + (12 if CR[k] < 45 else 7), 1.4, 98); s.chord('uke', [m + 12 for m in ch], a + j + 2, 1., 88, .06); s.chord('piano', ch, a + j + 2, .9, 70)
                beat(a, k, True, True, k == 3)
            else:                                                     # everybody stops, then a wink
                for j in (0, 2, 4): s.chord('brass', ch, a + j, 1.3 if j < 4 else 3, 108); s.hit(36, a + j, 112); s.synth(K.clap(), a + j, .2, 0, .25); s.n('bass', a + j, CR[k] + up, 1.3 if j < 4 else 3, 108)
                for j, m in ((10, 64), (12, 62), (14, 59)): c < 16 and s.n('bsn', a + j, m, 1.2, 104)
                c >= 32 and [s.hit(38, a + 8 + j, 50 + j * 8) for j in range(8)]
        elif c < 22:                                                  # tiptoe, no dance beat
            k = c - 16; s.line('bsn', TH[k], a, 104, -12 if TH[k][0][1] > 62 else 0); s.line('pizz', TH[k], a, 98); s.line('box', TA[k], a, 92); s.line('mar', TA[k], a, 80, -12)
            s.n('upr', a, TR[k], 3, 104); s.n('upr', a + 8, TR[k] + 7 if TR[k] < 45 else 40, 3, 92)
            for j in (4, 12): s.synth(K.snap(), a + j, .16, .1, .3)
            for j in range(2, 16, 4): s.synth(K.hat(), a + j, .03, .2, .05)
            if k >= 4: [s.hit(37, a + j, 50 + 6 * (k - 4)) for j in range(0, 16, 2)]
        else:                                                         # build
            k = c - 22; ch = (59, 64, 68); s.chord('str', ch, a, 15.6 if k == 0 else 11, 80 + 14 * k)
            for j in range(0, 16 if k == 0 else 12, 4 if k == 0 else 2): s.n('harp', a + j, (64, 68, 71, 76, 80, 83)[(j // 2) % 6] if k else (64, 64, 68, 68)[j // 4], 1.2, 92); s.n('bass', a + j, 40, 1.2, 96); s.hit(36, a + j, 96)
            for j in range(0, 16 if k == 0 else 12, 2 if k == 0 else 1): s.hit(38, a + j, 42 + (j + 16 * k) * 2)
            if k == 0: s.synth(K.riser(26 * s.st), a + 2, .09)
            else: s.synth(K.snap(), a + 12, .2, 0, .3); s.synth(K.snap(), a + 14, .2, 0, .3)
    return s.out(.8)
def scamper(sec):
    """Very fast tiptoe chase: running strings, walking bass, brushes."""
    s = Song(160, sec, 52)
    s.part('drums', 'drums', .6, 0, .06).part('pizz', 45, 1., -.15, .18).part('bass', 32, .85, 0, .03, duck=.2).part('clar', 71, .55, .2, .2, lp=4500).part('bsn', 70, .42, -.3, .16).part('harp', 6, .5, .15, .15, hp=170, lp=5500, duck=.2).part('gtr', 24, .4, .35, .1, hp=220, duck=.35).part('xyl', 13, .34, -.25, .2, lp=5500).part('str', 48, .34, 0, .28, hp=220, lp=4500, duck=.4)
    H = [[(0, 69, 1.4), (2, 71, 1.4), (4, 72, 1.4), (6, 71, 1.4), (8, 69, 1.4), (12, 76, 2.4)], [(0, 74, 1.4), (2, 76, 1.4), (4, 74, 1.4), (6, 72, 1.4), (8, 71, 1.4), (12, 67, 2.4)], [(0, 69, 1.4), (2, 71, 1.4), (4, 72, 1.4), (6, 74, 1.4), (8, 76, 1.4), (10, 77, 1.4), (12, 76, 2.4)], [(0, 74, 1.4), (2, 72, 1.4), (4, 71, 1.4), (6, 68, 1.4), (8, 69, 3)]]
    N = [[(0, 81, 3), (4, 76, 3), (8, 79, 2), (10, 77, 2), (12, 76, 3)], [(0, 79, 3), (4, 74, 3), (8, 77, 2), (10, 76, 2), (12, 74, 3)], [(0, 77, 3), (4, 72, 3), (8, 76, 2), (10, 74, 2), (12, 72, 3)], [(0, 71, 2), (2, 72, 2), (4, 74, 2), (6, 71, 2), (8, 69, 5)]]
    W = [(45, 52, 48, 52), (43, 50, 47, 50), (41, 48, 45, 48), (40, 47, 45, 40)]
    for b in range(bars(s)):
        a = b * 16; k = b % 4; q = b // 8; low = q % 4 == 2 and b % 8 < 4; two = b % 8 >= 4; full = q % 4 in (1, 3) or (q % 4 == 2 and not low)
        s.line('pizz', H[k], a, 100); s.line('pizz', H[k], a, 80, 12) if not low else None; [s.n('bass', a + j * 4, W[k][j], 2.6, 98) for j in range(4)]
        if two and not low: s.line('clar', N[k], a, 90, -0 if q % 2 else -0, 0, .85)
        if full: s.line('harp', H[k], a, 90); not two and s.line('xyl', H[k], a, 78, 12); s.chord('str', _C[k][0], a, 7.8, 72); s.chord('str', _C[k][1], a + 8, 7.8, 72)
        for j in range(0, 16, 4):
            not low and s.chord('gtr', _C[k][j // 8], a + j + 2, .9, 80, .05); full and s.chord('bsn', (_C[k][j // 8][0] - 12,), a + j, 1.2, 84)
            if b >= 1 and not low: s.synth(K.kick(), a + j, .30 if j % 8 == 0 else .16); j % 8 == 0 and s.kicks.append((a + j) * s.st)
        for j in (4, 12): s.synth(K.snap(), a + j, .15, .1, .25); b >= 2 and not low and s.synth(K.snare(), a + j, .16, -.05, .12)
        if b >= 2: [s.synth(K.shaker(), a + j, .09 if j % 4 == 2 else .05, .3, .03) for j in range(0, 16, 2)]
        if b % 8 == 7: [s.synth(K.snare(), a + 8 + j, .05 + .015 * j, -.05, .12) for j in range(8)]
    return s.out(.8)
SONGS = dict(swing=swing, sunny=sunny, royal=royal, waltz=waltz, chase=chase, theme=theme, stomp=stomp, hum=hum, bounce=bounce, feral=feral, tiptoe=tiptoe, pocket=pocket, lurk=lurk, creep=creep, dash=dash, journey=journey, feralsong=feralsong, party=party, earworm=earworm, journey_big=journey_big, journey_sneak=journey_sneak, scamper=scamper); K.TRACKS.update(SONGS)
