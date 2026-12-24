MOOD = 'mystery'
CAST = {
    'peru': ('ferret', dict(outfit='smock', oc='#f4f1ea', acc=('mustache',), hat='cap', hc='#4a4a4a')),
    'guard': ('basset', dict(outfit='uniform', oc='#2a3a5a', oc2='#c62828', hat='police', hc='#2a3a5a')),
    'picasso': ('cat', dict(outfit='stripes', oc='#ffffff', oc2='#2a3a6a', fur='#4a4048', hair='#1c1518', hairstyle='slick')),
    'dealer': ('fox', dict(outfit='suit', oc='#4a3a2a', fur='#a8693c', glasses=True)),
}
ROWS = [
    dict(bg='room:c9b8a0:floor:columns', chars=['peru:smug:hold:painting'], shots='wc', mood='night'),
    dict(bg='sky:day:street:euro', chars=['peru:smile:down'], props=[('painting', 540, 600, 1.2)], shots='pw'),
    dict(bg='room:5a4a3a:floor:stone', chars=['peru:worried:hold:painting'], mood='night'),
    dict(bg='room:c9b8a0:floor:columns', chars=['guard:sleep:shrug', 'guard:tired:down'], bubble_char='guard'),
    dict(bg='sky:day:street:euro', chars=['picasso:worried:shrug', 'guard:angry:point'], props=[('paper', 540, 480, 1.2)]),
    dict(bg='room:8a6a5a:floor:window', chars=['peru:smug:chin'], props=[('chest', 760, 1300, 0.8)]),
    dict(bg='room:b8866a:floor:shelf', chars=['peru:happy:hold:painting', 'dealer:smug:chin']),
    dict(bg='burst:gold', props=[('painting', 540, 1200, 2.4)], shots='p'),
    dict(bg='room:c9b8a0:floor:columns', chars=['guard:happy:down', 'picasso:happy:down', 'dealer:happy:down'], props=[('painting', 540, 620, 1.0)]),
]
