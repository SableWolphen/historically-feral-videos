STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 142
CAST = {'bri': ('walrus', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'tophat', 'scarf': 'suit', 'trim': '#d03a44'}),
 'egy': ('greyhound', {'coat': '#c8343c', 'coatdk': '#54103a', 'glasses': True, 'scarf': 'suit', 'trim': '#f0c040'}),
 'kin': ('hamster', {'coat': '#6a4aa8', 'coatdk': '#241450', 'hat': 'crown', 'scarf': 'robe', 'trim': '#f0b43c'}),
 'sud': ('lynx', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'tra': ('raccoon', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'})}
MAPS = {1: (34.0, 22.5, 14.0, [('Bir Tawil', 33.74, 21.87, 1), ('Egypt', 31.0, 25.5, 2), ('Sudan', 31.5, 18.6, 2), ('Red Sea', 38.0, 21.5, 2)], None)}
ROWS = [
    {'bg': 'desert', 'chars': ['egy:angry:shrug', 'sud:angry:shrug'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'study', 'chars': ['bri:smug:hold:pen'], 'shots': 'wcw'},
    {'bg': 'desert', 'chars': ['bri:worried:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'harbor', 'chars': ['egy:determined:point', 'sud:determined:point'], 'shots': 'wcx'},
    {'bg': 'oldoffice', 'chars': ['egy:smug:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'oldoffice', 'chars': ['sud:smug:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'desert', 'chars': ['egy:angry:point', 'sud:angry:point'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['kin:laugh:cheer'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
