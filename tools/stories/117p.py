STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 128
CAST = {'cop': ('bear', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'officer', 'scarf': False, 'trim': '#fff0d8'}),
 'hik': ('husky', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'hik2': ('rabbit', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'}),
 'off': ('fox', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'}),
 'otz': ('lynx', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'robe', 'trim': '#e0a840'}),
 'sci': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'})}
MAPS = {1: (11.2, 46.8, 7.0, [('Found here', 10.84, 46.78, 1), ('Innsbruck', 11.4, 47.27, 0), ('Italy', 11.6, 45.4, 2), ('Austria', 13.3, 47.5, 2)], None)}
ROWS = [
    {'bg': 'alps', 'chars': ['hik:shock:point', 'hik2:shock:cover'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'alps', 'chars': ['cop:worried:down', 'hik:worried:down'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['sci:shock:point'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['otz:neutral:down'], 'fx': ['embers'], 'shots': 'wcw'},
    {'bg': 'alps', 'chars': ['cop:determined:point', 'off:determined:point'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['sci:shock:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['otz:worried:down'], 'fx': ['embers'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['sci:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
