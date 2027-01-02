"""Charles Joughin. One moment at a time; explained only at the end."""
MOOD = 'serious'; HOOK_SIZE = 200; MUSIC = .11
r = lambda bg, chars=(), props=(), shots='wc', **k: dict(bg=bg, chars=list(chars), props=list(props), shots=shots, mood=k.pop('mood', 'day'), **k)
name = lambda txt, s=1.3, x=540, y=1400: [('board', x, y, s, txt)]
N_ = 'sky:night:sea:moon'; K = 'room:c8b8a0:floor:fireplace'; Q = 'room:7a5a4a:floor:window'; T = 'sky:night:street:euro'; Z = 'room:5a6a7a:floor'
CAST = {'cha': ('bear', dict(outfit='apron', oc='#8a9aa8', hat='chef')), 'chb': ('bear', dict(outfit='coat', oc='#4a4a5a')), 'bak': ('mouse', dict(outfit='apron', oc='#8a9aa8', hat='chef')), 'lad': ('sheep', dict(outfit='dress', oc='#7a5a8a', lashes=True, hat='bonnet')), 'may': ('otter', dict(outfit='apron', oc='#8a9aa8'))}
ROWS = [
    r(N_, props=[('liner', 540, 1300, .95, 'tip')], shots='p', mood='night'), r(K, ['cha:smile:wave'], shots='wcw'), r(K, ['cha:determined:point', 'bak:worried:down'], shots='wcx'), r(Z, ['chb:determined:point', 'lad:worried:cover'], shots='wcx', mood='night'), r(Z, ['chb:neutral:shrug'], shots='cw', mood='night'),
    r(Q, ['chb:smug:hold:mug'], shots='wc', mood='night'), r(Z, ['chb:shock:cover'], shots='cw', mood='night'), r(N_, props=[('chairs', 540, 1150, 1.15)], shots='pqp', focus=(540, 1100), mood='night'), r(Z, ['chb:tired:hold:mug'], shots='cw', mood='night'), r(N_, props=[('liner', 540, 1300, .95, 'end')], shots='pq', focus=(560, 1150), mood='night'),
    r(N_, ['chb:smug:shrug'], shots='cw', mood='night'), r(N_, props=[('chairs', 540, 1150, 1.15)], shots='qp', focus=(540, 1100), mood='night'), r(N_, ['chb:tired:cover'], shots='wc', mood='night'), r('sky:sunset:sea', props=[('upboat', 540, 1250, 1.05)], shots='pqp', focus=(540, 1000), mood='dusk'), r('sky:sunset:sea', ['may:determined:point', 'chb:tired:down'], shots='wcx', mood='dusk'),
    r('room:c8d4d8:floor:window', ['chb:happy:shrug'], shots='cw'), r(N_, props=[('liner', 540, 1300, .95)], shots='pq', focus=(540, 1100), mood='night'), r(Q, ['chb:neutral:hold:mug'], shots='wc'), r(K, ['cha:smile:wave'], shots='wcw')]
