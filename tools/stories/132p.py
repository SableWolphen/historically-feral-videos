STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 128
CAST = {'art': ('poodle', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'suit', 'trim': '#f0b43c'}),
 'art2': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'suit', 'trim': '#fff0d8'}),
 'eif': ('goat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#e0a840'}),
 'ger': ('wolf', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'mau': ('badger', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'off': ('boar', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'rad': ('mouse', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'headset', 'scarf': False, 'trim': '#f0b43c'}),
 'wai': ('rabbit', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'})}
ROWS = [
    {'bg': 'street', 'chars': ['off:angry:point', 'eif:shock:cover'], 'back': ['eiffel'], 'shots': 'pwx'},
    {'bg': 'office', 'chars': ['eif:happy:hold:blueprint'], 'shots': 'wcw'},
    {'bg': 'street', 'chars': ['art:angry:fist', 'art2:angry:point'], 'back': ['eiffel'], 'shots': 'wcx'},
    {'bg': 'store', 'chars': ['mau:angry:hold:coffee', 'wai:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'night', 'chars': ['eif:worried:cover'], 'shots': 'wcw'},
    {'bg': 'scope', 'chars': ['rad:happy:point', 'eif:laugh:cheer'], 'shots': 'wcx'},
    {'bg': 'scope', 'chars': ['rad:smug:point', 'ger:angry:shrug'], 'fx': ['static'], 'shots': 'wcx'},
    {'bg': 'street', 'chars': ['off:smug:hold:scissors'], 'back': ['eiffel'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['eif:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
