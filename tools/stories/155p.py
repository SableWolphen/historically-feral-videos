STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 134
CAST = {'arc': ('otter', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'arc2': ('husky', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'doc': ('boar', {'coat': '#8a6a54', 'coatdk': '#36203c', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#e0a840'}),
 'rob': ('weasel', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'sweater', 'trim': '#d03a44'}),
 'sha': ('badger', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'}),
 'vic': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'robe', 'trim': '#d03a44'})}
MAPS = {1: (-1.2, 52.0, 5.0, [('Stratford-upon-Avon', -1.71, 52.19, 1), ('London', -0.12, 51.5, 0), ('England', -1.0, 52.75, 2)], None)}
ROWS = [
    {'bg': 'night', 'back': ['skull'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'study', 'chars': ['sha:determined:hold:quill'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['rob:worried:hold:shovel'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['rob:shock:hold:lamp', 'doc:smug:hold:cash'], 'shots': 'wcx'},
    {'bg': 'cavern', 'chars': ['arc:determined:point', 'arc2:worried:down'], 'fx': ['static'], 'shots': 'wcx'},
    {'bg': 'radar', 'chars': ['arc:shock:point'], 'shots': 'wcw'},
    {'bg': 'cavern', 'chars': ['vic:angry:shrug', 'arc2:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['sha:smug:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
