STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 128
CAST = {'doc': ('goat', {'coat': '#3c3a5c', 'coatdk': '#121030', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'pas': ('rabbit', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'suit', 'trim': '#fff0e8'}),
 'pg': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'suit', 'trim': '#e0a840'}),
 'sci': ('otter', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'glasses': True, 'scarf': 'robe', 'trim': '#3f78c0'}),
 'tea': ('badger', {'coat': '#34487c', 'coatdk': '#10163c', 'glasses': True, 'scarf': 'suit', 'trim': '#d03a44'}),
 'wor': ('raccoon', {'coat': '#e07a3c', 'coatdk': '#6a2038', 'scarf': 'sweater', 'trim': '#fff0d8'})}
ROWS = [
    {'bg': 'sunny', 'chars': ['pg:determined:point', 'wor:happy:down'], 'shots': 'wcx'},
    {'bg': 'sunny', 'chars': ['pg:happy:down'], 'shots': 'wcw'},
    {'bg': 'sunny', 'chars': ['wor:shock:cover'], 'fx': ['boom'], 'shots': 'wcw'},
    {'bg': 'street', 'chars': ['pg:tired:down', 'doc:shock:cover'], 'shots': 'wcx'},
    {'bg': 'home', 'chars': ['doc:worried:down', 'pg:tired:down'], 'shots': 'wcx'},
    {'bg': 'school', 'chars': ['tea:determined:point'], 'shots': 'wcw'},
    {'bg': 'sunny', 'chars': ['pg:happy:hold:coffee', 'pas:happy:down'], 'shots': 'wcx'},
    {'bg': 'lab', 'chars': ['sci:shock:point'], 'shots': 'wcw'},
    {'bg': 'gold', 'chars': ['pg:happy:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
