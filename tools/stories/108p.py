STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 134
CAST = {'bel': ('fox', {'coat': '#f0b04c', 'coatdk': '#843440', 'scarf': 'suit', 'trim': '#ffffff'}),
 'duk': ('boar', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'crown', 'scarf': False, 'trim': '#f0c040'}),
 'dut': ('rabbit', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'lady': ('retriever', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'sweater', 'trim': '#fff0e8'}),
 'lor': ('lion', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': False, 'trim': '#f0b43c'}),
 'off': ('goat', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (4.8, 51.5, 4.5, [('Baarle', 4.93, 51.44, 1), ('Antwerp', 4.4, 51.22, 0), ('Rotterdam', 4.48, 51.92, 0), ('The Netherlands', 5.6, 51.95, 2), ('Belgium', 5.0, 50.95, 2)], None)}
ROWS = [
    {'bg': 'sunny', 'chars': ['bel:happy:cheer', 'dut:happy:cheer'], 'back': ['halfhouse'], 'shots': 'pwx'},
    {'bg': 'map'},
    {'bg': 'village', 'chars': ['bel:smug:shrug', 'dut:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'throne', 'chars': ['lor:determined:hold:scroll', 'duk:smug:hold:scroll'], 'fx': ['papers'], 'shots': 'wcxw'},
    {'bg': 'oldoffice', 'chars': ['off:tired:cover'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'street', 'chars': ['dut:happy:point'], 'shots': 'wcw'},
    {'bg': 'sunny', 'chars': ['lady:laugh:point'], 'back': ['halfhouse'], 'shots': 'pwc'},
    {'bg': 'village', 'chars': ['bel:laugh:hold:mug', 'dut:laugh:hold:mug'], 'fx': ['confetti'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['lady:happy:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
