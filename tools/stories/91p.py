STYLE = 'painted'
MOOD = 'playful'
HOOK_SIZE = 138
CAST = {'clerk': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'doublet', 'trim': '#d03a44'}),
 'king': ('boar', {'coat': '#c8343c', 'coatdk': '#54103a', 'hat': 'crown', 'scarf': False, 'trim': '#f0c040'}),
 'man': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'doublet', 'trim': '#e0a840'}),
 'pain': ('fox', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'doublet', 'trim': '#fff0d8'}),
 'pope': ('lion', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'robe', 'trim': '#3f78c0'}),
 'wife': ('rabbit', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'doublet', 'trim': '#fff0e8'})}
ROWS = [
    {'bg': 'night', 'chars': ['man:shock:cheer'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['clerk:determined:hold:scroll'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'temple', 'chars': ['pope:worried:hold:scroll'], 'shots': 'wcw'},
    {'bg': 'throne', 'chars': ['pope:determined:point'], 'shots': 'wcw'},
    {'bg': 'oldoffice', 'chars': ['king:angry:shrug'], 'shots': 'wcw'},
    {'bg': 'village', 'chars': ['clerk:tired:hold:letter', 'man:worried:down'], 'shots': 'wcx'},
    {'bg': 'street', 'chars': ['man:angry:fist', 'wife:angry:fist'], 'fx': ['papers'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['pain:smug:hold:brush'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['man:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
