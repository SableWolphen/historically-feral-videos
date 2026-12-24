MOOD = 'mystery'
CAST = {
    'briggs': ('seal', dict(outfit='coat', oc='#1f2a44', oc2='#f4f1ea', hat='captain', acc=('beard',))),
    'sarah': ('seal', dict(outfit='dress', oc='#6b5a8a', lashes=True, hairstyle='bun', hair='#4a3a2a', fur='#8a96a2')),
    'otter': ('otter', dict(outfit='stripes', oc='#ffffff', oc2='#2a3a6a', hat='cap', hc='#2a3a6a')),
    'otter2': ('otter', dict(outfit='jacket', oc='#6b5a3a', hat='bandana', hc='#c62828')),
    'doyle': ('bulldog', dict(outfit='suit', oc='#3a3a44', acc=('mustache',))),
}
SHIP = ('ship', 540, 1180, 1.1, '#d9cfc0')
ROWS = [
    dict(bg='sky:storm:sea:noclouds', props=[SHIP], fx=['rain'], shots='pp'),
    dict(bg='map:sea', labels=[('Portugal', 900, 300), ('Azores', 300, 1000), ('Atlantic Ocean', 540, 700)], pin=(500, 900)),
    dict(bg='sky:day:sea', chars=['otter:shock:point', 'otter2:worried:down'], props=[('ship', 540, 1100, 0.7, '#d9cfc0')]),
    dict(bg='room:8a6a4a:floor:window', chars=['otter:shock:down'], props=[('barrel', 300, 1350, 0.9), ('barrel', 800, 1350, 0.9)]),
    dict(bg='sky:day:sea', chars=['otter2:worried:point'], props=[('lifeboat', 540, 1500, 0.8, None, True)]),
    dict(bg='sky:sunset:sea:modern', chars=['briggs:happy:wave', 'sarah:happy:wave']),
    dict(bg='sky:storm:sea:noclouds', props=[('barrel', 300, 1300, 1.0), ('lifeboat', 700, 1300, 0.8)], fx=['sepia'], shots='pp'),
    dict(bg='room:6a5a4a:floor:shelf', chars=['doyle:smug:hold:pen']),
    dict(bg='burst:night', props=[SHIP], shots='p'),
]
