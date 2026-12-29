"""Amplitude-based mouth timing, not phoneme or viseme alignment."""
import math
import numpy as np

def speaker_envelopes(audio, spans, speakers, fps, sample_rate):
    """Make independent, smoothed speaker tracks with hard boundaries at speaker changes."""
    n=int(len(audio)*fps/sample_rate)
    tracks={k:np.zeros(n+3,dtype=np.float32) for k in ('her','him')}
    for (start,end), who in zip(spans,speakers):
        if who not in tracks: continue
        a=max(0,int(math.floor(start*fps))); b=min(n,int(math.ceil(end*fps)))
        prev=0.0
        for f in range(a,b):
            lo=max(int(start*sample_rate),int(f*sample_rate/fps))
            hi=min(int(end*sample_rate),int((f+1)*sample_rate/fps),len(audio))
            x=audio[lo:hi]
            rms=float(np.sqrt(np.mean(np.square(x)))) if len(x) else 0.0
            target=0 if rms<.018 or not math.isfinite(rms) else min(1,rms/.15)
            # Quick opening and gently damped closure, isolated to the current turn.
            # Time constants keep mouth movement consistent at 24 or 30 fps.
            k=1-math.exp(-1/(fps*(.035 if target>prev else .075)))
            prev+=k*(target-prev)
            # Close the mouth during the last 80 ms of a turn, avoiding a hard jump.
            remaining=max(0.,end-(f+1)/fps)
            release=min(1.,remaining/.08)
            tracks[who][f]=max(0,min(1,prev*release))
    return tracks
