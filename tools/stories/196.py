MOOD = 'playful'
CAST = {'law': ('fox', dict(outfit='robe', oc='#2a2a3a', oc2='#f4efe4', hat='cap', hc='#2a2a3a')), 'rat': ('rat', dict(outfit='tunic', oc='#8a6a4a')), 'rat2': ('mouse', dict(outfit='tunic', oc='#6a7a5a')), 'rat3': ('rat', dict(outfit='tunic', oc='#7a4a5a', fur='#6a5a52')),
    'jud': ('owl', dict(outfit='robe', oc='#8a2a34', oc2='#f4efe4')), 'pri': ('sheep', dict(outfit='robe', oc='#5a4a3a', oc2='#c8b890')), 'cat': ('cat', dict(outfit='tunic', oc='#4a6a5a')), 'cat2': ('lynx', dict(outfit='tunic', oc='#7a5a3a')), 'pig': ('boar', dict(outfit='tunic', oc='#b88a5a'))}
C = 'room:9a7a5a:floor:columns'
ROWS = [
    dict(bg=C, chars=['law:smug:point', 'rat:worried:down', 'rat2:grin:down'], shots='wcw'),
    dict(bg='map:france'),
    dict(bg=C, chars=['jud:angry:hold:scroll'], shots='wcw'),
    dict(bg=C, chars=['law:determined:fist', 'jud:neutral:down'], shots='wcw'),
    dict(bg=C, chars=['law:angry:shrug', 'jud:shock:down'], shots='wcxw'),
    dict(bg='sky:day:street:euro', chars=['pri:shout:hold:scroll'], shots='wcw'),
    dict(bg=C, chars=['law:worried:point', 'jud:angry:down'], bubble_char='law', shots='wcw'),
    dict(bg='sky:sunset:grass:hills', chars=['cat:smug:chin', 'cat2:grin:fist'], shots='wcxtw'),
    dict(bg=C, chars=['jud:tired:cover'], shots='wcw'),
    dict(bg=C, chars=['pig:worried:down', 'law:happy:cheer'], shots='wcxw'),
]
