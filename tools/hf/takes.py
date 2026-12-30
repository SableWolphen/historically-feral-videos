"""NOT USED FOR SHORTS: the owner chose the original narrator instead (December 30, 2026). Kept only as an experiment.

Closest-match narration for the approved female voice (her.wav, which is never changed).

Why: the voice tool only listens to the first seconds of a reference, and the start of her.wav is not typical of her.
So this uses the middle of the recording, speaks each script row in one go (no drift between sentences), makes many takes,
and keeps the one closest to the whole approved recording. Then it cuts the row into sentences for the captions.

    import takes; takes.on(rows)      # rows = list of narration strings; do this before render.render()
Needs ~/tts/full (sherpa-onnx-pocket-tts-2026-01-26) and ~/tts/spk.onnx (wespeaker_en_voxceleb_resnet34_LM), both from the sherpa-onnx releases."""
import os, re, difflib, hashlib, itertools, numpy as np, soundfile as sf, voice as V, natural as N
T = os.path.expanduser('~/tts/'); CACHE = os.environ.get('HF_TAKES', '/tmp/hf-takes/'); PART = (4.45, 12.3); _m = {}
def pitch(x, s):
    n = int(.04 * s); P = []
    for i in range(0, len(x) - n, n // 2):
        q = x[i:i + n] * np.hanning(n)
        if np.sqrt((q ** 2).mean()) < .015: continue
        c = np.fft.irfft(abs(np.fft.rfft(q, 4 * n)) ** 2); a, b = int(s / 400), int(s / 110); k = a + c[a:b].argmax()
        if c[k] > .45 * c[0]: P.append(s / k)
    return float(np.median(P)) if P else 0.
def _load():
    import sherpa_onnx as s
    if _m: return
    d = T + 'full/'; p = lambda n: d + n + '.onnx'
    _m['tts'] = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(pocket=s.OfflineTtsPocketModelConfig(lm_flow=p('lm_flow'), lm_main=p('lm_main'), encoder=p('encoder'), decoder=p('decoder'), text_conditioner=p('text_conditioner'), vocab_json=d + 'vocab.json', token_scores_json=d + 'token_scores.json'), num_threads=2)))
    _m['spk'] = s.SpeakerEmbeddingExtractor(s.SpeakerEmbeddingExtractorConfig(model=T + 'spk.onnx', num_threads=2)); a, sr = sf.read(N.HERE / 'voices' / 'her.wav', dtype='float32'); _m['sr'] = sr; _m['ref'] = a[int(PART[0] * sr):int(PART[1] * sr)].tolist(); _m['her'] = emb(a, sr); _m['pitch'] = pitch(a, sr)
def emb(a, sr): st = _m['spk'].create_stream(); st.accept_waveform(sr, a.astype(np.float32)); st.input_finished(); v = np.array(_m['spk'].compute(st)); return v / np.linalg.norm(v)
def like(a, sr): _load(); return float(emb(a, sr) @ _m['her'])
def level(a, sr, db=-21.):
    n = int(.05 * sr); r = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, max(1, len(a) - n), n)]); r = r[r > r.max() * .15]; a = a * (10 ** (db / 20) / np.sqrt((r ** 2).mean())); hot = np.abs(a) > .8; a[hot] = np.sign(a[hot]) * (.8 + .15 * np.tanh((np.abs(a[hot]) - .8) / .15)); return a
def trim(a, sr):
    k = np.where(np.abs(a) > .012)[0]; return a[max(0, k[0] - int(.03 * sr)):k[-1] + int(.07 * sr)] if len(k) else a
def cut(a, sr, sents):
    """Cut one spoken row into its sentences, at the real pauses."""
    if len(sents) == 1: return [trim(a, sr)]
    n = int(.01 * sr); r = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, len(a) - n, n)]); q = np.convolve(r, np.ones(5) / 5, 'same') < max(.006, .05 * np.percentile(r, 90)); runs = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if i > 15 and j < len(q) - 15 and j - i >= 8: runs.append((i, j))
            i = j
        else: i += 1
    w = np.cumsum([len(N.norm(s)) for s in sents]) / sum(len(N.norm(s)) for s in sents); runs = sorted(sorted(runs, key=lambda z: z[0] - z[1])[:12]); best = None
    for c in itertools.combinations(runs, len(sents) - 1):
        e = sum(abs((x + y) / 2 / len(q) - g) * 3 - min(.6, (y - x) * .01) * .5 for (x, y), g in zip(c, w[:-1]))
        if best is None or e < best[0]: best = (e, c)
    if best is None: return None
    P = [0] + [int((x + y) / 2 * n) for x, y in best[1]] + [len(a)]; return [trim(a[x:y], sr) for x, y in zip(P, P[1:])]
def ok(text, a, sr): return difflib.SequenceMatcher(None, N.norm(text), N.norm(N.hear(a, sr))).ratio()
def row(text, tries=14):
    import sherpa_onnx as s
    _load(); sents = V.sentences(text); say = ' '.join(V.spoken(x) for x in sents); os.makedirs(CACHE, exist_ok=True); fn = CACHE + hashlib.md5(('v2' + say).encode()).hexdigest() + '.npz'
    if os.path.exists(fn): z = np.load(fn); return sents, [z[f'a{i}'] for i in range(len(sents))]
    C = []
    for k in range(tries):
        g = s.GenerationConfig(); g.reference_audio, g.reference_sample_rate = _m['ref'], _m['sr']; g.num_steps = 10; g.speed = 1.0; g.extra = {'seed': str(11 + 7 * k), 'temperature': ('0.5', '0.7')[k % 2]}; o = _m['tts'].generate(say, g); a = np.asarray(o.samples, np.float32); sr = o.sample_rate
        if len(a) < sr * .5 or not np.isfinite(a).all(): continue
        w = ok(say, a, sr); p = pitch(a, sr); rate = len(a) / sr / len(N.norm(say)); sc = like(a, sr) - 1.5 * max(0, .93 - w) - .5 * abs(np.log2(max(p, 60) / _m['pitch'])) - 2 * max(0, rate - .085); C.append((sc, k, a, w, p, sr))
    for sc, k, a, w, p, sr in sorted(C, key=lambda z: -z[0]):
        parts = cut(level(a, sr), sr, sents)
        if parts is None or (len(sents) > 1 and min(ok(V.spoken(x), y, sr) for x, y in zip(sents, parts)) < .6): continue
        print(f'like {like(a, sr):.2f} words {w:.2f} pitch {p:.0f} {len(a) / sr:.1f}s | {text[:70]}', flush=True); np.savez(fn, **{f'a{i}': y for i, y in enumerate(parts)}); return sents, parts
    raise RuntimeError('no clean take: ' + text)
CLIP = {}
def on(rows):
    for t in rows:
        s_, p_ = row(t); CLIP.update(zip((V.spoken(x) for x in s_), p_))
    old = N.synth
    def synth(text, voice, speed=1.0, tries=5):
        if voice == 'her' and text not in CLIP: s_, p_ = row(text); CLIP[text] = np.concatenate(p_)
        return (CLIP[text], N_SR) if voice == 'her' else old(text, voice, speed, tries)
    N.synth = synth
N_SR = 24000
