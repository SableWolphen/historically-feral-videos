MOOD = 'mystery'
CAST = {
    'coop': ('panther', dict(outfit='suit', oc='#23232e', oc2='#14141c', hairstyle='slick')),
    'att': ('deer', dict(outfit='jacket', oc='#b8404a', hat='cap', hc='#a8343e', lashes=True, hairstyle=None)),
    'fbi': ('basset', dict(outfit='suit', oc='#4a5a6a', oc2='#8a2a34', hat='fieldhat', hc='#4a4a4a')),
    'kid': ('squirrel', dict(outfit='stripes', oc='#e8c04a', oc2='#c8503c')),
    'rep': ('otter', dict(outfit='coat', oc='#6a5a4a', glasses=True)),
}
ROWS = [
    dict(bg='sky:night', props=[('parachute', 540, 1000, 1.15)], shots='pp'),
    dict(bg='map:coast'),
    dict(bg='room:a8b4c0:floor:cabin', chars=['coop:smug:hold:letter', 'att:shock:down'], shots='wcxw'),
    dict(bg='plain:4a5a6a:2a3644', props=[('cash', 540, 1190, 1.35)], shots='pp'),
    dict(bg='sky:night:grass:pines', props=[('jet', 540, 760, .95), ('parachute', 300, 1180, .42)], fx=['rain'], shots='pp'),
    dict(bg='room:7a7a6a:floor:shelf', chars=['fbi:tired:hold:paper'], shots='wcw'),
    dict(bg='sky:day:sand:hills:trees', chars=['kid:shock:hold:cash'], shots='wcw'),
    dict(bg='room:8a7a6a:floor:shelf', chars=['rep:worried:hold:newspaper'], bubble_char='rep', shots='wc'),
    dict(bg='sky:night:grass:pines', props=[('parachute', 700, 620, .55)], fx=['dark'], shots='pp'),
]
