STYLE = 'painted'
MOOD = 'serious'
HOOK_SIZE = 134
CAST = {'eng': ('bear', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'eph': ('lion', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'sci': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'sci2': ('otter', {'coat': '#2f8a94', 'coatdk': '#0c2c50', 'glasses': True, 'scarf': 'sweater', 'trim': '#fff0d8'})}
MAPS = {1: (11.5, 5.6, 9.0, [('Lake Nyos', 10.3, 6.44, 1), ('Yaoundé', 11.5, 3.87, 0), ('Cameroon', 12.6, 5.4, 2)], None)}
ROWS = [
    {'bg': 'lake', 'fx': ['gas'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'lake', 'chars': ['eph:shock:cover'], 'fx': ['gas'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:worried:hold:paper'], 'shots': 'wcw'},
    {'bg': 'lake', 'chars': ['sci:determined:point', 'sci2:shock:down'], 'shots': 'wcx'},
    {'bg': 'lake', 'chars': ['sci2:shock:cover'], 'fx': ['gas'], 'shots': 'wcw'},
    {'bg': 'lake', 'chars': ['eng:determined:point'], 'fx': ['jet'], 'shots': 'wcw'},
    {'bg': 'lake', 'chars': ['eng:happy:down', 'eph:neutral:down'], 'fx': ['jetmid'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['eph:sad:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
