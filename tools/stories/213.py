MOOD = 'playful'
CAST = {'jul': ('boar', dict(outfit='toga', oc='#fbf3e0', oc2='#c8a030')), 'per': ('goat', dict(outfit='toga', oc='#f0e4d0', oc2='#7a3a9a', hat='laurel', acc=('beard',))), 'g1': ('wolf', dict(outfit='armor', hat='roman')), 'g2': ('bulldog', dict(outfit='armor', hat='roman')), 'riv': ('sheep', dict(outfit='toga', oc='#e0e8d8', oc2='#4a8a6a')), 'r1': ('fox', dict(outfit='tunic', oc='#8a7a3a')), 'r2': ('rabbit', dict(outfit='tunic', oc='#7a4a5a')), 'gen': ('lion', dict(outfit='armor', hat='roman'))}
S = 'sky:day:street:roman'; C = 'room:c9b8a0:floor:columns'
ROWS = [
    dict(bg=S, chars=['g1:shout:cheer'], props=[('sign', 790, 1050, .95, dict(txt='ROMAN/EMPIRE'), True)], shots='wcw'),
    dict(bg=C, chars=['per:worried:shrug', 'g1:angry:down'], shots='wcxw'),
    dict(bg=C, chars=['g1:shock:shrug', 'g2:worried:chin'], shots='wcxw'),
    dict(bg=S, chars=['g2:grin:point', 'g1:laugh:cheer'], bubble_char='g2', shots='wcxw'),
    dict(bg=S, chars=['jul:shout:cheer'], shots='wcw'),
    dict(bg=C, chars=['riv:happy:hold:cash', 'g1:smug:chin'], shots='wcxw'),
    dict(bg='burst:gold', chars=['jul:laugh:cheer', 'g2:happy:cheer'], shots='wcxw'),
    dict(bg=S, chars=['r1:angry:fist', 'r2:shout:point', 'jul:worried:cover'], shots='wcxw'),
    dict(bg='sky:red:street:roman', chars=['gen:angry:point', 'jul:shock:cheer'], shots='wcxw'),
    dict(bg=C, chars=['jul:sad:shrug'], shots='wcw'),
]
