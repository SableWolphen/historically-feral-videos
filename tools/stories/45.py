MOOD = 'adventure'
CAST = {
    'rider': ('coyote', dict(outfit='buckskin', oc='#c9a27a', hat='fieldhat', hc='#6b4a33', acc=('scarf',), oc2='#c62828')),
    'pd': ('squirrel', dict(outfit='apron', oc='#8a6a4a', fur='#c9a16a', hair='#8a6a4a', ears='small')),
    'bea': ('beaver', dict(outfit='tunic', oc='#5a6a8a', hat='cap', hc='#3a3a44')),
    'owl': ('owl', dict(outfit='coat', oc='#3a4a3a', glasses=True, hairstyle=None)),
}
ROWS = [
    dict(bg='sky:day:sand:mountains', quads=[('horse', 540, 1250, 1.0, '#8a5a3a')], focus=(700, 1000), shots='pq'),
    dict(bg='map:continent', labels=[('Missouri', 820, 900), ('California', 220, 800)], route=((820, 950), (240, 850)), pin=(240, 830)),
    dict(bg='sky:day:sand:hills', chars=['rider:determined:point'], quads=[('horse', 760, 1300, 0.6, '#8a5a3a')]),
    dict(bg='sky:sunset:sand:hills', chars=['rider:determined:down', 'pd:happy:wave'], props=[('house', 820, 1250, 0.7, '#a8865a')]),
    dict(bg='plain:e9d6a8:d9c08a', props=[('paper', 540, 1200, 2.4)], shots='p'),
    dict(bg='sky:night:sand:hills', chars=['rider:determined:hold:letter'], quads=[('horse', 760, 1330, 0.6, '#5a3a24')]),
    dict(bg='sky:day:grass:hills', chars=['bea:happy:cheer'], props=[('wire', 540, 1300, 1.0)], animate=True),
    dict(bg='sky:day:sand:hills', chars=['rider:shock:down'], props=[('wire', 540, 1250, 0.7)], animate=True, bubble_char='rider'),
    dict(bg='burst:sunset', chars=['rider:happy:wave']),
]
