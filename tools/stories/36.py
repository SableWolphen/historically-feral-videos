MOOD = 'adventure'
CAST = {
    'teddy': ('moose', dict(outfit='coat', oc='#4a3a2a', oc2='#2a2638', glasses=True, acc=('mustache',), hairstyle='slick')),
    'aide': ('beaver', dict(outfit='suit', oc='#2a2638')),
    'aide2': ('beaver', dict(outfit='suit', oc='#3a3448', fur='#a8743c', glasses=True)),
    'crowd': ('dog', dict(outfit='coat', oc='#5a4a3a', hat='fieldhat', hc='#3a3020')),
    'doc': ('cat', dict(outfit='coat', oc='#f4f1ea', oc2='#3d7fd1', glasses=True)),
}
ROWS = [
    dict(bg='room:7a2a2a:floor:curtain', chars=['teddy:determined:hold:paper', 'crowd:shock:cheer']),
    dict(bg='map:continent', labels=[('Wisconsin', 540, 800), ('Milwaukee', 620, 1100)], pin=(620, 1020)),
    dict(bg='sky:night:street:modern', chars=['teddy:happy:wave', 'crowd:angry:point'], fx=['flash'], animate=True),
    dict(bg='plain:c9a27a:a8865a', props=[('speech', 510, 1080, 1.25)], shots='p'),
    dict(bg='sky:night:street:modern', chars=['teddy:determined:chin', 'aide:shock:down']),
    dict(bg='room:7a2a2a:floor:curtain', chars=['teddy:determined:hold:paper'], shots='wc'),
    dict(bg='room:7a2a2a:floor:curtain,clock', chars=['teddy:shout:point', 'aide:worried:shrug', 'aide2:worried:down']),
    dict(bg='room:e6e2d8:floor:window', chars=['doc:determined:hold:paper', 'teddy:smug:down']),
    dict(bg='burst:gold', chars=['teddy:grin:fist']),
]
