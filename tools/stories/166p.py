STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 132
CAST = {'bos': ('boar', {'coat': '#8a6a54', 'coatdk': '#36203c', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#e0a840'}),
 'doc': ('goat', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'g2': ('fox', {'coat': '#2f8a94', 'coatdk': '#0c2c50', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'g3': ('cat', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'gra': ('rabbit', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'sweater', 'trim': '#fff0e8'}),
 'jud': ('walrus', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'robe', 'trim': '#d03a44'})}
ROWS = [
    {'bg': 'night', 'chars': ['gra:happy:hold:glowbrush'], 'fx': ['glowdust'], 'shots': 'wcw'},
    {'bg': 'store', 'chars': ['g2:happy:hold:glowbrush', 'g3:happy:hold:glowbrush'], 'fx': ['glowdust'], 'shots': 'wcxw'},
    {'bg': 'store', 'chars': ['gra:determined:hold:glowbrush'], 'fx': ['glowdust'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['bos:smug:shrug', 'g2:happy:down'], 'shots': 'wcx'},
    {'bg': 'ward', 'chars': ['g3:sad:cover', 'doc:worried:down'], 'shots': 'wcx'},
    {'bg': 'office', 'chars': ['bos:angry:hold:paper'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'court', 'chars': ['gra:determined:point', 'jud:shock:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['gra:determined:fist'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
