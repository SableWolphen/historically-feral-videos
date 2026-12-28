"""Monster voices for the creepy videos. Real recorded creature sounds (creature/, Freedoom project, BSD license: keep LICENSE.txt), slowed down
so they sound bigger, with two copies at different speeds so nothing repeats like an engine. The breathing and the howl are made from scratch."""
import os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)) + '/creature/'
def filt(x, f, kind): return sosfilt(butter(2, f, kind, fs=SR, output='sos'), x)
def curve(n, *pts): return np.interp(np.linspace(0, 1, n), [p[0] for p in pts], [p[1] for p in pts])
def slow(r, n, hz): k = int(n / SR * hz) + 3; return np.interp(np.arange(n), np.linspace(0, n, k), r.standard_normal(k))
def rec(name, speed, hi=5200):
    x, sr = sf.read(f'{HERE}DS{name}.wav'); x = x - x.mean(); x = resample_poly(x, SR, sr); i = np.where(np.abs(x) > .04)[0]; x = x[i[0]:i[-1]]; n = int(len(x) / speed); x = np.interp(np.arange(n) * speed, np.arange(len(x)), x); return filt(filt(x, 85, 'high'), min(hi, sr * .45 * speed), 'low')
def mix(*parts):   # (sound, start second, loudness)
    n = max(int(s * SR) + len(x) for x, s, g in parts); y = np.zeros(n)
    for x, s, g in parts: i = int(s * SR); y[i:i + len(x)] += x / (np.sqrt((x ** 2).mean()) + 1e-9) * g
    return y
def fade(x, a=.02, b=.2): n, m = int(a * SR), int(b * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m) ** 1.5; return x
def room(x, size, wet, seed=2):
    n = int(size * SR); t = np.arange(n) / SR; ir = filt(np.random.default_rng(seed).standard_normal(n), 3200, 'low') * np.exp(-t * 6.5 / size); ir /= np.sqrt((ir ** 2).sum()); x = np.pad(x, (0, n)); return x + wet * fftconvolve(x, ir)[:len(x)]
def growl(): return room(fade(mix((rec('MANSIT', .80), 0, 1.), (rec('SGTSIT', .66), .12, .6)), .05, .4), .7, .2)
def bite(): return room(fade(mix((rec('SGTSIT', .84), 0, .7), (rec('SGTATK', .80), .75, 1.2)), .02, .3), .5, .15)
def roar(): return room(fade(mix((rec('BRSSIT', .82), 0, 1.), (rec('BRSSIT', .61), .03, .6)), .02, .6), 1.6, .35)
def giant(): return room(fade(mix((rec('SPISIT', .74), 0, 1.), (rec('CYBSIT', .80), .1, .7)), .05, .8), 2.2, .45)
def moan(): return room(fade(mix((rec('PESIT', .68), 0, 1.), (rec('PESIT', .52), .15, .5)), .15, .6), 2.4, .6)
def shriek(): return room(fade(mix((rec('KNTSIT', .88), 0, 1.), (rec('KNTSIT', .64), .04, .5)), .02, .4), 1.4, .35)
def breathing():
    d = 5.4; r = np.random.default_rng(9); n = int(d * SR); t = np.arange(n) / SR; w = r.standard_normal(n); inh = np.clip(np.sin(np.pi * np.clip((t - .2) / 1.8, 0, 1)), 0, 1) ** 1.4; ex = np.sin(np.pi * np.clip((t - 2.3) / 2.8, 0, 1) ** .6) ** 1.3
    wob = np.clip(1 + .35 * slow(r, n, 11), .2, 2); band = lambda a, b: filt(filt(w, a, 'high'), b, 'low'); return room(fade((band(900, 2400) * inh * .8 + (band(280, 900) * 1.5 + band(1100, 1700) * .5) * ex) * wob, .1, .4), .5, .2)
def howl():
    d = 4.2; r = np.random.default_rng(11); n = int(d * SR); f = curve(n, (0, 210), (.16, 400), (.3, 455), (.62, 440), (.85, 350), (1, 240)) * (1 + .012 * slow(r, n, 6) + .006 * slow(r, n, 14)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = sum(np.sin(k * ph) * g for k, g in ((1, 1), (2, .42), (3, .2), (4, .08))) + filt(r.standard_normal(n), [400, 1600], 'band') * .12; return room(fade(y * curve(n, (0, 0), (.14, .8), (.35, 1), (.7, .8), (1, 0)), .1, .8), 2.6, .8)
VOICES = [('GROWL', growl), ('GROWL, THEN BITE', bite), ('ROAR', roar), ('GIANT ROAR', giant), ('MOAN IN THE WOODS', moan), ('SHRIEK', shriek), ('BREATHING', breathing), ('FAR AWAY HOWL', howl)]
def make(fn): x = fn(); return x / np.abs(x).max() * .9
