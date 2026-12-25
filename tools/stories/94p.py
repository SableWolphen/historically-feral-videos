STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 130
CAST = {'cap': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'div': ('otter', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'gre': ('lion', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sci': ('husky', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sta': ('goat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'})}
MAPS = {1: (23.2, 37.2, 9.0, [('Antikythera', 23.3, 35.86, 1), ('Athens', 23.73, 37.98, 0), ('Greece', 21.9, 39.3, 2)], None)}
ROWS = [
    {'bg': 'deep', 'chars': ['div:shock:point'], 'back': ['galleydeep'], 'fx': ['motes'], 'shots': 'pwc'},
    {'bg': 'map'},
    {'bg': 'harbor', 'chars': ['cap:happy:hold:gold', 'div:happy:cheer'], 'shots': 'wcx'},
    {'bg': 'hall', 'chars': ['sta:shock:point'], 'shots': 'wcw'},
    {'bg': 'lab', 'back': ['gears'], 'shots': 'pp'},
    {'bg': 'night', 'chars': ['gre:happy:point'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:shock:cheer'], 'back': ['gears'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['sci:worried:shrug'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['sci:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
