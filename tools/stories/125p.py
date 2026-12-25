STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 116
CAST = {'cam': ('greyhound', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'era': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'kid': ('mouse', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'tea': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'robe', 'trim': '#e0a840'}),
 'wal': ('hare', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'sweater', 'trim': '#8a4a3c'})}
MAPS = {3: (31.5, 27.5, 14.0, [('Alexandria', 29.92, 31.2, 1), ('Syene', 32.9, 24.09, 0), ('Egypt', 28.6, 27.4, 2)], [(29.92, 31.2), (31.2, 30.0), (30.8, 28.0), (32.6, 26.0), (32.9, 24.09)])}
ROWS = [
    {'bg': 'desert', 'chars': ['era:smug:point'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['era:happy:hold:scroll'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'desert', 'chars': ['era:shock:point'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'desert', 'chars': ['era:determined:point'], 'shots': 'wcw'},
    {'bg': 'desert', 'chars': ['wal:tired:down', 'cam:tired:down'], 'shots': 'wcx'},
    {'bg': 'school', 'chars': ['era:determined:hold:quill', 'tea:shock:down'], 'shots': 'wcx'},
    {'bg': 'orbit', 'fx': ['motes'], 'shots': 'p'},
    {'bg': 'gold', 'chars': ['era:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
