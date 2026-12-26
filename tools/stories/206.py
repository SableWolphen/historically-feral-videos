MOOD = 'playful'
CAST = {'st': ('bulldog', dict(outfit='robe', oc='#fbf3e0', oc2='#c8323a', hat='popecap')), 'dea': ('rabbit', dict(outfit='robe', oc='#5a4a3a', oc2='#c8b890')), 'new': ('deer', dict(outfit='robe', oc='#fbf3e0', oc2='#e0a83a', hat='popecap')), 'r1': ('wolf', dict(outfit='tunic', oc='#7a4a3a')), 'r2': ('goat', dict(outfit='tunic', oc='#4a6a5a')), 'r3': ('fox', dict(outfit='tunic', oc='#8a7a3a'))}
C = 'room:c9b8a0:floor:columns'
ROWS = [
    dict(bg=C, props=[('deadpope', 540, 1180, 1.35)], shots='pp'),
    dict(bg='map:rome'),
    dict(bg=C, chars=['st:angry:point'], shots='wcw'),
    dict(bg=C, chars=['st:smug:chin'], props=[('deadpope', 810, 1230, .85)], shots='wcw'),
    dict(bg=C, chars=['dea:worried:shrug'], props=[('deadpope', 810, 1200, .9)], shots='wcw'),
    dict(bg=C, chars=['st:shout:fist'], props=[('deadpope', 820, 1230, .8)], shots='wcw'),
    dict(bg='burst:red', props=[('deadpope', 540, 1230, 1.3, dict(tilt=.22))], shots='pp'),
    dict(bg='sky:night:sea', props=[('popehat', 540, 1330, 1.6)], shots='pp'),
    dict(bg='sky:sunset:street:roman', chars=['r1:angry:fist', 'r2:shout:cheer', 'r3:angry:point'], shots='wcw'),
    dict(bg=C, chars=['new:smile:cheer'], shots='wcw'),
]
