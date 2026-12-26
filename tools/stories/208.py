MOOD = 'playful'
CAST = {'jud': ('owl', dict(outfit='robe', oc='#8a2a34', oc2='#f4efe4')), 'law': ('fox', dict(outfit='robe', oc='#2a2a3a', oc2='#f4efe4', hat='cap', hc='#2a2a3a')), 'gua': ('bulldog', dict(outfit='armor')), 'own': ('goat', dict(outfit='tunic', oc='#7a6a4a')), 'wit': ('goose' if False else 'sheep', dict(outfit='dress', oc='#6a7a9a', lashes=True)), 'han': ('wolf', dict(outfit='tunic', oc='#3a3440'))}
C = 'room:9a7a5a:floor:columns'
V = 'sky:day:street:euro'
ROWS = [
    dict(bg=C, props=[('pigs', 540, 1160, .92, dict(n=6, gap=150, dy=150))], shots='pp'),
    dict(bg='map:france'),
    dict(bg=V, chars=['gua:shout:point'], props=[('pigs', 780, 1390, .62, dict(n=3, gap=190, dy=120))], shots='wcw'),
    dict(bg=C, chars=['jud:angry:hold:scroll', 'law:determined:fist'], shots='wcxw'),
    dict(bg=C, chars=['own:worried:shrug', 'jud:angry:point'], bubble_char='own', shots='wcxw'),
    dict(bg='room:7a6a6a:floor:columns', props=[('pigs', 540, 1330, 1.15, dict(n=0))], shots='pp'),
    dict(bg='burst:gold', props=[('pigs', 540, 1130, 1.15, dict(sow=0, n=6, gap=150, jump=60))], shots='pp'),
    dict(bg='sky:day:grass:hills:sun', props=[('pigs', 540, 1290, 1.2, dict(sow=0, n=6, gap=150, jump=170, gait=9))], shots='pp'),
    dict(bg=V, chars=['han:smug:cheer'], shots='wcw'),
    dict(bg=C, chars=['jud:tired:shrug', 'law:happy:point'], shots='wcxw'),
]
