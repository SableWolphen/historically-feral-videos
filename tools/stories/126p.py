STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 112
CAST = {'cus': ('bear', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'tunic', 'trim': '#8a4a3c'}),
 'cus2': ('rabbit', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'tunic', 'trim': '#fff0e8'}),
 'her': ('raccoon', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'toga', 'trim': '#3f78c0'}),
 'kid': ('hamster', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'tunic', 'trim': '#f0c040'}),
 'man': ('badger', {'coat': '#3c3a5c', 'coatdk': '#121030', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#d03a44'}),
 'pri': ('goat', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'tunic', 'trim': '#f0b43c'})}
MAPS = {1: (30.5, 30.5, 8.0, [('Alexandria', 29.92, 31.2, 1), ('Cairo', 31.24, 30.04, 0), ('Egypt', 29.4, 28.4, 2)], None)}
ROWS = [
    {'bg': 'temple', 'chars': ['cus:happy:hold:coin'], 'back': ['urn'], 'shots': 'pwc'},
    {'bg': 'map'},
    {'bg': 'temple', 'chars': ['pri:angry:point', 'cus2:smug:cover'], 'shots': 'wcx'},
    {'bg': 'temple', 'back': ['urn'], 'shots': 'pp'},
    {'bg': 'temple', 'chars': ['her:laugh:point', 'cus:shock:cheer'], 'shots': 'wcx'},
    {'bg': 'stage', 'chars': ['kid:happy:cheer'], 'fx': ['notes'], 'shots': 'wcw'},
    {'bg': 'temple', 'back': ['steam'], 'shots': 'pp'},
    {'bg': 'study', 'chars': ['her:smug:shrug'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['her:laugh:hold:coin'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
