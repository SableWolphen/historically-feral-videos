MOOD = 'serious'
Y = dict(outfit='suit', oc='#6a6a5a')
CAST = {'yam': ('shiba', dict(Y, hat='cap', hc='#5a5a4a')), 'yb': ('shiba', dict(outfit='tunic', oc='#e8e2d4', oc2='#e8e2d4', hat='bandage')), 'boss': ('bear', dict(outfit='suit', oc='#4a4a54', glasses=True)), 'wife': ('fox', dict(outfit='dress', oc='#6a7a8a', hairstyle='bun', lashes=True)), 'old': ('shiba', dict(outfit='suit', oc='#3a3a44', glasses=True, fur='#c8beb0', light='#f0ebe2'))}
ROWS = [
    dict(bg='sky:dusk:street:asia', chars=['yb:sad:down'], shots='wcw'),
    dict(bg='map:japan'),
    dict(bg='sky:day:street:asia', chars=['yam:neutral:down'], shots='wcw'),
    dict(bg='sky:red:mud', chars=['yb:worried:cover'], props=[('smoke', 260, 900, 1.3), ('smoke', 800, 860, 1.5)], shots='wcw'),
    dict(bg='sky:sunset:grass:hills', props=[('train', 540, 1240, .9)], shots='pp'),
    dict(bg='room:a89a84:floor:window', chars=['yb:worried:shrug', 'boss:angry:down'], shots='wcxw'),
    dict(bg='room:f4ecd8:floor:window', chars=['yb:shock:cover'], fx=['flash'], shots='wcw'),
    dict(bg='sky:dusk:grass:hills', chars=['yb:sad:down', 'wife:sad:hold:baby'], shots='wcxw'),
    dict(bg='room:8a8a9a:floor:curtain', chars=['old:determined:hold:mic'], shots='wcw'),
    dict(bg='sky:dusk:sea', props=[('lantern', 540, 1360, 1.5), ('lantern', 230, 1240, .8), ('lantern', 860, 1220, .7)], shots='pp'),
]
