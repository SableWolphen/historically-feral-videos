MOOD = 'playful'
CAST = {
    'pepys': ('mouse', dict(outfit='coat', oc='#6b4a33', oc2='#f4f1ea', hat='wig', hc='#5a3a24')),
    'baker': ('rabbit', dict(outfit='apron', oc='#8a7a6a', hat='chef')),
    'king': ('poodle', dict(outfit='coat', oc='#2a2638', oc2='#f1b53a', hat='wig', hc='#1c1518', acc=('mustache',))),
    'lady': ('cat', dict(outfit='dress', oc='#6b5a8a', hat='bonnet', lashes=True)),
}
ROWS = [
    dict(bg='sky:night:grass:euro', chars=['pepys:worried:hold:cheese'], props=[('fire', 540, 1230, 2.2)], animate=True, fx=['red']),
    dict(bg='map:coast', labels=[('London', 320, 700), ('Pudding Lane', 330, 1100)], pin=(380, 1000)),
    dict(bg='sky:night:street:euro', chars=['baker:shock:cheer'], props=[('fire', 540, 1240, 2.0)], animate=True, fx=['red']),
    dict(bg='room:5a3a3a:floor:curtain,window', chars=['pepys:determined:point', 'king:worried:down']),
    dict(bg='sky:sunset:sea:euro', chars=['lady:worried:hold', 'baker:sad:down'], props=[('boat', 540, 1420, 1.3, None, True), ('smoke', 800, 900, 0.8)]),
    dict(bg='sky:night:grass:euro', chars=['pepys:happy:hold:cheese'], props=[('fire', 540, 1230, 2.2)], animate=True, fx=['red']),
    dict(bg='sky:dusk:mud', props=[('ruins', 540, 1250, 1.4), ('smoke', 540, 1100, 0.8)], animate=True, shots='pp'),
    dict(bg='burst:gold', chars=['pepys:happy:hold:cheese']),
    dict(bg='room:8a6a4a:floor:window', chars=['pepys:smug:hold:pen'], shots='wc'),
]
