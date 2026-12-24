MOOD = 'adventure'
CAST = {
    'erik': ('fox', dict(outfit='tunic', oc='#6b4a33', oc2='#8a2a2a', hat='viking', fur='#d2541e', hair='#9a2a10', hairstyle='messy', acc=('beard',), mustc='#9a2a10')),
    'sheep': ('sheep', dict(outfit='tunic', oc='#3a5a7a', oc2='#6b4a2b')),
    'goat': ('goat', dict(outfit='tunic', oc='#7a5a3a', oc2='#3a2a20', hat='furhat', hc='#5a4030')),
    'puffin': ('pheasant', dict(outfit='tunic', oc='#3a3448', beakc='#e8742a', fur='#2a2638', light='#f4f1ea', hair='#1c1518')),
    'leif': ('fox', dict(outfit='tunic', oc='#3a5a3a', oc2='#8a2a2a', fur='#e2702e', hairstyle='long', hair='#b8441c')),
}
ROWS = [
    dict(bg='sky:snow:ice:snowmountains', chars=['erik:grin:point', 'sheep:shock:down'], props=[('iceblock', 540, 1320, 1.3)]),
    dict(bg='map:sea', labels=[('Iceland', 540, 250), ('Greenland', 540, 1650), ('Norway', 900, 400)], pin=(540, 320)),
    dict(bg='room:6b5a4a:floor:fireplace', chars=['erik:angry:fist', 'puffin:angry:point']),
    dict(bg='sky:day:sea:snowmountains', props=[('ship', 540, 1250, 1.0, '#c8323a')], chars=['erik:determined:point'], shots='pwc'),
    dict(bg='room:6b5a4a:floor:fireplace', chars=['erik:smug:hold:scroll', 'sheep:happy:down', 'goat:happy:down']),
    dict(bg='room:6b5a4a:floor:shelf', chars=['puffin:smug:hold:scroll']),
    dict(bg='sky:storm:sea', props=[('ship', 300, 1200, 0.6, '#c8323a'), ('ship', 760, 1250, 0.7, '#c8323a'), ('ship', 540, 1350, 0.8, '#c8323a')], fx=['rain'], shots='pp'),
    dict(bg='sky:day:grass:snowmountains', chars=['sheep:happy:down', 'leif:determined:point']),
    dict(bg='burst:gold', chars=['erik:smug:down']),
]
