STYLE = 'painted'
MOOD = 'dark'
HOOK_SIZE = 134
CAST = {'cop': ('husky', {'coat': '#34487c', 'coatdk': '#10163c', 'hat': 'officer', 'scarf': False, 'trim': '#d03a44'}),
 'lady': ('poodle', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'suit', 'trim': '#fff0e8'}),
 'man': ('lion', {'coat': '#3f8a64', 'coatdk': '#123040', 'scarf': 'suit', 'trim': '#fff0d8'}),
 'mar': ('cat', {'coat': '#3f62b0', 'coatdk': '#141c58', 'scarf': 'sweater', 'trim': '#f0b43c'}),
 'nur': ('rabbit', {'coat': '#e8ecf8', 'coatdk': '#7a80b0', 'scarf': 'sweater', 'trim': '#3f78c0'}),
 'sop': ('badger', {'coat': '#8a6a54', 'coatdk': '#36203c', 'glasses': True, 'scarf': 'suit', 'trim': '#e0a840'})}
ROWS = [
    {'bg': 'kitchen', 'chars': ['mar:happy:hold:mug'], 'shots': 'wcw'},
    {'bg': 'home', 'chars': ['lady:sad:down', 'man:tired:cover'], 'shots': 'wcx'},
    {'bg': 'study', 'chars': ['sop:determined:hold:paper'], 'fx': ['papers'], 'shots': 'wcw'},
    {'bg': 'kitchen', 'chars': ['mar:angry:hold:fork', 'sop:shock:cover'], 'shots': 'wcxw'},
    {'bg': 'home', 'chars': ['cop:determined:point', 'mar:angry:fist'], 'shots': 'wcx'},
    {'bg': 'isle', 'chars': ['mar:sad:cover'], 'shots': 'wcw'},
    {'bg': 'office', 'chars': ['mar:neutral:shrug', 'nur:worried:down'], 'shots': 'wcx'},
    {'bg': 'ward', 'chars': ['nur:shock:point', 'mar:worried:cover'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['mar:sad:down'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
