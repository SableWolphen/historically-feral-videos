STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 150
CAST = {
    'cole': ('hare', dict(coat='#3f7a5c', coatdk='#142c3c', trim='#c8323c', scarf='suit')), 'art': ('otter', dict(coat='#6a86c0', coatdk='#20285c', trim='#f0b43c')),
    'lady': ('poodle', dict(coat='#8a5aac', coatdk='#2c1650', trim='#ffe0f0', scarf='sweater')), 'man': ('goat', dict(coat='#4a4470', coatdk='#16122e', trim='#c8323c', scarf='suit', hat='tophat')),
    'shop': ('mouse', dict(coat='#d08a4c', coatdk='#582048', trim='#fff0d8', scarf='sweater')),
}
ROWS = [
    dict(bg='study', chars=['lady:shock:hold:card', 'man:shock:down'], fx=['motes'], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='study', chars=['cole:tired:hold:letter'], fx=['motes'], shots='wcwc'),
    dict(bg='hearth', chars=['cole:happy:point', 'art:grin:hold:card'], fx=['embers'], shots='wcxw'),
    dict(bg='study', chars=['shop:happy:hold:card', 'cole:smug:hold:coin'], fx=['motes'], shots='wcxw'),
    dict(bg='curtain', back=['bigcard'], fx=['motes'], shots='ppp'),
    dict(bg='snowtown', chars=['man:angry:fist', 'lady:angry:hold:newspaper'], fx=['snow'], shots='wcxw'),
    dict(bg='study', chars=['art:tired:hold:card'], fx=['motes'], shots='wcw'),
    dict(bg='gold', chars=['cole:smug:hold:card'], fx=['motes'], shots='wcw', lower=140),
]
