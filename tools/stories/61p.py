STYLE = 'painted'
MOOD = 'playful'
O = dict(coat='#4a6cac', coatdk='#182058', trim='#f0b43c', scarf=False)
CAST = {
    'col': ('bear', dict(O, hat='officer')), 'san': ('bear', dict(O, hat='santa')),
    'kid': ('mouse', dict(coat='#d03a4c', coatdk='#5a0a3a', trim='#fff0dc', scarf='sweater')),
    'cat': ('cat', dict(O)), 'fox': ('fox', dict(O)),
    'rep': ('squirrel', dict(coat='#8a6a5c', coatdk='#3a2040', trim='#3a78c8', scarf='suit')),
}
ROWS = [
    dict(bg='radar', chars=['col:shock:hold:phone'], fx=['motes'], shots='wcw'),
    dict(bg='map:usa'),
    dict(bg='hearth', chars=['kid:happy:hold:phone'], fx=['embers'], shots='wcw'),
    dict(bg='radar', chars=['col:angry:hold:phone'], shots='wcwc'),
    dict(bg='radarsanta', chars=['cat:laugh:point', 'fox:grin:down'], fx=['motes'], shots='pwcx'),
    dict(bg='curtain', chars=['col:smug:hold:mic', 'rep:happy:hold:scroll'], fx=['motes'], shots='wcx'),
    dict(bg='radarsanta', chars=['cat:happy:hold:phone', 'fox:happy:hold:phone'], fx=['motes'], shots='wcxw'),
    dict(bg='sleightown', back=['sleigh'], fx=['snow'], shots='pp'),
    dict(bg='gold', chars=['san:laugh:hold:phone'], fx=['motes'], shots='wcw', lower=150),
]
