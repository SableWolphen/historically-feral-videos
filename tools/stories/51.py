MOOD = 'playful'
CAST = {
    'ost': ('goat', dict(outfit='coat', oc='#4a4a3a', hat='fieldhat', hc='#3a3a30', acc=('beard',))),
    'pf': ('owl', dict(outfit='suit', oc='#4a5a7a', oc2='#c62828', glasses=True, hairstyle=None)),
    'vet': ('dog', dict(outfit='coat', oc='#e8e4da', glasses=True)),
    'cir': ('lion', dict(outfit='coat', oc='#c8323a', oc2='#e0b040', hat='tophat')),
    'zoo': ('bear', dict(outfit='suit', oc='#5a6a4a', acc=('mustache',))),
}
H = lambda x, y, s, f=False, g=0: ('horse', x, y, s, '#4a3630', dict(flip=f, gait=g))
ROWS = [
    dict(bg='sky:day:street:euro', chars=['ost:smug:point'], quads=[H(660, 1240, 1.05, False, -1)], shots='pcw'),
    dict(bg='map:europe'),
    dict(bg='sky:day:street:euro', quads=[H(470, 1260, 1.25, False, -1)], shots='pp'),
    dict(bg='room:a89a7a:floor:shelf', chars=['vet:worried:chin', 'cir:shock:shrug', 'zoo:neutral:chin'], shots='wcxw'),
    dict(bg='room:9aa08a:floor:window', chars=['pf:determined:hold:pen'], shots='wcw'),
    dict(bg='sky:day:street:euro', chars=['pf:shock:point', 'ost:angry:down'], bubble_char='pf', shots='wcwx'),
    dict(bg='sky:day:street:euro', chars=['zoo:shock:down', 'cir:shock:cover', 'vet:worried:shrug'], shots='wcx'),
    dict(bg='sky:sunset:grass:hills', chars=['ost:angry:fist'], quads=[H(560, 1230, 1.05)], shots='pc'),
    dict(bg='burst:gold', quads=[H(470, 1260, 1.25, False, -1)], shots='pp'),
]
