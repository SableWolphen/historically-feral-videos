"""The Basel rooster trial. One moment at a time; explained only at the end."""
MOOD = 'playful'; HOOK_SIZE = 210; MUSIC = .11
r = lambda bg, chars=(), props=(), shots='wc', **k: dict(bg=bg, chars=list(chars), props=list(props), shots=shots, mood=k.pop('mood', 'day'), **k)
name = lambda txt, s=1.5, x=540, y=1400: [('board', x, y, s, txt)]
C = 'room:9a7a5a:floor:columns'; V = 'sky:day:street:euro'
CAST = {'law': ('fox', dict(outfit='robe', oc='#2a4a6a', oc2='#f4efe4')), 'pro': ('wolf', dict(outfit='robe', oc='#3a2a3a', oc2='#c8323a')), 'jud': ('owl', dict(outfit='robe', oc='#8a2a34', oc2='#f4efe4', hat='wig')), 'v1': ('sheep', dict(outfit='dress', oc='#7a6a9a', hat='bonnet', lashes=True)), 'v2': ('goat', dict(outfit='tunic', oc='#7a6a4a')), 'exe': ('badger', dict(outfit='tunic', oc='#3a3440'))}
ROWS = [
    r(C, props=[('rooster', 540, 1420, 1.35)], shots='pq', focus=(560, 1000)), r(C, props=[('rooster', 600, 1420, 1.2, 'egg')], shots='pq', focus=(330, 1330)), r(V, ['v1:shock:cover', 'v2:shock:cover'], [('egg', 540, 1680, .8)], shots='wcx'), r('sky:dusk:mud:hills', props=[('egg', 540, 1450, 1.5, 'toad')], shots='pq', focus=(540, 1000), mood='dusk'), r('sky:night:grass:trees', props=[('cockatrice', 540, 1400, 1.25)], shots='pq', focus=(560, 720), mood='night'),
    r(C, ['law:smile:hold:scroll', 'jud:neutral:chin'], shots='wcx'), r(C, ['law:neutral:shrug'], [('egg', 850, 1560, .8)], shots='wcw'), r(C, ['law:determined:point', 'jud:neutral:chin'], shots='cwx'), r(C, ['law:smug:chin'], shots='cw'), r(C, ['jud:neutral:chin'], shots='c'),
    r(C, ['pro:angry:point', 'law:worried:down'], shots='wcx'), r(C, ['jud:determined:hold:scroll'], [('rooster', 840, 1600, .6)], shots='wc'), r(V, props=[('bonfire', 540, 1500, 1.5)], shots='pq', focus=(540, 1350), mood='dusk'), r(V, ['v1:worried:down', 'v2:shock:point'], shots='wcx', mood='dusk'), r(V, props=[('egg', 540, 1400, 1.25, 3)], shots='pq', focus=(540, 1250), mood='dusk'),
    r('sky:day:grass:hills', props=name('BASEL/1474'), shots='p'), r('sky:day:grass:hills:sun', props=[('rooster', 600, 1420, 1.25, 'egg')], shots='pq', focus=(660, 900)), r(C, props=[('rooster', 540, 1420, 1.35)], shots='pq', focus=(620, 850))]
