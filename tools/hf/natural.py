"""The more natural voices (Pocket TTS, free, CC-BY 4.0), copied from made-up sample voices in tools/hf/voices. A voice name like n5 means voices/s5.wav.
Each sentence is read back by a speech checker; if words are wrong it is spoken again."""
import glob, re, numpy as np, soundfile as sf, sherpa_onnx as s, difflib, os
B = '/home/claude/tts/'; HERE = os.path.dirname(os.path.abspath(__file__)); _t = None; _r = None; _ref = {}
def tts():
    global _t
    if _t is None: p = B + 'pocket/'; m = s.OfflineTtsPocketModelConfig(lm_flow=p + 'lm_flow.onnx', lm_main=p + 'lm_main.onnx', encoder=p + 'encoder.onnx', decoder=p + 'decoder.onnx', text_conditioner=p + 'text_conditioner.onnx', vocab_json=p + 'vocab.json', token_scores_json=p + 'token_scores.json'); _t = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(pocket=m, num_threads=2)))
    return _t
def hear(a, sr):
    global _r
    if _r is None: d = glob.glob(B + 'whisper/*/')[0]; g = lambda p: glob.glob(d + p)[0]; _r = s.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'), decoder=g('*decoder.int8.onnx'), tokens=g('*tokens.txt'), language='en', task='transcribe', num_threads=2)
    q = _r.create_stream(); q.accept_waveform(sr, np.concatenate([np.zeros(sr // 3, np.float32), a, np.zeros(sr // 2, np.float32)])); _r.decode_stream(q); return q.result.text
norm = lambda x: re.sub(r'[^a-z0-9 ]', '', x.lower().replace('-', ' ')).split()
def synth(text, voice, speed=1.0, tries=5):
    if voice not in _ref: a, sr = sf.read(f'{HERE}/voices/s{voice[1:]}.wav', dtype='float32'); _ref[voice] = (a.tolist(), sr)
    best = None; want = norm(text)
    for k in range(tries):
        g = s.GenerationConfig(); g.reference_audio, g.reference_sample_rate = _ref[voice]; g.num_steps = 8; g.speed = speed; g.extra = {'seed': str(11 + k * 7)}; o = tts().generate(text, g); a = np.asarray(o.samples, np.float32); sec = len(a) / o.sample_rate
        e = 1 - difflib.SequenceMatcher(None, want, norm(hear(a, o.sample_rate))).ratio(); slow = max(0, sec / max(1, len(want)) - .75) * .5
        if best is None or e + slow < best[0]: best = (e + slow, a, o.sample_rate)
        if e <= .04 and slow == 0: break
    if best[0] > .25: print('   check by ear:', round(best[0], 2), text, flush=True)
    return best[1], best[2]
