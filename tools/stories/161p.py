STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 122
CAST = {'bro': ('rabbit', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'doublet', 'trim': '#fff0d8'}),
 'cha': ('fox', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'doublet', 'trim': '#e0a840'}),
 'eng': ('badger', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'bicorne', 'scarf': False, 'trim': '#f0c040'}),
 'pri': ('lynx', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'tunic', 'trim': '#3f78c0'}),
 'sol': ('retriever', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'bicorne', 'scarf': False, 'trim': '#f0b43c'}),
 'wor': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'vest', 'trim': '#e0a840'}),
 'you': ('goat', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'doublet', 'trim': '#d03a44'})}
MAPS = {1: (31.0, 30.3, 7.0, [('Rosetta', 30.42, 31.4, 1), ('Cairo', 31.24, 30.04, 0), ('Egypt', 30.2, 28.6, 2)], None)}
ROWS = [
    {'bg': 'desert', 'back': ['rstone'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'desert', 'chars': ['sol:shock:point', 'wor:shock:hold:shovel'], 'back': ['rstone'], 'shots': 'wcx'},
    {'bg': 'desert', 'chars': ['sol:happy:point'], 'back': ['rstone'], 'shots': 'pwc'},
    {'bg': 'harbor', 'chars': ['eng:smug:point'], 'back': ['ship'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['you:determined:hold:scroll', 'cha:determined:hold:scroll'], 'fx': ['papers'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['cha:laugh:cheer', 'bro:shock:down'], 'fx': ['papers'], 'shots': 'wcx'},
    {'bg': 'temple', 'chars': ['pri:tired:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['cha:happy:cheer'], 'back': ['rstone'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
