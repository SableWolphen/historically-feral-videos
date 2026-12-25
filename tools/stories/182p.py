STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'bra': ('lion', {'coat': '#3c3a5c', 'coatdk': '#121030', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#d03a44'}),
 'doc': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'edw': ('raccoon', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'geo': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'mer': ('cat', {'coat': '#f0dcb8', 'coatdk': '#96648a', 'scarf': 'sweater', 'trim': '#c8343c'}),
 'nei': ('boar', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'nei2': ('weasel', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'sweater', 'trim': '#8a4a3c'})}
MAPS = {1: (-71.55, 41.7, 1.6, [('Exeter', -71.54, 41.58, 1), ('Providence', -71.41, 41.82, 0), ('Rhode Island', -71.6, 41.72, 2)], None)}
ROWS = [
    {'bg': 'graves', 'chars': ['nei:shock:point', 'nei2:worried:hold:shovel'], 'fx': ['fog'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'home', 'chars': ['geo:sad:down', 'edw:tired:cover'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['doc:determined:point'], 'shots': 'wcw'},
    {'bg': 'graves', 'chars': ['nei:angry:point', 'geo:sad:shrug'], 'fx': ['fog'], 'shots': 'wcx'},
    {'bg': 'graves', 'chars': ['nei2:shock:cover', 'doc:angry:point'], 'fx': ['fog'], 'shots': 'wcx'},
    {'bg': 'moor', 'chars': ['nei:determined:fist'], 'fx': ['embers'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['bra:shock:hold:newspaper'], 'fx': ['bats'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['mer:neutral:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
