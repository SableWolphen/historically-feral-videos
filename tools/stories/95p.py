STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 138
CAST = {'ali': ('cat', {'coat': '#2f8a94', 'coatdk': '#0c2c50', 'scarf': 'space', 'trim': '#fff0d8'}),
 'ehm': ('otter', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'sweater', 'trim': '#e0a840'}),
 'sci': ('badger', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'sci2': ('fox', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'})}
MAPS = {1: (-83.0, 40.6, 6.0, [('Big Ear', -83.05, 40.25, 1), ('Cleveland', -81.69, 41.5, 0), ('Ohio', -83.2, 39.4, 2)], None)}
ROWS = [
    {'bg': 'night', 'chars': ['ehm:shock:point'], 'fx': ['motes'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'control', 'fx': ['static'], 'shots': 'p'},
    {'bg': 'home', 'chars': ['ehm:tired:hold:paper'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'home', 'chars': ['ehm:shock:hold:pen'], 'shots': 'wcw'},
    {'bg': 'scope', 'chars': ['sci:determined:point', 'sci2:worried:down'], 'shots': 'wcx'},
    {'bg': 'night', 'chars': ['sci:tired:cover', 'sci2:sad:down'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['sci2:worried:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'orbit', 'chars': ['ali:smug:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
