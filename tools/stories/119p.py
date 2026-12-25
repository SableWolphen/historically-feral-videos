STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 132
CAST = {'anc': ('lynx', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'robe', 'trim': '#e0a840'}),
 'jac': ('raccoon', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'mar': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'sci': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sim': ('hamster', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'tea': ('goat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'tou': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (2.0, 46.3, 14.0, [('Lascaux', 1.17, 45.05, 1), ('Paris', 2.35, 48.86, 0), ('France', 3.4, 47.2, 2)], None)}
ROWS = [
    {'bg': 'cave', 'chars': ['mar:shock:point'], 'fx': ['motes'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'sunny', 'chars': ['mar:worried:point'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['mar:determined:hold:lantern', 'jac:worried:down', 'sim:shock:down'], 'shots': 'wcxw'},
    {'bg': 'cave', 'chars': ['jac:laugh:cheer', 'sim:happy:cheer'], 'shots': 'wcx'},
    {'bg': 'cave', 'chars': ['anc:happy:hold:brush'], 'fx': ['embers'], 'shots': 'wcw'},
    {'bg': 'cave', 'chars': ['tou:happy:point', 'tea:happy:cheer'], 'shots': 'wcx'},
    {'bg': 'cave', 'chars': ['sci:worried:cover'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['mar:happy:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
