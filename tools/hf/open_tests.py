"""Three ways to open the same video, to find out why people leave in the first second.
Every one: something already happening in frame 0, big words in frame 0, voice and a hit at 0.0.
usage: python3 open_tests.py A|B|C out.mp4 [--test]"""
from opens import *; import opens as O, gags9, props_long
from gags9 import a, p, B_, Y, R, W_, K_
NUM = '209'
def blast(c, t, q):                                   # a fireball that is already big in the first frame
    s = .85 + .75 * (1 - math.exp(-q * 5))
    for r, n, col in ((560, 15, (.95, .33, .12)), (430, 13, (1., .62, .12)), (290, 11, (1., .92, .5))):
        c.save(); c.scale(s, s); c.rotate(q * .25 + r); [c.line_to(math.cos(i * math.pi / n) * (r if i % 2 else r * .66), math.sin(i * math.pi / n) * (r if i % 2 else r * .66)) for i in range(2 * n)]; c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.09, .07, .13); c.set_line_width(13); c.stroke(); c.restore()
def slab(c, r, wob=0.):                              # one big cartoon piece of blubber
    c.save(); c.rotate(wob); pts = [(math.cos(i * math.pi / 5) * r * (1 + .16 * math.sin(i * 2.3)), math.sin(i * math.pi / 5) * r * .72 * (1 + .14 * math.cos(i * 1.7))) for i in range(10)]; n = len(pts)
    m = lambda u, v: ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); c.move_to(*m(pts[-1], pts[0]))
    for i in range(n): x, y = pts[i]; e = m(pts[i], pts[(i + 1) % n]); s0 = c.get_current_point(); c.curve_to(s0[0] + (x - s0[0]) * .67, s0[1] + (y - s0[1]) * .67, e[0] + (x - e[0]) * .67, e[1] + (y - e[1]) * .67, *e)
    c.close_path(); pa = c.copy_path(); c.save(); c.clip(); c.set_source_rgb(.95, .66, .68); c.paint(); c.set_line_width(r * .05); c.set_source_rgb(.86, .5, .55)
    for k in (-.05, .22, .46): c.move_to(-r * 1.2, r * k); [c.curve_to(r * (-1.2 + .6 * q + .2), r * (k + .1), r * (-1.2 + .6 * q + .4), r * (k - .1), r * (-1.2 + .6 * q + .6), r * k) for q in range(4)]; c.stroke()
    c.move_to(-r * 1.4, -r * 1.2); c.line_to(-r * 1.4, -r * .2); [c.curve_to(r * (-1.4 + .56 * q + .18), -r * .02, r * (-1.4 + .56 * q + .38), -r * .42, r * (-1.4 + .56 * q + .56), -r * .22) for q in range(5)]; c.line_to(r * 1.4, -r * 1.2); c.close_path(); c.set_source_rgb(.42, .48, .58); c.fill_preserve(); c.set_source_rgb(.09, .07, .13); c.set_line_width(max(6, r * .025)); c.stroke(); c.restore()
    c.append_path(pa); c.set_source_rgb(.09, .07, .13); c.set_line_width(max(9, r * .035)); c.stroke(); c.restore()
def at_you(c, t, q): u = min(1, q / .55); slab(c, 90 + 760 * u ** 2.6, q * 5 * (1 - u))      # flies straight at the camera
def falling(x0, y0, x1, y1, r0, r1, d):
    def f(c, t, q): u = min(1, q / d); c.translate(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u ** 1.7); slab(c, r0 + (r1 - r0) * u, .6 * math.sin(q * 5))
    return f
def fuse(c, t, q):
    r = random.Random(int(t * 24)); c.set_line_width(12); c.set_source_rgb(.2, .14, .12); c.move_to(0, 0); c.curve_to(120, 60, 200, -40, 330, 20); c.stroke(); u = max(0, 1 - q / 5); x = 330 * u
    for i in range(12): z = r.uniform(0, 6.28); l = r.uniform(30, 95); c.move_to(x, 0); c.line_to(x + math.cos(z) * l, math.sin(z) * l); c.set_source_rgb(1, r.uniform(.6, .95), .2); c.set_line_width(9); c.stroke()
fn = lambda f, x, y, s=1., z=2, *k: Pr('fn', (0, dict(x=x, y=y, s=s, opt=f)), *k, z=z)
def scenes(v, w):                                    # w = (word, start, end) after the silence is cut off
    at = lambda s, n=0: [x[1] for x in w if x[0].lower().strip('.,!?') == s][n]
    if v == 'A':
        c1 = at('and')
        return [Sc(0, B_, fn(blast, .5, 860, z=1), p('chunks', .5, 900, 1.2, K_(v=-1500, n=34), z=2), a('geo', .5, 1420, 1.0, 1, 'shock', 'cheer', None, (0, D_(x=.30, y=1400, rot=-.12)), (.02, D_(x=.20, y=1420, rot=-.38, d=.9)), z=3), txt=[('THEY BLEW IT UP!', -.3, .5, 330, 230, W_)], cam=(1.12, 1.0), shake=[0, .35]),
                Sc(c1, 'burst:red', fn(at_you, .5, 900), txt=[('IT CAME BACK!', -.3, .5, 330, 230, Y)], shake=[.5]),
                Sc(c1 + .95, B_, a('rep', .30, 1250, 1.0, 1, 'shock', 'cover', hop=3, amp=40), a('gal', .76, 1300, .95, -1, 'shock', 'cheer', hop=3.4, amp=50), p('chunks', .5, 800, 1.1, K_(v=1300, n=30), z=3), txt=[('RUN!', -.3, .5, 330, 300, R)], shake=[0, .5])], [(0, 'boom'), (0, 'crash'), (c1, 'whoosh'), (c1 + .5, 'splat'), (c1 + .95, 'splat'), (c1 + 1.4, 'splat')]
    if v == 'B':
        c1 = at('whale'); f = falling
        return [Sc(0, B_, a('gal', .40, 1700, 1.5, 1, 'shock', 'cheer', z=1), a('rep', .92, 1640, 1.15, -1, 'shock', 'cover', z=0), fn(f(640, 560, 470, 1010, 170, 560, c1 + .02), 0, 0, 1., 3), txt=[('LOOK UP!', -.3, .5, 330, 300, Y)], cam=(1.0, 1.10), at=(.5, .55), shake=[0, .4, .8]),
                Sc(c1, B_, a('gal', .40, 1480, 1.5, 1, 'shock', 'cheer', z=1), a('rep', .92, 1640, 1.15, -1, 'gag', 'cover', z=0), fn(lambda c, t, q: (c.scale(1 + .18 * math.exp(-q * 9) * math.cos(q * 40), 1 - .18 * math.exp(-q * 9) * math.cos(q * 40)), slab(c, 560, .06)), .42, 1290, 1., 3), p('chunks', .5, 800, 1.0, K_(v=1300, n=16), z=4), txt=[('SPLAT!', -.3, .5, 330, 320, R)], shake=[0])], [(0, 'slap'), (.05, 'down'), (c1, 'splat'), (c1, 'boom')]
    n = ['five', 'four', 'three', 'two', 'one']; ts = [at(k) for k in n]; e = w[-1][2]
    tx = [('IT BLOWS UP IN', -.3, .5, 300, 190, W_)] + [(str(5 - i), (ts[i] if i else -.3), .5, 760, 470, Y if i < 3 else R, None, (ts[i + 1] if i < 4 else 99)) for i in range(5)]
    return [Sc(0, B_, p('whale', .46, 1130, .95, K_(tnt=1), z=1), fn(fuse, .20, 1330, 1.0, 3), a('geo', .80, 1590, .62, -1, 'grin', 'point', None, (ts[1], D_(ex='worried', pose='down')), (ts[2], D_(ex='shock', pose='cheer', f=1)), (ts[3], D_(x=1.5, d=.5)), z=2), txt=tx, cam=(1.0, 1.14), at=(.5, .5), shake=ts),
            Sc(e, B_, fn(blast, .5, 860, 1.25, 1), p('chunks', .5, 900, 1.25, K_(v=-1500, n=40), z=2), txt=[('KABOOM!', -.3, .5, 340, 320, W_)], cam=(1.15, 1.0), shake=[0, .3])], [(0, 'boom')] + [(x, 'knock') for x in ts] + [(e, 'boom'), (e, 'crash')]
D_ = lambda **k: k
LINES = dict(A='They blew up a dead whale. And then, it came back down.', B='These people are about to get rained on by a whale.', C='This dead whale blows up in five. Four. Three. Two. One.')
def go(v, out, test=False):
    script, sp, vid, parts, painted, base = O.find(NUM); story = load_story(sp); cast = make_cast(story.CAST); d = np.load(parts); vo = d['voice'].astype(np.float32); fx = d['fx'].astype(np.float32); SR = V.SR
    r = O.second_row(NUM, script, story, vo); b0 = round((r['start'] - .1) * FPS) / FPS
    x, _, words = V.narrate([LINES[v]], f'{P_}optts/{NUM}t{v}', serious=False, speed=1.06); i = int(np.argmax(np.abs(x) > .02)); cut = max(0, i / SR - .02); x = x[int(cut * SR):]; words = [(q[0], max(0, q[1] - cut), q[2] - cut, *q[3:]) for q in words]; print([(q[0], round(q[1], 2)) for q in words])
    le = words[-1][2]; x = x[:int((le + .12) * SR)]; lv = vo[np.abs(vo) > .03]; x = x * np.sqrt((lv ** 2).mean()) / np.sqrt((x[np.abs(x) > .03] ** 2).mean()); sc, snd = scenes(v, words); L = round((le + (1.0 if v == 'C' else .75)) * FPS) / FPS
    g = dict(scenes=sc, L=L); caps = RR.chunk_words(words); caps[0] = (caps[0][0], caps[0][1], 0, caps[0][3]); caps[-1] = (*caps[-1][:3], L); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    if test:
        ts = [0, .1, .25, .5, .75, 1., 1.4, 1.8, 2.3, 2.8, 3.4, L - .1]; o = Image.new('RGB', (300 * 6, 533 * 2))
        for k, t in enumerate(ts): c = cairo.Context(surf); O.frame(c, g, story, cast, painted, min(t, L - .04), caps); surf.flush(); o.paste(Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((300, 533)), (k % 6 * 300, k // 6 * 533))
        o.save(out, quality=88); return print(v, 'L', L)
    more = 8.; i0 = int((b0 + .134) * SR); head = np.zeros(int(L * SR), np.float32); head[:len(x)] = x[:len(head)]; vv = np.concatenate([head, vo[i0:i0 + int(more * SR)]]); ff = np.concatenate([np.zeros(len(head), np.float32), fx[i0:i0 + int(more * SR)]]); y = K.under(vv, SR, 'feralsong', ff, level=.23, bass=.15)
    for t, kd in snd: q_ = O.sound(kd); i = int(t * K.SR); q = min(len(q_), len(y) - i); y[i:i + q] += q_[:q, None] * .9
    tmp = f'{P_}ot{v}.wav'; sf.write(tmp, y / max(1, np.abs(y).max() / .97), K.SR); tot = len(vv) / SR; b1 = b0; vs = .134 + float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', vid])) - (len(vo) / SR - b0); print('joins at', round(vs, 2))   # the finished file already has its own opening
    P = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', f'{vs:.3f}', '-t', str(more), '-i', vid, '-i', tmp, '-filter_complex', '[0:v]format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '128k', '-t', f'{tot:.2f}', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(round(L * FPS)): c = cairo.Context(surf); O.frame(c, g, story, cast, painted, i / FPS, caps); surf.flush(); P.stdin.write(bytes(surf.get_data()))
    P.stdin.close(); assert P.wait() == 0; print(v, 'done', L)
if __name__ == '__main__': go(sys.argv[1], sys.argv[2], '--test' in sys.argv)
