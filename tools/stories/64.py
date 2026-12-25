MOOD = 'playful'
CAST = {
    'tak': ('tanuki', dict(outfit='apron', oc='#c8323a')),
    'san': ('tanuki', dict(outfit='sweater', oc='#d0303a', hat='santa')),
    'suit': ('tanuki', dict(outfit='suit', oc='#3a4a6a', oc2='#c8323a')),
    'dad': ('shiba', dict(outfit='sweater', oc='#4a7a5a')),
    'mom': ('shiba', dict(outfit='sweater', oc='#c86a7a', lashes=True)),
    'kid': ('rabbit', dict(outfit='tunic', oc='#5a8ab0', lashes=True)),
    'kid2': ('hamster', dict(outfit='tunic', oc='#e0a040')),
    'rep': ('crane', dict(outfit='suit', oc='#5a4a6a', oc2='#f1b53a')),
    'boss': ('akita', dict(outfit='suit', oc='#2a3a4a', oc2='#4a8ac8', glasses=True)),
}
ROWS = [
    dict(bg='room:c89a7a:floor:window', mood='night', chars=['dad:happy:hold:bucket', 'mom:laugh:hold:drumstick'], props=[('xmastree', 540, 1090, 1.5)], shots='wcx'),
    dict(bg='map:x'),
    dict(bg='room:b8c4c8:floor:clock', chars=['tak:tired:hold:bucket'], shots='wcw'),
    dict(bg='room:d8a878:floor:window', chars=['san:laugh:hold:drumstick', 'kid:happy:cheer', 'kid2:laugh:cheer'], fx=['sparkles'], shots='wcxw'),
    dict(bg='room:6a7a9a:floor:curtain', chars=['suit:worried:down', 'rep:happy:hold:mic'], bubble_char='suit', shots='wxcw'),
    dict(bg='room:9aa8b4:floor:window', chars=['boss:determined:hold:paper'], shots='wcw'),
    dict(bg='sky:night:snow:asia', chars=['mom:happy:hold:bucket', 'dad:grin:hold:bucket'], fx=['snow'], shots='wcx'),
    dict(bg='sky:night:snow:modern', chars=['kid2:tired:down', 'dad:worried:down', 'mom:tired:down'], fx=['snow'], shots='wcxw'),
    dict(bg='burst:gold', chars=['san:grin:hold:bucket'], shots='ww', lower=170),
]
