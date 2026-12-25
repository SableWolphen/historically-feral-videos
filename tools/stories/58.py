MOOD = 'playful'
U = dict(outfit='military', oc='#7a8494', oc2='#f4f1ea', hat='shako')
CAST = {
    'rac': ('raccoon', dict(U)), 'fox': ('fox', dict(U)), 'squ': ('squirrel', dict(U)),
    'thay': ('goat', dict(outfit='military', oc='#2a3a6a', oc2='#f1b53a', glasses=True)),
    'cap': ('badger', dict(outfit='military', oc='#2a3a6a', oc2='#f1b53a', hat='bicorne', hc='#23232e')),
    'dav': ('weasel', dict(U)),
}
ROWS = [
    dict(bg='room:8a6a5a:floor:fireplace', mood='night', chars=['rac:laugh:hold:mug', 'fox:shock:hold:mug'], props=[('brokenwindow', 230, 900, .9)], shots='wcx'),
    dict(bg='map:usa'),
    dict(bg='room:b8a890:floor:window,curtain', chars=['thay:angry:hold:scroll'], shots='wc'),
    dict(bg='sky:night:sea:hills:moon:noclouds', chars=['fox:smug:point', 'rac:grin:hold:mug'], props=[('barrel', 540, 1290, .8), ('barrel', 700, 1300, .7)], fx=['snow'], shots='wcx'),
    dict(bg='room:8a6a5a:floor:fireplace', mood='night', chars=['cap:angry:point', 'squ:worried:hold:mug', 'rac:gag:hold:mug'], shots='cwx'),
    dict(bg='room:7a6a6a:floor:window', mood='night', chars=['dav:shock:cheer', 'cap:angry:fist'], bubble_char='dav', shots='wcx'),
    dict(bg='room:7a5a5a:floor:clock', mood='night', chars=['squ:angry:fist', 'fox:laugh:cheer'], props=[('brokenwindow', 540, 920, 1.1)], shots='wcwx'),
    dict(bg='sky:sunset:snow:pines', chars=['rac:tired:down', 'squ:sad:down', 'fox:worried:shrug'], shots='wcx'),
    dict(bg='burst:gold', chars=['dav:smug:hold:mug'], shots='ww', lower=170),
]
