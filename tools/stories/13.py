MOOD = 'mystery'
CAST = {
    'welles': ('lab', dict(outfit='suit', oc='#2a2638', hairstyle='slick')),
    'mom': ('cat', dict(outfit='dress', oc='#b0607a', fur='#c9b8a8', lashes=True, hairstyle='bun')),
    'dad': ('cat', dict(outfit='sweater', oc='#6b4a33', fur='#8a7a6a', glasses=True)),
    'rep': ('dog', dict(outfit='coat', oc='#7a6a5a', hat='fieldhat', hc='#5a4a3a')),
    'editor': ('bulldog', dict(outfit='suit', oc='#4a4a52', oc2='#c62828', glasses=True)),
    'owl': ('owl', dict(outfit='coat', oc='#3a4a3a', glasses=True, hairstyle=None)),
}
ROWS = [
    dict(bg='room:8a7a6a:floor:window', chars=['mom:shock:down', 'dad:shock:point'], props=[('radio', 540, 1640, 1.0, None, True)], mood='night'),
    dict(bg='room:5a5a6a:floor:onair', chars=['welles:determined:hold:mic'], shots='wc'),
    dict(bg='sky:night:grass:noclouds', chars=['rep:shock:hold:mic'], props=[('crater', 540, 1240, 1.2), ('tripod', 850, 1120, 1.0)], animate=True),
    dict(bg='sky:day:street:modern', chars=['dad:shock:down', 'mom:shock:cheer', 'rep:worried:down'], props=[('paper', 540, 500, 1.4)]),
    dict(bg='speed:2a2638', chars=['dad:shock:cheer', 'mom:shock:cheer'], shots='w'),
    dict(bg='room:8a7a6a:floor:window', chars=['dad:laugh:down', 'mom:happy:down'], props=[('radio', 540, 1640, 1.0, None, True)]),
    dict(bg='room:6a5a4a:floor:shelf', chars=['editor:angry:hold:newspaper'], props=[('radio', 880, 1240, 0.8)]),
    dict(bg='burst:red', chars=['editor:shock:down']),
    dict(bg='room:5a5a6a:floor:onair', chars=['welles:smug:wave'], shots='wc'),
]
