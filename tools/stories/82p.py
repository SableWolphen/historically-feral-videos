STYLE = 'painted'
MOOD = 'adventure'
HOOK_SIZE = 126
CAST = {'bear': ('bear', {'coat': '#8a6a54', 'coatdk': '#36203c', 'scarf': 'sweater', 'trim': '#e0a840'}),
 'roy': ('husky', {'coat': '#3f8a64', 'coatdk': '#123040', 'hat': 'officer', 'scarf': False, 'trim': '#fff0d8'}),
 'wife': ('retriever', {'coat': '#d8688c', 'coatdk': '#54184c', 'scarf': 'suit', 'trim': '#fff0e8'})}
MAPS = {1: (-79.0, 38.3, 7.0, [('Shenandoah', -78.45, 38.53, 1), ('Washington', -77.04, 38.9, 0), ('Virginia', -78.6, 37.3, 2)], None)}
ROWS = [
    {'bg': 'storm', 'chars': ['roy:shock:cheer'], 'fx': ['rain', 'lightning'], 'shots': 'wcw'},
    {'bg': 'map'},
    {'bg': 'storm', 'chars': ['roy:shock:cover'], 'fx': ['rain', 'lightning'], 'shots': 'wcw'},
    {'bg': 'storm', 'chars': ['roy:angry:down'], 'fx': ['rain', 'lightning'], 'shots': 'wcw'},
    {'bg': 'night', 'chars': ['roy:worried:hold:mug'], 'fx': ['embers'], 'shots': 'wcw'},
    {'bg': 'home', 'chars': ['roy:tired:shrug', 'wife:worried:down'], 'shots': 'wcx'},
    {'bg': 'night', 'chars': ['roy:shock:cheer'], 'fx': ['lightning'], 'shots': 'wcw'},
    {'bg': 'jungle', 'chars': ['bear:smug:point', 'roy:angry:fist'], 'shots': 'wcx'},
    {'bg': 'gold', 'chars': ['roy:laugh:shrug'], 'fx': ['motes'], 'shots': 'wcw', 'lower': 150},
]
