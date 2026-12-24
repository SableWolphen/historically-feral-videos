MOOD = 'adventure'
CAST = {
    'musa': ('lion', dict(outfit='robe', oc='#2f6e49', oc2='#f1b53a', hat='crown', acc=('necklace',))),
    'merchant': ('fox', dict(outfit='robe', oc='#c9a27a', oc2='#6b4a33', hat='turban', hc='#f4e6c8', fur='#c98a4a')),
    'merchant2': ('jackal', dict(outfit='tunic', oc='#e9d6b8', oc2='#6b4a33', hat='turban', hc='#3d7fd1')),
    'owl': ('owl', dict(outfit='coat', oc='#3a4a3a', glasses=True, hairstyle=None)),
}
ROWS = [
    dict(bg='burst:gold', chars=['musa:grin:hold:coin'], props=[('coins', 540, 1500, 1.6, None, True)], shots='wc'),
    dict(bg='map:continent', labels=[('Mali Empire', 420, 1000), ('West Africa', 540, 1400)], pin=(420, 900)),
    dict(bg='sky:day:sand:noclouds', chars=['musa:determined:point'], props=[('chest', 900, 1300, 0.8)], shots='wcw'),
    dict(bg='sky:day:sand:roman', chars=['musa:happy:hold:coin', 'merchant:shock:down', 'merchant2:happy:cheer']),
    dict(bg='sky:day:sand:roman', chars=['merchant:shock:down', 'merchant2:worried:shrug'], props=[('coins', 540, 1300, 1.4)]),
    dict(bg='sky:sunset:sand', chars=['musa:smile:down', 'merchant:worried:hold:coin'], bubble_char='musa'),
    dict(bg='map:sea', labels=[('Europe', 540, 300), ('Africa', 540, 1700)], props=[('scroll', 540, 1150, 1.6)]),
    dict(bg='burst:gold', chars=['musa:smug:hold:coin']),
    dict(bg='sky:sunset:sand', chars=['musa:happy:wave'], shots='wc'),
]
