"""Work queue for the long videos. python3 runq.py sheets | videos     Sheets are made for every script; videos only for names listed in $OUT/ok.txt"""
import os, sys, time, glob, subprocess
OUT = '/tmp/claude-0/s/372052600955/scratchpad/show/'; SC = '/home/claude/hf/tools/long/scripts/'; what = sys.argv[1]; env = {**os.environ, 'HF_WIDE': '1'}; t0 = time.time(); bad = {}
while time.time() - t0 < 6900:
    todo = None
    for f in sorted(glob.glob(SC + '*.txt')):
        n = os.path.basename(f)[:-4]; m = os.path.getmtime(f)
        if bad.get(n) == m: continue
        if what == 'sheets':
            s = OUT + n + '_sheet.jpg'
            if (not os.path.exists(s) or os.path.getmtime(s) < m) and not os.path.exists(OUT + n + '.mp4') and time.time() - m > 20: todo = n; break
        elif os.path.exists(OUT + 'ok.txt') and n in open(OUT + 'ok.txt').read().split() and not os.path.exists(OUT + n + '.mp4') and not os.path.exists(OUT + n + '.part'): todo = n; break
    if not todo: time.sleep(10); continue
    r = subprocess.run(['python3', 'show.py', todo] + (['--sheet'] if what == 'sheets' else []), env=env, capture_output=True, text=True); print(time.strftime('%H:%M'), todo, r.returncode, (r.stdout + r.stderr)[-500:], flush=True)
    if r.returncode: bad[todo] = os.path.getmtime(SC + todo + '.txt'); [os.remove(OUT + todo + '.part') for _ in [0] if os.path.exists(OUT + todo + '.part')]
