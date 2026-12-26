MOOD = 'playful'
G = dict(outfit='uniform', oc='#1f2a4a', oc2='#1f2a4a', hat='bicorne', hc='#22222e')
CAST = {'nils': ('fox', dict(G)), 'g2': ('husky', dict(G)), 'g3': ('lynx', dict(G)), 'kid': ('badger', dict(outfit='suit', oc='#3a5a4a', hat='cap', hc='#4a5a4a'))}
P = lambda **k: dict(k)
ROWS = [
    dict(bg='sky:day:grass:trees', props=[('penguin', 540, 1200, 1.5, P(stars=1))], shots='pp'),
    dict(bg='map:northsea'),
    dict(bg='sky:day:street:euro', chars=['nils:happy:wave'], props=[('penguin', 860, 1420, .75, P(medal=0), True)], shots='wcw'),
    dict(bg='sky:day:ice:mountains', chars=['nils:smile:point'], props=[('penguin', 800, 1330, 1.0, P(), True)], shots='wcw'),
    dict(bg='burst:gold', props=[('penguin', 540, 1230, 1.45, P(gait=5, ex='shout'))], shots='pp'),
    dict(bg='sky:day:grass:trees', chars=['g2:neutral:down', 'g3:neutral:down'], props=[('penguin', 540, 1450, 1.0, P(ex='proud'), True)], shots='wcw'),
    dict(bg='sky:day:grass:trees', chars=['nils:determined:hold:scroll'], shots='wcw'),
    dict(bg='sky:day:ice:mountains', props=[('penguin', 300, 1240, 1.0, P(medal=1)), ('penguin', 780, 1250, 1.0, P(medal=0))], shots='pp'),
    dict(bg='burst:blue', props=[('penguin', 540, 1210, 1.6, P(salute=1, stars=1, ex='proud'))], shots='pp'),
    dict(bg='sky:day:street:euro', chars=['g2:tired:down'], props=[('penguin', 830, 1360, .95, P(stars=1, ex='proud'), True)], shots='wcw'),
]
