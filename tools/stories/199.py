MOOD = 'playful'
CAST = {'org': ('beaver', dict(outfit='suit', oc='#8a3a5a', acc=('mustache',))), 'k1': ('fox', dict(outfit='sweater', oc='#e0b040')), 'k2': ('rabbit', dict(outfit='sweater', oc='#4a8ac8', lashes=True)), 'own': ('deer', dict(outfit='buckskin', lashes=True))}
D = 'sky:day:street:modern'
ROWS = [
    dict(bg=D, props=[('balloons', 540, 960, 1.0, dict(n=90, v=260)), ('balloons', 540, 960, 1.25, dict(n=36, v=340, seed=8), True)], shots='pp'),
    dict(bg='map:erie'),
    dict(bg=D, chars=['org:happy:point'], props=[('netting', 620, 900, .95)], shots='wcw'),
    dict(bg=D, chars=['k1:grin:down', 'k2:happy:down'], props=[('bunch', 540, 760, 1.5, dict(n=14))], shots='wcxw'),
    dict(bg='sky:storm:street:modern', chars=['org:worried:cover'], props=[('netting', 700, 860, .8)], shots='wcw'),
    dict(bg='sky:day:street:modern:sun', props=[('balloons', 540, 960, 1.0, dict(n=130, v=330)), ('balloons', 540, 960, 1.2, dict(n=30, v=420, seed=5), True)], shots='pp'),
    dict(bg='sky:storm:street:modern', chars=['org:shock:cheer'], props=[('balloons', 540, 960, 1.0, dict(n=90, v=-420)), ('balloons', 540, 960, 1.2, dict(n=24, v=-520, seed=5), True)], fx=['rain'], shots='wcw'),
    dict(bg='sky:day:grass:hills', chars=['own:angry:fist'], quads=[('horse', 760, 1240, .8, '#a86a44', dict(gait=9))], props=[('fallen', 540, 1540, 1.0, dict(n=26), True)], shots='wcw'),
    dict(bg='sky:dusk:sea', props=[('fallen', 540, 1420, 1.0, dict(n=34))], shots='pp'),
    dict(bg='sky:storm:street:modern', chars=['org:sad:shrug'], props=[('fallen', 540, 1600, 1.0, dict(n=26), True)], shots='wcw'),
]
