STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 138
CAST = {'doc': ('otter', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'eng': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#e0a840'}),
 'gue': ('greyhound', {'coat': '#6a4aa8', 'coatdk': '#241450', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#f0b43c'}),
 'lady': ('poodle', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'suit', 'trim': '#fff0e8'}),
 'wor': ('bear', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'wor2': ('raccoon', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'})}
MAPS = {1: (-87.7, 41.9, 4.0, [('Chicago', -87.63, 41.88, 1), ('Lake Michigan', -87.0, 42.6, 2), ('Illinois', -88.8, 41.2, 2)], None)}
ROWS = [
    {'bg': 'street', 'back': ['house'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'street', 'chars': ['doc:worried:cover', 'lady:gag:cover'], 'fx': ['flood'], 'shots': 'wcx'},
    {'bg': 'oldoffice', 'chars': ['eng:determined:hold:blueprint'], 'shots': 'wcw'},
    {'bg': 'street', 'chars': ['wor:determined:fist', 'wor2:determined:fist'], 'back': ['house'], 'shots': 'pwcx'},
    {'bg': 'street', 'chars': ['eng:happy:cheer'], 'back': ['house'], 'shots': 'wcw'},
    {'bg': 'store', 'chars': ['gue:worried:shrug', 'lady:smug:hold:coffee'], 'shots': 'wcx'},
    {'bg': 'street', 'chars': ['wor2:laugh:point'], 'back': ['house'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['eng:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
