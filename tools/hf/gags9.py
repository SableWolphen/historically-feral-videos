from gags8 import *
B_='sky:day:sand:hills'; K_=lambda **k: dict(k); W_='#ffffff'; BL='#7fd4ff'
gag('209', Sc(0, B_, p('whale', .46, 1230, .92, K_(tnt=1), z=1), a('geo', .84, 1500, .62, -1, 'grin', 'point', z=2), txt=[('3... 2... 1...', -.3, .5, 330, 190, Y, None, 1.25)], cam=(1.0, 1.10), shake=[.05]),
    Sc(1.3, 'burst:red', p('chunks', .5, 900, 1.15, K_(v=-1500, n=40)), txt=[('KABOOM!', 0, .5, 340, 300, Y)], fx=['flash'], shake=[.02, .3]),
    Sc(2.6, B_, p('chunks', .5, 800, 1.1, K_(v=1300, n=30), z=3), a('rep', .30, 1250, .95, 1, 'shock', 'cover'), a('gal', .74, 1270, .9, -1, 'shout', 'cheer'), txt=[('RUN!', .15, .5, 330, 280, R)], shake=[.1, .6, 1.1]),
    line='Oregon once had a dead whale problem. So they used dynamite. A lot of dynamite.', snd=[(.05, 'pop'), (.45, 'pop'), (.85, 'pop'), (1.3, 'boom'), (2.6, 'splat'), (3.0, 'splat'), (3.4, 'splat')])
gag('210', Sc(0, 'sky:night:street:modern:moon', a('cat', .5, 1230, 1.12, 1, 'smug', 'chin'), txt=[('TOP SECRET', -.3, .5, 330, 210, R)], cam=(1.0, 1.08), shake=.03),
    Sc(1.9, 'sky:night:street:modern', a('boss', .24, 1260, .95, 1, 'shout', 'point'), a('cat', .72, 1300, .95, -1, 'tired', 'down', None, (.55, D(ex='sleep'))), txt=[('GO SPY!', .05, .3, 330, 170, Y, None, .55), ('...NO.', .6, .6, 330, 250, W_)], shake=.6),
    line='The CIA once spent millions of dollars turning a cat into a spy.', snd=[(.03, 'slap'), (1.9, 'whoosh'), (2.5, 'down')])
gag('211', Sc(0, 'sky:day:grass:hills:sun', p('train', -.2, 1080, .7, None, (.05, D(x=1.5, d=2.4)), z=0), p('levers', .78, 1400, 1.1, K_(go=1), z=1), a('jack', .36, 1260, 1.05, 1, 'grin', 'point', z=2), txt=[('CHOO CHOO!', -.3, .5, 330, 210, Y)], shake=.05),
    Sc(2.0, 'burst:gold', a('jack', .5, 1230, 1.2, 1, 'smug', 'cheer'), txt=[("HE'S A BABOON?!", .3, .5, 330, 170, R)], cam=(1.0, 1.08), shake=.3),
    line='This railway worker did his job for nine years. And he was a baboon.', snd=[(.05, 'bell'), (.6, 'whoosh'), (2.0, 'whoosh'), (2.35, 'boing')])
gag('212', Sc(0, 'sky:day:street:asia', a('off', .28, 1240, 1.0, 1, 'happy', 'point'), p('rats', .74, 1470, 1.2, K_(n=2, gap=250, tail=1), z=2), txt=[('1 CENT PER TAIL!', -.3, .5, 330, 165, Y)], shake=.03),
    Sc(1.9, 'sky:day:street:asia', p('rats', .5, 1180, 1.25, K_(n=7, run=520, tail=1, seed=4), z=0), p('rats', .5, 1470, 1.3, K_(n=6, run=700, tail=1, seed=9), z=3), a('off', .5, 1240, .95, 1, 'shock', 'cheer', z=1), txt=[('RAT FARMS?!', .25, .5, 330, 210, R)], shake=[.05, .5]),
    line='This city paid people to get rid of rats. So people started rat farms.', snd=[(.03, 'bell'), (1.9, 'whoosh')] + [(2.0 + .17 * i, 'step') for i in range(10)])
gag('213', Sc(0, 'sky:day:street:roman', a('g1', .28, 1250, 1.0, 1, 'shout', 'cheer', hop=2.4, amp=40), p('sign', .75, 960, 1.1, K_(txt='ROMAN/EMPIRE'), z=2), txt=[('FOR SALE!', -.3, .5, 330, 230, Y)], shake=.03),
    Sc(1.9, 'burst:gold', a('jul', .5, 1240, 1.2, 1, 'shock', 'cheer', 'cash', (.35, D(ex='laugh'))), txt=[('SOLD!', .1, .5, 330, 300, R)], shake=.12),
    line='Somebody once sold the entire Roman Empire. At an auction.', snd=[(.03, 'bell'), (1.95, 'knock'), (2.1, 'boom')])
gag('214', Sc(0, 'room:6a5a7a:floor:columns,curtain', a('q', 1.5, 1260, .95, -1, 'happy', 'wave', None, (.1, D(x=.84, d=.6)), z=1), a('k', .34, 1250, 1.05, 1, 'worried', 'down', None, (.6, D(ex='shock', pose='cover')), z=2), txt=[("DON'T TOUCH ME!", -.3, .5, 330, 175, R)], mood='night', shake=.6),
    Sc(2.0, 'burst:blue', a('k', .5, 1250, 1.15, 1, 'shock', 'cheer', z=1), p('cracks', .5, 980, 1.7, K_(v=.35), z=3), txt=[('CRACK!', .1, .5, 330, 280, W_)], shake=[.05, .6, 1.2]),
    line='This king was terrified of being touched. Because he thought he was made of glass.', snd=[(.03, 'slap'), (.6, 'boing'), (2.05, 'crash'), (3.0, 'crash')])
gag('215', Sc(0, 'sky:storm:sea', p('lighthouse', .5, 1300, 1.2, K_(on=1, plain=1), (1.5, D(opt=K_(on=0, plain=1), d=.01)), z=1), txt=[('3 MEN INSIDE', -.3, .5, 330, 200, W_, None, 1.4), ('...', 1.6, .5, 330, 260, W_)], fx=['rain'], cam=(1.0, 1.08), shake=.03),
    Sc(2.4, 'sky:storm:sea', p('lighthouse', .5, 1300, 1.2, K_(on=0, plain=1), z=1), p('wave', 1.6, 1500, 1.2, '#3f7fa8', (.1, D(x=.55, d=1.3)), z=2), txt=[('GONE.', .3, .5, 330, 300, R)], fx=['rain', 'flash'], shake=[.05, .8]),
    line='Three men were working in this lighthouse. And then, they were gone.', snd=[(.03, 'boom'), (1.5, 'down'), (2.4, 'boom'), (2.9, 'whoosh')])
gag('216', Sc(0, 'sky:night:grass:trees:moon', p('grave', .66, 1330, 1.25, K_(txt='MERCY/BROWN/1892'), z=1), a('n1', .20, 1280, .95, 1, 'shock', 'point', z=2), txt=[('DIG HER UP!', -.3, .5, 330, 210, R)], shake=.05),
    Sc(2.2, 'sky:night:grass:trees:moon', p('grave', .5, 1330, 1.7, K_(txt='MERCY/BROWN/1892'), z=1), txt=[('VAMPIRE?', .3, .5, 330, 270, Y)], cam=(1.0, 1.15), shake=[.3, 1.0], fx=['flash']),
    line='In eighteen ninety two, a town dug up a grave. Because they thought a vampire was in it.', snd=[(.03, 'boom'), (2.2, 'down'), (2.5, 'boom')])
gag('217', Sc(0, 'sky:day:grass:hills', a('b', .30, 1240, 1.0, 1, 'happy', 'wave', None, (.9, D(ex='sleep', pose='down', rot=-.12))), a('c', .76, 1250, .98, -1, 'laugh', 'cheer', None, (1.3, D(ex='sleep', pose='down', rot=.14))), txt=[('WAKE UP!', -.3, .5, 330, 240, R, None, 1.6), ('ZZZZZ', 1.7, .5, 330, 280, BL)], shake=[.05, .9, 1.3]),
    Sc(2.5, 'sky:day:grass:hills', a('a', .5, 1240, 1.0, 1, 'sleep', 'down', rot_=0) if False else a('a', .5, 1240, 1.0, 1, 'sleep', 'down', wob=.03), a('gran', .14, 1300, .8, 1, 'sleep', 'down', wob=.03, z=0), a('c', .86, 1300, .8, -1, 'sleep', 'down', wob=.03, z=0), txt=[('FOR DAYS?!', .3, .5, 330, 230, Y)], cam=(1.0, 1.06), shake=.3),
    line="In this village, people kept falling asleep. And some of them didn't wake up for days.", snd=[(.03, 'slap'), (.9, 'down'), (1.3, 'down'), (2.8, 'boom')])
gag('218', Sc(0, 'sky:day:street:euro', a('mail', .32, 1250, 1.0, 1, 'happy', 'hold', 'baby'), p('stamp', .78, 900, .8, None, z=2), txt=[('SPECIAL DELIVERY!', -.3, .5, 330, 165, Y)], shake=.04),
    Sc(1.9, 'sky:day:street:euro', a('gran', .5, 1240, 1.1, 1, 'happy', 'down', None, (.35, D(ex='shock', pose='cheer'))), txt=[("THAT'S A BABY!", .35, .5, 330, 180, R)], cam=(1.0, 1.06), shake=.35),
    line='Some parents used to send their kids through the mail. With stamps.', snd=[(.03, 'bell'), (.4, 'knock'), (1.9, 'whoosh'), (2.25, 'boing')])
gag('219', Sc(0, 'room:5f6c7a:floor:bars', p('toilet', .5, 1300, 1.2, K_(shake=4, spin=1), (.9, D(opt=K_(shake=12, burst=1), d=.01)), z=1), txt=[('FLUSH!', -.3, .5, 330, 280, BL, None, .9), ('UH OH.', .95, .5, 330, 280, R)], shake=[.05, .9]),
    Sc(2.1, 'room:5f6c7a:floor:bars', a('sb', .30, 1250, 1.0, 1, 'shock', 'cheer', z=1), p('toilet', .78, 1370, .8, K_(shake=12, burst=1), z=2), p('water', .5, 1920, 1.0, K_(v=330, max=620), z=4), txt=[('GLUG GLUG!', .2, .5, 330, 220, Y)], shake=[.1, .8]),
    line="This submarine wasn't sunk by a bomb. It was lost because of its toilet.", snd=[(.03, 'splat'), (.9, 'boom'), (2.1, 'whoosh'), (2.4, 'splat'), (3.0, 'splat')])
gag('220', Sc(0, 'sky:day:street:euro', a('cap', .36, 1240, 1.1, 1, 'shout', 'point', z=2), a('s1', .84, 1280, .82, -1, 'shock', 'down', z=1), txt=[('ATTENTION!', -.3, .5, 330, 220, R)], shake=.04),
    Sc(1.8, 'burst:gold', a('cap', .5, 1240, 1.15, 1, 'smug', 'hold', 'cash', (.8, D(ex='laugh'))), txt=[('IN A COSTUME!', .25, .5, 330, 185, Y)], cam=(1.0, 1.06), shake=.25),
    line='This man robbed a whole town hall. And all he had was a costume.', snd=[(.03, 'slap'), (1.8, 'whoosh'), (2.05, 'pop'), (2.6, 'bell')])
