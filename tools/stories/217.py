MOOD = 'dark'
MAPS = {1: (68.0, 50.5, 12.0, [('Kalachi', 66.5, 51.95, 1), ('Almaty', 76.9, 43.25, 0), ('Kazakhstan', 68.0, 47.5, 2)], None)}
CAST = {'a': ('bear', dict(outfit='sweater', oc='#a84a4a')), 'b': ('goat', dict(outfit='dress', oc='#5a8a7a', lashes=True)), 'c': ('dog', dict(outfit='tunic', oc='#5a6a9a', hat='cap', hc='#3a4454')), 'sci': ('owl', dict(outfit='suit', oc='#e8ecf0', glasses=True)), 'off': ('bulldog', dict(outfit='suit', oc='#3a4a5a')), 'gran': ('sheep', dict(outfit='dress', oc='#8a5a8a', hat='bonnet', lashes=True))}
V = 'sky:day:grass:hills'
ROWS = [
    dict(bg=V, chars=['a:sleep:down', 'b:sleep:down', 'c:sleep:down'], shots='wcxw'),
    dict(bg='map:kaz'),
    dict(bg=V, chars=['b:happy:wave', 'c:sleep:down'], shots='wcxw'),
    dict(bg='room:c8a888:floor:window', chars=['a:gag:cover'], bubble_char='a', shots='wcw'),
    dict(bg='room:c8d4d8:floor:shelf', chars=['sci:determined:hold:scroll'], props=[('vial', 820, 1420, .5)], shots='wcw'),
    dict(bg=V, chars=['sci:shock:cover', 'gran:sleep:down', 'a:sleep:down'], shots='wcxw'),
    dict(bg='room:4a4a54:floor:stone', mood='night', chars=['sci:worried:point'], props=[('pit', 800, 1420, 1.1)], shots='wcw'),
    dict(bg='room:8a7a6a:floor:window', chars=['off:determined:hold:letter'], shots='wcw'),
    dict(bg='room:8a7a6a:floor:window', chars=['sci:angry:shrug', 'off:tired:down'], shots='wcxw'),
    dict(bg='sky:sunset:grass:hills:sun', chars=['gran:smug:fist'], props=[('house', 790, 1300, .9)], shots='wcw'),
]
