MOOD = 'playful'
CAST = {
    'arnold': ('bulldog', dict(outfit='coat', oc='#5a3a24', hat='goggles', acc=('mustache',))),
    'cop': ('greyhound', dict(outfit='uniform', oc='#1f2a44', oc2='#1f2a44', hat='police', hc='#1f2a44')),
    'sheep': ('sheep', dict(outfit='tunic', oc='#6b5a3a')),
    'judge': ('owl', dict(outfit='robe', oc='#1c1518', oc2='#c62828', hat='wig', hairstyle=None)),
    'driver': ('fox', dict(outfit='coat', oc='#2f4a6a', hat='cap', hc='#2f4a6a')),
}
ROWS = [
    dict(bg='sky:day:street:euro', chars=['arnold:grin:down', 'cop:angry:point'], props=[('car', 270, 1690, 1.45, None, True), ('bicycle', 830, 1700, 1.1, None, True)]),
    dict(bg='map:coast', labels=[('England', 300, 600), ('Kent', 420, 1100)], pin=(460, 1050)),
    dict(bg='sky:day:street:euro', chars=['sheep:shock:hold:redflag', 'sheep:tired:down']),
    dict(bg='sky:day:street:euro', chars=['arnold:smug:down'], props=[('car', 540, 1690, 2.1, '#8a3a34', True)]),
    dict(bg='sky:day:street:euro', chars=['cop:angry:point'], props=[('bicycle', 540, 1690, 1.6, None, True)]),
    dict(bg='room:6a5a4a:floor:shelf', chars=['judge:angry:hold:scroll', 'arnold:shock:down']),
    dict(bg='room:6a5a4a:floor:shelf', chars=['arnold:sad:hold:coin']),
    dict(bg='sky:day:grass:hills', chars=['driver:happy:cheer', 'arnold:grin:cheer'], props=[('car', 540, 1690, 1.8, '#2f6e49', True)]),
    dict(bg='burst:gold', chars=['arnold:grin:fist']),
]
