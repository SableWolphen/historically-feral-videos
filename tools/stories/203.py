MOOD = 'playful'
CAST = {'gs': ('bulldog', dict(outfit='suit', oc='#7a7a82', glasses=True)), 'off': ('walrus', dict(outfit='suit', oc='#4a4a54')), 'rep': ('fox', dict(outfit='suit', oc='#5a6a4a')), 'g1': ('husky', dict(outfit='uniform', oc='#6a7a5a', oc2='#6a7a5a', hat='police', hc='#6a7a5a')), 'g2': ('badger', dict(outfit='uniform', oc='#6a7a5a', oc2='#6a7a5a', hat='police', hc='#6a7a5a')),
    'a': ('rabbit', dict(outfit='sweater', oc='#c84a5a', lashes=True)), 'b': ('dog', dict(outfit='sweater', oc='#3a7a9a')), 'c': ('bear', dict(outfit='sweater', oc='#d8a83a'))}
R = 'room:8a7a6a:floor:curtain'; N = 'sky:night:street:modern'
ROWS = [
    dict(bg=N, chars=['gs:shock:hold:paper'], props=[('bwall', 540, 1160, .95, dict(gap=1))], shots='wcw'),
    dict(bg='map:germany'),
    dict(bg='room:7a7a6a:floor:shelf', chars=['off:tired:hold:paper'], shots='wcw'),
    dict(bg='room:7a7a6a:floor:window', chars=['off:neutral:hold:paper', 'gs:happy:down'], shots='wcxw'),
    dict(bg=R, chars=['gs:worried:hold:paper'], props=[('mics', 540, 1600, 1.4, None, True)], shots='wcw'),
    dict(bg=R, chars=['gs:worried:shrug', 'rep:shock:hold:mic'], bubble_char='gs', shots='wcxw'),
    dict(bg='room:a8845a:floor:window', mood='night', chars=['a:shock:cheer', 'b:shock:point'], shots='wcxw'),
    dict(bg=N, chars=['g1:worried:hold:phone', 'g2:worried:cover'], props=[('bwall', 540, 1080, .8, dict())], shots='wcxw'),
    dict(bg=N, chars=['g1:determined:point'], props=[('bwall', 540, 1100, .9, dict(gap=1))], shots='wcw'),
    dict(bg=N, chars=['a:laugh:cheer', 'b:happy:cheer', 'c:happy:cheer'], props=[('bwall', 540, 1180, .9, dict(gap=1)), ('fireworks', 540, 420, 1.0)], shots='wcw'),
]
