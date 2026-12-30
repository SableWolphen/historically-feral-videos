"""Private fixed-camera host audition. Accepts any ordered speech-only mono 24kHz WAVs."""
import argparse
import bisect
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from scipy.io import wavfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools/hf'))
from expressive_duo import frame, ACTING
from speech_motion import speaker_envelopes

SR=24000
FPS=30

def read_turns(rows,base=Path('.')):
    if not rows or rows[0].get('speaker')!='her':
        raise ValueError('Female host must lead the dialogue')
    audio=[]; spans=[]; roles=[]; emotions=[]; cursor=0
    for row in rows:
        role=row.get('speaker'); emotion=row.get('expression','neutral')
        if role not in ('her','him') or emotion not in ACTING:
            raise ValueError('Invalid speaker or expression')
        p=base/row['wav']
        sr,x=wavfile.read(p)
        if sr!=SR or x.ndim!=1 or len(x)==0:
            raise ValueError(f'{p}: use speech-only mono 24kHz WAV')
        if np.issubdtype(x.dtype,np.signedinteger):
            x=x.astype(np.float32)/float(2**(x.dtype.itemsize*8-1))
        else:
            x=x.astype(np.float32)
        if not np.isfinite(x).all() or np.max(np.abs(x))<.001:
            raise ValueError(f'{p}: empty or invalid audio')
        start=cursor/SR
        audio.append(np.clip(x,-1,1)); cursor+=len(x)
        spans.append((start,cursor/SR));roles.append(role);emotions.append(emotion)
        gap=float(row.get('gap',.22))
        if not 0<=gap<=2:
            raise ValueError('Gap must be 0–2 seconds')
        audio.append(np.zeros(round(gap*SR),dtype=np.float32));cursor+=round(gap*SR)
    return np.concatenate(audio),spans,roles,emotions

def preview(rows,out,base=Path('.'),size=(1920,1080)):
    out=Path(out)
    if out.exists(): raise FileExistsError(out)
    if not out.parent.is_dir(): raise FileNotFoundError(out.parent)
    a,spans,roles,emotions=read_turns(rows,base)
    env=speaker_envelopes(a,spans,roles,FPS,SR)
    starts=[x[0] for x in spans]
    n=math.ceil(len(a)/SR*FPS);w,h=size
    with tempfile.TemporaryDirectory() as d:
        wav=Path(d)/'dialogue.wav'
        wavfile.write(wav,SR,np.int16(np.clip(a,-1,1)*32767))
        # Render into temp file so incomplete outputs are never delivered.
        tmp=Path(d)/'preview.mp4'
        cmd=['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-i',str(wav),'-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',str(tmp)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            try:
                for i in range(n):
                    t=i/FPS
                    j=max(0,bisect.bisect_right(starts,t)-1)
                    s,e=spans[j];end=starts[j+1] if j+1<len(starts) else len(a)/SR
                    active=roles[j]  # hold the expression through the pause; envelopes close the mouth
                    local=max(0,t-s);progress=min(1,local/max(.06,end-s))
                    amps={role:float(v[min(i,len(v)-1)]) for role,v in env.items()}
                    proc.stdin.write(frame(t,amps,active,emotions[j],local,progress,size).tobytes())
                proc.stdin.close()
                if proc.wait(): raise RuntimeError('FFmpeg private preview failed')
            except BaseException:
                if proc.poll() is None: proc.kill()
                raise
        import shutil
        shutil.copyfile(tmp,out)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('timeline',type=Path,help='JSON list: speaker, wav, expression, optional gap')
    p.add_argument('out',type=Path)
    p.add_argument('--size',choices=('720p','1080p'),default='1080p')
    args=p.parse_args()
    preview(json.loads(args.timeline.read_text()),args.out,args.timeline.parent,(1280,720) if args.size=='720p' else (1920,1080))
