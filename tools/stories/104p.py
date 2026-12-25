STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 134
CAST = {'fis': ('bear', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'kin': ('lion', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'crown', 'scarf': False, 'trim': '#f0c040'}),
 'pil': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'poon': ('otter', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'sub': ('wolf', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'})}
MAPS = {2: (-36.0, 4.0, 40.0, [('Benlomond sinks', -38.75, 0.5, 0), ('Rescue', -47.4, -0.4, 1), ('Brazil', -49.0, -7.0, 2), ('Africa', -9.0, 9.0, 2)], None)}
ROWS = [
    {'bg': 'sea', 'back': ['raftman'], 'shots': 'pp'},
    {'bg': 'storm', 'chars': ['poon:shock:cheer'], 'fx': ['flood'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'sea', 'chars': ['poon:determined:hold:mug'], 'shots': 'wcw'},
    {'bg': 'storm', 'chars': ['poon:determined:fist'], 'fx': ['rain'], 'shots': 'wcw'},
    {'bg': 'sea', 'chars': ['sub:smug:shrug', 'pil:worried:point'], 'back': ['subsea'], 'shots': 'wcx'},
    {'bg': 'sunset', 'chars': ['poon:tired:down'], 'shots': 'wcw'},
    {'bg': 'throne', 'chars': ['kin:happy:hold:gift', 'poon:happy:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['poon:happy:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
