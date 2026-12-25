STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 134
CAST = {'ach': ('wolf', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'scarf': 'suit', 'trim': '#d03a44'}),
 'dip': ('greyhound', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'}),
 'jud': ('walrus', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'mic': ('lion', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'roy': ('lion', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'officer', 'scarf': False, 'trim': '#f0c040'})}
MAPS = {1: (1.2, 51.9, 4.0, [('Sealand', 1.48, 51.9, 1), ('London', -0.12, 51.5, 0), ('England', 0.3, 52.4, 2)], None)}
ROWS = [
    {'bg': 'sea', 'chars': ['roy:smug:point'], 'back': ['fort'], 'shots': 'pwc'},
    {'bg': 'map'},
    {'bg': 'sea', 'chars': ['roy:determined:cheer'], 'back': ['fort'], 'shots': 'wcw'},
    {'bg': 'storm', 'chars': ['mic:angry:fist', 'roy:angry:point'], 'back': ['fort'], 'shots': 'wcx'},
    {'bg': 'court', 'chars': ['jud:worried:shrug', 'mic:smug:down'], 'shots': 'wcx'},
    {'bg': 'sea', 'chars': ['ach:smug:point'], 'back': ['fort'], 'shots': 'wcw'},
    {'bg': 'storm', 'chars': ['mic:determined:fist', 'ach:shock:cheer'], 'back': ['fort'], 'shots': 'wcx'},
    {'bg': 'sea', 'chars': ['dip:worried:down', 'roy:smug:hold:flagsea'], 'back': ['fort'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['mic:smug:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
