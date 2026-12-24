MOOD = 'warm'
CAST = {
    'stubby': ('terrier', dict(outfit='uniform', oc='#6b6a3f', oc2='#4a3a2a', acc=('medals',), hairstyle=None, ears='pointy')),
    'conroy': ('retriever', dict(outfit='military', oc='#6b6a3f', oc2='#4a3a2a', hat='brodie', hc='#5a6a3f', hairstyle='tuft')),
    'officer': ('bulldog', dict(outfit='military', oc='#5a5a3a', oc2='#3a2a22', hat='police', hc='#5a5a3a', acc=('mustache',))),
    'pres': ('bear', dict(outfit='suit', oc='#2a2638', hairstyle='slick', glasses=True)),
}
ROWS = [
    dict(bg='burst:gold', chars=['stubby:happy:wave'], shots='wc'),
    dict(bg='sky:day:grass:euro:trees', chars=['conroy:happy:wave', 'stubby:happy:down']),
    dict(bg='sky:sunset:sea', chars=['conroy:smug:hold', 'stubby:happy:down'], props=[('ship', 540, 1180, 1.2)]),
    dict(bg='room:7a6a4a:floor:window', chars=['officer:angry:point', 'stubby:happy:wave'], bubble_char='officer'),
    dict(bg='sky:night:mud', chars=['stubby:shout:point', 'conroy:sleep:down'], props=[('trench', 540, 1250, 1.0)], fx=['dark']),
    dict(bg='sky:day:mud:hills', chars=['stubby:determined:fist', 'conroy:shock:down']),
    dict(bg='sky:day:street:euro', chars=['stubby:happy:wave', 'pres:happy:wave', 'conroy:happy:cheer']),
    dict(bg='burst:gold', chars=['stubby:smug:down']),
    dict(bg='room:e8e2d6:floor:columns', chars=['stubby:happy:down'], shots='wc'),
]
