STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 130
CAST = {'gio': ('raccoon', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'glasses': True, 'scarf': 'suit', 'trim': '#fff0d8'}),
 'gov': ('boar', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'pol': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'tou': ('poodle', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'suit', 'trim': '#fff0e8'}),
 'wai': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'suit', 'trim': '#fff0d8'})}
MAPS = {2: (12.8, 43.9, 6.0, [('Rose Island', 12.62, 44.18, 1), ('Rimini', 12.57, 44.06, 0), ('Italy', 12.3, 43.0, 2)], None)}
ROWS = [
    {'bg': 'sea', 'back': ['platform'], 'shots': 'pp'},
    {'bg': 'sea', 'chars': ['gio:smug:point'], 'back': ['platform'], 'shots': 'pwc'},
    {'bg': 'map'},
    {'bg': 'sea', 'chars': ['wai:happy:hold:wine', 'tou:laugh:hold:glass'], 'back': ['platform'], 'shots': 'wcx'},
    {'bg': 'sea', 'chars': ['gio:laugh:hold:flagrose'], 'back': ['platform'], 'fx': ['confetti'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['gov:angry:point'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'sea', 'chars': ['pol:angry:point', 'gio:shock:shrug'], 'back': ['platform'], 'shots': 'wcx'},
    {'bg': 'sea', 'back': ['platformboom'], 'shots': 'pp'},
    {'bg': 'gold', 'chars': ['gio:tired:hold:scroll'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
