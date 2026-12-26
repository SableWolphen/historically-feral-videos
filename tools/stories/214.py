MOOD = 'dark'
CAST = {'k': ('deer', dict(outfit='robe', oc='#3a4aa0', oc2='#e8c040', hat='crown')), 'q': ('poodle', dict(outfit='dress', oc='#a83a5a', lashes=True)), 'n1': ('wolf', dict(outfit='armor', hat='helmet')), 'n2': ('bulldog', dict(outfit='armor', hat='helmet')), 'pope': ('owl', dict(outfit='robe', oc='#f4ecdc', oc2='#c8a030', hat='popecap')), 'doc': ('goat', dict(outfit='robe', oc='#3a3a4a', oc2='#8a8aa0', hat='cap', hc='#2a2a34')), 'pat': ('mouse', dict(outfit='tunic', oc='#7a6a9a'))}
T = 'room:6a5a7a:floor:columns,curtain'
ROWS = [
    dict(bg=T, mood='night', chars=['k:shock:cover'], props=[('cracks', 760, 640, .8)], bubble_char='k', shots='wcw'),
    dict(bg='room:b89a78:floor:columns', chars=['k:smile:down', 'q:happy:down'], shots='wcxw'),
    dict(bg='sky:day:grass:trees:sun', chars=['n1:shock:cover', 'k:shock:down'], shots='wcxw'),
    dict(bg='sky:red:grass:trees', chars=['k:shout:hold:sword', 'n2:shock:cover'], shots='wcxw'),
    dict(bg=T, mood='night', chars=['k:worried:shrug', 'q:sad:down'], bubble_char='k', shots='wcxw'),
    dict(bg='burst:blue', chars=['k:shock:cheer'], props=[('cracks', 540, 700, 1.4)], shots='wcw'),
    dict(bg='room:8a7a5a:floor:shelf', mood='night', chars=['pope:worried:hold:letter'], shots='wcw'),
    dict(bg='room:7a6a5a:floor:shelf', mood='night', chars=['pat:shock:cover', 'doc:worried:chin'], shots='wcxw'),
    dict(bg='room:8a9aa8:floor:window', chars=['doc:determined:point'], shots='wcw'),
    dict(bg=T, mood='night', chars=['k:sad:down'], shots='wcw'),
]
