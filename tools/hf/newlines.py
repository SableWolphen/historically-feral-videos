"""One more true line of story for videos whose new opening came out under a minute. Put in after a script row, in the finished video.
python3 newlines.py NUM out.mp4      (needs the same setup as newopen.py)"""
import types
import newopen as N
from newopen import *
import render as RR, music as M
C, S_, G_ = 'room:c9b8a0:floor:columns', 'sky:day:street:euro', 'sky:day:grass:hills'
# number: (after this row, line, tag, scene)
LINES = {
 '166': (4, "Some of them even painted their faces with it. Just to be funny.", 'JUST FOR FUN', dict(bg='store', chars=['g2:laugh:hold:glowbrush', 'g3:laugh:cheer'])),
 '167': (6, "The seller even noticed that the candy looked a little off. So he asked for a discount. And he got one.", 'HE GOT A DISCOUNT', dict(bg='kitchen', chars=['bil:smug:hold:candy', 'nea:worried:shrug'])),
 '186': (8, "One grape for every single ring. And that clock doesn't wait for anybody.", 'KEEP UP!', dict(bg='clocksquare', chars=['wor2:shock:hold:grapes', 'wor:gag:cover'])),
 '187': (7, "So that's two slaps in one day. And he was the most powerful man in the city.", '2 SLAPS. 1 KING.', dict(bg='babylon', chars=['kin:shock:cover'])),
 '190': (7, "They could have taken anything. And they went with the bucket.", 'THE PRIZE', dict(bg='burst:gold', chars=['mod2:laugh:cheer'], props=[('pail', 830, 1420, 1.0, None, True)])),
 '193': (3, "It covered a spot about as big as a football field. People said it was snowing meat.", 'SNOWING MEAT', dict(bg=G_, chars=['mr:shock:cheer', 'mrs:gag:cover'], props=[('meatfall', 540, 900, 1.0, 15, True)])),
 '202': (4, "That's more than a month, stuck with pirates. Most people would be terrified.", 'NOT HIM', dict(bg='sky:day:sand:hills', chars=['jc:smug:shrug', 'p1:shock:down'])),
 '206': (6, "And of course, the dead man doesn't have much to say for himself.", 'NO COMMENT', dict(bg=C, chars=['dea:worried:chin'], props=[('deadpope', 810, 1200, .9)])),
 '224': (5, "He tells everybody, if you're wondering what happened, so am I.", 'SO AM I', dict(bg='room:a8bcc8:floor:window', chars=['spo:worried:chin'])),
 '226': (4, "There's just one small problem. He never went to medical school.", 'UH OH', dict(bg='sky:day:sea', chars=['fer:smug:shrug'])),
 '233': (5, "So they show a photography expert. And he says the pictures are not fake.", 'THE EXPERT', dict(bg='room:a8987a:floor:window,shelf', chars=['eo:determined:hold:paper'])),
 '235': (8, "So Nellie has been in a race this whole time. And nobody told her.", 'SURPRISE!', dict(bg='sky:day:street:asia', chars=['nel:shock:cheer'])),
 '236': (6, "Another time, he took a chair out there. He balanced it on the rope, and stood on it.", 'A CHAIR?!', dict(bg='sky:day:grass:trees', chars=['c1:shock:cover', 'c2:shock:cheer'])),
 '237': (2, "They take her to an inn. And she will only sleep on the floor.", 'NO BED, THANKS', dict(bg='room:c9a27a:floor:window', chars=['car:determined:point', 'sho:shock:chin'])),
 '238': (8, "It was one of the longest cases an English court had ever heard.", 'IT DRAGGED ON', dict(bg=C, chars=['jud:tired:down', 'fam:tired:chin'])),
 '245': (5, "But the scientists didn't give the cats any names. They didn't want to get attached.", 'NO NAMES', dict(bg='room:a8bcc8:floor:window', chars=['sc:sad:hold:paper', 'fel:happy:down'])),
 '249': (8, "So they leave. And the head of a famous composer stays right there, in the bed.", 'BYE!', dict(bg='room:c9a27a:floor:window', chars=['f1:grin:wave', 'wif:smug:down'])),
 '259': (3, "And the guy who handed him that cup? Later on, he runs all of Pepsi.", 'GOOD JOB', dict(bg='burst:gold', chars=['pep:smug:hold:glass'])),
 '267': (2, "The whole island is only about half a square mile.", 'THAT IS IT', dict(bg='sky:day:sea', props=[('rock', 540, 1330, .8)])),
 '268': (7, "Even the buses were wrong. They had to buy more than a thousand new ones, with doors on the other side.", '1,000 NEW BUSES', dict(bg='sky:day:street:modern', chars=['wo:tired:shrug', 'gov:smug:point'])),
 '269': (5, "It even has an official language. Esperanto, which was invented by one guy.", 'ESPERANTO', dict(bg='sky:day:sea', chars=['ros:smug:point', 't1:happy:chin'])),
 '277': (7, "About two hundred reporters show up. It stresses her out so much that she goes to the hospital.", '200 REPORTERS', dict(bg=S_, chars=['far:shout:point', 'ann:gag:cover'])),
 '280': (9, "Today, it's known as the Erfurt latrine disaster. And yes, latrine means toilet.", 'THE REAL NAME', dict(bg='burst:gold', chars=['con:worried:shrug'])),
}
class Stop(Exception): pass
def bar():
    import songs; return BAR
BAR = None
def find_row(key, r):
    """Where script row r starts in the finished video: (her first word, the picture cut)."""
    n, vid, script, sp, pt = info(key); b = boundary(key); _, rows = RR.parse_script(script); s = V.sentences(rows[r - 1]['narr'])[0].split('...')[0]; y = audio(vid).astype(float); cs = np.concatenate([[0], np.cumsum(y ** 2)]); best = (0,)
    for spd in sorted([round(b['speed'] + .01 * i, 2) for i in range(-3, 4)], key=lambda q: abs(q - b['speed'])):
        if best[0] > .85: break
        a = V.synth(s, spd)[:int(2.2 * V.SR)]; Z = 1 << 22; c = np.fft.irfft(np.fft.rfft(y, Z) * np.conj(np.fft.rfft(a, Z)), Z)[:len(y) - len(a)]; e = np.sqrt((cs[len(a):] - cs[:-len(a)])[:len(c)] * (a ** 2).sum()) + 1e-9; q = c / e; i = int(q.argmax())
        if q[i] > best[0]: best = (float(q[i]), i / V.SR)
    t0 = max(0, best[1] - 1); raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-t', '2', '-i', vid, '-vf', 'fps=30,scale=54:96', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout; g = np.frombuffer(raw, np.uint8).reshape(-1, 96, 54).astype(float); d = np.abs(np.diff(g, axis=0)).mean((1, 2)); o = (best[1] - t0) * 30; lo, hi = max(0, int(o - 12)), int(o + 5); j = lo + int(d[lo:hi].argmax()) + 1
    cut = round((t0 + j / 30) * 30) / 30; assert best[0] > .7 and d[j - 1] > 8 and -.05 < best[1] - cut < .45, (key, r, best, cut, d[j - 1]); return best[1], cut
def segment(key, E, frames):
    """Draw the extra scene with the normal video renderer and hand back its frames and her voice."""
    n, vid, script, sp, pt = info(key); after, text, tag, row = LINES[key]; story = load_story(sp); fake = types.SimpleNamespace(CAST=story.CAST, ROWS=[row], STYLE=getattr(story, 'STYLE', ''), MOOD=getattr(story, 'MOOD', 'playful'))
    md = f'{P}seg{key}.md'; open(md, 'w').write(f'# x\n\n| Time | On screen | Narrator |\n|---|---|---|\n| 1 | Tag: **{tag}** | "{text}" |\n'); sp_ = boundary(key)['speed']; real = V.narrate; got = {}
    def nar(rows, d, serious=False, speed=None, tight=1.0): a, s, w = real(rows, P + 'tts', serious=serious, speed=sp_, tight=.55); got['a'] = a; got['end'] = w[-1][2]; return a, s, w
    class In:
        k = 0
        def write(s, b):
            if s.k >= frames: raise Stop
            s.k += 1; out.write(bytes(b))
        def close(s): pass
    class Proc: stdin = In()
    path = f'{P}seg{key}.raw'; out = open(path, 'wb'); keep = RR.load_story, RR.subprocess, M.mixdown, V.narrate
    RR.load_story = lambda p: fake; RR.subprocess = types.SimpleNamespace(Popen=lambda *a, **k: Proc(), PIPE=-1); M.mixdown = lambda *a, **k: None; V.narrate = nar
    try: RR.render(md, 'seg.py', '/tmp/w/none.mp4', workdir=P + 'seg')
    except Stop: pass
    finally: RR.load_story, RR.subprocess, M.mixdown, V.narrate = keep
    out.close(); return path, got['a'], got['end']
def voice_len(key):
    a, s, w = V.narrate([LINES[key][1]], P + 'tts', serious=getattr(load_story(info(key)[3]), 'MOOD', '') == 'serious', speed=boundary(key)['speed'], tight=.55); return w[-1][2]
def build2(key, out, stills=None):
    PL(key); n, vid, script, sp, pt = info(key); story = load_story(sp); cast = story.CAST if pt else make_cast(story.CAST); a, le, mood = line(key); b = boundary(key); b0 = max(b['cut'], math.ceil((b['voice'] + .01) * 30) / 30)
    after = LINES[key][0]; xv, xc = find_row(key, after + 1); x1 = max(xc, math.ceil((xv + .01) * 30) / 30); L = round((le + .3) * FPS) / FPS; ve = voice_len(key); need = ve + .22; k = 1
    while k * BAR / 2 + (x1 - xc) < need: k += 1                       # whole half-bars, so the beat never skips
    E = round((k * BAR / 2 + (x1 - xc)) * FPS) / FPS; frames, sv, _ = segment(key, E, round(E * FPS)); SR = V.SR; total = L + (xc - b0) + E + (b['dur'] - x1); assert total > 60.2, (key, total)
    def song(pos, dur, v, fx):
        off = np.zeros(int(pos * SR), np.float32); h = np.zeros(int(dur * SR), np.float32); q = v[:len(h)]; h[:len(q)] = q; y = K.under(np.concatenate([off, h, np.zeros(int(1.3 * SR), np.float32)]), SR, 'feralsong', None, level=.23, bass=.15)[int(len(off) * K.SR / SR):][:round(dur * K.SR)]; y = np.pad(y, ((0, max(0, round(dur * K.SR) - len(y))), (0, 0)))
        for t, kd in fx: x = sound(kd); i = int(t * K.SR); m = min(len(x), len(y) - i); y[i:i + m] += x[:m, None] * (.9 if mood in ('playful', 'funny', 'adventure') else .6)
        from scipy.signal import resample_poly
        G = math.gcd(48000, K.SR); return resample_poly(y, 48000 // G, K.SR // G, axis=0)[:round(dur * 48000)]
    z = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-f', 'f32le', '-ac', '2', '-ar', '48000', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2); at = lambda t: round(t * 48000)
    lev = lambda x: float(np.percentile(np.sqrt(np.convolve((x ** 2).mean(1), np.ones(4800) / 4800, 'same'))[::480], 80)); fit = lambda y, r: np.clip(y * lev(r) / lev(y), -.93, .93)
    A = z[at(b['voice'] - .015):at(b['voice'] - .015) + at(xc - b0)].copy(); B = z[at(xv - .015):]; y1 = fit(song(max(0, b0 - L), L, a, hits(key, n, L)), z[at(b0):at(b0 + 15)]); y2 = fit(song(xc, E, sv, [(.0, 'whoosh')]), z[at(max(0, xc - 8)):at(xc + 8)]); w = 480
    for q in (y1, A, y2): q[-w:] *= np.linspace(1, .3, w)[:, None]
    tmp = f'{P}m{key}'; sf.write(tmp + '.wav', np.concatenate([y1, A, y2, B]).astype(np.float32), 48000); br = min(2400, int(9.0e6 * 8 / total / 1000 - 135)); top = topline(n, script, tmp + 'top.png'); nseg = round(L * FPS); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fc = (f'[0:v]format=yuv420p,setsar=1,split[o1][o2];[o1]trim=end_frame={nseg},setpts=PTS-STARTPTS[a];[o2]trim=start_frame={nseg},setpts=PTS-STARTPTS[c];[1:v]fps=30,format=yuv420p,setsar=1,split[v1][v2];[v1]trim={b0 - .005:.3f}:{xc - .005:.3f},setpts=PTS-STARTPTS[b];[v2]trim=start={x1 - .005:.3f},setpts=PTS-STARTPTS[d];' + ('[c][3:v]overlay=0:0,format=yuv420p[c2];' if top else '[c]null[c2];') + '[a][b][c2][d]concat=n=4:v=1[v]')
    enc = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', vid, '-i', tmp + '.wav'] + (['-i', top] if top else []) + ['-filter_complex', fc, '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'fast', '-b:v', f'{br}k', '-maxrate', '3200k', '-bufsize', '5000k', '-c:a', 'aac', '-b:a', '128k', '-t', f'{total:.2f}', '-movflags', '+faststart', '-f', 'mp4', out + '.part']
    g = dict(scenes=scenes(key, n, L), L=L); p_ = subprocess.Popen(enc, stdin=subprocess.PIPE)
    for i in range(nseg): draw(cairo.Context(surf), g, story, cast, pt, min(i / FPS, L - .01), H_[n]); surf.flush(); p_.stdin.write(bytes(surf.get_data()))
    with open(frames, 'rb') as fh:
        while (f := fh.read(W * H * 4)): p_.stdin.write(f)
    os.remove(frames)
    p_.stdin.close(); assert p_.wait() == 0; os.replace(out + '.part', out); os.remove(tmp + '.wav'); print(key, 'line', round(le, 2), 'opening', round(L, 2), 'extra at', round(L + xc - b0, 2), 'for', round(E, 2), 'total', round(total, 1), 'MB', round(os.path.getsize(out) / 1e6, 1), flush=True)
import songs as SG, inspect
_m = re.search(r'(?:Song|S)\w*\((\d+(?:\.\d+)?),', inspect.getsource(SG.feralsong)); BAR = 60 / float(_m[1]) * 4 if _m else 2.
if __name__ == '__main__': print('bar', BAR); build2(sys.argv[1], sys.argv[2])
