"""Light background music, synthesized (no samples, nothing to license)."""
import numpy as np
SR = 24000
NOTE = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}

def hz(n): return 440.0 * 2 ** ((n - 69) / 12)

PRESETS = {
    'playful':   dict(bpm=104, chords=[(60, 'maj'), (65, 'maj'), (67, 'maj'), (60, 'maj'), (57, 'min'), (65, 'maj'), (67, 'maj'), (67, 'maj')], pluck=True, pad=0.5, drum=True),
    'adventure': dict(bpm=96, chords=[(62, 'min'), (58, 'maj'), (60, 'maj'), (57, 'maj')], pluck=True, pad=0.7, drum=True),
    'serious':   dict(bpm=66, chords=[(57, 'min'), (53, 'maj'), (60, 'maj'), (55, 'maj')], pluck=False, pad=1.0, drum=False),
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
