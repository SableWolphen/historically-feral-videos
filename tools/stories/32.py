MOOD = 'mystery'
CAST = {
    'frank': ('rat', dict(outfit='prison', oc='#8a9aa8')),
    'john': ('coyote', dict(outfit='prison', oc='#8a9aa8')),
    'clar': ('coyote', dict(outfit='prison', oc='#8a9aa8', fur='#a8825a')),
    'guard': ('bulldog', dict(outfit='uniform', oc='#2a3a5a', oc2='#2a3a5a', hat='police', hc='#2a3a5a', hold='lamp')),
    'agent': ('dog', dict(outfit='suit', oc='#3a3a44', hat='fieldhat', hc='#3a3a44')),
}
ROWS = [
    dict(bg='room:7a7a82:floor:bars', chars=['guard:neutral:hold:lamp'], mood='night', shots='wc'),
    dict(bg='map:island', labels=[('Alcatraz', 540, 700), ('San Francisco Bay', 540, 1500)], pin=(540, 960)),
    dict(bg='room:7a7a82:floor:stone', chars=['frank:determined:hold', 'john:worried:down'], mood='night'),
    dict(bg='room:7a7a82:floor:stone', chars=['clar:grin:hold', 'frank:smug:chin'], mood='night'),
    dict(bg='room:7a7a82:floor:stone', chars=['john:determined:hold', 'clar:happy:down'], props=[('raft', 540, 1600, 1.6, None, True)], mood='night'),
    dict(bg='sky:night:sea:noclouds', chars=['frank:determined:point', 'john:worried:down', 'clar:worried:down'], props=[('raft', 540, 1650, 2.0, None, True)]),
    dict(bg='room:7a7a82:floor:bars', chars=['guard:shock:down', 'agent:shock:point']),
    dict(bg='burst:night', props=[('paper', 300, 1200, 1.2), ('paper', 540, 1150, 1.2), ('paper', 780, 1200, 1.2)], shots='p'),
    dict(bg='sky:storm:sea:noclouds', props=[('island', 540, 1260, 1.0)], fx=['rain'], shots='pp'),
]
