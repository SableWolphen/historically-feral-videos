MOOD = 'serious'
CAST = {
    'petrov': ('wolf', dict(outfit='military', oc='#4a5a3a', oc2='#3a2a22', fur='#8a8892', hairstyle='slick')),
    'bear': ('bear', dict(outfit='military', oc='#4a5a3a', oc2='#3a2a22', hat='cap', hc='#4a5a3a')),
    'dog': ('dog', dict(outfit='military', oc='#4a5a3a', oc2='#3a2a22', hat='cap', hc='#4a5a3a')),
}
ROWS = [
    dict(bg='room:2a3a3a:floor', chars=['petrov:shock:down'], props=[('screen', 540, 900, 1.1, 'LAUNCH')], fx=['red'], animate=True, shots='pwc'),
    dict(bg='map:continent', labels=[('Soviet Union', 540, 800), ('Moscow', 380, 1100)], pin=(380, 1020)),
    dict(bg='room:2a3a3a:floor', chars=['bear:shock:point', 'dog:worried:down'], props=[('screen', 540, 760, 0.8, '5')]),
    dict(bg='room:2a3a3a:floor', chars=['petrov:worried:chin'], props=[('phone', 820, 1400, 1.0, None, True)]),
    dict(bg='room:2a3a3a:floor', chars=['petrov:determined:chin'], props=[('screen', 540, 760, 0.8, '5?')]),
    dict(bg='room:2a3a3a:floor', chars=['petrov:determined:hold:phone'], shots='wc'),
    dict(bg='room:2a3a3a:floor:clock', chars=['bear:worried:down', 'petrov:tired:down', 'dog:worried:down'], animate=True),
    dict(bg='sky:sunset:snow:noclouds', props=[('sun', 760, 600, 1.0)], shots='pp'),
    dict(bg='room:6a5a4a:floor:window', chars=['petrov:smile:down'], shots='wc'),
]
