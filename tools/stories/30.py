MOOD = 'playful'
CAST = {
    'cope': ('ferret', dict(outfit='suit', oc='#5a4a3a', hat='fieldhat', acc=('beard',), mustc='#5a4030', hairstyle='messy')),
    'marsh': ('badger', dict(outfit='suit', oc='#3a3448', hat='fieldhat', hc='#7a6a4a', acc=('mustache',))),
    'kid': ('fox', dict(outfit='sweater', oc='#3d7fd1')),
}
ROWS = [
    dict(bg='sky:day:sand:mountains', chars=['cope:angry:fist', 'marsh:angry:fist'], props=[('bone', 540, 1300, 2.0, None, True)]),
    dict(bg='map:continent', labels=[('The American West', 540, 900), ('Wyoming', 500, 1150)], pin=(500, 1080)),
    dict(bg='room:b8a58a:floor:shelf', chars=['cope:happy:wave', 'marsh:happy:wave']),
    dict(bg='room:b8a58a:floor:window', chars=['marsh:laugh:point', 'cope:shock:down'], props=[('dino', 540, 1500, 1.1, None, True)]),
    dict(bg='sky:day:sand:mountains', chars=['marsh:smug:chin'], props=[('bone', 300, 1350, 1.0), ('stone', 820, 1350, 0.7, 'broken')]),
    dict(bg='room:c9a27a:floor:window', chars=['cope:angry:hold:newspaper', 'marsh:angry:hold:newspaper']),
    dict(bg='burst:gold', props=[('dino', 540, 1300, 1.6)], shots='p'),
    dict(bg='sky:sunset:sand:mountains', chars=['cope:sad:down', 'marsh:sad:down']),
    dict(bg='room:e8dcc8:floor:columns', chars=['kid:shock:point'], props=[('dino', 540, 900, 1.3)]),
]
