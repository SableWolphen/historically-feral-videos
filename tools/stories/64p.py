STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 152
CAST = {
    'tak': ('tanuki', dict(coat='#d8444c', coatdk='#54103a', trim='#fff0d8', scarf=False)), 'san': ('tanuki', dict(coat='#d8303c', coatdk='#54103a', trim='#fff4e4', scarf='sweater', hat='santa')),
    'suit': ('tanuki', dict(coat='#4a62a0', coatdk='#161c4c', trim='#d03a44', scarf='suit')), 'dad': ('shiba', dict(coat='#3f8a64', coatdk='#123040', trim='#fff0d8', scarf='sweater')),
    'mom': ('cat', dict(coat='#d8688c', coatdk='#54184c', trim='#fff0e8', scarf='sweater')), 'kid': ('rabbit', dict(coat='#5a94c8', coatdk='#20285c', trim='#fff0d8', scarf='sweater')),
    'kid2': ('hamster', dict(coat='#f0b04c', coatdk='#843440', trim='#ffffff', scarf='sweater')), 'rep': ('greyhound', dict(coat='#6a5a94', coatdk='#201848', trim='#f0b43c', scarf='suit')),
    'boss': ('husky', dict(coat='#3f5474', coatdk='#121c40', trim='#58a8e0', scarf='suit', glasses=True)),
}
ROWS = [
    dict(bg='hearth', chars=['dad:happy:hold:bucket', 'mom:laugh:hold:drumstick'], fx=['embers'], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='shop', chars=['tak:tired:hold:bucket'], fx=['motes'], shots='wcw'),
    dict(bg='hearth', chars=['san:laugh:hold:drumstick', 'kid:happy:cheer', 'kid2:laugh:cheer'], fx=['embers'], shots='wcxw'),
    dict(bg='curtain', chars=['suit:worried:down', 'rep:happy:hold:mic'], bubble_char='suit', fx=['motes'], shots='wxcw'),
    dict(bg='study', chars=['boss:determined:hold:scroll'], fx=['motes'], shots='wcw'),
    dict(bg='asia', chars=['mom:happy:hold:bucket', 'dad:grin:hold:bucket'], fx=['snow'], shots='wcx'),
    dict(bg='asia', chars=['kid2:tired:down', 'dad:worried:down', 'mom:tired:down'], fx=['snow'], shots='wcxw'),
    dict(bg='gold', chars=['san:laugh:hold:bucket'], fx=['motes'], shots='wcw', lower=150),
]
