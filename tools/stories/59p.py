STYLE = 'painted'
MOOD = 'playful'
Q = dict(coat='#3c3654', coatdk='#120e28', trim='#fff6ee', scarf='puritan', hat='puritan')
R = dict(coat='#c8303c', coatdk='#4a0a34', trim='#fff0d8', scarf=False, hat='tricorn')
CAST = {
    'pur': ('goat', dict(Q)), 'pur2': ('greyhound', dict(Q)), 'ham': ('hamster', dict(coat='#d03a4c', coatdk='#5a0a3a', trim='#fff0dc', scarf='sweater', hat='santa')),
    'pig': ('boar', dict(coat='#5a8a5c', coatdk='#1c3048', trim='#e8a030')), 'rac': ('raccoon', dict(coat='#a85a44', coatdk='#4a1a3a', trim='#3a78a8')),
    'king': ('lion', dict(coat='#a02848', coatdk='#3c0834', trim='#f0b43c', scarf='robe', hat='crown')), 'gov': ('lion', dict(coat='#3a5aa8', coatdk='#141a50', trim='#f0b43c')),
    'red': ('bear', dict(R)), 'red2': ('retriever', dict(R)),
    'kid': ('mouse', dict(coat='#5a86b8', coatdk='#20285c', trim='#fff0d8', scarf='sweater')), 'kid2': ('rabbit', dict(coat='#c87a94', coatdk='#54204c', trim='#fff0d8', scarf='sweater')),
}
ROWS = [
    dict(bg='snowtown', chars=['pur:angry:point', 'ham:shock:hold:gift'], fx=['snow'], shots='wxc'),
    dict(bg='map:usa'),
    dict(bg='study', chars=['pur2:determined:hold:scroll', 'pur:smug:down'], fx=['motes'], shots='wcxc'),
    dict(bg='study', chars=['pur:angry:hold:scroll', 'ham:worried:shrug'], bubble_char='pur', fx=['motes'], shots='wcxw'),
    dict(bg='nighttown', chars=['pig:laugh:hold:mug', 'rac:laugh:hold:mug'], fx=['snow'], shots='wcxw'),
    dict(bg='throne', chars=['king:angry:point', 'pur:worried:hold:scroll'], fx=['motes'], shots='wcx'),
    dict(bg='snowtown', chars=['gov:worried:down', 'red:angry:down', 'red2:determined:down'], fx=['snow'], shots='wcx'),
    dict(bg='school', chars=['kid:tired:hold:scroll', 'kid2:sad:down'], fx=['motes'], shots='wcx'),
    dict(bg='gold', chars=['ham:happy:hold:gift'], fx=['motes'], shots='wcw'),
]
