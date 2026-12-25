STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 138
CAST = {'cop': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'ins': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'jud': ('walrus', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'thi': ('raccoon', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'sweater', 'trim': '#d03a44'}),
 'thi2': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'})}
MAPS = {1: (-72.0, 46.8, 9.0, [('Quebec City', -71.21, 46.81, 0), ('Montreal', -73.57, 45.5, 0), ('Saint-Louis-de-Blandford', -72.0, 46.25, 1)], None)}
ROWS = [
    {'bg': 'store', 'chars': ['thi:smug:point'], 'back': ['barrels'], 'shots': 'pwc'},
    {'bg': 'study', 'chars': ['ins:happy:point'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'night', 'chars': ['thi:determined:point', 'thi2:grin:down'], 'back': ['barrels'], 'shots': 'wcx'},
    {'bg': 'store', 'chars': ['thi2:laugh:cheer', 'thi:smug:shrug'], 'back': ['barrels'], 'shots': 'wxc'},
    {'bg': 'store', 'chars': ['ins:shock:cheer'], 'back': ['barrels'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['cop:shock:hold:paper'], 'shots': 'wcw'},
    {'bg': 'court', 'chars': ['jud:angry:point', 'thi:worried:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['thi:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
