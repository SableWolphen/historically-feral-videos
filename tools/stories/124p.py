STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 126
CAST = {'arc': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'toga', 'trim': '#3f78c0'}),
 'eng': ('otter', {'coat': '#3f62b0', 'coatdk': '#141c58', 'glasses': True, 'scarf': 'suit', 'trim': '#f0b43c'}),
 'kin': ('lion', {'coat': '#6a4aa8', 'coatdk': '#241450', 'hat': 'crown', 'scarf': 'tunic', 'trim': '#f0b43c'}),
 'mar': ('boar', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'viking', 'scarf': 'armor', 'trim': '#f0c040'}),
 'sai': ('badger', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'armor', 'trim': '#f0c040'}),
 'sai2': ('weasel', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'armor', 'trim': '#f0c040'}),
 'sol': ('wolf', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'viking', 'scarf': 'armor', 'trim': '#f0c040'})}
MAPS = {1: (14.5, 38.5, 11.0, [('Syracuse', 15.29, 37.07, 1), ('Rome', 12.5, 41.9, 0), ('Sicily', 13.9, 37.65, 2), ('Italy', 15.2, 41.3, 2)], None)}
ROWS = [
    {'bg': 'sea', 'back': ['claw'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'harbor', 'chars': ['mar:smug:point'], 'back': ['galley'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['arc:determined:hold:blueprint'], 'shots': 'wcw'},
    {'bg': 'sea', 'chars': ['sai:shock:cheer', 'sai2:shock:cover'], 'back': ['claw'], 'shots': 'pwx'},
    {'bg': 'storm', 'chars': ['sai2:shock:cheer'], 'fx': ['chunks'], 'shots': 'wcw'},
    {'bg': 'harbor', 'chars': ['mar:angry:fist'], 'shots': 'wcw'},
    {'bg': 'sunset', 'chars': ['arc:neutral:down', 'sol:angry:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['eng:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
