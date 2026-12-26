MOOD = 'mystery'
CAST = {
    'frank': ('rat', dict(outfit='prison', oc='#8a9aa8')),
    'john': ('coyote', dict(outfit='prison', oc='#8a9aa8')),
    'clar': ('coyote', dict(outfit='prison', oc='#8a9aa8', fur='#a8825a', hairstyle='messy')),
    'west': ('bear', dict(outfit='prison', oc='#8a9aa8')),
    'guard': ('bulldog', dict(outfit='uniform', oc='#2a3a5a', oc2='#2a3a5a', hat='police', hc='#2a3a5a')),
    'agent': ('dog', dict(outfit='suit', oc='#3a3a44', hat='fieldhat', hc='#3a3a44')),
    'mom': ('coyote', dict(outfit='dress', oc='#7a4a5a', hairstyle='bun', lashes=True)),
}
HR = dict(c='#8d8a92', k='rat'); HC = dict(c='#b9926a', k='coyote')
CELL = 'room:7a7a82:floor:stone'
ROWS = [
    dict(bg='sky:night:sea:noclouds', chars=['frank:determined:point', 'john:worried:down', 'clar:worried:down'], props=[('raft', 540, 1690, 2.2, None, True)], shots='wc'),
    dict(bg='map:bay'),
    dict(bg=CELL, chars=['frank:smug:chin', 'john:determined:down', 'clar:grin:fist'], props=[('vent', 540, 560, .85), ('spoon', 880, 1500, 1.0, None, True)], mood='night', shots='wcwxw'),
    dict(bg=CELL, props=[('dummy', 270, 1010, 1.25, HC), ('dummy', 800, 1010, 1.25, HC), ('dummy', 540, 1340, 1.5, HR, True)], mood='night', shots='ppp'),
    dict(bg=CELL, chars=['clar:happy:cheer', 'john:laugh:down'], props=[('coat', 540, 640, .9), ('concertina', 540, 1560, 1.15, None, True)], mood='night', shots='wxcw'),
    dict(bg='room:7a7a82:floor:bars', chars=['guard:smug:hold:lamp'], props=[('bed', 560, 1690, 1.05, HR, True)], mood='night', shots='wcw'),
    dict(bg=CELL, chars=['west:sad:cheer'], props=[('vent', 800, 620, .7)], mood='night', shots='wcwc'),
    dict(bg='sky:night:sea:noclouds', chars=['john:determined:down', 'frank:worried:point'], props=[('raft', 540, 1690, 2.1, None, True)], shots='wtw'),
    dict(bg='room:7a7a82:floor:bars', chars=['guard:shock:cheer'], props=[('bed', 560, 1690, 1.05, dict(HR, fall=1.9), True)], shots='ww'),
    dict(bg='sky:day:sea', props=[('island', 800, 1150, .5), ('paddle', 300, 1300, .9, None, True), ('wallet', 760, 1430, 1.1, None, True)], shots='pp'),
    dict(bg='room:6a5a4a:floor:window', chars=['agent:neutral:shrug', 'mom:smile:hold:letter'], shots='wcxxw'),
    dict(bg='sky:dusk:sea', props=[('island', 540, 1230, 1.0), ('raft', 800, 1500, .8, None, True)], shots='pp'),
]
