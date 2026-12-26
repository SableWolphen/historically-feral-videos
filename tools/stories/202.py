MOOD = 'adventure'
CAST = {'jc': ('wolf', dict(outfit='toga', oc='#fbf6ea', oc2='#8a2a4a')), 'jc2': ('wolf', dict(outfit='toga', oc='#fbf6ea', oc2='#8a2a4a', hat='laurel')), 'p1': ('raccoon', dict(outfit='stripes', oc='#8a3a3a', oc2='#f4efe4', hat='bandana', hc='#c8323a', acc=('eyepatch',))), 'p2': ('hyena', dict(outfit='tunic', oc='#4a5a4a', hat='bandana', hc='#3a5a8a')), 'p3': ('boar', dict(outfit='tunic', oc='#7a5a3a', hat='bandana', hc='#5a4a6a'))}
B = 'sky:day:sand:hills'; N = 'sky:sunset:sand:hills'
ROWS = [
    dict(bg='sky:day:sea', chars=['jc:smug:shrug', 'p1:shock:down'], shots='wcxw'),
    dict(bg='map:aegean'),
    dict(bg=B, chars=['jc:angry:point', 'p1:shock:down'], bubble_char='jc', shots='wcw'),
    dict(bg='sky:day:sea', props=[('galley', 540, 1190, 1.05)], shots='pp'),
    dict(bg='sky:night:sand:hills', chars=['jc:angry:point', 'p2:shock:down'], bubble_char='jc', shots='wcxw'),
    dict(bg=N, chars=['jc:smug:hold:scroll', 'p2:tired:down', 'p3:sleep:down'], shots='wcw'),
    dict(bg=N, chars=['p1:laugh:cheer', 'p3:laugh:point'], shots='wcxtw'),
    dict(bg='sky:sunset:sea', chars=['jc:determined:point'], props=[('galley', 860, 1190, .5), ('galley', 170, 1170, .4)], shots='wcw'),
    dict(bg=B, chars=['p1:shock:cheer', 'p2:worried:cover'], shots='wcxw'),
    dict(bg='burst:gold', chars=['jc2:smug:chin'], shots='wcw'),
]
