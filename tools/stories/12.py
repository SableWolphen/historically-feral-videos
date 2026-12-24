MOOD = 'playful'
CAST = {
    'locke': ('raccoon', dict(outfit='coat', oc='#3a2a3a', oc2='#c62828', hat='tophat', hairstyle='slick')),
    'reader': ('dog', dict(outfit='coat', oc='#5a4a3a', hat='tophat', hc='#2a2026')),
    'lady': ('cat', dict(outfit='dress', oc='#6b8ab8', hat='bonnet', hc='#f2d7e0', lashes=True, fur='#d9b48c')),
    'herschel': ('owl', dict(outfit='coat', oc='#2a3a4a', oc2='#f4f1ea', glasses=True, hairstyle=None)),
    'bat': ('fox', dict(outfit='none', fur='#6a5a7a', light='#b8a8c8', hair='#4a3a5a', ears='tall', eye='#f2b632', acc=('wings',))),
}
ROWS = [
    dict(bg='sky:night:street:moon', chars=['reader:shock:point', 'lady:shock:down'], props=[('telescope', 540, 1180, 1.0)]),
    dict(bg='sky:day:street:euro', chars=['locke:smug:hold:newspaper'], shots='wc'),
    dict(bg='sky:night:grass:trees', chars=['reader:shock:down'], props=[('moon', 790, 470, 1.5)]),
    dict(bg='sky:night:grass:trees', chars=['bat:happy:wave', 'bat:grin:cheer'], props=[('moon', 800, 330, 0.8)]),
    dict(bg='sky:day:street:euro', chars=['reader:grin:hold:newspaper', 'lady:happy:hold:newspaper', 'locke:smug:hold:coin']),
    dict(bg='room:c9b28a:floor:window', chars=['herschel:shock:hold:newspaper'], bubble_char='herschel'),
    dict(bg='sky:sunset:street:euro', chars=['locke:smug:chin', 'reader:shock:down']),
    dict(bg='burst:gold', chars=['locke:grin:hold:newspaper']),
    dict(bg='sky:night:grass:noclouds', props=[('moon', 540, 700, 2.2)], chars=['bat:happy:wave'], shots='pw'),
]
