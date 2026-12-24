MOOD = 'adventure'
CAST = {
    'shack': ('husky', dict(outfit='sweater', oc='#e8e0d0', acc=('scarf',), oc2='#2f4a6a', hairstyle='slick')),
    'crew': ('bear', dict(outfit='sweater', oc='#8a3a2a', hat='furhat', hc='#5a4a3a')),
    'crew2': ('retriever', dict(outfit='parka', oc='#3a4a6a', hat='hood', hc='#3a4a6a')),
    'whaler': ('otter', dict(outfit='apron', oc='#5a5a5a', hat='cap', hc='#3a3a3a')),
}
ROWS = [
    dict(bg='sky:snow:ice', props=[('ship', 540, 1150, 1.2, '#d9cfc0'), ('iceblock', 230, 1320, 1.1), ('iceblock', 860, 1330, 1.0)], shots='p'),
    dict(bg='map:continent', labels=[('Antarctica', 540, 960), ('Weddell Sea', 540, 420)], pin=(540, 560)),
    dict(bg='sky:snow:ice:noclouds', chars=['crew:happy:cheer', 'shack:smile:down'], props=[('ship', 540, 1080, 0.8, '#d9cfc0')]),
    dict(bg='sky:night:ice', props=[('ship', 540, 1210, 1.1, '#d9cfc0'), ('iceblock', 540, 1350, 1.4)], chars=['shack:sad:down'], shots='pw'),
    dict(bg='sky:storm:sea', props=[('lifeboat', 540, 1250, 1.3), ('island', 540, 1100, 1.6)], shots='pp'),
    dict(bg='sky:storm:sea', chars=['shack:determined:fist', 'crew2:worried:down'], props=[('lifeboat', 540, 1560, 1.6, None, True)]),
    dict(bg='sky:snow:snow:snowmountains', chars=['shack:tired:down', 'whaler:shock:down'], bubble_char='whaler'),
    dict(bg='burst:blue', chars=['shack:happy:cheer', 'crew:happy:cheer', 'crew2:happy:cheer']),
    dict(bg='plain:1a2a4a:0a1020', props=[('ship', 540, 1210, 1.1, '#d9cfc0'), ('rock', 220, 1420, 1.2), ('rock', 880, 1440, 1.0)], shots='pp', fx=['dark']),
]
