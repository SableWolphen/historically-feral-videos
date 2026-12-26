MOOD = 'playful'
CAST = {'elmo': ('otter', dict(outfit='buckskin', hat='fieldhat')), 'nei': ('raccoon', dict(outfit='sweater', oc='#b8503a')), 'ger': ('beaver', dict(outfit='none', hat='goggles', fur='#a8743c'))}
F = 'sky:day:grass:hills:pines'
ROWS = [
    dict(bg='sky:day:cloudsea:sun', props=[('beaverbox', 540, 1130, 1.0, dict(ex='shock'))], shots='pp'),
    dict(bg='map:idaho'),
    dict(bg='sky:day:grass:mountains:pines', chars=['elmo:worried:shrug'], quads=[('horse', 770, 1240, .8, '#a86a44', dict(gait=0))], shots='wcw'),
    dict(bg=F, chars=['elmo:happy:point'], props=[('beaverbox', 800, 1290, .62, dict(chute=0, ex='worried'))], shots='wcw'),
    dict(bg=F, props=[('beaverbox', 540, 1130, .95, dict(ex='tired', hat='goggles'))], shots='pp'),
    dict(bg=F, chars=['elmo:grin:cheer', 'ger:tired:shrug'], bubble_char='ger', shots='wcxw'),
    dict(bg='sky:day:cloudsea', props=[('plane', 330, 420, 1.0), ('beaverbox', 250, 900, .46, dict(ex='shock')), ('beaverbox', 800, 820, .5, dict(ex='shout', c='#f0c8a0')), ('beaverbox', 540, 1270, .66, dict(ex='happy', c='#e8dcc4'))], shots='pp'),
    dict(bg='sky:sunset:grass:hills:pines', chars=['elmo:sad:down'], shots='wcw'),
    dict(bg='sky:day:grass:mountains:pines', props=[('dam', 540, 1290, 1.05)], chars=[], shots='pp'),
    dict(bg=F, chars=['ger:smug:cheer', 'elmo:laugh:point'], shots='wcxw'),
]
