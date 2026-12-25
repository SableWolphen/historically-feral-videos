STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'dag': ('wolf', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'fer': ('goat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'gua': ('bear', {'coat': '#6a7a5c', 'coatdk': '#20303c', 'hat': 'officer', 'scarf': False, 'trim': '#d0a040'}),
 'sc1': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sc2': ('badger', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'}),
 'slo': ('fox', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (-106.0, 35.4, 7.0, [('Los Alamos', -106.3, 35.88, 1), ('Santa Fe', -105.94, 35.69, 0), ('New Mexico', -106.0, 34.4, 2)], None)}
ROWS = [
    {'bg': 'lab', 'back': ['core'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'lab', 'chars': ['sc1:determined:point', 'sc2:worried:down'], 'back': ['core'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['dag:shock:cover', 'gua:shock:down'], 'fx': ['blueflash'], 'shots': 'wcxw'},
    {'bg': 'lab', 'chars': ['slo:smug:hold:screwdriver'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['fer:angry:point', 'slo:smug:shrug'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['slo:shock:hold:screwdriver', 'sc1:shock:cover'], 'fx': ['blueflash'], 'shots': 'wcxw'},
    {'bg': 'ward', 'chars': ['slo:tired:down', 'sc2:sad:cover'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['sc1:sad:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
