MOOD = 'playful'
CAST = {
    'mrs': ('rabbit', dict(outfit='dress', oc='#6a7a9a', hat='bonnet', hc='#f4efe4', lashes=True)),
    'mr': ('hare', dict(outfit='tunic', oc='#7a5a3a', hat='fieldhat', hc='#8a6a44')),
    'bear': ('bear', dict(outfit='tunic', oc='#8a3a34', hat='cap', hc='#4a4a4a')),
    'rac': ('raccoon', dict(outfit='tunic', oc='#3a5a6a', hat='fieldhat', hc='#6a5038')),
    'sci': ('owl', dict(outfit='suit', oc='#4a4454', glasses=True)),
}
M = ('meatfall', 540, 900, 1.0, 15, True)
ROWS = [
    dict(bg='sky:day:grass:hills', chars=['bear:happy:cheer', 'rac:shock:cheer'], props=[M], shots='wc'),
    dict(bg='map:usa'),
    dict(bg='sky:day:grass:hills:trees', chars=['mrs:shock:cheer'], props=[M], shots='wcwc'),
    dict(bg='sky:day:grass:hills:trees', chars=['mr:shock:point', 'mrs:worried:cover'], shots='wx'),
    dict(bg='sky:day:grass:hills', chars=['bear:happy:chin', 'rac:gag:chin'], props=[('meat', 540, 1640, 1.6, None, True)], shots='wcxw'),
    dict(bg='room:6a7a6a:floor:shelf', chars=['sci:determined:hold:glass'], shots='wcwc'),
    dict(bg='sky:day:grass:hills', props=[('vulture', 330, 640, .8, 0), ('vulture', 760, 820, 1.0, 1.4), ('vulture', 480, 1080, .7, 2.6), ('meatfall', 540, 1100, .8, 7, True)], shots='ppp'),
    dict(bg='sky:day:grass:hills', chars=['bear:gag:cover', 'rac:shock:cheer'], bubble_char='rac', shots='wcx'),
    dict(bg='room:6a5a6a:floor:shelf', props=[('vial', 540, 1500, 1.25)], shots='pp'),
]
