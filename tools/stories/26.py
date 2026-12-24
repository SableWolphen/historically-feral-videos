MOOD = 'adventure'
CAST = {
    'hann': ('lion', dict(outfit='armor', oc2='#7a2a2a', scar=True, fur='#c9954a', hair='#6a3a1a')),
    'hy': ('hyena', dict(outfit='armor', oc2='#7a2a2a', hat='helmet', hc='#b8873a')),
    'jack': ('jackal', dict(outfit='tunic', oc='#7a2a2a', oc2='#6b4a2b', hat='helmet', hc='#b8873a')),
    'rom': ('wolf', dict(outfit='armor', oc2='#c62828', hat='roman')),
    'rom2': ('wolf', dict(outfit='armor', oc2='#c62828', hat='roman', fur='#a8a0a8')),
}
E = ('elephant', 540, 1200, 0.85, '#9aa0a8')
ROWS = [
    dict(bg='sky:snow:snow:snowmountains', quads=[('elephant', 400, 1250, 0.8, '#9aa0a8'), ('elephant', 850, 1300, 0.6, '#8a9098')], fx=['snow'], focus=(400, 1150), shots='pq'),
    dict(bg='map:continent', labels=[('Spain', 260, 1200), ('The Alps', 620, 760), ('Italy', 820, 1100)], route=((260, 1150), (820, 1000)), pin=(820, 1000)),
    dict(bg='sky:day:sand:hills', chars=['hann:determined:point', 'hy:happy:down'], quads=[('elephant', 540, 1100, 0.5, '#9aa0a8')]),
    dict(bg='sky:day:sea:hills', quads=[('elephant', 540, 1150, 0.8, '#9aa0a8')], props=[('raft', 540, 1450, 1.8)], focus=(540, 1100), shots='pq'),
    dict(bg='sky:snow:snow:snowmountains', chars=['jack:worried:down', 'hy:sad:down'], fx=['snow']),
    dict(bg='sky:snow:snow:snowmountains', chars=['jack:determined:hold', 'hy:shock:down'], props=[('fire', 540, 1450, 0.8, None, True), ('stone', 540, 1380, 1.0, 'broken', True)], animate=True),
    dict(bg='sky:day:grass:hills', chars=['rom:shock:down', 'rom2:shock:cover'], bubble_char='rom'),
    dict(bg='map:continent', labels=[('Cannae', 760, 1150), ('Italy', 760, 900)], pin=(760, 1080)),
    dict(bg='burst:gold', chars=['hann:smug:down'], quads=[('elephant', 880, 1400, 0.5, '#9aa0a8')]),
]
