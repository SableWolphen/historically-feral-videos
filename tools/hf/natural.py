"""Free local Pocket TTS using only the two approved fictional host references."""
import difflib
import glob
import re
from pathlib import Path
import numpy as np
import soundfile as sf
from paths import MODEL_DIR

HERE=Path(__file__).resolve().parent
_t=None
_r=None
_ref={}

def model_file(name):
    for suffix in ('.onnx','.int8.onnx'):
        p=MODEL_DIR/'pocket'/(name+suffix)
        if p.is_file(): return str(p)
    raise FileNotFoundError(f'Missing Pocket TTS model {name} in {MODEL_DIR}/pocket; see tools/README.md')

def tts():
    global _t
    if _t is None:
        import sherpa_onnx as s
        p=MODEL_DIR/'pocket'
        m=s.OfflineTtsPocketModelConfig(lm_flow=model_file('lm_flow'),lm_main=model_file('lm_main'),encoder=model_file('encoder'),decoder=model_file('decoder'),text_conditioner=model_file('text_conditioner'),vocab_json=str(p/'vocab.json'),token_scores_json=str(p/'token_scores.json'))
        _t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(pocket=m,num_threads=2)))
    return _t

def hear(a,sr):
    global _r
    if _r is None:
        import sherpa_onnx as s
        dirs=sorted((MODEL_DIR/'whisper').glob('*/'))
        if not dirs: raise FileNotFoundError(f'Missing Whisper checker in {MODEL_DIR}/whisper; see tools/README.md')
        d=dirs[0]
        def g(pattern):
            paths=sorted(d.glob(pattern))
            if not paths: raise FileNotFoundError(f'Missing Whisper {pattern} in {d}')
            return str(paths[0])
        _r=s.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),language='en',task='transcribe',num_threads=2)
    q=_r.create_stream(); q.accept_waveform(sr,np.concatenate([np.zeros(sr//3,np.float32),a,np.zeros(sr//2,np.float32)])); _r.decode_stream(q)
    return q.result.text

norm=lambda x: re.sub(r'[^a-z0-9 ]','',x.lower().replace('-',' ')).split()
def synth(text,voice,speed=1.0,tries=5):
    if voice not in ('her','him'): raise ValueError('Use her or him only')
    import sherpa_onnx as s
    if voice not in _ref:
        a,sr=sf.read(HERE/'voices'/f'{voice}.wav',dtype='float32')
        if a.ndim!=1 or sr!=24000 or len(a)<sr*3: raise ValueError(f'Invalid approved reference {voice}')
        _ref[voice]=(a.tolist(),sr)
    best=None; want=norm(text)
    for k in range(tries):
        g=s.GenerationConfig(); g.reference_audio,g.reference_sample_rate=_ref[voice]; g.num_steps=8; g.speed=speed; g.extra={'seed':str(11+k*7)}
        o=tts().generate(text,g); a=np.asarray(o.samples,np.float32)
        if not len(a) or not np.isfinite(a).all(): continue
        sec=len(a)/o.sample_rate
        e=1-difflib.SequenceMatcher(None,want,norm(hear(a,o.sample_rate))).ratio()
        slow=max(0,sec/max(1,len(want))-.75)*.5
        if best is None or e+slow<best[0]: best=(e+slow,a,o.sample_rate)
        if e<=.04 and slow==0: break
    if best is None or best[0]>.25: raise RuntimeError(f'Pocket TTS transcript check failed for {voice}: {text}')
    return best[1],best[2]
