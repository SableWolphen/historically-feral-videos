MOOD = 'playful'
CAST = {
    'peter': ('wolf', dict(outfit='military', oc='#2f6e49', oc2='#c62828', acc=('mustache',), fur='#8a8892', hairstyle='messy', hair='#3a3038')),
    'goat': ('goat', dict(outfit='robe', oc='#7a2a3a', oc2='#f1b53a', hat='furhat', hc='#5a4030', acc=('beard',), mustc='#f4f1ea')),
    'goat2': ('goat', dict(outfit='robe', oc='#2a3a6a', oc2='#f1b53a', hat='furhat', hc='#3a2a20', fur='#c9bfae')),
    'guard': ('bear', dict(outfit='military', oc='#2f6e49', oc2='#c62828', hat='cap', hc='#2f6e49')),
}
ROWS = [
    dict(bg='room:b8866a:floor:window,curtain', chars=['peter:grin:hold:razor', 'goat:shock:down']),
    dict(bg='map:continent', labels=[('Russia', 560, 760), ('Moscow', 560, 1150)], pin=(560, 1060)),
    dict(bg='sky:day:sea:euro', chars=['peter:happy:point'], props=[('ship', 760, 1140, 0.8)]),
    dict(bg='room:b8866a:floor:curtain,columns', chars=['peter:grin:hold:razor', 'goat:shock:cover', 'goat2:shock:down']),
    dict(bg='room:b8866a:floor:curtain', chars=['goat:sad:cover', 'goat2:angry:fist']),
    dict(bg='room:c9a27a:floor:window', chars=['peter:smug:hold:token'], props=[('coins', 540, 1500, 1.0, None, True)]),
    dict(bg='sky:day:street:euro', chars=['goat2:smug:hold:token', 'guard:neutral:down']),
    dict(bg='burst:gold', chars=['peter:smug:down']),
    dict(bg='sky:sunset:street:euro', chars=['goat:smug:hold:token'], shots='wc'),
]
