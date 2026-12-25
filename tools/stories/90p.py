STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 126
CAST = {'gov': ('greyhound', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'suit', 'trim': '#d03a44'}),
 'ins': ('goat', {'coat': '#7a86a8', 'coatdk': '#2f2a5e', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'lady': ('retriever', {'coat': '#3c3a5c', 'coatdk': '#121030', 'scarf': 'suit', 'trim': '#d03a44'}),
 'mar': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'mou': ('mouse', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'sweater', 'trim': '#ffffff'})}
MAPS = {1: (-84.5, 44.4, 9.0, [('Ossineke', -83.43, 44.9, 1), ('Detroit', -83.05, 42.33, 0), ('Michigan', -84.9, 43.6, 2)], None)}
ROWS = [
    {'bg': 'sunny', 'chars': ['mar:sad:down', 'lady:sad:cover'], 'fx': ['pizzas'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'lab', 'chars': ['ins:shock:hold:paper', 'mar:worried:down'], 'shots': 'wcxw'},
    {'bg': 'store', 'chars': ['mar:tired:down'], 'back': ['pizzapile'], 'shots': 'pwc'},
    {'bg': 'kitchen', 'chars': ['mar:determined:point'], 'shots': 'wcw'},
    {'bg': 'sunny', 'fx': ['pizzas'], 'shots': 'pp'},
    {'bg': 'sunny', 'chars': ['gov:determined:point', 'mar:sad:hold:flower'], 'shots': 'wcxw'},
    {'bg': 'lab', 'chars': ['mou:smug:shrug', 'ins:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['mar:worried:shrug'], 'back': ['pizzapile'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
