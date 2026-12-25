STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 118
CAST = {'arc': ('cat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'art': ('panda', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'robe', 'trim': '#fff0d8'}),
 'emp': ('tiger', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'crown', 'scarf': 'robe', 'trim': '#f0c040'}),
 'far': ('bear', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'far2': ('tanuki', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'sci': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'})}
MAPS = {1: (110.0, 33.5, 24.0, [("Xi'an", 108.94, 34.34, 1), ('Beijing', 116.4, 39.9, 0), ('China', 105.0, 30.2, 2)], None)}
ROWS = [
    {'bg': 'cavern', 'back': ['soldiers'], 'fx': ['motes'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'sunny', 'chars': ['far:shock:hold:shovel', 'far2:shock:point'], 'shots': 'wcx'},
    {'bg': 'throne', 'chars': ['emp:determined:point'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['arc:shock:down'], 'back': ['soldiers'], 'shots': 'pwc'},
    {'bg': 'kitchen', 'chars': ['art:happy:hold:brush'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['sci:worried:point'], 'back': ['soldiers'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['sci:worried:shrug', 'arc:determined:point'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['arc:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
