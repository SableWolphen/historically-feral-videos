MOOD = 'serious'
CAST = {
    'capt': ('seal', dict(outfit='coat', oc='#1f2a44', oc2='#f4f1ea', hat='captain', acc=('beard',))),
    'sailor': ('dog', dict(outfit='stripes', oc='#ffffff', oc2='#2a3a6a', hat='cap', hc='#2a3a6a')),
    'chief': ('tortoise', dict(outfit='uniform', oc='#e8e0d0', oc2='#2a3a6a', hat='police', hc='#2a3a6a')),
    'fire': ('dog', dict(outfit='coat', oc='#2a2638', hat='helmet', hc='#c62828', acc=('mustache',))),
}
ROWS = [
    dict(bg='sky:sunset:sea:volcanosmoke', props=[], fx=['flash'], animate=True, shots='pp'),
    dict(bg='map:sea', labels=[('Sumatra', 300, 250), ('Java', 540, 1650), ('Krakatoa', 640, 900)], pin=(600, 960)),
    dict(bg='sky:storm:sea', chars=['capt:shock:cover', 'sailor:shock:cover'], props=[('ship', 540, 1400, 0.9, None, True)]),
    dict(bg='sky:day:sand:palms', chars=['chief:worried:point']),
    dict(bg='map:continent', labels=[('London', 300, 500), ('New York', 780, 700)], props=[('clock', 540, 1300, 0.8)], animate=True),
    dict(bg='sky:storm:sea:noclouds', props=[('wave', 540, 1200, 1.3, '#3a5a7a')], shots='pp'),
    dict(bg='sky:sunset:street:euro', chars=['fire:shock:point', 'sailor:shock:down'], fx=['red']),
    dict(bg='sky:night:sea', props=[('island', 540, 1260, 1.0), ('smoke', 540, 1150, 0.6)], animate=True, shots='pp'),
    dict(bg='sky:dusk:sea', props=[('island', 540, 1260, 1.0)], shots='pp'),
]
