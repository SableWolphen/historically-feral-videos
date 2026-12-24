MOOD = 'mystery'
CAST = {
    'white': ('beaver', dict(outfit='coat', oc='#5a3a4a', oc2='#f4f1ea', hat='tricorn', hc='#2a2026', acc=('beard',), mustc='#d9d2c8')),
    'set1': ('rabbit', dict(outfit='dress', oc='#6b8a5a', hat='bonnet', hc='#f4f1ea', lashes=True)),
    'set2': ('beaver', dict(outfit='tunic', oc='#7a6a4a', oc2='#4a3a2a', hat='fieldhat')),
}
ROWS = [
    dict(bg='sky:dusk:grass:pines', chars=['white:shock:point'], props=[('post', 900, 1130, 0.95, 'CROATOAN')], shots='wc'),
    dict(bg='map:coast', labels=[('Roanoke Island', 760, 900), ('North Carolina', 300, 600)], pin=(760, 1000)),
    dict(bg='sky:day:grass:pines', chars=['set1:happy:hold:baby', 'white:happy:cheer', 'set2:happy:down']),
    dict(bg='sky:sunset:sea', chars=['white:sad:wave'], props=[('ship', 540, 1180, 0.8)]),
    dict(bg='sky:storm:sea', props=[('ship', 300, 1200, 0.6), ('ship', 760, 1220, 0.7), ('smoke', 540, 1100, 0.7)], fx=['flash'], animate=True, shots='pp'),
    dict(bg='sky:dusk:grass:pines', chars=['white:worried:down'], props=[('rock', 880, 1290, 0.5), ('rock', 700, 1270, 0.35)]),
    dict(bg='sky:dusk:grass:pines', chars=['white:shock:chin'], props=[('post', 900, 1130, 0.95, 'CROATOAN')]),
    dict(bg='map:coast', labels=[('Croatoan', 760, 1300), ('Roanoke', 760, 900)], route=((760, 960), (760, 1250)), pin=(760, 1270)),
    dict(bg='burst:night', chars=['white:sad:down'], fx=['dark']),
]
