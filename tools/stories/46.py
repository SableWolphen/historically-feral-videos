MOOD = 'playful'
CAST = {
    'lus': ('raccoon', dict(outfit='suit', oc='#2a3048', oc2='#c62828', hat='fieldhat', hc='#3a3040')),
    'poi': ('badger', dict(outfit='suit', oc='#6a4a34', oc2='#2f6e49', acc=('mustache',), hat='tophat')),
    'deal': ('bulldog', dict(outfit='coat', oc='#4a5a4a', hat='cap', hc='#3a3a44')),
    'jail': ('raccoon', dict(outfit='prison', oc='#8a93a2')),
}
ROWS = [
    dict(bg='sky:day:grass:hills', chars=['lus:grin:shrug'], props=[('eiffel', 800, 1290, 1.0)], shots='wc'),
    dict(bg='map:europe'),
    dict(bg='sky:sunset:grass:hills:trees', props=[('eiffel', 540, 1370, .98)], shots='pp'),
    dict(bg='room:b88a6a:floor:window,curtain', chars=['lus:smug:point', 'poi:shock:down', 'deal:happy:down'], shots='wcw'),
    dict(bg='room:b88a6a:floor:shelf', chars=['poi:grin:hold:cash', 'lus:smug:down'], shots='wcx'),
    dict(bg='room:8a6a5a:floor:window', chars=['poi:shock:cover'], bubble_char='poi', shots='wc'),
    dict(bg='sky:dusk:street:euro', chars=['lus:worried:cheer'], shots='wc'),
    dict(bg='room:7a8290:floor:stone', mood='night', chars=['jail:smug:down'], props=[('bars', 540, 1000, 1.0, None, True)], shots='wcw'),
    dict(bg='room:7a8290:floor:stone', mood='night', chars=['jail:tired:shrug'], shots='wc'),
]
