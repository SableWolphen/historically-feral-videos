STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 126
CAST = {'bro': ('badger', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'scarf': 'suit', 'trim': '#d03a44'}),
 'but': ('walrus', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'jud': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'law': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'suit', 'trim': '#fff0d8'}),
 'mum': ('hare', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'rog': ('greyhound', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {3: (60.0, 0.0, 190.0, [('Lost at sea', -38.0, -20.0, 0), ('Wagga Wagga', 147.4, -35.1, 1), ('Paris', 2.35, 48.86, 0), ('Australia', 134.0, -25.0, 2), ('Africa', 20.0, 8.0, 2)], None)}
ROWS = [
    {'bg': 'home', 'chars': ['but:smug:cheer', 'mum:shock:cover'], 'shots': 'wcx'},
    {'bg': 'storm', 'chars': ['rog:sad:down'], 'back': ['ship'], 'fx': ['rain'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['mum:sad:hold:letter'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'street', 'chars': ['rog:neutral:down', 'but:grin:shrug'], 'shots': 'wcxw'},
    {'bg': 'home', 'chars': ['mum:happy:cheer', 'bro:angry:point'], 'shots': 'wcx'},
    {'bg': 'court', 'chars': ['jud:tired:down', 'law:determined:point'], 'fx': ['papers'], 'shots': 'wcxw'},
    {'bg': 'court', 'chars': ['jud:angry:point', 'but:shock:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['but:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
