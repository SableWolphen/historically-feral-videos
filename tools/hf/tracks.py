"""Original background tracks, synthesized note by note (no samples, nothing to license)."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
hz = lambda n: 440. * 2 ** ((n - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR
def filt(x, f, kind='low', o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
_R = np.random.default_rng(3)
# ---------------- instruments: each returns one note
def pluck(m, d, bright=.5, decay=.996):          # plucked string (pizzicato, ukulele, harp)
    f = hz(m); n = int(max(d, .5) * SR); p = max(8, int(SR / f)); b = _R.uniform(-1, 1, p); k = np.array([1 - bright, bright]); b = filt(np.tile(b, 3), min(9000, f * 9))[p:2 * p]; out = np.zeros(n); i = 0
    while i < n:
        out[i:i + p] = b[:n - i]; b = decay * (bright * b + (1 - bright) * np.roll(b, 1)); i += p
    r = f * (p + 1 - bright) / SR; out = np.interp(np.arange(n) * r, np.arange(n), out)   # exact pitch
    return out * np.minimum(1, (n - np.arange(n)) / (.08 * SR)) / (np.abs(out).max() + 1e-6)
def pizz(m, d): x = pluck(m, .55, .5, .97); t = np.arange(len(x)) / SR; return x * np.exp(-t * 6) + .5 * np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 11)
def uke(m, d): return pluck(m, .7, .55, .992) * np.exp(-T(.7) * 3.2)[:int(.7 * SR)]
def marimba(m, d): t = T(.8); f = hz(m); return np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 26) + .12 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 60)
def kalimba(m, d): t = T(1.3); f = hz(m); return np.sin(2 * np.pi * f * t) * np.exp(-t * 4) + .22 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 30) + .25 * np.sin(4 * np.pi * f * t) * np.exp(-t * 7)
def musicbox(m, d): t = T(2.2); f = hz(m); return np.sin(2 * np.pi * f * t) * np.exp(-t * 2.6) + .4 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t * 4) + .22 * np.sin(2 * np.pi * f * 5.43 * t) * np.exp(-t * 13)
def rhodes(m, d): t = T(d + .4); f = hz(m); e = np.exp(-t * 1.7) * np.minimum(1, (d + .4 - t) / .3); return np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 3) * np.sin(2 * np.pi * f * t)) * e + .1 * np.sin(2 * np.pi * f * 7 * t) * np.exp(-t * 18)
def whistle(m, d): t = T(d); f = hz(m); v = 1 + .006 * np.sin(2 * np.pi * 5.4 * t) * np.minimum(1, t / .2); f_ = f * v * (1 - .035 * np.exp(-t * 45)); x = np.sin(2 * np.pi * np.cumsum(f_) / SR); return (x + .02 * filt(_R.standard_normal(len(t)), [f * .8, f * 1.3], 'band')) * np.minimum(1, t / .025) * np.minimum(1, (d - t) / .05).clip(0)
def saws(m, d, cut=1400, a=.05): t = T(d); f = hz(m); x = sum(2 * ((t * f * q + p) % 1) - 1 for q, p in ((1, 0), (1.004, .3), (.996, .7))) / 3; return filt(x, cut) * np.minimum(1, t / a) * np.minimum(1, (d - t) / min(.12, d / 3)).clip(0)
def clar(m, d): t = T(d); f = hz(m); x = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1), (2, .06), (3, .45), (5, .2), (7, .08))); return x * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .06).clip(0) * .7
def upright(m, d): t = T(min(d, .9) + .1); f = hz(m); return (np.sin(2 * np.pi * f * t) + .55 * np.sin(4 * np.pi * f * t) * np.exp(-t * 5) + .25 * np.sin(6 * np.pi * f * t) * np.exp(-t * 9)) * np.exp(-t * 3.4) * np.minimum(1, (t[-1] - t) / .06)
def b808(m, d): t = T(d); f = hz(m); ph = 2 * np.pi * np.cumsum(f * (1 + 1.6 * np.exp(-t * 60))) / SR; return np.tanh(1.7 * np.sin(ph) * np.exp(-t * 1.6)) * np.minimum(1, (d - t) / .05).clip(0)
def kick(): t = T(.3); return np.sin(2 * np.pi * np.cumsum(48 + 130 * np.exp(-t * 42)) / SR) * np.exp(-t * 13) + .12 * np.exp(-t * 300)
def snare(): t = T(.24); return .75 * filt(_R.standard_normal(len(t)), 1400, 'high') * np.exp(-t * 21) * .5 + .55 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 26)
def clap(): t = T(.25); e = sum(np.exp(-np.clip(t - q, 0, 9) * (170 if q < .025 else 20)) * (t >= q) for q in (0, .011, .023, .034)); return filt(_R.standard_normal(len(t)), [900, 5200], 'band') * e * .5
def snap(): t = T(.13); return filt(_R.standard_normal(len(t)), [1700, 3900], 'band') * np.exp(-t * 60) * 1.5 + .3 * np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 80)
def hat(o=0): t = T(.22 if o else .06); return filt(_R.standard_normal(len(t)), 7500, 'high') * np.exp(-t * (16 if o else 75)) * .6
def shaker(): t = T(.09); return filt(_R.standard_normal(len(t)), 5500, 'high') * np.sin(np.pi * t / .09) ** 2 * .45
def tick(hi=1): t = T(.05); return np.sin(2 * np.pi * (2600 if hi else 1900) * t) * np.exp(-t * 150) + .4 * filt(_R.standard_normal(len(t)), 4000, 'high') * np.exp(-t * 300)
def thump(): t = T(.4); return np.sin(2 * np.pi * np.cumsum(42 + 34 * np.exp(-t * 26)) / SR) * np.exp(-t * 11)
def riser(d): t = T(d); return filt(_R.standard_normal(len(t)), 2500, 'high') * (t / d) ** 3 * .5
# ---------------- mixer
class Mix:
    def __init__(s, sec): n = int(sec * SR) + SR * 3; s.n = int(sec * SR); s.dry = np.zeros((n, 2)); s.wet = np.zeros((n, 2))
    def add(s, x, at, g=1., pan=0., rev=.15):
        i = int(at * SR); 
        if i < 0 or i >= s.n: return
        x = x[:len(s.dry) - i] * g; st = np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.2; s.dry[i:i + len(x)] += st; s.wet[i:i + len(x)] += st * rev
    def out(s, size=1.3):
        t = T(size); r = np.random.default_rng(9); ir = np.stack([filt(r.standard_normal(len(t)), 5000) * np.exp(-t * 6.9 / size) for _ in 'lr'], 1); ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([fftconvolve(s.wet[:, c], ir[:, c])[:len(s.wet)] for c in (0, 1)], 1)
        y = (s.dry + w)[:s.n]; y = np.stack([filt(y[:, c], 35, 'high') for c in (0, 1)], 1); y /= np.sqrt((y ** 2).mean()) / .12; return np.tanh(y * 1.1) / 1.1
def seq(M, ins, notes, bar0, st, g, pan=0, rev=.15, swing=0, up=0):
    for s_, m, l in notes: M.add(ins(m + up, l * st), bar0 + s_ * st + (swing * st if s_ % 4 == 2 else 0), g * _R.uniform(.9, 1.06), pan, rev)
def hum(): return _R.uniform(0, .006)
# ---------------- the tracks. L counts 4-bar phrases: layers join as the video goes on so it keeps building
def sneaky(sec):
    M = Mix(sec); st = 60 / 118 / 4; bar = 16 * st; sw = .55
    bass = [[38, 41, 43, 44], [45, 44, 43, 41], [43, 46, 50, 46], [45, 43, 40, 37]]
    A = [[(0, 74, 3), (3, 77, 2), (6, 76, 2), (8, 74, 3), (12, 69, 2)], [(2, 68, 2), (4, 69, 3), (8, 74, 4)], [(0, 70, 3), (3, 74, 2), (6, 79, 2), (8, 77, 3), (12, 74, 2)], [(0, 76, 2), (2, 73, 2), (4, 69, 3), (8, 67, 2), (10, 69, 2), (12, 73, 3)]]
    B = [[(0, 81, 2), (2, 80, 2), (4, 81, 3), (10, 77, 2), (12, 74, 3)], [(0, 81, 2), (2, 80, 2), (4, 81, 3), (8, 86, 5)], [(0, 82, 3), (4, 79, 3), (8, 77, 2), (10, 76, 2), (12, 74, 3)], [(0, 73, 2), (4, 76, 2), (8, 79, 2), (10, 77, 2), (12, 76, 3)]]
    ch = [(62, 65, 69), (62, 65, 69), (62, 67, 70), (61, 67, 69)]
    for b in range(int(sec / bar) + 1):
        t0 = b * bar; L = b // 4; k = b % 4
        for q in range(4): M.add(upright(bass[k][q], 4 * st), t0 + q * 4 * st, .5, 0, .05)
        seq(M, pizz, (A if L % 2 == 0 else B)[k], t0, st, 1.0, -.15, .22, sw)
        if L % 2: seq(M, clar, A[k], t0, st, .24, .3, .3, sw)
        for q in (4, 12): M.add(snap(), t0 + q * st, .5, .2, .3); L and M.add(snare(), t0 + q * st, .16)
        if b >= 2:
            for q in range(0, 16, 2): M.add(hat(), t0 + (q + (sw if q % 4 == 2 else 0)) * st, .2 if q % 4 else .12, .3, .05)
        if L: [M.add(pizz(m, 1), t0 + (q + sw) * st, .2, .35, .2) for q in (2, 10) for m in ch[k]]; [M.add(kick(), t0 + q * st, .5) for q in (0, 8)]
    return M.out(1.1)
def bouncy(sec):
    M = Mix(sec); st = 60 / 122 / 4; bar = 16 * st
    ch = [(60, 64, 67, 72), (57, 64, 69, 72), (60, 65, 69, 72), (59, 62, 67, 74)]; bs = [36, 33, 41, 43]
    A = [[(0, 79, 2), (2, 76, 2), (4, 79, 2), (6, 81, 2), (8, 79, 3), (12, 76, 3)], [(0, 84, 3), (3, 83, 3), (6, 81, 2), (8, 76, 6)], [(0, 81, 3), (4, 77, 2), (6, 81, 2), (8, 84, 3), (12, 81, 3)], [(0, 83, 3), (3, 81, 3), (6, 79, 2), (8, 74, 3), (12, 79, 4)]]
    B = [[(0, 72, 2), (3, 76, 2), (6, 79, 2), (10, 76, 2), (12, 79, 2)], [(0, 72, 2), (3, 76, 2), (6, 81, 2), (10, 76, 2), (12, 81, 2)], [(0, 72, 2), (3, 77, 2), (6, 81, 2), (10, 77, 2), (12, 81, 2)], [(0, 74, 2), (3, 79, 2), (6, 83, 2), (10, 79, 2), (12, 83, 2), (14, 86, 2)]]
    for b in range(int(sec / bar) + 1):
        t0 = b * bar; L = b // 4; k = b % 4
        for q, g in ((0, .3), (4, .3), (6, .2), (10, .24), (12, .3), (14, .2)): [M.add(uke(m, 1), t0 + q * st + j * .009, g, -.3, .1) for j, m in enumerate(ch[k] if q % 4 == 0 else ch[k][::-1])]
        [M.add(upright(bs[k] + o, 3 * st), t0 + q * st, .42, 0, .04) for q, o in ((0, 0), (6, 7), (8, 0), (14, 7))]
        if L % 2 == 0: seq(M, whistle, A[k], t0, st, .2, .1, .35)
        if L % 2 or b >= 8: seq(M, marimba, B[k], t0, st, .4, .3, .2)
        [M.add(clap(), t0 + q * st, .42, .1, .25) for q in (4, 12)]
        if b >= 1: [M.add(shaker(), t0 + q * st, .3 if q % 4 == 0 else .18, .4, .05) for q in range(0, 16, 2)]
        if b >= 2: [M.add(kick(), t0 + q * st, .45) for q in (0, 8)]
    return M.out(.9)
def beat(sec):
    M = Mix(sec); st = 60 / 88 / 4; bar = 16 * st
    ch = [(57, 60, 64, 67), (53, 57, 60, 64), (55, 60, 64, 67), (56, 59, 62, 64)]; bs = [33, 29, 36, 28]
    A = [[(0, 76, 3), (3, 72, 3), (6, 69, 3), (10, 72, 2), (12, 74, 2), (14, 76, 2)], [(0, 77, 3), (3, 72, 3), (6, 69, 4), (10, 72, 2), (12, 74, 3)], [(0, 76, 3), (3, 79, 3), (6, 76, 4), (10, 74, 2), (12, 72, 3)], [(0, 71, 3), (3, 74, 3), (6, 76, 4), (10, 80, 2), (12, 76, 4)]]
    for b in range(int(sec / bar) + 1):
        t0 = b * bar; L = b // 4; k = b % 4
        [M.add(rhodes(m, 14 * st), t0 + j * .012, .15, -.25 + j * .15, .3) for j, m in enumerate(ch[k])]
        seq(M, kalimba, A[k], t0, st, .42, .12, .35); L % 2 and seq(M, kalimba, A[k], t0 + 2 * st, st, .13, -.5, .4, 0, 12)
        if b >= 1 and b % 8 != 7 or b % 8 == 7 and False:
            for q, l in ((0, 6), (7, 3), (10, 5)): M.add(b808(bs[k], l * st), t0 + q * st, .32, 0, 0); M.add(kick(), t0 + q * st, .55, 0, .02)
        [M.add(snare(), t0 + q * st, .55, 0, .15) or M.add(clap(), t0 + q * st, .3, 0, .2) for q in (4, 12)]
        for q in range(0, 16, 2): M.add(hat(), t0 + q * st, .26 if q % 4 == 0 else .17, .25, .04)
        if b % 2: [M.add(hat(), t0 + (14 + j * .5) * st, .1 + .05 * j, .25, .04) for j in range(4)]
        if b % 4 == 3: M.add(riser(4 * st), t0 + 12 * st, .12, 0, .2)
    return M.out(1.2)
def haunted(sec):
    M = Mix(sec); st = 60 / 126 / 4; bar = 12 * st
    mel = [[(0, 76, 4), (4, 81, 4), (8, 84, 4)], [(0, 83, 8), (8, 80, 4)], [(0, 81, 4), (4, 83, 4), (8, 84, 4)], [(0, 83, 4), (4, 80, 4), (8, 76, 4)], [(0, 86, 4), (4, 84, 4), (8, 81, 4)], [(0, 84, 4), (4, 83, 4), (8, 81, 4)], [(0, 80, 4), (4, 83, 4), (8, 76, 4)], [(0, 81, 10)]]
    ch = [(57, 60, 64), (56, 59, 64), (57, 60, 64), (56, 59, 64), (57, 62, 65), (57, 60, 64), (56, 59, 62), (57, 60, 64)]; bs = [45, 40, 45, 40, 38, 45, 40, 45]
    for b in range(int(sec / bar) + 1):
        t0 = b * bar; L = b // 8; k = b % 8
        seq(M, musicbox, mel[k], t0, st, .36, .1, .5)
        M.add(upright(bs[k], 6 * st), t0, .7, 0, .15); [M.add(pizz(m, 1), t0 + q * st, .19, -.3, .3) for q in (4, 8) for m in ch[k]]
        if b >= 4: M.add(thump(), t0, 1., 0, .1); M.add(thump(), t0 + 2.2 * st, .6, 0, .1)
        if b >= 8: [M.add(saws(m, bar, 900, .3), t0, .09, .3, .4) for m in ch[k]]; M.add(shaker(), t0 + 4 * st, .3, .3); M.add(shaker(), t0 + 8 * st, .3, .3)
        if b >= 16: seq(M, clar, mel[k], t0, st, .09, -.3, .5, 0, -12)
    return M.out(2.4)
def ticking(sec):
    M = Mix(sec); st = 60 / 112 / 4; bar = 16 * st
    rt = [50, 46, 43, 45]; os_ = [[0, 12, 15, 12, 7, 12, 6, 12], [0, 12, 16, 12, 7, 12, 11, 12], [0, 12, 15, 12, 7, 12, 14, 12], [0, 12, 16, 12, 7, 12, 10, 12]]
    mel = [[(0, 74, 6), (6, 77, 4), (12, 76, 4)], [(0, 74, 6), (6, 70, 4), (12, 72, 4)], [(0, 74, 6), (6, 79, 4), (12, 77, 4)], [(0, 76, 8), (8, 73, 8)]]
    for b in range(int(sec / bar) + 1):
        t0 = b * bar; L = b // 4; k = b % 4
        for j in range(8): M.add(saws(rt[k] + os_[k][j], 1.5 * st, 1500, .008), t0 + j * 2 * st, .34 if j % 4 == 0 else .24, -.2, .2)
        [M.add(tick(j % 2 == 0), t0 + j * 4 * st, .3, .35, .25) for j in range(4)]
        M.add(saws(rt[k] - 12, bar, 260, .02), t0, .45, 0, .05)
        if b >= 2: [M.add(thump(), t0 + q * st, g) for q, g in ((0, 1.), (6, .55), (8, .8))]
        if b >= 4: seq(M, rhodes, mel[k], t0, st, .3, .15, .5); seq(M, musicbox, mel[k], t0, st, .1, .3, .5, 0, 12)
        if b >= 8: [M.add(hat(), t0 + q * st, .16, .3, .05) for q in range(0, 16, 2)]; M.add(clap(), t0 + 12 * st, .2, 0, .4)
        if k == 3: M.add(riser(4 * st), t0 + 12 * st, .13, 0, .3)
    return M.out(1.8)
TRACKS = dict(sneaky=sneaky, bouncy=bouncy, beat=beat, haunted=haunted, ticking=ticking)
def under(voice, sr, name, fx=None, start=0., level=.2, bass=0.):
    """Voice with a track under it: the music dips while she talks and comes back up in the gaps."""
    from scipy.signal import resample_poly
    from math import gcd
    g = gcd(SR, sr); up = lambda x: resample_poly(x, SR // g, sr // g); v = up(voice); n = len(v); m = TRACKS[name](n / SR + .1)[:n]
    m = np.stack([m[:, c] - .45 * filt(m[:, c], [900, 3600], 'band', 1) for c in (0, 1)], 1)   # leave room for the voice
    lo = np.stack([filt(m[:, c], 130, o=2) for c in (0, 1)], 1) * bass   # deep bass does not cover a voice, so it can stay up
    w = int(.18 * SR); e = np.convolve((np.abs(v) > .02).astype(float), np.ones(w) / w, 'same').clip(0, 1); vr = np.sqrt((v[np.abs(v) > .02] ** 2).mean())
    m = (m * (1 - .5 * e)[:, None] + lo) * vr / .12 * level * 2; f = int(.05 * SR); m[:f] *= np.linspace(0, 1, f)[:, None]; m[-SR:] *= np.linspace(1, 0, SR)[:, None]
    y = v[:, None] * .95 + m + (0 if fx is None else up(fx)[:n, None]); return y / max(1, np.abs(y).max() / .97)
