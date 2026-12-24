MOOD = 'playful'
CAST = {
    'bosco': ('lab', dict(outfit='none', acc=('sash',), oc2='#c62828', ears='floppy', hairstyle=None)),
    'goatc': ('goat', dict(outfit='jacket', oc='#6b8ab8')),
    'rooster': ('pheasant', dict(outfit='suit', oc='#8a5a3a', fur='#c62828', light='#f4ead6', hair='#c62828')),
    'cat': ('cat', dict(outfit='sweater', oc='#e0602a')),
    'dog': ('dog', dict(outfit='jacket', oc='#3a5a7a', hat='cap', hc='#c62828')),
    'rep': ('fox', dict(outfit='coat', oc='#5a5a6a', hold='mic')),
}
ROWS = [
    dict(bg='burst:gold', chars=['bosco:happy:cheer'], fx=['sparkles'], animate=True, shots='wc'),
    dict(bg='map:continent', labels=[('California', 540, 900), ('Sunol', 420, 1100)], pin=(420, 1020)),
    dict(bg='room:8a5a3a:floor:window,shelf', chars=['cat:laugh:point', 'bosco:happy:down', 'dog:happy:cheer']),
    dict(bg='sky:day:street:modern', chars=['goatc:shock:down', 'rooster:shock:point'], bubble_char='goatc'),
    dict(bg='room:e8dcc8:floor:window', chars=['bosco:grin:cheer'], props=[('ballot', 820, 1400, 1.0, None, True)]),
    dict(bg='sky:day:street:modern', chars=['bosco:happy:wave', 'cat:happy:cheer'], props=[('hydrant', 540, 1500, 1.2, None, True)]),
    dict(bg='sky:day:street:modern', chars=['rep:shock:hold:mic', 'bosco:smug:down']),
    dict(bg='sky:sunset:street:modern', chars=['bosco:sleep:down'], shots='wc'),
    dict(bg='burst:gold', chars=['bosco:happy:wave'], shots='wc'),
]
