STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 124
CAST = {'boss': ('walrus', {'coat': '#3c3a5c', 'coatdk': '#121030', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#d03a44'}),
 'jack': ('monkey', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'officer', 'scarf': False, 'trim': '#f0b43c'}),
 'lady': ('greyhound', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'suit', 'trim': '#f0b43c'}),
 'wide': ('shiba', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': False, 'trim': '#e0a840'})}
MAPS = {1: (25.0, -31.5, 17.0, [('Uitenhage', 25.4, -33.77, 1), ('Cape Town', 18.42, -33.92, 0), ('South Africa', 23.5, -29.6, 2)], None)}
ROWS = [
    {'bg': 'train', 'chars': ['jack:happy:cheer'], 'back': ['loco'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'train', 'chars': ['wide:tired:down'], 'shots': 'wcw'},
    {'bg': 'sunny', 'chars': ['jack:determined:point', 'wide:happy:down'], 'shots': 'wxcw'},
    {'bg': 'train', 'chars': ['lady:shock:cover', 'jack:grin:cheer'], 'shots': 'wxc'},
    {'bg': 'oldoffice', 'chars': ['boss:angry:point', 'jack:smug:down'], 'shots': 'wcx'},
    {'bg': 'train', 'chars': ['jack:happy:hold:mug', 'wide:laugh:hold:mug'], 'back': ['loco'], 'shots': 'wcx'},
    {'bg': 'sunset', 'chars': ['jack:neutral:down'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['jack:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
