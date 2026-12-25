STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'doc': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'gma': ('raccoon', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'kid': ('mouse', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'man': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'off': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'}),
 'sci': ('badger', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'suit', 'trim': '#fff0d8'}),
 'wom': ('cat', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'})}
MAPS = {1: (68.0, 50.5, 12.0, [('Kalachi', 66.5, 51.95, 1), ('Almaty', 76.9, 43.25, 0), ('Kazakhstan', 68.0, 47.5, 2)], None)}
ROWS = [
    {'bg': 'village', 'chars': ['man:tired:down'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'village', 'chars': ['wom:shock:cover', 'man:tired:down'], 'shots': 'wcx'},
    {'bg': 'home', 'chars': ['kid:shock:point', 'wom:tired:cover'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['doc:worried:hold:paper', 'sci:worried:down'], 'fx': ['papers'], 'shots': 'wcx'},
    {'bg': 'village', 'chars': ['sci:determined:point'], 'fx': ['fog'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['sci:shock:hold:lantern'], 'fx': ['fog'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['off:determined:hold:scroll', 'sci:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'home', 'chars': ['gma:angry:fist'], 'shots': 'wcw', 'lower': 150},
]
