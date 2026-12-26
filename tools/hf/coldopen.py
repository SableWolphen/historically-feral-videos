"""Cold opens: about three seconds of real cartoon action drawn fresh over the narrator's first line."""
import sys, math, random, subprocess, os, numpy as np, cairo, soundfile as sf
import render as RR, scene as S, rig as R, draw as D, tracks as K
from render import W, H, FPS, pop, ease, make_cast, load_story, light_chars, overlay, shafts
def bgsurf(row, soft=0, ww=1.0):
    b = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * 1.2), int(H * 1.2)); c = cairo.Context(b); c.translate(W * .1, H * .1); RR.draw_bg(c, row, 1.0); b.flush()
    if soft:
        im = RR.Image.frombuffer('RGBA', (b.get_width(), b.get_height()), bytes(b.get_data()), 'raw', 'RGBA', 0, 1).filter(RR.ImageFilter.GaussianBlur(soft)); b = cairo.ImageSurface.create_for_data(bytearray(im.tobytes()), cairo.FORMAT_ARGB32, im.width, im.height)
    return b
def char(ctx, cast, cid, x, y, s, f, t, expr, pose='down', hold=None, rot=0., look=(0, 0), sq=1., mood='night', blink=0):
    sp, kw = cast[cid]; kw = dict(kw); kw['hold'] = hold; ctx.push_group(); ctx.save(); ctx.translate(x, y); ctx.translate(0, 300 * s); ctx.rotate(rot); ctx.scale(f * s * (2 - sq), s * sq); ctx.translate(0, -300)
    R.character(ctx, sp, t=t, blink=blink, look=look, seed=1, expr=expr, pose=pose, **kw); ctx.restore(); g = ctx.pop_group()
    ctx.save(); ctx.translate(-20, 14); ctx.set_source_rgba(.08, .03, .16, .3); ctx.mask(g); ctx.restore(); ctx.set_source(g); ctx.paint(); light_chars(ctx, g, mood)
def shake(ctx, t, k, seed=1): r = random.Random(int(t * 60) + seed); ctx.translate(r.uniform(-k, k), r.uniform(-k, k))
def zoom(ctx, z, cx=W / 2, cy=H * .45): ctx.translate(cx, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)
def puff(ctx, x, y, r, a):
    for i in range(6): q = i * 1.05; ctx.arc(x + math.cos(q) * r * .7, y + math.sin(q) * r * .45, r * .55, 0, 7); ctx.set_source_rgba(1, .97, .9, a); ctx.fill()
def streaks(ctx, t, n=16, a=.5):
    r = random.Random(int(t * 15))
    for _ in range(n): y = r.uniform(120, H * .74); x = r.uniform(-200, W); l = r.uniform(200, 620); ctx.set_source_rgba(1, 1, 1, a * r.uniform(.4, 1)); ctx.rectangle(x, y, l, r.uniform(4, 11)); ctx.fill()
def hole(ctx, x, y, w, h):   # paler patch of wall and two nails where the picture was
    ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.set_source_rgba(1, .97, .86, .5); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_dash([26, 18]); ctx.set_source_rgba(.2, .1, .25, .75); ctx.stroke(); ctx.set_dash([])

class Mona:
    line = "This man stole the Mona Lisa. And he just walked out with it."; end = 3.6; cut = 3.8; c2 = 2.7
    hits = [(0, 'pop'), (.86, 'yoink'), (1.24, 'whoosh'), (2.7, 'boom')] + [(1.42 + i * .345, 'step') for i in range(4)]
    def __init__(s, story):
        s.cast = make_cast(story.CAST); s.wall = bgsurf(dict(bg='room:c9b8a0:floor:columns', mood='day')); s.street = bgsurf(dict(bg='sky:day:street:euro'), 2)
    def draw(s, ctx, t):
        T = lambda b, dx=0.: (ctx.set_source_surface(b, -W * .1 + dx, -H * .1), ctx.paint())
        if t < 1.24:                                                  # the wall, the painting, and somebody who should not be there
            ctx.save(); z = 1.0 + .10 * ease(t / .8); zoom(ctx, z, W / 2, 700)
            if t > .86: shake(ctx, t, 22 * math.exp(-(t - .86) * 9))
            T(s.wall); px, py = W * .56, 560
            if t < .86:
                ctx.save(); ctx.translate(px, py); ctx.rotate(.0 if t < .6 else math.sin(t * 60) * .035); S.prop(ctx, 'painting', 0, 0, 2.15); ctx.restore()
            else:
                hole(ctx, px, py - 60, 380, 500); [puff(ctx, px + dx, py + 40, 60 + 330 * (t - .86), max(0, .8 - (t - .86) * 2.2)) for dx in (-170, 0, 170)]
            up = ease((t + .10) / .26); y = 1980 - 560 * up; look = (0, 0); f = 1; ex = 'shock'
            if .28 < t < .46: look = (-1, 0); f = -1
            elif .46 <= t < .62: look = (1, 0); f = 1
            elif t >= .62: ex = 'smug'; look = (.6, -.9)
            if t > .86: y += 1500 * ((t - .86) / .22) ** 2; ex = 'laugh'
            sq = 1 + .16 * math.exp(-t * 9) * math.cos(t * 34)
            char(ctx, s.cast, 'peru', W * .40, y, 1.12, f, t, ex, 'cheer' if .62 < t < .86 else 'down', 'painting' if t > .86 else None, look=look, sq=sq, mood='day'); ctx.restore()
            if t > .86: S.sfx(ctx, 'YOINK!', W * .5, 420, 250, rot=-.09 + math.sin(t * 40) * .015, scale=pop(t - .86, .16), color='#ffcd3a')
        elif t < s.c2:                                                # strolls right out past the guard
            q = t - 1.24; ctx.save(); zoom(ctx, 1.12); off = -(q * 1500) % (W * 2.4)
            for k in (-1, 0, 1, 2):
                ctx.save(); x0 = off + (k - 1) * W * 1.2
                if k % 2: ctx.translate(x0 + W * 1.2, -H * .1); ctx.scale(-1, 1)
                else: ctx.translate(x0, -H * .1)
                ctx.set_source_surface(s.wall, 0, 0); ctx.paint(); ctx.restore()
            streaks(ctx, t, 7, .28); g = lambda ph: abs(math.sin((q * 2.9 + ph) * math.pi))
            gx = W * 1.25 - 1010 * q; char(ctx, s.cast, 'guard', gx, 1290, .92, -1, t, 'sleep', 'down', rot=-.05 + .03 * math.sin(t * 5), mood='day')
            x = W * (.18 + .24 * ease(q / .5)); char(ctx, s.cast, 'peru', x, 1420 - 95 * g(0), 1.06, 1, t, 'smug' if q > .45 else 'worried', 'hold', 'painting', rot=.05 + .09 * math.sin(q * 18.2), look=(1, 0), sq=.94 + .11 * g(0), mood='day')
            for m in range(3): z_ = (t * 1.1 + m * .33) % 1; S.text(ctx, 'Z', gx + 60 + 130 * z_, 730 - 300 * z_, 70 + 70 * z_, rot=.2)
            ctx.restore()
        else:                                                         # back at the museum
            q = t - s.c2; ctx.save(); zoom(ctx, 1.30 - .14 * ease(q / .5)); shake(ctx, t, 26 * math.exp(-q * 9)); T(s.wall); hole(ctx, W * .66, 480, 380, 500)
            char(ctx, s.cast, 'guard', W * .36, 1330 + 420 * (1 - ease(q / .2)), 1.12, 1, t, 'shock', 'cover' if q > .3 else 'down', look=(1, -.8), sq=1 + .2 * math.exp(-q * 8) * math.cos(q * 32), mood='day'); ctx.restore()
            S.sfx(ctx, 'GONE!', W * .64, 480, 200, rot=.06 + math.sin(t * 30) * .012, scale=pop(q - .1, .2), color='#ffcd3a')
        ctx.set_source_surface(overlay('day'), 0, 0); ctx.paint()
        for i, x in enumerate((.86, 1.24, s.c2)):
            if 0 <= t - x < .07: ctx.set_source_rgba(1, 1, 1, .55 * (1 - (t - x) / .07)); ctx.paint()
        for txt, key, a, b in s.caps:
            if a <= t < b: S.caption(ctx, txt, key, pop=.9 + .1 * min(1, (t - a) / .09))
def sound(kind):
    T = K.T
    if kind == 'step': t = T(.09); return np.sin(2 * np.pi * np.cumsum(150 + 160 * np.exp(-t * 70)) / K.SR) * np.exp(-t * 45) * .30
    if kind == 'boom': t = T(.7); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(55 + 140 * np.exp(-t * 22)) / K.SR)) * np.exp(-t * 6) * .5
    if kind == 'pop': t = T(.13); return np.sin(2 * np.pi * np.cumsum(260 + 2400 * t) / K.SR) * np.exp(-t * 24) * .30
    if kind == 'yoink': t = T(.3); return K.filt(np.sign(np.sin(2 * np.pi * np.cumsum(190 * 2 ** (t * 7)) / K.SR)), 1500) * np.exp(-t * 7) * .20
    t = T(.35); return K.filt(np.random.default_rng(1).standard_normal(len(t)), [500, 2600], 'band') * np.sin(np.pi * t / .35) ** 2 * .32
OPENS = {'15': Mona}
def main(num, video, story, out, parts, clip=None):
    import music
    o = OPENS[num](load_story(story)); d = np.load(parts); v = d['voice'].astype(np.float32); fx = d['fx'].astype(np.float32); SR = RR.V.SR; tmp = '/tmp/claude-0/s/372052600955/scratchpad/co' + num
    for sp in (1.0, 1.06, 1.12, 1.18, 1.25):
        a, _, words = RR.V.narrate([o.line], tmp + 'tts', speed=sp); e = words[-1][2] + .06
        if e <= o.end: break
    print('line', round(e, 2), 'speed', sp); assert e <= o.end + .02
    n = int(o.cut * FPS); m = int(o.end * SR); head = np.zeros(m, np.float32); a = a[:m]; r0 = np.sqrt((v[np.abs(v) > .03] ** 2).mean()); head[:len(a)] = a * r0 / np.sqrt((a[np.abs(a) > .03] ** 2).mean())
    v[:m] = head; fx[:m] = 0; o.caps = RR.chunk_words(words); o.caps[-1] = (*o.caps[-1][:3], o.cut)
    wav = tmp + '.wav'; import songs, tracks; y = tracks.under(v, SR, 'feralsong', fx, level=.23, bass=.15)
    for t, kd in o.hits: x = sound(kd); i = int(t * K.SR); q = min(len(x), len(y) - i); y[i:i + q] += x[:q, None]
    sf.write(wav, y / max(1, np.abs(y).max() / .97), K.SR)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-b:v', '1080k', '-maxrate', '3000k', '-bufsize', '5000k', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp + 'a.mp4'], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for i in range(n): c = cairo.Context(surf); o.draw(c, i / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait(); q = ['-t', str(clip)] if clip else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(n / FPS), '-i', video, '-an', *q, '-c:v', 'libx264', '-b:v', '1080k', '-maxrate', '3000k', '-bufsize', '5000k', '-preset', 'medium', '-pix_fmt', 'yuv420p', tmp + 'b.mp4'], check=True)
    open(tmp + '.txt', 'w').write(f"file '{tmp}a.mp4'\nfile '{tmp}b.mp4'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp + '.txt', '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', out], check=True)
if __name__ == '__main__': main(*sys.argv[1:6], *(map(float, sys.argv[6:7])))
