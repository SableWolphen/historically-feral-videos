MOOD = 'playful'
CAST = {
    'pur': ('goat', dict(outfit='coat', oc='#2a2630', oc2='#f4f1ea', hat='puritan')),
    'pur2': ('greyhound', dict(outfit='coat', oc='#3a3440', oc2='#f4f1ea', hat='puritan', hc='#3a3440')),
    'ham': ('hamster', dict(outfit='sweater', oc='#c8323a', hat='santa')),
    'pig': ('boar', dict(outfit='tunic', oc='#5a7a4a', hat='cap', hc='#4a3a2a')),
    'rac': ('raccoon', dict(outfit='tunic', oc='#8a4a3a')),
    'king': ('lion', dict(outfit='robe', oc='#8a2a3a', oc2='#f1b53a', hat='crown')),
    'gov': ('lion', dict(outfit='coat', oc='#3a4a8a', oc2='#f1b53a', hat='wig')),
    'red': ('bulldog', dict(outfit='military', oc='#c62828', oc2='#f4f1ea', hat='tricorn', hc='#23232e')),
    'red2': ('dog', dict(outfit='military', oc='#c62828', oc2='#f4f1ea', hat='tricorn', hc='#23232e')),
    'kid': ('mouse', dict(outfit='tunic', oc='#5a7a9a')), 'kid2': ('rabbit', dict(outfit='dress', oc='#a86a7a', lashes=True)),
}
ROWS = [
    dict(bg='sky:snow:snow:pines', chars=['pur:angry:point', 'ham:shock:hold:gift'], fx=['snow'], shots='wxc'),
    dict(bg='map:usa'),
    dict(bg='room:a88a6a:floor:window', chars=['pur2:determined:hold:scroll', 'pur:smug:down'], shots='wcxc'),
    dict(bg='room:9a7a5a:floor:shelf', chars=['pur:angry:hold:letter', 'ham:worried:shrug'], bubble_char='pur', shots='wcxw'),
    dict(bg='sky:night:snow:euro', chars=['pig:laugh:hold:mug', 'rac:grin:hold:mug'], fx=['snow'], shots='wcxw'),
    dict(bg='room:8a4a4a:floor:columns', chars=['king:angry:point', 'pur:worried:hold:scroll'], shots='wcx'),
    dict(bg='sky:snow:snow:euro', chars=['gov:worried:down', 'red:angry:down', 'red2:determined:down'], fx=['snow'], shots='wcx'),
    dict(bg='room:b89a7a:floor:window', chars=['kid:tired:hold:paper', 'kid2:sad:hold:quill'], shots='wcx'),
    dict(bg='burst:gold', chars=['ham:happy:hold:gift'], props=[('xmastree', 830, 1260, 1.7)], shots='wcw'),
]
