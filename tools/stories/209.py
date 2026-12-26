MOOD = 'playful'
MAPS = {1: (-121.5, 44.2, 11.0, [('Florence', -124.1, 43.98, 1), ('Portland', -122.68, 45.52, 0), ('Oregon', -120.6, 43.6, 2)], None)}
CAST = {'geo': ('badger', dict(outfit='tunic', oc='#e0862a', hat='hardhat', hc='#f2c838')), 'wrk': ('dog', dict(outfit='tunic', oc='#e0862a', hat='hardhat', hc='#f2c838')), 'rep': ('fox', dict(outfit='suit', oc='#5a7aa8')), 'gal': ('rabbit', dict(outfit='dress', oc='#e08aa0', lashes=True)), 'kid': ('raccoon', dict(outfit='sweater', oc='#4a9a7a'))}
B = 'sky:day:sand:hills'
ROWS = [
    dict(bg=B, props=[('whale', 500, 1230, .82, dict(tnt=1))], shots='pp'),
    dict(bg='map:oregon'),
    dict(bg=B, chars=['wrk:worried:shrug'], props=[('whale', 760, 1180, .46)], shots='wcw'),
    dict(bg='room:c8b898:floor:window', chars=['geo:happy:point', 'wrk:worried:chin'], bubble_char='geo', shots='wcxw'),
    dict(bg=B, props=[('whale', 500, 1230, .82, dict(tnt=1))], shots='pp'),
    dict(bg=B, chars=['rep:happy:chin', 'gal:happy:wave', 'kid:grin:cheer'], bubble_char='gal', shots='wcxw'),
    dict(bg='burst:red', props=[('chunks', 540, 800, 1.0, dict(v=-900, n=34))], fx=['flash'], shots='pp'),
    dict(bg=B, chars=['rep:shock:cover'], props=[('car', 780, 1330, .9), ('chunks', 540, 700, 1.0, dict(v=900, n=26), True)], shots='wcw'),
    dict(bg='sky:sunset:sand:hills', chars=['geo:worried:shrug'], props=[('whale', 760, 1200, .46)], shots='wcw'),
    dict(bg=B, chars=['geo:tired:cover', 'wrk:laugh:point'], shots='wcxw'),
]
