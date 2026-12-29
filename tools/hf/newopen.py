"""Swap only the first seconds of a finished video: new line, big claim on screen, the strongest picture first.
The rest of the finished video (picture and sound) is kept. python3 newopen.py NUM|tNUM out [--test]"""
import sys, os, re, glob, json, math, subprocess, importlib, numpy as np, cairo, soundfile as sf
from paths import WORK, directory, root_string
P = directory('HF_TMP', WORK / 'opening'); os.makedirs(P + 'tts', exist_ok=True)
import opens as O; O.P_ = P
from opens import *
R_ = root_string(); H_ = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'newopen.txt'), encoding='utf-8'):
    n, v, h, c = l.rstrip('\n').split('|'); H_[n] = h
for m in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/gags*.py')): importlib.import_module(os.path.basename(m)[:-3])
PL = lambda k: int(k.lstrip('t')) >= 277 and [importlib.import_module(m) for m in ('props_long', 'creepy')]
OFF = {}; DOWN = {}; OV = {}                                                      # hand-made scenes and scene picks, see newopen_scenes.py
try:
    import newopen_scenes; OV = newopen_scenes.OV; OFF = newopen_scenes.OFF; DOWN = newopen_scenes.DOWN
except ImportError: pass
SMALL = 'A AN THE OF IN TO IS HIS HER THIS AND WITH OVER AT ON FOR BY FROM THEIR'.split()
def lines(t, n=None):
    w = t.rstrip('.').upper().split(); best = None
    for k in ((n,) if n else (1, 2, 3)):
        for cuts in __import__('itertools').combinations(range(1, len(w)), k - 1):
            ls = [' '.join(w[a:b]) for a, b in zip((0,) + cuts, cuts + (len(w),))]; m = max(map(len, ls)); size = min(172, 960 / (m * .43)); sc = size - (0 if k < 3 else 6) - 22 * any(len(l) <= 5 for l in ls) - 14 * sum(bool(re.search(r'[.,] ', l)) for l in ls) - 7 * sum(l.split()[-1] in SMALL for l in ls[:-1])
            if best is None or sc > best[0] + 4: best = (sc, ls)
    return best[1]
def claim(ctx, t, text):
    ls = lines(text); cx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)); z = 172
    while max(S.text_width(cx, l, z, 'Bangers') for l in ls) > 930: z -= 3
    k = 1 + .10 * math.exp(-t * 9) * math.cos(t * 30); h = z * 1.06; y0 = 160 + z * .75; ctx.save(); ctx.translate(W / 2, y0 + h); ctx.scale(k, k); ctx.translate(-W / 2, -y0 - h)
    for i, l in enumerate(ls): S.text(ctx, l, W / 2, y0 + i * h, z, '#ffcd3a' if i == len(ls) - 1 else '#ffffff', 'Bangers', stroke=max(16, z * .16), shadow=True)
    ctx.restore()
def info(key):
    tight = key.startswith('t'); n = key.lstrip('t'); use = [f for f in json.load(open(os.environ.get('HF_OPEN_INVENTORY', str(WORK / 'use.json')))) if re.search(rf'/{n}-', f) and ('/tight/' in f) == tight][0]
    script = glob.glob(f'{R_}comic/scripts/{"tight/" if tight else ""}{n}-*.md')[0]; p = f'{R_}tools/stories/{n}p.py'; pt = os.path.exists(p); sp = p if pt else f'{R_}tools/stories/{n}{"t" if tight else ""}.py'
    return n, os.path.join(R_, use), script, sp, pt
def scenes(key, n, L):
    ov = OV.get(key) or OV.get(n)
    if callable(ov): ov = ov(L)
    if ov and not isinstance(ov, str): src = list(ov); pick = range(len(src))
    else: src = list((GAGS.get(key) or GAGS[n])['scenes']); pick = [int(c) for c in ov] if ov else range(min(2, len(src)))
    out = []; k = len(pick)
    for i, j in enumerate(pick): s = copy(src[j]); s.t0 = L * i / k if i else -OFF.get(n, .4); s.cam, s.at = (1.09, 1.15), (.5, DOWN.get(n, 0)); s.txt = (); s.fx = [f for f in s.fx if i or f != 'flash']; out.append(s)
    return out
from copy import copy
def line(key):
    n = key.lstrip('t'); _, _, _, sp, pt = info(key); mood = getattr(load_story(sp), 'MOOD', 'playful'); a, _, w = V.narrate([H_[n]], P + 'tts', serious=mood == 'serious', speed=1.0, tight=.55); return a, w[-1][2], mood
def audio(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', str(V.SR), '-'], capture_output=True).stdout, np.float32)
def boundary(key):
    """Where row two starts in the finished video: match her voice, then snap to the picture cut just before it."""
    f = P + f'b_{key}.json'
    if os.path.exists(f): return json.load(open(f))
    n, vid, script, sp, pt = info(key); _, rows = RR.parse_script(script); s = V.sentences(rows[1]['narr'])[0].split('...')[0]; y = audio(vid)[:14 * V.SR].astype(float); cs = np.concatenate([[0], np.cumsum(y ** 2)]); best = (0,)
    for spd in sorted([round(.90 + .01 * i, 2) for i in range(20)], key=lambda q: (q != .96, abs(q - 1.0))):
        if best[0] > .85: break
        a = V.synth(s, spd); a = a[:int(2.2 * V.SR)]; N = 1 << 20; c = np.fft.irfft(np.fft.rfft(y, N) * np.conj(np.fft.rfft(a, N)), N)[:len(y) - len(a)]; e = np.sqrt((cs[len(a):] - cs[:-len(a)])[:len(c)] * (a ** 2).sum()) + 1e-9; q = c / e; i = int(q.argmax())
        if q[i] > best[0]: best = (float(q[i]), i / V.SR, spd)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-t', '12', '-i', vid, '-vf', 'fps=30,scale=54:96', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout; g = np.frombuffer(raw, np.uint8).reshape(-1, 96, 54).astype(float); d = np.abs(np.diff(g, axis=0)).mean((1, 2)); o = best[1] * 30; lo, hi = max(0, int(o - 12)), int(o + 5); j = lo + int(d[lo:hi].argmax()) + 1
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vid], capture_output=True, text=True).stdout); r = dict(match=round(best[0], 3), voice=round(best[1], 3), speed=best[2], cut=j / 30, jump=round(float(d[j - 1]), 1), dur=dur); json.dump(r, open(f, 'w')); return r
def draw(ctx, g, story, cast, pt, t, text):
    O.frame(ctx, g, story, cast, pt, t, [])
    if getattr(story, 'CREEPY', False): import creepy; creepy.grade(ctx, t, W, H); ctx.identity_matrix()
    claim(ctx, t, text)
def hits(key, n, L):
    """The old opening's sound effects, moved to where each scene sits now."""
    g = GAGS.get(key) or GAGS.get(n); ov = OV.get(key) or OV.get(n)
    if g is None or callable(ov): return [(.03, 'boom')] + ([(L / 2, 'whoosh')] if n != '288' else [])
    sc = g['scenes']; pick = [int(c) for c in ov] if ov else list(range(min(2, len(sc)))); out = []
    for i, j in enumerate(pick):
        a = L * i / len(pick); lo = sc[j].t0; hi = sc[j + 1].t0 if j + 1 < len(sc) else 99; q = sorted((t - lo, k) for t, k in g['snd'] if lo - .01 <= t < hi); q = q or [(0, 'whoosh')]; z = q[0][0]
        out += [(a + max(0, t - z) + .02, k) for t, k in q if t - z < L / len(pick) - .15]
    return out
def build(key, out):
    PL(key); n, vid, script, sp, pt = info(key); story = load_story(sp); cast = story.CAST if pt else make_cast(story.CAST); a, le, mood = line(key); b = boundary(key); assert b['match'] > .6 and b['jump'] > 8 and -.15 < b['voice'] - b['cut'] < .45, (key, b); b0 = max(b['cut'], math.ceil((b['voice'] + .01) * 30) / 30); body = b['dur'] - b0   # start exactly on her first word, so no old caption is left on screen
    L = le + .3 if b['dur'] < 60 else max(le + .3, 60.6 - body); L = round(min(L, b0) * FPS) / FPS; g = dict(scenes=scenes(key, n, L), L=L); SR = V.SR
    head = np.zeros(int(L * SR), np.float32); q = a[:len(head)]; head[:len(q)] = q; off = np.zeros(int((b0 - L) * SR), np.float32); y = K.under(np.concatenate([off, head, np.zeros(int(1.3 * SR), np.float32)]), SR, 'feralsong', None, level=.23, bass=.15)
    y = y[int(len(off) * K.SR / SR):][:round(L * K.SR)]; y = np.pad(y, ((0, max(0, round(L * K.SR) - len(y))), (0, 0)))
    for t, kd in hits(key, n, L): x = sound(kd); i = int(t * K.SR); m = min(len(x), len(y) - i); y[i:i + m] += x[:m, None] * (.9 if mood in ('playful', 'funny', 'adventure') else .6)
    from scipy.signal import resample_poly
    G = math.gcd(48000, K.SR); y = resample_poly(y, 48000 // G, K.SR // G, axis=0)[:round(L * 48000)]
    z = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-f', 'f32le', '-ac', '2', '-ar', '48000', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)[round((b['voice'] - .015) * 48000):]
    lev = lambda x: float(np.percentile(np.sqrt(np.convolve((x ** 2).mean(1), np.ones(4800) / 4800, 'same'))[::480], 80)); y = y * lev(z[:48000 * 15]) / lev(y); y = np.clip(y, -.93, .93)
    w = 480; y[-w:] *= np.linspace(1, .3, w)[:, None]; full = np.concatenate([y, z]).astype(np.float32); tmp = f'{P}n{key}'; sf.write(tmp + '.wav', full, 48000); total = L + body; br = min(2400, int(9.0e6 * 8 / total / 1000 - 135))
    enc = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', f'{b0 + .002:.3f}', '-i', vid, '-i', tmp + '.wav', '-filter_complex', '[0:v]format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', os.environ.get('HF_PRESET', 'fast'), '-b:v', f'{br}k', '-maxrate', '3200k', '-bufsize', '5000k', '-c:a', 'aac', '-b:a', '128k', '-t', f'{total:.2f}', '-movflags', '+faststart', '-f', 'mp4', out + '.part']
    p = subprocess.Popen(enc, stdin=subprocess.PIPE); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ex = round((b0 - b['voice'] + .015) * FPS); ex = ex if ex > 2 else 0   # her voice starts before the picture cut: hold the opening until the cut
    for i in range(round(L * FPS) + ex): draw(cairo.Context(surf), g, story, cast, pt, min(i / FPS, L - .01), H_[n]); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.replace(out + '.part', out); os.remove(tmp + '.wav'); print(key, 'line', round(le, 2), 'opening', round(L, 2), 'was', round(b0, 2), 'total', round(total, 1), 'MB', round(os.path.getsize(out) / 1e6, 1), flush=True)
def sheet(key, k=3):
    PL(key)
    n, vid, script, sp, pt = info(key); story = load_story(sp); cast = story.CAST if pt else make_cast(story.CAST); a, le, mood = line(key); L = le + .3; g = dict(scenes=scenes(key, n, L), L=L); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); o = Image.new('RGB', (180 * k + 6, 320 + 22), '#fff')
    for i, t in enumerate([0.] + [L * (j + .62) / (k - 1) for j in range(k - 1)]):
        draw(cairo.Context(surf), g, story, cast, pt, min(t, L - .05), H_[n]); surf.flush(); o.paste(Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((178, 316)), (i * 180, 22))
    from PIL import ImageDraw; ImageDraw.Draw(o).text((4, 4), f'{key}  {le:.1f}s  scenes {len(g["scenes"])}', fill='#000'); return o
if __name__ == '__main__': build(sys.argv[1], sys.argv[2])
