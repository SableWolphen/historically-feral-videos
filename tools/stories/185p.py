STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'doc': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'eco': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'}),
 'nur': ('raccoon', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'sweater', 'trim': '#3f78c0'}),
 'pa2': ('bear', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'pa3': ('rabbit', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'sweater', 'trim': '#fff0e8'}),
 'pat': ('cat', {'coat': '#f0dcb8', 'coatdk': '#96648a', 'scarf': 'sweater', 'trim': '#c8343c'}),
 'sac': ('lion', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'})}
ROWS = [
    {'bg': 'ward', 'chars': ['pat:tired:down'], 'shots': 'wcw'},
    {'bg': 'study', 'chars': ['eco:determined:hold:quill'], 'shots': 'wcw'},
    {'bg': 'city', 'chars': ['doc:shock:cover', 'pa2:tired:down'], 'shots': 'wcx'},
    {'bg': 'ward', 'chars': ['pa2:neutral:down', 'pa3:neutral:down'], 'shots': 'wcxw'},
    {'bg': 'hall', 'chars': ['nur:sad:down', 'pat:neutral:down'], 'shots': 'wcx'},
    {'bg': 'ward', 'chars': ['sac:determined:hold:pen', 'nur:worried:down'], 'shots': 'wcx'},
    {'bg': 'ward', 'chars': ['pat:shock:cheer', 'pa2:laugh:cheer', 'sac:shock:cover'], 'shots': 'wcxw'},
    {'bg': 'study', 'chars': ['sac:worried:shrug'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['eco:worried:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
