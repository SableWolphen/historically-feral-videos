MOOD = 'playful'
U = dict(outfit='uniform', oc='#3a4a6a', oc2='#c8a840', hat='captain')
CAST = {'wil': ('raccoon', dict(outfit='tunic', oc='#6a5a4a', hat='cap', hc='#4a4038', acc=('mustache',))), 'cap': ('raccoon', dict(U, acc=('mustache',))), 's1': ('dog', dict(outfit='uniform', oc='#4a5a4a', oc2='#8a9a6a', hat='helmet')), 's2': ('husky', dict(outfit='uniform', oc='#4a5a4a', oc2='#8a9a6a', hat='helmet')), 'may': ('boar', dict(outfit='suit', oc='#7a3a4a', acc=('mustache',))), 'shop': ('sheep', dict(outfit='apron', oc='#a87a4a')), 'r': ('rabbit', dict(outfit='dress', oc='#5a8ab0', lashes=True)), 'emp': ('lion', dict(outfit='uniform', oc='#8a2a34', oc2='#e8c040', hat='crown'))}
T = 'sky:day:street:euro'; H = 'room:a88a6a:floor:window,shelf'
ROWS = [
    dict(bg=T, chars=['cap:shout:point'], shots='wcw'),
    dict(bg='room:7a6a5a:floor:shelf', mood='night', chars=['wil:smug:chin'], shots='wcw'),
    dict(bg=T, chars=['s1:neutral:down', 's2:neutral:down'], shots='wcxw'),
    dict(bg='room:b8946a:floor:shelf', chars=['wil:happy:hold:gift', 'shop:happy:down'], shots='wcxw'),
    dict(bg=T, chars=['cap:shout:point', 's1:shock:down', 's2:shock:down'], bubble_char='cap', shots='wcxw'),
    dict(bg='sky:day:grass:hills', props=[('train', 540, 1290, 1.05)], shots='pp'),
    dict(bg=H, chars=['cap:angry:point', 'may:shock:cheer'], bubble_char='cap', shots='wcxw'),
    dict(bg=H, chars=['cap:grin:hold:cash', 's1:neutral:down'], shots='wcxw'),
    dict(bg=T, chars=['r:laugh:cheer', 'may:angry:fist'], shots='wcxw'),
    dict(bg='burst:gold', chars=['emp:laugh:point', 'cap:smug:cheer'], shots='wcxw'),
]
