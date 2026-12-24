MOOD = 'warm'
CAST = {
    'hachi': ('akita', dict(outfit='none', acc=('collar',), oc2='#c62828', hairstyle=None)),
    'ueno': ('tanuki', dict(outfit='suit', oc='#4a3a2a', hat='fieldhat', hc='#3a3020', glasses=True)),
    'clerk': ('cat', dict(outfit='uniform', oc='#2a3a5a', oc2='#2a3a5a', hat='cap', hc='#2a3a5a')),
    'kid': ('rabbit', dict(outfit='kimono', oc='#c9773a', oc2='#3d7fd1')),
}
ROWS = [
    dict(bg='sky:snow:street:asia', chars=['hachi:sad:down'], fx=['snow'], shots='wc'),
    dict(bg='map:island', labels=[('Japan', 540, 600), ('Tokyo', 600, 1100)], pin=(620, 1000)),
    dict(bg='sky:day:street:asia', chars=['ueno:happy:down', 'hachi:happy:down']),
    dict(bg='sky:sunset:street:asia', chars=['hachi:worried:down'], props=[('train', 540, 1240, 1.0, '#2f4a6a')], shots='pwc'),
    dict(bg='sky:day:street:asia', chars=['hachi:sad:down'], fx=['rain'], shots='wcw'),
    dict(bg='sky:day:street:asia', chars=['clerk:happy:hold:bone', 'hachi:happy:down', 'kid:happy:hold:newspaper']),
    dict(bg='sky:day:street:asia', chars=['hachi:happy:down', 'kid:happy:cheer']),
    dict(bg='burst:night', chars=['hachi:sleep:down'], shots='w'),
    dict(bg='sky:day:grass:asia:trees', chars=['ueno:happy:wave', 'hachi:happy:cheer']),
]
