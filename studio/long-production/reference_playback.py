"""Play the two exact approved reference WAVs. Never generate narration or post media."""
import argparse
import hashlib
import math
import multiprocessing as mp
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.io import wavfile

SHA = {
    "her": "7e116d045593af6f0cb9010b6aec642ae9a78228fed168f44be27ecb4d3081e3",
    "him": "b3f1a5087aaa8090567e34cdf8cf70bedb9c543c704f1c81359aeb34b0b068f6",
}
SR, FPS, W, H = 24000, 24, 1280, 720
STATE = {}

def prepare(root):
    clips = {}
    for role, digest in SHA.items():
        path = root / "tools" / "hf" / "voices" / f"{role}.wav"
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise RuntimeError(f"{role}: source WAV changed")
        sr, samples = wavfile.read(path)
        if sr != SR or samples.dtype != np.int16 or samples.ndim != 1:
            raise RuntimeError(f"{role}: unexpected reference encoding")
        clips[role] = samples
    gap = np.zeros(round(.4 * SR), dtype=np.int16)
    audio = np.concatenate([clips["her"], gap, clips["him"], gap])
    start = len(clips["her"]) + len(gap)
    if not np.array_equal(audio[:len(clips["her"])], clips["her"]) or not np.array_equal(audio[start:start+len(clips["him"])], clips["him"]):
        raise RuntimeError("Reference samples changed in assembly")
    spans = [(0, len(clips["her"])/SR), (start/SR, (start+len(clips["him"]))/SR)]
    return audio, spans

def render_frame(i):
    from PIL import ImageDraw
    from expressive_duo import frame
    t = i / FPS
    spans, env, font, sub = (STATE[k] for k in ("spans", "env", "font", "sub"))
    idx = next((j for j, (a, b) in enumerate(spans) if a <= t < b), None)
    active = ("her", "him")[idx] if idx is not None else None
    a, b = spans[idx] if idx is not None else (t, t+1)
    amps = {k: float(v[min(i, len(v)-1)]) for k, v in env.items()}
    im = frame(t, amps, active, "neutral", t-a, (t-a)/(b-a), (W,H))
    d = ImageDraw.Draw(im)
    d.text((W//2,24), "HISTORICALLY FERAL", font=font, anchor="mt", fill="#f4edf9")
    d.text((W//2,60), "Approved voice reference playback • No new narration", font=sub, anchor="mt", fill="#d1c5e8")
    d.rounded_rectangle((435,650,845,698), 13, fill="#20142f", outline="#876dba", width=2)
    label = {"her":"FEMALE WOLF — ORIGINAL WAV", "him":"MALE HUSKY — ORIGINAL WAV", None:"REFERENCE PLAYBACK"}[active]
    d.text((640,674), label, font=sub, anchor="mm", fill="#ffffff")
    return im.tobytes()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    p.add_argument("--output-dir", type=Path)
    p.add_argument("--verify-only", action="store_true")
    args = p.parse_args()
    root = args.root.resolve()
    audio, spans = prepare(root)
    print(f"Both SHA-256s match. Reference samples verified. {len(audio)/SR:.2f} seconds.")
    if args.verify_only:
        return
    if args.output_dir is None:
        p.error("Supply --output-dir outside the repository, or use --verify-only")
    out = args.output_dir.resolve()
    if out.is_relative_to(root):
        p.error("Private output must be outside the repository")
    out.mkdir(parents=True, exist_ok=True)
    master, target = out/"reference-master.wav", out/"Historically-Feral-Locked-Cast-Playback.mp4"
    if master.exists() or target.exists():
        p.error("Use a fresh output directory")
    wavfile.write(master, SR, audio)
    from PIL import ImageFont
    sys.path.insert(0, str(root/"tools"/"hf"))
    from speech_motion import speaker_envelopes
    STATE.update(spans=spans, env=speaker_envelopes(audio.astype(np.float32)/32768, spans, ["her","him"], FPS, SR),
        font=ImageFont.truetype("DejaVuSans-Bold.ttf",29), sub=ImageFont.truetype("DejaVuSans.ttf",19))
    n = math.ceil(len(audio)/SR*FPS)
    # The renderer is the existing fixed-camera stage. Linux fork workers inherit validated state.
    with mp.get_context("fork").Pool(5) as pool, subprocess.Popen([
        "ffmpeg","-v","error","-n","-f","rawvideo","-pixel_format","rgb24","-video_size",f"{W}x{H}",
        "-framerate",str(FPS),"-i","-","-i",str(master),"-c:v","libx264","-threads","3",
        "-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",
        "-movflags","+faststart","-shortest",str(target)
    ], stdin=subprocess.PIPE) as proc:
        for i, data in enumerate(pool.imap(render_frame, range(n), chunksize=4)):
            proc.stdin.write(data)
            if i % 120 == 0:
                print(f"{i}/{n} frames", flush=True)
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("Playback encoding failed")
    subprocess.run(["ffmpeg","-v","error","-i",str(target),"-f","null","-"], check=True)
    print(target)

if __name__ == "__main__":
    main()
