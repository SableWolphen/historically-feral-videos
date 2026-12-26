"""Light background music, synthesized (no samples, nothing to license)."""
import numpy as np
SR = 24000
NOTE = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}

def hz(n): return 440.0 * 2 ** ((n - 69) / 12)

PRESETS = {
    'playful':   dict(bpm=104, chords=[(60, 'maj'), (65, 'maj'), (67, 'maj'), (60, 'maj'), (57, 'min'), (65, 'maj'), (67, 'maj'), (67, 'maj')], pluck=True, pad=0.5, drum=True),
    'adventure': dict(bpm=96, chords=[(62, 'min'), (58, 'maj'), (60, 'maj'), (57, 'maj')], pluck=True, pad=0.7, drum=True),
    'serious':   dict(bpm=66, chords=[(57, 'min'), (53, 'maj'), (60, 'maj'), (55, 'maj')], pluck=False, pad=1.0, drum=False),
    'dark':      dict(bpm=76, chords=[(57, 'min'), (53, 'maj'), (50, 'min'), (52, 'maj')], pluck=True, pad=0.95, drum=True),
    'mystery':   dict(bpm=72, chords=[(57, 'min'), (57, 'min'), (53, 'maj'), (52, 'maj')], pluck=True, pad=0.8, drum=False),
    'warm':      dict(bpm=80, chords=[(60, 'maj'), (57, 'min'), (65, 'maj'), (67, 'maj')], pluck=True, pad=0.8, drum=False),
}

def tri(f, t): return 2 * np.abs(2 * ((t * f) % 1) - 1) - 1

def make(mood, seconds, seed=0):
    p = PRESETS.get(mood, PRESETS['playful'])
    rng = np.random.default_rng(seed)
    n = int(seconds * SR); out = np.zeros(n, np.float32)
    beat = 60 / p['bpm']; bar = beat * 4
    i = 0; tbar = 0.0
    while tbar < seconds:
        root, q = p['chords'][i % len(p['chords'])]
        third = 4 if q == 'maj' else 3
        notes = [root - 12, root, root + third, root + 7]
        s0 = int(tbar * SR); s1 = min(n, int((tbar + bar) * SR))
        tt = np.arange(s1 - s0) / SR
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.3)
        pad = sum(np.sin(2 * np.pi * hz(m) * tt) * (0.5 if k == 0 else 0.28) for k, m in enumerate(notes))
        out[s0:s1] += (pad * env * 0.05 * p['pad']).astype(np.float32)
        if p['pluck']:
            arp = [root, root + third, root + 7, root + 12, root + 7, root + third, root, root + 7]
            for k in range(8):
                a0 = tbar + k * beat / 2
                if a0 >= seconds: break
                m = arp[(k + i) % 8] + 12
                L = int(0.45 * SR); q0 = int(a0 * SR); q1 = min(n, q0 + L)
                t2 = np.arange(q1 - q0) / SR
                tone = (tri(hz(m), t2) * 0.6 + np.sin(2 * np.pi * hz(m) * 2 * t2) * 0.2) * np.exp(-t2 * 7)
                out[q0:q1] += (tone * 0.045).astype(np.float32)
        if p['drum']:
            for k in range(4):
                a0 = tbar + k * beat
                if a0 >= seconds: break
                q0 = int(a0 * SR); L = int(0.12 * SR); q1 = min(n, q0 + L)
                t2 = np.arange(q1 - q0) / SR
                if k % 2 == 0:
                    kick = np.sin(2 * np.pi * (90 - 50 * t2 / 0.12) * t2) * np.exp(-t2 * 30)
                    out[q0:q1] += (kick * 0.07).astype(np.float32)
                else:
                    sh = rng.standard_normal(q1 - q0) * np.exp(-t2 * 45)
                    out[q0:q1] += (sh * 0.012).astype(np.float32)
        tbar += bar; i += 1
    # gentle fade in and out
    f = int(1.0 * SR); out[:f] *= np.linspace(0, 1, f); out[-f * 2:] *= np.linspace(1, 0, f * 2)
    return out

def cue(kind, rng):
    """Small synthesized sound effects."""
    if kind == 'whoosh':
        n = int(.34 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); k = 1 - np.exp(-np.linspace(.12, .9, n)); y = np.zeros(n); a = 0.
        for i in range(n): a += k[i] * (x[i] - a) * .5; y[i] = a
        return (y * np.sin(np.pi * t / .34) ** 2 * .16).astype(np.float32)
    if kind == 'pop':
        n = int(.11 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * (420 * t + 2600 * t * t)) * np.exp(-t * 38) * .20).astype(np.float32)
    n = int(.05 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * 900 * t) * np.exp(-t * 110) * .035).astype(np.float32)

def mixdown(voice, mood, total, cues, spans, wav, seed=0):
    import soundfile as sf
    n = len(voice); mus = make(mood, total + .1, seed)[:n]; mus = np.pad(mus, (0, n - len(mus))) * 1.5
    # duck the music under the voice
    w = int(.12 * SR); e = np.convolve((np.abs(voice) > .02).astype(np.float32), np.ones(w) / w, 'same'); mus = mus * (1 - .55 * np.clip(e, 0, 1))
    fxs = np.zeros(n, np.float32); rng = np.random.default_rng(seed); g = .45 if mood == 'serious' else 1
    for t, k in cues:
        if mood == 'serious' and k == 'pop': continue
        c = cue(k, rng) * g; i = int(max(0, t - (.1 if k == 'whoosh' else 0)) * SR); c = c[:max(0, n - i)]; fxs[i:i + len(c)] += c
    import os; np.savez_compressed(os.path.join(os.path.dirname(wav), 'parts.npz'), voice=voice, fx=fxs, mood=mood)
    if os.environ.get('HF_THEME', 'feralsong') and os.path.exists('/usr/share/sounds/sf2/FluidR3_GM.sf2'):   # the channel's theme song, same on every video
        import songs, tracks; sf.write(wav, tracks.under(voice, SR, os.environ.get('HF_THEME', 'feralsong'), fxs, level=.23, bass=.15), tracks.SR); return
    d = int(.011 * SR); L = voice * .95 + mus + fxs; R = voice * .95 + np.roll(mus, d) + np.roll(fxs, d // 3)
    y = np.stack([L, R], 1); y /= max(1, np.abs(y).max() / .97); sf.write(wav, y, SR)


def harmonica_jingle(sr):
    """Two lines of Jingle Bells (James Pierpont, 1857) on a synthesized harmonica with sleigh bells."""
    E, G, C, D, F = 659.26, 783.99, 523.25, 587.33, 698.46; q = .27
    seq = [(E, 1), (E, 1), (E, 2), (E, 1), (E, 1), (E, 2), (E, 1), (G, 1), (C, 1.5), (D, .5), (E, 4), (F, 1), (F, 1), (F, 1.5), (F, .5), (F, 1), (E, 1), (E, 1), (E, .5), (E, .5), (E, 1), (D, 1), (D, 1), (E, 1), (D, 2), (G, 2)]
    out = []; rng = np.random.default_rng(5)
    for f, d in seq:
        n = int(d * q * sr); t = np.arange(n) / sr; vib = 1 + .004 * np.sin(2 * np.pi * 5.5 * t); ph = 2 * np.pi * f * np.cumsum(vib) / sr
        w = sum(np.sin(k * ph) * a for k, a in ((1, 1), (2, .55), (3, .5), (4, .22), (5, .2), (6, .08))) / 2.4
        env = np.minimum(1, t / .03) * np.minimum(1, (d * q - t) / .05).clip(0); out.append(w * env)
    x = np.concatenate(out).astype(np.float32); step = int(q * sr)
    for i in range(0, len(x) - 1, step):
        n = min(int(.12 * sr), len(x) - i); t = np.arange(n) / sr; x[i:i + n] += sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f in (4200, 5370, 6810)).astype(np.float32) * np.exp(-t * 34).astype(np.float32) * .12
    return x * .5
