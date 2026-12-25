STYLE = 'painted'
MOOD = 'playful'
G = dict(coat='#7a86a8', coatdk='#2f2a5e')
O = dict(coat='#34508c', coatdk='#141a4a', trim='#e8b83c', scarf=False)
CAST = {
    'rac': ('wolf', dict(G, hat='santa')), 'fox': ('fox', dict(G, hat='shako', trim='#2f8a5a')), 'squ': ('squirrel', dict(G, trim='#e8a030')),
    'thay': ('goat', dict(O, glasses=True)), 'cap': ('badger', dict(O, hat='bicorne')), 'dav': ('weasel', dict(G, hat='shako', trim='#7a4ab8')),
}
ROWS = [
    dict(bg='hearth', chars=['rac:laugh:hold:mug', 'fox:shock:hold:mug'], fx=['embers', 'glass'], shots='wcx'),
    dict(bg='map:usa'),
    dict(bg='study', chars=['thay:angry:hold:scroll'], fx=['motes'], shots='wc'),
    dict(bg='river', chars=['fox:smug:point', 'rac:grin:hold:mug'], fx=['snow'], shots='wcx'),
    dict(bg='hearth', chars=['cap:angry:point', 'squ:worried:hold:mug', 'rac:gag:hold:mug'], fx=['embers'], shots='cwx'),
    dict(bg='barracks', chars=['dav:shock:cheer', 'cap:angry:fist'], bubble_char='dav', fx=['motes'], shots='wcx'),
    dict(bg='broken', chars=['squ:angry:fist', 'fox:laugh:cheer'], fx=['glass', 'snow'], shots='wcwx'),
    dict(bg='dawn', chars=['rac:tired:down', 'squ:sad:down', 'fox:worried:shrug'], fx=['snow'], shots='wcx'),
    dict(bg='gold', chars=['dav:smug:hold:mug'], fx=['motes'], shots='wcw', lower=150),
]
