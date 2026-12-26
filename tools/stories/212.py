MOOD = 'playful'
MAPS = {1: (106.0, 18.0, 18.0, [('Hanoi', 105.85, 21.03, 1), ('Vietnam', 107.2, 14.4, 2)], None)}
CAST = {'off': ('bulldog', dict(outfit='uniform', oc='#e8e4d4', oc2='#c8a840', hat='captain', acc=('mustache',))), 'hun': ('tanuki', dict(outfit='tunic', oc='#5a7a4a')), 'hun2': ('otter', dict(outfit='tunic', oc='#8a5a4a')), 'lad': ('poodle', dict(outfit='dress', oc='#c86a8a', lashes=True)), 'ins': ('owl', dict(outfit='suit', oc='#e0dccc', glasses=True))}
V = 'sky:day:street:asia'
ROWS = [
    dict(bg=V, props=[('rats', 540, 1230, 1.5, dict(n=3, gap=260, tail=1))], shots='pp'),
    dict(bg='map:vietnam'),
    dict(bg='room:5a5a6a:floor:stone', mood='night', props=[('rats', 540, 1250, 1.35, dict(n=6, run=420, tail=1))], shots='pp'),
    dict(bg='room:5a5a6a:floor:stone', mood='night', chars=['hun:determined:fist', 'hun2:worried:down'], shots='wcxw'),
    dict(bg=V, chars=['off:happy:point'], bubble_char='off', shots='wcw'),
    dict(bg='room:d8c8a0:floor:window', chars=['off:grin:cheer', 'ins:happy:hold:scroll'], shots='wcxw'),
    dict(bg=V, chars=['lad:shock:point'], props=[('rats', 760, 1460, 1.1, dict(n=1), True)], bubble_char='lad', shots='wcw'),
    dict(bg='sky:night:street:asia:moon', chars=['hun:smug:chin'], props=[('rats', 780, 1470, 1.0, dict(n=2, gap=240), True)], shots='wcw'),
    dict(bg='sky:day:grass:jungle', chars=['ins:shock:cover'], props=[('rats', 640, 1430, 1.0, dict(n=5, gap=200, tail=1), True)], shots='wcw'),
    dict(bg=V, chars=['off:tired:cover'], props=[('rats', 640, 1470, 1.05, dict(n=5, run=300), True)], shots='wcw'),
]
