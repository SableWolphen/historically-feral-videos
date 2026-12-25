STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 138
CAST = {'gov': ('poodle', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'hun': ('shiba', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'hun2': ('tanuki', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'ins': ('greyhound', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'suit', 'trim': '#3f78c0'}),
 'rat': ('rat', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'scarf': 'sweater', 'trim': '#d03a44'}),
 'rat2': ('mouse', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'sweater', 'trim': '#f0c040'})}
MAPS = {1: (106.0, 18.0, 18.0, [('Hanoi', 105.85, 21.03, 1), ('Vietnam', 107.2, 14.4, 2)], None)}
ROWS = [
    {'bg': 'village', 'chars': ['rat:smug:down', 'rat2:grin:cheer'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'cavern', 'chars': ['gov:gag:cover', 'rat:happy:cheer'], 'shots': 'wxc'},
    {'bg': 'office', 'chars': ['gov:worried:point'], 'shots': 'wcw'},
    {'bg': 'village', 'chars': ['gov:happy:hold:coin', 'hun:happy:cheer'], 'shots': 'wxcw'},
    {'bg': 'night', 'chars': ['ins:shock:point', 'rat:smug:shrug'], 'shots': 'wcx'},
    {'bg': 'night', 'chars': ['hun:smug:hold:scissors', 'rat2:worried:down'], 'shots': 'wcxw'},
    {'bg': 'jungle', 'chars': ['ins:shock:cover', 'hun2:grin:shrug', 'rat:happy:cheer'], 'shots': 'wcxw'},
    {'bg': 'gold', 'chars': ['rat:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
