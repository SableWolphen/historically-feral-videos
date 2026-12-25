STYLE = 'painted'
MOOD = 'serious'
HOOK_SIZE = 134
CAST = {'dev': ('bear', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'sweater', 'trim': '#8a4a3c'}),
 'doc': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'exp': ('badger', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'fri': ('otter', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'mar': ('cat', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'rob': ('raccoon', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'wag': ('weasel', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'})}
MAPS = {1: (-49.25, -16.7, 14.0, [('Goiânia', -49.25, -16.68, 1), ('Rio de Janeiro', -43.2, -22.9, 0), ('Brazil', -52.0, -11.0, 2)], None)}
ROWS = [
    {'bg': 'night', 'chars': ['dev:shock:point'], 'fx': ['bluedust'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'hall', 'chars': ['rob:determined:hold:screwdriver', 'wag:happy:point'], 'shots': 'wcx'},
    {'bg': 'home', 'chars': ['dev:happy:cheer'], 'fx': ['bluedust'], 'shots': 'wcw'},
    {'bg': 'home', 'chars': ['fri:happy:down', 'dev:happy:shrug'], 'fx': ['bluedust'], 'shots': 'wcx'},
    {'bg': 'home', 'chars': ['mar:worried:hold:paper'], 'shots': 'wcw'},
    {'bg': 'ward', 'chars': ['doc:shock:cover', 'mar:sad:down'], 'shots': 'wcx'},
    {'bg': 'city', 'chars': ['exp:determined:point'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['mar:neutral:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
