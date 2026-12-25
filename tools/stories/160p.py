STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 126
CAST = {'bri': ('badger', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'fis': ('walrus', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'gen': ('lion', {'coat': '#6a7a5c', 'coatdk': '#20303c', 'hat': 'officer', 'scarf': False, 'trim': '#d0a040'}),
 'ice': ('husky', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'ice2': ('polar', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'officer', 'scarf': False, 'trim': '#f0b43c'}),
 'min': ('boar', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (-12.0, 60.0, 34.0, [('Iceland', -18.8, 64.9, 1), ('Britain', -2.5, 54.0, 0), ('Norway', 8.5, 61.0, 2)], None)}
ROWS = [
    {'bg': 'storm', 'back': ['ram'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'harbor', 'chars': ['fis:happy:hold:bucket', 'ice:angry:point'], 'shots': 'wcx'},
    {'bg': 'office', 'chars': ['min:smug:shrug'], 'shots': 'wcw'},
    {'bg': 'storm', 'chars': ['ice2:smug:hold:scissors'], 'back': ['gunboats'], 'shots': 'wcw'},
    {'bg': 'storm', 'chars': ['bri:angry:fist', 'ice2:angry:fist'], 'back': ['ram'], 'shots': 'wcx'},
    {'bg': 'office', 'chars': ['ice:determined:point', 'gen:shock:cover'], 'shots': 'wcx'},
    {'bg': 'curtain', 'chars': ['min:tired:hold:paper', 'ice:laugh:cheer'], 'fx': ['confetti'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['ice:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
