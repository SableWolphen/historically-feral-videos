STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 142
CAST = {'kul': ('wolf', {'coat': '#6a7a5c', 'coatdk': '#20303c', 'glasses': True, 'scarf': 'suit', 'trim': '#d0a040'}),
 'kul2': ('badger', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'sci': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sco': ('lynx', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'suit', 'trim': '#f0b43c'}),
 'wit': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'})}
MAPS = {1: (97.0, 58.0, 60.0, [('Tunguska', 101.9, 60.89, 1), ('Moscow', 37.6, 55.75, 0), ('Siberia', 100.0, 66.5, 2)], None)}
ROWS = [
    {'bg': 'sunset', 'back': ['meteor'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'cabin', 'chars': ['wit:shock:cover'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['sco:shock:hold:newspaper'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['kul:determined:hold:blueprint'], 'shots': 'wcw'},
    {'bg': 'sunset', 'chars': ['kul:shock:down', 'kul2:shock:cover'], 'back': ['fallentrees'], 'shots': 'pwcx'},
    {'bg': 'sunset', 'chars': ['kul2:worried:point'], 'back': ['fallentrees'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:determined:point'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['sci:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
