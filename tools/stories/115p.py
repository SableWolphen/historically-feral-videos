STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 150
CAST = {'car': ('cat', {'coat': '#6a4aa8', 'coatdk': '#241450', 'scarf': 'tunic', 'trim': '#f0b43c'}),
 'doc': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'doublet', 'trim': '#d03a44'}),
 'lady': ('poodle', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'doublet', 'trim': '#fff0e8'}),
 'mar': ('cat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'doublet', 'trim': '#e0a840'}),
 'nea': ('rabbit', {'coat': '#3f8a64', 'coatdk': '#123040', 'glasses': True, 'scarf': 'doublet', 'trim': '#fff0d8'}),
 'sai': ('raccoon', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'tricorn', 'scarf': False, 'trim': '#f0b43c'}),
 'wor': ('boar', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'tophat', 'scarf': 'doublet', 'trim': '#d03a44'})}
MAPS = {1: (-2.8, 51.5, 4.5, [('Almondsbury', -2.57, 51.55, 1), ('London', -0.12, 51.5, 0), ('England', -1.6, 52.1, 2)], None)}
ROWS = [
    {'bg': 'village', 'chars': ['car:smug:cheer', 'lady:shock:down'], 'fx': ['confetti'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'home', 'chars': ['car:worried:point', 'wor:worried:shrug'], 'shots': 'wcx'},
    {'bg': 'harbor', 'chars': ['sai:smug:point', 'car:determined:cheer'], 'shots': 'wcx'},
    {'bg': 'storm', 'chars': ['car:shock:cheer'], 'fx': ['rain'], 'back': ['ship'], 'shots': 'wcw'},
    {'bg': 'throne', 'chars': ['car:smug:hold:saber', 'lady:happy:cheer', 'doc:happy:down'], 'shots': 'wcxw'},
    {'bg': 'oldoffice', 'chars': ['nea:shock:hold:newspaper'], 'shots': 'wcw'},
    {'bg': 'village', 'chars': ['mar:worried:shrug'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['mar:laugh:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
