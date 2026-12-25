STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 136
CAST = {'can': ('bear', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'officer', 'scarf': False, 'trim': '#f0c040'}),
 'dan': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'min': ('fox', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'suit', 'trim': '#f0c040'}),
 'min2': ('wolf', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (-58.0, 77.5, 60.0, [('Hans Island', -66.46, 80.83, 1), ('Greenland', -42.0, 73.0, 2), ('Canada', -90.0, 72.0, 2)], None)}
ROWS = [
    {'bg': 'snowtown', 'chars': ['can:smug:hold:glass', 'dan:grin:hold:glass'], 'fx': ['snow'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'office', 'chars': ['min:determined:point', 'min2:angry:point'], 'shots': 'wcx'},
    {'bg': 'dawn2', 'chars': ['can:determined:hold:flag'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'dawn2', 'chars': ['dan:smug:hold:letter'], 'fx': ['snow'], 'shots': 'wcw'},
    {'bg': 'snowtown', 'chars': ['can:laugh:hold:glass', 'dan:laugh:hold:flag'], 'fx': ['snow'], 'shots': 'wcxw'},
    {'bg': 'curtain', 'chars': ['min:happy:down', 'min2:happy:down'], 'fx': ['confetti'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['min2:grin:point'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['can:laugh:hold:glass'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
