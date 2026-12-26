MOOD = 'playful'
CAST = {'lloyd': ('dog', dict(outfit='apron', oc='#4a6a9a', oc2='#b8c8d8', hat='fieldhat', hc='#c8a86a')), 'wife': ('retriever', dict(outfit='dress', oc='#8a4a5a', hairstyle='bun', lashes=True)), 'vet': ('owl', dict(outfit='suit', oc='#e8e8ee')), 'fan': ('raccoon', dict(outfit='suit', oc='#5a6a4a', hat='cap', hc='#4a4a3a')), 'fan2': ('rabbit', dict(outfit='dress', oc='#c88a4a', lashes=True))}
F = 'sky:day:grass:hills'; h = lambda **k: dict(k)
ROWS = [
    dict(bg=F, props=[('hchicken', 540, 1200, 1.5, h(gait=8))], shots='pp'),
    dict(bg='map:usa'),
    dict(bg=F, chars=['lloyd:shock:cheer'], props=[('axe', 180, 1580, .8, h(rot=1.4), True), ('hchicken', 850, 1430, .8, h(gait=9), True)], shots='wcw'),
    dict(bg='sky:sunset:grass:hills', chars=['lloyd:worried:chin'], props=[('hchicken', 820, 1420, .85, h(), True)], shots='wcw'),
    dict(bg='room:c8d0d4:floor:shelf', chars=['vet:shock:point'], props=[('hchicken', 820, 1420, .85, h(), True)], bubble_char='vet', shots='wcw'),
    dict(bg='room:8a6a4a:floor:window', chars=['lloyd:smile:down'], props=[('dropper', 830, 900, 1.1), ('hchicken', 780, 1430, .9, h(), True)], shots='wcw'),
    dict(bg='room:c98a5a:floor:curtain', chars=['fan:shock:point', 'fan2:laugh:cheer'], props=[('hchicken', 540, 1540, .85, h(gait=6), True)], shots='wcxw'),
    dict(bg='burst:gold', chars=['lloyd:grin:hold:cash'], props=[('hchicken', 830, 1400, .85, h(gait=5), True)], shots='wcw'),
    dict(bg='room:5a5a7a:floor:window', mood='night', chars=['lloyd:sad:cover', 'wife:sad:down'], shots='wcxw'),
    dict(bg=F, chars=['fan2:happy:cheer', 'fan:laugh:cheer'], props=[('hchicken', 540, 1500, .95, h(gait=9), True)], shots='wcxw'),
]
