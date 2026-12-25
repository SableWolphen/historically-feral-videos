STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 124
CAST = {'cap': ('seal', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'chu': ('badger', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'ger': ('wolf', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'sol': ('bear', {'coat': '#6a7a5c', 'coatdk': '#20303c', 'scarf': False, 'trim': '#d0a040'}),
 'spa': ('retriever', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'officer', 'scarf': False, 'trim': '#fff0d8'}),
 'spy': ('fox', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'spy2': ('otter', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'})}
MAPS = {1: (8.0, 40.0, 40.0, [('Huelva', -6.95, 37.26, 1), ('Sicily', 14.1, 37.5, 0), ('Greece', 22.5, 39.3, 2), ('Sardinia', 9.0, 40.1, 0)], None)}
ROWS = [
    {'bg': 'night', 'chars': ['spy:determined:hold:letter'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'office', 'chars': ['spy:determined:point', 'spy2:worried:down'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['spy2:determined:hold:letter', 'spy:neutral:down'], 'shots': 'wcxw'},
    {'bg': 'office', 'chars': ['spy:smug:hold:letter'], 'shots': 'wcw'},
    {'bg': 'sea', 'chars': ['cap:determined:down'], 'back': ['subsea'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['ger:shock:hold:letter', 'spa:worried:down'], 'shots': 'wcx'},
    {'bg': 'office', 'chars': ['chu:happy:hold:letter'], 'shots': 'wcw'},
    {'bg': 'sunset', 'chars': ['sol:sad:down'], 'shots': 'wcw', 'lower': 100},
]
