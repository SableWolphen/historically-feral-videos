"""The Central Park Zoo hoax. One moment at a time; the trick comes two thirds in."""
MOOD = 'playful'; HOOK_SIZE = 210; MUSIC = .11
r = lambda bg, chars=(), props=(), shots='wc', **k: dict(bg=bg, chars=list(chars), props=list(props), shots=shots, mood=k.pop('mood', 'day'), **k)
name = lambda txt, s=1.5, x=540, y=1400: [('board', x, y, s, txt)]
V = 'sky:day:street:euro'; Z = 'sky:day:grass:trees'; O = 'room:8a6a4a:floor:shelf'
CAST = {'man': ('dog', dict(outfit='suit', oc='#3a4a5a', hat='tophat')), 'kee': ('otter', dict(outfit='tunic', oc='#5a6a4a', hat='cap')), 'lio': ('lion', dict(outfit='none')), 'may': ('bulldog', dict(outfit='suit', oc='#5a3a4a', hat='tophat')), 'mom': ('sheep', dict(outfit='dress', oc='#a85a7a', lashes=True, hat='bonnet')), 'kid': ('rabbit', dict(outfit='tunic', oc='#6a8a9a')), 'gun': ('badger', dict(outfit='coat', oc='#5a4a3a', hat='cap')), 'ed': ('owl', dict(outfit='suit', oc='#4a3a3a', glasses=True)), 'con': ('fox', dict(outfit='suit', oc='#2e5a5a'))}
ROWS = [
    r(V, props=[('bigtiger', 330, 1230, .62, 'run'), ('rhino', 480, 1560, 1.0)], shots='pp'), r(V, ['man:shock:hold:newspaper'], shots='c'), r(Z, ['kee:smug:point'], [('rhino', 700, 1640, .7)], shots='wcw'), r(Z, props=[('rhino', 440, 1420, 1.0)], shots='pq', focus=(700, 1100)), r('room:7a6a8a:floor:columns', ['lio:grin:down'], shots='wc', mood='dusk'), r(V, props=[('rhino', 540, 1420, 1.0, 'hole')], shots='pq', focus=(700, 1250)),
    r(V, ['man:worried:hold:newspaper', 'mom:shock:cover'], shots='wcx'), r(V, ['may:shout:point'], shots='cw'), r(V, ['mom:worried:point', 'kid:worried:down'], shots='wcx'), r(V, ['gun:determined:hold:rifle', 'man:shock:point'], shots='wcx'), r(V, ['ed:shout:cheer'], shots='cwc'),
    r(O, ['man:tired:hold:newspaper'], shots='wc'), r(O, ['mom:shock:hold:newspaper', 'man:worried:chin'], shots='wcx'), r(O, ['ed:shock:hold:newspaper'], shots='wcw'), r(Z, props=[('cages', 540, 1400, .95)], shots='pq', focus=(540, 1250)), r(O, ['con:smug:shrug'], shots='cwc'),
    r(V, ['man:angry:fist', 'mom:angry:point', 'con:worried:shrug'], shots='wcx'), r(Z, props=name('NEW YORK/1874'), shots='p'), r(Z, ['lio:happy:wave'], [('rhino', 760, 1640, .55)], shots='wcw')]
