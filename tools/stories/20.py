MOOD = 'adventure'
CAST = {
    'ching': ('panther', dict(outfit='robe', oc='#b8323a', oc2='#f1b53a', hat='captain', hc='#2a2026', lashes=True, hairstyle='bun', hair='#1b181f')),
    'tiger': ('tiger', dict(outfit='tunic', oc='#3a4a6a', oc2='#b8323a', hat='bandana', hc='#b8323a')),
    'pirate': ('wolf', dict(outfit='tunic', oc='#6b5a3a', oc2='#b8323a', hat='bandana', hc='#2f6e49')),
    'gov': ('goat', dict(outfit='robe', oc='#2a3a6a', oc2='#f1b53a', hat='cap', hc='#1c1518', acc=('beard',))),
}
ROWS = [
    dict(bg='sky:day:sea', chars=['ching:smug:point'], props=[('junk', 260, 1220, 0.7), ('junk', 830, 1200, 0.6), ('junk', 540, 1140, 0.5)], shots='wcw'),
    dict(bg='map:sea', labels=[('China', 540, 300), ('South China Sea', 540, 900)], pin=(540, 520)),
    dict(bg='sky:sunset:sea', chars=['ching:sad:hold', 'pirate:sad:down']),
    dict(bg='sky:day:sea', props=[('junk', 200, 1100, 0.5), ('junk', 520, 1080, 0.45), ('junk', 850, 1100, 0.5), ('junk', 360, 1300, 0.7), ('junk', 760, 1320, 0.7)], shots='pp'),
    dict(bg='sky:day:sea', chars=['ching:determined:hold:scroll', 'pirate:worried:down', 'tiger:worried:down']),
    dict(bg='sky:storm:sea', props=[('junk', 300, 1220, 0.7), ('ship', 800, 1220, 0.6), ('smoke', 640, 1100, 0.7)], fx=['flash'], animate=True, shots='pp'),
    dict(bg='room:c98a5a:floor:curtain,columns', chars=['ching:determined:down', 'gov:worried:hold:scroll']),
    dict(bg='burst:gold', chars=['ching:smug:down', 'tiger:happy:cheer']),
    dict(bg='room:c98a5a:floor:window', chars=['ching:happy:hold:glass'], shots='wc'),
]
