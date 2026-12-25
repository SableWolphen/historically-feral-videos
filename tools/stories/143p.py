STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 140
CAST = {'ast': ('husky', {'coat': '#5a94c8', 'coatdk': '#20285c', 'scarf': 'space', 'trim': '#fff0d8'}),
 'ham': ('monkey', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'space', 'trim': '#3f78c0'}),
 'kid': ('hamster', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'}),
 'nav': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'sci': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sci2': ('badger', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'})}
ROWS = [
    {'bg': 'launch', 'back': ['launchup'], 'shots': 'pp'},
    {'bg': 'lab', 'chars': ['sci:worried:point'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['ham:happy:point', 'sci2:happy:down'], 'shots': 'wcx'},
    {'bg': 'launch', 'chars': ['ham:determined:down'], 'back': ['launchup'], 'shots': 'wcw'},
    {'bg': 'orbit', 'chars': ['ham:shock:cheer'], 'fx': ['embers'], 'shots': 'wcw'},
    {'bg': 'orbit', 'chars': ['ham:determined:point'], 'shots': 'wcw'},
    {'bg': 'sea', 'chars': ['nav:shock:point', 'ham:happy:cheer'], 'shots': 'wcx'},
    {'bg': 'launch', 'chars': ['ast:determined:cheer'], 'back': ['rocket'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['ham:happy:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
