STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'che': ('badger', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'con': ('walrus', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'doc': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'ins': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'}),
 'ins2': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'mom': ('cat', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'own': ('boar', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'})}
ROWS = [
    {'bg': 'store', 'chars': ['che:happy:hold:elixir'], 'back': ['elixir'], 'shots': 'cwc'},
    {'bg': 'lab', 'chars': ['che:determined:point'], 'shots': 'wcw'},
    {'bg': 'lab', 'chars': ['che:happy:hold:elixir'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['own:smug:shrug'], 'back': ['elixir'], 'shots': 'wcw'},
    {'bg': 'ward', 'chars': ['doc:shock:cover', 'mom:sad:down'], 'shots': 'wcx'},
    {'bg': 'road', 'chars': ['ins:determined:point', 'ins2:determined:hold:paper'], 'fx': ['papers'], 'shots': 'wcxw'},
    {'bg': 'store', 'chars': ['ins2:happy:hold:elixir'], 'shots': 'wcw'},
    {'bg': 'court', 'chars': ['own:angry:shrug', 'con:angry:point'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['con:determined:hold:scroll'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
