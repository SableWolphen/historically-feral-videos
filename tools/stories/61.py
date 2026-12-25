MOOD = 'playful'
CAST = {
    'col': ('bulldog', dict(outfit='military', oc='#3a5a8a', oc2='#f1b53a', hat='captain', hc='#2a3a5a', acc=('medals',))),
    'san': ('bulldog', dict(outfit='military', oc='#3a5a8a', oc2='#f1b53a', hat='santa', acc=('medals',))),
    'kid': ('mouse', dict(outfit='sweater', oc='#c8323a', lashes=True)),
    'cat': ('cat', dict(outfit='military', oc='#4a6a9a', oc2='#f4f1ea', lashes=True, hairstyle='bun')),
    'fox': ('fox', dict(outfit='military', oc='#4a6a9a', oc2='#f4f1ea')),
    'rep': ('squirrel', dict(outfit='suit', oc='#8a6a4a', oc2='#c8323a')),
}
ROWS = [
    dict(bg='room:4a5a6a:floor:clock', chars=['col:shock:down'], props=[('desk', 860, 1390, 1.0, None, True), ('phone', 850, 1392, 1.1, None, True)], shots='wcw'),
    dict(bg='map:usa'),
    dict(bg='room:c8a888:floor:window', mood='night', chars=['kid:happy:hold:phone'], props=[('xmastree', 850, 1240, 1.9)], shots='wcw'),
    dict(bg='room:4a5a6a:floor:clock', chars=['col:angry:hold:phone'], shots='wcwc'),
    dict(bg='room:4a5a6a:floor:columns', chars=['cat:laugh:point', 'fox:grin:down'], props=[('bigmap', 540, 960, .95, 1)], shots='pwcx'),
    dict(bg='room:6a5a5a:floor:curtain', chars=['col:smug:hold:mic', 'rep:happy:hold:paper'], shots='wcx'),
    dict(bg='room:4a5a6a:floor:columns', chars=['cat:happy:hold:phone', 'fox:happy:hold:phone'], props=[('bigmap', 540, 960, .95, 1)], shots='wcxw'),
    dict(bg='sky:night:snow:euro:moon', props=[('sleigh', 440, 640, .95)], fx=['snow'], shots='pp'),
    dict(bg='burst:gold', chars=['san:laugh:hold:phone'], shots='ww', lower=170),
]
