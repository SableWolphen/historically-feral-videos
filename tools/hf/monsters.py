"""Monster voices built like a real throat: rough pulses of air through a big mouth, plus breath. No recordings, nothing to license."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def curve(d, *pts): t = np.arange(int(d * SR)) / SR; return np.interp(t, [p[0] * d for p in pts], [p[1] for p in pts])
def slow(r, n, hz): k = int(n / SR * hz) + 3; return np.interp(np.arange(n), np.linspace(0, n, k), r.standard_normal(k))
def throat(d, f0, mouth, rough=.35, flutter=24, breath=.5, seed=1, drive=2.5):
    """f0 and mouth (how open, 0 to 1) are curves. flutter is the rattle in the throat."""
    r = np.random.default_rng(seed); n = len(f0); f = f0 * (1 + .05 * slow(r, n, 9) + rough * .12 * slow(r, n, 60)); ph = np.cumsum(f) / SR
    cyc = np.floor(ph).astype(int); amp = 1 + rough * r.standard_normal(cyc.max() + 2); u = ph % 1
    src = np.where(u < .6, np.sin(np.pi * u / .6) ** 2 * (1 - u), 0) * amp[cyc]; src = np.diff(src, prepend=0) * 55 + .35 * np.sin(np.pi * ph) * (1 + slow(r, n, 7) * .3)
    fl = np.cumsum(flutter * (1 + .22 * slow(r, n, 8))) / SR; rat = .35 + .65 * np.clip(np.sin(2 * np.pi * fl), 0, 1) ** .7
    air = r.standard_normal(n) * (.25 + .75 * np.clip(np.sin(2 * np.pi * ph), 0, 1)); x = (src + breath * air) * rat; y = np.zeros(n)
    lo = [(130, 330, 1.5), (330, 620, 1.), (850, 1300, .32), (2000, 3000, .12)]; hi = [(260, 620, 1.2), (650, 1150, 1.3), (1300, 2100, .8), (2500, 4200, .4)]
    for (a, b, g), (a2, b2, g2) in zip(lo, hi): y += bp(x, a, b) * g * (1 - mouth) + bp(x, a2, b2) * g2 * mouth
    y /= np.sqrt((y ** 2).mean()) + 1e-9; b_ = lp(src * rat, 140); b_ /= np.sqrt((b_ ** 2).mean()) + 1e-9   # a little deep bass, but mostly sound a phone speaker can play
    y = np.tanh((y + .35 * b_) * drive * .4); return sosfilt(butter(2, 75, 'high', fs=SR, output='sos'), y)
def room(x, size=.9, mix=.25, seed=2):
    n = int(size * SR); t = np.arange(n) / SR; ir = lp(np.random.default_rng(seed).standard_normal(n), 3500) * np.exp(-t * 6.5 / size); ir /= np.sqrt((ir ** 2).sum()); x = np.pad(x, (0, n)); return x + mix * fftconvolve(x, ir)[:len(x)]
def fade(x, a=.05, b=.25): n, m = int(a * SR), int(b * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m) ** 1.5; return x
def growl(): d = 2.8; e = curve(d, (0, .15), (.25, .7), (.6, 1), (.85, .8), (1, 0)); return room(fade(throat(d, curve(d, (0, 48), (.5, 62), (1, 44)), curve(d, (0, .05), (.6, .22), (1, .05)), .4, 21, .45, 3) * e), .6, .15)
def snarl():
    d = 2.4; e = curve(d, (0, .3), (.45, .6), (.62, 1), (.75, 1), (1, 0)); return room(fade(throat(d, curve(d, (0, 70), (.5, 92), (.68, 165), (.8, 150), (1, 80)), curve(d, (0, .15), (.5, .35), (.66, 1), (1, .3)), .6, 31, .9, 5, 3.4) * e), .5, .15)
def roar():
    d = 3.4; a = throat(d, curve(d, (0, 60), (.18, 125), (.45, 145), (1, 52)), curve(d, (0, .1), (.2, .85), (.55, 1), (1, .2)), .55, 27, .7, 7, 3.4); b = throat(d, curve(d, (0, 34), (.2, 66), (.5, 74), (1, 30)), curve(d, (0, .1), (.25, .5), (1, .1)), .5, 17, .3, 8, 3)
    return room(fade((a + .9 * b) * curve(d, (0, .2), (.18, 1), (.55, .95), (1, 0)), .04, .7), 1.8, .4)
def breathing():
    d = 5.; r = np.random.default_rng(9); n = int(d * SR); t = np.arange(n) / SR; w = r.standard_normal(n); inh = np.clip(np.sin(np.pi * (t - .2) / 1.7), 0, 1) * (t > .2) * (t < 1.9); ex = np.clip(np.sin(np.pi * np.clip((t - 2.2) / 2.5, 0, 1) ** .7), 0, 1)
    rat = .5 + .5 * np.clip(np.sin(2 * np.pi * np.cumsum(17 * (1 + .3 * slow(r, n, 6))) / SR), 0, 1); low = throat(d, curve(d, (0, 36), (1, 42)), curve(d, (0, .1), (1, .2)), .6, 13, .4, 10); return room(fade(bp(w, 700, 2300) * inh * .55 + bp(w, 250, 1100) * ex * rat * 1.1 + low * ex * .55 + low * inh * .15), .5, .15)
def howl():
    d = 4.2; r = np.random.default_rng(11); n = int(d * SR); f = curve(d, (0, 210), (.16, 400), (.3, 455), (.62, 440), (.85, 350), (1, 240)) * (1 + .009 * np.sin(2 * np.pi * 5.1 * np.arange(n) / SR) + .006 * slow(r, n, 12)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * ph) * g for k, g in ((1, 1), (2, .42), (3, .2), (4, .08), (.5, .10))) + bp(r.standard_normal(n), 400, 1600) * .12; return room(fade(y * curve(d, (0, 0), (.14, .8), (.35, 1), (.7, .8), (1, 0)), .1, .8), 2.6, .8)
VOICES = [('DEEP GROWL', growl), ('ANGRY SNARL', snarl), ('BIG ROAR', roar), ('HEAVY BREATHING', breathing), ('FAR AWAY HOWL', howl)]
def make(fn): x = fn(); return x / np.abs(x).max() * .9
