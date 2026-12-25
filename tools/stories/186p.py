STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 134
CAST = {'far': ('badger', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'vest', 'trim': '#fff0d8'}),
 'his': ('goat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'man': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'may': ('boar', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#d03a44'}),
 'wom': ('cat', {'coat': '#c8343c', 'coatdk': '#54103a', 'scarf': 'suit', 'trim': '#f0c040'}),
 'wor': ('bear', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'shirt', 'trim': '#8a4a3c'}),
 'wor2': ('raccoon', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'shirt', 'trim': '#e0a840'})}
MAPS = {1: (-3.7, 40.0, 13.0, [('Madrid', -3.7, 40.42, 1), ('Barcelona', 2.17, 41.38, 0), ('Spain', -4.0, 39.0, 2)], None)}
ROWS = [
    {'bg': 'clocksquare', 'chars': ['wom:laugh:hold:grapes'], 'fx': ['confetti'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'stage', 'chars': ['man:smug:hold:grapes', 'wom:happy:hold:wine'], 'shots': 'wcx'},
    {'bg': 'street', 'chars': ['may:angry:point', 'wor:shock:down'], 'shots': 'wcx'},
    {'bg': 'clocksquare', 'chars': ['wor:laugh:cheer', 'wor2:laugh:cheer'], 'fx': ['confetti'], 'shots': 'wcxw'},
    {'bg': 'clocksquare', 'chars': ['wor2:grin:hold:grapes', 'wor:smug:hold:grapes'], 'shots': 'wcx'},
    {'bg': 'sunny', 'chars': ['far:smug:point', 'his:angry:shrug'], 'fx': ['grapesfall'], 'shots': 'wcx'},
    {'bg': 'clocksquare', 'chars': ['wom:laugh:hold:grapes'], 'fx': ['grapesfall'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['wor:gag:cover'], 'fx': ['grapesfall'], 'shots': 'wcw', 'lower': 150},
]
