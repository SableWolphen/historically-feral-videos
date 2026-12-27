"""Check finished long videos, copy them into comic/long, list them in the README, and push. Never posts anything."""
import os, re, glob, json, shutil, subprocess as sp
S = '/tmp/claude-0/s/372052600955/scratchpad/tale/'; H = '/home/claude/hf/'; R = H + 'comic/long/'; new = []
def retitle(n):   # the title always comes from the script
    f = R + n + '.txt'; t = re.search(r'(?m)^TITLE: (.*)', open(H + f'tools/long/scripts/{n}.txt', encoding='utf8').read())[1]
    if os.path.exists(f): L = open(f, encoding='utf8').read().split('\n'); L[0] = t; open(f, 'w', encoding='utf8').write('\n'.join(L))
sh = lambda c: sp.run(c, shell=True, capture_output=True, text=True, cwd=H)
for f in sorted([x for x in glob.glob(S + '[0-9]*.mp4') if '.sq.' not in x and not os.path.islink(x)]):
    n = os.path.basename(f)[:-4]
    if os.path.exists(R + n + '.mp4') and os.path.getmtime(R + n + '.mp4') >= os.path.getmtime(f): continue
    q = json.loads(sh(f'ffprobe -v error -show_entries format=duration,size:stream=codec_type,width,height,duration -of json {f}').stdout); v = [s for s in q['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in q['streams'] if s['codec_type'] == 'audio'][0]; d = float(q['format']['duration']); mb = int(q['format']['size']) / 1e6
    lo = sh(f'ffmpeg -v info -i {f} -af loudnorm=print_format=summary -vn -f null - 2>&1 | grep "Input Integrated"').stdout.split(); lu = float(lo[2]); bl = sh(f'ffmpeg -v info -i {f} -vf fps=1,blackdetect=d=1.5:pix_th=0.04 -an -f null - 2>&1 | grep -c black_start').stdout.strip()
    if mb >= 97:   # a little too big for GitHub: squeeze the picture part, keep the sound
        k = int(94e6 * 8 / d / 1000 - 118); t = f[:-4] + '.sq.mp4'; sh(f'ffmpeg -v error -y -i {f} -c:v libx264 -preset fast -crf 25 -maxrate {k}k -bufsize 4M -tune animation -pix_fmt yuv420p -g 240 -c:a copy -movflags +faststart {t}.part.mp4 && mv {t}.part.mp4 {f}'); mb = os.path.getsize(f) / 1e6
    ok = d >= 895 and mb < 97 and v['width'] == 1920 and abs(float(v['duration']) - float(a['duration'])) < 1 and -16 < lu < -12 and bl == '0'
    print(n, f'{int(d // 60)}:{int(d % 60):02d} {mb:.0f} MB {lu} LUFS black {bl}', 'OK' if ok else 'PROBLEM', flush=True)
    if ok: [shutil.copy(S + n + e, R) for e in ('.mp4', '.srt', '.txt')]; retitle(n); open(R + n + '.new', 'w').write('finished in the new story style\n'); new.append(n); os.remove(f); os.symlink(R + n + '.mp4', f)   # one copy on disk is enough
TR = {v['n']: v for v in json.load(open(H + 'posting/tracker.json'))['long']}
def stat(n): y = TR[n[:2]]['youtube']; w = y.split(' ', 1)[1]; return f'✅ Posted {w}' if y.startswith('live') else f'📅 Uploaded, scheduled {w}. Do not upload again' if y.startswith('set') else f'⏳ Finished, not uploaded yet (planned {w})' if os.path.exists(R + n + '.new') else 'Old style, being remade'
rows = []
for f in glob.glob(H + 'tools/long/scripts/*.txt'): retitle(os.path.basename(f)[:-4])
for f in sorted(glob.glob(R + '[0-9]*.mp4')):
    n = os.path.basename(f)[:-4]; d = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}').stdout); t = open(R + n + '.txt', encoding='utf8').readline().strip(); rows.append(f'| {int(n[:2])} | <img src="{n}.jpg" width="240"> | **{t}** | `{n}.mp4` | {int(d // 60)}:{int(d % 60):02d} | {stat(n)} |')
t = open(R + 'README.md', encoding='utf8').read(); t = t[:t.index('|---')] + '|---|---|---|---|---|---|\n' + '\n'.join(rows) + '\n'; open(R + 'README.md', 'w', encoding='utf8').write(t)
sh('python3 tools/hf/tracker.py')
for n in new:   # one push per video keeps each push small
    print(sh(f'git add comic/long/{n}.* comic/long/README.md README.md posting && git commit -qm "Long video: {n} (not posted)" && git pull -q --rebase --autostash && git push -q origin HEAD:main 2>&1 | grep -v -i "warning" ; git status -sb | head -1').stdout.strip(), n, flush=True)
