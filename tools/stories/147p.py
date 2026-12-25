STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 128
CAST = {'eng': ('raccoon', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'suit', 'trim': '#3f78c0'}),
 'eng2': ('mouse', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'headset', 'scarf': 'suit', 'trim': '#d03a44'}),
 'rep': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'saf': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'tec': ('weasel', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'wri': ('goat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'})}
ROWS = [
    {'bg': 'launch', 'back': ['launchup'], 'shots': 'pp'},
    {'bg': 'control', 'chars': ['eng:happy:cheer', 'eng2:happy:down'], 'shots': 'wcx'},
    {'bg': 'launch', 'back': ['launchup'], 'shots': 'p'},
    {'bg': 'control', 'chars': ['eng2:shock:point', 'eng:shock:cover'], 'fx': ['static'], 'shots': 'wcxw'},
    {'bg': 'control', 'chars': ['saf:determined:fist'], 'shots': 'wcw'},
    {'bg': 'sky', 'fx': ['boom'], 'shots': 'p'},
    {'bg': 'office', 'chars': ['tec:shock:hold:paper', 'eng:angry:point'], 'fx': ['papers'], 'shots': 'wcxw'},
    {'bg': 'curtain', 'chars': ['rep:shock:hold:newspaper', 'wri:smug:shrug'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['eng:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
