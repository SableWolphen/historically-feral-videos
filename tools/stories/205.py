MOOD = 'adventure'
CAST = {'m': ('fox', dict(outfit='toga', oc='#e8dcc0', oc2='#8a4a3a')), 'w': ('fox', dict(outfit='toga', oc='#c8d8c8', oc2='#4a7a6a', lashes=True, hairstyle='bun')), 'k': ('rabbit', dict(outfit='tunic', oc='#c88a4a')), 'his': ('owl', dict(outfit='suit', oc='#6a5a44', glasses=True)), 'fish': ('otter', dict(outfit='apron', oc='#4a7a9a', oc2='#e8dcc0')), 'n': ('dog', dict(outfit='toga', oc='#e0c89a', oc2='#5a6a8a'))}
A = 'sky:storm:street:roman'
ROWS = [
    dict(bg='sky:red:grass', props=[('vesuvius', 540, 1230, .95)], shots='pp'),
    dict(bg='map:naples'),
    dict(bg='sky:storm:grass', props=[('vesuvius', 540, 1240, 1.0)], shots='pp'),
    dict(bg=A, chars=['m:shout:point', 'w:worried:hold:baby'], bubble_char='m', shots='wcxw'),
    dict(bg='sky:storm:street', props=[('recordbox', 540, 1320, 1.6)], shots='pp'),
    dict(bg=A, chars=['n:sad:cover'], shots='wcw'),
    dict(bg='room:8a7a5a:floor:shelf', chars=['his:determined:hold:scroll'], shots='wcw'),
    dict(bg='sky:day:street:roman', chars=['n:happy:wave', 'k:happy:down', 'w:smile:wave'], shots='wcw'),
    dict(bg='sky:day:street:roman', chars=['fish:happy:hold:baby'], props=[('jar', 840, 1500, 1.1, None, True)], shots='wcw'),
    dict(bg='sky:sunset:street:roman:sun', chars=['m:smile:down', 'w:smile:hold:baby'], shots='wcxw'),
]
