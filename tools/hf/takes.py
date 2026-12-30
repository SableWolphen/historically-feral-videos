"""Pick the best of several takes for the approved narrator, so her pitch and loudness stay steady from line to line.
import takes; takes.on()   before rendering. Same approved reference, same voice tool; it only chooses between takes."""
import re, difflib, numpy as np, voice as V, natural as N
TARGET = 178.                                                # middle of the approved her.wav recording, in Hz
def pitch(x, s):
    n = int(.04 * s); P = []
    for i in range(0, len(x) - n, n // 2):
        q = x[i:i + n] * np.hanning(n)
        if np.sqrt((q ** 2).mean()) < .015: continue
        c = np.fft.irfft(abs(np.fft.rfft(q, 4 * n)) ** 2); a, b = int(s / 400), int(s / 110); k = a + c[a:b].argmax()
        if c[k] > .45 * c[0]: P.append(s / k)
    return float(np.median(P)) if P else 0.
def level(a, sr, db=-23.):
    n = int(.05 * sr); r = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, max(1, len(a) - n), n)]); r = r[r > r.max() * .15]
    a = a * (10 ** (db / 20) / np.sqrt((r ** 2).mean())); return np.tanh(a / .9) * .9
def synth(text, voice, speed=1.0, tries=7):
    import sherpa_onnx as s, soundfile as sf
    if voice != 'her': return _old(text, voice, speed)
    if voice not in N._ref: a, sr = sf.read(N.HERE / 'voices' / 'her.wav', dtype='float32'); N._ref[voice] = (a.tolist(), sr)
    want = N.norm(text); C = []
    for k in range(tries):
        g = s.GenerationConfig(); g.reference_audio, g.reference_sample_rate = N._ref[voice]; g.num_steps = 8; g.speed = speed; g.extra = {'seed': str(11 + k * 7)}; o = N.tts().generate(text, g); a = np.asarray(o.samples, np.float32)
        if not len(a) or not np.isfinite(a).all(): continue
        sec = len(a) / o.sample_rate; e = 1 - difflib.SequenceMatcher(None, want, N.norm(N.hear(a, o.sample_rate))).ratio(); slow = max(0, sec / max(1, len(want)) - .55); p = pitch(a, o.sample_rate); off = abs(np.log2(max(p, 60) / TARGET))
        C.append((e * 2 + slow + off, e, p, a, o.sample_rate))
        if e <= .04 and off < .1 and slow < .02: break
    b = min(C, key=lambda q: q[0]); print(f'   take {len(C)}: words {1 - b[1]:.2f} pitch {b[2]:.0f} | {text[:60]}', flush=True)
    if b[1] > .3: raise RuntimeError('words came out wrong: ' + text)
    return level(b[3], b[4]), b[4]
_old = N.synth
def on(): N.synth = synth
