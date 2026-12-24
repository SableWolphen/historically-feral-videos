MOOD = 'playful'
CAST = {
    'ham': ('hamster', dict(outfit='coat', oc='#1c1518', oc2='#f4f1ea', hat='tophat', hairstyle='curly')),
    'goose': ('crane', dict(outfit='coat', oc='#3a3448', hat='tophat', hairstyle=None)),
    'rab': ('rabbit', dict(outfit='dress', oc='#2a2638', hat='bonnet', hc='#ffffff', lashes=True)),
    'owl': ('owl', dict(outfit='coat', oc='#3a4a3a', glasses=True, hairstyle=None, lashes=True)),
}
ROWS = [
    dict(bg='sky:day:grass:euro', chars=['ham:shock:hold:flower'], props=[('house', 820, 1240, 0.8)], shots='wc'),
    dict(bg='map:coast', labels=[('The Netherlands', 340, 800), ('Haarlem', 300, 1100)], pin=(340, 1000)),
    dict(bg='sky:day:grass:hills', props=[('flower', 60 + i * 107, 1330 + (i % 3) * 34, 1.1) for i in range(10)] + [('flower', 20 + i * 210, 1560 + (i % 2) * 60, 2.0) for i in range(6)], shots='pp'),
    dict(bg='room:8a5a3a:floor:window', chars=['ham:grin:hold:flower', 'goose:shock:point', 'rab:happy:cheer']),
    dict(bg='room:8a5a3a:floor:window', chars=['ham:worried:hold:flower'], shots='wc'),
    dict(bg='room:8a5a3a:floor:window', chars=['ham:shock:hold:flower', 'goose:sad:shrug']),
    dict(bg='room:6a5a4a:floor:shelf', chars=['owl:smug:hold:scroll']),
    dict(bg='burst:gold', props=[('flower', 540, 1560, 3.6)], shots='p'),
    dict(bg='sky:sunset:grass:hills', chars=['ham:happy:hold:flower'], shots='wc'),
]
