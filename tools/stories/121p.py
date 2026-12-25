STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 126
CAST = {'boss': ('boar', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'kin': ('lion', {'coat': '#f0b04c', 'coatdk': '#843440', 'hat': 'crown', 'scarf': 'robe', 'trim': '#ffffff'}),
 'scr': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'}),
 'wor': ('hare', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'wor2': ('badger', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'sweater', 'trim': '#8a4a3c'}),
 'wor3': ('tanuki', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'})}
MAPS = {1: (31.0, 27.0, 11.0, [('Deir el-Medina', 32.6, 25.73, 1), ('Cairo', 31.24, 30.04, 0), ('Egypt', 28.6, 27.6, 2)], None)}
ROWS = [
    {'bg': 'desert', 'chars': ['wor:angry:fist', 'wor2:angry:fist', 'wor3:angry:fist'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'tomb', 'chars': ['wor:happy:hold:brush', 'wor2:happy:down'], 'shots': 'wcx'},
    {'bg': 'desert', 'chars': ['wor3:sad:shrug'], 'shots': 'wcw'},
    {'bg': 'desert', 'chars': ['wor:angry:point', 'boss:worried:down'], 'shots': 'wcx'},
    {'bg': 'tomb', 'chars': ['wor:angry:down', 'wor2:smug:down', 'wor3:angry:down'], 'shots': 'wcxw'},
    {'bg': 'throne', 'chars': ['kin:worried:shrug', 'boss:worried:hold:scroll'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['scr:determined:hold:scroll'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['wor:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
