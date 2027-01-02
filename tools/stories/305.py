"""Alexis St. Martin. One moment at a time; explained only at the end."""
MOOD = 'serious'; HOOK_SIZE = 200; MUSIC = .11
r = lambda bg, chars=(), props=(), shots='wc', **k: dict(bg=bg, chars=list(chars), props=list(props), shots=shots, mood=k.pop('mood', 'day'), **k)
name = lambda txt, s=1.3, x=540, y=1400: [('board', x, y, s, txt)]
C = 'room:8a6a4a:floor:fireplace'; G = 'sky:day:grass:trees'; D = 'room:7a6a5a:floor:shelf'; X = 'room:6a5a5a:floor'
CAST = {'alx': ('otter', dict(outfit='buckskin', oc='#a8743a')), 'doc': ('owl', dict(outfit='coat', oc='#2e4470', glasses=True)), 'hun': ('badger', dict(outfit='buckskin', oc='#7a5a3a', hat='furhat')), 'wif': ('sheep', dict(outfit='dress', oc='#7a6a9a', hat='bonnet', lashes=True))}
ROWS = [
    r(X, props=[('belly', 540, 1380, 1.3)], shots='pq', focus=(540, 950)), r(G, ['alx:smile:wave'], shots='wcw'), r(G, ['hun:shock:hold:rifle', 'alx:shock:down'], shots='wcx'), r(C, ['doc:sad:chin', 'alx:tired:down'], shots='wcx', mood='night'), r(C, ['alx:happy:shrug'], shots='cw'),
    r(X, props=[('belly', 540, 1380, 1.3, 'plug')], shots='pq', focus=(540, 950)), r(D, ['doc:smug:chin'], shots='cw'), r(X, props=[('belly', 540, 1380, 1.3)], shots='qp', focus=(540, 950)), r(X, props=[('belly', 540, 1380, 1.3, 'string')], shots='pqp', focus=(540, 950)), r(D, ['doc:determined:hold:scroll', 'alx:worried:down'], shots='wcx'),
    r(D, ['alx:shock:cover', 'doc:neutral:chin'], shots='cxw'), r(D, ['alx:worried:hold:scroll', 'doc:smile:point'], shots='wcx'), r(G, ['alx:tired:down'], shots='wc'), r(X, props=[('belly', 540, 1380, 1.3, 'string')], shots='qp', focus=(540, 950)), r('sky:sunset:grass:trees', ['alx:determined:wave', 'doc:sad:point'], shots='wcx', mood='dusk'),
    r('sky:dusk:grass:hills', ['wif:sad:down'], shots='cw', mood='dusk'), r(G, props=name('MICHIGAN/1822'), shots='p'), r('sky:sunset:grass:hills:sun', ['alx:smile:wave'], shots='wcw', mood='dusk')]
