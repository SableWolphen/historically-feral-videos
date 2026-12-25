STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 132
CAST = {'fr2': ('raccoon', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'fra': ('raccoon', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'}),
 'kid': ('hamster', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'kid2': ('rabbit', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'man': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'}),
 'off': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (-121.4, 37.7, 5.0, [('San Francisco Bay', -122.35, 37.75, 1), ('Sacramento', -121.49, 38.58, 0), ('California', -120.5, 37.0, 2)], None)}
ROWS = [
    {'bg': 'home', 'back': ['popsicle'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'home', 'chars': ['fra:happy:hold:glass'], 'shots': 'wcw'},
    {'bg': 'snowtown', 'chars': ['fra:tired:down'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'home', 'chars': ['fra:shock:cheer'], 'back': ['popsicle'], 'shots': 'wcw'},
    {'bg': 'school', 'chars': ['fra:laugh:cheer', 'kid:happy:cheer', 'kid2:happy:cheer'], 'shots': 'wcx'},
    {'bg': 'stage', 'chars': ['fr2:happy:point', 'man:happy:cheer'], 'fx': ['popsicles'], 'shots': 'wcx'},
    {'bg': 'office', 'chars': ['fr2:smug:hold:scroll', 'off:happy:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['fr2:worried:shrug'], 'fx': ['popsicles'], 'shots': 'wcw', 'lower': 150},
]
