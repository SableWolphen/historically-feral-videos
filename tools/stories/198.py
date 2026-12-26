MOOD = 'mystery'
CAST = {'fr': ('poodle', dict(outfit='dress', oc='#8a3a4a', hat='bonnet', hc='#f4efe4', lashes=True)), 'hus': ('sheep', dict(outfit='tunic', oc='#5a6a4a', hat='cap', hc='#5a4a3a')), 'a': ('fox', dict(outfit='tunic', oc='#4a6a8a')), 'b': ('rabbit', dict(outfit='dress', oc='#c89a4a', lashes=True)), 'c': ('bear', dict(outfit='tunic', oc='#6a4a3a')),
    'doc': ('owl', dict(outfit='robe', oc='#2a3a4a', oc2='#c8b890')), 'mus': ('cat', dict(outfit='tunic', oc='#6a3a7a', hat='bandana', hc='#c8323a')), 'off': ('walrus', dict(outfit='robe', oc='#7a2a34', oc2='#e0b040')), 'pri': ('deer', dict(outfit='robe', oc='#e8dcc0', oc2='#e0b040'))}
T = 'sky:day:street:euro'
ROWS = [
    dict(bg=T, chars=['fr:shock:cheer'], fx=['sparkles'], shots='wcw'),
    dict(bg='map:rhine'),
    dict(bg=T, chars=['hus:worried:shrug', 'fr:tired:cheer'], bubble_char='hus', shots='wxw'),
    dict(bg=T, chars=['fr:tired:cheer', 'a:shock:cheer', 'b:worried:cheer'], shots='wcw'),
    dict(bg='sky:sunset:street:euro', chars=['a:tired:cheer', 'b:tired:cheer'], shots='wcxw'),
    dict(bg='room:8a7a6a:floor:shelf', chars=['doc:smug:chin'], shots='wcw'),
    dict(bg='room:8a6a4a:floor:columns', chars=['mus:grin:cheer', 'c:determined:down', 'a:tired:cheer'], props=[('notes', 800, 620, 1.2)], shots='wcw'),
    dict(bg=T, chars=['off:shout:point'], shots='wcw'),
    dict(bg='sky:day:grass:mountains', chars=['pri:smile:cheer', 'fr:tired:cover'], shots='wcxw'),
    dict(bg='sky:dusk:street:euro', chars=['fr:worried:cover'], shots='wcw'),
]
