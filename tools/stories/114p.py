STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 122
CAST = {'cop': ('bear', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'officer', 'scarf': False, 'trim': '#fff0d8'}),
 'kai': ('lion', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'hat': 'crown', 'scarf': False, 'trim': '#3f78c0'}),
 'may': ('boar', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'old': ('weasel', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'sol': ('husky', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'officer', 'scarf': False, 'trim': '#f0b43c'}),
 'sol2': ('retriever', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'officer', 'scarf': False, 'trim': '#f0b43c'}),
 'voi': ('weasel', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'})}
MAPS = {2: (11.8, 52.3, 9.0, [('Berlin', 13.4, 52.52, 1), ('Hamburg', 10.0, 53.55, 0), ('Germany', 10.2, 51.2, 2)], None)}
ROWS = [
    {'bg': 'street', 'chars': ['voi:determined:point', 'sol:worried:down'], 'shots': 'wcx'},
    {'bg': 'night', 'chars': ['old:worried:down'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'store', 'chars': ['old:smug:hold:cash'], 'shots': 'wcw'},
    {'bg': 'street', 'chars': ['voi:determined:point', 'sol:shock:down', 'sol2:worried:down'], 'shots': 'wcxw'},
    {'bg': 'train', 'chars': ['voi:smug:down', 'sol:neutral:down'], 'back': ['loco'], 'shots': 'wcx'},
    {'bg': 'oldoffice', 'chars': ['voi:angry:point', 'may:shock:cheer'], 'shots': 'wcxw'},
    {'bg': 'street', 'chars': ['old:smug:hold:cash', 'cop:shock:point'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['old:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
