MOOD = 'playful'
CAST = {
    'ian': ('squirrel', dict(outfit='coat', oc='#5a4a3a', acc=('scarf',), oc2='#2f4a8a', hairstyle='messy')),
    'kay': ('terrier', dict(outfit='coat', oc='#7a3a4a', acc=('scarf',), oc2='#2f6e49', lashes=True, fur='#3a3438', light='#8a8288', hair='#2a2428')),
    'badger': ('badger', dict(outfit='sweater', oc='#2f4a6a')),
    'otter': ('otter', dict(outfit='jacket', oc='#6b5a3a')),
    'cop': ('bulldog', dict(outfit='uniform', oc='#1f2a44', oc2='#1f2a44', hat='police', hc='#1f2a44')),
    'mason': ('bear', dict(outfit='apron', oc='#6b5a4a', hat='cap', hc='#4a4a4a')),
}
ROWS = [
    dict(bg='room:6a6070:floor:columns', chars=['ian:determined:hold', 'badger:worried:hold', 'otter:shock:hold'], props=[('stone', 540, 1520, 1.3, None, True)], mood='night'),
    dict(bg='map:continent', labels=[('Scotland', 540, 560), ('London', 600, 1500)], route=((520, 640), (600, 1380)), pin=(600, 1400)),
    dict(bg='sky:day:street:euro', chars=['ian:determined:point', 'kay:smug:down', 'badger:happy:down']),
    dict(bg='room:5a5060:floor:columns', chars=['ian:worried:hold', 'otter:worried:hold'], props=[('stone', 540, 1520, 1.3, None, True)], mood='night'),
    dict(bg='room:5a5060:floor:columns', chars=['ian:shock:cheer', 'badger:shock:cheer'], props=[('stone', 540, 1520, 1.3, 'broken', True)], mood='night'),
    dict(bg='sky:night:street:euro', chars=['kay:determined:down', 'cop:angry:point'], props=[('car', 540, 1400, 1.3, '#3a5a7a', True)]),
    dict(bg='room:7a6a5a:floor:stone', chars=['mason:determined:hold'], props=[('stone', 540, 1520, 1.3, None, True)]),
    dict(bg='sky:day:grass:hills', chars=['cop:shock:down'], props=[('ruins', 540, 1230, 1.2), ('stone', 760, 1300, 0.7)]),
    dict(bg='burst:blue', chars=['ian:happy:cheer', 'kay:happy:cheer']),
    dict(bg='room:c9b8a0:floor:columns', props=[('stone', 540, 1300, 1.6)], shots='p'),
]
