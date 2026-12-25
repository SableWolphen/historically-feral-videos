STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 142
CAST = {'car': ('greyhound', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#d03a44'}),
 'con': ('walrus', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'how': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'rep': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'sci': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'}),
 'tut': ('lion', {'coat': '#f0b04c', 'coatdk': '#843440', 'hat': 'crown', 'scarf': 'robe', 'trim': '#ffffff'})}
MAPS = {1: (31.0, 27.0, 11.0, [('Valley of the Kings', 32.6, 25.74, 1), ('Cairo', 31.24, 30.04, 0), ('Egypt', 28.6, 27.6, 2)], None)}
ROWS = [
    {'bg': 'tomb', 'chars': ['how:shock:hold:lantern'], 'fx': ['motes'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'tomb', 'chars': ['how:shock:point', 'car:happy:cheer'], 'shots': 'wcxw'},
    {'bg': 'home', 'chars': ['car:tired:cover'], 'shots': 'wcw'},
    {'bg': 'curtain', 'chars': ['rep:laugh:hold:newspaper', 'con:shock:point'], 'fx': ['papers'], 'shots': 'wcxw'},
    {'bg': 'tomb', 'chars': ['tut:angry:point'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['sci:determined:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['how:smug:shrug'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['tut:smug:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
