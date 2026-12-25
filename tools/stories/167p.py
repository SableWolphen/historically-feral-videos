STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'asi': ('weasel', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'bil': ('raccoon', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'dru': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'jud': ('walrus', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'robe', 'trim': '#d03a44'}),
 'kid': ('mouse', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'}),
 'nea': ('bear', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'sweater', 'trim': '#8a4a3c'})}
MAPS = {1: (-1.75, 53.8, 5.0, [('Bradford', -1.75, 53.79, 1), ('London', -0.12, 51.5, 0), ('England', -1.0, 52.75, 2)], None)}
ROWS = [
    {'bg': 'street', 'chars': ['bil:happy:hold:candy'], 'fx': ['candies'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'kitchen', 'chars': ['nea:smug:shrug'], 'fx': ['candies'], 'shots': 'wcw'},
    {'bg': 'home', 'chars': ['dru:tired:down', 'asi:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'cavern', 'chars': ['asi:shock:hold:lantern'], 'back': ['barrels'], 'shots': 'wcw'},
    {'bg': 'kitchen', 'chars': ['nea:happy:hold:candy'], 'fx': ['candies'], 'shots': 'wcw'},
    {'bg': 'ward', 'chars': ['kid:sad:cover', 'dru:shock:cover'], 'shots': 'wcx'},
    {'bg': 'court', 'chars': ['jud:tired:shrug', 'nea:worried:down'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['kid:worried:hold:candy'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
