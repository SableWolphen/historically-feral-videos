STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 140
CAST = {'cop': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'ed': ('raccoon', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'suit', 'trim': '#fff0d8'}),
 'guard': ('boar', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'lady': ('rabbit', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'suit', 'trim': '#fff0e8'}),
 'nor': ('lion', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'tophat', 'scarf': False, 'trim': '#f0b43c'}),
 'poor': ('lion', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'})}
MAPS = {1: (-121.9, 37.9, 4.5, [('San Francisco', -122.42, 37.77, 1), ('Sacramento', -121.49, 38.58, 0), ('California', -120.9, 37.2, 2)], None)}
ROWS = [
    {'bg': 'street', 'chars': ['nor:smug:point'], 'fx': ['confetti'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'harbor', 'chars': ['poor:sad:down'], 'shots': 'wcw'},
    {'bg': 'oldoffice', 'chars': ['nor:determined:hold:letter', 'ed:laugh:down'], 'shots': 'wxcw'},
    {'bg': 'throne', 'chars': ['nor:angry:point'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'store', 'chars': ['nor:happy:hold:cash', 'lady:happy:down'], 'shots': 'wxc'},
    {'bg': 'street', 'chars': ['guard:angry:point', 'nor:shock:shrug', 'cop:determined:down'], 'shots': 'wcx'},
    {'bg': 'harbor', 'chars': ['nor:determined:point'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['nor:happy:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
