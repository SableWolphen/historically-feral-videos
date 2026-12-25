STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 128
CAST = {'cha': ('poodle', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'crown', 'scarf': 'doublet', 'trim': '#f0c040'}),
 'cus': ('raccoon', {'coat': '#8a6a54', 'coatdk': '#36203c', 'hat': 'tricorn', 'scarf': 'doublet', 'trim': '#e0a840'}),
 'cus2': ('badger', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'tricorn', 'scarf': 'doublet', 'trim': '#fff0d8'}),
 'cus3': ('fox', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'doublet', 'trim': '#f0b43c'}),
 'min': ('boar', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'doublet', 'trim': '#d03a44'}),
 'own': ('bear', {'coat': '#d0a878', 'coatdk': '#6a3c50', 'scarf': 'tunic', 'trim': '#8a4a3c'})}
ROWS = [
    {'bg': 'throne', 'chars': ['cha:angry:point'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'logs', 'chars': ['own:happy:hold:coffee', 'cus:happy:hold:coffee'], 'shots': 'wcx'},
    {'bg': 'logs', 'chars': ['cus:determined:point', 'cus2:laugh:hold:coffee', 'cus3:shock:hold:newspaper'], 'fx': ['papers'], 'shots': 'wcxw'},
    {'bg': 'throne', 'chars': ['cha:worried:cover'], 'shots': 'wcw'},
    {'bg': 'oldoffice', 'chars': ['cha:determined:hold:quill'], 'shots': 'wcw'},
    {'bg': 'street', 'chars': ['cus:angry:fist', 'cus2:angry:fist', 'own:shock:cover'], 'shots': 'wcx'},
    {'bg': 'throne', 'chars': ['min:worried:hold:coffee', 'cha:angry:down'], 'shots': 'wcx'},
    {'bg': 'logs', 'chars': ['cus3:laugh:cheer', 'own:laugh:cheer'], 'fx': ['confetti'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['cus:laugh:hold:coffee'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
