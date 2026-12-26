MOOD = 'playful'
S_ = dict(hat='boater')
CAST = {'man': ('dog', dict(outfit='suit', oc='#5a6a7a', **S_)), 'manb': ('dog', dict(outfit='suit', oc='#5a6a7a')), 'man2': ('badger', dict(outfit='suit', oc='#7a5a4a', **S_)), 'kid': ('raccoon', dict(outfit='sweater', oc='#8a3a3a', hat='cap', hc='#5a4a3a')), 'kid2': ('weasel', dict(outfit='sweater', oc='#4a6a4a', hat='cap', hc='#3a3a4a')),
    'dock': ('bulldog', dict(outfit='stripes', oc='#2f4a7a', oc2='#f4efe4', **S_)), 'jud': ('walrus', dict(outfit='robe', oc='#2a2a34', oc2='#f4efe4'))}
B = 'sky:day:street:modern'
ROWS = [
    dict(bg=B, chars=['man:shock:cheer'], props=[('boater', 800, 520, 1.0, dict(spin=2)), ('boater', 240, 640, .8, dict(spin=-3))], shots='wcw'),
    dict(bg='map:newyork'),
    dict(bg=B, chars=['man:smile:wave', 'man2:happy:down'], shots='wcxw'),
    dict(bg=B, chars=['kid:grin:fist', 'man2:shock:cheer'], props=[('boater', 540, 1640, 1.1, None, True)], shots='wcxw'),
    dict(bg=B, chars=['kid:determined:point', 'kid2:grin:fist'], shots='wcxw'),
    dict(bg=B, chars=['dock:angry:fist', 'kid:worried:down'], bubble_char='dock', shots='wcw'),
    dict(bg='sky:night:street:modern', chars=['kid:smug:fist', 'kid2:grin:point', 'man:worried:cover'], shots='wcw'),
    dict(bg='sky:night:street:modern', chars=['man2:worried:cover', 'kid2:shout:fist', 'kid:shout:cheer'], shots='wcw'),
    dict(bg='room:7a5a44:floor:columns', chars=['jud:determined:point'], props=[('gavel', 800, 1560, 1.1, None, True)], shots='wcw'),
    dict(bg='sky:dusk:street:modern', props=[('boater', 540, 1360, 2.4, dict(rot=-.12))], shots='pp'),
]
