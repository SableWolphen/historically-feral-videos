"""Bright thumbnails for the long videos.   HF_WIDE=1 python3 covers.py [name...]   One big face, one big thing, a few huge words."""
import sys, os, glob, re
import tale as T
from tale import *
from PIL import Image, ImageFilter
import numpy as np
SHX = SH; G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../long/scripts/')
# number: burst colours (light, dark), word colour, small words, huge words, who, face, pose, picture, picture size, picture x y
C = {
 '01': ('#ffb347', '#d8482a', '#ffe14a', 'HE JUST', 'TOOK IT!', 'smalls', 'smug', 'point', 'ship steam', 1.15, 520, 640),
 '02': ('#8fd8f4', '#2466a8', '#ffffff', 'WHERE DID', 'THEY GO?', 'franklin', 'shock', 'cover', 'iceship', 1.05, 500, 640),
 '03': ('#b8e070', '#2f8a4a', '#ffe14a', 'WHAT WAS HE', 'THINKING?!', 'ford', 'smug', 'point', 'factory', .95, 520, 640),
 '04': ('#c89af0', '#5a2a90', '#ff9a4a', "DON'T TRUST", 'HIM', 'jeron', 'grin', 'chin', 'wreck', 1.0, 500, 640),
 '05': ('#a8e0ff', '#2a5ab8', '#ffe14a', 'THEY WERE', 'TOO LATE', 'scott', 'sad', 'cover', 'polarflag norway', 1.35, 420, 720),
 '06': ('#ffd84a', '#e07a1a', '#ffffff', 'HE USED GOAT', 'WHAT?!', 'brink', 'grin', 'point', 'goat', 1.6, 500, 720),
 '07': ('#ff8a6a', '#8a1a3a', '#ffe14a', 'THE REAL', 'COUNT', 'dumas', 'determined', 'fist', 'fort', .95, 500, 640),
 '08': ('#cfe6f4', '#5a7aa8', '#ffe14a', 'THE WORST', 'SHORTCUT', 'reed', 'shock', 'cover', 'wagon', 1.5, 480, 700),
 '09': ('#ffd070', '#d8602a', '#ffffff', 'IT WAS JUST', 'SALT?!', 'gandhi', 'smug', 'point', 'saltpile', 1.4, 480, 680),
 '10': ('#ffb070', '#9a3a1a', '#ffe14a', 'COFFEE =', 'CRIME', 'sultan', 'angry', 'point', 'cup', 1.7, 480, 720),
 '11': ('#d8e86a', '#4a8a2a', '#ffe14a', "THE DEVIL'S", 'APPLE?!', 'farmer', 'shock', 'cover', 'potatoes', 1.5, 480, 700),
 '12': ('#ffb040', '#c02a1a', '#ffffff', 'WHAT HAPPENED AT', '9:04 A.M.?', 'vince', 'shock', 'cover', 'ship steam', 1.1, 500, 640),
 '13': ('#9aea8a', '#1a8a4a', '#ffe14a', 'HE STOLE', 'MILLIONS', 'ponzi', 'grin', 'cheer', 'cash', 1.7, 480, 720),
 '14': ('#7ae0d0', '#1a6a80', '#ffe14a', '15 MEN...', '1 LEFT', 'christian', 'worried', 'cover', 'island', 1.15, 500, 680),
 '15': ('#ff9a5a', '#9a2040', '#ffe14a', 'THE END OF', 'ROME', 'mehmed', 'determined', 'point', 'cannon', 1.6, 480, 720),
 '16': ('#ffe25a', '#3a4ab8', '#ffffff', "EDISON'S", 'DIRTY TRICK', 'edison', 'grin', 'chin', 'bulb', 1.7, 450, 730),
 '17': ('#ffd870', '#c87a1a', '#ffffff', 'WHO ERASED', 'HER?', 'hatb', 'smug', 'point', 'templewall gone', .85, 480, 720),
 '18': ('#a8dcf0', '#2a5a7a', '#ffe14a', "EVERYONE'S", 'GONE', 'thor', 'shock', 'cover', 'turfhouse', 1.35, 500, 640),
 '19': ('#ffb060', '#6a2a14', '#ffe14a', 'THE SKY TURNED', 'BLACK', 'farmer', 'shock', 'cover', 'house', 1.05, 480, 700),
 '20': ('#a8f07a', '#2a7a3a', '#ffe14a', 'POISONED ON', 'PURPOSE', 'norris', 'shock', 'point', 'bottle XXX', 1.6, 440, 720)}
def pil(sf): sf.flush(); a = np.asarray(Image.frombuffer('RGBA', (1920, 1080), bytes(sf.get_data()), 'raw', 'BGRA', 0, 1), float); al = a[..., 3:] / 255; return Image.fromarray(np.clip(np.concatenate([np.where(al > 0, a[..., :3] / np.maximum(al, 1e-3), 0), a[..., 3:]], 2), 0, 255).astype('uint8'))
def outlined(o, im, glow, edge=13):   # soft glow and a thick white sticker edge
    A = im.split()[3]
    for m, col in ((A.filter(ImageFilter.GaussianBlur(50)).point(lambda v: min(255, int(v * 1.3))), glow), (A.filter(ImageFilter.GaussianBlur(edge)).point(lambda v: 255 if v > 24 else 0).filter(ImageFilter.GaussianBlur(1.5)), (255, 255, 255))): z = Image.new('RGBA', im.size, col + (0,)); z.putalpha(m); o.alpha_composite(z)
    o.alpha_composite(im)
def make(name, out):
    lt, dk, wc, l1, l2, who, ex, pose, pic, ps, px, py = C[name[:2]]; ep, _, _ = load(name); X.CAST.update(RR.make_cast(ep['cast'])); h = X.D.hexc; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s)
    g = cairo.RadialGradient(1300, 480, 60, 1000, 520, 1250); g.add_color_stop_rgb(0, *h(lt)); g.add_color_stop_rgb(1, *h(dk)); c.set_source(g); c.paint()
    for i in range(22): a = i * math.pi / 11; c.move_to(1330, 520); c.line_to(1330 + math.cos(a) * 2400, 520 + math.sin(a) * 2400); c.line_to(1330 + math.cos(a + .14) * 2400, 520 + math.sin(a + .14) * 2400); c.close_path(); c.set_source_rgba(1, 1, 1, .13); c.fill()
    if name[:2] == '19': c.save(); c.translate(960, 0); LG.SC.prop(c, 'dustwall', 0, 1000, 1.4, 1.) if hasattr(LG, 'SC') else S.prop(c, 'dustwall', 0, 1000, 1.4, 1.); c.restore()
    o = pil(s); lay = X.surface(); q = cairo.Context(lay); k, *op = pic.split(); S.prop(q, k, 960, 900, .85, 1., opt=op[0] if op else None); a = pil(lay); a = a.crop(a.getbbox()); r = min(740 / a.width, 500 / a.height); a = a.resize((int(a.width * r), int(a.height * r)), Image.LANCZOS); z = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0)); z.paste(a, (440 - a.width // 2, 1045 - a.height)); outlined(o, z, h2(lt), 9)
    lay = X.surface(); q = cairo.Context(lay); X.who(q, who, 1590, 1150, 1.62, -1, 3., ex, pose, None); outlined(o, pil(lay), h2(lt))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(s); c.set_source_surface(SHX.surf(o), 0, 0); c.paint()
    c.save(); c.translate(60, 0); c.rotate(-.035); SHX.anton(c, l1, 0, 225, 165, '#ffffff', 'l', maxw=900); SHX.anton(c, l2, 0, 480, 270, wc, 'l', maxw=880); c.restore(); s.flush()
    Image.frombuffer('RGBA', (1920, 1080), bytes(s.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((1280, 720), Image.LANCZOS).save(out, quality=93)
h2 = lambda v: tuple(int(v[i:i + 2], 16) for i in (1, 3, 5))
if __name__ == '__main__':
    out = sys.argv[1]
    for n in sys.argv[2:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob(G + '[0-9]*.txt'))]: make(n, os.path.join(out, n + '.jpg')); print(n, flush=True)
