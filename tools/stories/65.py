MOOD = 'playful'
CAST = {
    'och': ('walrus', dict(outfit='coat', oc='#3a3a5a', oc2='#c8323a', hat='tophat')),
    'cat': ('cat', dict(outfit='coat', oc='#8a3a5a', oc2='#f4f1ea', lashes=True)),
    'fox': ('fox', dict(outfit='coat', oc='#3a5a7a', oc2='#f1b53a', hat='tophat', hc='#2a2a3a')),
    'cop': ('bulldog', dict(outfit='uniform', oc='#2a3a6a', hat='police')),
    'sea': ('seal', dict(outfit='uniform', oc='#23335a', hat='captain')),
    'eng': ('beaver', dict(outfit='tunic', oc='#8a6a4a', hat='goggles')),
}
ROWS = [
    dict(bg='sky:night:street:modern', chars=['cat:happy:cheer', 'fox:laugh:cheer'], props=[('ball', 540, 780, .8)], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='sky:night:street:modern:noclouds', chars=['och:laugh:cheer'], props=[('fireworks', 540, 520, 1.1)], shots='wcwc'),
    dict(bg='sky:night:street:modern:noclouds', chars=['cop:angry:point', 'cat:shock:cover'], props=[('fireworks', 540, 520, 1.0)], shots='wxcw'),
    dict(bg='sky:day:sea:hills', chars=['sea:determined:hold:token'], props=[('ball', 850, 720, .5), ('house', 850, 1210, .8)], shots='wcwc'),
    dict(bg='room:8a7a6a:floor:window', chars=['eng:happy:point', 'och:smug:hold:blueprint'], props=[('ball', 540, 700, .8)], shots='wcxw'),
    dict(bg='sky:night:street:modern', chars=['fox:laugh:cheer', 'cat:laugh:cheer'], props=[('ball', 540, 800, 1.0), ('fireworks', 540, 0, .01)], fx=['sparkles'], shots='pcx'),
    dict(bg='sky:night:street:modern', chars=['fox:sad:down', 'cat:sad:down'], fx=['dark'], shots='wcxw'),
    dict(bg='burst:gold', chars=['och:grin:hold:wine'], shots='ww', lower=170),
]
