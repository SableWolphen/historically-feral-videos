STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'bak': ('bear', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'sweater', 'trim': '#3f78c0'}),
 'cop': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'doc': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'his': ('badger', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'suit', 'trim': '#fff0d8'}),
 'man': ('raccoon', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'spy': ('weasel', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'wom': ('cat', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'sweater', 'trim': '#fff0e8'})}
MAPS = {1: (4.0, 45.2, 7.0, [('Pont-Saint-Esprit', 4.65, 44.26, 1), ('Paris', 2.35, 48.86, 0), ('France', 2.4, 46.6, 2)], None)}
ROWS = [
    {'bg': 'village', 'chars': ['wom:shock:cover'], 'back': ['loaf'], 'shots': 'cwc'},
    {'bg': 'map'},
    {'bg': 'home', 'chars': ['man:tired:cover', 'doc:worried:down'], 'shots': 'wcx'},
    {'bg': 'night', 'chars': ['man:shock:cheer', 'wom:shock:cover'], 'fx': ['bats'], 'shots': 'wcxw'},
    {'bg': 'ward', 'chars': ['doc:shock:cover', 'wom:tired:down'], 'shots': 'wcx'},
    {'bg': 'store', 'chars': ['cop:determined:point', 'bak:worried:shrug'], 'fx': ['loaves'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['his:determined:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['spy:smug:shrug', 'his:angry:point'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['bak:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
