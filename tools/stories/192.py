MOOD = 'playful'
CAST = {
    'hicks': ('wolf', dict(outfit='tunic', oc='#f1ece2', oc2='#c62828')),
    'lorz': ('fox', dict(outfit='tunic', oc='#e8e2d4', oc2='#2f4a8a')),
    'car': ('cat', dict(outfit='tunic', oc='#f4efe4', oc2='#6a4a34', hat='cap', hc='#5a4a3a', acc=('mustache',), fur='#8a5a3a', light='#e8cba8', hair='#3a2620')),
    'len': ('cheetah', dict(outfit='tunic', oc='#e8e2d4', oc2='#2f6e49')),
    'dog': ('dog', dict(outfit='none')),
    'help': ('bulldog', dict(outfit='suit', oc='#4a4454', hat='tophat')),
    'help2': ('badger', dict(outfit='suit', oc='#5a4a3a', hat='cap', hc='#4a3a30')),
}
ROWS = [
    dict(bg='sky:day:street:modern', chars=['hicks:gag:cheer'], shots='wc'),
    dict(bg='map:usa'),
    dict(bg='sky:day:sand:hills', chars=['car:happy:wave', 'hicks:determined:down', 'lorz:smug:fist'], shots='wcwc'),
    dict(bg='sky:day:grass:trees', chars=['car:sleep:down'], props=[('apples', 780, 1560, 1.1, None, True)], shots='wcwc'),
    dict(bg='sky:day:sand:hills', chars=['len:shock:cheer', 'dog:angry:fist'], shots='wcxw'),
    dict(bg='sky:day:sand:hills', chars=['lorz:grin:wave'], props=[('car', 540, 1690, 2.1, '#2f6e49', True)], shots='wcwc'),
    dict(bg='sky:day:sand:hills', chars=['hicks:gag:down', 'help:smug:hold:glass'], shots='wcxtw'),
    dict(bg='sky:day:street:modern', chars=['hicks:tired:down', 'help:determined:down', 'help2:worried:down'], shots='wcw'),
    dict(bg='burst:gold', chars=['car:laugh:cheer'], shots='wc'),
]
