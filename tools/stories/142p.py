STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 136
CAST = {'cap': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'doc': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'rat': ('rat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'sweater', 'trim': '#d03a44'}),
 'sai': ('retriever', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': False, 'trim': '#3f78c0'}),
 'sai2': ('raccoon', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': False, 'trim': '#3f78c0'}),
 'sim': ('cat', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'})}
MAPS = {2: (116.0, 31.5, 18.0, [('Yangtze River', 119.6, 32.2, 1), ('Shanghai', 121.47, 31.23, 0), ('Hong Kong', 114.17, 22.3, 0), ('China', 109.5, 29.2, 2)], None)}
ROWS = [
    {'bg': 'sea', 'chars': ['sim:determined:point'], 'shots': 'wcw'},
    {'bg': 'harbor', 'chars': ['sai:happy:down', 'sim:happy:cheer'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'storm', 'chars': ['sim:shock:cover', 'cap:shock:cheer'], 'fx': ['smoke'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['doc:determined:down', 'sim:tired:down'], 'shots': 'wcx'},
    {'bg': 'sub', 'chars': ['rat:smug:cheer', 'sai2:shock:cover'], 'shots': 'wcx'},
    {'bg': 'sub', 'chars': ['sim:angry:fist', 'rat:shock:cheer'], 'shots': 'wcxw'},
    {'bg': 'harbor', 'chars': ['sai:happy:cheer', 'sim:smug:hold:gift'], 'fx': ['confetti'], 'shots': 'wcx'},
    {'bg': 'sunset', 'chars': ['sim:happy:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 100},
]
