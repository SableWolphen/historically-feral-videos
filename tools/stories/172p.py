STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 134
CAST = {'caw': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'doc': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'eli': ('fox', {'coat': '#f0dcb8', 'coatdk': '#96648a', 'scarf': 'sweater', 'trim': '#c8343c'}),
 'gma': ('raccoon', {'coat': '#6a4aa8', 'coatdk': '#241450', 'glasses': True, 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'kid': ('bluecat', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'mar': ('bluebear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'nur': ('rabbit', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'sweater', 'trim': '#3f78c0'})}
MAPS = {1: (-83.6, 37.3, 5.0, [('Hazard', -83.19, 37.25, 1), ('Lexington', -84.5, 38.04, 0), ('Kentucky', -85.2, 37.4, 2)], None)}
ROWS = [
    {'bg': 'village', 'chars': ['mar:happy:down'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'village', 'chars': ['mar:happy:down', 'eli:happy:down'], 'shots': 'wcx'},
    {'bg': 'sunny', 'chars': ['kid:worried:shrug'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['caw:determined:point'], 'shots': 'wcw'},
    {'bg': 'village', 'chars': ['caw:happy:point', 'kid:shock:down'], 'shots': 'wcx'},
    {'bg': 'home', 'chars': ['nur:happy:hold:glass', 'kid:shock:cover'], 'shots': 'wcx'},
    {'bg': 'ward', 'chars': ['doc:shock:cover', 'gma:smug:shrug'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['kid:happy:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
