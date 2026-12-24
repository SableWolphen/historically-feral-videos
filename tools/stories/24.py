MOOD = 'adventure'
CAST = {
    'togo': ('husky', dict(outfit='none', acc=('collar',), oc2='#c62828', fur='#8a6a4a', light='#f4ead6', hair='#5a4030', hairstyle=None)),
    'balto': ('husky', dict(outfit='none', acc=('collar',), oc2='#3d7fd1', fur='#2f2a2e', light='#6a6268', hair='#1f1b1e', hairstyle=None)),
    'seppala': ('wolf', dict(outfit='parka', oc='#7a5a3a', hat='hood', hc='#7a5a3a', fur='#a89a8a')),
    'doc': ('polarbear', dict(outfit='coat', oc='#3a4a3a', glasses=True)),
    'kid': ('fox', dict(outfit='sweater', oc='#c62828', fur='#e2702e')),
}
ROWS = [
    dict(bg='sky:night:snow:pines', chars=['togo:determined:fist', 'seppala:determined:down'], fx=['snow'], props=[('sled', 540, 1650, 1.4, None, True)]),
    dict(bg='map:continent', labels=[('Alaska', 540, 700), ('Nome', 260, 1000), ('Nenana', 760, 1050)], route=((760, 1050), (280, 1000)), pin=(260, 980)),
    dict(bg='room:e6e2d8:floor:window', chars=['doc:worried:hold:paper', 'kid:sad:down'], mood='night'),
    dict(bg='sky:snow:snow:pines', props=[('train', 540, 1240, 1.0), ('sled', 540, 1500, 1.0, None, True)], chars=['seppala:determined:down'], shots='pw'),
    dict(bg='sky:night:snow:pines', chars=['seppala:determined:point', 'togo:determined:down'], fx=['snow'], props=[('sled', 540, 1650, 1.4, None, True)]),
    dict(bg='sky:night:ice:noclouds', chars=['togo:determined:fist'], fx=['snow'], shots='wcw'),
    dict(bg='sky:dusk:snow:pines', chars=['balto:happy:cheer', 'kid:happy:cheer']),
    dict(bg='sky:day:grass:modern:trees', chars=['balto:smug:down', 'togo:sad:down']),
    dict(bg='burst:blue', chars=['togo:happy:down', 'balto:happy:down']),
]
