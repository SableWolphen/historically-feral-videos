MOOD = 'adventure'
CAST = {
    'geo': ('retriever', dict(outfit='military', oc='#2f4a8a', oc2='#f1e2b8', hat='tricorn', hc='#23232e', hairstyle='long', hair='#f0ece4')),
    'rac': ('raccoon', dict(outfit='tunic', oc='#6b5a4a', hat='tricorn', hc='#4a3a2a')),
    'bea': ('beaver', dict(outfit='tunic', oc='#7a4a3a', hat='cap', hc='#4a3a3a')),
    'rall': ('boar', dict(outfit='military', oc='#23335a', oc2='#c8323a')),
}
ROWS = [
    dict(bg='sky:night:sea:noclouds', chars=['geo:determined:point', 'rac:worried:down'], props=[('durham', 540, 1560, 1.15, None, True), ('floes', 540, 1700, 1.0, None, True)], fx=['snow'], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='sky:dusk:snow:pines', chars=['rac:tired:down', 'bea:sad:down', 'geo:worried:down'], fx=['snow'], shots='wcxw'),
    dict(bg='room:8a6a5a:floor:fireplace', mood='night', chars=['rall:smug:hold:mug'], shots='wcwc'),
    dict(bg='sky:night:sea:hills:noclouds', props=[('durham', 420, 1010, .5), ('durham', 760, 1160, .7), ('durham', 440, 1420, 1.05, None, True), ('floes', 540, 1230, .8), ('floes', 540, 1640, 1.2, None, True)], fx=['snow'], shots='ppp'),
    dict(bg='sky:night:snow:pines:noclouds', chars=['geo:determined:point', 'bea:tired:down', 'rac:worried:down'], fx=['snow'], shots='wcx'),
    dict(bg='sky:snow:snow:euro', chars=['geo:angry:hold:sword', 'rall:shock:cheer'], fx=['snow', 'flash'], props=[('smoke', 540, 1080, 1.0)], shots='wcxw'),
    dict(bg='room:8a6a5a:floor:window', chars=['rall:angry:shrug'], shots='wcwc'),
    dict(bg='sky:sunset:snow:pines', chars=['geo:smile:hold:sword'], shots='wcw', lower=100),
]
