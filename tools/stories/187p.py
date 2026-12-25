STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 134
CAST = {'bare': ('lion', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'tunic', 'trim': '#f0b43c'}),
 'his': ('otter', {'coat': '#2f8a94', 'coatdk': '#0c2c50', 'glasses': True, 'scarf': 'tunic', 'trim': '#fff0d8'}),
 'kin': ('lion', {'coat': '#6a4aa8', 'coatdk': '#241450', 'hat': 'crown', 'scarf': 'tunic', 'trim': '#f0b43c'}),
 'man': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'tunic', 'trim': '#e0a840'}),
 'pri': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'tunic', 'trim': '#3f78c0'}),
 'pri2': ('badger', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'tunic', 'trim': '#f0b43c'}),
 'wom': ('cat', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'tunic', 'trim': '#fff0d8'})}
MAPS = {1: (45.0, 33.0, 14.0, [('Babylon', 44.42, 32.54, 1), ('Baghdad (today)', 44.37, 33.31, 0), ('Mesopotamia', 42.2, 34.8, 2)], None)}
ROWS = [
    {'bg': 'babylon', 'chars': ['pri:angry:point', 'kin:shock:cover'], 'fx': ['slap'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'babylon', 'chars': ['man:laugh:cheer', 'wom:laugh:cheer'], 'fx': ['confetti'], 'shots': 'wcx'},
    {'bg': 'babylon', 'chars': ['kin:worried:down', 'pri:determined:point'], 'shots': 'wcx'},
    {'bg': 'babylon', 'chars': ['pri:angry:fist', 'bare:gag:cover'], 'fx': ['slap'], 'shots': 'wcxw'},
    {'bg': 'babylon', 'chars': ['bare:worried:cover'], 'shots': 'wcw'},
    {'bg': 'babylon', 'chars': ['pri:determined:point', 'kin:happy:down'], 'shots': 'wcx'},
    {'bg': 'babylon', 'chars': ['kin:sad:down', 'pri2:shock:point'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['his:smug:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
