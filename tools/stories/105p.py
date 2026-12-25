STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 146
CAST = {'adm': ('walrus', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'tricorn', 'scarf': False, 'trim': '#d03a44'}),
 'bui': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'jud': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'kin': ('lion', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'crown', 'scarf': False, 'trim': '#f0b43c'}),
 'lady': ('rabbit', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'suit', 'trim': '#fff0e8'}),
 'sai': ('otter', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'scarf': 'sweater', 'trim': '#d03a44'}),
 'sai2': ('weasel', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'})}
MAPS = {1: (18.0, 59.3, 7.0, [('Stockholm', 18.07, 59.33, 1), ('Sweden', 15.6, 60.2, 2)], None)}
ROWS = [
    {'bg': 'harbor', 'chars': ['lady:shock:cover'], 'back': ['shipsink'], 'shots': 'pwc'},
    {'bg': 'throne', 'chars': ['kin:determined:point', 'bui:worried:hold:blueprint'], 'shots': 'wcx'},
    {'bg': 'harbor', 'chars': ['bui:worried:shrug'], 'back': ['ship'], 'shots': 'pwc'},
    {'bg': 'harbor', 'chars': ['sai:shock:cheer', 'sai2:shock:cheer'], 'shots': 'wcx'},
    {'bg': 'office', 'chars': ['adm:worried:cover'], 'shots': 'wcw'},
    {'bg': 'harbor', 'chars': ['lady:happy:cheer', 'sai:happy:cheer'], 'back': ['ship'], 'fx': ['confetti'], 'shots': 'pwx'},
    {'bg': 'harbor', 'back': ['shipsink'], 'shots': 'p'},
    {'bg': 'court', 'chars': ['jud:angry:point', 'bui:worried:shrug', 'adm:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['bui:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
