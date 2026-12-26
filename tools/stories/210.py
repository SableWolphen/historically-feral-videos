MOOD = 'playful'
CAST = {'cat': ('cat', dict(outfit='suit', oc='#2a2a44', hat='fedora' if False else 'fieldhat', hc='#2a2a38')), 'boss': ('bulldog', dict(outfit='suit', oc='#34487c', glasses=True)), 'vet': ('otter', dict(outfit='suit', oc='#e8ecf4')), 'm1': ('bear', dict(outfit='coat', oc='#8a5a44', oc2='#5a3a34', hat='furhat')), 'm2': ('badger', dict(outfit='coat', oc='#5a6a7a', oc2='#3a4454', hat='furhat'))}
ROWS = [
    dict(bg='sky:night:street:modern:moon', chars=['cat:smug:chin'], shots='wcw'),
    dict(bg='room:5a6478:floor:shelf', mood='night', chars=['boss:determined:point'], shots='wcw'),
    dict(bg='room:c8d4d8:floor:shelf', chars=['vet:determined:hold:scroll', 'cat:worried:down'], shots='wcxw'),
    dict(bg='room:c8d4d8:floor:window', chars=['cat:smug:shrug', 'boss:angry:fist'], bubble_char='cat', shots='wcxw'),
    dict(bg='sky:day:grass:trees', chars=['m1:neutral:point', 'm2:smug:chin'], shots='wcxw'),
    dict(bg='sky:day:street:modern', chars=['boss:happy:point', 'cat:tired:down'], bubble_char='boss', shots='wcxw'),
    dict(bg='sky:day:street:modern', chars=['cat:shock:cheer'], props=[('car', 800, 1360, .9, '#f2c23a')], shots='wcw'),
    dict(bg='room:e0b88a:floor:window,curtain', chars=['cat:happy:down', 'vet:smile:shrug'], shots='wcxw'),
    dict(bg='room:5a6478:floor:shelf', mood='night', chars=['boss:tired:hold:letter'], shots='wcw'),
    dict(bg='burst:gold', chars=['cat:smug:shrug'], shots='wcw'),
]
