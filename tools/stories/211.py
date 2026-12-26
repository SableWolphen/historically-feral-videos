MOOD = 'playful'
MAPS = {1: (25.0, -31.5, 17.0, [('Uitenhage', 25.4, -33.77, 1), ('Cape Town', 18.42, -33.92, 0), ('South Africa', 23.5, -29.6, 2)], None)}
CAST = {'jack': ('baboon', dict(outfit='tunic', oc='#3a5a8a', hat='captain')), 'jam': ('goat', dict(outfit='suit', oc='#5a4a3a', hat='cap', hc='#3a3a44')), 'lady': ('sheep', dict(outfit='dress', oc='#a85a7a', lashes=True)), 'b1': ('bulldog', dict(outfit='suit', oc='#3a4a5a', hat='tophat')), 'b2': ('owl', dict(outfit='suit', oc='#5a3a4a'))}
Y = 'sky:day:grass:hills:sun'
ROWS = [
    dict(bg=Y, chars=['jack:grin:cheer'], props=[('levers', 800, 1360, .95)], shots='wcw'),
    dict(bg='map:sa'),
    dict(bg=Y, chars=['jam:happy:point', 'jack:neutral:down'], shots='wcxw'),
    dict(bg='sky:sunset:grass:hills', chars=['jack:determined:chin'], props=[('levers', 810, 1360, 1.0, dict(go=1))], shots='wcw'),
    dict(bg=Y, chars=['jack:smug:point'], props=[('train', 760, 1290, .72)], bubble_char='jack', shots='wcw'),
    dict(bg=Y, chars=['lady:shock:cover', 'jack:happy:wave'], shots='wcxw'),
    dict(bg='room:b89a7a:floor:window', chars=['b1:angry:chin', 'jack:determined:fist'], shots='wcxw'),
    dict(bg='burst:gold', chars=['jack:grin:hold:mug', 'b2:happy:cheer'], shots='wcxw'),
    dict(bg='sky:sunset:grass:hills:sun', chars=['jack:happy:wave'], props=[('levers', 810, 1360, 1.0, dict(go=1))], shots='wcw'),
    dict(bg='sky:sunset:grass:hills:sun', chars=['jam:smile:wave', 'jack:smile:wave'], shots='wcxw'),
]
