STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'duc': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': False, 'trim': '#d03a44'}),
 'inv': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'mac': ('wolf', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'mars': ('badger', {'coat': '#f0dcb8', 'coatdk': '#96648a', 'scarf': 'sweater', 'trim': '#c8343c'}),
 'moo': ('otter', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'sai': ('walrus', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'officer', 'scarf': False, 'trim': '#f0b43c'})}
MAPS = {1: (-5.5, 57.6, 7.0, [('Flannan Isles', -7.59, 58.28, 1), ('Glasgow', -4.25, 55.86, 0), ('Scotland', -4.2, 56.9, 2)], None)}
ROWS = [
    {'bg': 'isle', 'fx': ['fog'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'storm', 'chars': ['sai:worried:point'], 'fx': ['rain'], 'shots': 'wcw'},
    {'bg': 'isle', 'chars': ['moo:worried:hold:lantern'], 'fx': ['fog'], 'shots': 'wcw'},
    {'bg': 'logs', 'chars': ['moo:shock:point'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['inv:angry:hold:newspaper'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'isle', 'chars': ['inv:shock:point', 'moo:worried:down'], 'shots': 'wcx'},
    {'bg': 'isle', 'chars': ['duc:shock:cover', 'mars:shock:cover'], 'fx': ['wave'], 'shots': 'wcxw'},
    {'bg': 'gold', 'chars': ['mac:sad:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
