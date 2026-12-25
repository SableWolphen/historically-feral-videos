STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 136
CAST = {'blo': ('squirrel', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'sweater', 'trim': '#fff0e8'}),
 'che': ('squirrel', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'sweater', 'trim': '#fff0e8'}),
 'col': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'lady': ('poodle', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'suit', 'trim': '#f0b43c'}),
 'man': ('bear', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (-78.5, 43.3, 6.0, [('Niagara Falls', -79.07, 43.08, 1), ('Toronto', -79.38, 43.65, 0), ('Buffalo', -78.88, 42.89, 0), ('New York', -76.4, 42.9, 2)], None)}
ROWS = [
    {'bg': 'niagara', 'back': ['ropewalk'], 'shots': 'pp'},
    {'bg': 'map'},
    {'bg': 'niagara', 'chars': ['blo:smug:point'], 'back': ['rope'], 'shots': 'pwc'},
    {'bg': 'street', 'chars': ['lady:shock:cover', 'man:shock:point'], 'shots': 'wcx'},
    {'bg': 'niagara', 'back': ['ropewalk'], 'shots': 'pp'},
    {'bg': 'kitchen', 'chars': ['che:happy:hold:sandwich'], 'shots': 'wcw'},
    {'bg': 'oldoffice', 'chars': ['blo:smug:point', 'col:shock:cover'], 'shots': 'wcx'},
    {'bg': 'niagara', 'back': ['ropecarry'], 'shots': 'ppp'},
    {'bg': 'gold', 'chars': ['blo:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
