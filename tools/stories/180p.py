STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'bur': ('weasel', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'cop': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'har': ('raccoon', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'jud': ('walrus', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'robe', 'trim': '#f0c040'}),
 'kno': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'lod': ('rabbit', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'sweater', 'trim': '#8a4a3c'}),
 'stu': ('otter', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (-3.6, 55.4, 5.0, [('Edinburgh', -3.19, 55.95, 1), ('London', -0.12, 51.5, 0), ('Scotland', -4.2, 56.9, 2)], None)}
ROWS = [
    {'bg': 'graves', 'chars': ['bur:smug:hold:lantern', 'har:grin:down'], 'fx': ['fog'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'school', 'chars': ['kno:determined:point', 'stu:worried:down'], 'back': ['skull'], 'shots': 'wcx'},
    {'bg': 'oldoffice', 'chars': ['har:smug:hold:cash', 'bur:happy:hold:cash'], 'shots': 'wcx'},
    {'bg': 'night', 'chars': ['bur:smug:shrug', 'har:smug:shrug'], 'shots': 'wcxw'},
    {'bg': 'home', 'chars': ['lod:shock:cover'], 'shots': 'wcw'},
    {'bg': 'court', 'chars': ['har:worried:point', 'bur:shock:cover'], 'shots': 'wcx'},
    {'bg': 'school', 'chars': ['kno:worried:shrug'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['stu:shock:down'], 'back': ['skull'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
