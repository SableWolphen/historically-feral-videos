MOOD = 'playful'
CAST = {'geo': ('fox', dict(outfit='suit', oc='#3a3a44', hat='tophat', hc='#2f2a3e', acc=('mustache',), mustc='#2a2024')), 'pre': ('goat', dict(outfit='puritan', oc='#2a2a34')), 'cou': ('dog', dict(outfit='apron', oc='#6a5a8a', oc2='#a8845a', hat='fieldhat', hc='#b8935a')), 'dig': ('badger', dict(outfit='tunic', oc='#7a6a4a', hat='cap', hc='#5a4a3a')),
    'f1': ('rabbit', dict(outfit='dress', oc='#4a7a8a', hat='bonnet', hc='#f4efe4', lashes=True)), 'f2': ('bear', dict(outfit='suit', oc='#6a4a3a', hat='tophat')), 'pt': ('lion', dict(outfit='suit', oc='#8a2a3a', hat='tophat', hc='#8a2a3a'))}
F = 'sky:day:grass:hills'
ROWS = [
    dict(bg=F, chars=['geo:smug:chin'], props=[('giant', 540, 1600, .98, None, True)], shots='wcw'),
    dict(bg='room:8a7a5a:floor:window', chars=['pre:shout:point', 'geo:angry:shrug'], shots='wcxtw'),
    dict(bg='room:8a7a5a:floor:window', chars=['geo:smug:chin'], shots='wcw'),
    dict(bg='sky:day:sand:hills', chars=['geo:grin:point'], props=[('rock', 800, 1420, 1.4, None, True)], shots='wcw'),
    dict(bg='map:newyorkstate'),
    dict(bg=F, chars=['dig:shock:hold:shovel', 'cou:smug:down'], props=[('giant', 560, 1650, .8, None, True)], shots='wcw'),
    dict(bg='sky:day:street:euro', chars=['f1:shock:cover', 'f2:shock:point'], props=[('giant', 540, 1600, .95, None, True)], shots='wcxw'),
    dict(bg='burst:gold', chars=['geo:grin:hold:cash'], shots='wcw'),
    dict(bg='room:c98a5a:floor:curtain', chars=['pt:shout:cheer'], props=[('giant', 540, 1620, .92, None, True)], shots='wcw'),
    dict(bg='room:c8b8a0:floor:columns', props=[('giant', 540, 1250, .98)], shots='pp'),
]
