STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 142
CAST = {'cit': ('retriever', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'sweater', 'trim': '#8a4a3c'}),
 'cit2': ('mouse', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'sweater', 'trim': '#fff0d8'}),
 'mes': ('hare', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'ner': ('lion', {'coat': '#6a4aa8', 'coatdk': '#241450', 'hat': 'laurel', 'scarf': 'robe', 'trim': '#f0b43c'}),
 'sen': ('boar', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'robe', 'trim': '#f0b43c'}),
 'tac': ('goat', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'})}
MAPS = {2: (13.0, 41.8, 5.0, [('Rome', 12.5, 41.9, 0), ('Antium', 12.63, 41.45, 1), ('Italy', 14.1, 41.9, 2)], None)}
ROWS = [
    {'bg': 'temple', 'chars': ['ner:smug:cheer'], 'fx': ['fire', 'notes'], 'shots': 'wcw'},
    {'bg': 'temple', 'chars': ['cit:shock:cover', 'cit2:shock:cheer'], 'fx': ['fire', 'smoke'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'temple', 'chars': ['mes:shock:point', 'ner:shock:down'], 'shots': 'wcx'},
    {'bg': 'sunny', 'chars': ['ner:determined:point', 'cit:happy:down'], 'shots': 'wcx'},
    {'bg': 'temple', 'chars': ['sen:angry:point', 'tac:worried:shrug'], 'shots': 'wcxw'},
    {'bg': 'throne', 'chars': ['ner:laugh:cheer'], 'fx': ['confetti'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['ner:angry:point', 'tac:sad:down'], 'fx': ['embers'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['tac:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
