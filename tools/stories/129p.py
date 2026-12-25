STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 138
CAST = {'ann': ('rabbit', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'col': ('greyhound', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'tricorn', 'scarf': 'suit', 'trim': '#f0c040'}),
 'fis': ('otter', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'hel': ('husky', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'lei': ('wolf', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'viking', 'scarf': 'robe', 'trim': '#f0b43c'}),
 'sci': ('cat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'vik': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'hat': 'viking', 'scarf': 'robe', 'trim': '#e0a840'})}
MAPS = {2: (-58.0, 51.0, 24.0, [("L'Anse aux Meadows", -55.53, 51.6, 1), ('Newfoundland', -56.4, 48.6, 2), ('Canada', -64.5, 53.2, 2)], None)}
ROWS = [
    {'bg': 'sea', 'chars': ['vik:happy:point', 'lei:happy:cheer'], 'back': ['longship'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['ann:happy:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'beach', 'chars': ['fis:happy:point', 'hel:shock:down'], 'shots': 'wcx'},
    {'bg': 'sunny', 'chars': ['ann:determined:hold:shovel', 'hel:happy:down'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['ann:shock:hold:coin'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:determined:point'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:happy:cheer'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['lei:smug:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
