STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 140
CAST = {'dri': ('bear', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'fis': ('raccoon', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'ins': ('greyhound', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'min': ('badger', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'min2': ('otter', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'})}
MAPS = {1: (-91.8, 30.4, 5.5, [('Lake Peigneur', -91.98, 29.98, 1), ('New Orleans', -90.07, 29.95, 0), ('Louisiana', -92.3, 31.3, 2)], None)}
ROWS = [
    {'bg': 'sea', 'fx': ['vortex'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'sea', 'chars': ['dri:worried:point'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['min:shock:cover', 'min2:worried:down'], 'fx': ['flood'], 'shots': 'wxcw'},
    {'bg': 'sea', 'fx': ['vortex'], 'shots': 'pp'},
    {'bg': 'storm', 'chars': ['dri:shock:cheer', 'fis:shock:cover'], 'back': ['vortex'], 'fx': ['rain'], 'shots': 'wx'},
    {'bg': 'sea', 'chars': ['fis:shock:point'], 'shots': 'wcw'},
    {'bg': 'sunset', 'chars': ['min:happy:cheer', 'min2:laugh:cheer'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['ins:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
