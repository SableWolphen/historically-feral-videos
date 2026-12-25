STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 122
CAST = {'bos': ('boar', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'mon': ('monkey', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'}),
 'nel': ('fox', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'off': ('walrus', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'riv': ('poodle', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'suit', 'trim': '#f0b43c'}),
 'ver': ('badger', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {5: (0.0, 20.0, 300.0, [('New York', -74.0, 40.7, 1), ('London', 0.0, 51.5, 0), ('Singapore', 103.8, 1.35, 0), ('Hong Kong', 114.2, 22.3, 0), ('San Francisco', -122.4, 37.8, 0)], None)}
ROWS = [
    {'bg': 'harbor', 'chars': ['nel:determined:cheer'], 'back': ['steamer'], 'shots': 'wcw'},
    {'bg': 'oldoffice', 'chars': ['nel:determined:point', 'bos:laugh:shrug'], 'shots': 'wcx'},
    {'bg': 'oldoffice', 'chars': ['bos:angry:point', 'nel:angry:down'], 'shots': 'wcx'},
    {'bg': 'harbor', 'chars': ['nel:smug:hold:gift'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['ver:happy:cheer', 'nel:happy:down'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'harbor', 'chars': ['off:worried:point', 'nel:shock:down'], 'shots': 'wcx'},
    {'bg': 'train', 'chars': ['nel:determined:point', 'mon:laugh:cheer'], 'back': ['loco'], 'shots': 'wcxw'},
    {'bg': 'gold', 'chars': ['nel:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
