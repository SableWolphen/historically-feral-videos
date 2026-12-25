STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'con': ('raccoon', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'sweater', 'trim': '#d03a44'}),
 'h2': ('fox', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'h3': ('bear', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'igo': ('husky', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'}),
 'off': ('boar', {'coat': '#8a6a54', 'coatdk': '#36203c', 'hat': 'officer', 'scarf': False, 'trim': '#e0a840'}),
 'sci': ('goat', {'coat': '#2f8a94', 'coatdk': '#0c2c50', 'glasses': True, 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'sci2': ('otter', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'glasses': True, 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'sea': ('wolf', {'coat': '#6a7a5c', 'coatdk': '#20303c', 'scarf': False, 'trim': '#d0a040'})}
MAPS = {1: (62.0, 58.8, 13.0, [('Dyatlov Pass', 59.46, 61.75, 1), ('Moscow', 37.6, 55.75, 0), ('Yekaterinburg', 60.6, 56.84, 0), ('Russia', 68.0, 61.0, 2)], None)}
ROWS = [
    {'bg': 'snowpass', 'back': ['tent'], 'fx': ['snow'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'snowpass', 'chars': ['sea:shock:point'], 'back': ['tent'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'snowpass', 'chars': ['igo:worried:cover', 'h2:worried:cover'], 'fx': ['snow'], 'shots': 'wcx'},
    {'bg': 'snowpass', 'chars': ['sea:worried:down'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['off:angry:shrug'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['con:shock:point'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:determined:point', 'sci2:shock:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['h3:sad:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
