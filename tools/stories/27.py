MOOD = 'playful'
CAST = {
    'dio': ('dog', dict(outfit='tunic', oc='#9a8a6a', oc2='#5a4a3a', fur='#9a7a5a', hairstyle='messy', acc=('beard',))),
    'alex': ('lion', dict(outfit='armor', oc2='#3d7fd1', fur='#e0b56a', hair='#f1c25a')),
    'plato': ('goat', dict(outfit='toga', oc2='#3d7fd1', acc=('beard',))),
    'crowd': ('cat', dict(outfit='toga', oc2='#2f6e49', fur='#c9a27a')),
}
ROWS = [
    dict(bg='sky:day:street:roman', chars=['dio:smug:down', 'alex:shock:point'], props=[('jar', 300, 1300, 0.9)]),
    dict(bg='map:sea', labels=[('Athens', 700, 1250), ('Corinth', 420, 1100), ('Greece', 540, 1700)], pin=(700, 1180)),
    dict(bg='sky:day:street:roman', chars=['dio:happy:wave'], props=[('jar', 760, 1350, 1.0)]),
    dict(bg='sky:day:street:roman', chars=['dio:determined:hold:lamp', 'crowd:shock:down']),
    dict(bg='room:e8dcc8:floor:columns', chars=['plato:smug:point', 'dio:grin:cheer'], birds=[('turkey', 760, 1050, 0.45)]),
    dict(bg='sky:day:street:roman', chars=['alex:determined:down', 'crowd:shock:cheer']),
    dict(bg='sky:day:street:roman', chars=['alex:happy:shrug', 'dio:tired:down']),
    dict(bg='sky:day:street:roman', chars=['dio:smug:wave', 'alex:shock:down'], bubble_char='dio'),
    dict(bg='burst:gold', chars=['alex:laugh:down']),
]
