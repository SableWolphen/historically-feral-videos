MOOD = 'playful'
JINGLE = [(5, .30)]
CAST = {
    'wal': ('otter', dict(outfit='jacket', oc='#d8dce4', oc2='#c8323a', hat='spacecap')),
    'tom': ('retriever', dict(outfit='jacket', oc='#d8dce4', oc2='#3a5a8a', hat='spacecap')),
    'owl': ('owl', dict(outfit='suit', oc='#f4f1ea', oc2='#3a4a6a', glasses=True, hairstyle=None)),
    'dog': ('basset', dict(outfit='suit', oc='#f4f1ea', oc2='#8a3a3a')),
    'santa': ('otter', dict(outfit='jacket', oc='#d8dce4', oc2='#c8323a', hat='santa')),
}
ROWS = [
    dict(bg='space', mood='night', chars=['tom:shock:point', 'wal:shock:cover'], props=[('sleigh', 440, 800, .95)], shots='wcx'),
    dict(bg='space', mood='night', props=[('earth', 540, 2050, 1.0), ('capsule', 360, 760, 1.1), ('capsule', 760, 1060, .7)], shots='pqp'),
    dict(bg='spaceship', chars=['tom:determined:hold:mic', 'wal:grin:cover'], shots='wcxc'),
    dict(bg='room:5a7080:floor:clock', chars=['owl:worried:hold:phone', 'dog:shock:down'], shots='wcx'),
    dict(bg='space', mood='night', props=[('earth', 540, 2050, 1.0), ('sleigh', 430, 880, .95)], fx=['sparkles'], shots='pp', focus=(500, 860)),
    dict(bg='spaceship', chars=['wal:happy:hold:harmonica', 'tom:laugh:hold:bells'], props=[('notes', 560, 760, 1.2)], shots='wcxw'),
    dict(bg='room:5a7080:floor:clock', chars=['owl:laugh:hold:phone', 'dog:laugh:cheer'], bubble_char='owl', shots='wcw'),
    dict(bg='room:8a9ab0:floor:columns', chars=['dog:happy:point'], props=[('harmonica', 330, 640, 2.0), ('bells', 800, 690, 1.7)], shots='wcw'),
    dict(bg='burst:gold', chars=['santa:grin:hold:harmonica'], props=[('notes', 760, 900, 1.0)], shots='ww', lower=170),
]
