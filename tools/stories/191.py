MOOD = 'adventure'
CAST = {
    'kha': ('panther', dict(outfit='robe', oc='#7a2a3a', oc2='#e0b040', hat='turban', hc='#f4efe4')),
    'adm': ('walrus', dict(outfit='uniform', oc='#1f2a44', oc2='#1f2a44', hat='bicorne')),
    'sup': ('goat', dict(outfit='robe', oc='#3a6a5a', oc2='#e0b040', hat='turban', hc='#e8d8b0')),
}
ROWS = [
    dict(bg='sky:day:sea', props=[('palace', 540, 1300, 1.0, 'hit')], shots='pp'),
    dict(bg='map:africa'),
    dict(bg='sky:day:street:roman', chars=['kha:smug:point'], bubble_char='kha', shots='wcw'),
    dict(bg='sky:day:sea', chars=['adm:angry:point'], props=[('ship', 850, 1130, .6, 'steam')], shots='wcw'),
    dict(bg='sky:day:street:roman', chars=['kha:grin:cheer', 'sup:worried:down'], shots='wcxw'),
    dict(bg='sky:day:sea', props=[('palace', 560, 1230, .92, 'hit'), ('ship', 300, 1560, .62, 'steam', True)], shots='pp'),
    dict(bg='sky:day:sea', chars=['adm:smug:chin'], props=[('ship', 840, 1290, .55, 'steam')], shots='wcw'),
    dict(bg='sky:dusk:sea', props=[('palace', 540, 1230, .8), ('smoke', 400, 900, 1.2), ('smoke', 700, 860, 1.0)], shots='pp'),
    dict(bg='sky:night:street:euro', chars=['kha:worried:cover'], shots='wcw'),
    dict(bg='room:8a6a5a:floor:window', chars=['sup:shock:hold:scroll'], shots='wcw'),
]
