"""Render every long video whose name is in ok.txt. Two of these can run side by side.   HF_WIDE=1 python3 taleq.py"""
import os, time, subprocess, sys
O = '/tmp/claude-0/s/372052600955/scratchpad/tale/'; t0 = time.time(); bad = set()
while time.time() - t0 < 5000:
    for n in (open(O + 'ok.txt').read().split() if os.path.exists(O + 'ok.txt') else []):
        if n in bad or os.path.exists(O + n + '.mp4'): continue
        try: os.close(os.open(O + n + '.lock', os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        r = subprocess.run(['python3', 'tale.py', n, O + n + '.mp4'], capture_output=True, text=True); print(time.strftime('%H:%M'), n, r.returncode, (r.stdout + r.stderr)[-600:], flush=True); os.remove(O + n + '.lock')
        if r.returncode: bad.add(n)
        break
    else: break   # nothing left to do
