STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 150
CAST = {'jen': ('otter', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'tricorn', 'scarf': False, 'trim': '#f0b43c'}),
 'kin': ('lion', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'crown', 'scarf': False, 'trim': '#f0c040'}),
 'law': ('retriever', {'coat': '#3f62b0', 'coatdk': '#141c58', 'hat': 'tricorn', 'scarf': False, 'trim': '#f0b43c'}),
 'pol': ('boar', {'coat': '#34487c', 'coatdk': '#10163c', 'scarf': 'doublet', 'trim': '#d03a44'}),
 'pol2': ('goat', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'doublet', 'trim': '#e0a840'}),
 'spa': ('wolf', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'tricorn', 'scarf': False, 'trim': '#f0c040'}),
 'wri': ('badger', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'})}
MAPS = {1: (-76.0, 20.0, 34.0, [('Cuba', -79.5, 22.0, 1), ('Cartagena', -75.5, 10.4, 0), ('Jamaica', -77.4, 18.1, 0), ('Florida', -81.6, 28.0, 2)], None)}
ROWS = [
    {'bg': 'court', 'chars': ['jen:angry:hold:gift', 'pol:shock:cover'], 'shots': 'wcx'},
    {'bg': 'map'},
    {'bg': 'sea', 'chars': ['spa:angry:point', 'jen:worried:down'], 'back': ['ship'], 'shots': 'wcx'},
    {'bg': 'sea', 'chars': ['spa:smug:point'], 'shots': 'wcw'},
    {'bg': 'harbor', 'chars': ['jen:tired:shrug'], 'shots': 'wcw'},
    {'bg': 'court', 'chars': ['pol:determined:point', 'jen:happy:hold:gift'], 'fx': ['papers'], 'shots': 'wcxw'},
    {'bg': 'study', 'chars': ['wri:worried:shrug'], 'shots': 'wcw'},
    {'bg': 'storm', 'chars': ['law:shock:cover', 'kin:worried:shrug'], 'back': ['ship'], 'fx': ['smoke'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['jen:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
