MOOD = 'playful'
CAST = {
    'nap': ('lynx', dict(outfit='military', oc='#4a5060', oc2='#f4f1ea', hat='bicorne', hc='#1c1518')),
    'guard': ('bear', dict(outfit='military', oc='#1f3a7a', oc2='#c62828', hat='furhat', hc='#1c1518')),
    'cart': ('weasel', dict(outfit='coat', oc='#7a2a2a', hat='tricorn', hairstyle='curly')),
    'sol': ('dog', dict(outfit='military', oc='#1f3a7a', oc2='#c62828', hat='cap', hc='#1f3a7a')),
}
ROWS = [
    dict(bg='speed:e4886c', chars=['nap:angry:fist'], shots='wc'),
    dict(bg='map:continent', labels=[('France', 540, 960), ('Paris', 560, 760)], pin=(560, 700)),
    dict(bg='room:e8dcc8:floor:window', chars=['nap:shock:down'], props=[('scroll', 820, 1150, 1.0)]),
    dict(bg='room:e8dcc8:floor:window', chars=['nap:smug:point'], props=[('tower', 880, 1500, 0.45, 0)]),
    dict(bg='room:b8a58a:floor:shelf', chars=['cart:grin:hold:pen', 'sol:laugh:down']),
    dict(bg='sky:day:grass:hills', chars=['sol:happy:cheer', 'nap:happy:wave'], bubble_char='sol'),
    dict(bg='sky:day:grass:hills', chars=['guard:neutral:down', 'nap:tired:down', 'guard:neutral:down']),
    dict(bg='burst:gold', chars=['nap:smug:down']),
    dict(bg='room:e8dcc8:floor:window', chars=['nap:angry:hold:phone'], shots='wc'),
]
