STYLE = 'painted'
MOOD = 'serious'
HOOK_SIZE = 142
CAST = {'fel': ('cat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'space', 'trim': '#3f78c0'}),
 'guy': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'pil': ('badger', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'officer', 'scarf': False, 'trim': '#f0b43c'}),
 'sci': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sci2': ('poodle', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'})}
MAPS = {2: (3.0, 37.0, 26.0, [('Launch site', -2.0, 30.9, 1), ('Paris', 2.35, 48.86, 0), ('Algeria', 3.2, 27.2, 2), ('France', 2.5, 46.4, 2)], None)}
ROWS = [
    {'bg': 'night', 'chars': ['fel:neutral:down'], 'fx': ['motes'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:neutral:down', 'sci2:worried:down'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'launch', 'back': ['launchup'], 'shots': 'pp'},
    {'bg': 'orbit', 'chars': ['fel:neutral:down'], 'fx': ['motes'], 'shots': 'wcw'},
    {'bg': 'desert', 'chars': ['pil:happy:point'], 'shots': 'wcw'},
    {'bg': 'sunset', 'chars': ['sci2:sad:down'], 'shots': 'wcw'},
    {'bg': 'city', 'chars': ['guy:determined:point'], 'shots': 'wcw'},
    {'bg': 'sunset', 'chars': ['fel:happy:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 100},
]
