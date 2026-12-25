STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 136
CAST = {'abel': ('goat', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'cop': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'fbi': ('greyhound', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'jim': ('hamster', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'}),
 'lady': ('poodle', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'suit', 'trim': '#f0b43c'}),
 'vic': ('boar', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'})}
ROWS = [
    {'bg': 'street', 'chars': ['jim:shock:hold:coin'], 'shots': 'wcw'},
    {'bg': 'street', 'chars': ['jim:happy:hold:newspaper', 'lady:happy:hold:coin'], 'shots': 'wcx'},
    {'bg': 'street', 'chars': ['jim:worried:hold:coin'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['cop:shock:down', 'fbi:determined:hold:paper'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['fbi:tired:cover'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['vic:worried:shrug', 'fbi:shock:down'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['fbi:shock:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['fbi:determined:point', 'abel:shock:cheer'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['jim:laugh:hold:coin'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
