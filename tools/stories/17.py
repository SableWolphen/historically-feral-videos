MOOD = 'warm'
CAST = {
    'cub1': ('cheetah', dict(outfit='dress', oc='#3d7fd1', oc2='#f4f1ea', lashes=True, hairstyle='bun')),
    'cub2': ('lion', dict(outfit='dress', oc='#3d7fd1', oc2='#f4f1ea', lashes=True, fur='#e0b06a', hairstyle='curly', hair='#7a4a2a', mane=False)),
    'cub3': ('cheetah', dict(outfit='dress', oc='#3d7fd1', oc2='#f4f1ea', lashes=True, fur='#d9a858', hairstyle='long', hair='#2a2026')),
    'teacher': ('jackal', dict(outfit='dress', oc='#2f6e49', oc2='#f1b53a', lashes=True, fur='#c9a16a', hairstyle='bun', hair='#3e2f28')),
    'doc': ('elephant', dict(outfit='coat', oc='#f4f1ea', oc2='#3d7fd1', glasses=True, hairstyle=None)),
}
ROWS = [
    dict(bg='room:e8d6a8:floor:window', chars=['cub1:laugh:down', 'cub2:laugh:cheer', 'teacher:worried:down']),
    dict(bg='map:continent', labels=[('Lake Victoria', 540, 760), ('Tanganyika', 560, 1250)], pin=(600, 980)),
    dict(bg='room:e8d6a8:floor:window', chars=['cub1:laugh:down', 'cub2:happy:down', 'cub3:laugh:down']),
    dict(bg='room:e8d6a8:floor:window', chars=['cub3:sad:down', 'cub1:laugh:cheer', 'cub2:laugh:down']),
    dict(bg='sky:day:sand:hills:palms', chars=['cub1:sad:down', 'cub2:laugh:down'], props=[('house', 840, 1240, 0.8)]),
    dict(bg='map:continent', labels=[('Kashasha', 560, 900), ('Nshamba', 420, 1250)], pin=(560, 980)),
    dict(bg='room:f4f1ea:floor:window', chars=['doc:worried:hold:paper'], bubble_char='doc'),
    dict(bg='burst:green', chars=['doc:determined:point']),
    dict(bg='sky:sunset:grass:hills:palms', chars=['cub1:happy:down', 'cub2:laugh:down']),
]
